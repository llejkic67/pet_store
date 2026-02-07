from __future__ import annotations

from dataclasses import dataclass
from .enums import PetType

@dataclass
class Pet:
    id: int
    latin_name: str
    name: str
    type: PetType
    price: float
    is_sold: bool = False