from __future__ import annotations

from typing import Any, Dict, List, Optional

from backend.blockchain.state import NodeState
from backend.blockchain.in_memory_chain import InMemoryBlockchain
from backend.database.blocks_repository import BlocksRepository


class BlockchainService:
    """
    Thin service layer around the existing educational blockchain implementation.

    We keep the original mining / tx validation logic intact, but expose it in a
    controllable way for the web API (mine a single block on demand).
    """

    def __init__(self, state: NodeState, blocks_repo: BlocksRepository | None):
        self._state = state
        self._blocks_repo = blocks_repo
        self._core = InMemoryBlockchain(
            self._state.utxos,
            self._state.mempool,
            blocks_repo=self._blocks_repo,
            chain=self._state.chain,
        )

    def get_chain(self) -> List[Dict[str, Any]]:
        return self._state.chain

    def get_last_block(self) -> Optional[Dict[str, Any]]:
        return self._core.fetch_last_block()

    def ensure_genesis(self) -> None:
        if self.get_last_block() is None:
            self._core.GenesisBlock()

    def mine_next_block(self) -> Dict[str, Any]:
        self.ensure_genesis()
        last = self.get_last_block()
        assert last is not None

        height = last["Height"] + 1
        prev_hash = last["BlockHeader"]["blockHash"]
        self._core.addBlock(height, prev_hash)

        mined = self.get_last_block()
        assert mined is not None
        return mined

