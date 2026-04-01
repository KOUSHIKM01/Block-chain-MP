from __future__ import annotations

from typing import Any, Dict, List, Optional

from pymongo.collection import Collection
from pymongo.database import Database


class BlocksRepository:
    """
    MongoDB persistence for blocks.

    Architecture rule: blockchain logic runs in memory. MongoDB is used only for:
    - initial load (reconstruct in-memory chain)
    - saving newly mined blocks (append-only)
    """

    def __init__(self, db: Database):
        self._col: Collection = db["blocks"]
        # Ensure stable ordering and basic uniqueness.
        #
        # Note: creating indexes requires a live MongoDB connection. We do it
        # lazily (and safely) so the app can still start and run purely in-memory
        # if MongoDB is temporarily unavailable.
        self._indexes_ready = False

    def ensure_indexes(self) -> None:
        if self._indexes_ready:
            return
        self._col.create_index("Height", unique=True)
        self._col.create_index("BlockHeader.blockHash", unique=True, sparse=True)
        self._indexes_ready = True

    def load_all_blocks(self) -> List[Dict[str, Any]]:
        self.ensure_indexes()
        blocks = list(self._col.find({}, {"_id": 0}).sort("Height", 1))
        return blocks

    def get_last_block(self) -> Optional[Dict[str, Any]]:
        self.ensure_indexes()
        doc = self._col.find_one({}, {"_id": 0}, sort=[("Height", -1)])
        return doc

    def insert_block(self, block: Dict[str, Any]) -> None:
        # Stored shape matches in-memory shape (minus Mongo _id field).
        self.ensure_indexes()
        self._col.insert_one(block)

