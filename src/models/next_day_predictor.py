
import pandas as pd
from pathlib import Path

from sklearn.compose import ColumnTransformer
from sklearn.ensemble import RandomForestClassifier
from sklearn.impute import SimpleImputer
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import OneHotEncoder

from src.features.build_features import build_price_features


def predict_next_day():
    prices = pd.read_csv("data/processed/market_prices.csv")

    # Build price features, including the latest trading session.
    features = build_price_features(prices)

    # Historical rows with known next-day outcomes.
    training_data = features.dropna(
        subset=["next_return", "target_direction"]
    ).copy()

    # Latest available row for each stock.
    latest_data = (
        features.sort_values("market_date")
        .groupby("ticker")
        .tail(1)
        .copy()
    )

    numeric_features = [
        "open", "high", "low", "close", "volume",
        "daily_return", "intraday_range_pct", "volume_change_pct"
    ]

    categorical_features = ["ticker", "exchange"]
    feature_columns = numeric_features + categorical_features

    X_train = training_data[feature_columns]
    y_train = training_data["target_direction"].astype(int)

    X_latest = latest_data[feature_columns]

    numeric_pipeline = SimpleImputer(strategy="median")

    categorical_pipeline = Pipeline([
        ("imputer", SimpleImputer(strategy="most_frequent")),
        ("encoder", OneHotEncoder(handle_unknown="ignore"))
    ])

    preprocessor = ColumnTransformer([
        ("numeric", numeric_pipeline, numeric_features),
        ("categorical", categorical_pipeline, categorical_features)
    ])

    model = Pipeline([
        ("preprocessor", preprocessor),
        ("classifier", RandomForestClassifier(
            n_estimators=200,
            random_state=42,
            class_weight="balanced"
        ))
    ])

    model.fit(X_train, y_train)

    predictions = model.predict(X_latest)
    probabilities = model.predict_proba(X_latest)[:, 1]

    results = latest_data[
        ["ticker", "asset_name", "exchange", "market_date", "close"]
    ].copy()

    results["predicted_direction"] = [
        "Up" if prediction == 1 else "Down/Flat"
        for prediction in predictions
    ]

    results["probability_up"] = probabilities.round(3)

    results["prediction_type"] = "Price-only experimental baseline"

    results = results.rename(columns={
        "market_date": "latest_market_date",
        "close": "latest_close"
    })

    output_path = Path("reports/next_day_predictions.csv")
    output_path.parent.mkdir(parents=True, exist_ok=True)
    results.to_csv(output_path, index=False)

    print("NEXT-TRADING-DAY PREDICTIONS")
    print(results.to_string(index=False))
    print("\nSaved to:", output_path)

    return results


if __name__ == "__main__":
    predict_next_day()
