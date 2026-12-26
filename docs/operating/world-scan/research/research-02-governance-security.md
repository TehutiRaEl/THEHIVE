<!-- STATUS: EVIDENCE — attributed research, third-party claims keep source labels · SNAPSHOT DATE: 2026-12-25 (PST) · SOURCE PIN: main 1699e765
MERGE EFFECT: filing only; merge does not ratify proposals/local-record claims herein (see PR description).
SOURCE GOVERNS: where this file and a cited source disagree, the cited source governs.  -->

# World-Scan Absorption — First Sweep
## Research 02: Agent Governance / Constitutions + Agent Security / Sandboxing
**Date:** 25 Dec 2026 · **For:** Lord Ra L / THEHIVE · **Method:** read-only web search, late 2025–Dec 2026 sources only
**Hive context applied:** Queen Nanuet, Council personas, constitution F-001–F-006 with workflow-overwrite trap, permission tiers as prose not mechanism, founder gates, MIT license issue, ~8% autonomy → 90% target with legal final 10%, free-tier gate.
**Honest limit:** This is search-result evidence, not hands-on testing. Where only secondary summaries were returned (no primary page in results), that is labeled and confidence is lowered. No claim below was verified live in a Hive repo.

**Counts:** 14 finds — 11 VERIFIED-PUBLIC, 2 UNVERIFIED-PLAUSIBLE, 1 TRICKERY-HYPE (with trickery sub-claims inside 2 other finds). Verdicts: 6 ABSORB, 4 REVERSE-ENGINEER, 3 WATCH, 1 LEAVE.

---

### 1. Anthropic Claude Constitution v2 (21 Dec 2026)
- **What:** Second public version of the document Anthropic trains Claude toward. Reports say v1 (22 Jan 2026) ranked four values (broadly safe / ethical / Anthropic guidelines / helpful); v2 is shorter (~16.5k vs ~29k words per one comparison), reorganized around role ("AI collaborator") + character, adds a multi-agent section (treat peer agents as colleagues, refuse illicit peer behavior, report to a human; non-principal agent instructions = information, not orders), explicitly bars unauthorized whistleblowing, keeps seven hard constraints. Released CC0 per reports. Anthropic reportedly says everyday behavior will not change significantly and admits training imperfectly matches the text.
- **Sources:** https://aitoolsthisweek.com/claude-constitution-v2 · https://opentools.ai/news/anthropic-updates-claude-constitution-v2-multi-agent-norms-changes · https://claude.vi.ki/claudes-constitution
- **Classification:** VERIFIED-PUBLIC — confidence 0.75. Evidence: three independent Dec 2026 reports agree on date, CC0, multi-agent section, whistleblowing bar. Primary anthropic.com page was named in snippets but not returned as a citable URL, so exact wording is UNVERIFIED here.
- **Hive relevance:** Constitution trap + permissions-as-prose. Anthropic's own framing is the lesson: a constitution is a *training target / statement of intent*, not an enforcement mechanism — compliance is empirical, not guaranteed by the text. THEHIVE's F-001–F-006 have the same status until a mechanism checks them. The multi-agent norm (peer instruction ≠ principal order) maps directly onto Council/Queen delegation. CC0 release is also a contrast case for Hive's MIT-license issue: Anthropic deliberately made the governance text freely reusable while keeping enforcement proprietary.
- **Verdict: REVERSE-ENGINEER** — steal the structure (hard constraints separated from values; role vs character; peer-agent norms; versioned public text with changelog), do not copy text or assume prose governs behavior.

