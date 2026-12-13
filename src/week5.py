# Week 5 content (Days 29-35).
from common import A, P, M, G
W = {}

NET = G({"P": (0, 50), "Q": (50, 0), "R": (50, 100), "S": (100, 20), "T": (100, 90)},
        [("P","Q",4),("P","R",3),("Q","R",2),("Q","S",5),("R","S",6),("R","T",7),("S","T",1)], size=200)

# ---------------- DAY 29: 12E-12H ----------------
W[29] = dict(
summary=r"""
<ul>
<li><b>Special graphs</b> (12E): in a \(k\)-regular graph every vertex has degree \(k\), so \(|E|=\frac{kn}{2}\). The cycle \(C_n\) has \(n\) edges, \(K_n\) has \(\binom n2\), and \(K_{m,n}\) has \(mn\). A graph is bipartite if its vertices split into two sets with every edge going between them. That happens exactly when it has no odd cycle.</li>
<li><b>Trees</b> (12F): connected with no cycles. A tree on \(n\) vertices has \(n-1\) edges, and every tree with \(n\ge2\) has at least two leaves. A minimum spanning tree can be found with Prim's algorithm: repeatedly add the cheapest edge joining the tree to a new vertex.</li>
<li><b>Euler's formula</b> (12G): a connected planar graph has \(v-e+f=2\). For a simple planar graph with \(v\ge3\), \(e\le3v-6\), and \(e\le2v-4\) if it has no triangles. These show \(K_5\) and \(K_{3,3}\) are not planar. There are exactly five Platonic solids.</li>
<li><b>Appendix</b> (12H): if a connected graph has every degree even, an Euler circuit exists. Build a circuit, then splice in extra circuits until every edge is used.</li>
</ul>""",
examples=[
 dict(q=r"How many edges do \(K_{3,3}\) and \(K_6\) have?",
      s=A(r"K_{3,3}&:3\times3=9",r"K_6&:\binom62=15")+P(r"\(\boxed{9;\ 15}\)")),
 dict(q=r"A connected planar graph has \(8\) vertices and \(12\) edges. How many faces does it have?",
      s=A(r"f&=2-v+e=2-8+12=\boxed{6}")+P(r"The cube is an example.")),
],
qs=[
 dict(id="d29q1",sec="12E",kind="drill",tech="TF",q=r"Find the number of edges in each graph.",
  parts=[r"\(K_7\)",r"\(K_{4,5}\)",r"a \(3\)-regular graph on \(10\) vertices"],
  s=A(r"\text{a}\quad\binom72&=\boxed{21}",r"\text{b}\quad4\times5&=\boxed{20}",r"\text{c}\quad\tfrac{3\times10}{2}&=\boxed{15}")),
 dict(id="d29q2",sec="12E",kind="worded",tech="TF",q=r"",
  parts=[r"Is there a \(3\)-regular graph with \(7\) vertices?",r"Which of \(C_5\) and \(C_6\) are bipartite?"],
  s=A(r"\text{a}\quad\sum\deg&=21\text{, which is odd}")+P(r"\(\boxed{\text{No}}\)")+P(r"b. \(C_6\): alternate the vertices between two sets. \(C_5\) is an odd cycle, so it is not bipartite. \(\boxed{C_6\text{ only}}\)")),
 dict(id="d29q3",sec="12E",kind="proof",tech="TF",q=r"Prove that \(K_n\) has \(\dfrac{n(n-1)}{2}\) edges.",
  s=A(r"\sum\deg&=n(n-1)&&\text{each vertex joined to the other }n-1",r"|E|&=\tfrac12\sum\deg=\boxed{\frac{n(n-1)}{2}}&&\text{handshaking lemma}")),
 dict(id="d29q4",sec="12F",kind="drill",tech="TF",q=r"Trees.",
  parts=[r"A tree has \(15\) vertices. How many edges does it have?",r"A connected graph has \(10\) vertices and \(9\) edges. Must it be a tree?"],
  s=A(r"\text{a}\quad&\boxed{14}")+P(r"b. Yes. A connected graph on \(n\) vertices needs at least \(n-1\) edges, and any cycle could lose an edge while staying connected. With exactly \(n-1\) edges there can be no cycle. \(\boxed{\text{Yes}}\)")),
 dict(id="d29q5",sec="12F",kind="worded",tech="TF",q=r"Use Prim's algorithm, starting at \(A\), to find a minimum spanning tree of the courier network from Day 27 (\(AB=5,\ AC=8,\ AD=6,\ BC=4,\ BD=7,\ CD=3\)).",
  s=A(r"\{A\}&\to AB\ (5)",r"\{A,B\}&\to BC\ (4)",r"\{A,B,C\}&\to CD\ (3)",r"\text{total}&=12")+P(r"\(\boxed{AB,\ BC,\ CD;\ 12\text{ km}}\)")),
 dict(id="d29q6",sec="12F",kind="proof",tech="TF",q=r"Prove that every tree with \(n\ge2\) vertices has at least two vertices of degree \(1\).",
  s=P(r"A tree is connected, so every degree is at least \(1\), and \(\sum\deg=2(n-1)=2n-2\). Suppose at most one vertex has degree \(1\). Then at least \(n-1\) vertices have degree \(\ge2\).")+A(r"\sum\deg&\ge2(n-1)+1=2n-1\gt 2n-2")+P(r"This is a contradiction. \(\boxed{\text{At least two leaves}}\)")),
 dict(id="d29q7",sec="12G",kind="worded",tech="TF",q=r"A connected planar graph has \(10\) vertices, each of degree \(3\). How many edges and faces does it have?",
  s=A(r"e&=\tfrac{3\times10}{2}=15",r"f&=2-10+15=7")+P(r"\(\boxed{15\text{ edges},\ 7\text{ faces}}\)")),
 dict(id="d29q8",sec="12G",kind="worded",tech="TF",q=r"A Platonic solid has triangular faces, with \(5\) faces meeting at each vertex. Use Euler's formula to find \(v\), \(e\) and \(f\), and name the solid.",
  s=A(r"3f&=2e,\quad5v=2e",r"\tfrac{2e}{5}-e+\tfrac{2e}{3}&=2",r"e\cdot\tfrac{6-15+10}{15}&=2\Rightarrow e=30",r"v&=12,\ f=20")+P(r"\(\boxed{v=12,\ e=30,\ f=20;\ \text{icosahedron}}\)")),
 dict(id="d29q9",sec="12H",kind="proof",tech="TF",q=r"In a connected graph where every vertex has even degree, a trail starts at \(v\) and never reuses an edge. Explain why it can only get stuck at \(v\).",
  s=P(r"Each time the trail passes through a vertex \(w\ne v\), it uses two edges at \(w\) (in and out). When it arrives at \(w\) it has used an odd number of \(w\)'s edges. Since \(\deg w\) is even, at least one edge at \(w\) is unused, so the trail can leave. It can therefore stop only at \(v\), giving a closed circuit. \(\boxed{\text{Explained}}\)")),
])
W[29]["qs"][1]["q"] = r"Regular and bipartite graphs."

