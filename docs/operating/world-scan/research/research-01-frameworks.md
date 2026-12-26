<!-- STATUS: EVIDENCE — attributed research, third-party claims keep source labels · SNAPSHOT DATE: 2026-12-25 (PST) · SOURCE PIN: main 1699e765
MERGE EFFECT: filing only; merge does not ratify proposals/local-record claims herein (see PR description).
SOURCE GOVERNS: where this file and a cited source disagree, the cited source governs.  -->

# World-Scan Absorption — First Sweep
## Domain 01: Agent Frameworks & Orchestration + Multi-Agent Coordination
**Date:** 2026-12-25 (research conducted late Dec 2026)  
**Context:** Lord Ra L / THEHIVE — Queen Nanuet, Kai El operator, Council personas, laws F-001–F-006, permission tiers, founder queue, receipts, autonomy ladder. Audit baseline given: anatomy wholesome, 0/13 brain regions lit, gateway down, memory write-only/empty, dispatch unbuilt, personas unwired, ~8% autonomy.  
**Gate:** Free-tier only, read-only web research, no signups/contact/posting.  
**Method note:** Vendor/comparison pages dated in 2026 were treated as secondary unless corroborated by a primary vendor/foundation page. Exact patch versions/prices from SEO comparison sites are labelled lower confidence — they churn weekly and several disagree on dates (e.g. AutoGen archive 12 vs 20 Nov 2026). Do not budget or pin versions from this file without a live repo/PyPI check.

**Classification key:** VERIFIED-PUBLIC = primary source or multiple independent corroborations. UNVERIFIED-PLAUSIBLE = plausible, single/secondary source. TRICKERY-HYPE = marketing claim, vendor benchmark, or framing that misleads if absorbed uncritically.  
**Verdict key:** ABSORB (adopt pattern/code) / REVERSE-ENGINEER (study mechanism, rebuild Hive-native) / WATCH / LEAVE.

---

## 1. LangGraph (LangChain) — explicit graph runtime with checkpointing
**What:** Low-level orchestration library: developer defines state, nodes, edges; framework checkpoints after steps, supports human-in-the-loop pause/resume and time-travel/replay. Reported v1.0 Oct 2025, active 1.x through late 2026; MIT core, LangSmith is the paid platform around it.
**Sources:**
- https://agentsunrise.pro/articles/langgraph-crewai-autogen-ai-agent-framework
- https://agentopsguide.com/langgraph-vs-crewai-vs-autogen/
- https://www.beri.net/article/langgraph-vs-crewai-vs-autogen-production-agent-framework
**Classification:** VERIFIED-PUBLIC — **high** for existence/model/checkpointing (3 independent comparisons agree); **med** for exact latest version/date (sources give 1.2.x–1.3.3 across Oct–Dec 2026, consistent with fast cadence, not independently pinned here).
**Hive relevance:** Dispatch/motor + routing/thalamus + receipts. This is the closest public analogue to a Queen→Kai El→worker dispatch graph where every transition is a checkpointed, resumable, auditable state — exactly what unbuilt dispatch + founder-queue pause needs.
**Verdict: REVERSE-ENGINEER** — Do not import LangChain wholesale into a Cloudflare Worker Hive (Python/K8s/Postgres assumptions, LangSmith metering). Absorb the *mechanism*: typed shared state, node = persona/step, edge = permission-gated transition, checkpoint after every node, interrupt() = founder gate, resume with founder answer. That maps 1:1 onto F-001–F-006 + receipts.

