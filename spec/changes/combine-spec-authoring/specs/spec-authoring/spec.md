# Spec Authoring

## MODIFIED Requirements

### Requirement: Plan a change with one manual invocation

`spec-plan` SHALL be the sole public entry point for proposing, clarifying, and documenting a change. It SHALL advance through those stages in the same workflow without requiring another invocation, pausing for user input, approval, or a blocker. `spec-propose`, `spec-clarify`, and `spec-document` SHALL no longer be published as skills or aliases. `spec-baseline` and `spec-implement` SHALL remain separate manual invocations. Planning SHALL NOT execute implementation tasks, edit application code, or require the OpenSpec CLI.

#### Scenario: Plan a new change in one workflow

- **WHEN** the user invokes `spec-plan` with a user story and supplies the answers and confirmation needed to proceed
- **THEN** the skill drafts, clarifies, and documents the same change without requiring another command
- **AND** it stops at an implementation-ready handoff with no tasks executed

#### Scenario: Discover the planning command

- **WHEN** a user installs or consults the published engineering skills
- **THEN** `spec-plan` is available for manual invocation and is not invoked implicitly
- **AND** the three former planning commands are not offered

### Requirement: Draft or resume exactly one change

The skill SHALL use the target project's Git root, or its working directory outside Git. For a new change it SHALL use the supplied description or user story in chat, a file, or an attachment. It SHALL validate an explicit new change ID against `[a-z0-9]+(-[a-z0-9]+)*` in full or derive a valid ID from the source if none is supplied. It SHALL not replace an existing proposal, use a nonempty change directory to draft a new proposal, or substitute another source for a missing explicit source. For resumption it SHALL use a change ID or the exact project-relative path `spec/changes/<change-id>/proposal.md`. The selection and change artifacts SHALL resolve within the named change under the project root. Approved shared glossary or ADR destinations SHALL resolve within the project. The skill SHALL NOT use aliases to a different change, escaped paths, or ambiguous selections. It SHALL consult relevant project terminology, decisions, code, and baseline specs without editing the source or baseline specs.

#### Scenario: Open a draft from a supplied source

- **WHEN** the user supplies a readable source and the new change destination is available
- **THEN** the skill writes `spec/changes/<change-id>/proposal.md` as `Status: Draft`, with source, scope, affected capabilities, decisions, and open questions
- **AND** it links an in-project source using a relative path and describes external sources without embedding external paths or copying source material

#### Scenario: The requested start is unavailable

- **WHEN** the source is absent or unreadable, the explicit ID is invalid, or the destination already contains a proposal or another entry, including a hidden file
- **THEN** the skill reports what prevents drafting and makes no writes
- **AND** if the proposal already exists, it identifies how to resume it or use a different ID for a distinct change

#### Scenario: Resume a saved proposal

- **WHEN** the user resumes a valid proposal by ID or exact path
- **THEN** the skill continues a Draft from its saved decisions and open questions, or continues a Clarified proposal with no open questions to documentation without reopening settled decisions

#### Scenario: Selection cannot be resolved safely

- **WHEN** a resume target is missing, invalid, or ambiguous, or a selected path resolves outside the project or the named change
- **THEN** the skill reports the selection problem, asks for any required input, and makes no writes
- **AND** it does not choose a different proposal based on recency or create a replacement

### Requirement: Confirm the current scope before documentation

The skill SHALL ask only questions that could materially change the requirements, design, or task breakdown. It SHALL record agreed decisions and outstanding blockers in the proposal as they are resolved. Before changing a proposal to `Status: Clarified`, it SHALL obtain explicit confirmation of a recap matching the current proposal and the exact paths and substance of any proposed glossary or ADR edits. It SHALL apply only the shared edits approved in that recap, and mark the proposal Clarified only after they are in place and `## Open Questions` contains only `None.`. No handoff artifacts SHALL be written while approval or an approved shared edit is pending.

#### Scenario: Wait for approval or a decision

- **WHEN** a material question is unanswered, the recap is missing or stale, or confirmation has not been given
- **THEN** the skill leaves the proposal Draft, keeps blockers in the proposal, and writes no shared edits or handoff artifacts
- **AND** it presents a current recap when the proposal is ready for approval

#### Scenario: Confirm and continue

- **WHEN** the user explicitly confirms a current recap and any approved shared edits are successfully applied
- **THEN** the skill marks the proposal Clarified with no open questions and continues directly to documentation

#### Scenario: An approved shared edit cannot be applied

- **WHEN** an approved glossary or ADR edit cannot be applied
- **THEN** the skill reports the remaining edit and leaves the proposal Draft, retaining any edits already applied

#### Scenario: New evidence changes an approved decision

- **GIVEN** a Clarified proposal
- **WHEN** the user materially changes the agreement or documentation uncovers evidence that could change scope, behavior, design, or task order
- **THEN** the skill puts the proposal back in Draft, records the decision to resolve, and requires a fresh confirmation
- **AND** it leaves existing handoff artifacts untouched while returning to clarification

### Requirement: Write and preserve the implementation handoff

The skill SHALL treat a proposal with `Status: Clarified` and `None.` as the entire `## Open Questions` section as the approved scope for documentation. It SHALL preflight all existing handoff artifacts and their paths before writing. It SHALL write the applicable requirement deltas under `specs/<capability-path>/spec.md`, preserving nested capability paths, then `design.md` when a technical decision warrants it, then an ordered `tasks.md` checklist with concrete verification and initially unchecked new tasks. Documentation SHALL be confined to the selected change directory and leave the proposal unchanged while writing the handoff. It SHALL NOT scaffold baseline specs, add workflow state files, or change the handoff format consumed by `spec-implement`.

#### Scenario: Document a behavior change

- **WHEN** the confirmed change affects one or more capabilities
- **THEN** the skill writes one delta per agreed capability with observable requirements and scenarios, an applicable design, and verification steps in an ordered checklist
- **AND** it reports the written and retained paths and any inapplicable optional artifacts

#### Scenario: Document a change without behavior changes

- **GIVEN** the confirmed proposal says `None (no behavior changes).` and no design is needed
- **WHEN** the skill documents the change
- **THEN** it writes the task checklist without generating specs or a design

#### Scenario: Keep an aligned handoff on rerun

- **GIVEN** an existing handoff matches the confirmed proposal and may contain user edits or checked tasks
- **WHEN** the skill prepares documentation again
- **THEN** it keeps complete, aligned files and recorded progress untouched and writes only missing applicable artifacts

#### Scenario: Stop for conflicting or unsafe artifacts

- **WHEN** preflight finds stale, malformed, obsolete, or unsafe handoff artifacts
- **THEN** the skill identifies the affected paths before writing anything
- **AND** it refreshes stale or malformed files only with explicit authorization for those paths and without resetting recorded progress
- **AND** it stops if a destination is unsafe or until the user removes obsolete files; it never deletes them itself
