# Skills

Reusable agent skills for daily engineering and productivity workflows. The
public catalog is grouped into engineering skills for code work and productivity
skills for everyday agent workflow tools.

## Quickstart

Install the public skills with:

```sh
npx skills@latest jonbito/skills
```

## Repository layout

Each skill starts at `skills/<bucket>/<name>/SKILL.md`. Templates,
references, and host metadata, when present, live in the same skill directory.

The [contributor rules](AGENTS.md) require engineering and productivity
skills to be listed in this README, their bucket README, and the
[Claude plugin manifest](.claude-plugin/plugin.json). Personal skills are
listed in their bucket README but excluded from this README and the manifest.

The host agent follows the skill instructions. For the spec workflow,
the target project owns its shared docs and change artifacts.

## Spec workflow

These skills are manual-only: invoke each one yourself. The examples use OMP
syntax. In Claude Code, use `/spec-baseline` (or `/jon-skills:spec-baseline` if
installed as a plugin); in Codex, use `$spec-baseline`. The other skills follow
the same naming convention.

### Baseline an existing codebase

Start with `/skill:spec-baseline` to document what an existing project does,
or add a focus such as `/skill:spec-baseline reporting and billing boundaries`.
Review the proposed edits and evidence before approving them. The skill
maintains shared docs: a root `GLOSSARY.md`, an architecture overview under
`docs/`, and ADRs under `docs/adr/` when their rationale is known. It follows
existing documentation conventions and doesn't write anything under `spec/`.

### Propose a change

Start in the project you want to change. Invoke `spec-propose` and describe the
change in chat, or supply a user story as a file or attachment. The agent writes
the proposal; you don't need to prepare one or use a particular filename.

1. **Propose** — `/skill:spec-propose Add PDF invoice downloads for account admins.`
   The agent writes a Draft `spec/changes/<change-id>/proposal.md` with scope,
   impact, and open questions. It gives you the change ID for the next step.
2. **Clarify** — `/skill:spec-clarify export-invoices` (use your change ID).
   Answer the agent's questions about scope and expected behavior. It records
   decisions in the proposal and marks it `Clarified` only after you confirm
   the recap. If the recap includes edits to the shared glossary or an
   architecture decision record (ADR), it makes only the edits you approve.
3. **Document** — `/skill:spec-document export-invoices`.
   The agent turns the clarified proposal into requirements under `specs/` for
   behavior changes, a `design.md` when needed, and an unchecked `tasks.md`
   checklist with verification steps. These files go in the change directory.

You can resume in a fresh session with the change ID. The workflow stops at
the documentation handoff: it doesn't run the tasks, edit application code,
or require the OpenSpec CLI.

## Engineering

- [code-review](skills/engineering/code-review/SKILL.md) - Review changes against repository standards and the originating spec using parallel review passes.
- [commit](skills/engineering/commit/SKILL.md) - Create or draft Conventional Commits messages for staged changes.
- [spec-baseline](skills/engineering/spec-baseline/SKILL.md) - Document an existing project's domain language, architecture, and durable decisions.
- [spec-propose](skills/engineering/spec-propose/SKILL.md) - Draft a change proposal from a description or user story.
- [spec-clarify](skills/engineering/spec-clarify/SKILL.md) - Clarify a proposal and capture agreed project language and durable decisions.
- [spec-document](skills/engineering/spec-document/SKILL.md) - Write requirements, design when needed, and an implementation checklist from an agreed proposal.

## Productivity

- [caveman](skills/productivity/caveman/SKILL.md) - Switch to ultra-compressed communication while preserving technical accuracy.
- [write-a-skill](skills/productivity/write-a-skill/SKILL.md) - Create agent skills with proper structure, progressive disclosure, and supporting resources.
