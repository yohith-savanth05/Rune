from dataclasses import dataclass, field

from app.models.segment import Segment


@dataclass(slots=True)
class Transcript:
    """
    Complete transcript of a video.
    """

    language: str
    segments: list[Segment] = field(default_factory=list)