<!-- STATUS: EVIDENCE SNAPSHOT — immutable, non-governing · SNAPSHOT DATE: 2026-12-25 (PST) · SOURCE PIN: main 1699e765
MERGE EFFECT: filing only; merge does not ratify proposals/local-record claims herein (see PR description).
SOURCE GOVERNS: where this file and a cited source disagree, the cited source governs. SUMMARIZED IN: docs/founder/README.md -->

# THEHIVE Navigation Audit — Trinity Synthesis (Workstream 6)
**Date:** 2026-12-25 · **Repo:** TehutiRaEl/THEHIVE, main tip `1699e765` (PR #335, Dec 12) · **Mode:** read-only. No pushes, PRs, merges, or edits were made by any workstream; `.queen/soul.md` and workflows untouched.

## PROJECT
THEHIVE navigation / circuit / brain audit, Dec 25 2026 — five workstreams synthesized: (1) navigation map, (2) circuit wiring, (3) left-out/pushed-aside, (4) legal-team governance, (5) brain comparison. Source reports: `01-navigation-map.md` through `05-brain-comparison.md` in this folder.

## OBJECTIVE
Answer Lord Ra L's question plainly: can an entering AI (any provider) navigate THEHIVE, does signal actually flow through it as a circuit, what is dark or pushed aside, is the governance legally complete, and is the Hive — judged as a brain — lacking or wholesome? Every repair below is a proposal only; each needs his explicit go, founder gates named.

## CURRENT STATUS

### Headline verdict: LACKING as a living system — WHOLESOME as an anatomy atlas
The blueprint is unusually complete and unusually honest: laws F-001–F-006, a root map that labels its own gaps (41 routes / 21 gaps), permission tiers, veto seats, a founder queue, receipts design, an autonomy ladder that refuses to claim unproven autonomy. But by the electricity test — anatomy + live/wired + output reaching the next region — **0 of 13 brain regions are fully lit, only 10 of 41 map routes (24%) are merged-clean, and the one switch that is on (NANUET_BRAIN_WRITE) has produced zero writes in the brain store it guards.** Signal enters, gets stored, and gets commented on; it does not get decided, dispatched, executed, or receipted as work. This is not decay: the Nov 13 halt, Q-026 "no switch flips itself," and founder-only gates keep the Hive in a deliberate, gated coma. The best-designed regions (executive, veto, receipts) are the darkest; the only lit parts are the simplest (file storage, a Worker heartbeat, commentary). The Hive was built cortex-first, brainstem-last — the Dec 10 "gateway first" reversal is the record admitting exactly that. Calling it wholesome today would be softening.

### Critical shared limit (read before trusting any number)
**The GitHub connector returned HTTP 429 (too many requests) to all five workstreams on Dec 25 (~20:13 PST). Per the rate-limit hard-stop rule, no workstream retried or routed around it. The live repo tree was NOT re-verified on Dec 25.** Evidence bases, dated: PR #335 staging copies (Dec 12, commit `8550a88b`, base `0700ee8e`); Dec 10 expansive audit (main `04a6ef1f`); Nov 9 and Nov 15 local snapshots; and live public Worker checks Dec 25 ~20:13 PST (workstream 2 — the only Dec 25 live evidence). Main is taken as unchanged since PR #335 (`1699e765`) per the Dec 25 briefing record, not from a fresh tree read. Anything below that could have changed Dec 12–25 is labeled with its source date.

### The circuit — where signal flows and where it breaks
```
ENTRY ──► STORAGE ──► COMMENTARY ──► RECEIPT-OF-COMMENTARY      [LIVE tonight]
  │           │              │
  │           │              └── heartbeat 30-min, Arena #7909, 12k+ update rows
  │           └── D1 + Vectorize bound/healthy; proposals to id 121
  └── Worker landing, colony reports inbound (4DBRAIN Dec 25), POST routes exist

BREAK 1 — PROVIDER LAYER: 1 of 8 healthy (workers-ai only).
          claude/groq/mistral/deepseek 401, openrouter 404, openai/kimi unbound.
          Gateway /v11/gateway/health = HTTP 500, 15th straight morning.
BREAK 2 — QUEEN GATE: switch 9 (QUEEN_AUTONOMOUS_APPROVAL) OFF by founder design
          ⇒ queenReview() never runs ⇒ review log, domain routing, brain
          writes all starve downstream of one unflipped switch.
          Newest proposal: id 121, 2026-11-11, still pending, undecided ~6 weeks.
BREAK 3 — MEMORY: NANUET_BRAIN_WRITE=true (only switch on) but live brain
          counts = memories 0, decisions 0, training_samples 0.
          63 founder decisions sit in a separate D1 table, read by no code.
BREAK 4 — ROUTING: NANUET_DOMAIN_ROUTING=false (approved Nov 27, dashboard
          flip owed); QB-8 live proof parked, needs his one real directive.
BREAK 5 — DISPATCH: Akosha summarizes, does not assign. Campaign queue (Q-C)
          and Nanuet stages 4–6 NOT BUILT. Live tasks table: 1 task,
          assignee null. Executors (workflow dispatch, queue) gated/narrow.
BREAK 6 — EXECUTION/RECEIPT: loop outputs text commentary only. No commits,
          PRs, sends, or signed author/verifier/Queen receipt chain for
          executed work. W7 signature policy parked. 0 capability exams run.
```
Verdict on the circuit: **a live heartbeat loop, not a closed circuit.** Entry → storage → commentary → receipt-of-commentary flows; routing, decision, dispatch, execution, and work-receipt do not. Failure mode is fail-quiet: every guard degrades to commentary, so breakage looks like activity (12k update rows, 0 brain writes; agents narrate "15 blocked tasks" while the live table holds 1 unassigned task — commentary ≠ telemetry).

### Contradictions between workstreams — named and resolved
1. **Brain writes: 63 vs 0.** Workstreams 3/5 (Dec 10 record): "63 decisions written, never read," `nanuetRecall` zero callers. Workstream 2 (live, Dec 25): `/v11/nanuet/brain` counts memories 0 / decisions 0 / training 0 with write_enabled true. **Resolution: both true, different stores.** The 63 live in D1 `founder_decisions` (plus 302 in the record), read by no code; Nanuet's own brain store is empty. **Authoritative for the brain: the live 0.** This makes workstream 5's "hippocampus dim, write-only" an overstatement — corrected: the write switch is on and nothing has landed in the brain at all, while decisions accumulate unread in a side table. Owed: check whether any write path targets a third table.
2. **Founder queue/answered variants.** Workstreams 1/3 (Dec 10–12): extensionless + `.md` twins for both files, diverged in both directions, neither a superset; the Worker reads extensionless, the map routes humans to queue `.md` / answered extensionless. Workstream 4 (Nov 15 snapshot): exactly one of each. **Resolution: Dec 10–12 evidence is newer and wins; the twins exist and drift.** Workstream 4's finding stands as a Nov 15 baseline only. Queue state consistent across workstreams: 25 open, Q-001–Q-010 decided, decided Q-022/Q-026 still listed open (stale).
3. **Roster counts: 10 vs 20 vs 32 vs 17.** Workstream 2 live D1 roster: **10 agents** (Nanuet, Kai El, Ma'at, Solomon, Thoth, Sekhmet, Ptah, Horus, Akosha, **and a duplicate Orchestrator** — rename left two identities). Persona registry: **20 identities, 5 CURRENT / 15 STALE**, not consulted by the live Worker. `PERSONAS/` files: **32** (Council 8 + Legal Team 7 + support). L6 wiring: **0/17**. **Resolution: four different registries, no contradiction in counts — the contradiction is that they don't agree with each other.** The live roster has no CURRENT/STALE gate; the gated registry isn't live; Kai El and Akosha/Elders have no entry in `docs/AGENT_REGISTRY.md`, the very file the map routes to for them.
4. **Workflow count: 27 vs 28.** Dec 10 / Nov snapshot: 28 including `pages.yml`. Workstream 2 live listing Dec 25: **27 names, `pages.yml` gone** (consistent with removal PR #306). **Resolution: 27 is current;** README still badges the removed `pages.yml`. Triggers/success per workflow unverified (429).
5. **Root entries: 74 vs 77.** 74 verified live Dec 12 at pin `7b4af475`; +2 from PR #334 (ROOT_MAP.md, root-map.json), +1 from PR #335 (`harness/`) = **77 derived, not live-verified.** The map still prints the pre-#334 count. All map pins (`0700ee8e`) are one merge stale vs main `1699e765`; by the map's own refresh rule it indicts itself, and every "staged, not merged" header from the wiring PR is now false-as-to-merged (still true as to deployed/verified-live).
6. **Bindings: 11 declared vs 7 reported.** Nov 9 `wrangler.jsonc` declares 11; Dec 25 briefing says "7 bindings true." **Unresolved** — likely a health-payload subset; flagged, not reconciled. Owed on re-verification.
7. **Two gateways (three, counting the corpse).** `gateway/` (3 files, standalone Node proxy, parked behind Queen 100% per Q-025, zero live references) vs the Dec 10 in-Worker gateway routes (merged, HTTP 500, not verified-live) vs the older in-Worker `generate()` waterfall (1/8 providers alive). Workstream 3's "gateway parked" and workstreams 2/5's "gateway 500" describe different objects. Both true.
8. **Frontend size: 19,052 files vs 166.** Workstream 2 counts `frontend/` with node_modules (460M); workstream 3 excludes them. Same tree, different scope — do not sum scopes anywhere in this report.
9. **What is live: README vs map.** README (landing page): "10+ colonies online," FastAPI Queen, docker-compose production, 8-provider waterfall, constitution-sync to "all 6 active colonies." ROOT_MAP + CLAUDE.md: Worker is live system of record, backend stale/not deployed (Render 404), gateway 500, only Workers AI answering. **Resolution: map + live checks win; the landing page describes the dead system as live.** Three competing first-read orders also coexist (AGENTS: CLAUDE first; pointers: ROOT_MAP first then PERMISSIONS; ENTRY_PROTOCOL: queue before permissions, ROOT_MAP never named) with no reconciliation line anywhere, and the AGENTS→CLAUDE→ROOT_MAP→AGENTS chain loops with no "you have arrived, stop."
10. **Task state: 15 blocked vs 1 unassigned.** Agent commentary tonight vs live `/v11/tasks`. **Live table is authoritative;** commentary reads a stale digest.

## COMPLETED WORK
- Five read-only workstreams completed Dec 25: navigation map (41 routes/21 gaps parsed programmatically, hop counts, dead ends, loops), circuit wiring (15 live Worker endpoints checked ~20:13 PST, 27 workflow names listed live before the 429), left-out/pushed-aside (26 top-level dirs classified, parked-vs-orphaned split), legal governance (9 findings ranked, secrets scan by pattern, locations only, no values reproduced), brain comparison (13 systems mapped against anatomy/electricity/connection).
- This synthesis reconciled 10 cross-workstream contradictions (above) before judging.
- Nothing was pushed, merged, edited, flipped, or sent. The constitution trap files and workflows were read as text only, never touched.

## VERIFIED CAPABILITIES
Verified live Dec 25 (workstream 2): Worker heartbeat on 30-min cadence unbroken through tonight; `/v11/health`, debug/health, agents (10), pulse, updates, proposals (to id 121), tasks (1, unassigned), llm/status (1/8 healthy), memory/status, nanuet/brain (all counts 0), nanuet/autonomy (only NANUET_BRAIN_WRITE on), kai/autonomy (all 7 stages off), colony report inbound Dec 25. Gateway health HTTP 500 confirmed live tonight.
Verified Dec 10–12 (not re-verified Dec 25): root map 41 routes/21 gaps merged via PR #335; PERSONAS 0 references in `worker/src/index.js`; queue/answered twin drift; registry 20 identities 5/15; Kai El 0/71 decided-job items live; 459 persona tests written, none run; 0 capability examinations run.
Done-ladder placement: Worker+heartbeat+Arena+commentary = verified-live. Provider waterfall = deployed, failing. Gateway = merged, not verified-live. Nanuet brain = deployed, switch on, no writes. Domain routing Q-B = built/merged, switch off, QB-8 unproven. Campaign queue Q-C = not built. W1–W4 wired in repo; W5/W6 partial; W7 parked. Backend/frontend/automaton = filed-only relative to the live path.

### Reachable vs dark, with counts (scopes dated; do not sum across scopes)
| Scope | Reachable/lit | Dark/flagged | Source |
|---|---|---|---|
| Map routes | 10/41 merged-clean (**24%**) | 31/41 (**76%**: stale 16, draft 8, gap 3, filed 2, orphaned 1, legacy 1); 0 claim deployed/verified-live | Dec 12 |
| Root entries routed | 22/~77 (**≈29%**: 19 routed destinations + 3 entries) | ~55 root entries unrouted (root-clutter gap; loose reports, `download`, `ErrorBoundary.tsx.`, `.gitignoreb`) | Dec 12, 77 derived |
| Top-level dirs (26) | worker, frontend, tests, parts of docs/.github/scripts | **13 fully dark (50%)**, 6 semi-dark, 2 parked-dark (automaton, gateway/), 1 archived (.archive) | Dec 10/12 + Nov 9 counts |
| Repo rows | — | 38/103 (**37%**) placed-but-never-wired; 100 dormant items (39 mechanism never powered, 38 directive-only, 23 ambiguous) | Dec 10 |
| Files with zero live-path reference | live path = worker/ + docs/ assets + workflows | 11 dirs, ~2,658 files (incl. skills-library 2,594) of 23,076 snapshot files (**≈12%** by count; frontend's 19,052 incl. node_modules referenced only by frontend-ci) | Nov 9 snapshot |
| Brain regions | **0/13 fully lit**; 5 dim (hippocampus*, cortex-storage, brainstem, corpus callosum, language) | 8 dark (sensory, thalamic relay, executive, motor, sleep, reward, immune, cerebellar); sleep + motor absent outright | Dec 25 synthesis |
| Providers | 1/8 healthy (workers-ai) | 4× 401, 1× 404, 2 unbound | Live Dec 25 |
| Identities | 5/20 CURRENT (**25%**) | 15/20 STALE; live D1 roster 10 incl. duplicate Orchestrator/Akosha | Dec 12 / live Dec 25 |
| Personas wired | 0/17 (L6); 0 worker references | Council 8 + Legal 7 filed Dec 10, dark; 459 tests unrun | Dec 10 |

*Hippocampus "dim" is generous after reconciliation #1: write switch on, brain store empty, 63 decisions unread in a side table.

### Dead regions ranked by cost
1. **Constitution overwrite trap** — `constitution-receive.yml` regenerates root `soul.md` from `.queen/soul.md` on any push touching it, committing as a bot; `constitution-sync.yml` asserts the opposite direction. One bundled/accidental push silently rewrites F-001–F-006, bypassing F-005 Clause 3. Highest cost because it can corrupt the laws themselves and mask provenance. (Legal finding 1, CRITICAL.)
2. **Blood supply** — gateway 500 for 15 mornings, 7/8 providers dead, D1 token 19 days past Dec 6 expiry (issue #314; weekly d1-backup presumed failing, unverified), no live SHA exposed so live-equals-main is unprovable. Nothing downstream is real while this fails.
3. **Memory with no recall** — brain store 0/0/0 live; 63 founder decisions + 302-record unread by any code; `nanuetRecall` zero callers. Every other region operates amnesiac.
4. **Decision gate starved** — switch 9 off (by design) + routing unflipped + QB-8 unrun ⇒ newest proposal pending since Nov 11, Kai El 0/71, all autonomy stages off. The executive is drawn and dark.
5. **No dispatch/motor** — Q-C campaign queue and Nanuet stages 4–6 unbuilt; Akosha summarizes; 1 unassigned task; no signed receipt chain; 0 exams. Work cannot leave the Worker or be proven.
6. **Personas + skills dark ring** — PERSONAS 32 files / 0 worker refs; skills-library 2,594 files + `.claude/` ~405 files with no invocation path; skills canonical home undecided (0/83 connected Dec 10). His "eyes and ears and hands in the repo" cannot see.
7. **Homeless founder vision** — no canonical founder directory (5 competing candidates), no Nanuet/Queen document named in any entry chain, Akosha/Elders/Archon homeless, Kai El unsignable, intake/absorption workflow has no home, Charter §§45–88 missing. Six of ten navigation dead ends are parked founder picks, honestly labeled.
8. **Twin-file drift on the live decision path** — Worker reads extensionless queue/answered; humans edit `.md`; both directions diverged. Fail-open risk: the Queen reads a different record than the founder maintains.
9. **Navigation that lies at the front door** — README sells the dead FastAPI system as live, badges a removed workflow, architecture tree omits worker/PERSONAS/harness/ROOT_MAP; map pointer sits at line 194 of 196; three first-read orders; every pin one merge stale. A cold AI is misled before it is routed.
10. **Duplicated truth everywhere** — constitution ×6 homes, FLIP_THE_SWITCHES ×2 + SWITCHBOARD, roster ×3, memory ×4, gateway ×3; broken pointers (Makefile→nonexistent Jasper v9, frontend api.ts→dead `/v11/genesis/*`, colony.json→unserved endpoints, `soul_token.sol` no deploy record). The piles may be fine; the arrows lie.

### Brain verdict, condensed
13 systems tested for anatomy + electricity + connection: **0 fully lit, 5 dim, 8 dark, 2 absent outright (sleep/consolidation, motor output in operation).** Sensory dark (personas filed, tests unrun, gateway "voices only — not eyes, ears, hands"); thalamic relay dark (routing unflipped, Q-C unbuilt); hippocampus write-switch-on into an empty store with decisions unread elsewhere; cortex lit as storage, dark as brain (21 map gaps = unconnected cortical areas); prefrontal executive best-drawn and darkest (0/71, halt, switch 9 off); brainstem dim and failing (Worker pulse alive, gateway 500, token expired); corpus callosum dim (W1–W4 wired, W7 parked, 15/20 identities stale, constitution harness unwired); reward dark (0 exams, no A4/A5 earned, no revenue loop); immune dark and the damage proves it (15 mornings of 500, 19-day expired token, stale identities — every repair waits on the founder's dashboard hand); cerebellar correction dark (459 tests unrun, QB-8 unrun, receipts unsigned); language dim single-channel (one surviving provider; production outruns comprehension). **Lacking as a living brain; wholesome as an anatomy atlas.** Falsifier: a live check showing gateway green, read path working, and Kai El executing decided jobs.

### Legal top findings
> This is not legal advice. It is for educational purposes only, even if it is right.
1. **CRITICAL** — Two constitution workflows point opposite directions; one can overwrite canonical `soul.md` (dead region #1 above). Repair needs his ruling on ONE canonical source; losing workflow disabled in its own PR.
2. **HIGH** — `docs/GOVERNANCE.md` presents as "FULL CONSTITUTION" through F-013 (title says F-011); soul.md ratifies only F-001–F-006. F-012 (founder share 32–46% of real revenue, self-described "Fixed") and F-013 move money on unratified text; F-005 Clause 3 already strips such articles of rank. Ratify properly or demote in-header to unratified proposal; no agent should cite F-007+ as law meanwhile.
3. **HIGH** — Root MIT LICENSE (© 2026 "Sovereign Hive Collective," not Lord Ra L personally) grants the world use/copy/sell/sublicense over the whole public repo, likely including PERSONAS/ specs filed public Dec 10, unless they carry their own terms. Whether MIT was intended is not in the record — that gap is the finding. Needs his licensing ruling + attorney read before any sale.
4. **HIGH** — Permission tiers are prose, not mechanism: no CODEOWNERS found (Nov 15 snapshot), governance-advisory is warnings-only (`continue-on-error`, exit 0), branch protection is a recipe awaiting his dashboard flip, README's `POST /v11/validate` claim has no matching route found. Enforceability = each agent choosing to obey.
5. **HIGH** — Public repo + PAT-distribution workflows (`distribute-pat`, `grok-pat-distribute`, constitution-sync needing repo-scope `secrets.PAT` seeded to colonies): one leaked colony secret reaches the constitution repo. Token-shape hits were confined to scanner/test fixtures — no confirmed live secrets; only `.example` env files; `.gitignore` coverage correct. Secret-scanning run owed (blocked by 429); historical tokens need confirmed revocation, not deletion.
6. **MEDIUM** — Constitution chain half-built: `docs/CONSTITUTION.md` derived view is the model link (hash, source, regeneration); GOVERNANCE.md lacks that header; Dec 6 chain order (soul.md → GOVERNANCE.md → founder directory) unwired. Hierarchy itself is sound — soul.md F-001–F-006 > recorded founder decisions > mutable laws > rankless rest — the losing documents just don't say they lose.
7. **MEDIUM** — Public constitutional promises (F-001 deletion "within 5 minutes," data sale, F-004 explainability, 70/20/10 split) read as consumer commitments with no terms/privacy/entity/attorney review behind them. Sequencing gate before any user-facing launch, not alarm.
Sound and already governing: F-005's nine clauses, CONSTITUTION.md derived-view pattern, PERMISSIONS.md tier clarity, secret hygiene. Open legal questions for him, in order: (1) which soul.md is canonical and may the losing workflow be disabled? (2) F-007–F-013 ratify or demote? (3) Is MIT intended, personas included?
> This is not legal advice. It is for educational purposes only, even if it is right.

## TOOLS USED
Absorption skill v2 (part-by-part judgment; nothing adopted without his go); GitHub connector (429 hard stop — root + workflows listings obtained by workstream 2 before the stop; all other GitHub reads blocked); public Worker endpoint fetches (workstream 2, Dec 25 ~20:13 PST); local staging copies, Dec 10 expansive audit, Nov 9/15 snapshots, MEMORY.md Dec 25 briefing record; Elite Legal Team lenses (workstream 4); Council lenses (workstreams 3/5). No browser sign-in, no pushes, no workflow runs.

## RESOURCES CONSUMED
Six subagent workstreams, read-only. GitHub API quota exhausted (429) — the binding resource limit of this audit. No money spent, no accounts created, no keys used or exposed; secrets scan was pattern/locations only.

## OUTSTANDING TASKS
### Owed live re-verification (when the GitHub limit clears — one fresh run)
1. Live tree listing at `1699e765`: total files/dirs, root count (derived 77), file-level reachable %.
2. Blob read-back that PR #335 staging entry files match main byte-for-byte; `root-map.json` recount (41/21 presumed).
3. Dangling-reference sweep: every route destination + context-named path (`automaton/FLIP_THE_SWITCHES.md` vs root, `docs/gateway-console.html`, `docs/FOUNDERS_VISION.md`, `PERSONAS/README.md`); grep `PERSONAS`/`mogul` in `worker/src/index.js`; last-commit date per top-level dir; index-file sweep below root.
4. Legal: LICENSE text + PERSONAS/ terms as of Dec 25, CODEOWNERS, branch protection/rulesets, both constitution workflows' current form, FOUNDER_QUEUE variants, secret-scanning run, `/v11/validate` existence.
5. Circuit: workflow run success (incl. d1-backup on expired token), current route list post-gateway, live SHA (`/v11/debug/git`), bindings 11-vs-7 reconciliation, whether brain writes land in a third table.
6. Standing founder items the audit surfaced but did not move: D1 token renewal + provider keys (his dashboard), NANUET_DOMAIN_ROUTING flip + QB-8 directive, Phase 6a-1/2/3 filings (evidence/Mogul/legal v0.4, each own PR+go), Senior Programmer/Sherlock ruling, queue/answered canonical pick, founder-directory pick, skills/frontend/registry canonical homes.

## BLOCKERS
- GitHub HTTP 429: live tree, blob read-back, Actions status, and secret scanning all blocked Dec 25. Hard stop honored; no workaround attempted.
- Founder gates (by design, not failure): switch 9, routing flip, QB-8 directive, token/key renewal, merges, constitution canonical ruling, license ruling — each is his hand only.
- Nov 13 halt (frontend-only partial lift) still governs Hive work; lifting is his call. Queen 100% order Q-A → Q-B → Q-C with gateway first (Dec 10) remains the sequencing law.
- No live SHA: live-equals-main (`1699e765`) unprovable; Nov 22 (live ran unmerged code) vs Dec 9 (production serves main) contradiction unresolved.

## RISKS
- **Constitution corruption** via the armed overwrite trap — a single push touching `.queen/soul.md` rewrites the fixed laws under a bot identity (CRITICAL, legal finding 1).
- **Fail-quiet illusion of life:** commentary volume masks zero decisions/dispatch; agent narrative already diverges from live tables (15 blocked vs 1 task).
- **IP grant already made:** public + MIT may already license persona specs and lore to the world; revocation cannot claw back copies already taken.
- **Credential blast radius:** distributed repo-scope PAT in a public repo; expired/dead tokens (D1, Claude/Groq/Mistral/DeepSeek) signal maintenance debt an attacker reads as opportunity.
- **Twin-record decisions:** Queen reads extensionless, founder edits `.md` — decisions can be made against a record the other side never sees.
- **Stale-map trust:** every pin one merge stale, "not merged" headers now false; a cold AI following the map literally loops (AGENTS→CLAUDE→ROOT_MAP→AGENTS) or trusts README's dead-system story.
- **Promise liability:** F-001/F-004 public commitments without mechanism, terms, or entity, if a real user ever relies on them.

## NEXT ACTION
Top repairs in dependency order — **proposals only, each needs Lord Ra L's explicit go; founder gates named.** Skipping ahead re-creates filed-but-dark regions.
1. **Live re-verification run** (owed list above) once GitHub limit clears. Gate: none — read-only, Tier 1. Everything else prices off this.
2. **Constitution canonical ruling** — name ONE soul.md; disable the losing workflow in its own PR; wire the Dec 6 chain (soul.md → GOVERNANCE.md status → founder directory). Gate: **founder-only** (constitution change, F-005 Clause 3, own PR, never bundled). Blocks legal findings 1/2/6.
3. **Blood supply** — fix gateway 500, renew provider keys (Groq hand-rotation is the free win) and D1 token, expose live SHA. Gate: **founder dashboard** for keys/token; gateway fix PR-only, no merge/deploy/keys by Muse.
4. **Front-door truth** — README describes the Worker system, pointer moves to top of README/AGENTS/CLAUDE, one first-read order, dual SHA pointers collapsed, "not merged" headers corrected, map re-pinned. Gate: merge **founder-only**; edits are pointer/header only.
5. **One decision record** — pick canonical queue/answered variant, reconcile twins, Worker and humans read the same file. Gate: **founder pick + own PR** (touches live decision path).
6. **Memory recall** — unify brain store vs `founder_decisions`; Queen/Kai El read back the 63 + record; `nanuetRecall` gets callers. Gate: founder go (Queen 100% Q-A scope); without recall every later step is amnesiac.
7. **Thalamic relay** — flip NANUET_DOMAIN_ROUTING, supply the one QB-8 directive, run QB-8 as first routed signal. Gate: **founder dashboard flip + his directive** (approved Nov 27; flip is his hand).
8. **One identity registry** — merge D1 roster (kill Orchestrator duplicate), persona registry, SPORE_ROSTER; Kai El/Akosha/Elders get entries and signing identity (W7 unpark). Gate: founder go; W7 is a parked founder decision.
9. **Sensory wiring** — personas connected to founder's directory (needs his canonical-home pick), 459 tests run, reports landing where the executive reads; skills canonical home picked. Gate: founder picks + Phase 6 shape (one item, one PR, one go).
10. **Permissions mechanism + license ruling** — branch protection flip, CODEOWNERS, blocking governance check for constitution paths; MIT keep/replace/split ruling with corrected holder. Gate: **founder dashboard + founder legal ruling**; attorney read before any sale.
11. **Motor + reward** — build Q-C campaign queue/Akosha dispatch behind gates, first supervised receipted action; capability examinations run; A3→A4→A5 earned on N=3/5 clean runs. Gate: switch 9 stays off until Queen 100% + his yes; external contact Tier 2/3.
12. **Sleep/consolidation** — design the one absent organ: Hive-owned offline cycle replaying receipts, pruning 15 stale identities, consolidating write-only memory. Gate: founder design approval; does not exist even on paper yet.

## VERIFICATION EVIDENCE
- Workstream reports: `01-navigation-map.md` (routes parsed programmatically; staging copies `8550a88b`), `02-circuit-wiring.md` (15 live endpoints, Dec 25 ~20:13 PST; 27 workflow names live), `03-left-out-pushed-aside.md` (Dec 10/12 counts dated per row), `04-legal-team-governance.md` (Nov 15 snapshot + Dec record, findings marked [re-verify live]), `05-brain-comparison.md` (13-system anatomy/electricity/connection test).
- Live Dec 25 anchors: gateway health 500; brain counts 0/0/0 with write on; only NANUET_BRAIN_WRITE flipped; Kai stages all off; proposals newest id 121 (2026-11-11, pending); tasks 1 unassigned; providers 1/8; roster 10 with duplicate identity; heartbeat unbroken.
- Limit evidence: GitHub HTTP 429 in all five workstreams; no retry, no alternate route. Every Dec 25 claim above traces to a live Worker check, a dated Dec 10/12 verification, or a labeled Nov snapshot — none to a live tree read, because none happened.
- Falsifier for the headline: gateway green + read path working + Kai El executing decided jobs on a live check would move the verdict. Until then: **lacking as a living brain, wholesome as an atlas — a well-mapped Hive in a gated coma, heartbeat lit, everything that senses, routes, decides, acts, learns, repairs, or consolidates dark.**
