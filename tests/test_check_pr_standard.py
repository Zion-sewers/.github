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
# therefore defects, in opposite directions. The exact expression is the
# contract: any other shape fails here and needs its own review, instead
# of passing silently. This file runs in the pr-standard job itself (from
# the .org-standard checkout of main), so the contract is enforced on
# every caller once merged, not only in this repo.
_ROUTING_EXPRESSION = (
    "${{ github.event.repository.private && 'self-hosted' || 'ubuntu-latest' }}"
)


def _route(workflow_text: str, caller_private: bool) -> str:
    runs_on = [
        line.strip().removeprefix("runs-on:").strip()
        for line in workflow_text.splitlines()
        if line.strip().startswith("runs-on:")
    ]
    assert runs_on == [_ROUTING_EXPRESSION], (
        f"runs-on must be exactly {_ROUTING_EXPRESSION!r}, got {runs_on!r}"
    )
    # Actions && / || semantics on the one admitted expression:
    # private and 'self-hosted' (truthy) -> 'self-hosted';
    # not private -> 'ubuntu-latest'.
    return "self-hosted" if caller_private else "ubuntu-latest"


def _workflow_text() -> str:
    root = pathlib.Path(__file__).resolve().parent.parent
    return (root / ".github" / "workflows" / "pr-standard.yml").read_text()


def test_private_caller_routes_to_self_hosted():
    assert _route(_workflow_text(), caller_private=True) == "self-hosted"


def test_public_caller_routes_to_ubuntu_latest():
    assert _route(_workflow_text(), caller_private=False) == "ubuntu-latest"


def test_unconditional_ubuntu_latest_is_refused():
    # The pre-change shape: private jobs never start (billing annotation).
    mutated = _workflow_text().replace(_ROUTING_EXPRESSION, "ubuntu-latest")
    try:
        _route(mutated, caller_private=True)
    except AssertionError:
        return
    raise AssertionError("unconditional ubuntu-latest was accepted")


def test_unconditional_self_hosted_is_refused():
    # The first proposed shape: public jobs queue forever (runner group
    # disallows public repositories).
    mutated = _workflow_text().replace(_ROUTING_EXPRESSION, "self-hosted")
    try:
        _route(mutated, caller_private=False)
    except AssertionError:
        return
    raise AssertionError("unconditional self-hosted was accepted")


def test_inverted_routing_is_refused():
    inverted = (
        "${{ github.event.repository.private "
        "&& 'ubuntu-latest' || 'self-hosted' }}"
    )
    mutated = _workflow_text().replace(_ROUTING_EXPRESSION, inverted)
    try:
        _route(mutated, caller_private=True)
    except AssertionError:
        return
    raise AssertionError("inverted routing was accepted")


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
