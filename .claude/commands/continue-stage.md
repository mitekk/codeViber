---
description: Continue the current scaffold stage using saved state and current artifacts.
---

Continue the active scaffold stage.

Steps:
1. Read `.claude/state/scaffold-state.json` to determine current stage.
2. Read the matching checkpoint from `.claude/state/stage-checkpoints/`.
3. Read `.claude/state/artifact-index.json` for available artifacts.
4. Continue only the active stage — do not restart prior stages unless:
   - validator has a blocking gap tied to an earlier stage, or
   - requirements have changed
5. Dispatch only the subagents needed to advance the current stage.
6. Update scaffold state and checkpoint on completion.
7. Run `/validate` when the stage is nominally complete.

Arguments: $ARGUMENTS
