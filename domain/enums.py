from __future__ import annotations

from enum import Enum

class Role(str, Enum):
    MANAGER = "MANAGER"
    SELLER = "SELLER"

class PetType(str, Enum):
    MAMMAL = "MAMMAL"
    REPTILE = "REPTILE"
    RODENT = "RODENT"

class LogLevel(str, Enum):
    INFO = "INFO"
    ERROR = "ERROR"
    WARNING = "WARNING"