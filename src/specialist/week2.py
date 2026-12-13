# Week 2 content (Days 8-14). Same conventions as week1.py.
from week1 import A
W = {}

def P(t): return "<p>" + t + "</p>"

# ---------------- DAY 8: Review Ch 3 ----------------
W[8] = dict(
summary=r"""<p>Checklist: \(t_n=a+(n-1)d\) and \(t_n=ar^{n-1}\); \(S_n\) for both types; \(S_\infty=\frac{a}{1-r}\) only when \(|r|\lt 1\); steady state \(k=\frac{d}{1-r}\) for \(t_n=rt_{n-1}+d\); solving \(r^n\gt c\) by logarithms or CAS and rounding up. Section A and the multiple choice are technology-free.</p>""",
examples=[],
qs=[
 dict(id="d8q1",sec="Review",kind="drill",tech="TF",q=r"<b>Section A, technology-free.</b>",
  parts=[r"An arithmetic sequence has \(t_3=7\) and \(t_8=22\). Find \(t_{20}\).",r"Find the sum to infinity of \(18-12+8-\cdots\)"],
  s=P(r"a")+A(r"5d&=22-7=15\Rightarrow d=3",r"a&=7-2(3)=1",r"t_{20}&=1+19(3)=\boxed{58}")+
    P(r"b")+A(r"r&=\frac{-12}{18}=-\frac23&&|r|\lt 1",r"S_\infty&=\frac{18}{1+\frac23}=\frac{18}{\frac53}=\boxed{\frac{54}{5}}")),
 dict(id="d8q2",sec="Review",kind="worded",tech="TF",q=r"Find the sum of all multiples of \(7\) between \(100\) and \(500\).",
  s=A(r"\text{first}&=105=7\times15,\quad\text{last}=497=7\times71",r"n&=71-15+1=57",r"S&=\frac{57}{2}(105+497)",r"&=57\times301=\boxed{17\,157}")),
 dict(id="d8q3",sec="Review",kind="proof",tech="TF",q=r"A sequence has \(t_1=1\) and \(t_n=2t_{n-1}+3\). Show that \(t_n=2^{n+1}-3\).",
  s=A(r"k&=\frac{3}{1-2}=-3&&\text{steady state}",r"t_n&=k+(t_1-k)2^{n-1}",r"&=-3+4\times2^{n-1}",r"&=\boxed{2^{n+1}-3}")+P(r"Check: \(t_2=2(1)+3=5\) and \(2^3-3=5\).")),
 dict(id="d8q4",sec="Review",kind="mc",tech="TF",q=r"An arithmetic sequence has third term \(12\) and sixth term \(30\). The common difference is",
  opts=[r"\(4\)",r"\(6\)",r"\(8\)",r"\(18\)",r"\(3\)"],
  s=A(r"3d&=30-12=18\Rightarrow d=6")+P(r"\(\boxed{\text{B}}\)")),
 dict(id="d8q5",sec="Review",kind="mc",tech="TF",q=r"The fifth term of the geometric sequence \(81,27,9,\ldots\) is",
  opts=[r"\(3\)",r"\(\frac13\)",r"\(1\)",r"\(\frac19\)",r"\(0\)"],
  s=A(r"t_5&=81\left(\tfrac13\right)^4=\frac{81}{81}=1")+P(r"\(\boxed{\text{C}}\)")),
 dict(id="d8q6",sec="Review",kind="mc",tech="TF",q=r"The sum of the first \(10\) terms of \(2+5+8+\cdots\) is",
  opts=[r"\(29\)",r"\(145\)",r"\(155\)",r"\(160\)",r"\(310\)"],
  s=A(r"S_{10}&=5(4+9\times3)=5\times31=155")+P(r"\(\boxed{\text{C}}\)")),
 dict(id="d8q7",sec="Review",kind="mc",tech="TF",q=r"Which of these series has a sum to infinity?",
  opts=[r"\(1+2+4+\cdots\)",r"\(1-1+1-\cdots\)",r"\(3+2+\frac43+\cdots\)",r"\(5-10+20-\cdots\)",r"\(1+1.1+1.21+\cdots\)"],
  s=P(r"Only C has \(|r|\lt 1\), with \(r=\frac23\). B has \(r=-1\), which does not converge. \(\boxed{\text{C}}\)")),
 dict(id="d8q8",sec="Review",kind="mc",tech="TF",q=r"For \(t_{n+1}=0.8t_n+10\), the terms approach",
  opts=[r"\(8\)",r"\(10\)",r"\(12.5\)",r"\(50\)",r"\(80\)"],
  s=A(r"k&=\frac{10}{1-0.8}=50")+P(r"\(\boxed{\text{D}}\)")),
 dict(id="d8q9",sec="Review",kind="mc",tech="TF",q=r"If \(x,\ 10,\ 50\) are consecutive terms of a geometric sequence, then \(x\) is",
  opts=[r"\(2\)",r"\(5\)",r"\(-30\)",r"\(30\)",r"\(\frac15\)"],
  s=A(r"10^2&=50x\Rightarrow x=2")+P(r"\(\boxed{\text{A}}\)")),
 dict(id="d8q10",sec="Review",kind="ext",tech="CAS",min=20,q=r"<b>Extended response (CAS allowed).</b> Fiona deposits $2000 at the start of each year into an account paying \(5\%\) p.a., compounded annually. Let \(B_n\) be the balance at the end of year \(n\), so \(B_0=0\) and \(B_n=1.05(B_{n-1}+2000)\).",
  parts=[r"Find \(B_1\) and \(B_2\).",r"By writing \(B_n\) as a geometric series, show that \(B_n=42\,000(1.05^n-1)\).",r"At the end of which year does the balance first exceed $50 000?"],
  s=P(r"a")+A(r"B_1&=1.05(0+2000)=2100",r"B_2&=1.05(2100+2000)=4305",r"&\boxed{B_1=\$2100,\ B_2=\$4305}")+
    P(r"b. Each deposit grows for a different number of years: the last for 1 year, the first for \(n\) years.")+
    A(r"B_n&=2000(1.05+1.05^2+\cdots+1.05^n)",r"&=2000\times\frac{1.05(1.05^n-1)}{1.05-1}&&a=1.05,\ r=1.05",r"&=2000\times21(1.05^n-1)",r"&=\boxed{42\,000(1.05^n-1)}")+
    P(r"c")+A(r"42\,000(1.05^n-1)&\gt 50\,000",r"1.05^n&\gt \frac{46}{21}",r"n&\gt \frac{\ln\frac{46}{21}}{\ln1.05}\approx16.07&&\text{CAS}",r"B_{16}&\approx49\,681,\quad B_{17}\approx54\,265",r"&\boxed{\text{End of year }17}")),
 dict(id="d8q11",sec="Review",kind="ext",tech="TF",min=20,q=r"<b>Extended response.</b> A square has side length \(1\). A second square is drawn by joining the midpoints of its sides, a third by joining the midpoints of the second, and so on forever.",
  parts=[r"Show that each square's side is \(\frac{1}{\sqrt2}\) times the previous one, and write the area \(A_n\) of the \(n\)th square.",r"Find the total area of all the squares.",r"Find the total perimeter of all the squares, in the form \(a+b\sqrt2\).",r"Find the first square whose area is less than \(\frac{1}{1000}\)."],
  s=P(r"a. A new side joins two midpoints, so it is the hypotenuse of a right triangle with legs \(\frac s2\) and \(\frac s2\).")+
    A(r"\text{new side}&=\sqrt{\tfrac{s^2}{4}+\tfrac{s^2}{4}}=\frac{s}{\sqrt2}",r"A_n&=\left(\tfrac{1}{\sqrt2}\right)^{2(n-1)}=\boxed{\left(\tfrac12\right)^{n-1}}")+
    P(r"b")+A(r"S_\infty&=\frac{1}{1-\frac12}=\boxed{2}")+
    P(r"c. Perimeters: \(4,\ \frac{4}{\sqrt2},\ 2,\ldots\) with \(r=\frac{1}{\sqrt2}\).")+
    A(r"S_\infty&=\frac{4}{1-\frac{1}{\sqrt2}}=\frac{4\sqrt2}{\sqrt2-1}",r"&=\frac{4\sqrt2(\sqrt2+1)}{2-1}&&\text{rationalise}",r"&=\boxed{8+4\sqrt2}")+
    P(r"d")+A(r"\left(\tfrac12\right)^{n-1}&\lt \frac{1}{1000}",r"2^{n-1}&\gt 1000",r"2^9&=512,\quad2^{10}=1024",r"n-1&=10",r"&\boxed{\text{The 11th square}}")),
])