# ---------------- DAY 30: Review Ch 12 ----------------
W[30] = dict(
summary=r"""<p>Checklist: the handshaking lemma, adjacency matrices and \(A^n\), the Euler conditions, Hamiltonian cycles, the edge counts of \(K_n\), \(K_{m,n}\) and trees, Prim's algorithm, and \(v-e+f=2\).</p>""",
examples=[],
qs=[
 dict(id="d30q1",sec="Review",kind="drill",tech="TF",q=r"<b>Section A.</b>",
  parts=[r"How many edges does \(K_{2,5}\) have?",r"A connected planar graph has \(6\) vertices and \(9\) edges. How many faces does it have?"],
  s=A(r"\text{a}\quad2\times5&=\boxed{10}",r"\text{b}\quad f&=2-6+9=\boxed{5}")),
 dict(id="d30q2",sec="Review",kind="proof",tech="TF",q=r"A simple planar graph with no triangles and \(v\ge3\) satisfies \(e\le2v-4\). Use this to prove that \(K_{3,3}\) is not planar.",
  s=P(r"\(K_{3,3}\) is bipartite, so it has no odd cycles and in particular no triangles.")+A(r"v&=6,\ e=9",r"2v-4&=8\lt 9")+P(r"The inequality fails. \(\boxed{K_{3,3}\text{ is not planar}}\)")),
 dict(id="d30q3",sec="Review",kind="proof",tech="TF",q=r"For a simple graph with adjacency matrix \(M\), show that \((M^2)_{ii}=\deg(i)\).",
  s=A(r"(M^2)_{ii}&=\sum_k m_{ik}m_{ki}=\sum_k m_{ik}^2",r"&=\sum_k m_{ik}&&m_{ik}\in\{0,1\}",r"&=\deg(i)")+P(r"\(\boxed{\text{Proved}}\)")),
 dict(id="d30q4",sec="Review",kind="mc",tech="TF",q=r"A tree with \(20\) edges has",opts=[r"\(19\) vertices",r"\(20\) vertices",r"\(21\) vertices",r"\(40\) vertices",r"\(10\) vertices"],s=P(r"\(\boxed{\text{C}}\)")),
 dict(id="d30q5",sec="Review",kind="mc",tech="TF",q=r"Which graph has an Euler circuit?",opts=[r"\(K_4\)",r"\(K_{2,3}\)",r"\(K_{3,3}\)",r"the path \(P_4\)",r"\(C_7\)"],s=P(r"Every vertex of \(C_7\) has degree \(2\). \(K_4\) and \(K_{3,3}\) have vertices of degree \(3\), and \(K_{2,3}\) and \(P_4\) have two odd vertices each. \(\boxed{\text{E}}\)")),
 dict(id="d30q6",sec="Review",kind="mc",tech="TF",q=r"A \(4\)-regular graph on \(9\) vertices has how many edges?",opts=[r"\(13\)",r"\(18\)",r"\(36\)",r"\(9\)",r"\(16\)"],s=A(r"\tfrac{4\times9}{2}&=18")+P(r"\(\boxed{\text{B}}\)")),
 dict(id="d30q7",sec="Review",kind="mc",tech="TF",q=r"A connected planar graph with \(7\) vertices and \(10\) edges has how many faces?",opts=[r"\(3\)",r"\(4\)",r"\(5\)",r"\(17\)",r"\(19\)"],s=A(r"2-7+10&=5")+P(r"\(\boxed{\text{C}}\)")),
 dict(id="d30q8",sec="Review",kind="mc",tech="TF",q=r"Which graph is bipartite?",opts=[r"\(C_3\)",r"\(C_4\)",r"\(C_5\)",r"\(K_4\)",r"\(K_3\)"],s=P(r"\(\boxed{\text{B}}\)")),
 dict(id="d30q9",sec="Review",kind="mc",tech="TF",q=r"Which graph has no Hamiltonian cycle?",opts=[r"\(K_4\)",r"\(C_6\)",r"\(K_{2,3}\)",r"\(K_{3,3}\)",r"\(K_5\)"],s=P(r"A Hamiltonian cycle in a bipartite graph alternates sides, so the two parts must be equal in size. \(2\ne3\). \(\boxed{\text{C}}\)")),
 dict(id="d30q10",sec="Review",kind="ext",tech="TF",min=20,q=r"<b>Extended response.</b> Roads join five towns, with lengths in km as shown."+NET,
  parts=[r"Use Prim's algorithm from \(P\) to find a minimum spanning tree and its length.",r"State the degree of each town. An inspector must travel every road at least once. Where should they start and finish to avoid repeating a road?",r"Find such a route.",r"If the inspector must start and finish at \(R\), what is the shortest total distance?"],
  s=A(r"\text{a}\quad&PR(3),\ RQ(2),\ QS(5),\ ST(1)",r"&\boxed{11\text{ km}}")+
    A(r"\text{b}\quad\deg&:P=2,\ Q=3,\ R=4,\ S=3,\ T=2")+P(r"\(Q\) and \(S\) are the only odd vertices. \(\boxed{\text{Start at }Q,\ \text{finish at }S\text{ (or the reverse)}}\)")+
    A(r"\text{c}\quad&\boxed{Q\!-\!P\!-\!R\!-\!Q\!-\!S\!-\!R\!-\!T\!-\!S}&&\text{all 7 roads once}")+
    A(r"\text{d}\quad\text{total}&=4+3+2+5+6+7+1=28",r"&28+QS=28+5=\boxed{33\text{ km}}")+P(r"Repeating the shortest \(Q\)–\(S\) route makes every degree even, so a closed route exists.")),
 dict(id="d30q11",sec="Review",kind="ext",tech="TF",min=20,q=r"<b>Extended response.</b> A regular polyhedron has faces that are regular \(p\)-gons, with \(q\) faces meeting at each vertex (\(p,q\ge3\)).",
  parts=[r"Show that \(pf=2e\) and \(qv=2e\).",r"Use Euler's formula to show that \(\dfrac1p+\dfrac1q\gt \dfrac12\).",r"Hence list all possible pairs \((p,q)\).",r"Find \(v,e,f\) for \((p,q)=(4,3)\)."],
  s=P(r"a. Each face has \(p\) edges and each edge borders two faces, so \(pf=2e\). Each vertex meets \(q\) edges and each edge has two ends, so \(qv=2e\).")+
    A(r"\text{b}\quad\tfrac{2e}{q}-e+\tfrac{2e}{p}&=2",r"e\left(\tfrac2p+\tfrac2q-1\right)&=2\gt 0",r"\tfrac1p+\tfrac1q&\gt \tfrac12")+
    P(r"c. With \(p,q\ge3\): \(\boxed{(3,3),(3,4),(4,3),(3,5),(5,3)}\), the five Platonic solids.")+
    A(r"\text{d}\quad e\left(\tfrac24+\tfrac23-1\right)&=2\Rightarrow\tfrac e6=2\Rightarrow e=12",r"&\boxed{v=8,\ e=12,\ f=6}&&\text{cube}")),
])