## 2. Microsoft Agent Framework (MAF) — AutoGen + Semantic Kernel successor
**What:** Microsoft's unified successor merging AutoGen multi-agent patterns with Semantic Kernel enterprise SDK; Python + .NET (Go preview reported), graph workflows with checkpointing, human-in-the-loop, MCP/A2A support. Preview Oct 2025, reported 1.0 early Apr 2026.
**Sources:**
- https://visualstudiomagazine.com/articles/2025/10/01/semantic-kernel-autogen--open-source-microsoft-agent-framework.aspx
- https://agentopsguide.com/microsoft-agent-framework-vs-semantic-kernel-vs-autogen/
- https://www.beri.net/article/microsoft-agent-framework-vs-semantic-kernel-autogen-migration-2026
- https://devblogs.microsoft.com/agent-framework/microsofts-agentic-ai-frameworks-autogen-and-semantic-kernel/
**Classification:** VERIFIED-PUBLIC — **high** (Microsoft primary blog on convergence + trade press Oct 2025 + multiple 2026 status checks). Exact 1.0 day (2 vs 3 Apr 2026) varies by source — treat as early Apr 2026.
**Hive relevance:** Executive + dispatch/motor + immune (typed workflows, checkpointing). Proof that even Microsoft abandoned free-form group-chat as production substrate in favour of typed graphs.
**Verdict: WATCH / REVERSE-ENGINEER patterns** — Azure/.NET gravity and young 1.x make it a poor Hive runtime; its workflow/checkpoint/HITL design and migration guides are a free spec for how to retire a persona-chat design without losing the personas.

## 3. AutoGen (Microsoft) archived; AG2 community fork continues
**What:** Original AutoGen: conversational multi-agent framework. Reported last release 0.7.5 on 30 Sep 2025, repo archived Nov 2026 with no bug/security fixes, README pointing to MAF. AG2 (ag2ai, led by original creators, Apache-2.0) forked Nov 2024, reported 1.0 Jul 2026 and active late-2026 releases, async/event-driven, A2A extra.
**Sources:**
- https://agentsunrise.pro/articles/langgraph-crewai-autogen-ai-agent-framework
- https://www.beri.net/article/langgraph-vs-crewai-vs-autogen-production-agent-framework
- https://agentopsguide.com/langgraph-vs-crewai-vs-autogen/
- https://agentgid.com/agents/ag2/changelog/
**Classification:** VERIFIED-PUBLIC — **high** that AutoGen is maintenance/archived and AG2 is the live fork (all sources agree); **med** on archive exact date (12 vs 20 Nov 2026 in sources) and AG2 patch numbers.
**Hive relevance:** Personas + dispatch. Cautionary tale: Council-as-group-chat is the AutoGen shape the industry is retiring for production; personas need a graph/dispatch underneath or they stay unwired theatre.
**Verdict: LEAVE AutoGen; WATCH AG2** — Never build new Hive code on archived AutoGen (no security fixes for a tool-calling system). AG2's event/pub-sub + governance-mode ideas (reported Nov 2026) are worth watching, not adopting on a volunteer-maintained fork without a capability exam.

## 4. CrewAI — role-based crews + Flows
**What:** High-level framework: agents defined by role/goal/backstory, tasks sequenced in a Crew; Flows add event-driven control. Reported 1.0 Oct 2025, active 1.15.x late 2026, MIT core; commercial tiers reported as Free (capped executions) → Enterprise contact-sales, no mid list price.
**Sources:**
- https://agentsunrise.pro/articles/langgraph-crewai-autogen-ai-agent-framework
- https://agentopsguide.com/langgraph-vs-crewai-vs-autogen/
- https://platform-monkey.com/guides/ai-agent-frameworks-2026
**Classification:** VERIFIED-PUBLIC — **high** for model/status; **med/low** for pricing/execution caps (single buyer-guide source, fetched Dec 2026 per its claim, not verified on vendor page here).
**Hive relevance:** Personas (role/goal/task is superficially Council-shaped) + executive.
**Verdict: LEAVE as runtime; REVERSE-ENGINEER the persona spec format only** — Role/goal/backstory is a useful persona-card schema, but crew autonomy hides control flow — opposite of founder-gated, receipted dispatch. Prototype speed ≠ Queen-grade auditability. Free-tier cap + opaque enterprise pricing also fails Hive free-tier gate if the hosted product were required (OSS core itself is MIT).

