# Create Jira tickets from a spec

Status: Clarified

## Why

Turning a spec into a Jira backlog by hand requires copying each requirement and deciding where it belongs. A dedicated skill can create tickets at requirement granularity without changing the source spec.

## What Changes

- Add a separately invoked `spec-to-jira` engineering skill that takes one explicitly supplied OpenSpec-style Markdown spec. Each eligible requirement maps to one Jira Cloud issue: the name supplies its summary, and the requirement body and scenarios supply its description. Baseline requirements and ADDED/MODIFIED delta entries are eligible; REMOVED/RENAMED entries are reported as skipped.
- Preview the resolved Jira site, project, issue type, and proposed ticket contents before writing. The user can approve all proposed tickets, approve a subset, or cancel.
- On a rerun, skip and report exact source-marker matches in the target project without editing existing issues. Stop on the first creation failure, report confirmed issue keys and whether any requirements are failed, uncertain, or unattempted, and never automatically retry an uncertain write.
- Keep Jira publishing independent of `spec-plan` and `spec-implement`. The skill does not edit the source spec, sync baselines, or execute implementation tasks.
- No breaking changes to existing skills or spec formats are proposed.

## Capabilities

### New Capabilities

- `spec-to-jira`: Turn individual requirements from a supplied spec into Jira issues.

### Modified Capabilities

None.

## Impact

Add `skills/engineering/spec-to-jira/SKILL.md` and register it in the [root catalog](../../../README.md), [engineering catalog](../../../skills/engineering/README.md), and [Claude plugin manifest](../../../.claude-plugin/plugin.json) during implementation. Issue creation uses the user's configured Atlassian Rovo MCP connection and Jira project permissions. This repository currently has no Jira integration.

## Source

User request in chat to add a skill that creates Jira tickets from a spec, with each requirement eligible for its own ticket.

## Decisions

- Accept only OpenSpec-style Markdown specs. Free-form Markdown and other formats are out of scope.
- Support Jira Cloud through an already-configured Atlassian Rovo MCP connection. The skill does not configure authentication, manage credentials, or use a separate Jira transport.
- Publish baseline requirements and ADDED/MODIFIED delta entries only. Do not create tickets for REMOVED/RENAMED entries.
- Require explicit approval of the reviewed destination and ticket contents before creation. Allow the user to approve all eligible tickets or a subset.
- Use a stable per-requirement source marker in Jira, scoped to the destination project for lookup. Check for matches before creating and report their issue keys. Jira search and permission to set the marker are prerequisites. This is best-effort duplicate prevention, not a guarantee against concurrent runs or delayed search indexing.
- Stop on the first create failure. Keep confirmed tickets, identify any uncertain outcome, and report the remaining requirements. Do not roll back Jira issues or automatically retry uncertain writes.

## Open Questions

None.
