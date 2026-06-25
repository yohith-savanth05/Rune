from abc import ABC, abstractmethod

from app.models.score import Score
from app.models.window import Window


class BaseScorer(ABC):
    """
    Contract for all scoring engines.
    """

    @abstractmethod
    def score(
        self,
        window: Window,
    ) -> Score:
        raise NotImplementedError