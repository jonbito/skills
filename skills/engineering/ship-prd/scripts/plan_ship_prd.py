#!/usr/bin/env python3
"""Plan dependency-aware ship-prd batches from local Markdown issue files."""

from __future__ import annotations

import argparse
import json
import re
import sys
from dataclasses import dataclass, field
from pathlib import Path
from typing import Iterable


SECTION_RE = re.compile(r"^##\s+(.+?)\s*$", re.MULTILINE)
BACKTICK_MD_RE = re.compile(r"`([^`]+\.md)`")
COMPLETE_MARKER = "Complete in this commit"


@dataclass
class Issue:
    path: Path
    relpath: str
    title: str
    type: str
    parent: str
    status: str
    blocked_by_text: str
    deps: list[str]
    unparseable_deps: bool
    branch: str
    worktree: str
    state: str = "pending"
    reasons: list[str] = field(default_factory=list)

    @property
    def complete(self) -> bool:
        return COMPLETE_MARKER in self.status

    @property
    def is_hitl(self) -> bool:
        return self.type.upper() == "HITL"

    @property
    def is_afk(self) -> bool:
        return self.type.upper() == "AFK"


def slug(value: str) -> str:
    value = Path(value).stem if value.endswith(".md") else value
    value = value.lower()
    value = re.sub(r"[^a-z0-9]+", "-", value)
    return value.strip("-") or "item"


def sections(text: str) -> dict[str, str]:
    matches = list(SECTION_RE.finditer(text))
    result: dict[str, str] = {}
    for index, match in enumerate(matches):
        name = match.group(1).strip().lower()
        start = match.end()
        end = matches[index + 1].start() if index + 1 < len(matches) else len(text)
        result[name] = text[start:end].strip()
    return result


def first_heading(text: str, fallback: str) -> str:
    for line in text.splitlines():
        if line.startswith("# "):
            return line[2:].strip()
    return fallback


def normalize_issue_ref(ref: str) -> str:
    return Path(ref).as_posix()


def parse_issue(path: Path, repo_root: Path, prd_slug: str) -> Issue:
    text = path.read_text(encoding="utf-8")
    data = sections(text)
    relpath = path.resolve().relative_to(repo_root.resolve()).as_posix()
    blocked_by_text = data.get("blocked by", "")
    deps = [normalize_issue_ref(ref) for ref in BACKTICK_MD_RE.findall(blocked_by_text)]
    lowered_blockers = blocked_by_text.lower()
    unparseable = bool(
        blocked_by_text
        and not deps
        and "none" not in lowered_blockers
        and "can start immediately" not in lowered_blockers
    )
    issue_slug = slug(path.name)
    return Issue(
        path=path,
        relpath=relpath,
        title=first_heading(text, path.stem),
        type=data.get("type", "").splitlines()[0].strip() if data.get("type") else "",
        parent=data.get("parent", ""),
        status=data.get("status", ""),
        blocked_by_text=blocked_by_text,
        deps=deps,
        unparseable_deps=unparseable,
        branch=f"ship-prd/{prd_slug}/{issue_slug}",
        worktree=f".worktrees/ship-prd/{prd_slug}/{issue_slug}",
    )


def discover_issues(target: Path, repo_root: Path, issues_dir: Path) -> tuple[str, list[Path]]:
    if target.is_dir():
        files = sorted(target.glob("*.md"))
        return slug(target.name), files

    prd_path = target
    prd_slug = slug(prd_path.name)
    all_issues = sorted(issues_dir.glob("*.md"))
    selected: list[Path] = []
    prd_rel = prd_path.resolve().relative_to(repo_root.resolve()).as_posix()
    prd_abs = prd_path.resolve().as_posix()
    prd_given = prd_path.as_posix()

    for issue_path in all_issues:
        text = issue_path.read_text(encoding="utf-8")
        parent = sections(text).get("parent", "")
        if prd_rel in parent or prd_abs in parent or prd_given in parent:
            selected.append(issue_path)

    return prd_slug, selected


