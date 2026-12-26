<!-- STATUS: EVIDENCE SNAPSHOT — immutable, non-governing · SNAPSHOT DATE: 2026-12-25 (PST) · SOURCE PIN: main 1699e765
MERGE EFFECT: filing only; merge does not ratify proposals/local-record claims herein (see PR description).
SOURCE GOVERNS: where this file and a cited source disagree, the cited source governs. SUMMARIZED IN: docs/founder/README.md -->

# THEHIVE Navigation Map Audit — Workstream 1 (2026-12-25)

Repo: `TehutiRaEl/THEHIVE`. Read-only. No pushes/PRs/merges/edits; `.queen/soul.md` and workflows untouched.

## Method and hard limit (read first)

- Absorption skill v2 and the THEHIVE section of `~/MEMORY.md` read first; GitHub connector doc read before GitHub use.
- **GitHub MCP returned HTTP 429 (too many requests) on the first call (`status`).** Per standing rate-limit rule that is a hard stop for that provider in this task: no retry, no routing around it via another GitHub endpoint. **Therefore no live tree listing, no live blob read-back, and no total file/dir count could be obtained in this run.** Those numbers are owed on a fresh run after the limit clears — they are NOT estimated below as if verified.
- Evidence used instead, all local and dated: the exact staging copies that became PR #335 (`[local workspace path]`, 14 files, commit `8550a88b`, base main `0700ee8e` = PR #334 merge; ledger records PR files read-back verified, tests 45 OK), the PR #334 root-map build ledger/coverage (`[local workspace path]`), and the Dec 10 expansive inventory (`[local workspace path]` + `partials/repo-inventory.md`, main tip `04a6ef1f` at that time). Known state supplied for this audit: main tip `1699e765` (PR #335, Dec 12), unchanged since — so the #335 staging entry files are the current entry files, subject to live re-verification.
- A local clone at `[local workspace path]` exists but is the 2026-11-09 mirror (tip `7af242d` per Dec 10 inventory) and was **not** used for current-state claims; it also failed an execution-risk check in this session, so nothing in it was run, only its existence noted.

## 1. Entry-point inventory

| Entry file | Lines | First routing instruction | Where the map pointer sits |
|---|---:|---|---|
| `README.md` | 196 | None until the end; body is a product/architecture description | Lines 194–196 (appended 2026-12-12): "Start here, any AI provider: `ROOT_MAP.md` (human) + `root-map.json` (machine)…" |
| `AGENTS.md` | 52 | Line 3: "Read `CLAUDE.md` first. It is written for Claude Code, but it is the accurate, current map of this repo" | Lines 40–44 (pin `7b4af475…`) and lines 48–52 (pin `0700ee8e…`, "This pointer supersedes the pinned SHA in the earlier root-map pointer above") |
| `CLAUDE.md` | 210 | Body is the System A / System B map itself | Lines 198–202 (pin `7b4af475…`) and 206–210 (pin `0700ee8e…`, supersedes note) |
| `ROOT_MAP.md` | 50 | Line 3: "route by it, read this for judgment" (machine twin `root-map.json` v0.1.0, 41 routes, 21 gaps) | It is the map; 25-row routing table |
| `root-map.json` | 379 | `version 0.1.0`, `pinned_sha 0700ee8ed896421fe8743db83e91097d931ff246`, 41 routes, 21 gaps | Machine twin |
| `docs/ENTRY_PROTOCOL.md` | 62 | 9-step entry; "the operator starts every session at the README" | Never mentions `ROOT_MAP.md` by name (0 mentions) |
| `docs/WORKING_STATE.md` | 75 | "Entry sequence: `docs/ENTRY_PROTOCOL.md` step 5" | Recovery record, not a router |
| `docs/PLATFORM_REGISTRY.md`, `docs/CAPABILITY_ASSESSMENT.md`, `docs/HIVE_WIRING_W1_W7.md`, `docs/capability-ledger.json`, `harness/` | 61/70/44/39/— | Destinations of map routes, not entries | — |
| `PERSONAS/README.md` | (filed Dec 10) | Destination of `persona-dispatch` route | Sub-entry for personas only |
| Provider dirs `.claude/`, `.grok/`, `.mistral/`, `.archive/` | — | `provider-dirs` route → `.claude/`; others named only in context | Contents unverified per map gap `provider-dirs-universal` |

Files inventoried in full text this run: 9 (README, AGENTS, CLAUDE, ROOT_MAP, root-map.json parsed programmatically, ENTRY_PROTOCOL, WORKING_STATE, plus both Dec 12 ledgers and coverage). Routes parsed: 41. Gaps parsed: 21.

