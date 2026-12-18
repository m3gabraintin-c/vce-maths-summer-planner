// Build src/methods/data.js: load the day data, run every Mathematica block and answer check
// through wolframscript, then write the data file that ../build.py puts into methods.html.
// Usage: node src/build.js [--no-wl]   (--no-wl skips Wolfram, for a quick syntax check)
const fs = require('fs'), vm = require('vm'), path = require('path'), cp = require('child_process');
const dir = __dirname, root = path.join(dir, '..');
const noWL = process.argv.includes('--no-wl');

const blocks = [];
const DATA = { days: [] };
const ctx = {
  DATA,
  MM: code => '@@MM' + (blocks.push(code.trim()) - 1) + '@@',
  D: o => DATA.days.push(o),
};
vm.createContext(ctx);
const files = ['meta.js', ...fs.readdirSync(dir).filter(f => /^d\d+.*\.js$/.test(f)).sort()];
for (const f of files) vm.runInContext(fs.readFileSync(path.join(dir, f), 'utf8'), ctx, { filename: f });

// structural checks
const errs = [], seenIds = new Set();
DATA.days.sort((a, b) => a.d - b.d);
DATA.days.forEach((d, i) => {
  if (d.d !== i + 1) errs.push('day order: expected ' + (i + 1) + ' got ' + d.d);
  if (!['learn', 'review', 'consol', 'revise', 'exam'].includes(d.type)) errs.push('day ' + d.d + ' type');
  if ((d.type === 'learn' || d.type === 'review') && !DATA.chapters[d.ch]) errs.push('day ' + d.d + ' ch');
  if (d.type === 'learn') d.secs.forEach(s => DATA.sections[s] || errs.push('day ' + d.d + ' sec ' + s));
  d.examples = d.examples || []; d.refs = d.refs || ''; d.est = d.est || 100; d.secs = d.secs || [];
  d.qs.forEach((q, j) => {
    const w = 'day ' + d.d + ' q' + (j + 1);
    if (!q.sec || !q.kind || !q.tech || !q.q || !q.s) errs.push(w + ' missing field');
    if (q.kind === 'mc' && (!q.opts || q.opts.length !== 5)) errs.push(w + ' mc needs 5 opts');
    if (!['drill', 'worded', 'mc', 'proof', 'ext'].includes(q.kind)) errs.push(w + ' kind');
    // permanent id: saved ticks are keyed by it, so a question keeps its tick when it moves lesson.
    // A new question needs an id never used before (never reuse a deleted question's id).
    if (!/^d\d+q\d+$/.test(q.id || '')) errs.push(w + ' needs an id like "d40q13"');
    else if (seenIds.has(q.id)) errs.push(w + ' duplicate id ' + q.id); else seenIds.add(q.id);
  });
});
const counts = DATA.days.map(d => d.qs.length);
console.log('days', DATA.days.length, 'questions', counts.reduce((a, b) => a + b, 0), 'examples', DATA.days.reduce((a, d) => a + d.examples.length, 0), 'mm blocks', blocks.length);

// collect answer checks: chk:[lhs,rhs] or [[lhs,rhs],...] on questions and examples
const chks = [];
DATA.days.forEach(d => [...d.examples.map((e, j) => [e, 'ex' + (j + 1)]), ...d.qs.map((q, j) => [q, 'q' + (j + 1)])].forEach(([o, w]) => {
  if (!o.chk) return;
  const list = Array.isArray(o.chk[0]) ? o.chk : [o.chk];
  list.forEach(c => chks.push({ where: 'day ' + d.d + ' ' + w, id: o.id, lhs: c[0], rhs: c[1] }));
  delete o.chk;
}));

// --dump-chk FILE: write the checks as JSON and stop (sympy_check.py runs them without Wolfram)
const dumpAt = process.argv.indexOf('--dump-chk');
if (dumpAt > 0) { fs.writeFileSync(process.argv[dumpAt + 1], JSON.stringify(chks, null, 0)); console.log('wrote', chks.length, 'checks'); process.exit(errs.length ? 1 : 0) }

