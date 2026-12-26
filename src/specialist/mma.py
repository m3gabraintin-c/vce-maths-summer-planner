# Mathematica code for every CAS-active question, keyed d{day}q{n}.
# One statement per line. A line ending in ";" is run silently; other lines get their
# real output appended as a comment by run_mma.py (which writes mma_out.json for build.py).
# Lines starting with "(*" are comments and are not run.
MMA = {
"d1q9": """
sol = Solve[{x/a + y/b == 2, x/b - y/a == 0}, {x, y}]
sol /. {a -> 1, b -> 2}
""",
"d2q11": """
t1 = t /. First[Solve[80 t == 100 (t - 1/2), t]]
80 t1
Solve[80 t == v (t - h), t]
Reduce[80 (v/2)/(v - 80) <= 300 && v > 80, v]
N[1200/13]
""",
"d5q6": """
sal[n_] := 52000 + 1800 (n - 1);
sal[10]
Sum[sal[k], {k, 1, 10}]
total[n_] := Sum[sal[k], {k, 1, n}];
Expand[total[n]]
NSolve[total[n] == 1000000 && n > 0, n]
{total[15], total[16]}
""",
"d5q8": """
ht[n_] := 8 (3/4)^n;
ht[4]
NSolve[ht[n] == 1, n, Reals]
SelectFirst[Range[20], ht[#] < 1 &]
""",
"d6q3": """
Round[5000 1.06^5, 0.01]
NSolve[1.06^n == 2, n, Reals]
SelectFirst[Range[30], 1.06^# >= 2 &]
""",
"d6q4": """
val[n_] := 36000 0.85^n;
Round[val[4]]
NSolve[val[n] == 10000, n, Reals]
SelectFirst[Range[20], val[#] < 10000 &]
""",
"d7q6": """
Sum[200 + 20 (k - 1), {k, 1, 12}]
Round[Sum[100 1.1^(k - 1), {k, 1, 12}], 0.01]
SelectFirst[Range[40], 100 1.1^(# - 1) > 200 + 20 (# - 1) &]
""",
"d8q10": """
RecurrenceTable[{bal[n] == 21/20 (bal[n - 1] + 2000), bal[0] == 0}, bal, {n, 0, 2}]
RSolve[{bal[n] == 21/20 (bal[n - 1] + 2000), bal[0] == 0}, bal[n], n]
SelectFirst[Range[40], 42000 (1.05^# - 1) > 50000 &]
""",
"d10q11": """
Collect[(x^2 - 4 x + 5) - (m x + 1), x]
Solve[Discriminant[x^2 - (4 + m) x + 4, x] == 0, m]
Solve[x^2 - 4 x + 4 == 0, x]
Solve[x^2 + 4 x + 4 == 0, x]
Reduce[Discriminant[x^2 - (4 + m) x + 4, x] > 0, m]
""",
"d18q8": """
{a, b} = {1., 2.};
Do[m = (a + b)/2; If[m^2 - 2 > 0, b = m, a = m], {3}];
{a, b}
""",
"d19q11": """
NestList[1.005 # - 300 &, 10000., 3]
bals = NestWhileList[1.005 # - 300 &, 10000., # > 0 &];
Length[bals] - 1
Round[1.005 bals[[-2]], 0.01]
""",
"d22q4": """
Binomial[13, 3] Binomial[39, 2]
""",
"d25q5": """
B = {{1, 0, 2}, {2, 1, 0}, {0, 1, 1}};
Det[B]
Inverse[B]
B . Inverse[B]
""",
"d25q9": """
Solve[{a + b + c == 20000, 3/100 a + 5/100 b + 6/100 c == 1000, c == a + b}, {a, b, c}]
""",
"d26q10": """
A = {{2, 3, 1}, {1, 2, 1}, {1, 1, 2}};
Det[A]
LinearSolve[A, {23, 16, 19}]
LinearSolve[A, {25, 17, 20}]
""",
"d31q8": """
SeedRandom[1];
means = Table[Mean[RandomVariate[UniformDistribution[{0, 1}], 25]], 100];
{Mean[means], StandardDeviation[means]}
N[Sqrt[1/12]/5]
(* Histogram[means] draws the histogram; your simulated numbers will differ slightly *)
""",
"d32q10": """
gain = {995, 245, 45, -5};
p = {1, 2, 5, 992}/1000;
mu = gain . p
var = gain^2 . p - mu^2
N[Sqrt[var]]
10 mu
""",
"d33q3": """
N[{12 Sin[35 Degree]/Sin[65 Degree], 12 Sin[80 Degree]/Sin[65 Degree]}]
""",
"d33q4": """
bs = B /. NSolve[Sin[B] == 10 Sin[40 Degree]/8 && 0 < B < Pi, B];
bs/Degree
8 Sin[Pi - 40 Degree - bs]/Sin[40 Degree]
""",
"d33q6": """
N[Sqrt[24^2 + 30^2 - 2 24 30 Cos[50 Degree]]]
""",
"d34q4": """
bt = 40 Sin[32 Degree]/Sin[18 Degree];
N[bt Sin[50 Degree]]
""",
"d34q5": """
r = 20 {Sin[60 Degree], Cos[60 Degree]} + 30 {Sin[150 Degree], Cos[150 Degree]};
N[Norm[r]]
N[ArcTan[r[[2]], r[[1]]]/Degree]
(* ArcTan[north, east] gives the true bearing *)
""",
"d34q7": """
N[Sqrt[(5 Sqrt[2])^2 + 12^2]]
N[ArcTan[5 Sqrt[2], 12]/Degree]
""",
"d34q8": """
N[ArcTan[5, 12]/Degree]
1/2 10 Sqrt[5^2 + 12^2]
""",
"d36q10": """
af = 100 Sin[60 Degree]/Sin[70 Degree];
bf = 100 Sin[50 Degree]/Sin[70 Degree];
h = af Tan[20 Degree];
N[{af, bf, h}]
N[ArcTan[bf, h]/Degree]
N[1/2 100 af Sin[50 Degree]]
""",
"d52q1": """
r = 6 {Sin[30 Degree], Cos[30 Degree]} + 4 {Sin[120 Degree], Cos[120 Degree]};
N[Norm[r]]
N[ArcTan[r[[2]], r[[1]]]/Degree]
""",
"d52q3": """
{Norm[{3, 4}], 100/4, 3 100/4}
N[ArcSin[3/4]/Degree]
N[100/Sqrt[4^2 - 3^2]]
""",
"d52q8": """
N[VectorAngle[{3, -1, 4} - {1, 0, 2}, {2, 2, 1} - {1, 0, 2}]/Degree]
""",
"d52q9": """
Normalize[{2, -3, 6}]
N[VectorAngle[{2, -3, 6}, {0, 0, 1}]/Degree]
""",
"d53q10": """
sg = s /. First[NSolve[(s Sqrt[3]/2)^2 + (s/2 - 50)^2 == 300^2 && s > 0, s]]
air = sg {Sqrt[3]/2, 1/2} - {0, 50}
N[ArcTan[air[[2]], air[[1]]]/Degree]
tm = 500/sg
{Floor[tm], Round[60 FractionalPart[tm]]}
""",
"d55q10": """
v[t_] = -9 + Integrate[12 - 6 u, {u, 0, t}]
x[t_] = Integrate[v[u], {u, 0, t}]
Solve[v[t] == 0, t]
{x[1], x[3], x[4]}
Integrate[Abs[v[t]], {t, 0, 4}]
{v[0], v[2], v[4]}
""",
"d57q11": """
RecurrenceTable[{bal[n] == 1.005 bal[n - 1] - 400, bal[0] == 20000}, bal, {n, 0, 2}]
RSolve[{bal[n] == 201/200 bal[n - 1] - 400, bal[0] == 20000}, bal[n], n]
NSolve[1.005^n == 4/3, n, Reals]
bals = NestWhileList[1.005 # - 400 &, 20000., # > 0 &];
Length[bals] - 1
final = Round[1.005 bals[[-2]], 0.01]
57 400 + final - 20000
""",
"d59q2": """
LinearSolve[{{1, 2, 1}, {2, -1, 3}, {3, 1, -1}}, {8, 9, 2}]
""",
"d59q11": """
w = {20, 5, 0};
p = {1, 6, 29}/36;
ew = w . p
ew - 2
varw = w^2 . p - ew^2
N[Sqrt[varw]]
N[{100 (ew - 2), 10 Sqrt[varw]}]
""",
"d61q11": """
r[t_] = {2 + 4 t, -3 + 3 t};
vel = D[r[t], t]
Norm[vel]
N[ArcTan[3, 4]/Degree]
Solve[r[t] . vel == 0, t]
Norm[r[1/25]]
Solve[r[t][[2]] == 0, t]
r[1]
{Norm[r[2]], N[Norm[r[2]]]}
""",
"d62q6": """
Variance[TransformedDistribution[3 x + 2, Distributed[x, NormalDistribution[0, Sqrt[2]]]]]
""",
"d62q7": """
EdgeCount[KaryTree[12]]
""",
"d62q8": """
BooleanTable[{p, q, Implies[p, q]}, {p, q}]
""",
"d62q9": """
Sum[8 (-1/2)^n, {n, 0, Infinity}]
""",
"d62q10": """
ReflectionTransform[{1, -1}][{2, 3}]
""",
"d62q11": """
A = {{2, 3, 1}, {1, 2, 2}, {3, 1, 1}};
Det[A]
LinearSolve[A, {105, 75, 100}]
Solve[25 x + 2 10 == 95, x]
""",
"d62q12": """
x[t_] = t^3 - 9 t^2 + 24 t;
v[t_] = D[x[t], t]
Factor[v[t]]
D[v[t], t]
Solve[v[t] == 0, t]
{x[2], x[4], x[5]}
Integrate[Abs[v[t]], {t, 0, 5}]
(x[5] - x[0])/5
""",
}

