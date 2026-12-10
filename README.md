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

### Plan a change

Start in the project you want to change:
`/skill:spec-plan Add PDF invoice downloads for account admins.`
You can also supply a story as a file or attachment.

The skill writes a Draft `spec/changes/<change-id>/proposal.md` and asks up
to three material questions per round. Your answers update the proposal and
shape the next round; follow-ups wait until the decisions they depend on are
settled. The skill waits for you to confirm the recap and applies only glossary
or architecture decision record (ADR) edits you approve.
After confirmation it writes requirement deltas for behavior changes,
`design.md` when needed, and an unchecked `tasks.md` in the change directory.
You don't need to invoke a new command between these steps.

Resume a saved change with `/skill:spec-plan export-invoices` (use your change
ID) or pass the exact proposal path. A confirmed change resumes at documentation
without reopening settled decisions unless new information changes the scope.

### Implement a documented change

Invoke `/skill:spec-implement export-invoices` once the handoff is ready.
It works through `tasks.md` in order, checking off each task only after
verification passes. If a task is blocked or unverified, it stops before
starting later tasks. Invoke it with the same change ID to resume.

`spec-plan` stops at the handoff. Only `spec-implement` executes tasks and
records implementation progress. Neither skill requires a separate spec workflow CLI.

### Publish requirements to Jira

Invoke `/skill:spec-to-jira spec/changes/export-invoices/specs/invoices/spec.md`
to turn selected requirements from one OpenSpec Markdown file into Jira Cloud
issues. This is separate from planning and implementation.

Use a configured Atlassian Rovo MCP connection with permission to search and
create issues in the destination project. Review the destination and ticket
contents, then explicitly approve all or a subset. The skill doesn't set Jira
labels. It flags same-title issues for review but doesn't automatically skip
them; check these matches before approving a rerun.

### Publish requirements to GitHub or GitLab

Run one of these commands with a single OpenSpec Markdown file:

```text
/skill:spec-to-github spec/changes/export-invoices/specs/invoices/spec.md
/skill:spec-to-gitlab spec/changes/export-invoices/specs/invoices/spec.md
```

Use an already-authenticated `gh` or `glab` CLI with permission to list and
create issues. The skills support GitHub.com and GitLab.com as well as
compatible enterprise hosts already configured in the matching CLI.

To name the destination, use `--repo OWNER/REPO` for GitHub or
`--project GROUP/SUBGROUP/PROJECT` for GitLab. On an enterprise host, pass the
full HTTPS repository or project URL. If no destination is supplied, the
skill suggests one only when matching Git remotes identify a single repository
or project; otherwise it asks.

Review the destination and exact issue contents, then explicitly approve all
or specify selection IDs. Same-title issues, including closed ones, are
flagged as possible duplicates, not automatically skipped. An empty lookup
doesn't prove a requirement was never published. To create a flagged
candidate, explicitly approve its ID or approve all including flagged
candidates. Publishing is separate from planning and implementation.

## Engineering

- [code-review](skills/engineering/code-review/SKILL.md) - Review changes against repository standards and the originating spec using parallel review passes.
- [commit](skills/engineering/commit/SKILL.md) - Create or draft Conventional Commits messages for staged changes.
- [research](skills/engineering/research/SKILL.md) - Investigate a question using primary sources and save cited findings in a Markdown file.
- [spec-baseline](skills/engineering/spec-baseline/SKILL.md) - Document an existing project's domain language, architecture, and durable decisions.
- [spec-plan](skills/engineering/spec-plan/SKILL.md) - Propose, clarify, and document a change in one resumable workflow.
- [spec-implement](skills/engineering/spec-implement/SKILL.md) - Implement a documented change and resume from verified checklist progress.
- [spec-to-jira](skills/engineering/spec-to-jira/SKILL.md) - Turn approved OpenSpec requirements into Jira Cloud issues.
- [spec-to-github](skills/engineering/spec-to-github/SKILL.md) - Turn approved OpenSpec requirements into GitHub repository issues.
- [spec-to-gitlab](skills/engineering/spec-to-gitlab/SKILL.md) - Turn approved OpenSpec requirements into GitLab project issues.

## Productivity

- [caveman](skills/productivity/caveman/SKILL.md) - Switch to ultra-compressed communication while preserving technical accuracy.
- [write-a-skill](skills/productivity/write-a-skill/SKILL.md) - Create agent skills with proper structure, progressive disclosure, and supporting resources.
