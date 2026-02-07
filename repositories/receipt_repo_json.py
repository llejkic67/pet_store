from __future__ import annotations

from datetime import datetime

from domain.receipt import FiscalReceipt
from infrastructure.json_storage import JsonStorage
from repositories.interfaces import IReceiptRepository


class ReceiptRepoJson(IReceiptRepository):
    def __init__(self, storage: JsonStorage) -> None:
        self._storage = storage
    
    def get_all(self) -> list[FiscalReceipt]:
        return [self._to_entity(row) for row in self._storage.read_all()]
    
    def add(self, receipt: FiscalReceipt) -> None:
        rows = self._storage.read_all()
        rows.append(self._to_dict(receipt))
        self._storage.write_all(rows)

    def next_id(self) -> int:
        rows = self._storage.read_all()
        if not rows:
            return 1
        return max(row["id"] for row in rows) + 1
    
    @staticmethod
    def _to_entity(row: dict) -> FiscalReceipt:
        return FiscalReceipt(
            id=row["id"],
            seller_name=row["seller_name"],
            timestamp=datetime.fromisoformat(row["timestamp"]),
            total=row["total"],
        )
    
    @staticmethod
    def _to_dict(receipt: FiscalReceipt) -> dict:
        return {
            "id": receipt.id,
            "seller_name": receipt.seller_name,
            "timestamp": receipt.timestamp.fromisoformat(),
            "total": receipt.total,
        }