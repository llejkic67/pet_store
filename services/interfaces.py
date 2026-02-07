from __future__ import annotations

from abc import ABC, abstractmethod
from typing import Optional

from domain.pet import Pet
from domain.receipt import FiscalReceipt
from domain.user import User


class IAuthService(ABC):
    @abstractmethod
    def authenticate(self, username: str, password: str) -> Optional[User]: ...


class IPetService(ABC):
    @abstractmethod
    def get_all(self) -> list[Pet]: ...

    @abstractmethod
    def get_available(self) -> list[Pet]: ...

    @abstractmethod
    def add_pet(self, pet: Pet) -> None: ...


class ISalesService(ABC):
    @abstractmethod
    def sell(self, pet_id: int, seller_name: str) -> FiscalReceipt: ...

    @abstractmethod
    def get_all_receipts(self) -> list[FiscalReceipt]: ...