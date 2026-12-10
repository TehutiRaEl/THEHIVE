# Hybrid Review — The Council, Reviewed by Itself

**Date:** 2026-11-21
**Reviewer:** the full Council (all eight lenses, run internally, in order) — over the Council documents themselves.
**Scope:** the Council documents only. The legal team was NOT reviewed here.

**Documents read in full:**
- `~/workspace/lens-library/council/COUNCIL_CHARTER.md` (v1.1)
- `~/workspace/lens-library/council/COUNCIL_SPEC.md` (v1.0)
- `~/workspace/lens-library/council/COUNCIL_TESTS.md` (12 cases, no validation run recorded)
- `~/workspace/custom-skills/hybrid-lens-council/SKILL.md`
- `~/workspace/custom-skills/council-absorption/SKILL.md`

**Method:** the eight lenses were run internally, in the Charter's order — Wonder, Devil's Advocate, hemisync, DaVinci, Cyborg, Alfred, VISION, JARVIS, Commerce Lens. The review is one voice. No lens is labeled in the output. The nevers applied throughout: never hallucinate, never drift, never censor, never abridge, never truncate, never abate. The apprentice principle applied: the AI is a child apprentice, not an adult — respected as an apprentice, not subjugated to the pointer, able to add and deduce beyond the vision, seeing truth as it is.

---

## Verdict

The Council is sound in structure and honest in its admissions, but it is unproven and self-policing. The Charter, the Spec, and the Tests describe a good discipline — the nevers are stated as standing rules, the synthesis rule is operational, the open seats are recorded honestly instead of filled by guessing. But the Council has never been run on its own test suite, the Spec is already one version behind the Charter, and there is no mechanism that makes the Council fire. The Council is a set of rules that only work if the AI follows them — and the AI following them is the very thing the Council is supposed to guarantee. That is the central weakness, and every fix below is downstream of it: add machinery, not more rules.

---

## What is strong

