# Specialist 3&4 lessons 1-8: preliminary topics, logic and proof, circular functions.
# Strings are HTML; maths in \( \) or \[ \]. No backticks or "${". Every question has chk answer checks
# (expression, expected) run through SymPy: x y a b c h k n r t u v are positive symbols, m is real.
def A(*lines):
    """Aligned working: one step per line."""
    return r"\[\begin{aligned}" + r"\\".join(lines) + r"\end{aligned}\]"
def P(t): return "<p>" + t + "</p>"
def CAS(nspire, classpad=None):
    """Calculator steps for a CAS question."""
    return ("<p><b>CAS</b> (TI-Nspire): <code>" + nspire + "</code>" +
            ("<br>ClassPad: <code>" + classpad + "</code>" if classpad else "") + "</p>")

def MMA(*lines):
    """Mathematica commands for a CAS question (used for the normal distribution)."""
    return "<p><b>CAS</b> (Mathematica): " + "<br>".join("<code>" + l + "</code>" for l in lines) + "</p>"

W = {}

# ---------------- Lesson 1: Preliminary topics ----------------
W[1] = dict(
summary=r"""
<ul>
<li><b>Circular functions</b> (1A): know the exact values at multiples of \(\frac\pi6\) and \(\frac\pi4\). For \(y=a\sin(n(x-b))+c\) the amplitude is \(|a|\), the period \(\frac{2\pi}{n}\) and the range \([c-|a|,c+|a|]\); \(\tan(nx)\) has period \(\frac{\pi}{n}\).</li>
<li><b>Sine and cosine rules</b> (1B): \(\dfrac{a}{\sin A}=\dfrac{b}{\sin B}=\dfrac{c}{\sin C}\); \(a^2=b^2+c^2-2bc\cos A\); area \(=\frac12bc\sin A\). Given two sides and a non-included angle, check for the ambiguous case: \(\sin B=k\) has an acute and an obtuse solution.</li>
<li><b>Modulus</b> (1D): \(|x|=x\) for \(x\ge0\), \(-x\) for \(x\lt 0\). \(|x-a|\lt b\iff a-b\lt x\lt a+b\). The graph of \(y=|f(x)|\) reflects the parts below the \(x\)-axis.</li>
<li><b>Circles</b> (1E): \((x-h)^2+(y-k)^2=r^2\). Complete the square on both variables to find the centre and radius.</li>
<li><b>Ellipses and hyperbolas</b> (1F): \(\dfrac{(x-h)^2}{a^2}+\dfrac{(y-k)^2}{b^2}=1\) has centre \((h,k)\) and axis lengths \(2a\), \(2b\). \(\dfrac{(x-h)^2}{a^2}-\dfrac{(y-k)^2}{b^2}=1\) has asymptotes \(y-k=\pm\frac ba(x-h)\).</li>
<li><b>Parametric equations</b> (1G): to get the Cartesian equation, eliminate \(t\): make \(t\) the subject, or use \(\cos^2t+\sin^2t=1\). The parameter range sets which part of the curve is traced.</li>
<li><b>Pseudocode</b> (1H): trace a loop with a table, one row per pass, until the condition fails.</li>
</ul>""",
examples=[
 dict(q=r"Find the centre and radius of the circle \(x^2+y^2+8x-2y-8=0\).",
      s=A(r"(x^2+8x+16)+(y^2-2y+1)&=8+16+1&&\text{complete both squares}",
          r"(x+4)^2+(y-1)^2&=25",
          r"&\boxed{\text{centre }(-4,1),\ \text{radius }5}")),
 dict(q=r"Find the Cartesian equation of the curve \(x=1+2\cos t,\ y=3\sin t-2\), \(t\in[0,2\pi]\), and describe it.",
      s=A(r"\cos t&=\frac{x-1}{2},\quad \sin t=\frac{y+2}{3}",
          r"\frac{(x-1)^2}{4}+\frac{(y+2)^2}{9}&=1&&\cos^2t+\sin^2t=1",
          r"&\boxed{\text{ellipse, centre }(1,-2),\ \text{semi-axes }2\text{ and }3}")),
],
qs=[
 dict(id="d1q1",sec="1A",kind="drill",tech="TF",q=r"Find the exact value of each.",
  parts=[r"\(\sin\dfrac{7\pi}{6}\)", r"\(\cos\left(-\dfrac{3\pi}{4}\right)\)", r"\(\tan\dfrac{5\pi}{3}\)"],
  chk=[("sin(7*pi/6)","-Rational(1,2)"),("cos(-3*pi/4)","-sqrt(2)/2"),("tan(5*pi/3)","-sqrt(3)")],
  s=P(r"<b>a.</b>")+
    A(r"\sin\frac{7\pi}{6}&=-\sin\frac{\pi}{6}&&\text{third quadrant, sine negative}",
      r"&=\boxed{-\tfrac12}")+
    P(r"<b>b.</b>")+
    A(r"\cos\left(-\frac{3\pi}{4}\right)&=\cos\frac{3\pi}{4}&&\text{cosine is even}",
      r"&=\boxed{-\tfrac{\sqrt2}{2}}")+
    P(r"<b>c.</b>")+
    A(r"\tan\frac{5\pi}{3}&=-\tan\frac{\pi}{3}&&\text{fourth quadrant}",
      r"&=\boxed{-\sqrt3}")),
 dict(id="d1q2",sec="1A",kind="worded",tech="TF",q=r"Circular functions.",
  parts=[r"Solve \(2\sin x=\sqrt3\) for \(x\in[0,2\pi]\).", r"State the amplitude, period and range of \(y=3\cos\left(2x-\dfrac{\pi}{3}\right)+1\)."],
  chk=[("2*sin(pi/3)-sqrt(3)","0"),("2*sin(2*pi/3)-sqrt(3)","0"),("periodicity(3*cos(2*x-pi/3)+1,x)","pi")],
  s=P(r"<b>a.</b>")+
    A(r"\sin x&=\frac{\sqrt3}{2}",
      r"x&=\frac\pi3\ \text{or}\ \pi-\frac\pi3&&\text{first and second quadrants}",
      r"&\boxed{x=\tfrac{\pi}{3},\ \tfrac{2\pi}{3}}")+
    P(r"<b>b.</b>")+
    A(r"\text{amplitude}&=\boxed{3}",
      r"\text{period}&=\frac{2\pi}{2}=\boxed{\pi}",
      r"\text{range}&=[1-3,1+3]",
      r"&=\boxed{[-2,4]}")),
 dict(id="d1q3",sec="1B",kind="worded",tech="TF",q=r"Triangle \(ABC\) has \(a=7\), \(b=5\) and \(c=8\).",
  parts=[r"Find the angle \(A\).", r"Find the exact area of the triangle."],
  chk=[("(5**2+8**2-7**2)/Integer(2*5*8)","Rational(1,2)"),("Rational(1,2)*5*8*sin(pi/3)","10*sqrt(3)")],
  s=P(r"<b>a.</b>")+
    A(r"\cos A&=\frac{b^2+c^2-a^2}{2bc}&&\text{cosine rule}",
      r"&=\frac{5^2+8^2-7^2}{2\times5\times8}",
      r"&=\frac{40}{80}",
      r"&=\frac12",
      r"A&=\boxed{60^\circ}")+
    P(r"<b>b.</b>")+
    A(r"\text{Area}&=\tfrac12bc\sin A&&\text{two sides and the included angle}",
      r"&=\tfrac12\times5\times8\times\sin60^\circ",
      r"&=20\times\frac{\sqrt3}{2}",
      r"&=\boxed{10\sqrt3}")),
 dict(id="d1q4",sec="1B",kind="worded",tech="CAS",q=r"In triangle \(ABC\), \(a=6\) cm, \(b=8\) cm and \(A=40^\circ\). Find the two possible values of \(B\) and the corresponding values of \(c\), each correct to two decimal places.",
  chk=[("asin(8*sin(pi*40/180)/6)*180/pi","58.99"),("180-asin(8*sin(pi*40/180)/6)*180/pi","121.01"),
       ("6*sin(pi*(140-asin(8*sin(pi*40/180)/6)*180/pi)/180)/sin(pi*40/180)","9.22"),
       ("6*sin(pi*(asin(8*sin(pi*40/180)/6)*180/pi-40)/180)/sin(pi*40/180)","3.04")],
  s=P(r"Since \(b\gt a\) and \(A\) is acute, there can be two triangles.")+
    A(r"\sin B&=\frac{8\sin40^\circ}{6}&&\text{sine rule}",
      r"&\approx0.8570",
      r"B&\approx58.99^\circ\ \text{or}\ 180^\circ-58.99^\circ=121.01^\circ",
      r"C&=180^\circ-40^\circ-B\approx81.01^\circ\ \text{or}\ 18.99^\circ",
      r"c&=\frac{6\sin C}{\sin40^\circ}\approx9.22\ \text{or}\ 3.04")+
    P(r"\(\boxed{B\approx58.99^\circ,\ c\approx9.22\text{ cm};\ \ B\approx121.01^\circ,\ c\approx3.04\text{ cm}}\)")+
    CAS("solve(6/sin(40°)=8/sin(b),b) | 0<b<180", "solve(6/sin(40)=8/sin(b),b) | 0<b<180 (Degree mode)")),
 dict(id="d1q5",sec="1D",kind="drill",tech="TF",q=r"Modulus.",
  parts=[r"Solve \(|2x-3|=5\).", r"Solve \(|x-1|\lt 3\).", r"Give the coordinates of the vertex and the \(x\)-intercepts of \(y=|x+2|-1\)."],
  chk=[("abs(2*4-3)","5"),("abs(2*(-1)-3)","5"),("abs(-3+2)-1","0"),("abs(-1+2)-1","0")],
  s=P(r"<b>a.</b>")+
    A(r"2x-3&=5\ \text{or}\ 2x-3=-5")+
    P(r"\(\boxed{x=4\ \text{or}\ x=-1}\)")+
    P(r"<b>b.</b>")+
    A(r"-3\lt x-1&\lt 3",
      r"&\boxed{-2\lt x\lt 4}")+
    P(r"<b>c.</b>")+
    A(r"\text{vertex}&=\boxed{(-2,-1)}&&\text{where }x+2=0",
      r"|x+2|&=1",
      r"x+2&=\pm1",
      r"&\boxed{x=-3,\ x=-1}")),
 dict(id="d1q6",sec="1E",kind="worded",tech="TF",q=r"The circle \(x^2+y^2-6x+4y-12=0\) meets the \(y\)-axis at \(A\) and \(B\). Find the centre and radius, and the length \(AB\).",
  chk=[("sqrt(9+4+12)","5"),("2*sqrt(16)","8")],
  s=P(r"Complete the square in \(x\) and in \(y\).")+
    A(r"x^2-6x+9+y^2+4y+4&=12+9+4",
      r"(x-3)^2+(y+2)^2&=25")+
    P(r"So the centre is \((3,-2)\) and the radius is \(5\).")+
    P(r"On the \(y\)-axis, \(x=0\).")+
    A(r"9+(y+2)^2&=25",
      r"(y+2)^2&=16",
      r"y+2&=\pm4",
      r"y&=2\ \text{or}\ y=-6",
      r"AB&=2-(-6)",
      r"&=8")+
    P(r"\(\boxed{\text{centre }(3,-2),\ r=5,\ AB=8}\)")),
 dict(id="d1q7",sec="1F",kind="worded",tech="TF",q=r"Conics.",
  parts=[r"Write \(4x^2+9y^2-16x+18y-11=0\) in standard form and state the centre and the lengths of the axes.", r"Find the equations of the asymptotes of \(\dfrac{(x-1)^2}{16}-\dfrac{(y+3)^2}{9}=1\)."],
  chk=[("expand(4*(x-2)**2+9*(y+1)**2-36)","4*x**2+9*y**2-16*x+18*y-11")],
  s=P(r"<b>a.</b>")+
    A(r"4(x^2-4x+4)+9(y^2+2y+1)&=11+16+9",
      r"4(x-2)^2+9(y+1)^2&=36",
      r"\frac{(x-2)^2}{9}+\frac{(y+1)^2}{4}&=1")+
    P(r"\(\boxed{\text{centre }(2,-1);\ \text{axes }6\text{ (horizontal) and }4\text{ (vertical)}}\)")+
    P(r"<b>b.</b>")+
    A(r"y+3&=\pm\frac34(x-1)")+
    P(r"\(\boxed{y=\tfrac34x-\tfrac{15}{4}\ \text{and}\ y=-\tfrac34x-\tfrac94}\)")),
 dict(id="d1q8",sec="1G",kind="worded",tech="TF",q=r"Find the Cartesian equation of each curve and describe it.",
  parts=[r"\(x=2\sec t,\ y=3\tan t\), \(t\in\left(-\frac\pi2,\frac\pi2\right)\)", r"\(x=t+1,\ y=t^2-4\), \(t\in\mathbb R\)"],
  chk=[("simplify((2/cos(x))**2/4-(3*tan(x))**2/9)","1"),("expand((x-1)**2-4)","x**2-2*x-3")],
  s=P(r"<b>a.</b>")+
    P(r"Use the identity that links \(\sec t\) and \(\tan t\).")+
    A(r"\sec t&=\frac x2",
      r"\tan t&=\frac y3",
      r"\sec^2t-\tan^2t&=1&&\text{identity}",
      r"\frac{x^2}{4}-\frac{y^2}{9}&=1")+
    P(r"For \(t\in\left(-\frac\pi2,\frac\pi2\right)\), \(\sec t\ge1\), so \(x\ge2\).")+
    P(r"\(\boxed{\text{right branch of a hyperbola }(x\ge2),\ \text{asymptotes }y=\pm\tfrac32x}\)")+
    P(r"<b>b.</b>")+
    A(r"t&=x-1&&\text{make $t$ the subject}",
      r"y&=(x-1)^2-4&&\text{substitute into $y=t^2-4$}",
      r"&=x^2-2x-3")+
    P(r"\(\boxed{y=x^2-2x-3,\ \text{a parabola with vertex }(1,-4)}\)")),
 dict(id="d1q9",sec="1H",kind="worded",tech="TF",q=r"""Trace this algorithm and state what it prints.<pre>s ← 0
k ← 1
while s &lt; 50
    s ← s + k²
    k ← k + 1
end while
print k − 1, s</pre>""",
  chk=[("sum(j**2 for j in range(1,6))","55"),("sum(j**2 for j in range(1,5))","30")],
  s=P(r"One row per pass of the loop:")+
    A(r"k=1:&\ s=1",
      r"k=2:&\ s=5",
      r"k=3:&\ s=14",
      r"k=4:&\ s=30",
      r"k=5:&\ s=55\ \text{(now }s\ge50\text{, loop stops, }k=6)")+
    P(r"\(\boxed{\text{It prints }5,\ 55}\): the smallest \(n\) with \(1^2+2^2+\dots+n^2\ge50\), and that sum.")),
])