# ---------------- DAY 9: Ch 4 ----------------
W[9] = dict(
summary=r"""
<ul>
<li><b>Identities</b> (4A): if two polynomials are equal for all \(x\), their coefficients are equal. Expand and equate coefficients, or substitute convenient values of \(x\).</li>
<li><b>Quadratics</b> (4B): \(x=\dfrac{-b\pm\sqrt{\Delta}}{2a}\) with \(\Delta=b^2-4ac\). If \(\Delta\gt 0\) there are two real solutions, if \(\Delta=0\) one, and if \(\Delta\lt 0\) none. Completing the square: \(ax^2+bx+c=a\left(x+\frac{b}{2a}\right)^2+c-\frac{b^2}{4a}\).</li>
<li><b>Rate problems</b> (4C): time is distance over speed, and a job done in \(t\) hours has rate \(\frac1t\) per hour. Equations with \(\frac1x\) terms become quadratics. Reject solutions that make no sense.</li>
<li><b>Partial fractions</b> (4D), for a proper fraction: distinct linear factors give \(\frac{A}{x-a}+\frac{B}{x-b}\); a repeated factor gives \(\frac{A}{x-a}+\frac{B}{(x-a)^2}\); an irreducible quadratic gives \(\frac{Bx+C}{x^2+k}\).</li>
<li><b>Simultaneous equations</b> (4E): substitute the line into the curve to get a quadratic. Its discriminant counts the intersections, and \(\Delta=0\) means the line is a tangent.</li>
</ul>""",
examples=[
 dict(q=r"Find \(a,b,c\) such that \(2x^2+5x-1\equiv a(x+1)^2+b(x+1)+c\).",
      s=A(r"\text{RHS}&=ax^2+(2a+b)x+(a+b+c)",r"a&=2",r"2a+b&=5\Rightarrow b=1",r"a+b+c&=-1\Rightarrow c=-4",r"&\boxed{a=2,\ b=1,\ c=-4}")),
 dict(q=r"Express \(\dfrac{5x+1}{(x-1)(x+2)}\) in partial fractions.",
      s=A(r"5x+1&=A(x+2)+B(x-1)",r"x=1:\ 6&=3A\Rightarrow A=2",r"x=-2:\ -9&=-3B\Rightarrow B=3",r"&\boxed{\frac{2}{x-1}+\frac{3}{x+2}}")),
],
qs=[
 dict(id="d9q1",sec="4A",kind="drill",tech="TF",q=r"Find the constants.",
  parts=[r"\(x^3-6x^2+11x-6\equiv(x-1)(x^2+ax+b)\)",r"\(x^2+6x+1\equiv(x+p)^2+q\)"],
  s=P(r"a")+A(r"(x-1)(x^2+ax+b)&=x^3+(a-1)x^2+(b-a)x-b",r"a-1&=-6\Rightarrow a=-5",r"-b&=-6\Rightarrow b=6",r"\text{check }b-a&=11\ \checkmark",r"&\boxed{a=-5,\ b=6}")+
    P(r"b")+A(r"(x+p)^2+q&=x^2+2px+p^2+q",r"2p&=6\Rightarrow p=3",r"9+q&=1\Rightarrow q=-8",r"&\boxed{p=3,\ q=-8}")),
 dict(id="d9q2",sec="4A",kind="worded",tech="TF",q=r"Find constants \(a,b,c\) such that \(n^3\equiv a\,n(n-1)(n-2)+b\,n(n-1)+c\,n\) for all \(n\).",
  s=A(r"n(n-1)(n-2)&=n^3-3n^2+2n",r"n(n-1)&=n^2-n",r"n^3:\ a&=1",r"n^2:\ -3a+b&=0\Rightarrow b=3",r"n:\ 2a-b+c&=0\Rightarrow c=1",r"&\boxed{a=1,\ b=3,\ c=1}")),
 dict(id="d9q3",sec="4B",kind="drill",tech="TF",q=r"Solve.",
  parts=[r"\(2x^2-7x+3=0\)",r"\(x^2-4x-1=0\), giving exact answers"],
  s=P(r"a")+A(r"(2x-1)(x-3)&=0",r"x&=\boxed{\tfrac12\text{ or }3}")+
    P(r"b")+A(r"x&=\frac{4\pm\sqrt{16+4}}{2}",r"&=\frac{4\pm2\sqrt5}{2}",r"&=\boxed{2\pm\sqrt5}")),
 dict(id="d9q4",sec="4B",kind="proof",tech="TF",q=r"Show that \(kx^2+(k+3)x+1=0\) has two distinct real solutions for every real \(k\ne0\).",
  s=A(r"\Delta&=(k+3)^2-4k",r"&=k^2+2k+9",r"&=(k+1)^2+8&&\text{complete the square}",r"&\ge8\gt 0")+P(r"Since \(k\ne0\) the equation is quadratic and \(\Delta\gt 0\). \(\boxed{\text{Two distinct real solutions for all }k\ne0}\)")),
 dict(id="d9q5",sec="4B",kind="worded",tech="TF",q=r"Find the values of \(m\) for which \(x^2-2(m+1)x+9=0\) has exactly one solution.",
  s=A(r"\Delta&=4(m+1)^2-36=0",r"(m+1)^2&=9",r"m+1&=\pm3",r"m&=\boxed{2\text{ or }-4}")),
 dict(id="d9q6",sec="4C",kind="worded",tech="TF",q=r"A car travels \(240\) km. If its average speed were \(20\) km/h faster, the trip would take \(1\) hour less. Find its average speed.",
  s=A(r"\frac{240}{v}-\frac{240}{v+20}&=1",r"240(v+20)-240v&=v(v+20)",r"v^2+20v-4800&=0",r"(v+80)(v-60)&=0",r"v&=60&&v\gt 0",r"&\boxed{60\text{ km/h}}")),
 dict(id="d9q7",sec="4C",kind="worded",tech="TF",q=r"Pipe A alone fills a tank in \(5\) hours more than pipe B alone. Together they fill it in \(6\) hours. How long does each pipe take alone?",
  s=P(r"Let B take \(t\) hours, so A takes \(t+5\) hours.")+A(r"\frac1t+\frac{1}{t+5}&=\frac16&&\text{rates add}",r"6(t+5)+6t&=t(t+5)",r"t^2-7t-30&=0",r"(t-10)(t+3)&=0",r"t&=10&&t\gt 0",r"&\boxed{\text{B: }10\text{ h},\ \text{A: }15\text{ h}}")),
 dict(id="d9q8",sec="4D",kind="drill",tech="TF",q=r"Express in partial fractions.",
  parts=[r"\(\dfrac{3x+7}{x^2+3x+2}\)",r"\(\dfrac{x+5}{(x-1)^2}\)"],
  s=P(r"a")+A(r"\frac{3x+7}{(x+1)(x+2)}&=\frac{A}{x+1}+\frac{B}{x+2}",r"3x+7&=A(x+2)+B(x+1)",r"x=-1:\ A&=4",r"x=-2:\ 1&=-B\Rightarrow B=-1",r"&\boxed{\frac{4}{x+1}-\frac{1}{x+2}}")+
    P(r"b")+A(r"x+5&=A(x-1)+B",r"A&=1&&\text{equate }x\text{ terms}",r"-A+B&=5\Rightarrow B=6",r"&\boxed{\frac{1}{x-1}+\frac{6}{(x-1)^2}}")),
 dict(id="d9q9",sec="4D",kind="worded",tech="TF",q=r"Express \(\dfrac{2x^2+x+3}{(x+1)(x^2+1)}\) in partial fractions.",
  s=A(r"\frac{2x^2+x+3}{(x+1)(x^2+1)}&=\frac{A}{x+1}+\frac{Bx+C}{x^2+1}",r"2x^2+x+3&=A(x^2+1)+(Bx+C)(x+1)",r"x=-1:\ 4&=2A\Rightarrow A=2",r"x^2:\ 2&=A+B\Rightarrow B=0",r"\text{constant}:\ 3&=A+C\Rightarrow C=1",r"\text{check }x:\ 1&=B+C\ \checkmark",r"&\boxed{\frac{2}{x+1}+\frac{1}{x^2+1}}")),
 dict(id="d9q10",sec="4E",kind="worded",tech="TF",q=r"",
  parts=[r"Find where the line \(y=x+1\) meets the circle \(x^2+y^2=13\).",r"Find the values of \(c\) for which \(y=x+c\) is a tangent to the circle."],
  s=P(r"a")+A(r"x^2+(x+1)^2&=13",r"2x^2+2x-12&=0",r"(x+3)(x-2)&=0",r"&\boxed{(2,3)\text{ and }(-3,-2)}")+
    P(r"b")+A(r"x^2+(x+c)^2&=13",r"2x^2+2cx+c^2-13&=0",r"\Delta&=4c^2-8(c^2-13)=104-4c^2",r"\Delta=0:\ c^2&=26",r"c&=\boxed{\pm\sqrt{26}}")),
])
W[9]["qs"][-1]["q"] = r"A line and a circle."

