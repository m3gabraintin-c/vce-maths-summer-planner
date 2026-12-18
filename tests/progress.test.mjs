// Saved progress (src/common.js): what survives in localStorage, the Methods day-order remap, Export/Import.
// If one of these fails, a change has put Tian's saved ticks at risk. Fix the code, not the test,
// unless the change was meant to alter how progress is stored (and then old saves must still load).
import test from 'node:test';
import assert from 'node:assert/strict';
import { loadCommon, pageData, RESTORE_AT, RESTORED_KEY, SUBJECTS } from './helpers.mjs';

const MM = 'mm34-planner-v1', SM = 'sm12-planner-v1', S34 = 'sm34-planner-v1';
// The Methods reorder of 13 Dec 2026: old day -> new day (probability moved to the front).
const oldToNew = n => n <= 17 ? n + 32 : n <= 28 ? n + 4 : n <= 49 ? n - 28 : n;

test('localStorage keys are the ones the old separate sites used', () => {
  const { SUBJECTS } = loadCommon();
  assert.equal(SUBJECTS.specialist.key, SM, 'changing this key hides every saved Specialist tick');
  assert.equal(SUBJECTS.methods.key, MM, 'changing this key hides every saved Methods tick');
  assert.equal(SUBJECTS.specialist34.key, S34, 'changing this key hides every saved Specialist 3&4 tick');
});

test('Specialist 3&4 (added 18 Dec 2026) saves under its own key and leaves the other subjects alone', () => {
  const c = loadCommon({ storage: { [SM]: { done: { d1q1: 1 }, wrong: {}, redo: {} } } });
  assert.deepEqual(c.loadSubj('specialist34'), { done: {}, wrong: {}, redo: {} }, 'nothing saved yet: empty, not the 1&2 ticks');
  assert.equal(c.saveSubj('specialist34', { done: { d1q2: 1 }, wrong: {}, redo: {} }), true);
  assert.deepEqual(c.saved(S34).done, { d1q2: 1 });
  assert.deepEqual(c.saved(SM).done, { d1q1: 1 }, 'Specialist 1&2 ticks untouched');
});

test('Import: an export file from before Specialist 3&4 existed still loads, and leaves 3&4 alone', () => {
  const c = loadCommon({ subj: 'specialist34', storage: { [S34]: { done: { d3q1: 1 }, wrong: {}, redo: {} } } });
  const { msg } = c.importText({ vce: 1, specialist: { done: { d2q1: 1 }, wrong: {}, redo: {} }, methods: { done: { d40q1: 1 }, wrong: {}, redo: {}, v: 2 } });
  assert.match(msg, /Progress loaded for Specialist Maths 1&2 and Methods 3&4/);
  assert.deepEqual(c.saved(SM).done, { d2q1: 1 });
  assert.deepEqual(c.saved(S34).done, { d3q1: 1 }, 'a subject missing from the file keeps its ticks');
});

test('Import: an export with all three subjects round-trips', () => {
  const S = { specialist: { done: { d9q1: 1 }, wrong: {}, redo: {} }, methods: { done: { d1q1: 1 }, wrong: {}, redo: {}, v: 2 }, specialist34: { done: { d2q3: 1 }, wrong: { d2q3: 1 }, redo: {}, rate: { 2: 1 } } };
  const b = loadCommon();
  b.importText({ vce: 1, ...S });
  for (const k of Object.keys(S)) assert.deepEqual(b.loadSubj(k), S[k]);
});

test('Methods remap sends each old day to the documented new day', () => {
  const { remapMethods } = loadCommon();
  for (let n = 1; n <= 70; n++) {
    const o = remapMethods({ done: { [`d${n}q3`]: 1 } });
    assert.deepEqual(Object.keys(o.done), [`d${oldToNew(n)}q3`], `old day ${n}`);
    assert.equal(o.v, 2);
  }
});

test('Methods remap is a one-to-one reshuffle of days 1-63 (no two old days land on one new day)', () => {
  const seen = new Set();
  for (let n = 1; n <= 63; n++) seen.add(oldToNew(n));
  assert.equal(seen.size, 63);
  assert.ok([...seen].every(n => n >= 1 && n <= 63));
});

test('Methods remap moves done, wrong and redo together and only runs once', () => {
  const { remapMethods } = loadCommon();
  const o = remapMethods({ done: { d1q1: 1 }, wrong: { d18q2: 1 }, redo: { d29q4: 1 } });
  assert.deepEqual(o, { done: { d33q1: 1 }, wrong: { d22q2: 1 }, redo: { d1q4: 1 }, v: 2 });
  const again = remapMethods(structuredClone(o));
  assert.deepEqual(again, o, 'a v:2 save must never be remapped a second time');
});

