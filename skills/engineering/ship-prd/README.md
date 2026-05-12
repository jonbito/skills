# ship-prd

`ship-prd` ships every schedulable `AFK` issue for a PRD by running
`ship-issue` workers in isolated git worktrees, then integrating their commits
back into the orchestration branch in dependency order.

Use this workflow when a PRD has already been broken into local issue files in
`docs/issues/`, especially when those issues have `## Parent`, `## Type`, and
`## Blocked by` sections from the `to-issues` skill.

## Prerequisites

- Start from the branch that should receive the issue commits.
- Ensure the PRD and relevant issue files are not already dirty.
- Ensure `.worktrees/` is ignored by git.
- Confirm each issue has:
  - `## Type` set to `AFK` or `HITL`
  - `## Parent` referencing the PRD path
  - `## Blocked by` using backticked local issue paths for dependencies
- Keep dependency references machine-readable, for example:

```md
## Blocked by

- Blocked by `docs/issues/001-add-account-query.md`
```

Use `None - can start immediately` when an issue has no blockers.

## Plan the Work

When the `ship-prd` skill is active, the agent runs the planner script before
launching work. The script is bundled with the installed skill, so the agent
should invoke it by absolute path while keeping the project repo as the current
working directory.

To inspect the same plan manually from the repo root, run:

```sh
python3 /absolute/path/to/ship-prd/scripts/plan_ship_prd.py docs/prd/my-prd.md --concurrency 2
```

If the issues do not use PRD parent links yet, the skill can plan from an issue
directory instead. To inspect that manually, run:

```sh
python3 /absolute/path/to/ship-prd/scripts/plan_ship_prd.py docs/issues --concurrency 2
```

The planner reports:

- graph integrity errors that must be fixed first,
- the next ready batch,
- skipped `HITL` issues,
- blocked issues and reasons,
- projected dependency waves,
- deterministic branch and worktree names.

For machine-readable output:

```sh
python3 /absolute/path/to/ship-prd/scripts/plan_ship_prd.py docs/prd/my-prd.md --json
```

## Run a Batch

For each issue in the planner's ready batch:

1. Create the planner-named branch from the current orchestration `HEAD`.
2. Create the planner-named worktree under `.worktrees/ship-prd/...`.
3. Start a worker in that worktree with:

```text
Use `ship-issue` on docs/issues/NNN-issue-name.md.
```

Workers should produce one verified issue commit each. Do not ask workers to
resolve conflicts across issues.

## Integrate a Batch

After workers finish:

1. Return to the orchestration branch.
2. Merge or cherry-pick successful issue commits one at a time.
3. Stop if integration conflicts.
4. Rerun the planner.
5. Launch the next ready batch only after the previous batch is integrated.

Dependencies unlock when the blocking issue file has a `## Status` section that
contains `Complete in this commit`.

## Failure Handling

If a worker fails, let already-running workers finish, but do not launch new
workers. Integrate only successful commits when doing so is coherent.

Stop for human review on:

- graph integrity errors,
- merge or cherry-pick conflicts,
- failed worker verification,
- dirty orchestration-owned files,
- unparseable AFK dependencies,
- final verification failure.

## Finish the PRD

When all schedulable AFK issues are complete and integrated:

1. Run the repo's documented full checks, or the broadest bounded suite.
2. Update the PRD with `## Shipping Status`.
3. List completed issue paths and commits, skipped HITL issues, blocked issues,
   verification commands, and remaining work.
4. Commit the PRD status update separately with a `docs:` or `chore:` commit.

If `HITL` issues remain, report the PRD as partially shipped unless the PRD
explicitly says those issues are optional or follow-up work.
