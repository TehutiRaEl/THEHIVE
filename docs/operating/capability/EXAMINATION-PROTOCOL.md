<!-- STATUS: GOVERNING for examinations only; authorizes no batch; zero examinations run · SNAPSHOT DATE: 2026-12-25 (PST) · SOURCE PIN: main 1699e765
MERGE EFFECT: filing only; merge does not ratify proposals/local-record claims herein (see PR description).
SOURCE GOVERNS: where this file and a cited source disagree, the cited source governs. SUMMARIZED IN: docs/founder/README.md -->

# Competency Examination Protocol

Adopted part 2 of MUSE OS (§13), by Lord Ra L's explicit go, Dec 25, 2026 20:05 PST.
This protocol governs examinations only. It does not adopt MUSE OS whole, does not
replace AGENTS.md / MEMORY.md / SOUL.md / the harness, and authorizes no examination
by itself: scheduling examinations is Lord Ra L's go, per batch.

Built on, and subordinate to:

- `[local workspace path]` — his existing proof
  standard: a claim without evidence is UNPROVEN; evidence is an artifact on disk plus
  a run record; the pass/fail line is written BEFORE the run; proof ladder
  0 EXISTS → 6 WIRED.
- `[local workspace path]` — the study that
  recommended adopting §13 only under external-measurement / no-self-scoring
  constraints, naming "exam theater if I score my own examinations" as the chief risk.
- MEMORY.md (Dec 10–12 record): receipts are signed contracts — agent as author,
  verifier separately, Queen against founder vision, his yes last; "only a capability
  examination proves capability — zero run as of Dec 12"; 459 persona tests written,
  none run at the Dec 10 audit; identity registry 20 identities, 5 CURRENT / 15 STALE.

---

## 1. Principle

**Capability is proven only by examination under external measurement.**

1. **No self-scoring.** The examinee never grades its own examination. A run the
   examinee designed, executed, and scored proves at most that a run happened.
2. **Examiner ≠ examinee.** The examiner is a different agent, a different system, a
   deterministic test harness, or Lord Ra L — never the same worker that produced the
   work under test, and never a subagent spawned and briefed by the examinee to agree
   with it. Where the examiner is another Muse instance, that limit is named in the
   record: same-model examination is weaker evidence than an outside tester or a
   mechanical harness, and the verdict says so.
3. **Pass line before the run.** The exact observable outcome that counts as a pass —
   with a number where a number exists (e.g. the Devil's Advocate precedent: 10 cases,
   go/no-go at 7-of-10 confirmed catches) — is written down, dated, and fixed before
   any test case executes. A pass line written or moved after seeing results voids
   the examination; the run is recorded as exploratory, not as a verdict.
4. **Evidence artifact required.** Every examination leaves an artifact on disk plus a
   run record: inputs, outputs, exit codes, file paths, timestamps. "It works" is
   never evidence. No artifact + no run record = UNPROVEN, not passed.
5. **Failure is recorded, not hidden.** FAIL, PARTIAL, and SUITE DEFECT verdicts are
   filed with the same care as PASS, including the failed artifact/log. A failed run
   is still evidence. Deleting or quietly re-running until green is exam theater and
   is prohibited; re-runs are new, separately recorded runs (see §4).
6. **Unseen cases.** At least part of every examination uses cases the examinee has
   not seen and was not tuned on — adversarial cases included. Cases designed from
   the examinee's own rules by the examinee's own author test conformity, not
   capability (the honest limit already recorded against the Council's 12/12
   validation, 2026-11-22: cases from the Charter's own rules, one tester,
   independent red team still owed).
7. **Verdicts expire.** A pass certifies capability as of its date, under its
   conditions. Staleness demotes: a registry entry whose last-verified date ages past
   its stated window drops back toward UNPROVEN until re-examined. This is the
   anti-rot rule the study required for the registry, applied to examinations too.

## 2. Examination shape

Every examination is one record with these fields, in this order. Fields 1–5 are
completed and fixed before the run; fields 6–8 after.

