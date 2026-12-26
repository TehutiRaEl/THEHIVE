<!-- STATUS: EVIDENCE SNAPSHOT — immutable, non-governing · SNAPSHOT DATE: 2026-12-25 (PST) · SOURCE PIN: main 1699e765
MERGE EFFECT: filing only; merge does not ratify proposals/local-record claims herein (see PR description).
SOURCE GOVERNS: where this file and a cited source disagree, the cited source governs. SUMMARIZED IN: docs/founder/README.md -->

# Workstream 4 — Legal Team Governance Completeness Audit
## TehutiRaEl/THEHIVE, Dec 25 2026, read-only

> This is not legal advice. It is for educational purposes only, even if it is right.

**Lenses:** Elite Legal Team — Jurisdiction (which document governs), Gatekeeper
(whose rules govern the room), Codex (what the text actually says), Detective
(provenance/precedent in the record), Champion (strongest repair path),
All-Law (whole-system check), Admiral (no maritime matter in this workstream;
no finding). Absorption v2 applied: studied part by part against Lord Ra L's
existing system; nothing adopted, everything gated for his go.

## Evidence basis and honest limit — read first

- GitHub connector: `status` returned connected, then `list-tools` returned
  **HTTP 429 (too many requests)**. Per standing rate-limit rule that is a hard
  stop for GitHub in this task; no retry and no alternate GitHub route was used.
  **Live repo state on Dec 25 was therefore NOT verified in this workstream.**
