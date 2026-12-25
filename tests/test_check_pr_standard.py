"""Fixture tests for scripts/check_pr_standard.py. Run: python3 -m pytest tests/ -q
or plain: python3 tests/test_check_pr_standard.py"""

import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent.parent / "scripts"))
from check_pr_standard import check  # noqa: E402

GOOD_BODY = """## What changed
Added the gate.

## Why
Verdicts flipped in pairs and passed.

## How it works
Pairs by corpus position, fires on rate.

## Evidence
102 tests passed, CI green.

## Risks and limits
Does not prove provenance.

## Closes
Closes #86
"""

GOOD_TITLE = "feat(gate): E-0107 Bayesian workflow gates for learned judges"


def test_conforming_pr_passes():
    assert check(GOOD_TITLE, GOOD_BODY, "Zion-sewers") == []


def test_dependabot_title_passes():
    assert check("chore(deps): bump ruff from 0.16.10 to 0.17.7", GOOD_BODY) == []


def test_dependabot_author_exempt():
    # Machine-generated variants and bodies are exempt by the standard.
    assert check("Bump rustls from 0.23.41 to 0.23.46", "", "dependabot[bot]") == []
    assert check("Chore(deps): Bump cookie from 0.18.2 to 0.18.3", "", "dependabot[bot]") == []


def test_free_text_title_fails():
    errors = check("Reconcile contradictions against current main", GOOD_BODY)
    assert any("title must match" in e for e in errors)


def test_erow_only_title_fails():
    errors = check("E-0104: drift-aware merge gate", GOOD_BODY)
    assert any("title must match" in e for e in errors)


def test_missing_section_fails():
    body = GOOD_BODY.replace("## Evidence\n102 tests passed, CI green.\n", "")
    errors = check(GOOD_TITLE, body)
    assert any("missing mandatory section: ## Evidence" in e for e in errors)


def test_empty_section_with_only_template_comment_fails():
    body = GOOD_BODY.replace(
        "102 tests passed, CI green.", "<!-- Tests run with numbers. -->"
    )
    errors = check(GOOD_TITLE, body)
    assert any("section is empty: ## Evidence" in e for e in errors)


def test_closes_none_with_reason_passes():
    body = GOOD_BODY.replace("Closes #86", "none: infrastructure wiring, no issue")
    assert check(GOOD_TITLE, body) == []


def test_closes_without_reference_fails():
    body = GOOD_BODY.replace("Closes #86", "the drift issue")
    errors = check(GOOD_TITLE, body)
    assert any("## Closes must contain" in e for e in errors)


def test_empty_body_fails_every_section():
    errors = check(GOOD_TITLE, "")
    assert len([e for e in errors if "missing mandatory section" in e]) == 6




def test_out_of_order_sections_fail():
    body = GOOD_BODY.replace("## Why", "## Evidence").replace(
        "## Evidence\n102 tests passed, CI green.", "## Why\n102 tests passed, CI green.", 1)
    errors = check(GOOD_TITLE, body)
    assert any("standard order" in e for e in errors), errors


def test_closes_bare_none_fails():
    body = GOOD_BODY.replace("Closes #86", "none")
    errors = check(GOOD_TITLE, body)
    assert any("## Closes must contain" in e for e in errors)