const wlstr = s => '"' + s.replace(/\\/g, '\\\\').replace(/"/g, '\\"') + '"';
let outs = {};
if (!noWL && (blocks.length || chks.length)) {
  let wl = '$HistoryLength=0;\nSetOptions[$Output,PageWidth->Infinity];\n';
  blocks.forEach((b, i) => {
    wl += 'ClearAll["Global`*"];\n';
    b.split('\n').forEach((line, j) => {
      if (!line.trim() || /^\(\*/.test(line.trim())) return;
      wl += 'Block[{zzR},zzR=ToExpression[' + wlstr(line) + '];If[zzR=!=Null,Print["@@O ' + i + ' ' + j + ' ",ToString[zzR,InputForm]]]];\n';
    });
  });
  chks.forEach((c, i) => {
    const dec = [...c.rhs.matchAll(/\d\.(\d+)/g)].map(m => m[1].length);
    const tol = dec.length ? 0.5001 * Math.pow(10, -Math.min(...dec)) : 1e-6;
    wl += 'ClearAll["Global`*"];Block[{zzL,zzR,zzOk},zzL=ToExpression[' + wlstr(c.lhs) + '];zzR=ToExpression[' + wlstr(c.rhs) + '];' +
      'zzOk=TrueQ[Quiet[FullSimplify[zzL==zzR]]]||TrueQ[Quiet[Max[Abs[Flatten[{N[zzL-zzR,20]}]]]<=' + tol + ']];Print["@@C ' + i + ' ",zzOk," ",ToString[zzL,InputForm]]];\n';
  });
  fs.writeFileSync(path.join(dir, '.run.wl'), wl);
  const res = cp.spawnSync('wolframscript', ['-file', path.join(dir, '.run.wl')], { encoding: 'utf8', maxBuffer: 1 << 28 });
  const lines = (res.stdout || '').split('\n');
  let bad = 0, seen = 0;
  for (const l of lines) {
    let m;
    if ((m = l.match(/^@@O (\d+) (\d+) (.*)$/))) outs[m[1] + ' ' + m[2]] = m[3];
    else if ((m = l.match(/^@@C (\d+) (\w+) (.*)$/))) { seen++; if (m[2] !== 'True') { bad++; console.log('CHECK FAILED', chks[+m[1]].where, chks[+m[1]].lhs, '=>', m[3], 'expected', chks[+m[1]].rhs) } }
    else if (l.trim()) console.log('WL:', l.slice(0, 300));
  }
  console.log('checks', chks.length, 'ran', seen, 'failed', bad, 'mm outputs', Object.keys(outs).length);
  if (res.stderr) console.log(res.stderr.slice(0, 2000));
}

const esc = s => s.replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;');
const mmHTML = i => {
  const body = blocks[i].split('\n').map((line, j) => esc(line) + (outs[i + ' ' + j] !== undefined ? '\n(* = ' + esc(outs[i + ' ' + j]) + ' *)' : '')).join('\n');
  return '<p><b>Mathematica</b></p><pre style="background:var(--chip);padding:10px 12px;border-radius:8px;overflow-x:auto;font-size:15px;line-height:1.45">' + body + '</pre>';
};
let json = JSON.stringify({ chapters: DATA.chapters, sections: DATA.sections, notes: DATA.notes, days: DATA.days });
json = json.replace(/@@MM(\d+)@@/g, (_, i) => JSON.stringify(mmHTML(+i)).slice(1, -1)).replace(/<\//g, '<\\/');
if (errs.length) console.log('STRUCTURE ERRORS\n' + errs.join('\n'));
const data = 'const DATA=' + json + ';\n';
fs.writeFileSync(path.join(dir, 'data.js'), data);
console.log('wrote src/methods/data.js', (data.length / 1024).toFixed(0) + ' KB');
