

from src.sentiment.scorer import analyze_sentiment


def test_positive_sentiment():
    result = analyze_sentiment("Strong growth and profit")
    assert result["label"] == "Positive"
    assert result["score"] == 1.0


def test_negative_sentiment():
    result = analyze_sentiment("Weak demand and losses")
    assert result["label"] == "Negative"
    assert result["score"] == -1.0


def test_negation():
    result = analyze_sentiment("The market is not bullish")
    assert result["label"] == "Negative"


def test_neutral_sentiment():
    result = analyze_sentiment("The company announced results")
    assert result["label"] == "Neutral"
    assert result["score"] == 0.0


def test_empty_text():
    result = analyze_sentiment("")
    assert result["label"] == "Neutral"