# Runner routing contract for the reusable workflow. Private callers must
# run on the org self-hosted runner (hosted minutes are exhausted under the
# $0 Actions budget, so a private job on ubuntu-latest never starts).
# Public callers must stay on ubuntu-latest (hosted minutes are free there
# and the Default runner group disallows public repositories, so a public
# job routed to self-hosted queues forever). Both unconditional shapes are
# therefore defects, in opposite directions.
#
# The contract is checked by evaluation, not by string identity: the one
# admitted value grammar is
#   ${{ github.event.repository.private && '<label>' || '<label>' }}
# parsed into its two literals and evaluated under Actions && / || semantics
# for both caller visibilities. Swapped literals parse and then evaluate to
# the inverted pair, which is refused. Any other value shape (unconditional
# label, quoted scalar, trailing comment, different condition) is refused
# and needs its own review.
#
# The workflow structure is checked by parsing, not by scanning spellings.
# Two regex versions of this check were refuted in review (2026-12-24 and
# 2026-12-25): first an escaped-letter duplicate key ("runs-o\u006e":)
# slipped past a spelling scan, then duplicate-jobs and job-level-uses
# spellings ("jobs :", '"jobs":', '  uses:', '"uses":') slipped past
# anchored patterns. A pattern over YAML spellings is an open set and loses
# that game, so this version parses the admitted block-YAML subset into a
# tree and checks the tree:
#   - keys are decoded (plain, single-quoted, double-quoted with escapes),
#     so every spelling of a key is the same key after parsing;
#   - duplicate keys, exact or case-variant, are refused at every mapping
#     level, so a second jobs / runs-on / uses cannot hide in any spelling;
#   - block scalars are opaque content, so a decoy routing line inside a
#     run: | block is not a key, and comments are not keys either;
#   - mechanisms outside the subset (anchors, aliases, tags, merge keys,
#     explicit keys, flow mappings or sequences, extra documents,
#     directives, tabs, multi-line plain scalars) are refused by the
#     parser, unparsed, wherever they appear in structural position.
# On the parsed tree the contract is: exactly one plain-spelled top-level
# jobs key, exactly one job, no job-level uses key in any spelling or
# case, exactly one runs-on key in the whole tree, plain-spelled, in that
# job, with a value evaluating to private=self-hosted and
# public=ubuntu-latest. A future edit that needs a refused mechanism needs
# its own review and a contract change, which is the point: fail closed,
# never guess. Duplicate-key semantics in the Actions parser are not
# relied on: the ambiguity itself is refused. This file runs in the
# pr-standard job itself (from the .org-standard checkout of main), so the
# contract is enforced on every caller once merged, not only in this repo.
import re as _re

_ROUTING_EXPRESSION = (
    "${{ github.event.repository.private && 'self-hosted' || 'ubuntu-latest' }}"
)
_ROUTING_VALUE = _re.compile(
    r"^\$\{\{\s*github\.event\.repository\.private"
    r"\s*&&\s*'([^']*)'\s*\|\|\s*'([^']*)'\s*\}\}$"
)
_BLOCK_SCALAR = _re.compile(r"^[|>][+-]?[0-9]?\s*(?:#.*)?$")
_ESCAPES = {
    "0": "\0", "a": "\a", "b": "\b", "t": "\t", "\t": "\t", "n": "\n",
    "v": "\v", "f": "\f", "r": "\r", "e": "\x1b", '"': '"', "/": "/",
    "\\": "\\", " ": " ", "_": "\xa0",
}


class _Map(list):
    """A parsed block mapping: list of (key, key_style, value) entries."""


class _BlockScalar(str):
    """Opaque block-scalar content; never a key, never a routing value."""


def _refuse(reason: str) -> None:
    raise AssertionError(f"workflow outside admitted subset: {reason}")


def _parse_double_quoted(text: str) -> tuple[str, str]:
    out: list[str] = []
    i = 1
    while i < len(text):
        ch = text[i]
        if ch == '"':
            return "".join(out), text[i + 1:]
        if ch == "\\":
            i += 1
            if i >= len(text):
                break
            esc = text[i]
            if esc in _ESCAPES:
                out.append(_ESCAPES[esc])
            elif esc in ("x", "u", "U"):
                width = {"x": 2, "u": 4, "U": 8}[esc]
                digits = text[i + 1: i + 1 + width]
                if len(digits) != width or any(
                    c not in "0123456789abcdefABCDEF" for c in digits
                ):
                    _refuse(f"bad \\{esc} escape in double-quoted scalar")
                out.append(chr(int(digits, 16)))
                i += width
            else:
                _refuse(f"unknown escape \\{esc} in double-quoted scalar")
        else:
            out.append(ch)
        i += 1
    _refuse("unterminated double-quoted scalar")
    raise AssertionError("unreachable")


def _parse_single_quoted(text: str) -> tuple[str, str]:
    out: list[str] = []
    i = 1
    while i < len(text):
        ch = text[i]
        if ch == "'":
            if text[i + 1: i + 2] == "'":
                out.append("'")
                i += 2
                continue
            return "".join(out), text[i + 1:]
        out.append(ch)
        i += 1
    _refuse("unterminated single-quoted scalar")
    raise AssertionError("unreachable")


