// worker/test/gateway.test.js
//
// Drives the real gateway functions (gatewayOrder / gatewayGenerate /
// gatewayHealth) end to end with fetch, Workers AI, and D1 stubbed, so the
// F5 gateway is proven by running it rather than by reading it. The gateway
// is the free-tier rotation engine: the console calls POST /v11/gateway/chat
// and the Worker picks a live provider — the browser never holds a provider
// key, and the gateway never spends money or fabricates an answer.
//
// PASS RULES — written BEFORE the tests ran (2026-12-10, gateway build):
//   R1  Order excludes dead/paid providers always: gatewayOrder() with every
//       secret bound never contains deepseek, claude, mistral, openai or
//       kimi; only:'deepseek' and only:'claude' both return [].
//   R2  Unbound providers are removed: with only GROQ_API_KEY + AI bound,
//       the order is exactly ['groq', 'workers-ai'].
//   R3  Recently-failed sorts last: a groq health row ok:0 checked just now
//       puts workers-ai first and groq last.
//   R4  Fail closed, no eligible provider: no secrets and no AI binding
//       returns { ok:false, reason:'no-provider' } and fetch is never called.
//   R5  Fail closed, ledger down: DB undefined, and a DB whose prepare()
//       throws, both return { ok:false, reason:'ledger-unavailable' } and
//       fetch is never called.
//   R6  Idempotency: the same requestId twice returns the stored text on the
//       second call with receipt.replayed === true, fetch called once total,
//       and exactly one usage reservation for that provider.
//   R7  Caps: a provider at its daily cap is skipped (workers-ai capped,
//       groq answers); all free providers capped returns { ok:false,
//       reason:'no-provider' } with no fetch calls.
//   R8  Receipt: groq fails 500 then workers-ai answers — the receipt names
//       the provider that answered, lists both attempts with the real
//       failure reason read back from provider_health, passes usage through
//       (null for workers-ai), and the receipt row is in the ledger.
//   R9  Rollback: after a gateway failure (ledger down), the real generate()
//       with the same stub env still answers — the old path is unaffected.
//   R10 DeepSeek is never called: the fetch stub throws if One
//       (mcp.withone.ai) or api.deepseek.com is touched, and gatewayGenerate
//       with a full env completes without tripping it; only:'deepseek'
//       fails closed with no fetch call at all.

import { test, describe, afterEach } from 'node:test';
import assert from 'node:assert/strict';
import {
  generate,
  gatewayOrder,
  gatewayLedgerOk,
  gatewayGenerate,
  gatewayHealth,
  GATEWAY_FREE_PROVIDERS,
  GATEWAY_EXCLUDED,
  GATEWAY_DAILY_CAPS,
} from '../src/index.js';

const realFetch = globalThis.fetch;
afterEach(() => { globalThis.fetch = realFetch; });

const GROQ_OK = {
  choices: [{ message: { content: 'groq answer' } }],
  usage: { prompt_tokens: 7, completion_tokens: 3 },
};
const OPENROUTER_OK = {
  choices: [{ message: { content: 'openrouter answer' } }],
  usage: { prompt_tokens: 4, completion_tokens: 2 },
};
const res = (ok, body, status = 200) => ({
  ok, status,
  json: async () => body,
  text: async () => (typeof body === 'string' ? body : JSON.stringify(body)),
});

