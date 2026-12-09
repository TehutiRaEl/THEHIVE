import { useEffect, useState, useCallback, useRef } from 'react'
import { API_BASE_URL } from '../utils/constants'

// One hook, the whole live hive. Polls the edge Queen's /v11 surface and
// exposes health + agents + arena challenges + the heartbeat pulse trail.
// Degrades gracefully: any endpoint that fails leaves its slice empty and
// sets `online=false` — the tab renders its static shell rather than crashing.

export interface Agent { name: string; elo?: number; soul?: number }
export interface Challenge {
  id: number; challenger: string; challenged: string
  proposition: string; status: string; winner: string | null; created_at?: string
}
export interface Pulse { ts: string; action: string; detail: string }
export interface GovEntry { action: string; article: string; ts?: string }
export interface SoulEntry { agent: string; soul: number }
export interface EloEntry { agent_name: string; rating: number }
export interface TaskEntry { id: number; title?: string; status?: string; [k: string]: unknown }
export interface FallenIdea { id: number; proposition?: string; challenger?: string; challenged?: string; [k: string]: unknown }
export interface ProviderInfo { id: string; label: string; role: string; bound: boolean; how?: string; health?: { ok?: boolean; error?: string } | null }
export interface LlmStatus { active_provider: string; providers: string[]; roster?: ProviderInfo[] }
export interface HiveUpdate { id: number; ts: string; kind: string; title: string; body?: string; needs?: string }
export interface RoadmapEntry {
  agent: string; elo?: number; stage: string; nextStage: string
  soul: number; soulToNext: number; progressPct: number
  level: number; xp: number; xpToNextLevel: number
}
export interface RoadmapHoard extends RoadmapEntry { agentCount: number; totalSoul: number }
export interface Roadmap { agents: RoadmapEntry[]; hoard: RoadmapHoard | null; stages: string[]; note?: string }
export interface DebugEnv { bindings: Record<string, boolean>; secrets_present: string[] }
// GET /v11/ventures: the venture manifest (a mirror of the private venture repo's
// manifest.yaml, with its source SHA and mirror date) plus the business-plans inventory.
export interface VentureInfo {
  id: string
  real_name: string
  real_purpose: string
  status: string
  repos?: string[]
  notes?: string
}
export interface VenturePlan { slug: string; words?: number; path?: string }
export interface VenturesData {
  available: boolean
  reason?: string
  source?: { repo?: string; path?: string; sha?: string; mirrored_at?: string; note?: string } | null
  ventures: VentureInfo[]
  plans: VenturePlan[]
  plans_total_words?: number | null
  plans_note?: string | null
  hash?: string
}
export interface RoadmapCard { title: string; status: string; statusLabel: string; body: string }
export interface DevelopmentRoadmap {
  founderActions: RoadmapCard[]
  decisionsPending: RoadmapCard[]
  inProgress: RoadmapCard[]
  backlog: RoadmapCard[]
  // projects/campaign added 2026-08-08 — populated by scheduled digest workflows
  // (roadmap-digest.yml, campaign-roadmap-digest.yml) reading FULL_PLAN.html/
  // CAMPAIGN.html directly. The Worker route was returning these as empty
  // because bySection() never read either section back out — fixed alongside
  // this type.
  projects: RoadmapCard[]
  campaign: RoadmapCard[]
  snapshot: { founderActionsOutstanding: number; decisions: number; backlogItems: number; projects: number; campaignItems: number }
  generated_at?: string
  note?: string
}

// Kai El's brain status (GET /v11/kai/brain), the Town Hall board (GET /v11/townhall) and the
// file store (GET /v11/files). Each is null when its route does not answer.
export interface KaiBrainStatus {
  bound?: boolean
  write_enabled?: boolean
  counts?: { memories?: number; decisions?: number; training_samples?: number; training_eligible?: number } | null
  error?: string
  recency?: { half_life_days?: number; floor?: number }
  fourdbrain?: { switch_on?: boolean; url_set?: boolean; note?: string }
}
export interface TownHallItem {
  id: number; ts?: string; author_agent?: string; kind?: string; title: string; body?: string
  status?: string; priority?: number; signal_score?: number; claimed_by?: string | null; requires_founder?: number
}
export interface TownHallData { items: TownHallItem[]; limit?: number; offset?: number; detail?: string }
export interface FilesStatus { available: boolean; files: { key: string; size: number; uploaded?: string }[]; note?: string; error?: string }

export interface HiveData {
  online: boolean
  loading: boolean
  health: { status?: string; version?: string; runtime?: string } | null
  agents: Agent[]
  challenges: Challenge[]
  pulse: Pulse[]
  governance: GovEntry[]
  soulBoard: SoulEntry[]
  eloBoard: EloEntry[]
  tasks: TaskEntry[]
  fallen: FallenIdea[]
  llm: LlmStatus | null
  tier3: Record<string, unknown> | null
  updates: HiveUpdate[]
  roadmap: Roadmap | null
  developmentRoadmap: DevelopmentRoadmap | null
  memoryBound: boolean
  aiBound: boolean
  debugEnv: DebugEnv | null
  ventures: VenturesData | null
  kaiBrain: KaiBrainStatus | null
  townhall: TownHallData | null
  files: FilesStatus | null
  // WP-7: true when the Hive is not answering and the data shown is the last good picture from the
  // saved snapshot (only when the caller asked for it). lastGoodAt is when that picture was taken.
  stale: boolean
  lastGoodAt: number | null
  refresh: () => void
}

export interface HiveDataOptions {
  // Keep the last good picture across reloads and outages, stamped (see LastKnownBanner). Only the
  // Kai EL OS shell asks for this; every other caller keeps the old behavior: offline means no data.
  keepLastGood?: boolean
}

