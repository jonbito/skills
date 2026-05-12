---
name: ship-prd
description: Orchestrate shipping every schedulable AFK issue for one PRD using isolated worktrees, dependency-aware batches, ship-issue workers, integration checks, and a final PRD status commit. Use when the user asks to ship, implement, complete, or run a PRD with docs/issues/ issue files.
---

# Ship PRD

Ship all implementable issues for one PRD without handholding.

## Contract

- Accept a PRD path. If the user passes an issues directory instead, operate on
  every issue in that directory.
- Discover PRD issues by `## Parent` references to the PRD path.
- Process only `AFK` issues. Skip `HITL` issues and mark dependents blocked.
- Reuse [../ship-issue/SKILL.md](../ship-issue/SKILL.md) for each issue.
- Run isolated git worktree workers and integrate their commits serially.
- Default concurrency is `2` unless the user requests another limit.
- Stop launching new workers after the first worker, integration, graph, or
  verification failure. Let already-running workers finish.

## Plan the graph

From the target project repo root, run the bundled planner script from this
skill directory:

```sh
python3 /absolute/path/to/ship-prd/scripts/plan_ship_prd.py path/to/prd.md --concurrency 2
```

Resolve `/absolute/path/to/ship-prd` from the loaded skill location, not from
the target project. The planner expects the current working directory to be the
project repo root.

Use the script output as the scheduling source of truth. Fix graph integrity
errors before launching workers:

- dependency cycles,
- missing dependency files,
- dependencies outside the PRD issue set,
- unparseable `## Blocked by` prose for AFK issues.

Only dependencies written as backticked local issue paths, such as
`docs/issues/001-name.md`, are machine-actionable.

## Worktree orchestration

Use the current checked-out branch as the orchestration branch. Record
`git status --short` before starting and avoid unrelated dirty files. Stop if
the PRD, relevant issue files, or owned worktree paths are dirty.
Ensure `.worktrees/` is ignored by git before creating worker worktrees.

For each ready batch:

1. Create worker branches from the current orchestration `HEAD` using the
   planner's `ship-prd/<prd-slug>/<issue-slug>` branch names.
2. Add worktrees at `.worktrees/ship-prd/<prd-slug>/<issue-slug>`.
3. In each worktree, start a worker with: "Use `ship-issue` on
   `<issue-path>`." The worker owns only that issue's implementation and issue
   file update.
4. Wait for already-launched workers. A successful worker leaves one verified
   issue commit on its branch.
5. Integrate successful issue commits into the orchestration branch one at a
   time with merge or cherry-pick.

If integration conflicts, stop for HITL resolution. Do not ask workers to
resolve cross-issue conflicts blindly.

## Dependency progression

After every integrated batch, rerun the planner. Later batches start from the
new orchestration `HEAD`, so dependent issues see completed code, docs, and
issue statuses.

An issue dependency is complete only when the blocking issue file contains a
`## Status` section with `Complete in this commit`. Prefer validating that a
commit references the issue path.

## Failure policy

- If one worker fails, let already-running workers finish, integrate only
  coherent successful commits, and do not launch more workers.
- If a worker touches shared docs such as `CONTEXT.md` or ADRs, call that out in
  the report and integrate serially before launching dependent batches.
- If final verification fails, do not declare the PRD shipped and do not create
  the final PRD status commit.

## Final verification and PRD update

When no more AFK work is schedulable, run the repo's documented full checks or
the broadest bounded suite.

If final verification passes, update the PRD with a `## Shipping Status`
section listing:

- completed issue paths and commits,
- skipped HITL issues,
- blocked issues and reasons,
- final verification commands,
- remaining work.

Commit this PRD update separately with a `docs:` or `chore:` Conventional
Commit message. The PRD is shipped only when every PRD-linked AFK issue is
complete and integrated, all non-HITL dependencies are complete, final
verification passes, and the PRD records the result. If HITL issues remain,
report the PRD as partially shipped unless the PRD explicitly treats them as
optional or follow-up work.
