import json, re, sys
sys.path.insert(0, '.'); sys.path.insert(1, '..')
from plan import P, CH, SEC, QN, EST, refs_for
import importlib, os
WEEKS = {}
for i in range(1, 10):
    if os.path.exists(f'week{i}.py'):
        WEEKS.update(importlib.import_module(f'week{i}').W)
# Mathematica code for every CAS question, with outputs (run_mma.py or ../run_mathics.py -> mma_out.json)
from week3 import PRE
MMA = json.load(open('mma_out.json'))
# Every question carries a permanent id (saved ticks and flags are keyed by it), so moving a question
# to another day keeps its progress. A new question gets a new, never-reused id.
ids = [q.get('id') for v in WEEKS.values() for q in v.get('qs', [])]
assert all(isinstance(i, str) and re.fullmatch(r'd\d+q\d+', i) for i in ids), [i for i in ids if not isinstance(i, str)][:5]
assert len(ids) == len(set(ids)), sorted({i for i in ids if ids.count(i) > 1})
cas = {q['id']: q for v in WEEKS.values() for q in v.get('qs', []) if q['tech'] == 'CAS'}
ex = {f'd{d}e{i+1}': e for d, v in WEEKS.items() for i, e in enumerate(v.get('examples', []))}
from extra import X
import mma as MMA_SRC
from run_mathics import strip_out
xcas = {q['id']: q for les in X for q in les['qs'] if q['tech'] == 'CAS'}
want = set(cas) | set(xcas)
assert want <= set(MMA) <= want | set(ex), ('mma.py keys', set(MMA) - want - set(ex), 'CAS questions with no Mathematica code', want - set(MMA))
code_of = {**MMA_SRC.MMA, **MMA_SRC.MMA_X, **MMA_SRC.MMA_EX}
stale = [k for k in {**code_of, **MMA} if strip_out(MMA.get(k, '')) != code_of.get(k, '').strip()]
assert not stale, f'mma_out.json is behind mma.py for {stale}: run python3 src/run_mathics.py specialist'
for k, code in MMA.items():
    (cas.get(k) or xcas.get(k) or ex[k])['s'] += '<p><b>Mathematica</b></p>' + PRE(code)

MATH = re.compile(r'(\\\[.*?\\\]|\\\(.*?\\\))', re.S)
def safe(s):
    # '<' or '>' inside maths would be parsed as HTML tags: use \lt / \gt; '\$' outside maths shows a stray backslash
    parts = MATH.split(s)
    return ''.join(x.replace('<', '\\lt ').replace('>', '\\gt ') if i % 2 else x.replace('\\$', '$') for i, x in enumerate(parts))

def raw(s):
    s = safe(s)
    assert '`' not in s and '${' not in s, s[:80]
    return 'String.raw`' + s.strip() + '`'

def js(v):
    if isinstance(v, str):
        return raw(v) if ('\\' in v or '<' in v) else json.dumps(v)
    if isinstance(v, list):
        return '[' + ','.join(js(x) for x in v) + ']'
    if isinstance(v, dict):
        return '{' + ','.join(f'{k}:{js(x)}' for k, x in v.items()) + '}'
    return json.dumps(v)

def check_refs(r):
    for part in filter(None, r.split('; ')):
        m = re.fullmatch(r'Ex (\d+[A-Z]) Q([\d, ]+)', part)
        assert m, part
        lab, qs = m.group(1), [int(x) for x in m.group(2).split(', ')]
        assert lab in QN and max(qs) <= QN[lab], part

# quick self-check questions (selfcheck.py) on learn lessons: answers checked with SymPy like extra.py
from selfcheck import SC
from answer_check import check
assert set(SC) == {i for i, p in enumerate(P, 1) if p[0] == 'learn'} and all(len(v) == 3 for v in SC.values())
nsc = 0
for i, cs in SC.items():
    for j, c in enumerate(cs):
        for lhs, rhs in c['chk']:
            check(lhs, rhs, f'self-check {i}.{j + 1}'); nsc += 1
print('self-check questions', sum(map(len, SC.values())), 'answer checks passed', nsc)

