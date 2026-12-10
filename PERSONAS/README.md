# PERSONAS

The persona library, filed in THEHIVE on 2026-12-10 from the workspace
persona lens library (`~/workspace/lens-library/`).

## Layout

One file per persona, grouped so each collection stays together:

- `TheCouncil/` — all eight lenses, one file each, plus the Council's own
  papers (Charter, Spec, Tests, test results, adversarial results, hybrid
  review, audit). The Council is all eight lenses together, one voice.
- `LegalTeam/` — all seven legal lenses, one file each, plus the team's own
  papers (README, activation prompt, original prompt, hybrid review, test
  harness, test results, adversarial results, audit, v0.4 fixes draft).
  The legal team is separate from the Council.

Each `*-Persona.md` holds that persona's full set of artifacts, verbatim —
public card, human authorship, behavioral spec, test suite, changelog
(plus test results for the legal lenses). Nothing rewritten, nothing abridged.

## Founder decisions (2026-12-10)

- The real Devil's Advocate lens stays in the Council (`TheCouncil/`).
  The empty `Devils-Advocate-Persona.md` placeholder at this directory's
  root was scaffolding and is removed.
- The private behavioral spec (03) is included inside each persona file,
  by explicit founder decision: "you can place the private spec in the repo
  so each persona file holds them." The spec is marked PRIVATE / TRADE
  SECRET in the source library; THEHIVE is a public repo, so these files
  are public by that decision.

## Status (as filed)

- Devil's Advocate: five artifacts complete — shipping first. [MARKED — misleading: artifacts complete ≠ validated. The 10-case suite is unrun and the entry gate (10 cases + 10 real uses, 7/10 founder-confirmed catches) is unmet; price unvalidated until GO.] Childlike
  Wonder: five artifacts complete — shipping second. [MARKED — same: suite unrun, no real-use log; price unvalidated.]
- DaVinci, Cyborg, Alfred, JARVIS, Quantum Commerce: 02/03/05 done;
  01/04 pending (content incomplete) per the library README. VISION is a
  provisional shell only — no full definition yet; it cannot be sold until
  Mac defines it.
- Council: Charter + Spec v1.1; validation 12/12 and adversarial 12/12
  (2026-11-22, one tester — independent red team still owed). [MARKED — self-tested: run by one tester acting as the Council on its own cases; validates Council conduct only, no individual persona standalone.]
- Legal team v0.3. Every output carries: "This is not legal advice. It is
  for educational purposes only, even if it is right." Per-lens tests 71/73
  (2 failures are suite defects); adversarial 10/10; whole-team run PASS.
  [MARKED — self-tested: every run header names the runner as the lens itself, on its own cases; one tester, no independent run.]
  v0.4 fixes are queued as a draft, not applied. Attorney review and IP
  read still outstanding. Not wired to the Hive.

## Not yet filed

- Senior programmer (computer science / full-stack developer) and
  Sherlock: no persona artifacts exist for them yet. The senior programmer
  lives only as absorbed additions in the loop-review skill and the Council
  posture; Sherlock lives only as the Holmes seat in the Council record
  and in the old Jasper code. They are built from the record, or left out,
  on the founder's call — nothing invented.
