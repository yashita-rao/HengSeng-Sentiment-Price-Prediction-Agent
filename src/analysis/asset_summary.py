
import pandas as pd

from src.data.assets import ASSETS


def build_asset_summary(price_data, sentiment_data=None):
    summaries = []

    for exchange, assets in ASSETS.items():
        for ticker, asset_name in assets.items():
            stock = price_data[
                price_data["ticker"] == ticker
            ].copy()

            if stock.empty:
                continue

            stock["market_date"] = pd.to_datetime(
                stock["market_date"]
            )
            stock = stock.sort_values("market_date")

            recent = stock.tail(20)
            latest = stock.iloc[-1]

            sentiment_mentions = 0

            if sentiment_data is not None and not sentiment_data.empty:
                ticker_sentiment = sentiment_data[
                    sentiment_data["ticker"] == ticker
                ]

                sentiment_mentions = len(ticker_sentiment)

            summaries.append({
                "ticker": ticker,
                "asset_name": asset_name,
                "exchange": exchange,
                "latest_price": round(float(latest["close"]), 2),
                "latest_date": latest["market_date"].strftime("%Y-%m-%d"),
                "support_20d": round(float(recent["low"].min()), 2),
                "resistance_20d": round(float(recent["high"].max()), 2),
                "sentiment_mentions": sentiment_mentions,
                "sentiment_status": (
                    "Available" if sentiment_mentions > 0
                    else "No data"
                )
            })

    return pd.DataFrame(summaries)


if __name__ == "__main__":
    prices = pd.read_csv("data/processed/market_prices.csv")

    summary = build_asset_summary(prices)

    print(summary.to_string(index=False))

    summary.to_csv(
        "reports/asset_summary.csv",
        index=False
    )

    print("\nSaved to reports/asset_summary.csv")
