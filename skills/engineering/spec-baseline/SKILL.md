---
name: spec-baseline
description: Documents an existing project's domain language, architecture, and durable decisions. Use when establishing or refreshing shared project documentation for an existing codebase.
disable-model-invocation: true
---

# Document an existing project

Examples: `spec-baseline` to review the project's shared docs; `spec-baseline reporting and billing boundaries` to focus that review.

Use the target project's Git repository root, or its working directory if it is not a Git repo. Describe what exists today. Write only shared project documentation, not a catalog of capabilities or per-feature requirements. Use `spec-propose` for desired changes.

## 1. Find the shared docs and evidence

- Read the existing glossary, architecture overview, and relevant architecture decision records (ADRs). If root `GLOSSARY-MAP.md` exists, follow it to the relevant domain glossaries. Reuse the project's established shared doc locations, formats, and numbering outside `spec/`. If ownership is unclear or the only canonical document is under `spec/`, raise it rather than creating a parallel source of truth.
- With no focus, trace the main workflows, entry points, jobs, and integrations far enough to understand the system's purpose, component boundaries, data ownership, and terms. With a focus, trace that area and its relationships to the rest of the project; update the same shared docs, not a new feature document.
- Ground claims in repo-relative evidence from code, tests, configuration, operational docs, or decision history. Distinguish what those sources establish from what is merely observed or inferred. If sources disagree on a material point, show the discrepancy and ask; do not promote a suspected bug or undocumented rationale to settled fact. Use safe local observations only when inspection cannot resolve a material question. Do not contact live systems.

## 2. Propose only useful shared edits

| Document | Default location | Content |
|---|---|---|
| Domain glossary | Root `GLOSSARY.md` | Short definitions of agreed, durable project terms and any misleading synonyms. Use a `## Language` section if there is no established format. Keep implementation details out. |
| Architecture overview | `docs/architecture.md` | What the system does, how components and external systems fit together, who owns important data, and key flows or operational constraints. Link to evidence and the glossary rather than duplicating them. |
| ADRs | `docs/adr/<NNNN>-<slug>.md` | A verified decision, its context, and why it was made. Record one only when it was hard to reverse, surprising without context, and the result of a real trade-off. Cite the contemporaneous record or an explicit maintainer account; code alone establishes the choice, not its rationale. Link to an existing record instead of duplicating it. |

If no ADR numbering convention exists, increment the highest existing number, or start at `0001`.

Show each proposed path, the exact substance of its edits, the evidence, and any unresolved questions. Ask for explicit approval before writing. If some knowledge is unresolved, offer to write only the supported portions. If no edit is needed, report that and leave the project untouched.

## 3. Apply only approved edits

Confirm that approval matches the current preview and evidence; if the preview is missing or materially stale, present it again. Resolve approved destinations and their parents within the project before writing. Create files only when an approved edit needs them, and preserve unrelated content. Don't write anywhere under `spec/`, generate an inventory elsewhere, or edit source, tests, or config.

Check the resulting docs and links against the approval. Report written and retained paths and any open questions; do not archive, sync, or implement anything.
