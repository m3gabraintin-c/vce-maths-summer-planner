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
  s=P(r"<b>a.</b>")+
    P(r"Every pair of vertices is joined.")+
    A(r"\binom72&=\frac{7\times6}2",
      r"&=\boxed{21}")+
    P(r"<b>b.</b>")+
    P(r"Each of the \(4\) vertices on one side is joined to all \(5\) on the other.")+
    A(r"4\times5&=\boxed{20}")+
    P(r"<b>c.</b>")+
    A(r"\text{edges}&=\frac{\sum\deg}2&&\text{handshaking lemma}",
      r"&=\frac{3\times10}{2}",
      r"&=\boxed{15}")),
 dict(id="d29q2",sec="12E",kind="worded",tech="TF",q=r"",
  parts=[r"Is there a \(3\)-regular graph with \(7\) vertices?",r"Which of \(C_5\) and \(C_6\) are bipartite?"],
  s=P(r"<b>a.</b>")+
    A(r"\sum\deg&=3\times7",
      r"&=21")+
    P(r"The sum of the degrees must be twice the number of edges, so it must be even. \(21\) is odd.")+
    P(r"\(\boxed{\text{No}}\)")+
    P(r"<b>b.</b>")+
    P(r"A graph is bipartite exactly when it has no odd cycle.")+
    P(r"\(C_6\) is an even cycle: put alternate vertices in two sets, and every edge joins one set to the other.")+
    P(r"\(C_5\) is an odd cycle, so it's not bipartite.")+
    P(r"\(\boxed{C_6\text{ only}}\)")),
 dict(id="d29q3",sec="12E",kind="proof",tech="TF",q=r"Prove that \(K_n\) has \(\dfrac{n(n-1)}{2}\) edges.",
  s=P(r"In \(K_n\), each of the \(n\) vertices is joined to the other \(n-1\) vertices, so each has degree \(n-1\).")+
    A(r"\sum\deg&=n(n-1)",
      r"2|E|&=n(n-1)&&\text{handshaking lemma}",
      r"|E|&=\boxed{\frac{n(n-1)}{2}}")+
    P(r"as required.")),
 dict(id="d29q4",sec="12F",kind="drill",tech="TF",q=r"Trees.",
  parts=[r"A tree has \(15\) vertices. How many edges does it have?",r"A connected graph has \(10\) vertices and \(9\) edges. Must it be a tree?"],
  s=P(r"<b>a.</b>")+
    A(r"\text{edges}&=n-1&&\text{a tree on $n$ vertices}",
      r"&=15-1",
      r"&=\boxed{14}")+
    P(r"<b>b.</b>")+
    P(r"A connected graph on \(10\) vertices needs at least \(10-1=9\) edges.")+
    P(r"Suppose the graph had a cycle. Removing one edge of the cycle would leave it connected, with only \(8\) edges. That's impossible, so there's no cycle.")+
    P(r"A connected graph with no cycles is a tree.")+
    P(r"\(\boxed{\text{Yes}}\)")),
 dict(id="d29q5",sec="12F",kind="worded",tech="TF",q=r"Use Prim's algorithm, starting at \(A\), to find a minimum spanning tree of the courier network from Day 27 (\(AB=5,\ AC=8,\ AD=6,\ BC=4,\ BD=7,\ CD=3\)).",
  s=A(r"\{A\}&\to AB\ (5)",
      r"\{A,B\}&\to BC\ (4)",
      r"\{A,B,C\}&\to CD\ (3)",
      r"\text{total}&=12")+
    P(r"\(\boxed{AB,\ BC,\ CD;\ 12\text{ km}}\)")),
 dict(id="d29q6",sec="12F",kind="proof",tech="TF",q=r"Prove that every tree with \(n\ge2\) vertices has at least two vertices of degree \(1\).",
  s=P(r"A tree is connected, so every degree is at least \(1\), and \(\sum\deg=2(n-1)=2n-2\). Suppose at most one vertex has degree \(1\). Then at least \(n-1\) vertices have degree \(\ge2\).")+
    A(r"\sum\deg&\ge2(n-1)+1=2n-1\gt 2n-2")+
    P(r"This is a contradiction. \(\boxed{\text{At least two leaves}}\)")),
 dict(id="d29q7",sec="12G",kind="worded",tech="TF",q=r"A connected planar graph has \(10\) vertices, each of degree \(3\). How many edges and faces does it have?",
  s=A(r"e&=\frac{\sum\deg}2&&\text{handshaking lemma}",
      r"&=\frac{3\times10}{2}",
      r"&=15",
      r"v-e+f&=2&&\text{Euler's formula}",
      r"10-15+f&=2",
      r"f&=7")+
    P(r"\(\boxed{15\text{ edges},\ 7\text{ faces}}\)")),
 dict(id="d29q8",sec="12G",kind="worded",tech="TF",q=r"A Platonic solid has triangular faces, with \(5\) faces meeting at each vertex. Use Euler's formula to find \(v\), \(e\) and \(f\), and name the solid.",
  s=A(r"3f&=2e",
      r"5v&=2e",
      r"\tfrac{2e}{5}-e+\tfrac{2e}{3}&=2",
      r"e\cdot\tfrac{6-15+10}{15}&=2",
      r"e&=30",
      r"v&=12,\ f=20")+
    P(r"\(\boxed{v=12,\ e=30,\ f=20;\ \text{icosahedron}}\)")),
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
  s=P(r"<b>a.</b>")+
    P(r"Each vertex in the set of \(2\) is joined to all \(5\) in the other set.")+
    A(r"2\times5&=\boxed{10}")+
    P(r"<b>b.</b>")+
    A(r"v-e+f&=2&&\text{Euler's formula}",
      r"6-9+f&=2",
      r"f&=\boxed{5}")),
 dict(id="d30q2",sec="Review",kind="proof",tech="TF",q=r"A simple planar graph with no triangles and \(v\ge3\) satisfies \(e\le2v-4\). Use this to prove that \(K_{3,3}\) is not planar.",
  s=P(r"\(K_{3,3}\) is bipartite, so it has no odd cycles and in particular no triangles.")+
    A(r"v&=6,\ e=9",
      r"2v-4&=8\lt 9")+
    P(r"The inequality fails. \(\boxed{K_{3,3}\text{ is not planar}}\)")),
 dict(id="d30q3",sec="Review",kind="proof",tech="TF",q=r"For a simple graph with adjacency matrix \(M\), show that \((M^2)_{ii}=\deg(i)\).",
  s=A(r"(M^2)_{ii}&=\sum_k m_{ik}m_{ki}",
      r"&=\sum_k m_{ik}^2",
      r"&=\sum_k m_{ik}&&m_{ik}\in\{0,1\}",
      r"&=\deg(i)")+
    P(r"\(\boxed{\text{Proved}}\)")),
 dict(id="d30q4",sec="Review",kind="mc",tech="TF",q=r"A tree with \(20\) edges has",opts=[r"\(19\) vertices",r"\(20\) vertices",r"\(21\) vertices",r"\(40\) vertices",r"\(10\) vertices"],s=P(r"A tree has one more vertex than it has edges.")+
    A(r"n-1&=20",
      r"n&=21")+
    P(r"\(\boxed{\text{C}}\)")),
 dict(id="d30q5",sec="Review",kind="mc",tech="TF",q=r"Which graph has an Euler circuit?",opts=[r"\(K_4\)",r"\(K_{2,3}\)",r"\(K_{3,3}\)",r"the path \(P_4\)",r"\(C_7\)"],s=P(r"A connected graph has an Euler circuit exactly when every degree is even. Check the degrees.")+
    A(r"K_4&:\ 3,3,3,3&&\text{odd}",
      r"K_{2,3}&:\ 3,3,2,2,2&&\text{two odd}",
      r"K_{3,3}&:\ 3,3,3,3,3,3&&\text{odd}",
      r"P_4&:\ 1,2,2,1&&\text{two odd}",
      r"C_7&:\ 2,2,2,2,2,2,2&&\text{all even}")+
    P(r"\(\boxed{\text{E}}\)")),
 dict(id="d30q6",sec="Review",kind="mc",tech="TF",q=r"A \(4\)-regular graph on \(9\) vertices has how many edges?",opts=[r"\(13\)",r"\(18\)",r"\(36\)",r"\(9\)",r"\(16\)"],s=A(r"\text{edges}&=\frac{\sum\deg}{2}&&\text{handshaking lemma}",
      r"&=\frac{4\times9}{2}",
      r"&=18")+
    P(r"\(\boxed{\text{B}}\)")),
 dict(id="d30q7",sec="Review",kind="mc",tech="TF",q=r"A connected planar graph with \(7\) vertices and \(10\) edges has how many faces?",opts=[r"\(3\)",r"\(4\)",r"\(5\)",r"\(17\)",r"\(19\)"],s=A(r"v-e+f&=2&&\text{Euler's formula}",
      r"7-10+f&=2",
      r"f&=5")+
    P(r"\(\boxed{\text{C}}\)")),
 dict(id="d30q8",sec="Review",kind="mc",tech="TF",q=r"Which graph is bipartite?",opts=[r"\(C_3\)",r"\(C_4\)",r"\(C_5\)",r"\(K_4\)",r"\(K_3\)"],s=P(r"A graph is bipartite exactly when it has no odd cycle.")+
    P(r"\(C_3\), \(C_5\) and \(K_3\) are odd cycles, and \(K_4\) contains triangles. \(C_4\) is an even cycle, so alternate vertices can go in two sets.")+
    P(r"\(\boxed{\text{B}}\)")),
 dict(id="d30q9",sec="Review",kind="mc",tech="TF",q=r"Which graph has no Hamiltonian cycle?",opts=[r"\(K_4\)",r"\(C_6\)",r"\(K_{2,3}\)",r"\(K_{3,3}\)",r"\(K_5\)"],s=P(r"A cycle in a bipartite graph alternates between the two sets. So a Hamiltonian cycle needs the two sets to be the same size.")+
    P(r"In \(K_{2,3}\) the sets have \(2\) and \(3\) vertices, and \(2\ne3\), so there's no Hamiltonian cycle. (\(K_4\), \(C_6\), \(K_{3,3}\) and \(K_5\) all have one.)")+
    P(r"\(\boxed{\text{C}}\)")),
 dict(id="d30q10",sec="Review",kind="ext",tech="TF",min=20,q=r"<b>Extended response.</b> Roads join five towns, with lengths in km as shown."+NET,
  parts=[r"Use Prim's algorithm from \(P\) to find a minimum spanning tree and its length.",r"State the degree of each town. An inspector must travel every road at least once. Where should they start and finish to avoid repeating a road?",r"Find such a route.",r"If the inspector must start and finish at \(R\), what is the shortest total distance?"],
  s=P(r"<b>a.</b>")+
    A(r"&PR(3),\ RQ(2),\ QS(5),\ ST(1)")+
    P(r"\(\boxed{11\text{ km}}\)")+
    P(r"<b>b.</b>")+
    A(r"\deg&:P=2,\ Q=3,\ R=4,\ S=3,\ T=2")+
    P(r"\(Q\) and \(S\) are the only odd vertices. \(\boxed{\text{Start at }Q,\ \text{finish at }S\text{ (or the reverse)}}\)")+
    P(r"<b>c.</b>")+
    A(r"&\boxed{Q\!-\!P\!-\!R\!-\!Q\!-\!S\!-\!R\!-\!T\!-\!S}&&\text{all 7 roads once}")+
    P(r"<b>d.</b>")+
    A(r"\text{total}&=4+3+2+5+6+7+1",
      r"&=28",
      r"&28+QS=28+5=\boxed{33\text{ km}}")+
    P(r"Repeating the shortest \(Q\)–\(S\) route makes every degree even, so a closed route exists.")),
 dict(id="d30q11",sec="Review",kind="ext",tech="TF",min=20,q=r"<b>Extended response.</b> A regular polyhedron has faces that are regular \(p\)-gons, with \(q\) faces meeting at each vertex (\(p,q\ge3\)).",
  parts=[r"Show that \(pf=2e\) and \(qv=2e\).",r"Use Euler's formula to show that \(\dfrac1p+\dfrac1q\gt \dfrac12\).",r"Hence list all possible pairs \((p,q)\).",r"Find \(v,e,f\) for \((p,q)=(4,3)\)."],
  s=P(r"<b>a.</b>")+
    P(r"Each face has \(p\) edges and each edge borders two faces, so \(pf=2e\). Each vertex meets \(q\) edges and each edge has two ends, so \(qv=2e\).")+
    P(r"<b>b.</b>")+
    A(r"\tfrac{2e}{q}-e+\tfrac{2e}{p}&=2",
      r"e\left(\tfrac2p+\tfrac2q-1\right)&=2\gt 0",
      r"\tfrac1p+\tfrac1q&\gt \tfrac12")+
    P(r"<b>c.</b>")+
    P(r"With \(p,q\ge3\): \(\boxed{(3,3),(3,4),(4,3),(3,5),(5,3)}\), the five Platonic solids.")+
    P(r"<b>d.</b>")+
    A(r" e\left(\tfrac24+\tfrac23-1\right)&=2",
      r"\tfrac e6&=2",
      r"e&=12",
      r"&\boxed{v=8,\ e=12,\ f=6}&&\text{cube}")),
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
  s=P(r"<b>a.</b>")+
    P(r"The probabilities add to \(1\).")+
    A(r"0.1+0.3+k+0.2&=1",
      r"k&=\boxed{0.4}")+
    P(r"<b>b.</b>")+
    A(r"E(X)&=1(0.1)+2(0.3)+3(0.4)+4(0.2)",
      r"&=0.1+0.6+1.2+0.8",
      r"&=\boxed{2.7}")+
    P(r"<b>c.</b>")+
    A(r"E(X^2)&=1(0.1)+4(0.3)+9(0.4)+16(0.2)",
      r"&=0.1+1.2+3.6+3.2",
      r"&=8.1",
      r"\operatorname{Var}(X)&=E(X^2)-[E(X)]^2",
      r"&=8.1-2.7^2",
      r"&=\boxed{0.81}")),
 dict(id="d31q2",sec="14A",kind="worded",tech="TF",q=r"A game costs \$5 to play. You roll a fair die and win \$12 for a six, \$6 for a four or five, and nothing otherwise. Find your expected profit per game, and the entry fee that would make the game fair.",
  s=A(r"E(\text{winnings})&=12\times\tfrac16+6\times\tfrac26",
      r"&=2+2",
      r"&=4",
      r"E(\text{profit})&=4-5",
      r"&=-1")+
    P(r"\(\boxed{-\$1\text{ per game; a fair fee is }\$4}\)")),
 dict(id="d31q3",sec="14A",kind="drill",tech="TF",q=r"\(E(X)=3\) and \(\operatorname{Var}(X)=2\). Find",
  parts=[r"\(E(4X-1)\)",r"\(\operatorname{sd}(4X-1)\)"],
  s=P(r"<b>a.</b>")+
    A(r"E(4X-1)&=4E(X)-1&&\text{$E(aX+b)=aE(X)+b$}",
      r"&=4(3)-1",
      r"&=\boxed{11}")+
    P(r"<b>b.</b>")+
    A(r"\operatorname{Var}(4X-1)&=4^2\operatorname{Var}(X)&&\text{$\operatorname{Var}(aX+b)=a^2\operatorname{Var}(X)$}",
      r"&=16\times2",
      r"&=32",
      r"\operatorname{sd}(4X-1)&=\sqrt{32}",
      r"&=\boxed{4\sqrt2}")),
 dict(id="d31q4",sec="14B",kind="worded",tech="TF",q=r"Spinner \(X\) gives \(1,2,3\) with equal probability. Independent spinner \(Y\) gives \(0\) or \(2\) with equal probability. Let \(S=X+Y\). Find the distribution of \(S\), and check that \(E(S)=E(X)+E(Y)\) and \(\operatorname{Var}(S)=\operatorname{Var}(X)+\operatorname{Var}(Y)\).",
  s=A(r"S&\in\{1,2,3,3,4,5\},\ \text{each outcome }\tfrac16",
      r"P(S=3)&=\tfrac13,\ \text{others }\tfrac16",
      r"E(S)&=\tfrac{18}{6}",
      r"&=3",
      r"&=2+1",
      r"E(S^2)&=\tfrac{1+4+9+9+16+25}{6}",
      r"&=\tfrac{32}{3}",
      r"\operatorname{Var}(S)&=\tfrac{32}{3}-9",
      r"&=\tfrac53",
      r"\operatorname{Var}X+\operatorname{Var}Y&=\tfrac23+1=\tfrac53\ \checkmark")+
    P(r"\(\boxed{E(S)=3,\ \operatorname{Var}(S)=\tfrac53}\)")),
 dict(id="d31q5",sec="14B",kind="worded",tech="TF",q=r"Apple masses have mean \(150\) g and sd \(10\) g. A bag holds \(6\) apples chosen independently, and the empty bag weighs \(50\) g. Find the mean and sd of the total mass of a full bag.",
  s=P(r"Let \(T\) be the total mass in grams, so \(T=X_1+X_2+\cdots+X_6+50\).")+
    A(r"E(T)&=6\times150+50",
      r"&=950",
      r"\operatorname{Var}(T)&=6\times10^2&&\text{independent; the bag is constant}",
      r"&=600",
      r"\operatorname{sd}(T)&=\sqrt{600}",
      r"&=10\sqrt6",
      r"&\approx24.5")+
    P(r"\(\boxed{950\text{ g},\ 10\sqrt6\text{ g}}\)")),
 dict(id="d31q6",sec="14C",kind="worded",tech="TF",q=r"A council surveys \(200\) people at a gym about how often residents exercise, and finds a mean of \(4.2\) sessions per week.",
  parts=[r"Identify the population, the sample, the parameter of interest and the statistic.",r"Explain why the estimate is likely to be biased, and suggest a better method."],
  s=P(r"<b>a.</b>")+
    P(r"Population: all residents. Sample: the \(200\) gym users. Parameter: the mean weekly sessions \(\mu\) of all residents. Statistic: \(\bar x=4.2\).")+
    P(r"<b>b.</b>")+
    P(r"Gym users exercise more than typical residents, so \(\bar x\) probably overestimates \(\mu\). A better method is a random sample from the electoral roll. \(\boxed{\text{Overestimate; use random sampling}}\)")),
 dict(id="d31q7",sec="14D",kind="worded",tech="TF",q=r"A population has \(\mu=40\) and \(\sigma=12\). Samples of size \(36\) are taken. Find \(E(\bar X)\) and \(\operatorname{sd}(\bar X)\). What sample size would halve this sd?",
  s=A(r"E(\bar X)&=\mu",
      r"&=40",
      r"\operatorname{sd}(\bar X)&=\frac\sigma{\sqrt n}",
      r"&=\frac{12}{\sqrt{36}}",
      r"&=2")+
    P(r"Half of this is \(1\).")+
    A(r"\frac{12}{\sqrt n}&=1",
      r"\sqrt n&=12",
      r"n&=144")+
    P(r"\(\boxed{40;\ 2;\ n=144}\)")+
    P(r"Halving the sd takes four times the sample size.")),
 dict(id="d31q8",sec="14D",kind="worded",tech="CAS",q=r"A CAS generates \(100\) samples of size \(25\) from a uniform distribution on \([0,1]\), which has \(\mu=\frac12\) and \(\sigma^2=\frac1{12}\), and records each sample mean.",
  parts=[r"Predict the mean and sd of the \(100\) sample means.",r"Describe how a histogram of the sample means would change if the sample size were \(100\) instead."],
  s=P(r"<b>a.</b>")+
    A(r" E(\bar X)&=\tfrac12",
      r"\operatorname{sd}&=\frac{\sqrt{1/12}}{5}",
      r"&\approx0.058")+
    P(r"<b>b.</b>")+
    P(r"It stays centred at \(0.5\) and roughly bell-shaped, but becomes narrower: the sd halves to about \(0.029\). \(\boxed{\text{same centre, half the spread}}\)")),
])