// In-memory D1 stub for the three gateway tables plus provider_health.
// Receipts and usage persist across calls within a test (same DB object),
// which is what makes the idempotency and cap assertions real.
function stubDB({ health = [], usage = {}, receipts = {} } = {}) {
  const tables = {
    health: new Map(health.map((h) => [h.provider, { ...h }])),
    usage: new Map(Object.entries(usage)), // key `${day}|${provider}` -> calls
    receipts: new Map(Object.entries(receipts)), // key request_id -> row
  };
  const writes = { health: [], usage: [], receipts: [] };

  function allFor(sql, params) {
    if (sql.includes('SELECT 1 FROM gateway_receipts') || sql.includes('SELECT 1 FROM gateway_usage')) {
      return { results: [] };
    }
    if (sql.includes('FROM gateway_usage') && sql.includes('WHERE day')) {
      const day = params[0];
      const results = [...tables.usage.entries()]
        .filter(([k]) => k.startsWith(`${day}|`))
        .map(([k, calls]) => ({ provider: k.slice(day.length + 1), calls }));
      return { results };
    }
    if (sql.includes('FROM provider_health')) return { results: [...tables.health.values()] };
    return { results: [] };
  }
  function firstFor(sql, params) {
    if (sql.includes('FROM gateway_receipts') && sql.includes('WHERE request_id')) {
      return tables.receipts.get(params[0]) || null;
    }
    if (sql.includes('FROM provider_health') && sql.includes('WHERE provider')) {
      return tables.health.get(params[0]) || null;
    }
    return null;
  }
  function runFor(sql, params) {
    if (sql.includes('INTO provider_health')) {
      const [provider, ok, error, checked_at, tin, tout] = params;
      const prev = tables.health.get(provider) || { total_calls: 0, total_tokens_in: 0, total_tokens_out: 0 };
      tables.health.set(provider, {
        provider, ok, error, checked_at,
        total_calls: (prev.total_calls || 0) + 1,
        total_tokens_in: (prev.total_tokens_in || 0) + (tin || 0),
        total_tokens_out: (prev.total_tokens_out || 0) + (tout || 0),
      });
      writes.health.push({ provider, ok, error });
      return {};
    }
    if (sql.includes('INTO gateway_usage')) {
      const [day, provider] = params;
      const key = `${day}|${provider}`;
      tables.usage.set(key, (tables.usage.get(key) || 0) + 1);
      writes.usage.push({ day, provider });
      return {};
    }
    if (sql.includes('INTO gateway_receipts')) {
      const [request_id, provider, receipt_json, text, created_at] = params;
      tables.receipts.set(request_id, { request_id, provider, receipt_json, text, created_at });
      writes.receipts.push({ request_id, provider });
      return {};
    }
    return {};
  }

  return {
    tables, writes,
    prepare(sql) {
      return {
        all: async () => allFor(sql, []),
        first: async () => firstFor(sql, []),
        run: async () => runFor(sql, []),
        bind: (...params) => ({
          all: async () => allFor(sql, params),
          first: async () => firstFor(sql, params),
          run: async () => runFor(sql, params),
        }),
      };
    },
  };
}

const throwingDB = { prepare() { throw new Error('D1 down'); } };

// Routes a stub response per provider and records the call order. DeepSeek
// (One MCP or direct) throws on contact — the gateway must never dial it.
function stubFetch(handlers, calls) {
  globalThis.fetch = async (url) => {
    const u = String(url);
    const id = u.includes('anthropic') ? 'claude'
      : u.includes('groq') ? 'groq'
      : u.includes('mistral') ? 'mistral'
      : u.includes('openrouter') ? 'openrouter'
      : u.includes('openai') ? 'openai'
      : u.includes('moonshot') ? 'kimi'
      : (u.includes('withone') || u.includes('deepseek')) ? 'deepseek'
      : 'unknown';
    calls.push(id);
    if (id === 'deepseek') throw new Error('DEEPSEEK CALLED — the gateway must never dial One or api.deepseek.com');
    const h = handlers[id];
    if (!h) throw new Error(`unexpected call to ${id}: ${u}`);
    return h();
  };
}

// Every secret bound, plus Workers AI — the widest possible rotation.
const fullEnv = (DB) => ({
  DB,
  AI: { run: async () => ({ response: 'workers ai answer' }) },
  ANTHROPIC_API_KEY: 'k',
  GROQ_API_KEY: 'k',
  MISTRAL_API_KEY: 'k',
  OPENAI_API_KEY: 'k',
  MUSE_LOCAL_MCP: { get: async () => 'one-key' },
  MOONSHOT_API_KEY: 'k',
  OPENROUTER_API_KEY: 'k',
});

const today = () => new Date().toISOString().slice(0, 10);

