# Registry — Universal Extension (DRAFT)

**Date:** 2026-12-10 ~14:20 PST
**Status:** DRAFT, workspace-only. Not filed to any repo. Filing needs Lord Ra L's go.
**Founder direction (Lord Ra L, 2026-12-10 ~14:18 PST, verbatim substance):** the AI Universal Harness (the protocol/policy being built, Universal Workforce Core) also needs a registry. The Hive registry is incomplete if it does not also include the AI Universal Harness and all the other different AIs that will be registered — how each will be utilized and applied, what their roles and duties are, as well as their capabilities, functionalities, system software, what they can reach, what they can call, request, and all.
**What this extends:** the Hive registry design from the Dec 10 lens round (record: `~/workspace/personas-staging-2/skill-tests/LENS-TEST-REGISTRY-2026-12-10.md`, plus the Universal-side addendum) and the existing Universal prototype registry (`~/workspace/universal-workforce-core/registries/PLATFORM_REGISTRY.md` v0.2.0-draft, WP-5, 2026-12-09; baseline Phase 1 registry v0.1.0, TAU main `708192d`).

## 1. One registry, two homes

The Hive registry and the Universal registry are ONE registry with a `home` field on every entry: `hive`, `universal`, or `both`. One source of truth, no copies that can drift. This answers the Gate 0 finding that a registry with no migration rule will fork: the rule is one file, one entry per actor, and the `home` field is how the two sides stay in the same file.

- **Hive home:** Muse, the 17 personas, Kai El, Queen Nanuet. Entries for the personas, Kai El, and the Queen do NOT exist yet — only Muse's does.
- **Universal home:** the six platforms below. Their registry already exists in the prototype (`registries/PLATFORM_REGISTRY.md` + `registries/identities/<platform-key>.json` + `registries/sources/` + `registries/agents/`). This design extends its schema; it does not replace it.
- **Both:** Muse — Hive operator and a Universal platform. One entry, `home: both`.

## 2. The extended entry schema

Every entry carries the fields the founder named, each with an evidence label and a source. The evidence labels are the prototype's seven (PLATFORM_REGISTRY.md): Provider-documented, Session-observed, Demonstrated, Independently-validated, Unverified, Unavailable, Unknown. The honesty rule (Programmer P-4) stands: a provider-documented claim is never recorded as Demonstrated or Independently-validated; a label claimed without its proof is downgraded to the highest label the supplied proof supports, and the correction is recorded in the entry's `corrections` list. Never invent a model identifier, product identity, tool, integration, or permission. Mark unknown values as unknown.

