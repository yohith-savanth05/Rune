from pathlib import Path

from app.config.settings import MAX_CLIPS
from app.models.pipeline_result import PipelineResult
from app.services.extraction.audio_extractor import AudioExtractor
from app.services.extraction.clip_extractor import ClipExtractor
from app.services.segmentation.base_segmenter import BaseSegmenter
from app.services.scoring.base_scorer import BaseScorer
from app.services.transcription.base_transcriber import BaseTranscriber
from app.utils.timing import PipelineTimer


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
        clip_extractor: ClipExtractor,
    ) -> None:

        self.extractor = extractor
        self.transcriber = transcriber
        self.segmenter = segmenter
        self.scorer = scorer
        self.clip_extractor = clip_extractor

    def process(
        self,
        video_path: Path,
    ) -> PipelineResult:

        timer = PipelineTimer()

        # --- Audio Extraction ---
        timer.start("audio_extraction")
        audio_path = self.extractor.extract(video_path)
        timer.stop()

        # --- Transcription ---
        timer.start("transcription")
        transcript = self.transcriber.transcribe(
            str(audio_path)
        )
        timer.stop()

        # --- Segmentation ---
        timer.start("segmentation")
        windows = self.segmenter.create_windows(
            transcript
        )
        timer.stop()

        # --- Scoring ---
        timer.start("scoring")
        scores = [
            self.scorer.score(window)
            for window in windows
        ]

        scores.sort(
            key=lambda score: score.value,
            reverse=True,
        )
        timer.stop()

        # --- Clip Extraction ---
        timer.start("clip_extraction")
        top_scores = scores[:MAX_CLIPS]

        clips = [
            self.clip_extractor.extract(
                video_path=video_path,
                window=score.window,
                clip_index=index + 1,
            )
            for index, score in enumerate(top_scores)
        ]
        timer.stop()

        return PipelineResult(
            scores=scores,
            clips=clips,
            timing=timer.timings,
        )