### 2. OpenAI Model Spec, 2026-10-29 edition
- **What:** OpenAI's public behavioral spec, reorganized around five values (faithfulness to human intent, minimize harm, honesty/transparency, facilitate human agency, act with care). Chain of command: Root (spec-only, nothing overrides) > System > Developer > User > Guideline > No authority (tool/assistant/quoted/untrusted text). Reports describe an "autonomy contract" object (allowed_tools, latest_time, max_cost, tool_constraints, ending condition). OpenAI reportedly states production models do not yet fully reflect it; text is CC0.
- **Sources:** https://www.gptmap.org/en/posts/news-2026-model-spec-update · https://idvorkin-ai-tools.github.io/instruction-hierarchy-field-map/paper/model-spec.html · https://www.accessallgpt.com/research/openai-model-spec-five-values-human-agency-context-teen-safety-update
- **Classification:** VERIFIED-PUBLIC — confidence 0.7. Evidence: multiple Oct/Nov 2026 secondary reads of the fetched spec agree on structure; primary page returned 403 to one source, so details are second-hand.
- **Hive relevance:** Permissions-as-prose, founder gates, immune region. The Root tier + "no authority" tier is a cleaner principal hierarchy than Hive prose tiers, and the autonomy-contract object is exactly the shape a founder-gate grant should take: scoped tools, cost cap, expiry, ending condition — machine-readable, not a paragraph. The admitted gap between spec and deployed model repeats Find 1's lesson.
- **Verdict: ABSORB** (the hierarchy + autonomy-contract shape, re-derived in Hive terms; not the text).

### 3. Cedar + Open Policy Agent (OPA) — deterministic policy engines
- **What:** Two open-source (Apache-2.0 per sources) policy-as-code engines. Cedar (AWS, CNCF Sandbox Oct 2025): permit/forbid over principal/action/resource/context, default-deny, forbid-wins, formally analyzable, Rust engine. OPA (CNCF graduated): general-purpose, Rego language, decouples policy decision from enforcement; note sources report Apple hired Styra/OPA maintainers in Aug 2025, enterprise support uncertain, project continues under CNCF.
- **Sources:** https://zylos.ai/research/2026-03-14-policy-engines-ai-agent-governance/ · https://standards.apievangelist.com/store/cedar · https://www.osohq.co/learn/opa-vs-cedar-vs-zanzibar · https://www.ajayk.sh/blog/policy-as-code-guardrails-ai-agents-2026/
- **Classification:** VERIFIED-PUBLIC — confidence 0.85. Evidence: consistent multi-source description; Cedar CNCF date and Apache-2.0 repeated.
- **Hive relevance:** **This is the direct cure for permissions-as-prose.** Tier 1/2/3 stops being a paragraph an agent may honor and becomes a deterministic check outside the model: same input → same allow/deny, testable, version-controlled, forbid-wins for founder gates. Free-tier compatible (self-hosted open source). Also constitution trap: policy files in git with tests + branch protection are harder to silently overwrite than soul.md copied by a workflow — but only if the enforcement point actually consults them.
- **Verdict: ABSORB** — Cedar first (smaller, analyzable, permit/forbid matches founder gates); OPA as fallback if general-purpose rules outgrow Cedar. Absorption = mechanism + tests, not just installing a library (wiring rule).

### 4. Amazon Bedrock AgentCore Policy (GA 3 Mar 2026)
- **What:** AWS managed policy engine: intercepts every agent tool call at the AgentCore Gateway, evaluates Cedar (or Dogwood, a temporal extension) policies on caller identity + tool + input parameters before the tool runs. Default-deny, forbid-wins, deterministic, outside agent code. Natural-language authoring translated to Cedar and validated. Caveat from sources: only gateway-routed tools are checked; inline tools in agent code bypass it.
- **Sources:** https://docs.aws.amazon.com/bedrock-agentcore/latest/devguide/policy.html · https://builder.aws.com/content/3NoQnkomkPQPeLYSJrrjtPGzh2W/amazon-bedrock-agent-core-policy-enforce-ai-agent-rules-with-cedar · https://www.cesarfelipe.dev/articles/agentcore-policy-in-depth/
- **Classification:** VERIFIED-PUBLIC — confidence 0.9. Evidence: AWS primary docs + dated GA reports.
- **Hive relevance:** Permissions-as-prose, immune region. Proof the pattern is production-grade: "model proposes, gateway decides." The bypass caveat is the Hive lesson — a policy layer only governs paths forced through it; any direct tool path (like a workflow copying soul.md) is an unguarded door. Paid AWS service = fails free-tier gate as a dependency.
- **Verdict: REVERSE-ENGINEER** — copy the architecture (single gateway, all tool calls forced through it, no inline bypass), implement on free Cedar/OPA, do not adopt the AWS service.

