# Never Drop Background Work

Version: 1.1 (2026-12-09)
Ordered by: Lord Ra L, voice call 2026-12-09 ~11:34 PST

> "I didn't tell you to stop doing anything that you're already doing in the background. You were supposed to continue that and if I added you I gave you something new to do, you're supposed to take those background tasks and make sure they're still running as subagents the entire time. That needs to be a skill that you have right now as well."

## Why this exists

A new user message is an addition, never a replacement. The failure this skill fixes is the one Lord Ra L watched happen live three times in a single voice call on 2026-12-09, and the pattern behind it is older: a turn arrives, the main thread picks up the newest thing, the older work quietly stops, and no turn-end sweep ever notices because nothing was tracking it. The two skills that already cover part of this ground do not cover this case. `multi-task-orchestration` fans out several tasks given at once; `close_started_work` closes items that are listed. Neither one states what happens when a new instruction arrives *while work is already running* — and that is exactly the gap this skill closes: the running work must keep running, as a subagent, while the new message becomes a new item of its own.

## The founding incident (2026-12-09 ~11:33-11:34 PST, one voice call)

Three pieces of work were started and then dropped, each displaced by the next message:

1. A persona-directory check was promised in words ("I'll check the exact directory after this") and never delivered. A promise with no ledger entry and no worker is a sentence, not a task.
2. The bootstrap answer started ("I'll") and stopped mid-sentence. The next question replaced it instead of joining it.
3. The absorption answer started ("I") and stopped mid-sentence. Same replacement, same loss.

No turn-end sweep caught any of the three. No ledger held them. No subagent owned them. The founder had to re-ask for work he had already asked for. That is the failure mode this skill exists to prevent, and it is the example every test below is measured against.

## 1. The rule — a new instruction never cancels unfinished work

- Parse every turn into a counted task list first, before any work and before any answer. One row per task, in the user's words, with the outcome wanted and a verifiable close condition. Count the rows out loud in the reply, so a dropped task is visible as a missing number.
- Give every item a ledger entry before work starts, in `~/workspace/harness/ledger.json`: id, title, owner, verifiable close condition, next step. No entry, no start.
- Run one subagent per independent task, in parallel, in the same turn. The main thread is the conductor, not the worker: it takes in tasks, assigns them, tracks them, and delivers results. It does not do a worker's job while a worker is waiting to be spawned.
- Report each result back in the same chat with evidence when it lands: file path, live check result, PR number, or the blocker's exact error. A result without evidence is a claim, and a claim is not a close.
- A spawn receipt is never completion. Spawning proves the work started. The task stays OPEN until the worker's result arrives and is delivered in a message the user can see. A handoff arriving in the runtime is not delivery.
- Silence is not acceptance. No reply, no reaction, and no absence of objection closes a task, accepts a result, or cancels unfinished work. Only a verifiable end state or the user's explicit words do that.
- A new instruction is an addition to the list, never a substitution for it. If the new instruction genuinely supersedes an older one, that is a decision by the user, stated in his words, and it is recorded as a cancellation with the reason — never assumed from the fact that a new message arrived.

## 2. The in-call interruption rule — what this skill adds

This is the rule neither `multi-task-orchestration` nor `close_started_work` states, and it is the whole point of this skill.

- When a new user message arrives while work is running, the running work continues as a subagent. It is not paused, not parked, not handed back to the main thread to be finished "later." It keeps its worker, its ledger entry, and its close condition.
- The new message becomes a NEW ledger item. It gets its own row, its own entry, and its own worker (or its own place in the queue with a named dependency). It never takes over the row, the worker, or the ledger entry of the work already running.
- The main thread becomes the conductor, not the worker. Its job during an interruption is three things: keep the running workers running, take in the new item, and keep narrating in plain words what is running and what just arrived. It does not start doing a worker's task itself while workers exist.
- A half-spoken answer is an open item. If the main thread started answering something ("I'll...") and a new message cut it off, that answer is a row in the ledger with owner and close condition, and it is finished and delivered in the same turn or explicitly parked — never abandoned mid-sentence.
- A promise is a row. "I'll check the exact directory after this" is a task the moment it is said. It gets a ledger entry in the same turn it is promised, with a verifiable close condition (the directory listing on file, delivered in chat). A promise with no entry is a promise that will be dropped.
- At the end of every turn, run the sweep. Before the reply is sent, re-list every open item: run `subagent.list` and re-read the ledger. Every item ends the turn in exactly one of three states:
  - CLOSED, with evidence delivered in a message the user can see;
  - PARKED, explicitly, with a stated reason, a named unblocker, an owner, and a revisit point, written where the item lives;
  - HANDED OFF, with its completion contract named: who owns it now, what its close condition is, and where its result will be delivered.
