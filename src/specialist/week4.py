# Week 4 content (Days 22-28).
from common import A, P, M, G, TT, V
W = {}

SQ = {"A": (0, 0), "B": (100, 0), "C": (100, 100), "D": (0, 100)}
G1 = G(SQ, [("A","B"),("B","C"),("C","D"),("D","A"),("A","C")])
HOUSE = G({"E": (50, 0), "A": (0, 40), "B": (100, 40), "C": (100, 110), "D": (0, 110)}, [("A","B"),("B","C"),("C","D"),("D","A"),("A","E"),("E","B")])
TSP = G(SQ, [("A","B",5),("A","C",8),("A","D",6),("B","C",4),("B","D",7),("C","D",3)], size=200)

# ---------------- DAY 22: 9E-9I ----------------
W[22] = dict(
summary=r"""
<ul>
<li><b>Combinations</b> (9E): \({}^nC_r=\binom nr=\dfrac{n!}{r!\,(n-r)!}\) counts selections where order does not matter. \(\binom nr=\binom n{n-r}\).</li>
<li><b>Restrictions</b> (9F): multiply the choices from each group. For "at least one", use the complement: total minus none. For "\(X\) and \(Y\) not both", subtract the selections containing both.</li>
<li><b>Pascal's triangle</b> (9G): \(\binom nr=\binom{n-1}{r-1}+\binom{n-1}{r}\). Row \(n\) sums to \(2^n\), the number of subsets of an \(n\)-element set.</li>
<li><b>Pigeonhole principle</b> (9H): if \(n+1\) objects go into \(n\) boxes, some box holds at least \(2\). More generally, \(N\) objects in \(n\) boxes put at least \(\lceil N/n\rceil\) in some box.</li>
<li><b>Inclusion–exclusion</b> (9I): \(|A\cup B\cup C|=|A|+|B|+|C|-|A\cap B|-|A\cap C|-|B\cap C|+|A\cap B\cap C|\).</li>
</ul>""",
examples=[
 dict(q=r"A committee of \(5\) is chosen from \(6\) men and \(4\) women. How many committees have exactly \(2\) women?",
      s=A(r"&\binom42\times\binom63&&\text{2 of 4 women and 3 of 6 men}",r"&=6\times20=\boxed{120}")),
 dict(q=r"Show that among any \(13\) people, at least two were born in the same month.",
      s=P(r"There are \(12\) months (boxes) and \(13\) people (objects). By the pigeonhole principle some month holds at least \(2\) people. \(\boxed{\text{Proved}}\)")),
],
qs=[
 dict(id="d22q1",sec="9E",kind="drill",tech="TF",q=r"Evaluate or solve.",
  parts=[r"\(\binom{10}{3}\)",r"\(\binom85\)",r"\(\binom n2=45\)"],
  s=P(r"<b>a.</b>")+
    A(r"\binom{10}3&=\frac{10\times9\times8}{3\times2\times1}",
      r"&=\boxed{120}")+
    P(r"<b>b.</b>")+
    A(r"\binom85&=\binom83&&\text{$\binom nr=\binom n{n-r}$}",
      r"&=\frac{8\times7\times6}{3\times2\times1}",
      r"&=\boxed{56}")+
    P(r"<b>c.</b>")+
    A(r"\frac{n(n-1)}{2}&=45",
      r"n^2-n&=90",
      r"n^2-n-90&=0",
      r"(n-10)(n+9)&=0")+
    P(r"\(n\) is positive, so reject \(n=-9\).")+
    A(r"n&=\boxed{10}")),
 dict(id="d22q2",sec="9E",kind="worded",tech="TF",q=r"Twelve people each shake hands once with every other person. How many handshakes are there? How many diagonals does a decagon have?",
  s=A(r"\binom{12}{2}&=66",
      r"\text{decagon: }\binom{10}{2}-10&=45-10&&\text{pairs of vertices minus sides}",
      r"&=35",
      r"&\boxed{66;\ 35}")),
 dict(id="d22q3",sec="9F",kind="worded",tech="TF",q=r"A committee of \(4\) is chosen from \(7\) boys and \(5\) girls. How many committees are possible with",
  parts=[r"no restriction?",r"exactly \(2\) girls?",r"at least one girl?"],
  s=P(r"<b>a.</b>")+
    A(r"\binom{12}{4}&=\boxed{495}")+
    P(r"<b>b.</b>")+
    A(r"\binom52\binom72&=10\times21",
      r"&=\boxed{210}")+
    P(r"<b>c.</b>")+
    A(r"495-\binom74&=495-35&&\text{complement: all boys}",
      r"&=\boxed{460}")),
 dict(id="d22q4",sec="9F",kind="worded",tech="CAS",q=r"A hand of \(5\) cards is dealt from a standard deck of \(52\). How many hands contain exactly \(3\) hearts?",
  s=P(r"Order doesn't matter in a hand, so use combinations. Choose \(3\) of the \(13\) hearts and \(2\) of the other \(39\) cards.")+
    A(r"\binom{13}{3}\times\binom{39}{2}&=286\times741",
      r"&=\boxed{211\,926}")),
 dict(id="d22q5",sec="9F",kind="worded",tech="TF",q=r"A team of \(6\) is chosen from \(10\) players. Player A must be included, and players B and C refuse to play together. How many teams are possible?",
  s=A(r"\text{teams with A}&=\binom95",
      r"&=126",
      r"\text{with A, B and C}&=\binom73",
      r"&=35",
      r"126-35&=\boxed{91}")),
 dict(id="d22q6",sec="9G",kind="drill",tech="TF",q=r"Pascal's triangle.",
  parts=[r"Write row \(6\) of Pascal's triangle.",r"Use Pascal's identity to evaluate \(\binom73\) from row \(6\)."],
  s=P(r"<b>a.</b>")+
    A(r"&\boxed{1,\ 6,\ 15,\ 20,\ 15,\ 6,\ 1}")+
    P(r"<b>b.</b>")+
    A(r"\binom73&=\binom62+\binom63",
      r"&=15+20",
      r"&=\boxed{35}")),
 dict(id="d22q7",sec="9G",kind="worded",tech="TF",q=r"How many subsets does \(\{1,2,\ldots,8\}\) have? How many have at least two elements?",
  s=A(r"2^8&=256",
      r"\text{at least two}&=256-\binom80-\binom81",
      r"&=256-1-8",
      r"&=\boxed{247}")),
 dict(id="d22q8",sec="9H",kind="proof",tech="TF",q=r"Five points are placed inside a square of side \(2\). Prove that two of them are at most \(\sqrt2\) apart.",
  s=P(r"Divide the square into four \(1\times1\) squares (boxes). Five points in four boxes means some small square holds two points. The greatest distance between two points in a unit square is its diagonal, \(\sqrt2\).")+
    P(r"\(\boxed{\text{Two points are at most }\sqrt2\text{ apart}}\)")),
 dict(id="d22q9",sec="9H",kind="worded",tech="TF",q=r"",
  parts=[r"Fifty students are each born on some day of the week. Show that at least \(8\) share a day.",r"What is the least number of people needed to guarantee that \(3\) share a birth month?"],
  s=P(r"<b>a.</b>")+
    P(r"The days are \(7\) pigeonholes. If each day had at most \(7\) students, there would be at most \(7\times7=49\) students.")+
    A(r"50&\gt49")+
    P(r"So at least one day has \(8\) or more students, as required.")+
    P(r"<b>b.</b>")+
    P(r"The months are \(12\) pigeonholes. With \(24\) people, every month could have exactly two.")+
    A(r"2\times12+1&=25&&\text{one more forces a third}")+
    P(r"\(\boxed{8;\ 25}\)")),
 dict(id="d22q10",sec="9I",kind="worded",tech="TF",q=r"How many integers from \(1\) to \(300\) are divisible by \(2\), \(3\) or \(5\)?",
  s=P(r"Let \(T\), \(H\) and \(F\) be the multiples of \(2\), \(3\) and \(5\) from \(1\) to \(300\).")+
    A(r"|T|&=\tfrac{300}2",
      r"&=150",
      r"|H|&=\tfrac{300}3",
      r"&=100",
      r"|F|&=\tfrac{300}5",
      r"&=60",
      r"|T\cap H|&=\tfrac{300}6",
      r"&=50&&\text{multiples of $6$}",
      r"|T\cap F|&=\tfrac{300}{10}",
      r"&=30&&\text{multiples of $10$}",
      r"|H\cap F|&=\tfrac{300}{15}",
      r"&=20&&\text{multiples of $15$}",
      r"|T\cap H\cap F|&=\tfrac{300}{30}",
      r"&=10&&\text{multiples of $30$}")+
    P(r"Use inclusion–exclusion.")+
    A(r"|T\cup H\cup F|&=150+100+60-50-30-20+10",
      r"&=\boxed{220}")),
])
W[22]["qs"][8]["q"] = r"Pigeonhole problems."

