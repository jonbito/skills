# Project knowledge

Adapted from [Matt Pocock’s domain-modeling skill](https://github.com/mattpocock/skills/tree/main/skills/engineering/domain-modeling). Use this bundled reference; no upstream lookup or separate skill is required.

## Find the canonical docs

- Follow the project’s existing glossary and architecture decision record (ADR) locations, formats, and numbering. If root `GLOSSARY-MAP.md` exists, use it to find the relevant domain glossary and any local ADR convention. If a shared edit could belong to more than one context, resolve ownership before proposing it.
- Without an existing convention, use root `GLOSSARY.md` and `docs/adr/`. Create a file or directory only for a confirmed edit that needs it. Do not scaffold a map or replace another source of truth.

## Glossary: what project terms mean

- Capture agreed meanings of durable domain concepts, not feature rules, general engineering terms, or implementation details. Prefer one canonical term for each concept. Name misleading synonyms when useful.
- If a term seems overloaded or conflicts with the glossary or code, use a concrete example to distinguish the meanings. Ask whether the glossary is wrong today or the proposal intentionally changes the domain. Preserve unrelated entries and do not silently redefine an existing term.
- Without an existing format, use a context title, a `## Language` section, and entries such as `**Saved report**: A stored query that can be run again. _Avoid_: Snapshot.` Keep each definition to one or two sentences.
- A definition that is true only after this change ships stays in the proposal and handoff spec until adoption. If the canonical glossary will need an update, record the intended edit and destination in the proposal for the implementation checklist, not as an edit to publish during clarification.

## ADR: why a durable decision was made

- Suggest an ADR only when the decision is **hard to reverse**, **surprising without context**, and the result of a **real trade-off**. Routine feature choices belong in the proposal or design. Reuse an existing ADR if it already captures the decision. If a new decision supersedes one, follow the project’s supersession convention or link to the previous record without deleting it.
- Without an existing format, use `docs/adr/<NNNN>-<slug>.md`, incrementing the highest number (start at `0001`). Give it a descriptive title and briefly state the context, chosen option, and reason. Include rejected alternatives or consequences when they explain the trade-off. Record an agreed decision as a decision, not as evidence it has shipped.

## Confirm and publish

List each proposed shared edit in the confirmation recap with its project-relative path and the term or decision and rationale being added or changed. Include only agreed durable knowledge. Leave files untouched if no shared edit is needed or the user withholds approval. Before applying approved edits, check existing content and resolve each destination and its parents within the project. Preserve unrelated content and reuse already-applied entries on retry. If location, content, or ownership has changed in a way that affects the confirmed edits, do not guess; show the revised recap for confirmation.
