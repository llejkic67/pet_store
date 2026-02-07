from __future__ import annotations

from dataclasses import dataclass
from datetime import datetime


@dataclass(frozen=True)
class FiscalReceipt:
    id: int 
    seller_name: str
    timestamp: datetime
    total: float