# Spec Delta

For a new capability, insert `## Purpose` here with a short description of the capability. Use only the sections relevant to the actual change. The following examples show the four operations.

## ADDED Requirements

### Requirement: Preview an invoice

The system SHALL show the invoice total to the invoice owner before download.

#### Scenario: Owner previews an invoice

- **WHEN** the invoice owner opens the preview
- **THEN** the preview shows the invoice total

## MODIFIED Requirements

### Requirement: Download an invoice

The system SHALL provide a PDF invoice to the owner and deny download to other users.

#### Scenario: Owner downloads an invoice

- **WHEN** the invoice owner requests a download
- **THEN** the system returns the invoice as a PDF

#### Scenario: Another user requests the invoice

- **WHEN** a user who does not own the invoice requests a download
- **THEN** the system denies the request and returns no invoice file

## REMOVED Requirements

### Requirement: Download a plain-text invoice

**Reason**: The separately published plain-text copy is no longer supported.

**Migration**: Download the PDF instead. No stored data needs migration.

## RENAMED Requirements

- FROM: `View billing calendar`
- TO: `View invoice schedule`
