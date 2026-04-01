from __future__ import annotations

import os
from dataclasses import dataclass
from typing import Optional

from pymongo import MongoClient
from pymongo.database import Database


@dataclass(frozen=True)
class MongoConfig:
    uri: str
    database: str


def load_mongo_config() -> MongoConfig:
    return MongoConfig(
        uri=os.environ.get("MONGODB_URI", "mongodb://127.0.0.1:27017"),
        database=os.environ.get("MONGODB_DB", "pychain"),
    )


def create_mongo_client(uri: str) -> MongoClient:
    # Keep it simple: one client per process; pymongo manages pooling.
    return MongoClient(uri)


def get_database(client: MongoClient, name: str) -> Database:
    return client[name]

