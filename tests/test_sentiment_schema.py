
import pandas as pd
from src.sentiment.schema import validate_sentiment_data


def test_valid_sentiment_data():
    sample = pd.DataFrame([{
        "ticker": "0700.HK",
        "source": "LIHKG",
        "text": "Tencent earnings look strong",
        "timestamp": "2026-12-10T10:00:00Z",
        "likes": 10,
        "reposts": 2,
        "views": 500,
        "author_followers": 100,
    }])

    result = validate_sentiment_data(sample)

    assert len(result) == 1
    assert result["ticker"].iloc[0] == "0700.HK"
    assert str(result["timestamp"].dtype) == "datetime64[ns, UTC]"
