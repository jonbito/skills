---
name: spec-clarify
description: Interviews the user about a draft change and records the agreement and any durable project knowledge. Use when a proposal under spec/changes/ needs clarification or its agreed scope and decisions need to be revisited.
disable-model-invocation: true
---

# Clarify a change

Example: `spec-clarify export-invoices`.

## 1. Select the proposal

Use the target project's Git repository root, or its working directory if it is not a Git repo. Accept a single change ID matching `[a-z0-9]+(-[a-z0-9]+)*` in full or the exact proposal path `spec/changes/<change-id>/proposal.md` below that root. Without a target, proceed only if exactly one matching proposal exists. If several exist, list their IDs and ask the user to select one. If none exist or the explicitly selected proposal is missing, report it and point to `spec-propose`. If the requested path or proposal ownership is ambiguous or resolves outside the project, stop before writing. Do not infer the target from recency or create a replacement.

Read the on-disk proposal. A plain rerun with `Status: Clarified` reports the proposal path and `spec-document <change-id>` without reopening it. If the user asks to revisit agreement or brings a material change, set it to `Status: Draft` before continuing and require a new confirmation. Write only the proposal and the glossary or ADR edits explicitly approved in step 3. Do not edit the source, baseline specs, or other project files.

## 2. Settle open decisions

1. Read the linked source when available and inspect relevant code, baseline specs under `spec/specs/`, and project docs. Use the bundled [project knowledge guide](references/project-knowledge.md) to find relevant glossaries and ADRs. Look up facts before asking questions. Treat the user-supplied source as intent and persisted Decisions as amendments. If the source is unavailable, resume from the proposal and ask only for material missing information. Surface unresolved conflicts with the source, code, or shared docs; test ambiguous terms with a concrete example rather than assuming a meaning.
2. Probe scope and exclusions, vocabulary, observable acceptance outcomes, boundary and error cases, compatibility, and technical trade-offs only when they could change the documented approach. Ask up to three independent questions per round. Give a recommendation and its reason for each, for example: “Should exports with no rows still include the header? I recommend yes so consumers can always identify the columns.” Ask dependent questions only after their prerequisites are settled. Wait for answers before continuing.
3. Record accepted decisions immediately under `## Decisions`. Update Why, What Changes, Capabilities, and Impact where the agreement changes them; don't append an interview transcript. Keep outstanding blockers in `## Open Questions` so a fresh session can resume without repeating settled questions. Recommendations, inferred defaults, and silence are not agreement. If an unavailable stakeholder must decide, leave the question open and the proposal Draft.
4. Use the guide to distinguish current domain language and durable architectural decisions from change-specific details. Keep candidates for shared docs in the proposal's Decisions as they are agreed; don't publish them yet. Record any glossary edit that must wait for the change to ship as an implementation obligation, not an edit for this stage.

## 3. Confirm the proposal

When nothing unresolved could change the requirements, approach, or task breakdown, set Open Questions to `None.` and recap the agreed scope and observable outcomes. Include the exact paths and substance of any shared glossary or ADR edits you propose to make now. Ask for explicit confirmation of that recap. For an already clear Draft, go straight to the recap. Leave the status Draft and shared docs untouched while awaiting confirmation.

Confirm only against a recap that matches the current proposal and planned shared edits. If resuming without that recap or if it no longer matches, present an up-to-date recap and ask again. After confirmation, apply only the approved shared edits as described in the guide and link to relevant shared docs from the proposal rather than duplicating their content. If an approved edit cannot be applied, report what remains and leave the proposal Draft; on retry, retain edits already applied. Mark the proposal `Status: Clarified` only once the approved edits are in place and Open Questions is `None.`. Report the proposal path, any shared docs updated, and `spec-document <change-id>` as the next step.

Interview method adapted from [Matt Pocock’s grilling skill](https://github.com/mattpocock/skills/blob/main/skills/productivity/grilling/SKILL.md).
