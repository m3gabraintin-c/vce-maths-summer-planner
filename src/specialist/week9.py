# Week 9 content (Days 57-63): revision, practice exam, final consolidation.
from common import A, P, M, PRE
W = {}

REV = r"""<p>Revision day: no new content. Work through the set without notes first, then check every solution and flag anything you got wrong; flagged questions return on Day 63.</p>"""

# ---------------- DAY 57: revise Ch 1-4 ----------------
W[57] = dict(summary=REV, examples=[], qs=[
 dict(id="d57q1",sec="1G",kind="worded",tech="TF",q=r"Simplify \(\dfrac3{x-2}-\dfrac2{x+1}\).",
  s=A(r"&=\frac{3(x+1)-2(x-2)}{(x-2)(x+1)}",r"&=\boxed{\frac{x+7}{(x-2)(x+1)}}")),
 dict(id="d57q2",sec="1E",kind="worded",tech="TF",q=r"Two adult tickets and three child tickets cost \$54. One adult and four child tickets cost \$47. Find the price of each.",
  s=A(r"2a+3c&=54,\quad a+4c=47",r"a&=47-4c\Rightarrow94-8c+3c=54\Rightarrow c=8",r"a&=15")+P(r"\(\boxed{\text{adult }\$15,\ \text{child }\$8}\)")),
 dict(id="d57q3",sec="2C",kind="worded",tech="TF",q=r"Rationalise \(\dfrac6{3-\sqrt3}\) and simplify \(\sqrt{48}-\sqrt{12}\).",
  s=A(r"\frac{6(3+\sqrt3)}{9-3}&=\boxed{3+\sqrt3}",r"4\sqrt3-2\sqrt3&=\boxed{2\sqrt3}")),
 dict(id="d57q4",sec="3H",kind="worded",tech="TF",q=r"A geometric series has first term \(12\) and ratio \(\frac13\). Find its sum to infinity, and the least \(n\) for which \(S_\infty-S_n\lt0.01\).",
  s=A(r"S_\infty&=\frac{12}{1-\frac13}=18",r"S_\infty-S_n&=18\left(\tfrac13\right)^n\lt0.01",r"3^n&\gt1800",r"3^6&=729,\ 3^7=2187")+P(r"\(\boxed{18;\ n=7}\)")),
 dict(id="d57q5",sec="4D",kind="worded",tech="TF",q=r"Express \(\dfrac{5x+1}{(x-1)(x+2)}\) in partial fractions.",
  s=A(r"5x+1&=A(x+2)+B(x-1)",r"x=1&:6=3A\Rightarrow A=2",r"x=-2&:-9=-3B\Rightarrow B=3")+P(r"\(\boxed{\frac2{x-1}+\frac3{x+2}}\)")),
 dict(id="d57q6",sec="1A",kind="mc",tech="TF",q=r"\((2a^3)^2\times a^{-4}\) equals",opts=[r"\(2a^2\)",r"\(4a^2\)",r"\(4a^{10}\)",r"\(2a^{-2}\)",r"\(4a\)"],s=P(r"\(4a^6\cdot a^{-4}\). \(\boxed{\text{B}}\)")),
 dict(id="d57q7",sec="1B",kind="mc",tech="TF",q=r"\(0.000\,070\,5\) in standard form is",opts=[r"\(7.05\times10^{-4}\)",r"\(7.05\times10^{-5}\)",r"\(70.5\times10^{-6}\)",r"\(7.05\times10^{5}\)",r"\(705\times10^{-7}\)"],s=P(r"\(\boxed{\text{B}}\)")),
 dict(id="d57q8",sec="3B",kind="mc",tech="TF",q=r"The 20th term of \(5,9,13,\ldots\) is",opts=[r"\(80\)",r"\(81\)",r"\(85\)",r"\(77\)",r"\(84\)"],s=A(r"5+19\times4&=81")+P(r"\(\boxed{\text{B}}\)")),
 dict(id="d57q9",sec="2A",kind="mc",tech="TF",q=r"The number of elements in \(\{x\in\mathbb Z:-2\lt x\le3\}\) is",opts=[r"\(4\)",r"\(5\)",r"\(6\)",r"\(3\)",r"infinite"],s=P(r"\(\{-1,0,1,2,3\}\). \(\boxed{\text{B}}\)")),
 dict(id="d57q10",sec="4B",kind="mc",tech="TF",q=r"\(kx^2+4x+1=0\) has exactly one solution when \(k\) is",opts=[r"\(1\)",r"\(2\)",r"\(4\)",r"\(-4\)",r"\(16\)"],s=A(r"16-4k&=0")+P(r"\(\boxed{\text{C}}\)")),
 dict(id="d57q11",sec="3G",kind="ext",tech="CAS",min=20,q=r"<b>Extended response (CAS allowed).</b> A \$20 000 loan charges \(0.5\%\) interest per month, and \$400 is repaid at the end of each month. The balance after \(n\) months is \(t_n\), with \(t_0=20\,000\).",
  parts=[r"Write a recurrence relation for \(t_n\) and find \(t_1\) and \(t_2\).",r"Show that \(t_n=80\,000-60\,000(1.005)^n\) satisfies the recurrence and \(t_0\).",r"After how many months is the loan repaid?",r"Find the size of the final (smaller) payment and the total interest paid."],
  s=A(r"\text{a}\quad t_n&=1.005\,t_{n-1}-400",r"t_1&=19\,700,\quad t_2=19\,398.50",r"\text{b}\quad t_0&=80\,000-60\,000=20\,000",r"1.005\,t_{n-1}-400&=80\,400-60\,000(1.005)^n-400=t_n\ \checkmark",r"\text{c}\quad(1.005)^n&\ge\tfrac43\Rightarrow n\ge\frac{\ln\frac43}{\ln1.005}\approx57.7\Rightarrow\boxed{58\text{ months}}",r"\text{d}\quad t_{57}&\approx270.92,\quad\text{final}=1.005\times270.92\approx\boxed{\$272.27}",r"\text{total paid}&=57\times400+272.27=23\,072.27,\quad\text{interest}\approx\boxed{\$3072.27}")),
])