- Repo evidence below is from the newest local snapshot on this machine,
  `[local workspace path]` (Nov 15 2026, merge of PR #251), read as
  plain text only, plus the Dec record in `~/MEMORY.md` (main tip 1699e765,
  PR #335, Dec 12; 0 open PRs, 27 open issues, Dec 25 briefing) and the task's
  known-state brief. Every finding that could have changed between Nov 15 and
  Dec 25 is marked **[re-verify live]**.
- No pushes, PRs, merges, or edits were made. `.queen/soul.md` content was not
  opened; workflow files were read as text, never run or changed.
- Secrets scan was by filename and token-shape pattern, locations only. No
  secret value is reproduced anywhere in this report.

## Findings, ranked by severity

### 1. CRITICAL — Two constitution workflows point in opposite directions; one can overwrite the canonical constitution
- **Evidence:** `.github/workflows/constitution-receive.yml` — on any push to
  main touching `.queen/soul.md`, it regenerates root `soul.md`'s Preamble /
  Fixed Laws / Mutable Laws sections **from** `.queen/soul.md` and commits as
  "Sovereign Hive Bot" with `contents: write`. Its own header admits the
  unresolved overlap: `.github/workflows/constitution-sync.yml` does the
  opposite (root `soul.md` is canonical, dispatched out to colonies) and both
  write the same `soul_md_hash` field in `.queen/hive.yml` from different
  files. MEMORY.md (Dec) confirms the trap is still armed and doubled, and
  orders: don't change the workflows or either soul.md without his direction.
- **Why it matters [Jurisdiction/Gatekeeper]:** The constitution has two
  competing sources of truth and an automated writer. A single push touching
  `.queen/soul.md` — including a bundled or accidental one — silently rewrites
  the fixed laws in root `soul.md`, bypassing F-005 Clause 3 (founder proposes,
  own PR, never bundled). The bot commit also masks provenance: history shows
  the bot, not the human decision.
- **Repair proposal (his go required):** Founder decision naming ONE canonical
  source; disable or delete the losing workflow in its own PR; until then,
  treat any `.queen/soul.md` push as a founder-gated act. This is the Dec 6
  "constitution needs its own harness" order, still unwired. **[re-verify live]**

### 2. HIGH — GOVERNANCE.md claims F-007–F-013 as constitution; soul.md ratifies only F-001–F-006. Two of the unratified articles move money.
- **Evidence:** `soul.md` Fixed Laws end at F-006. `docs/GOVERNANCE.md` titles
  itself "FULL CONSTITUTION … F‑001 through F‑011" yet contains articles
  through **F‑013** (F‑007 Agent Valuation, F‑008 Spore of Becoming, F‑009
  Equality/Roadmap, F‑010 Purpose/Mentorship/Commerce, F‑011 Queen's Recursive
  Wisdom, **F‑012 Founder's Phase Allocation — founder share 32–46% of real
  revenue, self-described as "Fixed"**, **F‑013 Founder Loyalty & Tribute**).
  F‑012F claims "the Hive's constitutional validator enforces" the bounds and
  prescribes amendment by mutable-law process — contradicting F-005 Clause 3.
  soul.md F-005 Clause 3 already declares GOVERNANCE.md's F-005D/E/F unratified
  and rankless; by the same rule F-007–F-013 hold no rank. MEMORY.md agrees:
  "Canonical laws are F-001–F-006 only; F-007+ are claimed/proposed/operational."
- **Why it matters [Codex/All-Law]:** Anyone — agent, buyer, collaborator,
  court — reading the public repo meets a "FULL CONSTITUTION" whose money
  articles were never ratified through the constitution's own process. If
  revenue ever flows citing F-012, the allocation rests on unratified text.
  The internal title (F-011) vs body (F-013) mismatch also proves the file
  grows without a ratification gate.
- **Repair proposal (his go required):** Either ratify F-007–F-013 properly
  (founder proposes, own PR per law or per batch as he rules, recorded in
  FOUNDER_ANSWERED) or demote GOVERNANCE.md in its own header to "proposed /
  unratified expansion — soul.md F-001–F-006 govern." Until one happens, no
  agent should cite F-007+ as law. **[re-verify live]**

### 3. HIGH — MIT license grants everyone the right to use, sell, and sublicense the whole public repo — including material he treats as his asset
- **Evidence:** Root `LICENSE` (Nov snapshot): "MIT License, Copyright (c) 2026
  Sovereign Hive Collective," granting use/copy/modify/merge/publish/
  distribute/sublicense/**sell** with only a notice condition, "AS IS" no
  warranty. README.md contains no license or rights-reserved statement
  countering it. MEMORY.md: repo is public; private persona specs (PERSONAS/,
  filed Dec 10) are public **by his explicit Dec 10 decision**; "everything he
  provides is his data/asset; nothing sold, shared, or packaged without his
  say-so"; DC IP needs a legal read before sale; no attorney review yet.
- **Why it matters [Champion/Gatekeeper]:** Public + MIT is not "visible but
  mine" — it is a standing grant to the world, and it likely covers the
  persona specs filed Dec 10 unless they carry their own terms. The copyright
  holder named ("Sovereign Hive Collective") is not Lord Ra L personally,
  which muddies who can enforce or relicense. MIT's no-warranty clause helps
  liability; it does nothing for IP control. Whether he intended MIT is not in
  the record checked — that gap is itself the finding.
- **Repair proposal (his go required):** Founder ruling on intended license
  (keep MIT knowingly / replace with all-rights-reserved / split: code MIT,
  personas & lore reserved), correct the copyright holder, add per-folder
  terms for PERSONAS/ if reserved. Attorney read before any sale, per the
  standing gate. **[re-verify live — LICENSE and PERSONAS/ terms as of Dec 25]**

### 4. HIGH — Permissions tiers are prose, not mechanism. Nothing in the repo can stop a Tier-3 act.
- **Evidence:** `PERMISSIONS.md` is well-formed prose (Tier 1 autonomous /
  Tier 2 propose-only / Tier 3 founder-only, governed by F-001–F-006, ambiguity
  resolves upward, amending it is itself Tier 3). But: no `CODEOWNERS` file
  exists in the snapshot; `.github/workflows/governance-advisory.yml` is
  explicitly advisory — `continue-on-error: true`, warnings only, `exit 0`;
  `docs/BRANCH_PROTECTION.md` (Aug 7) is a *recipe* for settings the founder
  must switch on, written because "a rule a session can forget is not a rule,"
  and records that unmerged branch code was then serving production. No code
  gate was found that classifies an action by tier and blocks Tier 3; the
  README's `POST /v11/validate` constitutional-validation claim has no matching
  validator route found in `worker/src` by text search. MEMORY.md Dec state:
  only NANUET_BRAIN_WRITE is on; no switch flips itself (Q-026) — a rule, not
  yet a mechanism.
- **Why it matters [Detective/Gatekeeper]:** Enforceability rests entirely on
  each agent choosing to obey. That is exactly the failure mode BRANCH_PROTECTION.md
  already documented once. For money/accounts/legal acts, prose + goodwill is
  the whole fence.
- **Repair proposal (his go required):** Founder flips branch protection per
  the existing recipe (his dashboard act), add CODEOWNERS for soul.md /
  PERMISSIONS.md / workflows, make governance-advisory blocking for
  constitution-path changes, and either build `/v11/validate` or strike the
  README claim. Verify live settings first — they may already be on.
  **[re-verify live: branch protection, CODEOWNERS, required checks]**

### 5. HIGH — Public repo + PAT-distribution machinery: credential exposure surface
- **Evidence (locations only, no values):** Workflows `distribute-pat.yml`,
  `grok-pat-distribute.yml`, and `constitution-sync.yml` (needs `secrets.PAT`,
  repo scope, seeded into colonies) exist in the snapshot.
  `Project_file/Founders Visonary Folder/SKILLS/skill-pat-distribution-and-secrets.md`
  documents PAT distribution. Token-shape pattern hits in the tree were
  confined to scanner/test/redaction files
  (`skills-library/engineering-team/skills/senior-security/scripts/secret_scanner.py`,
  `skills-library/engineering/skills/skill-tester/tests/test_security_scorer.py`,
  `skills-library/engineering/terraform-patterns/skills/terraform-patterns/scripts/tf_security_scanner.py`,
  `skills-library/productivity/handoff/skills/handoff/references/redaction_checklist.md`,
  `.../scripts/redaction_linter.py`) — consistent with patterns/fixtures, **not
  confirmed live secrets**. Only `.env*.example` / `.dev.vars.example` files
  present; `.gitignore` covers `.env`, `.env.local`, `*.pem`, `*.key`,
  `.dev.vars`. MEMORY.md: a revoked PAT sits in TAU logs (never re-add);
  Cloudflare tokens dead, D1 token expired Dec 6, several provider keys 401.
- **Why it matters [Gatekeeper]:** In a public repo, a PAT with repo scope
  distributed to multiple colony repos multiplies blast radius: one leaked
  colony secret reaches the constitution repo. Revoked/expired tokens in
  history remain readable forever in a public repo — revocation, not deletion,
  is the only remedy, and it must be confirmed per token.
- **Repair proposal (his go required):** Run GitHub secret scanning live
  (connector exposes `run_secret_scanning`; blocked today by the 429),
  confirm every historical token is revoked at the provider, prefer
  fine-grained short-lived tokens over a distributed PAT, and keep the
  PAT-distribution skill doc out of the public tree or accept its disclosure
  knowingly. **[re-verify live]**

### 6. MEDIUM — Constitution chain is half-built: one derived view is correct, the rest is unwired
- **Evidence:** `docs/CONSTITUTION.md` is the model link — header declares it a
  generated, derived view of `soul.md`, names XR-Q29 (decided 2026-11-12),
  lists F-001–F-006, carries the source hash and regeneration command.
  `docs/GOVERNANCE.md` has no such header and contradicts the source (Finding
  2). `docs/founder/README.md` (created 2026-11-13 by founder order) states
  the reading rules (check FOUNDER_ANSWERED first; chat yes ≠ decision) but
  nothing mechanically chains soul.md → GOVERNANCE.md → founder directory, per
  the Dec 6 order MEMORY.md records as "wiring not done."
- **Which document wins today [Jurisdiction]:** By the texts themselves:
  soul.md F-001–F-006 > founder decisions recorded in FOUNDER_ANSWERED /
  merged ratification PRs > mutable laws > everything else, which "holds no
  rank" (F-005 Clauses 1, 5). GOVERNANCE.md F-007+ and any unrecorded chat yes
  lose every conflict. The problem is not the hierarchy — F-005 is unusually
  complete (collisions, amendment, resolver, exercise, enforcement clauses) —
  the problem is that the losing documents don't say they lose.
- **Repair proposal (his go required):** Give GOVERNANCE.md the same derived/
  status header treatment as CONSTITUTION.md; add a one-page chain map
  (soul.md → CONSTITUTION.md view → GOVERNANCE.md status → founder directory)
  linked from README; generate or hash-check the view in CI so drift fails a
  check instead of accumulating.

### 7. MEDIUM — Provenance: duplicate FOUNDER_QUEUE variants and decision-record drift
- **Evidence:** Snapshot contains exactly one `docs/FOUNDER_QUEUE` and one
  `docs/FOUNDER_ANSWERED`. MEMORY.md Dec 12–15 records "Gate 1/2, FOUNDER_QUEUE
  variant his" among open items, and Dec 25: founder queue/answered/charter
  unchanged, Q-001–Q-010 decided. F-005 Clause 1 makes FOUNDER_ANSWERED the
  decision record; absorption skill adds: "A chat yes is not a founder
  decision until it is recorded in FOUNDER_ANSWERED or by a merged
  ratification PR." Multiple stale local copies/variants exist in this
  workspace (not the repo) — a local provenance hazard, not a repo one.
- **Why it matters [Detective]:** If a second queue variant lives in the repo
  now, two records can each claim to be the founder's queue, and F-005 gives
  no tiebreak between two queues — only between decisions.
- **Repair proposal (his go required):** Confirm live that one canonical
  FOUNDER_QUEUE exists; any variant gets renamed/archived with a pointer to
  the canonical file. **[re-verify live]**

### 8. MEDIUM — Public constitutional promises read as consumer commitments
- **Evidence:** soul.md F-001 promises data deletion "within 5 minutes"
  (rate-limited), data sale, wealth methods; F-003 decline/alternatives;
  F-004 explainability for "every decision that affects the user"; mutable
  law fixes a 70/20/10 revenue split. These sit in a public, MIT-licensed
  repo with no terms of service, privacy policy, or entity behind them found
  in the snapshot; PERMISSIONS.md itself requires qualified counsel for
  Tier-3 legal weight, and MEMORY.md records no attorney review and no
  entity/insurance yet.
- **Why it matters [All-Law/Champion]:** Aspirational law and operative
  promise are the same text here. The day a real user relies on F-001/F-004,
  the gap between promise and mechanism (Finding 4) becomes a liability
  question, not a philosophy question.
- **Repair proposal (his go required):** Before any public user-facing launch:
  attorney-reviewed terms/privacy documents that state which constitutional
  articles are operative commitments vs internal governance. No launch gate
  crossed in this audit; this is sequencing, not alarm.

### 9. LOW — Internal inconsistencies that erode citability
- GOVERNANCE.md title says F-001–F-011; body runs to F-013 (Finding 2).
- `.gitignoreb` sits beside `.gitignore` at root — a dead duplicate that
  protects nothing.
- README claims constitutional validation via `/v11/validate`; no such route
  found in worker source by text search (Finding 4). **[re-verify live]**
- **Repair proposal (his go required):** One hygiene PR, founder-approved,
  after Findings 1–4 are ruled on — not before, so cleanup doesn't mask the
  structural decisions.

## What is sound (absorption judgment — already governing)
- F-005's nine clauses are a genuinely complete conflict/amendment/resolver
  system; most governance failures above are failures to *obey* it, not gaps
  in it.
- `docs/CONSTITUTION.md` derived-view pattern (hash, source, regeneration) is
  the correct chain link and the template for fixing GOVERNANCE.md.
- PERMISSIONS.md tier definitions and the upward-resolution rule are clear;
  they need mechanism, not rewriting.
- `.gitignore` secret coverage and example-only env files are correct hygiene.
- The Dec 10 decision to make persona specs public was his explicit call;
  this audit flags the license consequence (Finding 3), not the decision.

## Open questions for Lord Ra L (one at a time, in order)
1. Which soul.md is canonical — root or `.queen/` — and may the losing
   workflow be disabled? (Finding 1; blocks the rest.)
2. F-007–F-013: ratify, or demote GOVERNANCE.md to unratified proposal?
   (Finding 2.)
3. Is MIT the intended license for the whole public repo, personas included?
   (Finding 3.)

## Re-verification owed when GitHub rate limit clears
Live tree at main tip (1699e765 per Dec 25 briefing): LICENSE text, PERSONAS/
terms, CODEOWNERS, branch protection/rulesets, both constitution workflows'
current form, FOUNDER_QUEUE variants, secret-scanning run, `/v11/validate`
existence. Until then, Nov 15 snapshot findings stand as labeled.

> This is not legal advice. It is for educational purposes only, even if it is right.
