# Week 9 content (Days 57-63): revision, practice exam, final consolidation.
from common import A, P, M, PRE
W = {}

REV = r"""<p>Revision day: no new content. Work through the set without notes first, then check every solution and flag anything you got wrong; flagged questions return on Day 63.</p>"""

# ---------------- DAY 57: revise Ch 1-4 ----------------
W[57] = dict(summary=REV, examples=[], qs=[
 dict(id="d57q1",sec="1G",kind="worded",tech="TF",q=r"Simplify \(\dfrac3{x-2}-\dfrac2{x+1}\).",
  s=A(r"\dfrac3{x-2}-\dfrac2{x+1}&=\frac{3(x+1)-2(x-2)}{(x-2)(x+1)}&&\text{common denominator}",
      r"&=\frac{3x+3-2x+4}{(x-2)(x+1)}",
      r"&=\boxed{\frac{x+7}{(x-2)(x+1)}}")),
 dict(id="d57q2",sec="1E",kind="worded",tech="TF",q=r"Two adult tickets and three child tickets cost \$54. One adult and four child tickets cost \$47. Find the price of each.",
  s=A(r"2a+3c&=54",
      r"a+4c&=47",
      r"a&=47-4c",
      r"94-8c+3c&=54",
      r"c&=8",
      r"a&=15")+
    P(r"\(\boxed{\text{adult }\$15,\ \text{child }\$8}\)")),
 dict(id="d57q3",sec="2C",kind="worded",tech="TF",q=r"Rationalise \(\dfrac6{3-\sqrt3}\) and simplify \(\sqrt{48}-\sqrt{12}\).",
  s=A(r"\frac6{3-\sqrt3}&=\frac6{3-\sqrt3}\times\frac{3+\sqrt3}{3+\sqrt3}&&\text{multiply by the conjugate}",
      r"&=\frac{6(3+\sqrt3)}{9-3}",
      r"&=\boxed{3+\sqrt3}")+
    P(r"Take out the square factors.")+
    A(r"\sqrt{48}-\sqrt{12}&=\sqrt{16\times3}-\sqrt{4\times3}",
      r"&=4\sqrt3-2\sqrt3",
      r"&=\boxed{2\sqrt3}")),
 dict(id="d57q4",sec="3H",kind="worded",tech="TF",q=r"A geometric series has first term \(12\) and ratio \(\frac13\). Find its sum to infinity, and the least \(n\) for which \(S_\infty-S_n\lt0.01\).",
  s=A(r"S_\infty&=\frac{a}{1-r}",
      r"&=\frac{12}{1-\frac13}",
      r"&=18",
      r"S_n&=\frac{a(1-r^n)}{1-r}",
      r"&=18\left(1-\left(\tfrac13\right)^n\right)",
      r"S_\infty-S_n&=18\left(\tfrac13\right)^n",
      r"18\left(\tfrac13\right)^n&\lt0.01",
      r"3^n&\gt1800")+
    P(r"Test powers of \(3\).")+
    A(r"3^6&=729&&\text{too small}",
      r"3^7&=2187&&\text{greater than $1800$}")+
    P(r"\(\boxed{18;\ n=7}\)")),
 dict(id="d57q5",sec="4D",kind="worded",tech="TF",q=r"Express \(\dfrac{5x+1}{(x-1)(x+2)}\) in partial fractions.",
  s=A(r"\frac{5x+1}{(x-1)(x+2)}&=\frac A{x-1}+\frac B{x+2}",
      r"5x+1&=A(x+2)+B(x-1)&&\text{multiply by $(x-1)(x+2)$}",
      r"x=1:\ 6&=3A",
      r"A&=2",
      r"x=-2:\ -9&=-3B",
      r"B&=3")+
    P(r"\(\boxed{\frac2{x-1}+\frac3{x+2}}\)")),
 dict(id="d57q6",sec="1A",kind="mc",tech="TF",q=r"\((2a^3)^2\times a^{-4}\) equals",opts=[r"\(2a^2\)",r"\(4a^2\)",r"\(4a^{10}\)",r"\(2a^{-2}\)",r"\(4a\)"],s=A(r"(2a^3)^2\times a^{-4}&=4a^6\times a^{-4}",
      r"&=4a^{6-4}",
      r"&=4a^2")+
    P(r"\(\boxed{\text{B}}\)")),
 dict(id="d57q7",sec="1B",kind="mc",tech="TF",q=r"\(0.000\,070\,5\) in standard form is",opts=[r"\(7.05\times10^{-4}\)",r"\(7.05\times10^{-5}\)",r"\(70.5\times10^{-6}\)",r"\(7.05\times10^{5}\)",r"\(705\times10^{-7}\)"],s=P(r"Move the decimal point \(5\) places right to get a number between \(1\) and \(10\).")+
    A(r"0.000\,070\,5&=7.05\times10^{-5}")+
    P(r"\(\boxed{\text{B}}\)")),
 dict(id="d57q8",sec="3B",kind="mc",tech="TF",q=r"The 20th term of \(5,9,13,\ldots\) is",opts=[r"\(80\)",r"\(81\)",r"\(85\)",r"\(77\)",r"\(84\)"],s=P(r"It's arithmetic with \(a=5\) and \(d=4\).")+
    A(r"t_n&=a+(n-1)d",
      r"t_{20}&=5+19\times4",
      r"&=81")+
    P(r"\(\boxed{\text{B}}\)")),
 dict(id="d57q9",sec="2A",kind="mc",tech="TF",q=r"The number of elements in \(\{x\in\mathbb Z:-2\lt x\le3\}\) is",opts=[r"\(4\)",r"\(5\)",r"\(6\)",r"\(3\)",r"infinite"],s=P(r"List the integers. \(-2\) is not included, but \(3\) is.")+
    A(r"\{x\in\mathbb Z:-2\lt x\le3\}&=\{-1,0,1,2,3\}")+
    P(r"There are \(5\) elements.")+
    P(r"\(\boxed{\text{B}}\)")),
 dict(id="d57q10",sec="4B",kind="mc",tech="TF",q=r"\(kx^2+4x+1=0\) has exactly one solution when \(k\) is",opts=[r"\(1\)",r"\(2\)",r"\(4\)",r"\(-4\)",r"\(16\)"],s=P(r"Exactly one solution means \(\Delta=0\).")+
    A(r"b^2-4ac&=0",
      r"4^2-4(k)(1)&=0",
      r"16&=4k",
      r"k&=4")+
    P(r"\(\boxed{\text{C}}\)")),
 dict(id="d57q11",sec="3G",kind="ext",tech="CAS",min=20,q=r"<b>Extended response (CAS allowed).</b> A \$20 000 loan charges \(0.5\%\) interest per month, and \$400 is repaid at the end of each month. The balance after \(n\) months is \(t_n\), with \(t_0=20\,000\).",
  parts=[r"Write a recurrence relation for \(t_n\) and find \(t_1\) and \(t_2\).",r"Show that \(t_n=80\,000-60\,000(1.005)^n\) satisfies the recurrence and \(t_0\).",r"After how many months is the loan repaid?",r"Find the size of the final (smaller) payment and the total interest paid."],
  s=P(r"<b>a.</b>")+
    P(r"Interest multiplies the balance by \(1.005\), then \(\$400\) is repaid.")+
    A(r"t_n&=1.005\,t_{n-1}-400",
      r"t_1&=1.005(20\,000)-400",
      r"&=19\,700",
      r"t_2&=1.005(19\,700)-400",
      r"&=19\,398.50")+
    P(r"<b>b.</b>")+
    P(r"Check \(t_0\).")+
    A(r"t_0&=80\,000-60\,000(1.005)^0",
      r"&=20\,000")+
    P(r"Substitute the formula for \(t_{n-1}\) into the recurrence.")+
    A(r"1.005\,t_{n-1}-400&=1.005\left(80\,000-60\,000(1.005)^{n-1}\right)-400",
      r"&=80\,400-60\,000(1.005)^n-400",
      r"&=80\,000-60\,000(1.005)^n",
      r"&=t_n")+
    P(r"So the formula satisfies both, as required.")+
    P(r"<b>c.</b>")+
    P(r"The loan is repaid when \(t_n\le0\).")+
    A(r"80\,000-60\,000(1.005)^n&\le0",
      r"(1.005)^n&\ge\tfrac43",
      r"n&\ge\frac{\ln\frac43}{\ln1.005}",
      r"n&\ge57.68\ldots")+
    P(r"\(\boxed{58\text{ months}}\)")+
    P(r"<b>d.</b>")+
    P(r"The last payment clears the balance after month \(57\), with one more month of interest.")+
    A(r"t_{57}&\approx270.92",
      r"\text{final payment}&=1.005\times270.92",
      r"&\approx\boxed{\$272.27}",
      r"\text{total paid}&=57\times400+272.27",
      r"&=23\,072.27",
      r"\text{interest}&=23\,072.27-20\,000",
      r"&\approx\boxed{\$3072.27}")),
])

