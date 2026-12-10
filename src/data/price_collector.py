
import yfinance as yf
import pandas as pd
from pathlib import Path

from src.data.assets import ASSETS


def fetch_price_data(ticker, asset_name, exchange, period="3mo"):
    stock = yf.Ticker(ticker)

    data = stock.history(
        period=period,
        interval="1d",
        auto_adjust=True
    )

    if data.empty:
        print(f"WARNING: No data found for {ticker}")
        return None

    data = data.reset_index()
    data.columns = [
        column.lower().replace(" ", "_")
        for column in data.columns
    ]

    # Preserve the exchange's original trading date
    data["market_date"] = pd.to_datetime(
        data["date"]
    ).dt.strftime("%Y-%m-%d")

    # Store the corresponding timestamp in UTC
    data["date"] = pd.to_datetime(data["date"], utc=True)

    data["ticker"] = ticker
    data["asset_name"] = asset_name
    data["exchange"] = exchange

    return data


def collect_all_prices():
    all_data = []

    for exchange, assets in ASSETS.items():
        for ticker, asset_name in assets.items():
            print(f"Fetching {asset_name} ({ticker})...")

            try:
                data = fetch_price_data(ticker, asset_name, exchange)

                if data is not None:
                    all_data.append(data)

            except Exception as error:
                print(f"ERROR fetching {ticker}: {error}")

    if not all_data:
        raise RuntimeError("No market data could be collected.")

    combined = pd.concat(all_data, ignore_index=True)

    output_path = Path("data/processed/market_prices.csv")
    output_path.parent.mkdir(parents=True, exist_ok=True)

    combined.to_csv(output_path, index=False)

    print("\nCollection complete!")
    print("Total records:", len(combined))
    print("Assets collected:", combined["ticker"].nunique())
    print("Saved to:", output_path)

    return combined


if __name__ == "__main__":
    collect_all_prices()
