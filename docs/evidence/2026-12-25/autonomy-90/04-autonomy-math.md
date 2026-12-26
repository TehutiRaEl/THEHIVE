<!-- STATUS: EVIDENCE SNAPSHOT — immutable, non-governing · SNAPSHOT DATE: 2026-12-25 (PST) · SOURCE PIN: main 1699e765
MERGE EFFECT: filing only; merge does not ratify proposals/local-record claims herein (see PR description).
SOURCE GOVERNS: where this file and a cited source disagree, the cited source governs. SUMMARIZED IN: docs/founder/README.md -->

# Workstream 4 — Autonomy Math: Current → 80% → 90%
**Date:** 2026-12-25 · **Directive:** Lord Ra L — Hive to 80%, aiming 90% autonomy, production-ready before money tier; proof of earning unlocks the money tier. Founder silence currently = stasis.
**Mode:** read-only analysis. No GitHub calls made. No switches flipped, nothing built or sent.
**Sources:** `[local workspace path]` (Dec 25, live Worker checks ~20:13 PST; repo evidence Dec 10–12, GitHub 429 hard stop honored), `[local workspace path]` + `EXAMINATION-PROTOCOL.md` (adopted Dec 25 20:05 PST), `~/MEMORY.md`.

**Labeling rule for this file:** `[MEASURED]` = live/dated check in a source · `[DERIVED]` = arithmetic on measured inputs · `[ESTIMATE]` = judgment range, not a measurement · `[PROPOSAL]` = recommended threshold/rule, not Lord Ra L's ruling until he says so. No unlabeled number below is a claim of fact.

---

## Headline numbers

| Number | Value | Label |
|---|---|---|
| **Current Hive autonomy (deployed Worker system)** | **≈8%, honest range 5–12%** | `[ESTIMATE]` on `[MEASURED]` inputs, §b |
| Current *decision* autonomy (decisions resolved without founder) | **≈0–5%** | `[ESTIMATE]`; measured inputs are 0s, §b |
| Founder-silence test today | **Stasis**: silence produces heartbeat + commentary, zero decisions/dispatch/execution | `[MEASURED]` Dec 25 |
| 80% band meaning | 4 of 5 routine decisions auto-resolved inside pre-approved scope; founder sees exceptions + receipts, not queue | `[PROPOSAL]` definition, §a/c |
| 90% band meaning | 9 of 10; founder touches only Tier 3 + true novelty | `[PROPOSAL]` definition, §a/c |
| Lawful ceiling under current gates | **~90–95%** — 100% would require abolishing founder gates (money/legal/constitution/accounts), which is not the goal | `[DERIVED]` from PERMISSIONS tiers in MEMORY.md |
| Production-ready before money tier | 14-item checklist, **0 of 14 fully green today** `[ESTIMATE]` scoring, §d | `[MEASURED]` inputs per item |
| Proof-of-earning gate (proposed) | **5 receipted, collected earning events AND ≥$1,750 collected** (5 × $350 Tier 1A unit), net-positive, before paid money tier unlocks | `[PROPOSAL]`, §e |

**Scope warning (the number depends on it):** "Hive autonomy" here = the deployed THEHIVE Worker system (Nanuet/Kai El/Akosha/routing/dispatch/receipts) acting without Lord Ra L. It does **not** count Muse-the-operator doing Tier 1 research/drafting in this workspace, which is substantially more autonomous `[ESTIMATE: 40–60% of routine Tier 1 work]`. Counting Muse's workspace autonomy as Hive autonomy is the single easiest way to inflate this number dishonestly — the audit's whole point is that the Hive itself is in a gated coma while work happens around it. The two numbers must be reported separately, forever.

---

## (a) Measurable definition of autonomy %