# ---------------- DAY 23: Review Ch 9 ----------------
W[23] = dict(
summary=r"""<p>Checklist: does order matter (\(P\)) or not (\(C\))? Handle restrictions first, use complements for "at least", divide by repeated items, use Pascal's identity, the pigeonhole principle, and three-set inclusion–exclusion.</p>""",
examples=[],
qs=[
 dict(id="d23q1",sec="Review",kind="drill",tech="TF",q=r"<b>Section A.</b>",
  parts=[r"Evaluate \(\binom94\).",r"How many arrangements are there of the letters of LETTER?"],
  s=P(r"<b>a.</b>")+
    A(r"\binom94&=\frac{9!}{4!\,5!}",
      r"&=\frac{9\times8\times7\times6}{4\times3\times2\times1}",
      r"&=\boxed{126}")+
    P(r"<b>b.</b>")+
    P(r"LETTER has \(6\) letters, with two E and two T.")+
    A(r"\frac{6!}{2!\,2!}&=\frac{720}4",
      r"&=\boxed{180}")),
 dict(id="d23q2",sec="Review",kind="worded",tech="TF",q=r"Eight points lie on a circle. How many triangles and how many quadrilaterals have their vertices among these points?",
  s=A(r"\binom83&=56",
      r"\binom84&=70")+
    P(r"\(\boxed{56\text{ triangles},\ 70\text{ quadrilaterals}}\)")+
    P(r"No three points on a circle are collinear, so every choice of points gives a figure.")),
 dict(id="d23q3",sec="Review",kind="worded",tech="TF",q=r"How many integers from \(1\) to \(100\) are divisible by neither \(2\) nor \(3\)?",
  s=P(r"Let \(T\) be the multiples of \(2\) and \(H\) the multiples of \(3\). Numbers in both are multiples of \(6\).")+
    A(r"|T|&=50",
      r"|H|&=33",
      r"|T\cap H|&=16",
      r"|T\cup H|&=50+33-16&&\text{addition rule}",
      r"&=67",
      r"100-67&=\boxed{33}&&\text{in neither}")),
 dict(id="d23q4",sec="Review",kind="mc",tech="TF",q=r"\(\binom{10}{7}\) equals",opts=[r"\(70\)",r"\(120\)",r"\(210\)",r"\(720\)",r"\(604\,800\)"],
  s=A(r"\binom{10}7&=\binom{10}3&&\text{$\binom nr=\binom n{n-r}$}",
      r"&=\frac{10\times9\times8}{3\times2\times1}",
      r"&=120")+
    P(r"\(\boxed{\text{B}}\)")),
 dict(id="d23q5",sec="Review",kind="mc",tech="TF",q=r"The number of three-letter arrangements of A, B, C, D, E with no repeats is",opts=[r"\(10\)",r"\(15\)",r"\(60\)",r"\(125\)",r"\(120\)"],
  s=P(r"Order matters and letters aren't repeated.")+
    A(r"{}^5P_3&=5\times4\times3",
      r"&=60")+
    P(r"\(\boxed{\text{C}}\)")),
 dict(id="d23q6",sec="Review",kind="mc",tech="TF",q=r"Three books are chosen from eight, and one particular book must be included. The number of choices is",opts=[r"\(56\)",r"\(21\)",r"\(35\)",r"\(28\)",r"\(7\)"],
  s=P(r"One book is already chosen, so choose the other \(2\) from the remaining \(7\).")+
    A(r"\binom72&=\frac{7\times6}{2}",
      r"&=21")+
    P(r"\(\boxed{\text{B}}\)")),
 dict(id="d23q7",sec="Review",kind="mc",tech="TF",q=r"Which entry of Pascal's triangle equals \(\binom42+\binom43\)?",opts=[r"\(\binom52\)",r"\(\binom53\)",r"\(\binom63\)",r"\(\binom45\)",r"\(\binom54\)"],
  s=A(r"\binom n{r-1}+\binom nr&=\binom{n+1}r&&\text{Pascal's identity}",
      r"\binom42+\binom43&=\binom53&&\text{$n=4$, $r=3$}")+
    P(r"Check: \(6+4=10\) and \(\binom53=10\).")+
    P(r"\(\boxed{\text{B}}\)")),
 dict(id="d23q8",sec="Review",kind="mc",tech="TF",q=r"The least number of people that guarantees two share a birth month is",opts=[r"\(12\)",r"\(13\)",r"\(24\)",r"\(25\)",r"\(366\)"],
  s=P(r"The \(12\) months are the pigeonholes. \(12\) people could all have different birth months, so one more is needed to force a repeat.")+
    A(r"12+1&=13")+
    P(r"\(\boxed{\text{B}}\)")),
 dict(id="d23q9",sec="Review",kind="mc",tech="TF",q=r"If \(|A|=|B|=|C|=10\), each pair of sets shares \(4\) elements, and all three share \(1\), then \(|A\cup B\cup C|\) is",opts=[r"\(30\)",r"\(19\)",r"\(18\)",r"\(17\)",r"\(21\)"],
  s=A(r"|A\cup B\cup C|&=(10+10+10)-(4+4+4)+1&&\text{inclusion-exclusion}",
      r"&=30-12+1",
      r"&=19")+
    P(r"\(\boxed{\text{B}}\)")),
 dict(id="d23q10",sec="Review",kind="ext",tech="TF",min=20,q=r"<b>Extended response.</b> A club has \(6\) seniors and \(8\) juniors. A committee of \(5\) is chosen.",
  parts=[r"How many committees are possible?",r"How many have at least two seniors?",r"After the committee is chosen, a president and a secretary are appointed from it. How many outcomes are there in total?",r"Seniors Sol and Tia refuse to serve together. How many committees are possible?"],
  s=P(r"<b>a.</b>")+
    A(r"\binom{14}{5}&=\boxed{2002}")+
    P(r"<b>b.</b>")+
    A(r"2002-\binom85-6\binom84&=2002-56-420&&\text{remove 0 or 1 senior}",
      r"&=\boxed{1526}")+
    P(r"<b>c.</b>")+
    A(r"2002\times5\times4&=\boxed{40\,040}")+
    P(r"<b>d.</b>")+
    A(r"2002-\binom{12}{3}&=2002-220&&\text{remove committees with both}",
      r"&=\boxed{1782}")),
 dict(id="d23q11",sec="Review",kind="ext",tech="TF",min=20,q=r"<b>Extended response.</b> Paths on a grid from \((0,0)\) to \((4,4)\) use unit steps right or up.",
  parts=[r"How many paths are there?",r"How many pass through \((2,2)\)?",r"How many avoid \((2,2)\)?",r"Explain why the number of paths to \((a,b)\) equals the number to \((a-1,b)\) plus the number to \((a,b-1)\), and link this to Pascal's identity."],
  s=P(r"<b>a.</b>")+
    A(r"\binom84&=\boxed{70}")+
    P(r"<b>b.</b>")+
    A(r"\binom42\times\binom42&=\boxed{36}")+
    P(r"<b>c.</b>")+
    A(r"70-36&=\boxed{34}")+
    P(r"<b>d.</b>")+
    P(r"The last step into \((a,b)\) comes either from the left or from below. These cases do not overlap and together cover every path, so the counts add. With \(\binom{a+b}{a}\) paths to \((a,b)\), this says \(\boxed{\binom{a+b}{a}=\binom{a+b-1}{a-1}+\binom{a+b-1}{a}}\), which is Pascal's identity.")),
])

