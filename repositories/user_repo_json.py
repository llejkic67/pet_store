from __future__ import annotations

from typing import Optional

from domain.enums import Role
from domain.user import User
from infrastructure.json_storage import JsonStorage
from repositories.interfaces import IUserRepository


class UserRepoJson(IUserRepository):
    def __init__(self, storage: JsonStorage) -> None:
        self._storage = storage

    def find_by_username(self, username: str) -> Optional[User]:
        for row in self._storage.read_all():
            if row["username"] == username:
                return self._to_entity(row)
        return None
    
    def get_all(self) -> list[User]:
        return [self._to_entity(row) for row in self._storage.read_all()]
    
    @staticmethod
    def _to_entity(row: dict) -> User:
        return User(
            id=row["id"],
            username=row["username"],
            password=row["password"],
            first_name=row["first_name"],
            last_name=row["last_name"],
            role=Role(row["role"])
        )