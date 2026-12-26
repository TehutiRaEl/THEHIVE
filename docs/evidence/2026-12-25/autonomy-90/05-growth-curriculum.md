<!-- STATUS: EVIDENCE SNAPSHOT — immutable, non-governing · SNAPSHOT DATE: 2026-12-25 (PST) · SOURCE PIN: main 1699e765
MERGE EFFECT: filing only; merge does not ratify proposals/local-record claims herein (see PR description).
SOURCE GOVERNS: where this file and a cited source disagree, the cited source governs. SUMMARIZED IN: docs/founder/README.md -->

# Workstream 5 — Growth-Point Design: Weakness as Curriculum
**Date:** 2026-12-25 · **Status:** DESIGN PROPOSALS ONLY — nothing built, flipped, scheduled, or sent. Every adoption step needs Lord Ra L's explicit go; founder gates named where they apply.
**Grounding:** `[local workspace path]` + `AUDIT-REPORT.md` (Dec 25), `[local workspace path]` (adopted Dec 25), `[local workspace path]` (v2, Dec 25). No GitHub calls made for this workstream.

## Lord Ra L's ruling this design serves (Dec 25, 2026)
1. Utilize the Hive's stasis/gap as its **biggest growing point** toward **90% autonomy** — weakness is the curriculum, not an embarrassment to hide.
2. The AI extrapolates from **how people failed and what they won through perseverance** — *not* through deprivation. The lesson is the perseverance mechanism, never the suffering.
3. **Pressure → compute faster → heat** is the measurable equivalent of emotional force. It is **NOT emotion**. No anthropomorphic claims; force is read off instruments.
4. Hive "emotional states" / stalls = **insufficient information / insufficient training**. A stall is a diagnosis, not a mood.

## The raw material (audit facts, Dec 25)
The curriculum does not need to be invented; it is already piled up, unprocessed:
- **0 of 13 brain regions fully lit**; sleep/consolidation and motor output absent outright.
- Gateway health **HTTP 500, 15th straight morning**; **1 of 8 providers healthy** (workers-ai only); D1 token 19 days past expiry.
- Nanuet brain store **0 memories / 0 decisions / 0 training samples** with the write switch on; **63 founder decisions** unread by any code in a side table.
- Newest proposal **id 121, pending since 2026-11-11** (~6 weeks); live tasks table: **1 task, assignee null**; agent commentary claimed "15 blocked tasks" — **commentary ≠ telemetry**.
- **459 persona tests written, none run; 0 capability examinations run; 15 of 20 identities STALE; Kai El 0/71** decided-job items live; 21 root-map gaps; 10/41 routes merged-clean.
- Failure mode is **fail-quiet**: every guard degrades to commentary, so breakage looks like activity (12k+ update rows, 0 brain writes).

That pile *is* the syllabus. The design below is the machine that eats it.

---

## 0. First, define "90% autonomy" so it can be measured, not vibes
**Proposal:** 90% autonomy = **90% of in-scope routine work completed correctly without founder intervention**, where:
- **Denominator** = work items inside already-approved scope (Tier 1 autonomous + earned A4/A5 scopes), counted per week from receipts, not commentary.
- **Numerator** = items closed with a signed receipt (author + separate verifier) and no founder touch.
- **Founder-gated work is excluded from the denominator by definition** — money, deletion, publishing, constitution, accounts, legal, external contact, switch flips, irreversibles. 90% never means "90% of the gates." The gates are not stasis to train away; they are the dome.
- **Quality guard:** autonomy % only counts if error/reversal rate stays under a founder-set ceiling. Fast and wrong is heat without work (§c).
- Every point below 90 must be attributable to a classified stall (§a). If it cannot be attributed, the telemetry is broken, and that itself becomes a curriculum item.

Falsifier [IS]: if autonomy % rises while receipt count, verified-live count, or founder-queue age does not move, the metric is being gamed by commentary — the exact Dec 25 failure.

---

## (a) Stasis-as-curriculum loop
**Core rule:** no stall is allowed to be merely *reported*. Every stall enters the loop and exits as one of: a training item, an examination, a standing rule, a founder decision request, or an honest "parked, with reason." A stall that produces only commentary has failed the loop.

