# Tasks

Implement the [clarified proposal](proposal.md) against the [spec-driven implementation requirements](specs/spec-driven-implementation/spec.md).

## 1. Add the implementation skill

- [x] 1.1 Write `skills/engineering/spec-implement/SKILL.md` with explicit target selection, artifact readiness checks, ordered execution, verification before checking off a task, stop behavior, and progress reporting as specified. Add `agents/openai.yaml` beside it under the skill directory's `agents/` subdirectory; follow [`spec-clarify`'s frontmatter](../../../skills/engineering/spec-clarify/SKILL.md) and [Codex metadata](../../../skills/engineering/spec-clarify/agents/openai.yaml) for manual-only invocation. Verify that the skill name matches its directory, `disable-model-invocation` is `true`, and `allow_implicit_invocation` is `false`.

## 2. Register and document the skill

- [x] 2.1 Add `spec-implement` to [`README.md`](../../../README.md), [`skills/engineering/README.md`](../../../skills/engineering/README.md), and [`.claude-plugin/plugin.json`](../../../.claude-plugin/plugin.json). Show an explicit change ID in the workflow example and explain that documentation still stops at the handoff; only manual implementation executes tasks, records progress, and edits project files. Verify that both catalog links resolve to the new `SKILL.md`, the manifest parses and contains the new skill directory once, and the workflow no longer claims the available stages end at documentation.

## 3. Verify the implementation workflow

- [x] 3.1 Exercise selection and readiness in a temporary target project in a supported host. Verify that a missing argument with exactly one proposal, a malformed ID, a proposal path resolving outside the project, a Draft proposal, and a missing required checklist or spec delta are refused without project edits. Verify that the explicit ID and exact proposal path each select a ready change; include a docs-only change with no spec delta or design and confirm neither is required or generated.
- [x] 3.2 Exercise resume and failure in a temporary ready change with a checked task, an unchecked task with an observable verification result, and a later task. Verify that the checked task's check is not rerun by default, a persistent verification failure leaves its task unchecked and the later task unstarted, and a resumed run with passing checks finishes the unchecked work in order. Invoke again with every task checked and verify that the report distinguishes recorded completion from fresh verification, no checks are rerun, and planning artifacts and baseline specs remain unchanged throughout. In a separate run, present concrete evidence of drift in a checked task and verify that the report identifies it without silently resetting the checkbox. Run without the OpenSpec CLI.