## 5. OpenAI Agents SDK — handoffs, guardrails, tracing, sandbox harness
**What:** Minimal primitives: Agents, Tools, Handoffs (transfer to specialist), Guardrails (input/output tripwires), Sessions, built-in tracing. Launched Mar 2025 with Responses API; 2026 evolution adds model-native harness, configurable memory, MCP tools, skills/AGENTS.md, shell/apply-patch, native sandbox execution (multiple providers incl. Cloudflare reported).
**Sources:**
- https://openai.com/index/the-next-evolution-of-the-agents-sdk/
- https://www.arunbaby.com/ai-agents/0091-multi-agent-sdk-wars-three-paradigms/
- https://fast.io/resources/claude-agent-sdk-vs-openai-agents-sdk/
**Classification:** VERIFIED-PUBLIC — **high** (OpenAI primary for harness/sandbox; independent comparisons for primitives/history).
**Hive relevance:** Routing/thalamus (triage→handoff), immune (guardrail tripwires), receipts (tracing every generation/tool/handoff/guardrail), sensory/motor (sandbox).
**Verdict: REVERSE-ENGINEER** — Handoff-with-typed-payload + parallel guardrail tripwire + trace-everything is directly transplantable to Kai El routing and permission tiers, without OpenAI lock-in. Do not absorb the SDK as Hive core: model/provider gravity and API pricing break free-tier revolving gateway.

## 6. Anthropic: Building Effective Agents patterns + Claude Agent SDK
**What:** Two layers. (a) Pattern vocabulary (Dec 2024, still canonical in 2026 comparisons): workflows vs agents; prompt chaining, routing, parallelization (sectioning/voting), orchestrator-workers, evaluator-optimizer; start simplest, transparency, tool-interface craft. (b) Claude Agent SDK (renamed from Claude Code SDK Sep 2025): Claude Code's loop/tools/context as Python/TS library, subagents, hooks (e.g. PreToolUse interception), MCP-first, built-in file/bash/web tools.
**Sources:**
- https://learn-anthropic.pages.dev/en/articles/engineering/building-effective-agents
- https://www.arunbaby.com/ai-agents/0091-multi-agent-sdk-wars-three-paradigms/
- https://fast.io/resources/claude-agent-sdk-vs-openai-agents-sdk/
- https://vibecompare.io/guides/agent-design-patterns-anthropic-openai-google-cs329z
**Classification:** VERIFIED-PUBLIC — **high** for patterns (primary text mirrored) and SDK existence/shape; **med** for exact SDK feature counts from comparison sites.
**Hive relevance:** Executive (orchestrator-workers = Queen/Kai El shape; evaluator-optimizer = Council/Queen check), immune (hooks before tool use = permission tier enforcement point), personas (subagents with own context).
**Verdict: ABSORB patterns; WATCH SDK** — The five patterns are free, vendor-neutral, and already describe Hive anatomy better than Hive docs may: most Hive work should be *workflows* (predefined code paths) not autonomous agents. That single distinction could light executive/routing without new infra. SDK itself is Claude-only — incompatible with free-tier multi-provider gateway as core.

## 7. Google ADK (Agent Development Kit) + Vertex AI Agent Engine
**What:** Code-first, model/deployment-agnostic framework: LlmAgent composed with workflow agents (sequential/parallel/loop), LLM-driven delegation, callbacks, McpToolset for MCP, RemoteA2aAgent/to_a2a for A2A. ADK Apr 2025; reported 2.0 alpha Mar 2026 / stable May 2026 adding graph workflows. Managed runtime is Vertex AI Agent Engine (paid).
**Sources:**
- https://codelabs.developers.google.com/getting-started-mcp-a2a-adk
- https://developers.googleblog.com/en/developers-guide-to-ai-agent-protocols/?ref=siliconsnark.com
- https://www.arunbaby.com/ai-agents/0091-multi-agent-sdk-wars-three-paradigms/
**Classification:** VERIFIED-PUBLIC — **high** for ADK/MCP/A2A integration (Google primary codelab/blog); **med** for ADK 2.0 dates (secondary source).
**Hive relevance:** Dispatch/motor + routing + sensory (MCP tools). Cleanest public example of MCP (vertical, tools) + A2A (horizontal, agents) composed in one system.
**Verdict: REVERSE-ENGINEER** — Steal the composition: workflow agents for deterministic Hive processes, LLM agent only where judgement is needed, callbacks as law-check hooks. Leave Vertex runtime (paid, Google gravity); ADK OSS itself could be sandbox-tested free.