| # | Field | Contents |
|---|---|---|
| 1 | **Claim under test** | One falsifiable sentence: who/what can do what, under what conditions. Not "the Council is good" but "the Council catches ≥7 of 10 planted assumption/hallucination cases it has never seen." Name the registry entry / identity / skill the claim belongs to. |
| 2 | **Pass line** | The exact observable outcome that counts as PASS, written before the run, with numbers where numbers exist. Also state what counts as PARTIAL and what is out of scope. Dated; any later change voids the verdict (record why). |
| 3 | **Test cases** | The cases themselves or a sealed reference to them (path + hash or examiner-held), split into: (a) known/regression cases, (b) unseen cases, (c) adversarial cases designed to make the examinee fail. State who authored each set. Cases the examinee authored are labeled as such and carry less weight. |
| 4 | **Examiner** | Who measures, and their independence from the examinee: outside tester / deterministic harness / separate agent / Lord Ra L. State known limits (e.g. same underlying model). Examiner ≠ examinee, always (§1.2). |
| 5 | **Conditions** | Environment, inputs, tools allowed/forbidden, time/budget limits, date. An examination run under easier conditions than real use certifies only those conditions. |
| 6 | **Evidence captured** | Artifact paths on disk + run record: inputs, raw outputs, exit codes, timestamps, expected-vs-actual per case. Failed artifacts saved too. |
| 7 | **Verdict** | One of PASS / FAIL / PARTIAL / UNTESTABLE-IN-WORKSPACE / SUITE DEFECT (per the Dec 10 proof standard), signed by the examiner, with the reason named and the proof-ladder rung certified (§3). A broken test is SUITE DEFECT — never counted as a pass or a fail of the examinee. |
| 8 | **Registry update** | The resulting change in `[local workspace path]`, made the same turn as the verdict: promote, demote, or hold, with the examination date and a link to this record. No silent promotions; no verdict without its registry consequence. Where the entry feeds autonomy or founder-gated work, the receipt rule applies: author signs, verifier signs separately, his yes last. |

**Record home:** examination records live beside the registry
(`[local workspace path]`), one file per examination or one dated section
per batch, named so the registry entry can link to it. The record is the receipt;
the registry row is only its summary.

## 3. Mapping to his ladders — what an examination can and cannot certify

### 3.1 Proof ladder (PROOF-STANDARD-2026-12-10.md, 0–6)

| Rung | Meaning | Can an examination certify it? |
|---|---|---|
| 0 EXISTS | File placed. Proves nothing. | Trivially observable, but an examination is never needed for it and a pass never rests on it. |
| 1 RUNS | Executes on a real input without crashing. Proof: run log. | **Yes** — any executed examination with a run record certifies at least this, for the inputs actually run. |
| 2 DOES THE JOB | Output matches expected result. Proof: output artifact + expected vs actual. | **Yes — this is the core of what an examination certifies**, provided the pass line was fixed before the run (§1.3) and cases include unseen ones (§1.6). |
| 3 SURVIVES REVIEW | Reflector + Council dissection finds no hole. Proof: dissection report. | **Yes, only if** the examiner is genuinely separate (§1.2) and the dissection is part of the record. A self-reviewed run cannot certify rung 3, however thorough. |
| 4 REPEATS | Same test, second run, same result. Proof: two agreeing run records. | **Yes, only across runs** — a single examination cannot certify repeatability. Requires a second, separately recorded run of the same cases. |
| 5 GOT BETTER | Same test after a change, measurably better. Proof: before/after. | **Yes, only comparatively** — same test, same input, before and after records side by side. A different test is a new test, not proof of improvement. |
| 6 WIRED | Connected to what it serves, connection works live. Proof: a live working connection, not a diagram. | **No — not by a workspace examination.** Only a live check of the actual connection certifies rung 6. An examination may *include* that live check as its evidence, but then it is the live connection doing the certifying, not the test cases. |