# ---------------- DAY 58: revise Ch 6-9 ----------------
LOOP = PRE("s ← 0\nfor i from 1 to 5\n    if i mod 2 = 1 then\n        s ← s + i²\n    end if\nend for\nprint s")
W[58] = dict(summary=REV, examples=[], qs=[
 dict(id="d58q1",sec="6C",kind="proof",tech="TF",q=r"Prove that \(\log_23\) is irrational.",
  s=P(r"Suppose \(\log_23=\frac pq\) with \(p,q\in\mathbb N\) (it is positive since \(3\gt1\)).")+
    A(r"2^{p/q}&=3",
      r"2^p&=3^q")+
    P(r"The left side is even and the right side is odd, a contradiction. \(\boxed{\log_23\text{ is irrational}}\)")),
 dict(id="d58q2",sec="6F",kind="proof",tech="TF",q=r"Prove by induction that \(1+3+5+\cdots+(2n-1)=n^2\) for all \(n\in\mathbb N\).",
  s=P(r"Let \(P(n)\) be the statement \(1+3+5+\cdots+(2n-1)=n^2\).")+
    P(r"Base case: show \(P(1)\) is true.")+
    A(r"\text{LHS}&=1",
      r"\text{RHS}&=1^2",
      r"&=1")+
    P(r"Assume \(P(k)\) is true for some \(k\in\mathbb N\).")+
    A(r"1+3+\cdots+(2k-1)&=k^2")+
    P(r"Show \(P(k+1)\) is true.")+
    A(r"1+3+\cdots+(2k-1)+(2k+1)&=k^2+(2k+1)&&\text{by the assumption}",
      r"&=(k+1)^2")+
    P(r"So if \(P(k)\) is true, then \(P(k+1)\) is true. \(P(1)\) is true, so by induction:")+
    P(r"\(\boxed{\text{True for all }n\in\mathbb N}\)")),
 dict(id="d58q3",sec="7E",kind="worded",tech="TF",q=r"Show that \([(p\to q)\wedge\neg q]\to\neg p\) is a tautology, and name the argument form.",
  s=P(r"The implication can only be false if the premise is true and \(\neg p\) is false, i.e. \(p\) is T, \(q\) is F and \(p\to q\) is T. But with \(p\) T and \(q\) F, \(p\to q\) is F. So that row cannot occur and the statement is always true. \(\boxed{\text{Tautology; modus tollens}}\)")),
 dict(id="d58q4",sec="8C",kind="worded",tech="TF",q=r"Trace this algorithm and state the output."+LOOP,
  s=P(r"\(s\) changes only when \(i\) is odd, so the even values of \(i\) are skipped.")+
    A(r"i=1:\ s&=0+1^2",
      r"&=1",
      r"i=2:\ s&=1&&\text{no change}",
      r"i=3:\ s&=1+3^2",
      r"&=10",
      r"i=4:\ s&=10&&\text{no change}",
      r"i=5:\ s&=10+5^2",
      r"&=35")+
    P(r"\(\boxed{35}\)")),
 dict(id="d58q5",sec="9D",kind="worded",tech="TF",q=r"How many arrangements are there of the letters of MISSISSIPPI? In how many are the four S's together?",
  s=P(r"MISSISSIPPI has \(11\) letters: four I, four S, two P and one M.")+
    A(r"\frac{11!}{4!\,4!\,2!}&=34\,650&&\text{divide by the repeats}")+
    P(r"For the four S's together, treat SSSS as one block. That leaves \(8\) items: the block, four I, two P and one M.")+
    A(r"\frac{8!}{4!\,2!}&=\frac{40\,320}{48}",
      r"&=840")+
    P(r"\(\boxed{34\,650;\ 840}\)")),
 dict(id="d58q6",sec="6B",kind="mc",tech="TF",q=r"The contrapositive of “if \(x\gt2\) then \(x^2\gt4\)” is",opts=[r"if \(x^2\gt4\) then \(x\gt2\)",r"if \(x^2\le4\) then \(x\le2\)",r"if \(x\le2\) then \(x^2\le4\)",r"\(x\gt2\) and \(x^2\le4\)",r"if \(x^2\lt4\) then \(x\lt2\)"],s=P(r"""The contrapositive of "if \(P\) then \(Q\)" is "if not \(Q\) then not \(P\)".""")+
    A(r"\text{not }(x^2\gt4)&:\ x^2\le4",
      r"\text{not }(x\gt2)&:\ x\le2")+
    P(r"""So it's "if \(x^2\le4\) then \(x\le2\)". (A is the converse, C is the inverse and D is the negation.)""")+
    P(r"\(\boxed{\text{B}}\)")),
 dict(id="d58q7",sec="6E",kind="mc",tech="TF",q=r"The negation of “for all \(n\in\mathbb N\), \(n^2\ge n\)” is",opts=[r"for all \(n\), \(n^2\lt n\)",r"there exists \(n\) with \(n^2\lt n\)",r"there exists \(n\) with \(n^2\ge n\)",r"for no \(n\), \(n^2\ge n\)",r"for all \(n\), \(n^2\le n\)"],s=P(r"""The negation of "for all \(n\), \(P(n)\)" is "there exists \(n\) with not \(P(n)\)".""")+
    A(r"\text{not }(n^2\ge n)&:\ n^2\lt n")+
    P(r"""So it's "there exists \(n\) with \(n^2\lt n\)".""")+
    P(r"\(\boxed{\text{B}}\)")),
 dict(id="d58q8",sec="7A",kind="mc",tech="TF",q=r"\((A\cup B)'\) equals",opts=[r"\(A'\cup B'\)",r"\(A'\cap B'\)",r"\(A\cap B\)",r"\(A'\cap B\)",r"\(\varnothing\)"],s=P(r"An element is outside \(A\cup B\) exactly when it's outside \(A\) and outside \(B\).")+
    A(r"(A\cup B)'&=A'\cap B'&&\text{De Morgan's law}")+
    P(r"\(\boxed{\text{B}}\)")),
 dict(id="d58q9",sec="9C",kind="mc",tech="TF",q=r"Five people sit in a row and two particular people must sit together. The number of arrangements is",opts=[r"\(24\)",r"\(48\)",r"\(120\)",r"\(12\)",r"\(96\)"],s=P(r"Treat the two people as one block, giving \(4\) items to arrange. The two can swap places inside the block.")+
    A(r"4!\times2!&=24\times2",
      r"&=48")+
    P(r"\(\boxed{\text{B}}\)")),
 dict(id="d58q10",sec="9F",kind="mc",tech="TF",q=r"The number of ways to choose \(2\) of \(6\) boys and \(2\) of \(4\) girls is",opts=[r"\(21\)",r"\(90\)",r"\(210\)",r"\(30\)",r"\(360\)"],s=A(r"\binom62\times\binom42&=15\times6&&\text{choose boys, then girls}",
      r"&=90")+
    P(r"\(\boxed{\text{B}}\)")),
 dict(id="d58q11",sec="6F",kind="ext",tech="TF",min=20,q=r"<b>Extended response.</b>",
  parts=[r"Check that \(5^n-1\) is divisible by \(4\) for \(n=1,2,3\).",r"Prove by induction that \(4\mid5^n-1\) for all \(n\in\mathbb N\).",r"Hence show that \(5^n+3\) is divisible by \(4\).",r"Give a counterexample to “\(5^n-1\) is divisible by \(8\) for all \(n\in\mathbb N\)”."],
  s=P(r"<b>a.</b>")+
    A(r"5^1-1&=4&&\text{$4\times1$}",
      r"5^2-1&=24&&\text{$4\times6$}",
      r"5^3-1&=124&&\text{$4\times31$}")+
    P(r"<b>b.</b>")+
    P(r"Base case: \(n=1\) is true from part a.")+
    P(r"Assume it's true for \(n=k\): \(5^k-1=4m\) for some \(m\in\mathbb Z\), so \(5^k=4m+1\).")+
    P(r"Show it's true for \(n=k+1\).")+
    A(r"5^{k+1}-1&=5\times5^k-1",
      r"&=5(4m+1)-1&&\text{by the assumption}",
      r"&=20m+4",
      r"&=4(5m+1)")+
    P(r"So \(4\mid5^{k+1}-1\). It's true for \(1\), so by induction it's true for all \(n\in\mathbb N\).")+
    P(r"<b>c.</b>")+
    A(r"5^n+3&=(5^n-1)+4")+
    P(r"\(5^n-1\) is a multiple of \(4\) by part b, and so is \(4\). The sum of two multiples of \(4\) is a multiple of \(4\).")+
    P(r"<b>d.</b>")+
    P(r"Let \(n=1\).")+
    A(r"5^1-1&=4&&\text{not divisible by $8$}")+
    P(r"\(\boxed{\text{Proved; counterexample }n=1}\)")),
])

