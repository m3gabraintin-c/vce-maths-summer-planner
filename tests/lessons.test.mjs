// The lesson plan the generators produce (SP10). The merged site has no dates or pacing, so these check
// what replaced them: every topic is taught, lessons fit their time budget, self-checks are complete, and
// each upcoming test has lessons to prepare for it.
import test from 'node:test';
import assert from 'node:assert/strict';
import { read, pageData } from './helpers.mjs';

const qmin = q => q.min || (q.kind === 'drill' ? 4 * Math.max(1, (q.parts || []).length) : q.kind === 'mc' ? 4 : 10);
const base = { learn: 20, review: 10, consol: 15, revise: 10, exam: 0, extra: 10 };
const tests = subj => JSON.parse(read(subj + '.html').match(/const TESTS=(\[.*?\]);/)[1]);
const S = pageData('specialist'), M = pageData('methods');

test('specialist: every learn lesson names its topic and has questions', () => {
  for (const d of S.days.filter(d => d.type === 'learn')) {
    assert.ok(d.secs.length, `lesson ${d.d}: no textbook sections`);
    assert.ok(d.focus.length > 20, `lesson ${d.d}: no focus text`);
    assert.ok(d.qs.length >= 6, `lesson ${d.d}: only ${d.qs.length} questions`);
    assert.ok(d.summary.length, `lesson ${d.d}: no concept summary`);
  }
});

test('specialist: every taught chapter has a learn lesson and a chapter review', () => {
  const learn = new Set(S.days.filter(d => d.type === 'learn').map(d => d.ch));
  const review = new Set(S.days.filter(d => d.type === 'review').map(d => d.ch));
  assert.deepEqual([...learn].filter(c => !review.has(c)), [], 'chapters taught but never reviewed');
  for (const c of [1, 2, 3, 4, 6, 7, 8, 9, 11, 12, 14, 15, 16, 17, 18, 20, 21, 23]) assert.ok(learn.has(c), `chapter ${c} has no lesson`);
});

test('specialist: every section of a taught chapter is covered by some learn lesson', () => {
  const taught = new Set(S.days.filter(d => d.type === 'learn').flatMap(d => d.secs));
  const chs = new Set(S.days.filter(d => d.type === 'learn').map(d => String(d.ch)));
  const missing = Object.keys(S.sections).filter(s => chs.has(s.match(/^\d+/)[0]) && !taught.has(s) && !/Appendix/.test(S.sections[s]));
  assert.deepEqual(missing, []);
});

test('specialist: lessons with questions take 60-120 minutes, timed tests add up exactly', () => {
  for (const d of S.days.filter(d => d.qs.length)) {
    const m = base[d.type] + d.qs.reduce((a, q) => a + qmin(q), 0);
    const timed = d.focus.match(/timed (\d+)-minute/);
    if (timed) { assert.equal(m - base[d.type], +timed[1], `lesson ${d.d}: question minutes must add up to the test length`); continue }
    assert.ok(m >= 60 && m <= 120, `lesson ${d.d} (${d.type}) is ${m} minutes`);
  }
});

test('specialist: each learn lesson ends with three complete self-check questions', () => {
  for (const d of S.days) {
    if (d.type !== 'learn') { assert.ok(!d.sc, `lesson ${d.d}: self-checks only go on learn lessons`); continue }
    assert.equal(d.sc?.length, 3, `lesson ${d.d}`);
    for (const c of d.sc) assert.ok(c.q && c.a, `lesson ${d.d}: self-check needs q and a`);
  }
});

for (const [subj, data] of [['specialist', S], ['methods', M]]) {
  test(`${subj}: every upcoming test has lessons on its topics`, () => {
    for (const t of tests(subj)) {
      assert.match(t.date, /^\d{4}-\d\d-\d\d$/, t.name);
      const n = data.days.filter(d => ['learn', 'review', 'extra'].includes(d.type) && t.ch.includes(d.ch)).length;
      assert.ok(n > 0, `${t.name}: no lessons cover chapters ${t.ch}`);
    }
  });
}

test('specialist: the Chapter 4 test prep comes right before the practice pack, both on chapter 4', () => {
  const prep = S.days.filter(d => /Test prep/.test(d.focus)), pack = S.days.filter(d => /practice pack/i.test(d.focus));
  assert.equal(prep.length, 4); assert.equal(pack.length, 4);
  assert.ok([...prep, ...pack].every(d => d.ch === 4));
  assert.equal(pack[0].d, prep.at(-1).d + 1);
});

