
import pandas as pd


def normalize_news_records(records, ticker, source="EXA"):
    normalized = []

    for record in records:
        title = record.get("title") or ""
        article_text = record.get("text") or ""

        # Use both title and article text for sentiment analysis.
        combined_text = " ".join(
            part.strip() for part in [title, article_text] if part.strip()
        )
        date = (
            record.get("publishedDate")
            or record.get("published_date")
            or record.get("date")
        )

        if not combined_text.strip() or not date:
            continue

        timestamp = pd.to_datetime(
            date,
            utc=True,
            errors="coerce"
        )

        if pd.isna(timestamp):
            continue

        normalized.append({
            "ticker": ticker,
            "source": source,
            "title": title,
            "text": combined_text,
            "timestamp": timestamp,
            "url": record.get("url"),
            "author": record.get("author")
        })

    return pd.DataFrame(normalized)


if __name__ == "__main__":
    # DEMO DATA ONLY — not retrieved from Exa.
    sample_records = [
        {
            "title": "Tencent reports strong growth",
            "text": "The company reported increased profits.",
            "publishedDate": "2026-12-10T10:00:00+08:00",
            "url": "https://example.com/demo",
            "author": "Demo Author"
        }
    ]

    result = normalize_news_records(
        sample_records,
        ticker="0700.HK"
    )

    print("DEMO NEWS — NOT REAL ARTICLES")
    print(result.to_string(index=False))
