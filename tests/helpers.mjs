// Shared helpers for the tests in this folder. Node built-ins only, so `node --test tests/` runs anywhere.
import fs from 'node:fs';
import path from 'node:path';
import vm from 'node:vm';
import { fileURLToPath } from 'node:url';

export const ROOT = path.dirname(path.dirname(fileURLToPath(import.meta.url)));
export const read = p => fs.readFileSync(path.join(ROOT, p), 'utf8');
export const SUBJECTS = ['specialist', 'methods', 'specialist34'];

/** DATA from a built page (specialist.html / methods.html): the first <script> holds `const DATA=...`. */
export function pageData(subj) {
  const src = read(subj + '.html').split('<script>')[1].split('</script>')[0];
  return new Function(src + ';return DATA')();
}

/** A fake localStorage backed by a plain object, so tests can look at exactly what was saved. */
export function fakeStorage(init = {}) {
  const store = { ...init };
  return {
    store,
    getItem: k => (k in store ? store[k] : null),
    setItem: (k, v) => { store[k] = String(v) },
    removeItem: k => { delete store[k] },
  };
}

/**
 * Run src/common.js (the progress code every page shares) in a sandbox.
 * Returns its functions plus the fake localStorage. `storage` seeds localStorage (key -> JSON object or string).
 * `subj` is the page's data-subj (what an old single-subject import file is assumed to belong to).
 */
/** The restore point shipped in src/common.js: its `at`, and the key that records it was merged into a browser. */
export const RESTORE_AT = read('src/common.js').match(/const RESTORE=\{at:'([^']+)'/)[1];
export const RESTORED_KEY = 'vce-maths-restored';

export function loadCommon({ storage = {}, subj, restore = false } = {}) {
  // Most tests want an empty browser, so they mark the restore point as already merged; restore:true leaves it to run.
  if (!restore) storage = { [RESTORED_KEY]: RESTORE_AT, ...storage };
  const seed = Object.fromEntries(Object.entries(storage).map(([k, v]) => [k, typeof v === 'string' ? v : JSON.stringify(v)]));
  const localStorage = fakeStorage(seed);
  const els = {};
  const el = id => (els[id] ||= { id, value: '', textContent: '', hidden: true, open: false, handlers: {}, addEventListener(t, f) { this.handlers[t] = f } });
  const ctx = vm.createContext({
    localStorage, window: {}, console, JSON, Object, Array, String, Math, URL, setTimeout,
    document: { body: { dataset: subj ? { subj } : {} }, createElement: () => ({ click() {} }) },
  });
  const api = vm.runInContext(read('src/common.js') +
    '\n;({SUBJECTS,remapMethods,clean,loadSubj,saveSubj,wireBackup,canStore:()=>canStore,RESTORE,applyRestore})', ctx);
  // Objects made inside the sandbox have the sandbox's Object prototype, which deepStrictEqual rejects: copy them out.
  const plain = f => (...a) => { const r = f(...a); return r && typeof r === 'object' ? JSON.parse(JSON.stringify(r)) : r };
  for (const k of ['remapMethods', 'clean', 'loadSubj']) api[k] = plain(api[k]);
  api.RESTORE = JSON.parse(JSON.stringify(api.RESTORE));
  /** Paste `obj` into the Import box and press Load, as a user would. Returns {got, msg}. */
  api.importText = (text, live = {}) => {
    let got = null;
    api.wireBackup(s => el(s.slice(1)), () => live, g => { got = g });
    el('iotext').value = typeof text === 'string' ? text : JSON.stringify(text);
    el('load').handlers.click();
    return { got: got && JSON.parse(JSON.stringify(got)), msg: el('msg').textContent };
  };
  api.saved = key => { const v = localStorage.getItem(key); return v === null ? null : JSON.parse(v) };
  api.localStorage = localStorage;
  api.el = el; // the fake page elements wireBackup uses (#msg, #replace, ...)
  return api;
}