# ---------------- DAY 32: Review Ch 14 ----------------
W[32] = dict(
summary=r"""<p>Checklist: \(\sum p=1\), \(E(X)\), \(\operatorname{Var}=E(X^2)-\mu^2\), linear rules, adding variances only for independent variables, and \(\operatorname{sd}(\bar X)=\sigma/\sqrt n\).</p>""",
examples=[],
qs=[
 dict(id="d32q1",sec="Review",kind="drill",tech="TF",q=r"<b>Section A.</b> \(X\) takes the values \(0,1,2\) with probabilities \(k,2k,3k\).",
  parts=[r"Find \(k\) and \(E(X)\).",r"Find \(\operatorname{Var}(X)\)."],
  s=P(r"<b>a.</b>")+
    P(r"The probabilities add to \(1\).")+
    A(r"k+2k+3k&=1",
      r"6k&=1",
      r"k&=\tfrac16",
      r"E(X)&=0\left(\tfrac16\right)+1\left(\tfrac26\right)+2\left(\tfrac36\right)",
      r"&=\tfrac86",
      r"&=\boxed{\tfrac43}")+
    P(r"<b>b.</b>")+
    A(r"E(X^2)&=0^2\left(\tfrac16\right)+1^2\left(\tfrac26\right)+2^2\left(\tfrac36\right)",
      r"&=\tfrac{14}6",
      r"&=\tfrac73",
      r"\operatorname{Var}(X)&=E(X^2)-[E(X)]^2",
      r"&=\tfrac73-\tfrac{16}9",
      r"&=\boxed{\tfrac59}")),
 dict(id="d32q2",sec="Review",kind="worded",tech="TF",q=r"For the \(X\) above, find \(E(2X+3)\) and \(\operatorname{Var}(2X+3)\).",
  s=P(r"From the previous question, \(E(X)=\frac43\) and \(\operatorname{Var}(X)=\frac59\).")+
    A(r"E(2X+3)&=2E(X)+3",
      r"&=2\times\tfrac43+3",
      r"&=\boxed{\tfrac{17}{3}}",
      r"\operatorname{Var}(2X+3)&=2^2\operatorname{Var}(X)&&\text{adding $3$ doesn't change the spread}",
      r"&=4\times\tfrac59",
      r"&=\boxed{\tfrac{20}{9}}")),
 dict(id="d32q3",sec="Review",kind="worded",tech="TF",q=r"\(X_1\) and \(X_2\) are independent copies of the \(X\) above. Find the mean and variance of \(X_1+X_2\), and explain why this differs from \(2X_1\).",
  s=A(r"E&=\tfrac83",
      r"\operatorname{Var}&=\tfrac{10}{9}",
      r"\operatorname{Var}(2X_1)&=4\times\tfrac59",
      r"&=\tfrac{20}{9}")+
    P(r"\(2X_1\) doubles a single result, so its extremes are not averaged out. Two independent copies partly cancel. \(\boxed{\tfrac83,\ \tfrac{10}9}\)")),
 dict(id="d32q4",sec="Review",kind="mc",tech="TF",q=r"\(X\) is uniform on \(\{1,2,3,4,5\}\). \(E(X)\) is",opts=[r"\(2\)",r"\(2.5\)",r"\(3\)",r"\(3.5\)",r"\(15\)"],s=P(r"Each value has probability \(\frac15\).")+
    A(r"E(X)&=\frac{1+2+3+4+5}{5}",
      r"&=\frac{15}5",
      r"&=3")+
    P(r"\(\boxed{\text{C}}\)")),
 dict(id="d32q5",sec="Review",kind="mc",tech="TF",q=r"If \(\operatorname{Var}(X)=4\), then \(\operatorname{Var}(3X)\) is",opts=[r"\(12\)",r"\(36\)",r"\(7\)",r"\(4\)",r"\(6\)"],s=A(r"\operatorname{Var}(3X)&=3^2\operatorname{Var}(X)&&\text{$\operatorname{Var}(aX)=a^2\operatorname{Var}(X)$}",
      r"&=9\times4",
      r"&=36")+
    P(r"\(\boxed{\text{B}}\)")),
 dict(id="d32q6",sec="Review",kind="mc",tech="TF",q=r"With \(\sigma=20\) and \(n=100\), \(\operatorname{sd}(\bar X)\) is",opts=[r"\(0.2\)",r"\(2\)",r"\(20\)",r"\(200\)",r"\(4\)"],s=A(r"\operatorname{sd}(\bar X)&=\frac{\sigma}{\sqrt n}",
      r"&=\frac{20}{\sqrt{100}}",
      r"&=\frac{20}{10}",
      r"&=2")+
    P(r"\(\boxed{\text{B}}\)")),
 dict(id="d32q7",sec="Review",kind="mc",tech="TF",q=r"Which of these is a parameter?",opts=[r"a sample mean \(\bar x\)",r"the population mean \(\mu\)",r"a sample proportion",r"one observation",r"the sample size"],s=P(r"A parameter describes the whole population. A statistic describes a sample.")+
    P(r"\(\bar x\) and a sample proportion are statistics, and one observation and the sample size also belong to the sample. The population mean \(\mu\) is a parameter.")+
    P(r"\(\boxed{\text{B}}\)")),
 dict(id="d32q8",sec="Review",kind="mc",tech="TF",q=r"\(E(X)=5\) and \(E(Y)=2\). \(E(X-Y)\) is",opts=[r"\(3\)",r"\(7\)",r"\(10\)",r"\(-3\)",r"cannot be found without independence"],s=A(r"E(X-Y)&=E(X)-E(Y)&&\text{true with or without independence}",
      r"&=5-2",
      r"&=3")+
    P(r"\(\boxed{\text{A}}\)")),
 dict(id="d32q9",sec="Review",kind="mc",tech="TF",q=r"\(X\) and \(Y\) are independent with \(\operatorname{Var}X=4\) and \(\operatorname{Var}Y=1\). \(\operatorname{Var}(X-Y)\) is",opts=[r"\(3\)",r"\(5\)",r"\(\sqrt5\)",r"\(15\)",r"\(17\)"],s=A(r"\operatorname{Var}(X-Y)&=\operatorname{Var}(X)+(-1)^2\operatorname{Var}(Y)&&\text{independent}",
      r"&=4+1&&\text{variances add, even for a difference}",
      r"&=5")+
    P(r"\(\boxed{\text{B}}\)")),
 dict(id="d32q10",sec="Review",kind="ext",tech="CAS",min=20,q=r"<b>Extended response (CAS allowed).</b> A raffle sells \(1000\) tickets at \$5 each. The prizes are one \$1000, two \$250 and five \$50. Let \(X\) be the net gain of one ticket.",
  parts=[r"Write the probability distribution of \(X\).",r"Find \(E(X)\).",r"Find \(\operatorname{sd}(X)\), to two decimal places.",r"A person buys \(10\) tickets. Find their expected net gain."],
  s=P(r"<b>a.</b>")+
    A(r" X&:995,\ 245,\ 45,\ -5",
      r"P&:\tfrac{1}{1000},\ \tfrac{2}{1000},\ \tfrac{5}{1000},\ \tfrac{992}{1000}")+
    P(r"<b>b.</b>")+
    A(r" E(\text{prize})&=\tfrac{1000+500+250}{1000}",
      r"&=1.75",
      r"E(X)&=1.75-5",
      r"&=\boxed{-\$3.25}")+
    P(r"<b>c.</b>")+
    A(r" E(\text{prize}^2)&=\tfrac{10^6+2(250)^2+5(50)^2}{1000}",
      r"&=1137.5",
      r"\operatorname{Var}&=1137.5-1.75^2",
      r"&=\tfrac{18151}{16}",
      r"\operatorname{sd}&\approx\boxed{33.68}")+
    P(r"<b>d.</b>")+
    A(r"10\times(-3.25)&=\boxed{-\$32.50}")+
    P(r"Part d uses linearity of expectation, which holds even though the tickets are not independent.")),
 dict(id="d32q11",sec="Review",kind="ext",tech="TF",min=20,q=r"<b>Extended response.</b> A machine fills bottles with mean \(500\) mL and sd \(4\) mL.",
  parts=[r"For samples of \(16\) bottles, find \(E(\bar X)\) and \(\operatorname{sd}(\bar X)\).",r"What sample size gives \(\operatorname{sd}(\bar X)=0.5\)?",r"A sample of \(16\) has \(\bar x=497\). How many sds is this below the mean? What might it suggest?",r"Find the mean and sd of the total volume of \(16\) bottles."],
  s=P(r"<b>a.</b>")+
    A(r"\mu_{\bar X}&=500",
      r"\operatorname{sd}(\bar X)&=\frac\sigma{\sqrt n}",
      r"&=\frac4{\sqrt{16}}",
      r"&=1")+
    P(r"<b>b.</b>")+
    A(r"\frac4{\sqrt n}&=0.5",
      r"\sqrt n&=8",
      r"n&=64")+
    P(r"<b>c.</b>")+
    A(r"\frac{497-500}{1}&=-3")+
    P(r"\(497\) is \(3\) standard deviations below the mean. That's very unusual if the machine works properly, so it may be under-filling.")+
    P(r"<b>d.</b>")+
    P(r"Let \(T\) be the total volume of the \(16\) bottles.")+
    A(r"E(T)&=16\times500",
      r"&=8000",
      r"\operatorname{Var}(T)&=16\times4^2&&\text{independent}",
      r"\operatorname{sd}(T)&=\sqrt{16}\times4",
      r"&=16")+
    P(r"\(\boxed{500,1;\ 64;\ 3\text{ sd below};\ 8000\text{ mL},16\text{ mL}}\)")),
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
  s=P(r"Find the quadrant and the reference angle, then the sign.")+
    P(r"<b>a.</b>")+
    A(r"\sin150^\circ&=\sin30^\circ&&\text{Q2, sin positive}",
      r"&=\boxed{\tfrac12}")+
    P(r"<b>b.</b>")+
    A(r"\cos225^\circ&=-\cos45^\circ&&\text{Q3, cos negative}",
      r"&=\boxed{-\tfrac{\sqrt2}{2}}")+
    P(r"<b>c.</b>")+
    A(r"\tan300^\circ&=-\tan60^\circ&&\text{Q4, tan negative}",
      r"&=\boxed{-\sqrt3}")),
 dict(id="d33q2",sec="15A",kind="worded",tech="TF",q=r"Solve for \(0^\circ\le\theta\le360^\circ\): (i) \(\sin\theta=-\frac{\sqrt3}{2}\); (ii) \(\tan\theta=1\).",
  s=P(r"(i) \(\sin\theta\) is negative, so \(\theta\) is in Q3 or Q4. The reference angle is \(60^\circ\).")+
    A(r"\theta&=180^\circ+60^\circ\ \text{or}\ 360^\circ-60^\circ",
      r"&=240^\circ\ \text{or}\ 300^\circ")+
    P(r"(ii) \(\tan\theta\) is positive, so \(\theta\) is in Q1 or Q3. The reference angle is \(45^\circ\).")+
    A(r"\theta&=45^\circ\ \text{or}\ 180^\circ+45^\circ",
      r"&=45^\circ\ \text{or}\ 225^\circ")+
    P(r"\(\boxed{240^\circ,300^\circ;\ 45^\circ,225^\circ}\)")),
 dict(id="d33q3",sec="15B",kind="worded",tech="CAS",q=r"In \(\triangle ABC\), \(A=35^\circ\), \(B=80^\circ\) and \(c=12\). Solve the triangle, giving sides to two decimal places.",
  s=A(r"C&=180^\circ-115^\circ",
      r"&=65^\circ",
      r"a&=\frac{12\sin35^\circ}{\sin65^\circ}",
      r"&\approx7.59",
      r"b&=\frac{12\sin80^\circ}{\sin65^\circ}",
      r"&\approx13.04")+
    P(r"\(\boxed{C=65^\circ,\ a\approx7.59,\ b\approx13.04}\)")),
 dict(id="d33q4",sec="15B",kind="worded",tech="CAS",q=r"In \(\triangle ABC\), \(a=8\), \(b=10\) and \(A=40^\circ\). Show that there are two possible triangles, and find \(c\) for each, to two decimal places.",
  s=A(r"\sin B&=\frac{10\sin40^\circ}{8}",
      r"&\approx0.8035",
      r"B&\approx53.46^\circ\text{ or }126.54^\circ&&\text{both give }A+B\lt 180^\circ",
      r"C&\approx86.54^\circ:\ c=\tfrac{8\sin C}{\sin40^\circ}\approx12.42",
      r"C&\approx13.46^\circ:\ c\approx2.90")+
    P(r"\(\boxed{c\approx12.42\text{ or }2.90}\)")),
 dict(id="d33q5",sec="15C",kind="drill",tech="TF",q=r"Use the cosine rule.",
  parts=[r"Find \(c\) when \(a=5\), \(b=8\) and \(C=60^\circ\).",r"Find the largest angle of a triangle with sides \(3,5,7\)."],
  s=P(r"<b>a.</b>")+
    A(r"c^2&=a^2+b^2-2ab\cos C&&\text{cosine rule}",
      r"&=5^2+8^2-2(5)(8)\cos60^\circ",
      r"&=25+64-40",
      r"&=49",
      r"c&=\boxed{7}")+
    P(r"<b>b.</b>")+
    P(r"The largest angle is opposite the longest side, \(7\).")+
    A(r"\cos C&=\frac{a^2+b^2-c^2}{2ab}",
      r"&=\frac{3^2+5^2-7^2}{2(3)(5)}",
      r"&=\frac{-15}{30}",
      r"&=-\tfrac12",
      r"C&=\boxed{120^\circ}")),
 dict(id="d33q6",sec="15C",kind="worded",tech="CAS",q=r"Two boats leave a jetty together. Their paths are \(50^\circ\) apart, and their speeds are \(12\) km/h and \(15\) km/h. How far apart are they after \(2\) hours?",
  s=P(r"Find how far each boat has gone after \(2\) hours.")+
    A(r"12\times2&=24\text{ km}",
      r"15\times2&=30\text{ km}")+
    P(r"Two sides and the included angle are known, so use the cosine rule. Let \(d\) km be the distance between the boats.")+
    A(r"d^2&=24^2+30^2-2(24)(30)\cos50^\circ",
      r"&\approx550.39",
      r"d&\approx\boxed{23.46\text{ km}}")),
 dict(id="d33q7",sec="15D",kind="worded",tech="TF",q=r"",
  parts=[r"Find the area of a triangle with sides \(6\) and \(10\) and included angle \(150^\circ\).",r"Another triangle has sides \(6\) and \(10\) and area \(15\sqrt3\). Find the possible included angles."],
  s=P(r"Use \(\text{Area}=\frac12ab\sin\theta\), where \(\theta\) is the included angle.")+
    P(r"<b>a.</b>")+
    A(r"\text{Area}&=\tfrac12(6)(10)\sin150^\circ",
      r"&=30\times\tfrac12",
      r"&=\boxed{15}")+
    P(r"<b>b.</b>")+
    A(r"\tfrac12(6)(10)\sin\theta&=15\sqrt3",
      r"30\sin\theta&=15\sqrt3",
      r"\sin\theta&=\tfrac{\sqrt3}{2}")+
    P(r"Sine is positive in Q1 and Q2, and both angles are possible in a triangle.")+
    A(r"\theta&=\boxed{60^\circ\text{ or }120^\circ}")),
 dict(id="d33q8",sec="15D",kind="worded",tech="TF",q=r"A triangular field has sides \(40\), \(50\) and \(60\) m. Find the exact cosine of its largest angle, and hence its exact area.",
  s=A(r"\cos C&=\frac{1600+2500-3600}{2(40)(50)}",
      r"&=\frac18",
      r"\sin C&=\sqrt{1-\tfrac1{64}}",
      r"&=\frac{\sqrt{63}}{8}",
      r"&=\frac{3\sqrt7}{8}",
      r"\text{Area}&=\tfrac12(40)(50)\frac{3\sqrt7}{8}",
      r"&=\boxed{375\sqrt7\approx992\text{ m}^2}")),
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
  s=P(r"\(180^\circ\) is \(\pi\) radians.")+
    P(r"<b>a.</b>")+
    A(r"150^\circ&=150\times\tfrac{\pi}{180}",
      r"&=\boxed{\tfrac{5\pi}{6}}")+
    P(r"<b>b.</b>")+
    A(r"\tfrac{3\pi}4&=\tfrac{3\pi}{4}\times\tfrac{180^\circ}\pi",
      r"&=\boxed{135^\circ}")+
    P(r"<b>c.</b>")+
    P(r"Convert the angle to radians first.")+
    A(r"72^\circ&=72\times\tfrac\pi{180}",
      r"&=\tfrac{2\pi}{5}",
      r"l&=r\theta",
      r"&=10\times\tfrac{2\pi}{5}",
      r"&=\boxed{4\pi}")),
 dict(id="d34q2",sec="15E",kind="worded",tech="TF",q=r"A chord of a circle of radius \(8\) cm subtends a right angle at the centre. Find the exact area of the minor segment.",
  s=A(r"\text{segment}&=\text{sector}-\text{triangle}",
      r"&=\tfrac12r^2(\theta-\sin\theta)",
      r"&=\tfrac12(8)^2\left(\tfrac\pi2-\sin\tfrac\pi2\right)&&\text{$90^\circ=\frac\pi2$}",
      r"&=32\left(\tfrac\pi2-1\right)",
      r"&=\boxed{16\pi-32\text{ cm}^2}")),
 dict(id="d34q3",sec="15E",kind="worded",tech="TF",q=r"A sector of radius \(5\) cm has area \(15\) cm². Find its angle in radians and its perimeter.",
  s=A(r"\tfrac12r^2\theta&=15&&\text{sector area}",
      r"\tfrac12(5)^2\theta&=15",
      r"\theta&=\tfrac{30}{25}",
      r"&=\tfrac65")+
    P(r"The angle is \(\frac65\) radians.")+
    A(r"l&=r\theta",
      r"&=5\times\tfrac65",
      r"&=6")+
    P(r"The perimeter is the arc and two radii.")+
    A(r"P&=6+2(5)",
      r"&=\boxed{16\text{ cm}}")),
 dict(id="d34q4",sec="15F",kind="worded",tech="CAS",q=r"From point \(A\), the angle of elevation of the top of a tower is \(32^\circ\). From \(B\), \(40\) m closer to the tower, it is \(50^\circ\). Find the height of the tower to one decimal place.",
  s=P(r"In the triangle formed by \(A\), \(B\) and the top \(T\): \(\angle ATB=50^\circ-32^\circ=18^\circ\) (exterior angle).")+
    A(r"BT&=\frac{40\sin32^\circ}{\sin18^\circ}&&\text{sine rule}",
      r"h&=BT\sin50^\circ",
      r"&\approx\boxed{52.5\text{ m}}")),
 dict(id="d34q5",sec="15F",kind="worded",tech="CAS",q=r"A ship sails \(20\) km on a bearing of \(060^\circ\mathrm T\), then \(30\) km on \(150^\circ\mathrm T\). Find its distance and true bearing from the start.",
  s=P(r"The two legs are at right angles, since \(150^\circ-60^\circ=90^\circ\).")+
    A(r"d&=\sqrt{400+900}",
      r"&=10\sqrt{13}",
      r"&\approx36.06\text{ km}",
      r"\theta&=\tan^{-1}\tfrac{30}{20}",
      r"&\approx56.3^\circ",
      r"\text{bearing}&\approx060^\circ+56.3^\circ",
      r"&=116.3^\circ\mathrm T")+
    P(r"\(\boxed{10\sqrt{13}\approx36.06\text{ km on }116.3^\circ\mathrm T}\)")),
 dict(id="d34q6",sec="15G",kind="worded",tech="TF",q=r"A cuboid measures \(4\times3\times12\). Find the length of its space diagonal and the exact tangent of the angle the diagonal makes with the base.",
  s=P(r"Use Pythagoras' theorem in the \(4\times3\) base.")+
    A(r"\text{base diagonal}&=\sqrt{4^2+3^2}",
      r"&=5")+
    P(r"The space diagonal is the hypotenuse of a right-angled triangle with sides \(5\) and \(12\).")+
    A(r"\text{space diagonal}&=\sqrt{5^2+12^2}",
      r"&=13",
      r"\tan\theta&=\frac{\text{height}}{\text{base diagonal}}",
      r"&=\tfrac{12}{5}")+
    P(r"\(\boxed{13;\ \tan\theta=\tfrac{12}{5}}\)")+
    P(r"So \(\theta\approx67.4^\circ\).")),
 dict(id="d34q7",sec="15G",kind="worded",tech="CAS",q=r"A right pyramid has a square base of side \(10\) and its apex \(12\) above the centre of the base. Find the length of a slant edge and the angle between a slant edge and the base.",
  s=A(r"\text{half-diagonal}&=5\sqrt2",
      r"\text{edge}&=\sqrt{50+144}",
      r"&=\sqrt{194}",
      r"&\approx13.93",
      r"\tan\alpha&=\frac{12}{5\sqrt2}",
      r"\alpha&\approx59.5^\circ")+
    P(r"\(\boxed{\sqrt{194};\ 59.5^\circ}\)")),
 dict(id="d34q8",sec="15H",kind="worded",tech="CAS",q=r"For the same pyramid, find the angle between a triangular face and the base, and the area of one triangular face.",
  s=P(r"Use the midpoint \(M\) of a base edge: both \(OM\) (in the base) and the slant height (in the face) are perpendicular to that edge.")+
    A(r"OM&=5",
      r"\tan\beta&=\tfrac{12}{5}",
      r"\beta&\approx67.4^\circ",
      r"\text{slant height}&=\sqrt{25+144}",
      r"&=13",
      r"\text{face area}&=\tfrac12(10)(13)",
      r"&=65")+
    P(r"\(\boxed{67.4^\circ;\ 65}\)")),
])