# ---------------- DAY 31: 14A-14D ----------------
W[31] = dict(
summary=r"""
<ul>
<li><b>Discrete random variables</b> (14A): \(\sum p(x)=1\), \(E(X)=\mu=\sum x\,p(x)\), \(\operatorname{Var}(X)=E(X^2)-\mu^2\), and \(\operatorname{sd}=\sqrt{\operatorname{Var}}\). Also \(E(aX+b)=aE(X)+b\) and \(\operatorname{Var}(aX+b)=a^2\operatorname{Var}(X)\).</li>
<li><b>Sums</b> (14B): \(E(X\pm Y)=E(X)\pm E(Y)\) always. For independent \(X,Y\), \(\operatorname{Var}(X\pm Y)=\operatorname{Var}X+\operatorname{Var}Y\). For \(n\) independent copies, \(E=n\mu\) and \(\operatorname{Var}=n\sigma^2\).</li>
<li><b>Samples</b> (14C): a parameter (such as \(\mu\)) describes the population, and a statistic (such as \(\bar x\)) describes a sample. Random sampling avoids bias.</li>
<li><b>Sample mean</b> (14D): \(E(\bar X)=\mu\) and \(\operatorname{sd}(\bar X)=\dfrac{\sigma}{\sqrt n}\). Simulation shows \(\bar X\) clustering around \(\mu\) more tightly as \(n\) grows, with an approximately normal shape.</li>
</ul>""",
examples=[
 dict(q=r"\(X\) takes the values \(0,1,2\) with probabilities \(0.2,0.5,0.3\). Find \(E(X)\) and \(\operatorname{sd}(X)\).",
      s=A(r"E(X)&=0+0.5+0.6=1.1",r"E(X^2)&=0+0.5+1.2=1.7",r"\operatorname{Var}&=1.7-1.21=0.49",r"&\boxed{E(X)=1.1,\ \operatorname{sd}=0.7}")),
 dict(q=r"A fair die has \(\mu=\frac72\) and \(\sigma^2=\frac{35}{12}\). Find the mean and variance of the total of two dice.",
      s=A(r"E&=2\times\tfrac72=7",r"\operatorname{Var}&=2\times\tfrac{35}{12}=\tfrac{35}{6}&&\text{independent}")+P(r"\(\boxed{7;\ \tfrac{35}{6}}\)")),
],
qs=[
 dict(id="d31q1",sec="14A",kind="drill",tech="TF",q=r"\(X\) takes the values \(1,2,3,4\) with probabilities \(0.1,\ 0.3,\ k,\ 0.2\).",
  parts=[r"Find \(k\).",r"Find \(E(X)\).",r"Find \(\operatorname{Var}(X)\)."],
  s=A(r"\text{a}\quad k&=1-0.6=\boxed{0.4}",r"\text{b}\quad E(X)&=0.1+0.6+1.2+0.8=\boxed{2.7}",r"\text{c}\quad E(X^2)&=0.1+1.2+3.6+3.2=8.1",r"\operatorname{Var}&=8.1-2.7^2=\boxed{0.81}")),
 dict(id="d31q2",sec="14A",kind="worded",tech="TF",q=r"A game costs \$5 to play. You roll a fair die and win \$12 for a six, \$6 for a four or five, and nothing otherwise. Find your expected profit per game, and the entry fee that would make the game fair.",
  s=A(r"E(\text{winnings})&=12\times\tfrac16+6\times\tfrac26=2+2=4",r"E(\text{profit})&=4-5=-1")+P(r"\(\boxed{-\$1\text{ per game; a fair fee is }\$4}\)")),
 dict(id="d31q3",sec="14A",kind="drill",tech="TF",q=r"\(E(X)=3\) and \(\operatorname{Var}(X)=2\). Find",
  parts=[r"\(E(4X-1)\)",r"\(\operatorname{sd}(4X-1)\)"],
  s=A(r"\text{a}\quad4(3)-1&=\boxed{11}",r"\text{b}\quad\operatorname{Var}&=16\times2=32,\quad\operatorname{sd}=\boxed{4\sqrt2}")),
 dict(id="d31q4",sec="14B",kind="worded",tech="TF",q=r"Spinner \(X\) gives \(1,2,3\) with equal probability. Independent spinner \(Y\) gives \(0\) or \(2\) with equal probability. Let \(S=X+Y\). Find the distribution of \(S\), and check that \(E(S)=E(X)+E(Y)\) and \(\operatorname{Var}(S)=\operatorname{Var}(X)+\operatorname{Var}(Y)\).",
  s=A(r"S&\in\{1,2,3,3,4,5\},\ \text{each outcome }\tfrac16",r"P(S=3)&=\tfrac13,\ \text{others }\tfrac16",r"E(S)&=\tfrac{18}{6}=3=2+1",r"E(S^2)&=\tfrac{1+4+9+9+16+25}{6}=\tfrac{32}{3}",r"\operatorname{Var}(S)&=\tfrac{32}{3}-9=\tfrac53",r"\operatorname{Var}X+\operatorname{Var}Y&=\tfrac23+1=\tfrac53\ \checkmark")+P(r"\(\boxed{E(S)=3,\ \operatorname{Var}(S)=\tfrac53}\)")),
 dict(id="d31q5",sec="14B",kind="worded",tech="TF",q=r"Apple masses have mean \(150\) g and sd \(10\) g. A bag holds \(6\) apples chosen independently, and the empty bag weighs \(50\) g. Find the mean and sd of the total mass of a full bag.",
  s=A(r"E&=6\times150+50=950",r"\operatorname{Var}&=6\times100=600&&\text{the bag is constant}",r"\operatorname{sd}&=10\sqrt6\approx24.5")+P(r"\(\boxed{950\text{ g},\ 10\sqrt6\text{ g}}\)")),
 dict(id="d31q6",sec="14C",kind="worded",tech="TF",q=r"A council surveys \(200\) people at a gym about how often residents exercise, and finds a mean of \(4.2\) sessions per week.",
  parts=[r"Identify the population, the sample, the parameter of interest and the statistic.",r"Explain why the estimate is likely to be biased, and suggest a better method."],
  s=P(r"a. Population: all residents. Sample: the \(200\) gym users. Parameter: the mean weekly sessions \(\mu\) of all residents. Statistic: \(\bar x=4.2\).")+P(r"b. Gym users exercise more than typical residents, so \(\bar x\) probably overestimates \(\mu\). A better method is a random sample from the electoral roll. \(\boxed{\text{Overestimate; use random sampling}}\)")),
 dict(id="d31q7",sec="14D",kind="worded",tech="TF",q=r"A population has \(\mu=40\) and \(\sigma=12\). Samples of size \(36\) are taken. Find \(E(\bar X)\) and \(\operatorname{sd}(\bar X)\). What sample size would halve this sd?",
  s=A(r"E(\bar X)&=40",r"\operatorname{sd}(\bar X)&=\tfrac{12}{6}=2",r"\tfrac{12}{\sqrt n}&=1\Rightarrow n=144")+P(r"\(\boxed{40;\ 2;\ n=144}\). Quadrupling \(n\) halves the sd.")),
 dict(id="d31q8",sec="14D",kind="worded",tech="CAS",q=r"A CAS generates \(100\) samples of size \(25\) from a uniform distribution on \([0,1]\), which has \(\mu=\frac12\) and \(\sigma^2=\frac1{12}\), and records each sample mean.",
  parts=[r"Predict the mean and sd of the \(100\) sample means.",r"Describe how a histogram of the sample means would change if the sample size were \(100\) instead."],
  s=A(r"\text{a}\quad E(\bar X)&=\tfrac12,\quad\operatorname{sd}=\frac{\sqrt{1/12}}{5}\approx0.058")+P(r"b. It stays centred at \(0.5\) and roughly bell-shaped, but becomes narrower: the sd halves to about \(0.029\). \(\boxed{\text{same centre, half the spread}}\)")),
])

