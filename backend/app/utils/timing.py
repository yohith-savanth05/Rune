import time


class PipelineTimer:
    """
    Lightweight stage timer for pipeline telemetry.

    Records wall-clock duration of each named stage.
    """

    def __init__(self) -> None:
        self._timings: dict[str, float] = {}
        self._start: float | None = None
        self._current_stage: str | None = None

    def start(self, stage: str) -> None:
        """Begin timing a named stage."""
        self._current_stage = stage
        self._start = time.perf_counter()

    def stop(self) -> None:
        """Stop timing the current stage and record its duration."""
        if self._current_stage is None or self._start is None:
            return

        elapsed = time.perf_counter() - self._start
        self._timings[self._current_stage] = round(elapsed, 3)
        self._current_stage = None
        self._start = None

    @property
    def timings(self) -> dict[str, float]:
        """Return a copy of all recorded stage timings."""
        return dict(self._timings)
