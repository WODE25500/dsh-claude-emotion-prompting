"""Validate the dsh-claude-emotion-prompting skill.

Checks the SKILL.md has the required frontmatter, the 7 principles, the
attribution/pin, and that the connector references resolvable upstream paths.
Runs offline (no network) — it validates structure/paths, not live fetch.
"""
from __future__ import annotations

import re
from pathlib import Path

HERE = Path(__file__).resolve().parent.parent
SKILL = HERE / "skills" / "dsh-claude-emotion-prompting" / "SKILL.md"

PRINCIPLE_NAMES = [
    "Grant Permission to Fail",
    "Decompose Into Checkpoints",
    "Frame With Curiosity",
    "Invite Transparency",
    "Collaborate, Don't Command",
    "Acknowledge Difficulty",
    "Counteract Brooding Baseline",
]


def test_skill_frontmatter_and_principles():
    text = SKILL.read_text(encoding="utf-8")
    # YAML frontmatter present with name + upstream attribution + pinned commit.
    assert text.startswith("---"), "missing frontmatter"
    assert "name: dsh-claude-emotion-prompting" in text
    assert "upstream: \"https://github.com/OuterSpacee/claude-emotion-prompting\"" in text
    assert re.search(r"upstream_commit: \"[0-9a-f]{40}\"", text), "upstream not pinned to a commit"
    assert "upstream_license: \"MIT\"" in text
    # All 7 principles present as numbered headings ("### 1. Grant Permission to Fail").
    for i, name in enumerate(PRINCIPLE_NAMES):
        assert name in text, f"missing principle: {name}"
        assert f"### {i+1}. {name}" in text, f"missing numbered principle: {i+1}. {name}"
    assert "Connectors" in text


def test_connector_references_upstream_paths():
    import connectors.fetch_assets as conn

    assert conn.UPSTREAM == "OuterSpacee/claude-emotion-prompting"
    # Every connector path must exist as a real upstream file path (sanity).
    # We validate the format (relative, no leading slash, no absolute) offline.
    for path in conn.FILES:
        assert path.startswith(("examples/", "templates/", "docs/")), f"bad path: {path}"
        assert not path.startswith("/"), f"absolute path: {path}"


def test_skill_has_quickstart_and_anti_patterns():
    text = SKILL.read_text(encoding="utf-8")
    assert "Quickstart for any prompt" in text
    assert "Anti-patterns to avoid" in text
    assert "Source" in text
