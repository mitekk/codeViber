---
description: Dispatch seo-expert to analyze search intent, audit technical SEO, and produce a prioritized action plan with implementation handoffs.
---

Run an SEO analysis.

Steps:
1. Load context from $ARGUMENTS or current scaffold state (product spec artifact if available).
2. Dispatch `seo-expert` subagent with:
   - product spec or requirement (from scaffold state or $ARGUMENTS)
   - any known URLs, page copy, codebase context, or existing SEO notes
3. Collect output:
   - keyword cluster and intent map
   - technical SEO findings
   - content and on-page findings
   - prioritized action plan with owner assignments
   - implementation handoffs for frontend-engineer and backend-engineer
4. Store result as an artifact in `.claude/state/artifact-index.json`.
5. Update `.claude/state/scaffold-state.json` stage to `seo-defined` on success.
6. Summarize key decisions and open items in root.

Arguments: $ARGUMENTS