# ---------------- DAY 59: revise Ch 11, 12, 14 ----------------
W[59] = dict(summary=REV, examples=[], qs=[
 dict(id="d59q1",sec="11D",kind="worded",tech="TF",q=r"Let \(A="+M([[1,2],[3,4]])+r"\) and \(B="+M([[5,6]])+r"\). Solve \(XA=B\).",
  s=A(r"A^{-1}&=-\tfrac12\begin{bmatrix}4&-2\\-3&1\end{bmatrix}",
      r"&=\begin{bmatrix}-2&1\\\frac32&-\frac12\end{bmatrix}",
      r"X&=BA^{-1}",
      r"&=\begin{bmatrix}-10+9&5-3\end{bmatrix}",
      r"&=\boxed{\begin{bmatrix}-1&2\end{bmatrix}}")+
    P(r"Multiply on the <i>right</i>, because \(A\) is on the right of \(X\). Check: \([-1+6,\ -2+8]=[5,6]\).")),
 dict(id="d59q2",sec="11G",kind="worded",tech="CAS",q=r"Use a matrix method to solve \(x+2y+z=8,\ 2x-y+3z=9,\ 3x+y-z=2\).",
  s=A(r"\begin{bmatrix}1&2&1\\2&-1&3\\3&1&-1\end{bmatrix}\begin{bmatrix}x\\y\\z\end{bmatrix}&=\begin{bmatrix}8\\9\\2\end{bmatrix}",
      r"X&=A^{-1}K",
      r"&=\boxed{\begin{bmatrix}1\\2\\3\end{bmatrix}}")+
    P(r"Check the third equation: \(3+2-3=2\).")),
 dict(id="d59q3",sec="12C",kind="worded",tech="TF",q=r"Does \(K_{2,3}\) have an Euler circuit, an Euler trail, or a Hamiltonian cycle? Explain.",
  s=P(r"The two vertices on the small side have degree \(3\) and the three on the other side have degree \(2\). Exactly two odd vertices: an Euler trail but no Euler circuit. A Hamiltonian cycle in a bipartite graph alternates sides, so needs equal sides, \(2\ne3\). \(\boxed{\text{Euler trail only}}\)")),
 dict(id="d59q4",sec="12F",kind="worded",tech="TF",q=r"A tree has \(8\) vertices: three of degree \(3\) and the rest of degree \(1\) or \(2\). How many leaves does it have?",
  s=P(r"A tree with \(8\) vertices has \(7\) edges.")+
    A(r"\sum\deg&=2\times7&&\text{handshaking lemma}",
      r"&=14")+
    P(r"Let \(L\) be the number of leaves (degree \(1\)). Three vertices have degree \(3\), so \(5-L\) have degree \(2\).")+
    A(r"3(3)+1(L)+2(5-L)&=14",
      r"19-L&=14",
      r"L&=5")+
    P(r"\(\boxed{5\text{ leaves}}\)")),
 dict(id="d59q5",sec="14B",kind="worded",tech="TF",q=r"A fair four-sided die shows \(1,2,3,4\). Find the mean and variance of one roll, then the mean and sd of the total of \(20\) rolls.",
  s=A(r"\mu&=2.5",
      r"E(X^2)&=\tfrac{1+4+9+16}4",
      r"&=7.5",
      r"\sigma^2&=7.5-6.25",
      r"&=1.25",
      r"E(T)&=50",
      r"\operatorname{Var}(T)&=25",
      r"\operatorname{sd}&=5")+
    P(r"\(\boxed{2.5,\ 1.25;\ 50,\ 5}\)")),
 dict(id="d59q6",sec="11D",kind="mc",tech="TF",q=r"\(\det"+M([[2,-1],[4,3]])+r"\) is",opts=[r"\(2\)",r"\(10\)",r"\(-10\)",r"\(6\)",r"\(14\)"],s=A(r"\det&=ad-bc",
      r"&=(2)(3)-(-1)(4)",
      r"&=6+4",
      r"&=10")+
    P(r"\(\boxed{\text{B}}\)")),
 dict(id="d59q7",sec="12E",kind="mc",tech="TF",q=r"A simple graph with degree sequence \(4,4,4,4,4\) has how many edges?",opts=[r"\(5\)",r"\(10\)",r"\(20\)",r"\(4\)",r"\(8\)"],s=A(r"\text{edges}&=\frac{\sum\deg}2&&\text{handshaking lemma}",
      r"&=\frac{5\times4}{2}",
      r"&=10")+
    P(r"(The graph is \(K_5\).)")+
    P(r"\(\boxed{\text{B}}\)")),
 dict(id="d59q8",sec="14A",kind="mc",tech="TF",q=r"\(P(X=0)=P(X=10)=0.5\). \(\operatorname{sd}(X)\) is",opts=[r"\(5\)",r"\(25\)",r"\(10\)",r"\(\sqrt5\)",r"\(50\)"],s=A(r"E(X)&=0(0.5)+10(0.5)",
      r"&=5",
      r"E(X^2)&=0^2(0.5)+10^2(0.5)",
      r"&=50",
      r"\operatorname{Var}(X)&=E(X^2)-[E(X)]^2",
      r"&=50-25",
      r"&=25",
      r"\operatorname{sd}(X)&=5")+
    P(r"\(\boxed{\text{A}}\)")),
 dict(id="d59q9",sec="11C",kind="mc",tech="TF",q=r"\(A\) is \(2\times3\) and \(AB\) is \(2\times5\). \(B\) is",opts=[r"\(3\times5\)",r"\(5\times3\)",r"\(2\times5\)",r"\(3\times2\)",r"\(5\times2\)"],s=P(r"Let \(B\) be \(m\times n\).")+
    A(r"(2\times3)(m\times n)&\ \text{gives}\ 2\times n")+
    P(r"The inner dimensions must match, so \(m=3\). The product is \(2\times5\), so \(n=5\).")+
    P(r"\(\boxed{\text{A}}\)")),
 dict(id="d59q10",sec="12G",kind="mc",tech="TF",q=r"A connected planar graph has \(5\) vertices and \(6\) faces. How many edges?",opts=[r"\(7\)",r"\(9\)",r"\(11\)",r"\(13\)",r"\(3\)"],s=A(r"v-e+f&=2&&\text{Euler's formula}",
      r"5-e+6&=2",
      r"e&=9")+
    P(r"\(\boxed{\text{B}}\)")),
 dict(id="d59q11",sec="14A",kind="ext",tech="CAS",min=20,q=r"<b>Extended response (CAS allowed).</b> A fete game costs \$2. Two fair dice are rolled: a total of \(12\) wins \$20, a total of \(7\) wins \$5, anything else wins nothing. Let \(W\) be the winnings.",
  parts=[r"Write the distribution of \(W\).",r"Find \(E(W)\) and the player's expected profit per game.",r"Find \(\operatorname{sd}(W)\).",r"Over \(100\) independent games, find the mean and sd of the player's total profit."],
  s=P(r"<b>a.</b>")+
    P(r"There are \(36\) equally likely outcomes. A total of \(12\) comes up once, and a total of \(7\) comes up \(6\) times.")+
    A(r"\Pr(W=20)&=\tfrac1{36}",
      r"\Pr(W=5)&=\tfrac6{36}",
      r"\Pr(W=0)&=\tfrac{29}{36}")+
    P(r"<b>b.</b>")+
    A(r"E(W)&=20\left(\tfrac1{36}\right)+5\left(\tfrac6{36}\right)+0",
      r"&=\tfrac{50}{36}",
      r"&=\tfrac{25}{18}",
      r"&\approx1.39",
      r"E(W-2)&=\tfrac{25}{18}-2&&\text{it costs $2$ dollars to play}",
      r"&\approx\boxed{-\$0.61}")+
    P(r"<b>c.</b>")+
    A(r"E(W^2)&=400\left(\tfrac1{36}\right)+25\left(\tfrac6{36}\right)",
      r"&=\tfrac{275}{18}",
      r"\operatorname{Var}(W)&=E(W^2)-[E(W)]^2",
      r"&=\tfrac{275}{18}-\tfrac{625}{324}",
      r"&=\tfrac{4325}{324}",
      r"\operatorname{sd}(W)&=\sqrt{\tfrac{4325}{324}}",
      r"&\approx\boxed{3.65}")+
    P(r"<b>d.</b>")+
    P(r"Let \(T\) be the total profit over \(100\) games.")+
    A(r"E(T)&=100\left(-\tfrac{11}{18}\right)",
      r"&\approx\boxed{-\$61.11}",
      r"\operatorname{Var}(T)&=100\times\tfrac{4325}{324}&&\text{independent games}",
      r"\operatorname{sd}(T)&=10\sqrt{\tfrac{4325}{324}}",
      r"&\approx\boxed{\$36.54}")),
])

