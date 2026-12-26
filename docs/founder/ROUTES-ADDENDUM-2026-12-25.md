<!-- STATUS: NON-GOVERNING until root-map wiring merges; needs-spec PROPOSAL · SNAPSHOT DATE: 2026-12-25 (PST) · SOURCE PIN: main 1699e765
MERGE EFFECT: filing only; adoption requires founder ratification. SOURCE GOVERNS on disagreement. -->

# Routes Addendum — 2026-12-25

Founder direction Dec 25 20:54 PST: navigation guides an entering AI to WHAT to build, HOW, WHAT to do, WHERE, WHERE to orchestrate and where NOT to; Hive briefs other models explicitly enough for founder-outlined output, not flop/slop; Founder Summary is compression layer, citations both directions.

## 3. PR-4 design — navigation that tells an entering AI what to build, how, what to do, where, and where not to orchestrate

Founder direction (Dec 25, 20:54 PST) is the spec for this section: the Founder's Directory Summary is the compression layer; navigation guides an entering AI to WHAT to build, HOW to build, WHAT to do, WHERE to do it, WHERE to orchestrate and where NOT to orchestrate; the Hive must be able to brief any other model explicitly enough that output matches what the founder outlined, not AI flop/slop; citations link summary↔sources both directions.

### 3.1 Routing guidance the addendum must carry (four questions, answered with pointers, not prose copies)

1. **WHAT to build** → `docs/FOUNDERS_VISION.md` (alignment test), Founder Summary §2/§5 (Queen 100% order Q-A→Q-B→Q-C, gateway first, Nov 13 halt + frontend-only partial lift), autonomy evidence for the missing-organs list. Rule stated in addendum: if it is not in the vision/queue/record, it is a proposal, not a build order; thinking out loud is not a task.
2. **HOW to build** → `PERMISSIONS.md` tiers, Summary §4/§7, `docs/operating/` (absorption before adopting anything, examination before claiming capability), done ladder (compiles → tested → wired → merged → deployed → verified-live; merged ≠ live), free-tier rule, receipts-as-contracts. Rule: no build without the loop review and his go covering named steps; read-only investigation exempt.
3. **WHAT to do / WHERE to do it** → route table (§3.4): each destination with purpose, status, and who may write there. Separation rule preserved: vision → FOUNDERS_VISION, open questions → queue, answered → answered, ideas → `docs/founder/ideas/`, about-me → `docs/founder/about-me/`, constitution → `soul.md` F-001–F-006, evidence → `docs/evidence/<date>/`, operating doctrine → `docs/operating/`, strategic inbox non-binding until moved to ACTIVE.
4. **WHERE to orchestrate / where NOT to orchestrate** → orchestrate: research, drafting, verification, examination prep, proposal-writing, evidence filing — Tier 1, parallel workstreams with a conductor ledger, one caller for rate-limited providers (the 429 lesson). Do NOT orchestrate: anything Tier 3 (money, accounts, legal, publishing as Hive/founder, external contact, deletions, constitution changes, switch flips), the constitution trap paths, queue/answered canonical files (read-only until his variant ruling), `.queen/` anything, workflow files, other models' governing files. Silence is never consent to Tier-3; a chat "yes" is not a decision until recorded. No switch flips itself (Q-026).

### 3.2 Needs-spec format — how the Hive briefs another model (anti-flop standard)

Every brief the Hive (Queen/Kai El/operator) sends another model uses this envelope; a brief missing a field is returned, not improvised around. This is the mechanism behind "exactly what the founder outlined": the founder's outline travels inside the brief, cited, and acceptance is checked against it.

```
NEEDS-SPEC
id / date / from (identity-registry name) / to (model or role)
status: PROPOSAL | FOUNDER-DIRECTED (cite ANSWERED entry or merged PR) 
task: one sentence, verb + object
founder outline: verbatim or cited (Summary § / ANSWERED Q- / vision §) — never paraphrased down
context pointers: exact repo paths to read first, in order (compression layer first, sources second)
inputs provided / inputs forbidden (e.g. no live GitHub — coordinator is sole caller)
output spec: exact artifact, format, length bound, file path it lands at
acceptance criteria: numbered, observable, checkable by a verifier who is not the author;
  pass line written before the run (examination-protocol rule)
anti-flop rules: no invented facts/identifiers/numbers; every claim cited or labeled
  [ESTIMATE]/[UNVERIFIED]/[LOCAL RECORD]; name gaps instead of filling them;
  separate observation from inference; state what was NOT checked
gates: permission tier; founder-gated steps named and excluded; what this brief does NOT authorize
receipt required: author signature block (§4.3); verifier named separately; founder yes last where gated
expiry: date after which this brief is stale and must be re-issued, not reused
```

Acceptance = verifier checks output against the numbered criteria and the cited founder outline, not against plausibility. Output that is fluent but uncited, unscoped, or silently gap-filled fails by definition — that is the flop/slop line, stated in the addendum so any entering model reads it before it writes anything.

### 3.3 Citation linkage, both directions (compression layer discipline)

- **Summary → sources:** every summary claim carries its source path (already true in the draft; PR-1 preserves it, with old-README citations re-pointed to the archive file). Local-record claims keep their flag until a repo source exists; the flag is removed only when the source lands, in the same PR that lands it.
- **Sources → summary:** each PR-2/PR-3 file header carries `SUMMARIZED IN: docs/founder/README.md §<n>` (or "not yet summarized — Gap §10 #<n>"), so a reader landing on a source can climb back to the compression layer, and a stale summary is detectable from either end.
- **Addendum as the link table:** `ROUTES-ADDENDUM-2026-12-25.md` holds the route rows (destination, purpose, status, summarized-in, write-who) in a form the coordinator can transcribe into `ROOT_MAP.md`/`root-map.json` verbatim once live copies are fetched — one transcription, no re-derivation.
- **Staleness rule:** when a source changes, the summary section citing it is stale until re-verified; the addendum's review trigger (§1.4) names who re-checks. Arrows are maintained or they lie (audit dead region #10).

### 3.4 Exact pointer text (for live-file edits, coordinator applies after fetch)

One line, top of root `README.md`, `AGENTS.md`, `CLAUDE.md` (replacing/competing with existing first-read orders only as the founder directs — PR-4 does not silently reorder his entry chain):

> Entering AI: start at `docs/founder/README.md` (compression layer), then `ROOT_MAP.md` for routes, then `PERMISSIONS.md` for gates. Evidence snapshots: `docs/evidence/`. Operating doctrine: `docs/operating/`. Snapshot dates govern; verify live before acting.

Route rows to add to the root map (destination — purpose — status): `docs/founder/README.md` — founder compression layer — non-governing summary, snapshot 2026-12-25; `docs/evidence/2026-12-25/` — audit+autonomy evidence — immutable snapshot; `docs/operating/` — absorption/world-scan/capability/examination — adopted posture + labeled proposals; `docs/founder/ROUTES-ADDENDUM-2026-12-25.md` — build/do/orchestrate routing + needs-spec — non-governing until wired. Plus map hygiene in the same edit: re-pin, root-count correction, "staged, not merged" header corrections (audit reconciliation #5). Front-door truth (README describing the dead FastAPI system as live, audit NEXT ACTION #4) is a separate founder-gated repair — PR-4's pointer line does not fix it and must not claim to.

---

