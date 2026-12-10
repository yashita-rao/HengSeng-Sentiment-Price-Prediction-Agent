
import pandas as pd

from src.features.build_features import build_price_features
from src.features.sentiment_features import (
    build_daily_sentiment,
    merge_sentiment_with_prices
)


def prepare_ml_dataset(price_data, sentiment_data):
    # 1. Generate price features and next-day target
    price_features = build_price_features(price_data)

    # 2. Aggregate sentiment by stock and exchange date
    daily_sentiment = build_daily_sentiment(sentiment_data)

    # 3. Merge sentiment with price data
    merged = merge_sentiment_with_prices(
        price_features,
        daily_sentiment
    )

    # 4. Remove rows without a next-day target
    merged = merged.dropna(subset=["next_return", "target_direction"])

    # 5. Sort data chronologically for each stock
    merged = merged.sort_values(
        ["ticker", "market_date"]
    ).reset_index(drop=True)

    return merged


if __name__ == "__main__":
    # DEMO DATA ONLY — not real social or news data.
    demo_sentiment = pd.DataFrame([
        {
            "ticker": "0700.HK",
            "source": "LIHKG",
            "timestamp": "2026-12-01T08:00:00Z",
            "sentiment_score": 0.8,
            "sentiment_label": "Positive"
        },
        {
            "ticker": "0700.HK",
            "source": "EXA",
            "timestamp": "2026-12-01T09:00:00Z",
            "sentiment_score": -0.4,
            "sentiment_label": "Negative"
        },
        {
            "ticker": "005930.KS",
            "source": "NAVER",
            "timestamp": "2026-12-01T04:00:00Z",
            "sentiment_score": 0.6,
            "sentiment_label": "Positive"
        }
    ])

    prices = pd.read_csv("data/processed/market_prices.csv")

    dataset = prepare_ml_dataset(prices, demo_sentiment)

    output_path = "data/processed/ml_dataset.csv"
    dataset.to_csv(output_path, index=False)

    print("Dataset created successfully!")
    print("Total rows:", len(dataset))
    print("Unique stocks:", dataset["ticker"].nunique())
    print("Missing values:")
    print(dataset.isna().sum().to_string())
    print("\nSaved to:", output_path)