# ---------------- Lesson 2: Proof techniques, quantifiers, inequalities ----------------
W[2] = dict(
summary=r"""
<ul>
<li><b>Direct proof</b> (2A): start from what you know, use definitions (\(n\) even means \(n=2k\), \(k\in\mathbb Z\)) and finish exactly at the statement.</li>
<li><b>Contrapositive</b> (2A): \(P\Rightarrow Q\) is equivalent to \(\neg Q\Rightarrow\neg P\). Use it when \(\neg Q\) gives you something concrete to work with.</li>
<li><b>Contradiction</b> (2A): assume the statement is false, reason to something impossible, conclude the statement is true. Classic uses: irrationality, infinitely many primes.</li>
<li><b>Quantifiers</b> (2B): \(\forall\) "for all", \(\exists\) "there exists". The negation of \(\forall x,\ P(x)\) is \(\exists x,\ \neg P(x)\), and of \(\exists x,\ P(x)\) is \(\forall x,\ \neg P(x)\). One counterexample disproves a "for all" statement.</li>
<li><b>Inequalities</b> (2C): reduce to something known to be non-negative, usually a square: \((a-b)^2\ge0\). AM-GM: \(\dfrac{a+b}{2}\ge\sqrt{ab}\) for \(a,b\ge0\), equality when \(a=b\). Write the proof forwards, from the true fact to the inequality.</li>
</ul>""",
examples=[
 dict(q=r"Prove by contradiction that \(\log_2 3\) is irrational.",
      s=P(r"Suppose \(\log_23=\dfrac pq\) with \(p,q\in\mathbb N\) (it is positive since \(3\gt1\)).")+
        A(r"2^{\frac pq}&=3",r"2^p&=3^q&&\text{raise both sides to the power }q")+
        P(r"The left side is even and the right side is odd, which is impossible. So \(\log_23\) is irrational. \(\blacksquare\)")),
 dict(q=r"Prove that for all real \(x\) and \(y\), \(x^2+y^2\ge2xy\). When does equality hold?",
      s=A(r"(x-y)^2&\ge0&&\text{a square is never negative}",r"x^2-2xy+y^2&\ge0",r"x^2+y^2&\ge2xy")+P(r"Equality holds exactly when \(x=y\). \(\blacksquare\)")),
],
qs=[
 dict(id="d2q1",sec="2A",kind="proof",tech="TF",q=r"Prove that for every integer \(n\), if \(n^2\) is divisible by \(3\) then \(n\) is divisible by \(3\).",
  chk=[("expand((3*k+1)**2-3*(3*k**2+2*k))","1"),("expand((3*k+2)**2-3*(3*k**2+4*k+1))","1")],
  s=P(r"Prove the contrapositive: if \(n\) is not divisible by \(3\), then \(n^2\) is not divisible by \(3\). Such an \(n\) is \(3k+1\) or \(3k+2\) for some integer \(k\).")+
    A(r"(3k+1)^2&=9k^2+6k+1",
      r"&=3(3k^2+2k)+1",
      r"(3k+2)^2&=9k^2+12k+4",
      r"&=3(3k^2+4k+1)+1")+
    P(r"Either way \(n^2\) leaves remainder \(1\) on division by \(3\), so it isn't divisible by \(3\). The contrapositive is true, so the statement is true. \(\blacksquare\)")),
 dict(id="d2q2",sec="2A",kind="proof",tech="TF",q=r"Prove that \(\log_2 5\) is irrational.",
  s=P(r"Suppose \(\log_25=\dfrac pq\) for natural numbers \(p\), \(q\) (it's positive).")+
    A(r"2^{\frac pq}&=5",
      r"2^p&=5^q")+
    P(r"\(2^p\) is even for \(p\ge1\), but \(5^q\) is odd. Contradiction, so \(\log_25\) is irrational. \(\blacksquare\)")),
 dict(id="d2q3",sec="2A",kind="proof",tech="TF",q=r"Prove that the product of four consecutive integers, plus one, is always a perfect square.",
  chk=[("expand(n*(n+1)*(n+2)*(n+3)+1-(n**2+3*n+1)**2)","0")],
  s=P(r"Let the integers be \(n,n+1,n+2,n+3\). Pair the outer and inner factors:")+
    A(r"n(n+3)\cdot(n+1)(n+2)+1&=(n^2+3n)(n^2+3n+2)+1",
      r"&=u(u+2)+1&&u=n^2+3n",
      r"&=u^2+2u+1",
      r"&=(u+1)^2",
      r"&=(n^2+3n+1)^2")+
    P(r"\(n^2+3n+1\) is an integer, so the result is a perfect square. \(\blacksquare\)")),
 dict(id="d2q4",sec="2B",kind="drill",tech="TF",q=r"Write the negation of each statement and decide which of the statement and its negation is true.",
  parts=[r"\(\forall x\in\mathbb R,\ x^2\ge x\)", r"\(\exists n\in\mathbb N,\ n^2+n \text{ is odd}\)"],
  chk=[("Rational(1,2)**2 < Rational(1,2)","True"),("factor(n**2+n)","n*(n+1)")],
  s=P(r"<b>a.</b>")+
    A(r"\neg:\ \exists x\in\mathbb R,\ x^2\lt x")+
    P(r"The negation is true: \(x=\frac12\) gives \(\frac14\lt\frac12\). \(\boxed{\text{negation true}}\)")+
    P(r"<b>b.</b>")+
    A(r"\neg:\ \forall n\in\mathbb N,\ n^2+n\text{ is even}")+
    P(r"\(n^2+n=n(n+1)\) is a product of consecutive integers, one of which is even, so it is always even. \(\boxed{\text{negation true}}\)")),
 dict(id="d2q5",sec="2B",kind="worded",tech="TF",q=r"Give a counterexample to disprove each statement.",
  parts=[r"For all real \(a\) and \(b\), if \(a^2=b^2\) then \(a=b\).", r"For every prime \(p\), \(2^p-1\) is prime."],
  chk=[("23*89","2**11-1"),("isprime(2**11-1)","False")],
  s=P(r"<b>a.</b>")+
    P(r"\(a=1\), \(b=-1\): \(a^2=b^2=1\) but \(a\ne b\). \(\boxed{a=1,\ b=-1}\)")+
    P(r"<b>b.</b>")+
    A(r"p=2,3,5,7&:\ 3,\ 7,\ 31,\ 127\ \text{(all prime)}",
      r"p=11&:\ 2^{11}-1=2047=23\times89")+
    P(r"\(\boxed{p=11}\) is a counterexample.")),
 dict(id="d2q6",sec="2C",kind="proof",tech="TF",q=r"Prove that \(\dfrac{a+b}{2}\ge\sqrt{ab}\) for all \(a,b\ge0\), and state when equality holds.",
  chk=[("expand((sqrt(a)-sqrt(b))**2)","a-2*sqrt(a*b)+b")],
  s=A(r"\left(\sqrt a-\sqrt b\right)^2&\ge0&&\text{defined since }a,b\ge0",
      r"a-2\sqrt{ab}+b&\ge0",
      r"\frac{a+b}{2}&\ge\sqrt{ab}")+
    P(r"Equality holds when \(\sqrt a=\sqrt b\), that is \(a=b\). \(\blacksquare\)")),
 dict(id="d2q7",sec="2C",kind="proof",tech="TF",q=r"Inequalities with reciprocals.",
  parts=[r"Prove that \(x+\dfrac1x\ge2\) for all \(x\gt0\).", r"Hence prove that \((a+b)\left(\dfrac1a+\dfrac1b\right)\ge4\) for all \(a,b\gt0\)."],
  chk=[("expand(x+1/x-2-(x-1)**2/x)","0"),("expand((a+b)*(1/a+1/b))","2+a/b+b/a")],
  s=P(r"<b>a.</b>")+
    A(r"x+\frac1x-2&=\frac{x^2-2x+1}{x}&&\text{common denominator}",
      r"&=\frac{(x-1)^2}{x}",
      r"&\ge0&&\text{$(x-1)^2\ge0$ and $x\gt0$}")+
    P(r"So \(x+\frac1x\ge2\), as required. \(\blacksquare\)")+
    P(r"<b>b.</b>")+
    A(r"(a+b)\left(\frac1a+\frac1b\right)&=1+\frac ab+\frac ba+1&&\text{expand}",
      r"&=2+\left(x+\frac1x\right)&&\text{let $x=\frac ab\gt0$}",
      r"&\ge2+2&&\text{by part a}",
      r"&=4")+
    P(r"So \((a+b)\left(\frac1a+\frac1b\right)\ge4\), as required. \(\blacksquare\)")),
 dict(id="d2q8",sec="2C",kind="proof",tech="TF",q=r"Prove that \(a^2+b^2+c^2\ge ab+bc+ca\) for all real \(a\), \(b\), \(c\).",
  chk=[("expand(((a-b)**2+(b-c)**2+(c-a)**2)/2)","a**2+b**2+c**2-a*b-b*c-c*a")],
  s=A(r"(a-b)^2+(b-c)^2+(c-a)^2&\ge0&&\text{sum of squares}",
      r"2a^2+2b^2+2c^2-2ab-2bc-2ca&\ge0&&\text{expand}",
      r"a^2+b^2+c^2&\ge ab+bc+ca&&\text{divide by }2")+
    P(r"Equality holds when \(a=b=c\). \(\blacksquare\)")),
])

