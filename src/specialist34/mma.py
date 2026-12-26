# Mathematica code for every CAS question, keyed by question id. One statement per line; a line ending in ";" shows no output.
# After a change run: python3 src/run_mathics.py specialist34 (writes mma_out.json, which build.py reads).
MMA = {
"d1q4": """
b1 = N[ArcSin[8 Sin[40 Degree]/6]/Degree]
b2 = 180 - b1
6 Sin[(140 - b1) Degree]/Sin[40. Degree]
6 Sin[(140 - b2) Degree]/Sin[40. Degree]
""",
"d6q9": """
Plot[{Sin[2 x], 0.3 x}, {x, 0, Pi}];
FindRoot[Sin[2 x] == 0.3 x, {x, 1.4}]
(* remove the ; to see the graphs; x = 0 is the other solution *)
""",
"d8q2": """
r = 12 {Sin[50 Degree], Cos[50 Degree]} + 9 {Sin[140 Degree], Cos[140 Degree]};
Norm[N[r]]
ArcTan[N[r[[2]]], N[r[[1]]]]/Degree
(* {east, north}; ArcTan[north, east] gives the true bearing *)
""",
"d9q5": """
a = {2, -1, 2};
Norm[a]
N[ArcCos[a/Norm[a]]/Degree]
""",
"d9q9": """
a = {1, 0, 2}; b = {2, 1, 0}; c = {0, 3, 1};
N[VectorAngle[a - b, c - b]/Degree]
""",
"d11q9": """
a = {2, 1, -1}; b = {3, 3, 1}; c = {4, 0, 1};
{b - a, c - a}
N[VectorAngle[b - a, c - a]/Degree]
Norm[Cross[b - a, c - a]]/2
a + (c - a) . (b - a)/((b - a) . (b - a)) (b - a)
""",
"d13q4": """
Solve[2 (1 + t) - (1 + 2 t) + 2 (2 t) == 7, t]
{1, 1, 0} + 3/2 {1, 2, 2}
d = {1, 2, 2}; n = {2, -1, 2};
N[ArcSin[Abs[d . n]/(Norm[d] Norm[n])]/Degree]
""",
"d13q6": """
n1 = {1, 1, 1}; n2 = {1, -1, 2};
N[ArcCos[Abs[n1 . n2]/(Norm[n1] Norm[n2])]/Degree]
""",
"d14q8": """
Solve[(1 + s) + (-1 + 2 s) + (2 - s) == 6, s]
{1, -1, 2} + 2 {1, 2, -1}
d = {1, 2, -1}; n = {1, 1, 1};
N[ArcSin[Abs[d . n]/(Norm[d] Norm[n])]/Degree]
Cross[d, n]
Cross[d, n] . {1, -1, 2}
Abs[{1, -1, 2} . n - 6]/Norm[n]
""",
"d21q3": """
N[VectorAngle[{1, 1, 1}, {-1, 1, 1}]/Degree]
""",
"d24q8": """
f[x_] := Exp[2 x] Sin[x];
f'[x]
c = x /. FindRoot[f'[x] == 0, {x, 2.7}]
f[c]
f''[c]
(* f''(c) is negative, so it's a local maximum *)
""",
"d31q8": """
a = x /. FindRoot[Exp[-x^2] == x^2, {x, 0.7}]
NIntegrate[Exp[-x^2] - x^2, {x, -a, a}]
""",
"d31q9": """
a = x /. FindRoot[Log[x] == x - 2, {x, 0.1}]
b = x /. FindRoot[Log[x] == x - 2, {x, 3}]
NIntegrate[Log[x] - (x - 2), {x, a, b}]
""",
"d32q7": """
NIntegrate[Sqrt[1 + (2 x)^2], {x, 0, 2}]
""",
"d32q10": """
2 Pi NIntegrate[x^3 Sqrt[1 + (3 x^2)^2], {x, 0, 1}]
N[Pi/27 (10 Sqrt[10] - 1)]
""",
"d33q9": """
a = x /. FindRoot[Cos[x] == x^2, {x, 0.8}]
NIntegrate[Cos[x] - x^2, {x, -a, a}]
""",
"d34q8": """
k0 = k /. FindRoot[20 + 70 Exp[-5 k] == 70, {k, 0.1}]
FindRoot[20 + 70 Exp[-k0 t] == 40, {t, 15}]
""",
"d36q3": """
FindRoot[1000/(1 + 4 Exp[-0.5 t]) == 900, {t, 5}]
N[2 Log[36]]
""",
"d37q1": """
2 + NIntegrate[Sin[t^2], {t, 0, 1}]
""",
"d37q2": """
5 - NIntegrate[Sqrt[1 + t^3], {t, 0, 2}]
""",
"d37q8": """
step[{x_, y_}] := {x + 0.25, y + 0.25 Sqrt[x + y]};
NestList[step, {0, 1}, 4]
""",
"d38q8": """
q[t_] := 100 - 80 Exp[-t/50];
{q[0], Simplify[q'[t] - (2 - q[t]/50)]}
(* {20, 0}: the starting value and the differential equation both hold *)
FindRoot[q[t] == 80, {t, 50}]
""",
"d38q9": """
NIntegrate[1/Log[t], {t, 2, 5}]
""",
"d41q8": """
Solve[98/10 - 2/10 w == 0, w]
v[t_] := 49 (1 - Exp[-t/5]);
{v[0], Simplify[v'[t] - (98/10 - 2/10 v[t])]}
(* {0, 0}: the starting value and the differential equation both hold *)
FindRoot[v[t] == 40, {t, 8}]
NIntegrate[v[t], {t, 0, 10}]
""",
"d42q8": """
NIntegrate[Sqrt[1 + 4 t^2], {t, 0, 1}]
""",
"d44q8": """
v = D[{t - Sin[t], 1 - Cos[t]}, t]
Simplify[v . v]
Sqrt[v . v] /. t -> Pi
NIntegrate[Sqrt[2 - 2 Cos[t]], {t, 0, 2 Pi}]
""",
"d45q6": """
Integrate[Pi Exp[2 y], {y, 0, h}]
N[Pi/2 (Exp[4] - 1)]
N[3/(Pi Exp[2])]
""",
"d45q7": """
step[{x_, y_}] := {x + 0.5, y + 0.5 (x^2 + y)};
NestList[step, {0, 1}, 2]
exact = N[3 E - 5]
100 (exact - 2.375)/exact
""",
"d46q6": """
N[1 - CDF[NormalDistribution[13, Sqrt[85]], 0]]
""",
"d46q7": """
N[1 - CDF[NormalDistribution[-0.5, Sqrt[0.13]], 0]]
""",
"d46q8": """
N[1 - CDF[NormalDistribution[960, Sqrt[1728]], 1000]]
""",
"d47q2": """
N[CDF[NormalDistribution[1000, 5], 990]]
""",
"d47q3": """
N[CDF[NormalDistribution[1000, 20], 990]]
N[CDF[NormalDistribution[1000, 5], 990]]
""",
"d47q4": """
N[1 - CDF[NormalDistribution[12, 1], 13.5]]
""",
"d47q6": """
InverseCDF[NormalDistribution[70, 1.5], 0.95]
""",
"d47q8": """
z = InverseCDF[NormalDistribution[0, 1], 0.975]
(z*60/10)^2
Ceiling[(z*60/10)^2]
""",
"d48q6": """
N[1 - CDF[NormalDistribution[18, 5], 25]]
""",
"d48q7": """
N[1 - CDF[NormalDistribution[200, Sqrt[68]], 210]]
N[1 - CDF[NormalDistribution[230, Sqrt[72]], 210]]
""",
"d48q8": """
N[CDF[NormalDistribution[40, 1], 38]]
N[1 - CDF[NormalDistribution[1000, 25], 1050]]
z = InverseCDF[NormalDistribution[0, 1], 0.01]
(5 z)^2
Ceiling[(5 z)^2]
""",
"d49q1": """
ci[level_, xbar_, sigma_, n_] := xbar + {-1, 1}*InverseCDF[NormalDistribution[0, 1], (1 + level)/2]*sigma/Sqrt[n];
ci[0.95, 120, 15, 36]
ci[0.90, 4.8, 1.2, 50]
ci[0.99, 75, 10, 100]
""",
"d49q5": """
N[1 - CDF[NormalDistribution[500, 0.8], 501.8]]
""",
"d49q6": """
N[CDF[NormalDistribution[20, 0.5], 19.3]]
""",
"d49q7": """
InverseCDF[NormalDistribution[60, 10/Sqrt[40]], 0.95]
""",
"d50q2": """
N[1 - CDF[NormalDistribution[73, Sqrt[74]], 85]]
""",
"d50q3": """
N[CDF[NormalDistribution[35, 12/Sqrt[50]], 33]]
""",
"d50q4": """
z = InverseCDF[NormalDistribution[0, 1], 0.975]
7.1 + {-1, 1}*z*1.2/Sqrt[80]
""",
"d50q5": """
N[CDF[NormalDistribution[12, 0.5], 11.2]]
""",
"d51q2": """
2 CDF[NormalDistribution[250, 6/Sqrt[30]], 247.6]
""",
"d51q3": """
d = NormalDistribution[80, 2];
{InverseCDF[d, 0.025], InverseCDF[d, 0.975]}
""",
"d51q6": """
c = InverseCDF[NormalDistribution[200, 4], 0.95]
CDF[NormalDistribution[210, 4], c]
""",
"d51q8": """
2 (1 - CDF[NormalDistribution[15, 3/8], 15.8])
""",
"d52q4": """
2 CDF[NormalDistribution[0, 1], -1.8]
""",
"d52q7": """
d = NormalDistribution[8000, 1500/Sqrt[50]];
N[CDF[d, 7620]]
z = InverseCDF[NormalDistribution[0, 1], 0.975];
7620 + {-1, 1}*z*1500/Sqrt[50]
InverseCDF[d, 0.01]
""",
"d52q8": """
c = InverseCDF[NormalDistribution[30, 1], 0.95]
CDF[NormalDistribution[32, 1], c]
z1 = InverseCDF[NormalDistribution[0, 1], 0.95];
z2 = InverseCDF[NormalDistribution[0, 1], 0.9];
((z1 + z2)*4/2)^2
Ceiling[((z1 + z2)*4/2)^2]
""",
"d53q2": """
N[CDF[NormalDistribution[124.8, 1.2], 120]]
""",
"d53q3": """
d = NormalDistribution[3.4, 1.5/Sqrt[60]];
CDF[d, 3.6] - CDF[d, 3.2]
""",
"d53q4": """
m = InverseCDF[NormalDistribution[0, 1], 0.95]*5/Sqrt[40]
{21.4 + m, 21.4 + 2 m}
""",
"d53q5": """
2 CDF[NormalDistribution[500, 8/Sqrt[40]], 497.5]
""",
"d53q6": """
c = InverseCDF[NormalDistribution[680, 3], 0.05]
N[CDF[NormalDistribution[680, 3], 675.5]]
1 - CDF[NormalDistribution[672, 3], c]
N[Sqrt[15^2 + 1^2]]
""",
"d54q7": """
f[x_] := 4/(x^2 + 4);
Factor[f''[x]]
Solve[f''[x] == 0, x]
f[2/Sqrt[3]]
Integrate[f[x], {x, -2, 2}]
Pi NIntegrate[f[x]^2, {x, -2, 2}]
""",
"d55q6": """
N[1 - CDF[NormalDistribution[100, Sqrt[6.4]], 102]]
""",
"d55q7": """
N[CDF[NormalDistribution[3000, 20], 2955]]
z = InverseCDF[NormalDistribution[0, 1], 0.975];
2955 + {-1, 1}*z*20
c = InverseCDF[NormalDistribution[3000, 20], 0.05]
1 - CDF[NormalDistribution[2950, 20], c]
""",
"d57q1": """
y[x_] := 1/Sin[2 x];
{y[Pi/4], y'[Pi/4], y''[Pi/4]}
(* gradient 0 and a positive second derivative: a local minimum *)
""",
"d57q2": """
Solve[(x - 1)^2 + y^2 == x^2 + (y + 1)^2, y]
""",
"d57q3": """
Solve[Det[{{1, 2, a}, {2, -1, 0}, {0, 1, 1}}] == 0, a]
""",
"d57q4": """
Solve[x^2 - 1 == 0, x]
Limit[(x^2 - 4)/(x^2 - 1), x -> Infinity]
""",
"d57q5": """
Integrate[x^2 Log[x], {x, 1, E}]
""",
"d57q6": """
D[Log[Cos[x]], x]
NIntegrate[Sqrt[1 + Tan[x]^2], {x, 0, Pi/4}]
""",
"d57q7": """
NestList[# + 0.1 Sqrt[1 + #] &, 0, 2]
""",
"d57q8": """
u = 72*1000/3600
1/2 (u + 0) 4
""",
"d57q9": """
Sqrt[2^2*3^2 + 3^2*4^2] == Sqrt[180]
""",
"d57q10": """
c = InverseCDF[NormalDistribution[10, 0.4], 0.95]
CDF[NormalDistribution[11, 0.4], c]
""",
"d57q11": """
r[t_] := {4 Sin[t/2], 2 Cos[t/2], t};
r'[t]
Norm[r'[0]]
Simplify[(4 Sin[t/2])^2/16 + (2 Cos[t/2])^2/4]
Table[Norm[r'[t]], {t, 0, 4 Pi, Pi}]
NIntegrate[Sqrt[2 + 3 Cos[t/2]^2], {t, 0, 4 Pi}]
""",
"d57q12": """
n[t_] := 1200/(1 + 59 Exp[-3 t/5]);
{n[0], Simplify[n'[t] - 5/10000 n[t] (1200 - n[t])]}
(* {20, 0}: the starting value and the differential equation both hold *)
FindRoot[n[t] == 600, {t, 6}]
0.0005*600*(1200 - 600)
NestList[# + 0.0005 # (1200 - #) &, 20, 2]
N[n[2]]
""",
"d57q13": """
p[z_] := z^4 - 2 z^3 + 6 z^2 - 8 z + 8;
p[2 I]
Factor[p[z]]
Solve[p[z] == 0, z]
1/2 (4 + 2)*1
""",
"d57q14": """
Integrate[Pi y, {y, 0, h}]
Integrate[Pi y, {y, 0, 9}]
5/(Pi h) /. h -> 4
N[(81 Pi/2)/5]
""",
"d58q5": """
N[1 - CDF[NormalDistribution[12, 4/Sqrt[32]], 13]]
""",
}