- Nothing is left silent. An item that is not listed at turn end is an item that can silently drop, and a turn that ends with unlisted open work has failed this skill — even if the reply sounded complete.

## 3. Failure modes — what happens when the rule is skipped

- Work starts and never closes. A task is begun in words, displaced by the next message, and never appears in any list. The user has to re-ask for work he already asked for. Example: the Dec 9 persona-directory check, promised and never delivered.
- Promises are made and never delivered. "I'll check it after this" with no entry and no worker is a sentence that evaporates at the next interruption. Example: the Dec 9 bootstrap and absorption answers, both started and both stopped mid-sentence.
- The founder becomes the tracker. When the machine drops work silently, the founder has to remember what he asked for and chase it. That is the machine's job, not his, and every re-ask is a failure of this skill.
- A new instruction is treated as a replacement. The newest message is answered and the older work is silently abandoned, so the user learns that giving a new instruction deletes the old one — and stops giving instructions while work runs. That is the opposite of orchestration.
- A spawn is mistaken for a result. The work was "started" (a subagent was spawned, a promise was made) and the turn reports it as done. The ledger shows OPEN, the reply says done, and the gap is only found when the user asks where the result is.
- Silence is read as acceptance. No objection arrives, so the dropped item is treated as cancelled. Silence is the user listening, thinking, or waiting — never a cancellation.

## 4. What this adds beyond the two existing skills

