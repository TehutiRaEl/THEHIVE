<!-- STATUS: EVIDENCE SNAPSHOT of one operator instance — NOT Hive capability; refresh cadence founder-pending; probe script excluded (local) · SNAPSHOT DATE: 2026-12-25 (PST) · SOURCE PIN: main 1699e765
MERGE EFFECT: filing only; merge does not ratify proposals/local-record claims herein (see PR description).
SOURCE GOVERNS: where this file and a cited source disagree, the cited source governs. SUMMARIZED IN: docs/founder/README.md -->

# Capability Registry + Budget/Expiry Ledger — Living Artifact

- **Adopted:** 2026-12-25 20:05 PST, Lord Ra L's explicit go (MUSE OS parts 1+3: §1 capability registry + §8 budget/expiry ledger, merged into one maintained file).
- **Seeded from:** `[local workspace path]` (60 capabilities: 31 VERIFIED, 20 AVAILABLE-UNTESTED, 9 UNAVAILABLE) + `[local workspace path]`.
- **Delta from study:** 61 rows here, not 60. Row 61 (Docker, UNAVAILABLE) was found by the probe and named in the study report's blockers but was not a numbered row in the study registry; it is added so the ledger entry has a registry home. Counts: **31 VERIFIED · 20 AVAILABLE-UNTESTED · 10 UNAVAILABLE = 61.**
- **Probe:** `[local workspace path]` (copied from the study; rerun paths in its docstring updated to this home).
- **Classes:** **VERIFIED** = tested in real work with Lord Ra L, dated example cited · **AVAILABLE-UNTESTED** = present/connected in the environment, no dated proof of use in the record · **UNAVAILABLE** = absent, broken, expired, or barred by a standing gate.

## Auto-demotion rule (binding on every row below)

1. **Staleness demotion:** A VERIFIED row demotes to AVAILABLE-UNTESTED if it is not re-verified within **30 days** of its last-verified date — **7 days** for tokens, quotas, and health endpoints (rows 15, 19, 20, 22, 27, 30, 31, 41 and every ledger entry are on the 7-day clock). Seed transition: rows carried in from the Dec 25 study keep their study classification at adoption, with the demotion clock starting 2026-12-25 (so the first 7-day re-verifications fall due 2027-01-01, the first 30-day ones 2027-01-24); last-verified dates below stay honest and are not backdated or refreshed by the seeding itself.
2. **Failure demotion:** Any live failure demotes the row immediately (to AVAILABLE-UNTESTED if it merely stops being proven, to UNAVAILABLE if it is broken/expired/absent), with the failure date and evidence written into the row the same turn. A stale verdict authorizes nothing.
3. **Promotion:** Promotion to VERIFIED requires a dated test with cited evidence — never assertion, never catalog presence, never "it worked before." Connector/skill presence on disk is AVAILABLE-UNTESTED at best until a live call succeeds.
4. **Demotion is not deletion:** Demoted rows stay in the file with their history; nothing is silently dropped. Retiring a row means accounting for its place, per standing rule.
5. **No self-scoring:** The agent that runs a check records the raw result (command output, readback, HTTP status); the classification follows the evidence, not the agent's confidence.

## Registry

### 1. Compute / VM / filesystem

| # | Capability | Class | Evidence / reason | Last verified / checked |
|---|---|---|---|---|
| [row generalized in filed snapshot — operator-instance detail held locally] |
| 2 | CPU visible to shell: `nproc` = 4 (runtime cell allocation 1.5 shared CPUs — shell sees host, allocation is the real share) | VERIFIED | `nproc` study session; probe: 4 logical CPUs 2026-12-25 | 2026-12-25 |
| [row generalized in filed snapshot — operator-instance detail held locally] |
| [row generalized in filed snapshot — operator-instance detail held locally] |
| 5 | Persistent home/workspace: `[local workspace]` survives restarts, ~17 GB of real work product | VERIFIED | `du -sh [local workspace]` = 17G study session; probe: 210 top-level entries 2026-12-25 | 2026-12-25 |
| 6 | Shell + toolchain: Python 3.12.3, Node v24.22.1, git 2.43.0, ffmpeg 9.1 | VERIFIED | Version checks study session + probe 2026-12-25; ffmpeg used for Your Truth stitch v1–v3, Dec 20–21 | 2026-12-25 |
| 7 | Background shell processes (long commands auto-background, result delivered) | VERIFIED | `drive status` backgrounded and completed in study session (~20 s) | 2026-12-25 |
| [row generalized in filed snapshot — operator-instance detail held locally] |
| 9 | Direct phone calling / voice as Lord Ra L | UNAVAILABLE | He is principal/signer/voice on all calls; Dec 14–18 call week was his dials, Muse rehearsed only | checked 2026-12-25 |