# ---------------- DAY 24: 11A-11D ----------------
W[24] = dict(
summary=r"""
<ul>
<li><b>Notation</b> (11A): an \(m\times n\) matrix has \(m\) rows and \(n\) columns, and \(a_{ij}\) is the entry in row \(i\), column \(j\). Matrices are equal when they have the same size and the same entries.</li>
<li><b>Addition and scalars</b> (11B): add matrices of the same size entry by entry. \(kA\) multiplies every entry by \(k\).</li>
<li><b>Multiplication</b> (11C): \((m\times n)(n\times p)\) gives \(m\times p\). Entry \(ij\) is row \(i\) of the first matrix times column \(j\) of the second. In general \(AB\ne BA\).</li>
<li><b>2×2 inverses</b> (11D): for \(A=\begin{bmatrix}a&b\\c&d\end{bmatrix}\), \(\det A=ad-bc\) and \(A^{-1}=\dfrac{1}{ad-bc}\begin{bmatrix}d&-b\\-c&a\end{bmatrix}\). If \(\det A=0\), \(A\) is singular and has no inverse. \(AX=B\Rightarrow X=A^{-1}B\), but \(XA=B\Rightarrow X=BA^{-1}\).</li>
</ul>""",
examples=[
 dict(q=r"Find \(\begin{bmatrix}2&1\\0&3\end{bmatrix}\begin{bmatrix}1&4\\-1&2\end{bmatrix}\).",
      s=A(r"&="+M([["2(1)+1(-1)","2(4)+1(2)"],["0(1)+3(-1)","0(4)+3(2)"]]),r"&=\boxed{"+M([[1,10],[-3,6]])+"}")),
 dict(q=r"Find the inverse of \(\begin{bmatrix}3&2\\4&3\end{bmatrix}\).",
      s=A(r"\det&=9-8=1",r"A^{-1}&=\boxed{"+M([[3,-2],[-4,3]])+"}")),
],
qs=[
 dict(id="d24q1",sec="11A",kind="drill",tech="TF",q=r"Let \(A="+M([[2,-1,0],[3,4,5]])+r"\).",
  parts=[r"State the order of \(A\).",r"State \(a_{23}\) and \(a_{12}\).",r"Write the \(2\times2\) matrix \(B\) with \(b_{ij}=i+2j\)."],
  s=P(r"<b>a.</b>")+
    A(r"&\boxed{2\times3}")+
    P(r"<b>b.</b>")+
    A(r" a_{23}&=\boxed{5}",
      r"a_{12}&=\boxed{-1}")+
    P(r"<b>c.</b>")+
    A(r" b_{11}&=3,\ b_{12}=5,\ b_{21}=4,\ b_{22}=6",
      r"B&=\boxed{\begin{bmatrix}3&5\\4&6\end{bmatrix}}")),
 dict(id="d24q2",sec="11A",kind="worded",tech="TF",q=r"Find \(x\) and \(y\) such that \("+M([["x+y",3],[2,"x-y"]])+"="+M([[7,3],[2,1]])+r"\).",
  s=A(r"x+y&=7",
      r"x-y&=1",
      r"2x&=8",
      r"&\boxed{x=4,\ y=3}")),
 dict(id="d24q3",sec="11B",kind="drill",tech="TF",q=r"Let \(A="+M([[1,2],[-3,0]])+r"\) and \(B="+M([[4,-1],[2,5]])+r"\). Find",
  parts=[r"\(A+B\)",r"\(2A-3B\)",r"\(X\) such that \(2X+A=B\)"],
  s=P(r"<b>a.</b>")+
    P(r"Add matching entries.")+
    A(r"A+B&=\begin{bmatrix}1+4&2-1\\-3+2&0+5\end{bmatrix}",
      r"&=\boxed{\begin{bmatrix}5&1\\-1&5\end{bmatrix}}")+
    P(r"<b>b.</b>")+
    A(r"2A-3B&=\begin{bmatrix}2&4\\-6&0\end{bmatrix}-\begin{bmatrix}12&-3\\6&15\end{bmatrix}",
      r"&=\boxed{\begin{bmatrix}-10&7\\-12&-15\end{bmatrix}}")+
    P(r"<b>c.</b>")+
    A(r"2X+A&=B",
      r"2X&=B-A",
      r"X&=\tfrac12(B-A)",
      r"&=\tfrac12\begin{bmatrix}3&-3\\5&5\end{bmatrix}",
      r"&=\boxed{\begin{bmatrix}\frac32&-\frac32\\\frac52&\frac52\end{bmatrix}}")),
 dict(id="d24q4",sec="11C",kind="drill",tech="TF",q=r"Let \(A="+M([[1,2],[3,4]])+r"\) and \(B="+M([[0,1],[-1,2]])+r"\).",
  parts=[r"Find \(AB\).",r"Find \(BA\) and comment."],
  s=P(r"<b>a.</b>")+
    A(r" AB&=\begin{bmatrix}0-2&1+4\\0-4&3+8\end{bmatrix}",
      r"&=\boxed{\begin{bmatrix}-2&5\\-4&11\end{bmatrix}}")+
    P(r"<b>b.</b>")+
    A(r" BA&=\begin{bmatrix}0+3&0+4\\-1+6&-2+8\end{bmatrix}",
      r"&=\boxed{\begin{bmatrix}3&4\\5&6\end{bmatrix}}")+
    P(r"\(AB\ne BA\): matrix multiplication is not commutative.")),
 dict(id="d24q5",sec="11C",kind="worded",tech="TF",q=r"A cinema charges \$12 per adult, \$8 per student and \$5 per child. Attendance on Friday and Saturday is given by \(N="+M([[120,95],[80,60],[45,70]])+r"\), with rows adult, student, child. With \(P="+M([[12,8,5]])+r"\), find \(PN\) and explain what it gives.",
  s=P(r"\(P\) is \(1\times3\) and \(N\) is \(3\times2\), so \(PN\) is \(1\times2\).")+
    A(r"PN&=\begin{bmatrix}12(120)+8(80)+5(45)&12(95)+8(60)+5(70)\end{bmatrix}",
      r"&=\begin{bmatrix}1440+640+225&1140+480+350\end{bmatrix}",
      r"&=\boxed{\begin{bmatrix}2305&1970\end{bmatrix}}")+
    P(r"These are the total takings in dollars: \(\$2305\) on Friday and \(\$1970\) on Saturday.")),
 dict(id="d24q6",sec="11C",kind="proof",tech="TF",q=r"Let \(A="+M([[1,1],[0,1]])+r"\). Find \(A^2\) and \(A^3\), conjecture a formula for \(A^n\), and prove it by induction.",
  s=A(r"A^2&=\begin{bmatrix}1&2\\0&1\end{bmatrix}",
      r"A^3&=\begin{bmatrix}1&3\\0&1\end{bmatrix}",
      r"\text{conjecture: }A^n&=\begin{bmatrix}1&n\\0&1\end{bmatrix}")+
    P(r"True for \(n=1\). Assume it for \(n=k\).")+
    A(r"A^{k+1}&=A^kA",
      r"&=\begin{bmatrix}1&k\\0&1\end{bmatrix}\begin{bmatrix}1&1\\0&1\end{bmatrix}",
      r"&=\begin{bmatrix}1&k+1\\0&1\end{bmatrix}")+
    P(r"\(\boxed{A^n=\begin{bmatrix}1&n\\0&1\end{bmatrix}\text{ for all }n\in\mathbb N}\)")),
 dict(id="d24q7",sec="11D",kind="drill",tech="TF",q=r"Find the inverse of each matrix.",
  parts=[r"\("+M([[5,3],[3,2]])+r"\)",r"\("+M([[4,-2],[6,1]])+r"\)"],
  s=P(r"Use \(\begin{bmatrix}a&b\\c&d\end{bmatrix}^{-1}=\dfrac1{ad-bc}\begin{bmatrix}d&-b\\-c&a\end{bmatrix}\).")+
    P(r"<b>a.</b>")+
    A(r"\det&=(5)(2)-(3)(3)",
      r"&=1",
      r"\text{inverse}&=\boxed{\begin{bmatrix}2&-3\\-3&5\end{bmatrix}}")+
    P(r"<b>b.</b>")+
    A(r"\det&=(4)(1)-(-2)(6)",
      r"&=16",
      r"\text{inverse}&=\boxed{\frac1{16}\begin{bmatrix}1&2\\-6&4\end{bmatrix}}")),
 dict(id="d24q8",sec="11D",kind="worded",tech="TF",q=r"For which values of \(k\) is \("+M([["k",4],[2,"k-2"]])+r"\) singular?",
  s=A(r"k(k-2)-8&=0",
      r"k^2-2k-8&=0",
      r"(k-4)(k+2)&=0",
      r"k&=\boxed{4\text{ or }-2}")),
 dict(id="d24q9",sec="11D",kind="worded",tech="TF",q=r"Let \(A="+M([[2,1],[5,3]])+r"\) and \(B="+M([[1,0],[2,4]])+r"\). Solve \(AX=B\) for \(X\).",
  s=A(r"\det A&=6-5=1",
      r"A^{-1}&=\begin{bmatrix}3&-1\\-5&2\end{bmatrix}",
      r"X&=A^{-1}B",
      r"&=\begin{bmatrix}3&-1\\-5&2\end{bmatrix}\begin{bmatrix}1&0\\2&4\end{bmatrix}",
      r"&=\boxed{\begin{bmatrix}1&-4\\-1&8\end{bmatrix}}")+
    P(r"Multiply by \(A^{-1}\) on the <i>left</i>, because \(A\) is on the left of \(X\).")),
])

