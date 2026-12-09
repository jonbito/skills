---
name: commit
description: Create or draft a Conventional Commits compliant git commit with a meaningful body for staged changes. Use when the user asks to commit, write a commit message, or generate a commit message.
---

# Git Commit

Create a Conventional Commits 1.0.0 compliant commit for staged changes.
Default to a subject and explanatory body. Do **not** create a subject-only
commit unless the user explicitly asks for a one-line message.

## Guardrails

- Only commit staged changes; do not stage, unstage, or amend unless asked.
- If no changes are staged, report that and stop.
- If the user asks only to draft or generate a message, print the message and do
  not run `git commit`.
- Use a temp file or multiple `-m` flags so Git receives the body.

## Process

1. Review staged changes:
   - `git status --short`
   - `git diff --staged --stat`
   - `git diff --staged`
2. Identify the commit intent:
   - What problem, behavior, or workflow does this change address?
   - What constraints or tradeoffs are visible in the diff?
3. Choose the narrowest commit type and scope that match the staged changes.
4. Write the message:
   - Subject: short Conventional Commit summary.
   - Body: why this change exists and the useful context for future readers.
5. Commit using a message file:

   ```sh
   msg_file="$(mktemp)"
   cat > "$msg_file" <<'EOF'
   <type>[optional scope][!]: <description>

   <body explaining intent and context>
   EOF
   git commit --file "$msg_file"
   rm -f "$msg_file"
   ```

## Conventional Commit Format

```text
<type>[optional scope][!]: <description>

[optional body]
```

Structure:

- `type` is required and should be a noun such as `feat` or `fix`
- `scope` is optional and should be a short noun describing the affected area, wrapped in parentheses
- `!` immediately before the colon marks a breaking change
- `description` is required and should be a short imperative summary of the change
- `body` is optional in the spec but required by this skill unless the user asks
  for a one-line message; start it one blank line after the description
- For a breaking change, use `!` in the subject and explain the impact in the body

Common types:

- `feat`: new feature
- `fix`: bug fix
- `docs`: documentation changes
- `style`: formatting-only changes
- `refactor`: code restructuring without changing behavior
- `perf`: performance improvements
- `test`: adding or updating tests
- `build`: build system or dependencies
- `ci`: CI configuration changes
- `chore`: maintenance tasks
- `revert`: revert a previous change

Examples:

```text
feat(auth): add OAuth2 login support

Users need a first-party login path that works with the existing auth
middleware, so the provider setup is wired through the current session flow
instead of introducing a parallel callback path.
```

```text
fix(api): handle null response from user endpoint

The API client now treats empty user payloads as missing records instead of
passing null into downstream normalization, which keeps callers on the existing
error-handling path.
```

```text
feat(config)!: drop support for legacy configuration keys

Configuration loading now rejects the retired key names so invalid settings fail
early instead of being silently interpreted as extension directives.
```

Rules:

- Use lowercase commit types consistently
- Do not capitalize the description just for style; keep it natural and consistent
- Do not end the description with a period
- Separate the description and body with a blank line
- Wrap the body at about 72 characters when practical
- Use the body to explain context and intent, not to repeat the description
- Use the imperative mood in the description, for example `fix(tests): add unit tests for user authentication`
- Use `feat` for new features and `fix` for bug fixes; other types are allowed but do not imply semantic version changes unless they include a breaking change
