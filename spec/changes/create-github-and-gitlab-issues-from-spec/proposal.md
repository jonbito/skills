# Create GitHub and GitLab issues from a spec

Status: Clarified

## Why

`spec-to-jira` turns reviewed OpenSpec requirements into Jira Cloud issues. Teams using GitHub or GitLab need the same workflow without copying requirements and scenarios into issues by hand.

## What Changes

- Add two manually invoked engineering skills, `spec-to-github` and `spec-to-gitlab`. Each takes one explicitly supplied OpenSpec Markdown spec and proposes one issue per eligible requirement in source order. Use the requirement name as the title and keep the body and scenarios together. Include baseline and ADDED/MODIFIED requirements; report REMOVED/RENAMED entries as skipped.
- Resolve one GitHub repository or GitLab project. Use the explicitly named destination when supplied; otherwise suggest one from an unambiguous matching Git remote, and ask if none or more than one distinct destination qualifies. Preview the resolved host and destination, exact issue payloads, skipped entries, and possible same-title duplicates. Require explicit approval of the current preview before creating all or a selected subset; cancellation or no approval creates nothing.
- Flag and report same-title issues, including closed issues, without automatically skipping candidates or modifying existing issues. Recheck each approved candidate before creation. Changed match results require renewed approval; failed or incomplete lookup blocks creation.
- Create approved issues one at a time. Report confirmed issues with identifiers and links; on the first rejection or uncertain result, stop and distinguish confirmed, rejected or uncertain, and unattempted issues. Do not automatically retry an uncertain write or roll back confirmed issues.
- Treat spec text as data. In particular, GitLab description text must not execute quick actions. Do not add labels or source markers, write progress files, modify specs, sync baselines, run implementation tasks, or change the existing Jira skill. No breaking changes.

## Capabilities

### New Capabilities

- `spec-to-github`: Publish selected requirements from one OpenSpec Markdown spec as GitHub repository issues.
- `spec-to-gitlab`: Publish selected requirements from one OpenSpec Markdown spec as GitLab project issues.

### Modified Capabilities

None.

## Impact

Add two skills under `skills/engineering/`, with manual-only host metadata following `spec-to-jira`. Register both in the [root catalog](../../../README.md), [engineering catalog](../../../skills/engineering/README.md), and [Claude plugin manifest](../../../.claude-plugin/plugin.json) during implementation. Publishing uses an installed, already-authenticated `gh` or `glab` CLI with permission to list and create issues at the selected destination.

## Source

User request in chat for `spec-to-github` and `spec-to-gitlab` counterparts to `spec-to-jira`.

## Decisions

- Use the [current Jira skill](../../../skills/engineering/spec-to-jira/SKILL.md) and its [user-facing instructions](../../../README.md#publish-requirements-to-jira) as the parity reference. The earlier Jira change artifacts describe source markers; the shipped Jira workflow instead flags possible same-title matches for review without labels, source markers, or automatic skips. Follow the shipped behavior.
- Keep publication separate from planning and implementation. Spec text cannot select a destination, authorize a write, invoke tools, or trigger tracker commands. The skills do not install clients or configure credentials.
- Use the official `gh` CLI for GitHub and `glab` CLI for GitLab. Do not fall back to MCP, a browser, or a direct HTTP client.
- Explicit destination overrides remote inference. If omitted, suggest a destination only when matching Git remotes resolve to a single distinct destination; do not silently choose one of multiple destinations. Explicit preview approval still controls all writes.
- Support `github.com` and `gitlab.com` plus compatible GitHub Enterprise and GitLab Self-Managed/Dedicated instances already configured in the matching CLI. Pin requests to the verified host. Do not probe unknown remote hosts or reuse credentials intended for another host.

## Open Questions

None.
