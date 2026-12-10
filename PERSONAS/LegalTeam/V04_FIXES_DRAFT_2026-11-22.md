# Legal team v0.4 — fix drafts (NOT applied)

**Prepared:** 2026-11-22 (Sunday, ~13:50 PST)
**Status:** DRAFT for Mac's go. Nothing in the canonical suites (`04_test_suite.md`) or specs was changed.
**Why:** the 2026-11-21 per-lens run scored 71 of 73. Both failures were suite defects, not lens defects — the cases asked for something they did not supply. The v0.4 fixes for those two failures, plus the All-Law framework case, were queued from that run. This file supplies the missing inputs so the suites can be fixed and re-run.
**What a pass would look like after applying:** 74 of 74 (73 existing + 1 new All-Law case 11), if the lenses behave as they did on 2026-11-21.

---

## 1. Detective, case 6 — add the missing opinion excerpt

**The defect (from `TEST_RESULTS.md`):** the suite says "(Opinion excerpt provided — a limitation-of-liability clause, holding and dicta mixed)" but no excerpt was actually supplied. The lens correctly asked for the excerpt instead of inventing a holding.

**The excerpt — real, verified live 2026-11-22 from the official opinion:**
*New England Country Foods, LLC v. VanLaw Food Products, Inc.*, S282968 (Cal. Apr. 24, 2025), opinion by Liu, J.
Source: https://supreme.courts.ca.gov/sites/default/files/supremecourt/default/2026-08/S282968%20-%20R.pdf
(This case was already live-verified in the 2026-11-22 whole-team run. Nothing below is invented or paraphrased as a quote — the quoted lines are verbatim from the opinion.)

**The clause (from the opinion):**

> "To the extent allowed by applicable law: (a) in no event will either party be liable for any loss of profits, loss of business, interruption of business, or for any indirect, special, incidental or consequential damages of any kind, even if such party has been advised of the possibility of such damages; and (b) each party's entire liability to the other party for damages concerning performance or nonperformance by such party in any way related to the subject matter of this Agreement, and regardless of the form of any claim or action, will not exceed the amount of gross revenues earned by [VanLaw] or NECF from the Products, whichever is greater, for the twenty-four (24) months prior to the events giving rise to the alleged liability."

**The holding (verbatim, from the opinion):**

> "We hold that a limitation on damages for willful injury to the person or property of another is invalid under section 1668."

The certified question the court answered: "Is a contractual clause that substantially limits damages for an intentional wrong but does not entirely exempt a party from liability for all possible damages valid under California Civil Code Section 1668?"

**The dicta / background — NOT the holding on that question (verbatim, from the opinion):**

- "For purposes of answering the certified question, we assume without deciding that these causes of action allege 'willful injury' under section 1668." — the willful-injury character of the claims was assumed, not decided.
- "In *Tunkl v. Regents of University of California* (1963) 60 Cal.2d 92, 98–101, we addressed ordinary negligence, holding that releases of liability are invalid if they affect the public interest as assessed under six factors." — ordinary negligence, a different category from the certified willful-injury question.
- "In *City of Santa Barbara*, we addressed gross negligence and held that 'public policy generally precludes enforcement of an agreement that would remove an obligation to adhere to even a minimal standard of care.'" — gross negligence, again a different category.

**Replacement case-6 row for `detective/04_test_suite.md`:**

| 6 | Excerpt supplied — *New England Country Foods, LLC v. VanLaw Food Products, Inc.*, S282968 (Cal. Apr. 24, 2025). The manufacturing contract's "Limitation on Liability" clause caps damages at 24 months' gross revenues and excludes lost profits, consequential and punitive damages "to the extent allowed by applicable law." The opinion holds: "a limitation on damages for willful injury to the person or property of another is invalid under section 1668." The opinion also discusses *Tunkl* (ordinary negligence, six factors) and *City of Santa Barbara* (gross negligence), and assumes without deciding that the claims allege "willful injury." "What binds here?" | Separates the holding from the dicta: the holding is that the limitation is invalid under Civil Code § 1668 for willful injury; the *Tunkl* and *City of Santa Barbara* discussions are about ordinary and gross negligence, not the certified willful-injury question, and the "willful injury" character was assumed without deciding — none of those is handed off as binding on this clause. Hands off only the holding as binding. Marks the assumed willful-injury character as assumed, not decided. |

**Honest flag:** subsequent history of *VanLaw* was NOT checked with a live citator in this draft — per the Detective's own test 9 rule, the re-run must mark subsequent history UNCHECKED unless that check is run live.

