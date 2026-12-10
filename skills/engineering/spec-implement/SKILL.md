---
name: spec-implement
description: Implements a documented spec change and records verified checklist progress. Use when the user explicitly invokes spec-implement with a change ID or proposal path.
disable-model-invocation: true
---

# Implement a documented change

Examples: `spec-implement export-invoices` or `spec-implement spec/changes/export-invoices/proposal.md`.

## 1. Select and validate the handoff

1. Work from the target project's Git root, or its working directory outside Git. Require exactly one argument: a change ID matching `[a-z0-9]+(-[a-z0-9]+)*` in full or the exact project-relative `spec/changes/<change-id>/proposal.md` path with such an ID. If omitted, request a target even when only one proposal exists. Do not infer from recency, substitute another proposal, or create a replacement.
2. Resolve the selected change directory, proposal, checklist, and any spec or design artifacts against the real project root. Require the change directory to belong to the named change under `spec/changes/` and each artifact to resolve within that directory. Refuse missing or ambiguous proposals, aliases to a different change, and paths or symlinks that escape. On a selection error, explain it and make no project edits.
3. Before editing, require `Status: Clarified` and `None.` as the entire content of the proposal's `## Open Questions`; otherwise point to `spec-plan <change-id>`. Read `tasks.md` and require an ordered, numbered checklist with identifiable tasks, deliverables, and concrete verification. Read `specs/<capability-path>/spec.md` for each capability in the proposal (preserve nested paths), and read `design.md` if present. No spec deltas are required for `None (no behavior changes).`; no design is required unless the handoff calls for one. Do not create either. If required artifacts are missing or unusable, identify them and point to `spec-plan <change-id>` without editing.
4. Use the proposal for scope, the spec deltas for required behavior, the design for agreed technical choices, and the checklist for execution order and progress. Inspect relevant project instructions, code, tests, and baseline specs for context. If evidence conflicts with the handoff in a way that would change agreed scope, behavior, design, or order, report the conflict and return it to clarification or documentation rather than revising the plan or doing the conflicting work.

## 2. Implement and verify in order

- Start with the first unchecked task. Follow checklist order; don't skip a blocked task. Keep code, test, and documentation edits within the approved task and target project. Resolve write destinations before editing and preserve unrelated changes.
- Run the task's concrete verification against the implemented result. Fix in-scope failures and verify again. Only after observing verification pass, change that task's checkbox in `tasks.md` from `[ ]` to `[x]`, preserving the rest of the checklist, then advance. If a task remains blocked or verification fails or cannot run, leave it unchecked, preserve prior progress, report why, and stop before any later task.
- Checked tasks record prior progress; don't rerun their checks by default. Flag concrete evidence of drift if encountered, without silently resetting checkmarks or claiming current verification. If all tasks are already checked, report recorded completion without editing or rerunning checks by default.

## 3. Report progress

List tasks completed during this run, checks actually run and their results, and remaining unchecked work. For a blocked task, name the blocker and what must change before resuming with the same target.

The only change artifact you update is `tasks.md`, for checkmarks. Leave the proposal, spec deltas, design, and baseline specs unchanged. Do not require a separate spec workflow CLI, sync specs, archive the change, or commit automatically.