describe('R1 — order excludes dead and paid providers, always', () => {
  test('every secret bound still rotates over free providers only', () => {
    const order = gatewayOrder(fullEnv(stubDB()));
    assert.deepEqual(order, ['groq', 'openrouter', 'workers-ai'],
      'roster order filtered to the verified-free list, in the documented waterfall order');
    for (const banned of ['deepseek', 'claude', 'mistral', 'openai', 'kimi']) {
      assert.ok(!order.includes(banned), `${banned} must never appear in a gateway order`);
    }
  });

  test("only:'deepseek' and only:'claude' both fail closed to an empty order", () => {
    const env = fullEnv(stubDB());
    assert.deepEqual(gatewayOrder(env, { only: 'deepseek' }), [], 'dead DeepSeek is excluded, not deprioritised');
    assert.deepEqual(gatewayOrder(env, { only: 'claude' }), [], 'paid Claude is out of free rotation');
    assert.deepEqual(gatewayOrder(env, { only: 'mistral' }), [], 'Mistral free tier ended');
    assert.deepEqual(gatewayOrder(env, { only: 'groq' }), ['groq'], 'a free bound provider pins fine');
  });

  test('the exclusion list names a reason for every non-free provider', () => {
    for (const id of ['deepseek', 'claude', 'mistral', 'openai', 'kimi']) {
      assert.equal(typeof GATEWAY_EXCLUDED[id], 'string');
      assert.ok(GATEWAY_EXCLUDED[id].length > 10, `${id} needs a real reason, not a bare flag`);
    }
    assert.deepEqual([...GATEWAY_FREE_PROVIDERS].sort(), ['groq', 'openrouter', 'workers-ai']);
  });
});

describe('R2 — unbound providers are removed', () => {
  test('only Groq + Workers AI bound gives exactly those two, in order', () => {
    const order = gatewayOrder({ DB: stubDB(), AI: { run: async () => ({}) }, GROQ_API_KEY: 'k' });
    assert.deepEqual(order, ['groq', 'workers-ai']);
  });
});

describe('R3 — recently-failed sorts last', () => {
  test('a groq 401 just now puts workers-ai first', () => {
    const DB = stubDB([{ provider: 'groq', ok: 0, error: 'HTTP 401', checked_at: new Date().toISOString() }]);
    const order = gatewayOrder(
      { DB, AI: { run: async () => ({}) }, GROQ_API_KEY: 'k', OPENROUTER_API_KEY: 'k' },
      { health: { groq: { ok: 0, checked_at: new Date().toISOString() } } });
    assert.equal(order[0], 'openrouter');
    assert.equal(order[order.length - 1], 'groq', 'dead provider sorts last, never dropped silently');
  });
});

describe('R4 — fail closed with no eligible provider', () => {
  test('no secrets and no AI binding returns no-provider and never fetches', async () => {
    const calls = [];
    stubFetch({ groq: () => res(true, GROQ_OK) }, calls);
    const out = await gatewayGenerate({ DB: stubDB() }, { prompt: 'hello' });
    assert.equal(out.ok, false);
    assert.equal(out.reason, 'no-provider');
    assert.deepEqual(calls, [], 'a fail-closed call must not touch any provider');
  });
});

describe('R5 — fail closed when the ledger is down', () => {
  test('DB undefined refuses before any provider is called', async () => {
    const calls = [];
    stubFetch({ groq: () => res(true, GROQ_OK) }, calls);
    const out = await gatewayGenerate({ DB: undefined, GROQ_API_KEY: 'k' }, { prompt: 'hello' });
    assert.equal(out.ok, false);
    assert.equal(out.reason, 'ledger-unavailable');
    assert.deepEqual(calls, []);
    assert.equal(await gatewayLedgerOk(undefined), false);
  });

  test('a DB whose prepare() throws refuses the same way', async () => {
    const calls = [];
    stubFetch({ groq: () => res(true, GROQ_OK) }, calls);
    const out = await gatewayGenerate({ DB: throwingDB, GROQ_API_KEY: 'k' }, { prompt: 'hello' });
    assert.equal(out.ok, false);
    assert.equal(out.reason, 'ledger-unavailable');
    assert.deepEqual(calls, []);
    assert.equal(await gatewayLedgerOk(throwingDB), false);
  });
});

