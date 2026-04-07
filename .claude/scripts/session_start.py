#!/usr/bin/env python3
"""
SessionStart hook — fires on startup, resume, and compact.
Loads scaffold state and emits a concise re-entry summary to stdout.
Claude Code reads stdout from hooks and injects it into the session context.
"""

import json
import sys
from pathlib import Path

MODE = sys.argv[1] if len(sys.argv) > 1 else "startup"
STATE_DIR = Path(__file__).parent.parent / "state"


def load_json(path: Path) -> dict:
    if path.exists():
        try:
            return json.loads(path.read_text())
        except Exception:
            return {}
    return {}


def load_text(path: Path) -> str:
    if path.exists():
        return path.read_text().strip()
    return ""


def main():
    scaffold = load_json(STATE_DIR / "scaffold-state.json")
    gaps = load_json(STATE_DIR / "gap-queue.json")
    validator = load_json(STATE_DIR / "validator-status.json")
    summary = load_text(STATE_DIR / "project-summary.md")

    stage = scaffold.get("stage", "not-started")
    mode = scaffold.get("mode", "unknown")
    next_action = scaffold.get("next_action", "run /scaffold <requirement> to begin")
    open_gaps = gaps.get("gaps", [])
    blockers = [g for g in open_gaps if g.get("severity") == "blocker"]
    validator_status = validator.get("status", "not-run")

    lines = [
        f"[session:{MODE}] scaffold state loaded",
        f"  mode:           {mode}",
        f"  stage:          {stage}",
        f"  validator:      {validator_status}",
        f"  open gaps:      {len(open_gaps)} ({len(blockers)} blockers)",
        f"  next action:    {next_action}",
    ]

    if summary:
        lines.append(f"\nproject summary:\n{summary[:400]}")

    if blockers:
        lines.append("\nblockers:")
        for g in blockers[:5]:
            lines.append(f"  [{g.get('id','?')}] {g.get('title','?')} → {g.get('owner_skill','?')}")

    print("\n".join(lines))


if __name__ == "__main__":
    main()
