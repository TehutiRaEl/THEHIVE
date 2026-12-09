// One shared, measured round-trip time to the Hive (GET /v11/health), for every part of the
// screen that shows latency. A single timer serves all subscribers: the header and the bottom bar
// used to be able to run their own probes. null until the first answer, and null again if the Hive
// stops answering (the screen then says "no data", never a stale number).
import { useSyncExternalStore } from 'react';

const INTERVAL_MS = 30000;
let value: number | null = null;
let timer: ReturnType<typeof setInterval> | null = null;
const listeners = new Set<() => void>();

async function measure() {
  const start = performance.now();
  const res = await fetch(`${(import.meta as any).env.VITE_API_BASE_URL || ''}/v11/health`, {
    signal: AbortSignal.timeout(6000),
  }).catch(() => null);
  value = res && res.ok ? Math.round(performance.now() - start) : null;
  listeners.forEach((l) => l());
}

function subscribe(l: () => void) {
  listeners.add(l);
  if (listeners.size === 1) {
    void measure();
    timer = setInterval(measure, INTERVAL_MS);
  }
  return () => {
    listeners.delete(l);
    if (listeners.size === 0 && timer) { clearInterval(timer); timer = null; }
  };
}

export function useLatency(): number | null {
  return useSyncExternalStore(subscribe, () => value, () => value);
}