type Picture = Omit<HiveData, 'refresh' | 'online' | 'loading' | 'stale' | 'lastGoodAt'>
const SNAPSHOT_KEY = 'hive-last-good'
interface Snapshot { at: number; data: Picture }

function readSnapshot(): Snapshot | null {
  try {
    const raw = window.localStorage.getItem(SNAPSHOT_KEY)
    if (!raw) return null
    const s = JSON.parse(raw) as Snapshot
    return s && typeof s.at === 'number' && s.data ? s : null
  } catch {
    return null
  }
}

function writeSnapshot(s: Snapshot) {
  try { window.localStorage.setItem(SNAPSHOT_KEY, JSON.stringify(s)) } catch { /* quota or blocked: the live picture still works */ }
}

const V11 = `${API_BASE_URL}/v11`

async function j<T>(path: string, timeoutMs = 6000): Promise<T | null> {
  try {
    const r = await fetch(V11 + path, { signal: AbortSignal.timeout(timeoutMs) })
    if (!r.ok) return null
    return (await r.json()) as T
  } catch {
    return null
  }
}

export function useHiveData(pollMs = 30000, options: HiveDataOptions = {}): HiveData {
  const keepLastGood = !!options.keepLastGood
  const lastGood = useRef<Snapshot | null>(keepLastGood ? readSnapshot() : null)
  const [state, setState] = useState<Omit<HiveData, 'refresh'>>(() => lastGood.current
    ? { ...lastGood.current.data, online: false, loading: true, stale: true, lastGoodAt: lastGood.current.at }
    : {
    stale: false, lastGoodAt: null,
    online: false, loading: true, health: null,
    agents: [], challenges: [], pulse: [], governance: [], soulBoard: [],
    eloBoard: [], tasks: [], fallen: [], llm: null, tier3: null, updates: [],
    roadmap: null, developmentRoadmap: null,
    memoryBound: false, aiBound: false, debugEnv: null, ventures: null, kaiBrain: null, townhall: null, files: null,
  })

  const load = useCallback(async () => {
    const [health, agents, challenges, pulse, gov, soul, mem, elo, tasks, fallen, llm, tier3, updates, roadmap, devRoadmap, debugEnv, ventures, kaiBrain, townhall, files] = await Promise.all([
      j<{ status: string; version: string; runtime: string }>('/health'),
      j<{ agents: Agent[] }>('/agents'),
      j<{ challenges: Challenge[] }>('/arena/challenges'),
      j<{ pulse: Pulse[] }>('/pulse'),
      j<GovEntry[]>('/governance/log'),
      j<{ leaderboard: SoulEntry[] }>('/wallet/leaderboard/soul'),
      j<{ vectorize_bound: boolean; ai_bound: boolean }>('/memory/status'),
      j<{ leaderboard: EloEntry[] }>('/grading/leaderboard'),
      j<{ tasks: TaskEntry[] }>('/tasks'),
      j<{ hall_of_fallen_ideas: FallenIdea[] }>('/arena/fallen'),
      j<LlmStatus>('/llm/status'),
      j<Record<string, unknown>>('/tier3/status'),
      j<{ updates: HiveUpdate[] }>('/updates'),
      j<Roadmap>('/roadmap'),
      j<DevelopmentRoadmap>('/roadmap/development'),
      j<DebugEnv>('/debug/env'),
      j<VenturesData>('/ventures'),
      j<KaiBrainStatus>('/kai/brain'),
      j<TownHallData>('/townhall'),
      j<FilesStatus>('/files'),
    ])
    const picture: Picture = {
      health,
      agents: agents?.agents ?? [],
      challenges: challenges?.challenges ?? [],
      pulse: pulse?.pulse ?? [],
      governance: Array.isArray(gov) ? gov : [],
      soulBoard: soul?.leaderboard ?? [],
      eloBoard: elo?.leaderboard ?? [],
      tasks: tasks?.tasks ?? [],
      fallen: fallen?.hall_of_fallen_ideas ?? [],
      llm: llm ?? null,
      tier3: tier3 ?? null,
      updates: updates?.updates ?? [],
      roadmap: roadmap ?? null,
      developmentRoadmap: devRoadmap ?? null,
      memoryBound: !!mem?.vectorize_bound,
      aiBound: !!mem?.ai_bound,
      debugEnv: debugEnv ?? null,
      ventures: ventures && ventures.available === true && Array.isArray(ventures.ventures) ? ventures : null,
      kaiBrain: kaiBrain && typeof kaiBrain === 'object' && 'bound' in kaiBrain ? kaiBrain : null,
      townhall: townhall && Array.isArray(townhall.items) && !townhall.detail ? townhall : null,
      files: files && typeof files.available === 'boolean' ? files : null,
    }
    if (health) {
      const at = Date.now()
      lastGood.current = { at, data: picture }
      if (keepLastGood) writeSnapshot(lastGood.current)
      setState({ ...picture, online: true, loading: false, stale: false, lastGoodAt: at })
    } else if (keepLastGood && lastGood.current) {
      // The Hive did not answer: keep showing the last good picture, marked stale and stamped,
      // instead of blanking the screen or inventing numbers.
      setState({ ...lastGood.current.data, online: false, loading: false, stale: true, lastGoodAt: lastGood.current.at })
    } else {
      setState({ ...picture, online: false, loading: false, stale: false, lastGoodAt: null })
    }
  }, [keepLastGood])

  useEffect(() => {
    load()
    if (pollMs <= 0) return
    const t = setInterval(load, pollMs)
    return () => clearInterval(t)
  }, [load, pollMs])

  return { ...state, refresh: load }
}
