# Hive Entry Protocol (W2)

**Version:** 1.0-staging · **Date:** 2026-12-12 · **Main tip at staging:** `0700ee8ed896421fe8743db83e91097d931ff246`
**Status:** staged, not merged. Link from README/agent instructions is a separate, founder-approved edit (not in this staging).
**Design source:** DESIGN.md §17 M1/M12 + §18 W2 — TAU's 9-step shape, Hive front door.
TAU step shape recovered from `ai/workforce/UNIVERSAL_ENTRY_PROTOCOL.md` (staging copy in
tau-placement-workforce18): governing instructions → identify → inventory → capability →
recover → select → execute → capture → close out.

Every new session — any AI provider the founder utilizes, never one vendor only — enters
through these nine steps, in order. A passive pointer is not initiation (M12): the operator
starts every session at the README. Honest limit: no file can force an unrelated AI product
to read it.

## The nine steps (Hive shape)

1. **Read governing instructions, in order.** Hive README / operator charter → the Hive audit
   record → **the founder queue / open questions before other work** (the founder's
   open-issues-first rule, transferred verbatim, M1) → `PERMISSIONS.md` (tiers; grey-area
   permission is per case, never blanket) → this protocol → `docs/PLATFORM_REGISTRY.md` →
   `docs/CAPABILITY_ASSESSMENT.md`. Constitution (`soul.md`, F-001–F-006) is authority;
   nothing in entry overrides it.
2. **Identify the session.** Name platform, provider, product, model/version, runtime as far
   as actually known; label the rest Unknown (Muse identity UNRESOLVED in the platform
   registry until D-H4 is answered). Check `harness/agent_registry.json`: is there an entry
   for this agent, is it CURRENT or STALE, what is its recorded reach? No entry or STALE =
   dispatch-refused for registry-governed work until cured; never invent an entry.
3. **Inventory actual tools and permissions.** What this session can really call, read, and
   write — observed, not assumed from provider docs. Name unavailable tools as Unavailable
   with the blocker. Credentials are never stored in or passed through repo files.
4. **Capability check.** Consult `docs/capability-ledger.json`. No recorded assessment =
   "Not yet tested by this harness"; route by the preference order (session-demonstrated →
   independently-validated → work history → provider-documented lead → unverified self-claim,
   low-risk only), never by brand.
5. **Recover shared state.** Read `docs/WORKING_STATE.md`, the current ledger, and the latest
   checkpoint. Verify each recovered claim against live state; mark recovered / missing /
   inaccessible / superseded / conflicting. Resume from the first unresolved action without
   duplicating completed work. A checkpoint that fails `recover` does not count.
6. **Select or request an assignment.** From the founder queue / open issues first, then the
   ledger. One owner per assignment; a second registration on owned work is refused.
   Founder-gated work (money, deletion, publishing, constitution, accounts, speaking as the
   Hive/founder, switches, anything not cleanly undoable) stops here for the founder's yes.
7. **Execute and collaborate.** Inside recorded reach and permission tier; every dispatch
   passes the refuse check. Receipt required for registry-governed work: what was done, with
   what evidence, verifiable by someone else. Fail closed on missing entry, stale status,
   reach outside the recorded prefixes, or missing receipt.
8. **Capture learning.** Record discoveries, corrections, and detected gaps with source and
   date; file gaps as issues/proposals at the right authority level (M7 shape — no W step;
   see HIVE_WIRING_W1_W7.md). Update registries only with dated evidence.
9. **Close out.** Leave a checkpoint that passes `recover`, update the ledger item to
   CLOSED (with evidence) / OWNED / PARKED (named), and refresh `docs/WORKING_STATE.md`
   if this session merged or changed state (owner question D-H7 parked — see WORKING_STATE.md).
   **Signature step: PARKED.** W7 (universal signature policy for the Hive) is a separate
   founder decision, D-H1, not bundled into W1–W6 and **not enforced** by this protocol.
   Until D-H1 is decided, signing work is good practice where already customary, but an
   unsigned closeout is not incomplete under this protocol.

## Failure and partial access

If a step cannot be completed (file inaccessible, tool unavailable, identity unknown), name
the gap, label it (Unknown / Unavailable), and continue only where the remaining steps do not
depend on it. Never fill a gap with a guess, and never claim a step done without evidence.
