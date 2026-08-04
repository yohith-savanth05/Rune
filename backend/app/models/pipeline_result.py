from dataclasses import dataclass, field

from app.models.clip import Clip
from app.models.score import Score


@dataclass(slots=True)
class PipelineResult:
    """
    Contains all outputs produced by a single pipeline run.

    Designed to grow as the pipeline gains new capabilities
    (subtitles, thumbnails, metadata, publishing assets).
    """

    scores: list[Score] = field(default_factory=list)
    clips: list[Clip] = field(default_factory=list)
    timing: dict[str, float] = field(default_factory=dict)
