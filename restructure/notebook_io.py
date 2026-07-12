"""
notebook_io.py — NotebookLoader helpers for reading and writing .ipynb files.

All functions operate on the standard Jupyter Notebook JSON structure.
Only stdlib modules (json, pathlib) are used.
"""

import json
from pathlib import Path


def load_notebook(path: Path) -> dict:
    """Load a .ipynb file as a Python dict using json.load with UTF-8 encoding."""
    with open(path, encoding="utf-8") as f:
        return json.load(f)


def save_notebook(notebook: dict, path: Path) -> None:
    """Write a notebook dict to path using json.dump with indent=1, ensure_ascii=False, UTF-8 encoding."""
    with open(path, "w", encoding="utf-8") as f:
        json.dump(notebook, f, indent=1, ensure_ascii=False)


def get_cells(notebook: dict) -> list[dict]:
    """Return the list of cells from a notebook dict."""
    return notebook["cells"]


def cell_type(cell: dict) -> str:
    """Return the cell type — 'markdown' or 'code'."""
    return cell["cell_type"]


def cell_source(cell: dict) -> str:
    """Join the source list into one string."""
    return "".join(cell["source"])


def set_cell_source(cell: dict, text: str) -> None:
    """
    Split text on newlines and store back as list[str] with \\n retained on
    all lines except the last.

    Example:
        text = "line1\\nline2\\nlast"
        result = ["line1\\n", "line2\\n", "last"]

    Edge case: if text is empty string, store [].
    """
    if not text:
        cell["source"] = []
        return
    lines = text.split("\n")
    cell["source"] = [line + "\n" for line in lines[:-1]] + [lines[-1]]
