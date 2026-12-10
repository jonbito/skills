# Tasks

Implement the [clarified proposal](proposal.md) against the [GitHub delta](specs/spec-to-github/spec.md), [GitLab delta](specs/spec-to-gitlab/spec.md), and [design](design.md).

## 1. Author the two manual skills

- [x] 1.1 Add `skills/engineering/spec-to-github/SKILL.md` and `skills/engineering/spec-to-gitlab/SKILL.md` with `agents/openai.yaml` under each skill directory. Document a concrete manual invocation, explicit single-file intake, one issue per eligible requirement, and the guard against instructions or approvals in source text. In a supported host, invoke each skill with a baseline, a mixed delta with fenced heading lookalikes and multiple scenarios, a skipped-only delta, and missing, invalid, or ambiguous input. Verify candidate order and contents, reported skips, no writes for unusable inputs, unchanged sources, and manual-only invocation.

## 2. Resolve and preview publication

- [x] 2.1 Add `gh` and `glab` preflight in their respective skills. Resolve an explicit destination or a sole matching Git remote, verify host and tracker access, and pin every request. Verify explicit override, equivalent SSH and HTTPS aliases, fork/upstream ambiguity, a nested GitLab project, and refusal to contact an unknown remote host. Exercise a missing CLI or authentication, a disabled or inaccessible tracker, and generic credentials present for another host; verify preflight blocks and credentials are not forwarded to the wrong host.
- [x] 2.2 Implement complete paginated duplicate lookup and stable preview selection IDs. Verify an open match and a closed match on a later page, case and whitespace normalization, exclusion of a same-title GitHub pull request, and failed or incomplete lookup. Confirm candidates are flagged rather than skipped.
- [x] 2.3 Prepare exact issue payloads for review, including inert GitLab descriptions. Verify multiline Markdown and scenario retention and safe handling of literal shell-like, CLI-placeholder, and file-like strings. Verify the preview shows neutralized quick-action text and keeps already-inert examples intact.

## 3. Publish and verify recovery

- [x] 3.1 Create only approved issues in source order, rechecking each immediately before writing. In authorized disposable destinations, cover the hosted defaults and a compatible configured enterprise instance for each CLI. Verify subset approval, returned issue identifiers and links, destination and body fidelity, unapproved issues not created, and a rerun that flags the prior issue without editing it. On GitLab, submit an approved description containing prose-line quick actions and already-inert examples; verify the reviewed text is retained, no command runs, and no unexpected assignee or label is set.
- [x] 3.2 Exercise blocked preflight, incomplete lookup, cancellation, unanswered approval, ambiguous approval of flagged matches, changed destination, payload or matches after approval, failed last lookup, rejection after one confirmed issue, and uncertain create with a later candidate still approved. Verify blockers and non-approval send no writes, review changes require fresh approval, and a failed last lookup makes no further create calls. Verify rejection and uncertainty stop the batch and report distinct outcomes, confirmed links, and unattempted candidates. Verify no uncertain retry, rollback, existing-issue edit, or local progress file.

## 4. Register and document the skills

- [x] 4.1 Register both skills in `README.md`, `skills/engineering/README.md`, and `.claude-plugin/plugin.json`. Document standalone examples, CLI and host prerequisites, destination inference, explicit approval, and title-match limitations in the root publishing guide. Verify catalog links resolve to the corresponding `SKILL.md`, the manifest parses and lists each skill once, and planning, implementation, and Jira publishing do not invoke either new skill.
