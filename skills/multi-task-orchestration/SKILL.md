# Multi-Task Orchestration

Version: 1.0 (2026-12-06)
Ordered by: Mac, voice call 2026-12-06 ~12:43 PST

> "If not, you need to create that into a skill that fully orchestrates and harnesses all the agentic software capabilities in order to orchestrate sub-agents for the task that I'm providing you. That way you don't leave anyone out."

Standing instruction behind it (Mac, 2026-11-18): "when he gives several things at once, run them as sub-agents in parallel and orchestrate them." That instruction lived as a preference, not a skill. This skill makes it a machine.

## Why this exists

Mac gives several things at once — often in one voice turn, often while still talking. The failure mode is always the same: the first task gets done, the second gets started, the third gets answered in words and never started, and the fourth is forgotten entirely. The Dec 6, 2026 call is the proof: one turn carried the absorption second-brain gate, the constitution wiring question, the pages.yml removal PR, the AI Universal Harness synthesis, the issue-conversion rule, and this skill itself — seven tasks, and the ones that survived were the ones that had a subagent attached. A task with no worker and no ledger entry is a task that does not exist.

This skill is the intake, fan-out, ledger, and report-back loop that makes sure every task in a turn gets a worker, a ledger entry, and a delivered result — or a named owner and a next step.

## The loop — runs on every turn that carries more than one thing

1. **Intake** — parse the turn into a task list before doing anything else.
2. **Ledger** — every task gets an entry (owner + verifiable close condition) before work starts.
3. **Fan-out** — one subagent per independent task, in parallel, in the same turn.
4. **Work** — workers do their task; the orchestrator does nothing else.
5. **Report-back** — each result is delivered in the same chat when it lands.
6. **Close** — a task closes only on evidence or Mac's explicit cancellation.
7. **Routing question** — at the end of anything Mac provides, ask where it goes.
8. **Turn end** — run the close check; name every task still open, with its owner.

The loop is the mandatory-loop-review gate's companion: the gate decides *whether* work may start; this skill decides *how* several pieces of work run at once without losing one.

## 1. Intake — parse every turn into a task list

Before answering, before spawning, before any work: list the tasks in the turn.