# CAS questions in the extra lessons (64+). run_mathics.py works out their outputs without Wolfram.
MMA_X = {
"d66q6": """
32000*0.85^5
SelectFirst[Range[50], 32000*0.85^# < 10000 &]
""",
"d66q12": """
Sum[100 + 10 (k - 1), {k, 1, 12}]
Sum[50*1.05^(k - 1), {k, 1, 12}]
SelectFirst[Range[200], 50*1.05^(# - 1) > 100 + 10 (# - 1) &]
SelectFirst[Range[200], 1000 (1.05^# - 1) > #/2 (200 + 10 (# - 1)) &]
""",
"d72q7": """
P = {{1, 2, 0}, {3, -1, 4}, {2, 0, 1}};
Det[P]
Inverse[P]
""",
"d72q8": """
A = {{1, 1, 1}, {2, -1, 1}, {1, 2, -1}};
Inverse[A] . {6, 3, 2}
""",
"d72q12": """
A = {{2, 1, 3}, {1, 2, 1}, {3, 1, 2}};
Det[A]
Inverse[A] . {22, 17, 23}
1.1*22
""",
"d73q4": """
M = {{0, 1, 1, 0}, {1, 0, 1, 1}, {1, 1, 0, 1}, {0, 1, 1, 0}};
MatrixPower[M, 2][[1, 4]]
MatrixPower[M, 3][[1, 1]]
(* row and column 1 is A, 2 is B, 3 is C and so on *)
""",
"d74q12": """
p = {-4800, -800, 200};
pr = {0.02, 0.05, 0.93};
mu = p . pr
var = p^2 . pr - mu^2
Sqrt[var]
{1000 mu, Sqrt[1000 var]}
""",
"d75q2": """
N[12 Sin[65 Degree]/Sin[40 Degree]]
N[12 Sin[75 Degree]/Sin[40 Degree]]
""",
"d75q3": """
b = N[ArcSin[10 Sin[35 Degree]/8]/Degree]
180 - b
""",
"d75q8": """
N[50 Sin[32 Degree] Sin[48 Degree]/Sin[16 Degree]]
""",
"d75q12": """
ac = N[Sqrt[120^2 + 90^2 - 2*120*90 Cos[110 Degree]]]
area = N[1/2*120*90 Sin[110 Degree]]
N[ArcSin[90 Sin[110 Degree]/ac]/Degree]
2 area/ac
""",
"d76q12": """
{Sqrt[5^2 + 12^2], N[ArcTan[12/5]]}
a = ArcTan[12/5];
N[{a - Pi/3, a + Pi/3}]
g[x_] := 5 Cos[x] + 12 Sin[x];
g[N[{a - Pi/3, a + Pi/3}]]
{1/(13 + 15), 1/(-13 + 15)}
""",
"d84q8": """
Log[1.6]/Log[1.04]
SelectFirst[Range[50], 5000*1.04^# > 8000 &]
""",
"d84q12": """
NestList[1.01 # - 500 &, 10000, 2]
b[n_] := 50000 - 40000 (101/100)^n;
{b[0], Simplify[101/100 b[n] - 500 - b[n + 1]]}
(* the 0 shows the formula fits the recurrence *)
SelectFirst[Range[100], b[#] <= 0 &]
1.01*10000 - 100
""",
"d90q7": """
Solve[{x + y + z == 12, x + 2 y + 5 z == 30, y == 2 z}, {x, y, z}]
""",
"d91q4": """
M = {{0, 1, 0, 1}, {1, 0, 1, 1}, {0, 1, 0, 1}, {1, 1, 1, 0}};
MatrixPower[M, 2][[2, 4]]
MatrixPower[M, 3][[1, 3]]
(* row and column 1 is A, 2 is B, 3 is C and 4 is D *)
""",
"d92q12": """
g = {995, 195, 45, -5};
pr = {1, 2, 5, 492}/500;
mu = g . pr
N[mu]
N[Sqrt[g^2 . pr - mu^2]]
500*5 - (1000 + 2*200 + 5*50)
""",
"d93q2": """
b1 = N[ArcSin[12 Sin[50 Degree]/10]/Degree];
b2 = 180 - b1;
{b1, 130 - b1, 10 Sin[(130 - b1) Degree]/Sin[50 Degree]}
{b2, 130 - b2, 10 Sin[(130 - b2) Degree]/Sin[50 Degree]}
(* each list is {B, C, c} *)
""",
"d93q7": """
a = 30 {Sin[40 Degree], Cos[40 Degree]};
b = 40 {Sin[130 Degree], Cos[130 Degree]};
ab = N[b - a]
Norm[ab]
ArcTan[ab[[2]], ab[[1]]]/Degree
(* {east, north}; ArcTan[north, east] gives the bearing *)
""",
"d98q7": """
{Sqrt[2^2 + 1^2], 60/2, 1*60/2}
N[ArcSin[1/2]/Degree]
N[60/(2 Cos[30 Degree])]
""",
"d99q8": """
Solve[3/2 (t - 2)^2 == 15 t, t]
N[{7 + 3 Sqrt[5], 15 (7 + 3 Sqrt[5])}]
""",
"d101q5": """
Apart[(x^4 + 2)/(x^3 - x)]
Apart[(2 x^3 - 3 x^2 + x + 4)/((x^2 + 1) (x - 2)^2)]
""",
"d102q5": """
p[x_] := x^4 + a x^3 + b x^2 - 4 x + 4;
Solve[{p[1] == 3, p[-2] == 48}, {a, b}]
PolynomialRemainder[p[x] /. {a -> -1, b -> 3}, x^2 - 1, x]
""",
"d107q6": """
Apart[(3 x^3 - 2 x^2 - x - 3)/((x - 1)^2 (x^2 + 2))]
""",
}

