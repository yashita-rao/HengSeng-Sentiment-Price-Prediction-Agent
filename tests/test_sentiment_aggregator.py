
import pandas as pd

from src.sentiment.aggregator import aggregate_sentiment


def test_aggregates_sentiment_by_source_and_ticker():
    data = pd.DataFrame([
        {
            "ticker": "0700.HK",
            "source": "LIHKG",
            "sentiment_score": 1.0,
            "sentiment_label": "Positive"
        },
        {
            "ticker": "0700.HK",
            "source": "LIHKG",
            "sentiment_score": -1.0,
            "sentiment_label": "Negative"
        },
        {
            "ticker": "0700.HK",
            "source": "EXA",
            "sentiment_score": 1.0,
            "sentiment_label": "Positive"
        }
    ])

    result = aggregate_sentiment(data)

    social = result[result["source"] == "LIHKG"].iloc[0]
    news = result[result["source"] == "EXA"].iloc[0]
    overall = result[result["source"] == "ALL"].iloc[0]

    assert social["total_mentions"] == 2
    assert social["positive_mentions"] == 1
    assert social["negative_mentions"] == 1

    assert news["overall_sentiment"] == "Positive"
    assert overall["total_mentions"] == 3
    assert overall["average_sentiment"] == 0.333


def test_empty_data_returns_empty_summary():
    result = aggregate_sentiment(pd.DataFrame())

    assert len(result) == 0
    assert "overall_sentiment" in result.columns


def test_missing_required_column_raises_error():
    data = pd.DataFrame([{
        "ticker": "0700.HK",
        "source": "EXA"
    }])

    try:
        aggregate_sentiment(data)
        assert False, "Expected ValueError"
    except ValueError as error:
        assert "Missing columns" in str(error)
