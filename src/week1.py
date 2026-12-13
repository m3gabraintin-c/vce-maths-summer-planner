# Week 1 content. Strings are HTML; maths in \( \) or \[ \]. No backticks or "${" allowed.
def A(*lines):
    """Aligned solution block: one equation per line."""
    return r"\[\begin{aligned}" + r"\\".join(lines) + r"\end{aligned}\]"

W = {}

# ---------------- DAY 1 ----------------
W[1] = dict(
refs="Ex 1A Q6, 8; Ex 1D Q12, 15; Ex 1E Q7, 9; Ex 1H Q3, 5",
summary=r"""
<ul>
<li><b>Index laws</b> (1A): \(a^m a^n=a^{m+n}\), \(\dfrac{a^m}{a^n}=a^{m-n}\), \((a^m)^n=a^{mn}\), \(a^{-n}=\dfrac{1}{a^n}\), \(a^{\frac{m}{n}}=\left(\sqrt[n]{a}\right)^m\). Write numbers with prime bases before simplifying.</li>
<li><b>Standard form</b> (1B): \(a\times10^{n}\) with \(1\le a<10\) and \(n\in\mathbb{Z}\).</li>
<li><b>Linear and simultaneous equations</b> (1C–1E): clear fractions by multiplying by the lowest common denominator. For two equations use elimination or substitution. In word problems define each variable with its unit, form the equation, solve, then answer in a sentence.</li>
<li><b>Transposition</b> (1F): undo the operations on the required variable in reverse order. State any restriction, such as a square root needing a positive value.</li>
<li><b>Algebraic fractions</b> (1G): factorise first, cancel common factors only, and add over the lowest common denominator.</li>
<li><b>Literal equations</b> (1H): solve for \(x\) and treat the other letters as constants. Collect the \(x\) terms, factor out \(x\), then divide, noting what must be non-zero.</li>
<li><b>CAS</b> (1I): use <code>solve</code> for messy literal systems, but write the equations you entered.</li>
</ul>""",
examples=[
 dict(q=r"Simplify \(\dfrac{(2a^2b)^3}{4a^{-1}b^2}\), giving your answer with positive indices.",
      s=A(r"\frac{(2a^2b)^3}{4a^{-1}b^2}&=\frac{8a^6b^3}{4a^{-1}b^2}&&\text{cube each factor}",
          r"&=2a^{6-(-1)}b^{3-2}&&\text{subtract indices}",
          r"&=\boxed{2a^7b}")),
 dict(q=r"Solve \(\dfrac{x}{a}-\dfrac{x}{b}=1\) for \(x\), where \(a\ne b\) and \(a,b\ne0\).",
      s=A(r"bx-ax&=ab&&\text{multiply both sides by }ab",
          r"x(b-a)&=ab&&\text{factor out }x",
          r"x&=\boxed{\frac{ab}{b-a}}&&\text{valid since }a\ne b")),
],
qs=[
 dict(id="d1q1",sec="1A",kind="drill",tech="TF",q=r"Simplify each expression, giving answers with positive indices.",
  parts=[r"\(\dfrac{(3x^2y)^3}{9x^4y^5}\)", r"\(\dfrac{16^{\frac34}\times 27^{-\frac23}}{6^{-1}}\)", r"\(\dfrac{2^{n+2}-2^{n}}{3\times 2^{n-1}}\)"],
  s=r"<p>a</p>"+A(r"\frac{(3x^2y)^3}{9x^4y^5}&=\frac{27x^6y^3}{9x^4y^5}",r"&=3x^{2}y^{-2}",r"&=\boxed{\frac{3x^2}{y^2}}")+
    r"<p>b</p>"+A(r"16^{\frac34}&=(2^4)^{\frac34}=2^3=8",r"27^{-\frac23}&=(3^3)^{-\frac23}=3^{-2}=\frac19",r"\frac{8\times\frac19}{6^{-1}}&=\frac89\times6",r"&=\boxed{\frac{16}{3}}")+
    r"<p>c</p>"+A(r"2^{n+2}-2^{n}&=2^{n}(2^2-1)=3\times2^{n}&&\text{factor out }2^n",r"\frac{3\times2^{n}}{3\times2^{n-1}}&=2^{n-(n-1)}",r"&=\boxed{2}")),
 dict(id="d1q2",sec="1B",kind="drill",tech="TF",q=r"Standard form.",
  parts=[r"Write \(0.000\,040\,7\) in standard form.", r"Evaluate \(\dfrac{(6\times10^{5})(4\times10^{-3})}{8\times10^{-2}}\), giving your answer in standard form."],
  s=r"<p>a</p>"+A(r"0.000\,040\,7&=\boxed{4.07\times10^{-5}}&&\text{decimal point moves 5 places right}")+
    r"<p>b</p>"+A(r"\frac{6\times4}{8}&=3",r"10^{5+(-3)-(-2)}&=10^{4}",r"\text{Answer}&=\boxed{3\times10^{4}}")),
 dict(id="d1q3",sec="1C",kind="drill",tech="TF",q=r"Solve each equation or pair of equations.",
  parts=[r"\(\dfrac{2x-1}{3}-\dfrac{x+2}{4}=\dfrac56\)", r"\(3x-2y=13\) and \(5x+3y=9\)"],
  s=r"<p>a</p>"+A(r"4(2x-1)-3(x+2)&=10&&\text{multiply by }12",r"8x-4-3x-6&=10",r"5x&=20",r"x&=\boxed{4}")+
    r"<p>b</p>"+A(r"9x-6y&=39&&\text{first equation}\times3",r"10x+6y&=18&&\text{second equation}\times2",r"19x&=57&&\text{add}",r"x&=3",r"9-2y&=13&&\text{substitute into the first}",r"y&=-2",r"&\boxed{x=3,\ y=-2}")),
 dict(id="d1q4",sec="1D",kind="worded",tech="TF",q=r"A cyclist rides from town A to town B at \(24\) km/h and returns along the same road at \(16\) km/h. The return trip takes \(50\) minutes longer than the outward trip. Find the distance between the towns.",
  s=r"<p>Let the distance be \(d\) km. Time is distance divided by speed, and \(50\) minutes is \(\frac56\) hour.</p>"+A(r"\frac{d}{16}-\frac{d}{24}&=\frac56",r"\frac{3d-2d}{48}&=\frac56&&\text{common denominator }48",r"\frac{d}{48}&=\frac56",r"d&=40",r"&\boxed{\text{The towns are }40\text{ km apart.}}")),
 dict(id="d1q5",sec="1E",kind="worded",tech="TF",q=r"A theatre sells adult tickets for $28 and child tickets for $17. For one show it sold \(300\) tickets and took $7300. How many of each type were sold?",
  s=r"<p>Let \(a\) be the number of adult tickets and \(c\) the number of child tickets.</p>"+A(r"a+c&=300",r"28a+17c&=7300",r"28a+17(300-a)&=7300&&\text{substitute }c=300-a",r"11a+5100&=7300",r"a&=200",r"c&=100",r"&\boxed{200\text{ adult and }100\text{ child tickets}}")),
 dict(id="d1q6",sec="1F",kind="worded",tech="TF",q=r"The volume of a cone is \(V=\frac13\pi r^2h\).",
  parts=[r"Make \(r\) the subject (take \(r>0\)).", r"A cone has volume \(96\pi\) cm³ and height \(8\) cm. Find its radius.", r"If the height is doubled and the volume is unchanged, by what factor does the radius change?"],
  s=r"<p>a</p>"+A(r"3V&=\pi r^2h",r"r^2&=\frac{3V}{\pi h}",r"r&=\boxed{\sqrt{\frac{3V}{\pi h}}}&&r>0")+
    r"<p>b</p>"+A(r"r&=\sqrt{\frac{3\times96\pi}{8\pi}}",r"&=\sqrt{36}",r"&=\boxed{6\text{ cm}}")+
    r"<p>c</p>"+A(r"r_{\text{new}}&=\sqrt{\frac{3V}{\pi(2h)}}=\frac{1}{\sqrt2}\sqrt{\frac{3V}{\pi h}}",r"\text{factor}&=\boxed{\frac{\sqrt2}{2}}&&\text{the radius is multiplied by }\tfrac{1}{\sqrt2}")),
 dict(id="d1q7",sec="1G",kind="drill",tech="TF",q=r"Simplify.",
  parts=[r"\(\dfrac{x^2-9}{x^2+5x+6}\div\dfrac{x-3}{2x+4}\)", r"\(\dfrac{3}{x-2}-\dfrac{2}{x+1}\)"],
  s=r"<p>a</p>"+A(r"&=\frac{(x-3)(x+3)}{(x+2)(x+3)}\times\frac{2(x+2)}{x-3}&&\text{factorise, flip the divisor}",r"&=\boxed{2}&&\text{all other factors cancel}")+
    r"<p>b</p>"+A(r"&=\frac{3(x+1)-2(x-2)}{(x-2)(x+1)}",r"&=\frac{3x+3-2x+4}{(x-2)(x+1)}",r"&=\boxed{\frac{x+7}{(x-2)(x+1)}}")),
 dict(id="d1q8",sec="1H",kind="worded",tech="TF",q=r"Let \(a\) and \(b\) be positive constants with \(a\ne b\). Solve for \(x\) and \(y\): \[ax+by=a^2+b^2,\qquad bx+ay=2ab.\]",
  s=A(r"a^2x+aby&=a^3+ab^2&&\text{first}\times a",r"b^2x+aby&=2ab^2&&\text{second}\times b",r"(a^2-b^2)x&=a^3-ab^2&&\text{subtract}",r"(a^2-b^2)x&=a(a^2-b^2)",r"x&=a&&a^2\ne b^2\text{ since }a\ne b,\ a,b>0",r"a^2+by&=a^2+b^2&&\text{substitute into the first}",r"y&=b",r"&\boxed{x=a,\ y=b}")),
 dict(id="d1q9",sec="1I",kind="worded",tech="CAS",q=r"Use CAS to solve for \(x\) and \(y\) in terms of the positive constants \(a\) and \(b\): \[\frac{x}{a}+\frac{y}{b}=2,\qquad \frac{x}{b}-\frac{y}{a}=0.\] Hence find \(x\) and \(y\) when \(a=1\) and \(b=2\).",
  s=r"<p>Use the Mathematica code below. To check by hand, the second equation gives \(x=\frac{by}{a}\).</p>"+A(r"\frac{by}{a^2}+\frac{y}{b}&=2&&\text{substitute}",r"y\cdot\frac{b^2+a^2}{a^2b}&=2",r"y&=\frac{2a^2b}{a^2+b^2}",r"x&=\frac{by}{a}=\frac{2ab^2}{a^2+b^2}",r"a=1,b=2:\quad x&=\frac{8}{5},\ y=\frac45",r"&\boxed{x=\tfrac{2ab^2}{a^2+b^2},\ y=\tfrac{2a^2b}{a^2+b^2};\ \ x=\tfrac85,\ y=\tfrac45}")),
])

