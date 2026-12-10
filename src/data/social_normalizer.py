
import pandas as pd
from src.sentiment.schema import validate_sentiment_data

def get_value(record, possible_names, default=None):
    """Find the first available field in a record."""

    for name in possible_names:
        value = record.get(name)

        if value is not None:
            return value

    return default


def normalize_social_records(records, ticker, source):
    """
    Convert social media records into a common format.

    This function does not make API calls.
    """

    normalized = []

    for record in records:

        # Extract post text
        text = get_value(
            record,
            ["text", "content", "body", "message"]
        )

        # Extract timestamp
        timestamp = get_value(
            record,
            ["timestamp", "createdAt", "created_at", "date"]
        )

        # Skip records without text or timestamp
        if not text or not timestamp:
            continue

        timestamp = pd.to_datetime(
            timestamp,
            utc=True,
            errors="coerce"
        )

        if pd.isna(timestamp):
            continue

        # Some platforms store author information separately
        author = record.get("author", {})

        if not isinstance(author, dict):
            author = {}

        followers = get_value(
            record,
            ["author_followers", "authorFollowers", "followers"],
            default=get_value(
                author,
                ["followers", "followerCount", "followersCount"]
            )
        )

        normalized.append({
            "ticker": ticker,
            "source": source,
            "text": str(text),
            "timestamp": timestamp,
            "likes": get_value(record, ["likes", "likeCount", "upvotes"]),
            "reposts": get_value(record, ["reposts", "shares", "shareCount"]),
            "views": get_value(record, ["views", "viewCount", "view_count"]),
            "author_followers": followers,
            "platform_post_id": get_value(
                record, ["id", "postId", "post_id"]
            )
        })

    return pd.DataFrame(normalized)

def process_social_records(records, ticker, source):
    normalized = normalize_social_records(records, ticker, source)

    if normalized.empty:
        return normalized

    return validate_sentiment_data(normalized)

if __name__ == "__main__":

    # DEMO DATA ONLY — not collected from real platforms
    sample_records = [
        {
            "id": "demo001",
            "content": "Tencent reports strong growth",
            "createdAt": "2026-12-10T10:00:00+08:00",
            "likeCount": 25,
            "shares": 5,
            "viewCount": 800,
            "author": {"followers": 1200}
        },
        {
            "id": "demo002",
            "text": "Market outlook is uncertain",
            "timestamp": "2026-12-10T12:00:00Z",
            "likes": 10,
            "views": 300
        }
    ]

    result = normalize_social_records(
        sample_records,
        ticker="0700.HK",
        source="DEMO"
    )

    print("DEMO DATA — NOT REAL SOCIAL POSTS")
    print(result.to_string(index=False))
    print("\nRecords normalized:", len(result))
