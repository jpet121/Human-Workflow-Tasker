# Finish with cleanup

Run this final step after the working build passes tests and before delivery.

## Perform the cleanup

1. Capture the original code, tests, and docs totals; preserve a recoverable baseline and existing assertion meanings.
2. Apply the hard requirements below directly; remove unnecessary code, artifacts, and prose while preserving useful behavior.
3. Run existing tests and available checks; fix regressions without removing or weakening original assertions or requirements.
4. Show actual before-and-after results in the Codex visual dashboard, with code, tests, and docs separated.

Keep tests passing throughout cleanup.
Report conflicting requirements or unavailable verification explicitly; keep incomplete checks incomplete.
Stop when cleanup and verification finish; avoid repeated cosmetic passes.

## Keep the hard requirements

### Code simplicity

- Eliminate dead code and unused arguments.
- Eliminate unnecessary single-implementation abstractions and pure forwarding wrappers.
- Retain substantive behavior, required invariants, and necessary integration boundaries under the approved class policy.
- Limit functions to 40 lines, nesting depth to 3, and cyclomatic complexity to 8.
- Inline any helper or module below 25 lines unless reused at least 3 times.
- Preserve every original assertion in `test_*.py` and `REQUIREMENTS.md`; require passing actual tests.
- Preserve applicable Rust tests and their assertion meanings.

### Repository and artifact hygiene

- Eliminate exact duplicate files and near-duplicate files scoring above 80% similarity.
- Replace copies with supported path pointers; verify their consumers and destinations.
- Limit directory depth to 3.
- Eliminate orphaned files unreferenced by entrypoint docs or scripts.
- Eliminate committed `__pycache__` and `.log` artifacts.
- Consolidate fragmented `DBG-*.json` records into one lossless JSONL stream per run.
- Preserve protected content, required provenance, and original data.

### Prose compression

- Limit each prompt or documentation file to 120 lines.
- Limit each sentence to 20 words.
- Use imperative active voice.
- Eliminate narrative filler, hedging, and redundant explanations of code-enforced rules.
- Preserve necessary meaning and factual uncertainty.

## Show the actual outcome

Display the visual dashboard inline in Codex.
Show original and final bytes, lines, and file counts separately for code, tests, and docs.
Include other-file changes in total net savings; disclose test growth and unchanged or increased totals.
Show actual test results, preserved assertions, remaining violations, and unverified checks.
Distinguish measured hard limits from agent judgments about dead code, necessary boundaries, and prose quality.
Claim cleanup success only after substantive code and docs reductions, positive total net savings, and completed verification.
Report an already-clean build honestly when further safe reductions provide no benefit.
