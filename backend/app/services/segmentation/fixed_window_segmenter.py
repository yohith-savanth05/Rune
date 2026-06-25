from app.config.settings import (
    WINDOW_OVERLAP,
    WINDOW_SIZE,
)
from app.models.transcript import Transcript
from app.models.window import Window
from app.services.segmentation.base_segmenter import BaseSegmenter


class FixedWindowSegmenter(BaseSegmenter):
    """
    Creates overlapping fixed-length windows.
    """

    def create_windows(
        self,
        transcript: Transcript,
    ) -> list[Window]:

        windows = []

        if not transcript.segments:
            return windows

        video_end = transcript.segments[-1].end

        current_start = 0

        while current_start < video_end:

            current_end = current_start + WINDOW_SIZE

            text = []

            for segment in transcript.segments:

                if (
                    segment.end > current_start
                    and segment.start < current_end
                ):
                    text.append(segment.text)

            windows.append(
                Window(
                    start=current_start,
                    end=current_end,
                    text=" ".join(text),
                )
            )

            current_start += WINDOW_OVERLAP

        return windows