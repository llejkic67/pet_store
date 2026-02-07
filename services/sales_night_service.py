from __future__ import annotations

from datetime import datetime

from domain.enums import LogLevel
from domain.receipt import FiscalReceipt
from infrastructure.logger import ILogger
from repositories.interfaces import IPetRepository, IReceiptRepository
from services.interfaces import ISalesService

SURCHARGE = 0.10


class SalesNightService(ISalesService):
    # Night shift 

    def __init__(
        self,
        pet_repo: IPetRepository,
        receipt_repo: IReceiptRepository,
        logger: ILogger,
    ) -> None:
        self._pet_repo = pet_repo
        self._receipt_repo = receipt_repo
        self._logger = logger

    def sell(self, pet_id: int, seller_name: str) -> FiscalReceipt:
        pet = self._pet_repo.find_by_id(pet_id)
        if pet is None:
            self._logger.log(LogLevel.ERROR, f"Pet with id={pet_id} not found")
            raise ValueError(f"Ljubimac sa id={pet_id} nije pronadjen.")
        if pet.is_sold:
            self._logger.log(LogLevel.ERROR, f"Pet '{pet.name}' already sold")
            raise ValueError(f"Ljubimac '{pet.name}' je vec prodat.")

        total = pet.price * (1 + SURCHARGE)
        pet.is_sold = True
        self._pet_repo.update(pet)

        receipt = FiscalReceipt(
            id=self._receipt_repo.next_id(),
            seller_name=seller_name,
            timestamp=datetime.now(),
            total=round(total, 2),
        )
        self._receipt_repo.add(receipt)

        self._logger.log(
            LogLevel.INFO,
            f"Night sale: pet '{pet.name}' sold by {seller_name} for {receipt.total} (10% surcharge)",
        )
        return receipt

    def get_all_receipts(self) -> list[FiscalReceipt]:
        self._logger.log(LogLevel.INFO, "Fetching all receipts")
        return self._receipt_repo.get_all()
