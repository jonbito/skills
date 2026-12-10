# Design

## Context

The [proposal](proposal.md) replaces three manual planning invocations with `spec-plan`. The [spec-authoring requirements](specs/spec-authoring/spec.md) keep the approval boundary and existing file formats. The [published workflow](../../../README.md#spec-workflow) and [`spec-implement`](../../../skills/engineering/spec-implement/SKILL.md) are integration points: the former publishes the commands, and the latter checks the handoff files rather than which command produced them.

## Decisions

- **One entry point owns phase transitions.** Put selection, drafting, clarification, and documentation in `skills/engineering/spec-plan/SKILL.md`. Keep the proposal, spec delta, design, and task templates under its `templates/` and the project knowledge guide under `references/`. Use those local assets rather than installing or invoking the old skills internally. Carry over the manual-only frontmatter and `agents/openai.yaml` policy so folding the stages together does not broaden invocation.
- **Resume from the proposal, not session state.** Drafting writes the proposal before the interview. On resume, a Draft uses its saved decisions and blockers; a Clarified proposal with no open questions starts documentation without replaying approval. A recap that is no longer available or no longer matches the proposal cannot provide approval. Newly discovered material decisions send the proposal back to Draft before any handoff writes. No additional state is needed to distinguish an incomplete handoff from a complete one: preflight the expected files against the approved proposal.
- **Preflight the whole handoff before refreshing any part.** Compare applicable and existing artifacts, including nested deltas, before writing in dependency order. Treat checkmarks as recorded implementation progress, not as a sign that an aligned checklist is stale. If a requested refresh cannot preserve the meaning of completed tasks, identify the conflict rather than carrying the checkmarks onto different work or resetting them.
- **Change guidance, not handoff consumers' behavior.** Retarget `spec-baseline`'s desired-change pointer and `spec-implement`'s not-ready guidance to `spec-plan`. Keep implementation selection, artifact readiness, execution, and progress rules unchanged. The [earlier approved implementation plan](../spec-implement/proposal.md) remains a record; only its separate-planning-invocations constraint is superseded.

## Risks / Trade-offs

- **Automatic continuation could be mistaken for automatic approval.** Make the current recap confirmation and the read-back of the Clarified proposal the boundary between user discussion and handoff writes. When new evidence invalidates the agreement, re-enter clarification rather than writing against the earlier approval.
- **Retired commands are a breaking distribution change.** Update the skill directories, both catalogs, plugin registration, and active cross-skill pointers together. Do not introduce aliases or duplicate stage registrations.

## Migration Plan

1. Add the complete `spec-plan` skill and assets, then switch the catalogs, manifest, examples, and active cross-skill pointers in the same rollout that removes the three old skill directories.
2. Users and automation replace the initial planning invocation with `spec-plan <description or story>` and resume existing changes with `spec-plan <change-id>` or the exact proposal path. No target-project file conversion is needed. Verify that existing Draft and Clarified changes still resume and that `spec-implement` accepts the same ready handoff.
3. To roll back the release, restore the three skill directories, catalog and manifest entries, and pointers together. The unchanged proposal and handoff formats remain usable by those commands; leave target-project artifacts and implementation checkmarks in place.