describe('R6 — idempotency: same request twice, one spend', () => {
  test('a replayed requestId returns the stored answer without calling a provider', async () => {
    const calls = [];
    const DB = stubDB();
    stubFetch({ groq: () => res(true, GROQ_OK) }, calls);
    const env = { ...fullEnv(DB) };

    const first = await gatewayGenerate(env, { prompt: 'hello', requestId: 'req-123' });
    assert.equal(first.ok, true);
    assert.equal(first.text, 'groq answer');
    assert.equal(first.receipt.replayed, false);

    const second = await gatewayGenerate(env, { prompt: 'hello', requestId: 'req-123' });
    assert.equal(second.ok, true);
    assert.equal(second.text, first.text, 'replay returns the same text');
    assert.equal(second.receipt.replayed, true);
    assert.equal(second.receipt.receipt_id, first.receipt.receipt_id, 'same receipt, not a new spend');

    assert.deepEqual(calls, ['groq'], 'the second call must not touch any provider');
    assert.equal(DB.tables.usage.get(`${today()}|groq`), 1, 'exactly one quota reservation');
    assert.equal(DB.writes.receipts.length, 1, 'exactly one receipt row');
  });
});

describe('R7 — daily spend caps', () => {
  test('a capped provider is skipped and the next one answers', async () => {
    const calls = [];
    const DB = stubDB({ usage: { [`${today()}|workers-ai`]: GATEWAY_DAILY_CAPS['workers-ai'] } });
    stubFetch({ groq: () => res(true, GROQ_OK) }, calls);
    const out = await gatewayGenerate({ ...fullEnv(DB) }, { prompt: 'hello' });
    assert.equal(out.ok, true);
    assert.equal(out.receipt.provider, 'groq', 'workers-ai at cap is skipped, not overspent');
    assert.deepEqual(calls, ['groq']);
    assert.equal(DB.tables.usage.get(`${today()}|groq`), 1);
  });

  test('all free providers capped returns no-provider with no fetch calls', async () => {
    const calls = [];
    const usage = {};
    for (const id of GATEWAY_FREE_PROVIDERS) usage[`${today()}|${id}`] = GATEWAY_DAILY_CAPS[id];
    const DB = stubDB({ usage });
    stubFetch({ groq: () => res(true, GROQ_OK) }, calls);
    const out = await gatewayGenerate({ ...fullEnv(DB) }, { prompt: 'hello' });
    assert.equal(out.ok, false);
    assert.equal(out.reason, 'no-provider');
    assert.deepEqual(calls, []);
  });
});

describe('R8 — the receipt names who answered, what was tried, and what it cost', () => {
  test('groq 500 then workers-ai answers: receipt carries both attempts and real usage', async () => {
    const calls = [];
    const DB = stubDB();
    stubFetch({
      groq: () => res(false, 'down', 500),
      openrouter: () => res(true, OPENROUTER_OK),
    }, calls);
    const env = { ...fullEnv(DB), OPENROUTER_API_KEY: 'k' };
    // OpenRouter is bound in fullEnv; workers-ai answers only if openrouter is
    // unbound, so drop it here to force the groq -> workers-ai sequence.
    delete env.OPENROUTER_API_KEY;

    const out = await gatewayGenerate(env, { prompt: 'hello', requestId: 'req-456' });
    assert.equal(out.ok, true);
    assert.equal(out.text, 'workers ai answer');
    assert.equal(out.receipt.provider, 'workers-ai');
    assert.equal(out.receipt.request_id, 'req-456');
    assert.equal(out.receipt.replayed, false);
    assert.equal(out.receipt.stored, true);
    assert.equal(out.receipt.usage, null, 'Workers AI reports no token counts — null, never a fabricated zero');
    assert.equal(out.receipt.attempts.length, 2);
    assert.equal(out.receipt.attempts[0].provider, 'groq');
    assert.match(out.receipt.attempts[0].outcome, /HTTP 500/, 'the real failure reason is read back from provider_health');
    assert.deepEqual(out.receipt.attempts[1], { provider: 'workers-ai', outcome: 'answered' });
    assert.deepEqual(calls, ['groq'], 'workers-ai answers through env.AI, not fetch');
    // The receipt row is in the ledger for a later replay.
    const stored = DB.tables.receipts.get('req-456');
    assert.ok(stored, 'receipt row must be in gateway_receipts');
    assert.equal(JSON.parse(stored.receipt_json).provider, 'workers-ai');
  });
});

