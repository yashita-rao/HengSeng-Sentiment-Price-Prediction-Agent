
import pytest

from src.data.apify_collector import collect_from_apify


def test_apify_execution_is_disabled_by_default():
    with pytest.raises(PermissionError):
        collect_from_apify(
            actor_id="example~test-actor",
            actor_input={"search": "Tencent"}
        )


def test_apify_execution_requires_explicit_approval():
    with pytest.raises(PermissionError):
        collect_from_apify(
            actor_id="example~test-actor",
            actor_input={},
            allow_run=False
        )