# ---------------- DAY 10: Review Ch 4 ----------------
W[10] = dict(
summary=r"""<p>Checklist: equating coefficients, completing the square, the discriminant, setting up rate equations, all three partial-fraction forms, and line–curve intersections with the tangency condition \(\Delta=0\).</p>""",
examples=[],
qs=[
 dict(id="d10q1",sec="Review",kind="drill",tech="TF",q=r"<b>Section A, technology-free.</b>",
  parts=[r"Solve \(3x^2+2x-2=0\), giving exact answers.",r"Express \(\dfrac{1}{x(x+1)}\) in partial fractions."],
  s=P(r"a")+A(r"x&=\frac{-2\pm\sqrt{4+24}}{6}",r"&=\frac{-2\pm2\sqrt7}{6}",r"&=\boxed{\frac{-1\pm\sqrt7}{3}}")+
    P(r"b")+A(r"1&=A(x+1)+Bx",r"x=0:\ A&=1;\quad x=-1:\ B=-1",r"&\boxed{\frac1x-\frac{1}{x+1}}")),
 dict(id="d10q2",sec="Review",kind="worded",tech="TF",q=r"Use the result of Section A part b to evaluate \(\dfrac{1}{1\times2}+\dfrac{1}{2\times3}+\cdots+\dfrac{1}{99\times100}\).",
  s=A(r"&=\left(1-\tfrac12\right)+\left(\tfrac12-\tfrac13\right)+\cdots+\left(\tfrac{1}{99}-\tfrac{1}{100}\right)",r"&=1-\frac{1}{100}&&\text{middle terms cancel}",r"&=\boxed{\frac{99}{100}}")),
 dict(id="d10q3",sec="Review",kind="worded",tech="TF",q=r"Find \(a,b,c\) such that \(3x^2-12x+5\equiv a(x-b)^2+c\), and hence state the minimum value of \(3x^2-12x+5\) and where it occurs.",
  s=A(r"a(x-b)^2+c&=ax^2-2abx+ab^2+c",r"a&=3",r"-6b&=-12\Rightarrow b=2",r"12+c&=5\Rightarrow c=-7",r"3(x-2)^2-7&\ge-7&&\text{a square is never negative}",r"&\boxed{a=3,\ b=2,\ c=-7;\ \text{minimum }-7\text{ at }x=2}")),
 dict(id="d10q4",sec="Review",kind="mc",tech="TF",q=r"The discriminant of \(2x^2-3x+5\) is",
  opts=[r"\(49\)",r"\(-31\)",r"\(31\)",r"\(-49\)",r"\(29\)"],
  s=A(r"(-3)^2-4(2)(5)&=9-40=-31")+P(r"\(\boxed{\text{B}}\)")),
 dict(id="d10q5",sec="Review",kind="mc",tech="TF",q=r"The number of real solutions of \(x^2+4=4x\) is",
  opts=[r"\(0\)",r"\(1\)",r"\(2\)",r"\(3\)",r"infinitely many"],
  s=A(r"x^2-4x+4&=(x-2)^2=0")+P(r"One solution, \(x=2\). \(\boxed{\text{B}}\)")),
 dict(id="d10q6",sec="Review",kind="mc",tech="TF",q=r"If \(x^3+ax+b\equiv(x-2)(x^2+2x-1)\), then",
  opts=[r"\(a=-5,\ b=2\)",r"\(a=5,\ b=-2\)",r"\(a=-3,\ b=2\)",r"\(a=-5,\ b=-2\)",r"\(a=3,\ b=-2\)"],
  s=A(r"(x-2)(x^2+2x-1)&=x^3+2x^2-x-2x^2-4x+2",r"&=x^3-5x+2")+P(r"\(\boxed{\text{A}}\)")),
 dict(id="d10q7",sec="Review",kind="mc",tech="TF",q=r"The correct partial-fraction form of \(\dfrac{x+3}{(x-1)(x^2+4)}\) is",
  opts=[r"\(\dfrac{A}{x-1}+\dfrac{B}{x^2+4}\)",r"\(\dfrac{A}{x-1}+\dfrac{Bx+C}{x^2+4}\)",r"\(\dfrac{A}{x-1}+\dfrac{B}{x-2}+\dfrac{C}{x+2}\)",r"\(\dfrac{Ax+B}{x-1}+\dfrac{C}{x^2+4}\)",r"\(\dfrac{A}{x-1}+\dfrac{B}{(x^2+4)^2}\)"],
  s=P(r"\(x^2+4\) does not factorise over \(\mathbb R\), so it takes a linear numerator. \(\boxed{\text{B}}\)")),
 dict(id="d10q8",sec="Review",kind="mc",tech="TF",q=r"The line \(y=2x+k\) is a tangent to \(y=x^2\) when \(k\) equals",
  opts=[r"\(1\)",r"\(-1\)",r"\(2\)",r"\(-2\)",r"\(0\)"],
  s=A(r"x^2-2x-k&=0",r"\Delta&=4+4k=0\Rightarrow k=-1")+P(r"\(\boxed{\text{B}}\)")),
 dict(id="d10q9",sec="Review",kind="mc",tech="TF",q=r"The solutions of \(2x^2-6x+1=0\) have sum \(S\) and product \(P\). Then",
  opts=[r"\(S=3,\ P=\frac12\)",r"\(S=-3,\ P=\frac12\)",r"\(S=6,\ P=1\)",r"\(S=3,\ P=2\)",r"\(S=-6,\ P=1\)"],
  s=A(r"x&=\frac{6\pm\sqrt{28}}{4}=\frac{3\pm\sqrt7}{2}",r"S&=\frac{3+\sqrt7}{2}+\frac{3-\sqrt7}{2}=3",r"P&=\frac{9-7}{4}=\frac12")+P(r"\(\boxed{\text{A}}\)")),
 dict(id="d10q10",sec="Review",kind="ext",tech="TF",min=20,q=r"<b>Extended response.</b> A boat travels \(30\) km upstream and \(30\) km back. Its speed in still water is \(16\) km/h and the current flows at \(c\) km/h, where \(0\lt c\lt 16\).",
  parts=[r"The round trip takes \(4\) hours. Find \(c\).",r"If the round trip takes \(T\) hours, show that \(c^2=256-\dfrac{960}{T}\).",r"Explain why \(T\) must be more than \(\frac{15}{4}\) hours."],
  s=P(r"a")+A(r"\frac{30}{16-c}+\frac{30}{16+c}&=4",r"\frac{30(16+c)+30(16-c)}{256-c^2}&=4",r"960&=4(256-c^2)",r"c^2&=16",r"c&=\boxed{4\text{ km/h}}&&c\gt 0")+
    P(r"b")+A(r"\frac{960}{256-c^2}&=T",r"256-c^2&=\frac{960}{T}",r"c^2&=\boxed{256-\frac{960}{T}}")+
    P(r"c")+A(r"c^2&\gt 0\Rightarrow\frac{960}{T}\lt 256",r"T&\gt \frac{960}{256}=\boxed{\frac{15}{4}}")+P(r"\(\frac{15}{4}\) hours is the time with no current. Any current slows the upstream leg more than it speeds the downstream leg.")),
 dict(id="d10q11",sec="Review",kind="ext",tech="CAS",min=20,q=r"<b>Extended response (CAS allowed).</b> Consider the parabola \(y=x^2-4x+5\) and the line \(y=mx+1\).",
  parts=[r"Show that the \(x\)-coordinates of any intersection points satisfy \(x^2-(4+m)x+4=0\).",r"Find the values of \(m\) for which the line is a tangent to the parabola.",r"Find the point of contact for each tangent.",r"For which values of \(m\) does the line meet the parabola at two points?"],
  s=P(r"a")+A(r"x^2-4x+5&=mx+1",r"x^2-(4+m)x+4&=0")+
    P(r"b")+A(r"\Delta&=(4+m)^2-16=0",r"4+m&=\pm4",r"m&=\boxed{0\text{ or }-8}")+
    P(r"c")+A(r"m=0:\ x^2-4x+4&=0\Rightarrow x=2,\ y=1",r"m=-8:\ x^2+4x+4&=0\Rightarrow x=-2,\ y=-8(-2)+1=17",r"&\boxed{(2,1)\text{ and }(-2,17)}")+
    P(r"d")+A(r"(4+m)^2&\gt 16",r"4+m\gt 4\ &\text{or}\ 4+m\lt -4",r"&\boxed{m\gt 0\text{ or }m\lt -8}")),
])