# ---------------- DAY 2: Review Ch 1 ----------------
W[2] = dict(
refs="Ex 1G Q4, 5; Ex 1H Q4, 5",
summary=r"""<p>Checklist before you start: index laws with fractional indices, standard form, clearing fractions, elimination, transposition with restrictions, factorising before cancelling, and collecting the unknown in literal equations. Do Section A and the multiple choice without a calculator, timing yourself.</p>""",
examples=[],
qs=[
 dict(id="d2q1",sec="Review",kind="drill",tech="TF",q=r"<b>Section A, technology-free.</b>",
  parts=[r"Simplify \(\sqrt[3]{a^2b}\times\sqrt{a^3b^5}\div(ab)^{\frac16}\), where \(a,b>0\).", r"Solve \(9^{x}=27^{x-1}\)."],
  s=r"<p>a</p>"+A(r"&=a^{\frac23}b^{\frac13}\times a^{\frac32}b^{\frac52}\div a^{\frac16}b^{\frac16}",r"a:\ \tfrac23+\tfrac32-\tfrac16&=\tfrac{4+9-1}{6}=2",r"b:\ \tfrac13+\tfrac52-\tfrac16&=\tfrac{2+15-1}{6}=\tfrac83",r"&=\boxed{a^2b^{\frac83}}")+
    r"<p>b</p>"+A(r"3^{2x}&=3^{3(x-1)}&&\text{prime base }3",r"2x&=3x-3",r"x&=\boxed{3}")),
 dict(id="d2q2",sec="Review",kind="worded",tech="TF",q=r"The thin-lens formula is \(\dfrac1f=\dfrac1u+\dfrac1v\).",
  parts=[r"Make \(v\) the subject.", r"Find \(v\) when \(f=10\) and \(u=15\)."],
  s=r"<p>a</p>"+A(r"\frac1v&=\frac1f-\frac1u=\frac{u-f}{uf}",r"v&=\boxed{\frac{uf}{u-f}}&&u\ne f")+
    r"<p>b</p>"+A(r"v&=\frac{15\times10}{15-10}",r"&=\boxed{30}")),
 dict(id="d2q3",sec="Review",kind="worded",tech="TF",q=r"The digits of a two-digit number add to \(11\). When the digits are reversed, the new number is \(27\) more than the original. Find the original number.",
  s=r"<p>Let the tens digit be \(t\) and the units digit be \(u\), so the number is \(10t+u\).</p>"+A(r"t+u&=11",r"10u+t&=10t+u+27",r"9u-9t&=27",r"u-t&=3",r"2u&=14&&\text{add to }t+u=11",r"u&=7,\ t=4",r"&\boxed{47}")),
 dict(id="d2q4",sec="Review",kind="mc",tech="TF",q=r"\((2x^{-1})^{-2}\) is equal to",
  opts=[r"\(4x^2\)",r"\(\dfrac{x^2}{4}\)",r"\(-4x^2\)",r"\(\dfrac{4}{x^2}\)",r"\(\dfrac{x^2}{2}\)"],
  s=A(r"(2x^{-1})^{-2}&=2^{-2}x^{2}",r"&=\frac{x^2}{4}")+r"<p>\(\boxed{\text{B}}\)</p>"),
 dict(id="d2q5",sec="Review",kind="mc",tech="TF",q=r"\(0.003\,52\times4000\) in standard form is",
  opts=[r"\(1.408\times10^{1}\)",r"\(1.408\times10^{2}\)",r"\(14.08\times10^{0}\)",r"\(1.408\times10^{-1}\)",r"\(1.408\times10^{0}\)"],
  s=A(r"3.52\times10^{-3}\times4\times10^{3}&=14.08",r"&=1.408\times10^{1}")+r"<p>C is the right value but not in standard form. \(\boxed{\text{A}}\)</p>"),
 dict(id="d2q6",sec="Review",kind="mc",tech="TF",q=r"The solution of \(\dfrac{x+1}{2}=\dfrac{2x-3}{5}\) is",
  opts=[r"\(x=-11\)",r"\(x=11\)",r"\(x=-\frac{11}{9}\)",r"\(x=1\)",r"\(x=-1\)"],
  s=A(r"5(x+1)&=2(2x-3)",r"5x+5&=4x-6",r"x&=-11")+r"<p>\(\boxed{\text{A}}\)</p>"),
 dict(id="d2q7",sec="Review",kind="mc",tech="TF",q=r"If \(y=\dfrac{2x+3}{x-1}\), then \(x\) equals",
  opts=[r"\(\dfrac{y-3}{y+2}\)",r"\(\dfrac{y+3}{y-2}\)",r"\(\dfrac{y+3}{2-y}\)",r"\(\dfrac{y-3}{2-y}\)",r"\(\dfrac{2y+3}{y-1}\)"],
  s=A(r"y(x-1)&=2x+3",r"xy-2x&=y+3",r"x(y-2)&=y+3",r"x&=\frac{y+3}{y-2}")+r"<p>\(\boxed{\text{B}}\)</p>"),
 dict(id="d2q8",sec="Review",kind="mc",tech="TF",q=r"\(\dfrac1x-\dfrac{1}{x+1}\) simplifies to",
  opts=[r"\(-1\)",r"\(\dfrac{1}{x(x+1)}\)",r"\(\dfrac{-1}{x(x+1)}\)",r"\(\dfrac{2x+1}{x(x+1)}\)",r"\(\dfrac{1}{2x+1}\)"],
  s=A(r"\frac{(x+1)-x}{x(x+1)}&=\frac{1}{x(x+1)}")+r"<p>\(\boxed{\text{B}}\)</p>"),
 dict(id="d2q9",sec="Review",kind="mc",tech="TF",q=r"The equations \(2x+ky=4\) and \(x+3y=2\) have infinitely many solutions when \(k\) equals",
  opts=[r"\(3\)",r"\(\frac32\)",r"\(6\)",r"\(-6\)",r"\(2\)"],
  s=r"<p>The first equation must be exactly \(2\times\) the second: \(2x+6y=4\). So \(k=6\). \(\boxed{\text{C}}\)</p>"),
 dict(id="d2q10",sec="Review",kind="ext",tech="TF",min=20,q=r"<b>Extended response.</b> A chemist has solution A (\(20\%\) acid) and solution B (\(50\%\) acid).",
  parts=[r"How many litres of each should be mixed to make \(30\) L of a \(30\%\) acid solution?",
         r"How many litres of pure acid must be added to the \(30\) L of \(30\%\) solution to make it \(40\%\) acid?",
         r"Instead, \(q\) litres of solution B are added to the \(30\) L of \(30\%\) solution to give a \(k\%\) solution, where \(30<k<50\). Show that \(q=\dfrac{30(k-30)}{50-k}\).",
         r"Explain, using part c, why adding solution B can never produce a \(50\%\) solution."],
  s=r"<p>a. Let \(x\) L of A and \(y\) L of B.</p>"+A(r"x+y&=30",r"\tfrac15x+\tfrac12y&=9&&30\%\text{ of }30\text{ L is }9\text{ L of acid}",r"\tfrac15x+\tfrac12(30-x)&=9",r"15-\tfrac{3}{10}x&=9",r"x&=20,\ y=10",r"&\boxed{20\text{ L of A},\ 10\text{ L of B}}")+
    r"<p>b. Add \(p\) L of pure acid.</p>"+A(r"\frac{9+p}{30+p}&=\frac25",r"45+5p&=60+2p",r"p&=\boxed{5\text{ L}}")+
    r"<p>c.</p>"+A(r"\frac{9+\frac12q}{30+q}&=\frac{k}{100}",r"900+50q&=30k+kq&&\text{cross-multiply}",r"q(50-k)&=30k-900",r"q&=\boxed{\frac{30(k-30)}{50-k}}")+
    r"<p>d. As \(k\to50\) the denominator \(50-k\to0\) while the numerator approaches \(600\), so \(q\) grows without bound. No finite amount reaches \(50\%\), because the mixture always contains some of the weaker solution. \(\boxed{\text{Never exactly }50\%}\)</p>"),
 dict(id="d2q11",sec="Review",kind="ext",tech="CAS",min=20,q=r"<b>Extended response (CAS allowed).</b> Car P leaves a city at 8:00 am and travels at \(80\) km/h. Car Q leaves the same city along the same road at 8:30 am and travels at \(100\) km/h.",
  parts=[r"At what time does Q catch P, and how far from the city?",
         r"Suppose instead that Q leaves \(h\) hours after P and travels at \(v\) km/h, where \(v>80\). Show that Q catches P \(t=\dfrac{vh}{v-80}\) hours after P leaves.",
         r"With \(h=\frac12\), find the minimum speed \(v\) for Q to catch P within \(300\) km of the city."],
  s=r"<p>a. Let \(t\) be the hours after 8:00 am.</p>"+A(r"80t&=100\left(t-\tfrac12\right)",r"20t&=50",r"t&=\tfrac52",r"80\times\tfrac52&=200",r"&\boxed{10{:}30\text{ am},\ 200\text{ km from the city}}")+
    r"<p>b.</p>"+A(r"80t&=v(t-h)",r"vt-80t&=vh",r"t&=\boxed{\frac{vh}{v-80}}")+
    r"<p>c. The catch-up distance is \(80t\).</p>"+A(r"80\cdot\frac{\frac12v}{v-80}&\le300",r"40v&\le300(v-80)&&v-80>0",r"24000&\le260v",r"v&\ge\frac{1200}{13}",r"&\boxed{v\ge\tfrac{1200}{13}\approx92.3\text{ km/h}}")),
])

