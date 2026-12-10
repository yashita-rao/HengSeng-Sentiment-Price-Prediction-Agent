
import pandas as pd


def check_sentiment_coverage():
    df = pd.read_csv("data/processed/ml_dataset.csv")

    sources = ["exa", "lihkg", "naver"]

    print("SENTIMENT DATA COVERAGE")
    print("Total dataset rows:", len(df))

    for source in sources:
        count_column = f"mention_count_{source}"
        score_column = f"average_sentiment_{source}"

        if count_column not in df.columns:
            print(f"\n{source.upper()}: Column not found")
            continue

        rows_with_mentions = (df[count_column] > 0).sum()
        total_mentions = df[count_column].sum()
        score_coverage = df[score_column].notna().sum()

        print(f"\n{source.upper()}")
        print("Rows with mentions:", rows_with_mentions)
        print("Total mentions:", int(total_mentions))
        print("Rows with sentiment scores:", score_coverage)
        print(
            "Coverage:",
            round(rows_with_mentions / len(df) * 100, 2),
            "%"
        )

    print("\nDATA READINESS:")
    total_mentions = sum(
        df[f"mention_count_{source}"].sum()
        for source in sources
        if f"mention_count_{source}" in df.columns
    )

    if total_mentions < 100:
        print("INSUFFICIENT DATA — collect more real sentiment records.")
    else:
        print("Review coverage and data quality before model training.")


if __name__ == "__main__":
    check_sentiment_coverage()
