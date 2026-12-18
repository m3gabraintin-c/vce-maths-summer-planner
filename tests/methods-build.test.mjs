// The Methods build: structure of the lesson data and how much of it has automatic answer checks (MM18).
// Lessons 1-63 come from src/methods/d0*.js (Mathematica chk, run in SymPy by sympy_check.py); lessons 64+ from
// testprep.py and drills.py, which refuse to build a question without a SymPy check.
import test from 'node:test';
import assert from 'node:assert/strict';
import fs from 'node:fs';
import os from 'node:os';
import path from 'node:path';
import { execFileSync } from 'node:child_process';
import { ROOT, read, pageData } from './helpers.mjs';

const M = pageData('methods');
const parts = Object.keys(M.chapters).map(Number);

test('methods: every part has learn lessons, and every section is taught by one', () => {
  for (const p of parts) assert.ok(M.days.some(d => d.type === 'learn' && +d.ch === p), `Part ${p} has no learn lesson`);
  const taught = new Set(M.days.filter(d => d.type === 'learn').flatMap(d => d.secs));
  const missing = Object.keys(M.sections).filter(s => !taught.has(s));
  assert.deepEqual(missing, [], 'sections no learn lesson teaches');
});

test('methods: every lesson has content', () => {
  for (const d of M.days) {
    assert.ok(d.qs.length || d.est > 0, `lesson ${d.d} has no questions and no time estimate`);
    if (d.type === 'learn') {
      assert.ok(d.summary.length > 200, `lesson ${d.d}: summary`);
      assert.ok(d.examples.length >= 2 && d.examples.every(e => e.q && e.s), `lesson ${d.d}: worked examples`);
      assert.ok(d.qs.length >= 8, `lesson ${d.d}: questions`);
    }
    for (const q of d.qs) assert.ok(q.s && q.s.replace(/<[^>]*>/g, "").trim(), `${q.id}: solution`);
  }
});

test('methods: every question has an answer check, or is listed in src/methods/unchecked.txt', () => {
  const tmp = fs.mkdtempSync(path.join(os.tmpdir(), 'mmchk-'));
  try {
    const f = path.join(tmp, 'chk.json');
    execFileSync('node', [path.join(ROOT, 'src/methods/build.js'), '--dump-chk', f], { encoding: 'utf8' });
    const checked = new Set(JSON.parse(fs.readFileSync(f, 'utf8')).filter(c => c.id).map(c => c.id));
    const listed = read('src/methods/unchecked.txt').split('\n').map(l => l.trim()).filter(l => l && !l.startsWith('#'));
    const generated = M.days.filter(d => d.d <= 63).flatMap(d => d.qs.map(q => q.id));
    const all = new Set(generated);
    assert.deepEqual(listed.filter(id => checked.has(id)), [], 'these now have a chk: delete them from unchecked.txt');
    assert.deepEqual(listed.filter(id => !all.has(id)), [], 'unchecked.txt lists ids that are not in lessons 1-63');
    const un = new Set(listed);
    assert.deepEqual(generated.filter(id => !checked.has(id) && !un.has(id)), [], 'give these a chk (or, on purpose, list them in unchecked.txt)');
  } finally { fs.rmSync(tmp, { recursive: true, force: true }) }
  // lessons 64+: the generators stop on a question without chk; make sure they still do
  assert.match(read('src/methods/testprep.py'), /every answer needs a SymPy check/);
  assert.match(read('src/methods/drills.py'), /for lhs, rhs in q\.pop\('chk'\)/);
});
