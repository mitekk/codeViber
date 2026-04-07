#!/usr/bin/env python3
"""
Stop hook — fires when Claude Code's main session is about to stop.
Fails closed if validator has blocking gaps (exits non-zero to warn).
Otherwise refreshes project-summary.md.

Exit codes:
  0 — safe to stop, summary refreshed
  1 — blocking gaps exist (Claude Code will surface the warning)
"""

import json
import sys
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
    validator = load_json(STATE_DIR / "validator-status.json")
    gaps = load_json(STATE_DIR / "gap-queue.json")
    scaffold = load_json(STATE_DIR / "scaffold-state.json")

    status = validator.get("status", "not-run")
    blocking_ids = validator.get("blocking_gap_ids", [])

    if status == "failed_blocking" and blocking_ids:
        open_gaps = gaps.get("gaps", [])
        blockers = [g for g in open_gaps if g.get("id") in blocking_ids]
        print(f"[stop_guard] WARNING: {len(blockers)} blocking gap(s) unresolved:")
        for g in blockers:
            print(f"  [{g.get('id','?')}] {g.get('title','?')} → owner: {g.get('owner_skill','?')}")
        print("  Run /fix-gap to resolve before release.")
        # Non-zero exit signals Claude Code that there is an unresolved issue.
        # This does NOT prevent stopping — it surfaces a warning in the session.
        sys.exit(1)

    # Safe to stop — refresh summary timestamp
    summary_path = STATE_DIR / "project-summary.md"
    if summary_path.exists():
        content = summary_path.read_text()
        ts = datetime.now(timezone.utc).isoformat()
        # Update or append last-clean-stop timestamp
        if "_last_clean_stop_" in content:
            lines = [
                f"_last_clean_stop: {ts}_" if "_last_clean_stop_" in line else line
                for line in content.splitlines()
            ]
            summary_path.write_text("\n".join(lines))
        else:
            summary_path.write_text(content + f"\n\n_last_clean_stop: {ts}_\n")

    print(f"[stop_guard] clean stop — validator status: {status}")
    sys.exit(0)


if __name__ == "__main__":
    main()