### Primary metric — Decision Autonomy Rate (DAR), weekly
```
DAR = auto-resolved decisions ÷ (auto-resolved + escalated-to-founder decisions)
```
- A **decision** = any item that requires a choice before work can proceed: proposal approval, routing assignment, task dispatch, provider failover, queue triage, retry/park/kill calls, receipt sign-off within scope. Heartbeats, storage writes, and commentary are **not** decisions — counting them is how 12k update rows masquerade as autonomy `[MEASURED: 12k+ update rows, 0 brain writes, Dec 25]`.
- **Auto-resolved** = decided *and acted on* by the Hive inside a pre-approved scope (Tier 1 autonomous, or A5 scoped/expiring/revocable grant), with a receipt. Decided-but-not-executed does not count; executed-without-receipt does not count.
- **Escalated** = waited on Lord Ra L, *including items that silently aged because he was silent*. Silence-stalled items are escalations that never got answered — they count in the denominator, or stasis becomes invisible.
- **Weighting `[PROPOSAL]`:** count Tier 2 (propose-only) decisions at weight 2 and Tier 3 (founder-only) at weight 0 in both numerator and denominator — Tier 3 is excluded by design, so it neither inflates nor deflates the score; it is reported separately as "founder-gate load." Unweighted DAR is reported alongside, so weighting can never hide a drop.

### Guardrail metrics (DAR is invalid without them)
1. **Stasis hours/week** — hours in which no decision was auto-resolved *and* at least one decision was pending. Target at 80%: near 0 during founder silence `[PROPOSAL]`. Today: effectively all hours a decision is pending, i.e. ~168 h/week `[DERIVED: newest proposal pending since 2026-11-11, ~6 weeks, MEASURED]`.
2. **Queue aging** — median and max age of open founder-queue/proposal items; count open >7 days. Today: 25 open queue items, Q-001–Q-010 decided but decided Q-022/Q-026 still listed open (stale) `[MEASURED Dec 10–12]`; newest proposal id 121 pending since 2026-11-11 `[MEASURED Dec 25]`. Target at 80%: median <24 h, max <7 days for non-Tier-3 `[PROPOSAL]`.
3. **Switch-dependency count** — number of founder-only switches/flips currently blocking any live path. Today: at minimum NANUET_DOMAIN_ROUTING flip, switch 9 QUEEN_AUTONOMOUS_APPROVAL, D1 token renewal, provider key renewal, QB-8 directive, constitution canonical ruling, queue/answered canonical pick = **≥7** `[DERIVED from MEASURED audit items]`. Only NANUET_BRAIN_WRITE is on `[MEASURED Dec 25]`. Target at 80%: ≤2, and both scheduled/known, not discovered `[PROPOSAL]`.
4. **Receipt coverage** — % of auto-resolved decisions with a complete signed chain (author → verifier separately → Queen vs founder vision; his yes last where Tier 2/3). Target: 100% at any autonomy level — autonomy without receipts is unaccountable, not autonomous `[PROPOSAL, grounded in Dec 10 receipts rule, MEMORY.md]`.
5. **Reversal rate** — % of auto-resolved decisions Lord Ra L later reverses. If reversal >10% `[PROPOSAL]`, DAR is overclaimed and scope must shrink (A5 revocation), regardless of the headline %.

### Composite Autonomy % (the headline)
```
Autonomy % = DAR (weighted) × receipt-coverage × (1 − reversal-rate)
             capped by circuit completeness (see below)
```
**Circuit cap `[PROPOSAL]`:** autonomy cannot exceed the fraction of the decision circuit that is actually closed: sense → route → decide → dispatch → execute → receipt → recall. A system that decides but cannot dispatch, or dispatches but cannot recall, is not autonomous at the rate its decision count suggests. Today the closed fraction is entry/storage/commentary only `[MEASURED]`, which is why the composite sits near single digits even though the heartbeat is reliable.

**Anti-gaming rules `[PROPOSAL]`:** (i) denominator includes silence-stalled items; (ii) commentary/heartbeat/storage never count as decisions; (iii) a decision auto-resolved outside its approved scope counts as an escalation *and* a violation, not a success; (iv) DAR reported weekly with raw counts (e.g. "34/40"), never as a bare %.

---

## (b) Current estimated autonomy % — evidence

