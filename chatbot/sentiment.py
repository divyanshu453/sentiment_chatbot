# chatbot/sentiment.py
from typing import List, Dict, Tuple
from nltk.sentiment.vader import SentimentIntensityAnalyzer
import statistics

class SentimentAnalyzer:
    """
    Wrapper around NLTK VADER for:
      - statement-level sentiment classification
      - conversation-level aggregate sentiment
      - trend/shift summary
    """

    def __init__(self):
        self._analyzer = SentimentIntensityAnalyzer()

    @staticmethod
    def _label_from_compound(compound: float, pos_thresh: float = 0.05, neg_thresh: float = -0.05) -> str:
        if compound >= pos_thresh:
            return "Positive"
        elif compound <= neg_thresh:
            return "Negative"
        else:
            return "Neutral"

    def analyze_text(self, text: str) -> Dict[str, float]:
        """
        Returns raw VADER scores and derived label
        """
        scores = self._analyzer.polarity_scores(text)
        label = self._label_from_compound(scores["compound"])
        return {"label": label, "scores": scores}

    def analyze_statements(self, statements: List[str]) -> List[Dict]:
        """
        Tier 2: analyze each user statement individually
        Returns list of dicts: {"text":..., "label":..., "scores": {...}}
        """
        results = []
        for s in statements:
            r = self.analyze_text(s)
            results.append({"text": s, "label": r["label"], "scores": r["scores"]})
        return results

    def conversation_sentiment(self, statements: List[str]) -> Dict:
        """
        Tier 1: aggregate conversation-level sentiment using:
          - mean compound score
          - distribution of labels
          - returns overall label + numeric summary
        """
        if not statements:
            return {"overall_label": "Neutral", "mean_compound": 0.0, "details": {}}

        compounds = []
        labels = []
        per_statement = []
        for s in statements:
            r = self.analyze_text(s)
            compounds.append(r["scores"]["compound"])
            labels.append(r["label"])
            per_statement.append(r)

        mean_compound = statistics.mean(compounds)
        # choose overall label by mean_compound using same thresholds
        overall_label = self._label_from_compound(mean_compound)

        details = {
            "mean_compound": mean_compound,
            "num_statements": len(statements),
            "label_counts": { "Positive": labels.count("Positive"),
                              "Neutral": labels.count("Neutral"),
                              "Negative": labels.count("Negative")},
            "per_statement": per_statement
        }
        return {"overall_label": overall_label, "mean_compound": mean_compound, "details": details}

    def summarize_trend(self, statements: List[str]) -> str:
        """
        Optional trend summary: looks at compound scores over time and returns
        whether sentiment trended up, down, or stayed mixed/flat.
        Uses simple linear slope on compound scores.
        """
        if len(statements) < 2:
            return "No trend (too few messages)."

        compounds = [self.analyze_text(s)["scores"]["compound"] for s in statements]
        # Simple linear regression slope (least squares) on indices vs compounds
        n = len(compounds)
        x = list(range(n))
        x_mean = sum(x) / n
        y_mean = sum(compounds) / n
        num = sum((xi - x_mean) * (yi - y_mean) for xi, yi in zip(x, compounds))
        den = sum((xi - x_mean) ** 2 for xi in x) or 1.0
        slope = num / den

        if slope > 0.02:
            return "Sentiment improved over the conversation (upward trend)."
        elif slope < -0.02:
            return "Sentiment declined over the conversation (downward trend)."
        else:
            return "No clear upward or downward trend — sentiment stayed relatively stable or mixed."
