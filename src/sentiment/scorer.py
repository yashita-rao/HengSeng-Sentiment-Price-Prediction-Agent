
import re


POSITIVE_WORDS = {
    "bullish", "growth", "profit", "profits", "strong",
    "surge", "rise", "rising", "gain", "gains", "beat",
    "upgrade", "buy", "undervalued", "recovery", "positive",
    "outperform", "success", "optimistic", "breakout"
}

NEGATIVE_WORDS = {
    "bearish", "loss", "losses", "weak", "crash",
    "fall", "falling", "drop", "drops", "decline",
    "miss", "downgrade", "sell", "overvalued", "risk",
    "negative", "underperform", "failure", "pessimistic"
}

NEGATIONS = {"not", "no", "never", "hardly", "isn't", "wasn't"}


def analyze_sentiment(text):
    """
    Calculate a basic financial sentiment score.

    Returns:
        score: -1 to +1
        label: Positive, Negative or Neutral
        positive_count: Number of positive matches
        negative_count: Number of negative matches
        matched_terms: Recognized sentiment words
    """

    if not isinstance(text, str) or not text.strip():
        return {
            "score": 0.0,
            "label": "Neutral",
            "positive_count": 0,
            "negative_count": 0,
            "matched_terms": []
        }

    words = re.findall(r"[a-zA-Z']+", text.lower())

    positive_count = 0
    negative_count = 0
    matched_terms = []

    for index, word in enumerate(words):

        if word not in POSITIVE_WORDS and word not in NEGATIVE_WORDS:
            continue

        # Check whether a negation appears in the previous 3 words
        previous_words = words[max(0, index - 3):index]
        is_negated = any(w in NEGATIONS for w in previous_words)

        if word in POSITIVE_WORDS:
            if is_negated:
                negative_count += 1
            else:
                positive_count += 1

        elif word in NEGATIVE_WORDS:
            if is_negated:
                positive_count += 1
            else:
                negative_count += 1

        matched_terms.append(word)

    total = positive_count + negative_count

    if total == 0:
        score = 0.0
    else:
        score = (positive_count - negative_count) / total

    if score > 0.15:
        label = "Positive"
    elif score < -0.15:
        label = "Negative"
    else:
        label = "Neutral"

    return {
        "score": round(score, 3),
        "label": label,
        "positive_count": positive_count,
        "negative_count": negative_count,
        "matched_terms": matched_terms
    }


if __name__ == "__main__":

    samples = [
        "Tencent reports strong growth and profit",
        "Alibaba faces weak demand and losses",
        "The market is not bullish",
        "The company announced its quarterly results"
    ]

    for sentence in samples:
        result = analyze_sentiment(sentence)

        print("\nText:", sentence)
        print("Result:", result)