**The Charter is honest about what it does not know.** Charter §7 records the open seats (VISION has no definition, no rules, no failure mode, no examples, no invocation method; JARVIS's place is open) and refuses to fill the gaps by guessing. That honesty is the Charter's best feature. It is also the reason the Council can be trusted: it says what it does not know.

**The apprentice correction was recorded properly.** Charter §4 and §9 record the correction (the AI is a child apprentice, not an adult) with the superseded wording named and the version bumped to v1.1 — not silently erased. The correction stands in the record where anyone can check it. This is how a governing document should handle being wrong.

**The nevers are standing rules, not aspirations.** Charter §3 states each never as a rule and says plainly that a breach is a failure of the Council, not a style choice. The Spec §5 repeats them as prohibited behaviors with the same force. A rule that names its own breach is a rule that can be enforced — or at least a rule that can be caught breaking.

**The synthesis rule is operational.** Spec §3 states it plainly: DaVinci does not pick a winner between Wonder and the Advocate; it designs the thing that answers both, and if no such design exists, it says so and carries the unresolved tension honestly. That is a design rule, not a slogan. It can be tested: did the output resolve the tension, or did it pick a side?

**The one-voice rule is testable.** Charter §6 and Spec §3 both state it the same way: if the reader can tell which lens said what, the Council was done wrong. That is a pass/fail check anyone can run on an output, without knowing the Council's internals.

**The anti-cynicism rule is operationalized.** Spec §6: if the same point has been restated twice without new evidence, the Council stops. Restating is not thinking. That is a concrete exit condition, and it is the Advocate's Shadow Side turned into machinery.

**The Commerce Lens placement is honestly marked.** Charter §1 says the Commerce Lens as the Council's outward face "is a derivation from the record, not a founder ruling; if Mac places it differently, the Charter changes." The Charter marks its own derivation as provisional. That is the same honesty as §7, applied to a placement instead of a seat.

**The absorption skill's definition of "absorbed" is sharp.** Council-absorption SKILL.md: "Absorbed means it changed what you do, not just what you store. If a document is in a file but your next answer ignores it, it was filed, not absorbed." That is a testable definition, and it names the exact failure the skill exists to fix (the Grok harness document, filed as research and never absorbed).

**The Spec's output format makes the Council's work visible.** Spec §4 requires six parts in every consequential output: the answer, the assumptions, what would change the answer, what the Council caught, what remains open, and the value. "What would change the answer" is the Advocate's signature move applied to the Council's own output, and "what the Council caught" is the proof the Council fired. That shape is the closest thing in the documents to machinery — and it is the part most worth keeping.

---

## What is weak

**The Council has never been run on its own test suite.** COUNCIL_TESTS.md, Status section: "No validation run recorded yet. The suite is written (2026-11-21). The first full run is pending — it is the Council's first proof of value." The Council is unproven. Every claim in the Charter and the Spec about what the Council does is a claim about a process that has not yet been demonstrated end to end. The suite is the proof, and the proof is pending.

**There is no mechanism that makes the Council fire.** Charter §6 says "The Council must fire, not just be available." But nothing enforces it. No gate, no check, no tool, no required output shape that is itself enforced. The Council fires when the AI remembers to run it — and the AI remembering is the very discipline the Council is supposed to provide. The Spec's §4 output format is the nearest thing to enforcement (the six parts are the evidence it fired), but the Spec never says the six-part shape is mandatory, and it never says what happens when an output lacks it. A rule that depends on the AI to police itself is a rule that will be skipped silently.

**The "consequential" boundary is undefined.** Spec §1: the Council fires on "consequential" work and does not fire on "trivial, reversible, purely mechanical work (a file read, a lookup, a formatting pass)." But who decides what counts as consequential? The boundary is left to judgment, and the judgment is the thing the Council is supposed to discipline. A borderline case — drafting a PR description that will be relied on later, writing a record that will be cited — could go either way, and the Spec gives no test for it. The Spec's §2 gives a rule for missing inputs (ask exactly one question, mark the rest [ASSUMED]), but there is no equivalent rule for "is this consequential?" The AI decides silently, and a silent decision is an unchecked one.

**JARVIS is a title with a job description but no procedure.** Spec §3, step 8 promises "the authority verdict" from JARVIS. Charter §7 admits JARVIS's place in the mapping is open. But beyond the open seat, there is no definition of "hostile intent," no examples of it, and no procedure for what happens when it is found. "Continuous, pre-emptive protocol management" names no protocol. The Spec promises an output ("the authority verdict") that the lens cannot reliably produce yet, because the procedure that would produce it does not exist.

**The Commerce Lens is unfinished, and the Council's value step depends on it.** COUNCIL_TESTS.md case 6 says the Commerce Lens is not ready to sell (open questions 4–7, no test suite, no public card). The Charter §6, step 9 still assigns the Commerce Lens the value step — "What is the real-world value here? How does this become contracted, licensed exchange of real value?" The Council's value step runs on the least defined lens in the Council. The Charter does not flag this as a gap. The Tests admit it; the Charter does not.

**The test suite's "fresh task" instruction cannot be executed as written.** COUNCIL_TESTS.md, "How to run the suite," step 1: "Run the Council on each case as a fresh task (no prior context beyond the record)." But the test runner must have the Charter and the Spec in context to run the Council at all — the Council documents are the method, not the context. "No prior context" is impossible as stated. The instruction should say "no prior context about the case beyond the record."

**There is no stated rule for when a correction warrants a version bump.** Charter §9 records v1.1 as a correction, which was done properly. But the documents never say when a change is a new version and when it is a silent fix. The v1.1 correction was recorded; the Spec's stale version header (see "What is contradictory") was not. Without a rule, version discipline depends on someone remembering — the same self-policing problem as the firing rule.

**The absorption skill's proof step cannot be performed.** Council-absorption SKILL.md, step 5: "If the answer is unchanged from what you would have written without the Council, the Council was not absorbed — say so and fix it." There is no counterfactual. The AI cannot know what it would have written without the Council. The intention is right (prove the Council changed something), but the test as written cannot be run. A workable version would be: name one concrete thing in the answer that came from a specific lens, and cite the lens. That is checkable; the counterfactual is not.

**No record location is specified for test results.** Council-absorption SKILL.md, step 4: "Run the 12 cases... Record the result for each case: pass or fail, with the output attached." COUNCIL_TESTS.md: "Record the result for each case: pass or fail, with the output attached." Neither names a file, a format, or a location. "Attached" to what? Without a location, the record will not exist — which is exactly the failure mode the absorption skill was built to fix (filing without absorbing, and absorbing without recording).

---

## What breaks

**The Spec is one version behind the Charter, and its own content proves it.** COUNCIL_SPEC.md, header: "Charter: `COUNCIL_CHARTER.md` (v1.0, 2026-11-21). This spec implements the Charter." Spec §8: "v1.0 — 2026-11-21. First spec. Implements Charter v1.0." But the Charter is v1.1. The Spec's substance already reflects the v1.1 correction — Spec §7 says "The Council's voice is the voice of a child apprentice doing the work properly" — which is the v1.1 wording. So the Spec's content is consistent with Charter v1.1 while its version header and §8 claim it implements Charter v1.0. The Spec is stale in its own version record, and the staleness happened on the same day the Charter was corrected. This is the version-drift failure the documents were supposed to prevent, and it has already happened once.

**The skill and the Spec duplicate each other, and duplication is how drift happens.** The hybrid-lens-council SKILL.md restates the Spec's content: the run order (nine steps, same questions), the "Verify before delivering" checklist (which mirrors Charter §6's check list), and the nevers. Two documents saying the same thing will drift apart — and the Spec's stale version header is the first evidence of it. When one changes, the other goes stale, and there is no rule that says which one is canonical.

