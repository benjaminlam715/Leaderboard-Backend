import pytest
import redis

from data import leaderboard


def test_retry_cache_operation_retries_then_succeeds(monkeypatch):
    attempts = {"count": 0}

    def flaky_operation(arg):
        attempts["count"] += 1
        if attempts["count"] < 3:
            raise redis.RedisError("temporary")

    monkeypatch.setattr(leaderboard.time, "sleep", lambda *_: None)

    leaderboard.retry_cache_operation(flaky_operation, "value", retries=3, delay=0)

    assert attempts["count"] == 3


def test_retry_cache_operation_raises_after_last_retry(monkeypatch):
    def always_fail(arg):
        raise redis.RedisError("still broken")

    monkeypatch.setattr(leaderboard.time, "sleep", lambda *_: None)

    with pytest.raises(redis.RedisError):
        leaderboard.retry_cache_operation(always_fail, "value", retries=2, delay=0)
