# repo-sync-skills

## Purpose

No skill or harness file is ever left sitting in the workspace. A skill that lives only here is a skill that was harbored, not delivered. This skill is the rule that stops that from happening again. It was created on Mac's order, 2026-11-27, after 17 skills and the whole harness were found sitting in `~/workspace/custom-skills/` and `~/workspace/harness/` while the Prester John repo held zero of them.

## The rule

Every skill created or changed, and every harness file created or changed, gets pushed to the repo **in the same turn it was made**. The workspace is staging. The repo is delivered. "Written to the workspace" is not "done."

## Procedure — same turn, no exceptions

1. **Ledger first.** Before or immediately after writing the skill, add its ledger entry: owner, and a verifiable close condition — "skill file present in the repo, verified on GitHub." No owner and no close condition means the check script fails, and the turn cannot report done.
2. **Copy into the repo.** Copy the skill into the repo's `skills/` directory (same name, same content). Copy changed harness files (`HARNESS.md`, `ledger.json`, `close_check.py`, `STAGE.md`, `PROOF.md`, `LEDGER.md`) into the repo's `harness/` directory.
3. **Push and verify.** Push with the snapshot-push procedure. Verify by reading the file back from GitHub (blob SHA must match the local file). A push with no read-back verification is not a push.
4. **Close with evidence.** Close the ledger entry with the commit SHA and the verification result as the evidence. Then run `close_check.py` — it must pass before the turn reports done.
5. **Skills README.** If a skill is added or removed, update the repo's `skills/README.md` in the same push so the list in the repo is never stale.

## When a push is blocked

A block is never silent waiting. The item stays open with the blocker named, the owner named, and exactly one question to Mac in the same turn. Binary files, size limits, and auth failures are named blockers, not reasons to hold the text files too — push what can go, and own what cannot.

## What this skill never does

- It never treats a file in the workspace as delivered.
- It never lets a turn close while a skill or harness item is open and unowned.
- It never expands permissions. Pushing to the repo Mac ordered is the job; pushing anywhere else, or publishing, or selling, is founder-only and needs his separate explicit yes.

## Proof it works

The failure it corrects: 2026-11-26–27, Prester John investigation — 17 skills and the harness built, zero in the repo, because the job was never entered in the ledger. The fix: this skill, the handoff package (HANDOFF.md + 3 skills + harness, pushed 2026-11-27, repo head `7e425f1e`), and the live-ledger entry for that package closed with push evidence.
