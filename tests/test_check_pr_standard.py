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
# parsed into its two literals and evaluated under Actions && / ||
# semantics for both caller visibilities. Swapped literals parse and then
# evaluate to the inverted pair, which is refused. Any other value shape
# (unconditional label, quoted scalar, trailing comment, different
# condition) is refused and needs its own review.
#
# The key scan does not claim to detect every YAML spelling of the key.
# That claim was made in the previous version and was refuted in review
# (2026-12-24): a double-quoted key with an escape for a letter, such as
# "runs-o\u006e":, was accepted as a second routing key, and so were an
# anchor/alias key and a case variant (reproduced 2026-12-25). A regex
# over YAML spellings is an open set and loses that game.
#
# Instead the contract admits a closed subset of YAML for this one file
# and refuses everything outside it, unparsed: no backslash escapes, no
# tabs, no anchors or aliases, no tags, no merge keys, no explicit keys,
# no flow mappings, no extra documents, no job-level uses. Inside that
# subset a key can only be written plain or quoted literally, so the
# scan below (case-insensitive, quoted or plain, space before the colon,
# anywhere in the file) counts every routing key the subset can express.
# A future edit that needs a refused mechanism needs its own review and
# a contract change, which is the point: fail closed, never guess.
# Duplicate-key semantics in the Actions parser are not relied on: any
# second routing key in the admitted subset is refused, and every
# mechanism that could encode one outside the subset is refused too.
# This file runs in the pr-standard job itself (from the .org-standard
# checkout of main), so the contract is enforced on every caller once
# merged, not only in this repo.
import re as _re

_ROUTING_EXPRESSION = (
    "${{ github.event.repository.private && 'self-hosted' || 'ubuntu-latest' }}"
)
# One routing key inside the admitted subset: plain or literally quoted,
# any case, optional space before the colon, at line start, after flow
# punctuation (flow itself is refused below; counted anyway), or as an
# explicit key (also refused below; counted anyway).
_ROUTING_KEY = _re.compile(
    r"""(?ix)
    (?:^|[\s{,?])
    ["']?
    runs-on
    ["']?
    \s* :
    """,
    _re.MULTILINE,
)
_ROUTING_VALUE = _re.compile(
    r"^\$\{\{\s*github\.event\.repository\.private"
    r"\s*&&\s*'([^']*)'\s*\|\|\s*'([^']*)'\s*\}\}$"
)
# Mechanisms outside the admitted subset, each refused wherever it
# appears in the file. The current workflow uses none of them; its only
# braces and ampersands are the routing expression itself.
_FORBIDDEN = (
    ("backslash escape", _re.compile(r"\\")),
    ("tab character", _re.compile(r"\t")),
    ("alias or glob marker '*'", _re.compile(r"\*")),
    ("tag marker '!'", _re.compile(r"!")),
    ("merge key '<<'", _re.compile(r"<<")),
    ("anchor '&' outside the routing expression", _re.compile(r"(?<!&)&(?!&)")),
    ("explicit key '?'", _re.compile(r"^\s*\?\s", _re.MULTILINE)),
    ("extra document marker", _re.compile(r"^(?:---|\.\.\.)\s*$", _re.MULTILINE)),
    ("job-level uses", _re.compile(r"^    uses:", _re.MULTILINE)),
    ("duplicate jobs key", _re.compile(r"^jobs:", _re.MULTILINE)),
)


def _assert_admitted_subset(workflow_text: str) -> None:
    for name, pattern in _FORBIDDEN:
        hits = pattern.findall(workflow_text)
        limit = 1 if name == "duplicate jobs key" else 0
        assert len(hits) <= limit, (
            f"workflow uses a refused mechanism: {name} "
            f"({len(hits)} occurrence(s)); extending the admitted "
            f"subset needs its own review"
        )
    # Flow mappings: braces are admitted only as the expression
    # delimiters ${{ and }}.
    stripped = workflow_text.replace("${{", "").replace("}}", "")
    assert "{" not in stripped and "}" not in stripped, (
        "workflow uses a refused mechanism: flow mapping brace "
        "outside the routing expression"
    )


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
    _assert_admitted_subset(workflow_text)
    key_lines = [
        line for line in workflow_text.splitlines() if _ROUTING_KEY.search(line)
    ]
    assert len(key_lines) == 1, (
        f"exactly one routing key in any spelling, got {key_lines!r}"
    )
    line = key_lines[0].strip()
    assert line.startswith("runs-on:"), (
        f"routing key must be the plain spelling, got {line!r}"
    )
    value = line.removeprefix("runs-on:").strip()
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
