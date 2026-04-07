#!/usr/bin/env python3
"""
PreCompact hook — fires before context compaction (manual or auto).
Writes a fresh project-summary.md snapshot from current scaffold state
so the summary survives compaction and is available at resume.
"""

import json
from datetime import datetime, timezone
from pathlib import Path

STATE_DIR = Path(__file__).parent.parent / "state"


def load_json(path: Path) -> dict:
    if path.exists():
        try:
            return json.loads(path.read_text())
        except Exception:
            return {}
    return {}


def main():
    scaffold = load_json(STATE_DIR / "scaffold-state.json")
    gaps = load_json(STATE_DIR / "gap-queue.json")
    validator = load_json(STATE_DIR / "validator-status.json")
    artifacts = load_json(STATE_DIR / "artifact-index.json")

    open_gaps = gaps.get("gaps", [])
    blockers = [g for g in open_gaps if g.get("severity") == "blocker"]

    summary_lines = [
        f"# Project Summary",
        f"",
        f"_Snapshot written by pre_compact hook at {datetime.now(timezone.utc).isoformat()}_",
        f"",
        f"## Scaffold state",
        f"- mode: {scaffold.get('mode', 'unknown')}",
        f"- stage: {scaffold.get('stage', 'not-started')}",
        f"- validator: {validator.get('status', 'not-run')}",
        f"- next action: {scaffold.get('next_action', '—')}",
        f"",
        f"## Open gaps ({len(open_gaps)} total, {len(blockers)} blockers)",
    ]

    for g in open_gaps[:10]:
        summary_lines.append(
            f"- [{g.get('severity','?')}] {g.get('id','?')}: {g.get('title','?')} → {g.get('owner_skill','?')}"
        )

    summary_lines += [
        f"",
        f"## Requirement summary",
        scaffold.get("requirement_summary", "_not set_"),
        f"",
        f"## Artifact count",
        f"- {len(artifacts) if isinstance(artifacts, list) else len(artifacts.get('artifacts', []))} artifacts registered",
    ]

    (STATE_DIR / "project-summary.md").write_text("\n".join(summary_lines))
    print("[pre_compact] project-summary.md updated")


if __name__ == "__main__":
    main()
