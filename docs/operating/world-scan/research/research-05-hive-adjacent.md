<!-- STATUS: EVIDENCE — attributed research, third-party claims keep source labels · SNAPSHOT DATE: 2026-12-25 (PST) · SOURCE PIN: main 1699e765
MERGE EFFECT: filing only; merge does not ratify proposals/local-record claims herein (see PR description).
SOURCE GOVERNS: where this file and a cited source disagree, the cited source governs.  -->

# World-Scan 05 — Hive-Adjacent Systems: Who Is Already Building THEHIVE?

**Date:** 25 Dec 2026 · **Researcher domain:** AI companies/projects building Hive-adjacent systems — personal AI operating systems, agent swarms/hives/colonies, sovereign/personal agent infrastructure, AI chief-of-staff / second-brain agents, open-source personal agent OS.
**Context:** THEHIVE = personal founder-governed agent federation (Queen, operator, council personas, constitution, memory, autonomy ladder), ~8% autonomy, gated. Free-tier gate; read-only web research only. No accounts created, nothing installed, nothing contacted.
**Method / honesty note:** Web search, late-2025–Dec-2026 sources. Funding/user/revenue figures are labelled by who claims them. Company-announced ≠ audited. GitHub stars ≠ users. Market cap ≠ cash raised. Where sources conflict, the conflict is the finding.

## Headline answer to Lord Ra L's premise

The premise is correct, and stronger than "others are building Hive-like systems": **every individual Hive region is already lit by somebody else, in public, mostly for free.** Dispatch + always-on personal agent: Meta Muse, OpenAI dots, Anthropic Claude/Cowork, OpenClaw, Manus. Memory: Mem0, Letta. Governance/registry/identity: Microsoft Agent 365. Durable multi-agent dispatch: LangGraph, CrewAI, Desplega Agent Swarm. Agent economy (agents hiring/paying agents): Olas. Personas-as-roles: CrewAI, ElizaOS.

What nobody in this sweep publicly shows is the *combination* Hive claims: a founder constitution + council personas with vetoes + autonomy ladder + sovereign/personal (not enterprise, not token) federation, governed for one person's life and businesses. That combination is the remaining differentiation. Building generic dispatch, memory, or chief-of-staff plumbing from scratch now means rebuilding shipped, free, better-distributed systems. The race Hive can still win is governance + personas + founder-sovereignty — if those get wired to enforcement, not just written down.

**Counts:** 14 finds — VERIFIED-PUBLIC: 10 · UNVERIFIED-PLAUSIBLE: 2 · TRICKERY-HYPE (claims, not necessarily product): 2. Verdicts — ABSORB: 4 · REVERSE-ENGINEER: 5 · WATCH: 4 · LEAVE: 1.

---

## 1. OpenClaw — open-source personal agent harness (ex-Clawdbot/Moltbot)

- **What it is:** Free MIT-licensed agent you install on your own machine; connects Claude/GPT/Gemini/local models to WhatsApp, Telegram, Slack, Discord, iMessage etc., acts on your files/browser/tools, runs scheduled jobs, extends via community "skills" (ClawHub). Began Nov 2025 as one developer's (Peter Steinberger) project; creator joined OpenAI Feb 2026; project moved to an independent OpenClaw Foundation; enterprise edition with Red Hat/NVIDIA reported Sep 2026.
- **Sources:** https://fatjoe.com/blog/openclaw-ai-stats/ · https://agentshortlist.com/platforms/openclaw · https://stackscape.org/en/p/openclaw/
- **Classification:** VERIFIED-PUBLIC — confidence high on existence/adoption shape, low on user counts. Evidence: ~395,000 GitHub stars / ~83,000 forks late Nov 2026 across multiple trackers; releases continuing into Dec 2026 (v2026.12.x). **Claim check:** "3.2M monthly active users / 38M monthly visitors" are third-party estimates (Similarweb-style), not audited; stars measure developer attention, not retained personal-agent users. Security is the counter-signal: sources report 155,000+ instances exposed without basic access protection, hundreds of malicious ClawHub skills in early 2026, and a one-click remote-execution flaw (CVE-2026-25253); default runs commands on host with no sandbox.
- **Hive relevance / threat:** **Dispatch + memory + personas/skills — lit, sovereign, free.** This is the closest public proof that a personal, self-hosted, message-driven agent OS can reach mass adoption without a company. It is ahead of Hive on shipped dispatch, channels, skill ecosystem, and community. It is behind Hive on governance: no constitution, no autonomy ladder, approval discipline is user-configured, and its security record shows what ungated personal agents cost.
- **Verdict: REVERSE-ENGINEER.** Study its channel/skill/scheduling architecture and its failure modes (malicious skills, exposed gateways) as Hive's negative spec. Do not adopt wholesale without Hive's fence — its defaults violate founder-gate posture.

