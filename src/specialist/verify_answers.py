#!/usr/bin/env python3
"""Check the Specialist answers with SymPy and write answer_report.md. Changes no question.

Usage (from src/specialist):  python3 verify_answers.py
Needs: pip install sympy antlr4-python3-runtime==4.11   (the second is SymPy's LaTeX parser)

Every question in week*.py (lessons 1-63) and extra.py (lessons 64+) goes through these checks:
  chk      extra.py questions: rerun each chk item (the same check build.py runs).
  rewrite  "Simplify / Expand / Factorise / Express in partial fractions / Rationalise / Evaluate" parts that
           are a single expression: the boxed answer must equal the expression.
  solve    "Solve" parts that are one equation in x: SymPy solves it over the reals and the boxed solutions
           must be the same set.
  mc       multiple choice: the last value worked out in the solution must be the chosen option. This only
           confirms: no match is not counted as wrong, as the last value is often an intermediate step.
  arith    every chain like 3\\times5=15 or 375\\sqrt7\\approx992 in a solution whose sides are all plain
           numbers: the sides must agree (to the places shown when a side is a rounded decimal).
  mma      CAS questions with Mathematica output in mma_out.json: each boxed number in the answer is looked
           for among the numbers Mathematica printed. Not found is listed as "not confirmed", not as wrong.
A question is "mismatched" if any check fails, "matched" if at least one check passed and none failed,
otherwise "skipped" with the reason no check applied.
"""
import importlib, json, math, os, re, sys, warnings
from collections import Counter, defaultdict
import sympy
from sympy.parsing.latex import parse_latex
from answer_check import chk_ok

warnings.filterwarnings('ignore')
here = os.path.dirname(os.path.abspath(__file__))
os.chdir(here); sys.path.insert(0, here)

# ---------------- questions ----------------
WEEKS = {}
for i in range(1, 10):
    if os.path.exists(f'week{i}.py'):
        WEEKS.update(importlib.import_module(f'week{i}').W)
from extra import X
QS = []  # (lesson, number in lesson, question)
for d in sorted(WEEKS):
    for i, q in enumerate(WEEKS[d].get('qs', []), 1): QS.append((d, i, q))
for j, les in enumerate(X):
    for i, q in enumerate(les['qs'], 1): QS.append((64 + j, i, q))
MMA = json.load(open('mma_out.json'))

# ---------------- LaTeX -> SymPy ----------------
x = sympy.Symbol('x')
TOK = r'(?:\d|[A-Za-z]|\\[A-Za-z]+)'

def braces(s, i):
    """index just past the {...} group starting at s[i] == '{'"""
    d = 0
    for k in range(i, len(s)):
        d += {'{': 1, '}': -1}.get(s[k], 0)
        if d == 0: return k + 1
    raise ValueError('unbalanced')

def boxed(s):
    out, i = [], 0
    while (j := s.find(r'\boxed{', i)) >= 0:
        k = braces(s, j + 6); out.append((j, s[j + 7:k - 1])); i = k
    return out

def clean(s):
    s = re.sub(r'(?<=\d)\\,(?=\d)', '', s)
    s = s.replace(r'\dfrac', r'\frac').replace(r'\tfrac', r'\frac').replace(r'\displaystyle', '')
    s = re.sub(r'\\(left|right|big|Big)\b', '', s).replace(r'\right', '').replace(r'\left', '')
    s = re.sub(r'\\[,;!:]|\\quad|\\qquad|\\ |~', ' ', s)
    s = re.sub(r'(\d) +(?=\d{3}\b)', r'\1', s)  # 32 000 -> 32000
    s = re.sub(r'\\frac\s*(' + TOK + r')\s*(' + TOK + ')', r'\\frac{\1}{\2}', s)  # \frac12, \frac\pi4
    s = re.sub(r'\\frac(\{[^{}]*\})\s*(' + TOK + ')', r'\\frac\1{\2}', s)  # \frac{a}b
    s = re.sub(r'\\sqrt\s*(\d+|[A-Za-z])', r'\\sqrt{\1}', s)
    s = s.replace(r'\times', r'\cdot')
    return s.strip().rstrip('.,;')

