# THEHIVE Root Map — navigation for any AI provider

Provenance: pinned_sha `1699e7655f5b3b790447f03a8d987efb971de0b3` (main, merge PR #335), re-pinned 2026-12-25 for routes addendum; lifecycle claims otherwise Dec 12 snapshot, verify live, open PRs none at re-pin. Machine twin: `root-map.json` v0.1.0 (41 routes, 21 gaps) — route by it, read this for judgment. Held to ~50 lines by a dense routing table carrying lifecycle + stops per area; depth lives at destinations, never copied here. Constitution is never abridged into this map.

Lifecycle legend: `draft`→`filed`→`tested`→`wired`→`merged`→`deployed`→`verified-live` (done ladder: compiles→tested→wired→merged→deployed→verified-live); failure states `orphaned` (nothing reads it), `stale` (record ≠ reality), `gap` (home/state does not exist), `legacy` (archive by decision). Filed≠wired≠merged≠live; a state without date+evidence is a gap. Harness refuses `gap`/`orphaned` routes without founder direction, and `founder-only` stops always.

## Routing — question type → destination → local context → stop

| Question | Destination | Read / know | State · stop |
|---|---|---|---|
| Constitution / law | `soul.md` | Canonical F-001–F-006 only; `docs/GOVERNANCE.md` F-001–F-013 is NOT canonical (F-012 collision); overwrite trap armed/doubled (D-1, issue #302, Q-017 trap) | merged · none; amend = founder-only |
| Charter / DNA / entry | `docs/OPERATOR_CHARTER.md` | v0.5, §§45–88 missing; `FABLE_DNA.md`, `THE_CODEX.md`, `AGENTS.md`, `CLAUDE.md`, `README.md` — provider files are pointers (universal-AI, 2026-11-15) | merged · none |
| Permissions / switch state | `PERMISSIONS.md` / `SWITCHBOARD.md` | Tier 1/2/3, amending = Tier 3; Queen brain-write only switch on, switch 9 off until Queen 100% + separate yes, no switch flips itself (Q-026) | merged/stale · flip = founder-only |
| Founder decision lookup | `docs/FOUNDER_ANSWERED` | Also `.md` variant — canonical undecided; D1 `founder_decisions` (63) read by no code; record 302 behind Access | stale · none |
| Founder question / issue filing | `docs/FOUNDER_QUEUE.md` | Also extensionless variant; stale (decided Q-022/Q-026 listed open — check answered first, never re-ask); three systems: GitHub issues (27 open, D-#302–#332), Q-numbers, workspace drafts (D-27 unfiled); queue items are not auto-issues | stale · none |
| Visionary logs / founder material | `Project_file/Founders Visonary Folder/Visionary-Conversation-logs/` | "Visonary" spelling is literal; no single founder directory — candidates `Project_file/FOUNDERS_VENTURES/`, `FOUNDERS_VISONARY_PLAN/`, `docs/founder/`, `docs/FOUNDERS_VISION.md`; founder files unread live (D-11) | merged / gap · none |
| Persona dispatch | `PERSONAS/README.md` | Council 8 + LegalTeam 7 filed 2026-12-10 (`fffdf5d2`, 32 files), NOT wired — L6 0/17; VISION provisional, VISION/JARVIS question-only; Senior Programmer/Sherlock workspace-only | filed · none |
| Skill lookup | `skills/` | Competing `skills-library/`; 15 dirs filed PR #304, canonical-home/universalization undecided; filed ≠ live posture | filed · none |
| Harness / entry protocol / platform registry / capability / working state / checkpoint / workforce ops | `harness/` (+ `ROOT_MAP.md`, `docs/capability-ledger.json`) | Entry protocol = front door (this map + `root-map.json` + `PERMISSIONS.md` stops); platforms vs roles two registries, evidence label per entry, capability exams 0 (no evidence = unknown/refuse); checkpoint broken/overwrite refuses, stale entries dispatch-refuse; wiring build proposed in wiring PR, NOT merged/deployed/verified-live; W7/W5/W6 parked | draft · merge/deploy/switch founder-only |
| Docs lookup | `docs/` | ~70 files + subdirs; `docs/app/` stale-bundle risk; canonical doc per topic unverified | merged · none |
| Queen Nanuet status | `.queen/` | Contents unverified; NOT 100% by proof rule (live check only); gateway-first decided 2026-12-10; QB-8 flip + one directive pending | stale · none |
| Kai El status | `docs/AGENT_REGISTRY.md` | No Hive registry entry, cannot sign Hive-side; founder-placeholder ≠ founder; 0/71 doing decided job live, 7 autonomy stages OFF; gateway wiring queued after gateway proven live | orphaned · none |
| Akosha / Elders | `docs/AGENT_REGISTRY.md` | Akosha, Ma'at/Solomon veto, Thoth, Sekhmet, Ptah, Horus, Archon — zero registry mentions, no verified repo homes | gap · none |
| Worker / gateway health | `worker/` | Live system of record; gateway PR #331 merged 2026-12-11, health HTTP 500 2026-12-12 — merged, NOT verified-live; only Workers AI answering, other keys expired; D1 token expired 2026-12-06 (founder dashboard renewal); console `docs/gateway-console.html` rewired, live unverified; keys never in browser | merged · none |
| Frontend / UI | `frontend/` | Competing `ui/`, `canvases/`, `docs/app/`; canonical unverified; F0–F9, gateway tab F5 | stale · none |
| Backend / automaton / colony | `backend/` | `automaton/`, `colony_sdk/`, `docker/` unverified; Worker overlap unresolved; Jasper v7 legacy (Q-028, PR #255) — never live backend, never NAR2 | stale/legacy · none |
| Ventures / jobs | `docs/ventures/` | Also `Project_file/FOUNDERS_VENTURES/`, Worker endpoints; partially wired, canonical list undecided; Tier 1: verify+score ADEQUATE before drafting, nothing sent without go; lots seller-first | stale · founder-only (money/contact) |
| Registry / identity | `docs/REGISTRY-UNIVERSAL-EXTENSION-2026-12-10.md` | Design merged PR #303; entries proposed in wiring PR (not merged), capability exams 0, stale dispatch-refuse; competing `docs/AGENT_REGISTRY.md`, `SPORE_ROSTER.md`; one registry, two homes (Q-026) | draft · none |
| Brand / design output | `canvases/` | No canonical brand home/kit; `docs/DESIGN_TOKENS.md` exists, contents unverified — reconcile before creating; persona cards are brand assets, specs public by decision | stale · publish = founder-only |
| Knowledge fact lookup | `memory/` | Competing `memory-base/`, `.queen/`, D1, workspace audits; source+status+date required; canonical/claimed/proposed/operational stay separate | stale · none |
| Founder compression layer | `docs/founder/README.md` | Navigational summary, snapshot 2026-12-25, cited; source governs on disagreement; local-record flags = not yet repo-sourced | filed · none |
| Evidence snapshots | `docs/evidence/2026-12-25/` | Navigation audit + autonomy-90, immutable, non-governing; percentages estimates | filed · none |
| Operating doctrine (any provider) | `docs/operating/` | Absorption v2, world-scan + register, capability registry snapshot, examination protocol, communication proposal | filed · adoption per file header |
| Build/do/orchestrate routing + needs-spec | `docs/founder/ROUTES-ADDENDUM-2026-12-25.md` | WHAT/HOW/WHERE/WHERE-NOT; anti-flop brief standard (proposal) | filed · none |
| Missing information | `ROOT_MAP.md` gaps | Unknown stays unknown — cite the gap, never invent a destination/home | draft · none |
| Intake of provided material | `Project_file/` | No verified intake path; study-only by default, never canon/posture without founder confirmation; absorption never ran live | gap · none |
| Jobs / automation | `scripts/` | `.github/`, `monitoring/`, `sandbox/`, `sandbox-ops/`, `tests/` liveness unverified; `pages.yml` removed PR #306; no next gate = orphaned | stale · none |
| Provider dirs | `.claude/` | `.grok/`, `.mistral/`, `.archive/` unverified; universal-AI check per dir open | stale · none |
| Money / accounts / publishing / merge / deploy | `PERMISSIONS.md` / `AGENTS.md` | Tier 3 founder-only; grey area per case, never blanket; never merge a PR — founder merges; name the done-ladder level reached | merged · founder-only |

## Brand, knowledge/gaps, intake, jobs — sections, not systems

- **Brand:** scoped only (logo/tokens/voice/templates, one canonical asset + named derivatives); no brand factory built, no new directory. Reconcile `docs/DESIGN_TOKENS.md` + `canvases/`/`ui/` first; brand publishing stops for founder confirmation.
- **Knowledge/gaps:** one gaps home is this map's gap list + `root-map.json` gaps until founder picks a home; closing a gap needs evidence, not editing it away. Seeded gaps below.
- **Intake:** contract scoped (raw archive, source/date/license/disposition, compounded output links back); no intake home built — route provided material as study-only and report the gap.
- **Jobs:** stage contracts scoped (owner, state, next gate, evidence, money/contact stops) for Tier 1 leads, Fresno lots, ventures, Hive batches; no jobs system built here.

## Gaps (21 in `root-map.json`; headline set)

Founder-directory canonical home; constitution wiring D-4 + trap issue #302; founder files unread D-11; queue/answered extensionless-vs-`.md` canonical + stale entries; registry entries proposed in wiring PR, exams 0, stale dispatch-refuse, Kai cannot sign until merged/proven; gateway merged-not-live (health 500) + D1 token expired 2026-12-06; Kai 0/71, stages OFF; personas L6 0/17, Senior Programmer name, Sherlock version, VISION definition, Commerce Q4–Q7; Charter §§45–88; Akosha/Elders homes; skills canonical home; wiring build in PR not merged/deployed/live, W7/W5/W6 parked; frontend canonical surface; backend liveness; venture canonical list; brand home; intake home; automation liveness; provider-dir universal check; 74-entry root clutter (loose reports); Queen 100% proof + QB-8.

## Refresh / stale rule and founder-only stops

This map is pinned to the SHA above. When main moves materially, treat lifecycle claims as `stale` until re-verified live, then re-pin SHA+date in a reviewed change — never silently trust or silently edit. Refresh = re-run root listing (every root entry mapped or gapped), re-check gateway/Queen/Kai live, re-check queue vs answered. Founder-only, always: constitution, money/accounts/terms, deletion, publishing, legal, speaking as Hive/founder, external actions, switch flips, merges/deploys, anything not cleanly undoable. Unknown route → gaps + report.
