import os
from types import SimpleNamespace


os.environ.setdefault("SECRET_KEY", "test-secret")

from api import auth


def test_password_hash_roundtrip():
    plain = "super-secret"
    hashed = auth.get_password_hash(plain)

    assert hashed != plain
    assert auth.verify_password(plain, hashed) is True


def test_authenticate_user_returns_user_when_valid(monkeypatch):
    user = SimpleNamespace(hashed_password="ignored")

    monkeypatch.setattr(auth, "get_user", lambda session, email: user)
    monkeypatch.setattr(auth, "verify_password", lambda plain, hashed: True)

    assert auth.authenticate_user(session=None, email="a@b.com", password="pw") is user


def test_authenticate_user_returns_false_when_user_missing(monkeypatch):
    monkeypatch.setattr(auth, "get_user", lambda session, email: None)

    assert auth.authenticate_user(session=None, email="a@b.com", password="pw") is False


def test_authenticate_user_returns_false_when_password_invalid(monkeypatch):
    user = SimpleNamespace(hashed_password="ignored")

    monkeypatch.setattr(auth, "get_user", lambda session, email: user)
    monkeypatch.setattr(auth, "verify_password", lambda plain, hashed: False)

    assert auth.authenticate_user(session=None, email="a@b.com", password="pw") is False
