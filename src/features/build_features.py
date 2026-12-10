
import pandas as pd


def build_price_features(data):
    required = ["ticker", "market_date", "open", "high", "low", "close", "volume"]

    missing = [column for column in required if column not in data.columns]
    if missing:
        raise ValueError(f"Missing columns: {missing}")

    df = data.copy()
    df["market_date"] = pd.to_datetime(df["market_date"])
    df = df.sort_values(["ticker", "market_date"]).reset_index(drop=True)

    grouped = df.groupby("ticker", sort=False)

    # Features available on the current trading day
    df["daily_return"] = grouped["close"].pct_change()
    df["intraday_range_pct"] = (df["high"] - df["low"]) / df["open"]
    df["volume_change_pct"] = grouped["volume"].pct_change()

    # Target: the next available trading day's closing price
    df["next_close"] = grouped["close"].shift(-1)
    df["next_return"] = (df["next_close"] - df["close"]) / df["close"]
    df["target_direction"] = (df["next_return"] > 0).astype("int")

    # The final row for each ticker has no next-day target
    df.loc[df["next_close"].isna(), "target_direction"] = pd.NA

    return df


if __name__ == "__main__":
    prices = pd.read_csv("data/processed/market_prices.csv")
    features = build_price_features(prices)

    print(features[[
        "ticker", "market_date", "close",
        "daily_return", "intraday_range_pct",
        "volume_change_pct", "next_return", "target_direction"
    ]].head(10).to_string(index=False))

    print("\nTotal rows:", len(features))
    print("Rows with next-day target:", features["next_return"].notna().sum())
