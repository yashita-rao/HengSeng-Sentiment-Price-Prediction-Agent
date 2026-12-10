
import pandas as pd

from sklearn.compose import ColumnTransformer
from sklearn.ensemble import RandomForestClassifier
from sklearn.impute import SimpleImputer
from sklearn.metrics import (
    accuracy_score,
    balanced_accuracy_score,
    classification_report,
    confusion_matrix
)
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import OneHotEncoder

from pathlib import Path

def train_baseline():
    # Load prepared dataset
    df = pd.read_csv("data/processed/ml_dataset.csv")

    df["market_date"] = pd.to_datetime(df["market_date"])
    df["target_direction"] = df["target_direction"].astype(int)

    # Only information available at prediction time.
    numeric_features = [
        "open",
        "high",
        "low",
        "close",
        "volume",
        "daily_return",
        "intraday_range_pct",
        "volume_change_pct"
    ]

    categorical_features = ["ticker", "exchange"]

    feature_columns = numeric_features + categorical_features

    X = df[feature_columns]
    y = df["target_direction"]

    # Chronological split: earliest 80% of dates for training.
    unique_dates = sorted(df["market_date"].unique())
    split_index = int(len(unique_dates) * 0.8)
    cutoff_date = unique_dates[split_index]

    train_mask = df["market_date"] < cutoff_date
    test_mask = df["market_date"] >= cutoff_date

    X_train, X_test = X[train_mask], X[test_mask]
    y_train, y_test = y[train_mask], y[test_mask]

    print("Training rows:", len(X_train))
    print("Testing rows:", len(X_test))
    print("Test starts:", cutoff_date)

    # Handle missing numeric values and encode stock/exchange names.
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

    # Train
    model.fit(X_train, y_train)

    # Predict
    predictions = model.predict(X_test)
    probabilities = model.predict_proba(X_test)[:, 1]

    results = df.loc[test_mask, ["ticker", "market_date"]].copy()
    results["actual_direction"] = y_test.values
    results["predicted_direction"] = predictions
    results["probability_up"] = probabilities

    output_path = Path("reports/baseline_predictions.csv")
    output_path.parent.mkdir(parents=True, exist_ok=True)
    results.to_csv(output_path, index=False)

    print("\nPredictions saved to:", output_path)

    # Evaluate
    print("\nMODEL EVALUATION")
    print("Accuracy:", round(accuracy_score(y_test, predictions), 3))
    print(
        "Balanced accuracy:",
        round(balanced_accuracy_score(y_test, predictions), 3)
    )

    print("\nClassification report:")
    print(classification_report(
        y_test,
        predictions,
        labels=[0, 1],
        target_names=["Down/Flat", "Up"],
        zero_division=0
    ))

    print("Confusion matrix:")
    print(confusion_matrix(y_test, predictions, labels=[0, 1]))

    return model


if __name__ == "__main__":
    train_baseline()
