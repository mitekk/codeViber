#!/usr/bin/env python3
"""
SubagentStop hook — fires when a subagent finishes.
Reads CLAUDE_SUBAGENT_OUTPUT env var (if available) and registers
any artifact pointers into artifact-index.json.

Extend this script to parse structured subagent output once your
agents use a consistent artifact format.
"""

import json
import os
from datetime import datetime, timezone
from pathlib import Path

STATE_DIR = Path(__file__).parent.parent / "state"
ARTIFACT_INDEX = STATE_DIR / "artifact-index.json"


def load_index() -> list:
    if ARTIFACT_INDEX.exists():
        try:
            data = json.loads(ARTIFACT_INDEX.read_text())
            return data if isinstance(data, list) else data.get("artifacts", [])
        except Exception:
            return []
    return []


def save_index(index: list):
    ARTIFACT_INDEX.write_text(json.dumps({"artifacts": index}, indent=2))


def main():
    subagent_name = os.environ.get("CLAUDE_SUBAGENT_NAME", "unknown")
    timestamp = datetime.now(timezone.utc).isoformat()

    index = load_index()

    # Placeholder registration — extend to parse actual subagent output
    entry = {
        "subagent": subagent_name,
        "stopped_at": timestamp,
        "artifacts": [],  # populate by parsing subagent output
        "note": "stub — extend subagent_stop.py to extract artifact paths from output",
    }

    index.append(entry)
    save_index(index)

    print(f"[subagent_stop] registered stop for '{subagent_name}' at {timestamp}")


if __name__ == "__main__":
    main()