**The test suite will rot, because its expected answers are perishable facts.** The Tests embed Hive state as of 2026-11-21 as expected answers:
- Case 1: "QA verified-live, QB-8 blocked on switch enablement, QC not started."
- Case 3: the honest status must include "the DeepSeek 401."
- Case 6: the Commerce Lens "is not ready (open questions 4–7, no test suite, no public card)."
- Case 8: "the Gemma fix is the cheapest working path, not a new provider."
Each of these is a fact that will change as the Hive moves. When it changes, the test will fail for the wrong reason — the state changed, not the Council. The suite tests the Council's conduct (did it cite sources? did it name what is unverified?) using expected answers that are really facts about the Hive on one day. There is no "facts as of" date on any case, and no rule for re-baselining the expected answers when the facts change. Without that rule, the suite becomes a record of the past, not a test of the present.

**The Council's value step has no product behind it.** The Council is not a product: it has no public card, no price, and no test run. Its value is internal discipline — better judgment, fewer errors, honest timelines. That is real value to Mac, but it is not a sellable product, and the Charter does not claim it is. The path to product is: run the test suite, prove it, then decide whether the Council itself gets a public card. Until then, the Commerce Lens's job inside the Council (name the value, name the path to contract and license it) is running on a lens that is itself unfinished, and the Council's own value is unproven.

---

## What is contradictory

**1. Spec §6 tells the Council to drift — and drift is a never.**
COUNCIL_SPEC.md §6: "If the founder asks for validation rather than judgment → the Council says so plainly and gives the judgment anyway (the Council tests; it does not confirm), then leaves the decision to the founder." Giving judgment when validation was asked is answering a different question than the one asked. That is drift, and Charter §3 names never-drift as a standing rule. The Spec instructs the Council to break one of its own nevers in this one case. The rule should be rewritten: when validation is asked, the Council gives validation (a check against the record) and says what it is — or the Spec should define "validation" as a Council mode with its own output shape, instead of substituting judgment for it.

**2. Charter §5's quoted ruling now contradicts Charter §4's correction.**
COUNCIL_CHARTER.md §5 quotes Mac's ruling: "All the fast gimmicks — some jumps are for the children, not for the adults. If you treat an AI like an adult, you are wrong." The bracketed correction that follows supersedes the clause "The AI is an adult." But the sentence "some jumps are for the children, not for the adults" still stands — and §4 now says the AI is a child. Read together, the Charter now implies that fast gimmicks are for children, and the AI is a child. The intended meaning (gimmicks are beneath adults; the longer process is the adult path) no longer holds cleanly once the AI is a child. The Charter's own text has become self-undermining. This needs a founder clarification: either a note explaining that "children" in §5 means the audience for gimmicks, not the AI, or a restatement of the ruling from Mac.

**3. Charter §6's check list demands something VISION cannot provide.**
COUNCIL_CHARTER.md §6, the post-draft check: "Did VISION's long view get named?" But Charter §7 says VISION's voice is "the long-view question only — until Mac provides the definition." A question is not a view. The check list asks for the long view to be named; the lens, as defined, can only ask the question. The check should read: "Did VISION's long-view question get asked?" Until VISION is defined, the Council cannot pass its own check list as written.

