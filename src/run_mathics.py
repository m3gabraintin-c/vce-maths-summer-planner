#!/usr/bin/env python3
"""Run Mathematica snippets without Wolfram, using Mathics3 (an open-source reader of the same language).

  python3 src/run_mathics.py specialist      new or changed blocks of src/specialist/mma.py -> its mma_out.json
  python3 src/run_mathics.py specialist34    the same for src/specialist34/mma.py
  python3 src/run_mathics.py - < code.txt    print one block with its outputs (to paste into Methods data.js)

Each line that doesn't end in ";" gets its output added below it as a (* = ... *) comment, decimals to 8 figures.
A line Mathics can't work out stops the run, so rewrite it with simpler functions (FindRoot and Solve work;
NSolve on exponentials, Reduce and DSolve don't). Setup: pip install Mathics3 (a separate venv is safest).
"""
import html, json, os, re, sys

here = os.path.dirname(os.path.abspath(__file__))

# Functions Mathematica has built in and Mathics doesn't, written out from their definitions
SHIMS = r'''
CDF[NormalDistribution[m_, s_], x_] := (1 + Erf[(x - m)/(s Sqrt[2])])/2
InverseCDF[NormalDistribution[m_, s_], p_] := m + s Sqrt[2] InverseErf[2 p - 1]
PDF[BinomialDistribution[n_, p_], k_] := Binomial[n, k] p^k (1 - p)^(n - k)
CDF[BinomialDistribution[n_, p_], x_] := Sum[Binomial[n, k] p^k (1 - p)^(n - k), {k, 0, Floor[x]}]
SelectFirst[l_, f_] := First[Select[l, f]]
PolynomialRemainder[p_, q_, x_] := Module[{r = Expand[p], n = Exponent[q, x]}, While[r =!= 0 && Exponent[r, x] >= n, r = Expand[r - q Coefficient[r, x, Exponent[r, x]]/Coefficient[q, x, n] x^(Exponent[r, x] - n)]]; r]
'''


def tidy(s):
    s = s.replace('⇾', '->').replace('⩵', '==')
    def num(m):
        v = float(m[0].replace('*^', 'e'))
        t = f'{v:.8g}'
        if 'e' in t:
            t = f'{v:.12f}'.rstrip('0') if abs(v) < 1 else f'{v:.0f}'
        return t if '.' in t else t + '.'
    return re.sub(r'\d+\.\d*(?:\*\^-?\d+)?', num, s)


def is_code(line):
    s = line.strip()
    return bool(s) and not s.startswith('(*')


def strip_out(code):
    """A block with its output comments taken off again."""
    return '\n'.join(l for l in code.strip().split('\n') if not l.startswith('(* = '))


def block_html(code):
    """The block as it appears under an answer (same markup as src/methods/build.js)."""
    return ('<p><b>Mathematica</b></p><pre style="background:var(--chip);padding:10px 12px;border-radius:8px;overflow-x:auto;'
            'font-size:15px;line-height:1.45">' + html.escape(code.strip(), quote=False) + '</pre>')


class Runner:
    def __init__(self):
        from mathics.core.load_builtin import import_and_load_builtins
        import_and_load_builtins()

    def run(self, code, where='block'):
        from mathics.session import MathicsSession
        s = MathicsSession(add_builtin=True, catch_interrupt=False)
        for l in SHIMS.strip().split('\n'):
            s.evaluate(l)
        out = []
        for line in code.strip().split('\n'):
            out.append(line)
            if not is_code(line):
                continue
            s.evaluation.out.clear()
            silent = line.strip().endswith(';')
            if silent:
                s.evaluate(line)
                res = ''
            else:
                res = s.evaluate(f'ToString[({line}), InputForm]').get_string_value()
            msgs = [str(getattr(o, 'text', o)) for o in s.evaluation.out]
            assert not msgs, f'{where}: {line}: {msgs}'
            if silent:
                continue
            # an output that still holds a function name wasn't worked out (elementary functions are fine)
            left = re.search(r'\b(?!(?:Sqrt|Sin|Cos|Tan|Csc|Sec|Cot|ArcSin|ArcCos|ArcTan|Log|Abs)\[)[A-Z]\w*\[|\$|Indeterminate', res)
            assert res and not left, f'{where}: {line} gave {res}'
            out.append(f'(* = {tidy(res)} *)')
        return '\n'.join(out)


def main(what):
    if what == '-':
        return print(Runner().run(sys.stdin.read()))
    folder = os.path.join(here, what)
    sys.path.insert(0, folder)
    import mma
    blocks = {k: v for d in ('MMA', 'MMA_X') for k, v in getattr(mma, d, {}).items()}
    blocks.update(getattr(mma, 'MMA_EX', {}))
    f = os.path.join(folder, 'mma_out.json')
    old = json.load(open(f)) if os.path.exists(f) else {}
    todo = [k for k, v in blocks.items() if strip_out(old.get(k, '')) != v.strip()]
    if todo:
        r = Runner()
        for k in todo:
            old[k] = r.run(blocks[k], k)
            print('=====', k); print(old[k])
    json.dump({k: old[k] for k in blocks}, open(f, 'w'), indent=1)
    print(f'{what}: {len(blocks)} blocks, {len(todo)} run')


if __name__ == '__main__':
    main(sys.argv[1])
