from __future__ import annotations

from typing import Any, Dict, List, Optional

from Blockchain.Backend.core.blockchain import Blockchain

from backend.database.blocks_repository import BlocksRepository


class InMemoryBlockchain(Blockchain):
    """
    Adapter over the original `Blockchain` class.

    - Keeps the chain as an in-memory Python list (source of truth for logic).
    - Uses MongoDB only as persistence (initial load + save newly mined blocks).

    Important: We DO NOT query the database during mining/validation operations.
    """

    def __init__(
        self,
        utxos,
        mempool,
        blocks_repo: BlocksRepository | None,
        chain: List[Dict[str, Any]],
    ):
        super().__init__(utxos, mempool)
        self._blocks_repo = blocks_repo
        self.chain = chain

    def fetch_last_block(self) -> Optional[Dict[str, Any]]:
        return self.chain[-1] if self.chain else None

    def write_on_disk(self, block_items: List[Dict[str, Any]]) -> None:
        # Original code calls write_on_disk([block_dict]).
        for block in block_items:
            self.chain.append(block)
            if self._blocks_repo is not None:
                self._blocks_repo.insert_block(block)

