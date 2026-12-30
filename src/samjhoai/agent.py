"""Deterministic base agent: char n-gram intent classifier plus a rule for the order number."""
import re

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import make_pipeline

ORDER = re.compile(r"(?<!\d)(?:ord[-\s]?|#)?(\d{4,6})(?!\d)", re.I)


def normalise(text: str) -> str:
    return ORDER.sub(" ORDERNO ", text.lower())


class Agent:
    def __init__(self, texts: list[str], intents: list[str]):
        self.model = make_pipeline(TfidfVectorizer(analyzer="char_wb", ngram_range=(2, 4), sublinear_tf=True),
                                   LogisticRegression(C=10, max_iter=3000))
        self.model.fit([normalise(t) for t in texts], intents)

    def predict_many(self, texts: list[str]) -> list[tuple[tuple, float]]:
        """[((intent, order_id), self-reported probability)]"""
        probs = self.model.predict_proba([normalise(t) for t in texts])
        out = []
        for text, row in zip(texts, probs, strict=True):
            best = row.argmax()
            found = set(ORDER.findall(text))
            order = found.pop() if len(found) == 1 else None
            out.append(((str(self.model.classes_[best]), order), float(row[best])))
        return out