# ---------------- DAY 3: Ch 2 ----------------
W[3] = dict(
refs="Ex 2C Q8, 11; Ex 2D Q7, 9; Ex 2E Q7, 10",
summary=r"""
<ul>
<li><b>Set notation</b> (2A): \(x\in A\), \(A\subseteq B\), union \(A\cup B\), intersection \(A\cap B\), complement \(A'\), difference \(A\setminus B\), empty set \(\varnothing\), and \(|A|\) for the number of elements.</li>
<li><b>Number sets</b> (2B): \(\mathbb N\subset\mathbb Z\subset\mathbb Q\subset\mathbb R\). A rational number is \(\frac pq\) with \(p,q\in\mathbb Z\), \(q\ne0\). Recurring decimals are rational. Interval notation: \((a,b]=\{x:a<x\le b\}\).</li>
<li><b>Surds</b> (2C): \(\sqrt{a^2b}=a\sqrt b\). Rationalise using the conjugate: \(\dfrac{1}{\sqrt a-\sqrt b}=\dfrac{\sqrt a+\sqrt b}{a-b}\).</li>
<li><b>Natural numbers</b> (2D): every \(n\ge2\) has a unique prime factorisation. HCF takes the lowest power of each prime and LCM the highest, and \(\text{HCF}(a,b)\times\text{LCM}(a,b)=ab\). If \(n=p_1^{a_1}\cdots p_k^{a_k}\), then \(n\) has \((a_1+1)\cdots(a_k+1)\) factors.</li>
<li><b>Problems with sets</b> (2E): \(|A\cup B|=|A|+|B|-|A\cap B|\). For three sets add the pairwise overlaps back once and the triple overlap once. Fill Venn diagrams from the centre outwards.</li>
</ul>""",
examples=[
 dict(q=r"Write \(0.\dot3\dot6=0.363636\ldots\) as a fraction in simplest form.",
      s=A(r"x&=0.3636\ldots",r"100x&=36.3636\ldots",r"99x&=36&&\text{subtract}",r"x&=\boxed{\frac{4}{11}}")),
 dict(q=r"Rationalise \(\dfrac{2}{3-\sqrt5}\).",
      s=A(r"\frac{2}{3-\sqrt5}\times\frac{3+\sqrt5}{3+\sqrt5}&=\frac{2(3+\sqrt5)}{9-5}",r"&=\boxed{\frac{3+\sqrt5}{2}}")),
],
qs=[
 dict(id="d3q1",sec="2A",kind="drill",tech="TF",q=r"Let \(U=\{1,2,\ldots,12\}\), \(A=\{\text{multiples of }2\}\) and \(B=\{\text{multiples of }3\}\). List the elements of",
  parts=[r"\(A\cap B\)",r"\((A\cup B)'\)",r"\(A\setminus B\)"],
  s=r"<p>\(A=\{2,4,6,8,10,12\}\), \(B=\{3,6,9,12\}\).</p>"+A(r"\text{a}\quad A\cap B&=\boxed{\{6,12\}}",r"\text{b}\quad A\cup B&=\{2,3,4,6,8,9,10,12\}",r"(A\cup B)'&=\boxed{\{1,5,7,11\}}",r"\text{c}\quad A\setminus B&=\boxed{\{2,4,8,10\}}")),
 dict(id="d3q2",sec="2B",kind="drill",tech="TF",q=r"Number sets.",
  parts=[r"Write \(0.2\dot7=0.2777\ldots\) as a fraction.",r"Write \(\{x:-2<x\le5\}\) in interval notation."],
  s=r"<p>a</p>"+A(r"x&=0.2777\ldots",r"10x&=2.777\ldots",r"100x&=27.777\ldots",r"90x&=25",r"x&=\boxed{\frac{5}{18}}")+r"<p>b</p>"+A(r"&\boxed{(-2,5]}")),
 dict(id="d3q3",sec="2C",kind="drill",tech="TF",q=r"Simplify.",
  parts=[r"\(\sqrt{72}-2\sqrt{18}+\sqrt{50}\)",r"\(\dfrac{\sqrt3+1}{\sqrt3-1}\)",r"\((2\sqrt5-\sqrt3)(2\sqrt5+\sqrt3)\)"],
  s=r"<p>a</p>"+A(r"&=6\sqrt2-2(3\sqrt2)+5\sqrt2",r"&=\boxed{5\sqrt2}")+
    r"<p>b</p>"+A(r"&=\frac{(\sqrt3+1)^2}{3-1}&&\text{multiply by }\tfrac{\sqrt3+1}{\sqrt3+1}",r"&=\frac{4+2\sqrt3}{2}",r"&=\boxed{2+\sqrt3}")+
    r"<p>c</p>"+A(r"&=(2\sqrt5)^2-(\sqrt3)^2&&\text{difference of squares}",r"&=20-3=\boxed{17}")),
 dict(id="d3q4",sec="2C",kind="worded",tech="TF",q=r"A rectangle has side lengths \((3+\sqrt2)\) cm and \((3-\sqrt2)\) cm. Find its exact area, perimeter and diagonal length.",
  s=A(r"\text{Area}&=9-2=7\text{ cm}^2",r"\text{Perimeter}&=2(3+\sqrt2+3-\sqrt2)=12\text{ cm}",r"\text{diag}^2&=(3+\sqrt2)^2+(3-\sqrt2)^2",r"&=(11+6\sqrt2)+(11-6\sqrt2)=22",r"&\boxed{7\text{ cm}^2,\ 12\text{ cm},\ \sqrt{22}\text{ cm}}")),
 dict(id="d3q5",sec="2D",kind="worded",tech="TF",q=r"Two buses leave a terminal together at 6:00 am. One returns to the terminal every \(84\) minutes and the other every \(120\) minutes. Using prime factorisation, find when they are next at the terminal together, and check that \(\text{HCF}\times\text{LCM}=84\times120\).",
  s=A(r"84&=2^2\times3\times7",r"120&=2^3\times3\times5",r"\text{LCM}&=2^3\times3\times5\times7=840\text{ min}=14\text{ h}",r"\text{HCF}&=2^2\times3=12",r"12\times840&=10\,080=84\times120\ \checkmark",r"&\boxed{8{:}00\text{ pm}}")),
 dict(id="d3q6",sec="2D",kind="worded",tech="TF",q=r"Factors and perfect squares.",
  parts=[r"How many factors does \(360\) have?",r"Find the smallest natural number \(n\) such that \(360n\) is a perfect square."],
  s=A(r"360&=2^3\times3^2\times5",r"\text{a}\quad\#\text{factors}&=(3+1)(2+1)(1+1)=\boxed{24}",r"\text{b}\quad&\text{every index must be even: need one more }2\text{ and one more }5",r"n&=2\times5=\boxed{10}&&360\times10=3600=60^2")),
 dict(id="d3q7",sec="2E",kind="worded",tech="TF",q=r"Of \(60\) students, \(35\) study Chemistry, \(28\) study Physics and \(12\) study both. How many study neither subject, and how many study exactly one?",
  s=A(r"|C\cup P|&=35+28-12=51",r"\text{neither}&=60-51=9",r"\text{exactly one}&=51-12=39",r"&\boxed{9\text{ neither},\ 39\text{ exactly one}}")),
 dict(id="d3q8",sec="2E",kind="worded",tech="TF",q=r"In a survey of \(100\) people, \(40\) like tea (T), \(45\) like coffee (C) and \(35\) like juice (J). Also \(15\) like T and C, \(12\) like C and J, \(10\) like T and J, and \(5\) like all three.",
  parts=[r"How many like none of the three?",r"How many like exactly one?",r"How many like exactly two?"],
  s=A(r"|T\cup C\cup J|&=40+45+35-15-12-10+5=88",r"\text{a}\quad\text{none}&=100-88=\boxed{12}",r"\text{only T}&=40-15-10+5=20",r"\text{only C}&=45-15-12+5=23",r"\text{only J}&=35-12-10+5=18",r"\text{b}\quad\text{exactly one}&=20+23+18=\boxed{61}",r"\text{c}\quad\text{exactly two}&=(15-5)+(12-5)+(10-5)=\boxed{22}",r"\text{check: }61+22+5&=88\ \checkmark")),
])

