import re

from app.models.score import Score
from app.models.window import Window
from app.services.scoring.base_scorer import BaseScorer


class KeywordScorer(BaseScorer):
    """
    Prototype keyword-based scoring.
    """

    EMOTIONAL_WORDS = {
        "amazing",
        "incredible",
        "shocking",
        "love",
        "hate",
        "mistake",
        "changed",
        "failure",
        "best",
        "worst",
    }

    def score(self, window: Window) -> Score:

        score = 0

        text = window.text.lower()

        for word in self.EMOTIONAL_WORDS:

            if word in text:
                score += 10

        score += len(re.findall(r"\d+", text)) * 5

        if "?" in text:
            score += 15

        return Score(
            window=window,
            value=score,
            reasoning="Keyword scorer",
        )