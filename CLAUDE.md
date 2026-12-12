# THEHIVE — the Queen node of the Sovereign Hive federation

THEHIVE is the Queen: a self-governing AI system across 10 GitHub repositories, with
constitutional law, a SOUL-token economy, and a Gladiator Arena for conflict resolution.
**Two real systems currently coexist in this repo, built in parallel by different sessions
on the same day (2026-07-14) — this file documents both honestly rather than pretending
only one exists.** Reconciling them into one coherent story is real, open work, not yet done.

## System A — the FastAPI / second-brain harness

- **`backend/`** — FastAPI app, 80+ `/v11/*` endpoints, tier2/tier3 math (`backend/core/`
  hdc.py/protocol.py/hive_mesh.py, `backend/tier2/` — thin re-export shims since 2026-07-22;
  the real dream engine + tesseract 4D math now lives in 4DBRAIN's `tesseract_math` package,
  4DBRAIN being the colony whose name actually promised it (see colony deep-integration
  Phase B in memory/planning/) — `backend/tier3/` quantum bridge + sheaf guild + arena
  renderer + IPFS pubsub.
- **`memory/`** — an Obsidian-style vault: 101-node knowledge graph (`_graph.json`),
  wiki-linked Markdown, `memory/planning/` for session plans.
- **`.claude/memory/memory.md`** + **`.claude/skills/hive-memory.md`** — the "second brain":
  a 4-layer model (quantum substrate → HDC associative firing → the explicit vault →
  the `.claude/` harness itself), with its own skill set: `brain-query`, `hive-status`,
  `colony-zoom`, `link-nodes`, `merge-verify`, `remember`, `role-deliver`, `soul-check`,
  `update-nav`.
- **`.queen/`** — constitution (`soul.md`) and colony manifest (`hive.yml`).
- **`soul.md`** (repo root) — **the canonical, legally-precise Constitution text.** F-001…
  F-006 with exact rate limits, the EVW wealth formula, mutable-law amendment process
  (2/3 guild vote + 30 days), and the Recursive Cycle (Capture→Evaluate→Prune→Feed to Kai
  El→Dissect→Return Lessons→Propagate) written as literal canonical law — not metaphor.

## System B — the edge Worker / genome (this session's work)

- **`worker/`** — the Cloudflare Worker (`worker/src/index.js`): D1 database, Workers AI,
  the `/v11` API actually serving production at `thehive.sovereignhive.workers.dev`,
  repeatedly verified live via the `edge-health-probe` GitHub Actions workflow (the
  container here cannot reach `*.workers.dev` directly — that workflow is the hive's real
  eyes on production).
- **`docs/`, `docs/app/`** — the production Command Center (legacy `docs/index.html` +
  the newer React `/app` bundle).
- **`FABLE_DNA.md`** — the transmissible genome, seven chromosomes: I ethics (a portable
  restatement of `soul.md`'s six laws — **`soul.md` is the precise legal text; where
  wording differs, `soul.md` governs**), II debugging method, III mesh communication,
  IV the Horde principle, V the Codex boundary, VI session-boundary harvest, VII mandate
  triage / governance review.
- **`THE_CODEX.md`** — narrative canon (Naunet/Nun, the Trinity, mythology). Real, honored,
  **never engineering law** — `FABLE_DNA.md` and a passing check win any apparent conflict.
- **`MANDATE_TRIAGE.md`** — how proposed directives get reviewed before adoption:
  devil's-advocate critique first, genuine value extracted second, nothing rubber-stamped.
- **`.claude/skills/`** (this session's additions): `fable-debugger`, `research-to-dna`,
  `session-harvest`, `pocket-dimensions`, `anomaly-triage`, `merge-readiness`,
  `nine-miss-truths`, `skill-census`, `connection-audit` (the Fable-5-level
  audit of whether everything is actually connected to what it should serve; 2026-11-22).
- **`.claude/Fable_memory.md`** — this session's continuity log (moved here from
  `Project_file/Fable_memory.md` by a parallel session on 2026-07-16; this file's stale path
  corrected 2026-07-22).
- **`Project_file/Founders Visonary Folder/SOURCES/`** — where the founder drops PDFs,
  books, web clippings, research notes for the hive to build from; routed through
  `research-to-dna` before anything becomes hive knowledge (see that folder's README for
  the licensing note).

## `automaton/` — the self-improving, self-replicating agent (2026-07-21)

Reverse-engineered from `Conway-Research/automaton` (MIT) at the founder's request — see
`automaton/NOTICE.md`, `automaton/ARCHITECTURE.md`, and the full devil's-advocate review at
`Project_file/Founders Visonary Folder/VISION/2026-07-21-vision-automaton-devils-advocate-005.md`.
A source-level review found five concrete gaps between what upstream's safety mechanisms claim
to do and what the code actually enforces (a "human confirmation required" action that behaves
identically to a hard deny; self-replication funding uncapped while an equivalent transfer tool
was capped; the agent able to edit its own financial/authority rule files; a real unencrypted
wallet key on disk; the only "supervised approval" concept in the codebase being non-functional
scaffolding) — this rebuild closes all five with real, running tests
(`automaton/test/gap-closure.test.js`, 15/15 green), decouples from Conway's proprietary cloud
in favor of THEHIVE's own Worker + provider waterfall (`POST /v11/automaton/infer`, a small new
route added to `worker/src/index.js` that reuses the existing `generate()` function verbatim),
and ships with two master switches (`AUTOMATON_FINANCIAL_AUTONOMY`,
`AUTOMATON_REPLICATION_AUTONOMY`) both defaulting off — real money and real process-spawning
replication are gated behind a founder-run flip (`automaton/FLIP_THE_SWITCHES.md`), while
self-replication *approval itself* is never optional regardless of either switch. Zero runtime
dependencies (Node 22's built-in `node:sqlite`/`node:test` only) — `cd automaton && npm test`
runs immediately, no `npm install`.

## Standing session defaults

- **Preamble before any work.** (Founder rule, 2026-11-10.) No AI works in this repo until it
  has told the founder, in plain language, the **what, why, how, necessity and projected
  improvement** of what it is about to do, plus cost and risk (cost froze the hive once).
  Read-only investigation is exempt; any edit, commit, push, PR, workflow dispatch,
  scheduled trigger/timer, or agent spawn is not. Consequential work (governance, security,
  money, CI/triggers, rewriting history, multi-agent fan-out) additionally waits for the
  founder's go-ahead, and an approval covers only the steps it described. Write it in full
  plain sentences, not caveman compression. Canonical rule and how to verify:
  `.claude/skills/preamble-gate/SKILL.md`. Delivered by this bullet, `AGENTS.md`,
  `.claude/INSTRUCTIONS.md`, `.mistral/INSTRUCTIONS.md` and a `UserPromptSubmit` hook
  (`.claude/hooks/preamble-reminder.sh`); `tests/unit/test_preamble_gate.py` fails if any of
  that is unplugged. **Honest limit:** this is a rule plus a reminder -- nothing mechanically
  blocks an AI that ignores it.
- **Always-on caveman.** Full caveman mode (`.claude/skills/caveman/SKILL.md`, intensity
  `full`) is this founder's default communication style from the start of every session —
  not opt-in per-session, not something to wait for a trigger phrase to activate. Caveman's
  own auto-clarity exceptions still apply (security warnings, irreversible-action
  confirmations, multi-step sequences where compression risks misread) — drop it there,
  resume after. Code/commits/PR bodies/technical content stay full, normal prose, per
  caveman's own existing rule. `caveman-eli5` remains available on request for
  explicitly-plain-English explanations; it does not replace this default.
- **Never write a bare "done."** A founder-ordered reality audit (2026-08-07) measured that
  34 of 36 `done` tasks had never been confirmed against production, and that 84% of tasks
  promising "verification owed post-merge" never got it — the caveat died with the session's
  context while the `done` marker survived. Every completion claim now names its level:
  `compiles` → `tested` → `merged` → `deployed` → `verified-live`, **not** cumulative by
  assumption (merged ≠ deployed; deployed ≠ anything ever ran it). A `verified-live` claim
  needs a checkable reference — run ID, SHA, or committed test path — enforced by
  `scripts/check-claims.py` in CI, which is the half that survives a context cutoff.
  Reasoning: `.claude/skills/wired-or-not/SKILL.md`. Findings:
  `Project_file/Founders Visonary Folder/VISION/2026-08-07-vision-reality-audit-007.md`.
- **Founder input changes the plan now, not later.** When the founder sends new information
  mid-work, `founder-input-intake` runs *before* the next action: does it INVALIDATE what's in
  flight (stop), CHANGE it (re-plan), CONFIRM it (proceed), or EXTEND it (fold in, don't
  derail)? The result gets written into the plan file, because a triage held only in a
  session's head dies with that session. `founder-directive-capture` still owns the permanent
  verbatim archive — run both, they're not alternatives.
- **Both lenses, or the decision is incomplete.** `memory/philosophy/dual-lens-framework.md`
  has always called both non-negotiable, but only `devils-advocate-audit` was ever built as a
  skill — so every "framework" decision before 2026-08-07 was single-lens by construction.
  `childlike-wonder` and the binding `dual-lens` gate now exist. Order is fixed: interrogate
  first, expand second (wonder first produces advocacy, not design). `hive-conductor` is the
  top-level orchestrator and runs this gate — **nothing sits above it**, deliberately.
  Batching rule: `memory/philosophy/resonance-interference.md` — amplify in phase, cancel out
  of phase; sequence the out-of-phase rather than merging them.
- **A false claim gets mined, not just discarded.** Founder correction, made three times
  before a mechanism existed (`Fable_memory.md` 2026-08-02; `HIVE_UPDATES/2026-08-08-directive-
  innovator-lens-correction-047.md`; `HIVE_UPDATES/2026-08-08-directive-fabrication-mining-
  049.md`): *"filtering-and-rejecting isn't the job."* `.claude/skills/fabrication-mining/
  SKILL.md` runs strictly **after** a claim is already judged false — never a substitute for
  reaching that verdict — and produces one of five verdicts, including the load-bearing null
  result `NO-SIGNAL` (some fabrications really are just wrong; a skill that always finds value
  is doing motivated reasoning, not analysis). `dual-lens` invokes it as a conditional Stage 3
  when the subject under review is source material with a discard pile to mine, not the hive's
  own design decisions. Companion `FABRICATION_PATTERNS.md` tracks recurring fabrication
  *shapes* across documents — a shape cited twice is predictive in a way one instance isn't.
- **The organism.** `.claude/skills/autonomous-hive-agent/SKILL.md` names how the hive's
  autonomy pieces (audit, execution, skill-drafting, compounding efficiency, cross-domain
  synthesis, scheduling) work together; `.claude/HIVE_PULSE.md` is the one page every
  autonomous/scheduled firing reads first. Read both before assuming a fresh design is
  needed for an autonomy question — check whether it's already covered first.

## What is NOT yet reconciled (read this before assuming one system is "the" system)

- ~~Whether `backend/` (FastAPI, System A) is actually deployed anywhere live~~ —
  **ANSWERED 2026-08-07, edge-health-probe run `31216723801`: it is NOT live anywhere.**
  `https://thehive-queen.onrender.com/v11/health` returns **404** — `render.yaml` is an
  undeployed blueprint, not a running service, and `deploy.yml`'s Oracle target is still
  gated behind an unset `ORACLE_HOST`. System A is real, tested code that runs nowhere.
  This is also why `docs/biosystem.html` shows *"Demo Mode — start JASPER backend to enable
  LLM"*: there is no JASPER backend to reach. One provisioning decision (task 53) would
  resolve all three. System B's Worker **is** live and now proven to be running its agents
  (run `31216919290`).
- Two frontend efforts exist: this session's React Command Center (`frontend/`,
  `docs/app/`) and a separate "gamified UI" component set on the orphaned
  `feature/gamified-ui-components` branch (HiveDashboard, ColonyCard, TesseractChamber,
  ConstitutionHall, MemoryVault, etc.). **CORRECTED 2026-08-18, via a real
  `branch-dissection` pass:** only `TesseractChamber` actually made it to `main`
  (byte-identical) — `HiveDashboard`, `ColonyCard`, `ConstitutionHall`, and `MemoryVault`
  never made it anywhere; they exist only on that orphaned branch. Founder confirmed this
  was real, wanted, unfinished work (not an experiment to discard) — real shape, fictional
  placeholder content, needs re-skinning with live federation data, not a rebuild. See
  `Project_file/Founders Visonary Folder/HIVE_UPDATES/` for the full directive.
