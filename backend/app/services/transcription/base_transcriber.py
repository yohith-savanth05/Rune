from abc import ABC, abstractmethod

from app.models.transcript import Transcript


class BaseTranscriber(ABC):
    """
    Contract for all transcription engines.
    """

    @abstractmethod
    def transcribe(self, audio_path: str) -> Transcript:
        """
        Transcribe an audio file.
        """
        raise NotImplementedError