# ---------------- DAY 32: Review Ch 14 ----------------
W[32] = dict(
summary=r"""<p>Checklist: \(\sum p=1\), \(E(X)\), \(\operatorname{Var}=E(X^2)-\mu^2\), linear rules, adding variances only for independent variables, and \(\operatorname{sd}(\bar X)=\sigma/\sqrt n\).</p>""",
examples=[],
qs=[
 dict(id="d32q1",sec="Review",kind="drill",tech="TF",q=r"<b>Section A.</b> \(X\) takes the values \(0,1,2\) with probabilities \(k,2k,3k\).",
  parts=[r"Find \(k\) and \(E(X)\).",r"Find \(\operatorname{Var}(X)\)."],
  s=A(r"\text{a}\quad6k&=1\Rightarrow k=\tfrac16,\quad E(X)=\tfrac{2+6}{6}=\boxed{\tfrac43}",r"\text{b}\quad E(X^2)&=\tfrac{2+12}{6}=\tfrac73,\quad\operatorname{Var}=\tfrac73-\tfrac{16}9=\boxed{\tfrac59}")),
 dict(id="d32q2",sec="Review",kind="worded",tech="TF",q=r"For the \(X\) above, find \(E(2X+3)\) and \(\operatorname{Var}(2X+3)\).",
  s=A(r"E&=2\times\tfrac43+3=\boxed{\tfrac{17}{3}}",r"\operatorname{Var}&=4\times\tfrac59=\boxed{\tfrac{20}{9}}")),
 dict(id="d32q3",sec="Review",kind="worded",tech="TF",q=r"\(X_1\) and \(X_2\) are independent copies of the \(X\) above. Find the mean and variance of \(X_1+X_2\), and explain why this differs from \(2X_1\).",
  s=A(r"E&=\tfrac83,\quad\operatorname{Var}=\tfrac{10}{9}",r"\operatorname{Var}(2X_1)&=4\times\tfrac59=\tfrac{20}{9}")+P(r"\(2X_1\) doubles a single result, so its extremes are not averaged out. Two independent copies partly cancel. \(\boxed{\tfrac83,\ \tfrac{10}9}\)")),
 dict(id="d32q4",sec="Review",kind="mc",tech="TF",q=r"\(X\) is uniform on \(\{1,2,3,4,5\}\). \(E(X)\) is",opts=[r"\(2\)",r"\(2.5\)",r"\(3\)",r"\(3.5\)",r"\(15\)"],s=P(r"\(\boxed{\text{C}}\)")),
 dict(id="d32q5",sec="Review",kind="mc",tech="TF",q=r"If \(\operatorname{Var}(X)=4\), then \(\operatorname{Var}(3X)\) is",opts=[r"\(12\)",r"\(36\)",r"\(7\)",r"\(4\)",r"\(6\)"],s=P(r"\(\boxed{\text{B}}\)")),
 dict(id="d32q6",sec="Review",kind="mc",tech="TF",q=r"With \(\sigma=20\) and \(n=100\), \(\operatorname{sd}(\bar X)\) is",opts=[r"\(0.2\)",r"\(2\)",r"\(20\)",r"\(200\)",r"\(4\)"],s=A(r"\tfrac{20}{10}&=2")+P(r"\(\boxed{\text{B}}\)")),
 dict(id="d32q7",sec="Review",kind="mc",tech="TF",q=r"Which of these is a parameter?",opts=[r"a sample mean \(\bar x\)",r"the population mean \(\mu\)",r"a sample proportion",r"one observation",r"the sample size"],s=P(r"\(\boxed{\text{B}}\)")),
 dict(id="d32q8",sec="Review",kind="mc",tech="TF",q=r"\(E(X)=5\) and \(E(Y)=2\). \(E(X-Y)\) is",opts=[r"\(3\)",r"\(7\)",r"\(10\)",r"\(-3\)",r"cannot be found without independence"],s=P(r"Linearity of expectation needs no independence. \(\boxed{\text{A}}\)")),
 dict(id="d32q9",sec="Review",kind="mc",tech="TF",q=r"\(X\) and \(Y\) are independent with \(\operatorname{Var}X=4\) and \(\operatorname{Var}Y=1\). \(\operatorname{Var}(X-Y)\) is",opts=[r"\(3\)",r"\(5\)",r"\(\sqrt5\)",r"\(15\)",r"\(17\)"],s=P(r"Variances add even for a difference. \(\boxed{\text{B}}\)")),
 dict(id="d32q10",sec="Review",kind="ext",tech="CAS",min=20,q=r"<b>Extended response (CAS allowed).</b> A raffle sells \(1000\) tickets at \$5 each. The prizes are one \$1000, two \$250 and five \$50. Let \(X\) be the net gain of one ticket.",
  parts=[r"Write the probability distribution of \(X\).",r"Find \(E(X)\).",r"Find \(\operatorname{sd}(X)\), to two decimal places.",r"A person buys \(10\) tickets. Find their expected net gain."],
  s=A(r"\text{a}\quad X&:995,\ 245,\ 45,\ -5",r"P&:\tfrac{1}{1000},\ \tfrac{2}{1000},\ \tfrac{5}{1000},\ \tfrac{992}{1000}",r"\text{b}\quad E(\text{prize})&=\tfrac{1000+500+250}{1000}=1.75",r"E(X)&=1.75-5=\boxed{-\$3.25}",r"\text{c}\quad E(\text{prize}^2)&=\tfrac{10^6+2(250)^2+5(50)^2}{1000}=1137.5",r"\operatorname{Var}&=1137.5-1.75^2=\tfrac{18151}{16}",r"\operatorname{sd}&\approx\boxed{33.68}",r"\text{d}\quad10\times(-3.25)&=\boxed{-\$32.50}")+P(r"Part d uses linearity of expectation, which holds even though the tickets are not independent.")),
 dict(id="d32q11",sec="Review",kind="ext",tech="TF",min=20,q=r"<b>Extended response.</b> A machine fills bottles with mean \(500\) mL and sd \(4\) mL.",
  parts=[r"For samples of \(16\) bottles, find \(E(\bar X)\) and \(\operatorname{sd}(\bar X)\).",r"What sample size gives \(\operatorname{sd}(\bar X)=0.5\)?",r"A sample of \(16\) has \(\bar x=497\). How many sds is this below the mean? What might it suggest?",r"Find the mean and sd of the total volume of \(16\) bottles."],
  s=A(r"\text{a}\quad&500,\ \tfrac{4}{4}=1",r"\text{b}\quad\tfrac{4}{\sqrt n}&=0.5\Rightarrow n=64",r"\text{c}\quad\tfrac{497-500}{1}&=-3")+P(r"Three sds below is very unusual if the machine works properly, so it may be under-filling.")+A(r"\text{d}\quad&16\times500=8000,\ \sqrt{16}\times4=16")+P(r"\(\boxed{500,1;\ 64;\ 3\text{ sd below};\ 8000\text{ mL},16\text{ mL}}\)")),
])

