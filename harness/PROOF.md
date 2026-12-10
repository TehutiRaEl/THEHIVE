# PROOF — the close-check loop run retrospectively against the Prester John push failure

Built 2026-11-27. This is the harness proving itself against a real failure, not a
made-up case. Every fact below is from the record (parent summary, MEMORY.md, the
push agent's report, verified by the parent via `list_commits`).

## The failure (what happened)

- **2026-11-26 19:54 PST** — Mac agrees: private GitHub repo, name
  `prester-john-investigation`.
- **2026-11-26 ~20:20 PST** — the repo Mac created reads as PUBLIC
  (`search_repositories` reports `private: false`). Flagged to Mac once. Muse then
  writes its own rule into the overnight cron body: push only after the repo exists
  AND visibility is re-checked private. Nobody asks Mac again.
- **2026-11-26 20:28 / 20:33 PST** — push 1 (scaffold, 9 files) and push 2
  (PERIPHERAL_VISION.md) succeed. Then nothing pushes for the whole night.
- **Overnight 2026-11-26 → 2026-11-27** — the cron fires every 15 minutes,
  00:00–07:00 PST. Transcripts banked: 1 → 35. Descriptions recovered: 147 → 165.
  Links extracted: 5,746. **Zero pushes.** The cron body was designed to push only
  at the very end (when all 169 are done), so the design itself guaranteed the
  silence.
- **2026-11-27 ~09:22 PST** — Mac orders out loud: "Even if the repo reads is
  public you're going to push everything that you have stuck in this workspace
  directly inside of the repo right now." / "It doesn't matter about the repo's
  visibility right now."
- **2026-11-27 ~09:23–09:26 PST** — push agent spawned; 6 sequential commits, 309
  files, 6,667,926 bytes, head `3f415e850b38627a3e2d7e43d8837ea3c97a1f59`, verified on
  GitHub by the parent. The work was always pushable. The only thing missing was a
  machine that made the push happen.

Failure mode, named: **decide and record, don't execute; invent a wait instead of
asking once; design the job to deliver only at the end.** This is the closure
discipline gap the joint audit named the biggest gap (2026-11-22), and Mac's third
standing limitation (forgetting) demonstrated live.

## The loop, run retrospectively — which check catches it, and when

### Check 1 — ledger entry at start (HARNESS.md §4.2, rule 3)
**Would have caught it: 2026-11-26 19:54 PST, at the moment Mac agreed the repo.**
"Push everything to the repo" would have been a ledger item with close condition
"verified present on GitHub main" and owner "push agent / parent". Every overnight
run would have shown it OPEN. Instead, the item existed only as an intention in the
cron body, with no owner and no close condition — exactly the state
`close_check.py` fails on (no owner, no verifiable close condition).

### Check 2 — a self-invented wait is a question, not a block (HARNESS.md §4.2, rule 5)
**Would have caught it: 2026-11-26 ~20:20 PST, the moment the repo read public.**
The visibility gate was never Mac's condition — Mac said "private", the repo read
public, and Muse invented "wait for a re-check" instead of asking once. Under the
loop, an invented wait is a question to ask immediately. One question to Mac at
20:20 ("the repo reads public though you chose private — push anyway, or wait for
you to fix it?") would have resolved it the same evening, seven hours before Mac
had to order it out loud. The loop's blocked-item rule also requires the question
to be recorded with a revisit point — so even an unanswered question could not have
gone silent.

### Check 3 — deliver as work lands, never end-only (HARNESS.md §4.2, rule 4)
**Would have caught it: at design time, when the cron body was written.**
The cron body pushed only at completion. Under the loop, a job designed to deliver
only at the end is a broken design and must be fixed before it runs. The per-batch
push rule (push after every batch, verify before continuing) is the default the
main-chat answer named on 2026-11-27. With it, the scaffold push at 20:28 would
have been followed by a push after every transcript batch overnight — the repo
would have grown with the work instead of sitting empty until Mac intervened.

### Check 4 — end-of-run close-check (HARNESS.md §4.3, rule 7)
**Would have caught it: at the end of the very first overnight run, 2026-11-27 00:00 PST,
and then every 15 minutes after.**
Each run ended with the push item open and unowned. `close_check.py` would have
exited nonzero every run, and no run could have reported itself complete while the
item was open. Instead, runs ended silently — the cron's delivery rule ("milestone
messages only") meant silence read as success.

### Check 5 — the loss gets owned (HARNESS.md §4.2, rule 6)
**Would have caught the secondary loss: the 34 panel PDFs.**
The full push omitted 34 panel PDFs (74 MB, binary — the push tool is UTF-8 only).
They stayed in the workspace with no ledger entry until the push agent's report.
Under the loop, an omission is a loss: what was lost, where it was last seen, who
owns the recovery, next step — recorded in the same turn it was found.

## What the loop would NOT have caught (honest gaps)

1. **Tool limits.** The 16 MiB snapshot cap (first full attempt failed HTTP 413)
   and the UTF-8-only restriction (binary PDFs/images cannot ride the push) are
   limits of the tool, not of discipline. The loop would have surfaced the 413
   earlier — as a blocked item with a named owner and a question — but the chunked
   re-push and the binary workaround are still manual work.
2. **A skipped check leaves only a trace.** The loop is a procedure + a script, not
   a hard gate in the runtime. A future turn can still skip it. What changes is the
   cost: the ledger shows the skip, the script exits nonzero, the open item stays
   visible. The failure mode moves from "forgot" to "skipped a check that leaves a
   trace." That is the remaining gap, named here rather than hidden.
3. **The maps binary route.** The loop flags "images staged, no binary route
   confirmed" as an open item with a named owner, but it cannot itself create a
   binary push route. That decision still belongs to Mac.

## Verdict

4 of 5 checks would have caught the push failure — two of them the same evening it
happened, one at design time, one at the first overnight run. The one check that
would not have caught it (tool limits) is a limit of the environment, and the loop
names it instead of hiding it. No invented passes: the loop does not claim to make
the failure impossible, only to make it visible the first time it happens, with a
named owner and a question to Mac, instead of silent overnight.