# ---------------- DAY 25: 11E-11G ----------------
W[25] = dict(
summary=r"""
<ul>
<li><b>Systems as matrices</b> (11E): write \(ax+by=e,\ cx+dy=f\) as \(AX=K\). If \(\det A\ne0\), the unique solution is \(X=A^{-1}K\). If \(\det A=0\), there is either no solution (parallel lines) or infinitely many (the same line).</li>
<li><b>\(n\times n\) matrices</b> (11F): expand a \(3\times3\) determinant along row 1, \(\det=a_{11}M_{11}-a_{12}M_{12}+a_{13}M_{13}\), where \(M_{1j}\) is the \(2\times2\) minor. Use CAS for inverses of larger matrices. A matrix is invertible exactly when \(\det\ne0\).</li>
<li><b>Three variables</b> (11G): each equation is a plane. Solve by elimination or \(X=A^{-1}K\). If the planes share a line, write the solution with a parameter \(t\).</li>
</ul>""",
examples=[
 dict(q=r"Use a matrix inverse to solve \(2x+3y=7,\ x-y=1\).",
      s=A(r"A&="+M([[2,3],[1,-1]])+r",\ \det A=-2-3=-5",r"X&=-\tfrac15"+M([[-1,-3],[-1,2]])+M([[7],[1]])+r"=-\tfrac15"+M([[-10],[-5]]),r"&\boxed{x=2,\ y=1}")),
 dict(q=r"Evaluate \(\det"+M([[1,2,0],[0,1,3],[2,0,1]])+r"\).",
      s=A(r"&=1(1-0)-2(0-6)+0",r"&=\boxed{13}")),
],
qs=[
 dict(id="d25q1",sec="11E",kind="drill",tech="TF",q=r"Use matrices to solve.",
  parts=[r"\(3x+2y=4,\ 5x+4y=6\)",r"\(x+2y=3,\ 2x+5y=4\)"],
  s=P(r"Write each system as \(AX=B\), so \(X=A^{-1}B\).")+
    P(r"<b>a.</b>")+
    A(r"\begin{bmatrix}3&2\\5&4\end{bmatrix}\begin{bmatrix}x\\y\end{bmatrix}&=\begin{bmatrix}4\\6\end{bmatrix}",
      r"\det A&=12-10",
      r"&=2",
      r"\begin{bmatrix}x\\y\end{bmatrix}&=\tfrac12\begin{bmatrix}4&-2\\-5&3\end{bmatrix}\begin{bmatrix}4\\6\end{bmatrix}",
      r"&=\tfrac12\begin{bmatrix}4\\-2\end{bmatrix}",
      r"&=\begin{bmatrix}2\\-1\end{bmatrix}",
      r"&\boxed{x=2,\ y=-1}")+
    P(r"<b>b.</b>")+
    A(r"\begin{bmatrix}1&2\\2&5\end{bmatrix}\begin{bmatrix}x\\y\end{bmatrix}&=\begin{bmatrix}3\\4\end{bmatrix}",
      r"\det A&=5-4",
      r"&=1",
      r"\begin{bmatrix}x\\y\end{bmatrix}&=\begin{bmatrix}5&-2\\-2&1\end{bmatrix}\begin{bmatrix}3\\4\end{bmatrix}",
      r"&=\begin{bmatrix}7\\-2\end{bmatrix}",
      r"&\boxed{x=7,\ y=-2}")),
 dict(id="d25q2",sec="11E",kind="worded",tech="TF",q=r"Consider \(mx+2y=4\) and \(8x+my=k\).",
  parts=[r"For which \(m\) is there a unique solution?",r"For \(m=4\), find \(k\) so that there are infinitely many solutions, and describe what happens for other \(k\)."],
  s=P(r"<b>a.</b>")+
    A(r"\det&=m^2-16\ne0",
      r"&\boxed{m\ne\pm4}")+
    P(r"<b>b.</b>")+
    A(r"4x+2y=4&\iff8x+4y=8",
      r"&\boxed{k=8}")+
    P(r"For \(k\ne8\) the lines are parallel and distinct, so there is no solution.")),
 dict(id="d25q3",sec="11E",kind="worded",tech="TF",q=r"A café sold \(3\) coffees and \(2\) muffins for \$19.50 on Monday, and \(5\) coffees and \(3\) muffins for \$31 on Tuesday. Write this as a matrix equation and find the price of each item.",
  s=A(r"\begin{bmatrix}3&2\\5&3\end{bmatrix}\begin{bmatrix}c\\m\end{bmatrix}=\begin{bmatrix}\frac{39}{2}\\31\end{bmatrix}",
      r"\det&=9-10=-1",
      r"\begin{bmatrix}c\\m\end{bmatrix}&=-\begin{bmatrix}3&-2\\-5&3\end{bmatrix}\begin{bmatrix}\frac{39}{2}\\31\end{bmatrix}",
      r"&=-\begin{bmatrix}-\frac72\\-\frac92\end{bmatrix}")+
    P(r"\(\boxed{\text{coffee }\$3.50,\ \text{muffin }\$4.50}\)")),
 dict(id="d25q4",sec="11F",kind="drill",tech="TF",q=r"Evaluate each determinant.",
  parts=[r"\(\det"+M([[2,0,1],[1,3,-1],[0,1,4]])+r"\)",r"\(\det"+M([[1,2,3],[4,5,6],[7,8,9]])+r"\)"],
  s=P(r"Expand along the first row, with signs \(+,-,+\).")+
    P(r"<b>a.</b>")+
    A(r"\det&=2(12-(-1))-0(4-0)+1(1-0)",
      r"&=26-0+1",
      r"&=\boxed{27}")+
    P(r"<b>b.</b>")+
    A(r"\det&=1(45-48)-2(36-42)+3(32-35)",
      r"&=-3+12-9",
      r"&=\boxed{0}")),
 dict(id="d25q5",sec="11F",kind="worded",tech="CAS",q=r"Let \(B="+M([[1,0,2],[2,1,0],[0,1,1]])+r"\). Find \(\det B\) by hand, then use CAS to find \(B^{-1}\) and check that \(BB^{-1}=I\).",
  s=A(r"\det B&=1(1-0)-0+2(2-0)",
      r"&=5",
      r"B^{-1}&=\boxed{\frac15\begin{bmatrix}1&2&-2\\-2&1&4\\2&-1&1\end{bmatrix}}")+
    P(r"Check row 1 of \(B\) times column 1: \(\frac15(1+0+4)=1\). The other entries can be checked the same way.")),
 dict(id="d25q6",sec="11F",kind="worded",tech="TF",q=r"For which real \(a\) is \("+M([[1,"a",0],[0,1,"a"],["a",0,1]])+r"\) singular?",
  s=A(r"\det&=1(1-0)-a(0-a^2)+0",
      r"&=1+a^3",
      r"1+a^3&=(a+1)(a^2-a+1)",
      r"&=0",
      r"a^2-a+1&=\left(a-\tfrac12\right)^2+\tfrac34\gt 0",
      r"a&=\boxed{-1}")),
 dict(id="d25q7",sec="11G",kind="worded",tech="TF",q=r"Solve \(x+y+z=6,\ 2x-y+z=3,\ x+2y-z=2\).",
  s=A(r"(1)+(3):\ 2x+3y&=8",
      r"(2)+(3):\ 3x+y&=5",
      r"y&=5-3x",
      r"2x+15-9x&=8",
      r"x&=1",
      r"y&=2,\ z=6-1-2=3",
      r"&\boxed{x=1,\ y=2,\ z=3}")),
 dict(id="d25q8",sec="11G",kind="worded",tech="TF",q=r"Solve \(x+y+z=4,\ x-y+2z=1,\ 2x+3z=5\). Describe the solution geometrically.",
  s=P(r"The third equation is the sum of the first two, so there are only two independent equations. Let \(z=t\).")+
    A(r"2x+3t&=5",
      r"x&=\frac{5-3t}{2}",
      r"y&=4-x-t=\frac{3+t}{2}")+
    P(r"\(\boxed{(x,y,z)=\left(\tfrac{5-3t}{2},\ \tfrac{3+t}{2},\ t\right),\ t\in\mathbb R}\)")+
    P(r"The three planes meet in a line.")),
 dict(id="d25q9",sec="11G",kind="worded",tech="CAS",q=r"\$20 000 is split between three funds paying \(3\%\), \(5\%\) and \(6\%\) p.a. The total annual interest is \$1000, and the amount in the \(6\%\) fund equals the total of the other two. Find the amount in each fund.",
  s=A(r"a+b+c&=20\,000",
      r"3a+5b+6c&=100\,000&&\times100",
      r"c&=a+b",
      r"c&=10\,000,\ a+b=10\,000",
      r"3a+5b&=40\,000",
      r"2b&=10\,000",
      r"&\boxed{\$5000,\ \$5000,\ \$10\,000}")),
])