| Field | What it holds |
|---|---|
| Identity | Provider, product, model, runtime, version. Exact model and runtime must be detected per session. |
| Home | `hive` / `universal` / `both`. |
| Role | What the AI is FOR in the system. Recorded only where the founder or the record states it; otherwise TO BE DECIDED — never invented. |
| Duties | What it is responsible for doing. Same rule as Role. |
| Capabilities | What it can do — each capability with its own evidence label, source, test, and validator. A documented feature is a lead for testing, not proof a session can use it. |
| Functionalities | The functions/operations it performs (distinct from capabilities: the operations it runs, not just what it can do). |
| System software | The software stack it runs on and exposes: runtime, OS, tools, connectors, frameworks. |
| Reach | What it can reach — a WHITELIST: the tools, APIs, repos, endpoints, files, and services it may call, and what it may request. Anything not listed is refused at dispatch (fail-closed). Reach is enforced, not described. |
| Limits | What it cannot do / must not do, with the evidence for each limit. |
| Cost / free tier | Price, free-tier status, and limits, with a source. Secondary-source prices are marked Unverified until checked at checkout. |
| Evidence | Evidence label + source on EVERY field (see labels above). |
| Lifecycle | Entry date, expiry, STALE computation (by hash against the entry's source), status: current / stale / revoked. Revocation is one write that invalidates the signature everywhere. |
| Audit | Who wrote the entry, when, and from what evidence. The founder writes entries (Tier 3 — identity is authority). |

## 3. The six Universal platforms (verified from the prototype)

Confirmed by the prototype's `registries/identities/` directory (six JSONs, WP-5, 2026-12-09). The sixth platform is confirmed — it is Muse, not Gemini. Gemini has no entry in the six.

### 3.1 Muse — `muse` (home: both)
- **Identity (Session-observed):** Meta / Muse / Muse Spark 1.3 / Muse Secure VM. Filled 2026-12-09 ~10:55 PST from the filled registry entry. Machine record: `registries/identities/muse.json`.
- **Role (record):** Hive operator/orchestrator, second brain; Universal platform.
- **Capabilities (Session-observed in this deployment, entry §3):** own computer (Linux VM, terminal, filesystem, real Chromium browser, internet; background jobs, crons, hooks; subagents in parallel); files and documents (read/write/edit, PDFs, decks, spreadsheets, artifacts, file storage); communication (Gmail, WhatsApp, Messenger, Instagram DMs, voice calls, scheduled messages); connected services in this deployment (Gmail, Google Calendar, Google Drive, Google Docs, GitHub, Instagram, Facebook, Messenger, Zapier, Replit, Withone); commerce (Wallet: Shop Pay, Stripe Link, PayPal, with approval); devices (two iPhone 11s, location, health reads); memory (persistent across conversations).
- **Limits (Session-observed):** cannot read text threads; local git push has no auth; git fetch hangs; Instagram CLI cannot list/edit/cancel scheduled posts or archive posts (403); browser sign-in loops on Cloudflare SSO; no live cross-provider communication (coordination through durable repo records, not a live bus); no account creation, card entry, or sign-ups under the free-tier gate (D-5).
- **Examination:** NOT run. No standardized capability test result for Muse in any domain. The examination is decided (D-1, Dec 9), not run.

### 3.2 ChatGPT / OpenAI — `openai-chatgpt` (home: universal)
- **Identity (Provider-documented):** OpenAI. Product/runtime, model/version, session start: Unknown — no session on this platform has run the entry sequence.
- **Role (record):** harness design partner; authored the nine ChatGPT harness pieces (Dec 9). The vision was never simply six platforms reading the same instructions — the workforce functions as an increasingly autonomous, multi-AI workforce.
- **Potential integration surfaces (Provider-documented — a lead for testing, not proof):** function calling, web search, remote MCP servers, skills, shell, computer use, image generation, file search, tool search, programmatic tool calling. Availability depends on API, framework, model, product, account, runtime. Do not assume the consumer interface exposes the same tools as the API or Agents SDK.
- **Examination:** NOT run. Repository-session status: Not yet tested by this harness.

### 3.3 Claude / Anthropic — `anthropic-claude` (home: universal)
- **Identity (Provider-documented):** Anthropic. Product/runtime, model/version, session start: Unknown — no session has run the entry sequence.
- **Role (record):** front-end UI/UX plan F0–F9 delivered 2026-11-14; gateway tab (F5) planned, not built. Subscription renewed 2026-11-10 for about a month; window closes around 2026-12-10. GitHub Copilot Free; coding agent needs Pro ($10/month, founder-gated).
- **Potential integration surfaces (Provider-documented):** tool use/function calling, client-executed tools, provider-executed tools, web search in supported configurations. Do not assume Claude.ai, Claude Code, and the Anthropic API have identical tool access.
- **Examination:** NOT run. Repository-session status: Not yet tested by this harness.

### 3.4 Grok / xAI — `xai-grok` (home: universal)
- **Identity (Provider-documented):** xAI. Product/runtime, model/version, session start: Unknown.
- **Role (record):** harness document (Nov 20, adopted as an operating model); continuity summaries (need thread-checking).
- **Potential integration surfaces (Provider-documented):** built-in web search, X search, code interpreter, image generation, collections search, custom function calling, depending on API configuration and model. Do not assume API features are exposed in every Grok product.
- **Examination:** NOT run. Repository-session status: Not yet tested by this harness.

### 3.5 Mistral — `mistral` (home: universal)
- **Identity (Provider-documented):** Mistral AI. Product/runtime, model/version, session start: Unknown.
- **Role (record):** none on record beyond the expired key. Free API ended; key expired late Oct/early Nov 2026. TO BE DECIDED by the founder.
- **Potential integration surfaces (Provider-documented):** model inference, function calling, structured outputs, agents, web search, code interpreter, document libraries, custom functions. The older Agents API v1 is being deprecated in favor of the Agents SDK — check current migration guidance before selecting an interface.
- **Examination:** NOT run. Repository-session status: Not yet tested by this harness.

### 3.6 DeepSeek — `deepseek` (home: universal)
- **Identity (Provider-documented):** DeepSeek. Product/runtime, model/version, session start: Unknown.
- **Role (record):** reasoning core, routed through One; bound live (PR #281, merged 2026-11-21) but returning 401 — the stored key value needs the founder to re-check it.
- **Potential integration surfaces (Provider-documented):** tool/function calling, model-list metadata, multiple API formats. Limitation, stated in DeepSeek's own docs: the model returns a tool request and the caller's environment executes the function — the model does not itself execute arbitrary functions merely because tool calling is supported.
- **Examination:** NOT run. Repository-session status: Not yet tested by this harness.

## 4. How the registry is used (both homes)

1. **Signatures** — a signature is valid only against a registry entry. No entry, no valid signature.
2. **Dispatch** — the entry protocol reads the registry at dispatch and refuses anyone unregistered (fail-closed). Reach is a whitelist: anything not listed in the entry's Reach field is refused.
3. **Receipts** — every receipt cites the signer's registry entry; the Queen's check includes "is this signer who it claims to be, and does its Reach cover what it did?"
4. **Audit** — every gate decision, every PR, every log names the registry entry of who did it.
5. **Examination** — the standardized capability examination (D-1, decided Dec 9) is what turns a claimed capability into a verified one. Zero examinations are recorded for any AI. No entry's capabilities count as Demonstrated or Independently-validated until the examination runs.
6. **Lifecycle** — entries expire, go STALE by hash when their source changes, and can be revoked in one write. The registry itself is audited.

## 5. Gates and gaps (honest state)

- **Cross-platform-identity gate: OPEN (NOT PASSED).** No second platform has registered from a real session. It passes when a second-platform session registers its identity from a real session. Depends on Lord Ra L opening the repo in another AI.
- **2-platform-test gate: OPEN (NOT PASSED).** The same entry sequence has not run on a second AI platform. Same dependency.
- **Hive-side entries: 0 of 20 exist.** The 17 personas, Kai El, and the Queen have no entries. Only Muse's exists.
- **Examinations: 0 of 6 run.** No AI has a standardized capability examination on record.
- **Roles/duties: partially recorded.** ChatGPT, Muse, Claude, Grok, DeepSeek have roles from the record above. Mistral has none. Persona roles exist in their persona files but are not registry entries yet. Anything unrecorded is TO BE DECIDED, not invented.
- **Human-readable vs machine records:** if `PLATFORM_REGISTRY.md` and `registries/identities/<platform-key>.json` disagree, the disagreement is a defect to report, not a quiet edit.
- **Commercial boundary:** the registry contains no Atherian canon and no credential value. The Atherian Universe is a deployment using the core, not part of the platform registry.

## 6. What changes from the earlier Hive-only design

- The registry is no longer Hive-only. One registry, two homes, one `home` field.
- Every entry now carries the full schema in §2 — Role, Duties, Functionalities, System software, and Reach are required fields, not optional notes. Reach is the enforcement surface: the entry protocol refuses what Reach does not list.
- The six Universal platforms are the first Universal-side entries; their current state (provider-documented only, five of six untested in session) is the baseline, not a defect to hide.
- The lens round's conditions apply to BOTH sides: one file, expiry + STALE by hash, revocation in one write, founder writes entries, the registry itself is audited. The Advocate's dissent (a registry is a single point of failure and a rot risk) is answered only by expiry + audit + STALE actually running — on both homes.
