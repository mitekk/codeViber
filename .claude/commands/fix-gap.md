---
description: Route one or more validator gaps to the correct remediation owner and re-run validation afterward.
---

Fix a gap from the queue.

Steps:
1. Read `.claude/state/gap-queue.json`.
2. Identify the gap(s) matching $ARGUMENTS (gap ID, title, or "all-blockers").
3. Assign primary owner subagent based on `owner_skill` field.
4. Dispatch the owning subagent with:
   - gap ID and title
   - evidence and expected behavior
   - relevant artifact references
5. Update `.claude/state/artifact-index.json` with remediation output.
6. Re-run `/validate` automatically after remediation.
7. If re-validation still fails, update gap queue and report remaining blockers.

Arguments: $ARGUMENTS
