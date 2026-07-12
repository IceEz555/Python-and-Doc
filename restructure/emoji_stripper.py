"""
EmojiStripper — removes decorative emoji from Jupyter Notebook markdown cells.

Two-pass approach:
  1. Heading pass: strip emoji from lines starting with '#'
  2. Prose pass:   strip emoji from non-heading lines, skipping fenced code blocks
"""

import re

EMOJI_PATTERN = re.compile(
    "["
    "\U0001F300-\U0001F9FF"
    "\U00002600-\U000027BF"
    "\U0001FA00-\U0001FA6F"
    "\U0001FA70-\U0001FAFF"
    "]+",
    flags=re.UNICODE,
)


def _clean_heading(line: str) -> str:
    """Remove emoji from a heading line, preserving the '#' prefix and trailing newline."""
    # Detect optional trailing newline
    trailing_nl = "\n" if line.endswith("\n") else ""
    content = line.rstrip("\n")

    # Split prefix (one or more '#' + optional space) from the rest
    match = re.match(r"^(#+\s*)(.*)", content, re.DOTALL)
    if not match:
        return line  # shouldn't happen, but guard

    prefix = match.group(1)
    rest = match.group(2)

    # Remove emoji from rest, then clean up extra spaces
    cleaned = EMOJI_PATTERN.sub("", rest)
    # Collapse multiple spaces to one and strip
    cleaned = re.sub(r"  +", " ", cleaned).strip()

    return prefix.rstrip(" ") + (" " if cleaned else "") + cleaned + trailing_nl


def strip_emoji_from_headings(source: str) -> str:
    """Remove emoji from lines that start with one or more '#' characters."""
    lines = source.split("\n")
    result = []
    for i, line in enumerate(lines):
        # Reconstruct with newline for all but last segment
        raw = line + ("\n" if i < len(lines) - 1 else "")
        stripped = raw.rstrip("\n")
        if re.match(r"^#+", stripped):
            result.append(_clean_heading(raw))
        else:
            result.append(raw)
    return "".join(result)


def strip_decorative_emoji_from_prose(source: str) -> str:
    """
    Remove emoji from non-heading lines, skipping fenced code blocks.

    Lines inside ``` fenced blocks are passed through unchanged.
    Lines starting with '#' are passed through unchanged (handled by heading pass).
    """
    lines = source.split("\n")
    result = []
    inside_code_block = False

    for i, line in enumerate(lines):
        raw = line + ("\n" if i < len(lines) - 1 else "")
        stripped = raw.rstrip("\n")

        # Toggle fenced code block state
        if stripped.startswith("```"):
            inside_code_block = not inside_code_block
            result.append(raw)
            continue

        if inside_code_block:
            result.append(raw)
            continue

        # Skip heading lines (handled separately)
        if re.match(r"^#+", stripped):
            result.append(raw)
            continue

        # Remove decorative emoji from prose
        trailing_nl = "\n" if raw.endswith("\n") else ""
        cleaned = EMOJI_PATTERN.sub("", stripped)
        # Clean up extra spaces left behind
        cleaned = re.sub(r"  +", " ", cleaned).rstrip()
        result.append(cleaned + trailing_nl)

    return "".join(result)


def process_markdown_cell(source: str) -> str:
    """Apply both emoji-stripping passes in order."""
    source = strip_emoji_from_headings(source)
    source = strip_decorative_emoji_from_prose(source)
    return source