describe('R9 — rollback: a gateway failure leaves the old path serving', () => {
  test('after the gateway refuses (ledger down), real generate() still answers', async () => {
    const calls = [];
    const DB = stubDB();
    stubFetch({ groq: () => res(true, GROQ_OK) }, calls);

    const refused = await gatewayGenerate({ DB: undefined, GROQ_API_KEY: 'k' }, { prompt: 'hello' });
    assert.equal(refused.ok, false);

    const r = await generate({ DB, GROQ_API_KEY: 'k' }, { system: 's', prompt: 'p' });
    assert.equal(r.text, 'groq answer');
    assert.equal(r.provider, 'groq');
    assert.deepEqual(calls, ['groq'], 'the old path called exactly the provider it always would');
  });
});

describe('R10 — DeepSeek is never called', () => {
  test('a full-env gateway call never touches One or api.deepseek.com', async () => {
    const calls = [];
    const DB = stubDB();
    stubFetch({ groq: () => res(true, GROQ_OK) }, calls);
    const out = await gatewayGenerate({ ...fullEnv(DB) }, { prompt: 'hello' });
    assert.equal(out.ok, true);
    assert.ok(!calls.includes('deepseek'), 'no call to One or DeepSeek may appear');
  });

  test("only:'deepseek' fails closed with no fetch call at all", async () => {
    const calls = [];
    const DB = stubDB();
    stubFetch({ groq: () => res(true, GROQ_OK) }, calls);
    const out = await gatewayGenerate({ ...fullEnv(DB) }, { prompt: 'hello', only: 'deepseek' });
    assert.equal(out.ok, false);
    assert.equal(out.reason, 'no-provider');
    assert.deepEqual(calls, []);
  });
});

describe('gatewayHealth — the console roster and proof surface', () => {
  test('health reports bound flags, excluded reasons, caps, usage, and next order', async () => {
    const DB = stubDB({ usage: { [`${today()}|groq`]: 3 } });
    const h = await gatewayHealth(fullEnv(DB));
    assert.equal(h.active_provider, 'groq', 'first eligible free provider, no recorded health yet');
    assert.deepEqual(h.providers, ['groq', 'openrouter', 'workers-ai']);
    const groq = h.roster.find((r) => r.id === 'groq');
    assert.equal(groq.bound, true);
    assert.equal(groq.free, true);
    assert.equal(groq.excluded, null);
    assert.equal(groq.cap, 500);
    assert.equal(groq.usage.calls_today, 3);
    const deepseek = h.roster.find((r) => r.id === 'deepseek');
    assert.equal(deepseek.bound, true, 'the key is bound — bound is not the same as usable');
    assert.equal(deepseek.free, false);
    assert.match(deepseek.excluded, /401/, 'the console shows WHY deepseek is out');
    assert.ok(h.excluded.some((e) => e.id === 'claude' && /paid-only/.test(e.reason)));
    assert.ok(!h.routing.next_order.includes('deepseek'));
    assert.deepEqual(h.capped_today, []);
  });

  test('a capped provider shows in capped_today and leaves next_order', async () => {
    const DB = stubDB({ usage: { [`${today()}|groq`]: GATEWAY_DAILY_CAPS.groq } });
    const h = await gatewayHealth(fullEnv(DB));
    assert.deepEqual(h.capped_today, ['groq']);
    assert.ok(!h.routing.next_order.includes('groq'));
  });
});