## 2. Routing chains (where an entering AI is sent, in order)

**Chain A — GitHub landing / README-first (the ENTRY_PROTOCOL assumption):**
`README.md` (193 lines of product description, no navigation) → appended pointer at line 194 → `ROOT_MAP.md`/`root-map.json` → "route by question type there first, then check `PERMISSIONS.md` stops before acting" → destination.
Failure shape: an AI that reads only the top of the README — the normal behavior — never reaches the pointer. The front door is at the back of the house.

**Chain B — AGENTS-first (most agent harnesses):**
`AGENTS.md` line 3 → `CLAUDE.md` (210 lines, System A/B) → appended pointer at line 206 → `ROOT_MAP.md` → destination. AGENTS' own map pointer (line 40/48) is only reached if the reader finishes AGENTS *and* CLAUDE, or disobeys line 3's "first."

**Chain C — CLAUDE-first:**
`CLAUDE.md` body (its own competing map: System A FastAPI vs System B Worker) → line 206 pointer → `ROOT_MAP.md`. The body never routes to PERMISSIONS, founder queue, personas, or gateway; those exist only via the appended pointer.

**Chain D — ENTRY_PROTOCOL (the designed front door):**
README/operator charter → Hive audit record → founder queue/open questions → `PERMISSIONS.md` → ENTRY_PROTOCOL itself → `docs/PLATFORM_REGISTRY.md` → `docs/CAPABILITY_ASSESSMENT.md` (step 1), then identify/inventory/capability/recover (`docs/WORKING_STATE.md`)/select/execute/capture/close.
This order **contradicts Chains A–C**: protocol says queue-before-permissions and never names ROOT_MAP; README/AGENTS/CLAUDE pointers say ROOT_MAP first, then PERMISSIONS, and never name the queue. Two different "first" instructions, both current, neither acknowledging the other. ENTRY_PROTOCOL also still says (line 4) "Status: staged, not merged. Link from README/agent instructions is a separate, founder-approved edit (not in this staging)" — false since PR #335 merged; the link exists but points to the map, not to the protocol by name.

**Chain E — ROOT_MAP internal:**
25 table rows compress 41 JSON routes. Charter row routes back to "`FABLE_DNA.md`, `THE_CODEX.md`, `AGENTS.md`, `CLAUDE.md`, `README.md` — provider files are pointers." Missing-information route destination is `ROOT_MAP.md` itself.

## 3. Hop counts from the main entry (README)

Hop = one file-to-file transition following an explicit pointer/route. "Via map" = README → ROOT_MAP → destination.

| Target | Shortest explicit path | Hops | Verdict |
|---|---|---:|---|
| Laws (`soul.md`, F-001–F-006) | README line 6 names `soul.md`; also via map | 1 (mention) / 2 (route) | Reachable; but README frames it inside the FastAPI/ConstitutionMiddleware story (see contradictions) |
| Permissions (`PERMISSIONS.md`) | README line 194 pointer; via map `permissions-tiers` | 1 (bottom line only) / 2 | Reachable only at line 194 of 196 |
| Founder vision | README → ROOT_MAP → `Project_file/Founders Visonary Folder/Visionary-Conversation-logs/`; canonical vision doc is a named gap (`founder-directory-canonical-home`; candidates `docs/FOUNDERS_VISION.md`, `docs/founder/`, `Project_file/FOUNDERS_VENTURES/`, `FOUNDERS_VISONARY_PLAN/`) | 2 to a logs folder; **∞ to a canonical vision document** | Dead end by design — gap, founder pick owed |
| Founder queue | README → ROOT_MAP → `docs/FOUNDER_QUEUE.md` | 2 | Reachable but stale + twin variant (`docs/FOUNDER_QUEUE` extensionless); map itself warns decided Q-022/Q-026 listed open |
| Founder answered | README → ROOT_MAP → `docs/FOUNDER_ANSWERED` (extensionless) | 2 | Reachable but diverged twin: Dec 10 inventory — Worker reads extensionless, `.md` differs both directions, neither is a superset |
| Personas | README → ROOT_MAP → `PERSONAS/README.md` → persona file | 2 / 3 | Reachable on paper; filed-not-wired (L6 0/17), zero references in `worker/src/index.js` (Dec 10, live-verified then) |
| Gateway docs | README → ROOT_MAP → `worker/` (route `worker-gateway-health`); `docs/gateway-console.html` named only in map context | 2 to a directory; no gateway doc destination exists in the map | Partial dead end: health state (HTTP 500) is in the map, the gateway's own docs have no route |
| Queen / Nanuet | README → ROOT_MAP → `.queen/` ("Contents unverified; NOT 100% by proof rule") | 2 to a directory; **∞ to a Nanuet document** | Dead end: no Nanuet/Queen file is named anywhere in the entry chain |
| Kai El | README → ROOT_MAP → `docs/AGENT_REGISTRY.md` (lifecycle `orphaned`) | 2 | Route exists, destination does not contain him (no registry entry, cannot sign Hive-side) |
| Akosha / Elders | README → ROOT_MAP → `docs/AGENT_REGISTRY.md` (lifecycle `gap`) | 2 | Dead end, honestly labeled: zero registry mentions, no verified homes |