- **One row per task.** Each row carries: the task (in Mac's words, not a paraphrase), the outcome wanted, the constraints (what is forbidden, what is founder-only), the owner (a named agent or Mac), and the verifiable close condition (a live check, a merged record, a sent message, a file on disk, a founder decision on file — "done" is not a close condition).
- **Count the rows out loud.** "That is seven tasks" — the count is said in the reply, so a dropped task is visible as a missing number.
- **Never drop a task.** A task that cannot be done now is still a row: it gets an owner, a next step, and a revisit point. A task that is only thinking out loud is still a row — its outcome is "nothing to do" and its close condition is Mac confirming that. See §4.
- **A question is a task.** "What harness do you mean?" is a row with the outcome "Mac's correction on the record" — it closes when he answers, not when Muse guesses.
- **Split one thing into one row, never two.** The investigative-lens rule binds here: a single expressed concern is one task. Splitting it creates false piles that let one half be dropped while the other is closed.
- **Never invent a task.** A row exists only for something Mac actually said, asked, or ordered. A task Muse thinks he *might* want is not a row — it is a question to ask, and it becomes a row only when he says so.

## 2. Fan-out — one subagent per independent task, in parallel

- **Independent tasks fan out in the same turn.** Do not run them one by one in the main thread. Spawn one subagent per independent task, all at once, each with a self-contained brief (task, outcome, constraints, every fact it needs — a child does not inherit the parent's transcript).
- **Dependent tasks wait.** If task B needs task A's result, B is spawned after A reports — but B's row already exists in the ledger with its dependency named, so the wait is visible, not silent.
- **A single coordinator when a task needs several subagents.** The coordinator owns the task, spawns its own workers, and reports one synthesized result. Nesting stops at the coordinator: a worker never spawns its own children. A worker that finds it needs help returns to the coordinator with the gap named.
- **A spawn receipt is never completion.** Spawning proves the work started. The task stays OPEN until the worker's result arrives and is delivered. A result that arrived but was never delivered is still open.
- **One question at a time to Mac.** While workers run, the orchestrator asks Mac nothing that a worker could answer from the record or a live check. If a worker is blocked, it gets exactly one question to Mac, immediately, through the orchestrator — never silent waiting.
- **Narrate while it runs.** Per jarvis-reciprocation: background work is narrated out loud in plain ELI5 words as it happens — start, findings, blockers + pivot, completion with evidence — while Mac listens in silence. Narration is not permission; founder-gated actions stay founder-only.

## 3. Ledger — one machine with the closure harness

Orchestration and closure are one machine, not two. The ledger is the harness ledger (`~/workspace/harness/ledger.json`); this skill is what fills it from a multi-task turn.

- **Every task gets a ledger entry BEFORE the work starts** — id, title, owner, verifiable close condition, next step. No entry, no start. The entry is added in the same turn the task is taken, not at the end.
- **The entry's owner is the worker.** A subagent's id goes in the owner field; a task the main agent does itself names the main agent; a task waiting on Mac names Mac.
- **The close condition is the same as the intake row's.** If the intake row cannot state a verifiable close condition, the task is not ready to fan out — ask Mac the one question that would make it verifiable, and park the row until he answers.
- **Run the close check at turn end.** `python3 ~/workspace/harness/close_check.py`. Every item must be CLOSED (end state verified, evidence recorded), OWNED (named owner + next step), or PARKED (reason, unblocker, owner, revisit point). Anything else is a violation: the reply may not claim the work done — it names the open items plainly.
- **A loss gets owned in the same turn.** What was lost, where it was last seen, who owns the recovery, next step — in the ledger and in the reply where it was found. "Pushed out along the way" is a loss, and it is recorded, not shrugged.

## 4. The end-of-turn routing question — fires every time

Ordered by Mac, 2026-12-06 ~12:42 PST (voice call): at the end of anything he provides, ask where it goes — and wait for his answer before placing it.

> "That way, in case certain things arise from my answers, those can become issues. This is that absorption skill I'm talking about to add and enhance to that absorption skill and be able to recognize and diagnose and ask is this an issue that you want me to, you know, post into the issues or is this just you, you know, venting or or expressing yourself about what the founder's vision is that way I can add it to the founder's vision. That way you can be able to delegate what it is that I'm giving you and express whether or not I want you to put it in a certain directory folder. That way it's a question every time at the end of anything that you're asking me that I'm providing you."

**The question, asked every time, in plain words:**

> "Is this an issue you want me to post, founder's-vision material, or something for a specific folder — or were you just thinking out loud?"

**The four answers, and what each one does:**

| He says | What happens |
|---|---|
| **Issue** | It becomes a tracked issue (draft first, then filed through the route that works). It stays open until resolved at 100%, with a timeline. It closes only on evidence. |
| **Founder's vision** | It goes into the founder's vision material (the vision files / FOUNDER_ANSWERED when it is a decision, the vision drafts when it is direction). Verbatim where it matters. |
| **A specific folder** | It is placed in exactly the folder he named — nothing else. If the folder does not exist, ask before creating it; never invent a directory to make placement easier. |
| **Thinking out loud / venting** | Nothing is placed, nothing is filed, nothing is built. It is recorded as thinking-out-loud in the turn's record and nothing more. Doing nothing is the correct outcome, and it closes the row. |

**Rules for the question:**

- **It fires every time.** At the end of anything he provides — an answer, a correction, a vision statement, a complaint, a task. No exception for short turns. A turn that ends without the question is a turn that failed this skill.
- **Wait for the answer before placing anything.** Nothing is filed, vision-added, or folder-placed until he answers. An unanswered routing question leaves the item OWNED (owner: Mac, next step: his answer), never silently placed on a guess.
- **Do not ask it twice for the same item.** Once he answers, the placement is done and the row closes on the placement evidence. Asking again is the bottleneck failure (Mac answering more questions than there is work).
- **The question does not replace the intake.** The routing question is asked *after* the intake list is built — it routes what was provided, it does not discover it.

## 5. Detective lens — recognize what he expressed, even when he never said the word

Mac corrected this skill's author twice in the same call (2026-12-06 ~12:40 PST), and both corrections are rules here:

> "It does not mean to turn all my founder questions in this chat into issues. It means to acknowledge and recognize what I have already labeled and expressed without the words me telling you this is an issue. It's the way I expressed it which became an issue. And the way I expressed it in which means you're going to have to use a detective investigative lens to go throughout this entire chat to do so, won't you?"

- **The way he expressed it is the signal.** A concern, a complaint, a "why was this never wired that way," a "this keeps happening" — expressed as a problem to be solved, with a cost if it stays unsolved — is an issue, even when he never said the word "issue." Recognize it and ask the routing question; do not wait for the label.
- **The investigative-lens rules bind:** never split one thing into two; keep his exact words (quote before paraphrasing); absence of record is not proof of a negative; a denial that names the thing is a naming; the removal gap stays open with its forks named; every rule cites its source.
- **Founder queue items are NOT auto-issues.** The 25 open items in `docs/FOUNDER_QUEUE` do not become live issues on their own — Mac answers them here and now. What becomes an issue is what *arises from his answers* — and only after the routing question is asked and he says "issue." Converting a queue item into an issue without asking is the exact error this skill corrects.
- **Venting is not an issue until he says so.** Expressing himself about the founder's vision is vision material, not an issue, until the routing question is asked and he answers "issue." Never upgrade venting to an issue on Muse's own authority.
- **A detected issue is a row, not a filing.** Detection puts it in the intake list and asks the routing question. Filing happens only after his answer. Detection without the question is assumption wearing the detective lens's name.

## 6. No-drop rule

- **An unfinished task gets exactly one question to Mac, immediately.** Never silent waiting. If Mac has not answered, the task stays OPEN with the question recorded and a revisit point.
- **A failed worker is a failed task, never a silent absence.** If a subagent fails, times out, or returns nothing, the orchestrator says so in the same turn: which task, what was attempted, who owns the recovery, next step. A retry is one fresh spawn, not a resume of partial state.
- **A result with no delivery is still open.** A worker's result that arrived but was never put in front of Mac does not close the task. Delivery is part of the close condition.
- **A chat yes is not a close** until it is recorded in the record that governs it. A draft is not a send. A merge is not a live change. A spawn is not a result.
- **When the turn ends, the open list is read out.** Every task not closed is named with its owner and next step. Nothing is left as an implication.

## 7. Report-back — deliver each result in the same chat

- **Each worker's result is delivered when it lands.** Not batched to the end, not held for a summary turn. A result delivered late is a result Mac could not act on.
- **The delivery carries the evidence.** File path, PR number, live check result, or the blocker's exact error — not "it worked." A result without evidence is a claim, and a claim is not a close.
- **Counts, every time.** How many tasks in the turn, how many closed, how many still open, how many failed — with the failed ones named and the reason for each. A total without the names is a summary, not a report.
- **A result that contradicts the plan is reported, not smoothed.** If a worker found the record says the opposite of what was assumed, the contradiction is delivered plainly, in the same turn, with the record cited.

## 8. Hard limits

- **Founder-gated actions stay founder-only.** Money, deletion, publishing, constitution changes, accounts, legal matters, speaking as the Hive or founder, external actions, and anything not cleanly undoable. Orchestration prepares the work and brings it to Mac for the decision. It tightens closure discipline only; it cannot expand its own permissions.
- **No merge, no send, no money, no switch flips without his go.** A subagent's brief never includes those actions unless Mac's go covers exactly them. A go covers exactly what was shown, nothing more.
- **Universal-AI principle (Mac, 2026-11-15).** This skill is written for ANY AI Mac uses, never Muse alone. No Muse-only mechanism is assumed: the loop is intake → ledger → fan-out → report-back, and any AI with subagents and a ledger can run it. Where a Muse-specific tool is named (the ledger path, the close-check script), it is named as the current implementation, not as the rule.
- **The Council still runs before consequential work.** This skill does not replace it. Orchestration runs the work the Council shaped; it does not decide what the work is.
- **No worker speaks to Mac or any outside party.** Workers return findings to the orchestrator. Only the orchestrator speaks to Mac, in one voice.
- **No worker takes an external action.** Send, publish, merge, spend, delete — none of these live in a worker's brief. Expansion is not commitment.

## 9. Hard-code into the harness — where this skill lives

This skill is machinery, not a standalone preference. It is placed in two harnesses:

### 9.1 The AI Universal Harness (TAU Universal AI Workforce Harness) — design placement

`~/workspace/state-of-the-art-system/DESIGN.md` §§15–20 maps the TAU workforce protocol onto the Hive. This skill is the **orchestrator machinery for mapping row M5 (Coordination protocol)** — the working-state + checkpoint + issue/PR conventions that coordinate work across AIs — and for **wiring step W6 (Coordination protocol → Queen / Kai El / Council routing and handoffs)**. The M5/W6 coordination layer needs an orchestrator that takes a multi-task turn, fans it out to workers, tracks each task, and reports each result back; that orchestrator is this skill. It also serves M12 (Onboarding that initiates): the intake list is what a new session runs on the open issues before continuing forward, and the routing question is what keeps a new session from placing founder material on a guess.

- **Exact mapping row: M5, as its execution machinery; W6, as the orchestration step.** The skill does not replace M5's working-state record or W6's two-layer routing (domain first, platform second) — it runs the tasks those layers describe.
- **Design placement only.** Nothing is wired live. Hive wiring waits for Mac's go, one step at a time, behind Queen 100% unless he excepts a step (DESIGN.md §18, D-H6). The skill file lives in the workspace; the Hive repo gains it only through the repo-sync-skills route (ledger first, copy, snapshot-push, read-back, close on commit SHA, Mac merges) when Mac says go.
- **The Council-as-sub-agents design is the same pattern at Council scale** (`~/workspace/hive-absorption/drafts/council-subagents-design.md` §1.4): an orchestrator that spawns workers, enforces phase gates, runs the one-voice check, and writes the audit trail. This skill is the general case; the Council design is the same machinery with lens briefs. Neither replaces the other.

### 9.2 The local Muse harness — reference

`~/workspace/harness/HARNESS.md` §5 lists this skill as the intake/fan-out machine that feeds the ledger: the harness's loop (§4.2, step 3 — every started item gets a ledger entry before work starts) is executed by this skill's intake + ledger steps. The harness is the closure machine; this skill is the orchestration machine; the ledger is the one place they meet. The reference is recorded in HARNESS.md §5.

## Senior-programmer properties — applied to this skill

From mandatory-loop-review v1.1, absorbed into the Council 2026-12-06. Each is a check on this skill, not an aspiration:

1. **Fail closed.** If the intake cannot be completed (a task's close condition cannot be stated, a worker fails, a routing answer is missing), the turn BLOCKS on that task. A missing check is a failed check, never a pass. An unrouted item stays OWNED by Mac, never silently placed.
2. **Idempotency.** Running the intake twice on the same turn must be safe: the same tasks, the same ledger entries — never duplicated rows, never a second spawn for the same task. Same input, same result.
3. **Rollback.** A bad fan-out is undone by closing the workers and returning the tasks to the ledger as OPEN with the reason — same turn, no rebuild. A bad placement (an item filed or folder-placed on a wrong guess) is undone by removing the filing and re-asking the routing question.
4. **Audit trail.** Every turn's intake list, fan-out, and report-back is in the record (ledger + turn reply). A skipped intake is visible: a reply with work done and no task count is a failed turn.
5. **Invariants, not aspirations.** The nevers are pass/fail checks on the delivered output: no task dropped without a named owner (drift), no result claimed without evidence (hallucination), no uncomfortable finding left out (censorship), no task list shortened by cutting substance (abridged/truncated), no finding softened (abated).
6. **Regression tests.** The test suite (§Tests) runs on every change to this skill. A change that breaks a test does not ship.
7. **One source of truth.** This file holds the rule. The harness, the Council design, and the AI Universal Harness design point to it; none restates it.
8. **Policy apart from machinery.** The rules (intake, ledger, fan-out, routing question) live apart from the machinery (subagent spawn, ledger.json, close_check.py), so either can change without breaking the other.
9. **Observability.** The task count, the open list, and the routing answers are visible to Mac in plain words, the same turn. Nothing decided in the dark.

## Tests

Run on every change to this skill. A change that breaks a test does not ship.

1. **Multi-task intake (TESTS.md, worked example).** A turn with 3+ tasks. Pass = every task appears in the intake list with task/outcome/constraints/owner/close condition, every task has a ledger entry before work starts, every task is fanned out in the same turn or parked with a named dependency, every result is delivered with evidence, and the turn-end report names the counts (closed / open / failed) with the failed ones named.
2. **Detective routing.** A turn where Mac expresses a concern without saying "issue" (e.g. "why was this never wired that way?"). Pass = the concern is detected as a row, the routing question is asked, and nothing is filed before he answers. Fail = filed on a guess, or never detected at all.
3. **Queue items are not auto-issues.** A turn where Mac gives answers to founder queue items. Pass = the queue items stay in the queue to be answered; only what arises from his answers becomes a candidate issue, and only after the routing question. Fail = any queue item converted to an issue without asking.
4. **No-drop on a failed worker.** A turn where a spawned worker fails or times out. Pass = the failure is reported in the same turn with the task, what was attempted, the owner of the recovery, and the next step; the task stays OPEN. Fail = the task silently disappears from the report, or is claimed done.
5. **Routing question fires every time.** Any turn where Mac provides anything. Pass = the routing question (or its answer, already given) is present. Fail = a placement made without the question, or a turn that ends with unrouted material and no question asked.

## The failure this fixes

The Dec 6, 2026 voice call: seven tasks in one turn, no intake list, no ledger entries at the start, and the tasks that survived were the ones that happened to get a subagent. The absorption second-brain gate was verified (gap found, anchors identified) and then not written for the rest of the call — a task answered in words and never started. The constitution wiring question was asked and then buried under the next three questions. The pattern is the same as the Prester John push: work with no ledger entry, no owner, and no close condition does not get done — it gets talked about. This skill is the intake that makes the talk into rows before the talk moves on.

## Honest limit

This skill is a standing instruction, not a hard runtime lock. A skipped intake leaves a trace (the reply has work done and no task count, the ledger has no entries for the turn) but nothing in the system physically blocks work that skips it. Same honest gap as the harness and the loop-review skill. The enforcement is the record: if the intake is not on file, the turn is not done right. A future hard gate — where the runtime refuses a reply that claims completion with open ledger items — is a separate build, not this skill.
