# Platform Registry (W1)

**Version:** 1.0-staging · **Date:** 2026-12-12 · **Main tip at staging:** `0700ee8ed896421fe8743db83e91097d931ff246`
**Status:** staged, not merged, not deployed, not verified-live. Founder merge is the recording step.
**Design source:** `DESIGN.md` §17 M2 + §18 W1 (state-of-the-art-system, 2026-12-06).

## Two registries, two axes

This registry sits **beside** the role registry (`docs/AGENT_REGISTRY.md`, 30 roles) and the
agent registry (`harness/agent_registry.json`, 20 entries). Roles answer *who does the work*;
platforms answer *which minds can do it*. Neither replaces the other (M2). A role claim never
masquerades as a platform capability.

## The six platforms — source

The exact six are recovered from the TAU record, not invented:
`tau-placement-workforce18/CHATGPT-HARNESS-PIECE-5-SIX-PLATFORMS-2026-12-09.md` §1 (table of
the six registered platforms, pasted by Lord Ra L 2026-12-09), corroborated by
`PHASE1_VERIFICATION_2026-12-05.md` (TAU `ai/workforce/PLATFORM_REGISTRY.md`, 6 entries,
7 evidence labels, all "Not yet tested by this harness") and DESIGN.md M2/W1.

| # | Platform | Provider | Provider-documented surface (discovery lead only) | Evidence label | Harness status |
|---|---|---|---|---|---|
| 1 | ChatGPT | OpenAI | Function calling, web search, MCP, shell, computer use, agent tooling (provider docs, per TAU record) | Provider-documented | Not yet tested by this harness |
| 2 | Claude | Anthropic | Tool use and external integrations (provider docs, per TAU record) | Provider-documented | Not yet tested by this harness |
| 3 | Grok | xAI | Web search, X search, code execution, function calling (provider docs, per TAU record) | Provider-documented | Not yet tested by this harness |
| 4 | Mistral | Mistral AI | Agents, web search, code execution, custom functions (provider docs, per TAU record) | Provider-documented | Not yet tested by this harness |
| 5 | DeepSeek | DeepSeek | Tool calling and model-specific capability metadata (provider docs, per TAU record) | Provider-documented | Not yet tested by this harness |
| 6 | Muse | **UNRESOLVED** (pending identification in the TAU registry; DESIGN.md D-H4) | Unknown — no provider-documented surface recorded | Unknown | Not yet tested by this harness |

Provider-documented features are **not proof** a feature is available in the particular session
entering this repo. No entry above claims a demonstrated capability. Capability confidence moves
only on a recorded assessment (`docs/CAPABILITY_ASSESSMENT.md`, ledger
`docs/capability-ledger.json` — currently zero assessments).

## The seven evidence labels

Recovered verbatim from `PHASE1_VERIFICATION_2026-12-05.md`:

1. **Provider-documented** — the provider's own docs describe it; a discovery lead only.
2. **Session-observed** — seen working in one named session; not yet a tested result.
3. **Demonstrated** — shown by a recorded assessment with evidence (self-assessed unless validated).
4. **Independently-validated** — a second AI or human reviewer checked the original task/output.
5. **Unverified** — claimed (e.g. self-claim) with no evidence on record; low-risk exploratory work only.
6. **Unavailable** — known not available in this environment (named blocker, dated).
7. **Unknown** — no information on record; never filled by guessing.

Every platform entry and every capability claim in this repo carries one of these labels.
Zero capability claims without evidence (ledger pass line P10).

## Rules

- **No brand rankings, ever.** This registry is an evidence ledger, not a leaderboard
  (DESIGN.md M10). No platform is ranked above another as a standing fact.
- Routing preference order (M4, layered above the domain router): session-demonstrated →
  independently-validated → work history → provider-documented lead → unverified self-claim
  (low-risk only). With zero assessments, items 1–3 are empty for all six.
- Muse's provider/product identity stays UNRESOLVED here until the founder or product
  metadata supplies it (D-H4) — even though other Hive records name the operator, this
  registry does not silently resolve what its source left open.
- Updates require a dated evidence record; a label upgrade without one is drift.
