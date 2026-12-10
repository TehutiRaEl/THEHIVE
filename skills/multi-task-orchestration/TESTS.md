# Multi-Task Orchestration — Worked Test Example

Version: 1.0 (2026-12-06). Runs the skill's tests against a real turn.

## The test turn

The Dec 6, 2026 ~12:36–12:44 PST voice call, main chat. One continuous turn
carried seven tasks. This is the worked example for Test 1 (multi-task intake)
and the evidence for Tests 2–5.

## Test 1 — Multi-task intake (7 tasks)

### Intake list (built before any work)

| # | Task (Mac's words) | Outcome wanted | Constraints | Owner | Verifiable close condition |
|---|---|---|---|---|---|
| 1 | "make sure it's wired that way" — soul.md → GOVERNANCE.md → founder's directory | Why it was never wired, answered; wiring prepared; issue filed | Halt standing; do NOT push anything touching .queen/soul.md before the B1 disarm | Main agent | Why answered from the record + issue drafted + wiring PR prepared |
| 2 | "the constitution obviously needs to be its own harness" + second-brain gate into the absorption skill | Gate added to absorption skill + ABSORPTION_DESIGN.md §12 | Gap verified by grep (zero matches for prior art / reverse engineer / crash / second brain); Mac's condition met | Main agent | Edits written; grep confirms the gate text present in both files |
| 3 | Remove pages.yml (founder decision 2026-12-06 ~12:31 PST) | PR filed for Mac's merge, deletion-only | No merge, no direct push to main, no other files changed | Subagent 73d7c752 | PR open on GitHub, or blocker named with the exact route needed |
| 4 | AI Universal Harness synthesis — TAU → Hive mapping | DESIGN.md extended with the mapping + hybrid wiring order | Design only; nothing wired; halt standing; PLC open founder decision; universal-AI principle; assumptions marked [ASSUMED] | Subagent 999933c0 | `~/workspace/state-of-the-art-system/DESIGN.md` §§15–20 present |
| 5 | "all these questions... need to turn into issues" — every Hive question in the entire main chat | Draft issues, deduplicated, with 100% close conditions | Drafts only; connector write-blocked (verified 403); founder queue items are NOT auto-issues; only what arises from his answers becomes an issue, and only after the routing question | Subagent ed77e67f | `~/workspace/thehive/main-chat-issues-drafts.md` with counts + dedupe table |
| 6 | "create that into a skill that fully orchestrates... sub-agents" | This skill: SKILL.md + TESTS.md + AGENTS.md + MEMORY.md entries | Universal-AI principle; no repo writes, no sends, no merges | This subagent (multi-task-orchestration build) | SKILL.md + TESTS.md exist; AGENTS.md + MEMORY.md entries recorded |
| 7 | "the skills... also need to be fully mapped into the hive" so any AI can use them | Mapping of every skill into the Hive | Drafts only; universal-AI wording; repo-sync-skills route when Mac says go | To be spawned | `~/workspace/hive-absorption/skills-hive-mapping.md` with per-skill status |

### Fan-out

- Task 3 → subagent 73d7c752, spawned 2026-12-06 ~12:32 PST.
- Task 4 → subagent 999933c0, spawned 2026-12-06 ~12:24 PST.
- Task 5 → subagent ed77e67f, spawned 2026-12-06 ~12:38 PST.
- Task 6 → this subagent, spawned 2026-12-06 ~12:46 PST.
- Tasks 1, 2 → main agent, not fanned out (they are the main agent's own
  investigation + edit work; fanning out the founder's direct questions to a
  worker that cannot ask him follow-ups would be the wrong split).
- Task 7 → not yet spawned at the time this test was written; row exists in
  the ledger with owner "to be spawned" — the wait is visible, not silent.

### Ledger

Tasks 3–6 carry ledger-equivalent tracking in their handoffs (spawn receipt +
result delivery). Tasks 1, 2, 7 are the gap this skill names: at the time this
test was written, tasks 1 and 2 had no ledger entries — the exact failure the
skill fixes (verified gap, anchors identified, edits not yet written; wiring
question asked, investigation not yet run). The skill's own build (task 6) is
the first task in this turn to get a real ledger entry before its work
completes — see `~/workspace/harness/ledger.json`, id `mto-skill-build`.