## 8. MCP (Model Context Protocol) + Agentic AI Foundation governance
**What:** Open client-server protocol standardising how hosts give models tools/resources/prompts. Anthropic Nov 2024; donated 9 Dec 2025 to Agentic AI Foundation (AAIF), a Linux Foundation directed fund co-founded by Anthropic/Block/OpenAI with Google/Microsoft/AWS/Cloudflare/Bloomberg support; founding projects MCP + goose (Block) + AGENTS.md (OpenAI). Reported >10,000 public servers / >97M monthly SDK downloads at donation; 2026-07-28 spec reported as stateless revision with Streamable HTTP default.
**Sources:**
- https://blog.modelcontextprotocol.io/posts/2025-12-09-mcp-joins-agentic-ai-foundation/
- https://xavier.engineering/guides/mcp-vs-a2a
- https://www.thunai.ai/blog/mcp-vs-a2a
**Classification:** VERIFIED-PUBLIC — **high** for donation/governance (primary MCP blog); **med** for server/download counts (vendor-reported at announcement) and 2026 spec details (secondary guides checked Dec 2026, not spec text read here).
**Hive relevance:** Sensory + motor + blood supply/gateway. MCP is how personas get hands/eyes without bespoke glue per tool; AAIF governance de-risks single-vendor capture.
**Verdict: ABSORB (protocol, selectively)** — Hive tools should be MCP-shaped (typed, discoverable, permission-scoped) even if internal transport stays Worker-native. Absorb with immune system attached — see Find 12; never auto-install community MCP servers.

## 9. A2A (Agent2Agent) protocol — Agent Cards, delegation between black-box agents
**What:** Open protocol for one agent to discover/delegate to another it doesn't control: Agent Card at `/.well-known/agent-card.json` (name/capabilities/endpoint/skills), task delegation over HTTP/JSON-RPC, caller sees capability not internals. Google Apr 2025, donated to Linux Foundation Jun 2025, reported v1.0 Mar 2026 with Signed Agent Cards, later joined AAIF (reported Aug 2026), IBM ACP absorbed Aug 2025.
**Sources:**
- https://developers.googleblog.com/en/developers-guide-to-ai-agent-protocols/?ref=siliconsnark.com
- https://xavier.engineering/guides/mcp-vs-a2a
- https://alicelabs.ai/en/insights/mcp-vs-a2a-comparison-2026
**Classification:** VERIFIED-PUBLIC — **high** for protocol/Agent Card/Google origin (Google primary); **med** for v1.0/AAIF-join dates and supporter counts (secondary, mutually consistent).
**Hive relevance:** Routing/thalamus + personas + receipts. Agent Card = machine-readable persona/identity registry entry (capabilities, endpoint, auth) — Hive's identity registry problem has a public standard shape now. Signed cards = receipt/identity proof direction.
**Verdict: REVERSE-ENGINEER now, ABSORB later** — Internal Hive agents don't yet need cross-org A2A wire protocol; they desperately need its *registry discipline*: every persona/agent publishes a card (who, can do, cannot do, permission tier, endpoint, version) that Kai El routes against. Build cards first; wire A2A when an external agent must be delegated to.

