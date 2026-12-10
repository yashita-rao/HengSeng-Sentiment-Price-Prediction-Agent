
import pandas as pd

REQUIRED_COLUMNS = [
    "ticker",
    "source",
    "text",
    "timestamp",
    "likes",
    "reposts",
    "views",
    "author_followers",
]


def validate_sentiment_data(data):
    missing = [
        column for column in REQUIRED_COLUMNS
        if column not in data.columns
    ]

    if missing:
        raise ValueError(f"Missing columns: {missing}")

    data = data.copy()

    data["timestamp"] = pd.to_datetime(
        data["timestamp"],
        utc=True,
        errors="coerce"
    )

    if data["timestamp"].isna().any():
        raise ValueError("Some timestamps are invalid.")

    data["text"] = data["text"].fillna("").astype(str)

    numeric_columns = [
        "likes",
        "reposts",
        "views",
        "author_followers"
    ]

    for column in numeric_columns:
        data[column] = pd.to_numeric(
            data[column],
            errors="coerce"
        )

    return data
