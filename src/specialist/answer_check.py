# SymPy answer checks shared by build.py (which stops on a failed chk) and verify_answers.py (which reports).
# A chk item is (expression, expected), both Python/SymPy source. x, y, a, b, c, h, k, n, r, t, u, v are
# positive symbols, m is real; equal if the difference simplifies to 0, or, when `expected` is a decimal,
# when it matches to the number of decimal places shown.
import re
import sympy
SYM = {k: sympy.Symbol(k, positive=True) for k in 'x y a b c h k n r t u v'.split()}
SYM.update({'m': sympy.Symbol('m', real=True)}, **{k: sympy.Symbol(k) for k in 'p q s w'.split()})
NS = dict(vars(sympy)); NS.update(SYM)

def chk_ok(lhs, rhs):
    """(ok, value of lhs) for one chk item."""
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
    return bool(ok), L

def check(lhs, rhs, where):
    ok, L = chk_ok(lhs, rhs)
    assert ok, f'answer check failed at {where}: {lhs} = {L}, expected {rhs}'
