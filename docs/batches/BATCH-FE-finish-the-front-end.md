# BATCH-FE — Finish the front end (everything left, everything attempted, everything left out)

Written 2026-12-09 at the founder's request: "batch all that has yet to be done and all that was attempted and or
left out into a new batch file, including the original batch." This file is the **one place to work from** for the
rest of the Command Center UX/UI. It does not replace `docs/FRONTEND_MASTER_PLAN_2026-11-14.md` (the F0 to F9 spine,
Muse's plan, ratified by the founder as FE-001); it says where each F-batch really stands, adds what the work since
2026-11-14 found, and puts the order of work in front.

Writing rule: this file is public (`docs/` is served). It names front-end work and decisions only. Open
back-end weaknesses from the audit are NOT listed here; they are in the private consolidated audit report.

## 1. Header

- **Batch ID:** BATCH-FE
- **Objective (one sentence):** Take the Command Center from "mostly honest, partly stranded, partly unbuilt" to a
  finished, honest, light-and-dark, phone-ready front end where every control works and every number is real.
- **Source plans:** `docs/FRONTEND_MASTER_PLAN_2026-11-14.md` §6 (F0 to F9) and Addenda A1 to A10b;
  `docs/audit/F0_FRONTEND_AUDIT_MAP_2026-11-14.md`; `docs/FOUNDER_ANSWERED` FE-001 to FE-013 (FE-014 is stranded, see
  §2); the founder's sketch and mockup (`Project_file/Founders Visonary Folder/SOURCES/design/`); the front-end audit
  (62 findings, private); the handoffs.
- **Batch Index rows advanced:** the F0 to F9 rows of the master plan; SR-001 (No Plan Left Behind) rows AB-8.01 to 8.07.
- **Dependencies:** WP-0 (land the stranded work) first. After it, WP-1 to WP-5 and WP-7 need no founder answer.
  WP-8 to WP-12 are blocked on named founder decisions (§5).
- **Tier gate:** Tier 1 for front-end code, tests and docs (the halt is lifted for scoped command-center work,
  FE-009 and FE-012). Back-end work the screen needs is in scope (FE-012) but each Worker change gets its own
  preamble and go-ahead. Never self-merge. `soul.md`, `.queen/soul.md` and the constitution workflows are untouched.
- **Duplicate check (searched `docs/batches/` 2026-12-09):** no front-end finishing batch exists. BATCH-Q* are the
  Queen's batches; the Queen's screen is F6 here and stays in step with them.

## 2. Where things really stand (refreshed 2026-12-10; the 2026-12-09 text of this section described the stranded state, now resolved)

### 2.1 What is on main
Earlier merges #261 to #266, #269, #270, then #272, #275, #276, #277, #278 (Ventures, Queen and Treasury circles,
dead-control sweep, chat controls, Workflows panel, the working Light / Dark / System switch).

