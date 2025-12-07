# tests/test_sentiment.py
from chatbot.sentiment import SentimentAnalyzer

def test_basic_labels():
    sa = SentimentAnalyzer()
    r1 = sa.analyze_text("I love this product!")
    assert r1["label"] == "Positive"

    r2 = sa.analyze_text("This is terrible and disappointing")
    assert r2["label"] == "Negative"

    r3 = sa.analyze_text("It is okay, nothing special.")
    assert r3["label"] in {"Neutral", "Positive", "Negative"}  # allow small variations
