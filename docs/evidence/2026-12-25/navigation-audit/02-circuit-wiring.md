<!-- STATUS: EVIDENCE SNAPSHOT — immutable, non-governing · SNAPSHOT DATE: 2026-12-25 (PST) · SOURCE PIN: main 1699e765
MERGE EFFECT: filing only; merge does not ratify proposals/local-record claims herein (see PR description).
SOURCE GOVERNS: where this file and a cited source disagree, the cited source governs. SUMMARIZED IN: docs/founder/README.md -->

# THEHIVE Circuit / Wiring Audit — Workstream 2
**Date:** 2026-12-25 (live checks ~20:13 PST / 2026-12-26 04:13 UTC) · **Repo:** TehutiRaEl/THEHIVE, main tip 1699e765 (per brief; root listing ref confirmed `1699e7655f5b...` via GitHub MCP) · **Mode:** read-only. No pushes/PRs/edits; `.queen/soul.md` and workflows read only, never touched.

## Evidence basis & limits (read first)
- **[LIVE]** Public fetches of `thehive.sovereignhive.workers.dev` tonight: `/`, `/v11/health`, `/v11/debug/health`, `/v11/agents`, `/v11/pulse`, `/v11/updates`, `/v11/proposals`, `/v11/tasks`, `/v11/llm/status`, `/v11/memory/status`, `/v11/nanuet/brain`, `/v11/nanuet/autonomy`, `/v11/kai/autonomy`, `/v11/gateway/health`, `/v11/jobs`.
- **[REPO-LIVE]** GitHub MCP tonight: root listing (partial) + `.github/workflows` listing (27 files, names+sizes). Then GitHub MCP returned **HTTP 429**; per rate-limit rule I stopped all GitHub-provider requests for this task. Workflow triggers/jobs below are from the local snapshot, cross-checked against tonight's 27-name list.
- **[SNAPSHOT]** Local copy `[local workspace path]` (files dated 2026-11-09; pre-gateway — its `worker/src/index.js` has no `/gateway/health` route). Used for structure: wrangler bindings, route table, dispatch code, orphan counts. Anything that changed Nov 9 → Dec 12 is marked unverified unless live-checked.
- **[RECORD]** Brief + MEMORY.md THEHIVE section (Dec 25 briefing state).

---

## Verdict: is there a circuit?
**There is a live heartbeat loop, but not a closed circuit.** Signal flows entry → storage → commentary → receipt-of-commentary. It breaks at **routing/Queen decision** and again at **dispatch→execution**: nothing that enters becomes decided, dispatched work that executes outside the Worker and returns a signed receipt.

