from __future__ import annotations

from datetime import datetime, timezone
from typing import Any, Dict, Optional

from pymongo.collection import Collection
from pymongo.database import Database


class UsersRepository:
    def __init__(self, db: Database):
        self._col: Collection = db["users"]
        self._indexes_ready = False

    def ensure_indexes(self) -> None:
        if self._indexes_ready:
            return
        self._col.create_index("email", unique=True)
        self._indexes_ready = True

    def find_by_email(self, email: str) -> Optional[Dict[str, Any]]:
        self.ensure_indexes()
        return self._col.find_one({"email": email}, {"_id": 0})

    def insert_user(self, username: str, email: str, password_hash: str) -> Dict[str, Any]:
        self.ensure_indexes()
        doc: Dict[str, Any] = {
            "username": username,
            "email": email,
            "password": password_hash,
            "created_at": datetime.now(timezone.utc).isoformat(),
        }
        self._col.insert_one(doc)
        return {k: v for k, v in doc.items() if k != "password"}

