---
description: Run delivery validation and update gap queue plus revalidation requirements.
---

Run delivery validation.

Steps:
1. Dispatch `delivery-validator` subagent (read-only — it must not patch implementation).
2. Collect result: `pass`, `pass-with-conditions`, or `fail`.
3. Update `.claude/state/validator-status.json` with result, timestamp, and blocking gap IDs.
4. Update `.claude/state/gap-queue.json` with any new or updated gaps.
5. If result is `fail`:
   - List blocking gaps with severity and assigned owner.
   - Recommend running `/fix-gap <gap-id>` for each blocker.
6. If result is `pass` or `pass-with-conditions`:
   - Update scaffold state stage to reflect validated checkpoint.
   - Summarize remaining conditional items if any.