# ---------------- DAY 26: Review Ch 11 ----------------
W[26] = dict(
summary=r"""<p>Checklist: conformability of products, \(AB\ne BA\), the \(2\times2\) inverse formula, left versus right multiplication, \(\det=0\) meaning no unique solution, \(3\times3\) determinants, and parametric solutions.</p>""",
examples=[],
qs=[
 dict(id="d26q1",sec="Review",kind="drill",tech="TF",q=r"<b>Section A.</b>",
  parts=[r"Find \("+M([[2,1],[-1,3]])+M([[1],[2]])+r"\).",r"Find the inverse of \("+M([[2,1],[3,2]])+r"\)."],
  s=P(r"<b>a.</b>")+
    A(r"\begin{bmatrix}2&1\\-1&3\end{bmatrix}\begin{bmatrix}1\\2\end{bmatrix}&=\begin{bmatrix}2(1)+1(2)\\-1(1)+3(2)\end{bmatrix}",
      r"&=\boxed{\begin{bmatrix}4\\5\end{bmatrix}}")+
    P(r"<b>b.</b>")+
    A(r"\det&=(2)(2)-(1)(3)",
      r"&=1")+
    P(r"Swap the entries on the main diagonal, change the sign of the other two, and divide by the determinant.")+
    A(r"\text{inverse}&=\boxed{\begin{bmatrix}2&-1\\-3&2\end{bmatrix}}")),
 dict(id="d26q2",sec="Review",kind="worded",tech="TF",q=r"Let \(A="+M([[2,1],[1,1]])+r"\). Show that \(A^2-3A+I=O\), and hence find \(A^{-1}\) without using the inverse formula.",
  s=A(r"A^2&=\begin{bmatrix}5&3\\3&2\end{bmatrix}",
      r"A^2-3A+I&=\begin{bmatrix}5-6+1&3-3\\3-3&2-3+1\end{bmatrix}",
      r"&=O",
      r"A(3I-A)&=I&&\text{rearrange}",
      r"A^{-1}&=3I-A",
      r"&=\boxed{\begin{bmatrix}1&-1\\-1&2\end{bmatrix}}")),
 dict(id="d26q3",sec="Review",kind="worded",tech="TF",q=r"For which \(k\) does \(kx+y=2,\ 4x+ky=4\) have no solution?",
  s=P(r"There's no unique solution when the determinant is \(0\).")+
    A(r"\det\begin{bmatrix}k&1\\4&k\end{bmatrix}&=0",
      r"k^2-4&=0",
      r"k&=\pm2")+
    P(r"Check each value.")+
    P(r"When \(k=2\), the equations are \(2x+y=2\) and \(4x+2y=4\). The second is twice the first, so it's the same line and there are infinitely many solutions.")+
    P(r"When \(k=-2\), the equations are \(-2x+y=2\) and \(4x-2y=4\). The second is the same as \(-2x+y=-2\), so the lines are parallel and there's no solution.")+
    A(r"&\boxed{k=-2}")),
 dict(id="d26q4",sec="Review",kind="mc",tech="TF",q=r"If \(A\) is \(2\times3\) and \(B\) is \(3\times4\), then \(AB\) is",opts=[r"\(3\times3\)",r"\(2\times4\)",r"\(4\times2\)",r"\(2\times3\)",r"not defined"],s=P(r"The inner dimensions must match, and the outer dimensions give the size of the product.")+
    A(r"(2\times3)(3\times4)&\ \text{gives}\ 2\times4")+
    P(r"\(\boxed{\text{B}}\)")),
 dict(id="d26q5",sec="Review",kind="mc",tech="TF",q=r"\(\det"+M([[3,-2],[4,1]])+r"\) is",opts=[r"\(-5\)",r"\(5\)",r"\(11\)",r"\(-11\)",r"\(10\)"],s=A(r"\det\begin{bmatrix}a&b\\c&d\end{bmatrix}&=ad-bc",
      r"\det\begin{bmatrix}3&-2\\4&1\end{bmatrix}&=(3)(1)-(-2)(4)",
      r"&=3+8",
      r"&=11")+
    P(r"\(\boxed{\text{C}}\)")),
 dict(id="d26q6",sec="Review",kind="mc",tech="TF",q=r"If \(A^{-1}="+M([[1,2],[0,1]])+r"\), then \(A\) is",opts=[r"\("+M([[1,-2],[0,1]])+r"\)",r"\("+M([[1,0],[2,1]])+r"\)",r"\("+M([[-1,2],[0,-1]])+r"\)",r"\("+M([[1,2],[0,1]])+r"\)",r"\("+M([[0,1],[1,2]])+r"\)"],s=P(r"\(A\) is the inverse of \(A^{-1}\).")+
    A(r"\det(A^{-1})&=(1)(1)-(2)(0)",
      r"&=1",
      r"A&=\frac11\begin{bmatrix}1&-2\\0&1\end{bmatrix}&&\text{swap the diagonal, negate the others}")+
    P(r"\(\boxed{\text{A}}\)")),
 dict(id="d26q7",sec="Review",kind="mc",tech="TF",q=r"For invertible \(A\) and \(B\), \((AB)^{-1}\) equals",opts=[r"\(A^{-1}B^{-1}\)",r"\(B^{-1}A^{-1}\)",r"\(BA\)",r"\(\frac{1}{AB}\)",r"\(A^{-1}+B^{-1}\)"],s=P(r"The inverse of a product reverses the order. Check by multiplying.")+
    A(r"(AB)(B^{-1}A^{-1})&=A(BB^{-1})A^{-1}",
      r"&=AIA^{-1}",
      r"&=AA^{-1}",
      r"&=I")+
    P(r"\(\boxed{\text{B}}\)")),
 dict(id="d26q8",sec="Review",kind="mc",tech="TF",q=r"\("+M([[1,0],[0,-1]])+r"^2\) equals",opts=[r"\("+M([[1,0],[0,1]])+r"\)",r"\("+M([[1,0],[0,-1]])+r"\)",r"\("+M([[-1,0],[0,1]])+r"\)",r"\("+M([[2,0],[0,-2]])+r"\)",r"\("+M([[0,0],[0,0]])+r"\)"],s=A(r"\begin{bmatrix}1&0\\0&-1\end{bmatrix}\begin{bmatrix}1&0\\0&-1\end{bmatrix}&=\begin{bmatrix}1+0&0+0\\0+0&0+1\end{bmatrix}",
      r"&=\begin{bmatrix}1&0\\0&1\end{bmatrix}")+
    P(r"\(\boxed{\text{A}}\)")),
 dict(id="d26q9",sec="Review",kind="mc",tech="TF",q=r"Which product is <i>not</i> defined?",opts=[r"\("+M([[1,2]])+M([[3],[4]])+r"\)",r"\("+M([[3],[4]])+M([[1,2]])+r"\)",r"\("+M([[1,2]])+M([[1,2]])+r"\)",r"\("+M([[1,0],[0,1]])+M([[5],[6]])+r"\)",r"\("+M([[1,2]])+M([[1,0],[0,1]])+r"\)"],s=P(r"A product is defined when the columns of the first matrix match the rows of the second.")+
    A(r"\text{A: }(1\times2)(2\times1)&\quad\text{defined}",
      r"\text{B: }(2\times1)(1\times2)&\quad\text{defined}",
      r"\text{C: }(1\times2)(1\times2)&\quad\text{not defined, as }2\ne1",
      r"\text{D: }(2\times2)(2\times1)&\quad\text{defined}",
      r"\text{E: }(1\times2)(2\times2)&\quad\text{defined}")+
    P(r"\(\boxed{\text{C}}\)")),
 dict(id="d26q10",sec="Review",kind="ext",tech="CAS",min=20,q=r"<b>Extended response (CAS allowed).</b> A bakery makes bread (\(b\)), cakes (\(c\)) and pies (\(p\)) in batches. Per batch, bread uses \(2,1,1\) kg of flour, sugar and butter; cakes use \(3,2,1\); pies use \(1,1,2\).",
  parts=[r"The bakery uses \(23\) kg of flour, \(16\) kg of sugar and \(19\) kg of butter. Write this as \(AX=K\).",r"Find \(\det A\) by hand.",r"Solve for \(b,c,p\).",r"The next day it uses \(25,17,20\) kg. Find the new numbers of batches."],
  s=P(r"<b>a.</b>")+
    A(r"\begin{bmatrix}2&3&1\\1&2&1\\1&1&2\end{bmatrix}\begin{bmatrix}b\\c\\p\end{bmatrix}&=\begin{bmatrix}23\\16\\19\end{bmatrix}")+
    P(r"<b>b.</b>")+
    A(r"\det A&=2(4-1)-3(2-1)+1(1-2)",
      r"&=\boxed{2}")+
    P(r"<b>c.</b>")+
    A(r" X&=A^{-1}K&&\text{CAS}",
      r"&=\boxed{\begin{bmatrix}4\\3\\6\end{bmatrix}}")+
    P(r"<b>d.</b>")+
    A(r" X&=A^{-1}\begin{bmatrix}25\\17\\20\end{bmatrix}",
      r"&=\boxed{\begin{bmatrix}5\\3\\6\end{bmatrix}}")+
    P(r"So the first day is 4 bread, 3 cake and 6 pie batches, and the second day 5, 3 and 6.")),
 dict(id="d26q11",sec="Review",kind="ext",tech="TF",min=20,q=r"<b>Extended response.</b> Let \(N="+M([[2,0],[1,1]])+r"\).",
  parts=[r"Find \(N^2\) and \(N^3\).",r"Conjecture a formula for \(N^n\).",r"Prove your conjecture by induction.",r"Find \((N^n)^{-1}\)."],
  s=P(r"<b>a.</b>")+
    A(r" N^2&=\begin{bmatrix}4&0\\3&1\end{bmatrix},\ N^3=\begin{bmatrix}8&0\\7&1\end{bmatrix}")+
    P(r"<b>b.</b>")+
    A(r" N^n&=\boxed{\begin{bmatrix}2^n&0\\2^n-1&1\end{bmatrix}}")+
    P(r"<b>c.</b>")+
    P(r"True for \(n=1\). Assume it for \(n=k\).")+
    A(r"N^{k+1}&=N^kN",
      r"&=\begin{bmatrix}2^k&0\\2^k-1&1\end{bmatrix}\begin{bmatrix}2&0\\1&1\end{bmatrix}",
      r"&=\begin{bmatrix}2^{k+1}&0\\2^{k+1}-2+1&1\end{bmatrix}",
      r"&=\begin{bmatrix}2^{k+1}&0\\2^{k+1}-1&1\end{bmatrix}")+
    P(r"\(\boxed{\text{True for all }n\in\mathbb N}\)")+
    P(r"<b>d.</b>")+
    A(r"\det N^n&=2^n",
      r"(N^n)^{-1}&=\boxed{\frac{1}{2^n}\begin{bmatrix}1&0\\1-2^n&2^n\end{bmatrix}}")),
])

