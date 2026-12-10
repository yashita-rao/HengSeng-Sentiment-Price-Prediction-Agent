
import pandas as pd


def get_sentiment_label(score):
    if score > 0.15:
        return "Positive"
    elif score < -0.15:
        return "Negative"
    return "Neutral"


def summarize_group(group):
    scores = pd.to_numeric(
        group["sentiment_score"],
        errors="coerce"
    )

    average_score = scores.mean()

    return pd.Series({
        "total_mentions": len(group),
        "positive_mentions": (group["sentiment_label"] == "Positive").sum(),
        "negative_mentions": (group["sentiment_label"] == "Negative").sum(),
        "neutral_mentions": (group["sentiment_label"] == "Neutral").sum(),
        "average_sentiment": round(average_score, 3)
        if pd.notna(average_score) else None,
        "overall_sentiment": get_sentiment_label(average_score)
        if pd.notna(average_score) else "Unknown"
    })


def aggregate_sentiment(data):
    required_columns = [
        "ticker",
        "source",
        "sentiment_score",
        "sentiment_label"
    ]

    if data is None or data.empty:
        return pd.DataFrame(columns=[
            "ticker",
            "source",
            "total_mentions",
            "positive_mentions",
            "negative_mentions",
            "neutral_mentions",
            "average_sentiment",
            "overall_sentiment"
        ])

    missing = [
        column for column in required_columns
        if column not in data.columns
    ]

    if missing:
        raise ValueError(f"Missing columns: {missing}")

    data = data.copy()

    # Summary for each ticker and individual source.
    source_summary = (
        data.groupby(["ticker", "source"], group_keys=False)
        .apply(summarize_group, include_groups=False)
        .reset_index()
    )

    # Summary combining all sources for each ticker.
    overall_summary = (
        data.groupby("ticker", group_keys=False)
        .apply(summarize_group, include_groups=False)
        .reset_index()
    )

    overall_summary["source"] = "ALL"

    return pd.concat(
        [source_summary, overall_summary],
        ignore_index=True
    )