def detect_cycles(issues: dict[str, Issue]) -> list[list[str]]:
    visiting: set[str] = set()
    visited: set[str] = set()
    stack: list[str] = []
    cycles: list[list[str]] = []

    def visit(node: str) -> None:
        if node in visited:
            return
        if node in visiting:
            cycle_start = stack.index(node)
            cycles.append(stack[cycle_start:] + [node])
            return
        visiting.add(node)
        stack.append(node)
        for dep in issues[node].deps:
            if dep in issues:
                visit(dep)
        stack.pop()
        visiting.remove(node)
        visited.add(node)

    for relpath in issues:
        visit(relpath)
    return cycles


def downstream_blocked_by_hitl(issues: dict[str, Issue]) -> set[str]:
    reverse: dict[str, list[str]] = {key: [] for key in issues}
    for issue in issues.values():
        for dep in issue.deps:
            if dep in reverse:
                reverse[dep].append(issue.relpath)

    blocked: set[str] = set()
    queue = [issue.relpath for issue in issues.values() if issue.is_hitl]
    while queue:
        current = queue.pop(0)
        for child in reverse.get(current, []):
            if child not in blocked:
                blocked.add(child)
                queue.append(child)
    return blocked


def classify(issues: dict[str, Issue]) -> list[str]:
    errors: list[str] = []
    if not issues:
        return ["no issue files discovered"]

    hitl_blocked = downstream_blocked_by_hitl(issues)

    for issue in issues.values():
        if not issue.type:
            issue.state = "blocked"
            issue.reasons.append("missing ## Type")
            errors.append(f"{issue.relpath}: missing ## Type")
        elif not issue.is_afk and not issue.is_hitl:
            issue.state = "blocked"
            issue.reasons.append(f"unknown type {issue.type!r}")
            errors.append(f"{issue.relpath}: unknown type {issue.type!r}")
        elif issue.complete:
            issue.state = "complete"
        elif issue.is_hitl:
            issue.state = "hitl"
            issue.reasons.append("HITL issue skipped")
        elif issue.relpath in hitl_blocked:
            issue.state = "blocked"
            issue.reasons.append("blocked by HITL dependency")

        if issue.unparseable_deps and issue.is_afk and not issue.complete:
            issue.state = "blocked"
            issue.reasons.append("unparseable ## Blocked by section")
            errors.append(f"{issue.relpath}: unparseable ## Blocked by section")

        for dep in issue.deps:
            dep_path = Path(dep)
            if not dep_path.exists():
                issue.state = "blocked"
                issue.reasons.append(f"missing dependency {dep}")
                errors.append(f"{issue.relpath}: missing dependency {dep}")
            elif dep not in issues:
                issue.state = "blocked"
                issue.reasons.append(f"dependency outside PRD issue set {dep}")
                errors.append(f"{issue.relpath}: dependency outside PRD issue set {dep}")

    for cycle in detect_cycles(issues):
        errors.append("dependency cycle: " + " -> ".join(cycle))
        for relpath in cycle:
            issues[relpath].state = "blocked"
            issues[relpath].reasons.append("dependency cycle")

    for issue in issues.values():
        if issue.state != "pending":
            continue
        incomplete_deps = [
            dep for dep in issue.deps if dep in issues and not issues[dep].complete
        ]
        if incomplete_deps:
            issue.state = "blocked"
            issue.reasons.append("waiting on incomplete dependencies: " + ", ".join(incomplete_deps))
        else:
            issue.state = "ready"

    return errors


def projected_waves(issues: dict[str, Issue], concurrency: int) -> list[list[str]]:
    completed = {issue.relpath for issue in issues.values() if issue.complete}
    schedulable = {
        issue.relpath
        for issue in issues.values()
        if issue.is_afk and issue.state in {"ready", "blocked"} and "blocked by HITL dependency" not in issue.reasons
        and not issue.unparseable_deps
        and all(dep in issues for dep in issue.deps)
    }
    waves: list[list[str]] = []

    while True:
        ready = sorted(
            relpath
            for relpath in schedulable - completed
            if all(dep in completed for dep in issues[relpath].deps)
        )
        if not ready:
            break
        wave = ready[:concurrency]
        waves.append(wave)
        completed.update(wave)

    return waves


