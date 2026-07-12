"""
MarkdownFormaliser — replaces informal Thai comparisons with formal equivalents.

Processes markdown source line by line; lines inside fenced code blocks are
passed through unchanged.
"""

import re

INFORMAL_PATTERNS: list[tuple[re.Pattern, str]] = [
    (
        re.compile(
            r"เหมือนตะกร้าที่ใส่ของได้หลายอย่าง\s*[\U0001F300-\U0001F9FF\U00002600-\U000027BF]?"
        ),
        "ใช้สำหรับเก็บข้อมูลหลายค่าในตัวแปรเดียว",
    ),
    (
        re.compile(
            r"เหมือนการซื้อของสำเร็จรูปมาทำอาหาร ไม่ต้องทำเองทุกอย่างตั้งแต่ต้น\s*[\U0001F300-\U0001F9FF\U00002600-\U000027BF]?"
        ),
        "คือชุดของ code สำเร็จรูปที่สามารถนำมาใช้งานได้ทันที",
    ),
    (
        re.compile(
            r"เหมือนการซื้อของสำเร็จรูปมาทำอาหาร\s*[\U0001F300-\U0001F9FF\U00002600-\U000027BF]?"
        ),
        "คือชุดของ code สำเร็จรูปที่สามารถนำมาใช้งานได้ทันที",
    ),
]


def formalise(source: str) -> str:
    """
    Replace informal Thai comparisons with formal equivalents.

    Processes the source line by line. Lines inside fenced code blocks
    (between ``` delimiters) are passed through unchanged.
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

        # Apply all informal→formal substitutions
        trailing_nl = "\n" if raw.endswith("\n") else ""
        current = stripped
        for pattern, replacement in INFORMAL_PATTERNS:
            current = pattern.sub(replacement, current)
        result.append(current + trailing_nl)

    return "".join(result)
