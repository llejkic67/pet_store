from __future__ import annotations

from dataclasses import dataclass
from .enums import Role


@dataclass(frozen=True)
class User:
    id: int
    username: str
    password: str
    first_name: str
    last_name: str
    role: Role

    @property
    def full_name(self) -> str:
        return f"{self.first_name} {self.last_name}".strip()