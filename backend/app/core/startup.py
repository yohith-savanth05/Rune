from app.config.settings import (
    OUTPUT_AUDIO_DIR,
    OUTPUT_CAPTIONS_DIR,
    OUTPUT_CLIPS_DIR,
    OUTPUT_LOGS_DIR,
    OUTPUT_TEMP_DIR,
    OUTPUT_THUMBNAILS_DIR,
    OUTPUT_TRANSCRIPTS_DIR,
)

from app.utils.filesystem import ensure_directories


def initialize_project() -> None:
    """
    Creates all required project folders before the
    application starts.
    """

    ensure_directories(
        [
            OUTPUT_AUDIO_DIR,
            OUTPUT_CAPTIONS_DIR,
            OUTPUT_CLIPS_DIR,
            OUTPUT_LOGS_DIR,
            OUTPUT_TEMP_DIR,
            OUTPUT_THUMBNAILS_DIR,
            OUTPUT_TRANSCRIPTS_DIR,
        ]
    )