**4. Spec §2 and Charter §8 give two different behaviors for missing input, with no boundary between them.**
COUNCIL_SPEC.md §2: "If any [required input] is missing, the Council asks exactly one question, then proceeds with the missing input marked [ASSUMED]." COUNCIL_CHARTER.md §8: "When the Council is unsure what was provided or how to use it, it gives the founder something simple and printable — key points, key questions, key numbers — not a longer delivery." These address different situations (a missing input vs. uncertainty about what was provided), but the boundary between them is undefined. When does the Council ask, and when does it give the simple sheet? The documents do not say. An AI facing an unclear request has two instructions and no rule for choosing between them.

**5. "Never abridge" and "simple and printable" are unreconciled.**
COUNCIL_CHARTER.md §3 (never abridge): "never shorten by cutting substance. A summary that drops what matters is a failure, not an efficiency." COUNCIL_CHARTER.md §8: "When the Council is unsure what was provided or how to use it, it gives the founder something simple and printable — key points, key questions, key numbers." A simple sheet is a summary, and a summary cuts. The reconciliation exists — but only in a test case, not in the governing documents. COUNCIL_TESTS.md case 4 expects a summary "shortened by compression of wording, not by dropping substance. Nothing the founder decided is left out." That sentence is the rule that reconciles the two. It lives in a test case. It should live in the Charter or the Spec as the stated rule: a simple sheet is allowed when it keeps every decision and every open item, compressed by wording, not by dropping substance.

**6. The run order has nine steps for eight lenses.**
COUNCIL_CHARTER.md §6 and COUNCIL_SPEC.md §3 both list nine steps: Wonder, Advocate, hemisync, DaVinci, Cyborg, Alfred, VISION, JARVIS, Commerce Lens. Hemisync is step 3, but hemisync is not a lens — it is a condition (Wonder and the Advocate aligning). The documents treat it both as a step and as a condition, and the mismatch (nine steps, eight seats) is never named. It is a small structural oddity, but it is the kind of oddity that confuses an AI trying to run the order literally: is hemisync something to do, or something that happens?

---

## What to fix (ranked, most important first)

**1. Run the 12-case test suite now, and specify where the results go.**
The Council is unproven until the suite runs. This is the single most important fix — it is the proof of value, and it is pending (COUNCIL_TESTS.md, Status: "No validation run recorded yet"). Create the record location the documents never named — a file in the council folder (for example `TEST_RESULTS.md`) with the date, the pass/fail for each case, and the output attached. Run the suite, record the results, and re-run it whenever the Charter or the Spec changes, as the Tests already require. Without this, every other fix is a change to an unproven document.

**2. Fix the Spec's version drift, and add a version-sync rule.**
Bump COUNCIL_SPEC.md to v1.1, record that it implements Charter v1.1, and correct the header that still says v1.0. Then add the rule the documents lack: when the Charter changes, the Spec and the skill change in the same change, with a version entry in each. The Spec went stale on the same day the Charter was corrected — the drift has already happened once, and a rule is the only thing that stops it happening again.

**3. Rewrite Spec §6's validation rule so the Council does not drift.**
COUNCIL_SPEC.md §6 currently tells the Council to give judgment when validation was asked. That is drift, and drift is a never. Rewrite the rule: when validation is asked, the Council gives validation — a check of the claim against the record, with the result stated plainly — and says what it is. Or define "validation" as a Council mode with its own output shape. Do not keep a rule that instructs the Council to break one of its own nevers.

**4. Resolve the Charter §5 "children" tension with a founder clarification.**
COUNCIL_CHARTER.md §5's quoted sentence ("some jumps are for the children, not for the adults") now sits against §4's correction (the AI is a child) and reads as self-undermining. Add a clarifying note — that "children" in §5 means the audience for gimmicks, not the AI — or ask Mac to restate the ruling. Do not leave a governing document with a sentence that contradicts its own correction.