### 5. Guardrail libraries: NVIDIA NeMo Guardrails, OpenAI Agents SDK guardrails, Guardrails AI
- **What:** Checks outside the model at input / retrieval / output / tool-call points. NeMo (Apache-2.0, ~0.25.0 late 2026, pre-1.0, Colang deprecated in favor of tool-call hooks, telemetry on by default per one source); OpenAI Agents SDK input/output/tool guardrails with tripwire halt; Guardrails AI validator hub. Version/dependency conflicts reported between them (Nov 2026 comparison).
- **Sources:** https://trailhq.com/pages/what-are-ai-agent-guardrails · https://www.anchorterminal.com/best/guardrails/ · https://okatlas.ai/learn/ai-agent-guardrails · https://www.voxgig.com/howto/add-guardrails-with-a-guardrail-library
- **Classification:** VERIFIED-PUBLIC (existence/architecture) — confidence 0.8; any effectiveness % from vendors = see Find 6.
- **Hive relevance:** Immune region. Useful as *detective* layer (flag injection/PII/format), not as the permission mechanism. NeMo telemetry-by-default and pre-1.0 churn are adoption costs; SDK guardrails tie policy to one framework.
- **Verdict: WATCH** — borrow the layer taxonomy (input/retrieval/tool/output); adopt a library only after a free-tier, telemetry-off, pinned-version test. Deterministic policy (Find 3) outranks probabilistic rails.

### 6. Vendor "99% prompt-injection blocked" claims vs *The Attacker Moves Second* (Oct 2025)
- **What:** Joint OpenAI/Anthropic/DeepMind (+ETH) study: 12 published defenses (prompting, training, filtering — incl. Spotlighting, Circuit Breakers, StruQ, Prompt Guard, Model Armor per summaries) that reported near-zero attack success were bypassed at >90% (many 95–100%) under adaptive attack. OWASP/UK NCSC position per sources: fool-proof prompt-injection prevention likely does not exist; defense must be architectural.
- **Sources:** https://www.compoundtrust.in/field-notes/guardrail-theatre/ · https://www.techbuddies.io/2026/01/26/adaptive-ai-attacks-are-beating-todays-defenses-how-cisos-should-question-vendors/?utm_source=rss&utm_medium=rss&utm_campaign=adaptive-ai-attacks-are-beating-todays-defenses-how-cisos-should-question-vendors · https://simonwillison.net/2025/Nov/2/new-prompt-injection-papers/ · https://adorahelen.github.io/posts/ai-system-defense/
- **Classification:** TRICKERY-HYPE (the vendor % claims) — confidence 0.85 that static-benchmark detection % is not a security boundary. The study itself is VERIFIED-PUBLIC via multiple summaries; exact per-defense numbers are second-hand here.
- **Hive relevance:** Immune region, 90% autonomy target. Any Hive component sold/bought as "injection-proof" is theatre. Autonomy must be earned by bounding what a fooled agent can reach (Finds 3, 7, 8, 9), not by a classifier score. Math from sources: 99% per-attempt detection → ~63% breach over 100 attempts.
- **Verdict: LEAVE** (the claims/products as a boundary); ABSORB the vendor-interrogation questions: adaptive-attacker bypass rate? unlimited attempts? what still holds when bypassed?