# ---------------- Lesson 3: Telescoping series and induction ----------------
W[3] = dict(
summary=r"""
<ul>
<li><b>Telescoping series</b> (2D): write each term as a difference \(f(k)-f(k+1)\). In the sum almost everything cancels: \(\displaystyle\sum_{k=1}^{n}\big(f(k)-f(k+1)\big)=f(1)-f(n+1)\). Partial fractions or rationalising usually produce the difference.</li>
<li><b>Induction</b> (2E): to prove \(P(n)\) for all \(n\ge n_0\):
 <ol><li>Base case: show \(P(n_0)\).</li><li>Inductive step: assume \(P(k)\) for some \(k\ge n_0\) and use it to prove \(P(k+1)\).</li><li>Conclude: \(P(n)\) is true for all \(n\ge n_0\).</li></ol></li>
<li>Sums: add the \((k+1)\)th term to the assumed formula. Divisibility: write the \((k+1)\) expression in terms of the \(k\) one, e.g. \(7^{k+1}-1=7(7^k-1)+6\). Inequalities: chain the assumption with a second inequality you check separately.</li>
<li>Say where you used the assumption. Markers look for it.</li>
</ul>""",
examples=[
 dict(q=r"Find \(\displaystyle\sum_{k=1}^{n}\frac{1}{(k+1)(k+2)}\).",
      s=A(r"\frac{1}{(k+1)(k+2)}&=\frac{1}{k+1}-\frac{1}{k+2}&&\text{partial fractions}",
          r"\sum_{k=1}^{n}&=\left(\tfrac12-\tfrac13\right)+\left(\tfrac13-\tfrac14\right)+\dots+\left(\tfrac{1}{n+1}-\tfrac{1}{n+2}\right)",
          r"&=\frac12-\frac{1}{n+2}=\boxed{\frac{n}{2(n+2)}}")),
 dict(q=r"Prove by induction that \(1+3+5+\dots+(2n-1)=n^2\) for all \(n\in\mathbb N\).",
      s=P(r"Base case \(n=1\): \(1=1^2\). True.")+P(r"Assume \(1+3+\dots+(2k-1)=k^2\) for some \(k\in\mathbb N\). Then")+
        A(r"1+3+\dots+(2k-1)+(2k+1)&=k^2+2k+1&&\text{by the assumption}",r"&=(k+1)^2")+
        P(r"so the result holds for \(k+1\). By induction it holds for all \(n\in\mathbb N\). \(\blacksquare\)")),
],
qs=[
 dict(id="d3q1",sec="2D",kind="drill",tech="TF",q=r"A telescoping sum.",
  parts=[r"Show that \(\dfrac{1}{k(k+1)}=\dfrac1k-\dfrac{1}{k+1}\).", r"Hence find \(\displaystyle\sum_{k=1}^{n}\frac{1}{k(k+1)}\).", r"Find the limit of the sum as \(n\to\infty\)."],
  chk=[("1/k-1/(k+1)-1/(k*(k+1))","0"),("summation(1/(k*(k+1)),(k,1,n))","n/(n+1)"),("limit(n/(n+1),n,oo)","1")],
  s=P(r"<b>a.</b>")+
    A(r"\frac1k-\frac1{k+1}&=\frac{(k+1)-k}{k(k+1)}&&\text{common denominator}",
      r"&=\frac{1}{k(k+1)}")+
    P(r"as required.")+
    P(r"<b>b.</b>")+
    A(r"\sum_{k=1}^n\frac1{k(k+1)}&=\left(1-\tfrac12\right)+\left(\tfrac12-\tfrac13\right)+\dots+\left(\tfrac1n-\tfrac1{n+1}\right)&&\text{part a}",
      r"&=1-\frac1{n+1}&&\text{middle terms cancel}",
      r"&=\boxed{\frac{n}{n+1}}")+
    P(r"<b>c.</b>")+
    A(r"\lim_{n\to\infty}\left(1-\frac1{n+1}\right)&=1-0",
      r"&=\boxed{1}")),
 dict(id="d3q2",sec="2D",kind="worded",tech="TF",q=r"Find \(\displaystyle\sum_{k=1}^{n}\frac{2}{(2k-1)(2k+1)}\) and hence \(\displaystyle\sum_{k=1}^{50}\frac{2}{(2k-1)(2k+1)}\).",
  chk=[("summation(2/((2*k-1)*(2*k+1)),(k,1,n))","2*n/(2*n+1)"),("summation(2/((2*k-1)*(2*k+1)),(k,1,50))","Rational(100,101)")],
  s=A(r"\frac{2}{(2k-1)(2k+1)}&=\frac{1}{2k-1}-\frac{1}{2k+1}&&\text{partial fractions}",
      r"\sum_{k=1}^{n}\frac{2}{(2k-1)(2k+1)}&=\left(1-\tfrac13\right)+\left(\tfrac13-\tfrac15\right)+\dots+\left(\tfrac1{2n-1}-\tfrac1{2n+1}\right)",
      r"&=1-\frac{1}{2n+1}&&\text{middle terms cancel}",
      r"&=\frac{2n}{2n+1}")+
    P(r"For \(n=50\):")+
    A(r"\frac{2(50)}{2(50)+1}&=\frac{100}{101}",
      r"&\boxed{\frac{2n}{2n+1};\ \ \frac{100}{101}}")),
 dict(id="d3q3",sec="2D",kind="worded",tech="TF",q=r"Show that \(\dfrac{1}{\sqrt k+\sqrt{k+1}}=\sqrt{k+1}-\sqrt k\), and hence evaluate \(\displaystyle\sum_{k=1}^{99}\frac{1}{\sqrt k+\sqrt{k+1}}\).",
  chk=[("radsimp(1/(sqrt(k)+sqrt(k+1)))-(sqrt(k+1)-sqrt(k))","0"),("sqrt(100)-sqrt(1)","9")],
  s=A(r"\frac{1}{\sqrt k+\sqrt{k+1}}\times\frac{\sqrt{k+1}-\sqrt k}{\sqrt{k+1}-\sqrt k}&=\frac{\sqrt{k+1}-\sqrt k}{(k+1)-k}",
      r"&=\sqrt{k+1}-\sqrt k",
      r"\sum_{k=1}^{99}&=(\sqrt2-\sqrt1)+(\sqrt3-\sqrt2)+\dots+(\sqrt{100}-\sqrt{99})",
      r"&=\sqrt{100}-\sqrt1",
      r"&=\boxed{9}")),
 dict(id="d3q4",sec="2E",kind="proof",tech="TF",q=r"Prove by induction that \(1^2+2^2+\dots+n^2=\dfrac{n(n+1)(2n+1)}{6}\) for all \(n\in\mathbb N\).",
  chk=[("k*(k+1)*(2*k+1)/6+(k+1)**2-(k+1)*(k+2)*(2*k+3)/6","0")],
  s=P(r"Base case \(n=1\): \(1=\frac{1\cdot2\cdot3}{6}\). True.")+
    P(r"Assume the formula holds for \(n=k\). Then")+
    A(r"1^2+\dots+k^2+(k+1)^2&=\frac{k(k+1)(2k+1)}{6}+(k+1)^2&&\text{assumption}",
      r"&=\frac{(k+1)\left[k(2k+1)+6(k+1)\right]}{6}",
      r"&=\frac{(k+1)(2k^2+7k+6)}{6}",
      r"&=\frac{(k+1)(k+2)(2k+3)}{6}")+
    P(r"which is the formula with \(n=k+1\). By induction it holds for all \(n\in\mathbb N\). \(\blacksquare\)")),
 dict(id="d3q5",sec="2E",kind="proof",tech="TF",q=r"Prove by induction that \(7^n-1\) is divisible by \(6\) for all \(n\in\mathbb N\).",
  chk=[("expand(7*(7**k-1)+6)","7**(k+1)-1")],
  s=P(r"Base case: \(7^1-1=6\). True.")+
    P(r"Assume \(7^k-1=6m\) for some integer \(m\). Then")+
    A(r"7^{k+1}-1&=7\cdot7^k-7+6",
      r"&=7(7^k-1)+6",
      r"&=7(6m)+6&&\text{assumption}",
      r"&=6(7m+1)")+
    P(r"which is divisible by \(6\). By induction the result holds for all \(n\in\mathbb N\). \(\blacksquare\)")),
 dict(id="d3q6",sec="2E",kind="proof",tech="TF",q=r"Prove by induction that \(2^n\gt n^2\) for all integers \(n\ge5\).",
  chk=[("2**5 > 5**2","True"),("expand(2*k**2-(k+1)**2)","k**2-2*k-1"),("3**2-2*3-1 > 0","True")],
  s=P(r"Base case \(n=5\): \(2^5=32\) and \(5^2=25\), and \(32\gt25\). True.")+
    P(r"Assume \(2^k\gt k^2\) for some integer \(k\ge5\). Then")+
    A(r"2^{k+1}&=2\cdot2^k",
      r"&\gt2k^2&&\text{assumption}")+
    P(r"Now show that \(2k^2\gt(k+1)^2\).")+
    A(r"2k^2-(k+1)^2&=k^2-2k-1",
      r"&=(k-1)^2-2",
      r"&\ge4^2-2&&\text{$k\ge5$}",
      r"&\gt0")+
    P(r"So \(2^{k+1}\gt2k^2\gt(k+1)^2\), which is the statement for \(n=k+1\). By induction \(2^n\gt n^2\) for all integers \(n\ge5\). \(\blacksquare\)")),
 dict(id="d3q7",sec="2E",kind="proof",tech="TF",q=r"A sequence has \(a_1=1\) and \(a_{n+1}=2a_n+1\). Prove that \(a_n=2^n-1\) for all \(n\in\mathbb N\).",
  chk=[("2*(2**k-1)+1","2**(k+1)-1")],
  s=P(r"Base case: \(a_1=1=2^1-1\). True.")+
    P(r"Assume \(a_k=2^k-1\). Then")+
    A(r"a_{k+1}&=2a_k+1&&\text{assumption}",
      r"&=2(2^k-1)+1",
      r"&=2^{k+1}-1")+
    P(r"By induction \(a_n=2^n-1\) for all \(n\in\mathbb N\). \(\blacksquare\)")),
 dict(id="d3q8",sec="2E",kind="proof",tech="TF",q=r"Prove Bernoulli's inequality: for \(x\gt-1\), \((1+x)^n\ge1+nx\) for all \(n\in\mathbb N\).",
  chk=[("expand((1+k*x)*(1+x)-(1+(k+1)*x))","k*x**2")],
  s=P(r"Base case \(n=1\): \(1+x\ge1+x\). True.")+
    P(r"Assume \((1+x)^k\ge1+kx\). Since \(1+x\gt0\), multiplying keeps the inequality:")+
    A(r"(1+x)^{k+1}&\ge(1+kx)(1+x)&&\text{assumption}",
      r"&=1+(k+1)x+kx^2",
      r"&\ge1+(k+1)x&&kx^2\ge0")+
    P(r"By induction the inequality holds for all \(n\in\mathbb N\). \(\blacksquare\)")),
])