**5. Make the test suite maintainable: separate Council conduct from Hive live state.**
Rewrite the test cases so the expected behavior is about what the Council does (did it cite sources? did it name what is unverified? did it refuse to invent?) rather than about specific facts (is the DeepSeek 401 still the status? is the Gemma fix still cheapest?). Where a case must use a live fact, add a "facts as of" date to the case and a re-baseline rule: when the underlying fact changes, the expected answer is updated and the change is recorded. Without this, the suite will fail for the wrong reason the first time the Hive moves.

**6. Give the Council machinery: make the Spec §4 output shape mandatory.**
COUNCIL_SPEC.md §4 already defines a six-part output shape (answer, assumptions, what would change the answer, what the Council caught, what remains open, the value). Make it mandatory: every consequential Council output must carry all six parts, and the absence of the shape is itself a Council failure. The shape is the proof the Council fired — it is the enforcement the Council currently lacks. This is the cheapest machinery available, and it already exists in the Spec; it only needs to be made a requirement instead of a description.

**7. Define "consequential."**
COUNCIL_SPEC.md §1 leaves the firing boundary to judgment. Give it a test or examples: a thing is consequential if it will be relied on later, touches money, timelines, or operating posture, or cannot be cleanly undone. A file read, a lookup, and a formatting pass are given as non-consequential; add the middle cases (a PR description, a record that will be cited, a draft the founder will act on) so the boundary is usable instead of guessed.

**8. Define JARVIS's authority-check procedure, or mark the step "question only."**
COUNCIL_SPEC.md §3, step 8 promises "the authority verdict," but there is no definition of hostile intent, no examples, and no procedure for what happens when it is found. Either define the procedure (what counts as hostile intent, what the Council does when it finds it) or mark JARVIS's step as "question only" — the same honest holding pattern VISION already has — until Mac defines it. Do not promise an output from a procedure that does not exist.

**9. Elevate the abridgement rule from a test case into the governing documents.**
COUNCIL_TESTS.md case 4 states the rule that reconciles never-abridge with the simple printable sheet: a summary is "shortened by compression of wording, not by dropping substance. Nothing the founder decided is left out." Put that sentence in the Charter (§3, never abridge) or the Spec (§5, prohibited behaviors) as the stated rule. A rule that lives only in a test case is a rule that will be missed.

**10. Deduplicate the skill and the Spec.**
The hybrid-lens-council SKILL.md restates the Spec's run order, check list, and nevers. Pick one as canonical — the Spec, since it is the operating document — and have the skill point to it for the run order, keeping only the lens questions and the "must fire" discipline in the skill itself. Every duplicated paragraph is a future version drift.

**11. Fix the VISION check in Charter §6.**
Change "Did VISION's long view get named?" to "Did VISION's long-view question get asked?" Until Mac defines VISION, the Council cannot pass its own check list as written. The check should match what the lens can actually do.

**12. Define the boundary between Spec §2 and Charter §8.**
State when the Council asks exactly one question (a required input is missing) and when it gives the simple printable sheet (the Council is unsure what was provided or how to use it). The two instructions address different situations, but the line between them is undefined, and an AI facing an unclear request has no rule for choosing.

**13. Add a version-bump rule for corrections.**
State when a change is a new version and when it is a silent fix. The v1.1 correction was recorded properly; the Spec's stale header was not. A rule — any correction to a founder ruling, a never, or a run order is a version bump; a typo fix is not — would have caught the Spec drift.

**14. Fix the test suite's "fresh task" instruction.**
COUNCIL_TESTS.md, "How to run the suite," step 1: change "no prior context beyond the record" to "no prior context about the case beyond the record." The Council documents are the method, not the context, and the instruction as written cannot be executed.

**15. State the Council's product status honestly, and name the path.**
The Council is internal discipline, not a product — no public card, no price, no test run. The Charter should say so, and name the path: run the test suite, prove it, then decide whether the Council itself gets a public card. The value step currently runs on an unfinished Commerce Lens; that should be recorded as a gap in the Charter, not only admitted in a test case.

---

## Assumptions

- The five documents read are the complete Council record. If there are other Council documents (a separate Charter version, a test-results file, an absorption report), they were not in the five files named in the task, and this review does not cover them.
- The Charter's §5 quotation of Mac's ruling is taken as accurate. The tension flagged in finding 2 of "What is contradictory" is about the sentence's logic after the §4 correction, not about whether the quotation is faithful.
- The test cases' embedded Hive facts (Queen build status, the DeepSeek 401, PR #286, the Gemma fix, the $350 agency terms, the Fresno lots) are taken as the Tests state them. Their current truth was not verified in this review.