# ---------------- DAY 11: 6A-6C ----------------
W[11] = dict(
summary=r"""
<ul>
<li>A <b>conditional</b> statement reads "if \(P\) then \(Q\)" (\(P\Rightarrow Q\)). Write integers as even \(=2k\) and odd \(=2k+1\), with \(k\in\mathbb Z\). \(a\mid b\) means \(b=ma\) for some integer \(m\).</li>
<li><b>Direct proof</b> (6A): assume \(P\) and reason step by step to \(Q\). For inequalities, start from something known to be true, such as \((a-b)^2\ge0\).</li>
<li><b>Contrapositive</b> (6B): \(P\Rightarrow Q\) is equivalent to \(\text{not }Q\Rightarrow\text{not }P\). Use it when "not \(Q\)" gives you more to work with.</li>
<li><b>Contradiction</b> (6C): assume the statement is false and deduce something impossible. Classic results are that \(\sqrt2\) is irrational and that there are infinitely many primes.</li>
<li>Write proofs in sentences, with "Let…", "Then…", "Therefore…", and finish by restating what was proved.</li>
</ul>""",
examples=[
 dict(q=r"Prove that the sum of two odd integers is even.",
      s=P(r"Let the odd integers be \(2m+1\) and \(2n+1\), where \(m,n\in\mathbb Z\).")+A(r"(2m+1)+(2n+1)&=2m+2n+2",r"&=2(m+n+1)")+P(r"Since \(m+n+1\in\mathbb Z\), the sum is even. \(\boxed{\text{Proved}}\)")),
 dict(q=r"Prove that if \(n^2\) is even, then \(n\) is even.",
      s=P(r"Contrapositive: if \(n\) is odd, then \(n^2\) is odd. Let \(n=2k+1\).")+A(r"n^2&=4k^2+4k+1",r"&=2(2k^2+2k)+1")+P(r"This is odd, so the contrapositive holds and hence so does the statement. \(\boxed{\text{Proved}}\)")),
],
qs=[
 dict(id="d11q1",sec="6A",kind="proof",tech="TF",q=r"Prove that the product of any two consecutive integers is even.",
  s=P(r"Let the integers be \(n\) and \(n+1\).")+P(r"Case 1: \(n=2k\) is even. Then \(n(n+1)=2k(n+1)\), which is even.")+P(r"Case 2: \(n=2k+1\) is odd. Then \(n+1=2(k+1)\), so \(n(n+1)=2(k+1)n\), which is even.")+P(r"\(\boxed{n(n+1)\text{ is even for every integer }n}\)")),
 dict(id="d11q2",sec="6A",kind="proof",tech="TF",q=r"Prove that \(a^2+b^2\ge2ab\) for all real numbers \(a\) and \(b\). When does equality hold?",
  s=A(r"(a-b)^2&\ge0&&\text{a real square is non-negative}",r"a^2-2ab+b^2&\ge0",r"a^2+b^2&\ge2ab")+P(r"Equality holds exactly when \((a-b)^2=0\), that is, when \(a=b\). \(\boxed{a^2+b^2\ge2ab,\ \text{equality iff }a=b}\)")),
 dict(id="d11q3",sec="6A",kind="proof",tech="TF",q=r"Prove that if \(n\) is odd, then \(n^2-1\) is divisible by \(8\).",
  s=P(r"Let \(n=2k+1\), where \(k\in\mathbb Z\).")+A(r"n^2-1&=4k^2+4k",r"&=4k(k+1)")+P(r"\(k(k+1)\) is a product of consecutive integers, so it is even: \(k(k+1)=2j\). Then \(n^2-1=8j\). \(\boxed{8\mid n^2-1}\)")),
 dict(id="d11q4",sec="6B",kind="drill",tech="TF",q=r"Write the contrapositive of each statement.",
  parts=[r"If \(n^2\) is odd, then \(n\) is odd.",r"If \(x\gt 2\), then \(x^2\gt 4\)."],
  s=P(r"a. \(\boxed{\text{If }n\text{ is even, then }n^2\text{ is even.}}\)")+P(r"b. The negation of \(x\gt 2\) is \(x\le2\). \(\boxed{\text{If }x^2\le4\text{, then }x\le2.}\)")),
 dict(id="d11q5",sec="6B",kind="proof",tech="TF",q=r"Let \(n\) be an integer. Prove that if \(5n+3\) is even, then \(n\) is odd.",
  s=P(r"Contrapositive: if \(n\) is even, then \(5n+3\) is odd. Let \(n=2k\).")+A(r"5n+3&=10k+3",r"&=2(5k+1)+1")+P(r"This is odd, which proves the contrapositive. \(\boxed{\text{If }5n+3\text{ is even, then }n\text{ is odd.}}\)")),
 dict(id="d11q6",sec="6B",kind="proof",tech="TF",q=r"Let \(x,y\in\mathbb R\). Prove that if \(x+y\gt 10\), then \(x\gt 5\) or \(y\gt 5\).",
  s=P(r"Contrapositive: if \(x\le5\) and \(y\le5\), then \(x+y\le10\). Adding the two inequalities gives \(x+y\le10\).")+P(r"\(\boxed{\text{Proved by contrapositive}}\)")),
 dict(id="d11q7",sec="6C",kind="proof",tech="TF",q=r"Prove that \(\sqrt3\) is irrational. You may first show that if \(3\nmid p\), then \(3\nmid p^2\).",
  s=P(r"Lemma: if \(3\nmid p\), then \(p=3k\pm1\) and \(p^2=9k^2\pm6k+1=3(3k^2\pm2k)+1\), so \(3\nmid p^2\). Hence if \(3\mid p^2\), then \(3\mid p\).")+
    P(r"Assume \(\sqrt3=\frac pq\) with \(p,q\in\mathbb N\) and no common factor.")+A(r"p^2&=3q^2&&\Rightarrow3\mid p^2\Rightarrow3\mid p",r"p&=3m",r"9m^2&=3q^2",r"q^2&=3m^2&&\Rightarrow3\mid q")+
    P(r"Then 3 divides both \(p\) and \(q\), which contradicts their having no common factor. \(\boxed{\sqrt3\text{ is irrational}}\)")),
 dict(id="d11q8",sec="6C",kind="proof",tech="TF",q=r"Prove that there are no integers \(a\) and \(b\) such that \(14a+21b=100\).",
  s=P(r"Assume such integers exist.")+A(r"14a+21b&=7(2a+3b)=100")+P(r"So \(7\mid100\), since \(2a+3b\in\mathbb Z\). But \(100=7\times14+2\), a contradiction. \(\boxed{\text{No such integers exist}}\)")),
 dict(id="d11q9",sec="6C",kind="proof",tech="TF",q=r"Prove that if \(a\) is rational and \(b\) is irrational, then \(a+b\) is irrational.",
  s=P(r"Assume \(a+b=r\) is rational. Then \(b=r-a\).")+P(r"A difference of two rationals is rational: \(\frac pq-\frac st=\frac{pt-qs}{qt}\). So \(b\) is rational, a contradiction.")+P(r"\(\boxed{a+b\text{ is irrational}}\)")),
])

