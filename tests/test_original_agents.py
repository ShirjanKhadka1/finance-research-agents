"""Structural tests for the ten original agents (Round 23.1).

The ten original agents (the sixteen-agent roster at contract time minus
the six newest named in runbooks/agent-execution-contract.md §8) carry
Inputs/Outputs/Success metrics/Falsifier since the Phase 9 retrofit
(28 Oct 2026). Round 23.1 completes them against the newer structural
standard the later test files enforce — the same REQUIRED_SECTIONS list
plus frontmatter — and records that they require an LLM: no rules-mode
equivalent exists for any of them in the companion toolkit
(`toolkit/rules_mode.py` covers only the NEPSE team and the five global
personas), so the LLM-flexibility check asserts the requirement instead
of a rules-mode claim.

No LLM is needed: these check the agent files' own structure.
"""

from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]

ORIGINAL_AGENTS = [
    "investment-researcher",
    "forensic-analyst",
    "financial-analyst",
    "valuation-analyst",
    "nepal-market-researcher",
    "world-market-researcher",
    "portfolio-forecast-analyst",
    "debate-analyst",
    "accuracy-auditor",
    "reality-checker",
]

REQUIRED_SECTIONS = [
    "## Identity", "## Mission", "## Core rules", "## Workflow",
    "## Deliverable format", "## Example prompt", "## Inputs",
    "## Outputs", "## Success metrics", "## Falsifier",
    "## LLM flexibility",
]


@pytest.mark.parametrize("slug", ORIGINAL_AGENTS)
def test_agent_file_has_required_sections(slug):
    text = (ROOT / "agents" / f"{slug}.md").read_text(encoding="utf-8")
    assert text.startswith("---\nname: " + slug + "\n")
    for section in REQUIRED_SECTIONS:
        assert section in text, f"{slug} missing {section}"


@pytest.mark.parametrize("slug", ORIGINAL_AGENTS)
def test_agent_requires_llm_and_claims_no_rules_mode(slug):
    text = (ROOT / "agents" / f"{slug}.md").read_text(encoding="utf-8")
    lowered = text.lower()
    assert "any llm works" in lowered, f"{slug} does not state any-LLM works"
    assert "requires an llm" in lowered, f"{slug} does not state it requires an LLM"
    assert "no rules-mode equivalent" in lowered, (
        f"{slug} does not state there is no rules-mode equivalent"
    )


def test_contract_section_8_records_phase9_and_round_23_1():
    text = (ROOT / "runbooks" / "agent-execution-contract.md").read_text(
        encoding="utf-8"
    )
    assert "Amendment, 2026-12-10" in text
    assert "Phase 9" in text
    assert "tests/test_original_agents.py" in text
