
import pandas as pd

from sklearn.dummy import DummyClassifier
from sklearn.metrics import accuracy_score, balanced_accuracy_score


def compare_baselines():
    df = pd.read_csv("data/processed/ml_dataset.csv")
    df["market_date"] = pd.to_datetime(df["market_date"])

    dates = sorted(df["market_date"].unique())
    cutoff = dates[int(len(dates) * 0.8)]

    train = df[df["market_date"] < cutoff]
    test = df[df["market_date"] >= cutoff].copy()

    y_train = train["target_direction"].astype(int)
    y_test = test["target_direction"].astype(int)

    # 1. Majority-class baseline
    dummy = DummyClassifier(strategy="most_frequent")
    dummy.fit(train[["close"]], y_train)
    majority_predictions = dummy.predict(test[["close"]])

    # 2. Momentum baseline
    momentum_predictions = (
        test["daily_return"].fillna(0) > 0
    ).astype(int)

    # Evaluate both methods
    results = {
        "Majority baseline": majority_predictions,
        "Momentum baseline": momentum_predictions
    }

    print("BASELINE COMPARISON")
    print("Test rows:", len(test))

    for name, predictions in results.items():
        print(f"\n{name}")
        print(
            "Accuracy:",
            round(accuracy_score(y_test, predictions), 3)
        )
        print(
            "Balanced accuracy:",
            round(balanced_accuracy_score(y_test, predictions), 3)
        )


if __name__ == "__main__":
    compare_baselines()
