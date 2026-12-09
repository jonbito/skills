---
name: spec-propose
description: Drafts a change proposal from a user-supplied description or user story. Use when starting a new specification change from an idea the user describes.
disable-model-invocation: true
---

# Propose a change

Example: `spec-propose` with “Add PDF invoice downloads for account admins. Use change ID `export-invoices`.”

## 1. Resolve the source and target

- Work from the target project's Git repository root, or its working directory if it is not a Git repo. Paths below are relative to that root.
- Write the draft from a description or user story the user supplies in the conversation, at an explicit file path, or as an attachment. Use any accompanying context. If the user hasn't provided a description or story, or an explicitly supplied source cannot be read, ask for the input and stop without writing. Do not infer a source from workspace files or substitute a different source for an explicit one.
- Accept one change ID matching `[a-z0-9]+(-[a-z0-9]+)*` in full. Ask for a corrected ID if an explicit ID is invalid; never interpret it as a path. Otherwise derive a short, action-oriented ID from the supplied description or story.
- The only write is `spec/changes/<change-id>/proposal.md`, creating parents as needed. Before writing, check the destination and its parents for symlinks or other resolution outside the project; stop if the write would escape the root. If the proposal already exists, leave it untouched and point to `spec-clarify <change-id>` for the same change or ask for a different ID for a distinct change. If the change directory exists with no proposal, use it only if empty (including hidden files); otherwise report the conflict and stop.

## 2. Draft the proposal

Read the project's existing glossary and relevant ADRs (`GLOSSARY.md` and `docs/adr/` by default). If `GLOSSARY-MAP.md` exists, follow it to the relevant domain docs. Use the project's canonical terms and respect recorded decisions; put material conflicts with the requested change in Open Questions rather than silently resolving them. Link to relevant shared docs instead of copying them, and leave them untouched.

1. Inspect relevant code and project docs, including any baselines at `spec/specs/<capability-path>/spec.md`, before choosing capabilities. Name durable behavior, not implementation tasks or the change ID. Use the full existing path for a baseline, including nested segments. Without a baseline, use a stable lower-kebab-case name in project vocabulary. Put introduced capabilities under New and existing capabilities whose behavior changes or is removed under Modified. If evidence is insufficient to classify an affected capability, record an open question instead of guessing. For no spec-level behavior change, use `None (no behavior changes).` under Capabilities in place of both subheadings.
2. Use the bundled [proposal template](templates/proposal.md), adapted from the [OpenSpec proposal format](https://github.com/Fission-AI/OpenSpec/blob/main/schemas/spec-driven/templates/proposal.md). Set `Status: Draft` on its own line. Capture the motivation, scoped outcomes and known exclusions, any `**BREAKING**` changes, and the affected surfaces and dependencies. Carry forward enough detail to resume from the proposal without the original conversation.
3. In Source, link in-project source files using Markdown paths relative to the proposal. Describe an attachment, external source, or conversation without embedding external paths. Never move, rewrite, or duplicate the original source.
4. Put established decisions in Decisions and consequential unknowns as bullets in Open Questions. Use `None.` in either section when empty. Replace template prompts with actual content; don't invent answers. `Draft` and `Clarified` are the only status values; the proposal itself is the workflow record.

Report the proposal path and `spec-clarify <change-id>` as the next step. Do not create any other artifact or start clarification or implementation here.
