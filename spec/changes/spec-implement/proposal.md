# Implement a documented spec change

Status: Clarified

## Why

The [spec workflow](../../../README.md#spec-workflow) stops after the requirements, optional design, and task checklist are written. Users can resume planning by change ID, but there is no corresponding skill to implement that plan or record verified progress. OpenSpec's Apply workflow shows how a checked-in plan can support implementation across sessions without a separate progress record.

## What Changes

- Add a manual-only `spec-implement` engineering skill that implements one documented change in the target project. Require an explicit change ID or exact in-project proposal path. Use the clarified proposal for agreed scope, `tasks.md` for execution order and progress, and the applicable spec deltas and design for behavior and constraints. A documented change can legitimately have no spec deltas or design; neither is required when omitted by `spec-document`.
- Resume at the first unchecked task and implement tasks in dependency order. For each task, apply the in-scope code, test, or documentation changes and run its verification before checking it off. If a task remains blocked or cannot be verified, leave it unchecked, report the blocker, and stop before later tasks. Report conflicts with the approved plan rather than quietly changing scope.
- Report completed work, checks run and their results, and any remaining work. Preserve progress in `tasks.md` so the same change can be resumed in a fresh session. Treat previously checked tasks as recorded progress, not fresh verification. If all tasks are checked, report recorded completion without rerunning checks by default. Flag concrete evidence that recorded progress no longer holds.
- Keep proposal, clarification, and documentation as separate invocations. Do not install or require OpenSpec, rewrite planning artifacts to fit the implementation, sync baseline specs, archive the change, or commit automatically.

## Capabilities

### New Capabilities

- `spec-driven-implementation`: Execute a documented change against its agreed requirements and resume from a checklist that records verified work.

### Modified Capabilities

None. `spec-document` still ends at documentation readiness; implementation starts only when the user invokes the new skill.

## Impact

Add `skills/engineering/spec-implement/SKILL.md` and register it in the [top-level catalog](../../../README.md), [engineering catalog](../../../skills/engineering/README.md), and [Claude plugin manifest](../../../.claude-plugin/plugin.json). The skill consumes the artifacts defined by [`spec-document`](../../../skills/engineering/spec-document/SKILL.md) and uses the target project's existing development and verification tools. Unlike the planning skills, it can change the target project's code, tests, and docs as called for by the approved tasks, as well as update task completion in `tasks.md`.

## Source

The user requested a new skill that implements a spec and named [OpenSpec](https://github.com/Fission-AI/OpenSpec/) as inspiration. Its [Apply workflow](https://openspec.dev/docs/quickstart#step-4-apply) is the reference for executing tasks and resuming from checklist progress.

## Decisions

- Build on the existing `spec/changes/` artifact format and manual invocation convention. OpenSpec is a workflow reference, not a dependency.
- Require an explicit change ID or exact proposal path even when only one proposal exists; implementation edits project files.
- Use existing checkmarks to resume, without reverifying completed tasks by default. Report concrete drift when found rather than claiming the old checks still pass.
- Stop at the first task that remains blocked or unverified. The checklist records order but doesn't establish that later tasks are independent.

## Open Questions

None.
