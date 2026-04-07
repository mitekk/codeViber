---
description: Resume the current scaffold run from saved state, active stage, and remediation queue.
---

Resume the scaffold workflow.

Steps:
1. Read `.claude/state/scaffold-state.json`.
2. Read `.claude/state/project-summary.md`.
3. Read `.claude/state/gap-queue.json` if present.
4. Read `.claude/state/validator-status.json` if present.
5. Announce:
   - current mode (greenfield / brownfield / repair)
   - current stage
   - unresolved gaps (count + severity)
   - next recommended action
6. Continue from the latest checkpoint instead of rebuilding prior stages.
7. If validator status is `failed_blocking`, route directly to `/fix-gap`.

Arguments: $ARGUMENTS