# ---------------- DAY 33: 15A-15D ----------------
W[33] = dict(
summary=r"""
<ul>
<li><b>Review</b> (15A): SOH CAH TOA and the exact values for \(30^\circ,45^\circ,60^\circ\). Signs by quadrant follow ASTC. Related angles: \(\sin(180^\circ-\theta)=\sin\theta\) and \(\cos(180^\circ-\theta)=-\cos\theta\).</li>
<li><b>Sine rule</b> (15B): \(\dfrac{a}{\sin A}=\dfrac{b}{\sin B}=\dfrac{c}{\sin C}\). Use it for two angles and a side, or two sides and a non-included angle. The second case can be ambiguous: check \(180^\circ-B\) too.</li>
<li><b>Cosine rule</b> (15C): \(c^2=a^2+b^2-2ab\cos C\), or \(\cos C=\dfrac{a^2+b^2-c^2}{2ab}\). Use it for two sides and the included angle, or for three sides.</li>
<li><b>Area</b> (15D): \(\tfrac12ab\sin C\).</li>
</ul>""",
examples=[
 dict(q=r"In \(\triangle ABC\), \(A=40^\circ\), \(B=65^\circ\) and \(a=10\). Find \(b\) to two decimal places.",
      s=A(r"b&=\frac{10\sin65^\circ}{\sin40^\circ}\approx\boxed{14.10}")),
 dict(q=r"Find \(c\) when \(a=7\), \(b=8\) and \(C=60^\circ\).",
      s=A(r"c^2&=49+64-2(7)(8)\tfrac12=57",r"c&=\boxed{\sqrt{57}}")),
],
qs=[
 dict(id="d33q1",sec="15A",kind="drill",tech="TF",q=r"Give exact values.",
  parts=[r"\(\sin150^\circ\)",r"\(\cos225^\circ\)",r"\(\tan300^\circ\)"],
  s=A(r"\text{a}\quad\sin30^\circ&=\boxed{\tfrac12}&&\text{Q2, sin positive}",r"\text{b}\quad-\cos45^\circ&=\boxed{-\tfrac{\sqrt2}{2}}&&\text{Q3}",r"\text{c}\quad-\tan60^\circ&=\boxed{-\sqrt3}&&\text{Q4}")),
 dict(id="d33q2",sec="15A",kind="worded",tech="TF",q=r"Solve for \(0^\circ\le\theta\le360^\circ\): (i) \(\sin\theta=-\frac{\sqrt3}{2}\); (ii) \(\tan\theta=1\).",
  s=A(r"\text{(i) ref }60^\circ,\ \text{Q3, Q4}&:\ \theta=240^\circ,\ 300^\circ",r"\text{(ii) ref }45^\circ,\ \text{Q1, Q3}&:\ \theta=45^\circ,\ 225^\circ")+P(r"\(\boxed{240^\circ,300^\circ;\ 45^\circ,225^\circ}\)")),
 dict(id="d33q3",sec="15B",kind="worded",tech="CAS",q=r"In \(\triangle ABC\), \(A=35^\circ\), \(B=80^\circ\) and \(c=12\). Solve the triangle, giving sides to two decimal places.",
  s=A(r"C&=180^\circ-115^\circ=65^\circ",r"a&=\frac{12\sin35^\circ}{\sin65^\circ}\approx7.59",r"b&=\frac{12\sin80^\circ}{\sin65^\circ}\approx13.04")+P(r"\(\boxed{C=65^\circ,\ a\approx7.59,\ b\approx13.04}\)")),
 dict(id="d33q4",sec="15B",kind="worded",tech="CAS",q=r"In \(\triangle ABC\), \(a=8\), \(b=10\) and \(A=40^\circ\). Show that there are two possible triangles, and find \(c\) for each, to two decimal places.",
  s=A(r"\sin B&=\frac{10\sin40^\circ}{8}\approx0.8035",r"B&\approx53.46^\circ\text{ or }126.54^\circ&&\text{both give }A+B\lt 180^\circ",r"C&\approx86.54^\circ:\ c=\tfrac{8\sin C}{\sin40^\circ}\approx12.42",r"C&\approx13.46^\circ:\ c\approx2.90")+P(r"\(\boxed{c\approx12.42\text{ or }2.90}\)")),
 dict(id="d33q5",sec="15C",kind="drill",tech="TF",q=r"Use the cosine rule.",
  parts=[r"Find \(c\) when \(a=5\), \(b=8\) and \(C=60^\circ\).",r"Find the largest angle of a triangle with sides \(3,5,7\)."],
  s=A(r"\text{a}\quad c^2&=25+64-40=49\Rightarrow c=\boxed{7}",r"\text{b}\quad\cos C&=\frac{9+25-49}{30}=-\tfrac12\Rightarrow C=\boxed{120^\circ}")),
 dict(id="d33q6",sec="15C",kind="worded",tech="CAS",q=r"Two boats leave a jetty together. Their paths are \(50^\circ\) apart, and their speeds are \(12\) km/h and \(15\) km/h. How far apart are they after \(2\) hours?",
  s=A(r"d^2&=24^2+30^2-2(24)(30)\cos50^\circ",r"d&\approx\boxed{23.46\text{ km}}")),
 dict(id="d33q7",sec="15D",kind="worded",tech="TF",q=r"",
  parts=[r"Find the area of a triangle with sides \(6\) and \(10\) and included angle \(150^\circ\).",r"Another triangle has sides \(6\) and \(10\) and area \(15\sqrt3\). Find the possible included angles."],
  s=A(r"\text{a}\quad\tfrac12(6)(10)\sin150^\circ&=30\times\tfrac12=\boxed{15}",r"\text{b}\quad30\sin\theta&=15\sqrt3\Rightarrow\sin\theta=\tfrac{\sqrt3}{2}",r"\theta&=\boxed{60^\circ\text{ or }120^\circ}")),
 dict(id="d33q8",sec="15D",kind="worded",tech="TF",q=r"A triangular field has sides \(40\), \(50\) and \(60\) m. Find the exact cosine of its largest angle, and hence its exact area.",
  s=A(r"\cos C&=\frac{1600+2500-3600}{2(40)(50)}=\frac18",r"\sin C&=\sqrt{1-\tfrac1{64}}=\frac{\sqrt{63}}{8}=\frac{3\sqrt7}{8}",r"\text{Area}&=\tfrac12(40)(50)\frac{3\sqrt7}{8}=\boxed{375\sqrt7\approx992\text{ m}^2}")),
])
W[33]["qs"][6]["q"] = r"Area of a triangle."

