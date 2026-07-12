"""FileMover component — conflict checking, executing moves, and verifying root cleanliness."""

import logging
import shutil
from pathlib import Path

from restructure.models import MoveSpec


def check_conflicts(moves: list[MoveSpec]) -> list[MoveSpec]:
    """Return any MoveSpec where destination already exists on the filesystem."""
    return [spec for spec in moves if spec.destination.exists()]


def execute_moves(
    moves: list[MoveSpec],
) -> tuple[list[MoveSpec], list[tuple[MoveSpec, Exception]]]:
    """
    Move files one by one using shutil.move.

    Returns (succeeded, failed) — a list of successful MoveSpecs and a list of
    (MoveSpec, Exception) tuples for failures.

    Does NOT rollback on partial failure. Skips entries where source does not
    exist (logged as a warning, counted as failure).
    """
    succeeded: list[MoveSpec] = []
    failed: list[tuple[MoveSpec, Exception]] = []

    for spec in moves:
        if not spec.source.exists():
            msg = f"Source does not exist, skipping: {spec.source}"
            logging.warning(msg)
            failed.append((spec, FileNotFoundError(msg)))
            continue

        try:
            shutil.move(str(spec.source), str(spec.destination))
            succeeded.append(spec)
        except Exception as exc:
            logging.error(
                "Failed to move %s -> %s: %s", spec.source, spec.destination, exc
            )
            failed.append((spec, exc))

    return succeeded, failed


def verify_root_clean(root: Path) -> list[Path]:
    """Return any .ipynb files found directly under root (not in subdirectories)."""
    return list(root.glob("*.ipynb"))
