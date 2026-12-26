<!-- STATUS: EVIDENCE SNAPSHOT — immutable, non-governing · SNAPSHOT DATE: 2026-12-25 (PST) · SOURCE PIN: main 1699e765
MERGE EFFECT: filing only; merge does not ratify proposals/local-record claims herein (see PR description).
SOURCE GOVERNS: where this file and a cited source disagree, the cited source governs. SUMMARIZED IN: docs/founder/README.md -->

# THEHIVE Navigation Audit — Workstream 3: Left-Out / Pushed-Aside
**Date:** 2026-12-25 · **Repo:** TehutiRaEl/THEHIVE · **Read-only.** No pushes/PRs/merges/edits; `.queen/soul.md` and workflows untouched (constitution-overwrite trap).

## ⚠️ Evidence limit — read first [SH][IS]
The GitHub connector returned **HTTP 429 (too many requests)** on the first call (`status`, 2026-12-25 ~20:13 PST). Per the hard-stop rule, **no further GitHub requests were made in this workstream** — no retry through another endpoint. Therefore **nothing below is live-verified on Dec 25**. Every number is dated to its source:

- **Dec 12, 2026 live-verified** (root-map build + wiring ledgers): root listing, `root-map.json` 41 routes / 21 gaps pinned `0700ee8e`, merged via PR #335; main has since moved to `1699e765` (PR #335 tip per MEMORY.md Dec 25 briefing) — so the map in-repo is *presumably* the 41/21 version, **unverified today**.
- **Dec 10, 2026 live-verified** (expansive audit, main `04a6ef1f`): 103 repo rows, wiring/reference greps in `worker/src/index.js`.
- **Nov 9, 2026 mirror** (`[local workspace path]`, tip `7af242d`): file counts only, labeled STALE. Used solely where no Dec count exists.

**Owed live check when the limit clears:** fetch `root-map.json` at `1699e765`, recount routes/gaps, re-run root listing, grep `PERSONAS`/`mogul` references in `worker/src/index.js`, last-commit date per top-level dir. Until then, treat Dec 12 counts as the last verified state, not current truth.

## 1. Root map — routes and gaps (last verified Dec 12)
`root-map.json` v0.1.0, pinned `0700ee8ed896421fe8743db83e91097d931ff246`: **41 routes, 21 gaps** (up from 35/21 at first build `7b4af475`; +6 wiring routes). Lifecycle split of the 41 routes:

| Lifecycle | Count | Meaning |
|---|---|---|
| merged | 10 | On main, presumably reachable |
| stale | 16 | Record ≠ reality — routed, but destination state untrusted |
| draft | 8 | Wiring routes proposed in PR #335 (harness-wiring, registry-identity, entry-protocol, platform-registry, capability-assessment, working-state, checkpoint, workforce-ops) |
| gap | 3 | Route points at a home that does not exist: founder-material, akosha-elders, intake-provided-material |
| filed | 2 | persona-dispatch, skill-lookup — in repo, not wired |
| orphaned | 1 | kai-el-status |
| legacy | 1 | jasper-legacy → `.archive/` |

**Only 10 of 41 routes (24%) were `merged`-clean; 31 (76%) carried a stale/draft/gap/filed/orphaned/legacy flag.** 5 routes are founder-only stops. The map itself is honest about this — the darkness is named, not hidden — but a cold AI following it hits a warning on 3 of every 4 routes. [DA]

### The 21 named gaps (Dec 12, verbatim topics)
founder-directory-canonical-home · constitution-wiring-d4 · founder-files-unread-d11 · queue-answered-canonical-variant · registry-hive-entries · gateway-not-verified-live · kai-el-not-live · personas-not-wired · charter-sections-45-88 · akosha-elders-homes · skills-canonical-home · harness-repo-vs-workspace · frontend-canonical-surface · backend-liveness · venture-canonical-list · brand-home · intake-home · jobs-liveness · provider-dirs-universal · root-clutter · queen-100-proof.