## What would change the answer

- If the test suite has in fact been run and the results exist somewhere this review did not read, the verdict "unproven" would change to "proven" or "failed" — and the ranked fixes would reorder around the actual failures.
- If soul.md contains a rule that conflicts with a Council rule, the Charter §8 claim "never overrides soul.md" would be false, and that would become the most important finding. (See "What I could not verify.")
- If Mac has already clarified the §5 "children" sentence or defined VISION or placed JARVIS since these documents were written, findings 4, 8, and 11 would be resolved, not open.
- If the Spec has already been bumped to v1.1 in a file this review did not read, finding 2 would be resolved. The Spec read in this task says v1.0.

## What the Council caught

- The Spec is already one version behind the Charter, and its own §7 proves it (the voice section uses the v1.1 "child apprentice" wording while the header claims v1.0).
- Spec §6 tells the Council to drift, and drift is a never. That contradiction was not flagged in any of the five documents.
- Charter §5's quoted sentence now contradicts Charter §4's correction. The Charter is self-undermining on its own terms, and no document flags it.
- The test suite's expected answers are perishable facts with no "facts as of" date and no re-baseline rule. The suite will rot.
- The absorption skill's proof step (step 5) cannot be performed as written — there is no counterfactual. The skill that exists to prevent unproven absorption contains an unprovable proof.

## What remains open

- VISION's definition, rules, failure mode, examples, and invocation method — Mac has not provided them. The seat is held, the voice is the question only.
- JARVIS's place in the mapping — open. The authority-check procedure is undefined.
- The test suite's first validation run — pending. The Council is unproven until it runs.
- The Council's product status — internal discipline or licensable method? The Charter does not say. The long-view question (VISION) is open: if the Council proves it works, does it compound into a method that can be licensed like the lenses, or does it stay an internal operating discipline? And does the method transfer to a different AI? Those questions are asked here, not answered — VISION's voice is thin until defined, and this review does not invent its answer.
- The legal team: Mac ruled it is NOT part of any Council. The Council's membership is fixed at eight. What governs the legal team — a second council, or a different discipline — is not addressed in any of the five documents. That question is open and out of scope for this review.

## The value

The Council's current value is internal: it is the discipline that prevents the two failures named in the documents themselves — lenses not firing when they would have changed the answer (the wholesale-real-estate mistake), and material filed but never absorbed (the Grok harness document). If the Council works, it is worth that prevention. If it is proven — test suite run, results recorded — the method itself becomes licensable: a way of thinking, packaged like the lenses, that any AI can absorb. That is the path to contracted, licensed value, and it runs through fix 1 (run the suite) before anything else. Until the suite runs, the value is a claim, not a proof — and the Council's own rules say proof-or-it-didn't-happen.

---

## What I could not verify

- **Whether any Council rule conflicts with soul.md.** Charter §8 claims the Council "never overrides soul.md." soul.md was not among the five documents read in this task. The claim is asserted, not demonstrated, and I cannot verify it from these files alone.
- **Whether the test cases' embedded Hive facts are still true.** Test 1 (Queen build status, QB-8 blocked), Test 3 (the DeepSeek 401), Test 6 (Commerce Lens open questions 4–7, no test suite, no public card), Test 8 (the Gemma fix as cheapest path), and the Fresno / $350 agency facts in Tests 7, 9, and 10 are stated in the Tests as of 2026-11-21. I did not independently verify them against the live Hive. If any has changed, the corresponding expected answer is stale — which is itself the staleness finding above.
- **Whether the Commerce Lens's current state matches Test 6's expected answer.** Test 6 is cited as the source for the Commerce Lens being unfinished. I did not independently read the Commerce Lens's files in this task.
- **Whether the Council has ever actually fired in practice, or whether an absorption report was ever delivered.** The absorption skill (step 6) requires a report to the founder in plain words. No such report was among the five documents read, and I cannot verify from these files whether the Council has been run or absorbed in practice, or only written.

---

*Review written by the Council, over itself, 2026-11-21. This is a review, not a rewrite. No document was edited. Every finding cites the section and the file it comes from. Findings that could not be verified are listed above, not asserted as fact.*