def _parse_key(content: str) -> tuple[str, str, str]:
    """Split one mapping line into (decoded key, key style, value text)."""
    if not content:
        _refuse("empty mapping line")
    first = content[0]
    if first in "&*!|>%@`":
        _refuse(f"indicator {first!r} in key position")
    if first in "{[":
        _refuse("flow collection in key position")
    if first == '"' or first == "'":
        if first == '"':
            key, rest = _parse_double_quoted(content)
            style = "double-quoted"
        else:
            key, rest = _parse_single_quoted(content)
            style = "single-quoted"
        rest = rest.lstrip(" ")
        if not rest.startswith(":") or (
            len(rest) > 1 and rest[1] not in " \t"
        ):
            _refuse(f"quoted key {key!r} not followed by a colon")
        return key, style, rest[1:].strip()
    for idx, ch in enumerate(content):
        if ch == ":" and (idx + 1 == len(content) or content[idx + 1] == " "):
            key = content[:idx].rstrip()
            if not key:
                _refuse("empty plain key")
            if any(c in key for c in "{}[],"):
                _refuse(f"flow punctuation in plain key {key!r}")
            if " #" in key:
                _refuse(f"comment inside plain key {key!r}")
            return key, "plain", content[idx + 1:].strip()
    _refuse(f"mapping line without a key colon: {content!r}")
    raise AssertionError("unreachable")


def _parse_inline_scalar(text: str) -> str:
    if not text or text.startswith("#"):
        _refuse("missing inline scalar")
    first = text[0]
    if first in "&*!":
        _refuse(f"anchor, alias, or tag in value position: {text!r}")
    if first in "{[":
        _refuse(f"flow collection in value position: {text!r}")
    if first in "|>%@`":
        _refuse(f"indicator {first!r} in value position: {text!r}")
    if text.startswith(("- ", "? ", ": ")):
        _refuse(f"structural indicator in value position: {text!r}")
    if first == '"' or first == "'":
        if first == '"':
            value, rest = _parse_double_quoted(text)
        else:
            value, rest = _parse_single_quoted(text)
        rest = rest.strip()
        if rest and not rest.startswith("#"):
            _refuse(f"trailing content after quoted scalar: {text!r}")
        return value
    plain = text.split(" #", 1)[0].rstrip()
    if ": " in plain or plain.endswith(":"):
        _refuse(f"colon inside plain scalar: {text!r}")
    return plain


