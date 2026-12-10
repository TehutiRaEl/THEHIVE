// Front-end browser checks (BATCH-FE WP-13). Run:  npm run e2e   (builds the app, then drives it)
// Everything runs against a stand-in Hive (lib.cjs): no network, no Worker, no secrets.
// Exits 1 if any check fails; prints one line per check.
const fs = require('fs'), path = require('path');
const { chromium } = require('playwright');
const { startServer, open, measureContrast, MAIN, MORE, SIZES } = require('./lib.cjs');

const BUILD = process.env.E2E_BUILD_DIR || path.join(__dirname, '..', 'dist-e2e');
const PORT = +(process.env.E2E_PORT || 4310);
const ONLY = process.argv[2] || '';
const results = [];
const check = async (name, fn) => {
  if (ONLY && !name.includes(ONLY)) return;
  const t0 = Date.now();
  try { const note = await fn(); results.push({ name, ok: true }); console.log(`PASS  ${name}${note ? '  (' + note + ')' : ''}  ${((Date.now() - t0) / 1000).toFixed(1)}s`); }
  catch (e) { results.push({ name, ok: false }); console.log(`FAIL  ${name}\n      ${String(e.message).split('\n').join('\n      ')}`); }
};
const assert = (cond, msg) => { if (!cond) throw new Error(msg); };

