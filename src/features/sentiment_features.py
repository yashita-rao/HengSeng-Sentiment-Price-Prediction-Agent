
import pandas as pd


EXCHANGE_TIMEZONES = {
    "Hong Kong": "Asia/Hong_Kong",
    "South Korea": "Asia/Seoul"
}


def build_daily_sentiment(sentiment_data):
    required = [
        "ticker", "source", "timestamp",
        "sentiment_score", "sentiment_label"
    ]

    missing = [col for col in required if col not in sentiment_data.columns]
    if missing:
        raise ValueError(f"Missing columns: {missing}")

    df = sentiment_data.copy()
    df["timestamp"] = pd.to_datetime(
        df["timestamp"], utc=True, errors="coerce"
    )
    df = df.dropna(subset=["timestamp"])

    # Convert UTC timestamps into each exchange's local date.
    ticker_exchange = {
        "0700.HK": "Hong Kong",
        "9988.HK": "Hong Kong",
        "0005.HK": "Hong Kong",
        "1299.HK": "Hong Kong",
        "3690.HK": "Hong Kong",
        "005930.KS": "South Korea",
        "000660.KS": "South Korea",
        "035420.KS": "South Korea",
        "035720.KS": "South Korea",
        "005380.KS": "South Korea"
    }

    df["market_date"] = df.apply(
        lambda row: row["timestamp"]
        .tz_convert(EXCHANGE_TIMEZONES[ticker_exchange[row["ticker"]]])
        .strftime("%Y-%m-%d"),
        axis=1
    )

    df["sentiment_score"] = pd.to_numeric(
        df["sentiment_score"], errors="coerce"
    )

    daily = (
        df.groupby(["ticker", "market_date", "source"])
        .agg(
            mention_count=("ticker", "size"),
            average_sentiment=("sentiment_score", "mean"),
            positive_mentions=("sentiment_label",
                               lambda x: (x == "Positive").sum()),
            negative_mentions=("sentiment_label",
                               lambda x: (x == "Negative").sum()),
            neutral_mentions=("sentiment_label",
                              lambda x: (x == "Neutral").sum())
        )
        .reset_index()
    )

    return daily


def merge_sentiment_with_prices(price_data, daily_sentiment):
    prices = price_data.copy()
    prices["market_date"] = pd.to_datetime(
        prices["market_date"]
    ).dt.strftime("%Y-%m-%d")

    if daily_sentiment.empty:
        return prices

    sentiment = daily_sentiment.copy()

    valid_dates = prices[["ticker", "market_date"]].drop_duplicates()
    sentiment = sentiment.merge(
        valid_dates,
        on=["ticker", "market_date"],
        how="inner"
    )

    sentiment = sentiment.pivot_table(
        index=["ticker", "market_date"],
        columns="source",
        values=[
            "mention_count",
            "average_sentiment",
            "positive_mentions",
            "negative_mentions",
            "neutral_mentions"
        ],
        aggfunc="sum"
    )

    sentiment.columns = [
        f"{metric}_{source}".lower()
        for metric, source in sentiment.columns
    ]
    sentiment = sentiment.reset_index()

    merged = prices.merge(
        sentiment,
        on=["ticker", "market_date"],
        how="left"
    )

    # Missing mention counts mean zero observed posts.
    # Missing average sentiment stays NaN: it is not neutral sentiment.
    count_columns = [
        col for col in merged.columns
        if any(name in col for name in [
            "mention_count_", "positive_mentions_",
            "negative_mentions_", "neutral_mentions_"
        ])
    ]
    merged[count_columns] = merged[count_columns].fillna(0)

    return merged


if __name__ == "__main__":
    # DEMO DATA ONLY — not real social or news data.
    sample = pd.DataFrame([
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

    daily = build_daily_sentiment(sample)
    print("Daily sentiment:")
    print(daily.to_string(index=False))

    prices = pd.read_csv("data/processed/market_prices.csv")
    merged = merge_sentiment_with_prices(prices, daily)

    print("\nRows containing demo sentiment:")
    sentiment_columns = [
        col for col in merged.columns
        if "mention_count_" in col
    ]
    print(
        merged.loc[
            merged[sentiment_columns].gt(0).any(axis=1),
            ["ticker", "market_date"] + sentiment_columns
        ].to_string(index=False)
    )

    print("\nTotal rows:", len(merged))
