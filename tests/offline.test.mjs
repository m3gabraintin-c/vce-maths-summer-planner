// Offline support (sw.js): served from a real localhost server, because service workers only run on
// http(s) secure origins. Checks the pages load with the network off, and that a new version is offered.
import test from 'node:test';
import assert from 'node:assert/strict';
import fs from 'node:fs';
import http from 'node:http';
import path from 'node:path';
import { createRequire } from 'node:module';
import { ROOT } from './helpers.mjs';

let chromium = null;
try { ({ chromium } = createRequire(import.meta.url)('playwright')) } catch { }
const skip = chromium ? false : 'Playwright not installed';

test('pages work offline after one visit, and a new version is offered', { skip }, async t => {
  let swBody = fs.readFileSync(path.join(ROOT, 'sw.js'), 'utf8');
  const server = http.createServer((req, res) => {
    const p = decodeURIComponent(new URL(req.url, 'http://x').pathname).slice(1) || 'index.html';
    if (p === 'sw.js') { res.writeHead(200, { 'content-type': 'text/javascript', 'cache-control': 'no-cache' }); return res.end(swBody) }
    const f = path.join(ROOT, p);
    if (!/^(index|methods|specialist|specialist34)\.html$/.test(p) || !fs.existsSync(f)) { res.writeHead(404); return res.end() }
    res.writeHead(200, { 'content-type': 'text/html' }); res.end(fs.readFileSync(f));
  });
  await new Promise(r => server.listen(0, '127.0.0.1', r));
  t.after(() => server.close());
  const base = `http://localhost:${server.address().port}/`;
  const browser = await chromium.launch();
  t.after(() => browser.close());
  const ctx = await browser.newContext();
  await ctx.route(/cdn\.jsdelivr\.net|fonts\.(googleapis|gstatic)\.com/, r => r.abort()); // no internet in CI either
  const page = await ctx.newPage();
  const errors = [];
  page.on('pageerror', e => errors.push(e.message));

  await page.goto(base + 'specialist.html');
  await page.evaluate(() => navigator.serviceWorker.ready);
  await page.reload(); // now controlled by the service worker
  assert.ok(await page.evaluate(() => !!navigator.serviceWorker.controller), 'page is controlled');

  await ctx.setOffline(true);
  for (const p of ['specialist.html#day-3', 'methods.html', 'specialist34.html#day-2', 'index.html', '']) {
    await page.goto(base + p);
    assert.ok(await page.locator('h1').count(), `${p || '/'} loads offline`);
  }
  await page.goto(base + 'specialist.html#day-3');
  assert.match(await page.textContent('#page h2'), /Lesson 3/);
  await ctx.setOffline(false);

  // publish a "new version": the page offers a reload rather than switching by itself
  swBody = swBody.replace(/const VERSION='[^']*'/, "const VERSION='test-new'");
  await page.goto(base + 'specialist.html');
  await page.evaluate(() => navigator.serviceWorker.getRegistration().then(r => r.update()));
  await page.waitForSelector('#swnote', { timeout: 10000 });
  await Promise.all([page.waitForNavigation(), page.click('#swnote button')]);
  assert.equal(await page.locator('#swnote').count(), 0, 'reloaded onto the new version');
  assert.ok(await page.evaluate(async () => (await caches.keys()).includes('vce-maths-test-new')), 'new cache in use');
  assert.deepEqual(errors, []);
});
