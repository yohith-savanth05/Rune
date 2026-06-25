from dataclasses import dataclass


@dataclass(slots=True)
class Window:
    """
    A candidate clip window created from one or more transcript segments.
    """

    start: float
    end: float
    text: str