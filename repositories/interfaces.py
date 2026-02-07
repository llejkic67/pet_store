from __future__ import annotations

from abc import ABC, abstractmethod
from typing import Optional

from domain.user import User
from domain.pet import Pet
from domain.receipt import FiscalReceipt


class IUserRepository(ABC):
    @abstractmethod
    def find_by_username(self, username: str) -> Optional[User]: ...

    @abstractmethod
    def get_all(self) -> list[User]: ...


class IPetRepository(ABC):
    @abstractmethod
    def get_all(self) -> list[Pet]: ...

    @abstractmethod
    def get_available(self) -> list[Pet]: ...

    @abstractmethod
    def find_by_id(self, pet_id: int) -> Optional[Pet]: ...

    @abstractmethod
    def add(self, pet: Pet) -> None: ...

    @abstractmethod
    def update(self, pet: Pet) -> None: ...

    @abstractmethod
    def count_available(self) -> int: ...


class IReceiptRepository(ABC):
    @abstractmethod
    def get_all(self) -> list[FiscalReceipt]: ...

    @abstractmethod
    def add(self, receipt: FiscalReceipt) -> None: ...

    @abstractmethod
    def next_id(self) -> int: ...