# Worked examples, keyed d{day}e{n}. Pure proofs (d11e1, d11e2, d22e2) are left out: code can only check cases.
MMA_EX = {
"d1e1": """
PowerExpand[Simplify[(2 a^2 b)^3/(4 a^-1 b^2)]]
""",
"d1e2": """
Solve[x/a - x/b == 1, x]
""",
"d3e1": """
FromDigits[{{{3, 6}}, 0}]
(* {{3, 6}} is the repeating block, 0 the place of the point *)
""",
"d3e2": """
Simplify[2/(3 - Sqrt[5])]
""",
"d5e1": """
sol = Solve[{a + 3 d == 11, a + 9 d == 29}, {a, d}]
Expand[a + (n - 1) d /. First[sol]]
Sum[a + (k - 1) d /. First[sol], {k, 1, 20}]
""",
"d5e2": """
Solve[{a r == 6, a r^4 == -48}, {a, r}, Reals]
""",
"d6e1": """
Sum[3 2^k, {k, 0, 9}]
""",
"d6e2": """
Expand[t[n] /. First[RSolve[{t[n] == t[n - 1]/2 + 4, t[1] == 10}, t[n], n]]]
Limit[8 + 2 (1/2)^(n - 1), n -> Infinity]
""",
"d9e1": """
SolveAlways[2 x^2 + 5 x - 1 == a (x + 1)^2 + b (x + 1) + c, x]
""",
"d9e2": """
Apart[(5 x + 1)/((x - 1) (x + 2))]
""",
"d12e1": """
Sum[2 k - 1, {k, 1, n}]
""",
"d12e2": """
SelectFirst[Range[100], !PrimeQ[#^2 + # + 41] &]
FactorInteger[40^2 + 40 + 41]
""",
"d15e1": """
With[{U = Range[10], A = {1, 2, 3, 4}, B = {3, 4, 5}}, Union[Intersection[A, B], Intersection[A, Complement[U, B]]]]
(* one example sets: the result is A *)
""",
"d15e2": """
BooleanMinimize[(x && y) || (x && !y) || (!x && y)]
""",
"d16e1": """
TautologyQ[Equivalent[Implies[p, q], !p || q]]
BooleanTable[{p, q, Implies[p, q], !p || q}, {p, q}]
""",
"d16e2": """
BooleanMinimize[(!x && !y && !z) || (!x && !y && z) || (x && !y && z) || (x && y && z)]
""",
"d18e1": """
{a, b} = {1, 1};
Do[c = a + b; a = b; b = c, {i, 1, 5}];
b
""",
"d18e2": """
sumSquares[n_] := Module[{s = 0}, Do[s = s + k^2, {k, 1, n}]; s];
sumSquares[3]
""",
"d20e1": """
nums = Permutations[Range[7], {4}];
Length[nums]
Count[nums, {_, _, _, _?EvenQ}]
""",
"d20e2": """
Length[Permutations[Characters["MISSISSIPPI"]]]
""",
"d22e1": """
Binomial[4, 2] Binomial[6, 3]
""",
"d24e1": """
{{2, 1}, {0, 3}} . {{1, 4}, {-1, 2}}
""",
"d24e2": """
Inverse[{{3, 2}, {4, 3}}]
""",
"d25e1": """
Inverse[{{2, 3}, {1, -1}}] . {7, 1}
""",
"d25e2": """
Det[{{1, 2, 0}, {0, 1, 3}, {2, 0, 1}}]
""",
"d27e1": """
g = Graph[{"A" <-> "B", "B" <-> "C", "C" <-> "D", "D" <-> "A", "A" <-> "C"}];
VertexDegree[g]
{Total[VertexDegree[g]], 2 EdgeCount[g]}
""",
"d27e2": """
g = Graph[{"A", "B", "C", "D"}, {"A" <-> "B", "B" <-> "C", "C" <-> "D", "D" <-> "A", "A" <-> "C"}];
m = Normal[AdjacencyMatrix[g]]
MatrixPower[m, 2][[1, 3]]
(* row A, column C of M^2 *)
""",
"d29e1": """
{EdgeCount[CompleteGraph[{3, 3}]], EdgeCount[CompleteGraph[6]]}
""",
"d29e2": """
Solve[8 - 12 + f == 2, f]
""",
"d31e1": """
x = {0, 1, 2};
p = {0.2, 0.5, 0.3};
mu = x . p
Sqrt[x^2 . p - mu^2]
""",
"d31e2": """
die = DiscreteUniformDistribution[{1, 6}];
two = TransformedDistribution[a + b, {Distributed[a, die], Distributed[b, die]}];
{Mean[two], Variance[two]}
""",
"d33e1": """
N[10 Sin[65 Degree]/Sin[40 Degree]]
""",
"d33e2": """
Sqrt[7^2 + 8^2 - 2 7 8 Cos[60 Degree]]
""",
"d34e1": """
{r, th} = {6, 2 Pi/3};
{r th, r^2 th/2}
Simplify[r^2/2 (th - Sin[th])]
""",
"d34e2": """
50 Tan[30 Degree]
""",
"d37e1": """
FunctionExpand[Cos[15 Degree]]
FullSimplify[Cos[15 Degree] == (Sqrt[6] + Sqrt[2])/4]
""",
"d37e2": """
Solve[{r Cos[al] == Sqrt[3], r Sin[al] == 1, r > 0, 0 < al < Pi/2}, {r, al}]
""",
"d39e1": """
{ArcSin[-1/2], Cos[ArcSin[3/5]]}
""",
"d39e2": """
Solve[Abs[x - 3] == 2 x, x, Reals]
""",
"d40e1": """
Simplify[x^2 + (y - 2)^2 == (y + 2)^2]
""",
"d40e2": """
Solve[x^2/25 + y^2/9 == 1 && y == 0, {x, y}]
Solve[x^2/25 + y^2/9 == 1 && x == 0, {x, y}]
""",
"d41e1": """
Simplify[(x/2)^2 + (y/3)^2 /. {x -> 2 Cos[t], y -> 3 Sin[t]}]
""",
"d41e2": """
FromPolarCoordinates[{2, 2 Pi/3}]
""",
"d44e1": """
(2 + 3 I) (1 - I)
""",
"d44e2": """
Solve[z^2 + 4 z + 13 == 0, z]
""",
"d45e1": """
Solve[z^3 == 1, z] // ComplexExpand
""",
"d45e2": """
{Abs[1 + I], Arg[1 + I]}
""",
"d47e1": """
Transpose[{{2, 1}, {-1, 3}}]
(* the images become the columns *)
""",
"d47e2": """
RotationMatrix[90 Degree] . {3, 1}
""",
"d48e1": """
Solve[{xd == 2 x, yd == y, y == x^2}, {yd}, {x, y}]
""",
"d48e2": """
5 Abs[Det[{{3, 1}, {2, 4}}]]
""",
"d51e1": """
{Norm[{3, -4}], Normalize[{3, -4}]}
""",
"d51e2": """
N[VectorAngle[{1, 1}, {1, 0}]/Degree]
""",
"d52e1": """
v = {50, 200};
N[Norm[v]]
N[ArcTan[v[[2]], v[[1]]]/Degree]
(* {east, north}; ArcTan[north, east] gives the true bearing *)
""",
"d52e2": """
-({3, 2} + {-1, 4})
""",
"d54e1": """
x[t_] = t^3 - 6 t^2 + 9 t;
Solve[x'[t] == 0, t]
x''[t] /. Solve[x'[t] == 0, t]
""",
"d54e2": """
tStop = t /. First[Solve[20 - 4 t == 0, t]]
Integrate[20 - 4 t, {t, 0, tStop}]
""",
}