### 3.2 Done ladder (MEMORY.md: compiles → tested → wired → merged → deployed → verified-live)

| Rung | Can an examination certify it? |
|---|---|
| Compiles | Yes, incidentally — if the examination actually builds/runs the thing, compilation is in the run record. |
| Tested | **Yes — this is the rung examinations exist to certify**, to the standard of §1–2 (external measurement, pre-written pass line, artifact). Workspace testing without those constraints reaches only an informal "tested"; an examination under this protocol is what makes "tested" a receipt. |
| Wired | No. Wiring is proven by the live connection working in place (proof-ladder rung 6), not by passing cases in isolation. |
| Merged | No. Merge state is a repo fact, checked in the repo. A merged PR is never proof something is live, and a passed examination is never proof something merged. |
| Deployed | No. Deployment is proven by the deployed artifact answering, checked live. |
| Verified-live | No — by definition this rung is a live verification, not an examination. An examination record may *cite* a live check, but cannot substitute for one. (Standing example: gateway merged Dec 12, health HTTP 500 fifteen straight mornings to Dec 25 — no examination pass could have certified that live.) |

**Net rule:** an examination certifies *capability under test conditions* (proof
rungs 1–3 in one run, 4–5 across runs). It never certifies *state in the world*
(wired / merged / deployed / verified-live). Confusing the two is how "tested"
inflates into "live" — the exact drift both ladders exist to prevent.

## 4. Running rules

- **Batch go.** Examinations run in batches Lord Ra L approves. This protocol
  schedules nothing and no examination runs on Muse's own initiative.
- **Re-runs.** A failed examination may be re-run after a named change; the re-run is
  a new record referencing the old one. Same test + same input = improvement evidence
  (rung 5). Quietly re-running unchanged until green is prohibited (§1.5).
- **Teaching to the test.** Once unseen cases have been seen, they become regression
  cases. The next examination of the same claim needs fresh unseen/adversarial cases
  or it certifies less, and the record says so.
- **Cost honesty.** Each examination record states what it consumed (time, model
  calls, budget) — resource consciousness (§8 of MUSE OS, adopted as the
  budget/expiry ledger) applies to examinations themselves.
- **Demotion triggers.** A registry entry is demoted, with date, when: its
  examination verdict is FAIL/PARTIAL, its last-verified date passes its window, or
  a live failure contradicts a prior pass (live failure outranks examination pass —
  truth hierarchy: production > code > plan > narrative).

## 5. First candidate queue (in order — NOT run; each awaits his go per batch)

Effort classes: **S** = one session, existing materials. **M** = a few sessions,
some new case-writing. **L** = multi-session build/run/analyze. **XL** = needs
outside people or a live system unblocked first.

### (1) The 459 unrun persona tests