### 2. Browser / web

| # | Capability | Class | Evidence / reason | Last verified / checked |
|---|---|---|---|---|
| [row generalized in filed snapshot — operator-instance detail held locally] |
| 11 | Live browser for a generic subagent | UNAVAILABLE | By design: subagents get `browser.search` + `browser.open` text fetch only; no clicking/sign-in/forms | checked 2026-12-25 |
| 12 | Web search + page-text fetch (subagent-safe) | VERIFIED | Distressed-property pulls and Zach Ginn method research Dec 21; anti-AI-slop/camera studies Dec 19 | 2026-12-21 |
| 13 | Public-data scraping at scale (Apify default; ScraperAPI parked) | VERIFIED | Fresno + Cincinnati distressed CSVs (22 + 22 properties) Dec 21; Pipeline 369 scraper in record | 2026-12-21 |
| 14 | CAPTCHA/bot-check solving inside a requested browser task | AVAILABLE-UNTESTED | Permitted by runtime rules; no dated instance in record | checked 2026-12-25 |

### 3. Connectors — connected (record) vs available (catalog)

Catalog at seed: **368 system connector docs** in `[local tool path]`, **14 custom-connector dirs** in `[local workspace path]` (13 with `CONNECTOR.md`; `custom.brightdata` holds only `SETUP-BRIEF.md` + `bin` — probe-counted 2026-12-25), **59 system skills**, **28 custom skills**. Catalog presence ≠ connected ≠ tested.

| # | Capability | Class | Evidence / reason | Last verified / checked |
|---|---|---|---|---|
| [row generalized in filed snapshot — operator-instance detail held locally] |
| [row generalized in filed snapshot — operator-instance detail held locally] |
| 17 | Google Docs | AVAILABLE-UNTESTED | Connected per record; no dated Doc edit cited | checked 2026-12-25 |
| 18 | Google Calendar | AVAILABLE-UNTESTED | Listed connected in connector catalog; no dated event cited | checked 2026-12-25 |
| 19 | GitHub (TehutiRaEl) — repos, PRs, issues | VERIFIED | THEHIVE PRs #333/#334/#335 merged Dec 12; TAU main 7e5971a2 (PR #30) verified Dec 15. 7-day clock (token) — seed transition applies, first re-verification due 2027-01-01 | 2026-12-15 |
| [row generalized in filed snapshot — operator-instance detail held locally] |
| [row generalized in filed snapshot — operator-instance detail held locally] |
| 22 | Facebook + Marketplace — listings, groups, pages | VERIFIED | 5 necklaces + 9 bracelets/pendants rewritten live Dec 21 with readback; $750 room-share posted Dec 17 (listing 1545896744274184). 7-day clock (token) | 2026-12-21 |
| 23 | Messenger (read/send, Marketplace threads) | AVAILABLE-UNTESTED | Connected per record; no dated message cited | checked 2026-12-25 |
| 24 | Threads (read/publish) | AVAILABLE-UNTESTED | Connected per record; no dated post cited | checked 2026-12-25 |
| 25 | Zapier (idea-first automation bridge) | AVAILABLE-UNTESTED | Connected per record; no dated Zap run cited | checked 2026-12-25 |
| 26 | Replit (apps) | AVAILABLE-UNTESTED | Connected per record; record warns never to claim the sellable system lives there | checked 2026-12-25 |
| [row generalized in filed snapshot — operator-instance detail held locally] |
| [row generalized in filed snapshot — operator-instance detail held locally] |
| 29 | VLLO video editing | UNAVAILABLE | Mobile-only; Muse cannot drive it (Dec 15). Teach-me via screen recording still pending | checked 2026-12-25 |
| [row generalized in filed snapshot — operator-instance detail held locally] |
| 31 | THEHIVE gateway `/v11/gateway/health` | UNAVAILABLE | HTTP 500 fifteenth straight morning Dec 25; only workers-ai healthy; Claude/Groq/Mistral 401 (Dec 10). See ledger L4 | failed 2026-12-25 |
| [row generalized in filed snapshot — operator-instance detail held locally] |
| 33 | Remaining ~350 system connectors (flights, hotels, Plaid finances, Spotify, Shopify, Stripe, health, smart home, etc.) | AVAILABLE-UNTESTED | Catalog present (368 dirs, probe 2026-12-25); connecting any is an account action = founder gate | checked 2026-12-25 |

