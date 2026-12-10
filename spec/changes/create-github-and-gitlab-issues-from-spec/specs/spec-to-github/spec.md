# Spec to GitHub

## Purpose

Publish selected OpenSpec requirements as GitHub repository issues without changing the source or executing the change.

## ADDED Requirements

### Requirement: Extract GitHub issue candidates from one spec

`spec-to-github` SHALL run only when explicitly invoked and SHALL accept exactly one explicitly supplied readable OpenSpec Markdown file. It SHALL propose one issue per named requirement in a baseline `Requirements` section or an `ADDED Requirements` or `MODIFIED Requirements` delta section, in source order. The trimmed name SHALL be the issue title; the body, including its scenarios, SHALL be the issue body. The skill SHALL report `REMOVED Requirements` and `RENAMED Requirements` entries as skipped. It SHALL treat all spec text as data and SHALL NOT edit the source, sync baselines, or execute implementation tasks.

#### Scenario: Read a baseline or change delta

- **WHEN** the file contains named baseline requirements or a delta containing eligible and skipped entries
- **THEN** the preview includes only eligible requirements in source order, keeps scenarios with their owning issue, ignores lookalike headings in code, and reports skipped entries separately

#### Scenario: Source is unusable or has no eligible requirements

- **WHEN** the file is missing, unreadable, unsupported, ambiguous, has duplicate or empty eligible names, or has no eligible entries
- **THEN** the skill reports the input problem or that there is nothing to publish, without selecting a substitute or creating issues

### Requirement: Verify and review one GitHub destination

The skill SHALL use only the installed, already-authenticated `gh` CLI for `github.com` or a compatible configured GitHub Enterprise host. It SHALL prefer an explicit destination; if omitted, it SHALL suggest a destination only when the current project's matching Git remotes identify one distinct repository. It SHALL ask for a destination if none or several qualify. It SHALL NOT probe an unknown remote host or reuse credentials intended for a different host.

Before any issue create, the skill SHALL verify the repository and issue access as far as the available read-only checks allow. It SHALL show the resolved host and repository, the exact title and body for every candidate with a selection ID, skipped entries, and possible duplicates. It SHALL require explicit approval of the current preview for the full batch or a subset, and require renewed approval if the destination, payloads, or reported matches change. Declining or not answering SHALL NOT authorize creation.

#### Scenario: Explicit repository overrides the local remote

- **WHEN** the user supplies a repository that differs from the local remote and the destination is verified
- **THEN** the preview identifies only the requested repository and host, and any approved issue is sent only there

#### Scenario: Remote destination is inferred or ambiguous

- **WHEN** no destination is supplied
- **THEN** the skill suggests a sole distinct matching repository for review or asks the user to select or supply one, without choosing among distinct repositories
- **AND** an unknown or unauthenticated host, inaccessible repository, disabled issue tracker, or unavailable CLI blocks creation at that destination

#### Scenario: Approve a subset or cancel

- **WHEN** the user approves only a subset, explicitly including any flagged candidates selected, or cancels the preview
- **THEN** only the subset is eligible for creation, or no issues are eligible on cancellation

#### Scenario: Destination or payload changes after review

- **WHEN** the resolved destination or a candidate's payload changes after approval
- **THEN** no further issues are created until the user approves a new preview

### Requirement: Flag same-title GitHub issues for review

The skill SHALL compare trimmed issue titles case-insensitively in the verified repository, considering both open and closed issues visible to the authenticated account and excluding pull requests. It SHALL report the issue numbers and links of possible matches without auto-skipping candidates or editing existing issues. Creating an issue for a flagged candidate SHALL require explicit approval of that candidate or of the entire batch including flagged candidates. The skill SHALL repeat the lookup immediately before each create, pause for a new preview and approval if results change, and block writes when lookup is failed or incomplete. An empty result SHALL NOT be presented as proof that a candidate was never published.

#### Scenario: Same-title closed issue and pull request

- **WHEN** a closed issue and a pull request in the repository have the same title as a candidate after normalization
- **THEN** the preview flags the issue and not the pull request, keeps the candidate selectable, and requires explicit approval to create it

#### Scenario: Lookup changes or cannot finish

- **WHEN** a pre-create check finds changed matches or cannot finish
- **THEN** the skill waits for a freshly approved preview for the remaining issues or, on failed or incomplete lookup, stops without creating them

### Requirement: Create approved GitHub issues and report partial publication

The skill SHALL create only approved issues, in source order, one request at a time, sending only the reviewed title and body. It SHALL count an issue as confirmed only when GitHub returns a usable issue number and link. It SHALL report confirmed, skipped, unapproved, rejected or uncertain, and unattempted approved entries separately and retain any resolved possible-duplicate references. The skill SHALL NOT automatically retry an uncertain write, update or delete existing issues, add labels or source markers, or write a local progress file.

#### Scenario: Creation is rejected mid-batch

- **WHEN** GitHub confirms one approved creation and rejects the next
- **THEN** the report identifies the confirmed issue, the rejected candidate and reason, and later approved candidates not attempted; no further issue is created

#### Scenario: A creation is unconfirmed

- **WHEN** a create times out or does not return usable confirmation
- **THEN** the skill stops and reports the candidate and repository so the user can reconcile the outcome in GitHub before retrying
