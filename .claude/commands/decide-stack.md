---
description: Dispatch tech-strategist to choose the most suitable stack and record the decision.
---

Decide the technology stack.

Steps:
1. Load the product spec from artifacts or pass raw context from $ARGUMENTS.
2. Dispatch `tech-strategist` subagent with:
   - product spec or requirement summary
   - existing codebase context if brownfield
   - any hard constraints (e.g., hosting, language, team expertise)
3. Collect output:
   - recommended stack with rationale
   - rejected alternatives and reasons
   - key tradeoffs
4. Store ADR to `docs/adr/` and register in `.claude/state/artifact-index.json`.
5. Update `.claude/state/scaffold-state.json` stage to `stack-decided` on success.
6. Summarize the decision in root (stack name, key choices, risks).

Arguments: $ARGUMENTS
