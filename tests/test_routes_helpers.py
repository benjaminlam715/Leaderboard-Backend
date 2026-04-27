import os
from types import SimpleNamespace

import pytest
from fastapi import HTTPException


os.environ.setdefault("SECRET_KEY", "test-secret")

from api import routes


class FakeSession:
    def __init__(self, data_obj):
        self._data_obj = data_obj

    def get(self, model, item_id):
        return self._data_obj


def test_check_user_allows_same_user():
    routes.check_user(current_user=10, user_id=10)


def test_check_user_rejects_different_user():
    with pytest.raises(HTTPException) as exc:
        routes.check_user(current_user=10, user_id=11)

    assert exc.value.status_code == 401


def test_read_db_value_returns_cached_value():
    called = {"cache_add": 0}

    def operation(item_id):
        return "cached-name"

    def cache_add(data, item_id):
        called["cache_add"] += 1

    value = routes.read_db_value(
        operation=operation,
        cache_add=cache_add,
        session=FakeSession(SimpleNamespace(name="db-name")),
        id=1,
        model=SimpleNamespace,
        attribute="name",
    )

    assert value == "cached-name"
    assert called["cache_add"] == 0


def test_read_db_value_falls_back_to_db_on_cache_miss():
    called = {"cache_add": 0}

    def operation(item_id):
        return None

    def cache_add(data, item_id):
        called["cache_add"] += 1

    value = routes.read_db_value(
        operation=operation,
        cache_add=cache_add,
        session=FakeSession(SimpleNamespace(name="db-name")),
        id=1,
        model=SimpleNamespace,
        attribute="name",
    )

    assert value == "db-name"
    assert called["cache_add"] == 1


def test_read_db_value_raises_when_not_found_anywhere():
    def operation(item_id):
        return None

    with pytest.raises(HTTPException) as exc:
        routes.read_db_value(
            operation=operation,
            cache_add=lambda data, item_id: None,
            session=FakeSession(None),
            id=1,
            model=SimpleNamespace,
            attribute="name",
        )

    assert exc.value.status_code == 500