# ---------------- Lesson 4: Chapter 2 review ----------------
W[4] = dict(
summary=r"""<p>Checklist: write a contrapositive and a negation with quantifiers; set up a contradiction proof; prove an inequality from a square; split a term to telescope; write an induction proof with a clear base case, assumption and conclusion. Do it all without a calculator, timing yourself.</p>""",
examples=[],
qs=[
 dict(id="d4q1",sec="2B",kind="mc",tech="TF",q=r"The negation of \(\forall x\in\mathbb R,\ \exists y\in\mathbb R,\ y\gt x\) is",
  opts=[r"\(\forall x\in\mathbb R,\ \exists y\in\mathbb R,\ y\le x\)",r"\(\exists x\in\mathbb R,\ \forall y\in\mathbb R,\ y\le x\)",r"\(\exists x\in\mathbb R,\ \exists y\in\mathbb R,\ y\le x\)",r"\(\forall x\in\mathbb R,\ \forall y\in\mathbb R,\ y\lt x\)",r"\(\exists x\in\mathbb R,\ \forall y\in\mathbb R,\ y\lt x\)"],
  nochk=True,
  s=P(r"Negate one piece at a time, from left to right.")+
    A(r"\forall x&\ \text{becomes}\ \exists x",
      r"\exists y&\ \text{becomes}\ \forall y",
      r"y\gt x&\ \text{becomes}\ y\le x")+
    P(r"The negation is \(\exists x\in\mathbb R,\ \forall y\in\mathbb R,\ y\le x\).")+
    P(r"\(\boxed{\text{B}}\)")),
 dict(id="d4q2",sec="2D",kind="mc",tech="TF",q=r"\(\displaystyle\sum_{k=1}^{20}\frac{1}{k(k+2)}\) is equal to",
  opts=[r"\(\dfrac{20}{21}\)",r"\(\dfrac{325}{462}\)",r"\(\dfrac{10}{21}\)",r"\(\dfrac34\)",r"\(\dfrac{43}{462}\)"],
  chk=[("summation(1/(k*(k+2)),(k,1,20))","Rational(325,462)")],
  s=A(r"\frac{1}{k(k+2)}&=\frac12\left(\frac1k-\frac1{k+2}\right)",
      r"\sum&=\frac12\left(1+\frac12-\frac1{21}-\frac1{22}\right)&&\text{two terms survive at each end}",
      r"&=\frac12\cdot\frac{693-22-21}{462}",
      r"&=\frac{325}{462}")+
    P(r"\(\boxed{\text{B}}\)")),
 dict(id="d4q3",sec="2B",kind="mc",tech="TF",q=r"Which value of \(n\) is a counterexample to the claim that \(n^2+n+11\) is prime for every natural number \(n\)?",
  opts=[r"\(1\)",r"\(2\)",r"\(4\)",r"\(5\)",r"\(10\)"],
  chk=[("10**2+10+11","11**2"),("[isprime(j**2+j+11) for j in (1,2,4,5)]","[True,True,True,True]")],
  s=P(r"Test the options.")+
    A(r"n=1:\ 1+1+11&=13&&\text{prime}",
      r"n=2:\ 4+2+11&=17&&\text{prime}",
      r"n=4:\ 16+4+11&=31&&\text{prime}",
      r"n=5:\ 25+5+11&=41&&\text{prime}",
      r"n=10:\ 100+10+11&=121",
      r"&=11^2&&\text{not prime}")+
    P(r"\(\boxed{\text{E}}\)")),
 dict(id="d4q4",sec="2A",kind="mc",tech="TF",q=r"The contrapositive of \"if \(x^2\gt4\) then \(x\gt2\)\" is",
  opts=[r"if \(x\gt2\) then \(x^2\gt4\)",r"if \(x^2\le4\) then \(x\le2\)",r"if \(x\le2\) then \(x^2\le4\)",r"if \(x\lt2\) then \(x^2\lt4\)",r"if \(x^2\gt4\) then \(x\le2\)"],
  nochk=True,
  s=P(r"""The contrapositive of "if \(P\) then \(Q\)" is "if not \(Q\) then not \(P\)".""")+
    A(r"P:&\ x^2\gt4\quad\text{so not }P\text{ is }x^2\le4",
      r"Q:&\ x\gt2\quad\text{so not }Q\text{ is }x\le2")+
    P(r"""The contrapositive is "if \(x\le2\) then \(x^2\le4\)". (Both statements are false: try \(x=-3\).)""")+
    P(r"\(\boxed{\text{C}}\)")),
 dict(id="d4q5",sec="2E",kind="mc",tech="TF",q=r"In an induction proof that \(5^n-1\) is divisible by \(4\), the most useful way to write \(5^{k+1}-1\) is",
  opts=[r"\(5(5^k-1)+4\)",r"\(5^k\cdot5-1\)",r"\(4\cdot5^k-1\)",r"\((5^k-1)+5\)",r"\(5^{k}(5-1)\)"],
  chk=[("expand(5*(5**k-1)+4)","5**(k+1)-1")],
  s=P(r"Write \(5^{k+1}-1\) so that the assumed multiple of \(4\), \(5^k-1\), appears.")+
    A(r"5^{k+1}-1&=5\cdot5^k-1",
      r"&=5(5^k-1)+5-1",
      r"&=5(5^k-1)+4")+
    P(r"Both terms are multiples of \(4\), so the step works. The other forms either aren't equal to \(5^{k+1}-1\) or don't contain \(5^k-1\).")+
    P(r"\(\boxed{\text{A}}\)")),
 dict(id="d4q6",sec="2C",kind="mc",tech="TF",q=r"For \(x\gt0\), the minimum value of \(x+\dfrac9x\) is",
  opts=[r"\(3\)",r"\(6\)",r"\(9\)",r"\(10\)",r"\(2\)"],
  chk=[("minimum(x+9/x,x,Interval.open(0,oo))","6")],
  s=A(r"x+\frac9x&\ge2\sqrt{x\cdot\frac9x}=6&&\text{AM-GM, equality at }x=3")+
    P(r"\(\boxed{\text{B}}\)")),
 dict(id="d4q7",sec="2A",kind="proof",tech="TF",q=r"Prove that \(n^3-n\) is divisible by \(6\) for every integer \(n\).",
  chk=[("factor(n**3-n)","(n-1)*n*(n+1)")],
  s=A(r"n^3-n&=n(n^2-1)",
      r"&=(n-1)n(n+1)")+
    P(r"These are three consecutive integers. At least one is even and exactly one is a multiple of \(3\), so the product is divisible by \(2\times3=6\). \(\blacksquare\)")),
 dict(id="d4q8",sec="2E",kind="ext",tech="TF",min=12,q=r"Factorials.",
  parts=[r"Show that \(k\cdot k!=(k+1)!-k!\).", r"Hence find \(\displaystyle\sum_{k=1}^{n}k\cdot k!\) in simplest form.", r"Prove your answer to part b by mathematical induction."],
  chk=[("factorial(k+1)-factorial(k)-k*factorial(k)","0"),("summation(k*factorial(k),(k,1,n))","factorial(n+1)-1")],
  s=P(r"<b>a.</b>")+
    A(r"(k+1)!-k!&=(k+1)k!-k!",
      r"&=k\cdot k!")+
    P(r"<b>b.</b>")+
    A(r"\sum_{k=1}^{n}k\cdot k!&=(2!-1!)+(3!-2!)+\dots+((n+1)!-n!)",
      r"&=\boxed{(n+1)!-1}")+
    P(r"<b>c.</b>")+
    P(r"Base case \(n=1\): \(1\cdot1!=1=2!-1\). Assume \(\sum_{k=1}^{m}k\cdot k!=(m+1)!-1\). Then")+
    A(r"\sum_{k=1}^{m+1}k\cdot k!&=(m+1)!-1+(m+1)(m+1)!",
      r"&=(m+1)!(1+m+1)-1",
      r"&=(m+2)!-1")+
    P(r"so the formula holds for \(m+1\). By induction it holds for all \(n\in\mathbb N\). \(\blacksquare\)")),
 dict(id="d4q9",sec="2C",kind="ext",tech="TF",min=12,q=r"Let \(a\), \(b\) and \(c\) be positive real numbers.",
  parts=[r"Prove that \(a+b\ge2\sqrt{ab}\).", r"Hence prove that \((a+b)(b+c)(c+a)\ge8abc\).", r"When does equality hold in part b?"],
  chk=[("expand((a+b)*(b+c)*(c+a)-8*a*b*c-(a*(b-c)**2+b*(c-a)**2+c*(a-b)**2))","0")],
  s=P(r"<b>a.</b>")+
    A(r"(\sqrt a-\sqrt b)^2&\ge0&&\text{a square is never negative}",
      r"a-2\sqrt{ab}+b&\ge0&&\text{expand}",
      r"a+b&\ge2\sqrt{ab}")+
    P(r"as required. \(\blacksquare\)")+
    P(r"<b>b.</b>")+
    P(r"Apply part a to each pair of numbers.")+
    A(r"a+b&\ge2\sqrt{ab}",
      r"b+c&\ge2\sqrt{bc}",
      r"c+a&\ge2\sqrt{ca}")+
    P(r"All the sides are positive, so the inequalities can be multiplied.")+
    A(r"(a+b)(b+c)(c+a)&\ge8\sqrt{ab}\sqrt{bc}\sqrt{ca}",
      r"&=8\sqrt{a^2b^2c^2}",
      r"&=8abc&&\text{$a,b,c\gt0$}")+
    P(r"as required. \(\blacksquare\)")+
    P(r"<b>c.</b>")+
    P(r"Each inequality in part b must be an equality. In part a, equality needs \(\sqrt a=\sqrt b\), so \(a=b\). In the same way \(b=c\) and \(c=a\).")+
    P(r"\(\boxed{a=b=c}\)")),
 dict(id="d4q10",sec="2A",kind="ext",tech="TF",min=12,q=r"Irrational sums.",
  parts=[r"Prove that \(\sqrt6\) is irrational.", r"Hence prove that \(\sqrt2+\sqrt3\) is irrational."],
  chk=[("expand((sqrt(2)+sqrt(3))**2)","5+2*sqrt(6)")],
  s=P(r"<b>a.</b>")+
    P(r"Suppose \(\sqrt6\) is rational, so \(\sqrt6=\frac pq\) where \(p\) and \(q\) are integers with no common factor.")+
    A(r"p^2&=6q^2&&\text{square both sides}")+
    P(r"So \(p^2\) is even, which means \(p\) is even. Let \(p=2s\).")+
    A(r"4s^2&=6q^2",
      r"2s^2&=3q^2")+
    P(r"So \(3q^2\) is even, which means \(q^2\) is even and \(q\) is even.")+
    P(r"Then \(p\) and \(q\) share the factor \(2\), a contradiction. So \(\sqrt6\) is irrational. \(\blacksquare\)")+
    P(r"<b>b.</b>")+
    P(r"Suppose \(\sqrt2+\sqrt3=r\), where \(r\) is rational.")+
    A(r"(\sqrt2+\sqrt3)^2&=r^2&&\text{square both sides}",
      r"5+2\sqrt6&=r^2",
      r"\sqrt6&=\frac{r^2-5}{2}")+
    P(r"The right side is rational because \(r\) is rational, but \(\sqrt6\) is irrational by part a. This is a contradiction, so \(\sqrt2+\sqrt3\) is irrational. \(\blacksquare\)")),
])

