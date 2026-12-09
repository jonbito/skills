# Engineering Skills

- [code-review](code-review/SKILL.md) - Review changes against repository standards and the originating spec using parallel review passes.
- [commit](commit/SKILL.md) - Create or draft Conventional Commits messages for staged changes.
- [spec-baseline](spec-baseline/SKILL.md) - Document an existing project's domain language, architecture, and durable decisions.
- [spec-propose](spec-propose/SKILL.md) - Draft a change proposal from a description or user story.
- [spec-clarify](spec-clarify/SKILL.md) - Clarify a proposal and capture agreed project language and durable decisions.
- [spec-document](spec-document/SKILL.md) - Write requirements, design when needed, and an implementation checklist from an agreed proposal.

Invoke each stage explicitly: `spec-propose <description or story>` → `spec-clarify <change-id>` → `spec-document <change-id>`.

Use `spec-baseline` to establish or refresh shared project documentation before making changes. It doesn't write specs and isn't required for a new change.