From AGENTS as entry, add +1 hop to everything (AGENTS → CLAUDE → ROOT_MAP → …) unless the reader uses AGENTS' own bottom pointer.

## 4. Reachable vs unreachable (bounded counts — live tree owed)

- Root entries: 74 at pinned SHA `7b4af475` (Dec 12 live root listing, coverage file). PR #334 added `ROOT_MAP.md`, `root-map.json` (+2 → 76); PR #335 added `harness/` at root (+1 → **77 derived, not live-verified**; docs/ additions don't change root count). Main unchanged since #335 per supplied known state.
- Map destinations: 41 routes → **32 distinct destinations** → **19 distinct root-level destinations** (`.archive`, `.claude`, `.queen`, `AGENTS.md`, `PERMISSIONS.md`, `PERSONAS`, `Project_file`, `ROOT_MAP.md`, `SWITCHBOARD.md`, `backend`, `canvases`, `docs`, `frontend`, `harness`, `memory`, `scripts`, `skills`, `soul.md`, `worker`).
- Plus 3 entry files that are not destinations (`README.md`, `CLAUDE.md`, `root-map.json`) = **22 of ~77 root entries (≈29%) are directly routed or are entries.**
- A second tier is named only inside route context/gap notes (reachable by reading prose, not by routing): `FABLE_DNA.md`, `THE_CODEX.md`, `SPORE_ROSTER.md`, `skills-library/`, `memory-base/`, `ui/`, `.grok/`, `.mistral/`, `.github/`, `monitoring/`, `sandbox/`, `sandbox-ops/`, `tests/`, `colony_sdk/`, `docker/`, `automaton/` (via backend row), `docs/app/`, `docs/founder/`, `docs/FOUNDERS_VISION.md`, `docs/DESIGN_TOKENS.md`, `docs/gateway-console.html`.
- The rest is the map's own named gap `root-clutter`: "74 root entries at prior pinned SHA … incl. loose reports (BRANCH_AUDIT, HIVE_AUDIT, REPO_SURVEY, SKILL_CENSUS x2, download, ErrorBoundary.tsx.) — each needs map/gap line on refresh." That refresh has not happened; the map still carries the pre-#334 count.
- Lifecycle of the 41 routes: stale 16, merged 10, draft 8, gap 3, filed 2, orphaned 1, legacy 1. Stops: founder-only 5, none 36. **Only 10 of 41 routes claim `merged`, and 0 claim deployed/verified-live** — navigation mostly routes to stale/draft/gap destinations, honestly labeled.
- Total files/dirs in repo and file-level reachable %: **NOT OBTAINED** (429 hard stop). Dec 10 partials give scale only (e.g. `.claude/skills/` ~100 dirs, `skills-library/` ~25 category dirs, `docs/` ~70 files, PERSONAS 32 files, 28 workflow files) — quoting a total from those would be invention. Owed: one tree listing on a fresh run.

## 5. Dead ends

1. **Founder vision** — no canonical home; route lands on conversation logs, gap names four candidates. (Map gap, honest.)
2. **Queen/Nanuet** — route lands on `.queen/` with "contents unverified"; no Nanuet document named in any entry file.
3. **Akosha/Elders** — route destination `docs/AGENT_REGISTRY.md` contains none of them; lifecycle `gap`.
4. **Kai El** — same destination, lifecycle `orphaned`; he has no entry in the file the map sends you to.
5. **Intake / founder-material** — both route to `Project_file/` with lifecycle `gap`; "no verified intake path."
6. **Gateway docs** — route to `worker/` directory; no document destination; console HTML only in prose.
7. **Missing information** — routes to `ROOT_MAP.md` gaps, i.e. back to the map you are reading. Correct as a refusal, a dead end as navigation.
8. **Charter §§45–88** — `docs/OPERATOR_CHARTER.md` v0.5 missing those sections (gap `charter-sections-45-88`).
9. **ENTRY_PROTOCOL step 5 recovery** — "the current ledger, and the latest checkpoint": neither file is named by path in the protocol; checkpoint machinery is `harness/hive_wiring.py` per map, ledger home unnamed. A new session cannot complete step 5 from the protocol alone.
10. **Skills** — `skills/` destination vs competing `skills-library/` vs workspace custom skills; canonical home undecided (gap), Dec 10 verdict 0/83 connected.

