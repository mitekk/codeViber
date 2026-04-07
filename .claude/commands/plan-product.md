---
description: Dispatch product-designer to shape requirements into a concrete product spec.
---

Shape the product requirements.

Steps:
1. Pass the raw requirement from $ARGUMENTS (or load from scaffold state if empty).
2. Dispatch `product-designer` subagent with:
   - the raw requirement
   - any known constraints from scaffold state
3. Collect output:
   - actors and flows
   - scope and MVP cuts
   - acceptance criteria
4. Store result as an artifact in `.claude/state/artifact-index.json`.
5. Update `.claude/state/scaffold-state.json` stage to `product-defined` on success.
6. Summarize key decisions and open items in root.

Arguments: $ARGUMENTS