# ---------------- DAY 60: revise Ch 15-17 ----------------
W[60] = dict(summary=REV, examples=[], qs=[
 dict(id="d60q1",sec="15C",kind="worded",tech="TF",q=r"In \(\triangle ABC\), \(a=9\), \(b=7\) and \(C=60^\circ\). Find \(c\) and the area exactly.",
  s=A(r"c^2&=81+49-2(9)(7)\tfrac12",
      r"&=67",
      r"c&=\sqrt{67}",
      r"\text{Area}&=\tfrac12(9)(7)\tfrac{\sqrt3}2",
      r"&=\tfrac{63\sqrt3}4")+
    P(r"\(\boxed{\sqrt{67};\ \tfrac{63\sqrt3}4}\)")),
 dict(id="d60q2",sec="15E",kind="worded",tech="TF",q=r"A sector has perimeter \(20\) cm. Find the radius and angle that give the largest area, and that area.",
  s=A(r"r\theta+2r&=20",
      r"r\theta&=20-2r",
      r"A&=\tfrac12r^2\theta",
      r"&=\tfrac12r(20-2r)",
      r"&=10r-r^2",
      r"&=25-(r-5)^2&&\text{complete the square}",
      r"r&=5,\ \theta=\tfrac{10}5=2")+
    P(r"\(\boxed{r=5\text{ cm},\ \theta=2,\ A=25\text{ cm}^2}\)")),
 dict(id="d60q3",sec="16B",kind="worded",tech="TF",q=r"Solve \(\sin2x=\cos x\) for \(x\in[0,2\pi]\).",
  s=A(r"2\sin x\cos x&=\cos x&&\text{double angle formula}",
      r"2\sin x\cos x-\cos x&=0",
      r"\cos x(2\sin x-1)&=0")+
    P(r"Don't divide by \(\cos x\): that loses the solutions where \(\cos x=0\).")+
    A(r"\cos x&=0",
      r"x&=\tfrac\pi2,\ \tfrac{3\pi}2")+
    P(r"or")+
    A(r"\sin x&=\tfrac12",
      r"x&=\tfrac\pi6,\ \tfrac{5\pi}6&&\text{Q1 and Q2}")+
    P(r"\(\boxed{x=\tfrac\pi6,\ \tfrac\pi2,\ \tfrac{5\pi}6,\ \tfrac{3\pi}2}\)")),
 dict(id="d60q4",sec="17A",kind="worded",tech="TF",q=r"State the domain and range of \(y=2\sin^{-1}(x-1)\) and solve \(2\sin^{-1}(x-1)=\frac\pi3\).",
  s=P(r"For the domain, the input of \(\sin^{-1}\) must be in \([-1,1]\).")+
    A(r"-1\le x-1&\le1",
      r"0\le x&\le2")+
    P(r"So the domain is \([0,2]\).")+
    P(r"For the range, \(\sin^{-1}\) gives values in \(\left[-\frac\pi2,\frac\pi2\right]\). Multiplying by \(2\) gives \([-\pi,\pi]\).")+
    P(r"Now solve the equation.")+
    A(r"2\sin^{-1}(x-1)&=\tfrac\pi3",
      r"\sin^{-1}(x-1)&=\tfrac\pi6",
      r"x-1&=\sin\tfrac\pi6",
      r"x-1&=\tfrac12",
      r"x&=\tfrac32&&\text{in the domain}")+
    P(r"\(\boxed{x=\tfrac32}\)")),
 dict(id="d60q5",sec="17I",kind="worded",tech="TF",q=r"Find the Cartesian equation of \(x=4\cos t-1,\ y=2\sin t+3\) and name the curve.",
  s=A(r"\cos t&=\frac{x+1}4",
      r"\sin t&=\frac{y-3}2",
      r"\cos^2t+\sin^2t&=1&&\text{Pythagorean identity}",
      r"\left(\frac{x+1}4\right)^2+\left(\frac{y-3}2\right)^2&=1")+
    P(r"\(\boxed{\frac{(x+1)^2}{16}+\frac{(y-3)^2}4=1}\)")+
    P(r"It's an ellipse with centre \((-1,3)\).")),
 dict(id="d60q6",sec="15A",kind="mc",tech="TF",q=r"\(\sin120^\circ\) equals",opts=[r"\(\frac12\)",r"\(-\frac12\)",r"\(\frac{\sqrt3}2\)",r"\(-\frac{\sqrt3}2\)",r"\(\sqrt3\)"],s=A(r"\sin120^\circ&=\sin(180^\circ-60^\circ)&&\text{Q2, sin positive}",
      r"&=\sin60^\circ",
      r"&=\tfrac{\sqrt3}2")+
    P(r"\(\boxed{\text{C}}\)")),
 dict(id="d60q7",sec="16B",kind="mc",tech="TF",q=r"Which is an identity?",opts=[r"\(\cos2x=1-2\sin^2x\)",r"\(\cos2x=2\cos x\)",r"\(\sin2x=2\sin x\)",r"\(\cos2x=1-\sin^2x\)",r"\(\tan2x=2\tan x\)"],s=A(r"\cos2x&=\cos^2x-\sin^2x",
      r"&=(1-\sin^2x)-\sin^2x&&\text{$\cos^2x=1-\sin^2x$}",
      r"&=1-2\sin^2x")+
    P(r"So A is true for every \(x\). The others each fail for some \(x\). At \(x=0\), the two sides of B are \(1\) and \(2\). At \(x=\frac\pi2\), the two sides of C are \(0\) and \(2\), and the two sides of D are \(-1\) and \(0\). At \(x=\frac\pi6\), the two sides of E are \(\sqrt3\) and \(\frac{2}{\sqrt3}\).")+
    P(r"\(\boxed{\text{A}}\)")),
 dict(id="d60q8",sec="17C",kind="mc",tech="TF",q=r"The period of \(y=\sec x\) is",opts=[r"\(\pi\)",r"\(2\pi\)",r"\(\frac\pi2\)",r"\(4\pi\)",r"it is not periodic"],s=A(r"\sec x&=\frac1{\cos x}")+
    P(r"\(\cos x\) repeats every \(2\pi\), so \(\sec x\) does too. It doesn't repeat sooner, because \(\sec(x+\pi)=-\sec x\).")+
    P(r"\(\boxed{\text{B}}\)")),
 dict(id="d60q9",sec="17F",kind="mc",tech="TF",q=r"The focus of \(x^2=4y\) is",opts=[r"\((1,0)\)",r"\((0,1)\)",r"\((0,4)\)",r"\((0,-1)\)",r"\((4,0)\)"],s=P(r"Compare with \(x^2=4ay\), which has focus \((0,a)\).")+
    A(r"4a&=4",
      r"a&=1")+
    P(r"The focus is \((0,1)\).")+
    P(r"\(\boxed{\text{B}}\)")),
 dict(id="d60q10",sec="17J",kind="mc",tech="TF",q=r"The polar point \((2,\pi)\) in Cartesian form is",opts=[r"\((2,0)\)",r"\((-2,0)\)",r"\((0,2)\)",r"\((0,-2)\)",r"\((2,\pi)\)"],s=A(r"x&=r\cos\theta",
      r"&=2\cos\pi",
      r"&=-2",
      r"y&=r\sin\theta",
      r"&=2\sin\pi",
      r"&=0")+
    P(r"\(\boxed{\text{B}}\)")),
 dict(id="d60q11",sec="16C",kind="ext",tech="TF",min=20,q=r"<b>Extended response.</b> Let \(f(x)=\cos x+\sqrt3\sin x\) for \(x\in[0,2\pi]\).",
  parts=[r"Write \(f(x)\) in the form \(R\cos(x-\alpha)\).",r"Find the range of \(g(x)=\dfrac1{f(x)}\).",r"Find the vertical asymptotes of \(y=g(x)\).",r"Solve \(|f(x)|=1\)."],
  s=P(r"<b>a.</b>")+
    A(r"R\cos(x-\alpha)&=R\cos\alpha\cos x+R\sin\alpha\sin x&&\text{difference formula}",
      r"R\cos\alpha&=1",
      r"R\sin\alpha&=\sqrt3",
      r"R&=\sqrt{1^2+(\sqrt3)^2}",
      r"&=2",
      r"\tan\alpha&=\sqrt3",
      r"\alpha&=\tfrac\pi3&&\text{Q1}",
      r"&\boxed{f(x)=2\cos\left(x-\tfrac\pi3\right)}")+
    P(r"<b>b.</b>")+
    P(r"The range of \(f\) is \([-2,2]\).")+
    P(r"When \(0\lt f(x)\le2\), \(g(x)\ge\tfrac12\). When \(-2\le f(x)\lt0\), \(g(x)\le-\tfrac12\).")+
    A(r"\operatorname{ran}g&=\boxed{\left(-\infty,-\tfrac12\right]\cup\left[\tfrac12,\infty\right)}")+
    P(r"<b>c.</b>")+
    P(r"The asymptotes are where \(f(x)=0\).")+
    A(r"\cos\left(x-\tfrac\pi3\right)&=0",
      r"x-\tfrac\pi3&=\tfrac\pi2,\ \tfrac{3\pi}2",
      r"&\boxed{x=\tfrac{5\pi}6,\ \tfrac{11\pi}6}")+
    P(r"<b>d.</b>")+
    A(r"2\cos\left(x-\tfrac\pi3\right)&=\pm1",
      r"\cos\left(x-\tfrac\pi3\right)&=\pm\tfrac12")+
    P(r"For \(x\in[0,2\pi]\), \(x-\tfrac\pi3\in\left[-\tfrac\pi3,\tfrac{5\pi}3\right]\).")+
    A(r"x-\tfrac\pi3&=-\tfrac\pi3,\ \tfrac\pi3,\ \tfrac{2\pi}3,\ \tfrac{4\pi}3,\ \tfrac{5\pi}3",
      r"x&=\boxed{0,\ \tfrac{2\pi}3,\ \pi,\ \tfrac{5\pi}3,\ 2\pi}")),
])