Grouped: **no-home gaps (7)** founder-directory, akosha-elders, skills-canonical, brand, intake, venture-list, frontend-surface · **unwired/unproven (7)** constitution-wiring, founder-files-unread, registry-entries, gateway-live, kai-el-live, personas-wired, queen-100 · **canonical-variant (1)** queue/answered · **missing-content (1)** charter §§45–88 · **liveness-unverified (3)** backend, jobs, provider-dirs · **hygiene (2)** root-clutter, harness-repo-vs-workspace.

## 2. Top-level inventory — indexed/routed or dark?
Root verified live Dec 12: **74 entries** (38 named in scoping §4.1 + assorted root reports/config). File counts: Dec 10/12 where verified, else Nov 9 mirror (STALE).

| Dir | Files | Routed? | Verdict |
|---|---|---|---|
| `worker/` | 38 (Nov 9) | worker-gateway-health | **Lit** — live system of record |
| `docs/` | ~70 + 9 subdirs (Dec 12); 106 (Nov 9) | docs-lookup + many | Lit but cluttered; `docs/app/` stale-bundle risk, `docs/mogul/` dark (§3), `docs/founder/` unactivated |
| `PERSONAS/` | 32 (Dec 10) | persona-dispatch (filed) | **Dark** — 0 refs in worker, no workflow/registry/founder-doc link (Dec 10 grep) |
| `Project_file/` | 180 (Nov 9) | visionary-logs, founder-material (gap), intake (gap) | **Semi-dark** — logs routed; ventures/vision folders are competing founder-home candidates, no canonical |
| `.claude/` | 405 (Nov 9); ~100 skill dirs (Dec 10) | provider-dirs (stale) | **Dark to the Hive** — session-side only; 1 code port bridge; `wired-or-not` output enforced in CI |
| `skills-library/` | 2,594 (Nov 9); ~25 categories | skill-lookup competing home | **Dark** — 0 worker refs, no workflow/route/doc invokes it (Dec 10) |
| `skills/` | 1 → 15 dirs filed PR #304 (Dec 10) | skill-lookup (filed) | **Dark** — filed ≠ wired; `visionary-recommender` cites dead `/v11/genesis/*` routes |
| `frontend/` | 166 excl. node_modules (Nov 9) | frontend-ui (stale) | Lit, but 3 live panels call dead routes (api.ts) |
| `ui/` | 1 | competing surface | **Dark** — not served (`wrangler.jsonc` serves `docs/` only), no link verified |
| `canvases/` | 23 / 12 canvas dirs | brand-design-output (stale) | **Semi-dark** — routed as brand home by default, contents unverified, no canonical kit |
| `backend/` | 82 (Nov 9) | backend-automaton-colony (stale) | **Dark** — CI-tested, never deployed; its `/v11/genesis/*` surface is what frontend/skills still cite |
| `automaton/` | 44 (Nov 9) | same route | **Parked-dark** — switches OFF by design/founder decision (Q-005 keep off) |
| `colony_sdk/` | 2 | same route | **Dark** — listed only, never deep-read |
| `docker/` + compose/Render/nginx | 5+ | — (no route) | **Dark** — no CI builds/deploys them; Render manual, no deploy record |
| `gateway/` | 3 | worker-gateway-health (partial) | **Parked-dark** — free LLM gateway, queued behind Queen 100% (Q-025); distinct from merged Worker gateway |
| `memory/` | 151 (Nov 9) | knowledge-fact-lookup (stale) | Semi-dark — competing with `memory-base/`, `.queen/`, D1; graph copy in `docs/memory/` stale between deploys |
| `memory-base/` | 4 | competing home | **Dark** — served only by local `server.js`, no deploy |
| `.queen/` | 4 (Nov 9) | queen-status (stale) | Semi-dark — contents unverified Dec 12; `hive.yml` lists never-created colonies; **trap-adjacent, do not touch** |
| `.github/` | 28 workflows (Dec 10) | jobs-automation (stale) | Mixed — ~half never-fired/no-op (federation, colony-health, kai-sandbox, oracle deploy, grok bridge); pages.yml removed PR #306 |
| `scripts/` | 17 (Nov 9) | jobs-automation | Mixed — `check-claims.py` wired in CI; remainder unverified |
| `monitoring/` | 3 | jobs-automation | **Dark** — listed only |
| `sandbox/` + `sandbox-ops/` | 10 + 11 (Nov 9) | jobs-automation | **Dark** — listed only, liveness unverified |
| `tests/` | 25 (Nov 9) | jobs-automation | Lit via CI (pytest) |
| `harness/` | contents unverified Dec 12 pre-#335 | harness-status/wiring | Semi-dark — workspace harness (198 tests) is mirror, not canonical; #335 wiring merged, live unverified |
| `.archive/` | 10 (Nov 9) | jasper-legacy | **Deliberately dark** — Jasper legacy by Q-028/PR #255 (§3) |
| `.grok/` / `.mistral/` | 1 / 16 (Nov 9) | provider-dirs (stale) | **Dark** — session dirs, Grok key expired, no live consumer |
| Root loose files | ~36 of 74 entries | root-clutter gap | **Dark** — BRANCH_AUDIT, REPO_SURVEY, SKILL_CENSUS ×2, `download`, `ErrorBoundary.tsx.` (trailing dot), `.gitignoreb`, `soul_token.sol` (no deploy/test record), `server.js`, `colony.json` (claims unserved endpoints) |

