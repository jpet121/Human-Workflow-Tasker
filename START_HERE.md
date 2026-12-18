# Use Human Workflow Tasker

Open this folder in an agent that can read and write local files.
Supply current requirements, the simplest-solution handoff, and relevant sources through Input/ or their existing locations.
Use the same job throughout Steps 4–11.

## Start and return

**Start Step 4:**
> Read TASKER.md. Start Step 4 for "My job" using [selected sources].
> Preserve IDs and exclusions. Save the human-workflow design, Step 5 handoff, checks, and checkpoint.

**List only**

For a read-only summary, run `python3 list_jobs.py` here (Windows `py -3 list_jobs.py`). Exit 1 flags checkpoints needing inspection. Check unclear entries against WORK.md. This command reports saved text without validating current status.

> Follow AGENTS.md for List. Show recorded status without resuming.

**List and resume:**
> Read TASKER.md. List jobs, then resume "My job" from WORK.md within its recorded authority.
> Apply operative decisions and inspect changed inputs before continuing.

Find stage records in `Output/<job>/` and continuity in `Jobs/<job>/WORK.md`.
Find the built product at its selected location, defaulting to `Output/<job>/Build/`.

## Request the next stage

Use the stage's current preceding handoff and actual governing sources.
Insert the selected job and authorized stage in these prompts.

- `Read TASKER.md. Reconcile "My job" at Step 5 from its current Step 4 package.`
- `Read TASKER.md. Challenge "My job" at Step 6 using current governing originals and the Step 5 package.`
- `Read TASKER.md. Plan "My job" at Step 7 from the current baseline and Step 6 review.`
- `Read TASKER.md. Build "My job" at Step 8 from the current plan, handoff, and operative decisions.`
- `Read TASKER.md. Verify "My job" at Step 9 through actual normal entry and every promised current format/target.`
- `Read TASKER.md. Prepare Step 10 for "My job", then obtain genuine intended-person use and feedback.`
- `Read TASKER.md. Deliver "My job" locally at Step 11 within actual technical, human, and authority gates.`

For an external package, supply its location, project name, and actual stage evidence.
Expect precise partial or blocked scope when required inputs or gates remain missing.
Authorize a stage range explicitly when you want automatic continuation through available prerequisites.
Preserve pending human validation and full-acceptance limits during any independent partial delivery.

## Change a decision or report a problem

**Decision:**
> For "My job", record this decision: <change and scope>. My reason is <actual reason, if supplied>.
> Preserve the previous choice and apply the operative change before the next affected action.

Use the selected job ledger at `Jobs/<job>/decision.md`, or its documented existing canonical equivalent, for build choices.
Use root decision.md for lasting tasker operation.
Keep WORK references and applied/pending effects separate from the decision ledger.

**Bug:**
> For "My job", I expected <result> but observed <problem>. Investigate, make the smallest supported repair, and recheck it.

**Pause:**
> Pause this job; save completed work, pending issues, and the exact resume action.

Keep existing jobs and originals unless their actual action and contents receive explicit authorization.
Request Archive or Delete separately; review affected paths before either action.

## Try a safe example

> Read TASKER.md. Start "Weekly Brief Example" using Examples/Weekly Brief/ as synthetic practice data.
> Produce Step 4 design only; preserve the example's scope and avoid external actions.

Follow TASKER.md for stage methods. For file lookup see docs/FILES.md. For source-first checks follow docs/REVIEW_PROTOCOL.md.