# ---------------- DAY 4: Review Ch 2 ----------------
W[4] = dict(
refs="Ex 2B Q4, 5; Ex 2E Q11, 12",
summary=r"""<p>Checklist: recurring decimals to fractions, interval notation, rationalising with conjugates, prime factorisation with HCF and LCM, counting factors, and three-set Venn diagrams. No calculator.</p>""",
examples=[],
qs=[
 dict(id="d4q1",sec="Review",kind="drill",tech="TF",q=r"<b>Section A, technology-free.</b>",
  parts=[r"Write \(1.\dot2\dot4=1.2424\ldots\) as a fraction in simplest form.",r"Simplify \(\dfrac{6}{\sqrt{12}}+\sqrt{27}\)."],
  s=r"<p>a</p>"+A(r"x&=1.2424\ldots",r"100x&=124.2424\ldots",r"99x&=123",r"x&=\frac{123}{99}=\boxed{\frac{41}{33}}")+
    r"<p>b</p>"+A(r"\frac{6}{2\sqrt3}&=\frac{3}{\sqrt3}=\sqrt3",r"\sqrt{27}&=3\sqrt3",r"\text{sum}&=\boxed{4\sqrt3}")),
 dict(id="d4q2",sec="Review",kind="proof",tech="TF",q=r"Show that \(\dfrac{1}{\sqrt2+1}+\dfrac{1}{\sqrt3+\sqrt2}+\dfrac{1}{2+\sqrt3}=1\).",
  s=r"<p>For each term, \(\dfrac{1}{\sqrt{n+1}+\sqrt n}=\dfrac{\sqrt{n+1}-\sqrt n}{(n+1)-n}=\sqrt{n+1}-\sqrt n\).</p>"+A(r"\text{LHS}&=(\sqrt2-1)+(\sqrt3-\sqrt2)+(\sqrt4-\sqrt3)",r"&=\sqrt4-1&&\text{terms cancel in pairs}",r"&=\boxed{1}")),
 dict(id="d4q3",sec="Review",kind="worded",tech="TF",q=r"Two natural numbers \(a<b\) have \(\text{HCF}(a,b)=14\) and \(\text{LCM}(a,b)=420\).",
  parts=[r"If \(a=84\), find \(b\).",r"Find all possible pairs \((a,b)\) with \(a<b\)."],
  s=A(r"\text{a}\quad ab&=14\times420",r"b&=\frac{5880}{84}=\boxed{70}",r"\text{b}\quad a&=14m,\ b=14n,\ \text{HCF}(m,n)=1",r"14mn&=420\Rightarrow mn=30",r"(m,n)&\in\{(1,30),(2,15),(3,10),(5,6)\}",r"&\boxed{(14,420),(28,210),(42,140),(70,84)}")+r"<p>In part a, the pair \((84,70)\) appears as \((70,84)\) since we need \(a<b\).</p>"),
 dict(id="d4q4",sec="Review",kind="mc",tech="TF",q=r"Which of the following is irrational?",
  opts=[r"\(\sqrt{49}\)",r"\(0.\dot1\dot4\)",r"\(\sqrt{\frac28}\)",r"\(\sqrt{12}\)",r"\(\frac{22}{7}\)"],
  s=r"<p>\(\sqrt{49}=7\), \(0.\dot1\dot4=\frac{14}{99}\) and \(\sqrt{\frac28}=\frac12\) are rational. \(\sqrt{12}=2\sqrt3\) is irrational. \(\boxed{\text{D}}\)</p>"),
 dict(id="d4q5",sec="Review",kind="mc",tech="TF",q=r"\((-3,4]\cap[1,6)\) is",
  opts=[r"\([1,4]\)",r"\((1,4)\)",r"\((-3,6)\)",r"\([1,4)\)",r"\((-3,1]\)"],
  s=r"<p>The overlap starts at \(1\) (included in the second interval) and ends at \(4\) (included in the first). \(\boxed{\text{A}}\)</p>"),
 dict(id="d4q6",sec="Review",kind="mc",tech="TF",q=r"For any sets \(A,B\subseteq U\), \((A\cup B)'\) equals",
  opts=[r"\(A'\cup B'\)",r"\(A'\cap B'\)",r"\(A\cap B'\)",r"\((A\cap B)'\)",r"\(A'\cap B\)"],
  s=r"<p>De Morgan's law: not in \(A\) or \(B\) means not in \(A\) and not in \(B\). \(\boxed{\text{B}}\)</p>"),
 dict(id="d4q7",sec="Review",kind="mc",tech="TF",q=r"The number of factors of \(2^3\times5^2\) is",
  opts=[r"\(5\)",r"\(6\)",r"\(12\)",r"\(15\)",r"\(30\)"],
  s=r"<p>\((3+1)(2+1)=12\). \(\boxed{\text{C}}\)</p>"),
 dict(id="d4q8",sec="Review",kind="mc",tech="TF",q=r"\(\dfrac{1}{\sqrt5-2}\) is equal to",
  opts=[r"\(\sqrt5-2\)",r"\(\sqrt5+2\)",r"\(\dfrac{\sqrt5+2}{3}\)",r"\(\dfrac{\sqrt5+2}{9}\)",r"\(2-\sqrt5\)"],
  s=A(r"\frac{\sqrt5+2}{(\sqrt5)^2-2^2}&=\frac{\sqrt5+2}{1}")+r"<p>\(\boxed{\text{B}}\)</p>"),
 dict(id="d4q9",sec="Review",kind="mc",tech="TF",q=r"If \(|A|=20\), \(|B|=15\) and \(|A\cup B|=28\), then \(|A\cap B|\) is",
  opts=[r"\(5\)",r"\(7\)",r"\(8\)",r"\(13\)",r"\(35\)"],
  s=A(r"28&=20+15-|A\cap B|",r"|A\cap B|&=7")+r"<p>\(\boxed{\text{B}}\)</p>"),
 dict(id="d4q10",sec="Review",kind="ext",tech="TF",min=20,q=r"<b>Extended response.</b> A sports club has \(50\) members. \(26\) play football (F), \(22\) play cricket (C) and \(18\) play tennis (T). \(10\) play F and C, \(9\) play C and T, \(8\) play F and T, and \(6\) play all three.",
  parts=[r"Draw a Venn diagram and find how many members play none of the three.",r"How many play exactly one sport?",r"Next season \(x\) new members join, all of whom play only tennis. Afterwards exactly half of all members play tennis. Find \(x\)."],
  s=A(r"|F\cup C\cup T|&=26+22+18-10-9-8+6=45",r"\text{a}\quad\text{none}&=50-45=\boxed{5}",r"\text{only F}&=26-10-8+6=14",r"\text{only C}&=22-10-9+6=9",r"\text{only T}&=18-9-8+6=7",r"\text{b}\quad&\boxed{14+9+7=30}",r"\text{c}\quad\frac{18+x}{50+x}&=\frac12",r"36+2x&=50+x",r"x&=\boxed{14}")),
 dict(id="d4q11",sec="Review",kind="ext",tech="TF",min=20,q=r"<b>Extended response.</b> Nested surds.",
  parts=[r"Show that \((\sqrt p+\sqrt q)^2=p+q+2\sqrt{pq}\) for \(p,q\ge0\).",r"Hence write \(\sqrt{7+4\sqrt3}\) in the form \(m+n\sqrt3\), where \(m,n\in\mathbb N\).",r"Write \(\sqrt{11-6\sqrt2}\) in the form \(m-\sqrt2\), and explain why the sign matters.",r"Let \(x=2+\sqrt3\). Show that \(x^2-4x+1=0\), and hence that \(x+\dfrac1x=4\)."],
  s=r"<p>a</p>"+A(r"(\sqrt p+\sqrt q)^2&=p+2\sqrt p\sqrt q+q=p+q+2\sqrt{pq}")+
    r"<p>b. Try \((2+\sqrt3)^2\).</p>"+A(r"(2+\sqrt3)^2&=4+3+4\sqrt3=7+4\sqrt3",r"\sqrt{7+4\sqrt3}&=\boxed{2+\sqrt3}")+
    r"<p>c</p>"+A(r"(3-\sqrt2)^2&=9+2-6\sqrt2=11-6\sqrt2",r"\sqrt{11-6\sqrt2}&=\boxed{3-\sqrt2}")+r"<p>A square root is non-negative. \((\sqrt2-3)^2\) gives the same square but \(\sqrt2-3<0\), so the answer must be \(3-\sqrt2\).</p>"+
    r"<p>d</p>"+A(r"x^2&=7+4\sqrt3",r"x^2-4x+1&=7+4\sqrt3-8-4\sqrt3+1=0",r"x-4+\frac1x&=0&&\text{divide by }x\ne0",r"x+\frac1x&=\boxed{4}")),
])