def tex(s, imag=False):
    """SymPy value of a LaTeX expression, or None when it isn't plain maths. imag: read i as the imaginary unit."""
    if re.search(r'\\(text|mathrm|operatorname|circ|%|begin|in|cup|cap|to|mid|pm|mp|infty|sum|int|lim|overline|vec|hat|bar|binom|ldots|dots|cdots)\b|[%$|;!]|\^\\circ|\\{|_', s):
        return None
    try:
        e = parse_latex(clean(s))
    except Exception:
        return None
    if isinstance(e, sympy.Expr):
        consts = {'pi': sympy.pi, 'e': sympy.E}
        if imag: consts['i'] = sympy.I
        return e.subs({f: consts[f.name] for f in e.free_symbols if f.name in consts})
    return None

def num(e):
    try:
        v = complex(sympy.N(e, 30))
        return v.real if abs(v.imag) < 1e-12 else None
    except Exception:
        return None

def dp(s):
    """decimal places shown: the most places of any decimal in s (None if s has no decimals)"""
    ds = [len(m) for m in re.findall(r'\d\.(\d+)', clean(s))]
    return max(ds) if ds else None

def close(a, b, places=None):
    if places is not None: return abs(a - b) <= 0.5001 * 10 ** -places + 1e-12
    return abs(a - b) <= 1e-9 * max(1, abs(a), abs(b))

def same(e1, e2):
    if e1 is None or e2 is None: return None
    try:
        d = sympy.simplify(e1 - e2)
        if d == 0: return True
        fs = sorted(d.free_symbols, key=str)
        if not fs: v = num(d); return None if v is None else close(v, 0)
        # random numeric points, as a second opinion when simplify can't decide
        import random
        rnd = random.Random(1)
        for _ in range(4):
            pt = {f: sympy.Rational(rnd.randint(7, 97), rnd.randint(3, 13)) for f in fs}
            v1, v2 = num(e1.subs(pt)), num(e2.subs(pt))
            if v1 is None or v2 is None: return None
            if not close(v1, v2): return False
        return True
    except Exception:
        return None

# ---------------- checks ----------------
MATH = re.compile(r'\\\((.*?)\\\)|\\\[(.*?)\\\]', re.S)
def maths(s): return [a or b for a, b in MATH.findall(s)]
def plain(s): return re.sub(r'<[^>]+>', '', s)

def check_chk(q, out):
    for lhs, rhs in q.get('chk', []):
        try:
            ok, L = chk_ok(lhs, rhs)
        except Exception as e:
            out.append(('chk', 'error', f'{lhs} could not be evaluated ({type(e).__name__})', rhs, '')); continue
        out.append(('chk', 'ok' if ok else 'bad', lhs, rhs, str(L)))

def part_answers(q):
    """boxed answers grouped by part: split the solution on part labels a, b, c..."""
    s, parts = q['s'], q.get('parts') or []
    if len(parts) <= 1: return [[b for _, b in boxed(s)]]
    labels = 'abcdefgh'[:len(parts)]
    marks = []
    for L in labels:
        m = re.search(r'<p>\s*' + L + r'\b|\\text\{' + L + r'\}\\quad|\\text\{\(' + L + r'\)\}', s)
        marks.append(m.start() if m else None)
    bx = boxed(s)
    if all(m is not None for m in marks) and marks == sorted(marks):
        ends = marks[1:] + [len(s)]
        return [[b for j, b in bx if a <= j < e] for a, e in zip(marks, ends)]
    if len(bx) == len(parts): return [[b] for _, b in bx]
    return None

REWRITE = re.compile(r'\b(simplify|expand|factori[sz]e|partial fraction|rationalise|evaluate|express)', re.I)
def check_rewrite(q, out):
    stem = plain(q['q'])
    if not REWRITE.search(stem) or q['kind'] not in ('drill',): return
    parts = q.get('parts') or ([m for m in maths(q['q'])][-1:] and [q['q']])
    ans = part_answers(q)
    if ans is None or len(ans) != len(parts): return
    for p, bs in zip(parts, ans):
        ms = maths(p)
        if len(ms) != 1 or plain(MATH.sub('', p)).strip(' .,') or len(bs) != 1: continue
        src = ms[0]
        if '=' in src or '\\equiv' in src or "'" in src or q['sec'].startswith('7'): continue  # Boolean algebra isn't ordinary algebra
        imag = q['sec'].startswith('18')
        e = tex(src, imag)
        b = bs[0].split('=')[-1] if bs[0].count('=') == 1 and bs[0].strip().startswith('x') is False else bs[0]
        if '\\approx' in b: b = b.split('\\approx')[0]
        a = tex(b, imag)
        if e is None or a is None: continue
        r = same(e, a)
        if r is None: continue
        out.append(('rewrite', 'ok' if r else 'bad', src, bs[0], str(sympy.simplify(e))))

