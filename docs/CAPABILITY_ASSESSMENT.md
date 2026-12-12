# Capability Assessment (W4) — procedure for EX-04 + OP-01

**Version:** 1.0-staging · **Date:** 2026-12-12 · **Main tip at staging:** `0700ee8ed896421fe8743db83e91097d931ff246`
**Status:** staged, not merged. Zero assessments recorded; ledger `docs/capability-ledger.json` is empty by design.
**Design source:** DESIGN.md §17 M3/M10 + §18 W4. Roles already exist — **EX-04 Model Router**
(select model/runtime by measured suitability) and **OP-01 Evaluation Engineer** name the jobs;
this file is their operating procedure, adopted from TAU's capability protocol + Phase 3 scoping
(`tau-placement-workforce18/PHASE3_SCOPING.md`, 2026-12-05).

## Rules that never break

1. **No brand rankings, ever.** The registry is an evidence ledger, not a leaderboard. No
   platform is ranked above another as a standing fact; standing is the sum of recorded,
   dated, evidenced results. No AI may veto another platform based solely on brand, provider,
   or unsupported opinion.
2. **No collapsing unlike capabilities into one universal score.** Research, continuity,
   writing, coding, synthesis, and instruction adherence are six different facts.
3. **Confidence moves only on observed, recorded results** — for the domain tested, not the
   platform in general. Never on reputation or unsupported opinion.
4. **Every evaluation records its evidence, or it did not happen.** An evaluation without a
   reviewer correction pass is recorded as self-assessed and unverified.

## Domains (six, from TAU Phase 3 — map onto Hive work directly)

Research (source verification) · Continuity (checkpoint/state recovery) · Writing (editorial
quality under constraints) · Coding (tooling correctness) · Synthesis (multi-source
compilation) · Instruction adherence (following the protocols). Fixtures, answer keys, and
rubrics must be written in full and versioned (stable test ID/version) before any run counts
as evidence. Outcomes: pass / partial / fail / not tested / blocked.

## Routing preference order (EX-04 applies; OP-01 owns the evidence)

1. Session-demonstrated capability in a comparable environment.
2. Recent independently-validated results.
3. Relevant work history / domain evidence.
4. Provider-documented feature — discovery lead only.
5. Unverified self-claim — low-risk exploratory work only.

Today items 1–3 are empty for all six platforms (`docs/PLATFORM_REGISTRY.md`): every routing
position is provisional by default. That is the honest starting position.

## Evidence record — 15 fields

Recovered from PHASE3_SCOPING.md §2 (adapted there from issue #18 Phase 3 and capability
protocol §§6/§10); field 6/7 split (task / task_conditions) is how the 15 count is reached —
labeled here so the count is auditable, not asserted. **No evaluation counts without all 15:**

1. `evaluation_id` — stable, versioned test ID
2. `protocol_version` — capability assessment protocol version used
3. `platform_identity` — platform_key, provider, product, model_id, runtime (Unknown where unknown)
4. `assessed_at_utc` — real ISO-8601 timestamp
5. `repository_branch` — repository and branch assessed against
6. `task` — benchmark task ID + version
7. `task_conditions` — fixture version, environment, tool config
8. `tools` — tool categories actually used
9. `raw_result` — artifact reference (file path, not a summary)
10. `evidence` — source links, tool output, reproducible steps
11. `validator` — independent second AI or human reviewer; if none, mark self-assessed and unverified
12. `reviewer_corrections` — specific errors/successes cited by the validator (empty = unreviewed, not perfect)
13. `outcome` — pass / partial / fail / not tested / blocked
14. `limitations` — what the run does not prove
15. `reassessment_triggers` — what would change the result

## First act under this procedure (W4)

Record the empty ledger honestly (done: `docs/capability-ledger.json`, `assessments: []`),
then run the first benchmark in one domain — **continuity** (the checkpoint-recovery
round-trip is the natural first fixture). The placeholder note in the ledger is filled by the
coordinator after that test run, with a full 15-field record, independently validated or
marked self-assessed and unverified. No result exists until then; none is invented here.
