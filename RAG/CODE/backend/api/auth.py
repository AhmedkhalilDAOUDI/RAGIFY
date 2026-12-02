"""Local accounts and opaque bearer sessions for the API."""

from dataclasses import dataclass
from datetime import datetime, timezone
import hashlib
import hmac
import re
import secrets
from threading import Lock
from typing import Protocol
from uuid import uuid4


_USERNAME = re.compile(r"[A-Za-z0-9_.-]{3,64}\Z")
_SCRYPT_N, _SCRYPT_R, _SCRYPT_P = 2**14, 8, 1


@dataclass(frozen=True)
class User:
    id: str
    username: str
    password_hash: str


class UserStore(Protocol):
    def create_user(self, username: str, password: str) -> User: ...
    def get_user_by_username(self, username: str) -> User | None: ...
    def get_user_by_id(self, user_id: str) -> User | None: ...
    def save_session(self, token_hash: str, user_id: str, expires_at: datetime) -> None: ...
    def get_session(self, token_hash: str) -> str | None: ...
    def delete_session(self, token_hash: str) -> None: ...


def validate_credentials(username: str, password: str) -> None:
    if not _USERNAME.fullmatch(username):
        raise ValueError("Username must be 3-64 letters, digits, dots, underscores, or hyphens.")
    if not 8 <= len(password) <= 128:
        raise ValueError("Password must be 8-128 characters.")


def hash_password(password: str) -> str:
    salt = secrets.token_bytes(16)
    digest = hashlib.scrypt(password.encode("utf-8"), salt=salt, n=_SCRYPT_N, r=_SCRYPT_R, p=_SCRYPT_P)
    return f"scrypt${_SCRYPT_N}${_SCRYPT_R}${_SCRYPT_P}${salt.hex()}${digest.hex()}"


def verify_password(password: str, stored: str) -> bool:
    try:
        algorithm, n, r, p, salt, expected = stored.split("$")
        if algorithm != "scrypt" or (int(n), int(r), int(p)) != (_SCRYPT_N, _SCRYPT_R, _SCRYPT_P):
            return False
        salt_bytes, expected_bytes = bytes.fromhex(salt), bytes.fromhex(expected)
        if len(salt_bytes) != 16 or len(expected_bytes) != 64:
            return False
        actual = hashlib.scrypt(password.encode("utf-8"), salt=salt_bytes, n=int(n), r=int(r), p=int(p))
        return hmac.compare_digest(actual, expected_bytes)
    except (TypeError, ValueError, OverflowError):
        return False


def authenticate(store: UserStore, username: str, password: str) -> User | None:
    if len(username) > 64 or not 8 <= len(password) <= 128:
        return None
    user = store.get_user_by_username(username) if _USERNAME.fullmatch(username) else None
    # Match the password check cost when the username is unknown.
    stored = user.password_hash if user else f"scrypt${_SCRYPT_N}${_SCRYPT_R}${_SCRYPT_P}${'00' * 16}${'00' * 64}"
    return user if verify_password(password, stored) else None


class InMemoryUserStore:
    """Process-local account storage for development and tests."""

    def __init__(self) -> None:
        self._users: dict[str, User] = {}
        self._users_by_id: dict[str, User] = {}
        self._sessions: dict[str, tuple[str, datetime]] = {}
        self._lock = Lock()

    def create_user(self, username: str, password: str) -> User:
        validate_credentials(username, password)
        key = username.casefold()
        password_hash = hash_password(password)
        with self._lock:
            if key in self._users:
                raise ValueError("Username is unavailable.")
            user = User(uuid4().hex, username, password_hash)
            self._users[key] = user
            self._users_by_id[user.id] = user
            return user

    def get_user_by_username(self, username: str) -> User | None:
        with self._lock:
            return self._users.get(username.casefold())

    def get_user_by_id(self, user_id: str) -> User | None:
        with self._lock:
            return self._users_by_id.get(user_id)

    def save_session(self, token_hash: str, user_id: str, expires_at: datetime) -> None:
        with self._lock:
            self._sessions[token_hash] = (user_id, expires_at)

    def get_session(self, token_hash: str) -> str | None:
        with self._lock:
            session = self._sessions.get(token_hash)
            if not session:
                return None
            user_id, expires_at = session
            if expires_at <= datetime.now(timezone.utc):
                del self._sessions[token_hash]
                return None
            return user_id

    def delete_session(self, token_hash: str) -> None:
        with self._lock:
            self._sessions.pop(token_hash, None)