# ---------------- DAY 35: consolidation ----------------
W[35] = dict(
summary=r"""<p>Redo your flagged questions above, then do this mixed set on graphs, statistics and trigonometry.</p>""",
examples=[],
qs=[
 dict(id="d35q1",sec="15A",kind="drill",tech="TF",q=r"Evaluate exactly: \(\cos120^\circ+\sin210^\circ\).",s=A(r"\cos120^\circ&=-\cos60^\circ&&\text{Q2}",
      r"&=-\tfrac12",
      r"\sin210^\circ&=-\sin30^\circ&&\text{Q3}",
      r"&=-\tfrac12",
      r"\cos120^\circ+\sin210^\circ&=-\tfrac12-\tfrac12",
      r"&=\boxed{-1}")),
 dict(id="d35q2",sec="14A",kind="drill",tech="TF",q=r"\(X\) takes the values \(-1,0,3\) with probabilities \(\frac12,\frac14,\frac14\). Find \(E(X)\).",s=A(r"E(X)&=\sum x\Pr(X=x)",
      r"&=(-1)\left(\tfrac12\right)+0\left(\tfrac14\right)+3\left(\tfrac14\right)",
      r"&=-\tfrac12+0+\tfrac34",
      r"&=\boxed{\tfrac14}")),
 dict(id="d35q3",sec="12G",kind="worded",tech="TF",q=r"A connected planar graph has \(12\) vertices, and every face is a triangle. Find \(e\) and \(f\).",
  s=P(r"Every face has \(3\) edges, and each edge borders \(2\) faces.")+
    A(r"3f&=2e",
      r"f&=\tfrac{2e}3",
      r"v-e+f&=2&&\text{Euler's formula}",
      r"12-e+\tfrac{2e}{3}&=2",
      r"\tfrac e3&=10",
      r"e&=30",
      r"f&=\tfrac{60}3",
      r"&=20")+
    P(r"\(\boxed{e=30,\ f=20}\)")),
 dict(id="d35q4",sec="15C",kind="worded",tech="TF",q=r"A triangle has sides \(5\), \(7\) and \(8\). Find the angle opposite the side of length \(7\), and the exact area.",
  s=P(r"Let \(\theta\) be the angle opposite the side \(7\).")+
    A(r"\cos\theta&=\frac{5^2+8^2-7^2}{2(5)(8)}&&\text{cosine rule}",
      r"&=\frac{40}{80}",
      r"&=\tfrac12",
      r"\theta&=60^\circ")+
    P(r"\(\theta\) is between the sides \(5\) and \(8\).")+
    A(r"\text{Area}&=\tfrac12(5)(8)\sin60^\circ",
      r"&=20\times\tfrac{\sqrt3}2",
      r"&=\boxed{10\sqrt3}")),
 dict(id="d35q5",sec="14B",kind="worded",tech="TF",q=r"Find the mean and variance of the total of \(10\) fair dice.",
  s=P(r"For one fair die, \(E(X)=\frac72\) and \(\operatorname{Var}(X)=\frac{35}{12}\). Let \(T\) be the total of \(10\) dice.")+
    A(r"E(T)&=10\times\tfrac72",
      r"&=35",
      r"\operatorname{Var}(T)&=10\times\tfrac{35}{12}&&\text{the dice are independent}",
      r"&=\tfrac{175}{6}")+
    P(r"\(\boxed{35;\ \tfrac{175}{6}}\)")),
 dict(id="d35q6",sec="12D",kind="worded",tech="TF",q=r"For the path graph \(A\!-\!B\!-\!C\), find \(M^2\) and \(M^3\). Explain why every diagonal entry of \(M^3\) is \(0\).",
  s=A(r"M&=\begin{bmatrix}0&1&0\\1&0&1\\0&1&0\end{bmatrix}",
      r"M^2&=\begin{bmatrix}1&0&1\\0&2&0\\1&0&1\end{bmatrix}",
      r"M^3&=\begin{bmatrix}0&2&0\\2&0&2\\0&2&0\end{bmatrix}")+
    P(r"The graph is bipartite (\(\{A,C\}\) and \(\{B\}\)), so every closed walk has even length and none has length 3. \(\boxed{\text{no closed walks of length 3}}\)")),
])