class _Parser:
    def __init__(self, workflow_text: str) -> None:
        if "\t" in workflow_text:
            _refuse("tab character")
        self.lines: list[tuple[int, str]] = []
        for raw in workflow_text.splitlines():
            line = raw.rstrip("\r").rstrip()
            if not line.strip() or line.lstrip().startswith("#"):
                continue
            indent = len(line) - len(line.lstrip(" "))
            content = line[indent:]
            if (indent == 0 and content in ("---", "...")) or content.startswith("%"):
                _refuse(f"document marker or directive: {content!r}")
            self.lines.append((indent, content))

    def parse(self) -> _Map:
        if not self.lines:
            _refuse("empty workflow")
        value, idx = self._block(0, self.lines[0][0])
        if idx != len(self.lines):
            _refuse(f"unparsed trailing line: {self.lines[idx][1]!r}")
        if not isinstance(value, _Map):
            _refuse("top level is not a mapping")
        return value

    def _block(self, idx: int, indent: int) -> tuple[object, int]:
        if idx >= len(self.lines) or self.lines[idx][0] < indent:
            return None, idx
        if self.lines[idx][0] > indent:
            _refuse(f"unexpected indentation: {self.lines[idx][1]!r}")
        content = self.lines[idx][1]
        if content == "-" or content.startswith("- "):
            return self._sequence(idx, indent)
        return self._mapping(idx, indent)

    def _mapping(
        self, idx: int, indent: int, first: str | None = None
    ) -> tuple[_Map, int]:
        entries = _Map()
        seen: set[str] = set()
        while True:
            if first is not None:
                content, first = first, None
            elif (
                idx < len(self.lines)
                and self.lines[idx][0] == indent
                and self.lines[idx][1] != "-"
                and not self.lines[idx][1].startswith("- ")
            ):
                content = self.lines[idx][1]
                idx += 1
            else:
                break
            if content == "?" or content.startswith("? "):
                _refuse("explicit key")
            key, style, rest = _parse_key(content)
            if key == "<<":
                _refuse("merge key")
            folded = key.casefold()
            if folded in seen:
                _refuse(f"duplicate key {key!r} in one mapping")
            seen.add(folded)
            value, idx = self._value(idx, indent, rest)
            entries.append((key, style, value))
        return entries, idx

    def _value(
        self, idx: int, key_indent: int, rest: str
    ) -> tuple[object, int]:
        if rest == "" or rest.startswith("#"):
            if idx < len(self.lines):
                next_indent, next_content = self.lines[idx]
                if next_indent > key_indent:
                    return self._block(idx, next_indent)
                if next_indent >= key_indent and (
                    next_content == "-" or next_content.startswith("- ")
                ):
                    return self._sequence(idx, next_indent)
            return None, idx
        if _BLOCK_SCALAR.match(rest):
            parts: list[str] = []
            while idx < len(self.lines) and self.lines[idx][0] > key_indent:
                parts.append(self.lines[idx][1])
                idx += 1
            return _BlockScalar("\n".join(parts)), idx
        value = _parse_inline_scalar(rest)
        if idx < len(self.lines) and self.lines[idx][0] > key_indent:
            _refuse(
                "multi-line plain scalar or unexpected nested line: "
                f"{self.lines[idx][1]!r}"
            )
        return value, idx

    def _sequence(self, idx: int, indent: int) -> tuple[list, int]:
        items: list = []
        while (
            idx < len(self.lines)
            and self.lines[idx][0] == indent
            and (self.lines[idx][1] == "-" or self.lines[idx][1].startswith("- "))
        ):
            content = self.lines[idx][1]
            idx += 1
            after_dash = content[1:]
            rest = after_dash.lstrip(" ")
            content_col = indent + 1 + (len(after_dash) - len(rest))
            if rest == "" or rest.startswith("#"):
                if idx < len(self.lines) and self.lines[idx][0] > indent:
                    value, idx = self._block(idx, self.lines[idx][0])
                else:
                    value = None
            elif rest == "?" or rest.startswith("? "):
                _refuse("explicit key")
            else:
                try:
                    _parse_key(rest)
                except AssertionError:
                    value = _parse_inline_scalar(rest)
                    if idx < len(self.lines) and self.lines[idx][0] > indent:
                        _refuse(
                            "multi-line plain scalar in sequence: "
                            f"{self.lines[idx][1]!r}"
                        )
                else:
                    value, idx = self._mapping(idx, content_col, first=rest)
            items.append(value)
        return items, idx


def _count_keys(node: object, folded_name: str) -> int:
    if isinstance(node, _Map):
        return sum(
            (1 if key.casefold() == folded_name else 0)
            + _count_keys(value, folded_name)
            for key, _style, value in node
        )
    if isinstance(node, list):
        return sum(_count_keys(item, folded_name) for item in node)
    return 0


def _evaluate_routing(value: str, caller_private: bool) -> str:
    match = _ROUTING_VALUE.match(value)
    assert match is not None, (
        f"routing value must match the admitted grammar, got {value!r}"
    )
    when_private, when_public = match.groups()
    # Actions semantics: private (true) && '<label>' yields the label
    # when it is non-empty; otherwise the || branch yields its label.
    if caller_private and when_private:
        return when_private
    return when_public


def _route(workflow_text: str, caller_private: bool) -> str:
    tree = _Parser(workflow_text).parse()
    assert _count_keys(tree, "jobs") == 1, "exactly one jobs key in the tree"
    assert _count_keys(tree, "runs-on") == 1, (
        "exactly one runs-on key in the tree"
    )
    jobs = [entry for entry in tree if entry[0].casefold() == "jobs"]
    assert len(jobs) == 1 and jobs[0][0] == "jobs" and jobs[0][1] == "plain", (
        f"top-level jobs key must be the plain spelling, got {jobs!r}"
    )
    job_map = jobs[0][2]
    assert isinstance(job_map, _Map) and len(job_map) == 1, (
        f"exactly one job, got {job_map!r}"
    )
    _job_name, _job_style, job = job_map[0]
    assert isinstance(job, _Map), f"job body must be a mapping, got {job!r}"
    assert not any(key.casefold() == "uses" for key, _s, _v in job), (
        "job-level uses is refused: a reusable-workflow job has no "
        "runner routing, so this contract could not bind it"
    )
    routing = [entry for entry in job if entry[0].casefold() == "runs-on"]
    assert len(routing) == 1 and routing[0][0] == "runs-on" and (
        routing[0][1] == "plain"
    ), f"routing key must be the plain spelling, got {routing!r}"
    value = routing[0][2]
    assert isinstance(value, str) and not isinstance(value, _BlockScalar), (
        f"routing value must be an inline scalar, got {value!r}"
    )
    pair = (
        _evaluate_routing(value, caller_private=True),
        _evaluate_routing(value, caller_private=False),
    )
    assert pair == ("self-hosted", "ubuntu-latest"), (
        f"routing must evaluate to private=self-hosted, "
        f"public=ubuntu-latest, got {pair!r} from {value!r}"
    )
    return pair[0] if caller_private else pair[1]