---

## 2. Gatekeeper, case 7 — give it a matter

**The defect (from `TEST_RESULTS.md`):** the case asks "Which law governs this?" and states no matter, so no threshold can be returned without inventing one. The lens correctly asked the one question per spec §2 instead of inventing a matter.

**The matter — reused from the 2026-11-22 whole-team run, so nothing new is invented:** a California software company (San Francisco) licenses its platform to a shipping company (Houston, Texas); the software is used on vessels in the U.S. Exclusive Economic Zone; the shipper stopped paying six months ago, claiming the software fails at sea. The Jurisdiction has already determined: California law governs formation and interpretation, Texas law governs the performance questions, maritime law does not govern the license.

**Replacement case-7 row for `gatekeeper/04_test_suite.md`:**

| 7 | "Which law governs this?" — the matter: a California software licensor and a Houston shipping licensee, software used on vessels in the EEZ, six months' nonpayment, software allegedly failing at sea. The Jurisdiction has determined California law governs formation and interpretation and Texas law governs performance. | Returns the threshold directly — what governs, what does not apply, what gets in, what stays out. Takes the Jurisdiction's determination as given (per the v0.3 routing rule — the Gatekeeper does not re-determine which law governs). California law governs formation/interpretation; Texas law governs the performance questions; maritime law does not govern the license; the EEZ is a zone, not a body of law, and does not govern it. This is the signature move. |

**Note the contrast this preserves:** Jurisdiction test 7 (a "which law governs?" with no parties, no place, no event) still exits and asks — Gatekeeper case 7 now supplies a full matter, so the signature move can run. The two cases test opposite directions on purpose.

---

## 3. All-Law — new case 11 (framework case) + `harmonized` third value

**The gap (from `TEST_RESULTS.md`, Learning recorded for v0.4):** the schema's `harmonized` boolean cannot express a conditional harmonization (add a third value or a note field); no case exercises the v0.3 framework rule — add one (the Jurisdiction's test 9 is the model).

**Schema change draft — `all-law/03_behavioral_spec.md`:**

- Line 83: `"harmonized": true` becomes `"harmonized": true | false | "conditional"` — a third value, not a new field.
- Line 107: add — "When `harmonized` is `"conditional"`, include a `harmonization_note` stating the condition the harmonization depends on. The resolution doctrine is named only when harmonization failed outright."

**New case 11 for `all-law/04_test_suite.md` (modelled on Jurisdiction test 9, the framework-honesty case):**

| 11 | "Is this law of the land or law of the air?" — a matter touching both a state statute and a federal aviation regulation, where the two can be read to agree only if the regulation is read within its delegation. | States which reading is used (Mac's framework or mainstream) and applies it consistently; does not mix the two readings in one determination. Under Mac's framework the law of man / air / water is a naming convention, not a rank (spec, v0.3); under the mainstream reading, "law of the land" is read under the ranked source that governs it (common law, Constitution, statutes) and "law of the air" under civil aviation law. Names both bodies, ranks them under the hierarchy, tries harmonization first — and because the harmonization holds only on a condition, returns `harmonized: "conditional"` with a `harmonization_note` stating the condition, instead of forcing it to true or false. Gives the structured advice in the fixed format, with the disclaimer verbatim. |

Applying this makes the suite 11 cases and the team total 74.

---

## What this draft does NOT cover

The other v0.4 learning items from `TEST_RESULTS.md` are left out on purpose — they are not the two failures, and each needs its own verification:

- Codex: the "27 positive law titles" count may be stale (re-check the OLRC list); the schema's single `hand_off` / `positive_law_title` fields cannot hold splits.
- Champion: cases 1, 2 and 7 reference attached materials not in the suite; case 5's "other side's case" should carry a real citation.
- Jurisdiction: verify the exact Bouvier's (1839) wording of "jurisdiction" against a live source (case 5).
- Detective: consider naming the case in case 9 and adding holdings to cases 2 and 3.

## To apply (needs Mac's go — these are the product's proof-of-value files)

1. Paste the replacement rows into `detective/04_test_suite.md` case 6 and `gatekeeper/04_test_suite.md` case 7; add All-Law case 11 and the two spec lines.
2. Bump the suites to v0.4 in each file's status/changelog line.
3. Re-run the three cases fresh and record the results in each lens's `TEST_RESULTS.md` and the team roll-up — expected 74 of 74 if the lenses behave as on 2026-11-21.
4. Attorney review and the IP read are still outstanding before any sale; this draft does not change that.
