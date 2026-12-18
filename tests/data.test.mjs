// Lesson data in the built pages (specialist.html, methods.html) and the question-id registry.
// These read the committed .html files, so rebuild first: python3 src/build.py
import test from 'node:test';
import assert from 'node:assert/strict';
import fs from 'node:fs';
import os from 'node:os';
import path from 'node:path';
import { execFileSync } from 'node:child_process';
import { ROOT, SUBJECTS, read, pageData } from './helpers.mjs';
import { readIds } from './question-ids.mjs';

const KINDS = ['drill', 'worded', 'mc', 'proof', 'ext'], TYPES = ['learn', 'review', 'consol', 'revise', 'exam', 'extra'];
const D = Object.fromEntries(SUBJECTS.map(s => [s, pageData(s)]));
const ids = s => D[s].days.flatMap(d => d.qs.map(q => q.id));

for (const subj of SUBJECTS) {
  const data = D[subj];

  test(`${subj}: lessons are numbered 1..N in order`, () => {
    data.days.forEach((d, i) => assert.equal(d.d, i + 1, `lesson at position ${i + 1} has d=${d.d}; #day-N links and "Lesson N" labels use position`));
  });

  test(`${subj}: every question id is d{lesson}q{n} and unique`, () => {
    const seen = new Set();
    for (const id of ids(subj)) {
      assert.match(id, /^d\d+q\d+$/);
      assert.ok(!seen.has(id), `duplicate id ${id}: two questions would share one tick`);
      seen.add(id);
    }
  });

  test(`${subj}: every lesson and question has the fields the page reads`, () => {
    for (const d of data.days) {
      const w = `${subj} lesson ${d.d}`;
      assert.ok(TYPES.includes(d.type), `${w}: type ${d.type}`);
      assert.ok(Array.isArray(d.qs) && Array.isArray(d.examples) && Array.isArray(d.secs), `${w}: qs/examples/secs must be arrays`);
      assert.equal(typeof d.focus, 'string', `${w}: focus`);
      if (['learn', 'review', 'extra'].includes(d.type)) assert.ok(data.chapters[d.ch], `${w}: chapter ${d.ch} has no name in DATA.chapters`);
      if (d.type === 'learn') for (const s of d.secs) assert.ok(data.sections[s], `${w}: section ${s} has no name in DATA.sections`);
      if (!d.qs.length) assert.ok(d.est > 0 || d.type === 'consol', `${w}: a lesson with no questions needs est minutes`);
      d.qs.forEach((q, j) => {
        const wq = `${w} Q${j + 1} (${q.id})`;
        for (const f of ['sec', 'q', 's']) assert.ok(typeof q[f] === 'string' && q[f].length, `${wq}: missing ${f}`);
        assert.ok(KINDS.includes(q.kind), `${wq}: kind ${q.kind}`);
        assert.ok(['TF', 'CAS'].includes(q.tech), `${wq}: tech ${q.tech}`);
        if (q.kind === 'mc') assert.equal(q.opts?.length, 5, `${wq}: multiple choice needs 5 options`);
        if (q.parts) assert.ok(Array.isArray(q.parts) && q.parts.every(p => typeof p === 'string'), `${wq}: parts`);
      });
    }
  });

  test(`${subj}: every question id ever used is still here or marked retired`, () => {
    const { live, retired } = readIds(subj);
    assert.ok(live.length, `tests/question-ids/${subj}.txt is missing: run node tests/question-ids.mjs`);
    const now = new Set(ids(subj));
    const gone = live.filter(id => !now.has(id));
    assert.deepEqual(gone, [], `These ids disappeared, so ticks saved against them are lost. If a question moved, keep its old id. ` +
      `If it was deleted on purpose, add " retired" after the id in tests/question-ids/${subj}.txt.`);
    const back = retired.filter(id => now.has(id));
    assert.deepEqual(back, [], 'Retired ids are back in use: old ticks would attach to the wrong question. Give these questions new ids.');
  });

  test(`${subj}: new question ids are recorded in tests/question-ids/${subj}.txt`, () => {
    const { live, retired } = readIds(subj), known = new Set([...live, ...retired]);
    const fresh = ids(subj).filter(id => !known.has(id));
    assert.deepEqual(fresh, [], 'New questions: check each id was never used before, then run node tests/question-ids.mjs to record them.');
  });
}

test('home page lists the same question ids as each subject page', () => {
  const info = JSON.parse(read('index.html').match(/const INFO=(\{.*?\});\n/s)[1]);
  for (const subj of SUBJECTS) {
    assert.equal(info[subj].lessons, D[subj].days.length, `${subj} lesson count on the home page`);
    assert.deepEqual(info[subj].ids, ids(subj), `${subj}: index.html is stale; run python3 src/build.py`);
  }
});

test('methods: Part 11 (testprep.js) starts right after the 63 generated lessons', () => {
  const extra = D.methods.days.filter(d => d.d > 63 && d.d <= 68);
  assert.equal(extra.length, 5, 'lessons 64-68');
  assert.ok(extra.every(d => d.ch === 11 || d.ch === '11'), 'lessons 64-68 are Part 11');
  assert.match(read('src/methods/testprep.js'), /DATA\.days\.length!==63/, 'testprep.js guards the lesson count');
});

test('methods: tech-free drills (drills.js) are lessons 69-78, one per Part 1-10, ten TF questions each', () => {
  const dr = D.methods.days.filter(d => d.d >= 69 && d.d <= 78);
  assert.deepEqual(dr.map(d => +d.ch), [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]);
  for (const d of dr) {
    assert.equal(d.type, 'extra');
    assert.equal(d.qs.length, 10, 'lesson ' + d.d);
    assert.ok(d.qs.every(q => q.tech === 'TF' && q.sec.startsWith(String(d.ch))), 'lesson ' + d.d);
  }
  assert.match(read('src/methods/drills.js'), /DATA\.days\.length!==68/, 'drills.js guards the lesson count');
});

test('methods: src/methods/d0*.js and src/methods/data.js hold the same questions', () => {
  // data.js can't be rebuilt here (needs wolframscript), so content edits go into BOTH files.
  // build.js --no-wl writes data.js next to itself, so run it on a copy.
  const tmp = fs.mkdtempSync(path.join(os.tmpdir(), 'mm-'));
  try {
    fs.cpSync(path.join(ROOT, 'src/methods'), tmp, { recursive: true });
    const out = execFileSync('node', [path.join(tmp, 'build.js'), '--no-wl'], { encoding: 'utf8' });
    assert.doesNotMatch(out, /STRUCTURE ERRORS/, out);
    const load = p => new Function(fs.readFileSync(p, 'utf8') + ';return DATA')();
    const src = load(path.join(tmp, 'data.js')), built = load(path.join(ROOT, 'src/methods/data.js'));
    const strip = s => s.replace(/<p><b>Mathematica<\/b><\/p><pre[\s\S]*?<\/pre>/g, ''); // CAS output only exists after a Wolfram run
    assert.equal(src.days.length, built.days.length, 'lesson count');
    src.days.forEach((d, i) => {
      const b = built.days[i];
      assert.deepEqual(d.qs.map(q => q.id), b.qs.map(q => q.id), `lesson ${d.d}: question ids differ between d0*.js and data.js`);
      d.qs.forEach((q, j) => assert.equal(strip(q.q), strip(b.qs[j].q), `lesson ${d.d} ${q.id}: question text differs between d0*.js and data.js`));
    });
  } finally { fs.rmSync(tmp, { recursive: true, force: true }) }
});