# ---------------- DAY 12: 6D-6F ----------------
W[12] = dict(
summary=r"""
<ul>
<li><b>Equivalence</b> (6D): \(P\Leftrightarrow Q\) ("if and only if") needs two proofs, \(P\Rightarrow Q\) and \(Q\Rightarrow P\). The converse of \(P\Rightarrow Q\) is \(Q\Rightarrow P\), and it may be false.</li>
<li><b>Quantifiers</b> (6E): \(\forall\) means "for all" and \(\exists\) means "there exists". The negation of "\(\forall x,\ P(x)\)" is "\(\exists x,\ \text{not }P(x)\)", and the negation of "\(\exists x,\ P(x)\)" is "\(\forall x,\ \text{not }P(x)\)". One counterexample disproves a "for all" claim.</li>
<li><b>Induction</b> (6F): to prove \(P(n)\) for all \(n\ge n_0\):
 <ol><li>Base case: check \(P(n_0)\).</li><li>Inductive step: assume \(P(k)\) and prove \(P(k+1)\).</li><li>Conclude that \(P(n)\) holds for all \(n\ge n_0\).</li></ol>
 Show exactly where you use the assumption.</li>
</ul>""",
examples=[
 dict(q=r"Prove by induction that \(1+3+5+\cdots+(2n-1)=n^2\) for all \(n\in\mathbb N\).",
      s=P(r"Base case: \(n=1\): the LHS is \(1\) and the RHS is \(1^2=1\). Assume \(1+3+\cdots+(2k-1)=k^2\).")+A(r"1+3+\cdots+(2k-1)+(2k+1)&=k^2+2k+1&&\text{by the assumption}",r"&=(k+1)^2")+P(r"So \(P(k)\Rightarrow P(k+1)\), and by induction \(\boxed{\text{the result holds for all }n\in\mathbb N}\).")),
 dict(q=r"Disprove: “for every \(n\in\mathbb N\), \(n^2+n+41\) is prime.”",
      s=A(r"n=40:\ 40^2+40+41&=1681=41^2")+P(r"\(\boxed{n=40\text{ is a counterexample}}\)")),
],
qs=[
 dict(id="d12q1",sec="6D",kind="proof",tech="TF",q=r"Let \(n\in\mathbb Z\). Prove that \(n\) is odd if and only if \(n^2\) is odd.",
  s=P(r"(\(\Rightarrow\)) Let \(n=2k+1\). Then \(n^2=2(2k^2+2k)+1\), which is odd.")+P(r"(\(\Leftarrow\)) Contrapositive: if \(n=2k\) is even, then \(n^2=2(2k^2)\) is even. So if \(n^2\) is odd, \(n\) is odd.")+P(r"\(\boxed{n\text{ odd}\iff n^2\text{ odd}}\)")),
 dict(id="d12q2",sec="6D",kind="proof",tech="TF",q=r"Prove that for real \(x\), \(x^2-5x+6\lt 0\iff2\lt x\lt 3\).",
  s=A(r"x^2-5x+6&=(x-2)(x-3)")+P(r"(\(\Leftarrow\)) If \(2\lt x\lt 3\), then \(x-2\gt 0\) and \(x-3\lt 0\), so the product is negative.")+
    P(r"(\(\Rightarrow\)) If the product is negative, the factors have opposite signs. Since \(x-2\gt x-3\), we must have \(x-3\lt 0\lt x-2\), so \(2\lt x\lt 3\).")+P(r"\(\boxed{\text{Both directions proved}}\)")),
 dict(id="d12q3",sec="6E",kind="drill",tech="TF",q=r"Write the negation of each statement in plain words.",
  parts=[r"Every student in the class passed.",r"There exists a real number \(x\) with \(x^2=-1\).",r"For all \(n\in\mathbb N\), \(n^2\ge n\)."],
  s=P(r"a. \(\boxed{\text{Some student in the class did not pass.}}\)")+P(r"b. \(\boxed{\text{For every real }x,\ x^2\ne-1.}\)")+P(r"c. \(\boxed{\text{There exists }n\in\mathbb N\text{ with }n^2\lt n.}\) The original statement is true, so this negation is false.")),
 dict(id="d12q4",sec="6E",kind="worded",tech="TF",q=r"Disprove each statement with a counterexample.",
  parts=[r"For all real \(a,b\): if \(a^2=b^2\), then \(a=b\).",r"\(2^n+1\) is prime for every \(n\in\mathbb N\).",r"For all real \(x\), \(\sqrt{x^2}=x\)."],
  s=A(r"\text{a}\quad a=1,\ b=-1:&\ a^2=b^2=1\text{ but }a\ne b",r"\text{b}\quad n=3:&\ 2^3+1=9=3\times3",r"\text{c}\quad x=-2:&\ \sqrt{4}=2\ne-2")+P(r"\(\boxed{\text{One counterexample each, as above}}\)")),
 dict(id="d12q5",sec="6F",kind="proof",tech="TF",q=r"Prove by induction that \(1+2+4+\cdots+2^{n-1}=2^n-1\) for all \(n\in\mathbb N\).",
  s=P(r"Base case: \(n=1\): the LHS is \(1\) and the RHS is \(2-1=1\). Assume \(1+2+\cdots+2^{k-1}=2^k-1\).")+A(r"1+2+\cdots+2^{k-1}+2^{k}&=2^k-1+2^k&&\text{assumption}",r"&=2\times2^k-1",r"&=2^{k+1}-1")+P(r"\(\boxed{\text{True for all }n\in\mathbb N\text{ by induction}}\)")),
 dict(id="d12q6",sec="6F",kind="proof",tech="TF",q=r"Prove by induction that \(1^2+2^2+\cdots+n^2=\dfrac{n(n+1)(2n+1)}{6}\).",
  s=P(r"Base case: \(n=1\): the LHS is \(1\) and the RHS is \(\frac{1\cdot2\cdot3}{6}=1\). Assume the result for \(n=k\).")+
    A(r"\sum_{i=1}^{k+1}i^2&=\frac{k(k+1)(2k+1)}{6}+(k+1)^2&&\text{assumption}",r"&=\frac{(k+1)\big(k(2k+1)+6(k+1)\big)}{6}",r"&=\frac{(k+1)(2k^2+7k+6)}{6}",r"&=\frac{(k+1)(k+2)(2k+3)}{6}")+
    P(r"This is the formula with \(n=k+1\). \(\boxed{\text{True for all }n\in\mathbb N}\)")),
 dict(id="d12q7",sec="6F",kind="proof",tech="TF",q=r"Prove by induction that \(5^n-1\) is divisible by \(4\) for all \(n\in\mathbb N\).",
  s=P(r"Base case: \(5-1=4\). Assume \(5^k-1=4m\) for some \(m\in\mathbb Z\).")+A(r"5^{k+1}-1&=5\times5^k-1",r"&=5(5^k-1)+4",r"&=20m+4=4(5m+1)")+P(r"\(\boxed{4\mid5^n-1\text{ for all }n\in\mathbb N}\)")),
 dict(id="d12q8",sec="6F",kind="proof",tech="TF",q=r"Prove that \(2^n\gt n^2\) for all integers \(n\ge5\).",
  s=P(r"Base case: \(n=5\): \(32\gt 25\). Assume \(2^k\gt k^2\) for some \(k\ge5\).")+A(r"2^{k+1}&=2\times2^k\gt 2k^2&&\text{assumption}",r"2k^2-(k+1)^2&=k^2-2k-1=(k-1)^2-2",r"&\ge16-2\gt 0&&k\ge5",r"2^{k+1}&\gt 2k^2\gt (k+1)^2")+P(r"\(\boxed{2^n\gt n^2\text{ for all }n\ge5}\)")),
])