def roots_of(b):
    """the solution set in a boxed answer like x=1,\\ 2 or x=\\pm2 or x=\\tfrac14\\text{ or }9"""
    b = re.sub(r'\\text\{\s*(or|and)\s*\}', ',', b)
    if '\\text' in b or not re.match(r'\s*x\s*=', b): return None
    b = re.sub(r'^\s*x\s*=', '', b)
    vals = []
    for piece in re.split(r',|\\quad', b):
        piece = re.sub(r'^\s*x\s*=', '', piece).strip()
        if not piece: continue
        if piece.startswith('\\pm'):
            v = tex(piece[3:]);
            if v is None: return None
            vals += [v, -v]; continue
        if '\\pm' in piece:
            a, c = piece.split('\\pm', 1)
            m = re.fullmatch(r'\\frac\{(.*)\}\{(.*)\}', clean(piece))
            if m and '\\pm' in m.group(1):
                n1, n2 = m.group(1).split('\\pm', 1)
                A, B, D = tex(n1 or '0'), tex(n2), tex(m.group(2))
                if None in (A, B, D): return None
                vals += [(A + B) / D, (A - B) / D]; continue
            A, B = tex(a or '0'), tex(c)
            if A is None or B is None: return None
            vals += [A + B, A - B]; continue
        v = tex(piece)
        if v is None: return None
        vals.append(v)
    return vals

def check_solve(q, out):
    stem = plain(q['q'])
    if not re.search(r'\bsolve\b', stem, re.I) or q['kind'] != 'drill': return
    parts = q.get('parts') or [q['q']]
    ans = part_answers(q)
    if ans is None or len(ans) != len(parts): return
    for p, bs in zip(parts, ans):
        ms = maths(p)
        if q.get('parts'): pass
        else: ms = ms[-1:]
        if len(ms) != 1 or ms[0].count('=') != 1 or len(bs) != 1: continue
        lhs, rhs = ms[0].split('=')
        L, R = tex(lhs), tex(rhs)
        if L is None or R is None: continue
        f = L - R
        if f.free_symbols != {sympy.Symbol('x')}: continue
        got = roots_of(bs[0])
        if got is None: continue
        xr = sympy.Symbol('x', real=True)
        try:
            sol = sympy.solveset(f.subs(sympy.Symbol('x'), xr), xr, sympy.S.Reals)
        except Exception:
            continue
        if not isinstance(sol, sympy.FiniteSet): continue
        want = sorted(num(v) for v in sol)
        have = sorted(num(v) for v in got)
        if None in want or None in have: continue
        ok = len(want) == len(set(round(h, 9) for h in have)) and all(close(a, b) for a, b in zip(want, sorted(set(round(h, 9) for h in have))))
        out.append(('solve', 'ok' if ok else 'bad', ms[0], bs[0], 'x = ' + ', '.join(sympy.latex(v) for v in sol)))

def check_mc(q, out):
    if q['kind'] != 'mc': return
    bx = boxed(q['s'])
    if not bx: return
    m = re.search(r'\\text\{([A-E])\}', bx[-1][1])
    if not m: return
    letter = m.group(1)
    opts = [tex(o) for o in (maths(o)[0] if len(maths(o)) == 1 and not plain(MATH.sub('', o)).strip() else '\\text{}' for o in q['opts'])]
    if sum(o is not None for o in opts) < 3: return
    # last value worked out before the letter: the right-hand end of the last chain in the solution
    body = q['s'][:bx[-1][0]]
    cand = None
    for mm in reversed(maths(body)):
        lines = [l for l in re.split(r'\\\\', mm.replace('\\begin{aligned}', '').replace('\\end{aligned}', '')) if l.strip()]
        for l in reversed(lines):
            l = re.sub(r'&&.*', '', l).replace('&', '')
            l = re.sub(r'\\boxed\{(.*)\}', r'\1', l)
            if '=' not in l and '\\approx' not in l: continue
            cand = re.split(r'=|\\approx', l)[-1]; break
        if cand: break
    if not cand: return
    v = tex(cand)
    if v is None: return
    hits = [i for i, o in enumerate(opts) if o is not None and same(o, v)]
    k = 'ABCDE'.index(letter)
    # Only a confirmation: the last worked value is often an intermediate step (a variance before the sd, a root
    # before counting roots), so a value matching another option is not evidence of a wrong letter.
    if k in hits: out.append(('mc', 'ok', q['q'], letter, cand))

