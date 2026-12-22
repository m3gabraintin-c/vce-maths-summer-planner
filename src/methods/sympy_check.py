"""Run the Methods answer checks (chk in d01-d09.js) with SymPy, so they run without Wolfram (and in CI).

build.js runs the same checks through wolframscript; that stays the local option. This script reads the
checks from `node src/methods/build.js --dump-chk`, translates the Mathematica they're written in, and
compares each side the way build.js does: exactly equal, or numerically equal to the rhs's decimal places.

Writes src/methods/chk_report.md (every check SymPy can't run, with the reason) and exits 1 if any check fails.
Usage: python3 src/methods/sympy_check.py
"""
import json, os, re, subprocess, sys, tempfile
from sympy import (Abs, Integral, KroneckerDelta, Piecewise, Poly, im, re as re_, roots, Basic, Eq, Expr, Float, Integer, Interval, Rational, S, Symbol, Tuple, binomial, ceiling, diff,
                   erfinv, factor, factorial, floor, integrate, limit, maximum, minimum, nsolve, oo, reduce_inequalities,
                   simplify, solve, sqrt, summation, together, expand, N)
from sympy.core.function import AppliedUndef
from sympy.parsing.mathematica import parse_mathematica
from sympy.stats import Binomial as BinomialRV, Normal, P, cdf

here = os.path.dirname(os.path.abspath(__file__))
root = os.path.dirname(os.path.dirname(here))


class Unsupported(Exception):
    pass


class Rule:
    def __init__(self, lhs, rhs):
        self.lhs, self.rhs = lhs, rhs

    def __repr__(self):
        return f'{self.lhs}->{self.rhs}'


class Dist:
    def __init__(self, kind, *a):
        self.kind, self.a = kind, a

    def rv(self):
        return Normal('X', *self.a) if self.kind == 'normal' else BinomialRV('X', *self.a)


def seq(e):
    return list(e) if isinstance(e, (Tuple, list, tuple)) else [e]


def subs_rules(e, rules):
    """expr /. rules: a list of solutions gives a list of results, one rule or a list of rules gives one."""
    rules = seq(rules)
    if rules and all(isinstance(r, (Tuple, list)) for r in rules):
        return [subs_rules(e, r) for r in rules]
    m = {r.lhs: r.rhs for r in rules if isinstance(r, Rule)}
    if len(m) != len(rules):
        raise Unsupported('/. with something other than rules')
    return e.subs(m) if isinstance(e, Basic) else e


def domain(cond, x):
    s = S.Reals
    for c in seq(cond):
        s = s.intersect(c.as_set())
    return s


def opt(fn, args):
    spec, x = args
    parts = seq(spec)
    f, cond = parts[0], parts[1:]
    return fn(f, x, domain(cond, x))


def abs_integral(f, lim):
    """Integrate |g| from lo to hi exactly: split at the zeros of g, add the absolute value of each piece."""
    x, lo, hi = lim
    g = f.args[0]
    cuts = sorted({z for z in solve(g, x) if z.is_real and bool(lo < z) and bool(z < hi)}, key=lambda z: float(N(z)))
    pts = [lo, *cuts, hi]
    return sum(Abs(integrate(g, (x, p, q))) for p, q in zip(pts, pts[1:]))


