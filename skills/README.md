# Skills — index

Custom operating skills for the Hive, filed verbatim from the workspace.
Each skill lives in its own directory under `skills/`; the harness machine
lives under `harness/`.

Filing rule (repo-sync-skills, 2026-11-27): every skill is pushed to the
repo in the same turn it is made. This PR files the 15 prerequisite skills
the SOTA build runs on. The remaining 11 custom skills ride with the SOTA
PR later and are marked **PENDING** below — they are listed here so the
index is complete and nothing is silently missing.

## Filed in this PR (15 skills)

- `mandatory-loop-review/` — Mandatory gate before ANY work: loop review, taxonomy digest, self-upgrade loop (v1.1).
- `never-drop-background-work/` — A new instruction never cancels unfinished work; ledger + turn-end sweep (v1.1).
- `multi-task-orchestration/` — Intake → ledger → fan-out → report-back; end-of-turn routing question.
- `repo-sync-skills/` — Every skill/harness file pushes to the repo in the same turn it was made.
- `council-absorption/` — Absorb the Council into operating posture, not just a file.
- `hybrid-lens-council/` — The Council skill: all eight lenses, one voice.
- `hardcore-mode/` — Firing skill: G-POS/SOVEREIGN lens + Council nevers on every consequential answer.
- `close_started_work/` — Track every started item to verified close / owner / explicit park (v1.1).
- `check_hive_record_first/` — Check `docs/FOUNDER_ANSWERED` / `docs/FOUNDER_QUEUE` before asking a founder question.
- `no-invented-rules/` — Stop inventing rules (built after the 16 invented rules, 2026-11-27).
- `check_live_before_claiming_blocked/` — Try the live route before stating blocked/impossible.
- `answer_directly_execute/` — Answer straight, then execute; don't answer with a question.
- `verify_live_after_deploy/` — Merge ≠ deploy ≠ live; a change is done only after a live probe.
- `muse-harness/` — The harness skill (the machine, not a document).
- `read-back/` — Read back understanding of founder direction before acting.

## PENDING — ride with the SOTA PR (11 skills, not in this PR)

- `absorption/` — **PENDING.** Classify + absorb provided material; filing without absorbing is forgetting.
- `bulk_programmatic_work/` — **PENDING.** Repetitive work in one bulk programmatic pass (3+ repeats).
- `check-existing-connection-first/` — **PENDING.** Verify what is already connected before proposing a new route.
- `device_offline_send_retry/` — **PENDING.** Persist device sends; an offline device pauses, never loses, the send.
- `generated_image_text_repair/` — **PENDING.** Repair generated image text outside the generator.
- `investigative-lens/` — **PENDING.** Investigative lens (created 2026-11-29 after the Kincaid Cave split failure).
- `jarvis-reciprocation/` — **PENDING.** Narrate background work out loud in plain ELI5 as it happens.
- `recurring_research_loop/` — **PENDING.** Recurring research loop that stops when its queue is complete.
- `tedious-eye/` — **PENDING.** Prove discipline is used, not just stored; watch with evidence.
- `verify-leads-before-outreach/` — **PENDING.** Verify leads live + score ADEQUATE / NOT ADEQUATE / INSUFFICIENT DATA before any outreach draft.
- `verify_free_tier_and_signin_live/` — **PENDING.** Verify free-tier allowance / sign-in path live before asserting it.

## Harness (filed in this PR)

- `harness/HARNESS.md` — The harness itself: the machine (skill + ledger + close-check + run procedure), built 2026-11-27.
- `harness/close_check.py` — Deterministic close-check over `ledger.json`; regenerates LEDGER.md.
- `harness/ndbw-sweep.py` — Turn-end sweep (never-drop-background-work, coded half).
- `harness/STAGE.md` — Stage record: apprenticeship, set by the founder 2026-11-21; agent reads, never writes.
- `harness/PROOF.md` — Harness proving itself retrospectively against the 2026-11-26/27 Prester John push failure.

## Not in the repo (by design)

- `harness/ledger.json` and `harness/LEDGER.md` — live working state; workspace-only by design, never filed.
- `*.write-lock` files — local lock artifacts, never filed.
