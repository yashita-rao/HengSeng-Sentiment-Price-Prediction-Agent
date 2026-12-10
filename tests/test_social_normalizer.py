
import pandas as pd

from src.data.social_normalizer import normalize_social_records

from src.data.social_normalizer import process_social_records

def test_normalizes_social_record():
    records = [{
        "id": "post001",
        "content": "Tencent reports strong growth",
        "createdAt": "2026-12-10T10:00:00+08:00",
        "likeCount": 25,
        "shares": 5,
        "viewCount": 800,
        "author": {"followers": 1200}
    }]

    result = normalize_social_records(records, "0700.HK", "DEMO")

    assert len(result) == 1
    assert result.iloc[0]["text"] == "Tencent reports strong growth"
    assert result.iloc[0]["ticker"] == "0700.HK"
    assert result.iloc[0]["source"] == "DEMO"
    assert result.iloc[0]["timestamp"] == pd.Timestamp("2026-12-10T02:00:00Z")
    assert result.iloc[0]["likes"] == 25
    assert result.iloc[0]["author_followers"] == 1200


def test_missing_metrics_remain_unknown():
    records = [{
        "text": "Market outlook is uncertain",
        "timestamp": "2026-12-10T12:00:00Z"
    }]

    result = normalize_social_records(records, "0700.HK", "DEMO")

    assert pd.isna(result.iloc[0]["likes"])
    assert pd.isna(result.iloc[0]["reposts"])
    assert pd.isna(result.iloc[0]["views"])
    assert pd.isna(result.iloc[0]["author_followers"])


def test_invalid_records_are_skipped():
    records = [
        {"text": "Post without timestamp"},
        {"timestamp": "2026-12-10T10:00:00Z"},
        {"text": "Invalid date", "timestamp": "not-a-date"}
    ]

    result = normalize_social_records(records, "0700.HK", "DEMO")

    assert len(result) == 0

def test_complete_social_processing_pipeline():
    records = [{
        "text": "Tencent reports strong growth",
        "timestamp": "2026-12-10T10:00:00+08:00",
        "likes": 15
    }]

    result = process_social_records(records, "0700.HK", "DEMO")

    assert len(result) == 1
    assert result.iloc[0]["ticker"] == "0700.HK"
    assert result.iloc[0]["source"] == "DEMO"
    assert result.iloc[0]["timestamp"] == pd.Timestamp("2026-12-10T02:00:00Z")
    assert result.iloc[0]["likes"] == 15
    assert pd.isna(result.iloc[0]["author_followers"])