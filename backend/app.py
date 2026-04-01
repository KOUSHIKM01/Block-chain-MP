from __future__ import annotations

import os
import sys
from pathlib import Path

from flask import Flask

if __package__ is None:
    # Allows `python backend/app.py` to work without installing the package.
    repo_root = Path(__file__).resolve().parents[1]
    sys.path.insert(0, str(repo_root))

from backend.blockchain.state import NodeState  # noqa: E402
from backend.database.blocks_repository import BlocksRepository  # noqa: E402
from backend.database.db import create_mongo_client, get_database, load_mongo_config  # noqa: E402
from backend.database.users_repository import UsersRepository  # noqa: E402
from backend.routes.auth import create_auth_blueprint  # noqa: E402
from backend.routes.api import create_api_blueprint  # noqa: E402


def create_app() -> Flask:
    # Optional .env support for local development and Atlas credentials.
    # If python-dotenv isn't installed, we simply skip loading.
    try:
        from dotenv import load_dotenv  # type: ignore

        load_dotenv()
    except Exception:
        pass

    app = Flask(__name__)

    # Simple CORS for local static frontend (file:// or a different port)
    @app.after_request
    def add_cors_headers(resp):
        resp.headers["Access-Control-Allow-Origin"] = "*"
        resp.headers["Access-Control-Allow-Methods"] = "GET,POST,OPTIONS"
        resp.headers["Access-Control-Allow-Headers"] = "Content-Type"
        return resp

    mongo_cfg = load_mongo_config()
    blocks_repo = None
    users_repo = None
    initial_chain = []

    try:
        mongo_client = create_mongo_client(mongo_cfg.uri)
        db = get_database(mongo_client, mongo_cfg.database)
        blocks_repo = BlocksRepository(db)
        users_repo = UsersRepository(db)
        # Reconstruct in-memory chain on startup (MongoDB is persistence only).
        initial_chain = blocks_repo.load_all_blocks()
    except Exception as e:
        # If MongoDB is down, the node can still operate purely in memory.
        # Persistence resumes automatically when MongoDB becomes available.
        initial_chain = []

    state = NodeState(chain=initial_chain)
    app.register_blueprint(create_api_blueprint(state, blocks_repo=blocks_repo))
    if users_repo is not None:
        app.register_blueprint(create_auth_blueprint(users_repo))

    return app


if __name__ == "__main__":
    port = int(os.environ.get("PORT", "5000"))
    app = create_app()
    app.run(host="127.0.0.1", port=port, debug=True)