test('every current Methods question in lessons 1-63 is reachable from an old-order tick', () => {
  // A tick saved before the reorder (old id) must land on a question that exists now.
  const { remapMethods } = loadCommon();
  const newToOld = new Map(Array.from({ length: 63 }, (_, i) => [oldToNew(i + 1), i + 1]));
  for (const d of pageData('methods').days.filter(d => d.d <= 63)) for (const q of d.qs) {
    const [, n, k] = q.id.match(/^d(\d+)q(\d+)$/);
    const old = `d${newToOld.get(+n)}q${k}`;
    assert.deepEqual(Object.keys(remapMethods({ done: { [old]: 1 } }).done), [q.id], `old tick ${old}`);
  }
});

test('clean() keeps done/wrong/redo, drops anything else, and survives junk', () => {
  const { clean } = loadCommon();
  assert.deepEqual(clean('specialist', { done: { d1q1: 1 }, wrong: {}, redo: {}, junk: 5 }), { done: { d1q1: 1 }, wrong: {}, redo: {} });
  for (const bad of [null, undefined, 7, 'x', []]) assert.deepEqual(clean('specialist', bad), { done: {}, wrong: {}, redo: {} });
  assert.deepEqual(clean('methods', null), { done: {}, wrong: {}, redo: {}, v: 2 });
});

test('clean() keeps lesson ratings (1-3, keyed by lesson number) and drops bad ones', () => {
  const { clean } = loadCommon();
  assert.deepEqual(clean('specialist', { done: {}, wrong: {}, redo: {}, rate: { 3: 1, 101: 3, 7: 5, x: 2, 9: '1' } }),
    { done: {}, wrong: {}, redo: {}, rate: { 3: 1, 101: 3 } });
  assert.deepEqual(clean('methods', { done: {}, wrong: {}, redo: {}, v: 2, rate: { 30: 2 } }), { done: {}, wrong: {}, redo: {}, v: 2, rate: { 30: 2 } });
  assert.deepEqual(clean('specialist', { done: {}, rate: {} }), { done: {}, wrong: {}, redo: {} }, 'no ratings: no rate key');
});

test('loading an old Methods save remaps it and writes it back with v:2', () => {
  const c = loadCommon({ storage: { [MM]: { done: { d1q1: 1, d50q2: 1 } } } });
  assert.deepEqual(c.loadSubj('methods').done, { d33q1: 1, d50q2: 1 });
  assert.deepEqual(c.saved(MM), { done: { d33q1: 1, d50q2: 1 }, wrong: {}, redo: {}, v: 2 });
  assert.deepEqual(c.loadSubj('methods').done, { d33q1: 1, d50q2: 1 }, 'second load must not move ticks again');
});

test('loading a Specialist save leaves ids alone and does not rewrite storage', () => {
  const raw = { done: { d1q1: 1, d70q2: 1 }, wrong: { d5q5: 1 }, redo: {} };
  const c = loadCommon({ storage: { [SM]: raw } });
  assert.deepEqual(c.loadSubj('specialist'), raw);
  assert.deepEqual(c.saved(SM), raw);
});

test('saveSubj then loadSubj round-trips for both subjects', () => {
  const c = loadCommon();
  const S = { done: { d3q1: 1 }, wrong: { d3q2: 1 }, redo: { d3q2: 1 } };
  assert.equal(c.saveSubj('specialist', S), true);
  assert.deepEqual(c.loadSubj('specialist'), S);
  assert.equal(c.saveSubj('methods', { ...S, v: 2 }), true);
  assert.deepEqual(c.loadSubj('methods'), { ...S, v: 2 });
});

test('Import: a two-subject export file restores both subjects', () => {
  const c = loadCommon({ subj: 'specialist' });
  const file = { vce: 1, specialist: { done: { d2q1: 1 }, wrong: {}, redo: {} }, methods: { done: { d40q1: 1 }, wrong: {}, redo: {}, v: 2 } };
  const { got, msg } = c.importText(file);
  assert.match(msg, /Progress loaded for Specialist Maths 1&2 and Methods 3&4/);
  assert.deepEqual(got.specialist.done, { d2q1: 1 });
  assert.deepEqual(c.saved(SM).done, { d2q1: 1 });
  assert.deepEqual(c.saved(MM).done, { d40q1: 1 });
});