def state_dict(issues: Iterable[Issue], errors: list[str], concurrency: int) -> dict[str, object]:
    ordered = sorted(issues, key=lambda item: item.relpath)
    by_rel = {issue.relpath: issue for issue in ordered}
    return {
        "concurrency": concurrency,
        "errors": errors,
        "counts": {
            "total": len(ordered),
            "ready": sum(1 for item in ordered if item.state == "ready"),
            "complete": sum(1 for item in ordered if item.state == "complete"),
            "hitl": sum(1 for item in ordered if item.state == "hitl"),
            "blocked": sum(1 for item in ordered if item.state == "blocked"),
        },
        "ready_batch": [
            item.relpath for item in ordered if item.state == "ready"
        ][:concurrency],
        "projected_waves": projected_waves(by_rel, concurrency),
        "issues": [
            {
                "path": item.relpath,
                "title": item.title,
                "type": item.type,
                "state": item.state,
                "deps": item.deps,
                "reasons": item.reasons,
                "branch": item.branch,
                "worktree": item.worktree,
            }
            for item in ordered
        ],
    }


def print_human(data: dict[str, object]) -> None:
    counts = data["counts"]
    print("Ship PRD plan")
    print(f"Concurrency: {data['concurrency']}")
    print(
        "Issues: "
        f"{counts['total']} total, {counts['complete']} complete, "
        f"{counts['ready']} ready, {counts['hitl']} HITL, {counts['blocked']} blocked"
    )

    errors = data["errors"]
    if errors:
        print("\nGraph integrity errors:")
        for error in errors:
            print(f"- {error}")

    ready_batch = data["ready_batch"]
    print("\nReady batch:")
    if ready_batch:
        for relpath in ready_batch:
            print(f"- {relpath}")
    else:
        print("- None")

    print("\nIssues:")
    for issue in data["issues"]:
        print(f"- {issue['path']} [{issue['state']}] {issue['title']}")
        if issue["reasons"]:
            print("  reasons: " + "; ".join(issue["reasons"]))
        if issue["state"] == "ready":
            print(f"  branch: {issue['branch']}")
            print(f"  worktree: {issue['worktree']}")

    waves = data["projected_waves"]
    if waves:
        print("\nProjected waves:")
        for index, wave in enumerate(waves, start=1):
            print(f"- Wave {index}: " + ", ".join(wave))


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("target", help="PRD file path, or an issues directory fallback")
    parser.add_argument("--issues-dir", default="docs/issues", help="Issue directory for PRD discovery")
    parser.add_argument("--concurrency", type=int, default=2, help="Maximum ready issues per batch")
    parser.add_argument("--json", action="store_true", help="Print machine-readable JSON")
    args = parser.parse_args()

    repo_root = Path.cwd()
    target = Path(args.target)
    issues_dir = Path(args.issues_dir)
    if args.concurrency < 1:
        print("--concurrency must be at least 1", file=sys.stderr)
        return 2
    if not target.exists():
        print(f"target not found: {target}", file=sys.stderr)
        return 2
    if not target.is_dir() and not issues_dir.exists():
        print(f"issues directory not found: {issues_dir}", file=sys.stderr)
        return 2

    prd_slug, issue_paths = discover_issues(target, repo_root, issues_dir)
    parsed_issues = [parse_issue(issue, repo_root, prd_slug) for issue in issue_paths]
    issues = {issue.relpath: issue for issue in parsed_issues}
    errors = classify(issues)
    data = state_dict(issues.values(), errors, args.concurrency)

    if args.json:
        print(json.dumps(data, indent=2, sort_keys=True))
    else:
        print_human(data)

    return 1 if errors else 0


if __name__ == "__main__":
    raise SystemExit(main())
