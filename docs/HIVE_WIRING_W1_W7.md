# Hive Wiring W0–W7 — disposition table

**Version:** 1.0-staging · **Date:** 2026-12-12 · **Main tip at staging:** `0700ee8ed896421fe8743db83e91097d931ff246`
**Design source:** DESIGN.md §17 (M1–M12) + §18 (W0–W7), 2026-12-06. **Founder go:**
Lord Ra L 2026-12-12 ~15:02 PST, "Proceed with hive wiring beyond navigation" — an exception
for build + PR from the behind-Queen-100% sequence; **not** merge/deploy/switch/key/money/
constitution. Gateway health at staging: HTTP 500 — merged is not verified-live; Queen 100%
not claimed. Nothing in this staging is merged, deployed, or verified-live.

**Done ladder (every step):** compiles → tested → wired → merged → deployed → verified-live.
A step is done only when its proof is verified by outside measurement; a file existing or a
PR merged is not proof. Each step's proof gates the next; a failed proof stops the sequence
with the failure named.

| Step | What | Gate | Proof | Blocker / disposition 2026-12-12 |
|---|---|---|---|---|
| **W0** | Close TAU's own loop first (precondition, TAU side): #23 checkpoint fixes + land staged #18 payload + post-merge refresh step | Founder "fire it" (D-H3) + fold-or-hold on #23 (D-H2) | `workforce.py recover` passes on committed checkpoint; WORKING_STATE names merged PRs; #18 payload on TAU main | **Parked on founder decisions D-H2/D-H3.** Hive staging proceeds under today's exception without claiming W0 closed; broken-loop import guard: Hive checkpoints must pass `recover` (W3) |
| **W1** | Platform registry → Hive, beside role registry (M2) | Founder review + go (given for build+PR) | File exists, every entry evidence-labeled, zero capability claim without evidence (P10) | **Staged:** `docs/PLATFORM_REGISTRY.md` — exact six recovered from TAU record, 7 labels, all Not yet tested. Merge = founder recording |
| **W2** | Universal entry protocol → Hive front door (M1/M12) | Founder go | A new session started at README reaches protocol → audit → open questions in order, demonstrated once by a session that does it | **Staged:** `docs/ENTRY_PROTOCOL.md` (9 steps + closeout). README/agent-instructions link is a separate founder-approved edit, not in this staging; proof session still owed |
| **W3** | Checkpoint/recover utility → Hive harness, alongside close_check.py (M6) | Founder go | Checkpoint → recover round-trip passes on generated checkpoint; broken one fails exit 1 with named keys (P1) | Machinery lane (not docs): staged separately by coordinator; checkpoints always `partial`, never self-certifying, refuse overwrite, never commit/push |
| **W4** | Capability assessment + Phase 3 → EX-04 + OP-01 (M3/M10) | Founder go | One recorded evaluation, all 15 evidence fields, independently validated or marked self-assessed/unverified | **Staged:** `docs/CAPABILITY_ASSESSMENT.md` + empty `docs/capability-ledger.json`. First continuity benchmark owed; placeholder filled by coordinator after the run — no result invented |
| **W5** | Phase 2 MCP operations (7 workforce ops) → free-tier router (M9) | Founder go **+ hosting/runtime decision** for the shared server | `handoffs.create` records `blocked` on invalid checkpoint; `tasks.register` refuses double-own (P6) | **Hosting decision unmet — parked.** Contract/machinery staging does not claim a live server; no credential stored or passed, ever |
| **W6** | Coordination protocol → Queen/Kai El/Council routing + handoffs (M5/M4) | Founder go **+ QB-8 live proof** (real founder directive routed live) | Handoff AI→AI through valid checkpoint; receiver resumes at first unresolved action, no duplicated work | **Staged shape:** `docs/WORKING_STATE.md` fed by ledger/brain/batch. QB-8 parked (directive + founder switch flip); tendon gap named, not closed; D-H7 refresh owner parked |
| **W7** | Signature policy → Hive (M8) | **Separate founder decision D-H1 — not bundled into W1–W6 go** | Next three Hive issues worked each carry signature (AI, model/version, provider, date, work done) | **Parked.** Entry-protocol closeout notes the step; not enforced until D-H1 decided |

## Mapping rows with no W step

| Row | What | Disposition |
|---|---|---|
| **M7** | Continuous improvement protocol (detected gaps → issues the system files for itself; Config 6 lifted from novel engine to Hive) | **No W step.** Shape adopted in ENTRY_PROTOCOL step 8 (capture learning / file gaps at right authority level). No machinery claimed; proof would be a gap detected and filed by the system itself — none claimed here |
| **M11** | Skill-hub connection (workforce = cross-AI coordination; skill hub = intra-repo dispatch; Council = one voice; three layers, no duplication) | **No W step.** Documented statement only, here: the layers are parallel and unlinked today in both repos; linking machinery is future work under its own go, not silently wired by this staging |

Other M rows map onto W steps: M1/M12→W2, M2→W1, M3/M10→W4, M4/M5→W6, M6→W3, M8→W7, M9→W5.
What does not map stays separate: TAU canon does not enter the Hive; Hive constitution
(soul.md F-001–F-006) is not exported; Hive money gate stays founder-gated in the Hive.

## Registry disposition (supports W1/W2/W6; ledger P9)

`harness/agent_registry.json`: 20 entries transformed from the workspace registry, computed
**5 CURRENT** (codex, champion, jurisdiction, admiral, all-law — persona-suite receipts
present-self-run) / **15 STALE** with named reasons (failed suites, skill-pair-only,
council-suite-only, partial, no receipt, passed recheck, hash differs). Zero invented exams;
receipts real-only. Reach prefixes PROPOSED and conservative — founder merge = recording,
never an expansion of PERMISSIONS.md. STALE = dispatch-refused until cured.