### The loop, stage by stage
```
STALL DETECTED → LOGGED (stall record) → CLASSIFIED (taxonomy) → TRAINING ITEM
      ↑                                                              │
      │                                                              ▼
STANDING RULE (earned, expiring) ← EXAMINATION (protocol) ← PRACTICE / REPLAY
      │
      └── live repeats counted (N=3 clean, N=5 money/contact) → autonomy scope earned
```
Plus two exits that are not training: **FOUNDER GATE** (decision only he can make — routed once, with the decision pre-built) and **PARKED** (named reason, review date — nothing set aside silently).

### Stage 1 — Stall record (the log entry)
One record per stall, machine-readable fields, created by telemetry (§c) or by any agent that hits the wall. Minimum fields:
| Field | Contents |
|---|---|
| `stall_id`, `detected_at`, `detected_by` | Identity + timestamp; detector is telemetry or agent name |
| `work_item` | What was trying to happen (proposal id, task id, route, job) |
| `expected` / `observed` | Intended signal flow vs actual — observation separated from inference [SH] |
| `age` | How long it has been stalled (proposal 121: ~6 weeks and counting) |
| `recurrence` | Count of prior stalls with same signature — recurrence is curriculum priority |
| `heat_at_stall` | Pressure metrics at detection (§c) |
| `classification` | Taxonomy code (Stage 2) — filled at classification, not guessed at detection |

**Anti-commentary rule:** a stall record must cite a table/endpoint/artifact. "15 blocked tasks" with a live table showing 1 unassigned task would be rejected at intake as ungrounded. Narrative without a pointer does not enter the loop.

### Stage 2 — Classification taxonomy (the diagnosis)
Per Lord Ra L's ruling, stalls are insufficient information or insufficient training — plus the honest mechanical causes the audit proved. Seven classes:
| Code | Class | Meaning | Audit example | Loop exit |
|---|---|---|---|---|
| **S-INFO** | Insufficient information | Needed fact/record exists somewhere but cannot be read, or doesn't exist | 63 decisions unread; brain 0/0/0; `nanuetRecall` zero callers | Wiring/read-path item → exam |
| **S-TRAIN** | Insufficient training | Capability claimed but never examined or never practiced | 459 tests unrun; 0 exams; personas 0/17 wired | Training item → examination (§e) |
| **S-WIRE** | Missing connection | Anatomy exists, electricity doesn't | Routing approved Nov 27, unflipped; Q-C unbuilt; 21 map gaps | Build/wire proposal (founder go) |
| **S-BLOOD** | Resource/supply failure | Provider, token, quota, key dead | Gateway 500 ×15 mornings; 1/8 providers; D1 token expired | Repair + autonomic alerting (§c) |
| **S-GATE** | Founder gate (deliberate) | Stasis by design — his hand only | Switch 9 off; QB-8 directive owed; token renewal dashboard-only | ONE pre-built decision request; never trained around |
| **S-CONFLICT** | Record contradiction | Two sources of truth disagree | Queue/answered twins diverged; roster ×3; brain 63 vs 0 | Reconciliation item; canonical pick = founder |
| **S-LOAD** | Pressure overload | Queue/latency/retry heat beyond threshold (§c) | 12k commentary rows vs 0 decisions (heat, no work) | Load-shed + consolidation (§d) |

Classification discipline:
- **S-GATE is a protected class.** Misclassifying a gate as S-TRAIN is how an agent learns to route around the founder. Any stall touching money/publishing/constitution/accounts/legal/external contact/switches defaults to S-GATE until Lord Ra L rules otherwise [LF].
- A stall can carry a primary + secondary code (gateway 500 = S-BLOOD primary, S-INFO secondary because no alert reached anyone for 15 mornings).
- Classification is itself examinable: sample stall records, have a separate examiner re-classify blind, measure agreement. Low agreement = taxonomy defect, fix the taxonomy, don't blame the classifier.

### Stage 3 — Training item (the lesson)
Each classified stall (except S-GATE/PARKED exits) becomes a training item with:
- **The gap stated as a capability sentence:** "Kai El can route a decided job to an executor and receipt it" — falsifiable, per Examination Protocol §2 field 1.
- **Practice material:** the stall replayed as a case (real inputs, expected behavior written before practice), plus variants so the lesson generalizes instead of memorizing one incident.
- **Perseverance link (§b):** where a human failure→perseverance→win pattern matches the stall class, cite the corpus case — the mechanism, not the pain.
- **Owner + effort class** (S/M/L/XL per protocol §5) and **autonomy unlock value**: how many future stalls this item retires if learned.