def _workflow_text() -> str:
    root = pathlib.Path(__file__).resolve().parent.parent
    return (root / ".github" / "workflows" / "pr-standard.yml").read_text()


def _refused(mutated: str, caller_private: bool = True) -> bool:
    try:
        _route(mutated, caller_private=caller_private)
    except AssertionError:
        return True
    return False


def test_private_caller_routes_to_self_hosted():
    assert _route(_workflow_text(), caller_private=True) == "self-hosted"


def test_public_caller_routes_to_ubuntu_latest():
    assert _route(_workflow_text(), caller_private=False) == "ubuntu-latest"


def test_unconditional_ubuntu_latest_is_refused():
    # The pre-change shape: private jobs never start (billing annotation).
    mutated = _workflow_text().replace(_ROUTING_EXPRESSION, "ubuntu-latest")
    assert _refused(mutated), "unconditional ubuntu-latest was accepted"


def test_unconditional_self_hosted_is_refused():
    # The first proposed shape: public jobs queue forever (runner group
    # disallows public repositories).
    mutated = _workflow_text().replace(_ROUTING_EXPRESSION, "self-hosted")
    assert _refused(mutated, caller_private=False), (
        "unconditional self-hosted was accepted"
    )


def test_inverted_routing_is_refused():
    # Parses under the admitted grammar, evaluates to the inverted pair.
    inverted = (
        "${{ github.event.repository.private "
        "&& 'ubuntu-latest' || 'self-hosted' }}"
    )
    mutated = _workflow_text().replace(_ROUTING_EXPRESSION, inverted)
    assert _refused(mutated), "inverted routing was accepted"


def test_second_routing_key_spellings_are_refused():
    # Each shape was accepted by the previous line-prefix scan. Whether
    # the Actions parser honors a duplicate key is not assumed: the
    # contract refuses the ambiguity itself.
    base = _workflow_text()
    shapes = {
        "quoted-key duplicate": base.replace(
            "    steps:", '    "runs-on": ubuntu-latest\n    steps:'
        ),
        "space-before-colon duplicate": base.replace(
            "    steps:", "    runs-on : ubuntu-latest\n    steps:"
        ),
        "unicode-escaped key": base.replace(
            "    steps:", '    "runs\\u002don": ubuntu-latest\n    steps:'
        ),
        "second job quoted key": base
        + '\n  extra:\n    "runs-on": ubuntu-latest\n'
        + "    steps:\n      - run: echo hi\n",
        "explicit-key duplicate": base.replace(
            "    steps:",
            "    ? runs-on\n    : ubuntu-latest\n    steps:",
        ),
        "flow-mapping second job": base
        + "\n  extra: {runs-on: ubuntu-latest, steps: [{run: echo hi}]}\n",
        "escaped-letter key": base.replace(
            "    steps:", '    "runs-o\\u006e": ubuntu-latest\n    steps:'
        ),
        "hex-escaped key": base.replace(
            "    steps:", '    "\\x72uns-on": ubuntu-latest\n    steps:'
        ),
        "long-escaped hyphen key": base.replace(
            "    steps:", '    "runs\\U0000002don": ubuntu-latest\n    steps:'
        ),
        "anchor-alias key": base.replace(
            "    steps:",
            "    x-anchor: &k runs-on\n    *k : ubuntu-latest\n    steps:",
        ),
        "case-variant key": base.replace(
            "    steps:", "    Runs-On: ubuntu-latest\n    steps:"
        ),
        "tagged key": base.replace(
            "    steps:", "    !!str runs-on: ubuntu-latest\n    steps:"
        ),
        "merge-key second job": base
        + "\n  extra:\n    <<: *base\n    steps:\n      - run: echo hi\n",
        "second document": base + "\n---\njobs:\n  extra:\n    runs-on: ubuntu-latest\n",
        "block-scalar decoy, quoted real key": base.replace(
            "runs-on: " + _ROUTING_EXPRESSION, '"runs-on": ubuntu-latest'
        ).replace(
            "    steps:",
            "    steps:\n      - run: |\n          runs-on: "
            + _ROUTING_EXPRESSION,
        ),
    }
    for name, mutated in shapes.items():
        assert mutated != base, f"{name}: mutation did not apply"
        assert _refused(mutated), f"{name} was accepted"


