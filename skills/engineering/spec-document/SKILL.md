---
name: spec-document
description: Writes implementation-ready requirements, design, and a task checklist from a clarified change. Use when a proposal under spec/changes/ is confirmed and ready for documentation.
disable-model-invocation: true
---

# Document a change

Example: `spec-document export-invoices`.

## 1. Select and read the confirmed proposal

Use the target project's Git repository root, or its working directory if it is not a Git repo. Accept a single change ID matching `[a-z0-9]+(-[a-z0-9]+)*` in full or the exact proposal path `spec/changes/<change-id>/proposal.md` below that root. Without a target, proceed only if exactly one matching proposal exists. If several exist, list their IDs and ask the user to select one. If none exist or the explicitly selected proposal is missing, report it and point to `spec-propose`. If the requested path or proposal ownership is ambiguous or resolves outside the project, stop before writing. Do not infer the target from recency or create a replacement.

Require both `Status: Clarified` and `None.` as the entire content of `## Open Questions`. Otherwise write nothing and point to `spec-clarify <change-id>`. Treat the on-disk proposal as the approved scope and inspect relevant project docs, code, baseline specs, and test patterns. Fill in details supported by that evidence and consistent with the agreement. If new evidence contradicts the proposal or reveals a material decision about scope, behavior, architecture, or task order, report what needs clarification and stop before writing. Don't call it a design assumption to get past the gate.

Read the project's glossary and relevant ADRs (`GLOSSARY.md` and `docs/adr/` by default); follow `GLOSSARY-MAP.md` when present. Use canonical vocabulary and link to shared definitions or decision records where they inform the handoff instead of copying them. Treat shared docs as read-only. Use explicitly agreed future terminology for the changed behavior without presenting it as current.

## 2. Plan the artifacts and check for conflicts

- Scope all writes to `spec/changes/<change-id>/`, leaving the proposal unchanged. Resolve destinations and their existing parents before writing; stop if any write would escape the selected change directory or the project. `spec/specs/` is an optional read-only baseline; never scaffold or populate it. No status flags, schema, archive, or sync files.
- Plan one `specs/<capability-path>/spec.md` per agreed capability, preserving full nested paths. Skip specs for `None (no behavior changes).` Plan `design.md` only if work crosses module or service boundaries, introduces an architectural pattern or external dependency, materially changes a data model, involves security, performance, or migration complexity, or needs a non-obvious technical decision. Always plan `tasks.md`.
- Before writing anything, check existing `design.md`, `tasks.md`, and `specs/**/spec.md` in the change directory against applicability, format, and agreed scope. Keep complete, aligned files untouched, including user edits. If anything is stale or malformed, list the affected paths and stop unless the user explicitly authorizes updating those paths. If anything is obsolete, list what the user needs to remove and stop until they remove it; never delete artifacts yourself.

## 3. Write in dependency order

Write missing artifacts and refresh only explicitly authorized stale or malformed artifacts. Use the bundled templates; replace prompts and examples with project-specific content.

1. **Specs** — use the [delta spec template](templates/spec.md). Include `## Purpose` only for new capabilities and only the operation headings you use. Under ADDED and MODIFIED, use `### Requirement: <name>` with observable SHALL/MUST behavior and one or more `#### Scenario: <name>` blocks with WHEN and THEN bullets (GIVEN and AND when needed). Cover the agreed success, failure, and boundary outcomes.
   - **ADDED** covers new requirements, even in existing capabilities. **MODIFIED** gives the complete post-change requirement and still-applicable scenarios, not a fragment. If a baseline exists, preserve the exact requirement heading and unchanged content. Without one, write the complete agreed contract with names and current behavior grounded in project evidence; don't imply there was a baseline.
   - **REMOVED** names each requirement and records `**Reason**:` and `**Migration**:`. Say if no migration is needed. **RENAMED** lists each old and new name as FROM and TO. If a rename also changes behavior, include the full MODIFIED requirement under the old heading alongside the rename.
2. **Design** — when applicable, use the [design template](templates/design.md). Describe the code-grounded approach, material choices and why, risks and mitigations. Link to the proposal and applicable specs rather than repeating them. Keep Context and Decisions; omit other empty sections. Add Migration Plan only when rollout requires it and address rollback when applicable. Leave no implementation-shaping questions unresolved.
3. **Tasks** — use the [task checklist template](templates/tasks.md). Number groups and their unchecked entries in dependency order. Each entry needs a deliverable and concrete verification, with enough paths and expected outputs to execute without guessing. Refer to applicable requirements and design; follow existing test patterns where evidence supports them. Include owed tests and docs with their own group. Add cross-group verification last only if necessary.
   - If an agreed glossary edit must wait for the change to ship, include a task in the group that adopts the change. Name the glossary path, the agreed edit, and how to verify it. Don't perform the edit during documentation.

Re-read the final artifacts, including retained files, to check proposal coverage and consistent names, exclusions, and expected outcomes. Report written and retained paths and which optional artifacts were skipped. Stop at documentation readiness: don't execute checklist tasks, edit application code, or mark implementation work done.

Template formats adapted from OpenSpec: [delta spec](https://github.com/Fission-AI/OpenSpec/blob/main/schemas/spec-driven/templates/spec.md), [design](https://github.com/Fission-AI/OpenSpec/blob/main/schemas/spec-driven/templates/design.md), and [tasks](https://github.com/Fission-AI/OpenSpec/blob/main/schemas/spec-driven/templates/tasks.md). Use the bundled copies; no upstream lookup is needed.