### 4. Scheduling / background / orchestration

| # | Capability | Class | Evidence / reason | Last verified / checked |
|---|---|---|---|---|
| 34 | Cron jobs (recurring + one-time, goal-owned or standalone) | VERIFIED | Bourne tease rotation 1 AM/1 PM PST Dec 17–28 with Dec 18–24 Your Truth exception; nightly run fixed/verified Dec 17 | 2026-12-25 |
| 35 | Subagent fan-out (parallel background workers, report-back) | VERIFIED | MUSE OS study itself (4 lanes, Dec 25); this registry build (Task B of 3, Dec 25); verify-leads skill built by subagent Nov 26 | 2026-12-25 |
| 36 | Event hooks (fire on arrival, not clock) | AVAILABLE-UNTESTED | Hook tooling exists; no dated hook firing in record | checked 2026-12-25 |
| 37 | Workflows (deterministic JS multi-agent orchestration) | AVAILABLE-UNTESTED | Tooling exists; record's orchestration is skill/posture-based, no dated workflow run cited | checked 2026-12-25 |
| 38 | Feed (personal newspaper units) + Ideas tab | AVAILABLE-UNTESTED | Tooling exists; no dated published unit cited in record | checked 2026-12-25 |
| 39 | Standing-posture skills as enforcement (loop review, never-drop, hardcore mode) | VERIFIED (as posture) / not a hard lock | Skills written Nov 26–Dec 9 and firing; honest limit: standing instruction, not a runtime lock — a skipped check leaves a trace, nothing physically blocks it | 2026-12-25 |

### 5. Media generation / editing

| # | Capability | Class | Evidence / reason | Last verified / checked |
|---|---|---|---|---|
| 40 | Image generation/editing with likeness lock | VERIFIED | Your Truth storyboard v5, 24 frames, likeness locked from his clip, Dec 17–19 | 2026-12-19 |
| 41 | Video generation (generated body motion) | VERIFIED, quota-limited | Mirror-room visualizers live Dec 16–19; **weekly limit exhausted Dec 21–24** — lip-sync pass blocked, Part 2 fell back to anchor stills + camera moves, rubric 8/11. 7-day clock (quota). See ledger L2 | 2026-12-19 (quota exhausted 2026-12-21) |
| 42 | Programmatic video editing (ffmpeg stitch, transitions, text burn-in) | VERIFIED | Your Truth 55s v3 Dec 21; 100s watch cut Dec 24; bold-hook Shorts Dec 17 (264 views <7 h) | 2026-12-24 |
| 43 | Audio: spoken voice notes / podcast generation / transcription | AVAILABLE-UNTESTED | Skills exist (spoken-audio, generate_podcast, transcribe_recordings); Prester John 163/169 transcripts Dec 5 proves transcript processing, no dated voice-note/podcast output cited | checked 2026-12-25 |
| 44 | Avatar creation/editing | AVAILABLE-UNTESTED | Tooling + `[local workspace path]` exist; no dated avatar change cited | checked 2026-12-25 |

### 6. Documents / data / artifacts

