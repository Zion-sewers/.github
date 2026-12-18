#!/usr/bin/env python3
"""Check a PR title and body against the Zion-sewers standard.

Reads PR_TITLE, PR_BODY, and PR_AUTHOR from the environment so the title and
body never pass through shell interpolation. Exit 0 conforms, exit 1 lists
every violation. Standard: docs/pr-issue-standard.md in Zion-sewers/.github.
"""

from __future__ import annotations

import os
import re
import sys

TYPES = ("feat", "fix", "chore", "docs", "refactor", "test", "ci", "research", "build")
TITLE_RE = re.compile(
    r"^(?:" + "|".join(TYPES) + r")(?:\([a-z0-9][a-z0-9._/-]*\))?!?: (\S.{7,})$"
)
SECTIONS = ("What changed", "Why", "How it works", "Evidence", "Risks and limits", "Closes")
EXEMPT_AUTHORS = {"dependabot[bot]"}
COMMENT_RE = re.compile(r"<!--.*?-->", re.DOTALL)
CLOSES_RE = re.compile(r"(?i)\b(?:closes|fixes|resolves)\s+#\d+\b|^\s*none:\s*\S", re.MULTILINE)


def check_title(title: str) -> list[str]:
    title = title.strip()
    match = TITLE_RE.match(title)
    if not match:
        return [
            "title must match type(scope): imperative summary with type in "
            + "/".join(TYPES)
            + f", got: {title!r}"
        ]
    errors = []
    if title.endswith("."):
        errors.append("title summary must not end with a period")
    return errors


def section_bodies(body: str) -> dict[str, str]:
    """Map each level-2 heading to its text, HTML comments stripped."""
    cleaned = COMMENT_RE.sub("", body or "")
    parts = re.split(r"^##\s+(.+?)\s*$", cleaned, flags=re.MULTILINE)
    # parts: [preamble, heading, text, heading, text, ...]
    found: dict[str, str] = {}
    for i in range(1, len(parts) - 1, 2):
        found.setdefault(parts[i].strip(), parts[i + 1].strip())
    return found


def check_body(body: str) -> list[str]:
    found = section_bodies(body)
    errors = []
    for section in SECTIONS:
        if section not in found:
            errors.append(f"body is missing mandatory section: ## {section}")
        elif not found[section]:
            errors.append(f"body section is empty: ## {section}")
    present = [s for s in found if s in SECTIONS]
    if present != [s for s in SECTIONS if s in found]:
        errors.append("body sections must appear in standard order: " + ", ".join(SECTIONS))
    closes = found.get("Closes", "")
    if closes and not CLOSES_RE.search(closes):
        errors.append("## Closes must contain Closes #N or start with none: plus a reason")
    return errors


def check(title: str, body: str, author: str = "") -> list[str]:
    if author in EXEMPT_AUTHORS:
        return []
    return check_title(title) + check_body(body)


def main() -> int:
    errors = check(
        os.environ.get("PR_TITLE", ""),
        os.environ.get("PR_BODY", ""),
        os.environ.get("PR_AUTHOR", ""),
    )
    if errors:
        print("pr-standard: FAIL")
        for error in errors:
            print(f"- {error}")
        print("Standard: docs/pr-issue-standard.md in Zion-sewers/.github")
        return 1
    print("pr-standard: PASS")
    return 0


if __name__ == "__main__":
    sys.exit(main())
