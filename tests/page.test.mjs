// The built pages in headless Chromium: lessons render, ticks save and reload, old Methods saves migrate,
// the home page counts progress. Skips itself when Playwright isn't installed (the cloud container has it).
// KaTeX's CDN is blocked here, so maths shows as raw TeX; that's fine for these checks.
import test from 'node:test';
import assert from 'node:assert/strict';
import fs from 'node:fs';
import path from 'node:path';
import { createRequire } from 'node:module';
import { ROOT, pageData, RESTORE_AT, RESTORED_KEY } from './helpers.mjs';

let chromium = null;
try { ({ chromium } = createRequire(import.meta.url)('playwright')) } catch { }
const skip = chromium ? false : 'Playwright not installed';
const SITE = 'http://site.test/'; // served from disk, one origin for all pages like github.io

async function open(t, storage = {}, { restore = false } = {}) {
  if (!restore) storage = { [RESTORED_KEY]: RESTORE_AT, ...storage }; // start empty unless the test is about the restore point
  const browser = await chromium.launch();
  t.after(() => browser.close());
  const ctx = await browser.newContext();
  await ctx.route('**/*', r => {
    const u = new URL(r.request().url());
    if (u.host !== 'site.test') return r.abort();
    const f = path.join(ROOT, u.pathname === '/' ? 'index.html' : u.pathname.slice(1));
    return fs.existsSync(f) ? r.fulfill({ path: f, contentType: 'text/html' }) : r.fulfill({ status: 404 });
  });
  await ctx.addInitScript(s => { if (!sessionStorage.getItem('seeded')) { for (const k in s) localStorage.setItem(k, s[k]); sessionStorage.setItem('seeded', 1) } },
    Object.fromEntries(Object.entries(storage).map(([k, v]) => [k, typeof v === 'string' ? v : JSON.stringify(v)])));
  const page = await ctx.newPage();
  const errors = [];
  page.on('pageerror', e => errors.push(e.message));
  t.after(() => assert.deepEqual(errors, [], 'page threw errors'));
  const saved = async key => JSON.parse(await page.evaluate(k => localStorage.getItem(k), key) || 'null');
  return { page, saved, ctx };
}