# ---------------- DAY 58: revise Ch 6-9 ----------------
LOOP = PRE("s ← 0\nfor i from 1 to 5\n    if i mod 2 = 1 then\n        s ← s + i²\n    end if\nend for\nprint s")
W[58] = dict(summary=REV, examples=[], qs=[
 dict(id="d58q1",sec="6C",kind="proof",tech="TF",q=r"Prove that \(\log_23\) is irrational.",
  s=P(r"Suppose \(\log_23=\frac pq\) with \(p,q\in\mathbb N\) (it is positive since \(3\gt1\)).")+A(r"2^{p/q}&=3\Rightarrow2^p=3^q")+P(r"The left side is even and the right side is odd, a contradiction. \(\boxed{\log_23\text{ is irrational}}\)")),
 dict(id="d58q2",sec="6F",kind="proof",tech="TF",q=r"Prove by induction that \(1+3+5+\cdots+(2n-1)=n^2\) for all \(n\in\mathbb N\).",
  s=P(r"\(n=1\): \(1=1^2\). Assume \(1+3+\cdots+(2k-1)=k^2\).")+A(r"1+\cdots+(2k-1)+(2k+1)&=k^2+2k+1=(k+1)^2")+P(r"\(\boxed{\text{True for all }n\in\mathbb N}\)")),
 dict(id="d58q3",sec="7E",kind="worded",tech="TF",q=r"Show that \([(p\to q)\wedge\neg q]\to\neg p\) is a tautology, and name the argument form.",
  s=P(r"The implication can only be false if the premise is true and \(\neg p\) is false, i.e. \(p\) is T, \(q\) is F and \(p\to q\) is T. But with \(p\) T and \(q\) F, \(p\to q\) is F. So that row cannot occur and the statement is always true. \(\boxed{\text{Tautology; modus tollens}}\)")),
 dict(id="d58q4",sec="8C",kind="worded",tech="TF",q=r"Trace this algorithm and state the output."+LOOP,
  s=A(r"i=1&:s=1",r"i=3&:s=1+9=10",r"i=5&:s=10+25=35")+P(r"Even \(i\) are skipped. \(\boxed{35}\)")),
 dict(id="d58q5",sec="9D",kind="worded",tech="TF",q=r"How many arrangements are there of the letters of MISSISSIPPI? In how many are the four S's together?",
  s=A(r"\frac{11!}{4!\,4!\,2!}&=34\,650&&\text{I}\times4,\ \text{S}\times4,\ \text{P}\times2",r"\text{block SSSS}&:\frac{8!}{4!\,2!}=840")+P(r"\(\boxed{34\,650;\ 840}\)")),
 dict(id="d58q6",sec="6B",kind="mc",tech="TF",q=r"The contrapositive of “if \(x\gt2\) then \(x^2\gt4\)” is",opts=[r"if \(x^2\gt4\) then \(x\gt2\)",r"if \(x^2\le4\) then \(x\le2\)",r"if \(x\le2\) then \(x^2\le4\)",r"\(x\gt2\) and \(x^2\le4\)",r"if \(x^2\lt4\) then \(x\lt2\)"],s=P(r"\(\boxed{\text{B}}\)")),
 dict(id="d58q7",sec="6E",kind="mc",tech="TF",q=r"The negation of “for all \(n\in\mathbb N\), \(n^2\ge n\)” is",opts=[r"for all \(n\), \(n^2\lt n\)",r"there exists \(n\) with \(n^2\lt n\)",r"there exists \(n\) with \(n^2\ge n\)",r"for no \(n\), \(n^2\ge n\)",r"for all \(n\), \(n^2\le n\)"],s=P(r"\(\boxed{\text{B}}\)")),
 dict(id="d58q8",sec="7A",kind="mc",tech="TF",q=r"\((A\cup B)'\) equals",opts=[r"\(A'\cup B'\)",r"\(A'\cap B'\)",r"\(A\cap B\)",r"\(A'\cap B\)",r"\(\varnothing\)"],s=P(r"De Morgan's law. \(\boxed{\text{B}}\)")),
 dict(id="d58q9",sec="9C",kind="mc",tech="TF",q=r"Five people sit in a row and two particular people must sit together. The number of arrangements is",opts=[r"\(24\)",r"\(48\)",r"\(120\)",r"\(12\)",r"\(96\)"],s=A(r"4!\times2!&=48")+P(r"\(\boxed{\text{B}}\)")),
 dict(id="d58q10",sec="9F",kind="mc",tech="TF",q=r"The number of ways to choose \(2\) of \(6\) boys and \(2\) of \(4\) girls is",opts=[r"\(21\)",r"\(90\)",r"\(210\)",r"\(30\)",r"\(360\)"],s=A(r"15\times6&=90")+P(r"\(\boxed{\text{B}}\)")),
 dict(id="d58q11",sec="6F",kind="ext",tech="TF",min=20,q=r"<b>Extended response.</b>",
  parts=[r"Check that \(5^n-1\) is divisible by \(4\) for \(n=1,2,3\).",r"Prove by induction that \(4\mid5^n-1\) for all \(n\in\mathbb N\).",r"Hence show that \(5^n+3\) is divisible by \(4\).",r"Give a counterexample to “\(5^n-1\) is divisible by \(8\) for all \(n\in\mathbb N\)”."],
  s=A(r"\text{a}\quad&4,\ 24,\ 124\ \text{are all multiples of }4",r"\text{b}\quad&\text{assume }5^k-1=4m",r"5^{k+1}-1&=5\cdot5^k-1=5(4m+1)-1=20m+4=4(5m+1)",r"\text{c}\quad5^n+3&=(5^n-1)+4,\ \text{a sum of multiples of }4",r"\text{d}\quad n=1&:5-1=4,\ \text{not divisible by }8")+P(r"\(\boxed{\text{Proved; counterexample }n=1}\)")),
])