def unwrap(s, cmd):
    """replace every \\cmd{X} by X"""
    while (j := s.find('\\' + cmd + '{')) >= 0:
        k = braces(s, j + len(cmd) + 1); s = s[:j] + s[j + len(cmd) + 2:k - 1] + s[k:]
    return s

def split_top(s, seps):
    """split s at the separators (a regex), but only outside braces and brackets"""
    out, d, last, i = [], 0, 0, 0
    sep = re.compile(seps)
    while i < len(s):
        c = s[i]
        if c in '{([': d += 1
        elif c in '})]': d -= 1
        elif d == 0 and (m := sep.match(s, i)) and m.end() > i:
            out.append(s[last:i]); out.append(m.group()); i = last = m.end(); continue
        i += 1
    out.append(s[last:])
    return out

def text_to_sep(s):
    """turn every top-level \\text{...} into a separator"""
    while (j := s.find('\\text{')) >= 0:
        k = braces(s, j + 5); s = s[:j] + ' ;; ' + s[k:]
    return s

def check_arith(q, out):
    imag = q['sec'].startswith('18')
    for mm in maths(q['s']) + maths(q['q']):
        mm = re.sub(r'(?<=\d)\\,(?=\d)', '', mm)  # 87\,500 is one number
        mm = unwrap(mm.replace('\\begin{aligned}', '').replace('\\end{aligned}', ''), 'boxed')
        last = ''
        for line in split_top(mm, r'\\\\')[::2]:
            line = re.sub(r'&&.*', '', line)
            if re.match(r'\s*&\s*(=|\\approx)', line): line = last + line  # "&=60" continues the row above
            line = text_to_sep(line.replace('&', ''))
            last = split_top(line, r'=|\\approx')[-1]
            for seg in split_top(line, r';;|\\quad|\\qquad|,\\ |\\Rightarrow|\\implies|\\iff|;|,'):
                if '=' not in seg and '\\approx' not in seg: continue
                seg = seg.split(':')[-1]  # "x=1:\ 5-1=4" -> "5-1=4"
                sides = split_top(seg, r'=|\\approx')
                vals, txt, rels = [], [], []
                for i, p in enumerate(sides):
                    if i % 2: rels.append(p); continue
                    p = p.strip()
                    letters = re.sub(r'\\(frac|dfrac|tfrac|sqrt|cdot|times|pi|left|right)', '', p)
                    if imag: letters = letters.replace('i', '')
                    if not p or not re.search(r'\d', p) or re.search(r'[a-zA-Z]', letters):
                        vals.append(None); txt.append(p); continue
                    e = tex(p, imag)
                    vals.append(num(e) if e is not None and not e.free_symbols else None); txt.append(p)
                for i, rel in enumerate(rels):
                    a, b = vals[i], vals[i + 1]
                    if a is None or b is None: continue
                    pa, pb = dp(txt[i]), dp(txt[i + 1])
                    if rel == '=':
                        ok = close(a, b) or (pb is not None and close(a, b, pb)) or (pa is not None and close(a, b, pa))
                    else:  # \approx: to the places shown, or to 3 significant figures
                        ok = (pb is not None and close(a, b, pb)) or (pa is not None and close(a, b, pa)) or abs(a - b) <= 0.5001 or abs(a - b) <= 0.0051 * abs(b)
                    out.append(('arith', 'ok' if ok else 'bad', f'{txt[i]} {rel.strip()} {txt[i+1]}', txt[i + 1], f'{a:.10g}'))

NUMS = re.compile(r'-?\d+(?:\.\d+)?(?:\*\^-?\d+)?(?:/\d+)?')
def check_mma(qid, q, out):
    code = MMA.get(qid)
    if not code: return
    got = []
    for o in re.findall(r'\(\* = (.*?) \*\)', code):
        for t in NUMS.findall(o):
            try: got.append(float(sympy.Rational(t)) if '.' not in t and '*^' not in t else float(t.replace('*^', 'e')))
            except Exception: pass
    if not got: return
    for _, b in boxed(q['s']):
        # only answers that are a single number (units and $ allowed), or the number after \\approx
        for piece in split_top(text_to_sep(re.sub(r'(?<=\d)\\,(?=\d)', '', b)), r';;|,|\\quad'):
            if piece in (';;', ',', '\\quad'): continue
            piece = piece.split('\\approx')[-1].split('=')[-1]
            t = re.sub(r'\\\$|\$|\\[,!; ]|\s|\{|\}', '', piece)
            if not re.fullmatch(r'-?\d+(\.\d+)?', t): continue
            v = abs(float(t)); places = len(t.split('.')[1]) if '.' in t else None
            if v < 2 and places is None: continue  # small whole numbers prove nothing
            hit = any(close(v, abs(g), places) or (places is None and (abs(v - abs(g)) <= 0.5001 or v == math.ceil(abs(g)))) for g in got)  # whole-number answers may round up
            out.append(('mma', 'ok' if hit else 'unconfirmed', b, t, ''))

