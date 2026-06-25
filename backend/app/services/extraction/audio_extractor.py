from pathlib import Path
import subprocess

from app.config.settings import (
    AUDIO_CHANNELS,
    AUDIO_FILENAME,
    AUDIO_SAMPLE_RATE,
    OUTPUT_AUDIO_DIR,
)


class AudioExtractor:
    """
    Extracts mono 16kHz audio from a video using FFmpeg.
    """

    def extract(self, video_path: Path) -> Path:
        """
        Extract audio from a video file.

        Args:
            video_path: Path to the input video.

        Returns:
            Path to the extracted audio (.wav).
        """

        if not video_path.exists():
            raise FileNotFoundError(
                f"Video not found: {video_path}"
            )

        output_path = OUTPUT_AUDIO_DIR / AUDIO_FILENAME

        command = [
            "ffmpeg",
            "-y",
            "-i",
            str(video_path),
            "-ar",
            str(AUDIO_SAMPLE_RATE),
            "-ac",
            str(AUDIO_CHANNELS),
            str(output_path),
        ]

        subprocess.run(
            command,
            check=True,
            capture_output=True,
        )

        return output_path