### Report-back (as of this test's writing, 2026-12-06 ~12:46 PST)

- Task 3: DELIVERED — PR NOT filed; connector blocked on writes (HTTP 403
  "Resource not accessible by integration"); draft saved at
  `~/workspace/thehive/pages-yml-removal-pr-draft.md`; exact route named
  (browser web-UI, or extend the GitHub App installation). Counted as
  BLOCKED with the route, not as done.
- Task 4: DELIVERED — DESIGN.md §§15–20 added (541 lines, ~85.6 KB);
  genuinely-new items named; wiring order W0–W7; correction recorded
  (SIGNATURE_POLICY.md does NOT exist on TAU main — staged, push timed out).
- Task 5: RUNNING — subagent ed77e67f, started 12:38 PST; no result yet.
- Task 6: THIS RUN — SKILL.md written; TESTS.md this file; AGENTS.md +
  MEMORY.md entries to follow in this run.
- Tasks 1, 2: OPEN — no result, no ledger entry at test time. Named here,
  not hidden.
- Task 7: OPEN — not yet spawned. Named here, not hidden.

**Counts: 7 tasks. 2 delivered (1 blocked-with-route, 1 done). 1 running.
1 in progress (this run). 3 open. 0 silently dropped.**

### Test 1 verdict

PASS on intake (all 7 rows present with task/outcome/constraints/owner/close
condition), PASS on fan-out (independent tasks spawned same turn), PARTIAL on
ledger (tasks 3–6 tracked; tasks 1, 2, 7 had no entries at test time — the
failure this skill exists to prevent, recorded here as the evidence for it,
not hidden). The partial is the point: the test catches the gap instead of
claiming it away.

## Test 2 — Detective routing

Turn: Mac, 2026-12-06 ~12:36 PST — "If it was never wired that way, can you
tell me why?" about soul.md → GOVERNANCE.md → founder's directory. He never
said the word "issue" in that sentence. The concern is expressed as a problem
to be solved, with a cost if it stays unsolved (the Queen cannot hold the
founder's material). PASS condition: detected as a row, routing question
asked, nothing filed before he answers. What actually happened in the call:
Mac then said "as well as stated as an issue" — he named it himself, and the
routing answer was given. The detection is verified by the fact that the
wiring question became task 1 in the intake list above without the word
"issue" in the original sentence.

## Test 3 — Queue items are not auto-issues

Turn: Mac, 2026-12-06 ~12:41 PST — "No, the 25 still open in my queue do not
become live issues. Those I'm going to still answer right now here and now."
The orchestrator's first answer had converted them (three-way split: answered
= closed, 25 open = live issues, answered-but-unexecuted = issues). Mac
corrected it. PASS condition: queue items stay in the queue; only what arises
from his answers becomes a candidate issue, and only after the routing
question. The correction is recorded here as the test's evidence: the first
answer FAILED this test, the correction is the fix, and the skill now encodes
it as a rule (§5). A test that only ever passes is not a test.

## Test 4 — No-drop on a failed worker

Turn: task 3 (pages.yml PR). The worker did everything right and the
connector failed with HTTP 403 on `create_branch`. PASS condition: the
failure reported in the same turn with the task, what was attempted, the owner
of the recovery, and the next step; the task stays OPEN. What happened: the
handoff reported the 403, the draft path, and the exact two routes (browser
web-UI now, or extend the App installation). The task is counted as BLOCKED,
not done, not dropped. PASS.

## Test 5 — Routing question fires every time

Turn: the Dec 6 call itself. The routing question ("issue, vision, folder, or
thinking out loud?") was defined in this call and is encoded in SKILL.md §4.
PASS condition going forward: every turn where Mac provides anything ends
with the question or its already-given answer. This test cannot pass
retroactively for turns before the skill existed; it passes from the first
turn after this skill is adopted. Status at writing: PENDING ADOPTION — the
skill is written, not yet absorbed. Absorption is proven when the next
relevant answer carries the question.
