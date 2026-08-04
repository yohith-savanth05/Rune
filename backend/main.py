from app.config.settings import VIDEOS_DIR
from app.core.pipeline import Pipeline
from app.core.startup import initialize_project

from app.services.extraction.audio_extractor import AudioExtractor
from app.services.extraction.clip_extractor import ClipExtractor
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
        clip_extractor=ClipExtractor(),
    )

    video_path = VIDEOS_DIR / "sample.mp4"

    result = pipeline.process(video_path)

    print("\n")
    print("=" * 70)
    print("TOP SCORES")
    print("=" * 70)

    for score in result.scores[:5]:
        print()
        print(f"Score : {score.value}")
        print(f"Start : {score.window.start:.2f}")
        print(f"End   : {score.window.end:.2f}")

    print()
    print("=" * 70)
    print("GENERATED CLIPS")
    print("=" * 70)

    for clip in result.clips:
        print(f"  {clip.path}")

    print()
    print("=" * 70)
    print("PIPELINE TIMING")
    print("=" * 70)

    for stage, duration in result.timing.items():
        print(f"  {stage}: {duration}s")


if __name__ == "__main__":
    main()