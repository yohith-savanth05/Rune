from pathlib import Path
import subprocess

from app.config.settings import (
    OUTPUT_CLIPS_DIR,
    VIDEO_EXTENSION,
    CLIP_VIDEO_CODEC,
    CLIP_AUDIO_CODEC,
)
from app.models.clip import Clip
from app.models.window import Window


class ClipExtractor:
    """
    Extracts video clips from a source video using FFmpeg.

    Operates on Window objects — independent of the scoring system.
    """

    def extract(
        self,
        video_path: Path,
        window: Window,
        clip_index: int,
    ) -> Clip:
        """
        Extract a single clip from the source video.

        Args:
            video_path: Path to the original source video.
            window: The candidate window defining start/end times.
            clip_index: Numeric index used for output filename.

        Returns:
            A Clip domain model with the output path.
        """

        output_filename = f"clip_{clip_index:03d}{VIDEO_EXTENSION}"
        output_path = OUTPUT_CLIPS_DIR / output_filename

        duration = window.end - window.start

        command = [
            "ffmpeg",
            "-y",
            "-i",
            str(video_path),
            "-ss",
            str(window.start),
            "-t",
            str(duration),
            "-c:v",
            CLIP_VIDEO_CODEC,
            "-c:a",
            CLIP_AUDIO_CODEC,
            str(output_path),
        ]

        subprocess.run(
            command,
            check=True,
            capture_output=True,
        )

        return Clip(
            start=window.start,
            end=window.end,
            path=output_path,
        )
