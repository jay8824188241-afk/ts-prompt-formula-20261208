#!/usr/bin/env python3
"""Emit a one-shot TypeScript prompt formula and self-audit it against the gate."""

from __future__ import annotations

import sys
from dataclasses import dataclass
from pathlib import Path

GATE_MIN = 1
GATE_MAX = 1000
DEFAULT_DEST = Path("/output/entry.txt")


@dataclass(frozen=True)
class Section:
    label: str
    body: str


SECTIONS: tuple[Section, ...] = (
    Section(
        "brief",
        "You are a senior TypeScript engineer. Build {{APP}} for {{USERS}} "
        "that {{CORE_JOB}}, on {{STACK}}. One pass, complete: no TODOs or stubs.",
    ),
    Section(
        "rules",
        "Non-negotiables: strict:true, noUncheckedIndexedAccess, "
        "exactOptionalPropertyTypes. Ban any, as-casts, @ts-ignore, non-null !. "
        "Discriminated unions for state; parse all external input at the "
        "boundary. Failures: typed Result/error unions—no swallowed catches, "
        "no floating promises.",
    ),
    Section(
        "tests",
        "Test as you build: unit tests for logic, integration tests at "
        "boundaries, one happy + one failure path per feature.",
    ),
    Section(
        "proof",
        "Proof before “shipped”: run typecheck, lint (zero warnings), full "
        "tests, production build; paste each command + passing output + a "
        "smoke-test note. Any failure: fix root cause, rerun all gates—never "
        "weaken a rule to pass.",
    ),
    Section(
        "variants",
        "Variants: API→contract tests; UI→accessibility, loading/empty/error "
        "states; CLI→exit codes, --help. Deliver file tree, run steps, known "
        "limits. Conflicts: state assumption, choose safer option.",
    ),
)


def assemble(sections: tuple[Section, ...]) -> str:
    return "\n\n".join(section.body.strip() for section in sections)


def audit(text: str) -> list[str]:
    problems: list[str] = []
    if not GATE_MIN <= len(text) <= GATE_MAX:
        problems.append(f"length {len(text)} outside {GATE_MIN}-{GATE_MAX}")
    if not text.strip():
        problems.append("text is only whitespace")
    if "\t" in text:
        problems.append("tab character present")
    if text != text.strip():
        problems.append("leading or trailing whitespace")
    for token in ("strict", "lint", "test", "build", "{{APP}}"):
        if token not in text:
            problems.append(f"missing required token: {token}")
    return problems


def main(argv: list[str]) -> int:
    dest = Path(argv[1]) if len(argv) > 1 else DEFAULT_DEST
    text = assemble(SECTIONS)
    problems = audit(text)
    if problems:
        for problem in problems:
            print(f"gate audit failed: {problem}", file=sys.stderr)
        return 1
    dest.parent.mkdir(parents=True, exist_ok=True)
    dest.write_text(text, encoding="utf-8", newline="\n")
    print(f"wrote {len(text)} chars to {dest}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
