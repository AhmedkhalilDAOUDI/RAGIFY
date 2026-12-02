"""Neo4j account/session store against a running Neo4j (skipped when unavailable). Test* labels, cleaned up."""
from datetime import datetime, timedelta, timezone
import uuid

import pytest

from tests.test_store_integration import _store

pytest.importorskip("neo4j")
from backend.api.auth import authenticate  # noqa: E402
from backend.users_neo4j import Neo4jUserStore  # noqa: E402


@pytest.fixture
def users():
    s = _store()
    u = Neo4jUserStore(s)
    u.ensure_schema()
    yield u
    s._run("MATCH (n) WHERE n:TestUser OR n:TestSession DETACH DELETE n")
    s.close()


def test_users_persist_and_are_unique_case_insensitively(users):
    name = f"user{uuid.uuid4().hex[:8]}"
    created = users.create_user(name, "correct horse")
    assert users.get_user_by_username(name.upper()) == created == users.get_user_by_id(created.id)
    assert authenticate(users, name, "correct horse") == created and authenticate(users, name, "wrong pass") is None
    with pytest.raises(ValueError, match="unavailable"):
        users.create_user(name.upper(), "another password")
    assert users.s._run("MATCH (u:TestUser {id: $id}) RETURN u.password_hash AS h", id=created.id)[0]["h"].startswith("scrypt$")


def test_sessions_expire_and_delete(users):
    now = datetime.now(timezone.utc)
    users.save_session("live", "u1", now + timedelta(hours=1))
    users.save_session("old", "u1", now - timedelta(seconds=1))
    assert users.get_session("live") == "u1" and users.get_session("old") is None
    assert not users.s._run("MATCH (s:TestSession {token_hash: 'old'}) RETURN s")
    users.delete_session("live")
    assert users.get_session("live") is None


def test_purge_removes_only_expired_sessions(users):
    now = datetime.now(timezone.utc)
    users.save_session("keep", "u2", now + timedelta(hours=1))
    users.save_session("gone", "u2", now - timedelta(minutes=1))
    assert users.purge_expired_sessions() >= 1
    assert users.get_session("keep") == "u2"
    assert not users.s._run("MATCH (s:TestSession {token_hash: 'gone'}) RETURN s")
