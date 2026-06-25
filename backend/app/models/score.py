from dataclasses import dataclass

from app.models.window import Window


@dataclass(slots=True)
class Score:
    """
    Represents the evaluation of a candidate window.
    """

    window: Window
    value: float
    reasoning: str = ""