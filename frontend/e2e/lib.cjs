// Shared helpers for the front-end browser checks (BATCH-FE WP-13).
// A stand-in Hive: serves the built bundle and answers /v11/* from a small in-memory state, so the
// real screens can be driven in a real browser with no network and no Worker.
const http = require('http'), fs = require('fs'), path = require('path');

const MIME = { '.html': 'text/html', '.js': 'text/javascript', '.css': 'text/css', '.svg': 'image/svg+xml', '.json': 'application/json', '.woff2': 'font/woff2' };
const J = (r, c, o) => { r.writeHead(c, { 'content-type': 'application/json' }); r.end(JSON.stringify(o)); };

function startServer(buildDir, port) {
  const state = { down: false, founderKey: 'founder-key-xyz' };
  const srv = http.createServer((q, r) => {
    const u = new URL(q.url, 'http://x');
    if (u.pathname.startsWith('/v11/')) {
      if (state.down) return J(r, 503, { error: 'down' });
      switch (u.pathname) {
        case '/v11/health': return J(r, 200, { status: 'ok', version: 'e2e', runtime: 'stand-in' });
        case '/v11/agents': return J(r, 200, { agents: ['Nanuet', 'Kai', 'Atlas', 'Mira', 'Orin', 'Vex', 'Sol'].map((n, i) => ({ name: n, elo: 1200 + i * 10, soul: 100 * i })) });
        case '/v11/tasks': return J(r, 200, { tasks: [{ id: 1, title: 'Task one', status: 'open' }, { id: 2, title: 'Task two', status: 'completed' }] });
        case '/v11/pulse': return J(r, 200, { pulse: [{ ts: new Date().toISOString(), action: 'heartbeat', detail: 'beat' }] });
        case '/v11/arena/challenges': return J(r, 200, { challenges: [{ id: 7, challenger: 'Kai', challenged: 'Atlas', proposition: 'P', status: 'pending', winner: null }] });
        case '/v11/llm/status': return J(r, 200, { active_provider: 'groq', providers: ['groq'], roster: [{ id: 'groq', label: 'Groq', role: 'fast', bound: true, health: { ok: true } }, { id: 'claude', label: 'Claude', role: 'deep', bound: true, health: { ok: false, error: 'key refused' } }] });
        case '/v11/governance/log': return J(r, 200, [{ action: 'proposal_filed', article: 'F-004', ts: '2026-12-09T10:00:00Z' }, { action: 'vote_cast', article: 'F-005', ts: '2026-12-09T11:00:00Z' }]);
        case '/v11/wallet/leaderboard/soul': return J(r, 200, { leaderboard: [{ agent: 'Kai', soul: 120.5 }, { agent: 'Atlas', soul: 80 }] });
        case '/v11/grading/leaderboard': return J(r, 200, { leaderboard: [{ agent_name: 'Kai', rating: 1250 }, { agent_name: 'Atlas', rating: 1210 }] });
        case '/v11/arena/fallen': return J(r, 200, { hall_of_fallen_ideas: [{ id: 3, proposition: 'An idea the hive let go' }] });
        case '/v11/updates': return J(r, 200, { updates: [{ id: 1, ts: '2026-12-09T09:00:00Z', kind: 'milestone', title: 'A milestone', body: 'Body text', needs: '' }, { id: 2, ts: '2026-12-08T09:00:00Z', kind: 'note', title: 'A note', body: 'More text' }] });
        case '/v11/townhall': return J(r, 200, { items: [{ id: 1, title: 'Town hall item', body: 'text', status: 'open' }], limit: 50 });
        case '/v11/files': return J(r, 200, { available: true, files: [{ key: 'a.txt', size: 12 }] });
        case '/v11/memory/status': return J(r, 200, { vectorize_bound: true, ai_bound: true });
        case '/v11/auth/token': return J(r, 200, { access_token: 'visitor-tok', token_type: 'bearer' });
        default: return J(r, 404, { error: 'nf' });
      }
    }
    let rel = u.pathname.replace(/^\/app\/?/, ''); let f = path.join(buildDir, rel);
    if (!rel || !fs.existsSync(f) || fs.statSync(f).isDirectory()) f = path.join(buildDir, 'index.html');
    r.writeHead(200, { 'content-type': MIME[path.extname(f)] || 'application/octet-stream' }); r.end(fs.readFileSync(f));
  });
  return new Promise((res) => srv.listen(port, () => res({ state, close: () => srv.close(), url: `http://localhost:${port}/app/` })));
}

