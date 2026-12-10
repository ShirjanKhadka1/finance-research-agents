"""Structural tests for the nine remaining agents (Round 24.3).

The nine agents the structural standard had not yet reached — the six
newest named in runbooks/agent-execution-contract.md §8 plus
ledger-controller, risk-stance-analyst, and filings-analyst — carry
all eleven sections after the Round 24.3 retrofit. The audit that
opened this round found the gap was wider than "nine lack LLM
flexibility": five of the nine also lacked a Deliverable format
section, and use-case-generator also lacked a Falsifier; both gaps
were closed in the same retrofit, so the test enforces all eleven
sections for all nine, as the 23.1 test does for the original ten.

All nine require an LLM: no rules-mode equivalent exists for any of
them in the companion toolkit (`toolkit/rules_mode.py` covers only
the NEPSE team and the five global personas), so the LLM-flexibility
check asserts the requirement instead of a rules-mode claim. Two of
the nine (statement-reconciler, ledger-controller) do mechanical
work that could in principle be deterministic rules — their files
say so honestly — but no such implementation exists, so as shipped
they still require an LLM.

No LLM is needed: these check the agent files' own structure.
"""

from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]

REMAINING_AGENTS = [
    "research-orchestrator",
    "data-scout",
    "news-sentiment-analyst",
    "statement-reconciler",
    "fpa-analyst",
    "use-case-generator",
    "ledger-controller",
    "risk-stance-analyst",
    "filings-analyst",
]

REQUIRED_SECTIONS = [
    "## Identity", "## Mission", "## Core rules", "## Workflow",
    "## Deliverable format", "## Example prompt", "## Inputs",
    "## Outputs", "## Success metrics", "## Falsifier",
    "## LLM flexibility",
]


@pytest.mark.parametrize("slug", REMAINING_AGENTS)
def test_agent_file_has_required_sections(slug):
    text = (ROOT / "agents" / f"{slug}.md").read_text(encoding="utf-8")
    assert text.startswith("---\nname: " + slug + "\n")
    for section in REQUIRED_SECTIONS:
        assert section in text, f"{slug} missing {section}"


@pytest.mark.parametrize("slug", REMAINING_AGENTS)
def test_agent_requires_llm_and_claims_no_rules_mode(slug):
    text = (ROOT / "agents" / f"{slug}.md").read_text(encoding="utf-8")
    lowered = text.lower()
    assert "any llm works" in lowered, f"{slug} does not state any-LLM works"
    assert "requires an llm" in lowered, f"{slug} does not state it requires an LLM"
    assert "no rules-mode equivalent" in lowered, (
        f"{slug} does not state there is no rules-mode equivalent"
    )


def test_research_orchestrator_falsifier_is_nonempty():
    text = (ROOT / "agents" / "research-orchestrator.md").read_text(
        encoding="utf-8"
    )
    falsifier = text.split("## Falsifier", 1)[1].split("## ", 1)[0]
    assert len(falsifier.strip()) > 100, (
        "research-orchestrator Falsifier is empty or a stub"
    )


def test_contract_section_8_records_round_24_3():
    text = (ROOT / "runbooks" / "agent-execution-contract.md").read_text(
        encoding="utf-8"
    )
    assert "Amendment, 2026-12-10 (Round 24.3)" in text
    assert "tests/test_remaining_agents.py" in text
