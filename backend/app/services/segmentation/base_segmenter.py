from abc import ABC, abstractmethod

from app.models.transcript import Transcript
from app.models.window import Window


class BaseSegmenter(ABC):
    """
    Contract for all segmentation strategies.
    """

    @abstractmethod
    def create_windows(
        self,
        transcript: Transcript,
    ) -> list[Window]:
        raise NotImplementedError