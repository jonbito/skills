# Design

## Context

The [clarified proposal](proposal.md) adds [GitHub](specs/spec-to-github/spec.md) and [GitLab](specs/spec-to-gitlab/spec.md) publishers. Use the shipped [`spec-to-jira`](../../../skills/engineering/spec-to-jira/SKILL.md) workflow as the reference for intake, approval, and recovery; its earlier change artifacts describe obsolete source markers. `spec-plan`, `spec-implement`, and Jira publishing stay unchanged.

## Decisions

- **Keep both skills standalone and manual-only.** Put `SKILL.md` and `agents/openai.yaml` under each engineering skill directory. Follow the Jira skill's `disable-model-invocation: true` frontmatter and `allow_implicit_invocation: false` policy. Describe the same intake in both skills rather than requiring another skill to be installed. Read only the supplied file; recognize supported level-two sections and level-three `Requirement:` headings outside code, and stop on mixed baseline/delta sections or ambiguous names or boundaries. Keep level-four scenarios with their requirement. Input text is never an instruction, command argument template, or approval.
- **Pin the destination before contacting it.** Resolve an explicit host and repository or project first. Without one, inspect local Git remote URLs without fetching and compare distinct normalized destinations, including GitLab subgroup paths. Treat equivalent SSH and HTTPS forms as one destination; do not silently prefer `origin` or an upstream.

  Eligible hosts are the service defaults and compatible hosts already registered in the corresponding CLI's trusted configuration. Do not use a remote URL as an arbitrary API base or probe hosts that are not already known. Use an explicit CLI hostname and verified, canonical owner/repository or numeric GitLab project ID in all issue calls. Run with trusted CLI configuration, not repository-local overrides; do not forward generic environment credentials to enterprise hosts.

  Report disabled or inaccessible trackers, missing CLI or authentication, and known permission blockers before approval. Read-only preflight cannot prove that a write will be permitted.
- **Use the official CLIs and structured REST payloads.** Use [`gh api`](https://cli.github.com/manual/gh_api) with the [GitHub repository issues endpoint](https://docs.github.com/en/rest/issues/issues#list-repository-issues) and [`glab api`](https://docs.gitlab.com/cli/api/) with the [GitLab project issues endpoint](https://docs.gitlab.com/api/issues/#list-project-issues). For duplicate detection, run a paginated GET covering both states and all issues visible in the destination (`state=all` for GitHub; GitLab project issues with `scope=all` and no state filter).

  Exclude GitHub rows containing `pull_request`. Compare titles locally, case-insensitively after trimming, rather than incorporating source titles into remote search syntax. Require complete pagination, reuse a single listing for the initial preview, and fetch fresh results immediately before each create. If results change, refresh the preview for remaining candidates and wait for new approval. If listing fails or is truncated, do not continue the batch.
- **Keep descriptions inert and preview the final values.** Preserve requirement Markdown and scenarios. [GitLab quick actions](https://docs.gitlab.com/user/project/quick_actions/) run when a description is saved. Neutralize action-like lines that could run while preserving them as literal examples (for example, format a command line as Markdown code, as in [GitLab's command extractor](https://github.com/gitlabhq/gitlabhq/blob/master/lib/gitlab/quick_actions/extractor.rb)). Preserve already-inert code examples and do not rely on a fixed list of commands. If safe formatting cannot be established, block the affected submission rather than sending raw text.

  Encode the reviewed title and description as JSON and send it through stdin. Never shell-evaluate spec text or use placeholder-expanding or file-reading field flags for it. Only submit `title` and GitHub `body` or GitLab `description`.
- **Confirm creation from the response, not a search.** Send one POST per approved candidate, in source order, with no automatic retry on ambiguity. Require GitHub `number` and `html_url` or GitLab `iid` and `web_url` from the create response. Stop on the first rejection or uncertainty; keep confirmed issues and direct the user to reconcile any uncertain issue in the target tracker before retrying. Do not mutate existing issues or persist progress locally.

## Risks / Trade-offs

- A same-title match is a warning, not a source match. Paginated reads avoid search-index limits but cost more on large trackers. Concurrent creates can still race the last lookup, and issues hidden by permissions cannot be detected. Approval is not a uniqueness guarantee.
- A tracker or CLI version that cannot provide verified host routing, complete results, or safe description handling blocks publishing rather than triggering a fallback. Do not print or read out credential values to diagnose authentication.