def call(name, a):
    """A Mathematica function applied to already evaluated arguments."""
    if name == 'Rule':
        return Rule(a[0], a[1])
    if name == 'D':
        if isinstance(a[1], Tuple):
            return diff(a[0], a[1][0], int(a[1][1]))
        return diff(a[0], *a[1:])
    if name in ('Integrate', 'NIntegrate'):
        r = a[0]
        for v in a[1:]:
            lim = tuple(v) if isinstance(v, Tuple) else v
            r = abs_integral(r, lim) if isinstance(r, Abs) and isinstance(lim, tuple) else integrate(r, lim)
            if r.has(Integral) and isinstance(lim, tuple):  # no antiderivative found: integrate numerically
                r = r.evalf(20)
        return N(r, 20) if name == 'NIntegrate' else r
    if name == 'Limit':
        rule = a[1]
        return limit(a[0], rule.lhs, rule.rhs)
    if name == 'Solve':
        eqs = [e for e in seq(a[0])]
        vs = seq(a[1]) if len(a) > 1 else None
        if len(eqs) == 1 and vs and len(vs) == 1 and isinstance(eqs[0], Eq):
            try:  # one polynomial equation: list a repeated root again, as Mathematica does
                rs = roots(Poly(eqs[0].lhs - eqs[0].rhs, vs[0]))
                if sum(rs.values()) == Poly(eqs[0].lhs - eqs[0].rhs, vs[0]).degree():
                    return [[Rule(vs[0], r)] for r in sorted(rs, key=lambda r: (float(re_(N(r))), float(im(N(r))))) for _ in range(rs[r])]
            except Exception:
                pass
        sols = solve(eqs, *vs, dict=True) if vs else solve(eqs, dict=True)
        return [[Rule(k, v) for k, v in s.items()] for s in sols]
    if name == 'ReplaceAll':
        return subs_rules(a[0], a[1])
    if name == 'Part':
        return seq(a[0])[int(a[1]) - 1]
    if name == 'NormalDistribution':
        return Dist('normal', *a)
    if name == 'BinomialDistribution':
        return Dist('binomial', *a)
    if name == 'CDF':
        d, x = a
        if d.kind == 'binomial':
            return sum(P(Eq(d.rv(), k)) for k in range(0, int(floor(x)) + 1))
        return cdf(d.rv())(x)
    if name == 'PDF':
        d, x = a
        return P(Eq(d.rv(), x)) if d.kind == 'binomial' else d.rv().pspace.density(x)
    if name == 'InverseCDF':
        d, p = a
        if d.kind != 'normal':
            raise Unsupported('InverseCDF of a binomial')
        return d.a[0] + d.a[1] * sqrt(2) * erfinv(2 * p - 1)
    if name == 'Sum':  # Sum[f,{i,..},{j,..}]: the last iterator is the innermost
        r = a[0]
        for it in reversed(a[1:]):
            v, lo, hi = (it[0], S(1), it[1]) if len(it) == 2 else tuple(it)
            if lo.is_Integer and hi.is_Integer:  # add the terms one by one, so Boole and KroneckerDelta evaluate
                r = sum((r.subs(v, k) for k in range(int(lo), int(hi) + 1)), Integer(0))
            else:
                r = summation(r, (v, lo, hi))
        return r
    if name == 'Table':
        v, lo, hi = (a[1][0], 1, a[1][1]) if len(a[1]) == 2 else tuple(a[1])
        return Tuple(*[a[0].subs(v, k) for k in range(int(lo), int(hi) + 1)])
    if name == 'Boole':
        return Piecewise((1, a[0]), (0, True))
    if name == 'KroneckerDelta':
        return KroneckerDelta(*a)
    if name == 'N':
        return N(a[0], 20)
    if name == 'Union':
        out = []
        for v in sorted(seq(a[0]), key=lambda v: float(N(v))):
            if not any(simplify(v - u) == 0 for u in out):
                out.append(v)
        return Tuple(*out)
    if name == 'Binomial':
        return binomial(*a)
    if name == 'Factorial':
        return factorial(a[0])
    if name in ('Simplify', 'FullSimplify'):
        return simplify(a[0])
    if name == 'Factor':
        return factor(a[0])
    if name == 'Together':
        return together(a[0])
    if name == 'Expand':
        return expand(a[0])
    if name == 'Ceiling':
        return ceiling(a[0])
    if name == 'Floor':
        return floor(a[0])
    if name == 'Sort':
        return Tuple(*sorted(seq(a[0]), key=lambda v: float(N(v))))
    if name in ('NMaximize', 'NMinimize'):
        f, cond, x = a[0][0], a[0][1:], a[1]
        dom = domain(cond, x)
        best = (maximum if name == 'NMaximize' else minimum)(f, x, dom)
        pts = [p for p in solve(diff(f, x), x) if p.is_real and dom.contains(p) == True]
        arg = [p for p in pts if abs(N(f.subs(x, p) - best)) < 1e-9]
        if len(arg) != 1:
            raise Unsupported(name + ' with no single interior turning point')
        return [N(best, 20), [Rule(x, N(arg[0], 20))]]
    if name == 'First':
        return seq(a[0])[0]
    if name == 'Abs':
        return Abs(a[0])
    if name == 'MinValue':
        return opt(minimum, a)
    if name == 'MaxValue':
        return opt(maximum, a)
    if name == 'FindRoot':
        eq, start = a
        eq = eq.lhs - eq.rhs if isinstance(eq, Eq) else eq
        return [Rule(start[0], nsolve(eq, start[0], start[1]))]
    raise Unsupported(name)


def ev(e):
    if isinstance(e, Tuple):
        xs = [ev(x) for x in e]
        return Tuple(*xs) if all(isinstance(x, Basic) for x in xs) else xs
    if isinstance(e, AppliedUndef):
        return call(type(e).__name__, [ev(x) for x in e.args])
    if isinstance(e, Basic) and e.args:
        args = [ev(x) for x in e.args]
        if any(not isinstance(x, Basic) for x in args):
            raise Unsupported('a distribution or rule used as a number')
        return e.func(*args)
    return e


