from dataclasses import dataclass


@dataclass(slots=True)
class Segment:
    """
    A single spoken segment produced by the transcription engine.
    """

    start: float
    end: float
    text: str