The stranded work (§2.2 of the 2026-12-09 version: #279, #280, #282, #283, #285, #287 and the open #288/#289 key-box work)
was rebuilt as **one integration branch and merged as #292** (WP-0). #288 and #289 were closed as replaced. Since then,
each pull request targeted `main` directly (no stacking): **#293** WP-1, **#294** WP-2, **#295** WP-4, **#296** WP-7,
**#297** WP-5, **#298** WP-13.

**Lesson kept (it cost a day):** a stacked pull request merges into the branch beneath it, not into `main`. Only a pull
request whose base is `main` reaches `main`. Verify by reading the file on `origin/main`, not the "merged" badge.

### 2.2 Verified-live record (truth level `verified-live` needs a run ID)
| What | Run | Result |
|---|---|---|
| WP-0 back end (`edge-health-probe`) | 594 | green: founder routes refuse without a key |
| WP-0 front end (`ui-live-probe`) | 485 | green |
| WP-1 and WP-2 (#293, #294), bundle `index-0nVo-I0X.js` | `ui-live-probe` 48377312123, 2026-12-09 | green: LIVE, 10 agents, 0 console errors, desktop and phone |
| WP-4, WP-5, WP-7, WP-13 (#295 to #298), bundle `index-W6vUtMUm.js` at `0124251` | `ui-live-probe` 48492199605, 2026-12-10 | green: served bundle equals committed bundle, LIVE, 10 agents, 0 console errors, desktop and phone. The probe proves the bundle is live and the app runs; the screen-level behaviour of WP-4/5/7 is proven by the browser checks (16/16 on merged main, local) |

### 2.3 Facts
- Cloudflare Workers Builds deploys **any pushed branch** to production (`docs/BRANCH_PROTECTION.md` §3) until Branch
  control is restricted to `main` (W0.1, a founder dashboard click, **still unverified**). Latest build wins.
- `pages.yml` rebuilds `docs/app` as a bot commit after each merge that touches `frontend/`; the live site changes
  about 10 to 15 minutes after that commit.
- The Claude key on the Worker is refused by the provider; the UI says "key refused" (A-2, a founder action).
- Front-end CI now exists (`.github/workflows/frontend-ci.yml`, WP-13): typecheck, strict lint, build, and 16 real-browser
  checks. Run locally with `cd frontend && npm ci && npx playwright install chromium && npm run e2e`.

## 3. Task DAG: the work packages, in order

### Status ledger (2026-12-10)
| WP | Status | Reference |
|---|---|---|
| WP-0 land stranded work | LANDED, verified-live | #292; edge-health-probe 594, ui-live-probe 485. W0.1 (Cloudflare branch control) still a founder click |
| WP-1 screen honesty | LANDED, verified-live | #293; ui-live-probe 48377312123 |
| WP-2 navigation | LANDED, verified-live | #294; same run |
| WP-3 empty circles | TO DO / NEEDS-FOUNDER | Projects, Swarms, Skills, Tasks need founder definitions; APIs is small and independent |
| WP-4 legacy honesty | LANDED, verified-live (bundle) | #295; ui-live-probe 48492199605 |
| WP-5 light/dark + phone | LANDED, verified-live (bundle) | #297; ui-live-probe 48492199605: 0 low-contrast measurements over 25 screens x 5 widths x 2 themes; focus ring, motion switch, phone overlaps fixed. Real-phone check still owed |
| WP-6 orphan wiring | TO DO | MissionTimeline, MemoryGraphEnhanced, ConstitutionVisualizer; remove their lint exemption in `.eslintrc.cjs` when mounted (a guard test pins that list) |
| WP-7 last known, not live | LANDED, verified-live (bundle) | #296; ui-live-probe 48492199605 |
| WP-8 F4 auto-update | NEEDS-FOUNDER (Q-040) | |
| WP-9 F5 biosystem and gateway | NEEDS-FOUNDER (Q-022, Q-025) | |
| WP-10 F6 Queen front end | TO DO | |
| WP-11 F7 spore.html | NEEDS-FOUNDER (Q-030) | |
| WP-12 F8 Mogul | GATED (Q-041) | |
| WP-13 CI and tests | LANDED except two named items | #298 (its first GitHub run is the PR's own; on merged main the suite is 16/16 locally). **Not done, on purpose:** (1) Vitest + React Testing Library, founder decision 2026-12-10: add later, when there is hook or utility logic worth unit testing (QUEUED); (2) a PR check that committed `docs/app` equals a fresh build, because `pages.yml` rebuilds it after merge so it would fail every PR (stale-bundle detection on main is `ui-live-probe`) |
| WP-14 parked and removed | kept | table below |
| WP-15 honest ledger | ongoing | this ledger |

The package descriptions below are the original 2026-12-09 text, kept for their acceptance criteria.

Status words: **LANDED** (on main) · **STRANDED** (§2.2) · **OPEN-PR** · **TO DO** · **NEEDS-FOUNDER** (a named
decision) · **PARKED** or **REMOVED-QUEUED** (kept on the plan with a return condition).
Size: S under an hour, M a few hours, L a day or more.

### WP-0 — Land the stranded work (first; everything else sits on it) — Size M
- **W0.1 (founder, one click):** confirm in the Cloudflare dashboard (Workers, thehive, Settings, Builds, Branch
  control) that production deploys only from `main`. Until confirmed, pushing any branch may deploy it.
- **W0.2:** build ONE integration branch from main, merge the two branch tips of §2.3, resolve the known shared-file
  conflicts (`docs/FOUNDER_ANSWERED`, the master plan, `KaiCommune.tsx`, `FilesPanel.tsx`, test files), run the Worker,
  automaton and repo suites, type-check and build, and open one pull request to main. #288 and #289 are closed as
  superseded by it, with a pointer. #290 is merged on its own.
- **W0.3:** after the founder merges, the bundle rebuilds. Then run `ui-live-probe` and `edge-health-probe` (its new
  step expects 401 without a key) and record the run IDs.
- **Acceptance:** main contains `KaiBrainPanel.tsx`, `TownHallPanel.tsx`, `FounderKeyBox.tsx`, `src/parked/`, and the
  guard tests; the Kai El chat works on the live site with the founder key pasted once and refuses without it.
- **Done ladder target:** merged, then verified-live with run IDs.
- **Risk to say out loud:** after this lands, visitors cannot chat with Kai El (FQ-Q-011 executed); only the founder can.

### WP-1 — Screen honesty: header, bottom bar, terminal, model list (F2 remainder; FE-003, FE-004, FE-005, FE-007) — Size M
All TO DO on main (confirmed by reading it today):
1. Header "Soul" figure (`TopStatusBar.tsx:35,65`): SOUL numbers are mock until the DAO phase (FE-003). Drop it, or
   label it "mock". Header 432 Hz must read "432 Hz · Kai's tone (not measured)" (FE-004; today it prints bare "432Hz").
2. "Models simulation" (`TopStatusBar.tsx:77`, `KaiElOS.tsx:167`): the Worker has no simulation provider; print
   "unavailable" when the status route fails.
3. Header "Queen N%" cannot exceed about 64% (it tests for a secret name that never exists): fix the inputs or label it
   "switch readiness (measured)".
4. Bottom bar (`BottomActivityFeed.tsx:17-19`): keep only honest tiles (latency, agent count; FE-005). "Goals N
   active" is the count of pending arena challenges and "Plans N logged" is a governance-log page size; remove or
   relabel to exactly what they count ("latest N", never a total).
5. Hive Terminal (`HiveTerminal.tsx:15`): the typed-in `branch main` line. Remove, or read a real build id.
   The terminal stays display-only (FE-007); execution is the Queen's Q-C stage.
6. Connected-models list (`ConnectedModels.tsx`): when `/v11/llm/status` fails it shows four hardcoded "key needed"
   badges, a claim about every provider. Show "unavailable" instead.
- **Acceptance:** a guard test per item (extend `tests/unit/test_frontend_live_data.py`); a browser check in both
  themes. **Done ladder target:** tested, then merged, then verified-live.

### WP-2 — The sketch's navigation and tools row (F2 remainder) — Size M
- Left menu in the sketch's order: Settings, Govern, Hive, Commune, Swarms, Arena, Tasks, Cloudflare Workers AI,
  Upload Files, Active Skills, Projects, Dream Logs (Connectors and Training were removed, FE-013). Everything else
  (Constitution, Proposals, Roadmap, Updates, Grok Bridge, Legal Learning, Venture Planner, Body & Lineage, Colonies,
  4D, Arcane Wiring, The Hive Dreaming) goes under a **More** group. Nothing is deleted. Today the menu is one long
  list in a different order.
- Tools row from the sketch (Debugger, Tools, Memory Mode, LLM): check what `BottomActivityFeed.tsx` already carries;
  add only tools that open something real.
- **Acceptance:** a test that the order matches; a click-through of every entry.

### WP-3 — The circles that still say "no data" (F2, A10b) — Size S to L, each independent
Wired so far: Tasks, Agents, Ventures (LANDED); Memories, Training, Core · Town Hall, Files, Dream Logs (STRANDED).
| Circle | Why it is empty | What makes it real | Gate |
|---|---|---|---|
| Projects | opens the World overview, not a project list | decide: roadmap projects (a count exists in `/v11/roadmap/development`) or rename | NEEDS-FOUNDER |
| Swarms | the Worker has agents, not swarms | define "swarm", then a route | NEEDS-FOUNDER |
| Skills | skills are repo files the Worker cannot read | a generated, committed skills index plus a small route; one workflow run per change | NEEDS-FOUNDER (is it worth the automation?) |
| APIs | `/v11/routes` is hand-written, not measured | a test that fails when the list drifts from the real routes, then show its length | TO DO (S, back end in scope) |
| Workflows | playbooks are repo files an AI follows, not something the Hive runs | stays "no data" until workflows become runnable by the Hive | PARKED until a Queen stage |
| Tasks | reads 0 forever: nothing in the Worker writes the `tasks` table | decide who creates tasks (Queen, heartbeat, a route), then wire | NEEDS-FOUNDER |
- Also open: **Queen placement** (top seat of the ring, today's default, or above the ring with Town Hall beneath).
  Treasury stays gated (FE-002; never a balance until Q-004 and Q-041).

### WP-4 — Legacy screens: the honesty re-sweep — Size M
After WP-0, re-run the dead-control and live-data guards over every screen and fix what is left:
1. Colony health pill on the Hive/World views: a Worker constant shown as green (FE-31). Use the real
   `GET /v11/colony/reports` and say "live health is checked by the colony-health workflow, not visible here".
2. Venture Planner, Legal Q&A and "Submit as proposal" send no visitor token (FE-49): decide with the Worker's rule
   (token or founder key) and make the screen send it or say why not.
3. API tab "Test" console: after the Commune lock, `POST /v11/command_text` returns 401 there; attach the saved
   founder key for that route or label it.
4. One founder-key store: `ProposalsPanel.tsx` keeps its own sign-in path; make it use the same
   `utils/founderKey.ts` as the chats and the Files panel (or document why not).
5. Add every screen touched to `SWEPT` in `tests/unit/test_frontend_no_dead_controls.py`; keep `KNOWN_UNREACHABLE` empty.

### WP-5 — Light and dark, and phone polish (F2/F9) — Size M
- Faint amber captions at 70 to 80 percent opacity measure about 2.8:1 in light mode: raise them.
- Check both themes at iPhone SE, 13 and 15 Pro Max widths, a tablet width, and desktop; no sideways scroll.
- Legacy standalone pages under `docs/*.html` (biosystem, spore, gateway console) are not themed and are outside the
  React app; list them and decide per page (WP-9 and WP-11 own them).
- Keyboard focus visible in both themes; reduced-motion honoured; Settings "Reset" and "Animations off" re-tested.
- `theme-color` meta follows the theme (done); verify on a real phone.
- **Acceptance:** the theme tests plus a screenshot sweep saved as evidence.

### WP-6 — Orphan wiring (F1, Q-024) — Size L
- **MissionTimeline** (orphan): the natural home for the sketch's "Running Tasks → Jobs / Goals / Plans / Thinking"
  monitor. Needs a jobs list route (today `/v11/jobs` needs `?id=`) and a `tasks` writer: back end in scope (FE-012).
- **MemoryGraphEnhanced** (orphan): the candidate Memories drill-down. Its route `/memory/graph` does not exist in
  the Worker; the real graph is `docs/memory/_graph.json` (a stale copy is served). Decide, then mount.
- **ConstitutionVisualizer** (orphan): mount only after it reads `GET /v11/constitution` (F-001 to F-006 only; remove
  "C-4 No Human Veto" at mount time, per Muse).
- The 34-file voxel/gamified world stays PARKED (FE-006), see WP-14.

### WP-7 — F3 second half: "last known, not live" — Size M
F3's first half (no fake numbers) is done. Not built, confirmed by reading main: the **last-known stamp** (time of the
last good data) on each panel, and a **localStorage snapshot of the last good state** so a reload while the Hive is
down shows the last good picture, stamped, instead of a blank. No panel may show it without the stamp.
- **Acceptance:** a Playwright run with the Worker stubbed down shows the stamp and no fake number; a reload shows the
  snapshot.

### WP-8 — F4 front-end auto-update (Q-040) — Size L — NEEDS-FOUNDER
One typed event emitted from the Worker's update ledger, pushed over the existing socket with a 15-second cursor poll
as a safety net, replacing the 16-endpoint full refresh every 30 seconds. Blocked on the founder's five Q-040 answers
(transport, deploy trigger, offline outbox, held-updates display, gating the open broadcast test route). Claude
prepares the recommendations; the founder decides; the build then gets its own preamble. Depends on WP-0 and WP-7.

### WP-9 — F5 Biosystem: show and control (Q-022, Q-025) — Size L — NEEDS-FOUNDER
The biosystem overlay and the Gateway console exist. Open: Q-022 (the Constitution viewer's scope: the panel now reads
the canonical `GET /v11/constitution`; ratify), Q-025 (Gateway G1 to G4), the Gateway wording ("tiered fallback within
limits", never "unlimited"; the founder enters keys), and bring-your-own keys that sit in browser storage on the
Gateway page. The 40-concept map and the 72-system atlas (G1) are not built.

### WP-10 — F6 the Queen's front end (Q-A/B/C surfaces) — Size M to L
LANDED: the Queen circle and a display-only Queen panel (brain counts, switches, ladder, digest).
TO DO: the founder's directory UI (`docs/founder/`: vision, questions, answered, ideas, about-me, boot); the
autonomy-gates panel (needs WP-8); the Queen's switches panel never enables a switch. **F6-T Kai's real terminal**
stays in the Queen's Q-C stage (FE-007; the Queen's stages stay halted).

### WP-11 — F7 `spore.html` home and the Arcane tab (Q-030) — Size S — NEEDS-FOUNDER
The Arcane tab is done (live wiring status only). `spore.html` still needs a decided home (repo or standalone) and a
live test that needs secrets through the Secure Vault, never in chat.

### WP-12 — F8 the Mogul's front end (Q-041) — gated, do not build
Only after the founder decides whether the Mogul exists (Q-041, four questions). The Treasury circle stays gated.

### WP-13 — F9 polish, tests and the safety net — Size M to L
- **Front-end CI job on every pull request:** `tsc -p tsconfig.build.json --noEmit`, `vite build`, and the existing
  front-end guard tests. Today pull-request CI builds nothing for the front end.
- **Fix `npm run lint`** (broken: `eslint-plugin-jsx-a11y` missing) and add it to the job.
- **Test runner (Q-020):** Vitest with React Testing Library is the recommendation (runs on the Vite build, free in CI).
- **Promote the click-through scripts to CI:** the Playwright checks used this session (theme switch, founder-key flow,
  every menu entry in both themes, circles in five server states) run against a stand-in server.
- **Stale-bundle guard:** `ui-live-probe` already compares the served bundle with the committed one every 6 hours; add
  a pull-request check that the committed `docs/app` matches a fresh build.
- Accessibility baseline (axe via Playwright) and the worst three fixes; bundle size measured; remove the empty
  `phaser` manual chunk in `vite.config.ts` while the tab stays parked.

### WP-14 — Parked and removed, kept on the plan with their return conditions (SR-001)
| Item | State | Returns when |
|---|---|---|
| The 34-file voxel/gamified world (`worlds/`, `voxel/`, `xp/`, `avatars/`, `conversation/`) | PARKED (FE-006) | the Queen is at 100 percent and the Hive has made $1,000 in a week (no income ledger exists to measure it) |
| NO MAN'S SKY tab and its Phaser scene (`src/parked/`) | PARKED (FE-014, stranded in §2.2) | the founder names a real purpose and its controls are wired |
| Connectors menu item | REMOVED-QUEUED (FE-013) | a real list of the Hive's connections exists, read from a live route |
| Training menu item | REMOVED-QUEUED (FE-013) | the Training panel can show live counts from the Queen's stages |
| Settings: language, notifications, sound effects, max results, auto-save | REMOVED-QUEUED (A10) | each returns only with the thing it controls (translations, a sender, sounds, a list that reads it) |
| Workflows launchers | REMOVED; the panel lists the 3 real playbooks | workflows become runnable by the Hive |
| The old `docs/command-center.html` | RETIRED (FE-011), archived | not coming back |
| Treasury circle | GATED (FE-002) | Q-004 and Q-041 |
| Vitest + React Testing Library (FE-015) | QUEUED | a change adds hook or utility logic that is hard to test through a screen; it adds the runner, a CI step and its first tests together |

### WP-15 — The honest ledger: what was attempted, and how it ended
- **Drafted in this work, now repo or archive:** the master-plan v2 and the rebuild prompt (Appendix B, superseded
  where the plan's §0 says); the SR-001 ratification draft (merged, #261); the 432 Hz idea (parked, #262).
- **Attempted and finished:** F0 audit and map; F3 first half; the 15 circles; dead-control sweeps 1 and 2; the
  Settings and light/dark work; the unreachable tabs (strand: §2.2).
- **Attempted, cut off, later redone:** the seven-agent audit (it exhausted the usage limit three times; redone two
  agents at a time, all eight scopes complete).
- **Attempted but not landed:** everything in §2.2 and §2.3.
- **Left out:** WP-6 to WP-12 as listed; the nav order and More group (WP-2); the last-known stamp (WP-7).

## 4. Agents and lenses
- Producer: one front-end engineer per work package, in a worktree branch; each package's guard test written first.
- Critic (devil's advocate, first lens): a package is not done at "it renders"; demand the click-through, both
  themes, and a phone viewport. Wonder lens second: what could this screen become for the founder on an iPhone?
- Verifier: a different pass runs the whole guard suite, the type-check and the build, then the live probes after merge.
- Stacked pull requests are retired for this batch: **every pull request targets main directly**, one package each.

## 5. Founder decisions this batch waits on (one at a time, each with a recommendation)
1. Branch control = main only in Cloudflare (W0.1). *Recommend: yes.*
2. Land the stranded work as one integration pull request (W0.2). *Recommend: yes.*
3. Queen placement: top seat of the ring, or above it. *Recommend: keep the top seat.*
4. Projects, Swarms and Skills circles: what each means (WP-3). *Recommend: Projects = roadmap projects; leave
   Swarms and Workflows as "no data" until defined.*
5. Who creates tasks (WP-3, WP-6). *Recommend: the heartbeat proposes, the founder approves.*
6. Q-040 (WP-8), Q-022 and Q-025 (WP-9), Q-030 (WP-11), Q-041 (WP-12), Q-020 (WP-13: Vitest). *Q-020 ANSWERED 2026-12-10 (FE-015): add later, when there is hook or utility logic worth unit testing.*

## 6. Suggested order for a single working day
1. WP-0 (needs your go and one dashboard click).
2. WP-1 and WP-2 (screen honesty, navigation): no answer needed.
3. WP-4 and WP-5 (legacy honesty sweep, light/dark and phone polish): no answer needed.
4. WP-7 (last-known stamp) and WP-13's CI job and lint fix: no answer needed, and they protect everything after.
5. WP-3's APIs circle and the other items that need no decision.
6. Ask the founder the §5 questions while 2 to 5 run; start WP-6, WP-8 to WP-11 only on answers.

## 7. Wired check, done ladder, ledger
- **Wired check:** every item ends with a click-through in a real browser (desktop and phone, both themes) and a guard
  test; a panel that shows a number names its route; a control that does nothing is removed (FE-010, FE-013).
- **Done ladder, honest start:** compiles/tested for §2.2 and §2.3; merged for §2.1; verified-live only for what the
  probes in §2.1 and §2.4 cite. No package is `done` without its level and a run ID or SHA for anything above tested.
- **Ledger rule:** when a package finishes, update §2 and §3 in this file in the same pull request, and record any
  founder answer in `docs/FOUNDER_ANSWERED` through a merged pull request (a chat "yes" is not yet a decision).
