"""Persistent accounts and sessions in Neo4j (implements backend.api.auth.UserStore)."""

from datetime import datetime, timezone
from uuid import uuid4

from neo4j.exceptions import ConstraintError

from backend.api.auth import User, hash_password, validate_credentials
from retrieval.store import Neo4jStore


class Neo4jUserStore:
    def __init__(self, store: Neo4jStore):
        self.s = store
        base = store.chunk.removesuffix("Chunk")
        self.user, self.session = f"{base}User", f"{base}Session"

    def ensure_schema(self) -> None:
        self.s._run(f"CREATE CONSTRAINT {self.user.lower()}_name IF NOT EXISTS FOR (u:{self.user}) REQUIRE u.username_cf IS UNIQUE")
        self.s._run(f"CREATE CONSTRAINT {self.user.lower()}_id IF NOT EXISTS FOR (u:{self.user}) REQUIRE u.id IS UNIQUE")
        self.s._run(f"CREATE CONSTRAINT {self.session.lower()}_hash IF NOT EXISTS FOR (s:{self.session}) REQUIRE s.token_hash IS UNIQUE")

    def create_user(self, username: str, password: str) -> User:
        validate_credentials(username, password)
        user = User(uuid4().hex, username, hash_password(password))
        try:
            self.s._run(f"CREATE (:{self.user} {{id: $id, username: $u, username_cf: $cf, password_hash: $h, created_at: $t}})",
                        id=user.id, u=username, cf=username.casefold(), h=user.password_hash, t=_now().isoformat())
        except ConstraintError:
            raise ValueError("Username is unavailable.") from None
        return user

    def _user(self, where: str, **params) -> User | None:
        r = self.s._run(f"MATCH (u:{self.user}) WHERE {where} RETURN u.id AS id, u.username AS username, "
                        f"u.password_hash AS password_hash", **params)
        return User(r[0]["id"], r[0]["username"], r[0]["password_hash"]) if r else None

    def get_user_by_username(self, username: str) -> User | None:
        return self._user("u.username_cf = $cf", cf=username.casefold())

    def get_user_by_id(self, user_id: str) -> User | None:
        return self._user("u.id = $id", id=user_id)

    def save_session(self, token_hash: str, user_id: str, expires_at: datetime) -> None:
        self.s._run(f"CREATE (:{self.session} {{token_hash: $h, user_id: $u, expires_at: $e}})",
                    h=token_hash, u=user_id, e=expires_at)

    def get_session(self, token_hash: str) -> str | None:
        r = self.s._run(f"MATCH (s:{self.session} {{token_hash: $h}}) RETURN s.user_id AS u, s.expires_at <= $now AS expired",
                        h=token_hash, now=_now())
        if not r:
            return None
        if r[0]["expired"]:
            self.delete_session(token_hash)
            return None
        return r[0]["u"]

    def purge_expired_sessions(self) -> int:
        """Housekeeping, run separately (e.g. at startup), not on every request."""
        return self.s._run(f"MATCH (s:{self.session}) WHERE s.expires_at <= $now DELETE s RETURN count(s) AS n",
                           now=_now())[0]["n"]

    def delete_session(self, token_hash: str) -> None:
        self.s._run(f"MATCH (s:{self.session} {{token_hash: $h}}) DELETE s", h=token_hash)


def _now() -> datetime:
    return datetime.now(timezone.utc)
