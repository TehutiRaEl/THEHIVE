# Gateway build — F5 (2026-12-10)

**Status:** PR only. Not merged, not deployed.  
**Go:** Lord Ra L, voice call 2026-12-10 ~15:15 PST, covering exactly the steps
in the loop review + preamble shown at ~15:14 PST.  
**Halt scope:** FE-012 (decided 2026-11-19, on main in `docs/FOUNDER_ANSWERED`):
the halt is lifted for ALL command-center work already scoped, back end
included, and only for that. The gateway is F5 scoped work (front-end master
plan §F5); the Worker route is exactly "a route the command center itself
calls". Q-025 (Gateway G1–G4) remains open as the batch's own founder gate
for CLOSING F5 — this build does not close it. Deploy is NOT in scope.

## What changed (4 files)

| File | Change |
| --- | --- |
| `worker/src/index.js` | Gateway section (+~240 lines): `GATEWAY_FREE_PROVIDERS`, `GATEWAY_EXCLUDED`, `GATEWAY_DAILY_CAPS`, `gatewayOrder`, `gatewayLedgerOk`, `gatewayGenerate`, `gatewayHealth`; D1 tables `gateway_receipts` + `gateway_usage`; routes `GET /v11/gateway/health` (public diagnostic) and `POST /v11/gateway/chat` (founder-only, 30/min/IP); both listed in `/debug/endpoints`. |
| `worker/test/gateway.test.js` | New. 17 tests, pass rules R1–R10 written in the file header before running. |
| `docs/gateway-console.html` | Rewired: chat goes to `POST /v11/gateway/chat`; provider dropdown driven by `GET /v11/gateway/health`; founder key session-only; provider-key storage deleted (see below). |
| `docs/GATEWAY_BUILD_2026-12-10.md` | This note. |

`frontend/src/components/kai-os/GatewayConsoleOverlay.tsx` needs no change —
it frames `/gateway-console.html`, which is served same-origin from `docs/`.

## Design — the honest version

**Rotation is free-tier only.** The gateway rotates over providers verified
as free in the free-tier harness (2026-12-06): Workers AI, Groq, OpenRouter.
Everything else in the roster is EXCLUDED with its reason named in
`GATEWAY_EXCLUDED`, never silently called and never silently paid for:

- `deepseek` — dead One secret (HTTP 401 on every call, verified live
  2026-12-09/10). Excluded until the founder replaces the `MUSE_LOCAL_MCP`
  value in the Secrets Store; free again (1M calls) once fixed.
- `claude` — paid-only API, out of free rotation. The gateway never spends money.
- `mistral` — free tier ended, out of free rotation.
- `openai`, `kimi` — no verified free tier on record **[ASSUMED paid]**.
  Added to the free list only once a free path is verified.

Exclusion is data, not code: adding a provider back is a one-line change
plus a founder decision. Gemini is a future free lane — it is not in the
Worker's provider roster yet, so there is nothing to wire here.

**Live today the rotation is single-provider.** Only Workers AI answers
(10,000/day, 300/min). Groq joins at +1,000/day once the founder rotates its
key; OpenRouter at 50/day. This is stated in the health endpoint and in the
console — never claimed as unlimited. Wording rule (F5): "tiered fallback
within limits".

**Fail closed, in this order:**
1. No receipt trail, no spend. If `gateway_receipts` / `gateway_usage` are
   missing or unwritable, the chat route refuses with 503 before any
   provider is called.
2. Idempotency. The same `requestId` twice returns the stored receipt +
   text without calling any provider — one spend, not two.
3. Caps. Daily caps per free provider (`workers-ai` 1000, `groq` 500,
   `openrouter` 40) sit below the real free tiers, so a bug can never burn
   a whole tier in a day. A capped provider is skipped for the day.
4. Reserve-then-spend. One usage row is written BEFORE the provider is
   called, so a spend is never unrecorded. A failed reservation stops the
   rotation cold.
5. No fabrication. If every provider fails, the route returns 503 with the
   real failure reasons — never an invented answer.