# ---------------- DAY 34: 15E-15H ----------------
W[34] = dict(
summary=r"""
<ul>
<li><b>Circles</b> (15E): \(\pi^c=180^\circ\). With \(\theta\) in radians, arc length is \(r\theta\), sector area \(\tfrac12r^2\theta\), segment area \(\tfrac12r^2(\theta-\sin\theta)\), and chord length \(2r\sin\tfrac\theta2\).</li>
<li><b>Elevation, depression, bearings</b> (15F): angles of elevation and depression are measured from the horizontal. True bearings are measured clockwise from north as three digits, such as \(060^\circ\mathrm T\).</li>
<li><b>3D</b> (15G): find right-angled triangles inside the solid and label every point. The angle between a line and a plane is the angle between the line and its projection onto the plane.</li>
<li><b>Angle between planes</b> (15H): take a line in each plane perpendicular to the common edge at the same point, and measure the angle between them.</li>
</ul>""",
examples=[
 dict(q=r"A sector has radius \(6\) and angle \(\frac{2\pi}{3}\). Find its arc length, its area, and the area of the minor segment.",
      s=A(r"l&=6\times\tfrac{2\pi}{3}=4\pi",r"A_{\text{sector}}&=\tfrac12(36)\tfrac{2\pi}{3}=12\pi",r"A_{\text{seg}}&=18\left(\tfrac{2\pi}{3}-\tfrac{\sqrt3}{2}\right)=\boxed{12\pi-9\sqrt3}")),
 dict(q=r"From a point \(50\) m from the base of a tree, the angle of elevation of the top is \(30^\circ\). Find the tree's exact height.",
      s=A(r"h&=50\tan30^\circ=\boxed{\tfrac{50\sqrt3}{3}\text{ m}}")),
],
qs=[
 dict(id="d34q1",sec="15E",kind="drill",tech="TF",q=r"Convert or calculate.",
  parts=[r"Convert \(150^\circ\) to radians.",r"Convert \(\frac{3\pi}{4}\) to degrees.",r"Find the arc length when \(r=10\) and the angle is \(72^\circ\)."],
  s=A(r"\text{a}\quad150\times\tfrac{\pi}{180}&=\boxed{\tfrac{5\pi}{6}}",r"\text{b}\quad\tfrac{3}{4}\times180^\circ&=\boxed{135^\circ}",r"\text{c}\quad72^\circ&=\tfrac{2\pi}{5},\quad l=10\times\tfrac{2\pi}{5}=\boxed{4\pi}")),
 dict(id="d34q2",sec="15E",kind="worded",tech="TF",q=r"A chord of a circle of radius \(8\) cm subtends a right angle at the centre. Find the exact area of the minor segment.",
  s=A(r"&\tfrac12(64)\left(\tfrac\pi2-\sin\tfrac\pi2\right)",r"&=32\left(\tfrac\pi2-1\right)=\boxed{16\pi-32\text{ cm}^2}")),
 dict(id="d34q3",sec="15E",kind="worded",tech="TF",q=r"A sector of radius \(5\) cm has area \(15\) cm². Find its angle in radians and its perimeter.",
  s=A(r"\tfrac12(25)\theta&=15\Rightarrow\theta=\tfrac65",r"l&=5\times\tfrac65=6",r"P&=6+2(5)=\boxed{16\text{ cm}}")),
 dict(id="d34q4",sec="15F",kind="worded",tech="CAS",q=r"From point \(A\), the angle of elevation of the top of a tower is \(32^\circ\). From \(B\), \(40\) m closer to the tower, it is \(50^\circ\). Find the height of the tower to one decimal place.",
  s=P(r"In the triangle formed by \(A\), \(B\) and the top \(T\): \(\angle ATB=50^\circ-32^\circ=18^\circ\) (exterior angle).")+A(r"BT&=\frac{40\sin32^\circ}{\sin18^\circ}&&\text{sine rule}",r"h&=BT\sin50^\circ\approx\boxed{52.5\text{ m}}")),
 dict(id="d34q5",sec="15F",kind="worded",tech="CAS",q=r"A ship sails \(20\) km on a bearing of \(060^\circ\mathrm T\), then \(30\) km on \(150^\circ\mathrm T\). Find its distance and true bearing from the start.",
  s=P(r"The two legs are at right angles, since \(150^\circ-60^\circ=90^\circ\).")+A(r"d&=\sqrt{400+900}=10\sqrt{13}\approx36.06\text{ km}",r"\theta&=\tan^{-1}\tfrac{30}{20}\approx56.3^\circ",r"\text{bearing}&\approx060^\circ+56.3^\circ=116.3^\circ\mathrm T")+P(r"\(\boxed{10\sqrt{13}\approx36.06\text{ km on }116.3^\circ\mathrm T}\)")),
 dict(id="d34q6",sec="15G",kind="worded",tech="TF",q=r"A cuboid measures \(4\times3\times12\). Find the length of its space diagonal and the exact tangent of the angle the diagonal makes with the base.",
  s=A(r"\text{base diagonal}&=\sqrt{16+9}=5",r"\text{space diagonal}&=\sqrt{25+144}=13",r"\tan\theta&=\tfrac{12}{5}")+P(r"\(\boxed{13;\ \tan\theta=\tfrac{12}{5}}\), so \(\theta\approx67.4^\circ\).")),
 dict(id="d34q7",sec="15G",kind="worded",tech="CAS",q=r"A right pyramid has a square base of side \(10\) and its apex \(12\) above the centre of the base. Find the length of a slant edge and the angle between a slant edge and the base.",
  s=A(r"\text{half-diagonal}&=5\sqrt2",r"\text{edge}&=\sqrt{50+144}=\sqrt{194}\approx13.93",r"\tan\alpha&=\frac{12}{5\sqrt2}\Rightarrow\alpha\approx59.5^\circ")+P(r"\(\boxed{\sqrt{194};\ 59.5^\circ}\)")),
 dict(id="d34q8",sec="15H",kind="worded",tech="CAS",q=r"For the same pyramid, find the angle between a triangular face and the base, and the area of one triangular face.",
  s=P(r"Use the midpoint \(M\) of a base edge: both \(OM\) (in the base) and the slant height (in the face) are perpendicular to that edge.")+A(r"OM&=5,\quad\tan\beta=\tfrac{12}{5}\Rightarrow\beta\approx67.4^\circ",r"\text{slant height}&=\sqrt{25+144}=13",r"\text{face area}&=\tfrac12(10)(13)=65")+P(r"\(\boxed{67.4^\circ;\ 65}\)")),
])

