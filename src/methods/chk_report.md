# Methods answer checks run with SymPy

Written by `python3 src/methods/sympy_check.py`. Lessons 1-63 carry Mathematica checks for `node src/methods/build.js` (needs wolframscript); this runs the ones SymPy can read.

297 checks: 289 passed, 0 failed, 8 not run by SymPy.

## Not run by SymPy (Wolfram still checks these)

- day 1 q4: `Count[Tuples[Range[6],2],{a_,b_}/;a+b==9]/36` (pattern or pure function)
- day 1 q4: `Count[Tuples[Range[6],2],{a_,b_}/;EvenQ[a b]]/36` (pattern or pure function)
- day 1 q13: `Count[Tuples[Range[6],3],x_/;Total[x]==10]/216` (pattern or pure function)
- day 1 q13: `Count[Tuples[Range[6],3],x_/;DuplicateFreeQ[x]]/216` (pattern or pure function)
- day 6 q3: `Table[Count[Tuples[Range[6],2],{a_,b_}/;Max[a,b]==k],{k,6}]` (pattern or pure function)
- day 6 q12: `Count[Tuples[Range[6],3],x_/;Total[x]<=6]/216` (pattern or pure function)
- day 10 q7: `Min[Select[Range[100],1-CDF[BinomialDistribution[#,0.04],1]>=0.5&]]` (pattern or pure function)
- day 34 q13: `Simplify[D[x^(2/3)(x-5),x]-5(x-2)/(3x^(1/3)),x>0]` (parse: unsupported operand type(s) for *: 'StrictGreaterThan' and ')