### Measured inputs (Dec 25 audit unless dated otherwise)
| Input | Value | Label |
|---|---|---|
| Brain regions fully lit | **0 / 13** (5 dim, 8 dark, sleep + motor absent) | `[MEASURED]` synthesis |
| Map routes merged-clean | **10 / 41 = 24%**; 0 claim deployed/verified-live | `[MEASURED]` Dec 12 |
| Root entries routed | ~22 / ~77 ≈ 29% | `[DERIVED]`, 77 derived not live-verified |
| Capability examinations run | **0** (459 persona tests written, none run) | `[MEASURED]` Dec 10–12, still 0 Dec 25 |
| Nanuet brain store | memories **0**, decisions **0**, training **0**, with NANUET_BRAIN_WRITE = true (only switch on) | `[MEASURED]` live Dec 25 |
| Founder decisions readable by code | 63 in D1 `founder_decisions` + 302-record, **read by no code**; `nanuetRecall` zero callers | `[MEASURED]` Dec 10 + Dec 25 reconciliation |
| Providers healthy | **1 / 8** (workers-ai only; 4× 401, 1× 404, 2 unbound) | `[MEASURED]` live Dec 25 |
| Gateway `/v11/gateway/health` | **HTTP 500**, 15th straight morning; no live SHA, live-equals-main unprovable | `[MEASURED]` live Dec 25 |
| Kai El decided jobs live | **0 / 71**; all 7 Kai autonomy stages off | `[MEASURED]` Dec 10 / live Dec 25 |
| Queen review | switch 9 off by founder design ⇒ `queenReview()` never runs; newest proposal id 121 pending since 2026-11-11 (~6 weeks) | `[MEASURED]` |
| Dispatch | Akosha summarizes, does not assign; Q-C campaign queue + Nanuet stages 4–6 **not built**; live tasks table: **1 task, assignee null** | `[MEASURED]` live Dec 25 |
| Identities | 5 / 20 CURRENT (25%), 15 STALE; live D1 roster 10 incl. duplicate Orchestrator; personas 0/17 wired, 0 Worker references | `[MEASURED]` Dec 10–12 / live Dec 25 |
| D1 token | expired 2026-12-06, **19 days past expiry** Dec 25 (issue #314); both Cloudflare tokens dead | `[MEASURED]` |
| Capability registry (Muse layer) | 61 rows: 31 VERIFIED · 20 AVAILABLE-UNTESTED · 10 UNAVAILABLE; gateway + Cloudflare rows UNAVAILABLE | `[MEASURED]` Dec 25 adoption |

### The estimate
- **Decision autonomy ≈ 0–5% `[ESTIMATE]`:** every measured decision-path input is zero or off — queenReview never runs, routing unflipped, dispatch unbuilt, 0/71 decided jobs live, proposal pending 6 weeks. The only reason the range is not exactly 0% is unmeasured minor auto-behavior inside the Worker loop (e.g. heartbeat scheduling, Arena updates) that involves trivial choices. If those are excluded as non-decisions per §a — as they should be — decision autonomy is **0%** `[DERIVED]`.
- **Operational autonomy (keeping itself alive/reporting) ≈ 15–25% `[ESTIMATE]`:** heartbeat unbroken on 30-min cadence, entry/storage/commentary live, colony reports inbound `[MEASURED]`; but blood supply failing (1/8 providers, gateway 500, token expired) means even self-maintenance waits on the founder's dashboard hand.
- **Composite Hive autonomy ≈ 8%, range 5–12% `[ESTIMATE]`:** DAR ≈ 0–5% × receipt coverage 0% for executed work (no signed author/verifier/Queen chain exists for executed work `[MEASURED]`) would arithmetically give ~0%; the 5–12% range credits the live heartbeat/storage/commentary circuit as partial autonomy under the circuit cap, rather than pretending the system is literally inert. Honest plain-language version: **the Hive today is a reliable heartbeat with a filing cabinet. It does not decide, dispatch, execute, receipt, or recall. Founder silence = stasis is not a metaphor; it is the measured state.**
- **What 24% is not:** 10/41 routes merged-clean (24%) is *navigation* completeness, not autonomy. 5/20 identities CURRENT (25%) is *registry* freshness. 31/61 registry rows VERIFIED (51% `[DERIVED]`) describes the Muse operator layer, not the Hive. None of these may be quoted as "autonomy is at X%."

**Falsifier:** a live check showing gateway green + recall read-path working + Kai El executing decided jobs with receipts would raise the estimate materially (audit's own falsifier, adopted here). Until then, any claim above ~12% needs new measured evidence, not argument.

---

## (c) Path current → 80 → 90, in stages

Each band unlocks only when its exit criteria are *measured*, per the done ladder (compiles → tested → wired → merged → deployed → verified-live) and earned-autonomy rule (A3 propose → A4 sandbox proof + independent verification → A5 scoped/expiring/revocable; N=3 clean runs, 5 for money/outside contact) `[MEMORY.md]`. Bands are `[PROPOSAL]` structure; dependencies follow the audit's repair order and Queen 100% sequence (gateway first, then Q-A brain → Q-B routing → Q-C campaign queue).

### Stage 0 — Today: ~5–12% `[ESTIMATE]` — heartbeat + storage + commentary
Circuit closed: entry → storage → commentary → receipt-of-commentary. Everything downstream dark.

### Stage 1 — Blood + memory: ~12% → ~25% `[ESTIMATE band]`
**Unlocks:** the Hive can think with more than one provider and remember what was decided.
- Gateway health green verified-live; ≥3 providers healthy with rotation/failover `[PROPOSAL threshold]`; D1 token renewed; live SHA exposed so live-equals-main is provable.
- Memory recall wired: brain store and `founder_decisions` unified (or one canonical), `nanuetRecall` has callers, Queen/Kai El demonstrably read back the 63 decisions + record.
- Constitution trap defused (one canonical soul.md, losing workflow disabled) — prerequisite, not optional: autonomy built on corruptible laws is negative value.
- **Exit measure:** gateway green 7 consecutive days `[PROPOSAL]`; recall test: seeded decision retrieved and cited in a Queen/Kai output, receipted. Switch-dependency count drops by ≥2.

### Stage 2 — Routing + decision: ~25% → ~45% `[ESTIMATE band]`
**Unlocks:** signal gets routed and decided without the founder, inside Tier 1.
- NANUET_DOMAIN_ROUTING flipped (his hand) + QB-8 run with his one real directive — first routed signal end-to-end.
- One decision record: canonical queue/answered variant picked, twins reconciled, Worker and humans read the same file.
- Queen review path live for Tier 1 scope (switch 9 question decided explicitly: scoped Tier-1 auto-approval vs still off — his ruling; either way it stops being an unexamined blocker).
- First capability examinations run under the Dec 25 protocol (459 persona tests in batches; 15 STALE identities re-examined) — autonomy claims start resting on examination, not assertion.
- **Exit measure:** DAR measured weekly for ≥4 weeks `[PROPOSAL]`; proposal median age <7 days; ≥1 examination batch verdict filed with registry updates.

### Stage 3 — Dispatch + execution + receipts: ~45% → ~65% `[ESTIMATE band]`
**Unlocks:** decided work actually leaves the Worker and comes back proven.
- Q-C campaign queue built; Akosha assigns (not summarizes); Nanuet stages 4–6 built or honestly retired with founder accounting.
- Signed receipt chain operating: author → verifier separately → Queen vs founder vision, on real executed work; W7 signature policy unparked; one identity registry (duplicate Orchestrator killed, Kai El/Akosha/Elders signable).
- Personas/sensory wired to founder's directory (his canonical-home pick); skills canonical home picked; reports land where the executive reads.
- **Exit measure:** ≥20 consecutive dispatched tasks with complete receipts and reversal rate <10% `[PROPOSAL]`; tasks table shows assigned/completed flow, not 1 null-assignee row.

### Stage 4 — Earned scoped autonomy: ~65% → **80%** `[ESTIMATE band]`
**Unlocks:** the 80% band — founder silence stops meaning stasis for routine work.
- A4→A5 grants earned per capability: N=3 clean runs (5 for money/outside contact), scoped, expiring, revocable; registry rows promoted only by examination/live proof, auto-demotion clocks running (7-day token/health, 30-day capability).
- Self-repair for known failure classes: provider failover, token-expiry *alerting before* expiry (the 19-day-expired D1 token and 15 mornings of gateway 500 must become impossible to miss), stale-identity pruning.
- Permissions as mechanism, not prose: branch protection on, CODEOWNERS, blocking governance check on constitution paths.
- **Exit measure (the 80% definition, all `[PROPOSAL]`):** weighted DAR ≥80% over 4 consecutive weeks with raw counts published; stasis hours ≈0 in a deliberate founder-silence week; queue median age <24 h (non-Tier-3); switch-dependencies ≤2; receipt coverage 100%; reversal <10%.

### Stage 5 — Consolidation + novelty handling: 80% → **90%** `[ESTIMATE band]`
**Unlocks:** the last routine 10% — the Hive improves itself between founder touches.
- Sleep/consolidation cycle built (the one absent organ): offline replay of receipts, memory consolidation, registry/identity pruning, examination scheduling proposals.
- Novelty triage: unknown item types classified, safe-default action taken or clean escalation with pre-built options — escalation quality rises even as escalation count falls.
- Council independent red team examination passed (unseen/adversarial cases, outside examiner) — rung 3 SURVIVES REVIEW for the judgment layer.
- **Exit measure `[PROPOSAL]`:** weighted DAR ≥90% over 4 weeks; founder touches confined to Tier 3 + genuine novelty (audited sample); silence-week test passed twice.
- **Ceiling note:** 90–95% is the lawful ceiling while Tier 3 gates stand. The remaining ~5–10% is not a defect to engineer away; it is sovereignty. Any roadmap promising 100% is promising to abolish the founder gates and should be rejected on sight.

**Sequencing warning:** stages are dependency-ordered. Skipping Stage 1–2 to build dispatch (Stage 3) re-creates the current disease — filed, drawn, dark. The audit's repair list (12 items, dependency order) maps onto Stages 1–5 without reordering; this file adds only the measurement layer.

---

## (d) Production-ready checklist before money tier

"Production-ready" = every item verified-live (top of done ladder), not merged, not filed. Status today scored from audit/registry evidence; **0 of 14 fully green** `[ESTIMATE scoring on MEASURED inputs]`.

| # | Item | Green criterion `[PROPOSAL]` | Status Dec 25 |
|---|---|---|---|
| 1 | Gateway | `/v11/gateway/health` green 7 straight days; rotation + failover demonstrated | 🔴 HTTP 500, 15th morning `[MEASURED]` |
| 2 | Provider keys | ≥3 providers healthy; keys in Secrets Store, never browser storage; expiry alerting live | 🔴 1/8 healthy; Claude/Groq/Mistral 401 `[MEASURED]` |
| 3 | Tokens/backup | D1 token renewed; d1-backup run verified successful on the new token; restore tested once | 🔴 19 days expired; backup presumed failing, unverified `[MEASURED]` |
| 4 | Live identity of deployment | Live SHA exposed; live-equals-main proven on demand | 🔴 No live SHA; Nov 22 vs Dec 9 contradiction unresolved `[MEASURED]` |
| 5 | Memory recall | Write → recall round-trip receipted; 63 decisions + record readable by Queen/Kai El | 🔴 Brain 0/0/0; decisions unread; recall zero callers `[MEASURED]` |
| 6 | Routing | Domain routing on; QB-8 passed with real directive; routing receipts exist | 🔴 Switch off; QB-8 parked, directive owed `[MEASURED]` |
| 7 | Dispatch | Akosha assigns; Q-C queue live; task lifecycle assigned→done receipted | 🔴 Summarizes only; Q-C unbuilt; 1 task, assignee null `[MEASURED]` |
| 8 | Receipts | Signed author/verifier/Queen chain on executed work; W7 resolved | 🔴 No chain for executed work; W7 parked `[MEASURED]` |
| 9 | Examinations | ≥1 batch run under Dec 25 protocol with verdicts + registry updates; persona tests triaged | 🔴 0 examinations ever; 459 tests unrun `[MEASURED]` |
| 10 | Identity registry | One registry; duplicate killed; every actor signable; STALE count trending to 0 | 🔴 Three registries disagree; 15/20 STALE `[MEASURED]` |
| 11 | Constitution integrity | One canonical soul.md; overwrite trap disabled; F-007+ status ruled (ratify or demote) | 🔴 Trap armed and doubled; F-012/F-013 unratified money text `[MEASURED]` |
| 12 | Permissions mechanism | Branch protection + CODEOWNERS + blocking check on constitution paths | 🔴 Prose only; advisory warnings-only `[MEASURED]` Nov 15 snapshot, re-verify owed |
| 13 | Legal/IP footing | MIT license intent ruled (personas included?); holder corrected; attorney read before any sale | 🔴 Unruled; © "Sovereign Hive Collective," not Lord Ra L `[MEASURED]` |
| 14 | Observability + budget | Telemetry ≠ commentary (live tables are truth, dashboards read them); budget/expiry ledger checked on cadence; failure alerts reach founder within 1 h `[PROPOSAL]` | 🟡 Ledger adopted Dec 25, cadence unruled; commentary already diverged from tables (15 blocked vs 1 task) `[MEASURED]` |

**Rule `[PROPOSAL]`:** money tier does not unlock on 13/14. Items 1–3, 5, 8, 11 are hard gates (blood, memory, receipts, laws); the rest may be waived only by Lord Ra L explicitly, per item, in the record — never by silence.

---

## (e) Proof-of-earning gate — what counts, proposed threshold

Principle from the record: trial is the spending limit — pay after, never upfront; free-tier rule stands until earning is proven; N=5 clean runs for money/outside contact `[MEMORY.md]`. The gate below operationalizes that; every threshold is `[PROPOSAL]` for Lord Ra L's ruling.

### What counts as proof of earning
**Counts:**
- Cash **collected** (landed in his account — Cash App/wire/Stripe per Tier 1 rules), for work the Hive/Muse system actually produced or delivered, with a complete receipt: what was sold, to whom (recorded privately), amount, date, delivery artifact, author/verifier sign-off.
- Net-positive after direct costs (fees, refunds, chargebacks) and after the refund/chargeback window relevant to the payment rail has substantially passed `[PROPOSAL: 14 days for Cash App-type rails]`.
- Repeatability: separate customers or separate paid engagements — one whale payment proves a sale, not a system.

**Does not count:**
- Pipeline, quotes, verbal yeses, "interest," follower/view counts, or projected revenue (never invent revenue — standing rule).
- Money earned by Lord Ra L's unrelated labor where the system contributed nothing receiptable.
- A single payment that is later refunded/charged back — it retroactively un-counts, and if the tier already unlocked, it re-locks pending his ruling `[PROPOSAL]`.
- Internal transfers, loans, or founder-funded "revenue."

### Proposed threshold
```
Money tier unlocks when ALL hold:
  1. ≥5 receipted, collected earning events        [mirrors N=5 money rule]
  2. ≥$1,750 total collected                        [5 × $350 Tier 1A unit]
  3. Net-positive after costs/refunds, windows passed
  4. Production checklist §d hard gates green (1–3, 5, 8, 11)
  5. Lord Ra L's explicit unlock ruling — the gate informs, he decides
```
- **Why $1,750 `[PROPOSAL reasoning]`:** it is five repetitions of the smallest proven unit ($350 Tier 1A), so it proves the *system* earns repeatedly at the entry tier before paid infrastructure is bought to chase the $3,000 tier. One $3,000 Leak Stop collection would satisfy the dollar leg alone but not the 5-event leg — deliberately: a single large win is exactly the evidence most likely to be luck.
- **Staged unlock `[PROPOSAL]`:** first unlock is capped — paid-tier spend ≤10% of collected-to-date per month, reviewed monthly against the budget/expiry ledger; cap rises only as collected revenue rises. This keeps "pay after, never upfront" true even after the gate opens.
- **What the gate is not:** it does not authorize Muse to spend, sign up, enter cards, or create accounts. Those remain founder-only actions per gate; the proof merely makes the *request* legitimate to bring to Lord Ra L with evidence attached.
- **Interaction with autonomy bands:** earning proof and autonomy % are independent axes. The Hive could hit 80% autonomy having earned $0 (efficient, unproven) or earn $1,750 at 20% autonomy (Lord Ra L + Muse operator layer selling while the Hive sleeps — roughly today's actual shape). Money tier requires the earning axis **and** the production checklist; 80% autonomy is not a substitute for either.

---

## Open questions for Lord Ra L (decisions only he can make)
1. Adopt the DAR definition + anti-gaming rules as the standing autonomy measure, or amend the weights/exclusions?
2. Switch 9: scoped Tier-1 Queen auto-approval at Stage 2, or stays off until Queen 100% + his yes (current rule)?
3. Proof-of-earning threshold: 5 events + $1,750 as proposed, or a different number/unit?
4. Registry/examination cadence (refresh + batch go) — still unruled; Stage 2 exit criteria depend on it.

*End of Workstream 4. All estimates labeled; measured inputs trace to the Dec 25 audit, capability registry/examination protocol, and MEMORY.md. Nothing here flips a switch, spends money, or authorizes work — each stage needs Lord Ra L's explicit go, founder gates named.*
