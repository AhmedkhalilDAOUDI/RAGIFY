"""Account and session properties at the API trust boundary."""

from datetime import datetime, timedelta, timezone
import hashlib
import secrets

import pytest

from backend.api.auth import InMemoryUserStore, authenticate, hash_password, validate_credentials, verify_password


def test_password_hash_uses_random_salt_and_verified_parameters():
    first = hash_password("correct horse battery")
    second = hash_password("correct horse battery")
    assert first != second
    assert first.startswith("scrypt$16384$8$1$")
    assert verify_password("correct horse battery", first)
    assert not verify_password("wrong password", first)
    assert not verify_password("correct horse battery", first.replace("$16384$", "$2$"))
    assert not verify_password("correct horse battery", "broken")


def test_accounts_have_stable_ids_and_case_insensitive_unique_names():
    store = InMemoryUserStore()
    user = store.create_user("Alice", "a strong password")
    assert user.id != user.username
    assert store.get_user_by_username("alice") == user
    assert store.get_user_by_id(user.id) == user
    assert authenticate(store, "ALICE", "a strong password") == user
    assert authenticate(store, "Alice", "incorrect") is None
    assert authenticate(store, "nobody", "a strong password") is None
    with pytest.raises(ValueError, match="unavailable"):
        store.create_user("ALICE", "another strong password")


def test_credential_length_limits():
    for username, password in (("ab", "a strong password"), ("a" * 65, "a strong password"),
                               ("valid", "short"), ("valid", "a" * 129)):
        with pytest.raises(ValueError):
            validate_credentials(username, password)


def test_only_token_hash_is_stored_and_expiry_is_enforced():
    store = InMemoryUserStore()
    user = store.create_user("alice", "a strong password")
    token = secrets.token_urlsafe(32)
    token_hash = hashlib.sha256(token.encode()).hexdigest()
    store.save_session(token_hash, user.id, datetime.now(timezone.utc) + timedelta(hours=12))
    assert store.get_session(token_hash) == user.id
    assert store.get_session(token) is None
    assert token not in repr(store._sessions)
    store.delete_session(token_hash)
    assert store.get_session(token_hash) is None
    store.save_session(token_hash, user.id, datetime.now(timezone.utc) - timedelta(seconds=1))
    assert store.get_session(token_hash) is None
    assert token_hash not in store._sessions