# ---------------- DAY 35: consolidation ----------------
W[35] = dict(
summary=r"""<p>Redo your flagged questions above, then do this mixed set on graphs, statistics and trigonometry.</p>""",
examples=[],
qs=[
 dict(id="d35q1",sec="15A",kind="drill",tech="TF",q=r"Evaluate exactly: \(\cos120^\circ+\sin210^\circ\).",s=A(r"&=-\tfrac12-\tfrac12=\boxed{-1}")),
 dict(id="d35q2",sec="14A",kind="drill",tech="TF",q=r"\(X\) takes the values \(-1,0,3\) with probabilities \(\frac12,\frac14,\frac14\). Find \(E(X)\).",s=A(r"&=-\tfrac12+0+\tfrac34=\boxed{\tfrac14}")),
 dict(id="d35q3",sec="12G",kind="worded",tech="TF",q=r"A connected planar graph has \(12\) vertices, and every face is a triangle. Find \(e\) and \(f\).",
  s=A(r"3f&=2e",r"12-e+\tfrac{2e}{3}&=2\Rightarrow e=30",r"f&=20")+P(r"\(\boxed{e=30,\ f=20}\)")),
 dict(id="d35q4",sec="15C",kind="worded",tech="TF",q=r"A triangle has sides \(5\), \(7\) and \(8\). Find the angle opposite the side of length \(7\), and the exact area.",
  s=A(r"\cos\theta&=\frac{25+64-49}{80}=\tfrac12\Rightarrow\theta=60^\circ",r"\text{Area}&=\tfrac12(5)(8)\sin60^\circ=\boxed{10\sqrt3}")),
 dict(id="d35q5",sec="14B",kind="worded",tech="TF",q=r"Find the mean and variance of the total of \(10\) fair dice.",
  s=A(r"E&=10\times\tfrac72=35",r"\operatorname{Var}&=10\times\tfrac{35}{12}=\tfrac{175}{6}")+P(r"\(\boxed{35;\ \tfrac{175}{6}}\)")),
 dict(id="d35q6",sec="12D",kind="worded",tech="TF",q=r"For the path graph \(A\!-\!B\!-\!C\), find \(M^2\) and \(M^3\). Explain why every diagonal entry of \(M^3\) is \(0\).",
  s=A(r"M&="+M([[0,1,0],[1,0,1],[0,1,0]]),r"M^2&="+M([[1,0,1],[0,2,0],[1,0,1]]),r"M^3&="+M([[0,2,0],[2,0,2],[0,2,0]]))+P(r"The graph is bipartite (\(\{A,C\}\) and \(\{B\}\)), so every closed walk has even length and none has length 3. \(\boxed{\text{no closed walks of length 3}}\)")),
])
