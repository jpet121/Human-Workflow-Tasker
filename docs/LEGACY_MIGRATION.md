# Recover old decision records

Use this procedure when decisions exist only in WORK.md or several ledgers disagree. Keep List read-only.

1. Confirm the job, authorized scope and exact files. Copy the original checkpoint and every affected ledger to a new History/ revision. Reopen each copy and match SHA-256 before editing.
2. Locate the existing canonical ledger or create Jobs/label/decision.md. Keep equivalent names and record aliases. Map every prior ID to its origin and current entry. Reuse that mapping on retries.
3. Follow [the decision fields](DECISION_WRITING.md). Retain unknowns, rejected options, actual reasons and supersession links. Preserve conflicting texts and hold affected work for the responsible decision maker.
4. Reopen the saved ledger. Check each original choice against the mapping. Replace only the current decision section of WORK.md with references, impacts and next action. Preserve bugs, learning, status and history.
5. Compare outputs and handoffs against current authority. Mark prior assurance historical. Recheck affected items before restoring claims.

If interrupted, compare History/, WORK.md and the partially written ledger first. Resume at the first missing mapping. Restore a verified earlier copy separately if a write failed. Never overwrite later user changes to recover an older state.
