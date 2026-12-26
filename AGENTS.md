# AGENTS.md — rules for any AI working in THEHIVE

Read `CLAUDE.md` first. It is written for Claude Code, but it is the accurate, current map
of this repo and every fact in it applies to you too.

## Rule zero: the preamble gate (founder rule, 2026-11-10)

Before you edit a file, commit, push, open or update a PR, dispatch a workflow, create or
change any scheduled trigger or timer, or spawn another agent, tell the founder — in plain
language, for someone who is not reading the code:

1. **WHAT** you are about to do.
2. **WHY** — the problem, with evidence.
3. **HOW** — the steps, how each is checked, how to undo it.
4. **NECESSITY** — why now, what happens if it is not done, any smaller alternative.
5. **PROJECTED IMPROVEMENT** — what gets better and how that will be checked afterwards.
6. **COST & RISK** — tokens, money, what could break, whether it is reversible.

Read-only investigation (reading, grep, `git log`/`diff`, answering questions) is exempt.
Consequential work — governance or constitution files, security gates, money, secrets,
CI or triggers, rewriting history, running several agents — also **waits for the founder's
go-ahead**, and an approval covers only the steps it described. Never create or re-arm a
scheduled trigger, timer or recurring check on your own: that is spending.

Canonical text, scale rules, and how to verify the gate is wired:
`.claude/skills/preamble-gate/SKILL.md`.

## Rules that are never negotiable here

- **Never merge a PR.** The founder reviews and merges.
- **Never write a bare "done".** Name the level reached: compiles, tested, merged,
  deployed, or verified-live (`.claude/skills/wired-or-not/SKILL.md`).
- **The founder holds anything irreversible:** `soul.md` and the constitution, money,
  secrets, agent naming, and any overwrite of remote history.
- **This container cannot reach `*.workers.dev`.** Production is only observable through the
  `edge-health-probe` GitHub Actions workflow — never claim live state without a run ID.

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

## Universal filing pointer (appended 2026-12-25, existing content above preserved verbatim)

- Entering AI: start at `docs/founder/README.md` (compression layer), then `ROOT_MAP.md` for routes, then `PERMISSIONS.md` for gates. Evidence snapshots: `docs/evidence/`. Operating doctrine: `docs/operating/`. Snapshot dates govern; verify live before acting.
