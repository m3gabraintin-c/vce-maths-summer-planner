import json, re, sys
sys.path.insert(0, '.')
from plan import P, CH, SEC, QN, EST, refs_for
import importlib, os
WEEKS = {}
for i in range(1, 10):
    if os.path.exists(f'week{i}.py'):
        WEEKS.update(importlib.import_module(f'week{i}').W)
# Mathematica code for every CAS question, with outputs from a real run (run_mma.py -> mma_out.json)
from week3 import PRE
MMA = json.load(open('mma_out.json'))
# Every question carries a permanent id (saved ticks and flags are keyed by it), so moving a question
# to another day keeps its progress. A new question gets a new, never-reused id.
ids = [q.get('id') for v in WEEKS.values() for q in v.get('qs', [])]
assert all(isinstance(i, str) and re.fullmatch(r'd\d+q\d+', i) for i in ids), [i for i in ids if not isinstance(i, str)][:5]
assert len(ids) == len(set(ids)), sorted({i for i in ids if ids.count(i) > 1})
cas = {q['id']: q for v in WEEKS.values() for q in v.get('qs', []) if q['tech'] == 'CAS'}
ex = {f'd{d}e{i+1}': e for d, v in WEEKS.items() for i, e in enumerate(v.get('examples', []))}
assert set(cas) | set(ex) >= set(MMA) and set(cas) <= set(MMA), (set(MMA) - set(cas) - set(ex), set(cas) - set(MMA))
for k, code in MMA.items():
    (cas.get(k) or ex[k])['s'] += '<p><b>Mathematica</b></p>' + PRE(code)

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

# extra practice lessons (extra.py) come after the 63 planned days; their answers are checked with SymPy
from extra import X
import sympy
SYM = {k: sympy.Symbol(k, positive=True) for k in 'x y a b c h k n r t u v'.split()}
SYM.update({'m': sympy.Symbol('m', real=True)}, **{k: sympy.Symbol(k) for k in 'p q s w'.split()})
NS = dict(vars(sympy)); NS.update(SYM)
def check(lhs, rhs, where):
    L = eval(lhs, NS)
    if re.fullmatch(r'-?\d+\.\d+', rhs.strip()):  # decimal answer: match to the places shown
        dp = len(rhs.strip().split('.')[1]); ok = abs(float(L) - float(rhs)) <= 0.5001 * 10 ** -dp
    else:
        R = eval(rhs, NS)
        B = (bool, sympy.logic.boolalg.BooleanAtom)
        if isinstance(L, B) or isinstance(R, B): ok = bool(L) == bool(R)
        elif isinstance(L, sympy.MatrixBase): ok = (L - R).applyfunc(sympy.simplify).is_zero_matrix
        elif isinstance(L, (list, tuple, set)): ok = sorted(map(sympy.sympify, L), key=str) == sorted(map(sympy.sympify, R), key=str)
        elif isinstance(L, sympy.logic.boolalg.Boolean) and not isinstance(L, sympy.Expr):
            ok = L == R or sympy.simplify(sympy.Equivalent(L, R)) == True
        else: ok = sympy.simplify(sympy.sympify(L) - sympy.sympify(R)) == 0
    assert ok, f'answer check failed at {where}: {lhs} = {L}, expected {rhs}'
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

notes = [
 "Order follows the book. Revision chapters 5, 10, 13, 19 and 22 get no days of their own: their job is done by the chapter reviews, the consolidation days and Week 9.",
 "Chapter 1 (Reviewing algebra) is packed into one day because it revises Year 10 skills. Kinematics, the book's online Chapter 23, comes last and uses basic differentiation and antidifferentiation from Mathematical Methods.",
 "Minutes: about 4 per routine part, 10 per worded, proof or multi-step problem, plus 20 for a day's concept summary, 10 for a review checklist and about 15 for flagged redos on consolidation days.",
 "Your ticks and flags are saved in this browser only. Use Export progress now and then to keep a backup file.",
]
data = ('const DATA={chapters:' + json.dumps({str(k): v for k, v in CH.items()}) + ',\nsections:' + json.dumps(SEC) +
        ',\nnotes:' + json.dumps(notes) + ',\ndays:[\n' + ',\n'.join(js(d) for d in days) + '\n]};')
out = sys.argv[1] if len(sys.argv) > 1 else 'data.js'
open(out, 'w').write(data + '\n')
print('wrote', out, len(data), 'bytes')