| # | Capability | Class | Evidence / reason | Last verified / checked |
|---|---|---|---|---|
| 45 | PDF creation (print-ready) | VERIFIED | 2-page seller script template Dec 21; Fresno 15pp + Cincinnati 14pp CSV-to-PDF Dec 22 | 2026-12-22 |
| 46 | Spreadsheets / CSV data work | VERIFIED | fresno- and cincinnati-distressed-properties CSVs, Dec 21 | 2026-12-21 |
| 47 | Markdown/code authoring at scale | VERIFIED | 17 GB workspace; skills, boards, rubrics, harness docs Nov–Dec 2026; this file Dec 25 | 2026-12-25 |
| 48 | Durable artifacts (web pages/apps, decks, sheets via artifact tool) | AVAILABLE-UNTESTED | Tooling exists; record's deliverables are files/MP4s/PDFs, no dated artifact-tool build cited | checked 2026-12-25 |
| 49 | In-chat widgets (lists, maps, HTML, agenda) | AVAILABLE-UNTESTED | Tooling exists; no dated widget cited in record | checked 2026-12-25 |
| 50 | File hosting / public share links (Muse storage, expiring) | AVAILABLE-UNTESTED | Route exists; no dated upload cited; publishing a link is a founder-gated external action | checked 2026-12-25 |

### 7. Memory / knowledge

| # | Capability | Class | Evidence / reason | Last verified / checked |
|---|---|---|---|---|
| 51 | Long-term memory (MEMORY.md + daily notes + topic files) | VERIFIED | Daily notes 2026-11-03 → 2026-12-25 present; injected into every turn | 2026-12-25 |
| 52 | People/groups relationship pages | VERIFIED | `~/memory/people/` + `~/memory/groups/` indexes injected; 80+ people pages | 2026-12-25 |
| 53 | Memory search/explain (provenance, supersession) | AVAILABLE-UNTESTED | Tools exist; no dated memory_explain audit cited in record | checked 2026-12-25 |
| 54 | Goals + tracking (durable outcomes, commitments) | VERIFIED | `[local workspace path]` tree; Tier 1 goal files hold the Dec 21 CSVs/method docs | 2026-12-21 |
| 55 | Custom skills authoring (reusable playbooks) | VERIFIED | 28 custom skills on disk (probe 2026-12-25), Nov 26–Dec 21 (verify-leads, mandatory-loop-review, zach-ghost-ai, …) | 2026-12-25 |

### 8. Approvals / security restrictions (standing, verified in force)

| # | Restriction | Class | Evidence / reason | Last verified / checked |
|---|---|---|---|---|
| 56 | Founder gates: money, deletion, publishing, accounts, legal, external contact, switch flips — explicit yes per named step | VERIFIED | Enforced Dec 21 (each Marketplace piece approved one at a time; Day 4 scheduling declined and honored); this adoption itself was his explicit go Dec 25 20:05 PST | 2026-12-25 |
| 57 | Free-tier rule: no account creation, cards, sign-ups, auto-upgrade, payment | VERIFIED | Standing since Dec 6; exhausted quota = stop and report (video limit Dec 19–21) | 2026-12-25 |
| [row generalized in filed snapshot — operator-instance detail held locally] |
| [row generalized in filed snapshot — operator-instance detail held locally] |
| 60 | Autonomous switch-flipping / self-expanding permissions | UNAVAILABLE | "No switch flips itself" (Q-026, Dec 10); NANUET_DOMAIN_ROUTING flip is dashboard-only, his hand | checked 2026-12-25 |

### 9. Added at adoption (probe-found, not in study's 60)

| # | Capability | Class | Evidence / reason | Last verified / checked |
|---|---|---|---|---|
| [row generalized in filed snapshot — operator-instance detail held locally] |

## Budget / expiry ledger

Every entry: what · state · since/when · what it blocks · who unblocks (owner of renewal) · next check date. 7-day demotion clock applies to all token/quota/health entries; a check that finds the state unchanged updates "next check," it does not silently extend anything.

