#!/usr/bin/env python3
"""Check common Obsidian source errors without modifying input files.

This heuristic scanner is not a Markdown/YAML/LaTeX/Mermaid parser.
Requires Python 3.10+ and only the standard library.
"""

import argparse
from dataclasses import dataclass
from pathlib import Path
import re


@dataclass(frozen=True)
class Issue:
    line: int
    severity: str
    message: str


def strip_quotes(line: str) -> str:
    """Expose delimiters inside blockquotes and callouts."""
    return re.sub(r"^(?: {0,3}> ?)+", "", line)


def mask_inline_code(line: str) -> str:
    """Mask matched code spans while preserving positions and unmatched ticks."""
    pattern = r"(?<!`)(`+)(?!`)(.*?)\1(?!`)"
    return re.sub(pattern, lambda match: " " * len(match[0]), line)


def table_cells(line: str) -> list[str]:
    """Split unescaped pipes outside inline code, preserving empty cells."""
    line = mask_inline_code(line).strip()
    cells = []
    start = 0
    for index, char in enumerate(line):
        if char != "|":
            continue
        backslashes = 0
        cursor = index - 1
        while cursor >= 0 and line[cursor] == "\\":
            backslashes += 1
            cursor -= 1
        if backslashes % 2 == 0:
            cells.append(line[start:index].strip())
            start = index + 1
    cells.append(line[start:].strip())
    if line.startswith("|"):
        cells = cells[1:]
    if line.endswith("|") and start == len(line):
        cells = cells[:-1]
    return cells


def check_text(text: str) -> list[Issue]:
    issues = []

    def report(line: int, severity: str, message: str) -> None:
        issues.append(Issue(line, severity, message))

    if text.startswith("\ufeff"):
        report(1, "ERROR", "Remove the UTF-8 BOM.")
        text = text[1:]
    if not text.strip():
        report(1, "ERROR", "File is empty.")
    if "\r" in text:
        report(1, "WARNING", "Use LF line endings.")
    lines = text.splitlines()
    body_start = 0
    if lines and lines[0] == "---":
        end = next((i for i in range(1, len(lines)) if lines[i] == "---"), None)
        if end is None:
            report(1, "ERROR", "Frontmatter has no closing --- line.")
            return issues
        for index in range(1, end):
            if re.match(r"^[ \t]*\t", lines[index]):
                report(index + 1, "ERROR", "YAML indentation contains a tab.")
        body_start = end + 1
    elif lines and not lines[0].strip():
        first = next((i for i, line in enumerate(lines) if line.strip()), None)
        if first is not None and lines[first] == "---":
            report(first + 1, "WARNING", "Possible frontmatter after leading blank lines; review its position.")

    fence = None
    math_start = None
    prose = []
    for index in range(body_start, len(lines)):
        number = index + 1
        line = strip_quotes(lines[index])
        if fence is not None:
            marker, length, opening = fence
            if re.fullmatch(r" {0,3}" + re.escape(marker) + "{" + str(length) + r",}\s*", line):
                fence = None
            continue
        opening = re.match(r"^ {0,3}(`{3,}|~{3,})(.*)$", line)
        if opening and not (opening[1][0] == "`" and "`" in opening[2]):
            fence = (opening[1][0], len(opening[1]), number)
            if not opening[2].strip():
                report(number, "WARNING", "Code fence has no language identifier.")
            prose.append((number, ""))
            continue
        # Indented code is left untouched; nested Markdown needs manual review.
        if line.startswith("    ") or line.startswith("\t"):
            prose.append((number, ""))
            continue
        visible = mask_inline_code(line)
        if visible.strip() == "$$":
            math_start = None if math_start is not None else number
            prose.append((number, ""))
            continue
        if "$$" in visible and re.search(r"(?<!\\)\$\$", visible):
            report(number, "ERROR", "Display math delimiters must occupy separate lines.")
        if visible.strip() in (r"\[", r"\]"):
            report(number, "ERROR", "Replace standalone bracket math delimiters with $$.")
        if any(token in visible for token in ("&#91;", "&#93;", "［", "］")):
            report(number, "WARNING", "Review entity/full-width brackets; do not use them as math delimiters.")
        if math_start is None:
            prose.append((number, line))
        else:
            prose.append((number, ""))
    if fence is not None:
        report(fence[2], "ERROR", "Code fence is not closed with a matching marker and length.")
    if math_start is not None:
        report(math_start, "ERROR", "Display math block is not closed.")

    for index in range(1, len(prose)):
        number, line = prose[index]
        cells = table_cells(line)
        if "|" not in line or not cells or not all(re.fullmatch(r":?-{3,}:?", cell) for cell in cells):
            continue
        expected = len(cells)
        header_number, header = prose[index - 1]
        if not header.strip() or len(table_cells(header)) != expected:
            report(header_number, "ERROR", "Table header does not match its separator column count.")
        for row_number, row in prose[index + 1:]:
            if not row.strip() or "|" not in row:
                break
            if len(table_cells(row)) != expected:
                report(row_number, "ERROR", "Table row has a different column count.")
    return issues


def check_file(path: Path) -> list[Issue]:
    try:
        text = path.read_bytes().decode("utf-8")
    except (OSError, UnicodeError) as error:
        return [Issue(1, "ERROR", f"Cannot read UTF-8 file: {error}")]
    return check_text(text)


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("files", type=Path, nargs="+", help="Markdown files to check")
    args = parser.parse_args()
    errors = 0
    warnings = 0
    for path in args.files:
        issues = check_file(path)
        for issue in issues:
            print(f"{path}:{issue.line}: {issue.severity}: {issue.message}")
            errors += issue.severity == "ERROR"
            warnings += issue.severity == "WARNING"
        if not issues:
            print(f"{path}: OK")
    print(f"Checked {len(args.files)} file(s): {errors} error(s), {warnings} warning(s).")
    return 1 if errors else 0


if __name__ == "__main__":
    raise SystemExit(main())