| Stage | State | Evidence |
|---|---|---|
| Entry | **Live** | [LIVE] `/` serves Kai EL OS landing; `/v11/proposals` (341 lines, ids to 121), `/v11/tasks`, colony reports in `/v11/updates` (4DBRAIN reported 2026-12-25T22:38Z). [SNAPSHOT] POST routes: `/proposals`, `/command_text`, `/colony/report`, `/hive/task-digest`, `/council/consult`, `/founder/nanuet/route`, `/nanuet/route`. |
| Routing | **Built, switched off** | [LIVE] `/v11/nanuet/autonomy`: `NANUET_DOMAIN_ROUTING=false`, blocked_by `NANUET_REVIEW_LOG=false`; domain router exists in code (`routeProposalDomain`, QB-2) but runs only inside the review-log path. QB-8 live proof still parked [RECORD]. |
| Queen decision | **Gated off** | [LIVE] `QUEEN_AUTONOMOUS_APPROVAL=false` (switch 9); Nanuet stages 4–6 (campaign observe/advise/delegate to Akosha) explicitly **NOT BUILT**. Newest proposal is id 121, 2026-11-11, still `pending`, `alignment_score:null`, `decided_by:null` — no proposal has been decided in ~6 weeks [LIVE]. |
| Queen memory | **Switch on, zero writes** | [LIVE] `/v11/nanuet/brain`: `provisioned:true, bound:true, write_enabled:true`, counts **memories 0, decisions 0, training_samples 0**. The one switch that is on has produced nothing — either no write path fires, or writes go elsewhere. This is the single clearest "wired but no signal" datum. |
| Dispatch | **Narrative only** | [SNAPSHOT] Akosha's own job description in code: "organizes it into one summary rather than routing anything itself; still write-only to hive_updates." [LIVE] `/v11/tasks` returns exactly 1 task (`weave the memory graph`, in_progress, **assignee null**). Real dispatch machinery exists in code — `dispatch_workflow` action (GitHub Actions dispatch), queue consumer `processQueueBatch` — but action-request execution is switch 7, unflipped [SNAPSHOT FLIP_THE_SWITCHES]. |
| Execution | **Text generation only** | [LIVE] Heartbeat every 30 min resolves/spawns Arena challenges (#7909 tonight) and one agent-work commentary per cycle, all via workers-ai fallback. No commits, PRs, sends, or external acts originate from the loop. |
| Receipt | **Receipt for commentary, not work** | [LIVE] `/v11/pulse` + `/v11/updates` rows land every cycle (id 12121 at 04:00:52Z) — the loop receipts itself. No signed author/verifier/Queen receipt chain for executed work exists in the live surface; W7 signature policy parked [RECORD]. |

**Where it breaks, in order:**
1. **Provider layer** — [LIVE] `/v11/llm/status` checked 04:00Z tonight: claude 401 invalid key, groq 401 expired key, mistral 401, deepseek 401 (One MCP), openrouter 404 guardrail, openai/kimi unbound. **Only workers-ai healthy.** Every reasoning/speed job falls back to it; tokens unreported.
2. **Queen gate** — switch 9 off ⇒ `queenReview()` never runs ⇒ review log, domain routing, brain writes all starve downstream of one founder flip (by design, but it means stages 1–3 built ≠ flowing).
3. **Dispatch→execution** — Akosha summarizes; she does not assign. Campaign queue (Q-C) not built. The only executors (workflow dispatch, queue jobs) are gated or narrow (venture-plan/legal-research async only).
4. **Gateway** — [LIVE] `/v11/gateway/health` **HTTP 500 tonight**, consistent with 15 straight mornings [RECORD]. The Dec 10 gateway-first build is merged, not verified-live.
5. **Provenance** — no live SHA exposed (`/v11/debug/git` exists in snapshot; not fetched — auth unknown), so live-equals-main (1699e765) remains unverified; Nov 22 vs Dec 9 contradiction unresolved [RECORD].

Note the agents' own commentary tonight says "15 blocked tasks" repeatedly, while `/v11/tasks` shows 1 unassigned task — agent narrative is reading a snapshot/task-digest, not the live table. Commentary ≠ telemetry. [LIVE both]

---

## Live Worker surface (tonight)
| Endpoint | Result |
|---|---|
| `/` | 200, Kai EL OS landing |
| `/v11/health` | 200 `healthy, version 11.0-edge` |
| `/v11/debug/health` | 200; d1 bound+healthy, workers_ai bound (gemma-4-26b), vectorize bound, assets bound, heartbeat alive, last pulse 2026-12-26T04:00:52Z |
| `/v11/agents` | 200; **10 agents**: Nanuet (reports_to null), Kai El→Nanuet, Ma'at/Solomon/Thoth/Sekhmet/Ptah/Horus/Akosha/**Orchestrator**→Kai El. Note: both Akosha AND Orchestrator exist live — the rename in code left a duplicate identity. |
| `/v11/pulse`, `/v11/updates` | 200; 30-min cadence unbroken through tonight |
| `/v11/proposals` | 200; newest 2026-11-11, pending; ids 117–121 are F-007 clones/compilation |
| `/v11/tasks` | 200; 1 task, unassigned |
| `/v11/llm/status` | 200; 1/8 providers healthy (workers-ai) |
| `/v11/memory/status` | 200; vectorize+ai bound |
| `/v11/nanuet/brain` | 200; provisioned, write on, **all counts 0** |
| `/v11/nanuet/autonomy` | 200; only `NANUET_BRAIN_WRITE=true` |
| `/v11/kai/autonomy` | 200; `enabled_now: []` — all 7 Kai stages off, stage 7 not built |
| `/v11/gateway/health` | **500** |
| `/v11/jobs` | 400 (needs params; route exists) |

Route table [SNAPSHOT, ~40 routes in one 5,013-line `worker/src/index.js`]: health, auth/token, agents, grading/wallet leaderboards, roadmap(+development, founder variant), founder/nanuet/route, nanuet/route, founder/whoami+login, tasks, governance/log, updates, townhall, proposals(+action-request), ventures/gaps+sandbox-runs, venture/plan, legal/research, automaton/infer, llm/status, jobs, command_text, files(+upload/get), pulse, memory/search+remember+status, kai/brain+autonomy, nanuet/brain+autonomy, tier3/status, debug/health+env+git+logs, colony/report+reports, hive/task-digest, council/consult, ws (Durable Object). Gateway routes added after snapshot [RECORD]; exact current route list unverified (429).

## Bindings & switches
- [SNAPSHOT wrangler.jsonc] 11 declared: ASSETS (docs/), AI, VECTORIZE (hive-memory), FILES (R2 hive-files), RATE_LIMIT_KV, LLM_QUEUE (producer+consumer), COMMAND_CENTER (DO + migration), DB (thehive-queen), KAI_BRAIN, NANUET_BRAIN, FOUNDER_KEY (Secrets Store). Cron `*/30`. ACCESS vars commented out ⇒ [RECORD] ACCESS_CONFIGURED false, `/v11/founder/*` falls back to FOUNDER_KEY.
- [RECORD] "7 bindings true" from Dec 25 briefing vs 11 declared — the briefing count likely comes from a health payload subset; discrepancy unresolved, flagged not reconciled.
- Switches [LIVE+SNAPSHOT]: flipped — Vectorize, R2, KV, Queues, founder key (Aug 2026), NANUET_BRAIN_WRITE. Off — QUEEN_AUTONOMOUS_APPROVAL (9), action-request execution (7), federation PR review (8), Cloudflare Access (11), all Kai ladder, Nanuet stages 2–6. Work cycle (10) on by default — that is the commentary loop.

## GitHub workflows — 27 live [REPO-LIVE names; triggers SNAPSHOT]
Snapshot had 28 incl. `pages.yml`; **pages.yml is gone from live list** (consistent with pages-yml-removal draft in workspace). Remaining 27 match snapshot names exactly.
- **Scheduled digests/probes (signal in):** architect-proposal-check (*/10m), venture-gap-mirror (*/15m), task-digest (4h), roadmap-digest (6h), campaign-roadmap-digest (6h), edge-health-probe (6h), ui-live-probe (6h), colony-health (daily), kai-el-bridge (02/03/04Z), d1-backup (weekly Sun).
- **CI/gates:** ci (push/PR), frontend-ci, governance-advisory (PR), architect-proposal-check dry-run.
- **Constitution (do-not-touch):** constitution-receive (push — copies `.queen/soul.md` over root `soul.md`: the armed trap), constitution-sync (push).
- **Sync/mirror:** sync-planning-docs, memory-vault-update, federation-issue-triage, federation-pr-review.
- **Manual/dispatch-only:** deploy (Oracle, workflow_run), distribute-pat, grok-pat-distribute, grok-bridge (repository_dispatch), kai-sandbox-run, set-repo-descriptions, providers-self-heal, th1-self-heal.
- Caveat: triggers from Nov 9 snapshot; whether each scheduled workflow is currently succeeding is **unverified** (429 stopped Actions reads; no Actions tool in read set anyway). D1 backup depends on the D1 token expired Dec 6 (issue #314) [RECORD] — presumed failing, unverified tonight.

## Registry & dispatch
- **Live roster:** 10 agents in D1 (above), incl. duplicate Orchestrator/Akosha.
- **Persona registry:** 20 identities, 5 CURRENT / 15 STALE, STALE = dispatch-refused [RECORD + Dec 12 staging doc]. It lives in staging (`hive-wiring-2026-12-12/staging/harness/agent_registry.json`), W1–W4 wired in repo per brief; the registry is **not** consulted by the live Worker (no evidence of it in snapshot code; live roster is a separate D1 table) — two registries, only one live, and the live one has no CURRENT/STALE gate.
- **Dispatch mechanisms:** (1) heartbeat work cycle — rotates one agent commentary per 30m; (2) LLM queue — async venture/legal only; (3) `dispatch_workflow` action-request — gated by switch 7 + founder approval; (4) GitHub digest workflows pushing into Worker; (5) colony reports inbound. None assigns a task to an agent and tracks it to a receipt.

## Done-ladder placement
| System | Ladder rung | Evidence |
|---|---|---|
| Worker + heartbeat + Arena + commentary | **verified-live** | [LIVE] pulse/updates tonight |
| Command Center assets (docs/) | verified-live (landing) | [LIVE] `/`; full UI unverified tonight |
| D1 queen DB, Vectorize, Workers AI | verified-live | [LIVE] debug/health |
| Provider waterfall (claude/groq/mistral/deepseek/openrouter) | deployed, **failing** | [LIVE] 401/404 tonight |
| Gateway (`/v11/gateway/*`) | merged, **not verified-live** (500) | [LIVE]+[RECORD] |
| Nanuet brain Q-A | deployed, switch on, **no writes** | [LIVE] counts 0 |
| Domain routing Q-B | built/merged, switch off, QB-8 unproven | [LIVE] autonomy |
| Campaign queue Q-C / Akosha dispatch | **not built** (stages 4–6) | [LIVE] autonomy text |
| Kai El ladder | built (1–6), all off | [LIVE] kai/autonomy |
| W1–W4 wiring | wired in repo | [RECORD] |
| W5/W6 | partial; W6 tendon = QB-8 | [RECORD] |
| W7 signature policy | parked (founder decision) | [RECORD] |
| Persona registry gate | filed/staged, not in live path | snapshot+staging |
| Backend (FastAPI, 82 files), frontend (19,052 files/460M), automaton | filed-only re live path | snapshot ref count below |
| Colony federation | partial: reports inbound live; PR review switch off | [LIVE] 4DBRAIN report |

## Dead regions & duplicated truth [SNAPSHOT counts; Nov 9]
Repo: 23,076 files, 3,107 markdown. Live path = `worker/` (828K) + `docs/` assets + workflows. Everything else is off-circuit:
- **Zero references from workflows/worker/wrangler/package.json:** gateway/ (3 files — an older standalone Node LLM gateway, superseded twice), ui/ (1), colony_sdk/ (2), sandbox/ (10), sandbox-ops/ (11), monitoring/ (3), memory-base/ (4), canvases/ (23), skills-library/ (**2,594 files, 28M**), docker/ (5), nginx/ (1), download/ (1). = **11 dirs, ~2,658 files** with no live-path reference.
- **Referenced but not live:** frontend/ 19,052 files (frontend-ci only), backend/ 82, automaton/ 44, Project_file/ 180, skills/ 1.
- **Duplicated truth:** `soul.md` root vs `.queen/soul.md` (overwrite trap); constitution also in `automaton/constitution.md`, `backend/constitution.py`, `memory/constitution/`, `canvases/constitution-hall`; `FLIP_THE_SWITCHES.md` ×2 (root + automaton/) plus `SWITCHBOARD.md`; agent roster ×3 (D1 live table, persona registry 20, SPORE_ROSTER/colony.json); memory ×4 (Vectorize, nanuet-brain, kai-el-brain, memory/ + memory-base/); gateway ×3 (gateway/ Node proxy, in-Worker generate() waterfall, Dec gateway routes 500ing).
- **Stale pins:** provider keys (4 dead), D1 token expired Dec 6, ACCESS unconfigured, F-007 proposal clones (88 compiled into #117; #118–121 re-filed after compilation, still pending), Orchestrator duplicate identity, `.gitignoreb` and `ErrorBoundary.tsx.` junk files at root [REPO-LIVE root listing].

## Absorption read-back (per skill v2)
Studied part by part; nothing adopted — this is an audit, gated lane. Judgment: the heartbeat/commentary loop is **already governing** reality (it is the live system); gateway + Q-B routing are **genuinely built but unproven**; Q-C dispatch, registry gating, signed receipts are **absent, not diluted**. No part of this report changes posture without Lord Ra L's go. Senior-programmer note: the failure mode is fail-quiet — every guard degrades to commentary, so breakage looks like activity (12k update rows, 0 brain writes).

## Open / unverified
Workflow run success, current route list post-gateway, live SHA, D1-backup status, "7 bindings" reconciliation, whether brain writes land under a different table — all blocked by GitHub 429 or auth-gated endpoints tonight; none guessed.