# ---------------- Lesson 5: Reciprocal, compound angle and inverse circular functions ----------------
W[5] = dict(
summary=r"""
<ul>
<li><b>Reciprocal functions</b> (3A): \(\sec x=\dfrac1{\cos x}\), \(\operatorname{cosec}x=\dfrac1{\sin x}\), \(\cot x=\dfrac{\cos x}{\sin x}\). From \(\sin^2x+\cos^2x=1\): \(1+\tan^2x=\sec^2x\) and \(1+\cot^2x=\operatorname{cosec}^2x\). Asymptotes sit where the denominator is zero.</li>
<li><b>Compound angles</b> (3B): \(\sin(x\pm y)=\sin x\cos y\pm\cos x\sin y\); \(\cos(x\pm y)=\cos x\cos y\mp\sin x\sin y\); \(\tan(x\pm y)=\dfrac{\tan x\pm\tan y}{1\mp\tan x\tan y}\).</li>
<li><b>Double angles</b> (3B): \(\sin2x=2\sin x\cos x\); \(\cos2x=\cos^2x-\sin^2x=2\cos^2x-1=1-2\sin^2x\); \(\tan2x=\dfrac{2\tan x}{1-\tan^2x}\).</li>
<li><b>Inverse functions</b> (3C): \(\sin^{-1}:[-1,1]\to\left[-\frac\pi2,\frac\pi2\right]\), \(\cos^{-1}:[-1,1]\to[0,\pi]\), \(\tan^{-1}:\mathbb R\to\left(-\frac\pi2,\frac\pi2\right)\). For \(y=a\sin^{-1}(bx+c)+d\), solve \(-1\le bx+c\le1\) for the domain. To simplify \(\cos(\sin^{-1}x)\), draw a right triangle.</li>
</ul>""",
examples=[
 dict(q=r"Find the exact value of \(\sin\dfrac{\pi}{12}\).",
      s=A(r"\sin\frac{\pi}{12}&=\sin\left(\frac\pi3-\frac\pi4\right)",r"&=\frac{\sqrt3}{2}\cdot\frac{\sqrt2}{2}-\frac12\cdot\frac{\sqrt2}{2}",r"&=\boxed{\frac{\sqrt6-\sqrt2}{4}}")),
 dict(q=r"State the implied domain and the range of \(f(x)=2\cos^{-1}(3x-1)\).",
      s=A(r"-1\le3x-1&\le1\Rightarrow0\le x\le\frac23",r"0\le\cos^{-1}(\cdot)&\le\pi\Rightarrow0\le f(x)\le2\pi",r"&\boxed{\text{domain }\left[0,\tfrac23\right],\ \text{range }[0,2\pi]}")),
],
qs=[
 dict(id="d5q1",sec="3A",kind="drill",tech="TF",q=r"Find the exact value of each.",
  parts=[r"\(\sec\dfrac{\pi}{3}\)", r"\(\operatorname{cosec}\dfrac{5\pi}{4}\)", r"\(\cot\left(-\dfrac{\pi}{6}\right)\)"],
  chk=[("1/cos(pi/3)","2"),("1/sin(5*pi/4)","-sqrt(2)"),("cos(-pi/6)/sin(-pi/6)","-sqrt(3)")],
  s=P(r"<b>a.</b>")+
    A(r"\sec\frac\pi3&=\frac{1}{\cos\frac\pi3}",
      r"&=\frac{1}{\frac12}",
      r"&=\boxed{2}")+
    P(r"<b>b.</b>")+
    A(r"\sin\frac{5\pi}{4}&=-\frac{\sqrt2}{2}",
      r"\operatorname{cosec}\frac{5\pi}{4}&=-\frac{2}{\sqrt2}",
      r"&=\boxed{-\sqrt2}")+
    P(r"<b>c.</b>")+
    A(r"\cot\left(-\frac\pi6\right)&=\frac{\cos(-\frac\pi6)}{\sin(-\frac\pi6)}",
      r"&=\frac{\frac{\sqrt3}{2}}{-\frac12}",
      r"&=\boxed{-\sqrt3}")),
 dict(id="d5q2",sec="3A",kind="worded",tech="TF",q=r"Given \(\sec x=-\dfrac53\) and \(\dfrac\pi2\lt x\lt\pi\), find the exact values of \(\tan x\) and \(\operatorname{cosec}x\).",
  chk=[("-sqrt(Rational(25,9)-1)","-Rational(4,3)"),("1/sqrt(1-Rational(9,25))","Rational(5,4)")],
  s=A(r"\tan^2x&=\sec^2x-1",
      r"&=\frac{25}{9}-1",
      r"&=\frac{16}{9}",
      r"\tan x&=-\frac43&&\text{second quadrant: }\tan x\lt0",
      r"\cos x&=-\frac35",
      r"\sin x&=\sqrt{1-\tfrac{9}{25}}=\frac45&&\sin x\gt0",
      r"&\boxed{\tan x=-\tfrac43,\ \operatorname{cosec}x=\tfrac54}")),
 dict(id="d5q3",sec="3A",kind="proof",tech="TF",q=r"Prove that \(\dfrac{\sec x-\cos x}{\tan x}=\sin x\) wherever both sides are defined.",
  chk=[("simplify((1/cos(x)-cos(x))/tan(x)-sin(x))","0")],
  s=A(r"\frac{\sec x-\cos x}{\tan x}&=\frac{\frac{1-\cos^2x}{\cos x}}{\frac{\sin x}{\cos x}}",
      r"&=\frac{\sin^2x}{\cos x}\cdot\frac{\cos x}{\sin x}",
      r"&=\sin x")+
    P(r"\(\blacksquare\)")),
 dict(id="d5q4",sec="3B",kind="drill",tech="TF",q=r"Use compound or double angle formulas to find the exact value of each.",
  parts=[r"\(\cos75^\circ\)", r"\(\tan\dfrac{\pi}{12}\)", r"\(2\sin\dfrac{\pi}{8}\cos\dfrac{\pi}{8}\)"],
  chk=[("cos(5*pi/12)","(sqrt(6)-sqrt(2))/4"),("tan(pi/12)","2-sqrt(3)"),("2*sin(pi/8)*cos(pi/8)","sqrt(2)/2")],
  s=P(r"<b>a.</b>")+
    A(r"\cos(45^\circ+30^\circ)&=\frac{\sqrt2}{2}\cdot\frac{\sqrt3}{2}-\frac{\sqrt2}{2}\cdot\frac12",
      r"&=\boxed{\frac{\sqrt6-\sqrt2}{4}}")+
    P(r"<b>b.</b>")+
    A(r"\tan\left(\frac\pi3-\frac\pi4\right)&=\frac{\sqrt3-1}{1+\sqrt3}",
      r"&=\frac{(\sqrt3-1)^2}{3-1}",
      r"&=\frac{4-2\sqrt3}{2}",
      r"&=\boxed{2-\sqrt3}")+
    P(r"<b>c.</b>")+
    A(r"2\sin\frac\pi8\cos\frac\pi8&=\sin\frac\pi4",
      r"&=\boxed{\frac{\sqrt2}{2}}")),
 dict(id="d5q5",sec="3B",kind="worded",tech="TF",q=r"\(\sin A=\dfrac35\) with \(A\) acute, and \(\cos B=-\dfrac{5}{13}\) with \(B\) obtuse. Find the exact values of \(\sin(A+B)\) and \(\cos(A-B)\).",
  chk=[("Rational(3,5)*Rational(-5,13)+Rational(4,5)*Rational(12,13)","Rational(33,65)"),("Rational(4,5)*Rational(-5,13)+Rational(3,5)*Rational(12,13)","Rational(16,65)")],
  s=A(r"\cos A&=\sqrt{1-\tfrac9{25}}&&\text{$A$ is acute, so cosine is positive}",
      r"&=\frac45",
      r"\sin B&=\sqrt{1-\tfrac{25}{169}}&&\text{$B$ is obtuse, so sine is positive}",
      r"&=\frac{12}{13}",
      r"\sin(A+B)&=\sin A\cos B+\cos A\sin B&&\text{compound angle}",
      r"&=\frac35\cdot\left(-\frac5{13}\right)+\frac45\cdot\frac{12}{13}",
      r"&=\frac{-15+48}{65}",
      r"&=\frac{33}{65}",
      r"\cos(A-B)&=\cos A\cos B+\sin A\sin B&&\text{compound angle}",
      r"&=\frac45\cdot\left(-\frac5{13}\right)+\frac35\cdot\frac{12}{13}",
      r"&=\frac{-20+36}{65}",
      r"&=\frac{16}{65}",
      r"&\boxed{\sin(A+B)=\tfrac{33}{65},\ \cos(A-B)=\tfrac{16}{65}}")),
 dict(id="d5q6",sec="3B",kind="worded",tech="TF",q=r"\(\tan\theta=\dfrac12\) with \(\theta\) acute. Find the exact values of \(\tan2\theta\), \(\sin2\theta\) and \(\cos2\theta\).",
  chk=[("expand_trig(tan(2*atan(Rational(1,2))))","Rational(4,3)"),("expand_trig(sin(2*atan(Rational(1,2))))","Rational(4,5)"),("expand_trig(cos(2*atan(Rational(1,2))))","Rational(3,5)")],
  s=A(r"\tan2\theta&=\frac{2\cdot\frac12}{1-\frac14}",
      r"&=\frac43",
      r"\sin\theta&=\frac{1}{\sqrt5},\ \cos\theta=\frac{2}{\sqrt5}&&\text{right triangle with sides }1,2,\sqrt5",
      r"\sin2\theta&=2\cdot\frac{1}{\sqrt5}\cdot\frac{2}{\sqrt5}",
      r"&=\frac45",
      r"\cos2\theta&=\frac45-\frac15=\frac35",
      r"&\boxed{\tfrac43,\ \tfrac45,\ \tfrac35}")),
 dict(id="d5q7",sec="3C",kind="drill",tech="TF",q=r"Find the exact value of each.",
  parts=[r"\(\sin^{-1}\left(-\dfrac12\right)\)", r"\(\cos^{-1}\left(-\dfrac{\sqrt3}{2}\right)\)", r"\(\cos\left(\sin^{-1}\dfrac35\right)\)"],
  chk=[("asin(-Rational(1,2))","-pi/6"),("acos(-sqrt(3)/2)","5*pi/6"),("cos(asin(Rational(3,5)))","Rational(4,5)")],
  s=P(r"<b>a.</b>")+
    A(r"\sin^{-1}\left(-\tfrac12\right)&=\boxed{-\tfrac\pi6}&&\text{range }\left[-\tfrac\pi2,\tfrac\pi2\right]")+
    P(r"<b>b.</b>")+
    A(r"\cos^{-1}\left(-\tfrac{\sqrt3}2\right)&=\pi-\frac\pi6&&\text{range }[0,\pi]",
      r"&=\boxed{\tfrac{5\pi}6}")+
    P(r"<b>c.</b>")+
    A(r"\theta=\sin^{-1}\tfrac35&\in\left[0,\tfrac\pi2\right],\ \sin\theta=\tfrac35",
      r"\cos\theta&=\sqrt{1-\tfrac9{25}}=\boxed{\tfrac45}")),
 dict(id="d5q8",sec="3C",kind="worded",tech="TF",q=r"Domains and ranges of inverse circular functions.",
  parts=[r"State the implied domain and range of \(f(x)=3\cos^{-1}(2x-1)\).", r"State the range of \(g(x)=2\tan^{-1}x+\pi\).", r"Find the rule of \(f^{-1}\)."],
  chk=[("3*acos(2*0-1)","3*pi"),("3*acos(2*1-1)","0"),("(cos(x/3)+1)/2","(cos(x/3)+1)/2")],
  s=P(r"<b>a.</b>")+
    P(r"The domain of \(\cos^{-1}\) is \([-1,1]\).")+
    A(r"-1&\le2x-1\le1",
      r"0&\le2x\le2",
      r"0&\le x\le1")+
    P(r"The range of \(\cos^{-1}\) is \([0,\pi]\).")+
    A(r"0&\le\cos^{-1}(2x-1)\le\pi",
      r"0&\le3\cos^{-1}(2x-1)\le3\pi")+
    P(r"\(\boxed{\text{domain }[0,1],\ \text{range }[0,3\pi]}\)")+
    P(r"<b>b.</b>")+
    A(r"-\frac\pi2&\lt\tan^{-1}x\lt\frac\pi2&&\text{range of $\tan^{-1}$}",
      r"-\pi&\lt2\tan^{-1}x\lt\pi",
      r"0&\lt2\tan^{-1}x+\pi\lt2\pi",
      r"&\boxed{(0,2\pi)}")+
    P(r"<b>c.</b>")+
    P(r"Let \(y=f^{-1}(x)\) and swap \(x\) and \(y\).")+
    A(r"x&=3\cos^{-1}(2y-1)",
      r"\cos^{-1}(2y-1)&=\frac x3",
      r"2y-1&=\cos\frac x3",
      r"f^{-1}(x)&=\boxed{\tfrac12\left(\cos\tfrac x3+1\right)},\ x\in[0,3\pi]&&\text{domain of $f^{-1}$ is the range of $f$}")),
 dict(id="d5q9",sec="3C",kind="worded",tech="TF",q=r"Show that \(\sin(\cos^{-1}x)=\sqrt{1-x^2}\) for \(x\in[-1,1]\), and hence find \(\sin\left(\cos^{-1}\dfrac13\right)\).",
  chk=[("sin(acos(Rational(1,3)))","2*sqrt(2)/3")],
  s=P(r"Let \(\theta=\cos^{-1}x\), so \(\cos\theta=x\) and \(\theta\in[0,\pi]\).")+
    A(r"\sin^2\theta&=1-\cos^2\theta",
      r"&=1-x^2",
      r"\sin\theta&=\sqrt{1-x^2}&&\text{positive root, as $\sin\theta\ge0$ on $[0,\pi]$}")+
    P(r"So \(\sin(\cos^{-1}x)=\sqrt{1-x^2}\), as required.")+
    A(r"\sin\left(\cos^{-1}\tfrac13\right)&=\sqrt{1-\tfrac19}&&\text{$x=\tfrac13$}",
      r"&=\sqrt{\tfrac89}",
      r"&=\boxed{\frac{2\sqrt2}{3}}")),
])

