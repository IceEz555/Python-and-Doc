"""
CodeCellCompleter — detects and completes incomplete code cells in notebooks.

A cell is incomplete if its source is:
  - empty
  - contains only comment lines (every non-blank line starts with '#')
  - contains only 'pass' as non-comment content
"""

import logging
import re

from restructure.notebook_io import cell_source


def is_incomplete(cell: dict) -> bool:
    """Return True if the cell has no runnable code."""
    source = cell_source(cell).strip()
    if not source:
        return True
    lines = [line.strip() for line in source.splitlines() if line.strip()]
    code_lines = [line for line in lines if not line.startswith("#")]
    if not code_lines:
        return True  # only comments
    if code_lines == ["pass"]:
        return True  # placeholder
    return False


# ---------------------------------------------------------------------------
# Rule-based completion lookup
# ---------------------------------------------------------------------------

def _get_comments(cell: dict) -> str:
    """Return all comment text from a cell as a single lowercase string."""
    source = cell_source(cell)
    comment_lines = [
        line.lstrip("#").strip()
        for line in source.splitlines()
        if line.strip().startswith("#")
    ]
    return " ".join(comment_lines).lower()


_RULES: list[tuple[re.Pattern, str]] = [
    # for loop ธรรมดา
    (
        re.compile(r"for loop ธรรมดา"),
        (
            "for fruit in fruits:\n"
            "    print(fruit)"
        ),
    ),
    # enumerate
    (
        re.compile(r"enumerate"),
        (
            "for index, fruit in enumerate(fruits):\n"
            "    print(index, fruit)"
        ),
    ),
    # zip
    (
        re.compile(r"\bzip\b"),
        (
            "prices = [10, 20, 15]\n"
            "for fruit, price in zip(fruits, prices):\n"
            "    print(fruit, price)"
        ),
    ),
    # List Comprehension / Comprehension (following for loop)
    (
        re.compile(r"comprehension|list comprehension"),
        "squares = [n ** 2 for n in numbers]\nprint(\"comprehension:\", squares)",
    ),
    # matrix row/column access
    (
        re.compile(r"เข้าถึง.*แถว.*คอลัมน์|row.*column|column.*row"),
        (
            "print(\"[0][0]:\", matrix[0][0])\n"
            "print(\"[1][1]:\", matrix[1][1])\n"
            "print(\"[2][2]:\", matrix[2][2])"
        ),
    ),
    # loop over matrix
    (
        re.compile(r"วน loop ทั้งตาราง|loop.*ตาราง|nested.*loop"),
        (
            "for row in matrix:\n"
            "    for col in row:\n"
            "        print(col, end=\" \")\n"
            "    print()"
        ),
    ),
    # student data
    (
        re.compile(r"นักเรียน|students"),
        (
            "for student in students:\n"
            "    name, age, score = student\n"
            "    print(f\"{name} อายุ {age} คะแนน {score}\")"
        ),
    ),
    # statistics
    (
        re.compile(r"สถิติ|statistics"),
        (
            "print(\"max:\", max(numbers))\n"
            "print(\"min:\", min(numbers))\n"
            "print(\"sum:\", sum(numbers))\n"
            "print(\"mean:\", sum(numbers) / len(numbers))"
        ),
    ),
    # copy list
    (
        re.compile(r"สำเนา list|copy.*list|list.*copy"),
        (
            "copy1 = numbers.copy()   # วิธีที่ 1\n"
            "copy2 = numbers[:]       # วิธีที่ 2 (slice)\n"
            "print(\"copy1:\", copy1)\n"
            "print(\"copy2:\", copy2)"
        ),
    ),
    # pandas DataFrame
    (
        re.compile(r"dataframe|pandas|pd\."),
        (
            "df = pd.DataFrame(data)\n"
            "print(df)"
        ),
    ),
]


def complete_cell(cell: dict, context: dict) -> str:
    """
    Generate complete, runnable code for an incomplete cell.

    Uses rule-based lookup on comment text. If no rule matches,
    logs a warning and returns the original source unchanged.

    context keys: notebook_filename, preceding_cells, cell_index
    """
    comments = _get_comments(cell)
    for pattern, completion in _RULES:
        if pattern.search(comments):
            return completion

    # No rule matched
    logging.warning(
        "CodeCellCompleter: no rule matched cell %d in '%s' — leaving source unchanged. "
        "Comments: %r",
        context.get("cell_index", -1),
        context.get("notebook_filename", "?"),
        comments,
    )
    return cell_source(cell)
