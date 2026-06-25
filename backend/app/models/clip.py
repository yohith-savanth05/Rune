from dataclasses import dataclass
from pathlib import Path


@dataclass(slots=True)
class Clip:
    """
    Represents a generated video clip.
    """

    start: float
    end: float
    path: Path