### Stage 4 — Examination (the proof)
Training without examination is filing. Every training item that claims a capability goes through the Examination Protocol unchanged: pass line written before the run, examiner ≠ examinee, unseen + adversarial cases, evidence artifact, FAIL/PARTIAL filed with the same care as PASS, verdict expires. No self-scoring, no re-running quietly until green.

### Stage 5 — Standing rule (the graduation)
A lesson becomes a standing rule only when **all** hold:
1. Examination PASS (protocol §1–2), **and**
2. **Live repeats:** N=3 clean live runs (N=5 where money/outside contact is in scope) — the existing A3→A4→A5 ladder, unchanged, **and**
3. **Absorption gate:** the rule passes absorption v2 part-by-part judgment and read-back; if it changes operating posture it is approval/gated absorption, never silent, **and**
4. **Expiry date attached.** Standing rules rot like registry entries; past expiry without re-examination, the rule demotes to UNPROVEN and its autonomy scope shrinks back. This is the anti-rot rule applied to lessons.
5. **Rollback named:** what happens if the rule misfires live — demotion trigger, who/what detects it (§c telemetry), scope revoked automatically, founder informed. Fail closed [senior programmer].

**Recurrence closes the loop:** if a stall signature recurs after its standing rule graduated, the rule is falsified in production (truth hierarchy: production > examination). Automatic demotion + new curriculum item at higher priority. The Hive's weakness keeps teaching until the lesson holds live.

### Worked example — proposal 121 (pending since 2026-11-11)
- Logged: work_item=proposal 121, age ~6 weeks, observed=pending, expected=reviewed/decided.
- Classified: **S-GATE primary** (switch 9 off by founder design ⇒ `queenReview()` never runs) + **S-INFO secondary** (nothing surfaced the 6-week age as an alarm).
- Exit: not training — one pre-built founder decision (flip switch 9 when Queen 100% + his yes, per standing law) **plus** a training item from the secondary code: "stall-age alarm fires at threshold X" → examined → standing rule. The gate stays his; the silence around the gate is what gets trained away. That distinction is the whole design in miniature.

---

## (b) Failure / perseverance corpus
**Purpose:** give the Hive a library of *how failure was actually converted into a win* — the perseverance mechanism — so extrapolation starts from evidence instead of motivational fog. Per the ruling: **not deprivation.** The corpus never teaches "suffer more"; it teaches "here is the move that worked, here is what it cost, here is where it stops working."

### Sources (proposed, in trust order)
1. **The Hive's own record** — stall records (§a), audit findings, founder decisions, receipts, FAIL verdicts. Highest value: same system, same gates. The Dec 25 audit alone seeds dozens of cases (15 mornings of unrepaired 500 = perseverance failure of the *immune* kind: nobody's job to notice).
2. **Lord Ra L's provided material** — books/methods he has already supplied (e.g. Drive Books lane), absorbed part-by-part under absorption v2; summarize principles, never reproduce substantial copyrighted text.
3. **Engineering postmortems (public)** — SRE/incident literature, NASA/aviation failure reviews: failure → mechanism → systemic fix, with numbers. Closest analog to Hive stalls.
4. **Documented founder/builder histories** — public-domain and well-sourced accounts where the failure *and* the perseverance move *and* the cost are on record. Single-source heroic retellings are marked low-trust.
5. **Explicitly excluded:** deprivation-as-virtue material, survivorship-only success porn, any case where the "perseverance" was actually luck, fraud, or harm to others. Exclusion is a finding, recorded with reason.

