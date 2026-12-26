<!-- STATUS: PROPOSAL — NOT ADOPTED, no live wiring claimed · SNAPSHOT DATE: 2026-12-25 (PST) · SOURCE PIN: main 1699e765
MERGE EFFECT: filing only; adoption requires founder ratification. SOURCE GOVERNS on disagreement. -->

# Communication Layer Proposal — 2026-12-25

SUMMARIZED IN: docs/founder/README.md

## 4. Communication-layer design note (PROPOSAL ONLY — no live wiring claimed)

Ground truth from the audit: signal today flows entry → storage → commentary → receipt-of-commentary, and breaks at provider layer (1/8 healthy, gateway 500), Queen gate (switch 9 off by design, proposal id 121 pending since Nov 11), memory (brain store 0 writes, 63 decisions unread), routing (domain routing unflipped, QB-8 unrun), dispatch (Akosha summarizes, does not assign; Q-C campaign queue unbuilt; 1 unassigned task), execution/receipt (no commits/PRs/sends, no signed author/verifier/Queen chain, 0 examinations). Personas: 0 worker references. Identity: four disagreeing registries, duplicate Orchestrator, Kai El/Akosha/Elders missing from `docs/AGENT_REGISTRY.md`, Kai El unsignable, W7 signing parked. **Therefore: files in this package are a reading layer, not a communication channel the Queen/Kai El currently speak through.** The design below is how they *would* speak through files once the named organs exist; each element names its missing prerequisite. Nothing here flips a switch, builds dispatch, or claims the Queen has read anything.

### 4.1 Principle
Git files are the interim message bus because they are the only surface every provider can read and the Worker can serve (`docs/` static). But a file is a message only if it carries an envelope, a named writer, a named reader, and a receipt path. Commentary without those four is the fail-quiet illusion the audit indicted (12k update rows, 0 decisions).

### 4.2 Envelope (every message-file, all senders)
Front-matter/header: `id` (date + sender + sequence), `date`, `from` (identity-registry name — prerequisite: one registry, audit NEXT ACTION #8), `to` (Queen Nanuet / Kai El / Akosha / founder / named model), `type` (directive | proposal | needs-spec §3.2 | receipt | evidence | escalation), `status` (governing | proposal | snapshot), `tier` (PERMISSIONS 1/2/3), `cites` (founder outline / ANSWERED entry / summary §), `supersedes`, `expiry`, `receipt-required: yes/no`. No envelope = not a message; readers ignore it as commentary.

### 4.3 Who writes where (proposed; existing homes reused, no new inbox invented)
| Writer | Writes | Never writes |
|---|---|---|
| Founder | `docs/FOUNDER_ANSWERED` (canonical variant once ruled), ratification PRs, switch flips, merges | — (his hand is the gate) |
| Queen Nanuet | proposal reviews / approval-or-veto records against founder vision (prerequisite: switch 9 + Queen 100% sequence; today `queenReview()` never runs) | constitution, queue, thresholds, anything Tier 3 |
| Kai El | decided-answers surface, undecided-item escalations, execution receipts for decided jobs (prerequisite: identity-registry entry + signing identity, W7 unparked by founder; today 0/71 decided jobs live, unsignable) | invented answers — decided only, surfaces the rest |
| Akosha | dispatch assignments + queue state (prerequisite: Q-C built; today summarizes only) | decisions, approvals |
| Council / Legal lenses | signed lens findings attached to proposals (independent first opinions → anonymized review → chairman, per sweep #8; naive debate measurably reduces accuracy) | governing text; legal output always carries the educational-purposes line |
| Other models / operators | proposals + evidence + needs-spec responses under `docs/evidence/<date>/` or proposal paths named in the brief; absorption read-backs | governing files, queue/answered, soul.md/.queen/, workflows, root map (coordinator/founder only) |
| Verifier (≠ author) | verification section of the receipt, examination verdicts (external measurement, no self-scoring) | the work under test |

### 4.4 Receipts
Dec 10 rule governs: receipts are signed contracts — author signs, verifier signs separately, Queen checks against founder vision, founder's yes last. Receipt body: artifact path + hash, acceptance criteria (§3.2) with pass/fail per criterion, evidence links, what was not checked, done-ladder rung reached (never claim past it). Until W7 signing exists, "signed" means named identity + dated attestation in-file, explicitly labeled **unsigned-grade** — git commit identity alone is weak (duplicate identities exist) and must not be dressed as cryptographic proof. in-toto/DSSE envelopes (sweep Top-10 #6) are a proposal for the W7 spec, not adopted. A receipt with no verifier, or verifier = author, is commentary.

### 4.5 Founder gate in the channel
Tier 3 items arriving by file are escalations, not approvals: the file asks, the founder decides in ANSWERED or by merge, silence parks the item (never defaults to yes; silence-default rules are themselves an unratified draft trio — autonomy NEXT DECISION). Needs-specs state their tier and excluded gated steps (§3.2). Any message claiming founder approval without an ANSWERED citation or merged-PR citation is treated as unverified, however fluent.

### 4.6 Read-back / memory honesty
Filing ≠ Queen read it; merging ≠ brain write (brain store 0/0/0, `nanuetRecall` zero callers). The design's memory prerequisite is audit NEXT ACTION #6 (unify brain store vs `founder_decisions`, recall test passing) plus a live check that the Worker/Queen actually reads `docs/founder/README.md`. Until that check passes, every PR description says "filed for reading," never "the Hive now knows."

### 4.7 Build order for the channel (proposals, each his go)
One identity registry → envelope + receipt conventions adopted as operating doc → Q-C dispatch behind gates → W7 signing → memory recall test → first supervised receipted action (N=3 clean runs, 5 for money/outside contact, before any A5 privilege). This note files in PR-3 as proposal; adopting it is a separate founder decision.

---

