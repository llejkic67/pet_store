from __future__ import annotations

from domain.enums import LogLevel
from domain.pet import Pet
from infrastructure.logger import ILogger
from repositories.interfaces import IPetRepository
from services.interfaces import IPetService

MAX_PETS = 10


class PetService(IPetService):
    def __init__(self, pet_repo: IPetRepository, logger: ILogger) -> None:
        self._pet_repo = pet_repo
        self._logger = logger

    def get_all(self) -> list[Pet]:
        self._logger.log(LogLevel.INFO, "Fetching all pets")
        return self._pet_repo.get_all()
    
    def get_available(self) -> list[Pet]:
        self._logger.log(LogLevel.INFO, "Fetching available pets")
        return self._pet_repo.get_available()
    
    def add_pet(self, pet: Pet) -> None:
        count = self._pet_repo.count_available()
        if count >= MAX_PETS:
            self._logger.log(LogLevel.ERROR,f"Cannot add pet - store is full ({count}/{MAX_PETS})")
            raise ValueError(f"Prodavnica je puna ({count}/{MAX_PETS})")
        self._pet_repo.add(pet)
        self._logger.log(LogLevel.INFO, f"Added pet '{pet.name}' (id={pet.id})")