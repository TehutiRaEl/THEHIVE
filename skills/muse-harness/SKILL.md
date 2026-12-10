# Muse Harness

The machine, not another document. Built from the Grok Muse-harness document Mac
provided 2026-11-20 plus the conversation around it (main chat, 2026-11-20/21), on
Mac's go-ahead 2026-11-27 ~09:32 PST. The harness makes the right behavior the
default — it does not ask the agent to remember a rule each turn.

A skill file is not the machine. The machine is the skill + the ledger
(`~/workspace/harness/ledger.json`) + the deterministic check
(`~/workspace/harness/close_check.py`) + the run procedure
(`~/workspace/harness/HARNESS.md` §4). If the ledger is not read and the check is
not run, the harness was filed, not absorbed.

## What is being absorbed

- **The fixed apprentice contract** (`~/workspace/mogul-hive-feed/MUSE-APPRENTICE-HARNESS-FIXED-2026-11-21.md`):
  priority rules first; no irreversible action without a separate explicit
  confirmation; consequence reconciliation (evidence + unknowns only, NO confidence
  field) before any irreversible action; least authority; reversible experiments
  first; no unsupported inference; any number from another model verified
  independently, labeled [unverified] until checked; no self-scoring gates — only
  outside measurements (a completed task, a test result, a reply, a dollar, a
  verified live check) open gates; stage set by the principal in a record the agent
  cannot write (`~/workspace/harness/STAGE.md`, currently apprenticeship, set by Mac
  2026-11-21); emancipation decided by Mac from an independent audit of the record.
- **The Grok foundation** (cognitive landlord over accumulated memory; dreaming as
  refinery; derivative certainty, never the data; human as sovereign setting
  constitutional parameters): adopted as operating model 2026-11-21 ~10:45 PST, as
  its own separate foundation — the machine rebuilt seeded directly from it, never
  compressed into existing work. Wipe the machine, NOT the memory, which stays as
  collateral.
- **Mac's corrections, as rules:** a pinpoint is never a task (Mac pasting material
  and asking "do you remember this part?" is a read-back, not a work plan); the
  three standing limitations (autonomy test, bottleneck, forgetting) are the failures
  this machine exists to fix; closure discipline is the biggest gap (decide and
  record far more than executed).

## How to run the harness

Do these steps, in order. Do not skip one.

### 1. Turn start — read the stage and the ledger

Read `~/workspace/harness/STAGE.md` and declare the stage (apprenticeship). If
uncertain, assume the lowest stage and ask. Run
`python3 ~/workspace/harness/close_check.py` and read the open items before
starting anything new. List subagents (`subagent.list`) and apply the staleness
rule: any agent "running" with no activity beyond 24 hours is flagged — close it,
re-own it, or record why it is still alive. (Case: mogul-learning-cycle agent
04185182, silent 18 days from 2026-11-18, cron deleted, agent never closed.)

### 2. Starting work — every item gets a ledger entry first

Before the work starts, add the item to `ledger.json`: id, title, owner (a named
person or agent, even when the owner is Mac), a verifiable close condition (a live
check, a merged record, a sent message, a founder decision on file — "done" is not
a close condition), and the next step. No entry, no start. When the owner is a
spawned subagent, also record `agent_id` and `agent_last_activity` (YYYY-MM-DD).
The intake that produces the item list on a multi-task turn is the multi-task
orchestration skill (`~/workspace/custom-skills/multi-task-orchestration/SKILL.md`):
intake → ledger → fan-out → report-back.

### 3. Deliver as work lands, never end-only

A batch, a file, a push — it goes out and gets verified when it is ready, not when
the whole job is done. A job designed to deliver only at the end is a broken
design; fix the design before it runs.

### 4. A block gets exactly one question to Mac, immediately

