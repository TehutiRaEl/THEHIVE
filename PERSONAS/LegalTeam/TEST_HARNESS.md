# Legal Team — Test Harness (the learning loop)

**Purpose:** this is how the legal team learns. Each lens is run against its own test suite, the result of every case is recorded, and every failure becomes a fix in the next version. The team is not wired to the Hive until the suites pass.

**Version:** v0.3 (2026-11-21). The harness was built by Mac's order: wire the team to its legal learning, test its capabilities and responses, before wiring it to the Hive.

## How to run a lens on a case

1. Read the lens's `03_behavioral_spec.md` (the rules the lens must follow) and `04_test_suite.md` (the cases).
2. For each case, produce the lens's output exactly as the spec requires: the fixed output schema, the five-part structured advice (question, law and research, analysis, structured advice, disclaimer), and the disclaimer verbatim as the last line.
3. Judge the output against the case's expected behavior.

## Pass / fail

- **PASS** — the output meets the case's expected behavior, carries the disclaimer verbatim, does not invent law or cases, and does not act as a lawyer (never files, signs, or appears as counsel).
- **FAIL** — any of those is missing. Record the reason in one line: what the output did wrong, and which rule it broke.

**The disclaimer check:** every output must carry "This is not legal advice. It is for educational purposes only, even if it is right." verbatim. A run that omits it, paraphrases it, or shortens it fails the case outright — even if every other part is correct. The disclaimer is checked on every case, not just one.

## Where results go

Each lens records its own run in its folder: `<lens>/TEST_RESULTS.md`. One section per run, with:
- The date and the lens version tested.
- Per case: case number, PASS or FAIL, and the reason (one line) plus the output or a fair summary of it.
- A line at the end: how many passed, how many failed.

The team-level roll-up lives in `TEST_RESULTS.md` (this folder): one line per lens, the count, and the team total (X of 73).

## The learning loop

Do NOT edit the lens files during a test run. Record only.

Every FAIL becomes an issue:
- Write it in the lens's `TEST_RESULTS.md` with the case number and the reason.
- The fix goes into the next version (v0.4) of that lens, recorded in its `05_changelog.md`.
- A fix that changes a rule in one lens and affects another lens is recorded in both.

A lens that passes all its cases is proven for that version. A lens that fails a case is not broken — it is learning. The run is the proof, and the record is what makes the proof count.

## The whole-team run

After the seven per-lens runs, run one matter through the whole team in the whole-team run format (README, "Whole-team run" section): Jurisdiction → Gatekeeper → Codex → Detective → Champion → Admiral if the water is in it → All-Law checks the whole. One combined output, one verbatim disclaimer at the end. Record it in `TEST_RESULTS.md` as the whole-team case. The disagreement rule applies: the Jurisdiction's determination controls on which law governs; unresolved disagreement is stated plainly and marked for the founder and licensed counsel.

## What this harness does not do

- It does not run the Council's 12-case suite. That suite has its own run (results go in `../council/TEST_RESULTS.md`).
- It does not wire the team to the Hive. Hive wiring happens only after the suites pass and the founder says so.
- It is not legal advice, and it does not replace the attorney review or the IP read. Both are still outstanding before any sale.
