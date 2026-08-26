#!/usr/bin/env python3
"""Fetch the upstream EIP assets (system prompts, CLAUDE.md configs, templates,
docs, scenarios) into a local directory.

Upstream: https://github.com/OuterSpacee/claude-emotion-prompting (MIT)
Default ref: main (pinned in SKILL.md metadata upstream_commit).

Usage:
    python connectors/fetch_assets.py --out ./assets
    python connectors/fetch_assets.py --ref ffd11b... --out ./assets
"""
from __future__ import annotations

import argparse
import json
import os
import urllib.request
from pathlib import Path

UPSTREAM = "OuterSpacee/claude-emotion-prompting"
DEFAULT_REF = "main"
API = "https://api.github.com"

FILES = [
    "examples/system-prompts/general-purpose.md",
    "examples/system-prompts/coding-partner.md",
    "examples/system-prompts/research-assistant.md",
    "examples/system-prompts/creative-collaborator.md",
    "examples/system-prompts/code-review.md",
    "examples/claude-code-configs/CLAUDE.md.general",
    "examples/claude-code-configs/CLAUDE.md.startup",
    "examples/claude-code-configs/CLAUDE.md.research",
    "examples/claude-code-configs/CLAUDE.md.production",
    "templates/system-prompt-builder.md",
    "templates/claude-md-builder.md",
    "docs/PRINCIPLES.md",
    "docs/ANTI_PATTERNS.md",
    "docs/INTEGRATION_GUIDE.md",
    "docs/RESEARCH_SUMMARY.md",
    "examples/scenarios/debugging-session.md",
    "examples/scenarios/handling-ambiguity.md",
    "examples/scenarios/impossible-task.md",
]


def _get(url: str, token: str = "") -> bytes:
    req = urllib.request.Request(url, headers={"User-Agent": "dsh-eip-connector", "Accept": "application/vnd.github+json"})
    if token:
        req.add_header("Authorization", f"Bearer {token}")
    with urllib.request.urlopen(req) as resp:
        return resp.read()


def fetch_file(ref: str, path: str, token: str = "") -> str:
    url = f"{API}/repos/{UPSTREAM}/contents/{path}?ref={ref}"
    data = json.loads(_get(url, token))
    import base64
    return base64.b64decode(data["content"]).decode("utf-8", "replace")


def main(argv: list[str] | None = None) -> int:
    p = argparse.ArgumentParser(description="Fetch EIP upstream assets.")
    p.add_argument("--out", default="./assets", help="destination directory")
    p.add_argument("--ref", default=DEFAULT_REF, help="upstream ref / commit (default main)")
    p.add_argument("--token", default=os.environ.get("GITHUB_TOKEN", ""), help="GitHub token (optional; public repo)")
    args = p.parse_args(argv)

    outdir = Path(args.out)
    outdir.mkdir(parents=True, exist_ok=True)
    fetched = 0
    for path in FILES:
        try:
            content = fetch_file(args.ref, path, args.token)
        except Exception as exc:  # noqa: BLE001
            print(f"  skip {path}: {exc}")
            continue
        dest = outdir / path
        dest.parent.mkdir(parents=True, exist_ok=True)
        dest.write_text(content, encoding="utf-8")
        fetched += 1
        print(f"  fetched {path}")
    print(f"fetched {fetched}/{len(FILES)} files -> {outdir}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
