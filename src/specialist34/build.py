#!/usr/bin/env python3
"""Specialist 3&4 lesson data -> data.js (then python3 src/build.py wraps it in the page).

Lessons follow plan.py. Content for lesson N is W[N] in one of the ch*.py files. Only lessons 1..K that
all have content are written, so a lesson number never shifts and no empty lesson shows up while the
course is being built. Every question carries chk answer checks run through SymPy (a failure stops
the build), and a permanent id d{lesson}q{n}.
Usage: cd src/specialist34 && python3 build.py
"""
import glob, importlib, json, os, re, sys
here = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, here); sys.path.insert(1, os.path.join(here, '..', 'specialist')); sys.path.insert(2, os.path.join(here, '..'))
from plan import P, CH, SEC, EST
from answer_check import check  # shared with Specialist 1&2
from selfcheck import SC
from mma import MMA
from run_mathics import strip_out, block_html

W = {}
for f in sorted(glob.glob(os.path.join(here, 'ch*.py'))):
    m = importlib.import_module(os.path.basename(f)[:-3])
    assert not set(m.W) & set(W), f'{f}: lesson defined twice'
    W.update(m.W)
K = 0
while K + 1 in W: K += 1
assert set(W) == set(range(1, K + 1)), f'lessons {sorted(set(W) - set(range(1, K + 1)))} come after a gap: write lesson {K + 1} first'

MATH = re.compile(r'(\\\[.*?\\\]|\\\(.*?\\\))', re.S)
def safe(s):
    # '<' or '>' inside maths would be read as HTML tags: use \lt / \gt
    return ''.join(x.replace('<', '\\lt ').replace('>', '\\gt ') if i % 2 else x for i, x in enumerate(MATH.split(s)))
def js(v):
    if isinstance(v, str):
        if '\\' in v or '<' in v:
            s = safe(v); assert '`' not in s and '${' not in s, s[:80]
            return 'String.raw`' + s.strip() + '`'
        return json.dumps(v)
    if isinstance(v, list): return '[' + ','.join(js(x) for x in v) + ']'
    if isinstance(v, dict): return '{' + ','.join(f'{k}:{js(x)}' for k, x in v.items()) + '}'
    return json.dumps(v)

base = {'learn': 20, 'review': 10, 'consol': 15, 'revise': 10, 'exam': 0}
def qmin(q): return q.get('min') or (4 * max(1, len(q.get('parts', []))) if q['kind'] == 'drill' else 4 if q['kind'] == 'mc' else 10)

# Mathematica code under every CAS answer: mma.py, with outputs in mma_out.json
OUT = json.load(open(os.path.join(here, 'mma_out.json')))
stale = [k for k in {**MMA, **OUT} if strip_out(OUT.get(k, '')) != MMA.get(k, '').strip()]
assert not stale, f'mma_out.json is behind mma.py for {stale}: run python3 src/run_mathics.py specialist34'
cas = {q['id'] for i in range(1, K + 1) for q in W[i]['qs'] if q['tech'] == 'CAS'}
assert cas == set(OUT), f'CAS questions with no Mathematica code: {cas - set(OUT)}; code for no CAS question: {set(OUT) - cas}'

days, nchk, ids = [], 0, []
for i in range(1, K + 1):
    t, ch, ss, focus = P[i - 1]; w = W[i]
    qs = []
    for j, q in enumerate(w['qs'], 1):
        q = dict(q); where = f"lesson {i} {q['id']}"
        assert re.fullmatch(r'd\d+q\d+', q['id']), where
        assert q['kind'] in ('drill', 'worded', 'mc', 'proof', 'ext') and q['tech'] in ('TF', 'CAS'), where
        assert q['kind'] != 'mc' or len(q['opts']) == 5, where + ': multiple choice needs 5 options'
        assert t != 'learn' or q['sec'] in ss, where + f": section {q['sec']} isn't taught in this lesson"
        chk = q.pop('chk', [])
        assert chk or q['kind'] == 'proof' or q.pop('nochk', False), where + ': every question needs a chk answer check'
        q.pop('nochk', None)
        for lhs, rhs in chk: check(lhs, rhs, where); nchk += 1
        if q['tech'] == 'CAS': q['s'] += block_html(OUT[q['id']])
        qs.append(q); ids.append(q['id'])
    m = base[t] + sum(qmin(q) for q in qs)
    if 'timed' in w: assert m - base[t] == w['timed'], f'lesson {i}: question minutes must add to {w["timed"]}'
    elif qs: assert 60 <= m <= 120, f'lesson {i}: {m} minutes'
    if t == 'review':
        kinds = [q['kind'] for q in qs]
        assert 5 <= kinds.count('mc') <= 8 and kinds.count('ext') >= 2, f'lesson {i}: a review needs 5-8 multiple choice and 2+ extended'
    d = dict(d=i, type=t, ch=ch, secs=ss, focus=focus, est=EST[t], refs='', summary=w.get('summary', ''), examples=w.get('examples', []), qs=qs)
    if t == 'learn':
        assert len(SC.get(i, [])) == 3, f'lesson {i}: a learn lesson needs three self-check questions in selfcheck.py'
        for j, c in enumerate(SC[i]):
            for lhs, rhs in c['chk']: check(lhs, rhs, f'self-check {i}.{j + 1}'); nchk += 1
        d['sc'] = [dict(q=c['q'], a=c['a']) for c in SC[i]]
    days.append(d)
assert len(ids) == len(set(ids)), sorted({i for i in ids if ids.count(i) > 1})

# Formulas page (each rule links to the first learn lesson teaching its section) and Past exams page, from rules.py.
# They only appear once every lesson is written, since a rule can't link to a lesson that isn't there yet.
extra = ''
if K == len(P):
    from rules import R, SHEET, EXAMS
    first = {}
    for d in days:
        if d['type'] == 'learn':
            for sc in d['secs']: first.setdefault(sc, d['d'])
    rules = []
    for topic, rs in R:
        for sec, name, tex in rs: assert sec in first, f'rule {name}: no learn lesson teaches {sec}'
        rules.append(dict(t=topic, r=[dict(n=name, f=tex, sec=sec, d=first[sec]) for sec, name, tex in rs]))
    assert all(int(k) in CH for k in EXAMS['parts']), 'Past exams parts must be chapter numbers'
    assert all(u.startswith('https://vcaa.vic.edu.au/') for u, _, _ in EXAMS['links'])
    extra = ',\nrules:' + js(rules) + ',\nrulesLink:' + json.dumps(SHEET) + ',\nexams:' + json.dumps(EXAMS, ensure_ascii=False)

notes = []  # src/build.py fills these in
data = ('const DATA={chapters:' + json.dumps({str(k): v for k, v in CH.items()}) + ',\nsections:' + json.dumps(SEC) + extra +
        ',\nnotes:' + json.dumps(notes) + ',\ndays:[\n' + ',\n'.join(js(d) for d in days) + '\n]};')
open(os.path.join(here, 'data.js'), 'w', encoding='utf-8').write(data + '\n')
print(f'wrote data.js: {K} of {len(P)} lessons, {len(ids)} questions, {nchk} answer checks passed')
