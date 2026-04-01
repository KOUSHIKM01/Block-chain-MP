from __future__ import annotations

from flask import Blueprint, request
from pymongo.errors import DuplicateKeyError

import bcrypt

from backend.database.users_repository import UsersRepository
from backend.utils.responses import fail, ok


def create_auth_blueprint(users_repo: UsersRepository) -> Blueprint:
    bp = Blueprint("auth", __name__, url_prefix="/api")

    @bp.post("/register")
    def register():
        body = request.get_json(silent=True) or {}
        username = (body.get("username") or "").strip()
        email = (body.get("email") or "").strip().lower()
        password = body.get("password") or ""

        if not username or not email or not password:
            return fail("username, email, and password are required.", 400)

        try:
            password_bytes = password.encode("utf-8")
            hashed = bcrypt.hashpw(password_bytes, bcrypt.gensalt()).decode("utf-8")
            user = users_repo.insert_user(username=username, email=email, password_hash=hashed)
            return ok({"user": user}, status_code=201)
        except DuplicateKeyError:
            return fail("Email already registered.", 409)
        except Exception as e:
            return fail("Registration failed.", 500, {"reason": str(e)})

    @bp.post("/login")
    def login():
        body = request.get_json(silent=True) or {}
        email = (body.get("email") or "").strip().lower()
        password = body.get("password") or ""

        if not email or not password:
            return fail("email and password are required.", 400)

        try:
            user_doc = users_repo.find_by_email(email)
            if not user_doc:
                return fail("Invalid email or password.", 401)

            stored_hash = (user_doc.get("password") or "").encode("utf-8")
            if not bcrypt.checkpw(password.encode("utf-8"), stored_hash):
                return fail("Invalid email or password.", 401)

            user = {k: v for k, v in user_doc.items() if k != "password"}
            return ok({"user": user})
        except Exception as e:
            return fail("Login failed.", 500, {"reason": str(e)})

    return bp