def test_duplicate_jobs_and_job_uses_spellings_are_refused():
    # Each shape was accepted by the previous anchored-pattern scan and
    # refuted the PR in review on 2026-12-25. Keys are decoded by the
    # parser, so spelling and indentation cannot hide a second jobs key
    # or a job-level uses.
    base = _workflow_text()
    shapes = {
        "duplicate jobs, space before colon": base
        + "\njobs :\n  extra:\n    runs-on: ubuntu-latest\n",
        "duplicate jobs, quoted": base
        + '\n"jobs":\n  extra:\n    runs-on: ubuntu-latest\n',
        "duplicate jobs, single-quoted": base
        + "\n'jobs':\n  extra:\n    runs-on: ubuntu-latest\n",
        "duplicate jobs, case variant": base
        + "\nJobs:\n  extra:\n    runs-on: ubuntu-latest\n",
        "duplicate jobs, escaped letter": base
        + '\n"\\u006aobs":\n  extra:\n    runs-on: ubuntu-latest\n',
        "job uses, three-space indent": base.replace(
            "    steps:", "   uses: ./.github/workflows/x.yml\n    steps:"
        ),
        "job uses, quoted": base.replace(
            "    steps:", '    "uses": ./.github/workflows/x.yml\n    steps:'
        ),
        "job uses, space before colon": base.replace(
            "    steps:", "    uses : ./.github/workflows/x.yml\n    steps:"
        ),
        "job uses, case variant": base.replace(
            "    steps:", "    Uses: ./.github/workflows/x.yml\n    steps:"
        ),
        "job uses, escaped letter": base.replace(
            "    steps:",
            '    "\\u0075ses": ./.github/workflows/x.yml\n    steps:',
        ),
        "second job": base
        + "\n  extra:\n    runs-on: ubuntu-latest\n"
        + "    steps:\n      - run: echo hi\n",
        "routing key nested in step env": base.replace(
            "          PR_AUTHOR:",
            "          runs-on: ubuntu-latest\n          PR_AUTHOR:",
        ),
        "quoted jobs as the only jobs": base.replace("\njobs:", '\n"jobs":'),
        "case-variant routing key only": base.replace(
            "    runs-on:", "    Runs-On:"
        ),
        "duplicate steps key": base.replace(
            "    steps:",
            "    steps:\n      - run: echo hi\n    steps:",
        ),
    }
    for name, mutated in shapes.items():
        assert mutated != base, f"{name}: mutation did not apply"
        assert _refused(mutated), f"{name} was accepted"


def test_comments_and_block_scalars_are_not_keys():
    # The parser, unlike a text scan, does not count decoys: a routing
    # line inside a comment or a run block is content, not a key.
    base = _workflow_text()
    commented = base + "\n# runs-on: ubuntu-latest\n# jobs:\n"
    assert _route(commented, caller_private=True) == "self-hosted"
    blocked = base.replace(
        "run: python3 .org-standard/tests/test_check_pr_standard.py",
        "run: |\n          echo runs-on: ubuntu-latest\n          echo jobs:",
    )
    assert blocked != base
    assert _route(blocked, caller_private=False) == "ubuntu-latest"



if __name__ == "__main__":
    failures = 0
    for name, fn in sorted(globals().items()):
        if name.startswith("test_"):
            try:
                fn()
                print(f"PASS {name}")
            except AssertionError as exc:
                failures += 1
                print(f"FAIL {name}: {exc}")
    sys.exit(1 if failures else 0)