# ---------------- DAY 27: 12A-12D ----------------
W[27] = dict(
summary=r"""
<ul>
<li><b>Graphs</b> (12A): vertices joined by edges. The degree of a vertex is the number of edge-ends at it, and a loop counts 2. Handshaking lemma: \(\sum\deg=2|E|\), so the number of odd vertices is even. In the adjacency matrix, entry \(ij\) is the number of edges joining \(i\) and \(j\).</li>
<li><b>Walks</b>: a trail repeats no edge, a path repeats no vertex, and a circuit or cycle is closed. A graph is connected when every pair of vertices is joined by a walk.</li>
<li><b>Euler</b> (12B): a connected graph has an Euler circuit if and only if every degree is even. It has an Euler trail (not closed) if and only if exactly two vertices are odd, and the trail starts and ends at them.</li>
<li><b>Hamilton</b> (12C): a Hamiltonian cycle visits every vertex exactly once. There is no simple test for one, so search systematically.</li>
<li><b>Matrix powers</b> (12D): \((A^n)_{ij}\) is the number of walks of length \(n\) from \(i\) to \(j\).</li>
</ul>""",
examples=[
 dict(q=r"Graph \(G_1\) below has edges \(AB,BC,CD,DA,AC\). Verify the handshaking lemma."+G1,
      s=A(r"\deg&:A=3,\ B=2,\ C=3,\ D=2",r"\sum\deg&=10=2\times5")+P(r"\(\boxed{\sum\deg=2|E|=10}\)")),
 dict(q=r"Explain how to count the walks of length \(2\) from \(A\) to \(C\) in \(G_1\) using its adjacency matrix.",
      s=P(r"\((A^2)_{AC}=\sum_k a_{Ak}a_{kC}\) counts the intermediate vertices \(k\) adjacent to both. Here \(k=B\) and \(k=D\), giving the walks \(A\!-\!B\!-\!C\) and \(A\!-\!D\!-\!C\). \(\boxed{2}\)")),
],
qs=[
 dict(id="d27q1",sec="12A",kind="drill",tech="TF",q=r"For graph \(G_1\) (square \(ABCD\) with diagonal \(AC\)):"+G1,
  parts=[r"State the degree of each vertex.",r"State the number of edges.",r"Write the adjacency matrix, with vertices in the order \(A,B,C,D\)."],
  s=P(r"<b>a.</b>")+
    P(r"The degree of a vertex is the number of edges meeting there. \(A\) and \(C\) also have the diagonal \(AC\).")+
    A(r"\deg A&=3",
      r"\deg B&=2",
      r"\deg C&=3",
      r"\deg D&=2",
      r"&\boxed{3,2,3,2}")+
    P(r"<b>b.</b>")+
    A(r"\sum\deg&=3+2+3+2",
      r"&=10",
      r"\text{edges}&=\frac{10}2&&\text{handshaking lemma}",
      r"&=\boxed{5}")+
    P(r"<b>c.</b>")+
    P(r"Write \(1\) where two vertices are joined and \(0\) where they aren't. Only \(B\) and \(D\) aren't joined to each other.")+
    P(r"\(\boxed{\begin{bmatrix}0&1&1&1\\1&0&1&0\\1&1&0&1\\1&0&1&0\end{bmatrix}}\)")),
 dict(id="d27q2",sec="12A",kind="worded",tech="TF",q=r"",
  parts=[r"A graph has adjacency matrix \("+M([[0,1,1,0],[1,0,1,0],[1,1,0,0],[0,0,0,0]])+r"\). How many edges does it have, and is it connected?",r"Can a graph have degree sequence \(3,3,2,1,0\)? Explain."],
  s=P(r"<b>a.</b>")+
    A(r"&\text{edges }AB,AC,BC:\ 3",
      r"&D\text{ has degree }0")+
    P(r"\(\boxed{3\text{ edges; not connected}}\)")+
    P(r"<b>b.</b>")+
    A(r"3+3+2+1+0&=9\text{ is odd}")+
    P(r"The degree sum must be \(2|E|\), which is even. \(\boxed{\text{No}}\)")),
 dict(id="d27q3",sec="12A",kind="proof",tech="TF",q=r"Prove that every graph has an even number of vertices of odd degree.",
  s=A(r"\sum_{\text{all}}\deg&=2|E|",
      r"\sum_{\text{odd}}\deg&=2|E|-\sum_{\text{even}}\deg&&\text{even minus even}")+
    P(r"A sum of odd numbers is even only when there is an even number of terms. \(\boxed{\text{Proved}}\)")),
 dict(id="d27q4",sec="12B",kind="worded",tech="TF",q=r"Graph \(H\) is a square \(ABCD\) with a roof vertex \(E\) joined to \(A\) and \(B\)."+HOUSE,
  parts=[r"State the degrees and decide whether \(H\) has an Euler circuit or an Euler trail.",r"Find an Euler trail if one exists.",r"Which single edge could be added to give an Euler circuit?"],
  s=P(r"<b>a.</b>")+
    A(r"\deg&:A=3,\ B=3,\ C=2,\ D=2,\ E=2")+
    P(r"Exactly two odd vertices: there is an Euler trail from \(A\) to \(B\), but no circuit.")+
    P(r"<b>b.</b>")+
    A(r"&\boxed{A\!-\!E\!-\!B\!-\!A\!-\!D\!-\!C\!-\!B}&&\text{uses all 6 edges once}")+
    P(r"<b>c.</b>")+
    P(r"Add a second edge \(AB\), joining the two odd vertices. \(\boxed{\text{a new edge }AB}\)")),
 dict(id="d27q5",sec="12B",kind="worded",tech="TF",q=r"For which \(n\ge3\) does the complete graph \(K_n\) have an Euler circuit?",
  s=P(r"A connected graph has an Euler circuit exactly when every vertex has even degree.")+
    P(r"\(K_n\) is connected, and each vertex is joined to the other \(n-1\) vertices.")+
    A(r"\deg&=n-1")+
    P(r"\(n-1\) is even exactly when \(n\) is odd.")+
    P(r"\(\boxed{n\text{ odd}}\)")),
 dict(id="d27q6",sec="12C",kind="worded",tech="TF",q=r"",
  parts=[r"Find a Hamiltonian cycle in graph \(H\) above.",r"Explain why a graph with a vertex of degree \(1\) cannot have a Hamiltonian cycle."],
  s=P(r"<b>a.</b>")+
    A(r"&\boxed{A\!-\!E\!-\!B\!-\!C\!-\!D\!-\!A}")+
    P(r"<b>b.</b>")+
    P(r"A cycle enters and leaves each vertex, so it uses two edges at every vertex. A vertex of degree \(1\) has only one edge. \(\boxed{\text{Impossible}}\)")),
 dict(id="d27q7",sec="12C",kind="worded",tech="TF",q=r"A courier must visit towns \(A,B,C,D\) and return to \(A\). The distances (km) are shown. List the distinct Hamiltonian cycles from \(A\) and find the shortest."+TSP,
  s=P(r"Fix the start at \(A\). There are \(3!=6\) orders for \(B\), \(C\), \(D\). Each cycle reversed has the same length, so there are \(3\) distinct cycles.")+
    A(r"\text{ABCDA}&=5+4+3+6",
      r"&=18",
      r"\text{ABDCA}&=5+7+3+8",
      r"&=23",
      r"\text{ACBDA}&=8+4+7+6",
      r"&=25")+
    P(r"The smallest total is \(18\).")+
    P(r"\(\boxed{A\!-\!B\!-\!C\!-\!D\!-\!A,\ 18\text{ km}}\)")),
 dict(id="d27q8",sec="12D",kind="drill",tech="TF",q=r"For \(G_1\) with adjacency matrix \(M\) (order \(A,B,C,D\)):",
  parts=[r"Find \(M^2\).",r"Interpret the entries \((M^2)_{AC}\) and \((M^2)_{AA}\)."],
  s=P(r"<b>a.</b>")+
    A(r" M^2&=\boxed{\begin{bmatrix}3&1&2&1\\1&2&1&2\\2&1&3&1\\1&2&1&2\end{bmatrix}}")+
    P(r"<b>b.</b>")+
    P(r"\((M^2)_{AC}=2\): there are two walks of length 2 from \(A\) to \(C\) (via \(B\) or \(D\)). \((M^2)_{AA}=3=\deg A\), one there-and-back walk along each edge. \(\boxed{2;\ 3}\)")),
 dict(id="d27q9",sec="12D",kind="worded",tech="TF",q=r"For the triangle graph \(K_3\), find the number of walks of length \(3\) from a vertex back to itself, using matrix powers. Describe these walks.",
  s=A(r"M&=\begin{bmatrix}0&1&1\\1&0&1\\1&1&0\end{bmatrix}",
      r"M^2&=\begin{bmatrix}2&1&1\\1&2&1\\1&1&2\end{bmatrix}",
      r"M^3&=\begin{bmatrix}2&3&3\\3&2&3\\3&3&2\end{bmatrix}")+
    P(r"\((M^3)_{11}=2\): once around the triangle in each direction. \(\boxed{2}\)")),
])
W[27]["qs"][1]["q"] = r"Reading graphs."
W[27]["qs"][5]["q"] = r"Hamiltonian cycles in \(H\)."

