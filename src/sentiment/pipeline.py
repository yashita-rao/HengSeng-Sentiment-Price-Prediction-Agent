
import pandas as pd

from src.sentiment.scorer import analyze_sentiment


REQUIRED_COLUMNS = [
    "ticker",
    "source",
    "text",
    "timestamp"
]


def combine_sentiment_sources(social_data, news_data):
    datasets = []

    for data in [social_data, news_data]:
        if data is None or data.empty:
            continue

        missing = [
            column for column in REQUIRED_COLUMNS
            if column not in data.columns
        ]

        if missing:
            raise ValueError(f"Missing columns: {missing}")

        datasets.append(data[REQUIRED_COLUMNS].copy())

    if not datasets:
        return pd.DataFrame(
            columns=REQUIRED_COLUMNS + [
                "sentiment_score",
                "sentiment_label",
                "positive_count",
                "negative_count"
            ]
        )

    combined = pd.concat(datasets, ignore_index=True)

    combined["timestamp"] = pd.to_datetime(
        combined["timestamp"],
        utc=True,
        errors="coerce"
    )

    combined = combined.dropna(subset=["timestamp"])

    results = combined["text"].apply(analyze_sentiment)

    combined["sentiment_score"] = results.apply(
        lambda result: result["score"]
    )

    combined["sentiment_label"] = results.apply(
        lambda result: result["label"]
    )

    combined["positive_count"] = results.apply(
        lambda result: result["positive_count"]
    )

    combined["negative_count"] = results.apply(
        lambda result: result["negative_count"]
    )

    return combined