for (const [subj, key] of [['specialist', 'sm12-planner-v1'], ['methods', 'mm34-planner-v1'], ['specialist34', 'sm34-planner-v1']]) {
  test(`${subj}.html: lesson list, ticking a question, reload keeps it`, { skip }, async t => {
    const { page, saved } = await open(t);
    const data = pageData(subj);
    await page.goto(SITE + subj + '.html');
    assert.equal(await page.locator('#list a.day').count(), data.days.length, 'one link per lesson');
    const total = data.days.reduce((a, d) => a + d.qs.length, 0);
    assert.equal(await page.textContent('#ot'), `0 / ${total} questions`);

    const d = data.days.find(d => d.qs.length >= 2 && d.d > 1);
    await page.goto(SITE + subj + `.html#day-${d.d}`);
    await page.check(`input[data-k=done][data-id=${d.qs[0].id}]`);
    assert.deepEqual((await saved(key)).done, { [d.qs[0].id]: 1 });
    await page.reload();
    assert.ok(await page.isChecked(`input[data-k=done][data-id=${d.qs[0].id}]`), 'tick survives a reload');
    assert.equal(await page.textContent('#ot'), `1 / ${total} questions`);

    // Next question, mark it wrong: it joins the redo pile
    await page.click('button[data-qn="2"]');
    await page.check(`input[data-k=wrong][data-id=${d.qs[1].id}]`);
    assert.deepEqual((await saved(key)).wrong, { [d.qs[1].id]: 1 });
    await page.goto(SITE + subj + '.html#redo');
    await page.waitForSelector(`input[data-k=redo][data-id=${d.qs[1].id}]`);
    await page.check(`input[data-k=redo][data-id=${d.qs[1].id}]`);
    assert.deepEqual((await saved(key)).redo, { [d.qs[1].id]: 1 });
  });

  test(`${subj}.html: Continue opens the first unfinished lesson`, { skip }, async t => {
    const data = pageData(subj);
    const first = data.days.find(d => d.qs.length);
    const done = Object.fromEntries(first.qs.map(q => [q.id, 1]));
    const next = data.days.find(d => d.qs.length && d !== first);
    const { page } = await open(t, { [key]: { done, wrong: {}, redo: {}, ...(subj === 'methods' ? { v: 2 } : {}) } });
    await page.goto(SITE + subj + '.html#continue');
    await page.waitForFunction(() => /^#day-\d+$/.test(location.hash));
    assert.equal(await page.evaluate(() => location.hash), `#day-${next.d}`);
  });
}

test('methods.html: a tick saved before the 13 Dec reorder shows on the moved question', { skip }, async t => {
  const { page, saved } = await open(t, { 'mm34-planner-v1': { done: { d1q1: 1 }, wrong: {}, redo: {} } });
  await page.goto(SITE + 'methods.html#day-33');
  assert.ok(await page.isChecked('input[data-k=done][data-id=d33q1]'), 'old Day 1 Q1 is now Lesson 33 Q1');
  assert.deepEqual(await saved('mm34-planner-v1'), { done: { d33q1: 1 }, wrong: {}, redo: {}, v: 2 });
});

test('index.html: home page counts both subjects', { skip }, async t => {
  const spec = pageData('specialist'), meth = pageData('methods');
  const s1 = spec.days[0].qs[0].id, m1 = meth.days[0].qs[0].id;
  const { page } = await open(t, {
    'sm12-planner-v1': { done: { [s1]: 1 }, wrong: { [s1]: 1 }, redo: {} },
    'mm34-planner-v1': { done: { [m1]: 1 }, wrong: {}, redo: {}, v: 2 },
  });
  await page.goto(SITE);
  const cards = await page.locator('#subjs .card').allTextContents();
  const total = d => d.days.reduce((a, x) => a + x.qs.length, 0);
  assert.ok(cards.some(c => c.includes('Specialist') && c.includes(`1 / ${total(spec)}`) && c.includes('1 flagged to redo')), cards.join('\n'));
  assert.ok(cards.some(c => c.includes('Methods') && c.includes(`1 / ${total(meth)}`)), cards.join('\n'));
});

test('index.html: Up next shows the first unfinished lesson of each subject and links to it', { skip }, async t => {
  const spec = pageData('specialist'), meth = pageData('methods');
  const d1 = spec.days[0], done = Object.fromEntries(d1.qs.map(q => [q.id, 1])); // all of Specialist lesson 1 done
  const m1 = meth.days[0];
  const { page } = await open(t, {
    'sm12-planner-v1': { done, wrong: {}, redo: {} },
    'mm34-planner-v1': { done: { [m1.qs[0].id]: 1 }, wrong: {}, redo: {}, v: 2 },
  });
  await page.goto(SITE);
  const links = await page.locator('#upnextl a').evaluateAll(as => as.map(a => [a.getAttribute('href'), a.textContent]));
  const s2 = spec.days.find(d => d.qs.length && d.d !== d1.d);
  assert.equal(links[0][0], 'specialist.html#day-' + s2.d);
  assert.match(links[0][1], new RegExp(`Lesson ${s2.d} .*0 of ${s2.qs.length} questions done`));
  assert.equal(links[1][0], 'methods.html#day-' + m1.d);
  assert.match(links[1][1], new RegExp(`1 of ${m1.qs.length} questions done`));
});

test('specialist.html: Argand diagram tool on complex numbers lessons', { skip }, async t => {
  const { page } = await open(t);
  const d = pageData('specialist').days.find(d => d.type === 'learn' && d.ch === 18);
  await page.goto(SITE + 'specialist.html#day-1');
  assert.equal(await page.locator('#tool').count(), 0, 'no tool on a lesson outside chapter 18');
  await page.goto(SITE + 'specialist.html#day-' + d.d);
  await page.click('#tool summary');
  await page.fill('#az', '1+i');
  await page.fill('#aw', '-i');
  const rows = await page.locator('.tt tbody tr').allInnerTexts();
  assert.equal(rows.length, 5);
  assert.match(rows[0], /1 \+ i\s+1\.414\s+π\/4/);
  assert.match(rows[3], /zw\s+1 − i/);
  assert.equal(await page.locator('.argand circle').count(), 5);
  await page.fill('#az', 'nonsense');
  assert.match(await page.textContent('#aout'), /Write each number as a \+ bi/);
});

test('specialist.html: matrix transformation tool on transformations lessons', { skip }, async t => {
  const { page } = await open(t);
  const d = pageData('specialist').days.find(d => d.type === 'learn' && d.ch === 20);
  await page.goto(SITE + 'specialist.html#day-' + d.d);
  await page.click('#tool summary');
  await page.click('[data-mx="0,-1,1,0"]'); // rotate 90°
  assert.match(await page.textContent('#mout b'), /= 1$/);
  assert.match(await page.locator('#mout .tt').innerText(), /\(1, 0\)\s+\(0, 1\)/);
  for (const [id, v] of [['ma', '1'], ['mb', '2'], ['mc', '2'], ['md', '4']]) await page.fill('#' + id, v);
  assert.match(await page.textContent('#mout'), /determinant is 0/);
  await page.fill('#ma', 'x');
  assert.match(await page.textContent('#mout'), /must be a number/);
});

for (const [subj, key] of [['specialist', 'sm12-planner-v1'], ['methods', 'mm34-planner-v1'], ['specialist34', 'sm34-planner-v1']]) {
  test(`${subj}.html: lesson notes save, survive reload and list on My notes`, { skip }, async t => {
    const { page, saved } = await open(t);
    await page.goto(SITE + subj + '.html#day-2');
    await page.fill('#notebox', 'Check the sign\nbefore dividing');
    await page.locator('#notebox').blur();
    assert.equal((await saved(key)).notes[2].t, 'Check the sign\nbefore dividing');
    await page.goto(SITE + subj + '.html#day-3'); // moving on must not copy the note to lesson 3
    assert.equal(await page.inputValue('#notebox'), '');
    await page.reload();
    await page.goto(SITE + subj + '.html#mynotes');
    assert.match(await page.textContent('#page'), /Lesson 2[\s\S]*Check the sign\nbefore dividing/);
    assert.equal(await page.textContent('#notesbtn'), 'My notes (1)');
    await page.goto(SITE + subj + '.html#day-2');
    await page.fill('#notebox', '');
    await page.locator('#notebox').blur();
    assert.equal((await saved(key)).notes, undefined, 'clearing the last note removes the notes key');
  });
}

test('methods.html: graph of f and f′ on differentiation lessons', { skip }, async t => {
  const { page } = await open(t);
  const meth = pageData('methods');
  const diff = meth.days.find(d => d.type === 'learn' && +d.ch === 1), prob = meth.days.find(d => d.type === 'learn' && +d.ch === 6);
  await page.goto(SITE + 'methods.html#day-' + prob.d);
  assert.equal(await page.locator('#tool').count(), 0, 'no graph tool on probability lessons');
  await page.goto(SITE + 'methods.html#day-' + diff.d);
  await page.locator('#tool summary').click();
  await page.fill('#gf', 'x^4 - 4x^3'); await page.fill('#gx0', '-2'); await page.fill('#gx1', '5');
  const out = await page.locator('#gout').innerText();
  assert.match(out, /f′\(x\) = 4x\^3 − 12x\^2/);
  assert.match(out, /\(0, 0\)\s+stationary point of inflection/);
  assert.match(out, /\(3, −27\)\s+local minimum/);
  await page.locator('[data-gf="x e^(-x)"]').click();
  assert.match(await page.locator('#gout').innerText(), /\(1, 0\.368\)\s+local maximum/);
  await page.fill('#gf', 'sin x');
  assert.match(await page.locator('#gout').innerText(), /sin needs brackets/);
  await page.fill('#gf', 'alert(1)');
  assert.match(await page.locator('#gout').innerText(), /can’t read/);
});

test('methods.html: binomial and normal tool matches SymPy', { skip }, async t => {
  // Expected values from sympy.stats: sum of P(Eq(Binomial('X',20,3/10),k)) for k=4..8, k=890..910 for Bi(1000,0.9);
  // cdf(Normal('Y',50,10))(65)-cdf(...)(45), and 1-cdf(...)(70).
  const { page } = await open(t);
  const meth = pageData('methods');
  const bin = meth.days.find(d => d.type === 'learn' && +d.ch === 7);
  await page.goto(SITE + 'methods.html#day-' + bin.d);
  await page.locator('#tool summary').click();
  const first = async () => (await page.locator('#dout').innerText()).split('\n')[0];
  assert.match(await first(), /Pr\(4 ≤ X ≤ 8\) = 0\.7796$/);
  await page.fill('#dn', '1000'); await page.fill('#dp', '0.9'); await page.fill('#da', '890'); await page.fill('#db', '910');
  assert.match(await first(), /Pr\(890 ≤ X ≤ 910\) = 0\.7318$/);
  assert.match(await page.locator('#dout').innerText(), /CDF\[BinomialDistribution\[1000, 0\.9\], 910\] - CDF\[BinomialDistribution\[1000, 0\.9\], 889\]/);
  await page.check('input[name=dk][value=n]');
  assert.ok(await page.locator('#dpb').isHidden(), 'binomial inputs hide for the normal');
  await page.fill('#da', '45'); await page.fill('#db', '65');
  assert.match(await first(), /N\(50, 10²\):\s+Pr\(45 < X < 65\) = 0\.6247$/);
  assert.match(await page.locator('#dout').innerText(), /N\[CDF\[NormalDistribution\[50, 10\], 65\] - CDF\[NormalDistribution\[50, 10\], 45\]\]/);
  await page.fill('#da', '70'); await page.fill('#db', '');
  assert.match(await first(), /Pr\(X > 70\) = 0\.0228$/);
  assert.match(await page.locator('#dout').innerText(), /N\[1 - CDF\[NormalDistribution\[50, 10\], 70\]\]/);
  await page.fill('#ds', '0');
  assert.match(await page.locator('#dout').innerText(), /σ must be a positive number/);
});

test('methods.html: Past exams page links to VCAA and covers every part', { skip }, async t => {
  const { page } = await open(t);
  await page.goto(SITE + 'specialist.html');
  assert.ok(await page.locator('#examsbtn').isHidden(), 'no Past exams button on Specialist');
  await page.goto(SITE + 'methods.html');
  await page.locator('#examsbtn').click();
  await page.locator('#page .links a').first().waitFor();
  const hrefs = await page.locator('#page .links a').evaluateAll(as => as.map(a => [a.href, a.target]));
  assert.ok(hrefs.length >= 3 && hrefs.every(([h, tg]) => h.startsWith('https://vcaa.vic.edu.au/') && tg === '_blank'), JSON.stringify(hrefs));
  const parts = await page.locator('#page .exparts dt').allTextContents();
  assert.equal(parts.length, 11);
  assert.ok(parts.every(p => /Lesson \d+/.test(p)), parts.join('\n'));
});

test('specialist34.html: Formulas and Past exams pages link to lessons and VCAA', { skip }, async t => {
  const { page } = await open(t);
  await page.goto(SITE + 'specialist34.html');
  await page.locator('#rulesbtn').click();
  await page.locator('#page .rules dt a').first().waitFor();
  const links = await page.locator('#page .rules dt a').evaluateAll(as => as.map(a => a.getAttribute('href')));
  assert.ok(links.length >= 30 && links.every(h => /^#day-\d+$/.test(h)), links.join(' '));
  await page.goto(SITE + 'specialist34.html');
  await page.locator('#examsbtn').click();
  await page.locator('#page .links a').first().waitFor();
  const hrefs = await page.locator('#page .links a').evaluateAll(as => as.map(a => [a.href, a.target]));
  assert.ok(hrefs.length >= 1 && hrefs.every(([h, tg]) => h.startsWith('https://vcaa.vic.edu.au/') && tg === '_blank'), JSON.stringify(hrefs));
  const parts = await page.locator('#page .exparts dt').allTextContents();
  assert.equal(parts.length, 14);
  assert.ok(parts.every(p => /Lesson \d+/.test(p)), parts.join('\n'));
});

test('Progress page: questions done and ratings per topic, without changing the save', { skip }, async t => {
  const meth = pageData('methods');
  const l1 = meth.days[0], save = { v: 2, done: { [l1.qs[0].id]: 1, [l1.qs[1].id]: 1 }, wrong: { [l1.qs[2].id]: 1 }, redo: {}, rate: { [l1.d]: 1, [meth.days[1].d]: 3 } };
  const { page, saved } = await open(t, { 'mm34-planner-v1': save });
  await page.goto(SITE + 'methods.html#stats');
  const row = await page.locator('#page tbody tr').first().innerText();
  const n = meth.days.filter(d => d.type !== 'revise' && d.type !== 'exam' && +d.ch === +l1.ch).reduce((a, d) => a + d.qs.length, 0);
  assert.match(row, new RegExp(`2 / ${n}`));
  assert.match(row, /1 to redo/);
  assert.match(row, /Okay \(2\.0 from 2 rated\)/);
  assert.deepEqual(await saved('mm34-planner-v1'), save, 'viewing progress must not change the save');
});

test('phone width: no sideways scroll, and a wide answer can be reached by keyboard', { skip }, async t => {
  const { page } = await open(t);
  await page.setViewportSize({ width: 375, height: 800 });
  for (const p of ['index.html', 'specialist.html', 'methods.html', 'specialist.html#day-1', 'methods.html#day-1']) {
    await page.goto(SITE + p);
    const w = await page.evaluate(() => [document.documentElement.scrollWidth, document.documentElement.clientWidth]);
    assert.ok(w[0] <= w[1], `${p} scrolls sideways at 375px: ${w}`);
  }
  // KaTeX is blocked here, so stand in a wide formula for one the CDN would render
  await page.evaluate(() => { document.querySelector('.sol').insertAdjacentHTML('beforeend', '<span class="katex-display" style="display:block"><span style="display:inline-block;width:900px">x</span></span>') });
  await page.locator('[data-sol]').first().click();
  const k = await page.evaluate(() => { const e = document.querySelector('.sol .katex-display'); return [e.tabIndex, e.getAttribute('role'), e.getAttribute('aria-label')] });
  assert.deepEqual(k, [0, 'region', 'Wide maths, scroll sideways']);
});

test('a fresh browser opens with the shipped restore point already ticked', { skip }, async t => {
  const { page } = await open(t, {}, { restore: true });
  await page.goto(SITE);
  const cards = await page.locator('#subjs .card').allTextContents();
  assert.ok(cards.every(c => !/\b0 \/ /.test(c)), cards.join('\n'));
});

test('two tabs: a tick made in one is not lost when the other (stale) tab saves', { skip }, async t => {
  const { page: a, saved, ctx } = await open(t);
  const data = pageData('specialist'), d = data.days.find(d => d.qs.length >= 2 && d.d > 1);
  const [q1, q2] = d.qs.map(q => q.id);
  await a.goto(SITE + `specialist.html#day-${d.d}`);
  const b = await ctx.newPage();
  await b.goto(SITE + `specialist.html#day-${d.d}`);
  await b.check(`input[data-k=done][data-id=${q1}]`);
  await a.waitForFunction(id => document.querySelector(`input[data-k=done][data-id=${id}]`)?.checked, q1);
  await a.click('button[data-qn="2"]');
  await a.check(`input[data-k=done][data-id=${q2}]`);
  assert.deepEqual((await saved('sm12-planner-v1')).done, { [q1]: 1, [q2]: 1 });
});