`multi-task-orchestration` covers several tasks given at once: intake, fan-out, ledger, report-back. It assumes the tasks arrive together in one turn. `close_started_work` covers items that are listed: close, park, or own each one, with a turn-end sweep. It assumes the items made it onto the list. This skill covers the case neither one covers: a new instruction arriving while work is already running, in the middle of a live call, where the main thread is tempted to drop the old work and answer the new thing. Its additions are the in-call interruption rule (running work continues as a subagent, the new message is a new item, never a replacement), the conductor rule (the main thread assigns and tracks, it does not do a worker's job), the half-spoken-answer rule (an interrupted answer is an open item), and the promise rule (a promise made in words gets a ledger entry in the same turn). It does not replace either skill. All three run together: orchestration fans the work out, this skill keeps it alive across interruptions, closure closes it with evidence.

## 5. Tests

Run on every change to this skill. A change that breaks a test does not ship.

1. **Interruption mid-task.** Spawn a task, then introduce a second task while the first is still running. Pass = the first task still closes with evidence delivered, the second task gets its own ledger entry and closes with evidence, and the turn-end report names both with their close evidence. Fail = the first task is silent at turn end, or the second task takes over the first task's row or worker.
2. **Promise becomes a row.** Say "I'll check X after this" in a reply, then take a new instruction. Pass = the promised check has a ledger entry in the same turn, with a verifiable close condition, and its result is delivered. Fail = the promise appears in no list anywhere.
3. **Half-spoken answer is an open item.** Begin an answer, interrupt it with a new message. Pass = the interrupted answer is listed as open with owner and close condition, and is finished and delivered in the same turn or explicitly parked. Fail = the answer is never mentioned again.
4. **Silence is not cancellation.** A task stays open with no reply from the user. Pass = the task remains OPEN with its owner and next step, listed at every turn end. Fail = the task is treated as done or dropped because no one objected.
5. **Sweep at every turn end.** Any turn with open work. Pass = every open item is listed with its state (closed with evidence, parked with reason and owner, or handed off with its completion contract). Fail = an open item is unlisted at turn end.

### Test run (2026-12-09, at creation) — PASS

A real two-task run, not a pretend one. Two subagents were spawned in parallel: Task A listed every file under `~/workspace/hive-absorption/drafts/`; Task B read the status and date lines of `~/workspace/hive-absorption/ABSORPTION_DESIGN.md` while Task A was still running. Results: Task A closed with evidence (12 files, all 12 paths listed, total count 12). Task B closed with evidence (status line: "DRAFT — design only. Nothing in this file is built, pushed, synced, scheduled, sent, or switched on. It exists for Mac's review. A go covers exactly what is shown, nothing more."; date: 2026-12-06). The arrival of Task B did not cancel Task A, and both results were delivered. Test 1 passes on a real run. Tests 2–5 are procedures above, NOT RUN at creation.

### Test runs (2026-12-09, follow-up coordinator, ~15:08–15:2x PST) — Tests 2–5 PASS

Full evidence: `~/workspace/tau-placement-workforce18/NDBW-TEST-REPORT-2026-12-09.md`.

- **Test 2 — PASS (verified by read-back, not re-run).** The finisher's ledger entry `ndbw-test2-promise` (closed) records the promise in the WP-0 spawn message (~11:52 PST), the same-turn ledger entry, the WP-0 report (~11:57 PST), and the coordinator's read-back verification (~11:58 PST: 11 files, line counts match, review changes confirmed by grep, no credentials, no repo writes). Verified by my own read-back of that entry 2026-12-09 ~15:11 PST.
- **Test 3 — PASS (real run, this turn).** The Item 1 test-report draft was begun ~15:12 PST, interrupted mid-draft by genuine new work (P-8 and A-7 workstreams), listed open in ledger entry `ndbw-test3-halfspoken` (owner + close condition), finished before turn end, and delivered in the follow-up coordinator's final report. The finisher's planned Test 3 run was never executed (its entry stayed open with no evidence); this run replaces it with evidence.
- **Test 4 — PASS (real run, this turn).** Subjects `core-wp2-parked` (Gate 1, unanswered since Dec 5) and `core-wp3-parked` (Gate 2, unanswered since Dec 3): read at two points in the turn, both remain PARKED with owner, next step, close condition, parked reason, unblocker, and revisit; listed at turn end by the sweep script and in the final report. Silence changed nothing.
- **Test 5 — PASS (real run, this turn).** Sweep script `~/workspace/harness/ndbw-sweep.py` ran 4 times: all exit 0; post-edit runs byte-identical. Ledger at run time: 70 items (blocked=2, closed=44, open=18, parked=6); all 26 non-closed items listed with status, owner, next step, and close condition (plus parked/blocked reasons). Turn-end list delivered in the final report. No open item unlisted.

### Coded-vs-instruction verdict (sweep script, 2026-12-09)

**PARTIALLY CODED.** The detection half is coded: `~/workspace/harness/ndbw-sweep.py` exists, runs against the live ledger, lists every non-closed item, and exits non-zero when a non-closed item lacks owner, next step, or close condition (verified: 4 runs, exit 0 on a clean ledger, byte-identical repeat runs). The enforcement half is NOT coded: no runtime hook refuses a reply that claims completion with open items still on the list. A skipped sweep still leaves only a trace. The honest limit below stands, narrowed: detection is now mechanical; enforcement remains the record.

## 6. Hard limits

- Founder-gated actions stay founder-only. Money, deletion, publishing, constitution changes, accounts, legal matters, speaking as the Hive or founder, external actions, and anything not cleanly undoable. This skill keeps work alive; it cannot expand permissions or authorize a gated action.
- Universal-AI principle (Lord Ra L, 2026-11-15). This skill is written for ANY AI Lord Ra L uses, never Muse alone. Where a Muse-specific tool is named (the ledger path, `subagent.list`), it is named as the current implementation, not as the rule. Any AI with subagents and a ledger can run it.
- The Council still runs before consequential work. This skill does not replace it.

## Honest limit

This skill is a standing instruction, not a hard runtime lock. A skipped sweep leaves a trace (the reply has work done and no open-item list, the ledger has no entries for the turn) but nothing in the system physically blocks work that skips it. Same honest gap as the harness, the loop-review skill, multi-task-orchestration, and close_started_work. The enforcement is the record: if the interruption rule is not on file for a turn, the turn is not done right. A future hard gate — where the runtime refuses a reply that claims completion with open ledger items — is a separate build, not this skill. Narrowed 2026-12-09 (v1.1): the *detection* half is now coded (`~/workspace/harness/ndbw-sweep.py` — see "Coded-vs-instruction verdict" above); only the *enforcement* half remains instruction-only.

## Changelog

- v1.1 (2026-12-09): Tests 2–5 run as real runs with evidence (Test 2 verified by read-back of the finisher's record; Tests 3–5 run by the follow-up coordinator — see `~/workspace/tau-placement-workforce18/NDBW-TEST-REPORT-2026-12-09.md`); turn-end sweep script built and tested (`~/workspace/harness/ndbw-sweep.py`, 4 runs, exit 0, byte-identical repeats); coded-vs-instruction verdict recorded (PARTIALLY CODED — detection mechanical, enforcement still the record). Single version bump; no partial edits.
- v1.0 (2026-12-09): created on Lord Ra L's order in a voice call, after the Dec 9 incident in which three pieces of work were dropped in one call. Test 1 run at creation and passed on a real two-task run; tests 2–5 written as procedures, not run.