# ---------------- DAY 61: revise Ch 18, 20, 21, 23 ----------------
W[61] = dict(summary=REV, examples=[], qs=[
 dict(id="d61q1",sec="18E",kind="worded",tech="TF",q=r"Solve \(z^3+8=0\) over \(\mathbb C\).",
  s=A(r"z^3+2^3&=0",
      r"(z+2)(z^2-2z+4)&=0&&\text{sum of two cubes}")+
    P(r"The first factor gives \(z=-2\). Complete the square for the second.")+
    A(r"(z-1)^2+3&=0",
      r"(z-1)^2&=-3",
      r"z-1&=\pm\sqrt3\,i",
      r"&\boxed{z=-2,\ 1\pm\sqrt3\,i}")),
 dict(id="d61q2",sec="18F",kind="worded",tech="TF",q=r"Use polar form to evaluate \((\sqrt3+i)^6\).",
  s=A(r"|\sqrt3+i|&=\sqrt{3+1}",
      r"&=2",
      r"\operatorname{Arg}(\sqrt3+i)&=\tan^{-1}\tfrac1{\sqrt3}&&\text{Q1}",
      r"&=\tfrac\pi6",
      r"\sqrt3+i&=2\operatorname{cis}\tfrac\pi6",
      r"(\sqrt3+i)^6&=2^6\operatorname{cis}\left(6\times\tfrac\pi6\right)&&\text{de Moivre's theorem}",
      r"&=64\operatorname{cis}\pi",
      r"&=\boxed{-64}")),
 dict(id="d61q3",sec="20F",kind="worded",tech="TF",q=r"Find the image of \(y=x^2\) under rotation by \(90^\circ\) anticlockwise about the origin.",
  s=A(r"\begin{bmatrix}x'\\y'\end{bmatrix}&=\begin{bmatrix}0&-1\\1&0\end{bmatrix}\begin{bmatrix}x\\y\end{bmatrix}&&\text{rotation by $90^\circ$}",
      r"x'&=-y",
      r"y'&=x")+
    P(r"Make \(x\) and \(y\) the subjects.")+
    A(r"x&=y'",
      r"y&=-x'")+
    P(r"Substitute into \(y=x^2\).")+
    A(r"-x'&=(y')^2")+
    P(r"\(\boxed{x=-y^2}\)")),
 dict(id="d61q4",sec="21E",kind="worded",tech="TF",q=r"Show that \(A(1,1)\), \(B(4,3)\), \(C(6,0)\) form a right angle at \(B\), and find the area of the triangle.",
  s=A(r"\vec{BA}&=(1-4)i+(1-3)j",
      r"&=-3i-2j",
      r"\vec{BC}&=(6-4)i+(0-3)j",
      r"&=2i-3j",
      r"\vec{BA}\cdot\vec{BC}&=-6+6",
      r"&=0")+
    P(r"The dot product is \(0\), so there's a right angle at \(B\), as required.")+
    A(r"|\vec{BA}|&=\sqrt{9+4}",
      r"&=\sqrt{13}",
      r"|\vec{BC}|&=\sqrt{4+9}",
      r"&=\sqrt{13}",
      r"\text{Area}&=\tfrac12\times\sqrt{13}\times\sqrt{13}",
      r"&=\tfrac{13}2")+
    P(r"\(\boxed{\tfrac{13}2}\)")),
 dict(id="d61q5",sec="23C",kind="worded",tech="TF",q=r"A particle leaves the origin at \(8\) m/s with constant acceleration \(-2\) m/s². When does it return to the origin, and how far has it travelled?",
  s=A(r"x&=ut+\tfrac12at^2&&\text{constant acceleration}",
      r"&=8t-t^2")+
    P(r"At the origin, \(x=0\).")+
    A(r"t(8-t)&=0",
      r"t&=8&&\text{$t=0$ is the start}")+
    P(r"It turns around when \(v=0\).")+
    A(r"v&=8-2t",
      r"0&=8-2t",
      r"t&=4",
      r"x(4)&=8(4)-4^2",
      r"&=16")+
    P(r"It goes \(16\) m out and \(16\) m back.")+
    A(r"16+16&=32")+
    P(r"\(\boxed{t=8\text{ s},\ 32\text{ m}}\)")),
 dict(id="d61q6",sec="18B",kind="mc",tech="TF",q=r"\(\dfrac{1+i}{1-i}\) equals",opts=[r"\(1\)",r"\(i\)",r"\(-i\)",r"\(2i\)",r"\(\frac{1+i}{2}\)"],s=A(r"\frac{1+i}{1-i}&=\frac{(1+i)(1+i)}{(1-i)(1+i)}&&\text{multiply by the conjugate}",
      r"&=\frac{1+2i+i^2}{1+1}",
      r"&=\frac{2i}2",
      r"&=i")+
    P(r"\(\boxed{\text{B}}\)")),
 dict(id="d61q7",sec="20C",kind="mc",tech="TF",q=r"The matrix of rotation by \(180^\circ\) is",opts=[r"\("+M([[-1,0],[0,-1]])+r"\)",r"\("+M([[0,-1],[1,0]])+r"\)",r"\("+M([[1,0],[0,-1]])+r"\)",r"\("+M([[-1,0],[0,1]])+r"\)",r"\("+M([[0,1],[1,0]])+r"\)"],s=P(r"The rotation matrix is \(\begin{bmatrix}\cos\theta&-\sin\theta\\\sin\theta&\cos\theta\end{bmatrix}\). Substitute \(\theta=180^\circ\).")+
    A(r"\cos180^\circ&=-1",
      r"\sin180^\circ&=0")+
    P(r"The matrix is \(\begin{bmatrix}-1&0\\0&-1\end{bmatrix}\).")+
    P(r"\(\boxed{\text{A}}\)")),
 dict(id="d61q8",sec="21I",kind="mc",tech="TF",q=r"\(|2i-j+2k|\) is",opts=[r"\(3\)",r"\(9\)",r"\(5\)",r"\(\sqrt5\)",r"\(1\)"],s=A(r"|2i-j+2k|&=\sqrt{2^2+(-1)^2+2^2}",
      r"&=\sqrt9",
      r"&=3")+
    P(r"\(\boxed{\text{A}}\)")),
 dict(id="d61q9",sec="21D",kind="mc",tech="TF",q=r"The scalar resolute of \(2i+j\) in the direction of \(i+j\) is",opts=[r"\(3\)",r"\(\frac3{\sqrt2}\)",r"\(\frac32\)",r"\(\sqrt5\)",r"\(\frac{3}{2}(i+j)\)"],s=A(r"\text{scalar resolute}&=\frac{(2i+j)\cdot(i+j)}{|i+j|}",
      r"&=\frac{2+1}{\sqrt{1^2+1^2}}",
      r"&=\frac3{\sqrt2}")+
    P(r"\(\boxed{\text{B}}\)")),
 dict(id="d61q10",sec="23A",kind="mc",tech="TF",q=r"If \(x=3t^2-t^3\), the velocity at \(t=2\) is",opts=[r"\(0\)",r"\(4\)",r"\(-4\)",r"\(12\)",r"\(6\)"],s=A(r"v&=\frac{dx}{dt}",
      r"&=6t-3t^2",
      r"v(2)&=6(2)-3(2)^2",
      r"&=12-12",
      r"&=0")+
    P(r"\(\boxed{\text{A}}\)")),
 dict(id="d61q11",sec="21F",kind="ext",tech="CAS",min=20,q=r"<b>Extended response (CAS allowed).</b> A lighthouse is at the origin. A boat's position after \(t\) hours is \(r(t)=(2+4t)i+(-3+3t)j\) km.",
  parts=[r"Find the boat's speed and the true bearing of its course.",r"Find when the boat is closest to the lighthouse and that distance.",r"When is the boat due east of the lighthouse, and how far away?",r"Find the boat's distance from the lighthouse after \(2\) hours."],
  s=P(r"<b>a.</b>")+
    A(r"v&=\frac{dr}{dt}",
      r"&=4i+3j",
      r"|v|&=\sqrt{4^2+3^2}",
      r"&=\boxed{5\text{ km/h}}")+
    P(r"The bearing is measured clockwise from north.")+
    A(r"\tan\phi&=\tfrac43&&\text{east over north}",
      r"\phi&\approx\boxed{053.1^\circ\mathrm T}")+
    P(r"<b>b.</b>")+
    P(r"The boat is closest when its position is perpendicular to its velocity.")+
    A(r"r\cdot v&=0",
      r"4(2+4t)+3(-3+3t)&=0",
      r"25t-1&=0",
      r"t&=0.04")+
    P(r"So it's closest after \(0.04\) hours (\(2.4\) minutes).")+
    A(r"r(0.04)&=2.16i-2.88j",
      r"|r(0.04)|&=\sqrt{2.16^2+2.88^2}",
      r"&=\boxed{3.6\text{ km}}")+
    P(r"<b>c.</b>")+
    P(r"Due east means the \(j\) component is \(0\).")+
    A(r"-3+3t&=0",
      r"t&=1",
      r"r(1)&=6i")+
    P(r"After \(1\) hour it's \(\boxed{6\text{ km}}\) away.")+
    P(r"<b>d.</b>")+
    A(r"r(2)&=10i+3j",
      r"|r(2)|&=\sqrt{10^2+3^2}",
      r"&=\boxed{\sqrt{109}\approx10.44\text{ km}}")),
])

