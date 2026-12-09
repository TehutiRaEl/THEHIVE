// The free visitor token (GET /v11/auth/token) that the Worker's anti-spam speed bump expects on
// public write routes (venture plan, legal research, submitting a proposal). It is NOT a login and
// not a lock: the Worker hands one to anyone, valid for an hour. Several screens used to send no
// token at all, which only worked while the Worker let every request through (BATCH-FE WP-4, FE-49).
// The token is fetched once and reused until shortly before it expires.
import { API_BASE_URL } from './constants';

const TTL_MS = 55 * 60 * 1000; // tokens last an hour; renew a little early
let cached: { token: string; fetchedAt: number } | null = null;

export async function visitorAuthHeader(): Promise<Record<string, string>> {
  const now = Date.now();
  if (!cached || now - cached.fetchedAt > TTL_MS) {
    try {
      const r = await fetch(`${API_BASE_URL}/v11/auth/token`, { signal: AbortSignal.timeout(8000) });
      const d = r.ok ? await r.json() : null;
      cached = d?.access_token ? { token: d.access_token as string, fetchedAt: now } : null;
    } catch {
      cached = null;
    }
  }
  return cached ? { Authorization: `Bearer ${cached.token}` } : {};
}
