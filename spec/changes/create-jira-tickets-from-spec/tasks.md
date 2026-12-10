# Tasks

Implement the [clarified proposal](proposal.md) against the [Jira publishing requirements](specs/spec-to-jira/spec.md) and [design](design.md).

## 1. Author the standalone skill

- [x] 1.1 Add `skills/engineering/spec-to-jira/SKILL.md` and `agents/openai.yaml` under the skill directory. Make the skill manual-only and document a concrete invocation, supported Markdown sections, and the one-requirement-to-one-ticket mapping. In a supported host, invoke it with a baseline and a mixed delta containing a fenced lookalike heading and multiple scenarios. Check that only eligible requirement headings produce candidates, scenario text stays in its owning issue, and a missing or ambiguous source and a spec with no eligible requirements produce no writes. Verify that source files are unchanged.
- [x] 1.2 Complete the workflow in `SKILL.md`: resolve Jira and required fields over Rovo MCP, compute and search source labels, preview all proposed values, obtain explicit approval for selected issues, create sequentially, and report outcomes. Exercise a missing connector, unavailable search, non-writable labels, and missing required field values. Verify that none of those cases sends a create call until the blocking condition is resolved and a valid preview is approved.

## 2. Verify publication and recovery

- [x] 2.1 In an authorized disposable Jira Cloud project, use a spec with at least two eligible requirements and test cancellation and subset approval. Verify zero writes on cancel and that the approved submission creates exactly the selected issue with the reviewed project, type, summary, description, and marker. Rerun after the issue is searchable: verify that the skill reports the existing key without changes and offers only the unmatched requirement.
- [x] 2.2 At the Jira tool boundary in a disposable test session, exercise a confirmed creation followed by a Jira rejection, then repeat with an unconfirmed creation instead of a rejection. In both cases leave a later approved issue in the batch. Verify that the report distinguishes rejected and uncertain results, includes confirmed keys and unattempted requirements, and that no later create, automatic retry, edit, or delete is attempted.

## 3. Publish and document the skill

- [x] 3.1 Register `spec-to-jira` in `README.md`, `skills/engineering/README.md`, and `.claude-plugin/plugin.json`. Add a standalone invocation example and state the Jira connection, project permission, review, and duplicate-check prerequisites. Verify both catalog links resolve to the same `SKILL.md`, the manifest parses and lists the skill once, and host metadata keeps it manual-only. Confirm the existing planning and implementation workflow does not invoke it.