## 6. Loops

1. **AGENTS → CLAUDE → ROOT_MAP → AGENTS/CLAUDE/README**: AGENTS line 3 sends to CLAUDE; CLAUDE line 206 sends to ROOT_MAP; ROOT_MAP charter row sends back to AGENTS/CLAUDE/README as "pointers." A literal follower cycles. No file says "you have arrived, stop."
2. **Missing-information self-loop**: unknown question → `ROOT_MAP.md` → gaps → (refresh rule) re-run root listing → map. Terminates only by reporting the gap, which is intended but indistinguishable from a loop to a naive agent.
3. **Merge-deploy loop**: route `merge-deploy` → `AGENTS.md`, whose content sends the reader to CLAUDE first — the founder-only stop is correct, the path to read it loops through Chain B.
4. **Constitution twin loop (named, not entered)**: root `soul.md` canonical vs `.queen/soul.md` vs `docs/GOVERNANCE.md` F-001–F-013 (NOT canonical, F-012 collision) vs `docs/CONSTITUTION.md` generated view. Map warns; CLAUDE.md additionally calls `.queen/` the home of "constitution (`soul.md`)" while calling root `soul.md` canonical two bullets later — both in System A list. Trap armed/doubled; untouched by this audit.

## 7. Contradictions between maps

