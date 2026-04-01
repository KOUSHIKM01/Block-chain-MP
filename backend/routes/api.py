from __future__ import annotations

from flask import Blueprint, request

from Blockchain.client.sendBTC import SendBTC
from Blockchain.Backend.core.Tx import Tx

from backend.blockchain.service import BlockchainService
from backend.blockchain.state import NodeState
from backend.database.blocks_repository import BlocksRepository
from backend.utils.responses import ApiError, fail, ok


def create_api_blueprint(state: NodeState, blocks_repo: BlocksRepository) -> Blueprint:
    bp = Blueprint("api", __name__, url_prefix="/api")
    chain = BlockchainService(state, blocks_repo=blocks_repo)

    @bp.get("/health")
    def health():
        return ok({"status": "up"})

    @bp.get("/chain")
    def get_chain():
        chain.ensure_genesis()
        return ok({"blocks": chain.get_chain()})

    @bp.get("/mempool")
    def get_mempool():
        return ok({"tx_ids": list(state.mempool.keys()), "count": len(state.mempool)})

    @bp.post("/mine")
    def mine():
        mined = chain.mine_next_block()
        return ok({"mined": mined}, status_code=201)

    @bp.post("/transactions")
    def create_transaction():
        # Ensure we have a genesis block/coinbase state before attempting to spend.
        # This avoids confusing errors when users create a tx before ever loading/mining.
        chain.ensure_genesis()

        body = request.get_json(silent=True) or {}
        from_addr = (body.get("fromAddress") or "").strip()
        to_addr = (body.get("toAddress") or "").strip()
        amount = body.get("amount")

        if not from_addr or not to_addr:
            return fail("Both fromAddress and toAddress are required.", 400)
        if amount is None:
            return fail("amount is required.", 400)
        try:
            amount_int = int(amount)
        except Exception:
            return fail("amount must be an integer (BTC).", 400)
        if amount_int <= 0:
            return fail("amount must be > 0.", 400)

        try:
            sender = SendBTC(from_addr, to_addr, amount_int, state.utxos)
            tx_obj = sender.prepareTransaction()
            if not tx_obj:
                raise ApiError("Invalid transaction (insufficient balance or inputs not found).", 400)

            # Verify signatures against the sender's scriptPubKey
            script_pubkey = sender.scriptPubKey(from_addr)
            if isinstance(tx_obj, Tx):
                for i, _tx_in in enumerate(tx_obj.tx_ins):
                    if not tx_obj.verify_input(i, script_pubkey):
                        raise ApiError("Signature verification failed for one or more inputs.", 400)

            state.mempool[tx_obj.TxId] = tx_obj
            return ok({"txId": tx_obj.TxId}, status_code=201)
        except ApiError as e:
            return fail(e.message, e.status_code, e.details)
        except ValueError as e:
            return fail(str(e), 400)
        except Exception as e:
            return fail("Failed to create transaction.", 500, {"reason": str(e)})

    return bp