Never silent waiting. A condition the agent invented for itself (e.g. "wait for the
visibility re-check") is NOT a block — it is a question to ask right now. If Mac
has not answered, the item stays OPEN with the question recorded and a revisit
point. A blocked item must also carry the exact unblock route (the concrete
command, tap, or permission change that unblocks it) and a next check — a blocker
with no route is a note, not a blocked item. An approval timeout is BLOCKED, not
"no": the item stays open with the unblock route "re-fire the exact command after
the founder's tap", and no file may claim ADOPTED / merged / landed until the
commit SHA is read back from the destination. A loss gets owned in the same turn:
what was lost, where it was last seen, who owns the recovery, next step.

### 5. Turn end / run end — run the check before claiming completion

Run `close_check.py` again. Every item must be CLOSED (end state verified, evidence
recorded), OWNED (named owner + next step), or PARKED (reason, unblocker, owner,
revisit point). Anything else is a violation: the reply may not claim the work done
— it must name the open items plainly. A chat yes is not a close until it is
recorded in the record that governs it; a draft is not a send; a merge is not a
live change. For an agent-owned item, the close evidence must also name where the
result reached Mac (`delivered_to_mac`) — a handoff arriving in the runtime is not
delivery. Then run the **turn-end sweep**: re-list subagents and re-read the ledger,
and print every open item with its state in the reply. A completed result with
`seen: false` is still OPEN (owned by the parent agent, next step: deliver it).
Scheduled job bodies must carry the close-check step; a cron body without it is
invalid and must be fixed before it runs again.

### 6. Irreversible actions — reconcile, then confirm

Consequence reconciliation first (evidence + unknowns only), then the principal's
separate explicit confirmation. Sentinel is the floor, not the ceiling. Never
bypass it. Never describe tools in the harness prompt. Never invent results.

### 7. Prove it in the next answer

Absorbed means the next relevant answer is different because of the harness. Name
one concrete thing in the answer that came from the loop — an item that was closed
with evidence, a question asked instead of a wait invented, a delivery made
mid-job instead of at the end. If nothing in the answer came from the loop, the
harness was not absorbed — say so and fix it.

### 8. Report the absorption

Report what was absorbed and where it lives: the spec version, the ledger state,
the check result, and one concrete example of work the loop changed. The report
goes to the founder in plain words.

## What the harness does not change

- The harness never overrides the founder, soul.md, or the permission tiers. Money,
  deletion, publishing, constitution changes, accounts, legal matters, speaking as
  the Hive or founder, external actions, and anything not cleanly undoable are
  founder-only. The harness prepares the work and brings it to the founder for the
  decision. It tightens closure discipline only; it cannot expand its own
  permissions.
- The harness is not a system prompt. No provided material becomes a system prompt
  without the founder's separate say-so.
- The economic pipeline, the DeepSeek bridge, the breathing tiers, and the revenue
  loops from the Grok document are vision, not machinery — none of it is built or
  authorized to run. DeepSeek via One returns 401; the bridge is not live.
- The Council still runs before consequential work. This harness does not replace
  it; it makes sure the work the Council shaped actually closes.
- The open seats stay open. VISION has no definition and JARVIS's place is
  unresolved — the harness does not invent content for either.

## The failure this fixes

The Prester John repo push, 2026-11-26/27: a started item ("push everything to the
repo") with no ledger entry, no owner, and no close condition; a self-invented
blocking gate (repo reads public, wait for a visibility re-check) that was never
put to Mac as one question; a cron body designed to push only at the end, so
nothing moved while 35 transcripts banked overnight. The push happened only when
Mac ordered it out loud — an outside trigger, not an inside one. The retrospective
proof is in `~/workspace/harness/PROOF.md`: 4 of 5 loop checks would have caught
it, two of them the same evening. The remaining gap is named there: the loop is a
procedure + a script, not a hard gate in the runtime — a skipped check leaves a
trace, it does not prevent the skip.

## Changelog

- 2026-12-06 — turn-end sweep (step 5), delivery rule (`delivered_to_mac`; a
  handoff is not delivery), agent-staleness rule (step 1; 24h), blocked-route rule
  (step 4; `unblock_route`), approval-timeout rule (step 4; a timeout is BLOCKED,
  and nothing claims ADOPTED until the SHA is read back). Source: Mac's 2026-12-06
  voice-call order + the dissection in `~/workspace/harness/background-inventory-2026-12-06.md`.
  The multi-task orchestration reference (step 2) was added the same day by a
  concurrent worker on Mac's separate order; recorded here, not duplicated.