1. **What is live.** README (lines 3, 27–29): "Active — 10+ colonies online," Queen runs Python/FastAPI, docker-compose production, 8-provider waterfall. ROOT_MAP: Worker is "live system of record," backend `stale`, gateway health HTTP 500 merged-not-live, only Workers AI answering. CLAUDE.md agrees with ROOT_MAP (backend NOT live anywhere, probe run `31216723801`, Render 404). README is the landing page and the wrong one. README also badges `pages.yml` (line 8) which ROOT_MAP says was removed in PR #306, and claims constitution-sync propagation to "all 6 active colonies" (line 175) with no live evidence in the map.
2. **First-read order.** AGENTS: CLAUDE first. README/AGENTS/CLAUDE pointers: ROOT_MAP first, then PERMISSIONS. ENTRY_PROTOCOL: README/charter → audit → founder queue → PERMISSIONS → protocol → registries; ROOT_MAP unnamed. Three orders, no reconciliation line anywhere.
3. **Pinned SHA.** AGENTS and CLAUDE each carry two pointers: `7b4af475…` then `0700ee8e…` with a supersedes note. ROOT_MAP/root-map.json pin `0700ee8e…`. Actual main is `1699e765` (#335) — **every pin in the repo is one merge stale**, and by the map's own refresh rule ("when main moves materially, treat lifecycle claims as stale") the map indicts itself: the #335 merge is exactly the material move, and the 8 `draft` routes it added still say "proposed in wiring PR, not merged" in README/AGENTS/CLAUDE pointers, ROOT_MAP rows, root-map.json context, and every `docs/*` staging header ("Status: staged, not merged"). The navigation layer's single biggest stale pin is its description of itself.
4. **Caveman vs plain.** CLAUDE.md: "Always-on caveman… default communication style from the start of every session." AGENTS.md preamble gate: tell the founder "in plain language." ENTRY_PROTOCOL: silent on style. An entering non-Claude AI following AGENTS → CLAUDE inherits a Claude-session style rule the founder's later plain-ELI5 direction supersedes in the workspace record; repo files do not record that supersession.
5. **Founder queue/answered canonical.** Map routes queue → `.md`, answered → extensionless, and flags both twins; Dec 10 inventory: Worker reads extensionless for both, twins diverged both directions. Navigation sends a human to one copy and the Queen reads the other.
6. **Registry.** Three competing: `docs/AGENT_REGISTRY.md` (Kai/Akosha destination, contains neither), `docs/REGISTRY-UNIVERSAL-EXTENSION-2026-12-10.md` (design, `draft`), `harness/agent_registry.json` (20 entries, 5 CURRENT/15 STALE) + `SPORE_ROSTER.md` named in context. Map labels the split; no entry file resolves it.
7. **Frontend.** README landing → workers.dev/app + GitHub Pages redirect; map: `frontend/` vs `ui/` vs `canvases/` vs `docs/app/` canonical unverified, docs/app stale-bundle risk.
8. **Done-ladder wording.** AGENTS: "compiles, tested, merged, deployed, or verified-live" (no `wired`). ROOT_MAP legend inserts `draft→filed→tested→wired→merged→deployed→verified-live` and parenthetically gives the AGENTS ladder. Minor, but the two ladders differ in the two files an agent reads first.

## 8. Stale pins and dangling references (evidence list)

- All map pins `0700ee8e…` vs main `1699e765`; superseded `7b4af475…` pointers still present above the superseding ones in AGENTS (line 40) and CLAUDE (line 198).
- "wiring build is proposed in a wiring PR — not merged, deployed, or verified-live" — README line 195, AGENTS line 49, CLAUDE line 207, ROOT_MAP lines 19/28/46, root-map.json routes harness-wiring/registry-identity/entry-protocol/platform-registry/capability-assessment/working-state/checkpoint/workforce-ops + gaps registry-hive-entries/harness-repo-vs-workspace. All false-as-to-merged since #335; still true as to deployed/verified-live.
- Staging headers "1.0-staging / staged, not merged / Main tip at staging 0700ee8e" in `docs/ENTRY_PROTOCOL.md`, `docs/WORKING_STATE.md`, `docs/PLATFORM_REGISTRY.md`, `docs/CAPABILITY_ASSESSMENT.md`, `docs/HIVE_WIRING_W1_W7.md`. WORKING_STATE "Immediate next actions" #1 is "Founder review/merge decision on the wiring PR" — already done.
- ENTRY_PROTOCOL line 4: README link "not in this staging" — the link landed in the same PR, pointing at the map.
- ROOT_MAP gap note "74 root entries at prior pinned SHA (root-map files since merged #334)" — count not refreshed for #334/#335 (derived 77).
- README `pages.yml` badge vs removal PR #306 (per ROOT_MAP jobs row).
- README architecture tree (lines 84–105) shows only backend/soul.md/server.js/docker-compose — no `worker/`, `PERSONAS/`, `harness/`, `ROOT_MAP.md`; a reader navigating by the tree cannot find the live system.
- CLAUDE.md `.queen/` bullet ("constitution (`soul.md`) and colony manifest (`hive.yml`)") vs root-canonical ruling; also `automaton/FLIP_THE_SWITCHES.md` path cited in CLAUDE vs root `FLIP_THE_SWITCHES.md` in Dec 10 root listing — one of these paths is wrong; unverifiable this run (429), flagged not asserted.
- Queue stale entries Q-022/Q-026 listed open (map's own warning); D1 token expired 2026-12-06 still the standing note (19 days past expiry at Dec 25 per known state).

## 9. Judgment (absorption lens, part by part)

- **Already governing / keep:** ROOT_MAP + root-map.json as the single routing layer (41 routes, honest lifecycle, gaps refuse invention); founder-only stops (5 routes); the refresh/stale rule. This is the strongest navigation artifact in the repo.
- **Genuinely broken, fixable without founder-gated content:** pointer placement (bottom of 196/210-line files), triple first-read order, self-stale "not merged" claims, dual SHA pointers, README describing the dead system as live. All are pointer/header edits — but merges remain founder-only, and any edit waits for his go under the preamble gate.
- **Conflict / founder decision, not agent-fixable:** canonical founder directory/vision doc, queue/answered twin, skills canonical home, frontend canonical surface, registry single home, Queen/Nanuet document home. Six of the ten dead ends are parked founder picks, correctly labeled as gaps rather than papered over.
- **Dilution risk:** CLAUDE.md body as a second map. AGENTS line 3 ("the accurate, current map") contradicts the appended pointer doctrine ("provider files are pointers, not competing maps"). One of those two sentences must yield; today both govern.

## 10. Owed on a fresh run (429-blocked this run)

1. Live tree listing: total files/dirs, root count confirmation (derived 77), file-level reachable vs unreachable %.
2. Blob read-back that #335 staging entry files match main `1699e765` byte-for-byte.
3. Existence check for every route destination + context-named path (dangling-reference sweep), incl. `automaton/FLIP_THE_SWITCHES.md` vs root, `docs/gateway-console.html`, `docs/FOUNDERS_VISION.md`, `PERSONAS/README.md`.
4. Index-file sweep below root (`*/README.md`, `*/INDEX*`) — only PERSONAS/README confirmed from record.
