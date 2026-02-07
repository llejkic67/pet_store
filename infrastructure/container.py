from __future__ import annotations

from datetime import datetime

from infrastructure.json_storage import JsonStorage
from infrastructure.logger import FileLogger, ILogger
from repositories.interfaces import IPetRepository, IReceiptRepository, IUserRepository
from repositories.user_repo_json import UserRepoJson
from repositories.pet_repo_json import PetRepoJson
from repositories.receipt_repo_json import ReceiptRepoJson
from services.interfaces import IAuthService, IPetService, ISalesService
from services.auth_service import AuthService
from services.pet_service import PetService
from services.sales_day_service import SalesDayService
from services.sales_night_service import SalesNightService


class Container:
    # Simple dependency injection container

    def __init__(self) -> None:
        # Infrastructure
        self.logger: ILogger = FileLogger()

        # Repositories
        self.user_repository: IUserRepository = UserRepoJson(
            JsonStorage("data/users.json")
        )
        self.pet_repository: IPetRepository = PetRepoJson(
            JsonStorage("data/pets.json")
        )
        self.receipt_repository: IReceiptRepository = ReceiptRepoJson(
            JsonStorage("data/receipts.json")
        )

        # Services
        self.auth_service: IAuthService = AuthService(
            self.user_repository, self.logger
        )
        self.pet_service: IPetService = PetService(
            self.pet_repository, self.logger
        )
        self.sales_service: ISalesService = self._resolve_sales_service()

    def _resolve_sales_service(self) -> ISalesService:
        # Inject day or night shift based on current time
        hour = datetime.now().hour
        if 8 <= hour < 16:
            return SalesDayService(
                self.pet_repository, self.receipt_repository, self.logger
            )
        elif 16 <= hour < 22:
            return SalesNightService(
                self.pet_repository, self.receipt_repository, self.logger
            )
        else:
            raise RuntimeError("Prodavnica je zatvorena (radno vreme: 08:00-22:00).")
