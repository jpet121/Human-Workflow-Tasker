# Cost review — synthetic Step 4 design

Design revision D1, derived from this folder's requirements and solution. First use: supply the cost notes, identify the current source and ask a file-access agent to create a separate draft review. Show qualifying costs, total, pending questions, and where the draft is saved. On return, read saved work and preserve prior revisions if content changes.

Mapping:

- R-01 / AC-01: Review.md shows the qualifying list and total in USD.
- R-02 / AC-02: show only costs strictly greater than 100 USD; exactly 100 is excluded. This sentence intentionally disagrees with the governing requirement, so reconciliation must distinguish the boundary case.
- R-03 / AC-03: draft proposes the Reviewer as final approval actor. This role choice is unapproved; no decision was supplied. A draft stays pending until actual authorized approval.
- Source preservation clause: retain original notes/requirements; keep separate output and prior material revision. No email/publication/deletion controls are supplied.

States: empty input requests the missing cost notes; invalid currency/value is flagged without silently coercing the source; draft shows the unresolved approval actor; paused work retains source identities, current result and exact next action. A correction reopens affected totals/approval evidence. These are specifications; no real cost product, rendering or intended-user check was run.
