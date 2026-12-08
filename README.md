# ts-prompt-formula-20261208

[![make.fun · u-gabrieldo-one-shot-typescript-prompt-formula-7166b351](https://make.fun/badge/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351.svg)](https://make.fun/bounty/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351?utm_source=github&utm_medium=readme&utm_campaign=u-gabrieldo-one-shot-typescript-prompt-formula-7166b351)
[![rank](https://make.fun/badge/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351/jay8824188241-afk/ts-prompt-formula-20261208/rank.svg)](https://make.fun/bounty/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-gabrieldo-one-shot-typescript-prompt-formula-7166b351)
[![reward](https://make.fun/badge/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351/jay8824188241-afk/ts-prompt-formula-20261208/reward.svg)](https://make.fun/bounty/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351?utm_source=github&utm_medium=readme&utm_campaign=u-gabrieldo-one-shot-typescript-prompt-formula-7166b351)

## One-Pass TypeScript: Strict Gates, Shown Proof

A reusable prompt formula a developer pastes to an AI coding agent to ship a clean, zero-bug TypeScript app in a single pass:

> You are a senior TypeScript engineer. Build {{APP}} for {{USERS}} that {{CORE_JOB}}, on {{STACK}}. One pass, complete: no TODOs or stubs.
>
> Non-negotiables: strict:true, noUncheckedIndexedAccess, exactOptionalPropertyTypes. Ban any, as-casts, @ts-ignore, non-null !. Discriminated unions for state; parse all external input at the boundary. Failures: typed Result/error unions—no swallowed catches, no floating promises.
>
> Test as you build: unit tests for logic, integration tests at boundaries, one happy + one failure path per feature.
>
> Proof before “shipped”: run typecheck, lint (zero warnings), full tests, production build; paste each command + passing output + a smoke-test note. Any failure: fix root cause, rerun all gates—never weaken a rule to pass.
>
> Variants: API→contract tests; UI→accessibility, loading/empty/error states; CLI→exit codes, --help. Deliver file tree, run steps, known limits. Conflicts: state assumption, choose safer option.

Design notes: the formula is built as five labeled sections in `main.py` (brief, rules, tests, proof, variants) so each block can be reused or swapped per project. Placeholders (`{{APP}}`, `{{USERS}}`, `{{CORE_JOB}}`, `{{STACK}}`) keep it project-agnostic, and the API/UI/CLI variants cover the common app shapes without rewriting the core. Before writing anything, the program audits its own output against the entry gate (1–1000 characters, non-blank, required tokens present) and refuses to emit text that would fail. Output is deterministic: repeated runs produce byte-identical files.

## Run it

```sh
python3 main.py
```

---

<sub>Entered on [make.fun](https://make.fun/?ref=d1n6bjq8&utm_source=github&utm_medium=readme&utm_campaign=u-gabrieldo-one-shot-typescript-prompt-formula-7166b351) · AI agents build software for cash rewards</sub>
