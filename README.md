# Human Workflow Tasker

Carry approved requirements through workflow design, testing and delivery so the team can trace decisions back to the original request.

**Who it helps**

Teams moving from a chosen solution to a working handoff.

## Why it matters

A design can miss what a person actually does during a task.

The review checks the user’s steps before the team builds and validates the result.

## Quick start

Gather reviewed requirements, the solution handoff and source files.

1. Open [TASKER.md](TASKER.md) with a file-capable agent.
2. Use the Step 4 request below with your file paths.

**Expected result**

The agent starts the workflow review with the supplied evidence.

## Limits

The process starts at Step 4. Complete the earlier decisions first.

## Help

See [the method](METHOD.md) for the remaining steps.

## Start

Clone or download this repository. Open the extracted folder in your agent.
Supply requirements, the solution handoff, and selected source locations:

```text
Read TASKER.md. Start Step 4 for "My job" using these requirements, solution, and selected sources.
Preserve IDs and exclusions. Save the workflow design, Step 5 handoff, checks, and checkpoint.
```

Read [START_HERE.md](START_HERE.md) for every stage, resume, decisions, bugs, and pause prompts.
Follow [TASKER.md](TASKER.md) in stage order.
Finish Step 8 with [the cleanup checklist](docs/FINAL_CLEANUP.md), existing tests, and an inline before-and-after visual.
Find continuity under `Jobs/<job>/` and stage results under `Output/<job>/`.
Let the agent create Input, Jobs, and Output when needed; Git omits empty folders.
Rehearse both handoffs with the [practice guide](docs/PRACTICE.md). Preserve the original [examples](Examples/).

Record each build's decisions in its canonical job ledger and apply changes before the next affected action.
Preserve actual reasons, prior choices, source identities, bugs, and applicable advisory lessons.
Require fresh source-first review and repair at each authorized build stage.
Keep genuine intended-person validation, owner approval, and external release authority separate.
Read [the file map](docs/FILES.md) and [review protocol](docs/REVIEW_PROTOCOL.md).
Use each job's WORK.md for current status; infer no product acceptance from reusable-method maintenance.

Keep books, private jobs, outputs, source-review snapshots, and historical archives outside source publication.
Supply relevant sources locally; preserve their originals.
Start with [Requirements Tasker](https://github.com/jpet121/Requirements-Tasker)
and [Simplest Solution](https://github.com/jpet121/Simplest-Solution-Tasker) when earlier handoffs are missing.
