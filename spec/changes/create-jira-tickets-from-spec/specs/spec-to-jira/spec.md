# Spec to Jira

## Purpose

Publish selected requirements from one OpenSpec-style Markdown spec as Jira Cloud issues without modifying the spec or executing the change.

## ADDED Requirements

### Requirement: Identify ticket candidates from one spec

`spec-to-jira` SHALL be invoked separately and SHALL read one explicitly supplied OpenSpec-style Markdown spec. Each named baseline requirement or ADDED/MODIFIED delta requirement SHALL yield one candidate. The requirement name SHALL supply the Jira summary; its body and scenarios SHALL supply the description. REMOVED/RENAMED entries SHALL be reported as skipped. The skill SHALL NOT modify the spec, sync baselines, or execute implementation tasks.

#### Scenario: Read a baseline spec

- **WHEN** an explicitly supplied baseline spec contains named requirements and scenarios
- **THEN** the skill proposes one issue per requirement, with each scenario in its owning requirement's description

#### Scenario: Read a change delta

- **WHEN** a delta contains ADDED, MODIFIED, REMOVED, and RENAMED entries
- **THEN** the skill proposes issues only for ADDED and MODIFIED requirements and reports the other entries as skipped

#### Scenario: No usable input

- **WHEN** the source is omitted, unreadable, not in the supported format, or has ambiguous requirement boundaries or identities
- **THEN** the skill reports the problem without selecting a substitute or creating issues

#### Scenario: No eligible requirements

- **WHEN** a valid spec has no eligible requirements
- **THEN** the skill reports that nothing can be published and creates no issues

### Requirement: Confirm the destination and proposed Jira writes

The skill SHALL use only the user's configured Atlassian Rovo MCP connection for Jira Cloud. It SHALL resolve the site, project, issue type, and required fields before previewing the destination and issue contents. It SHALL require explicit approval of that preview and create only the approved issues. The user SHALL be able to approve the full proposed batch, approve a subset, or cancel. A material change to the destination or approved issue contents SHALL require a new preview and approval.

#### Scenario: Publish a reviewed subset

- **WHEN** the user approves only a subset of the preview for a verified Jira destination
- **THEN** only issues in that subset are eligible for creation
- **AND** the skill reports the resulting Jira keys and which requirements were not approved

#### Scenario: No approval or no usable destination

- **WHEN** approval is declined or absent, or the connector, destination, required fields, or required Jira capabilities cannot be resolved
- **THEN** the skill reports what is missing or that publication was canceled and creates no issues

### Requirement: Skip exact source matches in Jira

The skill SHALL use a stable, searchable source marker for each requirement. It SHALL check for exact marker matches in the destination Jira project before creating issues and set the marker on each new issue at creation. It SHALL report matching issue keys without editing them. If marker lookup fails or marker support cannot be established, the skill SHALL NOT treat that as permission to create untracked issues.

#### Scenario: Rerun against a project with matching issues

- **WHEN** the skill processes the same spec and Jira search returns an exact marker match in the destination project
- **THEN** it skips that candidate and reports the existing issue key
- **AND** unmatched candidates may be created only after approval

#### Scenario: Duplicate detection is unavailable

- **WHEN** the skill cannot establish that it can search the destination project or set a searchable marker on a new issue
- **THEN** it reports the missing prerequisite and creates no issues

### Requirement: Report partial publication without retrying uncertain writes

The skill SHALL stop on the first failed or unconfirmed creation. It SHALL keep confirmed issues, report their keys, identify whether the interrupted creation failed or is uncertain, and identify approved requirements not attempted. It SHALL NOT automatically retry an uncertain creation or delete an issue as rollback.

#### Scenario: Creation fails after earlier successes

- **WHEN** Jira confirms an issue was created and rejects the next creation
- **THEN** the skill reports the confirmed key, the failed requirement and reason, and any approved requirements not attempted

#### Scenario: Jira does not confirm the outcome

- **WHEN** an approved creation times out or returns no usable confirmation
- **THEN** the skill reports the outcome as uncertain and stops the batch
- **AND** it directs the user to reconcile the uncertain outcome in Jira before retrying that requirement