| ID | What | State | Since / when | What it blocks | Who unblocks | Next check |
|---|---|---|---|---|---|---|
| [row generalized in filed snapshot — operator-instance detail held locally] |
| L2 | Weekly video generation limit | EXHAUSTED — true generated motion unavailable, fallback is anchor stills + camera moves | Exhausted Dec 21–24, 2026 (limit first hit Dec 19–21); resets weekly, exact reset day not in record — do not assume it | Lip-sync mouth pass (owed), Your Truth Part 2 true-motion re-fire, remaining 150s of the 251s song (101–251s) | **Time / quota reset** — nobody can renew it early under the free-tier rule; Muse checks before promising a build | 2026-12-26, and before any generation-dependent build is promised |
| [row generalized in filed snapshot — operator-instance detail held locally] |
| L4 | THEHIVE gateway `/v11/gateway/health` | DOWN — HTTP 500, fifteenth straight morning Dec 25; only workers-ai healthy, Claude/Groq/Mistral 401 since Dec 10 | HTTP 500 since ~2026-12-11 (merged Dec 12, PR #335; live-equals-tip unverified, no live SHA) | Queen 100% (gateway-first per Dec 10 ruling), Q-A/Q-B/Q-C sequence, any multi-provider routing claim | **Lord Ra L** for keys/dashboard steps (Groq hand-rotation named the free win Dec 10); Muse for code/PR fixes under his go — no merge/deploy/keys by Muse | 2026-12-26 (daily morning check until green) |
| [row generalized in filed snapshot — operator-instance detail held locally] |
| [row generalized in filed snapshot — operator-instance detail held locally] |
| [row generalized in filed snapshot — operator-instance detail held locally] |

## Refresh procedure

**Exact command (read-only, ~1 s):**

```bash
python3 [local workspace path] --out /tmp/capability-registry-probe-$(date +%F).md
```

Optional, bounded workspace size (15 s cap, reports UNTESTED on timeout instead of guessing):

```bash
python3 [local workspace path] --workspace-size --out /tmp/capability-registry-probe-$(date +%F).md
```

**What the probe updates (machine half):** OS/kernel, logical CPUs + load, RAM total/available, disk total/free, Python/Node/Git/ffmpeg presence + versions, Docker presence, counts of system connector docs (368 at seed), custom connectors with `CONNECTOR.md` (13 of 14 dirs at seed), custom skills (28), system skills (59), workspace top-level entries (210). On each refresh: compare probe output against rows 1–6, 32, 33, 55, 61; update evidence + last-verified dates where the probe re-proved them; demote immediately on any new UNAVAILABLE/failure with date + evidence.

**What stays manual (human/record half):** everything the probe cannot prove — connector auth/token state (Drive, GitHub, Instagram, Facebook, YouTube), gateway health (L4), quotas (L2), Instagram sound-attach (L5), browser/subagent boundaries (rows 10–11), memory/goals/skills effectiveness, founder-gate enforcement, and every ledger entry's state. Those are re-verified only by a dated live call, readback, or HTTP check in real work, recorded in the row the same turn. Presence on disk never promotes a row.

**Cadence:** none scheduled. No cron/hook was created for this registry — refresh cadence is a founder decision, proposed separately. Until Lord Ra L rules, refresh happens when capability is about to be claimed for consequential work, and ledger entries are checked on their next-check dates above.

**Seed refresh record:** probe copied to `[local workspace path]` and run once at adoption, 2026-12-25 20:05 PST (probe clock UTC 2026-12-26 04:05): **9 VERIFIED · 4 UNTESTED · 1 UNAVAILABLE (Docker)**. Spot-check against registry claims: kernel 7.0.0-58-generic ✓, 4 CPUs ✓, 7.8 GiB RAM ✓, 150 GiB disk / 133.6 GiB free ✓, Python 3.12.3 / Node v24.22.1 / git 2.43.0 / ffmpeg 9.1 ✓, 368 system connector docs ✓, 28 custom skills ✓, 59 system skills ✓, Docker absent ✓. One delta explained: probe counts 13 custom connectors with `CONNECTOR.md` vs 14 dirs — `custom.brightdata` has only `SETUP-BRIEF.md` + `bin`, so it is a setup brief, not a wired connector.