# ---------------- DAY 62: practice exam ----------------
W[62] = dict(
summary=r"""<p><b>Practice exam.</b> Section A is technology-free (about 50 minutes, notes closed). Section B allows CAS (about 60 minutes, one page of notes). Time yourself, do both sections before opening any solution, then mark honestly and flag every question you lost marks on.</p>""",
examples=[],
qs=[
 dict(id="d62q1",sec="Exam A",kind="drill",tech="TF",q=r"<b>Section A (technology-free).</b> Question 1.",
  parts=[r"Evaluate \(\binom83\).",r"Find \(\det"+M([[3,-1],[2,4]])+r"\).",r"Give the exact value of \(\cos\frac{7\pi}6\)."],
  s=P(r"<b>a.</b>")+
    A(r"\binom83&=\frac{8\times7\times6}{3\times2\times1}",
      r"&=\boxed{56}")+
    P(r"<b>b.</b>")+
    A(r"\det&=(3)(4)-(-1)(2)",
      r"&=12+2",
      r"&=\boxed{14}")+
    P(r"<b>c.</b>")+
    A(r"\cos\frac{7\pi}6&=\cos\left(\pi+\tfrac\pi6\right)",
      r"&=-\cos\tfrac\pi6&&\text{Q3, cos negative}",
      r"&=\boxed{-\tfrac{\sqrt3}2}")),
 dict(id="d62q2",sec="Exam A",kind="proof",tech="TF",q=r"Question 2. Prove by induction that \(n!\ge2^{n-1}\) for all \(n\in\mathbb N\).",
  s=P(r"Let \(P(n)\) be the statement \(n!\ge2^{n-1}\).")+
    P(r"Base case: show \(P(1)\) is true.")+
    A(r"\text{LHS}&=1!",
      r"&=1",
      r"\text{RHS}&=2^0",
      r"&=1")+
    P(r"\(1\ge1\), so \(P(1)\) is true.")+
    P(r"Assume \(P(k)\) is true for some \(k\in\mathbb N\): \(k!\ge2^{k-1}\).")+
    P(r"Show \(P(k+1)\) is true, that is, \((k+1)!\ge2^k\).")+
    A(r"(k+1)!&=(k+1)\,k!",
      r"&\ge(k+1)2^{k-1}&&\text{by the assumption}",
      r"&\ge2\times2^{k-1}&&\text{$k+1\ge2$}",
      r"&=2^k")+
    P(r"So if \(P(k)\) is true, then \(P(k+1)\) is true. \(P(1)\) is true, so by induction:")+
    P(r"\(\boxed{\text{True for all }n\in\mathbb N}\)")),
 dict(id="d62q3",sec="Exam A",kind="worded",tech="TF",q=r"Question 3. Solve \(2\cos^2x+3\sin x=3\) for \(x\in[0,2\pi]\).",
  s=P(r"Write everything in terms of \(\sin x\).")+
    A(r"2(1-\sin^2x)+3\sin x&=3&&\text{Pythagorean identity}",
      r"2\sin^2x-3\sin x+1&=0",
      r"(2\sin x-1)(\sin x-1)&=0",
      r"\sin x&=\tfrac12",
      r"x&=\tfrac\pi6,\ \tfrac{5\pi}6&&\text{Q1 and Q2}")+
    P(r"or")+
    A(r"\sin x&=1",
      r"x&=\tfrac\pi2")+
    P(r"So the solutions are:")+
    A(r"x&=\boxed{\tfrac\pi6,\ \tfrac\pi2,\ \tfrac{5\pi}6}")),
 dict(id="d62q4",sec="Exam A",kind="worded",tech="TF",q=r"Question 4. Let \(z=1-i\). Write \(z\) in polar form and find \(z^4\).",
  s=A(r"|z|&=\sqrt{1^2+(-1)^2}",
      r"&=\sqrt2",
      r"\operatorname{Arg}(z)&=-\tfrac\pi4&&\text{Q4}",
      r"z&=\sqrt2\operatorname{cis}\left(-\tfrac\pi4\right)",
      r"z^4&=(\sqrt2)^4\operatorname{cis}\left(4\times-\tfrac\pi4\right)&&\text{de Moivre's theorem}",
      r"&=4\operatorname{cis}(-\pi)",
      r"&=\boxed{-4}")),
 dict(id="d62q5",sec="Exam A",kind="worded",tech="TF",q=r"Question 5. Find the unit vectors perpendicular to \(3i-4j\).",
  s=P(r"Swap the components and change one sign to get a perpendicular vector: \(4i+3j\).")+
    A(r"(3i-4j)\cdot(4i+3j)&=12-12",
      r"&=0&&\text{perpendicular}",
      r"|4i+3j|&=\sqrt{4^2+3^2}",
      r"&=5")+
    P(r"Divide by the magnitude. The opposite direction is perpendicular too.")+
    P(r"\(\boxed{\pm\tfrac15(4i+3j)}\)")),
 dict(id="d62q6",sec="Exam B",kind="mc",tech="CAS",q=r"<b>Section B (CAS allowed).</b> Question 6. If \(\operatorname{Var}(X)=2\), then \(\operatorname{Var}(3X+2)\) is",opts=[r"\(6\)",r"\(8\)",r"\(18\)",r"\(20\)",r"\(11\)"],s=A(r"\operatorname{Var}(3X+2)&=3^2\operatorname{Var}(X)&&\text{$\operatorname{Var}(aX+b)=a^2\operatorname{Var}(X)$}",
      r"&=9\times2",
      r"&=18")+
    P(r"\(\boxed{\text{C}}\)")),
 dict(id="d62q7",sec="Exam B",kind="mc",tech="CAS",q=r"Question 7. The number of edges of a tree with \(12\) vertices is",opts=[r"\(12\)",r"\(11\)",r"\(13\)",r"\(24\)",r"\(66\)"],s=P(r"A tree with \(n\) vertices has \(n-1\) edges.")+
    A(r"12-1&=11")+
    P(r"\(\boxed{\text{B}}\)")),
 dict(id="d62q8",sec="Exam B",kind="mc",tech="CAS",q=r"Question 8. \(p\to q\) is false exactly when",opts=[r"\(p\) T, \(q\) T",r"\(p\) T, \(q\) F",r"\(p\) F, \(q\) T",r"\(p\) F, \(q\) F",r"never"],s=P(r""""If \(p\) then \(q\)" promises that \(q\) is true whenever \(p\) is true. The promise is broken only when \(p\) is true and \(q\) is false. When \(p\) is false, \(p\to q\) is true.""")+
    P(r"\(\boxed{\text{B}}\)")),
 dict(id="d62q9",sec="Exam B",kind="mc",tech="CAS",q=r"Question 9. The sum to infinity of \(8-4+2-1+\cdots\) is",opts=[r"\(16\)",r"\(\frac{16}3\)",r"\(\frac{8}3\)",r"\(5\)",r"it does not exist"],s=P(r"It's geometric with \(a=8\).")+
    A(r"r&=\frac{-4}8",
      r"&=-\tfrac12&&\text{$|r|\lt1$, so the sum exists}",
      r"S_\infty&=\frac a{1-r}",
      r"&=\frac8{1+\frac12}",
      r"&=\tfrac{16}3")+
    P(r"\(\boxed{\text{B}}\)")),
 dict(id="d62q10",sec="Exam B",kind="mc",tech="CAS",q=r"Question 10. The image of \((2,3)\) under reflection in \(y=x\) is",opts=[r"\((2,-3)\)",r"\((-2,3)\)",r"\((3,2)\)",r"\((-3,-2)\)",r"\((3,-2)\)"],s=P(r"Reflection in \(y=x\) swaps the coordinates.")+
    A(r"(2,3)&\to(3,2)")+
    P(r"\(\boxed{\text{C}}\)")),
 dict(id="d62q11",sec="Exam B",kind="ext",tech="CAS",min=20,q=r"Question 11 (extended response). A theatre sells adult, child and concession tickets at \(a\), \(c\) and \(s\) dollars. Group 1 buys \(2\) adult, \(3\) child and \(1\) concession ticket for \$105; group 2 buys \(1,2,2\) for \$75; group 3 buys \(3,1,1\) for \$100.",
  parts=[r"Write the system as a matrix equation \(AX=K\).",r"Show that \(\det A\ne0\) and explain what this means.",r"Find the ticket prices.",r"Group 4 pays \$95 for \(x\) adult tickets and \(2\) concession tickets. Find \(x\)."],
  s=P(r"<b>a.</b>")+
    A(r"\begin{bmatrix}2&3&1\\1&2&2\\3&1&1\end{bmatrix}\begin{bmatrix}a\\c\\s\end{bmatrix}&=\begin{bmatrix}105\\75\\100\end{bmatrix}")+
    P(r"<b>b.</b>")+
    A(r"\det A&=2(2-2)-3(1-6)+1(1-6)",
      r"&=0+15-5",
      r"&=10\ne0")+
    P(r"So \(A^{-1}\) exists and the solution is unique.")+
    P(r"<b>c.</b>")+
    A(r" X&=A^{-1}K",
      r"&=\boxed{\begin{bmatrix}25\\15\\10\end{bmatrix}}")+
    P(r"<b>d.</b>")+
    A(r"25x+20&=95",
      r"&\boxed{x=3}")),
 dict(id="d62q12",sec="Exam B",kind="ext",tech="CAS",min=20,q=r"Question 12 (extended response). A particle moves in a line with position \(x=t^3-9t^2+24t\) m for \(t\in[0,5]\) s.",
  parts=[r"Find \(v(t)\) and \(a(t)\).",r"Find when the particle is at rest, its positions then, and its acceleration then.",r"Find the distance travelled in the \(5\) seconds.",r"Find the average velocity over the \(5\) seconds."],
  s=P(r"<b>a.</b>")+
    A(r"v&=\frac{dx}{dt}",
      r"&=3t^2-18t+24",
      r"a&=\frac{dv}{dt}",
      r"&=6t-18")+
    P(r"<b>b.</b>")+
    P(r"At rest means \(v=0\).")+
    A(r"3(t^2-6t+8)&=0",
      r"3(t-2)(t-4)&=0",
      r"t&=2\ \text{or}\ t=4")+
    P(r"When \(t=2\):")+
    A(r"x&=8-36+48",
      r"&=20\text{ m}",
      r"a&=12-18",
      r"&=-6\text{ m/s}^2")+
    P(r"When \(t=4\):")+
    A(r"x&=64-144+96",
      r"&=16\text{ m}",
      r"a&=24-18",
      r"&=6\text{ m/s}^2")+
    P(r"<b>c.</b>")+
    P(r"The particle turns around at \(t=2\) and \(t=4\), so use the positions at \(t=0,2,4,5\).")+
    A(r"x(0)&=0",
      r"x(5)&=125-225+120",
      r"&=20",
      r"\text{distance}&=|20-0|+|16-20|+|20-16|",
      r"&=20+4+4",
      r"&=\boxed{28\text{ m}}")+
    P(r"<b>d.</b>")+
    A(r"\text{average velocity}&=\frac{x(5)-x(0)}{5}",
      r"&=\frac{20-0}5",
      r"&=\boxed{4\text{ m/s}}")),
])

