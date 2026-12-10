
import pandas as pd

from src.sentiment.pipeline import combine_sentiment_sources


def test_combines_social_and_news_sentiment():
    social = pd.DataFrame([{
        "ticker": "0700.HK",
        "source": "LIHKG",
        "text": "Tencent reports strong growth",
        "timestamp": "2026-12-10T10:00:00Z"
    }])

    news = pd.DataFrame([{
        "ticker": "0700.HK",
        "source": "EXA",
        "text": "Tencent faces weak demand and losses",
        "timestamp": "2026-12-10T11:00:00Z"
    }])

    result = combine_sentiment_sources(social, news)

    assert len(result) == 2
    assert set(result["source"]) == {"LIHKG", "EXA"}
    assert result.iloc[0]["sentiment_label"] == "Positive"
    assert result.iloc[1]["sentiment_label"] == "Negative"


def test_empty_sources_return_empty_dataframe():
    result = combine_sentiment_sources(
        pd.DataFrame(),
        pd.DataFrame()
    )

    assert len(result) == 0
    assert "sentiment_score" in result.columns


def test_combines_only_available_source():
    social = pd.DataFrame([{
        "ticker": "0700.HK",
        "source": "LIHKG",
        "text": "Tencent growth is strong",
        "timestamp": "2026-12-10T10:00:00Z"
    }])

    result = combine_sentiment_sources(social, None)

    assert len(result) == 1
    assert result.iloc[0]["source"] == "LIHKG"