# ---------------- DAY 59: revise Ch 11, 12, 14 ----------------
W[59] = dict(summary=REV, examples=[], qs=[
 dict(id="d59q1",sec="11D",kind="worded",tech="TF",q=r"Let \(A="+M([[1,2],[3,4]])+r"\) and \(B="+M([[5,6]])+r"\). Solve \(XA=B\).",
  s=A(r"A^{-1}&=-\tfrac12"+M([[4,-2],[-3,1]])+"="+M([[-2,1],[r"\frac32",r"-\frac12"]]),r"X&=BA^{-1}="+M([["-10+9","5-3"]])+"=\\boxed{"+M([[-1,2]])+"}")+P(r"Multiply on the <i>right</i>, because \(A\) is on the right of \(X\). Check: \([-1+6,\ -2+8]=[5,6]\).")),
 dict(id="d59q2",sec="11G",kind="worded",tech="CAS",q=r"Use a matrix method to solve \(x+2y+z=8,\ 2x-y+3z=9,\ 3x+y-z=2\).",
  s=A(r""+M([[1,2,1],[2,-1,3],[3,1,-1]])+M([["x"],["y"],["z"]])+"&="+M([[8],[9],[2]]),r"X&=A^{-1}K=\boxed{"+M([[1],[2],[3]])+"}")+P(r"Check the third equation: \(3+2-3=2\).")),
 dict(id="d59q3",sec="12C",kind="worded",tech="TF",q=r"Does \(K_{2,3}\) have an Euler circuit, an Euler trail, or a Hamiltonian cycle? Explain.",
  s=P(r"The two vertices on the small side have degree \(3\) and the three on the other side have degree \(2\). Exactly two odd vertices: an Euler trail but no Euler circuit. A Hamiltonian cycle in a bipartite graph alternates sides, so needs equal sides, \(2\ne3\). \(\boxed{\text{Euler trail only}}\)")),
 dict(id="d59q4",sec="12F",kind="worded",tech="TF",q=r"A tree has \(8\) vertices: three of degree \(3\) and the rest of degree \(1\) or \(2\). How many leaves does it have?",
  s=A(r"\sum\deg&=2(8-1)=14",r"9+L+2(5-L)&=14",r"L&=5")+P(r"\(\boxed{5\text{ leaves}}\)")),
 dict(id="d59q5",sec="14B",kind="worded",tech="TF",q=r"A fair four-sided die shows \(1,2,3,4\). Find the mean and variance of one roll, then the mean and sd of the total of \(20\) rolls.",
  s=A(r"\mu&=2.5,\quad E(X^2)=\tfrac{1+4+9+16}4=7.5",r"\sigma^2&=7.5-6.25=1.25",r"E(T)&=50,\quad\operatorname{Var}(T)=25,\quad\operatorname{sd}=5")+P(r"\(\boxed{2.5,\ 1.25;\ 50,\ 5}\)")),
 dict(id="d59q6",sec="11D",kind="mc",tech="TF",q=r"\(\det"+M([[2,-1],[4,3]])+r"\) is",opts=[r"\(2\)",r"\(10\)",r"\(-10\)",r"\(6\)",r"\(14\)"],s=P(r"\(6+4\). \(\boxed{\text{B}}\)")),
 dict(id="d59q7",sec="12E",kind="mc",tech="TF",q=r"A simple graph with degree sequence \(4,4,4,4,4\) has how many edges?",opts=[r"\(5\)",r"\(10\)",r"\(20\)",r"\(4\)",r"\(8\)"],s=P(r"It is \(K_5\). \(\boxed{\text{B}}\)")),
 dict(id="d59q8",sec="14A",kind="mc",tech="TF",q=r"\(P(X=0)=P(X=10)=0.5\). \(\operatorname{sd}(X)\) is",opts=[r"\(5\)",r"\(25\)",r"\(10\)",r"\(\sqrt5\)",r"\(50\)"],s=A(r"\operatorname{Var}&=50-25=25")+P(r"\(\boxed{\text{A}}\)")),
 dict(id="d59q9",sec="11C",kind="mc",tech="TF",q=r"\(A\) is \(2\times3\) and \(AB\) is \(2\times5\). \(B\) is",opts=[r"\(3\times5\)",r"\(5\times3\)",r"\(2\times5\)",r"\(3\times2\)",r"\(5\times2\)"],s=P(r"\(\boxed{\text{A}}\)")),
 dict(id="d59q10",sec="12G",kind="mc",tech="TF",q=r"A connected planar graph has \(5\) vertices and \(6\) faces. How many edges?",opts=[r"\(7\)",r"\(9\)",r"\(11\)",r"\(13\)",r"\(3\)"],s=A(r"5-e+6&=2")+P(r"\(\boxed{\text{B}}\)")),
 dict(id="d59q11",sec="14A",kind="ext",tech="CAS",min=20,q=r"<b>Extended response (CAS allowed).</b> A fete game costs \$2. Two fair dice are rolled: a total of \(12\) wins \$20, a total of \(7\) wins \$5, anything else wins nothing. Let \(W\) be the winnings.",
  parts=[r"Write the distribution of \(W\).",r"Find \(E(W)\) and the player's expected profit per game.",r"Find \(\operatorname{sd}(W)\).",r"Over \(100\) independent games, find the mean and sd of the player's total profit."],
  s=A(r"\text{a}\quad W&:20,\ 5,\ 0\quad\text{with }P=\tfrac1{36},\ \tfrac6{36},\ \tfrac{29}{36}",r"\text{b}\quad E(W)&=\tfrac{20+30}{36}=\tfrac{25}{18}\approx1.39,\quad\text{profit}\approx\boxed{-\$0.61}",r"\text{c}\quad E(W^2)&=\tfrac{400+150}{36}=\tfrac{275}{18}",r"\operatorname{Var}&=\tfrac{275}{18}-\tfrac{625}{324}=\tfrac{4325}{324},\quad\operatorname{sd}\approx\boxed{3.65}",r"\text{d}\quad E&=100(-0.611)\approx\boxed{-\$61.11},\quad\operatorname{sd}=\sqrt{100}\times3.65\approx\boxed{\$36.54}")),
])