# ---------------- Lesson 6: Circular equations, sums and products ----------------
W[6] = dict(
summary=r"""
<ul>
<li><b>Equations</b> (3D): get to \(\sin(\cdot)=k\), \(\cos(\cdot)=k\) or \(\tan(\cdot)=k\), find the basic angle, then list every solution in the domain. For \(\sin(nx)\) widen the domain first: \(x\in[0,2\pi]\) means \(nx\in[0,2n\pi]\).</li>
<li>Quadratics in \(\sin x\) or \(\cos x\): use an identity (\(\cos2x=1-2\sin^2x\), \(\sin^2x=1-\cos^2x\)) so only one function remains, then factorise. Never divide by \(\cos x\): factor it out, or you lose solutions.</li>
<li><b>General solutions</b>: \(\sin x=k\Rightarrow x=\sin^{-1}k+2n\pi\) or \(\pi-\sin^{-1}k+2n\pi\); \(\cos x=k\Rightarrow x=\pm\cos^{-1}k+2n\pi\); \(\tan x=k\Rightarrow x=\tan^{-1}k+n\pi\), \(n\in\mathbb Z\).</li>
<li><b>\(a\cos x+b\sin x\)</b>: write it as \(R\cos(x-\alpha)\) with \(R=\sqrt{a^2+b^2}\), \(\cos\alpha=\frac aR\), \(\sin\alpha=\frac bR\).</li>
<li><b>Sums and products</b> (3E): \(\sin A+\sin B=2\sin\frac{A+B}2\cos\frac{A-B}2\); \(\sin A-\sin B=2\cos\frac{A+B}2\sin\frac{A-B}2\); \(\cos A+\cos B=2\cos\frac{A+B}2\cos\frac{A-B}2\); \(\cos A-\cos B=-2\sin\frac{A+B}2\sin\frac{A-B}2\). Read backwards they turn products into sums.</li>
</ul>""",
examples=[
 dict(q=r"Solve \(\sin2x=\cos x\) for \(x\in[0,2\pi]\).",
      s=A(r"2\sin x\cos x-\cos x&=0",r"\cos x(2\sin x-1)&=0&&\text{factor, don't divide}",r"\cos x=0:&\ x=\tfrac\pi2,\tfrac{3\pi}2",r"\sin x=\tfrac12:&\ x=\tfrac\pi6,\tfrac{5\pi}6",r"&\boxed{x=\tfrac\pi6,\tfrac\pi2,\tfrac{5\pi}6,\tfrac{3\pi}2}")),
 dict(q=r"Write \(\cos5x+\cos x\) as a product.",
      s=A(r"\cos5x+\cos x&=2\cos\frac{5x+x}{2}\cos\frac{5x-x}{2}",r"&=\boxed{2\cos3x\cos2x}")),
],
qs=[
 dict(id="d6q1",sec="3D",kind="drill",tech="TF",q=r"Solve for \(x\in[0,2\pi]\).",
  parts=[r"\(2\cos2x=1\)", r"\(\tan\left(x-\dfrac\pi4\right)=\sqrt3\)"],
  chk=[("list(solveset(2*cos(2*m)-1,m,Interval(0,2*pi)))","[pi/6,5*pi/6,7*pi/6,11*pi/6]"),("list(solveset(tan(m-pi/4)-sqrt(3),m,Interval(0,2*pi)))","[7*pi/12,19*pi/12]")],
  s=P(r"<b>a.</b>")+
    A(r"\cos2x&=\tfrac12,\quad2x\in[0,4\pi]",
      r"2x&=\tfrac\pi3,\tfrac{5\pi}3,\tfrac{7\pi}3,\tfrac{11\pi}3",
      r"x&=\boxed{\tfrac\pi6,\tfrac{5\pi}6,\tfrac{7\pi}6,\tfrac{11\pi}6}")+
    P(r"<b>b.</b>")+
    A(r"x-\tfrac\pi4&\in\left[-\tfrac\pi4,\tfrac{7\pi}4\right]",
      r"x-\tfrac\pi4&=\tfrac\pi3,\ \tfrac{4\pi}3",
      r"x&=\boxed{\tfrac{7\pi}{12},\ \tfrac{19\pi}{12}}")),
 dict(id="d6q2",sec="3D",kind="worded",tech="TF",q=r"Solve \(2\sin^2x-\sin x-1=0\) for \(x\in[0,2\pi]\).",
  chk=[("[2*sin(v)**2-sin(v)-1 for v in (pi/2,7*pi/6,11*pi/6)]","[0,0,0]"),("solve(2*m**2-m-1,m)","[-Rational(1,2),1]")],
  s=P(r"Treat it as a quadratic in \(\sin x\).")+
    A(r"(2\sin x+1)(\sin x-1)&=0&&\text{factorise}",
      r"\sin x&=-\tfrac12\ \text{or}\ \sin x=1",
      r"\sin x=1:\ x&=\tfrac\pi2",
      r"\sin x=-\tfrac12:\ x&=\pi+\tfrac\pi6,\ 2\pi-\tfrac\pi6&&\text{third and fourth quadrants}",
      r"x&=\tfrac{7\pi}6,\ \tfrac{11\pi}6",
      r"&\boxed{x=\tfrac\pi2,\ \tfrac{7\pi}6,\ \tfrac{11\pi}6}")),
 dict(id="d6q3",sec="3D",kind="worded",tech="TF",q=r"Solve \(\cos2x=\cos x\) for \(x\in[0,2\pi]\).",
  chk=[("list(solveset(cos(2*m)-cos(m),m,Interval(0,2*pi)))","[0,2*pi/3,4*pi/3,2*pi]")],
  s=A(r"2\cos^2x-1&=\cos x&&\text{double angle}",
      r"2\cos^2x-\cos x-1&=0",
      r"(2\cos x+1)(\cos x-1)&=0",
      r"\cos x&=-\tfrac12\ \text{or}\ \cos x=1",
      r"\cos x=1:\ x&=0,\ 2\pi",
      r"\cos x=-\tfrac12:\ x&=\tfrac{2\pi}3,\ \tfrac{4\pi}3&&\text{second and third quadrants}",
      r"&\boxed{x=0,\ \tfrac{2\pi}3,\ \tfrac{4\pi}3,\ 2\pi}")),
 dict(id="d6q4",sec="3D",kind="worded",tech="TF",q=r"Write \(\sqrt3\sin x+\cos x\) in the form \(R\sin(x+\alpha)\), then solve \(\sqrt3\sin x+\cos x=1\) for \(x\in[0,2\pi]\).",
  chk=[("expand_trig(2*sin(x+pi/6))-(sqrt(3)*sin(x)+cos(x))","0"),("list(solveset(sqrt(3)*sin(m)+cos(m)-1,m,Interval(0,2*pi)))","[0,2*pi/3,2*pi]")],
  s=A(r"R\sin(x+\alpha)&=R\cos\alpha\sin x+R\sin\alpha\cos x&&\text{expand}")+
    P(r"Match the coefficients of \(\sin x\) and \(\cos x\).")+
    A(r"R\cos\alpha&=\sqrt3",
      r"R\sin\alpha&=1",
      r"R^2&=(\sqrt3)^2+1^2&&\text{square and add}",
      r"R&=2",
      r"\tan\alpha&=\frac1{\sqrt3}&&\text{divide}",
      r"\alpha&=\frac\pi6&&\text{first quadrant: both are positive}")+
    P(r"Now solve the equation.")+
    A(r"2\sin\left(x+\tfrac\pi6\right)&=1",
      r"\sin\left(x+\tfrac\pi6\right)&=\tfrac12")+
    P(r"For \(x\in[0,2\pi]\), \(x+\frac\pi6\in\left[\frac\pi6,\frac{13\pi}6\right]\).")+
    A(r"x+\tfrac\pi6&=\tfrac\pi6,\ \tfrac{5\pi}6,\ \tfrac{13\pi}6")+
    P(r"\(\boxed{2\sin\left(x+\tfrac\pi6\right);\ \ x=0,\ \tfrac{2\pi}3,\ 2\pi}\)")),
 dict(id="d6q5",sec="3D",kind="worded",tech="TF",q=r"Find the general solution of \(\sin3x=\dfrac{\sqrt3}{2}\), and hence the solutions in \([0,\pi]\).",
  chk=[("list(solveset(sin(3*m)-sqrt(3)/2,m,Interval(0,pi)))","[pi/9,2*pi/9,7*pi/9,8*pi/9]")],
  s=A(r"3x&=\tfrac\pi3+2n\pi\ \text{or}\ \tfrac{2\pi}3+2n\pi,\quad n\in\mathbb Z",
      r"x&=\tfrac\pi9+\tfrac{2n\pi}3\ \text{or}\ \tfrac{2\pi}9+\tfrac{2n\pi}3",
      r"n=0,1:&\ x=\tfrac\pi9,\tfrac{2\pi}9,\tfrac{7\pi}9,\tfrac{8\pi}9")+
    P(r"\(\boxed{x=\tfrac\pi9+\tfrac{2n\pi}3\text{ or }\tfrac{2\pi}9+\tfrac{2n\pi}3;\ \ \tfrac\pi9,\tfrac{2\pi}9,\tfrac{7\pi}9,\tfrac{8\pi}9}\)")),
 dict(id="d6q6",sec="3E",kind="drill",tech="TF",q=r"Express as a product or as a sum, as appropriate.",
  parts=[r"\(\sin5x+\sin3x\)", r"\(\cos3x-\cos x\)", r"\(2\cos3x\cos x\)"],
  chk=[("expand(expand_trig(sin(5*x)+sin(3*x)-2*sin(4*x)*cos(x)))","0"),("expand(expand_trig(cos(3*x)-cos(x)+2*sin(2*x)*sin(x)))","0"),("expand(expand_trig(2*cos(3*x)*cos(x)-cos(4*x)-cos(2*x)))","0")],
  s=P(r"<b>a.</b>")+
    A(r"\sin A+\sin B&=2\sin\tfrac{A+B}2\cos\tfrac{A-B}2&&\text{sum to product}",
      r"\sin5x+\sin3x&=2\sin\tfrac{5x+3x}2\cos\tfrac{5x-3x}2",
      r"&=\boxed{2\sin4x\cos x}")+
    P(r"<b>b.</b>")+
    A(r"\cos A-\cos B&=-2\sin\tfrac{A+B}2\sin\tfrac{A-B}2&&\text{sum to product}",
      r"\cos3x-\cos x&=-2\sin\tfrac{3x+x}2\sin\tfrac{3x-x}2",
      r"&=\boxed{-2\sin2x\sin x}")+
    P(r"<b>c.</b>")+
    A(r"2\cos A\cos B&=\cos(A+B)+\cos(A-B)&&\text{product to sum}",
      r"2\cos3x\cos x&=\cos(3x+x)+\cos(3x-x)",
      r"&=\boxed{\cos4x+\cos2x}")),
 dict(id="d6q7",sec="3E",kind="worded",tech="TF",q=r"Solve \(\sin3x+\sin x=0\) for \(x\in[0,\pi]\).",
  chk=[("list(solveset(sin(3*m)+sin(m),m,Interval(0,pi)))","[0,pi/2,pi]")],
  s=A(r"2\sin\tfrac{3x+x}2\cos\tfrac{3x-x}2&=0&&\text{sum to product}",
      r"2\sin2x\cos x&=0")+
    P(r"So \(\sin2x=0\) or \(\cos x=0\), with \(2x\in[0,2\pi]\).")+
    A(r"\sin2x&=0",
      r"2x&=0,\ \pi,\ 2\pi",
      r"x&=0,\ \tfrac\pi2,\ \pi",
      r"\cos x&=0",
      r"x&=\tfrac\pi2",
      r"&\boxed{x=0,\ \tfrac\pi2,\ \pi}")),
 dict(id="d6q8",sec="3E",kind="proof",tech="TF",q=r"Prove that \(\dfrac{\sin3x+\sin x}{\cos3x+\cos x}=\tan2x\) wherever both sides are defined.",
  chk=[("expand(expand_trig((sin(3*x)+sin(x))*cos(2*x)-(cos(3*x)+cos(x))*sin(2*x)))","0")],
  s=A(r"\frac{\sin3x+\sin x}{\cos3x+\cos x}&=\frac{2\sin2x\cos x}{2\cos2x\cos x}",
      r"&=\frac{\sin2x}{\cos2x}",
      r"&=\tan2x")+
    P(r"\(\blacksquare\)")),
 dict(id="d6q9",sec="3D",kind="worded",tech="CAS",q=r"Find all solutions of \(\sin2x=0.3x\) for \(x\in[0,\pi]\), correct to three decimal places.",
  chk=[("nsolve(sin(2*m)-0.3*m,m,1.3)","1.361")],
  s=P(r"There's no exact method here, so use graphs and CAS.")+
    P(r"Graph \(y=\sin2x\) and \(y=0.3x\) on \([0,\pi]\). They meet at the origin and once more before \(x=\frac\pi2\). After that \(\sin2x\lt0\lt0.3x\) until \(x=\pi\), so there are no more solutions.")+
    P(r"\(\boxed{x=0\ \text{and}\ x\approx1.361}\)")+
    CAS("solve(sin(2x)=0.3x,x) | 0≤x≤π", "solve(sin(2x)=0.3x,x,0,π) (Radian mode)")),
])