### 7. Meta Agents Rule of Two + OWASP LLM/Agentic Top 10 (2025–2026)
- **What:** Meta (31 Oct 2025): per session, an agent may hold at most two of [A] process untrustworthy inputs, [B] access sensitive systems/private data, [C] change state/communicate externally; all three → no autonomous operation, human approval or equivalent validation required. Builds on Willison's "lethal trifecta." OWASP LLM Top 10 2026 keeps Prompt Injection #1, moves Excessive Agency up; separate Agentic Top 10 covers goal hijack, tool misuse, identity/privilege abuse, memory poisoning, cascading failures.
- **Sources:** https://simonwillison.net/2025/Nov/2/new-prompt-injection-papers/ · https://www.mbgsec.com/archive/2025-11-01-agents-rule-of-two-a-practical-approach-to-ai-agent-security/ · https://aprogrammer.eu/ai-engineering/responsible-ai/ai-security/ · https://futurecraft.pro/blog/prompt-injection-defense/
- **Classification:** VERIFIED-PUBLIC — confidence 0.9 for Rule of Two (primary text reproduced); 0.7 for OWASP 2026 numbering (sources note official pages still showed 2025 list in Nov 2026 — check edition before citing numbers).
- **Hive relevance:** Founder gates, immune region, autonomy ladder. Rule of Two is a one-line session classifier Hive can apply today at zero cost: any Queen/Council session touching untrusted web + private Hive data + external send = founder approval, by construction. It converts "8% autonomy" from a vibe into countable session types.
- **Verdict: ABSORB** — as a standing design rule, paired with least-privilege (Meta itself says it supplements, not replaces).

### 8. CaMeL — capability-based prompt-injection defense (Google DeepMind/ETH, arXiv:2503.18813, 2025)
- **What:** Privileged LLM sees only the trusted query and emits a restricted-Python plan; quarantined LLM parses untrusted content, no tools; custom interpreter tracks provenance "capabilities" on every value and enforces per-tool security policies before calls. Reported: 77% AgentDojo tasks solved with provable security vs 84% undefended; ~2.7–2.8× tokens; policies must be authored; approval fatigue and text-to-text attacks out of scope; code released on GitHub.
- **Sources:** https://arxiv.org/html/2503.18813 · https://github.com/serejke/ai-agents-theory/issues/5 · https://silentzero.ooo/wiki/sources/2025-debenedetti-defeating-prompt-injections.html
- **Classification:** VERIFIED-PUBLIC — confidence 0.85. Evidence: primary arXiv paper + independent readings; note one source misstates result as "67% of attacks defended" — headline figure is task success, not attack block rate.
- **Hive relevance:** Immune region, receipts/provenance. CaMeL is the strongest known shape for Hive's research lanes: the agent that reads the untrusted web cannot call tools; the agent that calls tools never reads untrusted text; provenance tags travel with data into the receipt. Token cost (~2.7×) pressures the free-tier gate — apply selectively to high-risk lanes, not everything.
- **Verdict: REVERSE-ENGINEER** — adopt the P-LLM/Q-LLM split + provenance-tagged values in Hive design; full interpreter is a build decision for Lord Ra L, not a first-sweep adoption.

### 9. Agent sandboxes: Firecracker microVMs (E2B, Vercel), gVisor (Modal), Daytona
- **What:** Disposable isolated execution for agent-written code. E2B/Vercel: Firecracker microVM per sandbox (own kernel, ~125–150ms boot per sources), pause/snapshot, egress allowlists. Modal: gVisor user-space kernel or VM runtime, GPU options. Daytona: container/VM classes, stateful. All paid per-second with small free credits ($30–$200 one-off/monthly per Dec 2026 comparison); egress open by default on several — must be explicitly closed. Docker Sandboxes / K8s agent-sandbox named as self-hosted routes.
- **Sources:** https://aiskillscentral.com/compare/ai-agent-sandboxes/ · http://fleetkit.dev/guides/agent-sandbox · https://bex.co/blog/2026/09/19/e2b-modal-daytona-sandbox-market-isolation-bar · https://beyondabap.com/ai/agent-runtime-and-execution-engineering/02/
- **Classification:** VERIFIED-PUBLIC — confidence 0.8 (vendor-docs-based comparisons, checked Dec 2026 per sources; pricing/credits will drift).
- **Hive relevance:** Immune region, free-tier gate. MicroVM > shared-kernel container is the enterprise bar; credentials must stay outside the guest via egress proxy. Paid sandboxes fail the free-tier gate as a standing dependency; self-hosted Firecracker/Docker is the free path but is real ops work. Hive's current risk is less "agent runs hostile code" and more "agent with keys acts on injected text" — sandboxing does not fix that; Finds 3/7 do.
- **Verdict: WATCH** — revisit when Hive runs untrusted code at scale; if adopted, self-hosted microVM + deny-all egress by default.