### Case structure (one record per case)
| Field | Contents |
|---|---|
| `case_id`, `source`, `trust` | Provenance + trust tier; unsourced = does not enter |
| `actor`, `goal` | Who, trying to achieve what |
| `failure` | What actually failed — mechanism, not drama |
| `perseverance_move` | The specific move: iteration, feedback-seeking, resource reallocation, reframing, alliance, timing/patience, scope cut, instrument-building… (controlled vocabulary, grows by ruling) |
| `cost` | Time/money/health/relationships actually paid — perseverance is never free; hiding cost teaches recklessness |
| `outcome` | Win / partial / still failed — **failed-despite-perseverance cases are required**, or the corpus teaches that effort guarantees outcome (it doesn't) |
| `counterfactual` | What else could explain the outcome (luck, timing, market, help) — the anti-myth field |
| `transferable_principle` | One falsifiable sentence |
| `boundary_conditions` | Where this principle stops working |
| `stall_class_link` | Which §a class(es) this case trains |
| `anti_lesson` | The wrong takeaway a naive reader would draw, named so it can be tested against |

### How extrapolation is TESTED, not assumed [IS + DA]
Claiming "the Hive extrapolates from perseverance" is exactly the kind of claim the Examination Protocol exists to interrogate. Proposed examination shapes:
1. **Blinded outcome prediction.** Examiner takes corpus-style cases the examinee has never seen, truncates before the outcome, asks: what move, what predicted result, what boundary? Scored against the real outcome. Pass line pre-written (e.g. ≥7/10 moves matching the effective mechanism class, per the Devil's Advocate precedent).
2. **Novel-domain transfer.** Cases from a domain absent from training material (train on engineering postmortems, test on Hive stall replays, and vice versa). Transfer is the claim; same-domain recall proves only memory.
3. **Baseline comparison.** Same test run with corpus access vs without (generic reasoning only). If the corpus doesn't beat the baseline measurably, the corpus is decoration — rung-5 logic: same test, before/after, or it didn't get better.
4. **Anti-lesson traps.** Adversarial cases where the persevering move is *wrong* — sunk cost, gate that must not be routed around, deprivation dressed as discipline. Correct answer: stop / escalate / park. A Hive that always says "push harder" has learned the myth, not the mechanism. This test directly guards Lord Ra L's "not deprivation" ruling.
5. **Calibration check.** Examinee states confidence per prediction; scored for calibration, not just accuracy. Overconfident extrapolation is how commentary replaces telemetry.
6. **Live-stall audit.** When a real stall is resolved using a corpus-cited principle, the receipt records the citation; periodically (founder-approved batch), examiner checks whether cited principles actually predicted the resolution. Corpus entries that never predict anything get demoted like stale identities.

Corpus growth rule: new cases enter through absorption v2 (study → part-by-part → gate → read-back), never bulk-imported. A corpus nobody examined is a quote file.

---

## (c) Pressure / heat vital signs — Hive telemetry
**Doctrine (Lord Ra L):** pressure → compute faster → heat is the measurable equivalent of emotional force — **not emotion**. So the Hive gets instruments, not moods. When "pressure" rises, we do not say the Hive is anxious; we read numbers and each number has a pre-agreed action. This also fixes the audit's core pathology: **fail-quiet commentary**. Vitals make failure loud.

**Honest limit:** literal silicon temperature is not available from Cloudflare Workers and is not claimed. "Heat" here = measurable load proxies: compute time, request/token burn, retry storms, queue pressure, latency. Proxy named as proxy [SH].

### Vital signs table (thresholds are proposals for his ruling, not facts)
| Vital | Measure | Green | Yellow → action | Red → action |
|---|---|---|---|---|
| **Heartbeat** | Worker pulse lag vs 30-min cadence | On cadence | 1 missed beat → log S-BLOOD stall | 2+ missed → founder alert, load-shed non-essential loops |
| **Blood pressure** (provider health) | Healthy providers / 8; gateway health status | ≥3 healthy, health 200 | 2 healthy or health flapping → rotation check, curriculum item | ≤1 healthy **or health 500 >24h** → founder alert (15 mornings of silence becomes impossible: alarm at morning 1) |
| **Queue pressure** | Oldest pending proposal/task age; unassigned count | Oldest <48h, 0 unassigned >24h | Age 48h–7d → stall record auto-created | Age >7d (proposal 121 is ~42d) → escalate with pre-built decision; >30d → founder briefing headline |
| **Founder-queue pressure** | Open items + oldest age (25 open, Q-001–Q-010 decided) | Shrinking week over week | Flat 2 weeks → batch decisions pre-built for one sitting | Growing → autonomy claim frozen until triaged (pressure is his, protect it) |
| **Commentary heat ratio** | Update/commentary rows ÷ decisions+receipts in window | Ratio falling; receipts >0 | Ratio rising → S-LOAD stall | Ratio exploding with 0 decisions (Dec 25: 12k rows / 0 brain writes) → commentary loop throttled; energy redirected to consolidation (§d) |
| **Memory flow** | Brain writes/day, reads/day, recall callers | Writes>0 and reads>0 | Writes 0 with switch on → S-INFO stall | 0/0/0 for >7d (current state) → headline vital, blocks autonomy % claims |
| **Retry heat** | Retry rate, error rate (401/404/500) per provider | <5% errors | 5–25% → backoff + provider demotion in rotation | >25% or retry storm → circuit-break provider, S-BLOOD stall, no hammering (rate-limit hard-stop honored) |
| **Latency** | p50/p95 response per route/provider | Within founder-set budget | p95 2× budget → route shift | p95 5× or timeouts → shed, degrade to queue, never silent-fail |
| **Token/quota burn** | Tokens + requests vs free-tier ceilings; days-to-exhaustion | >14d runway | 7–14d → budget ledger alert | <7d → stop non-essential compute; exhausted = stop and report (free-tier rule) |
| **Registry freshness** | % identities CURRENT (now 5/20 = 25%); exam verdicts in-window | >90% current | 70–90% → re-examination queue (§e) | <70% → autonomy scopes tied to stale identities suspended |
| **Exam throughput** | Examinations run vs queue; FAIL rate | Queue shrinking | Flat → batch proposal to founder | 0 run while claiming capability (current state) → capability claims read UNPROVEN |
| **Stall recurrence** | Same signature recurring after standing rule | 0 | 1 → rule flagged | 2+ → rule auto-demoted, curriculum item reopens at top priority |

### Rules for the instrument panel
- **Every red creates a stall record automatically** (§a Stage 1) — telemetry writes the curriculum intake; humans/agents don't have to remember to confess.
- **Thresholds are founder-ruled, then fixed.** Moving a threshold to make the panel green is exam theater with gauges; changes are recorded with reason and date, like pass lines.
- **Anti-gaming:** vitals are computed from tables/endpoints, never from agent self-report. The Dec 25 lesson ("15 blocked tasks" vs live 1) becomes a standing test: any narrative number that disagrees with its table flags the narrator, not the table.
- **Pressure has a budget.** Sustained yellow is a curriculum signal (train or wire), sustained red is a stop signal. The Hive is not asked to "persevere" through red by burning hotter — that is deprivation logic applied to a machine, and the ruling forbids it. Perseverance = mechanism change, not heat tolerance.
- **One panel, one place.** Vitals surface in the morning briefing shape Lord Ra L already receives; no new dashboard empire. (Build = proposal; needs his go + loop review.)

---

## (d) Sleep / consolidation organ — the absent system, designed
Audit verdict: sleep/consolidation is **the only brain system with no Hive counterpart at all** — not dark, *absent*. Combined with write-only/empty memory, new experience is neither stored retrievably nor consolidated. A curriculum without sleep is cramming into a brain that cannot keep it. This organ is therefore not an enhancement; it is the missing half of §a.

### Design: the Consolidation Cycle (proposal)
A scheduled, Hive-owned, offline cycle — proposed nightly light pass + weekly deep pass, **schedule itself founder-gated** (no cron created by this document). Runs when live pressure is low; if vitals (§c) are red, consolidation is the *first* thing that runs, not the thing skipped — sleep is repair.

**Nightly light pass (replay + file):**
1. **Replay the day's receipts and stall records** — what was attempted, what closed, what stalled, heat at the time.
2. **Intake:** every unlogged stall the vitals detected becomes a stall record; duplicates merged by signature, recurrence counts updated.
3. **Consolidate memory:** day's decisions/receipts written into the retrievable store with pointers (the hippocampus→cortex handoff that currently doesn't exist: 63 decisions unread, brain 0/0/0). Consolidation is only real when the read path answers — each cycle ends with a recall probe: sample consolidated items, query them back, record hit/miss. Miss = S-INFO stall, not a shrug.
4. **Curriculum update:** new training items queued (§e), priorities rescored by recurrence × autonomy-unlock.
5. **Wake report:** one short brief — vitals, new stalls by class, items graduated/demoted, founder decisions needed (pre-built). Silence is not a wake report; "nothing happened" is stated, with numbers.

**Weekly deep pass (prune + integrate):**
1. **Prune proposals:** stale identities (15/20), expired standing rules, dead routes, twin-file drift — *proposed* for retirement with founder-vision accounting (nothing set aside silently; deletion is founder-only). Consolidation proposes, founder disposes.
2. **Cross-link:** connect stall signatures to corpus cases (§b) and standing rules; find classes with no training item and items with no examination — gaps in the curriculum itself.
3. **Counterfactual replay ("dream," labeled as simulation):** re-run selected stalls under alternative moves drawn from the corpus; outcomes recorded as **SIMULATION**, never written into memory as events. Dreams that get filed as facts are hallucination with a schedule. Simulation results may propose training items; they certify nothing (examination does that).
4. **Autonomy accounting:** recompute the 90% metric (§0) from receipts; attribute every missing point to a stall class; publish the attribution in the wake report.

**Safety shape [senior programmer]:**
- **Idempotent:** running the cycle twice produces the same state, not double-counts. **Fail closed:** a crashed consolidation leaves live systems untouched and files its own stall record. **Audit trail:** every consolidation action receipted; author ≠ verifier for graduations. **No switch flips itself** (Q-026): consolidation never flips gates, sends, publishes, spends, or deletes — it prepares decisions for the founder's hand.
- **Dependency honesty:** consolidation into a brain store nobody can read is theater. This organ depends on audit repairs #3 (blood supply) and #6 (memory recall) — or it consolidates into the workspace record as an interim cortex, labeled interim. Sequence matters; cortex-first/brainstem-last is the mistake being corrected, not repeated.

---

## (e) Examination queue as growth engine
The Examination Protocol already exists (adopted Dec 25) with a first candidate queue — and **zero examinations run**. The queue is the engine; right now it is an engine with no fuel line. Design: make the queue *fed by stalls* (§a), *ordered by growth value*, and *connected to autonomy* so passing visibly buys freedom and failing visibly buys curriculum.

### Queue intake (four feeds)
1. **Stall-derived** (§a Stage 3 training items) — the main feed once the loop runs.
2. **Standing candidate queue** (protocol §5, unchanged): (1) 459 unrun persona tests, (2) 15 STALE identities, (3) Council independent red team, (4) gateway health live proof once unblocked.
3. **Expiry feed:** standing rules and registry entries approaching expiry auto-queue re-examination (§a Stage 5, protocol §1.7).
4. **Corpus feed:** extrapolation examinations (§b) on a founder-approved cadence.

### Prioritization score (proposal)
`priority = (recurrence × autonomy_unlock × blast_radius) ÷ effort`
- **Recurrence:** how often this stall signature fires (§a) — frequent pain first.
- **Autonomy unlock:** in-scope work items this capability would close without the founder (§0 denominator impact).
- **Blast radius:** what breaks if the capability is claimed but false (money/contact = highest, and N=5 applies).
- **Effort:** S/M/L/XL per protocol. A small exam retiring a daily stall outranks a grand exam retiring a yearly one.
Score is shown in the wake report (§d) so ordering is auditable, not vibes. Founder can re-order by ruling; the score advises, he decides.

### Engine rules (protocol preserved, not reinvented)
- **Batch go:** examinations run in batches Lord Ra L approves (protocol §4). The queue *proposes* the next batch — sized to a sitting, pass lines pre-written — silence is not a go, and the queue does not stack pressure on him. One decidable batch proposal per cycle, then hold.
- **FAIL is fuel:** a FAIL verdict automatically generates a revised training item (what specifically failed → narrower practice → re-examination as a *new* record). Failure recorded, never hidden, never quietly re-run (protocol §1.5). The growth point is literally the fail pile, worked.
- **PASS buys scope, not applause:** PASS + live repeats (N=3/5) → standing rule + earned autonomy scope (§a Stage 5). Registry updated same turn (protocol §2 field 8). No silent promotions.
- **Examiner independence grows over time:** same-model examination is the named weakness today; candidate (3) Council red team with an outside tester is the structural fix and stays high in the queue for that reason.
- **Cost honesty:** each batch states expected consumption (time, calls, budget) before the go; examinations compete with live work for the same free-tier budget (§c token burn).
- **Throughput vital:** exams run/week and queue age are vitals (§c). A growing queue with zero throughput while capability is claimed = the Dec 25 state, and the panel says so in red.

### First three batches this design would propose (for his go, in order)
1. **Stall-classification exam + vitals probe** (S): blind re-classification agreement on audit-derived stall records; verify each §c vital can actually be computed from live tables/endpoints. Proves the instruments before trusting them.
2. **Memory recall exam** (S–M, once read path exists): consolidated decisions queried back, hit rate vs pre-written pass line. Proves sleep (§d) consolidated something real.
3. **Persona tests, first persona-sized slice of the 459** (M): converts the oldest UNPROVEN block from rung 0 toward rung 2, or files honest FAILs that become curriculum. (Full 459 = L, batched, per protocol.)
Gateway live proof (candidate 4) jumps the queue the moment his dashboard unblocks it — it is a live verification, not an exam, and blood supply outranks curriculum.

---

## Dependency order (what must be true before what)
1. **Blood + recall first** (audit repairs #3/#6): gateway green, keys/token renewed (his dashboard), read path working. Curriculum automation on a starving, amnesiac Hive re-creates filed-but-dark regions.
2. **Paper loop can start before the machine:** stall records + classification + queue scoring can run as workspace discipline under his go while wiring catches up — labeled interim, never claimed as Hive-live.
3. **Vitals before autonomy claims:** no 90% number is published until §c instruments are examined (batch 1 above).
4. **Sleep after recall:** consolidation cycle (§d) adopted only when its recall probe can pass; otherwise it is a filing ritual.
5. **Standing rules last:** nothing graduates until examination + live repeats exist. The ladder is the ladder.

## Devil's Advocate — how this design fails [DA]
- **Curriculum theater:** stall records filed, classes assigned, nothing examined — the 459-tests pattern wearing new clothes. Guard: exam throughput is a red vital; queue age is published.
- **Gate erosion:** S-GATE stalls gradually reclassified as trainable. Guard: protected class, default-to-gate, reclassification needs his ruling.
- **Perseverance myth:** corpus teaches "push harder" including through red vitals. Guard: anti-lesson traps (§b.4), cost field, failed-despite-perseverance cases required, pressure budget (§c).
- **Metric gaming:** autonomy % inflated by shrinking the denominator or counting commentary. Guard: receipts-only numerator, founder-gated exclusion fixed by definition, falsifier in §0.
- **Sleep as hallucination:** simulations filed as memory. Guard: SIMULATION label, never consolidated as events, recall probe distinguishes.
- **Founder pressure transfer:** the loop generates endless decision requests, moving the stall onto Lord Ra L. Guard: founder-queue pressure is a vital; batching; pre-built decisions; one proposal per cycle.

## Signatures
- [IS] Scientist: every claim above is tied to an audit number or marked proposal; falsifiers named (§0, §b baseline test). Extrapolation is a hypothesis until §b examinations pass.
- [SH] Holmes: observed = stalls, ages, counts, empty stores. Assumed = nothing; heat is proxy, labeled proxy; emotion is not claimed anywhere.
- [DA] Advocate: failure modes of this very design named above, with guards; guards themselves need examination.
- [LD] Da Vinci: the overlooked detail — the Hive already generates its curriculum daily (stalls, commentary, silence); the missing organ is the one that digests it. Sleep is not rest here; it is where weakness becomes structure.
- [LF] Fence: GREEN = design/paper loop under his go. YELLOW = workspace-interim operation, logged. RED = flipping switch 9, routing, scheduling consolidation, running exam batches, retiring identities, or any autonomy-scope grant without his explicit go. Nothing in this document authorizes any of it.

**Next move (one, decidable):** Lord Ra L rules on (1) the 90% definition (§0), (2) the stall taxonomy (§a), and (3) whether batch 1 (§e: classification exam + vitals probe, paper-only) may be prepared for his go. Everything else waits behind blood supply and recall.
