
import pytest

from src.data import usage_limiter


def test_request_reservation_and_quota(tmp_path, monkeypatch):
    monkeypatch.setattr(
        usage_limiter,
        "USAGE_FILE",
        tmp_path / "test_usage.json"
    )

    service = "LOCAL_TEST"

    first = usage_limiter.reserve_request(service, 1)

    assert first["used"] == 1
    assert first["remaining"] == 0

    with pytest.raises(usage_limiter.QuotaExceededError):
        usage_limiter.reserve_request(service, 1)


def test_usage_is_persisted(tmp_path, monkeypatch):
    monkeypatch.setattr(
        usage_limiter,
        "USAGE_FILE",
        tmp_path / "test_usage.json"
    )

    usage_limiter.reserve_request("LOCAL_TEST", 2)

    usage = usage_limiter.get_usage("LOCAL_TEST", 2)

    assert usage["used"] == 1
    assert usage["remaining"] == 1