days = []
for i, (t, ch, ss, focus) in enumerate(P, 1):
    w = WEEKS.get(i, {})
    refs = w.get('refs', refs_for((t, ch, ss, focus)))
    check_refs(refs)
    qs = []
    for q in w.get('qs', []):
        q = dict(q)
        assert q['kind'] in ('drill', 'worded', 'mc', 'proof', 'ext') and q['tech'] in ('TF', 'CAS')
        qs.append(q)
    days.append(dict(d=i, type=t, ch=ch or 0, secs=ss, focus=focus, est=EST[t], refs=refs,
                     summary=w.get('summary', ''), examples=w.get('examples', []), qs=qs))
    if i in SC: days[-1]['sc'] = [dict(q=c['q'], a=c['a']) for c in SC[i]]


# extra practice lessons (extra.py) come after the 63 planned days; their answers are checked with SymPy
from answer_check import check
nchk = 0
TIMED = {}  # timed test lessons: question minutes must add up to the test length
for j, les in enumerate(X):
    n = 64 + j
    assert les['ch'] in CH, n
    qs = []
    for q in les['qs']:
        q = dict(q)
        assert q['kind'] in ('drill', 'worded', 'mc', 'proof', 'ext') and q['tech'] in ('TF', 'CAS'), q['id']
        assert q['kind'] != 'mc' or len(q['opts']) == 5, q['id']
        for lhs, rhs in q.pop('chk', []):
            check(lhs, rhs, q['id']); nchk += 1
        qs.append(q)
    if 'timed' in les: TIMED[n] = les['timed']
    days.append(dict(d=n, type='extra', ch=les['ch'], secs=[], focus=les['focus'], est=les.get('est', 0), refs='', summary='', examples=[], qs=qs))
ids = [q['id'] for d in days for q in d['qs']]
assert len(ids) == len(set(ids)), sorted({i for i in ids if ids.count(i) > 1})
print('extra lessons', len(X), 'answer checks passed', nchk)

# minute check for days with content
base = {'learn': 20, 'review': 10, 'consol': 15, 'revise': 10, 'exam': 0, 'extra': 10}
def qmin(q): return q.get('min') or (4 * max(1, len(q.get('parts', []))) if q['kind'] == 'drill' else 4 if q['kind'] == 'mc' else 10)
for d in days:
    if d['qs']:
        m = base[d['type']] + sum(qmin(q) for q in d['qs'])
        print('day', d['d'], d['type'], m, 'min', len(d['qs']), 'qs')
        if d['d'] in TIMED:
            assert m - base[d['type']] == TIMED[d['d']], d['d']; continue
        assert 60 <= m <= 120, d['d']
        if d['type'] == 'review':
            kinds = [q['kind'] for q in d['qs']]
            assert 5 <= kinds.count('mc') <= 8 and kinds.count('ext') >= 2

# formula and rules page: each rule links to the first learn lesson that teaches its section
from rules import R
first = {}
for d in days:
    if d['type'] == 'learn':
        for sc in d['secs']: first.setdefault(sc, d['d'])
rules = []
for topic, rs in R:
    for sec, name, tex in rs: assert sec in first, f'rule {name}: no learn lesson teaches {sec}'
    rules.append(dict(t=topic, r=[dict(n=name, f=tex, sec=sec, d=first[sec]) for sec, name, tex in rs]))

notes = [
 "Order follows the book. Revision chapters 5, 10, 13, 19 and 22 get no days of their own: their job is done by the chapter reviews, the consolidation days and Week 9.",
 "Chapter 1 (Reviewing algebra) is packed into one day because it revises Year 10 skills. Kinematics, the book's online Chapter 23, comes last and uses basic differentiation and antidifferentiation from Mathematical Methods.",
 "Minutes: about 4 per routine part, 10 per worded, proof or multi-step problem, plus 20 for a day's concept summary, 10 for a review checklist and about 15 for flagged redos on consolidation days.",
 "Your ticks and flags are saved in this browser only. Use Export progress now and then to keep a backup file.",
]
data = ('const DATA={chapters:' + json.dumps({str(k): v for k, v in CH.items()}) + ',\nsections:' + json.dumps(SEC) +
        ',\nrules:' + js(rules) + ',\nnotes:' + json.dumps(notes) + ',\ndays:[\n' + ',\n'.join(js(d) for d in days) + '\n]};')
out = sys.argv[1] if len(sys.argv) > 1 else 'data.js'
open(out, 'w').write(data + '\n')
print('wrote', out, len(data), 'bytes')