### 10. Agent identity standards stack: MCP OAuth, A2A Agent Cards, SPIFFE/WIMSE, NIST tenets
- **What:** No single agent-identity standard exists. MCP (rev. 2026-07-28 per sources) makes servers OAuth 2.1 resource servers — authorization explicitly OPTIONAL, bearer tokens, DPoP only a proposal. A2A v1.0 Agent Cards describe identity/capabilities, JWS signing optional. SPIFFE gives workload identity (short-lived SVIDs); IETF WIMSE/AIMS drafts map agents onto OAuth/WIMSE; 123 individual IETF agent-identity drafts counted Jan 2025–Oct 2026, one WG document, lifecycle registry = no draft at all. NIST NCCoE concept paper (5 Feb 2026) + ten design tenets (27 Oct 2026): distinct cryptographic agent ID, delegation that only narrows, zero standing privilege, short-lived revocable grants, deterministic access decisions separate from the model, "guardrails alone are insufficient," consent-fatigue warning. Tenets are proposed guidance, not a standard.
- **Sources:** https://startwithidentity.com/reports/agent-identity-standards-map-2026/ · https://www.agenid.com/state-of-agent-identity · https://www.nist.gov/comment/167791 · https://labs.cloudsecurityalliance.org/research/csa-research-note-nist-agent-identity-design-tenets-20261109/
- **Classification:** VERIFIED-PUBLIC — confidence 0.8. Evidence: standards-map + NIST primary pages; draft counts/statuses are point-in-time (Oct/Nov 2026).
- **Hive relevance:** **Identity registry.** Hive's registry (20 identities, mostly stale per record) is ahead of the standards in intent and behind in mechanism: no cryptographic ID, no narrowing delegation, no expiry/revocation. NIST's ten tenets are a free, authoritative checklist to grade the registry against. MCP-optional-auth is a trap: connecting an MCP server ≠ authenticating an agent.
- **Verdict: ABSORB** (NIST tenets as registry grading rubric + narrowing-delegation/zero-standing-privilege rules); WATCH the IETF drafts — do not build on an individual draft as if it were a standard.

### 11. Commercial agent-identity products: Microsoft Entra Agent ID, Okta/Auth0 for AI Agents
- **What:** Entra Agent ID GA since Apr 2026 (blueprints, human sponsors, Conditional Access via paid Agent 365 ~$15/user/mo per sources; Agentic Users/local-agent ID still preview at Ignite Nov 2026). Auth0 for AI Agents: Token Vault, CIBA async human approval, MCP auth, free tier to 25k MAU per sources. Okta Agent SSO GA Aug 2026 per standards map.
- **Sources:** https://techcommunity.microsoft.com/blog/agent-365-blog/how-microsoft-agent-365-brings-third-party-agents-into-view/4582058 · https://thejands.in/blog/ai-agent-work-account-entra-agent-id · https://spiritt.ai/resources/guides/ai-agent-identity-management · https://bestagentidentity.com/
- **Classification:** UNVERIFIED-PLAUSIBLE — confidence 0.65. Evidence: vendor blogs + secondary comparisons agree on GA/preview split and pricing shape, but pricing/licensing was not verified on primary pricing pages and changes often.
- **Hive relevance:** Identity registry, founder gates. The transferable ideas are free: every agent has a named human sponsor/owner, blueprint templates per agent class, async approval (CIBA pattern) for founder gates. The products themselves are paid/enterprise-tenant shaped and fail the free-tier gate for Hive core.
- **Verdict: REVERSE-ENGINEER** — sponsor + blueprint + async-approval patterns into Hive registry; do not adopt the platforms.

