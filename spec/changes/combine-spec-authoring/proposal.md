# Combine proposal, clarification, and documentation in one skill

Status: Clarified

## Why

The [spec workflow](../../../README.md#spec-workflow) requires users to invoke three skills and pass the change ID between them even when they want one outcome: a plan ready to implement. The proposal still needs to be reviewable on its own, for example while a stakeholder weighs in. Pausing and resuming the same workflow provides that review point without requiring separate commands.

## What Changes

- **BREAKING**: Replace the three public invocations (`spec-propose`, `spec-clarify`, and `spec-document`) with `spec-plan`, one manually invoked engineering skill. Users and automation must switch to `spec-plan`; do not retain the old commands as aliases.
- Start from a description or user story in chat, a file, or an attachment. Write a Draft proposal, then proceed to clarification without asking the user to run another command. Resume an existing change by ID or exact in-project proposal path; use the saved proposal to pick up unresolved questions or continue a confirmed change without reopening settled decisions.
- Keep the explicit confirmation gate. Ask only material questions, save agreed decisions in the proposal, and leave it Draft if approval is pending or a decision is blocked. Apply only glossary or ADR edits approved in the recap. Once the proposal is Clarified with no open questions, continue to documentation in the same workflow. If documentation uncovers a material conflict or new decision, return to clarification rather than documenting an assumption.
- Preserve the existing handoff: requirement deltas for behavior changes, `design.md` when needed, and an unchecked `tasks.md`. Do not overwrite conflicting artifacts without authorization, reset recorded implementation progress, run tasks, or edit application code. Keep `spec-baseline` separate; no OpenSpec CLI dependency or new workflow state files.

## Capabilities

### New Capabilities

None.

### Modified Capabilities

- `spec-authoring`: Start or resume a change and move from a Draft proposal through confirmed scope to implementation-ready documentation using one entry point.

## Impact

Consolidate the instructions, templates, and references from the three retired engineering skills into `spec-plan`. Update invocation examples, the [public catalog](../../../README.md), [engineering catalog](../../../skills/engineering/README.md), host metadata, [Claude plugin registration](../../../.claude-plugin/plugin.json), and `spec-baseline`'s pointer for requested changes. Existing target-project change directories remain usable without migration. The `spec-implement` handoff contract is unchanged.

## Source

The user requested in conversation that `spec-propose`, `spec-clarify`, and `spec-document` become one skill rather than three separately invoked stages.

## Decisions

- Use `spec-plan` as the only public skill for proposing, clarifying, and documenting a change.
- Supersede only the separate-planning-invocations constraint in the [earlier implementation proposal](../spec-implement/proposal.md#what-changes). Leave that proposal intact. Implementation remains a separate manual invocation and consumes the same handoff artifacts.

## Open Questions

None.