# ---------------- DAY 60: revise Ch 15-17 ----------------
W[60] = dict(summary=REV, examples=[], qs=[
 dict(id="d60q1",sec="15C",kind="worded",tech="TF",q=r"In \(\triangle ABC\), \(a=9\), \(b=7\) and \(C=60^\circ\). Find \(c\) and the area exactly.",
  s=A(r"c^2&=81+49-2(9)(7)\tfrac12=67\Rightarrow c=\sqrt{67}",r"\text{Area}&=\tfrac12(9)(7)\tfrac{\sqrt3}2=\tfrac{63\sqrt3}4")+P(r"\(\boxed{\sqrt{67};\ \tfrac{63\sqrt3}4}\)")),
 dict(id="d60q2",sec="15E",kind="worded",tech="TF",q=r"A sector has perimeter \(20\) cm. Find the radius and angle that give the largest area, and that area.",
  s=A(r"r\theta+2r&=20\Rightarrow r\theta=20-2r",r"A&=\tfrac12r^2\theta=\tfrac12r(20-2r)=10r-r^2",r"&=25-(r-5)^2&&\text{complete the square}",r"r&=5,\ \theta=\tfrac{10}5=2")+P(r"\(\boxed{r=5\text{ cm},\ \theta=2,\ A=25\text{ cm}^2}\)")),
 dict(id="d60q3",sec="16B",kind="worded",tech="TF",q=r"Solve \(\sin2x=\cos x\) for \(x\in[0,2\pi]\).",
  s=A(r"2\sin x\cos x-\cos x&=0",r"\cos x(2\sin x-1)&=0",r"&\boxed{x=\tfrac\pi6,\ \tfrac\pi2,\ \tfrac{5\pi}6,\ \tfrac{3\pi}2}")+P(r"Do not divide by \(\cos x\): that loses the solutions \(\frac\pi2,\frac{3\pi}2\).")),
 dict(id="d60q4",sec="17A",kind="worded",tech="TF",q=r"State the domain and range of \(y=2\sin^{-1}(x-1)\) and solve \(2\sin^{-1}(x-1)=\frac\pi3\).",
  s=A(r"\text{dom}&:[0,2],\quad\text{ran}:[-\pi,\pi]",r"\sin^{-1}(x-1)&=\tfrac\pi6\Rightarrow x-1=\tfrac12")+P(r"\(\boxed{x=\tfrac32}\)")),
 dict(id="d60q5",sec="17I",kind="worded",tech="TF",q=r"Find the Cartesian equation of \(x=4\cos t-1,\ y=2\sin t+3\) and name the curve.",
  s=A(r"\cos t&=\tfrac{x+1}4,\quad\sin t=\tfrac{y-3}2")+P(r"\(\boxed{\frac{(x+1)^2}{16}+\frac{(y-3)^2}4=1}\), an ellipse with centre \((-1,3)\).")),
 dict(id="d60q6",sec="15A",kind="mc",tech="TF",q=r"\(\sin120^\circ\) equals",opts=[r"\(\frac12\)",r"\(-\frac12\)",r"\(\frac{\sqrt3}2\)",r"\(-\frac{\sqrt3}2\)",r"\(\sqrt3\)"],s=P(r"\(\boxed{\text{C}}\)")),
 dict(id="d60q7",sec="16B",kind="mc",tech="TF",q=r"Which is an identity?",opts=[r"\(\cos2x=1-2\sin^2x\)",r"\(\cos2x=2\cos x\)",r"\(\sin2x=2\sin x\)",r"\(\cos2x=1-\sin^2x\)",r"\(\tan2x=2\tan x\)"],s=P(r"\(\boxed{\text{A}}\)")),
 dict(id="d60q8",sec="17C",kind="mc",tech="TF",q=r"The period of \(y=\sec x\) is",opts=[r"\(\pi\)",r"\(2\pi\)",r"\(\frac\pi2\)",r"\(4\pi\)",r"it is not periodic"],s=P(r"\(\boxed{\text{B}}\)")),
 dict(id="d60q9",sec="17F",kind="mc",tech="TF",q=r"The focus of \(x^2=4y\) is",opts=[r"\((1,0)\)",r"\((0,1)\)",r"\((0,4)\)",r"\((0,-1)\)",r"\((4,0)\)"],s=P(r"\(4a=4\Rightarrow a=1\). \(\boxed{\text{B}}\)")),
 dict(id="d60q10",sec="17J",kind="mc",tech="TF",q=r"The polar point \((2,\pi)\) in Cartesian form is",opts=[r"\((2,0)\)",r"\((-2,0)\)",r"\((0,2)\)",r"\((0,-2)\)",r"\((2,\pi)\)"],s=P(r"\(\boxed{\text{B}}\)")),
 dict(id="d60q11",sec="16C",kind="ext",tech="TF",min=20,q=r"<b>Extended response.</b> Let \(f(x)=\cos x+\sqrt3\sin x\) for \(x\in[0,2\pi]\).",
  parts=[r"Write \(f(x)\) in the form \(R\cos(x-\alpha)\).",r"Find the range of \(g(x)=\dfrac1{f(x)}\).",r"Find the vertical asymptotes of \(y=g(x)\).",r"Solve \(|f(x)|=1\)."],
  s=A(r"\text{a}\quad R&=2,\ \cos\alpha=\tfrac12,\ \sin\alpha=\tfrac{\sqrt3}2\Rightarrow\boxed{f(x)=2\cos\left(x-\tfrac\pi3\right)}",r"\text{b}\quad f&\in[-2,2]\Rightarrow g\in\boxed{\left(-\infty,-\tfrac12\right]\cup\left[\tfrac12,\infty\right)}",r"\text{c}\quad\cos\left(x-\tfrac\pi3\right)&=0\Rightarrow\boxed{x=\tfrac{5\pi}6,\ \tfrac{11\pi}6}",r"\text{d}\quad\cos\left(x-\tfrac\pi3\right)&=\pm\tfrac12,\quad x-\tfrac\pi3\in\left[-\tfrac\pi3,\tfrac{5\pi}3\right]",r"x-\tfrac\pi3&=-\tfrac\pi3,\ \tfrac\pi3,\ \tfrac{2\pi}3,\ \tfrac{4\pi}3,\ \tfrac{5\pi}3",r"x&=\boxed{0,\ \tfrac{2\pi}3,\ \pi,\ \tfrac{5\pi}3,\ 2\pi}")),
])

