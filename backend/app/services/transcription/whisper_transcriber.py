from faster_whisper import WhisperModel

from app.config.settings import (
    COMPUTE_TYPE,
    DEVICE,
    WHISPER_MODEL,
)
from app.models.segment import Segment
from app.models.transcript import Transcript
from app.services.transcription.base_transcriber import BaseTranscriber


class WhisperTranscriber(BaseTranscriber):
    """
    Faster-Whisper implementation of the transcription service.
    """

    def __init__(self) -> None:

        self.model = WhisperModel(
            WHISPER_MODEL,
            device=DEVICE,
            compute_type=COMPUTE_TYPE,
        )

    def transcribe(self, audio_path: str) -> Transcript:

        segments, info = self.model.transcribe(audio_path)

        transcript = Transcript(
            language=info.language,
        )

        for segment in segments:
            transcript.segments.append(
                Segment(
                    start=segment.start,
                    end=segment.end,
                    text=segment.text.strip(),
                )
            )

        return transcript