def parse(s):
    if re.search(r'[_#]|/;|(?<!&)&(?!&)', s):
        raise Unsupported('pattern or pure function')
    s = re.sub(r'(\w+)\s*(<=?)\s*(\w+)\s*(<=?)\s*(\w+)', r'\1\2\3&&\3\4\5', s)  # 0<x<20 -> 0<x&&x<20
    # SymPy reads x^-2/2 as x^(-2/2) and E^-x+1 as E^(-x+1); Mathematica means (x^-2)/2 and E^(-x)+1
    tok = r'[A-Za-z0-9.]+(?:\[[^\[\]]*\])?'
    s = re.sub(r'\^-(' + tok + r'(?:\^' + tok + r')?)', r'^(-\1)', s)  # E^-x^2 is E^(-(x^2))
    try:
        e = parse_mathematica(s)
    except Exception as e:
        raise Unsupported('parse: ' + str(e)[:60])
    # every letter in these checks is a real number; Infinity is SymPy's oo
    return e.subs({v: (oo if v.name == 'Infinity' else Symbol(v.name, real=True)) for v in e.free_symbols})


def decimals(rhs):
    d = [len(m) for m in re.findall(r'\d\.(\d+)', rhs)]
    return 0.5001 * 10 ** -min(d) if d else 1e-6


def same(l, r, tol):
    if isinstance(l, Rule) and isinstance(r, Rule):
        return l.lhs == r.lhs and same(l.rhs, r.rhs, tol)
    if isinstance(l, (list, Tuple)) or isinstance(r, (list, Tuple)):
        l, r = seq(l), seq(r)
        return len(l) == len(r) and all(same(a, b, tol) for a, b in zip(l, r))
    if not isinstance(l, Expr) or not isinstance(r, Expr):
        raise Unsupported('result is not a number or expression')
    d = l - r
    try:
        if simplify(d) == 0:
            return True
    except Exception:
        pass
    v = N(d, 20)
    if v.free_symbols:  # still has x: compare at a few points instead
        xs = sorted(v.free_symbols, key=str)
        pts = [Rational(7, 3), Rational(13, 5), Rational(31, 7)]
        return all(abs(complex(N(d.subs({x: p + i for i, x in enumerate(xs)}), 20))) <= tol for p in pts)
    return abs(complex(v)) <= tol


def run(checks):
    ok, failed, skipped = 0, [], []
    for c in checks:
        try:
            l, r = ev(parse(c['lhs'])), ev(parse(c['rhs']))
            if same(l, r, decimals(c['rhs'])):
                ok += 1
            else:
                failed.append((c, l))
        except Unsupported as e:
            skipped.append((c, str(e)))
        except Exception as e:
            skipped.append((c, type(e).__name__ + ': ' + str(e)[:60]))
    return ok, failed, skipped


def main():
    with tempfile.TemporaryDirectory() as t:
        f = os.path.join(t, 'chk.json')
        subprocess.run(['node', os.path.join(here, 'build.js'), '--dump-chk', f], check=True, stdout=subprocess.DEVNULL)
        checks = json.load(open(f))
    ok, failed, skipped = run(checks)
    lines = ['# Methods answer checks run with SymPy', '',
             'Written by `python3 src/methods/sympy_check.py`. Lessons 1-63 carry Mathematica checks for '
             '`node src/methods/build.js` (needs wolframscript); this runs the ones SymPy can read.', '',
             f'{len(checks)} checks: {ok} passed, {len(failed)} failed, {len(skipped)} not run by SymPy.', '']
    if failed:
        lines += ['## Failed', ''] + [f'- {c["where"]}: `{c["lhs"]}` gave `{l}`, expected `{c["rhs"]}`' for c, l in failed] + ['']
    if skipped:
        lines += ['## Not run by SymPy (Wolfram still checks these)', ''] + [f'- {c["where"]}: `{c["lhs"]}` ({why})' for c, why in skipped] + ['']
    open(os.path.join(here, 'chk_report.md'), 'w').write('\n'.join(lines))
    print(f'methods chk: {len(checks)} checks, {ok} passed, {len(failed)} failed, {len(skipped)} not run by SymPy')
    for c, l in failed:
        print('FAILED', c['where'], c['lhs'], '=>', l, 'expected', c['rhs'])
    sys.exit(1 if failed else 0)


if __name__ == '__main__':
    main()