# ---------------- DAY 5: 3A-3D ----------------
W[5] = dict(
refs="Ex 3A Q9, 12; Ex 3B Q13, 17; Ex 3C Q17, 24; Ex 3D Q13, 18",
summary=r"""
<ul>
<li><b>Sequences</b> (3A): an explicit rule gives \(t_n\) directly, such as \(t_n=n^2\). A recurrence relation gives each term from the previous one, such as \(t_1=3,\ t_{n+1}=2t_n\).</li>
<li><b>Arithmetic</b> (3B): constant difference \(d\), with \(t_n=a+(n-1)d\). Three terms \(x,y,z\) are in arithmetic sequence when \(y=\frac{x+z}{2}\).</li>
<li><b>Arithmetic series</b> (3C): \(S_n=\dfrac n2\big(2a+(n-1)d\big)=\dfrac n2(a+\ell)\), where \(\ell\) is the last term.</li>
<li><b>Geometric</b> (3D): constant ratio \(r\), with \(t_n=ar^{n-1}\). Three non-zero terms \(x,y,z\) are geometric when \(y^2=xz\).</li>
<li>To find \(a\) and \(d\) (or \(a\) and \(r\)) from two terms, subtract (or divide) the two equations.</li>
</ul>""",
examples=[
 dict(q=r"An arithmetic sequence has \(t_4=11\) and \(t_{10}=29\). Find \(t_n\) and \(S_{20}\).",
      s=A(r"a+3d&=11,\quad a+9d=29",r"6d&=18\Rightarrow d=3,\ a=2",r"t_n&=2+3(n-1)=3n-1",r"S_{20}&=\tfrac{20}{2}\big(4+19\times3\big)=10\times61",r"&\boxed{t_n=3n-1,\ S_{20}=610}")),
 dict(q=r"A geometric sequence has \(t_2=6\) and \(t_5=-48\). Find \(t_n\).",
      s=A(r"\frac{ar^4}{ar}&=\frac{-48}{6}",r"r^3&=-8\Rightarrow r=-2",r"a&=\frac{6}{-2}=-3",r"t_n&=\boxed{-3(-2)^{n-1}}")),
],
qs=[
 dict(id="d5q1",sec="3A",kind="drill",tech="TF",q=r"Sequences from rules.",
  parts=[r"Write the first four terms of \(t_1=3,\ t_{n+1}=2t_n-1\).",r"Write the first four terms of \(t_n=n^2-2n\).",r"Give a recurrence relation for \(5,9,13,17,\ldots\)"],
  s=A(r"\text{a}\quad t_2&=2(3)-1=5,\ t_3=2(5)-1=9,\ t_4=2(9)-1=17",r"&\boxed{3,\ 5,\ 9,\ 17}",r"\text{b}\quad t_1&=1-2,\ t_2=4-4,\ t_3=9-6,\ t_4=16-8",r"&\boxed{-1,\ 0,\ 3,\ 8}",r"\text{c}\quad&\text{common difference }4",r"&\boxed{t_1=5,\ t_{n+1}=t_n+4}")),
 dict(id="d5q2",sec="3B",kind="drill",tech="TF",q=r"Arithmetic sequences.",
  parts=[r"Find the \(25\)th term of \(7,3,-1,\ldots\)",r"Which term of \(4,11,18,\ldots\) is \(151\)?"],
  s=A(r"\text{a}\quad t_{25}&=7+24(-4)=\boxed{-89}",r"\text{b}\quad 4+7(n-1)&=151",r"7(n-1)&=147",r"n&=\boxed{22}")),
 dict(id="d5q3",sec="3B",kind="worded",tech="TF",q=r"A theatre's first row has \(22\) seats, and each row has \(3\) more seats than the row in front. The last row has \(85\) seats.",
  parts=[r"How many rows are there?",r"Which is the first row with more than \(50\) seats?"],
  s=A(r"\text{a}\quad 22+3(n-1)&=85",r"n-1&=21\Rightarrow n=\boxed{22}",r"\text{b}\quad 22+3(n-1)&>50",r"n-1&>\tfrac{28}{3}=9\tfrac13",r"n&\ge11&&t_{10}=49,\ t_{11}=52",r"&\boxed{\text{Row }11}")),
 dict(id="d5q4",sec="3B",kind="worded",tech="TF",q=r"The numbers \(x-1,\ 2x+1,\ 4x-3\) are consecutive terms of an arithmetic sequence. Find \(x\), the three terms and the common difference.",
  s=A(r"2(2x+1)&=(x-1)+(4x-3)&&\text{middle term is the mean}",r"4x+2&=5x-4",r"x&=6",r"&\boxed{x=6;\ 5,13,21;\ d=8}")),
 dict(id="d5q5",sec="3C",kind="drill",tech="TF",q=r"Arithmetic series.",
  parts=[r"Find the sum of the first \(30\) terms of \(5,8,11,\ldots\)",r"Evaluate \(2+6+10+\cdots+122\)."],
  s=A(r"\text{a}\quad S_{30}&=15(10+29\times3)=15\times97=\boxed{1455}",r"\text{b}\quad 2+4(n-1)&=122\Rightarrow n=31",r"S_{31}&=\tfrac{31}{2}(2+122)=\boxed{1922}")),
 dict(id="d5q6",sec="3C",kind="worded",tech="CAS",q=r"A graduate's salary starts at $52 000 and rises by $1800 each year.",
  parts=[r"Find the salary in year \(10\).",r"Find the total earned over the first \(10\) years.",r"After how many complete years do total earnings first exceed $1 000 000?"],
  s=A(r"\text{a}\quad t_{10}&=52\,000+9\times1800=\boxed{\$68\,200}",r"\text{b}\quad S_{10}&=5(52\,000+68\,200)=\boxed{\$601\,000}",r"\text{c}\quad S_n&=\tfrac n2\big(104\,000+1800(n-1)\big)=900n^2+51\,100n",r"900n^2+51\,100n&>1\,000\,000&&\text{CAS solve: }n>15.39\ldots",r"S_{15}&=969\,000,\quad S_{16}=1\,048\,000",r"&\boxed{16\text{ years}}")),
 dict(id="d5q7",sec="3D",kind="drill",tech="TF",q=r"Geometric sequences.",
  parts=[r"Find \(t_8\) for \(2,6,18,\ldots\)",r"A geometric sequence has \(t_3=18\) and \(t_6=-486\). Find \(a\) and \(r\)."],
  s=A(r"\text{a}\quad t_8&=2\times3^7=\boxed{4374}",r"\text{b}\quad r^3&=\frac{-486}{18}=-27\Rightarrow r=-3",r"a&=\frac{18}{9}=2",r"&\boxed{a=2,\ r=-3}")),
 dict(id="d5q8",sec="3D",kind="worded",tech="CAS",q=r"A ball is dropped from \(8\) m and each bounce reaches \(\frac34\) of the previous height.",
  parts=[r"Find the exact height reached after the 4th bounce.",r"After which bounce is the height first less than \(1\) m?"],
  s=A(r"\text{a}\quad h_4&=8\left(\tfrac34\right)^4=8\times\tfrac{81}{256}=\boxed{\tfrac{81}{32}\text{ m}}",r"\text{b}\quad 8\left(\tfrac34\right)^n&<1",r"\left(\tfrac34\right)^n&<\tfrac18",r"n&>\frac{\ln\frac18}{\ln\frac34}\approx7.23&&\text{CAS}",r"&\boxed{\text{8th bounce}}")),
 dict(id="d5q9",sec="3D",kind="worded",tech="TF",q=r"The numbers \(x,\ x+6,\ x+18\) are consecutive terms of a geometric sequence. Find \(x\), the common ratio and the next term.",
  s=A(r"(x+6)^2&=x(x+18)&&\text{middle}^2=\text{product of neighbours}",r"x^2+12x+36&=x^2+18x",r"x&=6",r"6,\ 12,\ 24&\Rightarrow r=2",r"&\boxed{x=6,\ r=2,\ \text{next term }48}")),
])