- ~~Two skill sets exist side by side (System A's `brain-query`/`hive-status`/`soul-check`/…
  and System B's `fable-debugger`/`research-to-dna`/`skill-census`/…) with no cross-
  references between them yet.~~ — **RE-CHECKED 2026-08-18** (PR #180,
  `SKILL_CENSUS_REPORT_2026-08-18.md`): one correction, one partial resolution. System A's
  named list is not actually a skill set — all nine are `.claude/commands/*.md`
  slash-commands; System A's only real skill is `hive-memory.md`. Skill-to-command
  cross-referencing is still genuinely zero, but the `.claude/agents/` layer already
  bridges System A and B (`autonomous-hive-agent` and `checks-and-balances`, both System
  B skills, directly name and depend on System A's `constitutional-validator`/
  `colony-health-monitor`/`memory-librarian` subagents) — built after this line was
  written, never folded back in until now. One real, previously-undocumented duplication
  found: `/merge-verify` (command, check-only) and `merge-readiness` (skill, verify +
  autofix + re-push loop) cover the same capability two different ways.
- ~~`FABLE_DNA.md` Chromosome I and `soul.md` described the same six laws with different
  wording~~ — reconciled 2026-07-30. Three real drifts found (F-001/F-002 had dropped
  concrete mechanics — the 5-min/10-per-hour delete right, sell-transfers-a-copy, the EVW
  formula, the geometric-mean wealth combination; F-003 had inverted whose autonomy the
  law protects, describing the hive's agency instead of the person's right to decline).
  `backend/core/validator.py`'s real F-003 enforcement already matched `soul.md`, confirming
  the drift was in Chromosome I's prose, not the enforced law. Corrected per Chromosome I's
  own rule (`soul.md` governs); full test suite (256 passed) reverified after the edit.

## The one-line version

Two real systems, one repo, reconciliation is open work. `soul.md` is the precise
Constitution; `FABLE_DNA.md` is the portable genome and the newer governance chromosomes
`soul.md` doesn't cover. Probe production before claiming what's live — don't assume either
backend or either frontend is "the" one without checking. Everything ships gated by
F-001…F-006, and the founder holds anything irreversible.

## Root map pointer (appended 2026-12-12, existing content above preserved verbatim)

- Navigation for any AI provider: `ROOT_MAP.md` (human) + `root-map.json` (machine, v0.1.0), pinned to main `7b4af47599451f836fda1e574ae4d1e6919b6544`.
- Route by question type there first; lifecycle state is honest (filed != wired != merged != verified-live) and gaps refuse invention.
- This file and provider-named files are pointers to that map, not competing maps; rules above still govern.
- Founder-only stops (constitution, money, publishing, switch flips, merges/deploys) are marked in the map and never overridden by a flag.
- If main has moved materially past the pinned SHA, treat map lifecycle claims as stale until re-verified and re-pinned.

## Entry protocol / root map pointer (appended 2026-12-12, existing content above preserved verbatim)

- Start here, any AI provider: `ROOT_MAP.md` (human) + `root-map.json` (machine), pinned to main `0700ee8ed896421fe8743db83e91097d931ff246` (#333/#334 merged); route by question type there first, then check `PERMISSIONS.md` stops before acting.
- Entry-protocol, platform-registry, capability-assessment, working-state, checkpoint and workforce-ops routes are in the map; wiring build is proposed in a wiring PR — not merged, deployed, or verified-live. Gateway remains merged-not-live (health HTTP 500).
- Founder-only, never overridden: constitution, money/accounts, deletion, publishing, switch flips, merges/deploys. If main moves materially past the pinned SHA, treat map lifecycle claims as stale until re-verified and re-pinned.

This pointer supersedes the pinned SHA in the earlier root-map pointer above.