### 12. Human-in-the-loop approval: LangGraph interrupt() pattern
- **What:** Mature pattern: graph pauses via `interrupt()` before risky tool calls, state checkpointed durably (Postgres), resumes with approve/edit/reject via `Command(resume=...)` on same thread, minutes/days later, different process. Sources stress: show the exact tool call (real recipient/body), not a summary; expire pending approvals (nothing times out by itself); log decision + actual arguments; static `interrupt_before` now discouraged for HITL.
- **Sources:** https://www.ajayk.sh/blog/langgraph-agent-human-in-the-loop-guide/ · https://www.dothedev.com/blog/human-in-the-loop-ai-agents/ · https://hireagentic.dev/blog/langgraph-tutorial-human-in-the-loop
- **Classification:** VERIFIED-PUBLIC — confidence 0.85 (multiple tested guides, Oct–Dec 2026, version-pinned).
- **Hive relevance:** Founder gates, receipts/W7 signing. This is the mechanism shape for "founder yes last": durable pause, exact-action display, edit-not-just-approve, expiry, decision logged into the receipt. Consent fatigue (NIST, Find 10) is the failure mode — gate only irreversible/external/costly actions, auto-run reads/drafts.
- **Verdict: ABSORB** (the pattern and its five rules; framework choice is secondary and must pass free-tier/self-host test).

### 13. Receipts/provenance: in-toto/DSSE, Sigstore/Rekor, SCITT (RFC 9943), C2PA
- **What:** Mature signing primitives from software supply chain: in-toto attestations (subject digests + typed predicate) in DSSE envelopes; Sigstore keyless signing + Rekor append-only transparency log with inclusion proofs; SCITT architecture published as RFC 9943 (June 2026 per sources) with COSE receipts (RFC 9942) — register signed statement, get verifiable receipt, non-equivocation; C2PA content credentials for media (v2.4 Apr 2026 per one source). Consensus gap: no standard yet ties a narrowing delegation chain to a signed receipt per hop for agent actions; primitives exist, agent-specific composition does not.
- **Sources:** https://github.com/wjatx/ptc-gal-reference/blob/HEAD/docs/references/trust-context-landscape.md · https://github.com/pete-builds/writ-protocol/blob/HEAD/docs/research/02-prior-art.md · https://nhimg.org/scitt-supply-chain-transparency-guide · https://fast.io/resources/ai-agent-output-attestation/
- **Classification:** VERIFIED-PUBLIC for primitives/RFC existence — confidence 0.75; UNVERIFIED-PLAUSIBLE for agent-receipt composition claims (research notes, not standards).
- **Hive relevance:** **Receipts/W7 signing, constitution trap.** Hive receipts (author / verifier / Queen / founder-yes) map cleanly onto in-toto predicate + DSSE envelope; a Rekor-style append-only log (self-hosted hash chain is the free version) makes constitution changes non-repudiable — a workflow overwriting soul.md would leave a signed, timestamped, undeniable trace instead of a silent copy. Signing proves who said it, never that it was authorized or true — authorization still comes from Find 3.
- **Verdict: ABSORB** — in-toto/DSSE shape + append-only hash-chained log for receipts and constitution versions; WATCH SCITT tooling maturity.