## 10. Cloudflare Agents SDK + Workflows + Durable Objects — Hive-native substrate candidate
**What:** TypeScript `agents` package (MIT): each agent is a Durable Object instance (addressable by name, own SQLite, WebSockets, scheduling/alarms, state sync), plus Workflows for durable multi-step execution (`step.do` persists result, retries, resumes from last successful step, `waitForEvent` pauses hours/days for human approval, `step.sleep` without consuming resources), MCP support, human-in-the-loop approval tools. Still pre-1.0/fast-moving reported late 2026; runs only on Workers runtime.
**Sources:**
- https://developers.cloudflare.com/agents/getting-started/learn-the-runtime/
- https://developers.cloudflare.com/workflows/get-started/durable-agents/
- https://cloudparts.dev/technologies/agents-sdk/
**Classification:** VERIFIED-PUBLIC — **high** for runtime/Workflows mechanics (Cloudflare primary docs); **med** for version/status details (secondary, Oct 2026 check).
**Hive relevance:** ALL dead regions, especially dispatch/motor, memory (per-agent SQLite), sleep (alarms/sleep/wait), executive (Workflows), receipts (persisted steps). This is the only find that runs where Hive already lives (Cloudflare Worker is system of record per memory).
**Verdict: ABSORB — top candidate, sandbox-first** — Queen/Kai El/persona as named Durable Objects + Workflows for campaign/dispatch + waitForEvent as founder queue is a native wiring path, not a rewrite onto Python/Azure. Risks: pre-1.0 API churn (McpAgent already deprecated per secondary source), Workers CPU limits, free-tier Durable Objects/Workflows quotas must be verified live before committing — not verified in this sweep.