# ---------------- DAY 6: 3E-3H ----------------
W[6] = dict(
refs="Ex 3E Q9, 12; Ex 3F Q8, 11; Ex 3G Q11, 16; Ex 3H Q8, 11",
summary=r"""
<ul>
<li><b>Geometric series</b> (3E): \(S_n=\dfrac{a(r^n-1)}{r-1}=\dfrac{a(1-r^n)}{1-r}\) for \(r\ne1\).</li>
<li><b>Applications</b> (3F): growth by \(R\%\) per period multiplies by \(1+\frac{R}{100}\), so \(A_n=P\left(1+\frac{R}{100}\right)^n\). Decay by \(R\%\) multiplies by \(1-\frac{R}{100}\). Solve \(r^n>c\) with logarithms or CAS, then take the next whole number.</li>
<li><b>Recurrences</b> \(t_n=rt_{n-1}+d\) (3G): if \(r\ne1\), the steady state is \(k=\dfrac{d}{1-r}\) and \(t_n=k+(t_1-k)r^{n-1}\). When \(|r|<1\), \(t_n\to k\).</li>
<li><b>Infinite series</b> (3H): if \(|r|<1\), \(S_\infty=\dfrac{a}{1-r}\). Recurring decimals are infinite geometric series.</li>
</ul>""",
examples=[
 dict(q=r"Evaluate \(3+6+12+\cdots+3\times2^9\).",
      s=A(r"a&=3,\ r=2,\ n=10",r"S_{10}&=\frac{3(2^{10}-1)}{2-1}",r"&=3\times1023=\boxed{3069}")),
 dict(q=r"Let \(t_1=10\) and \(t_n=\frac12t_{n-1}+4\). Find a rule for \(t_n\) and its long-term value.",
      s=A(r"k&=\frac{4}{1-\frac12}=8&&\text{steady state}",r"t_n&=8+(10-8)\left(\tfrac12\right)^{n-1}",r"&\boxed{t_n=8+2\left(\tfrac12\right)^{n-1}\to8}")),
],
qs=[
 dict(id="d6q1",sec="3E",kind="drill",tech="TF",q=r"Geometric series.",
  parts=[r"Find the sum of the first \(8\) terms of \(1,3,9,\ldots\)",r"Find the sum of the first \(10\) terms of \(64-32+16-\cdots\)"],
  s=A(r"\text{a}\quad S_8&=\frac{3^8-1}{3-1}=\frac{6560}{2}=\boxed{3280}",r"\text{b}\quad a&=64,\ r=-\tfrac12",r"S_{10}&=\frac{64\left(1-\frac{1}{1024}\right)}{\frac32}",r"&=\frac{128}{3}\times\frac{1023}{1024}=\boxed{\frac{341}{8}}")),
 dict(id="d6q2",sec="3E",kind="worded",tech="TF",q=r"How many terms of \(2+6+18+\cdots\) are needed for the sum to exceed \(10\,000\)?",
  s=A(r"S_n&=\frac{2(3^n-1)}{2}=3^n-1",r"3^n-1&>10\,000",r"3^n&>10\,001",r"3^8&=6561,\quad3^9=19\,683",r"&\boxed{9\text{ terms}}")),
 dict(id="d6q3",sec="3F",kind="worded",tech="CAS",q=r"$5000 is invested at \(6\%\) p.a., compounded annually.",
  parts=[r"Find its value after \(5\) years, to the nearest cent.",r"After how many complete years will it first have doubled?"],
  s=A(r"\text{a}\quad A_5&=5000(1.06)^5=\boxed{\$6691.13}",r"\text{b}\quad 1.06^n&\ge2",r"n&\ge\frac{\ln2}{\ln1.06}\approx11.9",r"&\boxed{12\text{ years}}")),
 dict(id="d6q4",sec="3F",kind="worded",tech="CAS",q=r"A car bought for $36 000 loses \(15\%\) of its value each year.",
  parts=[r"Write a rule for its value \(V_n\) after \(n\) years.",r"Find its value after \(4\) years, to the nearest dollar.",r"In which year does its value first fall below $10 000?"],
  s=A(r"\text{a}\quad V_n&=\boxed{36\,000(0.85)^n}",r"\text{b}\quad V_4&=36\,000\times0.522\,006\,25=\boxed{\$18\,792}",r"\text{c}\quad 0.85^n&<\tfrac{10\,000}{36\,000}=\tfrac{5}{18}",r"n&>\frac{\ln\frac{5}{18}}{\ln0.85}\approx7.88",r"&\boxed{\text{During year }8}")),
 dict(id="d6q5",sec="3G",kind="drill",tech="TF",q=r"Let \(t_1=5\) and \(t_n=3t_{n-1}-4\).",
  parts=[r"Write the first four terms.",r"Find the value \(k\) for which \(t_1=k\) would make the sequence constant."],
  s=A(r"\text{a}\quad&5,\ 11,\ 29,\ 83",r"\text{b}\quad k&=3k-4",r"k&=\boxed{2}")),
 dict(id="d6q6",sec="3G",kind="worded",tech="TF",q=r"A pond holds \(400\) fish. Each year \(10\%\) of the fish die, and then \(60\) new fish are added. Let \(P_n\) be the number of fish after \(n\) years, with \(P_0=400\).",
  parts=[r"Write a recurrence relation for \(P_n\).",r"Find \(P_1\) and \(P_2\).",r"Find the long-term number of fish.",r"Show that \(P_n=600-200(0.9)^n\)."],
  s=A(r"\text{a}\quad P_n&=0.9P_{n-1}+60",r"\text{b}\quad P_1&=360+60=420,\quad P_2=378+60=438",r"\text{c}\quad k&=\frac{60}{1-0.9}=600",r"\text{d}\quad P_n&=k+(P_0-k)(0.9)^n=600-200(0.9)^n",r"\text{check }n=1:&\ 600-180=420\ \checkmark",r"&\boxed{P_n=0.9P_{n-1}+60;\ 420,\ 438;\ 600}")),
 dict(id="d6q7",sec="3H",kind="drill",tech="TF",q=r"Find each sum to infinity.",
  parts=[r"\(12+4+\frac43+\cdots\)",r"\(1-\frac25+\frac{4}{25}-\cdots\)"],
  s=A(r"\text{a}\quad S_\infty&=\frac{12}{1-\frac13}=\boxed{18}",r"\text{b}\quad S_\infty&=\frac{1}{1+\frac25}=\boxed{\frac57}")),
 dict(id="d6q8",sec="3H",kind="worded",tech="TF",q=r"Write \(0.\dot4\dot5=0.454545\ldots\) as an infinite geometric series and hence as a fraction in simplest form.",
  s=A(r"0.\dot4\dot5&=\frac{45}{100}+\frac{45}{100^2}+\frac{45}{100^3}+\cdots",r"a&=\frac{45}{100},\quad r=\frac{1}{100}",r"S_\infty&=\frac{\frac{45}{100}}{\frac{99}{100}}=\frac{45}{99}",r"&=\boxed{\frac{5}{11}}")),
 dict(id="d6q9",sec="3H",kind="worded",tech="TF",q=r"An infinite geometric series has sum \(8\) and second term \(2\). Find the first term and the common ratio.",
  s=A(r"\frac{a}{1-r}&=8\Rightarrow a=8(1-r)",r"ar&=2",r"8r(1-r)&=2",r"4r^2-4r+1&=0",r"(2r-1)^2&=0\Rightarrow r=\tfrac12",r"&\boxed{a=4,\ r=\tfrac12}&&|r|<1\ \checkmark")),
])

