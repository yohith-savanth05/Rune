from dataclasses import dataclass, field

from app.models.window import Window


@dataclass(slots=True)
class RefinedWindow:
    """
    A candidate window after editorial refinement.

    Carries the refined window alongside metadata describing
    what changes the editorial layer applied.
    """

    window: Window
    original_start: float
    original_end: float
    adjustments: list[str] = field(default_factory=list)
