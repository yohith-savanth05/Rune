from pathlib import Path


def ensure_directory(path: Path) -> None:
    """
    Create a directory if it doesn't already exist.
    """

    path.mkdir(parents=True, exist_ok=True)


def ensure_directories(paths: list[Path]) -> None:
    """
    Create multiple directories.
    """

    for path in paths:
        ensure_directory(path)