**Dark count:** of 26 top-level dirs above, **13 fully dark** (PERSONAS, .claude-to-Hive, skills-library, skills, ui, backend, colony_sdk, docker, memory-base, monitoring, sandbox×2, .grok/.mistral) + **6 semi-dark** (Project_file, canvases, memory, .queen, harness, docs-subdirs) + **2 deliberately parked-dark** (automaton, gateway) + **1 deliberately archived** (.archive). Only `worker/`, `frontend/`, `tests/`, and parts of `docs/`/`.github/`/`scripts/` are lit. Dec 10 cross-check: **38 of 103 repo rows (37%) placed-but-never-wired**; dedicated dormant inventory: **100 dormant items** (39 directive+mechanism never powered, 38 directive-only, 23 ambiguous placement). [IS]

## 3. Pushed-aside items — evidence
| Item | Where | Evidence | Last touched |
|---|---|---|---|
| Council 8 + LegalTeam 7 personas | `PERSONAS/` 32 files | Filed `fffdf5d2`; **0 references** in `worker/src/index.js`, no workflow/`.queen/hive.yml`/GOVERNANCE/founder-doc link (Dec 10 live grep); L6 0/17 wired | 2026-12-10 |
| Senior Programmer + Sherlock | workspace only | Drafts built Dec 10, filing paused; Sherlock fragmented across 4 versions, name/version ruling open | 2026-12-10 |
| Mogul persona | workspace only (`[local workspace path]`) | Not in repo; Phase 6a-2 filing awaiting go | 2026-12-12 review |
| Mogul corpus in repo | `docs/mogul/` (903KB corpus + 160KB log + sources) | Q-041 four questions open (exists? treasury? domestic-first? prove-it?); design exists, no build, no route names it — docs-lookup only | unverified |
| Legal team v0.4 | workspace / Phase 6a-3 | Fixes queued, awaiting go; filed LegalTeam is v0.3-era; 20 skill mappings all inferred, no legal-research skill | 2026-12-12 review |
| Phase 6 evidence | workspace | 6a-1 evidence / 6a-2 Mogul / 6a-3 legal, each own PR+go; 6b halted-area filings parked | 2026-12-12 |
| Jasper Quantum NaNuet v7.0 | `.archive/` (`jasper_v10_complete.py` etc.) | Legacy by Q-028 (2026-11-14), PR #255 merged 2026-11-18; **but** `Makefile dev:` still runs nonexistent `jasper_v9_complete.py` — archive is clean, pointer is broken | 2026-11-18 |
| Akosha + Elders (Ma'at, Solomon, Thoth, Sekhmet, Ptah, Horus, Archon) | **no repo home** | `docs/AGENT_REGISTRY.md` zero Kai El/Akosha mentions (Dec 10); route lifecycle `gap` | — |
| Kai El registry identity | no Hive registry entry | Cannot sign Hive-side; 0/71 audit items doing decided job live; route `orphaned` | 2026-12-10 audit |
| Founder directory | 5 competing candidates | `Project_file/FOUNDERS_VENTURES/`, `FOUNDERS_VISONARY_PLAN/`, `Founders Visonary Folder/`, `docs/founder/`, `docs/FOUNDERS_VISION.md`; `docs/founder/` zero worker refs, served-but-unconsumed | Dec 12 |
| Founder decision store | D1 `founder_decisions` (63) + record 302 | Read by no code; behind Access; brain-write ON, nothing reads back (`nanuetRecall` zero callers) | Dec 10 |
| Queue/answered twins | `docs/FOUNDER_QUEUE` + `.md`; `docs/FOUNDER_ANSWERED` + `.md` | Both-directions drift; Worker reads extensionless; queue stale (decided Q-022/Q-026 listed open); 25 open, Q-001–Q-010 decided | Dec 12 |
| Charter §§45–88 | missing | OPERATOR_CHARTER v0.5; DaVinci/JARVIS/Alfred undefined there; VISION shell undefined, VISION/JARVIS question-only | Dec 12 |
| Commerce engines | persona filed, no engines | Q-016 decided "several engines, one lens"; Q4–Q7 open | 2026-11-21 |
| Intake / absorption sync | no home | Absorption sync never ran live; 64th decision unsynced; provided-material rule is posture, not workflow | Dec 10 |
| Brand home | `canvases/` by default | No canonical kit; `docs/DESIGN_TOKENS.md` contents unverified | Dec 12 |
| 23 business plans / ventures | `docs/ventures/manifest.json` lit; plans partial | Manifest served (PR #245); canonical venture list undecided; Q-046 open | Dec 10 |
| Voxel world / NO_MANS_SKY | `frontend/src/parked/` | Parked by founder label 2026-07-29 (D2); return condition = measured income, no income ledger exists | 2026-07-29 |
| Constitution chain | soul.md → GOVERNANCE → founder dir | Ordered 2026-12-06, never wired; GOVERNANCE presents non-canonical F-001–F-013; trap armed (issue #302) — **halted, record only** | Dec 10 |

## 4. Founder-vision elements with no home in repo structure [CW][LD]
1. **Founder's directory itself** — the entry point personas/Queen/Kai El connect through does not exist as one home (5 candidates).
2. **Akosha/Elders/Archon** — named, roled (veto, record, Arena, watchtower), homeless.
3. **Kai El as signable identity** — backbone/placeholder with no registry entry.
4. **Intake/absorption workflow** — his core "everything I provide" rule has no raw archive, disposition record, or live sync.
5. **Brand factory** — scoped Dec 12, not built; persona public cards are brand assets with no kit/index.
6. **Jobs/opportunity stage system** — Tier 1/lots/ventures have posture rules, no job records with next gates in repo.
7. **Capability examinations / receipts** — registry design merged (PR #303), entries draft, **0 exams run**; identity without proof.
8. **Queen campaign stages 4–6** (observe/advise/delegate-Akosha) — switches named, capabilities not built.
9. **VISION / JARVIS / Alfred definitions** — shell + question-only; Charter §§45–88 missing is where they'd live.
10. **Universal-AI provider parity** — `.claude/` deep, `.grok/`/`.mistral/` stubs, no per-provider check; map is universal, homes are not.

## 5. Parked vs orphaned — the split
**Deliberately parked (halt / founder gate / his decision) — do not "fix" without his go:**
- Constitution chain + trap disarm (halt Nov 13; B1 decided Nov 21, own PR, explicit go) · Queen Q-A/Q-B/Q-C + QB-8 flip + switch 9 (founder dashboard/directive) · Phase 6a-1/2/3 filings + 6b (awaiting go, each own PR) · Senior Programmer/Sherlock filing (paused, his ruling) · automaton replication (Q-005 keep off) · gateway build behind Queen 100% (Q-025) · Jasper archive (Q-028) · voxel/NO_MANS_SKY (D2 label) · Kai El autonomy stages OFF (Q-007) · legal v0.4 + Mogul (Phase 6 gates) · W5 hosting / W6 QB-8 proof / W7 D-H1 · D1 token renewal + provider keys (his dashboard) · federation token (switch 8 unflipped).

**Accidentally orphaned (no gate protects them; they just never got wired):**
- PERSONAS reachability (filed, zero pointers — the wiring direction was given Dec 10, connection never built) · skills-library + .claude corpus (2,594 + 405 files, no invocation path) · backend/genesis surface vs frontend api.ts dead routes (supersession left callers pointing at nothing) · `ui/hive-status.html` unserved · `memory-base/` + `server.js` · docker/Render/nginx definitions · monitoring/sandbox/sandbox-ops/colony_sdk (listed, never read) · root loose reports + `ErrorBoundary.tsx.` + `.gitignoreb` + `download` + `soul_token.sol` · `colony.json` false endpoint claims · Makefile→Jasper pointer · docs/campaign.html + full-plan.html duplicates · gateway-console.html second Command Center · patch files in docs/ (spent, unretired) · D1 founder_decisions unread + brain recall zero callers (write-only memory) · extensionless/.md twin drift (live Queen reads the stale-in-one-direction copy).

**Middle (decided, never landed — approved but card never met):** Dec 10 count 51 record rows (32 open); sharpest: Q-048 clone supersession, Vitest (Q-020), FE-012/13 re-filing after #286 erasure, F0-PROBE run. These are not parked by choice and not unknown — they are approved work with no landing.

## 6. Judgment (absorption lens, part by part)
- **[DA] Advocate:** The root map routes to darkness honestly, but routing ≠ reaching. A map that says "PERSONAS filed, not wired" still leaves the Queen blind. Falsifier: one live grep showing a PERSONAS reference in the Worker would break the headline — owed when 429 clears.
- **[SH] Holmes:** Observed: 10/41 routes clean, 13/26 dirs dark, 0 persona references (Dec 10). Assumed: Dec 25 state = Dec 12 state. That assumption is named, not believed — main moved (`0700ee8e`→`1699e765`) and only PR #335's merge is accounted for.
- **[IS] Scientist:** Counts are per-scope and dated; Nov 9 file counts will have drifted (skills/ already 1→15 dirs by Dec 10). Do not sum scopes.
- **[LD] Da Vinci:** The overlooked detail: the *pointers* are what's broken, not the piles — Makefile→dead Jasper, api.ts→dead genesis, colony.json→unserved endpoints, queue→decided questions. Each pile may be fine; the arrows lie.
- **[NT] Tesla:** Whole-system shape: one lit core (Worker + frontend + docs assets), a large filed-but-unpowered ring (personas/skills/backend), and a write-only memory. Power flows in, rarely back out.
- **Senior programmer:** Fail-open risk is the twin-file drift: live code reads extensionless, humans edit `.md`. Single-source reconciliation touches the live decision path — founder go, own PR.
- **[LF] Fence:** GREEN: this read-only audit. YELLOW: none taken. RED avoided: no trap files, no workflows, no pushes. Parked items stay parked until Lord Ra L rules.

**Classification:** findings are **approval/gated absorption** — nothing here changes posture on its own; wiring, filing, retiring, or reconciling each needs his explicit go (Phase 6 shape: one item, one PR, one go). Read-back owed to Lord Ra L via parent.

## Sources
MEMORY.md THEHIVE section (Dec 25) · absorption SKILL.md v2 · root-map scoping/build/wiring ledgers + `root-map.json`/`ROOT_MAP.md` staging (Dec 12, pinned `0700ee8e`) · expansive audit INVENTORY + repo-inventory partial (Dec 10, main `04a6ef1f`) · Nov 9 mirror file counts (STALE, labeled) · memory topic thehive-personas-harness (Phase 6, legal v0.4). GitHub live read **blocked HTTP 429** Dec 25 — re-verify list in header.
