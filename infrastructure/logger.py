from __future__ import annotations

import os
from abc import ABC, abstractmethod
from datetime import datetime

from domain.enums import LogLevel


class ILogger(ABC):
    @abstractmethod
    def log(self, level: LogLevel, message: str) -> None: ...


class FileLogger(ILogger):
    # Logs events to a text file with level, timestamp and message.

    def __init__(self, file_path: str = "data/app.log") -> None:
        self._file_path = file_path

    def log(self, level: LogLevel, message: str) -> None:
        os.makedirs(os.path.dirname(self._file_path), exist_ok=True)
        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        line = f"[{level.value}] {timestamp} - {message}\n"
        with open(self._file_path, "a", encoding="utf-8") as f:
            f.write(line)