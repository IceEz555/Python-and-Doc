"""
run_formatter.py — entry point for reformatting notebook content.

For each .ipynb in the restructured tree (excluding Live_Code/ and .kiro/, .git/):
  1. Load notebook
  2. Rewrite first markdown cell with Standard_Template (HeaderFormatter)
  3. For each markdown cell: strip emoji, formalise Thai text
  4. For each code cell: complete if incomplete
  5. Save notebook

Usage:
    python run_formatter.py [--root PATH]
"""

import argparse
import json
import logging
import sys
from pathlib import Path

from restructure.notebook_io import (
    load_notebook,
    save_notebook,
    get_cells,
    cell_type,
    cell_source,
    set_cell_source,
)
from restructure.header_formatter import format_header
from restructure.emoji_stripper import process_markdown_cell
from restructure.markdown_formaliser import formalise
from restructure.code_cell_completer import is_incomplete, complete_cell

logging.basicConfig(level=logging.INFO, format="%(levelname)s: %(message)s")

# Directories to skip when walking the tree
_SKIP_DIRS = {"Live_Code", ".kiro", ".git", "__pycache__", "restructure", "tests"}


def _iter_notebooks(root: Path):
    """Yield all .ipynb paths under root, skipping excluded directories."""
    for path in sorted(root.rglob("*.ipynb")):
        # Skip if any part of the path is in _SKIP_DIRS
        if any(part in _SKIP_DIRS for part in path.parts):
            continue
        yield path


def _process_notebook(path: Path) -> bool:
    """
    Load, reformat, and save a single notebook.
    Returns True on success, False on error.
    """
    try:
        notebook = load_notebook(path)
    except (json.JSONDecodeError, OSError) as exc:
        logging.error("Failed to load '%s': %s — skipping.", path, exc)
        return False

    filename = path.name
    cells = get_cells(notebook)

    # Step 2: Rewrite header (first markdown cell)
    format_header(notebook, filename)

    # Steps 3 & 4: Process each cell
    for idx, cell in enumerate(cells):
        ctype = cell_type(cell)

        if ctype == "markdown":
            source = cell_source(cell)
            source = process_markdown_cell(source)
            source = formalise(source)
            set_cell_source(cell, source)

        elif ctype == "code":
            if is_incomplete(cell):
                context = {
                    "notebook_filename": filename,
                    "preceding_cells": [cell_source(c) for c in cells[:idx]],
                    "cell_index": idx,
                }
                completed = complete_cell(cell, context)
                set_cell_source(cell, completed)

    try:
        save_notebook(notebook, path)
    except OSError as exc:
        logging.error("Failed to save '%s': %s", path, exc)
        return False

    return True


def main(root: Path) -> int:
    if not root.is_dir():
        print(f"ERROR: root directory does not exist: {root}", file=sys.stderr)
        return 1

    print(f"Formatting notebooks under: {root}\n")

    notebooks = list(_iter_notebooks(root))
    if not notebooks:
        print("No notebooks found.")
        return 0

    succeeded = 0
    failed    = 0

    for nb_path in notebooks:
        rel = nb_path.relative_to(root)
        print(f"  Processing: {rel}")
        ok = _process_notebook(nb_path)
        if ok:
            succeeded += 1
        else:
            failed += 1

    print(f"\nDone: {succeeded} notebooks formatted, {failed} errors.")
    return 0 if failed == 0 else 1


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Reformat notebook content.")
    parser.add_argument(
        "--root",
        type=Path,
        default=Path(__file__).parent,
        help="Path to the course root directory (default: script directory)",
    )
    args = parser.parse_args()
    sys.exit(main(args.root))
