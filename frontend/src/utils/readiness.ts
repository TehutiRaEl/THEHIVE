import type { DebugEnv } from '../hooks/useHiveData'

// "Bindings": how many of the Hive's real capabilities are switched on right now, read live from
// GET /v11/debug/env (Cloudflare bindings and secret NAMES only; no value is ever exposed).
//
// This replaces "Queen N%", which mixed this live figure with hand-typed constants dated
// 2026-08-01 (a pytest coverage number and a count of open decisions), so it could never read
// above about 64% and was not the Queen's progress at all. Only measured facts remain. If the
// route does not answer, nothing is shown (null), never an estimate.

export interface BindingCheck {
  label: string
  bound: boolean
}

export interface BindingsReport {
  bound: number | null
  total: number
  checks: BindingCheck[]
  degraded: boolean // true when /v11/debug/env could not be read
}

const CHECKS: { label: string; test: (e: DebugEnv) => boolean }[] = [
  { label: 'Workers AI', test: (e) => !!e.bindings.AI },
  { label: 'Vectorize memory', test: (e) => !!e.bindings.VECTORIZE },
  { label: 'File store (R2)', test: (e) => !!e.bindings.FILES },
  { label: 'Rate-limit store', test: (e) => !!e.bindings.RATE_LIMIT_KV },
  { label: 'Job queue', test: (e) => !!e.bindings.LLM_QUEUE },
  { label: 'Cloudflare Access', test: (e) => !!e.bindings.ACCESS_CONFIGURED },
  { label: 'Founder key', test: (e) => e.secrets_present.includes('FOUNDER_KEY') },
]

export function computeBindings(debugEnv: DebugEnv | null): BindingsReport {
  if (!debugEnv) return { bound: null, total: CHECKS.length, checks: [], degraded: true }
  const checks = CHECKS.map((c) => ({ label: c.label, bound: c.test(debugEnv) }))
  return { bound: checks.filter((c) => c.bound).length, total: CHECKS.length, checks, degraded: false }
}
