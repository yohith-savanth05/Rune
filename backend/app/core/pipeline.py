from pathlib import Path

from app.models.score import Score
from app.services.extraction.audio_extractor import AudioExtractor
from app.services.segmentation.base_segmenter import BaseSegmenter
from app.services.scoring.base_scorer import BaseScorer
from app.services.transcription.base_transcriber import BaseTranscriber


class Pipeline:
    """
    Orchestrates the Rune processing workflow.
    """

    def __init__(
        self,
        extractor: AudioExtractor,
        transcriber: BaseTranscriber,
        segmenter: BaseSegmenter,
        scorer: BaseScorer,
    ) -> None:

        self.extractor = extractor
        self.transcriber = transcriber
        self.segmenter = segmenter
        self.scorer = scorer

    def process(
        self,
        video_path: Path,
    ) -> list[Score]:

        audio_path = self.extractor.extract(video_path)

        transcript = self.transcriber.transcribe(
            str(audio_path)
        )

        windows = self.segmenter.create_windows(
            transcript
        )

        scores = [
            self.scorer.score(window)
            for window in windows
        ]

        scores.sort(
            key=lambda score: score.value,
            reverse=True,
        )

        return scores