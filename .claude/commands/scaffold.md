---
description: Start a scaffold orchestration run from a requirement and optional codebase context.
---

Start a new scaffold run.

Steps:
1. Summarize the requirement and current codebase context from $ARGUMENTS.
2. Determine execution mode: greenfield, brownfield, or repair.
3. Create a stage plan (product → seo [optional, skip for internal tools] → stack → architecture → implementation → validation).
4. Dispatch only the minimum necessary specialist subagents for the current stage.
5. Write or update:
   - `.claude/state/scaffold-state.json`
   - `.claude/state/project-summary.md`
   - `.claude/state/artifact-index.json`
6. Keep root context under 60%.
7. After each stage, run `/validate` before advancing.

Arguments: $ARGUMENTS
