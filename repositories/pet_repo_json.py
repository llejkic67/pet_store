from __future__ import annotations

from typing import Optional

from domain.enums import PetType
from domain.pet import Pet
from infrastructure.json_storage import JsonStorage
from repositories.interfaces import IPetRepository


class PetRepoJson(IPetRepository):
    def __init__(self, storage: JsonStorage) -> None:
        self._storage = storage

    def get_all(self) -> list[Pet]:
        return [self._to_entity(row) for row in self._storage.read_all()]
    
    def get_available(self) -> list[Pet]:
        return [p for p in self.get_all() if not p.is_sold]
    
    def find_by_id(self, pet_id: int) -> Optional[Pet]:
        for row in self._storage.read_all():
            if row["id"] == pet_id:
                return self._to_entity(row)
        return None
    
    def add(self, pet: Pet) -> None:
        rows = self._storage.read_all()
        rows.append(self._to_dict(pet))
        self._storage.write_all(rows)

    def update(self, pet: Pet) -> None:
        rows = self._storage.read_all()
        for i, row in enumerate(rows):
            if row["id"] == pet.id:
                rows[i] = self._to_dict(pet)
                break
        self._storage.write_all(rows)

    def count_available(self) -> int:
        return sum(1 for row in self._storage.read_all() if not row["is_sold"])
    
    @staticmethod
    def _to_entity(row: dict) -> Pet:
        return Pet(
            id=row["id"],
            latin_name=row["latin_name"],
            name=row["name"],
            type=PetType(row["type"]),
            price=row["price"],
            is_sold=row["is_sold"],
        )
    
    @staticmethod
    def _to_dict(pet: Pet) -> dict:
        return {
            "id": pet.id,
            "latin_name": pet.latin_name,
            "name": pet.name,
            "type": pet.type.value,
            "price": pet.price,
            "is_sold": pet.is_sold,
        }