**Receipts.** Every call returns a receipt: `receipt_id`, `request_id`,
`provider`, `attempts` (each provider tried, with the real failure reason
read back from `provider_health`), `usage` (real token counts, `null` for
Workers AI — never a fabricated zero), `created_at`, `replayed`, `stored`.

**Keys.** Provider keys live only in the Cloudflare Secrets Store, read
through Worker env bindings. The console never sees a provider key — only
bound/unbound flags from the health endpoint. The founder key is session-only
(`sessionStorage`, this tab, forgotten on close), never `localStorage`.

**Console rewire.** Deleted: the direct-provider `GATEWAYS` config, the
Asia-Pacific templates, the Model ID field (the Worker pins models per
provider — a model box the Worker ignores would be a dead control, FE-013
rule), the custom Base URL field, and the provider API-key panel. First load
purges any provider keys the old page stored in `localStorage`
(`sovereignHive.gatewayState.v1` is removed; only the selected provider is
kept, under v2). The keyless Tool Registry (Wikipedia, Hacker News, OpenAlex,
DuckDuckGo) is untouched. The orchestrator's `deep research` synthesis now
makes one gateway call instead of dialling each provider from the browser.

## Tests — evidence

Pass rules R1–R10 written in `worker/test/gateway.test.js` before running.
Run 2026-12-10 in staging (`node --test worker/test/gateway.test.js`):

- **17 tests, 17 pass, 0 fail.** R1 order excludes dead/paid providers
  (even `only:'deepseek'` / `only:'claude'` → `[]`); R2 unbound removed;
  R3 recently-failed sorts last; R4 fail-closed, no eligible provider,
  fetch never called; R5 fail-closed, ledger down (DB undefined and a
  throwing DB), fetch never called; R6 idempotency (replay returns the
  stored text, fetch called once, one usage reservation); R7 caps (capped
  provider skipped; all capped → `no-provider`, no fetch); R8 receipt
  (groq 500 then Workers AI answers, attempts carry the real HTTP 500
  reason, usage `null` passed through); R9 rollback (after a gateway
  refusal the real `generate()` still answers); R10 DeepSeek never called
  (fetch stub throws if One is touched).

Full suite (`node --test worker/test/*.test.js`, 25 files from main):
**464 tests, 454 pass, 10 fail — the same 10 failures as the pristine
`index.js` baseline (448 tests, 437 pass, 11 fail, the 11th being
`gateway.test.js` itself, which cannot import functions that do not exist
yet).** The 10 are all pre-existing staging gaps — tests that read real repo
files absent from the staging dir (`soul.md`, `docs/CONSTITUTION.md`,
`docs/FOUNDER_ANSWERED`, `docs/ventures/manifest.json`,
`worker/schema/nanuet-brain.sql`, `docs/SECURITY_DEEP_PASS.md`,
`worker/test/fixtures/domain-routing-corpus.json`) — not regressions.
Failure-name sets verified identical between baseline and modified runs.
`node --check` passes on `worker/src/index.js` and on the console's script.

## What still needs Lord Ra L

1. **Merge this PR** (his call; never self-merged).
2. **D1 token renewal** (expired 2026-12-06) — his dashboard step; the new
   gateway tables are created by the Worker's `init()` on first run, which
   needs a live D1 binding.
3. **Groq key rotation** — the free win (+1,000/day). Until then the
   rotation is Workers AI only.
4. **DeepSeek-One secret** — replace the `MUSE_LOCAL_MCP` value in the
   Secrets Store when he wants DeepSeek back in free rotation (1M calls).
5. **Q-025 (G1–G4)** stays his to close for F5.
6. **Follow-up (not this PR):** `frontend/src/utils/founderKey.ts` still
   stores the FOUNDER_KEY in browser `localStorage` (pre-existing S-4
   pattern) — the rewired console uses session-only, but the React app
   does not yet.

## Assumptions flagged

- `[ASSUMED]` OpenAI and Kimi have no verified free tier and are treated as
  paid until a free path is verified. If either has a free tier on record,
  the exclusion reason is wrong and the provider belongs in the free list.
- The gateway route reuses `founderAuthOk` + `rateLimitOk` (30/min/IP) from
  `/automaton/infer` (S-2) — the same founder-only gate, not a new one.