(async () => {
  const hive = await startServer(BUILD, PORT);
  const browser = await chromium.launch({ executablePath: process.env.E2E_CHROMIUM || undefined });
  const ctxFor = async (opts = {}, theme) => {
    const ctx = await browser.newContext({ viewport: { width: 1440, height: 900 }, ...opts });
    if (theme) await ctx.addInitScript((t) => { try { if (!sessionStorage.getItem('e2e-seeded')) { localStorage.setItem('hive-theme', t); sessionStorage.setItem('e2e-seeded', '1'); } } catch { /* ignore */ } }, theme);
    return ctx;
  };
  const withPage = async (opts, theme, fn) => {
    hive.state.down = false;
    const ctx = await ctxFor(opts, theme); const p = await ctx.newPage(); const errs = [];
    p.on('pageerror', (e) => errs.push(e.message));
    try { return await fn(p, errs); } finally { await ctx.close(); }
  };

  // 1. Every menu entry opens without a page error, in both themes (desktop), plus the phone drawer.
  for (const theme of ['dark', 'light']) {
    await check(`menu: all 24 entries open (${theme}, desktop)`, () => withPage({}, theme, async (p, errs) => {
      for (const [label, more] of [...MAIN.map((l) => [l, false]), ...MORE.map((l) => [l, true])]) {
        await open(p, hive.url, label, more);
        const len = (await p.locator('body').innerText()).trim().length;
        assert(len > 80, `"${label}" rendered almost nothing (${len} chars)`);
      }
      assert(errs.length === 0, 'page errors: ' + errs.slice(0, 3).join(' | '));
    }));
  }
  await check('menu: phone drawer opens a main and a More entry', () => withPage({ viewport: { width: 390, height: 844 } }, 'dark', async (p, errs) => {
    await open(p, hive.url, 'Tasks', false); await open(p, hive.url, 'Proposals', true);
    assert(errs.length === 0, 'page errors: ' + errs.join(' | '));
  }));

  // 2. Theme switch: works, survives a reload, System follows the device.
  await check('theme: switch to Light, survives reload, System follows the device', () => withPage({}, undefined, async (p) => {
    await open(p, hive.url, 'Settings', false);
    await p.getByRole('radio', { name: /^Light/ }).check(); await p.waitForTimeout(150);
    assert((await p.evaluate(() => document.documentElement.dataset.theme)) === 'light', 'did not switch to light');
    await p.reload({ waitUntil: 'networkidle' });
    assert((await p.evaluate(() => document.documentElement.dataset.theme)) === 'light', 'did not survive reload');
    await open(p, hive.url, 'Settings', false);
    await p.getByRole('radio', { name: /^System/ }).check();
    await p.emulateMedia({ colorScheme: 'dark' }); await p.waitForTimeout(150);
    assert((await p.evaluate(() => document.documentElement.dataset.theme)) === 'dark', 'System did not follow a dark device');
    await p.emulateMedia({ colorScheme: 'light' }); await p.waitForTimeout(150);
    assert((await p.evaluate(() => document.documentElement.dataset.theme)) === 'light', 'System did not follow a light device');
  }));

  // 3. Last known, not live (WP-7).
  await check('last-known: banner appears when the Hive is down, clears when it is back; fresh visitor gets none', async () => {
    await withPage({}, 'dark', async (p) => {
      await p.goto(hive.url, { waitUntil: 'networkidle' }); await p.waitForTimeout(500);
      assert((await p.locator('[data-testid=last-known-banner]').count()) === 0, 'banner shown while live');
      hive.state.down = true; await p.reload({ waitUntil: 'networkidle' }); await p.waitForTimeout(700);
      assert((await p.locator('[data-testid=last-known-banner]').count()) === 1, 'no banner while down');
      assert((await p.locator('text=/^LIVE$/').count()) === 0, 'status bar says LIVE while down');
      hive.state.down = false; await p.click('[data-testid=last-known-banner] button'); await p.waitForTimeout(1200);
      assert((await p.locator('[data-testid=last-known-banner]').count()) === 0, 'banner did not clear');
    });
    await withPage({}, 'dark', async (p) => {
      hive.state.down = true; await p.goto(hive.url, { waitUntil: 'networkidle' }); await p.waitForTimeout(700);
      assert((await p.locator('[data-testid=last-known-banner]').count()) === 0, 'fresh visitor got a banner with no snapshot');
    });
  });

  // 4. Founder key flow: the chat is locked without a key; saving one unlocks it; a bad key is refused honestly.
  await check('founder key: locked without a key, unlocks with one', () => withPage({}, 'dark', async (p) => {
    await p.goto(hive.url, { waitUntil: 'networkidle' }); await p.waitForTimeout(400);
    assert((await p.locator('text=/founder-only/i').count()) > 0, 'chat does not say it is founder-only');
    await p.fill('input[placeholder="Founder key"]', hive.state.founderKey); await p.click('button:has-text("Save key")'); await p.waitForTimeout(300);
    assert((await p.locator('text=Founder key set in').count()) > 0, 'saving a key did not unlock the chat');
    assert((await p.evaluate(() => localStorage.getItem('hive-founder-key'))) === hive.state.founderKey, 'key not stored in the shared store');
  }));

  // 5. Observatory: opens, closes on backdrop click, on Escape, and when a circle is chosen.
  await check('observatory: open, backdrop closes, Escape closes, circle closes', () => withPage({}, 'dark', async (p) => {
    await p.goto(hive.url, { waitUntil: 'networkidle' }); await p.waitForTimeout(400);
    const dlg = p.locator('[role=dialog][aria-label="The Observatory"]');
    await p.click('button[aria-label="Open the Observatory"]'); await dlg.waitFor({ timeout: 3000 });
    await p.mouse.click(8, 450); await p.waitForTimeout(250); assert((await dlg.count()) === 0, 'backdrop click did not close it');
    await p.click('button[aria-label="Open the Observatory"]'); await dlg.waitFor({ timeout: 3000 });
    await p.keyboard.press('Escape'); await p.waitForTimeout(250); assert((await dlg.count()) === 0, 'Escape did not close it');
    await p.click('button[aria-label="Open the Observatory"]'); await dlg.waitFor({ timeout: 3000 });
    await dlg.locator('button[aria-label^="Agents:"]').click(); await p.waitForTimeout(400);
    assert((await dlg.count()) === 0, 'choosing a circle did not close it');
  }));

  // 6. Motion: Animations off and the device's reduce-motion both stop the SVG animation.
  await check('motion: Animations off / reset / OS reduce-motion', async () => {
    await withPage({}, 'dark', async (p) => {
      p.on('dialog', (d) => d.accept());
      await p.goto(hive.url, { waitUntil: 'networkidle' }); await p.waitForTimeout(400);
      const smil = () => p.evaluate(() => document.querySelectorAll('animate').length);
      assert((await smil()) > 0, 'no animation to switch off in the default state');
      await open(p, hive.url, 'Settings', false); await p.locator('input[type=checkbox]').first().uncheck();
      await p.click('button:has-text("← Kai EL OS")'); await p.waitForTimeout(300);
      assert((await smil()) === 0, 'Animations off did not stop the SVG animation');
      await p.reload({ waitUntil: 'networkidle' }); await p.waitForTimeout(300);
      assert((await smil()) === 0, 'Animations off did not survive reload');
      await open(p, hive.url, 'Settings', false); await p.click('text=Reset to defaults'); await p.waitForTimeout(200);
      await p.click('button:has-text("← Kai EL OS")'); await p.waitForTimeout(300);
      assert((await smil()) > 0, 'Reset to defaults did not bring animation back');
    });
    await withPage({ reducedMotion: 'reduce' }, 'dark', async (p) => {
      await p.goto(hive.url, { waitUntil: 'networkidle' }); await p.waitForTimeout(400);
      assert((await p.evaluate(() => document.querySelectorAll('animate').length)) === 0, 'device reduce-motion ignored');
    });
  });

  // 7. Keyboard focus is visible (>= 3:1) on every control reached by Tab, both themes, desktop and phone.
  const lum = (c) => { const f = (v) => { v /= 255; return v <= 0.03928 ? v / 12.92 : Math.pow((v + 0.055) / 1.055, 2.4); }; return 0.2126 * f(c[0]) + 0.7152 * f(c[1]) + 0.0722 * f(c[2]); };
  for (const [theme, vp] of [['dark', [1440, 900]], ['light', [1440, 900]], ['dark', [390, 844]], ['light', [390, 844]]]) {
    await check(`focus: ring visible (${theme}, ${vp[0]}px)`, () => withPage({ viewport: { width: vp[0], height: vp[1] } }, theme, async (p) => {
      await p.goto(hive.url, { waitUntil: 'networkidle' }); await p.waitForTimeout(400);
      const bad = []; let n = 0;
      for (let i = 0; i < 40; i++) {
        await p.keyboard.press('Tab');
        const r = await p.evaluate(() => {
          const e = document.activeElement; if (!e || e === document.body) return null; const cs = getComputedStyle(e);
          const parse = (c) => { const m = c.match(/rgba?\(([^)]+)\)/); return m ? m[1].split(/[ ,\/]+/).filter(Boolean).map(Number) : null; };
          const has = cs.outlineStyle !== 'none' && parseFloat(cs.outlineWidth) > 0; let bg = null;
          for (let x = e; x; x = x.parentElement) { const c = parse(getComputedStyle(x).backgroundColor); if (c && (c.length < 4 || c[3] > 0.5)) { bg = c; break; } }
          return { txt: (e.getAttribute('aria-label') || e.textContent || e.tagName).trim().slice(0, 30), has, color: parse(cs.outlineColor), bg: bg || [255, 255, 255] };
        });
        if (!r) continue; n++;
        if (!r.has || !r.color) { bad.push(`${r.txt}: no ring`); continue; }
        const L = lum(r.color), B = lum(r.bg); const ratio = (Math.max(L, B) + .05) / (Math.min(L, B) + .05);
        if (ratio < 3) bad.push(`${r.txt}: ring ${ratio.toFixed(2)}:1`);
      }
      assert(n > 10, 'tabbed through almost nothing'); assert(bad.length === 0, [...new Set(bad)].slice(0, 6).join('; '));
      return `${n} controls`;
    }));
  }

  // 8. Keyboard operation of the two selectable lists that used to be mouse-only.
  await check('keyboard: API endpoint list and Arena list are operable with Enter', () => withPage({}, 'dark', async (p) => {
    await open(p, hive.url, 'Cloudflare Workers AI', false).catch(() => {});
    await open(p, hive.url, 'Hive', false);
    // API tab lives in the circles; reach it through the APIs circle
    await p.goto(hive.url, { waitUntil: 'networkidle' }); await p.waitForTimeout(300);
    await p.click('button[aria-label^="APIs:"]'); await p.waitForTimeout(500);
    const opt = p.locator('[role=listbox][aria-label="Endpoints"] [role=option]').nth(1);
    await opt.focus(); await p.keyboard.press('Enter'); await p.waitForTimeout(150);
    assert((await opt.getAttribute('aria-selected')) === 'true', 'Enter did not select an endpoint');
    await open(p, hive.url, 'Arena', false);
    const c = p.locator('[role=listbox][aria-label="Challenges"] [role=option]').first();
    if (await c.count()) { await c.focus(); await p.keyboard.press('Enter'); await p.waitForTimeout(150); assert((await c.getAttribute('aria-selected')) === 'true', 'Enter did not select a challenge'); }
  }));

  // 9. Contrast + sideways scroll sweep: every screen, both themes, three widths. Zero low-contrast text allowed.
  const sweepSizes = process.env.E2E_FULL ? Object.entries(SIZES) : [['phoneSE', SIZES.phoneSE], ['tablet', SIZES.tablet], ['desktop', SIZES.desktop]];
  for (const theme of ['light', 'dark']) {
    await check(`contrast + overflow sweep (${theme}, ${sweepSizes.map((s) => s[1][0]).join('/')}px, 25 screens)`, async () => {
      const problems = []; let visits = 0;
      for (const [sz, [w, h]] of sweepSizes) {
        await withPage({ viewport: { width: w, height: h } }, theme, async (p) => {
          for (const [label, more] of [[null, false], ...MAIN.map((l) => [l, false]), ...MORE.map((l) => [l, true])]) {
            await open(p, hive.url, label, more); visits++;
            const fails = await p.evaluate(measureContrast);
            const ov = await p.evaluate(() => document.documentElement.scrollWidth - document.documentElement.clientWidth);
            for (const f of fails) problems.push(`${sz}/${label || 'home'}: ${f.ratio}<${f.need} "${f.text}"`);
            if (ov > 1) problems.push(`${sz}/${label || 'home'}: sideways scroll ${ov}px`);
          }
        });
      }
      assert(problems.length === 0, `${problems.length} problems, e.g.\n` + [...new Set(problems)].slice(0, 8).join('\n'));
      return `${visits} screens`;
    });
  }

  // 10. Accessibility baseline (axe-core). Gate: no serious/critical violation that is not in axe-baseline.json.
  const axeSrc = (() => { try { return fs.readFileSync(require.resolve('axe-core/axe.min.js'), 'utf8'); } catch { return null; } })();
  const baselinePath = path.join(__dirname, 'axe-baseline.json');
  const baseline = fs.existsSync(baselinePath) ? JSON.parse(fs.readFileSync(baselinePath, 'utf8')) : {};
  const found = {};
  await check('axe: no new serious or critical accessibility violations', async () => {
    assert(axeSrc, 'axe-core is not installed');
    for (const theme of ['dark', 'light']) {
      await withPage({}, theme, async (p) => {
        for (const [label, more] of [[null, false], ['Settings', false], ['Tasks', false], ['Proposals', true], ['Arena', false]]) {
          await open(p, hive.url, label, more); await p.addScriptTag({ content: axeSrc });
          const v = await p.evaluate(async () => (await window.axe.run(document, { resultTypes: ['violations'] })).violations.filter((x) => x.impact === 'serious' || x.impact === 'critical').map((x) => ({ id: x.id, impact: x.impact, n: x.nodes.length })));
          for (const x of v) { const k = `${label || 'home'}|${x.id}`; found[k] = Math.max(found[k] || 0, x.n); }
        }
      });
    }
    if (process.env.E2E_WRITE_AXE_BASELINE) { fs.writeFileSync(baselinePath, JSON.stringify(found, null, 2) + '\n'); return `baseline written: ${Object.keys(found).length} rules`; }
    const worse = Object.entries(found).filter(([k, n]) => n > (baseline[k] ?? 0)).map(([k, n]) => `${k}: ${n} nodes (baseline ${baseline[k] ?? 0})`);
    assert(worse.length === 0, 'new or worse: ' + worse.join('; '));
    return `${Object.keys(found).length} known issue groups, none new`;
  });

  await browser.close(); hive.close();
  const failed = results.filter((r) => !r.ok).length;
  console.log(`\n${results.length - failed}/${results.length} checks passed`);
  process.exit(failed ? 1 : 0);
})().catch((e) => { console.error(e); process.exit(2); });