# ---------------- DAY 63: final consolidation ----------------
W[63] = dict(
summary=r"""<p>Final consolidation: redo everything still flagged (including what you lost marks on in the exam), then finish with this short mixed set across the course.</p>""",
examples=[],
qs=[
 dict(id="d63q1",sec="1A",kind="drill",tech="TF",q=r"Simplify \(2^{-3}\times4^2\).",s=A(r"2^{-3}\times4^2&=2^{-3}\times(2^2)^2&&\text{write with base $2$}",
      r"&=2^{-3}\times2^4",
      r"&=2^1",
      r"&=\boxed{2}")),
 dict(id="d63q2",sec="18A",kind="drill",tech="TF",q=r"Evaluate \(i^{100}\).",s=P(r"The powers of \(i\) repeat every \(4\).")+
    A(r"i^{100}&=(i^4)^{25}",
      r"&=1^{25}&&\text{$i^4=1$}",
      r"&=\boxed{1}")),
 dict(id="d63q3",sec="3C",kind="worded",tech="TF",q=r"Find the sum of the first \(20\) terms of \(3+7+11+\cdots\).",s=P(r"It's arithmetic with \(a=3\) and \(d=4\).")+
    A(r"S_n&=\tfrac n2\left[2a+(n-1)d\right]",
      r"S_{20}&=\tfrac{20}2\left[2(3)+19(4)\right]",
      r"&=10\times82",
      r"&=\boxed{820}")),
 dict(id="d63q4",sec="21I",kind="worded",tech="TF",q=r"Find the angle between \(i+2j+2k\) and \(2i-2j+k\).",s=A(r"(i+2j+2k)\cdot(2i-2j+k)&=1(2)+2(-2)+2(1)",
      r"&=0")+
    P(r"Neither vector is zero, so a dot product of \(0\) means \(\cos\theta=0\).")+
    P(r"\(\boxed{90^\circ}\)")),
 dict(id="d63q5",sec="9C",kind="worded",tech="TF",q=r"How many 4-digit PINs (digits 0–9, leading zero allowed) have no repeated digit? How many have at least one repeated digit?",
  s=P(r"With no repeated digit, there is one fewer choice each time.")+
    A(r"10\times9\times8\times7&=5040")+
    P(r"For at least one repeat, use the complement.")+
    A(r"\text{all PINs}&=10^4",
      r"&=10\,000",
      r"10\,000-5040&=4960")+
    P(r"\(\boxed{5040;\ 4960}\)")),
 dict(id="d63q6",sec="16B",kind="worded",tech="TF",q=r"Solve \(\tan2x=\sqrt3\) for \(x\in[0,\pi]\).",
  s=P(r"Change the interval to match \(2x\): if \(x\in[0,\pi]\), then \(2x\in[0,2\pi]\).")+
    A(r"\tan2x&=\sqrt3",
      r"2x&=\tfrac\pi3,\ \pi+\tfrac\pi3&&\text{Q1 and Q3}",
      r"2x&=\tfrac\pi3,\ \tfrac{4\pi}3",
      r"x&=\boxed{\tfrac\pi6,\ \tfrac{2\pi}3}")),
])