const MAIN = ['Settings', 'Govern', 'Hive', 'Commune', 'Swarms', 'Arena', 'Tasks', 'Cloudflare Workers AI', 'Upload Files', 'Active Skills', 'Projects', 'Dream Logs'];
const MORE = ['Constitution', 'Proposals', 'Roadmap', 'Updates', 'Grok Bridge', 'Legal Learning', 'Venture Planner', 'Body & Lineage', 'Colonies', '4D Tesseract', 'Arcane Wiring', 'The Hive Dreaming'];
const SIZES = { phoneSE: [375, 667], phone13: [390, 844], tablet: [768, 1024], desktop: [1440, 900] };

// Open the app, then one menu entry (desktop left nav, or the phone drawer).
async function open(p, url, label, isMore) {
  await p.goto(url, { waitUntil: 'networkidle' }); await p.waitForTimeout(400);
  if (!label) return;
  const phone = (p.viewportSize().width) < 1024;
  if (phone) { await p.click('button[aria-label="Open menu"]'); await p.waitForTimeout(150); }
  if (isMore) {
    const mb = p.locator('button[aria-controls="leftnav-more"]').first();
    if ((await mb.getAttribute('aria-expanded')) !== 'true') await mb.click();
    await p.waitForTimeout(100);
  }
  const esc = label.replace(/[.*+?^${}()|[\]\\]/g, '\\$&');
  await p.locator('nav button, aside button, [role=dialog] button').filter({ hasText: new RegExp('^\\s*\\S*\\s*' + esc) }).first().click();
  await p.waitForTimeout(400);
}

// Runs in the page: every visible text element's contrast against its real background.
function measureContrast() {
  const parse = (c) => { const m = c.match(/rgba?\(([^)]+)\)/); if (!m) return null; const p = m[1].split(/[ ,\/]+/).filter(Boolean).map(Number); return { r: p[0], g: p[1], b: p[2], a: p.length > 3 ? p[3] : 1 }; };
  const over = (f, b) => ({ r: f.r * f.a + b.r * (1 - f.a), g: f.g * f.a + b.g * (1 - f.a), b: f.b * f.a + b.b * (1 - f.a), a: 1 });
  const lum = (c) => { const f = (v) => { v /= 255; return v <= 0.03928 ? v / 12.92 : Math.pow((v + 0.055) / 1.055, 2.4); }; return 0.2126 * f(c.r) + 0.7152 * f(c.g) + 0.0722 * f(c.b); };
  const cr = (a, b) => { const x = lum(a), y = lum(b); return (Math.max(x, y) + 0.05) / (Math.min(x, y) + 0.05); };
  const rootBg = parse(getComputedStyle(document.body).backgroundColor) || { r: 255, g: 255, b: 255, a: 1 };
  const bgOf = (el) => { const chain = []; for (let e = el; e; e = e.parentElement) { const cs = getComputedStyle(e); const c = parse(cs.backgroundColor); if (c && c.a > 0) chain.push(c); if (c && c.a === 1) break; } let base = { ...rootBg, a: 1 }; for (const c of chain.reverse()) base = over(c, base); return base; };
  const opOf = (el) => { let o = 1; for (let e = el; e; e = e.parentElement) o *= parseFloat(getComputedStyle(e).opacity || '1'); return o; };
  const res = []; const seen = new Set(); const w = document.createTreeWalker(document.body, NodeFilter.SHOW_TEXT);
  while (w.nextNode()) {
    const n = w.currentNode; const txt = n.textContent.trim(); if (!txt) continue; const el = n.parentElement; if (!el || seen.has(el)) continue; seen.add(el);
    const cs = getComputedStyle(el); if (cs.visibility === 'hidden' || cs.display === 'none') continue;
    const rc = el.getBoundingClientRect(); if (rc.width < 1 || rc.height < 1) continue;
    if (el.closest('svg,canvas,script,style,button:disabled,[disabled],[aria-disabled=true]')) continue;
    if (/^[^\p{L}\p{N}]+$/u.test(txt) && /\p{Extended_Pictographic}/u.test(txt)) continue;
    const fg = parse(cs.color); if (!fg) continue; const base = bgOf(el); const eff = over({ ...fg, a: fg.a * opOf(el) }, base); const ratio = cr(eff, base);
    const px = parseFloat(cs.fontSize); const bold = parseInt(cs.fontWeight) >= 700; const need = (px >= 24 || (px >= 18.66 && bold)) ? 3 : 4.5;
    if (ratio < need) res.push({ text: txt.slice(0, 40), ratio: +ratio.toFixed(2), need, px });
  }
  return res;
}

module.exports = { startServer, open, measureContrast, MAIN, MORE, SIZES };