# ---------------- DAY 13: Review Ch 6 ----------------
W[13] = dict(
summary=r"""<p>Checklist: choose the method (direct, contrapositive, contradiction, induction), write the opening line correctly, keep integer variables in \(\mathbb Z\), and finish with a sentence. For "if and only if", prove both directions.</p>""",
examples=[],
qs=[
 dict(id="d13q1",sec="Review",kind="drill",tech="TF",q=r"<b>Section A.</b> Consider: “If a quadrilateral is a square, then its diagonals are equal in length.”",
  parts=[r"Write the converse and state whether it is true.",r"Write the contrapositive and state whether it is true."],
  s=P(r"a. Converse: if a quadrilateral's diagonals are equal, then it is a square. A non-square rectangle is a counterexample. \(\boxed{\text{False}}\)")+
    P(r"b. Contrapositive: if a quadrilateral's diagonals are not equal, then it is not a square. It is equivalent to the original, which is true. \(\boxed{\text{True}}\)")),
 dict(id="d13q2",sec="Review",kind="proof",tech="TF",q=r"Prove that \(n^3-n\) is divisible by \(6\) for every integer \(n\).",
  s=A(r"n^3-n&=(n-1)n(n+1)")+P(r"Among three consecutive integers one is a multiple of \(3\) and at least one is even. Since \(2\) and \(3\) are coprime, the product is divisible by \(6\). \(\boxed{6\mid n^3-n}\)")),
 dict(id="d13q3",sec="Review",kind="proof",tech="TF",q=r"Prove by contradiction that there are no positive integers \(x,y\) with \(x^2-y^2=1\).",
  s=P(r"Assume such \(x,y\) exist.")+A(r"(x-y)(x+y)&=1")+P(r"Since \(x+y\ge2\) is a positive integer, \(x-y\) must also be a positive integer, and the only way their product is \(1\) is \(x+y=1\). That contradicts \(x+y\ge2\). \(\boxed{\text{No such positive integers}}\)")),
 dict(id="d13q4",sec="Review",kind="mc",tech="TF",q=r"The contrapositive of “if \(P\) then \(Q\)” is",
  opts=[r"if \(Q\) then \(P\)",r"if not \(P\) then not \(Q\)",r"if not \(Q\) then not \(P\)",r"\(P\) and not \(Q\)",r"if \(P\) then not \(Q\)"],
  s=P(r"\(\boxed{\text{C}}\). A is the converse and B is the inverse.")),
 dict(id="d13q5",sec="Review",kind="mc",tech="TF",q=r"The negation of “all swans are white” is",
  opts=[r"all swans are not white",r"no swans are white",r"some swan is not white",r"some swan is white",r"all white birds are swans"],
  s=P(r"The negation of “for all” is “there exists … not”. \(\boxed{\text{C}}\)")),
 dict(id="d13q6",sec="Review",kind="mc",tech="TF",q=r"A counterexample to “if \(n\) is prime, then \(n\) is odd” is",
  opts=[r"\(1\)",r"\(2\)",r"\(9\)",r"\(15\)",r"\(3\)"],
  s=P(r"\(2\) is prime and even. \(\boxed{\text{B}}\)")),
 dict(id="d13q7",sec="Review",kind="mc",tech="TF",q=r"A proof by contradiction that \(\sqrt2\) is irrational begins by assuming that",
  opts=[r"\(\sqrt2\) is an integer",r"\(\sqrt2=\frac pq\) with \(p,q\in\mathbb N\) having no common factor",r"\(\sqrt2\) is irrational",r"\(p^2=2q^2\) has no solution",r"\(\sqrt2\gt 1\)"],
  s=P(r"\(\boxed{\text{B}}\)")),
 dict(id="d13q8",sec="Review",kind="mc",tech="TF",q=r"For which of these values of \(n\) is \(n^2-n+11\) not prime?",
  opts=[r"\(1\)",r"\(2\)",r"\(5\)",r"\(10\)",r"\(11\)"],
  s=A(r"11^2-11+11&=121=11^2")+P(r"The others give \(11,\ 13,\ 31,\ 101\), all prime. \(\boxed{\text{E}}\)")),
 dict(id="d13q9",sec="Review",kind="mc",tech="TF",q=r"The statement “\(\exists x\in\mathbb R\) such that \(x^2\lt x\)” is",
  opts=[r"true, for example \(x=\frac12\)",r"false, since \(x^2\ge x\) for all \(x\)",r"true, for example \(x=2\)",r"false, since \(x^2\ge0\)",r"true, for example \(x=-1\)"],
  s=A(r"\left(\tfrac12\right)^2&=\tfrac14\lt \tfrac12")+P(r"\(\boxed{\text{A}}\)")),
 dict(id="d13q10",sec="Review",kind="ext",tech="TF",min=20,q=r"<b>Extended response.</b> Let \(S_n=\dfrac{1}{1\times2}+\dfrac{1}{2\times3}+\cdots+\dfrac{1}{n(n+1)}\).",
  parts=[r"Prove by induction that \(S_n=\dfrac{n}{n+1}\).",r"Prove the same result directly, using \(\dfrac{1}{k(k+1)}=\dfrac1k-\dfrac{1}{k+1}\).",r"Find the smallest \(n\) for which \(S_n\gt 0.99\)."],
  s=P(r"a. Base case: \(S_1=\frac12=\frac{1}{1+1}\). Assume \(S_k=\frac{k}{k+1}\).")+
    A(r"S_{k+1}&=\frac{k}{k+1}+\frac{1}{(k+1)(k+2)}",r"&=\frac{k(k+2)+1}{(k+1)(k+2)}",r"&=\frac{(k+1)^2}{(k+1)(k+2)}=\frac{k+1}{k+2}")+P(r"\(\boxed{S_n=\tfrac{n}{n+1}\text{ for all }n\in\mathbb N}\)")+
    P(r"b")+A(r"S_n&=\left(1-\tfrac12\right)+\left(\tfrac12-\tfrac13\right)+\cdots+\left(\tfrac1n-\tfrac{1}{n+1}\right)",r"&=1-\frac{1}{n+1}&&\text{telescoping}",r"&=\boxed{\frac{n}{n+1}}")+
    P(r"c")+A(r"\frac{n}{n+1}&\gt \frac{99}{100}",r"100n&\gt 99n+99",r"n&\gt 99",r"&\boxed{n=100}")),
 dict(id="d13q11",sec="Review",kind="ext",tech="TF",min=20,q=r"<b>Extended response.</b> Let \(n\) be an integer.",
  parts=[r"Prove that \(n^2+n\) is even.",r"Hence prove that \(n^2+n+1\) is odd.",r"Prove that if \(n\) is a positive integer, then \(n^2+n+1\) is not a perfect square.",r"Is the result in part c true for \(n=0\)? What does this show about the hypothesis?"],
  s=P(r"a. \(n^2+n=n(n+1)\) is a product of consecutive integers, so it is even. \(\boxed{\text{Proved}}\)")+
    P(r"b. An even number plus \(1\) is odd. \(\boxed{\text{Proved}}\)")+
    P(r"c. For \(n\gt 0\):")+A(r"n^2&\lt n^2+n+1&&n+1\gt 0",r"n^2+n+1&\lt n^2+2n+1=(n+1)^2&&n\gt 0")+P(r"So \(n^2+n+1\) lies strictly between consecutive squares and cannot be a perfect square. \(\boxed{\text{Proved}}\)")+
    P(r"d. \(n=0\) gives \(1=1^2\), a perfect square. The proof used \(n\gt 0\), and the hypothesis is needed. \(\boxed{\text{No; }n\gt 0\text{ is essential}}\)")),
])

