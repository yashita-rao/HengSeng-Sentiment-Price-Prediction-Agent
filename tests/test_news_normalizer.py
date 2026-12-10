
import pandas as pd

from src.data.news_normalizer import normalize_news_records


def test_normalizes_news_record():
    records = [{
        "title": "Tencent reports strong growth",
        "text": "The company reported increased profits.",
        "publishedDate": "2026-12-10T10:00:00+08:00",
        "url": "https://example.com/demo",
        "author": "Demo Author"
    }]

    result = normalize_news_records(records, "0700.HK")

    assert len(result) == 1
    assert result.iloc[0]["ticker"] == "0700.HK"
    assert result.iloc[0]["source"] == "EXA"
    assert "strong growth" in result.iloc[0]["text"]
    assert result.iloc[0]["timestamp"] == pd.Timestamp(
        "2026-12-10T02:00:00Z"
    )


def test_missing_news_text_is_skipped():
    records = [{
        "title": "",
        "text": "",
        "publishedDate": "2026-12-10T10:00:00Z"
    }]

    result = normalize_news_records(records, "0700.HK")

    assert len(result) == 0


def test_invalid_news_date_is_skipped():
    records = [{
        "title": "Tencent news",
        "text": "Strong growth reported.",
        "publishedDate": "invalid-date"
    }]

    result = normalize_news_records(records, "0700.HK")

    assert len(result) == 0