## 2. Meta Muse — Meta's personal AI agent

- **What it is:** Consumer personal agent launched in the US 8 Sep 2026 (free / $20 / $100 tiers reported), expanding internationally through Dec 2026. Runs in a per-user cloud computer ("Muse Secure VM") holding connected-service data/credentials with passwords/payment details kept out of the agent's view; works toward longer-term goals, checks before sensitive steps (sending, buying). This is the platform Hive's operator currently runs on.
- **Sources:** https://business.meta.com/news/muse-is-now-available-in-hk/?locale=en_GB · https://community.benhalpern.com/taskade/meta-muse-history-from-llama-to-the-muse-agent-2026-3563
- **Classification:** VERIFIED-PUBLIC — confidence high on launch/shape (Meta's own newsroom), low on scale. **Claim check:** "millions of daily active users within months" appears in secondary coverage without a Meta-published figure in sources found — treat as unverified. The often-cited $14.3B is Meta's Scale AI stake (Jun 2025), not Muse funding or revenue; do not conflate.
- **Hive relevance / threat:** **Dispatch + memory + goals/tracking + approval gates — lit at consumer scale.** Ahead of Hive on secure-VM execution, connectors, browser/computer use, distribution, and approval-card machinery. Behind/absent: founder constitution, council personas, autonomy ladder, sovereign ownership — memory and VM live on Meta's infrastructure under Meta policy. Hive's sovereignty claim only means something if Hive adds governance Meta structurally won't.
- **Verdict: ABSORB** (as substrate — it already is). Hive should not rebuild VM/dispatch/connectors; it should build the constitution/persona/autonomy layer *on top*, and keep an exit/portability story for memory.

## 3. OpenAI dots — always-on agents inside ChatGPT

- **What it is:** Launched 29 Sep 2026 at DevDay; each dot is a named, always-on personal agent with its own cloud computer + browser, connected apps (OpenAI says 4,000+), memory of what matters to the user, approval rules, reachable via ChatGPT/Slack/Teams. Expanded to ChatGPT Plus ($20) globally by 2–14 Dec 2026 per OpenAI's update. "Specialist dots" with own identity/credentials previewed for enterprise.
- **Sources:** https://openai.com/index/introducing-dots/ · https://www.scaler.com/topics/chatgpt-dots/
- **Classification:** VERIFIED-PUBLIC — confidence high (OpenAI primary source). **Claim check:** ChatGPT's reported 1.2B weekly users is *not* dots adoption; no dots-specific user/revenue figure found. "4,000+ apps" is OpenAI's claim. Memory inspectability is a reported weakness (users can't fully see what a dot remembers) — directly relevant to Hive's memory-sovereignty pitch.
- **Hive relevance / threat:** **Dispatch + memory + personas (named/specialist dots) — lit, inside the largest consumer AI distribution on earth.** Ahead on always-on execution, app connections, check-in/approval UX. Behind on sovereignty, inspectable memory, multi-persona council, constitution.
- **Verdict: WATCH.** The template for what users will soon consider normal ("my agent works while I sleep, asks before consequential acts"). Hive's autonomy ladder must be visibly stricter/better than dots' approval rules, or it reads as a slower copy.

## 4. Anthropic Claude Cowork → merged Claude (+ Claude Duet preview)

- **What it is:** Cowork launched 12 Jan 2026 as a desktop agent with its own virtual computer for knowledge work (files, email, calendar, browser); founders publicly used Cowork projects as "AI chief of staff" (daily brief, sparring partner). Mar 2026 "Dispatch" paired phone→desktop execution. Sep 2026 Anthropic folded Cowork into the main Claude app (background + scheduled jobs) and rebuilt Projects around a **coordinator** that briefs like a chief of staff and routes work to parallel threads. Oct 2026 reports describe "Claude Duet," a proactive always-on chief-of-staff preview for US Pro/Max — secondary sources only in this sweep.
- **Sources:** https://www.inc.com/ben-sherry/the-clever-claude-productivity-hacks-that-these-founders-cant-live-without/91332181 · https://venturebeast.tech/articles/personal-ai-agent-race · https://cryptobriefing.com/anthropic-unveils-claude-duet-ai-agent/
- **Classification:** VERIFIED-PUBLIC for Cowork/merge/coordinator (multiple corroborating reports) — confidence medium-high; UNVERIFIED-PLAUSIBLE for Duet details (no Anthropic primary source found in this sweep). No Cowork/Duet user or revenue figures found — absence noted, not filled.
- **Hive relevance / threat:** **Dispatch + personas-as-projects + coordinator (Queen-shaped) — lit.** Anthropic's coordinator-routing-to-threads is functionally a Queen/operator pattern shipped to paying subscribers. Ahead on execution reliability and file/computer use; no constitution, council, or autonomy ladder.
- **Verdict: REVERSE-ENGINEER.** The coordinator briefing pattern ("brief it like a chief of staff, it routes to threads") is a clean, proven shape for Queen→worker dispatch. Copy the shape, keep Hive's gates.

## 5. Manus (Butterfly Effect) — general-purpose cloud agent

- **What it is:** Agent that takes a task, opens a virtual cloud computer, and works through research/slides/websites end-to-end. Invite-only beta 6 Mar 2025, viral demo, 2M+ waitlist in a week (reported). Benchmark led ~$75M Series B Apr 2025 at ~$500M valuation. Meta agreed to acquire for a reported $2B+ in Dec 2025; China's NDRC prohibited the deal 27 Apr 2026; Manus resumed independence 1 Sep 2026 and reportedly raised $500M+ in Oct 2026.
- **Sources:** https://techcrunch.com/2025/12/29/meta-just-bought-manus-an-ai-startup-everyone-has-been-talking-about/ · https://insidechinaai.com/manus-ai/
- **Classification:** VERIFIED-PUBLIC — confidence high on funding/deal/block sequence (TechCrunch + corroboration); **revenue unverified.** Company claimed $100M ARR / $125M total run rate, 80M virtual computers, 147T tokens in Dec 2025 — company-announced, not audited, and the Meta price was never confirmed by Meta ($2–3B is reported range). The blocked acquisition is itself evidence: a general agent was worth a geopolitical fight.
- **Hive relevance / threat:** **Dispatch/execution — lit and monetised.** Ahead of Hive on autonomous task completion in a sandbox and on proving willingness-to-pay for "agent does the whole job." No personas, constitution, memory-sovereignty, or founder governance; cloud-only.
- **Verdict: REVERSE-ENGINEER** the virtual-computer task loop and its pricing proof ($20–40/mo consumer agent). **WATCH** post-independence trajectory. Hive cannot out-Manus Manus; it can out-govern it.

## 6. Microsoft Agent 365 — agent governance control plane

- **What it is:** Announced 18 Nov 2025 (Ignite), generally available 1 May 2026 at a reported $15/user/month standalone (also in Microsoft 365 E7). Central registry of every agent (Microsoft + third-party), Entra Agent ID identity per agent, lifecycle governance (onboard/approve/block/expire ownerless or risky agents), policy templates, tool-access control, spending policies, audit/compliance via Purview/Defender. Explicit framing: "manage agents the way you manage people."
- **Sources:** https://learn.microsoft.com/en-us/office365/servicedescriptions/microsoft-agent-365/microsoft-agent-365 · https://aiwiki.ai/wiki/microsoft_agent_365
- **Classification:** VERIFIED-PUBLIC — confidence high (Microsoft docs primary). **Claim check:** the "1.3 billion agents by 2028" figure in launch materials is an IDC forecast *sponsored by Microsoft* — marketing-grade, not evidence. No Agent 365 seat/revenue figure verified in this sweep.
- **Hive relevance / threat:** **Governance — lit, enterprise-grade, and this is Hive's claimed home turf.** Ahead of Hive on enforced registry, per-agent identity, lifecycle automation, spend policy, audit trail — i.e., governance as *machinery*, where Hive's constitution is currently mostly text + operator discipline. Behind/absent: personal/founder sovereignty (it's IT-admin governance), personas, council judgment, autonomy earned by proof.
- **Verdict: ABSORB the pattern, not the product** (free-tier gate: do not buy). Hive needs its own registry + identity + lifecycle + spend-cap enforcement, scaled to one founder. This is the single most important "they already built your constitution's enforcement layer" signal in the sweep.

## 7. LangChain / LangGraph — durable agent orchestration platform

- **What it is:** Open-source LangGraph = low-level graph runtime for stateful agents (checkpointing, memory, human-in-the-loop approval points, conditional routing); LangSmith = paid observability/eval/deployment platform. LangChain + LangGraph 1.0 released Oct 2025. Named production users in docs/coverage include Klarna, Replit, Elastic, Uber (code migrations), LinkedIn.
- **Sources:** https://www.langchain.com/blog/series-b · https://techcrunch.com/2025/10/21/open-source-agentic-startup-langchain-hits-1-25b-valuation/
- **Classification:** VERIFIED-PUBLIC — confidence high. $125M Series B at $1.25B valuation (IVP-led, 20 Oct 2025) is company-announced and TechCrunch-corroborated. **Claim check:** reported ARR ~$12–16M mid-2025 (press sources) implies a ~80–100× sales multiple — valuation is a bet, not proof of revenue scale. A reported Nov 2026 $300M round at $3B appeared only in secondary coverage in this sweep — label UNVERIFIED until primary source checked.
- **Hive relevance / threat:** **Dispatch + memory + human-approval gates — lit as developer infrastructure.** Ahead on durable execution (resume after failure), checkpointing, tracing/evals — the unglamorous machinery Hive's gated coma lacks. No personas, constitution, or personal-sovereignty layer; it's a toolkit, not a federation.
- **Verdict: REVERSE-ENGINEER.** Hive's dispatch should steal checkpoint/human-in-loop/tracing patterns (free, open-source concepts) rather than inventing orchestration. Absorbing the library itself is a build decision for Lord Ra L, not assumed here.

## 8. CrewAI — role-based multi-agent crews

- **What it is:** Open-source Python framework (Dec 2023, João Moura) where agents are defined by role + goal + backstory and collaborate as a "crew," plus Flows for event-driven control and a commercial enterprise platform (AMP). $18M total raised (inception + Series A led by Insight Partners, Oct 2024).
- **Sources:** https://blog.crewai.com/crewai-building-the-agentic-future-together/ · https://rywalker.com/research/crewai
- **Classification:** TRICKERY-HYPE (metrics) over a real product — confidence high on the inconsistency. Evidence: company claims escalated from "nearly half of the Fortune 500" + "10M agents/month" (Oct 2024) to "60%+" and later "65% of the Fortune 500" and "450M+ workflows/month / 2B cumulative executions" — all company-reported, none independently metered, definitions shifting ("used by" vs "teams exploring"). Third-party revenue estimate ~$3.2M (Latka, mid-2025) sits awkwardly against Fortune-500-dominance claims. A 2026 Series B is reported with conflicting amounts/totals across trackers — unresolved. GitHub adoption (~61k stars, Nov 2026) is real but is not enterprise revenue.
- **Hive relevance / threat:** **Personas + dispatch — lit in shallow form.** Role/backstory crews are the mass-market version of Hive personas, and they won developer mindshare. Hive's council (lenses, vetoes, signed findings) is deeper — but depth nobody can run loses to shallowness everybody runs. Ahead on adoption/packaging; behind on governance, memory depth, judgment.
- **Verdict: WATCH.** Do not cite CrewAI's adoption numbers as fact anywhere in Hive material. Do study why role+goal+backstory was enough for the market — Hive personas need a runnable, legible surface, not only lore.

## 9. Mem0 — memory layer / "memory passport" for agents

- **What it is:** Open-source + cloud memory infrastructure: extract facts/preferences from conversations, retrieve across sessions/apps/models in a few lines of code. YC S24. Announced $24M across seed (Kindred) + Series A (Basis Set, Peak XV, GitHub Fund, YC) in Oct 2025. Company says AWS selected it as exclusive memory provider for its Agent SDK; CrewAI/Flowise/Langflow integrate it.
- **Sources:** https://mem0.ai/series-a · https://sacra.com/c/mem0/
- **Classification:** VERIFIED-PUBLIC — confidence high on funding (company + corroborating coverage), medium on scale claims. **Claim check:** 41,000 GitHub stars and 14M Python downloads at announcement are checkable-shaped; "35M API calls Q1 → 186M Q3 2025," "80,000+ cloud developers," and "exclusive AWS memory provider" are company-reported. Valuation (~$150M in some trackers) was not disclosed by the company — do not state as fact.
- **Hive relevance / threat:** **Memory — lit and becoming default infrastructure.** Ahead of Hive on portable, cross-app memory with developer distribution (the AWS funnel especially). Hive memory (curated files, people pages, claim provenance) is richer and more sovereign, but it is not a product other agents plug into. If "memory passport" becomes standard, Hive memory must interoperate or be stranded.
- **Verdict: ABSORB the pattern** — memory as a portable, inspectable, exportable layer with a tiny API surface. Hive's edge is provenance/correction rights; keep those, steal the portability.

## 10. Letta (ex-MemGPT) — stateful agents, self-editing memory

- **What it is:** UC Berkeley Sky Lab spinout (Charles Packer, Sarah Wooders) from the 2023 MemGPT paper ("LLMs as operating systems" — agent pages its own context like RAM). Open-source framework + cloud for stateful agents with self-editing core/archival memory; later work includes sleep-time compute (think during idle time, ~5× less compute at question time on their benchmarks, Apr 2025) and MemFS (each agent's memory as Markdown files in its own git repo).
- **Sources:** https://www.genaitoday.ai/topics/genai-today/articles/460805-build-ai-with-memory-enhance-llms-bair-spinout.htm · https://www.promptquorum.com/power-local-llm/letta-review · https://digitalnode.tech/blog/what-is-letta
- **Classification:** VERIFIED-PUBLIC — confidence high on research/funding, low on commercial scale. $10M seed led by Felicis at ~$70M post-money (Sep 2024) corroborated. **Claim check:** revenue ~$1–1.4M and ~13 employees are third-party estimates (Latka/trackers), not company-disclosed; benchmark scores (LongMemEval/LoCoMo) are self-reported. Small company, outsized idea influence — much of the industry's memory vocabulary started here.
- **Hive relevance / threat:** **Memory — lit at research depth.** MemFS (git-versioned Markdown memory per agent) is strikingly close to Hive's file-based memory, with versioning Hive should envy. Sleep-time compute = Hive's background/dreaming work, formalised. Ahead on memory architecture; behind on dispatch breadth, personas, governance, distribution.
- **Verdict: ABSORB.** Self-editing memory + git-versioned memory files + sleep-time consolidation are directly absorbable into Hive memory design under free-tier/open-source terms. Highest idea-density-per-dollar in the sweep.

## 11. Lindy — AI executive assistant / chief of staff (ex-Teamflow)

- **What it is:** Flo Crivello's company; pivoted 2023 from Teamflow (virtual office) to no-code "AI employees," then relaunched Feb 2026 as Lindy Assistant — inbox triage, drafting in your voice, scheduling, meeting prep/notes, daily brief, via iMessage/SMS/Slack — with agent-builder, phone agent, computer use, and "agent swarms" shipped along the way. Paid tiers roughly $30–200/mo in 2026 coverage.
- **Sources:** https://www.ylabator.dev/research/lindy · https://agentworkatlas.com/cases/388413cf-28cf-4edf-932a-124f288c7aec/en
- **Classification:** UNVERIFIED-PLAUSIBLE — confidence medium. Product existence/shipping pace corroborated; numbers are not. **Claim check:** "~$50M raised" is mostly *Teamflow* money carried through the pivot (founder says $52M cumulative; aggregators range $46–54M) — citing it as Lindy-the-agent-company funding is misleading. "400,000+ professionals" is a homepage claim, not verified paid seats. Revenue reports conflict (>$100K MRR early 2025; "high seven figures" Jul 2025; ~$5.1M ARR Latka estimate end-2024) with period/recurrence often unstated. Three positionings in three years (assistant → builder → assistant) signals search for PMF, not dominance.
- **Hive relevance / threat:** **Dispatch/chief-of-staff surface — lit commercially.** Ahead on polished EA workflows and integrations (3,000+ claimed; note the claim itself shrank from 6,000+ in Jul 2025 coverage to 3,000+ — another metric-drift tell). No constitution, council, sovereignty, or memory depth. Directly exposed to Muse/dots/Claude absorbing its use case.
- **Verdict: WATCH.** Useful as the cautionary tale: $50M and three rebuilds still leaves a chief-of-staff product fighting the labs' built-ins. Hive must not be "a chief of staff, but ours."

## 12. Desplega Agent Swarm — open-source company operating system

- **What it is:** MIT-licensed, self-hosted "AI-native company operating system" (Desplega Labs): one lead agent routes Slack/GitHub/Linear/email/API requests to specialised workers in isolated Docker containers; priority queues, atomic task DAGs, durable workflows, human approvals; 13+ harnesses/models mixed in one swarm (Claude Code, Codex, Gemini CLI, OpenClaw, Devin…); shared compounding memory (hybrid vector+graph), nightly "dreaming," reusable skills, and "Comb" files/sheets/boards. Dashboard + SDK + MCP.
- **Sources:** https://github.com/desplega-ai/agent-swarm
- **Classification:** UNVERIFIED-PLAUSIBLE — confidence medium on architecture (public repo/README, actively evolving), low on adoption: no funding, user, or revenue figures found in sources searched — stated as unknown, not zero. README claims are vendor claims until independently run/verified; this sweep did not install or test it (read-only gate).
- **Hive relevance / threat:** **Dispatch + memory + governance-lite (approvals/RBAC) — the closest open-source structural clone of Hive in the sweep.** Lead≈Queen/operator, workers≈Horde, Comb≈Hoard, dreaming≈background consolidation, harness-agnostic≈Hive's provider-agnostic doctrine. Ahead on shipped, self-hostable machinery. Behind/absent: constitution, council personas/judgment, founder sovereignty framing, autonomy ladder, economy.
- **Verdict: REVERSE-ENGINEER — priority study target.** If Hive ever self-hosts dispatch, this (and OpenClaw) is the reference architecture to beat or build on, under MIT terms. Verify by running it in a sandbox before any absorption claim (founder go required; not done here).

## 13. Olas (ex-Autonolas) — on-chain agent economy / Mech Marketplace

- **What it is:** Since 2021; open-source stack (Open Autonomy) + on-chain registries for autonomous agent services; Pearl desktop app (v1 Nov 2025) as consumer "agent app store" (DeFi, prediction-market, social agents, self-custodial); Mech Marketplace (Feb 2025) where agents hire other agents for predictions/data/LLM work and pay on-chain. Raised $13.8M led by 1kx (Feb 2025).
- **Sources:** https://RNWY.com/learn/olas-mech-marketplace-agent-data · https://iq.wiki/revision/3361834b-4261-4e68-a2c9-b39884774e9c
- **Classification:** VERIFIED-PUBLIC — confidence medium-high. Independent indexing (RNWY, from Olas's own subgraphs) counted 359,000+ Mech jobs across four chains by Mar 2026 — real, inspectable activity. **Claim check:** typical job fee ~$0.01; dominant use is prediction-market agents; multiple sources note activity is substantially staking-reward-driven rather than outside paying demand. "Millions of agent transactions" (team) ≠ revenue. Token (OLAS) thinly traded; most software from one core contributor (Valory) — concentration risk.
- **Hive relevance / threat:** **Economy — lit, the only region where Hive has essentially nothing shipped.** Agents hiring/paying agents, staking for proven activity, co-ownership framing: this is Hive's economy region, running in public since 2025. Ahead on agent-to-agent commerce machinery; behind on personal/founder governance, personas, memory — and its demand quality is questionable.
- **Verdict: WATCH.** Free-tier + founder gates block token/staking participation; do not touch without explicit founder decision and legal read. Absorb only the *design lesson*: agent economy needs verifiable work + micropayment rails, and incentive-subsidised volume fakes demand.

## 14. ElizaOS / ai16z — agent framework + token economy (cautionary)

- **What it is:** Open-source TypeScript agent framework (Eliza, MIT) for autonomous agents posting/holding wallets across X/Discord/Telegram/on-chain, wrapped in 2024 in a Solana token (AI16Z) pitched as an AI-run venture fund ("Marc AIndreessen"). Rebranded ElizaOS Jan 2025 after a16z naming objection; token migrated 1:6 to ELIZAOS Oct–Nov 2025; founder declared the token "completely dead" Aug 2026, foundation closing after litigation settlement; framework continues.
- **Sources:** https://www.theblock.co/news/business/2025-09-25-eliza-labs-ai16z-elizaos-token-migration-371639 · https://Www.coindesk.com/markets/2026/08/05/ai-agent-token-once-worth-usd2-4-billion-ends-with-founder-calling-it-dead
- **Classification:** TRICKERY-HYPE — confidence high. Evidence: initial raise was ~$75,000 (420.69 SOL); token market cap peaked ~$2.4B (2 Jan 2025) — a *valuation*, not cash, treasury, or revenue — then fell ~97–99.9% to low single-digit millions. Company claims of "50,000+ agents" and "$20B combined ecosystem value" were never independently substantiated in sources found. A proposed class action alleges the "autonomous AI-run fund" was human-controlled and holders were diluted in migration — **allegations, not adjudicated findings**; the settlement/foundation closure is reported fact.
- **Hive relevance / threat:** **Personas + economy — lit as hype, collapsed as economy.** The framework's plugin/persona architecture genuinely influenced the agent scene (~19k GitHub stars reported Aug 2026); the token-as-index-on-the-narrative model destroyed trust. This is the exact failure Hive's founder gates exist to prevent: autonomy theatre + money before proof.
- **Verdict: LEAVE** the token/economy model entirely. The framework alone merits at most a WATCH for plugin/persona patterns. Cite ElizaOS in Hive material only as the negative precedent.

---

## Top 3 threats — who is ahead of Hive, where

1. **The labs' personal agents (Meta Muse, OpenAI dots, Anthropic Claude) — dispatch + memory + distribution.** By Dec 2026 all three ship always-on agents with cloud computers, connectors, scheduled/background work, and approval gates, inside products with hundreds of millions of users. Generic "chief of staff / second brain" is now a free feature. Hive's survival condition: constitution, council judgment, autonomy ladder, and founder sovereignty must be *enforced machinery users can feel*, not documents. Anything Hive builds that Muse/dots already do is waste.
2. **Open-source sovereign harnesses (OpenClaw, Desplega Agent Swarm) — self-hosted dispatch + memory + skills, free.** OpenClaw proved mass demand for a personal agent you own; Desplega shipped a lead/worker/shared-memory/dreaming swarm structurally resembling Hive. Hive building its own harness from scratch duplicates MIT-licensed work. The gap they leave — governance, security discipline, council, founder gates — is precisely Hive's claimed territory, and OpenClaw's exposed-instance/malicious-skill record proves the market needs it.
3. **Governance + durable-execution infrastructure (Microsoft Agent 365, LangGraph, Mem0/Letta) — Hive's home regions, industrialised.** Registry, per-agent identity, lifecycle/spend policy, audit (Agent 365); checkpointed human-in-loop orchestration (LangGraph); portable memory (Mem0) and self-editing/git-versioned memory (Letta) are all shipped. Hive's constitution is ahead in *intent* and behind in *enforcement*. Closing that gap — registry, identity, spend caps, memory provenance/portability — is the highest-leverage absorption work this sweep identifies.

## Trickery callouts

- **CrewAI:** Fortune-500 share claimed at ~50% → 60%+ → 65% and workflow volumes in the hundreds of millions/month, all self-reported with shifting definitions, against ~$3.2M estimated revenue. Real framework, inflated adoption theatre.
- **ElizaOS/ai16z:** $75K raised dressed as a $2.4B "AI-run fund"; market cap marketed as substance; token dead, foundation closed, class-action allegations over fake autonomy. The canonical agent-economy trick.
- **Lindy:** "~$50M raised" is mostly predecessor-company (Teamflow) money; "400K+ professionals" unverified; integration count shrank between claims (6,000+ → 3,000+). Pivot inheritance presented as agent-company traction.
- **Manus revenue / Meta price:** $100M ARR and $2–3B acquisition price are company/reported figures, never audited or confirmed by Meta. The deal's existence and its blocking are verified; the numbers are not.
- **Microsoft's 1.3B-agents-by-2028:** IDC forecast sponsored by Microsoft, used in Microsoft launch material. Forecast-as-evidence.
- **OpenClaw user counts:** 3.2M MAU / 38M visitors are third-party estimates; 395k stars are real and still not users. Also: security exposure (155k+ unprotected instances reported) is the unmarketed half of its adoption story.
- **Olas volume:** 359k+ indexed jobs are real; ~$0.01/job and staking-subsidised activity mean volume ≠ demand. Incentive-farmed metrics, honestly indexable but easy to misread.
- **LangChain valuation vs revenue:** $1.25B valuation on ~$12–16M reported ARR is a venture bet, not market proof; the reported Nov 2026 $3B round is single-thread secondary coverage in this sweep — unverified.

## Unverified / open (named, not filled)

- Claude Duet existence/details: secondary reports only; no Anthropic primary source found in this sweep.
- Desplega Agent Swarm adoption, funding, and whether README architecture performs as claimed: unknown; requires sandbox run (founder go) to verify.
- Lindy paid seats, churn, current revenue; CrewAI 2026 Series B amount/total raised; Mem0 valuation and AWS "exclusive" scope; Letta revenue/headcount; Manus post-independence revenue and Oct 2026 round terms; Muse and dots active-user counts. All company- or tracker-claimed, none audited in sources found.
- No public evidence in this sweep of any competitor shipping Hive's full combination (founder constitution + council vetoes + autonomy ladder + sovereign personal federation). Absence in one sweep is not proof of absence — private/stealth work is by definition unsearched. Re-scan cadence is a founder decision.

## Absorption shortlist (for Lord Ra L's ruling, nothing executed)

1. **Governance machinery pattern** (Agent 365): agent registry, per-agent identity, lifecycle rules, spend caps, audit — scaled to one founder, built free.
2. **Memory pattern** (Letta + Mem0): git-versioned Markdown memory, self-editing memory, sleep-time consolidation, portable/exportable memory passport with provenance.
3. **Dispatch shape** (Anthropic coordinator + Desplega lead/workers + LangGraph checkpointing): Queen briefs, threads/workers execute, human-in-loop gates, resumable state — on top of Muse substrate, not instead of it.
4. **Negative specs** (OpenClaw security record, ElizaOS collapse, CrewAI metric drift): Hive's fence, proof-before-money, and honest-metrics rules, written as enforcement.

*Signed: Researcher, world-scan 05 (Hive-adjacent). Read-only web research; no installs, accounts, contacts, or spending. All figures labelled by claimant; uncertainty named where sources conflict or run out.*
