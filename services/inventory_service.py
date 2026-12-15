from __future__ import annotations

from contextlib import closing
from typing import List, Optional

from models.medicine import Medicine
from repositories.branch_repository import BranchRepository
from repositories.database import PharmacyRepository


class InventoryService:
    def __init__(
        self,
        medicines: Optional[List[Medicine]] = None,
        repository: Optional[PharmacyRepository] = None,
        branch_id: int = 1,
    ):
        self.repository = repository
        self.branch_id = branch_id
        self.medicines = medicines if medicines is not None else (
            repository.inventory(branch_id=branch_id) if repository is not None else []
        )

    def _branch_inventory(self, branch_id: int | None) -> List[Medicine]:
        selected_branch = self.branch_id if branch_id is None else branch_id
        return (
            self.repository.inventory(branch_id=selected_branch)
            if self.repository is not None else self.medicines
        )

    def get_sellable_batches(self, branch_id: int | None = None) -> List[Medicine]:
        """Return non-expired batches in FEFO order."""
        medicines = self._branch_inventory(branch_id)
        return sorted(
            (m for m in medicines if not m.is_expired() and m.stock > 0),
            key=lambda m: m.expiry_date,
        )

    def get_near_expiry_alerts(
        self, days_threshold: int = 30, branch_id: int | None = None
    ) -> List[Medicine]:
        if days_threshold < 0:
            raise ValueError("Expiry warning days cannot be negative.")
        medicines = self._branch_inventory(branch_id)
        return [m for m in medicines if 0 < m.days_to_expiry() <= days_threshold]

    def get_expired_batches(self, branch_id: int | None = None) -> List[Medicine]:
        medicines = self._branch_inventory(branch_id)
        return [m for m in medicines if m.is_expired()]

    def get_low_stock_alerts(self, branch_id: int | None = None) -> List[Medicine]:
        medicines = self._branch_inventory(branch_id)
        return [m for m in medicines if m.is_low_stock()]

    def find_batch(
        self, med_id: str, batch_no: str, branch_id: int | None = None
    ) -> Optional[Medicine]:
        if self.repository is not None:
            found = self.repository.find_batch(
                med_id, batch_no, branch_id=self.branch_id if branch_id is None else branch_id
            )
            return found[0] if found else None
        return next(
            (m for m in self.medicines if m.med_id == med_id and m.batch_no == batch_no),
            None,
        )

    def search(
        self, query: str, limit: int = 50, branch_id: int | None = None
    ) -> list[Medicine]:
        """Search brand, generic salt, barcode, and batch without case sensitivity."""
        selected_branch = self.branch_id if branch_id is None else branch_id
        medicines = (
            self.repository.inventory(query, selected_branch)
            if self.repository else self.medicines
        )
        term = query.strip().casefold()
        if not term:
            return sorted(
                (m for m in medicines if not m.is_expired() and m.stock > 0),
                key=lambda m: m.expiry_date,
            )[:limit]
        found = [
            med for med in medicines
            if term in med.name.casefold()
            or term in med.generic_salt.casefold()
            or term in med.barcode.casefold()
            or term in med.batch_no.casefold()
        ]
        return sorted(found, key=lambda med: (med.is_expired(), med.expiry_date))[:limit]

    def generic_substitutes(self, medicine: Medicine) -> list[Medicine]:
        if not medicine.generic_salt:
            return []
        salt = medicine.generic_salt.casefold()
        candidates = [
            med for med in self.medicines
            if med.med_id != medicine.med_id
            and med.generic_salt.casefold() == salt
            and med.stock > 0
            and not med.is_expired()
        ]
        return sorted(candidates, key=lambda med: med.expiry_date)

    def add_product(
        self,
        *,
        med_id: str,
        name: str,
        generic_salt: str,
        manufacturer: str,
        barcode: str,
        drug_schedule: str,
        units_per_strip: int,
        strips_per_box: int,
        reorder_level: int,
    ) -> None:
        if self.repository is None:
            raise RuntimeError("Product persistence requires a pharmacy repository.")
        self.repository.create_medicine(
            med_id, name, generic_salt, manufacturer, barcode, drug_schedule,
            units_per_strip, strips_per_box, reorder_level,
        )

    def adjust_stock(
        self, batch_id: str, new_stock: int, user_id: str, reason: str, branch_id: int = 1
    ) -> None:
        if self.repository is None:
            raise RuntimeError("Stock adjustment requires a pharmacy repository.")
        if new_stock < 0 or not reason.strip():
            raise ValueError("Stock cannot be negative and an adjustment reason is required.")
        branch_repo = BranchRepository(self.repository)
        access = branch_repo.user_access(user_id)
        if access is None:
            raise ValueError("Active user not found.")
        if access["branch_id"] is not None:
            if branch_id not in (1, access["branch_id"]):
                branch_repo.audit_permission(
                    user_id, "manual_stock_adjustment",
                    {"requested_branch_id": branch_id, "user_branch_id": access["branch_id"]},
                )
                raise PermissionError("User cannot adjust stock outside their branch.")
            branch_id = access["branch_id"]
        with closing(self.repository.database.connect()) as connection:
            row = self.repository.batch_row(batch_id, connection)
            if row is None or row["branch_id"] != branch_id:
                if row is not None:
                    branch_repo.audit_permission(
                        user_id, "manual_stock_adjustment",
                        {"batch_id": batch_id, "branch_id": branch_id},
                    )
                    raise PermissionError("User cannot adjust stock outside their branch.")
                raise ValueError("Batch not found.")
        with self.repository.database.transaction() as connection:
            row = self.repository.batch_row(batch_id, connection)
            if row is None or row["branch_id"] != branch_id:
                raise ValueError("Batch changed while the adjustment was being prepared.")
            self.repository.record_manual_adjustment(
                connection, user_id, batch_id, row["stock_base_units"], new_stock, reason.strip()
            )