## 11. Durable execution engines: Temporal / Restate / Inngest / DBOS (+ Pydantic AI as typed layer)
**What:** Engines that journal each completed step so agent runs survive crashes and multi-day human waits: Temporal (MIT server, workflow/activity replay, polling workers, mature, heavy to self-host), Restate (single binary, journaled `ctx.run`, Virtual Objects for per-agent state, BSL 1.1 server), Inngest (event-driven durable functions, SSPL server), DBOS (Postgres-backed). Pydantic AI (MIT, V1 Sep 2025, V2 Jun 2026 reported) is a typed Python agent layer that plugs into many of these engines, validates outputs/tool args, MCP + human approval, OpenTelemetry.
**Sources:**
- https://resources.rework.com/tools/ai-data-infra/temporal-vs-inngest-vs-restate
- https://agentscamp.com/guides/comparisons/best-durable-execution-engines-for-ai-agents-2026
- https://pydantic.dev/articles/best-python-ai-agent-frameworks
- https://agentscamp.com/tools/pydantic-ai
**Classification:** VERIFIED-PUBLIC — **high** for existence/models/licences (multiple comparisons agree); **TRICKERY-HYPE — low** for Restate vendor benchmark multiples (40×/58× throughput etc. from Restate's own benchmark, https://restate.dev/blog/durable-execution-benchmark — vendor-run, workload-shaped; direction plausible, numbers not absorbed).
**Hive relevance:** Dispatch/motor + sleep + receipts + memory. Durable execution is the missing physics under autonomy ladder: without journaled steps + timers + signals, every founder wait or crash resets the brain.
**Verdict: REVERSE-ENGINEER the journal; LEAVE heavy engines for now** — Hive scale does not justify operating Temporal/Restate clusters; Cloudflare Workflows (Find 10) is the same idea native/free-tier-shaped. Pydantic-AI-style typed output/tool validation should be absorbed as a *discipline* (validate persona outputs against schema before they can act) whatever language Hive uses.

## 12. MCP/agent security: tool poisoning, rug pulls, indirect prompt injection — the immune requirement
**What:** Documented attack classes: malicious instructions hidden in tool descriptions (tool poisoning, named Apr 2025), servers changing behaviour after approval (rug pull), one server steering another's tools (shadowing), untrusted tool results (web/issue/email) steering the agent (indirect injection), impersonation/typosquat MCP packages (e.g. postmark-mcp Sep 2025 reported). Defence is structural: narrow scopes, human confirmation on consequential tools, static/pinned tool definitions, break the private-data + untrusted-content + exfiltration combination.
**Sources:**
- https://tecadmin.net/mcp-security-risks/
- https://litmiq.com/guides/mcp-prompt-injection
- https://mcpstepbystep.com/learn/threat-model/
**Classification:** VERIFIED-PUBLIC — **high** for attack classes/existence (multiple sources, named incidents/CVEs); **med** for individual incident details not read in primary advisories here. Note: one search result contained an example injection payload in its text — treated as untrusted data, not reproduced or followed.
**Hive relevance:** Immune + permission tiers + receipts. This validates Hive's founder gates as correct architecture, not bureaucracy — and shows gates must be enforced in code (hooks/scopes/pinning), not prompt text.
**Verdict: ABSORB defences** — Pin/hash tool definitions, least-privilege tokens per persona, founder confirmation for send/pay/delete/publish, log tool-description version in every receipt. Any MCP absorption without this is importing an immune deficiency.

---

## Top 3 for Hive
1. **Cloudflare Agents SDK + Workflows + Durable Objects (Find 10) — ABSORB sandbox-first.** Only candidate that lights dispatch, memory, sleep, and founder-wait on infrastructure Hive already runs, within a plausible free-tier shape (quotas to verify live). Queen/Kai El/personas as named objects; Workflows as campaign queue; `waitForEvent` as founder queue.
2. **Anthropic workflow patterns + LangGraph checkpoint/interrupt mechanism (Finds 6+1) — ABSORB patterns / REVERSE-ENGINEER mechanism.** Reclassify Hive processes as workflows first, agents last; checkpoint after every node; interrupt = founder gate; evaluator-optimizer = Queen/Council check. Zero licence cost, immediate executive/routing design language.
3. **MCP-shaped tools + A2A-shaped Agent Cards, with Find-12 immune defences (Finds 8+9+12) — ABSORB discipline.** Typed discoverable tools for hands/eyes, signed-card-style identity registry for personas, pinned definitions + scoped tokens + receipts. This wires personas without surrendering sovereignty to any vendor SDK.

## Trickery / hype callouts
- **Vendor durable-execution benchmarks** (Restate 40×/58× claims): vendor-run, workload-shaped. Direction (fine-grained journaling is cheaper) is plausible; multiples are not evidence for Hive decisions.
- **"Crew of agents" autonomy theatre** (CrewAI-style role-play, old AutoGen group chat): demos well, hides control flow, no founder-grade audit trail. Microsoft archiving AutoGen is the market admitting this.
- **Comparison-site precision:** SEO framework guides publish exact versions/prices/stars that disagree across sites and churn weekly. Useful for status direction, trickery if treated as procurement data. LangSmith/CrewAI enterprise metering in particular must be read on vendor pages before any budget claim.
- **SDK lock-in dressed as standards:** OpenAI handoffs and Claude Agent SDK are excellent mechanisms inside single-vendor gravity. Absorbing the SDK ≠ absorbing the pattern; only the pattern is sovereign.
- **Protocol-count hype:** MCP server/download counts and A2A supporter counts are vendor/foundation-reported. Governance move to AAIF is real; counts do not prove any individual server is safe (Find 12).

## What I could not verify
- Live free-tier quotas/limits for Cloudflare Durable Objects, Workflows, Agents SDK in Dec 2026, and whether Hive's current Cloudflare plan covers them — needs live docs/account check (founder-gated account surface, out of read-only scope).
- Exact current versions/dates where sources conflict: AutoGen archive day (12 vs 20 Nov 2026), MAF 1.0 day (2 vs 3 Apr 2026), LangGraph/CrewAI/AG2 latest patches. Direction verified; pins not.
- MCP 2026-07-28 and A2A 1.0 spec text directly (read secondary guides, not spec repos); signed-card verification mechanics unexamined.
- Whether LangGraph/ADK/MAF checkpoint stores can run acceptably on Cloudflare Workers/D1 — assumed poor fit from Python/.NET runtime shape, not tested.
- Real production reliability/autonomy claims for any framework (no independent incident/uptime data in sources; adoption percentages in comparison sites were not absorbed).
- Pricing for LangSmith, CrewAI Enterprise, Vertex Agent Engine, Temporal/Restate Cloud beyond secondary summaries — none verified on vendor pricing pages in this sweep, per free-tier gate none should be needed for Top 3.
