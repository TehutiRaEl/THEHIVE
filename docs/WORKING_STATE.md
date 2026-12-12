# Hive Working State (W6)

**Version:** 1.0-staging · **Date:** 2026-12-12 · **Main tip at staging:** `0700ee8ed896421fe8743db83e91097d931ff246`
**Status:** staged shape, not merged, not verified-live. This file is the single durable
handoff record (DESIGN.md §17 M5 + §18 W6, TAU `WORKING_STATE.md` shape); it is **fed by**
three sources and replaces none of them:

- **Ledger** — item-level CLOSED / OWNED / PARKED truth (every item registered before work).
- **Brain** — the D1 decision log (founder decisions; read path and its limits named below).
- **Batch** — Queen batch evidence ledgers (done ladder, tier gates).

Where this file and a source disagree, the source wins and this file is corrected — staleness
is named, never silently carried (the TAU staleness that bit within minutes must not be
re-imported, M5).

## Purpose

One place a new session (any provider) recovers: what the Hive is doing, what is proven,
what is parked and why, and the first unresolved action — without duplicating completed work.
Entry sequence: `docs/ENTRY_PROTOCOL.md` step 5.

## Operating truth (as of 2026-12-12 staging; re-verify live before acting)

- Live main verified at staging: `0700ee8e…` (#334 merged; #333 merged `2af43fa4`; open PRs none at ledger time).
- Gateway health live: **HTTP 500 — merged is not verified-live.** Queen 100% is not claimed;
  gateway-live-first order stands (founder ruling 2026-12-10).
- Agent registry computed 2026-12-12: **5 CURRENT / 15 STALE** of 20
  (`harness/agent_registry.json`); STALE entries are dispatch-refused until cured.
- Platform registry: six platforms, all "Not yet tested by this harness"
  (`docs/PLATFORM_REGISTRY.md`); capability ledger empty (`docs/capability-ledger.json`).
- Founder go 2026-12-12 ("Proceed with hive wiring beyond navigation") excepts build + PR
  from the behind-Queen-100% sequence — **not** merge, deploy, switch, key, money, or
  constitution changes, which remain founder-gated.

## Current coordination records

| Record | Feeds from | State |
|---|---|---|
| Ledger items | harness ledger | CLOSED with evidence / OWNED / PARKED named; no item silently dropped |
| Founder decisions | brain (D1) | Decisions recorded; known gap: decision table read path has been a named defect — verify before citing a decision as live |
| Batch evidence | Queen batches | Done ladder per item: compiles → tested → wired → merged → deployed → verified-live |
| Checkpoints | session checkpoints | Must pass `recover` before counting; always `partial`, never self-certifying |
| Registries | agent + platform | Dated, evidence-labeled; reach PROPOSED until founder merge records it |

## Agreed architecture (coordination layer)

- Two-layer routing: domain router answers "what kind of work is this?"; capability
  preference order answers "which mind has demonstrated it can do it?" (M4/W6).
- Handoffs go through checkpoints + brain rows; a handoff whose checkpoint fails validation
  is `blocked`, not complete. Council deliberates, Kai El dispatches, Queen governs; every
  dispatch passes the refuse check.
- **Tendon gap — named, not closed:** the agent-to-swarm protocol ("tendon") is not shipped.
  This wiring does not claim to close it (W6).
- **QB-8 — parked:** live proof needs a real founder directive routed live + the routing
  switch flipped by the founder. Coordination is proven on a real directive, not a fixture;
  until then W6's proof is owed, not met.

## Post-merge refresh — owner question PARKED (D-H7)

After any merge, WORKING_STATE.md and any checkpoint naming the merged work must be refreshed
(the W0 step TAU lacked). **Whose job — the merger, or the next session — is founder decision
D-H7, parked.** Until decided: whoever notices staleness names it in the ledger; no session
claims this file current without a dated live check.

## Session closeout requirement

Checkpoint (recover-passing) + ledger item CLOSED/OWNED/PARKED + this file refreshed if state
changed. Signature step parked under W7/D-H1 — not enforced (see ENTRY_PROTOCOL.md step 9).

## Immediate next actions (staging-time; verify before acting)

1. Founder review/merge decision on the wiring PR (merge = recording reach + registries).
2. First continuity benchmark under CAPABILITY_ASSESSMENT.md (coordinator fills the ledger).
3. Parked founder decisions: D-H1 signature, D-H7 refresh owner, QB-8 directive + switch,
   W5 hosting/runtime. Each is one decidable question; none is bundled into another's go.
