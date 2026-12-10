# Spec-Driven Implementation

## Purpose

Implement a documented change in the target project and record verified progress so work can resume from its checklist.

## ADDED Requirements

### Requirement: Select one implementation-ready change

`spec-implement` SHALL run only on explicit invocation and require a single valid change ID or exact `spec/changes/<change-id>/proposal.md` path relative to the target project's Git root, or working directory outside Git. The skill SHALL resolve the selection and its artifacts within the project and the selected change, and start only with a clarified proposal with no open questions, an executable `tasks.md` checklist, and the spec deltas and design called for by the handoff.

#### Scenario: Implement an explicitly selected change

- **GIVEN** an implementation-ready change with a clarified proposal, tasks, and the applicable artifacts
- **WHEN** the user invokes `spec-implement` with its change ID or exact proposal path
- **THEN** the skill uses only that change's artifacts to determine scope and work

#### Scenario: Optional artifacts are not applicable

- **GIVEN** a clarified and documented change with a checklist but no behavior changes and no design needed
- **WHEN** the user explicitly selects it
- **THEN** the skill starts from the proposal and checklist without requiring or creating a spec delta or design

#### Scenario: Target is omitted or cannot be safely resolved

- **WHEN** the target is omitted, invalid, missing, ambiguous, or resolves outside the project or the selected change
- **THEN** the skill reports the selection problem and makes no project edits, even if exactly one other proposal exists

#### Scenario: Selected change is not ready

- **WHEN** the proposal is not `Clarified`, its Open Questions section is not `None.`, or a required artifact is missing or unusable
- **THEN** the skill reports what needs clarification or documentation and makes no project edits

### Requirement: Execute and verify tasks in checklist order

The skill SHALL start at the first unchecked task, apply project changes within the approved scope, and check off each task only after observing its verification pass. The skill SHALL stop at the first task that remains blocked or unverified and report material conflicts with the agreed plan rather than revising it during implementation.

#### Scenario: Resume a partially completed checklist

- **GIVEN** the first task is checked and later tasks are unchecked
- **WHEN** the user resumes the change and the next task's verification passes
- **THEN** the skill starts with that next task without rerunning the first task's verification by default
- **AND** it checks off the next task only after verification passes, before moving to another task

#### Scenario: Verification cannot be completed

- **WHEN** a task remains blocked, its verification still fails, or its verification cannot run
- **THEN** the skill leaves that task unchecked, preserves prior verified progress, reports the blocker, and does not start later tasks

#### Scenario: Project evidence contradicts the approved plan

- **WHEN** the skill discovers a conflict that could change approved behavior, scope, design, or task order
- **THEN** it reports the conflict and stops before proceeding on the conflicting work without rewriting the plan or marking that work complete

### Requirement: Report actual progress and preserve the handoff

The skill SHALL distinguish recorded checkmarks from checks it actually ran. It SHALL report tasks completed in the run, checks and their results, remaining work, and concrete evidence of drift it encounters. It SHALL use `tasks.md` for progress and leave planning artifacts and baseline specs unchanged. Implementation SHALL NOT require OpenSpec, sync baseline specs, archive the change, or commit automatically.

#### Scenario: All tasks are already checked

- **WHEN** the user invokes the skill on a ready change whose tasks are all checked
- **THEN** it reports recorded completion without rerunning checks or making edits by default, and does not claim fresh verification

#### Scenario: A checked task no longer holds

- **WHEN** project evidence shows that a previously checked task's outcome no longer holds
- **THEN** the skill flags the affected task and the evidence instead of presenting that outcome as currently verified or silently resetting its checkbox

#### Scenario: Implementation finishes

- **WHEN** the final unchecked task passes verification
- **THEN** the skill reports the tasks completed and the checks observed, with no unchecked work remaining
- **AND** the project retains the proposal, spec deltas, and design unchanged; the skill does not sync, archive, or commit