### 14. EU AI Act as amended by Digital Omnibus (Regulation (EU) 2026/1744)
- **What:** Agents have no special category; they are AI systems. Applying now: prohibited practices + AI literacy (Feb 2025), GPAI model duties (Aug 2025), Article 50 transparency — tell people they're interacting with AI, mark synthetic content machine-readably (2 Aug 2026, marking transition ended 2 Dec 2026), enforcement started. Omnibus (in force 27 Jul 2026) delayed high-risk Annex III duties to 2 Dec 2027 and Annex I to 2 Aug 2028, added bans on non-consensual intimate deepfakes/CSAM generation (2 Dec 2026). Personal use exempt per sources; provider/deployer duties split by role. This is not legal advice.
- **Sources:** https://ai-act-service-desk.ec.europa.eu/en/ai-act/eu-ai-act-implementation-timeline · https://safeaiagents.com/eu-ai-act-personal-ai-agents · https://velok.ai/en/guides/ai-act-deployer-obligations · https://kurbos.ai/eu-ai-act-timeline
- **Classification:** VERIFIED-PUBLIC — confidence 0.9 (EU Commission service-desk timeline is primary; role-split details secondary).
- **Hive relevance:** **Legal final 10%.** If Hive agents ever face EU users/customers: Article 50 disclosure + synthetic-content marking are already live duties, and high-risk use (hiring, credit, essential services) triggers logs/oversight/owner duties in Dec 2027. Building disclosure + marking + audit logs now (Finds 12–13) is cheaper than retrofitting. US/founder-personal use is a different posture — counsel decides, this sweep only maps dates.
- **Verdict: WATCH** (with ABSORB of Article 50 disclosure/marking into any external-facing agent design now).

---

## Top 3 for THEHIVE
1. **Deterministic policy engine (Cedar) at a single gateway — Finds 3+4.** Converts permission tiers from prose to mechanism; default-deny + forbid-wins = founder gates that hold even when the model is fooled. Free, self-hosted, testable. Highest leverage against the 8%→90% autonomy gap.
2. **Rule of Two session classification — Find 7.** Zero-cost, immediate: untrusted input + private data + external action in one session = founder approval by construction. Makes autonomy countable.
3. **Signed, append-only receipts + constitution versioning (in-toto/DSSE shape) — Find 13.** Directly defuses the constitution-overwrite trap's worst property (silence) and gives W7 signing a standard envelope instead of a homegrown format.

## Trickery callouts
- **"99%+ prompt injection blocked"** (Find 6): static-benchmark classifier scores; adaptive attackers bypassed 12 published defenses at >90%. A filter is not a boundary.
- **Constitution/spec as enforcement** (Finds 1–2): Anthropic and OpenAI both admit deployed behavior ≠ document. Anyone selling a governance *document* as a governance *mechanism* — including Hive to itself — is repeating the trick.
- **"MCP/A2A connected = secure identity"** (Find 10): MCP authorization is optional, bearer-token based; A2A card signing optional. Connectivity standards deliberately punt identity.
- **Guardrail % without adaptive testing, telemetry-on-by-default "open source"** (Find 5): check what phones home and what was actually tested.
- **Sandbox = safe agent** (Find 9): isolation bounds code execution, not an authorized agent acting on injected instructions with real keys; egress open by default on several platforms.

## Unverified list (do not act on without primary check)
- Exact Anthropic constitution v2 wording, hard-constraint list, CC0 scope (Find 1 — primary page not fetched).
- OpenAI Model Spec autonomy-contract field details and Root-tier semantics (Find 2 — secondary reads).
- OWASP 2026 numbering (Find 7 — official pages reportedly lagged the edition).
- Entra/Auth0/Okta pricing, GA vs preview boundaries (Find 11 — vendor/secondary sources).
- SCITT RFC numbers/dates and C2PA v2.4 (Find 13 — secondary guides; verify on IETF Datatracker / c2pa.org).
- Sandbox free-credit amounts and boot-latency figures (Find 9 — vendor-docs comparisons, Dec 2026).
- Any Gartner-style governance-failure percentages seen in passing — not sourced to a primary report in this sweep; excluded from finds.

*This is not legal advice. It is for educational purposes only, even if it is right.*
