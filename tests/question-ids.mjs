#!/usr/bin/env node
// Records every question id ever used, in tests/question-ids/<subject>.txt, one per line.
// Saved ticks are keyed by these ids, so tests/data.test.mjs fails if an id vanishes (ticks orphaned)
// or a retired id comes back (old ticks would attach to a different question).
//
// Usage: python3 src/build.py && node tests/question-ids.mjs
//   Appends ids that are new in specialist.html / methods.html. Never removes a line.
//   To delete a question for good, add " retired" after its id instead of deleting the line.
import fs from 'node:fs';
import path from 'node:path';
import { ROOT, SUBJECTS, pageData } from './helpers.mjs';

export const file = subj => path.join(ROOT, 'tests', 'question-ids', subj + '.txt');
export function readIds(subj) {
  const live = [], retired = [];
  if (!fs.existsSync(file(subj))) return { live, retired };
  for (const line of fs.readFileSync(file(subj), 'utf8').split('\n')) {
    const [id, flag] = line.trim().split(/\s+/);
    if (!id || id.startsWith('#')) continue;
    (flag === 'retired' ? retired : live).push(id);
  }
  return { live, retired };
}

if (process.argv[1] === new URL(import.meta.url).pathname) {
  fs.mkdirSync(path.dirname(file('x')), { recursive: true });
  for (const subj of SUBJECTS) {
    const { live, retired } = readIds(subj), known = new Set([...live, ...retired]);
    const ids = pageData(subj).days.flatMap(d => d.qs.map(q => q.id));
    const back = ids.filter(id => retired.includes(id));
    if (back.length) { console.error(`${subj}: retired ids are back in use: ${back.join(', ')}. Give those questions new ids.`); process.exitCode = 1; continue }
    const add = ids.filter(id => !known.has(id));
    if (!fs.existsSync(file(subj))) fs.writeFileSync(file(subj), `# ${subj} question ids ever used (see tests/question-ids.mjs). Never delete a line; mark it "retired".\n`);
    if (add.length) fs.appendFileSync(file(subj), add.join('\n') + '\n');
    console.log(`${subj}: ${add.length} new ids recorded, ${known.size + add.length} total`);
  }
}
