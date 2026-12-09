import { useEffect, useState } from 'react'
import type { HiveData } from '../../hooks/useHiveData'

// WP-7: when the Hive is not answering, the shell shows the last good picture it saved. That picture
// is real but old, so it is stamped here in plain words, with its age, instead of passing as live.
function age(ms: number): string {
  const s = Math.max(0, Math.round(ms / 1000))
  if (s < 60) return `${s}s ago`
  const m = Math.round(s / 60)
  if (m < 60) return `${m} min ago`
  const h = Math.round(m / 60)
  if (h < 48) return `${h} h ago`
  return `${Math.round(h / 24)} days ago`
}

export default function LastKnownBanner({ hive }: { hive: Pick<HiveData, 'stale' | 'loading' | 'lastGoodAt' | 'refresh'> }) {
  const [now, setNow] = useState(() => Date.now())
  useEffect(() => {
    if (!hive.stale) return
    const t = setInterval(() => setNow(Date.now()), 15000)
    return () => clearInterval(t)
  }, [hive.stale])
  // Not while the first fetch after a reload is still in flight: that is not yet a failure.
  if (!hive.stale || hive.loading || !hive.lastGoodAt) return null
  const when = new Date(hive.lastGoodAt).toLocaleString()
  return (
    <div
      role="status"
      data-testid="last-known-banner"
      className="shrink-0 flex flex-wrap items-center gap-x-3 gap-y-1 px-3 py-1.5 border-b text-[11px]"
      style={{ color: 'rgb(var(--c-warn-300))', background: 'rgb(var(--c-warn-400) / 0.12)', borderColor: 'rgb(var(--c-warn-400) / 0.35)' }}
    >
      <strong className="tracking-wide">Last known, not live.</strong>
      <span>The Hive is not answering. These numbers are from {age(now - hive.lastGoodAt)} ({when}).</span>
      <button
        onClick={hive.refresh}
        className="ml-auto px-2 py-0.5 rounded border hover:opacity-80"
        style={{ borderColor: 'rgb(var(--c-warn-400) / 0.5)' }}
      >
        Try again
      </button>
    </div>
  )
}