test('Import: an export made on any page loads back to the same state (round trip)', () => {
  const S = { specialist: { done: { d9q1: 1 }, wrong: { d9q2: 1 }, redo: {} }, methods: { done: { d1q1: 1 }, wrong: {}, redo: {}, v: 2 } };
  const a = loadCommon({ storage: { [SM]: S.specialist, [MM]: S.methods } });
  const exported = { vce: 1, specialist: a.loadSubj('specialist'), methods: a.loadSubj('methods') };
  const b = loadCommon();
  b.importText(exported);
  assert.deepEqual(b.loadSubj('specialist'), S.specialist);
  assert.deepEqual(b.loadSubj('methods'), S.methods);
});

test('Import: old single-subject files go to the right subject', () => {
  // Old Methods files carry v:2 and load from any page; old files without v belong to the page they are imported on.
  const home = loadCommon();
  assert.deepEqual(Object.keys(home.importText({ done: { d33q1: 1 }, wrong: {}, redo: {}, v: 2 }).got), ['methods']);
  assert.match(home.importText({ done: { d1q1: 1 } }).msg, /Open that subject's page/);
  const spec = loadCommon({ subj: 'specialist' });
  spec.importText({ done: { d1q1: 1 }, wrong: {}, redo: {} });
  assert.deepEqual(spec.saved(SM).done, { d1q1: 1 });
  const meth = loadCommon({ subj: 'methods' });
  meth.importText({ done: { d1q1: 1 }, wrong: {}, redo: {} }); // pre-reorder Methods file: remapped on import
  assert.deepEqual(meth.saved(MM).done, { d33q1: 1 });
  const s34 = loadCommon({ subj: 'specialist34' }); // there was never an old 3&4 site: an old file there is Specialist 1&2's
  s34.importText({ done: { d5q1: 1 }, wrong: {}, redo: {} });
  assert.deepEqual(s34.saved(SM).done, { d5q1: 1 });
  assert.equal(s34.saved(S34), null);
});

test('Import merges into saved progress: nothing already saved is lost', () => {
  const c = loadCommon({ subj: 'specialist', storage: { [SM]: { done: { d1q1: 1, d1q2: 1 }, wrong: { d1q2: 1 }, redo: {}, rate: { 1: 1, 2: 3 } } } });
  const { got, msg } = c.importText({ vce: 1, specialist: { done: { d5q1: 1 }, wrong: {}, redo: { d1q2: 1 }, rate: { 1: 3, 5: 2 } } });
  const want = { done: { d1q1: 1, d1q2: 1, d5q1: 1 }, wrong: { d1q2: 1 }, redo: { d1q2: 1 }, rate: { 1: 1, 2: 3, 5: 2 } };
  assert.deepEqual(c.saved(SM), want, 'ticks from both kept; a lesson rated in both keeps the current rating');
  assert.deepEqual(got.specialist, want, 'the page is handed the merged state');
  assert.match(msg, /2 ticks added, nothing removed/);
  assert.equal(c.el('replace').hidden, false, 'the file lacks some saved progress, so offer to replace');
  assert.equal(c.saved(MM), null, 'a subject not in the file is left alone');
});

test('Import: Replace with the file instead overwrites only after it is pressed', () => {
  const c = loadCommon({ subj: 'specialist', storage: { [SM]: { done: { d1q1: 1 }, wrong: {}, redo: {} } } });
  c.importText({ vce: 1, specialist: { done: { d5q1: 1 }, wrong: {}, redo: {} } });
  assert.deepEqual(c.saved(SM).done, { d1q1: 1, d5q1: 1 });
  c.el('replace').onclick();
  assert.deepEqual(c.saved(SM), { done: { d5q1: 1 }, wrong: {}, redo: {} });
  assert.match(c.el('msg').textContent, /Replaced/);
  assert.equal(c.el('replace').hidden, true);
});

test('Import: a file that holds everything already saved offers no replace', () => {
  const c = loadCommon({ subj: 'specialist', storage: { [SM]: { done: { d1q1: 1 }, wrong: {}, redo: {} } } });
  c.importText({ vce: 1, specialist: { done: { d1q1: 1, d2q1: 1 }, wrong: {}, redo: {} } });
  assert.equal(c.el('replace').hidden, true);
});

test('clean() keeps lesson notes with text, drops empty or malformed ones', () => {
  const { clean } = loadCommon();
  assert.deepEqual(clean('specialist', { done: {}, notes: { 3: { t: 'hi', at: 5 }, 4: { t: '  ' }, x: { t: 'a' }, 6: 'str', 7: { t: 'no time' } } }),
    { done: {}, wrong: {}, redo: {}, notes: { 3: { t: 'hi', at: 5 }, 7: { t: 'no time', at: 0 } } });
  assert.deepEqual(clean('specialist', { done: {}, notes: {} }), { done: {}, wrong: {}, redo: {} }, 'no notes: no notes key');
});

test('Import merges notes: a lesson with a note in both keeps the current one and Replace is offered', () => {
  const c = loadCommon({ subj: 'specialist', storage: { [SM]: { done: {}, wrong: {}, redo: {}, notes: { 2: { t: 'mine', at: 1 } } } } });
  c.importText({ vce: 1, specialist: { done: {}, wrong: {}, redo: {}, notes: { 2: { t: 'theirs', at: 2 }, 5: { t: 'new', at: 3 } } } });
  assert.deepEqual(c.saved(SM).notes, { 2: { t: 'mine', at: 1 }, 5: { t: 'new', at: 3 } });
  assert.equal(c.el('replace').hidden, false);
});

test('Import: rubbish is refused and nothing is saved', () => {
  const c = loadCommon({ subj: 'specialist' });
  for (const bad of ['not json', 'null', '42', '{}', '{"vce":1}']) {
    assert.match(c.importText(bad).msg, /not a valid progress file/, bad);
  }
  assert.deepEqual(c.localStorage.store, { [RESTORED_KEY]: RESTORE_AT });
});

// The restore point (RESTORE in common.js): Tian's completed progress, shipped with every build so it comes back
// in any browser that doesn't have it. It may only ever add ticks.
const ticks = o => Object.keys(o.done).length;

test('restore point: an empty browser gets the shipped progress for both subjects, once', () => {
  const c = loadCommon({ restore: true });
  const { RESTORE } = c;
  assert.deepEqual(c.saved(SM).done, RESTORE.specialist.done);
  assert.deepEqual(c.saved(MM).done, RESTORE.methods.done);
  assert.equal(c.saved(MM).v, 2, 'Methods restore is in the current lesson order');
  assert.equal(c.localStorage.getItem(RESTORED_KEY), RESTORE.at);
  assert.ok(ticks(RESTORE.specialist) > 0 && ticks(RESTORE.methods) > 0, 'the restore point holds progress');
});

test('restore point: merges into saved progress without removing or changing anything', () => {
  const mine = { done: { d5q1: 1 }, wrong: { d5q2: 1 }, redo: {}, rate: { 5: 1 }, notes: { 5: { t: 'mine', at: 9 } } };
  const c = loadCommon({ restore: true, storage: { [SM]: mine, [MM]: { done: { d1q1: 1 } } } }); // an old-order Methods save
  const s = c.saved(SM);
  for (const f of ['done', 'wrong', 'rate', 'notes']) for (const k in mine[f]) assert.deepEqual(s[f][k], mine[f][k], `${f} ${k} kept`);
  for (const id in c.RESTORE.specialist.done) assert.equal(s.done[id], 1, id);
  const m = c.saved(MM);
  assert.equal(m.done.d33q1, 1, 'the old Methods tick is remapped, not lost');
  for (const id in c.RESTORE.methods.done) assert.equal(m.done[id], 1, id);
});

test('restore point: a tick removed after the restore stays removed on later visits', () => {
  const c = loadCommon({ restore: true });
  const s = c.loadSubj('specialist'), id = Object.keys(s.done)[0];
  delete s.done[id]; c.saveSubj('specialist', s);
  const again = loadCommon({ restore: true, storage: { ...c.localStorage.store } }); // the next page load
  assert.equal(again.saved(SM).done[id], undefined);
});

test('restore point: a browser that took an older restore point takes the new one too', () => {
  const c = loadCommon({ restore: true, storage: { [RESTORED_KEY]: '2000-01-01', [SM]: { done: { d9q9: 1 }, wrong: {}, redo: {} } } });
  assert.equal(c.saved(SM).done.d9q9, 1);
  assert.ok(ticks(c.saved(SM)) > 1);
  assert.equal(c.localStorage.getItem(RESTORED_KEY), RESTORE_AT);
});

test('restore point: every tick in it is a question on the site today', () => {
  const { RESTORE } = loadCommon();
  for (const subj of SUBJECTS) {
    const ids = new Set(pageData(subj).days.flatMap(d => d.qs.map(q => q.id)));
    for (const f of ['done', 'wrong', 'redo']) for (const id in RESTORE[subj]?.[f] || {}) assert.ok(ids.has(id), `${subj} ${id}`);
  }
});