# ---------------- DAY 61: revise Ch 18, 20, 21, 23 ----------------
W[61] = dict(summary=REV, examples=[], qs=[
 dict(id="d61q1",sec="18E",kind="worded",tech="TF",q=r"Solve \(z^3+8=0\) over \(\mathbb C\).",
  s=A(r"(z+2)(z^2-2z+4)&=0",r"(z-1)^2&=-3",r"&\boxed{z=-2,\ 1\pm\sqrt3\,i}")),
 dict(id="d61q2",sec="18F",kind="worded",tech="TF",q=r"Use polar form to evaluate \((\sqrt3+i)^6\).",
  s=A(r"\sqrt3+i&=2\operatorname{cis}\tfrac\pi6",r"(\sqrt3+i)^6&=64\operatorname{cis}\pi=\boxed{-64}")),
 dict(id="d61q3",sec="20F",kind="worded",tech="TF",q=r"Find the image of \(y=x^2\) under rotation by \(90^\circ\) anticlockwise about the origin.",
  s=A(r"x'&=-y,\ y'=x\Rightarrow x=y',\ y=-x'",r"-x'&=y'^2")+P(r"\(\boxed{x=-y^2}\)")),
 dict(id="d61q4",sec="21E",kind="worded",tech="TF",q=r"Show that \(A(1,1)\), \(B(4,3)\), \(C(6,0)\) form a right angle at \(B\), and find the area of the triangle.",
  s=A(r"\vec{BA}&=-3i-2j,\quad\vec{BC}=2i-3j",r"\vec{BA}\cdot\vec{BC}&=-6+6=0",r"\text{Area}&=\tfrac12\sqrt{13}\sqrt{13}=\tfrac{13}2")+P(r"\(\boxed{\tfrac{13}2}\)")),
 dict(id="d61q5",sec="23C",kind="worded",tech="TF",q=r"A particle leaves the origin at \(8\) m/s with constant acceleration \(-2\) m/s². When does it return to the origin, and how far has it travelled?",
  s=A(r"x&=8t-t^2=0\Rightarrow t=8",r"v=0\text{ at }t&=4,\ x(4)=16")+P(r"\(\boxed{t=8\text{ s},\ 32\text{ m}}\)")),
 dict(id="d61q6",sec="18B",kind="mc",tech="TF",q=r"\(\dfrac{1+i}{1-i}\) equals",opts=[r"\(1\)",r"\(i\)",r"\(-i\)",r"\(2i\)",r"\(\frac{1+i}{2}\)"],s=A(r"\frac{(1+i)^2}{2}&=\frac{2i}2")+P(r"\(\boxed{\text{B}}\)")),
 dict(id="d61q7",sec="20C",kind="mc",tech="TF",q=r"The matrix of rotation by \(180^\circ\) is",opts=[r"\("+M([[-1,0],[0,-1]])+r"\)",r"\("+M([[0,-1],[1,0]])+r"\)",r"\("+M([[1,0],[0,-1]])+r"\)",r"\("+M([[-1,0],[0,1]])+r"\)",r"\("+M([[0,1],[1,0]])+r"\)"],s=P(r"\(\boxed{\text{A}}\)")),
 dict(id="d61q8",sec="21I",kind="mc",tech="TF",q=r"\(|2i-j+2k|\) is",opts=[r"\(3\)",r"\(9\)",r"\(5\)",r"\(\sqrt5\)",r"\(1\)"],s=P(r"\(\boxed{\text{A}}\)")),
 dict(id="d61q9",sec="21D",kind="mc",tech="TF",q=r"The scalar resolute of \(2i+j\) in the direction of \(i+j\) is",opts=[r"\(3\)",r"\(\frac3{\sqrt2}\)",r"\(\frac32\)",r"\(\sqrt5\)",r"\(\frac{3}{2}(i+j)\)"],s=P(r"\(\boxed{\text{B}}\)")),
 dict(id="d61q10",sec="23A",kind="mc",tech="TF",q=r"If \(x=3t^2-t^3\), the velocity at \(t=2\) is",opts=[r"\(0\)",r"\(4\)",r"\(-4\)",r"\(12\)",r"\(6\)"],s=A(r"v&=6t-3t^2=12-12")+P(r"\(\boxed{\text{A}}\)")),
 dict(id="d61q11",sec="21F",kind="ext",tech="CAS",min=20,q=r"<b>Extended response (CAS allowed).</b> A lighthouse is at the origin. A boat's position after \(t\) hours is \(r(t)=(2+4t)i+(-3+3t)j\) km.",
  parts=[r"Find the boat's speed and the true bearing of its course.",r"Find when the boat is closest to the lighthouse and that distance.",r"When is the boat due east of the lighthouse, and how far away?",r"Find the boat's distance from the lighthouse after \(2\) hours."],
  s=A(r"\text{a}\quad v&=4i+3j,\ |v|=\boxed{5\text{ km/h}},\ \text{bearing }\tan^{-1}\tfrac43\approx\boxed{053.1^\circ\mathrm T}",r"\text{b}\quad r\cdot v&=4(2+4t)+3(-3+3t)=25t-1=0\Rightarrow t=0.04",r"r(0.04)&=2.16i-2.88j,\quad|r|=\boxed{3.6\text{ km}}",r"\text{c}\quad-3+3t&=0\Rightarrow t=1,\ r=6i:\ \boxed{6\text{ km}}",r"\text{d}\quad r(2)&=10i+3j,\quad|r|=\boxed{\sqrt{109}\approx10.44\text{ km}}")),
])