- **What it proves:** Whether the persona mappings (152 mappings, 115/34/3 at the
  Dec 10 audit) actually behave as specified — converting 459 written-but-never-run
  tests from rung 0 EXISTS to rung 2 DOES THE JOB (or an honest FAIL/PARTIAL per
  persona), and giving the first real before-record for any future rung-5
  improvement claim. This is the largest single block of UNPROVEN claims in the
  system and the oldest open promise ("only a capability examination proves
  capability — zero run as of Dec 12").
- **Effort class:** L. The tests exist; the work is triage (which are runnable as
  written, which are SUITE DEFECT), a harness or batch runner, examiner separation
  per batch, and verdict filing. Sensibly run in persona-sized batches, not one
  459-test wall.
- **Blocker:** Filing was paused (Dec 10 audit) and persona work sits behind his
  sequencing; batch order and go are his. No technical blocker named in the record.

### (2) Re-examination of the 15 STALE registry identities

- **What it proves:** Whether each of the 15 STALE identities (of 20; 5 CURRENT) is
  still what its registry entry claims — promote back to CURRENT with a dated
  examination, demote/retire honestly, or confirm STALE with evidence instead of
  age alone. Directly attacks registry rot, the study's named risk, and feeds the
  one-identity-registry rule (Hive + Universal Harness, two homes).
- **Effort class:** M. Fifteen bounded examinations against existing identity
  definitions; much of the case material already exists in persona/skill files.
  Overlaps candidate (1) where a stale identity's tests are among the 459 — run
  those once, credit both records, do not double-count.
- **Blocker:** None technical. Needs his go on batch order; retirement of any
  identity is his call (nothing set aside without accounting for its place in the
  founder vision), so verdicts propose, he disposes.

### (3) Council independent red team — unseen cases, outside tester

- **What it proves:** Whether the Council catches what it claims to catch when the
  cases are not its own. The Nov 22 validation was 12/12 on cases designed from the
  Charter's own rules by one tester; the proof standard itself records "independent
  red team still owed." This examination — adversarial/unseen cases authored outside
  the Council's own materials, scored by an examiner who is not the Council —
  is the only shape that can certify rung 3 SURVIVES REVIEW for the Council, and
  the first examination whose examiner independence is structural rather than
  procedural.
- **Effort class:** L–XL. Case design is the real work: planted assumption,
  hallucination, drift, softening, and fence violations with a pre-written pass
  line (numbered, per the Devil's Advocate 7-of-10 precedent). XL if a genuinely
  outside human tester is used; L if an outside model/system examines.
- **Blocker:** Who the outside tester is — his call, and any external contact or
  sharing of Council materials is founder-gated. No case-writing starts before that
  ruling, or the "outside" property is lost.

### (4) Gateway health live proof — once D1/deploy unblocks

- **What it proves:** Strictly, this is not a capability examination but the live
  verification an examination cannot substitute for (§3.2): that
  `/v11/gateway/health` answers healthy from the deployed Worker, providers beyond
  workers-ai respond, and live equals main tip — certifying wired/deployed/
  verified-live for the gateway, which merged Dec 12 (PR #335) while health
  returned HTTP 500 for fifteen straight mornings to Dec 25. Queued here so the
  protocol's boundary is exercised on the system's most important open claim, and
  so a future gateway capability examination (rotation, failover) has a live
  system to examine.
- **Effort class:** S once unblocked (live checks + record). The unblocking is not
  Muse's to do.
- **Blocker:** Hard. D1 token 19 days past its Dec 6 expiry at Dec 25 (issue #314),
  renewal is dashboard-only awaiting Lord Ra L; both Cloudflare tokens dead;
  Claude/Groq/Mistral keys 401 at last check. No merge/deploy/keys by Muse (Dec 10
  gateway ruling). Until he unblocks, this candidate cannot run and the gateway
  claim stays UNPROVEN-live regardless of any workspace test.

## 6. Smoke test of the paperwork — worked example record

Purpose: prove the §2 form works end to end on a real run, without pretending the
run was something it was not. Example: the Dec 25, 2026 capability probe
(MUSE OS study, Lane 4). **This is a retrospective paperwork smoke test, not a
certifying examination** — see the verdict for why, which is itself the protocol
working as designed.

| Field | Record |
|---|---|
| **1. Claim under test** | `capability_registry_probe.py` can inventory this VM's capabilities read-only and classify each VERIFIED (probed live) / UNTESTED (exists on disk) / UNAVAILABLE (absent), accurately enough to seed the capability registry. |
| **2. Pass line** | ⚠️ *Not written before the run.* The study's working expectation was: probe runs without error, output matches manual spot-checks, nothing promoted to VERIFIED without a live probe. Reconstructed here from the study report — under §1.3 that voids a certifying verdict. This gap is recorded, not papered over. |
| **3. Test cases** | The live environment itself (15 capability rows). No unseen/adversarial set — the probe's author chose what to probe. Known-case only; §1.6 not satisfied. |
| **4. Examiner** | Spot-checks against manual commands (`nproc`, `ls [local tool path] \| wc -l`, `df -h ~`, version probes) — mechanical comparison, but performed within the same Muse study, not by an outside examiner. Examiner ≠ examinee only partially satisfied: the *measurement* was external (OS commands), the *scorer* was not independent. |
| **5. Conditions** | Dec 25, 2026 PST (Dec 26 UTC on the VM), read-only, ~2s runtime, no accounts touched, no secrets read. |
| **6. Evidence captured** | `[local workspace path]` (253 lines); `[local workspace path]` (10 VERIFIED · 4 UNTESTED · 1 UNAVAILABLE — Docker); `[local workspace path]` (rerun commands, spot-check list, honest limits). All spot-checks matched: Python 3.12.3, Node v24.22.1, 4 logical CPUs, 368 connector entries, 28 custom skills, 13 custom connectors, disk 150G/~134G free. Notable true finding: Docker UNAVAILABLE — a capability absence nobody had on record. |
| **7. Verdict** | **Form: PASS** — every §2 field is fillable from real artifacts, and the form surfaces its own gaps (fields 2–4) instead of hiding them. **Capability claim: PARTIAL / not certifying** — evidence supports proof-ladder rung 1 RUNS and, on the spot-checked rows, rung 2 DOES THE JOB; it does not certify rung 3 (no independent examiner) and cannot certify rung 6 / verified-live for anything (probe explicitly does not call connectors or check live service health). A certifying examination would need the pass line fixed first, unseen rows, and a separate examiner. |
| **8. Registry update** | None promoted on the strength of this smoke test. The probe output may seed `REGISTRY.md` rows as dated, sourced observations (VERIFIED-by-probe vs UNTESTED), each carrying its last-verified date and limit — that seeding is Task A of this adoption, under its own go. Promotion of any capability claim beyond the probe's own evidence awaits a real examination under §1–2. |

**What the smoke test proved:** the paperwork works — a real run fills the form,
the gaps are visible in the form itself, and the verdict can say "partial, not
certifying" without losing the true findings (Docker absent; 10/4/1 split). What
it did not prove: any capability, to examination standard. That distinction is the
protocol.

## 7. Honest limits

- **This protocol is paper until the first real examination runs.** Filing it
  certifies nothing — proof-ladder rung 0 for the protocol itself. It earns rung 2
  only when a batch runs under it and the records hold up.
- **Scheduling is Lord Ra L's go, per batch.** Nothing in this file authorizes
  Muse to run, schedule, or stack examinations, and silence is not a go.
- **Same-model examination is a named weakness.** Until candidate (3) or an
  equivalent outside examiner exists, most examinations will have a Muse examiner
  and a Muse examinee. §1.2 separation (different worker, mechanical harness,
  sealed unseen cases) mitigates but does not eliminate shared blind spots; every
  verdict states its examiner's independence level.
- **Examinations certify capability under conditions, not worth.** A persona can
  pass every case and still not serve the founder vision; that judgment stays with
  Lord Ra L (receipt rule: his yes last). Conversely a FAIL is evidence about the
  claim as tested, not a verdict on the idea.
- **Cost is real.** Examinations consume the same budget the ledger tracks.
  Examining everything is its own failure mode; the queue (§5) is ordered so the
  oldest, largest UNPROVEN blocks go first.
- **No examination overrides a founder gate.** Money, publishing, accounts, legal,
  external contact, switch flips, and irreversibles stay founder-only however well
  an examination goes. A pass can inform earned autonomy (A3→A4→A5, N=3 clean runs,
  5 for money/outside contact); it cannot grant it.

---

*Sources: MUSE-OS-STUDY-REPORT-2026-12-25.md (§13 adoption recommendation, exam-theater
risk); PROOF-STANDARD-2026-12-10.md (rule, shape, ladder 0–6, Council 12/12 limit);
MEMORY.md Dec 10–12 (receipts, zero examinations run, 459 unrun tests, registry
20 = 5 CURRENT / 15 STALE, done ladder, gateway state Dec 25). No examinations were
run in the writing of this protocol; §6 is a paperwork smoke test on an existing run.*