# ---------------- DAY 7: consolidation ----------------
W[7] = dict(
refs="",
summary=r"""<p>Start with the flagged questions listed above, re-attempting each before you look at the solution. Then do the new mixed set below.</p>""",
examples=[],
qs=[
 dict(id="d7q1",sec="1A",kind="drill",tech="TF",q=r"Simplify \(\dfrac{x^{-1}+y^{-1}}{x^{-1}y^{-1}}\).",
  s=A(r"&=\left(\frac1x+\frac1y\right)\times xy&&\text{dividing by }\tfrac{1}{xy}\text{ multiplies by }xy",r"&=y+x=\boxed{x+y}")),
 dict(id="d7q2",sec="2C",kind="drill",tech="TF",q=r"Rationalise and simplify \(\dfrac{\sqrt6}{\sqrt3+\sqrt2}\).",
  s=A(r"&=\frac{\sqrt6(\sqrt3-\sqrt2)}{3-2}",r"&=\sqrt{18}-\sqrt{12}",r"&=\boxed{3\sqrt2-2\sqrt3}")),
 dict(id="d7q3",sec="3C",kind="worded",tech="TF",q=r"The sum of the first \(n\) terms of a sequence is \(S_n=3n^2+2n\). Find \(t_1\), a rule for \(t_n\), and show that the sequence is arithmetic.",
  s=A(r"t_1&=S_1=5",r"t_n&=S_n-S_{n-1}",r"&=3n^2+2n-3(n-1)^2-2(n-1)",r"&=6n-1",r"t_{n+1}-t_n&=6\ \text{(constant)}",r"&\boxed{t_1=5,\ t_n=6n-1,\ d=6}")),
 dict(id="d7q4",sec="3D",kind="worded",tech="TF",q=r"A geometric sequence has second term \(24\) and fifth term \(81\). Find the common ratio, the first term and the sum of the first four terms.",
  s=A(r"r^3&=\frac{81}{24}=\frac{27}{8}\Rightarrow r=\frac32",r"a&=\frac{24}{\frac32}=16",r"S_4&=16+24+36+54=130",r"&\boxed{r=\tfrac32,\ a=16,\ S_4=130}")),
 dict(id="d7q5",sec="2E",kind="worded",tech="TF",q=r"How many of the natural numbers from \(1\) to \(100\) are divisible by \(3\) or \(5\)? How many are divisible by neither?",
  s=A(r"|T|&=\lfloor\tfrac{100}{3}\rfloor=33,\quad|F|=20,\quad|T\cap F|=\lfloor\tfrac{100}{15}\rfloor=6",r"|T\cup F|&=33+20-6=47",r"\text{neither}&=100-47=53",r"&\boxed{47;\ 53}")),
 dict(id="d7q6",sec="3F",kind="worded",tech="CAS",q=r"Two savings plans. Plan A deposits $200 in month 1 and increases the deposit by $20 each month. Plan B deposits $100 in month 1 and increases the deposit by \(10\%\) each month.",
  parts=[r"Find the total deposited by each plan over \(12\) months, to the nearest cent.",r"In which month does Plan B's deposit first exceed Plan A's?"],
  s=A(r"\text{a}\quad A:\ S_{12}&=6(400+11\times20)=\$3720",r"B:\ S_{12}&=\frac{100(1.1^{12}-1)}{0.1}\approx\$2138.43",r"\text{b}\quad 100(1.1)^{n-1}&>180+20n",r"n=19:\ 556.0&<560",r"n=20:\ 611.6&>580",r"&\boxed{\text{A: }\$3720,\ \text{B: }\$2138.43;\ \text{month }20}")),
])