# ---------------- DAY 62: practice exam ----------------
W[62] = dict(
summary=r"""<p><b>Practice exam.</b> Section A is technology-free (about 50 minutes, notes closed). Section B allows CAS (about 60 minutes, one page of notes). Time yourself, do both sections before opening any solution, then mark honestly and flag every question you lost marks on.</p>""",
examples=[],
qs=[
 dict(id="d62q1",sec="Exam A",kind="drill",tech="TF",q=r"<b>Section A (technology-free).</b> Question 1.",
  parts=[r"Evaluate \(\binom83\).",r"Find \(\det"+M([[3,-1],[2,4]])+r"\).",r"Give the exact value of \(\cos\frac{7\pi}6\)."],
  s=A(r"\text{a}\quad\frac{8\times7\times6}{6}&=\boxed{56}",r"\text{b}\quad12+2&=\boxed{14}",r"\text{c}\quad&\boxed{-\tfrac{\sqrt3}2}&&\text{Q3}")),
 dict(id="d62q2",sec="Exam A",kind="proof",tech="TF",q=r"Question 2. Prove by induction that \(n!\ge2^{n-1}\) for all \(n\in\mathbb N\).",
  s=P(r"\(n=1\): \(1\ge1\). Assume \(k!\ge2^{k-1}\).")+A(r"(k+1)!&=(k+1)k!\ge(k+1)2^{k-1}\ge2\cdot2^{k-1}=2^k&&k+1\ge2")+P(r"\(\boxed{\text{True for all }n\in\mathbb N}\)")),
 dict(id="d62q3",sec="Exam A",kind="worded",tech="TF",q=r"Question 3. Solve \(2\cos^2x+3\sin x=3\) for \(x\in[0,2\pi]\).",
  s=A(r"2-2\sin^2x+3\sin x-3&=0",r"2\sin^2x-3\sin x+1&=0",r"(2\sin x-1)(\sin x-1)&=0",r"x&=\boxed{\tfrac\pi6,\ \tfrac\pi2,\ \tfrac{5\pi}6}")),
 dict(id="d62q4",sec="Exam A",kind="worded",tech="TF",q=r"Question 4. Let \(z=1-i\). Write \(z\) in polar form and find \(z^4\).",
  s=A(r"z&=\sqrt2\operatorname{cis}\left(-\tfrac\pi4\right)",r"z^4&=4\operatorname{cis}(-\pi)=\boxed{-4}")),
 dict(id="d62q5",sec="Exam A",kind="worded",tech="TF",q=r"Question 5. Find the unit vectors perpendicular to \(3i-4j\).",
  s=A(r"(3i-4j)\cdot(4i+3j)&=0,\quad|4i+3j|=5")+P(r"\(\boxed{\pm\tfrac15(4i+3j)}\)")),
 dict(id="d62q6",sec="Exam B",kind="mc",tech="CAS",q=r"<b>Section B (CAS allowed).</b> Question 6. If \(\operatorname{Var}(X)=2\), then \(\operatorname{Var}(3X+2)\) is",opts=[r"\(6\)",r"\(8\)",r"\(18\)",r"\(20\)",r"\(11\)"],s=P(r"\(9\times2\). \(\boxed{\text{C}}\)")),
 dict(id="d62q7",sec="Exam B",kind="mc",tech="CAS",q=r"Question 7. The number of edges of a tree with \(12\) vertices is",opts=[r"\(12\)",r"\(11\)",r"\(13\)",r"\(24\)",r"\(66\)"],s=P(r"\(\boxed{\text{B}}\)")),
 dict(id="d62q8",sec="Exam B",kind="mc",tech="CAS",q=r"Question 8. \(p\to q\) is false exactly when",opts=[r"\(p\) T, \(q\) T",r"\(p\) T, \(q\) F",r"\(p\) F, \(q\) T",r"\(p\) F, \(q\) F",r"never"],s=P(r"\(\boxed{\text{B}}\)")),
 dict(id="d62q9",sec="Exam B",kind="mc",tech="CAS",q=r"Question 9. The sum to infinity of \(8-4+2-1+\cdots\) is",opts=[r"\(16\)",r"\(\frac{16}3\)",r"\(\frac{8}3\)",r"\(5\)",r"it does not exist"],s=A(r"\frac8{1+\frac12}&=\tfrac{16}3")+P(r"\(\boxed{\text{B}}\)")),
 dict(id="d62q10",sec="Exam B",kind="mc",tech="CAS",q=r"Question 10. The image of \((2,3)\) under reflection in \(y=x\) is",opts=[r"\((2,-3)\)",r"\((-2,3)\)",r"\((3,2)\)",r"\((-3,-2)\)",r"\((3,-2)\)"],s=P(r"\(\boxed{\text{C}}\)")),
 dict(id="d62q11",sec="Exam B",kind="ext",tech="CAS",min=20,q=r"Question 11 (extended response). A theatre sells adult, child and concession tickets at \(a\), \(c\) and \(s\) dollars. Group 1 buys \(2\) adult, \(3\) child and \(1\) concession ticket for \$105; group 2 buys \(1,2,2\) for \$75; group 3 buys \(3,1,1\) for \$100.",
  parts=[r"Write the system as a matrix equation \(AX=K\).",r"Show that \(\det A\ne0\) and explain what this means.",r"Find the ticket prices.",r"Group 4 pays \$95 for \(x\) adult tickets and \(2\) concession tickets. Find \(x\)."],
  s=A(r"\text{a}\quad"+M([[2,3,1],[1,2,2],[3,1,1]])+M([["a"],["c"],["s"]])+"&="+M([[105],[75],[100]]),r"\text{b}\quad\det A&=2(2-2)-3(1-6)+1(1-6)=0+15-5=10\ne0")+P(r"So \(A^{-1}\) exists and the solution is unique.")+A(r"\text{c}\quad X&=A^{-1}K=\boxed{"+M([[25],[15],[10]])+"}",r"\text{d}\quad25x+20&=95\Rightarrow\boxed{x=3}")),
 dict(id="d62q12",sec="Exam B",kind="ext",tech="CAS",min=20,q=r"Question 12 (extended response). A particle moves in a line with position \(x=t^3-9t^2+24t\) m for \(t\in[0,5]\) s.",
  parts=[r"Find \(v(t)\) and \(a(t)\).",r"Find when the particle is at rest, its positions then, and its acceleration then.",r"Find the distance travelled in the \(5\) seconds.",r"Find the average velocity over the \(5\) seconds."],
  s=A(r"\text{a}\quad v&=3t^2-18t+24=3(t-2)(t-4),\quad a=6t-18",r"\text{b}\quad t=2&:x=20,\ a=-6;\quad t=4:x=16,\ a=6",r"\text{c}\quad x(0)&=0,\ x(5)=125-225+120=20",r"\text{distance}&=20+4+4=\boxed{28\text{ m}}",r"\text{d}\quad\tfrac{20-0}{5}&=\boxed{4\text{ m/s}}")),
])