for (const [subj, data] of [['specialist', S], ['methods', M]]) test(`${subj}: every formula-page rule links to a learn lesson that teaches its section`, () => {
  assert.ok(data.rules?.length >= 8, 'formula page groups');
  for (const g of data.rules) for (const r of g.r) {
    const d = data.days[r.d - 1];
    assert.ok(d && d.type === 'learn' && d.secs.includes(r.sec), `${r.n}: lesson ${r.d} doesn't teach ${r.sec}`);
    assert.match(r.f, /^\\\(.*\\\)$/s, `${r.n}: formula must be one inline-maths expression`);
  }
});

// Specialist 3&4 is built chapter by chapter: lessons follow src/specialist34/plan.py in order, with no gaps.
const S34 = pageData('specialist34');

test('specialist34: lessons so far follow the plan, and learn lessons are complete', () => {
  assert.ok(S34.days.length >= 8 && S34.days.length <= 58, `${S34.days.length} lessons`);
  for (const d of S34.days) {
    assert.ok(d.qs.length, `lesson ${d.d}: written lessons have questions`);
    if (d.type !== 'learn') { assert.ok(!d.sc, `lesson ${d.d}: self-checks only go on learn lessons`); continue }
    assert.ok(d.secs.length && d.summary.length && d.examples.length >= 2, `lesson ${d.d}: sections, summary and two examples`);
    assert.ok(d.qs.length >= 6, `lesson ${d.d}: only ${d.qs.length} questions`);
    assert.equal(d.sc?.length, 3, `lesson ${d.d}: three self-check questions`);
    for (const q of d.qs) assert.ok(d.secs.includes(q.sec), `${q.id}: section ${q.sec} isn't taught in lesson ${d.d}`);
  }
});

test('specialist34: lessons take 60-120 minutes and reviews are exam-shaped', () => {
  for (const d of S34.days) {
    const m = base[d.type] + d.qs.reduce((a, q) => a + qmin(q), 0);
    if (d.type !== 'exam') assert.ok(m >= 60 && m <= 120, `lesson ${d.d} (${d.type}) is ${m} minutes`);
    if (d.type === 'review') {
      const k = d.qs.map(q => q.kind);
      assert.ok(k.filter(x => x === 'mc').length >= 5 && k.filter(x => x === 'ext').length >= 2, `lesson ${d.d}: 5+ multiple choice and 2+ extended`);
    }
  }
});

test('specialist34: every chapter with a learn lesson gets its review before the next chapter starts', () => {
  const learnt = [...new Set(S34.days.filter(d => d.type === 'learn').map(d => d.ch))];
  const last = S34.days.at(-1);
  for (const c of learnt) {
    const reviewed = S34.days.some(d => d.type === 'review' && d.ch === c);
    const stillOpen = last.ch === c; // the newest chapter may still be in progress
    assert.ok(reviewed || stillOpen || c === 1, `chapter ${c} is taught but has no review`); // chapter 1 is preliminary revision
  }
});

test('specialist34: every formula-page rule links to a learn lesson that teaches its section', () => {
  assert.ok(S34.rules?.length >= 8, 'formula page groups');
  for (const g of S34.rules) for (const r of g.r) {
    const d = S34.days[r.d - 1];
    assert.ok(d && d.type === 'learn' && d.secs.includes(r.sec), `${r.n}: lesson ${r.d} doesn't teach ${r.sec}`);
    assert.match(r.f, /^\\\(.*\\\)$/s, `${r.n}: formula must be one inline-maths expression`);
  }
});

for (const subject of ['methods', 'specialist', 'specialist34']) {
  test(`${subject}: every CAS question's answer has Mathematica code with output`, () => {
    const cas = pageData(subject).days.flatMap(d => d.qs).filter(q => q.tech === 'CAS');
    assert.ok(cas.length > 50, 'found the CAS questions');
    const bad = cas.filter(q => !/<b>Mathematica<\/b><\/p>\s*<pre[^>]*>[^]*?\(\* = [^]*?<\/pre>/.test(q.s));
    assert.deepEqual(bad.map(q => q.id), [], 'no Mathematica block');
    assert.deepEqual(cas.filter(q => /Nspire|ClassPad/.test(q.s)).map(q => q.id), [], 'steps for another calculator');
  });
}
