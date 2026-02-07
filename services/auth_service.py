from __future__ import annotations

from typing import Optional

from domain.enums import LogLevel
from domain.user import User
from infrastructure.logger import ILogger
from repositories.interfaces import IUserRepository
from services.interfaces import IAuthService


class AuthService(IAuthService):
    def __init__(self, user_repo: IUserRepository, logger: ILogger) -> None:
        self._user_repo = user_repo
        self._logger = logger

    def authenticate(self, username: str, password: str) -> Optional[User]:
        self._logger.log(LogLevel.INFO, f"Authentication attempt for user '{username}'")
        user = self._user_repo.find_by_username(username)
        if user is None:
            self._logger.log(LogLevel.WARNING, f"User '{username} not found'")
            return None
        if user.password != password:
            self._logger.log(LogLevel.WARNING, f"Invalid password for user '{username}'")
            return None
        self._logger.log(LogLevel.INFO, f"User '{username}' authenticated succesfully")
        return user