# ---------------- DAY 63: final consolidation ----------------
W[63] = dict(
summary=r"""<p>Final consolidation: redo everything still flagged (including what you lost marks on in the exam), then finish with this short mixed set across the course.</p>""",
examples=[],
qs=[
 dict(id="d63q1",sec="1A",kind="drill",tech="TF",q=r"Simplify \(2^{-3}\times4^2\).",s=A(r"\tfrac18\times16&=\boxed{2}")),
 dict(id="d63q2",sec="18A",kind="drill",tech="TF",q=r"Evaluate \(i^{100}\).",s=A(r"(i^4)^{25}&=\boxed{1}")),
 dict(id="d63q3",sec="3C",kind="worded",tech="TF",q=r"Find the sum of the first \(20\) terms of \(3+7+11+\cdots\).",s=A(r"S_{20}&=\tfrac{20}2\left[2(3)+19(4)\right]=10\times82=\boxed{820}")),
 dict(id="d63q4",sec="21I",kind="worded",tech="TF",q=r"Find the angle between \(i+2j+2k\) and \(2i-2j+k\).",s=A(r"2-4+2&=0")+P(r"\(\boxed{90^\circ}\)")),
 dict(id="d63q5",sec="9C",kind="worded",tech="TF",q=r"How many 4-digit PINs (digits 0–9, leading zero allowed) have no repeated digit? How many have at least one repeated digit?",
  s=A(r"10\times9\times8\times7&=5040",r"10^4-5040&=4960")+P(r"\(\boxed{5040;\ 4960}\)")),
 dict(id="d63q6",sec="16B",kind="worded",tech="TF",q=r"Solve \(\tan2x=\sqrt3\) for \(x\in[0,\pi]\).",
  s=A(r"2x&\in[0,2\pi]:\ 2x=\tfrac\pi3,\ \tfrac{4\pi}3",r"x&=\boxed{\tfrac\pi6,\ \tfrac{2\pi}3}")+P(r"Check that \(\tan 2x\) is defined at both: yes.")),
])