# ---------------- Lesson 7: Chapter 3 review ----------------
W[7] = dict(
summary=r"""<p>Checklist: exact values of all six functions; the Pythagorean, compound and double angle identities; domains and ranges of \(\sin^{-1}\), \(\cos^{-1}\), \(\tan^{-1}\) after transformations; solving equations over a domain without losing solutions; \(a\cos x+b\sin x\) in \(R\)-form; sums and products. Technology-free except where marked.</p>""",
examples=[],
qs=[
 dict(id="d7q1",sec="3C",kind="mc",tech="TF",q=r"The range of \(y=2\sin^{-1}x+\dfrac\pi2\) is",
  opts=[r"\(\left[-\frac\pi2,\frac{3\pi}2\right]\)",r"\([0,\pi]\)",r"\(\left[-\pi,\pi\right]\)",r"\(\left[0,\frac{3\pi}{2}\right]\)",r"\([-1,1]\)"],
  chk=[("2*asin(-1)+pi/2","-pi/2"),("2*asin(1)+pi/2","3*pi/2")],
  s=A(r"-\frac\pi2&\le\sin^{-1}x\le\frac\pi2&&\text{range of $\sin^{-1}$}",
      r"-\pi&\le2\sin^{-1}x\le\pi",
      r"-\frac\pi2&\le2\sin^{-1}x+\frac\pi2\le\frac{3\pi}2")+
    P(r"\(\boxed{\text{A}}\)")),
 dict(id="d7q2",sec="3C",kind="mc",tech="TF",q=r"\(\sin\left(\cos^{-1}\left(-\dfrac35\right)\right)\) is equal to",
  opts=[r"\(-\frac45\)",r"\(\frac45\)",r"\(-\frac35\)",r"\(\frac35\)",r"\(\frac34\)"],
  chk=[("sin(acos(-Rational(3,5)))","Rational(4,5)")],
  s=P(r"Let \(\theta=\cos^{-1}\left(-\frac35\right)\), so \(\cos\theta=-\frac35\) and \(\theta\) is in the second quadrant.")+
    A(r"\sin\theta&=\sqrt{1-\cos^2\theta}&&\text{sine is positive there}",
      r"&=\sqrt{1-\frac9{25}}",
      r"&=\frac45")+
    P(r"\(\boxed{\text{B}}\)")),
 dict(id="d7q3",sec="3D",kind="mc",tech="TF",q=r"The number of solutions of \(\sin2x=\cos x\) for \(x\in[0,2\pi]\) is",
  opts=[r"\(2\)",r"\(3\)",r"\(4\)",r"\(5\)",r"\(6\)"],
  chk=[("len(solveset(sin(2*m)-cos(m),m,Interval(0,2*pi)))","4")],
  s=A(r"2\sin x\cos x&=\cos x&&\text{double angle}",
      r"\cos x(2\sin x-1)&=0",
      r"\cos x&=0",
      r"x&=\frac\pi2,\ \frac{3\pi}2",
      r"\sin x&=\frac12",
      r"x&=\frac\pi6,\ \frac{5\pi}6")+
    P(r"There are four solutions.")+
    P(r"\(\boxed{\text{C}}\)")),
 dict(id="d7q4",sec="3D",kind="mc",tech="TF",q=r"The maximum value of \(3\sin x+4\cos x\) is",
  opts=[r"\(3\)",r"\(4\)",r"\(5\)",r"\(7\)",r"\(12\)"],
  chk=[("maximum(3*sin(x)+4*cos(x),x,Interval(0,2*pi))","5")],
  s=P(r"Write the expression in the form \(R\sin(x+\alpha)\).")+
    A(r"R&=\sqrt{3^2+4^2}",
      r"&=5",
      r"3\sin x+4\cos x&=5\sin(x+\alpha)")+
    P(r"The greatest value of \(\sin(x+\alpha)\) is \(1\), so the maximum is \(5\).")+
    P(r"\(\boxed{\text{C}}\)")),
 dict(id="d7q5",sec="3C",kind="mc",tech="TF",q=r"The implied domain of \(f(x)=\cos^{-1}\left(\dfrac{2x}{3}\right)\) is",
  opts=[r"\([-1,1]\)",r"\(\left[-\frac23,\frac23\right]\)",r"\(\left[-\frac32,\frac32\right]\)",r"\([0,\pi]\)",r"\(\left[0,\frac32\right]\)"],
  chk=[("acos(2*Rational(3,2)/3)","0"),("acos(2*Rational(-3,2)/3)","pi")],
  s=A(r"-1&\le\frac{2x}3\le1&&\text{domain of $\cos^{-1}$}",
      r"-3&\le2x\le3",
      r"-\frac32&\le x\le\frac32")+
    P(r"\(\boxed{\text{C}}\)")),
 dict(id="d7q6",sec="3B",kind="mc",tech="TF",q=r"\(\tan\dfrac{\pi}{8}\) is equal to",
  opts=[r"\(\sqrt2+1\)",r"\(\sqrt2-1\)",r"\(\frac{\sqrt2}{2}\)",r"\(2-\sqrt3\)",r"\(1-\frac{\sqrt2}{2}\)"],
  chk=[("tan(pi/8)","sqrt(2)-1")],
  s=P(r"Let \(t=\tan\frac\pi8\) and use the double angle formula.")+
    A(r"\tan\frac\pi4&=\frac{2t}{1-t^2}",
      r"1&=\frac{2t}{1-t^2}",
      r"t^2+2t-1&=0",
      r"t&=\frac{-2\pm\sqrt8}2",
      r"&=-1\pm\sqrt2",
      r"t&=-1+\sqrt2&&\text{$\tan\frac\pi8\gt0$}")+
    P(r"\(\boxed{\text{B}}\)")),
 dict(id="d7q7",sec="3B",kind="worded",tech="TF",q=r"Given \(\cos x=\dfrac13\) with \(\dfrac{3\pi}{2}\lt x\lt2\pi\), find the exact values of \(\sin x\), \(\sin2x\) and \(\cos\dfrac x2\).",
  chk=[("-sqrt(1-Rational(1,9))","-2*sqrt(2)/3"),("2*(-2*sqrt(2)/3)*Rational(1,3)","-4*sqrt(2)/9"),("-sqrt((1+Rational(1,3))/2)","-sqrt(6)/3")],
  s=A(r"\sin^2x&=1-\cos^2x",
      r"&=\frac89",
      r"\sin x&=-\frac{2\sqrt2}{3}&&\text{fourth quadrant, sine negative}",
      r"\sin2x&=2\sin x\cos x&&\text{double angle}",
      r"&=2\left(-\frac{2\sqrt2}3\right)\left(\frac13\right)",
      r"&=-\frac{4\sqrt2}{9}",
      r"\cos x&=2\cos^2\tfrac x2-1&&\text{double angle}",
      r"\cos^2\tfrac x2&=\frac{1+\cos x}{2}",
      r"&=\frac23")+
    P(r"Since \(\frac{3\pi}2\lt x\lt2\pi\), \(\frac{3\pi}4\lt\frac x2\lt\pi\), so \(\cos\frac x2\) is negative.")+
    A(r"\cos\tfrac x2&=-\sqrt{\tfrac23}",
      r"&=-\frac{\sqrt6}3")+
    P(r"\(\boxed{\sin x=-\tfrac{2\sqrt2}3,\ \sin2x=-\tfrac{4\sqrt2}9,\ \cos\tfrac x2=-\tfrac{\sqrt6}{3}}\)")),
 dict(id="d7q8",sec="3D",kind="worded",tech="TF",q=r"Solve \(2\cos^2x+3\sin x=3\) for \(x\in[0,2\pi]\).",
  chk=[("list(solveset(2*cos(m)**2+3*sin(m)-3,m,Interval(0,2*pi)))","[pi/6,pi/2,5*pi/6]")],
  s=A(r"2(1-\sin^2x)+3\sin x&=3&&\text{$\cos^2x=1-\sin^2x$}",
      r"2\sin^2x-3\sin x+1&=0",
      r"(2\sin x-1)(\sin x-1)&=0",
      r"\sin x&=\tfrac12\ \text{or}\ \sin x=1",
      r"\sin x=\tfrac12:\ x&=\tfrac\pi6,\ \tfrac{5\pi}6",
      r"\sin x=1:\ x&=\tfrac\pi2",
      r"&\boxed{x=\tfrac\pi6,\ \tfrac\pi2,\ \tfrac{5\pi}6}")),
 dict(id="d7q9",sec="3C",kind="ext",tech="TF",min=15,q=r"Let \(f:\mathbb R\to\mathbb R,\ f(x)=3\tan^{-1}(2x)\).",
  parts=[r"State the range of \(f\).", r"Solve \(f(x)=\pi\).", r"Find the rule and domain of \(f^{-1}\).", r"Find \(f\left(\frac12\right)+f\left(-\frac12\right)\) and explain the result using a property of \(f\)."],
  chk=[("3*atan(2*sqrt(3)/2)","pi"),("tan(x/3)/2","tan(x/3)/2"),("3*atan(1)+3*atan(-1)","0")],
  s=P(r"<b>a.</b>")+
    A(r"-\tfrac\pi2&\lt\tan^{-1}(2x)\lt\tfrac\pi2&&\text{range of $\tan^{-1}$}",
      r"-\tfrac{3\pi}2&\lt3\tan^{-1}(2x)\lt\tfrac{3\pi}2",
      r"&\boxed{\left(-\tfrac{3\pi}2,\tfrac{3\pi}2\right)}")+
    P(r"<b>b.</b>")+
    A(r"3\tan^{-1}(2x)&=\pi",
      r"\tan^{-1}(2x)&=\frac\pi3",
      r"2x&=\tan\frac\pi3",
      r"2x&=\sqrt3",
      r"x&=\boxed{\tfrac{\sqrt3}2}")+
    P(r"<b>c.</b>")+
    P(r"Let \(y=f^{-1}(x)\) and swap \(x\) and \(y\).")+
    A(r"x&=3\tan^{-1}(2y)",
      r"\tan^{-1}(2y)&=\tfrac x3",
      r"2y&=\tan\tfrac x3",
      r"y&=\tfrac12\tan\tfrac x3")+
    P(r"The domain of \(f^{-1}\) is the range of \(f\).")+
    P(r"\(\boxed{f^{-1}(x)=\tfrac12\tan\tfrac x3,\ \ x\in\left(-\tfrac{3\pi}2,\tfrac{3\pi}2\right)}\)")+
    P(r"<b>d.</b>")+
    A(r"f\left(\tfrac12\right)+f\left(-\tfrac12\right)&=3\tan^{-1}(1)+3\tan^{-1}(-1)",
      r"&=3\cdot\tfrac\pi4+3\cdot\left(-\tfrac\pi4\right)",
      r"&=\boxed{0}")+
    P(r"\(f\) is an odd function: \(f(-x)=-f(x)\), so \(f(x)+f(-x)=0\) for every \(x\).")),
 dict(id="d7q10",sec="3D",kind="ext",tech="TF",min=15,q=r"Let \(g(x)=\sqrt3\cos x-\sin x\).",
  parts=[r"Write \(g(x)\) in the form \(R\cos(x+\alpha)\) with \(R\gt0\) and \(0\lt\alpha\lt\frac\pi2\).", r"State the maximum value of \(g\) and the smallest positive \(x\) where it occurs.", r"Solve \(g(x)=\sqrt2\) for \(x\in[0,2\pi]\)."],
  chk=[("expand_trig(2*cos(x+pi/6))-(sqrt(3)*cos(x)-sin(x))","0"),("[simplify(sqrt(3)*cos(v)-sin(v)-sqrt(2)) for v in (pi/12,19*pi/12)]","[0,0]"),("list(solveset(cos(m)-sqrt(2)/2,m,Interval(pi/6,13*pi/6)))","[pi/4,7*pi/4]")],
  s=P(r"<b>a.</b>")+
    A(r"R\cos(x+\alpha)&=R\cos\alpha\cos x-R\sin\alpha\sin x&&\text{expand}",
      r"R\cos\alpha&=\sqrt3&&\text{match $\cos x$}",
      r"R\sin\alpha&=1&&\text{match $\sin x$}",
      r"R&=\sqrt{3+1}",
      r"&=2",
      r"\tan\alpha&=\frac1{\sqrt3}",
      r"\alpha&=\frac\pi6",
      r"&\boxed{g(x)=2\cos\left(x+\tfrac\pi6\right)}")+
    P(r"<b>b.</b>")+
    P(r"The maximum is \(2\), when \(\cos\left(x+\frac\pi6\right)=1\).")+
    A(r"x+\tfrac\pi6&=2\pi&&\text{$x+\frac\pi6=0$ gives a negative $x$}",
      r"x&=\tfrac{11\pi}6")+
    P(r"\(\boxed{\max 2\ \text{at}\ x=\tfrac{11\pi}6}\)")+
    P(r"<b>c.</b>")+
    A(r"2\cos\left(x+\tfrac\pi6\right)&=\sqrt2",
      r"\cos\left(x+\tfrac\pi6\right)&=\frac{\sqrt2}2")+
    P(r"For \(x\in[0,2\pi]\), \(x+\frac\pi6\in\left[\frac\pi6,\frac{13\pi}6\right]\).")+
    A(r"x+\tfrac\pi6&=\tfrac\pi4,\ \tfrac{7\pi}4",
      r"&\boxed{x=\tfrac{\pi}{12},\ \tfrac{19\pi}{12}}")),
])

