# Root-Map Scoping — THEHIVE and TAU (prototype scope only, building NOT authorized)

**Date:** 2026-12-12
**Status:** SCOPING ONLY. This document scopes prototype root maps for each repo. It does **not** build, create, or authorize any root `AGENTS.md` map or per-folder `CONTEXT.md` in either repo.
**Authority:** Lord Ra L, 2026-12-12 (~13:04 PST), verbatim: "I mean the visionary log and the scoping can happen now and have them fully committed to the hive orchestrated through a sub agent, and only building the root maps waits on the Ai universal protocol policy harness model"
**Companion log:** `Project_file/Founders Visonary Folder/Visionary-Conversation-logs/2026-12-12-brand-asset-folder-method-root-maps.md`
**Placement:** committed to THEHIVE `docs/` (existing home). TAU scoping lives in THEHIVE per the founder's words; no writes to the TAU repo in this task. No new directory invented.
**Evidence basis:** THEHIVE main tip verified live 2026-12-12: `7b4af47599451f836fda1e574ae4d1e6919b6544` (merge PR #331, 2026-12-12T00:01:45Z). TAU main tip reported live 2026-12-12 by inventory pass: `84f0d97` (PR #28 merge). Workspace records, audits, and memory as dated inline. Anything not verified live is labeled UNVERIFIED or STALE with its date. Inference is labeled inference. No contents invented.

---

## 1. Purpose

Root maps serve as **navigation, steering, and awareness** (founder, 2026-12-12). One short root map per repo tells any AI provider — never Claude-only, per the universal-AI principle decided 2026-11-15 — where everything lives, what state it is in, where the gaps are, and where to route each kind of question, with stop/confirmation rules at founder-only gates. Local context per major area carries the depth, so the root stays lean and nothing loads bloated (progressive disclosure).

The problem this solves, from the 2026-12-10/11 findings: things all over the place, unwired, orphaned, left behind, in the wrong place, filed but not live, decided but still listed open. Expansive audit 2026-12-10: more than a third of THEHIVE never wired; 51 founder-approved items never landed (pre-filing-wave); 0 of 17 personas and 0 of 83 skills connected to the founder's directory. A map that shows lifecycle state honestly brings light through that instead of letting filed assets masquerade as live ones.

Non-goals: the map is a context/navigation layer. It does not replace the Cloudflare Worker, D1, gateway, signed receipts, permission tiers, or founder-only merges. It does not abridge the constitution. It does not copy Jake Van Clief's Ace Surfaces structure or ICM Architect wholesale (study material only; see companion log §5).

## 2. Shape being scoped (build phase, not authorized yet)

Per repo, the prototype shape to scope against:

- **Root map:** one file at repo root, target ~50 lines. THEHIVE already has a root `AGENTS.md` and `CLAUDE.md` (existence verified live 2026-12-12; contents not re-read in the scoping pass — build phase must read them first and reconcile, never silently overwrite). TAU already has root `AGENTS.md` (2,684B live 2026-12-12) and `CLAUDE.md` (3,357B) plus `.claude/skills/`; TAU guidance is Claude-named and names zero other AIs (verified 2026-12-10), which is a named gap against the universal-AI principle. Scoped rule: one universal root map is canonical; provider-named files, if kept, are thin pointers to it.
- **Local context:** one context file per major area (name to be decided in build phase; `CONTEXT.md` is the video's convention, not adopted by this scope), carrying that area's purpose, canonical files, lifecycle state, routing, and stop rules. Depth lives here, not in the root.
- **Lifecycle legend:** every mapped area/asset carries a state from §5. No state, no map entry — an unstatable area goes in gaps (§8), not invented.
- **Routing table:** question type → destination → local context → stop/confirmation rule (§6).
- **Gaps home, intake contract, jobs stage contracts, brand factory:** scoped in §§7–10. These are map sections/folders to design in build phase; this scope does not create them.

## 3. Inventory method — so nothing is left

Build phase must inventory before mapping, in this order, and the map is not complete until every step's output is either mapped or listed as a gap:

1. **Live root listing** of the repo at a pinned main SHA (record SHA + date in the map's provenance line). Every root entry gets a map line or a gap line. No root entry silently omitted — root clutter is itself a finding (THEHIVE root carries assorted loose reports; TAU root carries multiple canon/index files).
2. **One level down** for every root directory: purpose, canonical entry file, lifecycle state. Contents below that level are sampled only where routing depends on them; unverified contents are labeled, not described.
3. **Cross-check against records:** audits (THEHIVE expansive audit, Kai El audit, both 2026-12-10), briefings, founder queue/answered, issue trackers (D-issues, Q-numbers; TAU issues #17/#18/#20–#23), and workspace staging mirrors. Workspace mirrors of repo paths are drift risks and must be labeled as mirrors, never canonical.
4. **Competing-structure pass:** wherever two homes claim the same truth, the map lists both, names which is canonical if the record decides it, and puts the undecided ones in gaps. The map never silently merges competing structures.
5. **Lifecycle pass:** state per §5 for every area, with evidence and date. Merged ≠ deployed ≠ verified-live; filed ≠ wired.
6. **Fresh-AI acceptance test** (§11) before the map is called done. A map no stranger AI can navigate is not done, however complete it looks.

Checklists in §4 are the scoping inventory to start from. They are not the map. Build phase re-verifies each line live before mapping it.

## 4. Inventory checklists

### 4.1 THEHIVE (main `7b4af475`, verified live 2026-12-12)

Root verified live 2026-12-12: `.archive/ .claude/ .github/ .grok/ .mistral/ .queen/ AGENTS.md CLAUDE.md FABLE_DNA.md PERMISSIONS.md PERSONAS/ Project_file/ README.md SPORE_ROSTER.md SWITCHBOARD.md THE_CODEX.md automaton/ backend/ canvases/ colony_sdk/ docker/ docs/ frontend/ gateway/ harness/ memory/ memory-base/ monitoring/ sandbox/ sandbox-ops/ scripts/ skills/ skills-library/ soul.md tests/ ui/ worker/ wrangler.jsonc` plus assorted root reports/config. `docs/` and `Project_file/` listings also verified live 2026-12-12 (see notes below).

| Area | Path(s) | State / evidence | Map must resolve |
|---|---|---|---|
| Constitution | `soul.md` | Canonical laws F-001–F-006 only (2026-11-03). Filed/merged; not wired to GOVERNANCE/founder directory (D-4). Overwrite trap armed/doubled (D-1, issue #302 filed 2026-12-10) | Canonical vs claimed law sets; trap warning on the map itself |
| Charter/DNA/Codex/entry | `docs/OPERATOR_CHARTER.md` v0.5 (SHA `dc197055`, unchanged 2026-12-11/12 briefings), `FABLE_DNA.md`, `THE_CODEX.md`, `AGENTS.md`, `CLAUDE.md`, `README.md` | Filed. Charter §§45–88 missing on record | Which entry file is canonical; provider-named files as pointers only |
| Governance | `docs/GOVERNANCE.md` | Presents F-001–F-013, not canonical; F-012 name collision | Map must warn: do not read instead of `soul.md` |
| Permissions | `PERMISSIONS.md` (est. 2026-07-17) | Tier 1 autonomous / Tier 2 propose-only / Tier 3 founder-only; amending it is Tier 3 | Stop rules in routing table derive from this file |
| Switchboard | `SWITCHBOARD.md`; Worker switches | Queen brain-write only switch on; switch 9 off until Queen 100% + separate yes; no switch flips itself (Q-026) | Live switch state source vs file state |
| Founder queue | `docs/FOUNDER_QUEUE.md` (+ extensionless `docs/FOUNDER_QUEUE` also present live 2026-12-12) | Q-001–Q-010 decided, 25 open, highest Q-049 (2026-12-11/12 briefings); stale: listed decided Q-022/Q-026 open after merge | Which of the two files is canonical; stale-state warning |
| Founder answered | `docs/FOUNDER_ANSWERED` extensionless (SHA `f1a2b6dc`, 90 entries after PR #310) + `docs/FOUNDER_ANSWERED.md` also present live | Decided record; D1 `founder_decisions` table (63 decisions) read by no code; founder record 302 behind Access (Kai El audit 2026-12-10) | Canonical file; code-unread decision store as orphan |
| Visionary logs | `Project_file/Founders Visonary Folder/Visionary-Conversation-logs/` | 6 dated logs Nov 26–Dec 10 merged PR #300 + older Log(1)–Log(5); this log + scope added 2026-12-12 by PR | Spelling "Visonary" is literal; do not "fix" silently |
| Founder material | `Project_file/` (`FOUNDERS_VENTURES/`, `FOUNDERS_VISONARY_PLAN/`, `Founders Visonary Folder/` with ACTIVE/ANSWERED/ARCHIVE/HIVE_UPDATES/MODIFICATIONS/SKILLS/SOURCES/TEMPLATES/VISION/vision-folder/voice-of-the-hive, `docs/founder/`, `docs/FOUNDERS_VISION.md`) | Multiple candidate homes verified live 2026-12-12 | **Founder directory does not exist as one home — gap.** Map lists candidates; founder picks canonical |
| PERSONAS | `PERSONAS/TheCouncil/` (8), `PERSONAS/LegalTeam/` (7), papers, `PERSONAS/README.md` | Filed 2026-12-10, commit `fffdf5d2`, 32 files, blob SHAs verified; not wired (L6 0/17). VISION provisional shell; JARVIS/VISION question-only. Senior Programmer + Sherlock drafts workspace-only, filing paused | Filed ≠ wired state per persona; pending drafts as gaps |
| Skills | `skills/`, `skills-library/` in repo; 26 custom skills workspace | 15 skill dirs filed PR #304 merged 2026-12-10, 11 pending at filing; canonical-home + universalization undecided | Competing homes; which skills are live posture vs filed paper |
| Harness | `harness/` in repo (contents UNVERIFIED in scoping pass); workspace harness live as code (ledger, checks, 198 tests, 2026-12-10) | Hive wiring W1–W7 founder-gated; nothing pushed/merged/deployed from workspace harness to Hive | Repo vs workspace harness relationship; §11 gate |
| Docs | `docs/` (~70 files + `app/ audit/ batches/ charter/ founder/ memory/ mogul/ research/ ventures/`) | Filed/merged variously; `docs/app/` stale bundle risk; gateway console `docs/gateway-console.html` rewired in PR #331, live unverified | Canonical doc per topic; stale bundle warning |
| Queen Nanuet | `.queen/` (contents UNVERIFIED), Worker Queen routes, D1 brain | Not 100% by proof rule (live check only); gateway-first order decided 2026-12-10; QB-8 routing flip + one directive pending | What "Queen live" proof looks like on the map |
| Kai El | Worker routes; no Hive registry entry; clone-repo lab draft D-27 | Founder-placeholder until Queen live (2026-12-10); 0/71 audit items doing decided job live; 7 autonomy stages OFF; cannot sign Hive-side; gateway wiring approved, queued after gateway proven live | Placeholder ≠ founder boundary on the map |
| Akosha / Elders | No verified repo path in scoping pass | Akosha coordinator; Ma'at/Solomon veto, Thoth record, Sekhmet Arena, Ptah proposals, Horus watchtower, Archon guardian (people records) | Repo homes or explicit gaps; `docs/AGENT_REGISTRY.md` has zero Kai El/Akosha mentions (2026-12-10) |
| Worker / gateway / console | `worker/`, `wrangler.jsonc`, `gateway/`, `docs/GATEWAY_BUILD_2026-12-10.md`, `docs/gateway-console.html` | Worker is live system of record; gateway PR #331 merged 2026-12-11, health HTTP 500 2026-12-12 — merged, not verified-live. Only Workers AI answering 2026-12-10; other provider keys expired/dead. D1 token expired 2026-12-06, renewal founder dashboard step | Worked example of lifecycle honesty (§5); keys never in browser |
| Frontend/UI | `frontend/`, `ui/`, `canvases/`, `docs/app/` | Competing surfaces; canonical unverified; F0–F9 plan, gateway tab F5 | Pick/link canonical surface or gap it |
| Backend/automaton/colony | `backend/`, `automaton/`, `colony_sdk/`, `docker/` | Contents/liveness UNVERIFIED in scoping pass; Jasper v7 is LEGACY/archive (Q-028, PR #255) | Confirm none is Jasper-as-live; overlap with Worker |
| Ventures | `docs/ventures/`, `Project_file/FOUNDERS_VENTURES/`, external venture manifest, Worker venture endpoints | Partially wired; manifest/tab gaps on record (2026-11-11/12, stale) | Canonical venture list home |
| Issues / Q-numbers | GitHub issues: 27 open 2026-12-12 (#137, #243, 25 D-issues #302–#332 filed 2026-12-10; D-27 lab draft not filed); Q-numbers in founder queue | D-1–D-26 filed as issues; queue stale in places (above) | Map routes: issue vs Q-number vs draft — three systems, named |
| Registry | `docs/REGISTRY-UNIVERSAL-EXTENSION-2026-12-10.md` (PR #303 merged), `docs/AGENT_REGISTRY.md`, `SPORE_ROSTER.md`, workspace 20-entry registry | Design merged; Hive entries 0/20; capability examinations 0 run | Four competing registry artifacts; one registry two homes is the decided shape (Q-026) |
| Brand/visual | `canvases/`, `ui/` (contents UNVERIFIED); Universal Brand Architect workspace spec | No verified canonical brand home or visual kit in repo | §7 scope; gap until built |
| Knowledge/gaps | `memory/`, `memory-base/`, `.queen/`, D1 stores, workspace audits | Competing memory homes; founder files unread live (D-11) | §8 scope |
| Intake | No verified intake path | Absorption sync never ran live on record; provided-material rule is posture, not workflow | §9 scope; gap |
| Jobs/automation | `.github/`, `scripts/`, `monitoring/`, `sandbox/`, `sandbox-ops/`, `tests/` | Contents/liveness UNVERIFIED in scoping pass; pages.yml removed PR #306 merged 2026-12-10 | Which automations actually run vs filed paper |
| Provider dirs | `.claude/`, `.grok/`, `.mistral/`, `.archive/` | Contents UNVERIFIED | Universal-AI check per provider dir |

### 4.2 TAU (main `84f0d97` reported live 2026-12-12; scoping only, no TAU writes)

Live root reported 2026-12-12: `.claude/ AGENTS.md CHANGELOG.md CLAUDE.md CODEOWNERS CONTRIBUTING.md LORE_GUIDE.md MASTER_CANON.md PROJECT_INDEX.md README.md ROADMAP.md STYLE_GUIDE.md ai/ books/ docs-site/ encyclopedia/ future-expansion/ ideas/ imports/ novels/ relationship-graph/ research/ story-bible/ tests/ timeline/ tools/ wiki/`. Local pull in workspace is 2026-11-21 vintage — anything sourced only from it is STALE/unverified-live. Nothing in TAU is deployed/verified-live in the service sense; ceiling state is merged.

| Area | Path(s) | State / evidence | Map must resolve |
|---|---|---|---|
| Conversation logs | `novels/the-crossroads-of-fate/Conversation_Logs/` | Merged (PR #14, PR #15 compound 2026-12-03); logs-first sequencing 2026-12-02. Revoked PAT sits in a log JSON on main — never reproduce | Raw logs vs compounded knowledge separation (§9) |
| ChatGPT export intake | Workspace only | One export 2026-07-29; Phase 1 done 2026-12-02; phases 2–7 unverified | Intake completeness as gap |
| Chapters/drafts | `novels/the-crossroads-of-fate/manuscript/`, `drafts/rough-draft-1.md`, `drafts/rough-draft-2.md` | Outline 17 ch/686w; draft-1 17 ch/68,053w; draft-2 TOC 21 body 19 ch/37,717w, rewrite not revision (tracing 2026-12-10, workspace). Clean Ch1 Parts 1–2 in repo; Part 3 draft workspace-only, repo untouched | Q1 "which artifact is the 17" open; endings conflict; canonical manuscript home |
| Ideas/proposals | `ideas/` (8+ marked proposals live 2026-12-12) | Filed/merged per 2026-12-02 no-home rule; no new directory without founder say-so | Proposal approval state per item |
| Photos | `novels/the-crossroads-of-fate/photos/` | Merged PR #25 2026-12-04; the one authorized new directory | Visual asset provenance |
| Novel engine | `ai/novel-engine/` | Merged PR #26 2026-12-04; stages building→writing→ghostwriting→editing→alpha→beta→red-team + specialists; anchor events immovable. No evidence of end-to-end run post-merge | Filed vs actually-run state |
| World assets | `novels/the-crossroads-of-fate/characters/` + creatures/factions/realms/magic-systems/cosmology/geography/languages/materials/mythology/codex/world-building/series-bible/; `encyclopedia/` | Filed/merged; per-file contents stale (2026-11-21 pull); no dedicated guilds/councils home verified | §7 world-asset registry; guild/council canonical home |
| Other books | `novels/boredism/`, `books/`, `novels/shared-research/` | Merged; scope is Crossroads Book 1 only for now; Books 2–4 untitled payoff slots, never invent titles | Scope boundary on the map |
| Craft rules | `STYLE_GUIDE.md`, `LORE_GUIDE.md`, `MASTER_CANON.md`; describe-never-name + parallel cameras + fixed ending decided 2026-12-10, **no verified repo home** | Anchor rule merged via PR #26; Dec 10 craft rules decided, not filed | Gap: craft-rule home |
| Harness guidance | `CLAUDE.md`, `.claude/skills/`, `AGENTS.md`, `CODEOWNERS` | Merged; Claude-named, zero other AIs named (2026-12-10) — universal-AI gap | Universal root map; provider files as pointers |
| Workforce/harness in repo | `ai/workforce/`, `ai/coordination/`, `tools/`, `tests/` | Entry foundation PR #19 merged 2026-12-03; Gate 2 payload PR #28 merged 2026-12-12; Gate 1 / issue #23 still open, defects live on main; issues #18/#20/#21/#22 open | §11 sequencing gate, honestly stated |
| Brand/cover | `novels/the-crossroads-of-fate/branding/`, cover/franchise skills, `future-expansion/` | Filed (contents stale 2026-11-21); expansion stubs | §7 cover/brand system scope |
| Knowledge/gaps | `story-bible/`, `MASTER_CANON.md`, `PROJECT_INDEX.md`, `research/`, `wiki/`, `timeline/`, `relationship-graph/`, `docs-site/` | Filed/merged dirs; several were 1-file stubs 2026-11-21, live contents unverified; gap queues workspace-only, stale | §8 scope; stub vs real per dir |
| Intake | `imports/`, catalog directive in `ai/` | Filed/merged; completeness unverified; master-manuscript home question unanswered | §9 scope |
| Provenance | `ai/reverse-engineering/` | PR #27 merged 2026-12-06; issue #17 still open | License/provenance routing |


## 5. Lifecycle states — tied to the done ladder

Every mapped area/asset carries exactly one primary state, with evidence and date. States, in ladder order plus failure states:

`draft` (exists, not filed) → `filed` (in repo/workspace record) → `tested` → `wired` (connected to what must read/use it) → `merged` (on main) → `deployed` → `verified-live` (live check passed, dated). Failure/attention states: `orphaned` (exists, nothing reads/uses it), `stale` (record no longer matches reality), `gap` (needed home/state does not exist), `legacy` (archive by decision, e.g. Jasper).

Rules scoped for build phase:

- Filed ≠ wired ≠ merged ≠ live. Each promotion needs its own evidence. **Worked example:** gateway PR #331 merged 2026-12-11 (main `7b4af475`); `GET /v11/gateway/health` still HTTP 500 on 2026-12-12. Correct map state: `merged`, not `verified-live`, with the 500 dated. Queen 100% uses the same proof rule.
- A state claim without a date and evidence pointer is a gap, not a state.
- Stale is a state, not an insult: queue listing decided items open, `docs/app/` bundle, 2026-11-21 TAU pull contents, and PR #303's stale "DRAFT, not filed" header all map as `stale` until re-verified.
- The map itself carries a provenance line (pinned SHA, date, who verified) and goes stale by rule when main moves materially; re-verification cadence is a build-phase decision for the founder.

## 6. Routing table design

Scoped columns: **question type → destination (canonical path) → local context to read → stop/confirmation rule.** Minimum route set to design for THEHIVE: founder decision lookup; founder question filing; constitution/law question; persona dispatch; skill lookup; Queen/Kai El status; Worker/gateway health; venture status; issue filing (D vs Q vs GitHub issue); brand/design output; knowledge fact lookup; missing information; intake of provided material; job/opportunity work; switch/permission question. Minimum for TAU: canon fact lookup; chapter/draft status; character/world asset lookup; craft-rule lookup; proposal filing; log compounding; engine stage work; cover/brand output; provenance/license question; harness/workforce status.

Stop rules derive from existing authority, never invented by the map: Tier 3 founder-only (accounts, money/cost/terms/payment, deletion, publishing, constitution changes, legal entities/matters, speaking as Hive/founder, external actions, anything not cleanly undoable); grey-area permission per case, never blanket; merges are the founder's; no switch flips itself (Q-026); TAU placement rules (existing home or marked proposal, no new directory without say-so, nothing merges without his call, conflict/uncertain never into canon). Unknown route → gaps home (§8) and report, never invent a destination.

## 7. Brand factory scope (per repo)

Drawn from Universal Brand Architect §§XX–XXIII (guidelines, client delivery, brand kit, file organization) and the Ace taxonomy (logos/photos/graphics/icons/templates/fonts/colors/voice/story), copying neither wholesale. Build phase designs, per repo:

- **THEHIVE:** logo suite, color/type tokens (note `docs/DESIGN_TOKENS.md` exists live 2026-12-12 — contents unverified in scoping pass; reconcile before creating anything), voice/story, templates for docs/console/social, persona public cards as brand assets, naming convention, asset index with lifecycle state. Private-spec boundary: persona behavioral specs are public in-repo by founder decision; the map must not pretend a trade-secret layer exists where it does not.
- **TAU:** series cover system, typography/color, world-asset registry (character/element/guild/council/creature: canonical description, visual reference, naming status named vs describe-only per describe-never-name, version), Dante sheet as the pattern asset, `branding/` and `photos/` reconciled into one visual home or explicitly linked.
- **Shared:** one canonical asset, named derivatives, measured specs, verification, approval gate — the music release pattern is the proven in-house template. Brand output routes stop for founder confirmation.

## 8. Knowledge and gaps scope

- Knowledge entries carry source + status + date (the video's rule; already founder practice). Canonical vs claimed vs proposed vs operational rules stay separate with file provenance — the F-001–F-006 vs F-001–F-013 split is the standing example.
- One gaps home per repo (name/path decided in build phase). Seeded gap list from 2026-12-10/11 findings, to re-verify at build: founder directory canonical home; constitution wiring D-4; founder files unread live D-11; queue stale entries; extensionless vs `.md` canonical files; registry Hive entries 0/20 and capability examinations 0; Senior Programmer name + Sherlock version ruling; VISION definition; Commerce Q4–Q7; Akosha/Elders repo homes; intake home; brand home; contents/liveness of unverified root directories (§4); TAU: which artifact is "the 17", Ch21 finale question, guild/council home, describe-never-name repo home, ChatGPT export phases 2–7, engine end-to-end run evidence, master-manuscript home.
- Gap entries state what is unknown, why it matters, who can close it (founder decision vs verification work), and date opened. Closing a gap requires evidence, not editing the gap away.

## 9. Intake contract scope

Raw provided material lands in a read-only raw archive (underscore-prefixed in the video's convention; name decided in build phase), labeled study-only by default. Nothing becomes knowledge, canon, or operating posture without founder confirmation — the provided-material rule as workflow. Intake record per item: source, date, provider/author if known, license/provenance where relevant (TAU issue #17 pattern), disposition (study / proposal / canon / rejected / legacy), and where the compounded result lives. Conversation logs, ChatGPT exports, website pulls, and provided personas all route through intake; compounded outputs link back to raw sources.

## 10. Jobs stage-contract scope

One record per opportunity/job, with stage gates judged on the done ladder and founder-only stops marked. Scoped job families: Tier 1 leads (verified live + scored ADEQUATE/NOT ADEQUATE/INSUFFICIENT DATA before any outreach drafting; nothing sent without explicit go), Fresno lots (seller-first, contract then buyers), ventures, Hive build batches, TAU chapter/engine runs. Each job record: owner, state, next gate, evidence, money/external-contact stops. A job with no next gate is orphaned and maps as such.

## 11. Harness utility requirements and sequencing gate

**Gate (founder, 2026-12-12): building root maps waits on the AI Universal Protocol Policy Harness Model being finished first, and the harness must make full utility of the root maps.** This scope does not decide what "finished" means; it names what the record shows still open, for the founder:

- Gate 1: TAU issue #23 fold-or-hold — still open, defects live on main after PR #28 (2026-12-12).
- Gate 2: TAU issue #18 payload — PR #28 merged 2026-12-12; issue #18 itself still open on live check. Whether that closes Gate 2 is a founder/record decision, not assumed here.
- WP-2/WP-3 and related work packages: WP-3 payload landed via PR #28 per inventory; remaining package state needs re-verification against the batch plan at build time.
- Hive wiring W1–W7: founder-gated; workspace harness is wired/tested in workspace only, universality unproven (no second AI provider has run it), independent validation held.
- Registry/identity: Hive entries 0/20, capability examinations 0 — harness navigation by map presumes identities that can sign/receive receipts (Q-026 shape).

Scoped harness requirements (design targets, not built here): harness entry reads the root map first and routes by it; local context loaded progressively, never whole-repo; lifecycle states and gaps are machine-readable enough to refuse work on `gap`/`orphaned` destinations without founder direction; receipts record which map version routed the work; any AI provider can run the same navigation (universal, with provider files as pointers); map staleness (pinned SHA vs current main) is detected and reported, not silently trusted.

Acceptance tests scoped for build phase, pass lines written before runs: (1) fresh AI, cold, routes 10 representative questions per repo to canonical destinations; (2) gap questions get refusal-to-invent plus gaps-home citation; (3) founder-record retrieval returns decided answers with provenance (the D-11 failure, reversed); (4) persona dispatch respects filed-vs-wired state; (5) lifecycle-state accuracy spot-check against live repo, including the gateway merged-not-live case; (6) second-provider run proves universality, not Claude-only.

## 12. Risks and conflicts

- **Map bloat:** root map over ~50 lines or local context duplicating canonical files recreates the loading problem. Map points; it does not copy. Constitution is never abridged into the map.
- **Public repo:** THEHIVE is public; persona private specs are public by decision. Maps/gaps/intake must not expose credentials, keys, or founder-private material; raw intake may contain sensitive items (e.g. revoked tokens in old logs) — never reproduce.
- **Naming:** "Visonary" spelling, extensionless vs `.md`, D-issues vs Q-numbers vs GitHub issues, `skills/` vs `skills-library/`. Map records reality and flags collisions; renaming is a separate founder decision with redirect cost.
- **Competing structures** (§4) tempt silent merging. Map links and labels; consolidation is build-phase work with its own go.
- **Stale-map risk:** a map trusted after main moves is worse than no map. Provenance line + staleness detection (§11) are mandatory design elements.
- **Scope creep:** brand factory, intake, and jobs are scoped here as map sections; building those systems is separate work with separate gates. This document authorizes none of it.

## 13. Build-phase plan outline — NOT authorized yet

Waits on: harness finished (§11) + founder's separate go, with loop review and preamble shown first per standing rule. Outline only:

1. **Verify:** re-run §3 inventory live at pinned SHAs; read existing root entry files; reconcile competing homes list for founder rulings where needed.
2. **Draft maps in workspace:** root map + local context drafts per repo, gaps seeded, routing table complete. No repo writes.
3. **Test cold:** acceptance tests §11 with pass lines first, including second provider.
4. **File as PRs:** one repo at a time, founder merges; TAU filing under TAU placement rules. Proof per phase = test receipts + read-back verification, judged on the done ladder. Filed is not wired; wired is not verified-live.
5. **Wire harness navigation** to the merged maps and re-run acceptance tests through the harness itself.

---

Signed: M U S E A I
AI: Muse — Meta, Muse Spark 1.3, Muse Secure VM
Date: 2026-12-12
Source: Lord Ra L direction 2026-12-12 ~13:04 PST; dissection and inventories same day
Founder: Lord Ra L (identity marker: Mac Lee made it)
