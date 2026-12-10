
import pytest

from src.data.platform_runner import collect_platform_data


def test_disabled_platform_cannot_run():
    with pytest.raises(PermissionError):
        collect_platform_data(
            platform="LIHKG",
            ticker="0700.HK",
            actor_input={}
        )


def test_unknown_platform_is_rejected():
    with pytest.raises(ValueError):
        collect_platform_data(
            platform="UNKNOWN",
            ticker="0700.HK",
            actor_input={}
        )

def test_enabled_platform_still_requires_execution_approval(monkeypatch):
    monkeypatch.setitem(
        __import__(
            "src.data.platform_runner",
            fromlist=["PLATFORM_CONFIG"]
        ).PLATFORM_CONFIG["LIHKG"],
        "enabled",
        True
    )

    with pytest.raises(PermissionError):
        collect_platform_data(
            platform="LIHKG",
            ticker="0700.HK",
            actor_input={},
            allow_run=False
        )
