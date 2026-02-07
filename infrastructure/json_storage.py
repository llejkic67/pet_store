from __future__ import annotations

import json
import os
from typing import Any


class JsonStorage:
    # Generic JSON file storage utility

    def __init__(self, file_path: str) -> None:
        self._file_path = file_path

    def read_all(self) -> list[dict[str, Any]]:
        if not os.path.exists(self._file_path):
            return []
        with open(self._file_path, "r", encoding="utf-8") as f:
            data = json.load(f)
        return data if isinstance(data, list) else []
    
    def write_all(self, data: list[dict[str, Any]]) -> None:
        os.makedirs(os.path.dirname(self._file_path), exist_ok=True)
        with open(self._file_path, "w", encoding="utf-8") as f:
            json.dump(data, f, ensure_ascii=False, indent=4, default=str)