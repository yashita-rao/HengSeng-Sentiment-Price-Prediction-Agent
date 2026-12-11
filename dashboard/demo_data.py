
import pandas as pd


def get_demo_data():
    """
    Synthetic demonstration data only.
    Not real market prices or investment predictions.
    """

    assets = [
        ("0700.HK", "Tencent", "Hong Kong", 350.0, 335.0, 395.0),
        ("9988.HK", "Alibaba", "Hong Kong", 85.0, 80.0, 95.0),
        ("0005.HK", "HSBC", "Hong Kong", 128.0, 124.0, 142.0),
        ("1299.HK", "AIA", "Hong Kong", 74.0, 72.0, 80.0),
        ("3690.HK", "Meituan", "Hong Kong", 68.0, 61.0, 73.0),
        ("005930.KS", "Samsung Electronics", "South Korea", 187000, 169000, 216000),
        ("000660.KS", "SK Hynix", "South Korea", 1270000, 1010000, 1430000),
        ("035420.KS", "NAVER", "South Korea", 165000, 145000, 184000),
        ("035720.KS", "Kakao", "South Korea", 32000, 28300, 32800),
        ("005380.KS", "Hyundai Motor", "South Korea", 278000, 238000, 296000),
    ]

    summary_rows = []
    prediction_rows = []

    directions = [
        "Up", "Down/Flat", "Up", "Up", "Down/Flat",
        "Down/Flat", "Up", "Up", "Down/Flat", "Up"
    ]

    probabilities = [
        0.65, 0.35, 0.58, 0.61, 0.42,
        0.46, 0.72, 0.68, 0.39, 0.57
    ]

    for index, asset in enumerate(assets):
        ticker, name, exchange, price, support, resistance = asset

        summary_rows.append({
            "ticker": ticker,
            "asset_name": name,
            "exchange": exchange,
            "latest_price": price,
            "latest_date": "DEMO",
            "support_20d": support,
            "resistance_20d": resistance,
            "sentiment_mentions": 0,
            "sentiment_status": "SIMULATED DEMO"
        })

        prediction_rows.append({
            "ticker": ticker,
            "asset_name": name,
            "exchange": exchange,
            "latest_market_date": "DEMO",
            "latest_close": price,
            "predicted_direction": directions[index],
            "probability_up": probabilities[index],
            "prediction_type": "SIMULATED DEMO"
        })

    return pd.DataFrame(summary_rows), pd.DataFrame(prediction_rows)
