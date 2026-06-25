from pathlib import Path

from app.config.settings import VIDEOS_DIR
from app.core.pipeline import Pipeline
from app.core.startup import initialize_project

from app.services.extraction.audio_extractor import AudioExtractor
from app.services.transcription.whisper_transcriber import WhisperTranscriber
from app.services.segmentation.fixed_window_segmenter import (
    FixedWindowSegmenter,
)
from app.services.scoring.keyword_scorer import KeywordScorer


def main():

    initialize_project()

    pipeline = Pipeline(
        extractor=AudioExtractor(),
        transcriber=WhisperTranscriber(),
        segmenter=FixedWindowSegmenter(),
        scorer=KeywordScorer(),
    )

    video_path = VIDEOS_DIR / "sample.mp4"

    scores = pipeline.process(video_path)

    print("\n")
    print("=" * 70)
    print("TOP 5 WINDOWS")
    print("=" * 70)

    for score in scores[:5]:

        print()

        print(f"Score : {score.value}")

        print(f"Start : {score.window.start:.2f}")

        print(f"End   : {score.window.end:.2f}")

        print(score.window.text)


if __name__ == "__main__":
    main()