# ---------------- DAY 28: consolidation ----------------
W[28] = dict(
summary=r"""<p>Redo your flagged questions above, then do this mixed set covering counting, matrices and graphs.</p>""",
examples=[],
qs=[
 dict(id="d28q1",sec="11C",kind="drill",tech="TF",q=r"Find \("+M([[1,2],[0,1]])+r"^2\).",s=A(r"\begin{bmatrix}1&2\\0&1\end{bmatrix}^2&=\begin{bmatrix}1&2+2\\0&1\end{bmatrix}",
      r"&=\boxed{\begin{bmatrix}1&4\\0&1\end{bmatrix}}")),
 dict(id="d28q2",sec="9G",kind="drill",tech="TF",q=r"Without a calculator, evaluate \(\binom73+\binom74\).",s=A(r"\binom73+\binom74&=\binom84&&\text{Pascal's identity}",
      r"&=\frac{8\times7\times6\times5}{4\times3\times2\times1}",
      r"&=\boxed{70}")),
 dict(id="d28q3",sec="12A",kind="worded",tech="TF",q=r"A simple graph has adjacency matrix \("+M([[0,1,1,1],[1,0,0,1],[1,0,0,0],[1,1,0,0]])+r"\). Find its degree sequence and number of edges, and decide whether it has an Euler trail.",
  s=A(r"\text{row sums}&:3,2,1,2",
      r"|E|&=\tfrac12(3+2+1+2)",
      r"&=4")+
    P(r"It is connected with exactly two odd vertices (1st and 3rd), so an Euler trail exists between them. \(\boxed{3,2,1,2;\ 4\text{ edges; yes}}\)")),
 dict(id="d28q4",sec="9F",kind="worded",tech="TF",q=r"Triangles are formed from the vertices of a regular hexagon. How many are there, and how many share at least one side with the hexagon?",
  s=P(r"Any \(3\) of the \(6\) vertices make a triangle.")+
    A(r"\binom63&=\frac{6\times5\times4}{3\times2\times1}",
      r"&=20")+
    P(r"A triangle shares no side with the hexagon only when its vertices are alternate vertices of the hexagon. There are \(2\) of these.")+
    A(r"20-2&=18&&\text{share at least one side}")+
    P(r"\(\boxed{20;\ 18}\)")),
 dict(id="d28q5",sec="11E",kind="worded",tech="TF",q=r"Use a matrix inverse to solve \(4x-3y=10,\ 2x+y=10\).",
  s=A(r"\det&=4+6=10",
      r"X&=\tfrac1{10}\begin{bmatrix}1&3\\-2&4\end{bmatrix}\begin{bmatrix}10\\10\end{bmatrix}",
      r"&=\tfrac1{10}\begin{bmatrix}40\\20\end{bmatrix}",
      r"&\boxed{x=4,\ y=2}")),
 dict(id="d28q6",sec="9H",kind="proof",tech="TF",q=r"Prove that every simple graph with \(n\ge2\) vertices has two vertices of equal degree.",
  s=P(r"Degrees lie in \(\{0,1,\ldots,n-1\}\). Degrees \(0\) and \(n-1\) cannot both occur: a vertex of degree \(n-1\) is joined to every other vertex. So at most \(n-1\) values are available for \(n\) vertices, and by the pigeonhole principle two vertices share a degree. \(\boxed{\text{Proved}}\)")),
])