# ---------------- DAY 14: consolidation ----------------
W[14] = dict(
summary=r"""<p>Redo the flagged questions above first, without looking at their solutions. Then do the new mixed set, which draws on Chapters 3, 4 and 6.</p>""",
examples=[],
qs=[
 dict(id="d14q1",sec="4B",kind="drill",tech="TF",q=r"Solve \(x^4-5x^2+4=0\).",
  s=A(r"(x^2-1)(x^2-4)&=0&&\text{quadratic in }x^2",r"x^2&=1\text{ or }x^2=4",r"x&=\boxed{\pm1,\ \pm2}")),
 dict(id="d14q2",sec="3H",kind="drill",tech="TF",q=r"Use an infinite geometric series to show that \(0.999\ldots=1\).",
  s=A(r"0.999\ldots&=\frac{9}{10}+\frac{9}{100}+\cdots",r"&=\frac{\frac{9}{10}}{1-\frac{1}{10}}",r"&=\boxed{1}")),
 dict(id="d14q3",sec="4D",kind="worded",tech="TF",q=r"Express \(\dfrac{2}{(2n-1)(2n+1)}\) in partial fractions and hence evaluate \(\displaystyle\sum_{n=1}^{50}\frac{2}{(2n-1)(2n+1)}\).",
  s=A(r"2&=A(2n+1)+B(2n-1)",r"n=\tfrac12:\ A&=1;\quad n=-\tfrac12:\ B=-1",r"\frac{2}{(2n-1)(2n+1)}&=\frac{1}{2n-1}-\frac{1}{2n+1}",r"\sum_{n=1}^{50}&=\left(1-\tfrac13\right)+\left(\tfrac13-\tfrac15\right)+\cdots+\left(\tfrac{1}{99}-\tfrac{1}{101}\right)",r"&=1-\frac{1}{101}=\boxed{\frac{100}{101}}")),
 dict(id="d14q4",sec="6F",kind="proof",tech="TF",q=r"Prove by induction that \(3+7+11+\cdots+(4n-1)=n(2n+1)\).",
  s=P(r"Base case: \(n=1\): \(3=1\times3\). Assume \(3+7+\cdots+(4k-1)=k(2k+1)\).")+A(r"\text{sum to }k+1&=k(2k+1)+4(k+1)-1",r"&=2k^2+5k+3",r"&=(k+1)(2k+3)",r"&=(k+1)\big(2(k+1)+1\big)")+P(r"\(\boxed{\text{True for all }n\in\mathbb N}\)")),
 dict(id="d14q5",sec="4C",kind="worded",tech="TF",q=r"Tom can paint a fence in \(3\) hours less than Sam. Working together they take \(2\) hours. How long does each take alone?",
  s=P(r"Let Sam take \(s\) hours, so Tom takes \(s-3\), with \(s\gt 3\).")+A(r"\frac1s+\frac{1}{s-3}&=\frac12",r"2(2s-3)&=s(s-3)",r"s^2-7s+6&=0",r"(s-1)(s-6)&=0",r"s&=6&&s\gt 3",r"&\boxed{\text{Sam }6\text{ h},\ \text{Tom }3\text{ h}}")),
 dict(id="d14q6",sec="6C",kind="proof",tech="TF",q=r"Prove that \(\sqrt2+\sqrt3\) is irrational. You may use the fact that \(\sqrt6\) is irrational.",
  s=P(r"Assume \(\sqrt2+\sqrt3=r\) with \(r\) rational.")+A(r"r^2&=2+2\sqrt6+3",r"\sqrt6&=\frac{r^2-5}{2}")+P(r"The right-hand side is rational, but \(\sqrt6\) is irrational, a contradiction. \(\boxed{\sqrt2+\sqrt3\text{ is irrational}}\)")),
])