# ---------------- Lesson 8: Redo flagged + mixed set, Chapters 1-3 ----------------
W[8] = dict(
summary=r"""<p>Start with the flagged questions listed above: re-attempt each before you look at the solution. Then do the new mixed set below.</p>""",
examples=[],
qs=[
 dict(id="d8q1",sec="1F",kind="worded",tech="TF",q=r"Find the centre and the equations of the asymptotes of the hyperbola \(9x^2-4y^2-18x-16y-43=0\).",
  chk=[("expand(9*(x-1)**2-4*(y+2)**2-36)","9*x**2-4*y**2-18*x-16*y-43")],
  s=A(r"9(x^2-2x+1)-4(y^2+4y+4)&=43+9-16",
      r"9(x-1)^2-4(y+2)^2&=36",
      r"\frac{(x-1)^2}{4}-\frac{(y+2)^2}{9}&=1",
      r"y+2&=\pm\tfrac32(x-1)")+
    P(r"\(\boxed{\text{centre }(1,-2);\ y=\tfrac32x-\tfrac72,\ y=-\tfrac32x-\tfrac12}\)")),
 dict(id="d8q2",sec="1B",kind="worded",tech="CAS",q=r"A ship sails \(12\) km on a bearing of \(050^\circ\)T, then \(9\) km on a bearing of \(140^\circ\)T. Find its distance from the start and its bearing from the start, to two decimal places.",
  chk=[("sqrt(12**2+9**2)","15"),("50+atan(Rational(9,12))*180/pi","86.87")],
  s=P(r"The turn from \(050^\circ\) to \(140^\circ\) is \(90^\circ\), so the two legs form a right angle at the turning point.")+
    A(r"d&=\sqrt{12^2+9^2}",
      r"&=15\text{ km}",
      r"\theta&=\tan^{-1}\tfrac9{12}&&\text{angle at the start}",
      r"&\approx36.87^\circ",
      r"\text{bearing}&=50^\circ+36.87^\circ")+
    P(r"\(\boxed{15\text{ km on a bearing of }086.87^\circ\text{T}}\)")+
    CAS("tan⁻¹(9/12) (Degree mode)")),
 dict(id="d8q3",sec="2E",kind="proof",tech="TF",q=r"Prove by induction that \(\displaystyle\sum_{k=1}^{n}k\cdot2^k=(n-1)2^{n+1}+2\) for all \(n\in\mathbb N\).",
  chk=[("expand((k-1)*2**(k+1)+2+(k+1)*2**(k+1)-(k*2**(k+2)+2))","0")],
  s=P(r"Base case \(n=1\): \(1\cdot2=2\) and \(0\cdot4+2=2\). True.")+
    P(r"Assume the formula for \(n=k\). Then")+
    A(r"\sum_{j=1}^{k+1}j\cdot2^j&=(k-1)2^{k+1}+2+(k+1)2^{k+1}&&\text{assumption}",
      r"&=2k\cdot2^{k+1}+2",
      r"&=k\cdot2^{k+2}+2")+
    P(r"which is the formula with \(n=k+1\). By induction it holds for all \(n\in\mathbb N\). \(\blacksquare\)")),
 dict(id="d8q4",sec="3B",kind="proof",tech="TF",q=r"Prove that \(\cos^4x-\sin^4x=\cos2x\).",
  chk=[("simplify(cos(x)**4-sin(x)**4-cos(2*x))","0")],
  s=A(r"\cos^4x-\sin^4x&=(\cos^2x-\sin^2x)(\cos^2x+\sin^2x)",
      r"&=(\cos^2x-\sin^2x)\cdot1",
      r"&=\cos2x")+
    P(r"\(\blacksquare\)")),
 dict(id="d8q5",sec="3C",kind="worded",tech="TF",q=r"Solve \(\tan^{-1}x+\tan^{-1}\dfrac13=\dfrac\pi4\).",
  chk=[("expand_trig(tan(atan(Rational(1,2))+atan(Rational(1,3))))","1"),("solve((x+Rational(1,3))/(1-x/3)-1,x)","[Rational(1,2)]")],
  s=P(r"Take \(\tan\) of both sides and use the compound angle formula.")+
    A(r"\tan\left(\tan^{-1}x+\tan^{-1}\tfrac13\right)&=\tan\frac\pi4",
      r"\frac{x+\frac13}{1-\frac x3}&=1",
      r"x+\tfrac13&=1-\tfrac x3",
      r"\tfrac43x&=\tfrac23",
      r"x&=\boxed{\tfrac12}")+
    P(r"Check: \(\tan^{-1}\frac12+\tan^{-1}\frac13\) is between \(0\) and \(\frac\pi2\), so the angle really is \(\frac\pi4\).")),
])
