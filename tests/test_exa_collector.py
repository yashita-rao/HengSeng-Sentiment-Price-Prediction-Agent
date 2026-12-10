
import pytest

from src.data.exa_collector import search_exa


def test_exa_search_disabled_by_default():
    with pytest.raises(PermissionError):
        search_exa("Tencent financial news")


def test_exa_search_requires_explicit_approval():
    with pytest.raises(PermissionError):
        search_exa(
            "Tencent financial news",
            allow_run=False
        )
