"""
run_restructure.py — entry point for restructuring the Python course directory.

Execution order:
  1. Validate root exists
  2. Build folder structure
  3. Build all MoveSpec lists
  4. Conflict-check all moves — abort if any conflict
  5. Move main notebooks
  6. Move PDFs
  7. Move Live_Code notebooks
  8. Move special files
  9. Remove empty root-level Doc/ and Live_Code/ folders
 10. Verify root is clean (no .ipynb files remaining)
 11. Print summary

Usage:
    python run_restructure.py [--root PATH]
"""

import argparse
import shutil
import sys
from pathlib import Path

from restructure.folder_builder import build_folder_structure
from restructure.file_mapper import (
    build_notebook_moves,
    build_pdf_moves,
    build_live_code_moves,
    build_special_file_moves,
)
from restructure.file_mover import check_conflicts, execute_moves, verify_root_clean


def _remove_if_empty(folder: Path) -> None:
    """Remove a folder only if it is empty (ignoring .gitkeep)."""
    if not folder.is_dir():
        return
    contents = [p for p in folder.iterdir() if p.name != ".gitkeep"]
    if not contents:
        shutil.rmtree(folder)
        print(f"  Removed empty folder: {folder}")


def main(root: Path) -> int:
    # ------------------------------------------------------------------
    # 1. Validate root
    # ------------------------------------------------------------------
    if not root.is_dir():
        print(f"ERROR: root directory does not exist: {root}", file=sys.stderr)
        return 1

    print(f"Restructuring: {root}\n")

    # ------------------------------------------------------------------
    # 2. Build folder structure
    # ------------------------------------------------------------------
    print("Creating topic folders...")
    try:
        created = build_folder_structure(root)
        print(f"  {len(created)} folders ready.\n")
    except FileExistsError as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 1

    # ------------------------------------------------------------------
    # 3. Build MoveSpec lists
    # ------------------------------------------------------------------
    notebook_moves    = build_notebook_moves(root)
    pdf_moves         = build_pdf_moves(root)
    live_code_moves   = build_live_code_moves(root)
    special_moves     = build_special_file_moves(root)
    all_moves         = notebook_moves + pdf_moves + live_code_moves + special_moves

    # ------------------------------------------------------------------
    # 4. Conflict check
    # ------------------------------------------------------------------
    conflicts = check_conflicts(all_moves)
    if conflicts:
        print("ERROR: The following destination files already exist:", file=sys.stderr)
        for spec in conflicts:
            print(f"  {spec.destination}", file=sys.stderr)
        print("Aborting — no files were moved.", file=sys.stderr)
        return 1

    # ------------------------------------------------------------------
    # 5–8. Execute moves in order
    # ------------------------------------------------------------------
    total_succeeded = 0
    total_failed    = 0

    for label, moves in [
        ("notebooks",    notebook_moves),
        ("PDFs",         pdf_moves),
        ("Live_Code",    live_code_moves),
        ("special files", special_moves),
    ]:
        print(f"Moving {label}...")
        succeeded, failed = execute_moves(moves)
        total_succeeded += len(succeeded)
        total_failed    += len(failed)
        print(f"  {len(succeeded)} moved, {len(failed)} failed.")
        for spec, exc in failed:
            print(f"    FAILED: {spec.source} -> {spec.destination}: {exc}", file=sys.stderr)
    print()

    # ------------------------------------------------------------------
    # 9. Remove empty root-level Doc/ and Live_Code/ folders
    # ------------------------------------------------------------------
    print("Cleaning up empty root folders...")
    _remove_if_empty(root / "Doc")
    _remove_if_empty(root / "Live_Code")
    print()

    # ------------------------------------------------------------------
    # 10. Verify root is clean
    # ------------------------------------------------------------------
    remaining = verify_root_clean(root)
    if remaining:
        print("ERROR: Notebooks still in root after moves:", file=sys.stderr)
        for p in remaining:
            print(f"  {p}", file=sys.stderr)
        total_failed += len(remaining)

    # ------------------------------------------------------------------
    # 11. Summary
    # ------------------------------------------------------------------
    print(f"Done: {total_succeeded} files moved, {total_failed} errors.")

    return 0 if total_failed == 0 else 1


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Restructure the Python course directory.")
    parser.add_argument(
        "--root",
        type=Path,
        default=Path(__file__).parent,
        help="Path to the course root directory (default: script directory)",
    )
    args = parser.parse_args()
    sys.exit(main(args.root))