def skip_reason(q):
    if q['kind'] == 'proof': return 'proof'
    if '<svg' in q['q'] or '<svg' in q['s']: return 'graph or diagram'
    bx = [b for _, b in boxed(q['s'])]
    if not bx: return 'no boxed answer'
    if all(re.search(r'\\text\{[A-Za-z ]{4,}', b) for b in bx): return 'answer in words'
    if q['kind'] == 'mc': return 'multiple choice: worked value not readable'
    return 'no machine-checkable form'

# ---------------- run ----------------
def main():
    stat, rows, unconf, reasons, kinds = Counter(), [], [], Counter(), Counter()
    for lesson, n, q in QS:
        out = []
        for f in (check_chk, check_rewrite, check_solve, check_mc, check_arith):
            try: f(q, out)
            except Exception: pass
        try: check_mma(q['id'], q, out)
        except Exception: pass
        for c in out: kinds[c[0], c[1]] += 1
        bad = [c for c in out if c[1] in ('bad', 'error')]
        good = [c for c in out if c[1] == 'ok']
        if bad: stat['mismatched'] += 1; rows.append((lesson, n, q, bad))
        elif good: stat['matched'] += 1
        else:
            r = skip_reason(q); stat['skipped'] += 1; reasons[r] += 1
        unconf += [(lesson, n, q, c) for c in out if c[1] == 'unconfirmed']
    stat['checked'] = stat['matched'] + stat['mismatched']
    print(f"questions {len(QS)}: checked {stat['checked']}, matched {stat['matched']}, mismatched {stat['mismatched']}, skipped {stat['skipped']}")
    for r, c in reasons.most_common(): print(f'  skipped, {r}: {c}')
    print('checks run:', ', '.join(f'{k} {s} {c}' for (k, s), c in sorted(kinds.items())))
    write_report(stat, reasons, kinds, rows, unconf)
    print('wrote answer_report.md')

def esc(s): return s.replace('|', '\\|').replace('\n', ' ')
def write_report(stat, reasons, kinds, rows, unconf):
    L = ['# Specialist answer check', '',
         'Written by `python3 verify_answers.py` (in `src/specialist`). It recomputes answers with SymPy and changes no question.', '',
         f"{len(QS)} questions: **{stat['checked']} checked** ({stat['matched']} matched, {stat['mismatched']} mismatched), {stat['skipped']} skipped.", '',
         '| Skipped because | Questions |', '|---|---|'] + [f'| {r} | {c} |' for r, c in reasons.most_common()] + ['',
         '| Check | Passed | Failed | Not confirmed |', '|---|---|---|---|']
    for k in ('chk', 'rewrite', 'solve', 'mc', 'arith', 'mma'):
        L.append(f"| {k} | {kinds[k, 'ok']} | {kinds[k, 'bad'] + kinds[k, 'error']} | {kinds[k, 'unconfirmed']} |")
    L += ['', 'See the top of `verify_answers.py` for what each check does.', '', '## Mismatches', '']
    if not rows: L.append('None.')
    for lesson, n, q, bad in rows:
        L += [f"### Lesson {lesson} Q{n} (`{q['id']}`, {q['sec']}, {q['kind']})", '', '> ' + esc(plain(q['q']))[:400], '']
        L += ['| Check | What was checked | Site\'s answer | Recomputed |', '|---|---|---|---|']
        for k, st, what, site, got in bad:
            L.append(f'| {k} | `{esc(what)[:160]}` | `{esc(site)[:120]}` | `{esc(got)[:120]}` |')
        L.append('')
    L += ['## Not confirmed by the Mathematica output', '',
          'A boxed number in a CAS answer that doesn\'t appear among the numbers Mathematica printed for that question. Often fine (the number comes from a later hand step), but worth a glance.', '']
    if not unconf: L.append('None.')
    else:
        L += ['| Question | Boxed answer | Number |', '|---|---|---|']
        L += [f"| Lesson {l} Q{n} (`{q['id']}`) | `{esc(c[2])[:120]}` | {c[3]} |" for l, n, q, c in unconf]
    open('answer_report.md', 'w').write('\n'.join(L) + '\n')

if __name__ == '__main__':
    main()
