from abc import ABC, abstractmethod

from app.models.refined_window import RefinedWindow
from app.models.score import Score
from app.models.transcript import Transcript


class BaseRefiner(ABC):
    """
    Contract for all editorial refinement engines.

    Refiners transform ranked candidate windows into
    editorially improved windows suitable for clip extraction.
    """

    @abstractmethod
    def refine(
        self,
        scores: list[Score],
        transcript: Transcript,
        max_clips: int,
    ) -> list[RefinedWindow]:
        raise NotImplementedError
