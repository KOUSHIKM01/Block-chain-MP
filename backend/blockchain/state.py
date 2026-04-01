from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any, Dict, List

from Blockchain.Backend.core.Tx import Tx


@dataclass
class NodeState:
    """
    In-memory node state shared by API endpoints.

    - utxos: a map of tx_id -> Tx object (unspent transaction outputs are derived from these txs)
    - mempool: a map of tx_id -> Tx object (pending transactions waiting to be mined)
    """

    # Blockchain ledger in memory (source of truth for node logic).
    chain: List[Dict[str, Any]] = field(default_factory=list)

    # Transaction state is also kept in memory for speed.
    utxos: Dict[str, Tx] = field(default_factory=dict)
    mempool: Dict[str, Tx] = field(default_factory=dict)

