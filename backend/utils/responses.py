from __future__ import annotations

from dataclasses import dataclass
from typing import Any, Dict, Optional, Tuple

from flask import Response, jsonify


@dataclass(frozen=True)
class ApiError(Exception):
    message: str
    status_code: int = 400
    details: Optional[Dict[str, Any]] = None


def ok(payload: Any, status_code: int = 200) -> Tuple[Response, int]:
    return jsonify({"ok": True, "data": payload}), status_code


def fail(message: str, status_code: int = 400, details: Optional[Dict[str, Any]] = None) -> Tuple[Response, int]:
    body: Dict[str, Any] = {"ok": False, "error": {"message": message}}
    if details:
        body["error"]["details"] = details
    return jsonify(body), status_code

