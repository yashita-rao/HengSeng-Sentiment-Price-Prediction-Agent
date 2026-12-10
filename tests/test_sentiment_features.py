
import pandas as pd
import pytest

from src.features.sentiment_features import (
    build_daily_sentiment,
    merge_sentiment_with_prices
)


def test_timezone_conversion():
    data = pd.DataFrame([
        {
            "ticker": "0700.HK",
            "source": "LIHKG",
            "timestamp": "2026-12-01T16:30:00Z",
            "sentiment_score": 0.8,
            "sentiment_label": "Positive"
        },
        {
            "ticker": "005930.KS",
            "source": "NAVER",
            "timestamp": "2026-12-01T16:30:00Z",
            "sentiment_score": -0.5,
            "sentiment_label": "Negative"
        }
    ])

    result = build_daily_sentiment(data)

    assert result.loc[result["ticker"] == "0700.HK", "market_date"].iloc[0] == "2026-12-02"
    assert result.loc[result["ticker"] == "005930.KS", "market_date"].iloc[0] == "2026-12-02"


def test_daily_sentiment_aggregation():
    data = pd.DataFrame([
        {
            "ticker": "0700.HK",
            "source": "LIHKG",
            "timestamp": "2026-12-01T08:00:00Z",
            "sentiment_score": 0.8,
            "sentiment_label": "Positive"
        },
        {
            "ticker": "0700.HK",
            "source": "LIHKG",
            "timestamp": "2026-12-01T09:00:00Z",
            "sentiment_score": -0.4,
            "sentiment_label": "Negative"
        }
    ])

    result = build_daily_sentiment(data)

    assert len(result) == 1
    assert result.iloc[0]["mention_count"] == 2
    assert result.iloc[0]["average_sentiment"] == pytest.approx(0.2)
    assert result.iloc[0]["positive_mentions"] == 1
    assert result.iloc[0]["negative_mentions"] == 1


def test_merge_preserves_prices_and_missing_sentiment():
    prices = pd.DataFrame([
        {
            "ticker": "0700.HK",
            "market_date": "2026-12-01",
            "close": 400
        },
        {
            "ticker": "0700.HK",
            "market_date": "2026-12-02",
            "close": 410
        }
    ])

    sentiment = pd.DataFrame([
        {
            "ticker": "0700.HK",
            "market_date": "2026-12-01",
            "source": "LIHKG",
            "mention_count": 2,
            "average_sentiment": 0.5,
            "positive_mentions": 2,
            "negative_mentions": 0,
            "neutral_mentions": 0
        }
    ])

    result = merge_sentiment_with_prices(prices, sentiment)

    assert len(result) == 2
    assert result.loc[0, "mention_count_lihkg"] == 2
    assert result.loc[1, "mention_count_lihkg"] == 0
    assert pd.isna(result.loc[1, "average_sentiment_lihkg"])


def test_sentiment_on_non_trading_date_is_excluded():
    prices = pd.DataFrame([
        {
            "ticker": "0700.HK",
            "market_date": "2026-12-01",
            "close": 400
        }
    ])

    sentiment = pd.DataFrame([
        {
            "ticker": "0700.HK",
            "market_date": "2026-12-02",
            "source": "LIHKG",
            "mention_count": 1,
            "average_sentiment": 0.8,
            "positive_mentions": 1,
            "negative_mentions": 0,
            "neutral_mentions": 0
        }
    ])

    result = merge_sentiment_with_prices(prices, sentiment)

    assert len(result) == 1
    assert "mention_count_lihkg" not in result.columns
