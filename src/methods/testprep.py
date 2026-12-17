#!/usr/bin/env python3
"""Part 11: Orientation Test prep (differentiation). Writes src/methods/testprep.js.

The Methods 3&4 S1 AT1 Orientation Test is technology-free (5 min reading, 50 min writing, VCAA formula
sheet) and covers differentiation only: chain, product and quotient rules; derivatives of exponential,
logarithmic and circular functions; applications; coordinate geometry; domain and range.

These lessons are appended after the original 63 (lesson 64 onward, in list order), so lesson numbers and
question ids of the original course never change. Append new lessons at the END of L, and give every new
question a never-used id (d{lesson}q{n} at the time it was written).

chk: answer checks run here with SymPy. Each item is (expression, expected), both SymPy source; x and t are
real symbols, a, b, k are plain symbols. Two sets (domains, ranges) must be equal; anything else is equal
when the difference simplifies to 0. A failed check stops the build.

Usage: python3 src/methods/testprep.py   (needs: pip install sympy), then python3 src/build.py
"""
import json, os, re
import sympy
from sympy.calculus.util import continuous_domain, function_range

here = os.path.dirname(os.path.abspath(__file__))
FIRST = 64  # first lesson number of this part: the original course has 63 lessons
CH = "11"


def A(*lines):
    """Aligned solution block: one line per step."""
    return r"\[\begin{aligned}" + r"\\".join(lines) + r"\end{aligned}\]"


CHAPTER = "Orientation Test prep: differentiation"
SECTIONS = {
    "11A": "Coordinate geometry: gradients, lines, midpoints and distance",
    "11B": "Domain and range",
    "11C": "The chain, product and quotient rules",
    "11D": "Derivatives of exponential, logarithmic and circular functions",
    "11E": "Tangents, normals and rates of change",
    "11F": "Stationary points, increasing and decreasing functions",
}
WARN = '<p class="warn"><b>Common mistakes.</b> '

L = []

# ---------------- Lesson 64: coordinate geometry, domain and range ----------------
L.append(dict(type="learn", secs=["11A", "11B"],
focus="Orientation Test prep, part 1 of 5: the non-calculus skills the test also asks for. Lines, gradients, midpoints and distance, then maximal domains and ranges, all without a calculator.",
summary=r"""<p>The Orientation Test is technology-free and covers differentiation only, but it also lists <b>coordinate geometry</b> and <b>domain and range</b>, because every tangent, normal and stationary-point question leans on them. Recommended book practice for the whole test: Cambridge exercises 9A to 9K, 10A and 10C.</p>
<p><b>Coordinate geometry</b> (11A)</p>
<ul>
<li><b>Gradient</b> through \((x_1,y_1)\) and \((x_2,y_2)\): \(m=\dfrac{y_2-y_1}{x_2-x_1}\).</li>
<li><b>Line</b> through \((x_1,y_1)\) with gradient \(m\): \(y-y_1=m(x-x_1)\). Then tidy to \(y=mx+c\) or \(ax+by=c\).</li>
<li><b>Parallel</b> lines have equal gradients. <b>Perpendicular</b> lines have \(m_1m_2=-1\), so flip and change sign: \(m_2=-\dfrac{1}{m_1}\).</li>
<li><b>Midpoint</b> \(\left(\dfrac{x_1+x_2}{2},\dfrac{y_1+y_2}{2}\right)\). <b>Distance</b> \(\sqrt{(x_2-x_1)^2+(y_2-y_1)^2}\).</li>
<li>Angle with the positive \(x\)-axis: \(m=\tan\theta\). So \(m=1\) is \(45^\circ\), \(m=\sqrt3\) is \(60^\circ\), \(m=-1\) is \(135^\circ\).</li>
</ul>
<p><b>Domain and range</b> (11B)</p>
<ul>
<li>The <b>maximal (implied) domain</b> is every \(x\) the rule allows: a denominator can't be \(0\), a square root needs its inside \(\ge0\), a logarithm needs its inside \(\gt0\).</li>
<li>Write domains with interval notation or set difference: \([3,\infty)\), \((-\infty,2)\), \(\mathbb{R}\setminus\{-1\}\), \((-2,0)\cup(0,\infty)\).</li>
<li>Ranges you should know on sight: \(a(x-h)^2+k\) with \(a\gt0\) gives \([k,\infty)\); \(ae^{x}+k\) with \(a\gt0\) gives \((k,\infty)\); \(\dfrac{a}{x-h}+k\) gives \(\mathbb{R}\setminus\{k\}\); \(a\sqrt{x-h}+k\) with \(a\gt0\) gives \([k,\infty)\); \(\log_e(x-h)+k\) gives \(\mathbb{R}\); \(a\sin(nx)+k\) gives \([k-|a|,k+|a|]\).</li>
<li>On a <b>restricted domain</b>, find the range from three things: the value at each endpoint (open or closed), any turning point inside the domain, and any asymptote.</li>
</ul>
<p><b>Method</b></p>
<ol><li>Lines: get a gradient first (from two points, a parallel line or a perpendicular line), then a point, then use \(y-y_1=m(x-x_1)\).</li><li>Domains: list each restriction (denominator, root, log), solve each, then combine.</li><li>Ranges on an interval: sketch roughly, check endpoints and turning points, and decide which ends are included.</li></ol>
""" + WARN + r"""Using \(m_2=\frac{1}{m_1}\) for a perpendicular gradient (you need the minus sign too). Writing a log domain with a square bracket: \(\log_e(x-2)\) needs \(x\gt2\), not \(x\ge2\). Giving the range of a quadratic on an interval from the endpoints alone when the vertex is inside the interval. Including an endpoint the domain leaves out.</p>""",
examples=[
 dict(q=r"Let \(A(-1,4)\) and \(B(3,-2)\). Find the gradient of \(AB\), the length of \(AB\) and the equation of the perpendicular bisector of \(AB\).",
  s=A(r"m_{AB}&=\frac{-2-4}{3-(-1)}=\boxed{-\tfrac32}", r"AB&=\sqrt{4^2+(-6)^2}=\sqrt{52}=\boxed{2\sqrt{13}}",
      r"\text{midpoint}&=\left(\tfrac{-1+3}{2},\tfrac{4-2}{2}\right)=(1,1),\quad m_\perp=\tfrac23",
      r"y-1&=\tfrac23(x-1)\Rightarrow \boxed{y=\tfrac23x+\tfrac13}\ \text{ or }\ 2x-3y+1=0")),
 dict(q=r"Find the maximal domain of \(f(x)=\sqrt{6-2x}+\dfrac{1}{x+1}\).",
  s=A(r"6-2x&\ge0\Rightarrow x\le3", r"x+1&\ne0\Rightarrow x\ne-1",
      r"\text{domain}&=\boxed{(-\infty,-1)\cup(-1,3]}")),
 dict(q=r"Find the range of \(f:[-1,4)\to\mathbb{R},\ f(x)=x^2-4x+1\).",
  s=A(r"f(x)&=(x-2)^2-3&&\text{turning point }(2,-3),\ x=2\text{ is in the domain}",
      r"f(-1)&=1+4+1=6&&\text{included}", r"f(4)&=16-16+1=1&&\text{not included, and below }6",
      r"\text{range}&=\boxed{[-3,6]}")),
],
qs=[
 dict(id="d64q1", sec="11A", kind="drill", tech="TF", q=r"For \(A(2,-3)\) and \(B(6,5)\), find",
  parts=[r"the gradient of \(AB\)", r"the midpoint of \(AB\)", r"the exact length of \(AB\)"],
  chk=[("(5-(-3))/Integer(6-2)", "2"), ("sqrt((6-2)**2+(5+3)**2)", "4*sqrt(5)")],
  s=A(r"\text{a}\quad m&=\frac{5-(-3)}{6-2}=\frac84=\boxed{2}", r"\text{b}\quad M&=\left(\tfrac{2+6}{2},\tfrac{-3+5}{2}\right)=\boxed{(4,1)}",
      r"\text{c}\quad AB&=\sqrt{4^2+8^2}=\sqrt{80}=\boxed{4\sqrt5}")),
 dict(id="d64q2", sec="11A", kind="drill", tech="TF", q=r"Find the equation of the line",
  parts=[r"through \((-2,5)\), parallel to \(3x+y=4\)", r"through \((4,-1)\), perpendicular to \(y=2x-7\)", r"with \(x\)-intercept \(3\) and \(y\)-intercept \(-6\)"],
  chk=[("-3*(-2)-1", "5"), ("-Rational(1,2)*4+1", "-1"), ("2*(-Rational(1,2))", "-1"), ("2*3-6", "0")],
  s=A(r"\text{a}\quad m&=-3:\ y-5=-3(x+2)\Rightarrow\boxed{y=-3x-1}", r"\text{b}\quad m&=-\tfrac12:\ y+1=-\tfrac12(x-4)\Rightarrow\boxed{y=-\tfrac12x+1}",
      r"\text{c}\quad m&=\frac{0-(-6)}{3-0}=2\Rightarrow\boxed{y=2x-6}")),
 dict(id="d64q3", sec="11A", kind="worded", tech="TF", q=r"The line through \(P(1,2)\) and \(Q(k,8)\) is perpendicular to the line \(2x+3y=6\). Find \(k\).",
  chk=[("solve(Eq((8-2)/(k-1),Rational(3,2)),k)", "[5]")],
  s=A(r"2x+3y=6&\Rightarrow y=-\tfrac23x+2,\ m=-\tfrac23", r"m_{PQ}&=\tfrac32", r"\frac{8-2}{k-1}&=\frac32", r"3(k-1)&=12\Rightarrow k=\boxed{5}")),
 dict(id="d64q4", sec="11A", kind="drill", tech="TF", q=r"Angles of inclination.",
  parts=[r"Find the angle the line \(y=\sqrt3x+2\) makes with the positive \(x\)-axis.", r"Find the equation of the line through the origin that makes an angle of \(135^\circ\) with the positive \(x\)-axis."],
  chk=[("atan(sqrt(3))", "pi/3"), ("tan(3*pi/4)", "-1")],
  s=A(r"\text{a}\quad\tan\theta&=\sqrt3\Rightarrow\theta=\boxed{60^\circ}", r"\text{b}\quad m&=\tan135^\circ=-1\Rightarrow\boxed{y=-x}")),
 dict(id="d64q5", sec="11A", kind="worded", tech="TF", q=r"The points are \(A(-2,1)\), \(B(4,3)\) and \(C(3,6)\).",
  parts=[r"Show that the triangle \(ABC\) has a right angle at \(B\).", r"Find the area of triangle \(ABC\)."],
  chk=[("Rational(3-1,4+2)*Rational(6-3,3-4)", "-1"), ("sqrt(6**2+2**2)*sqrt(1**2+3**2)/2", "10")],
  s=A(r"\text{a}\quad m_{AB}&=\frac{3-1}{4+2}=\frac13,\quad m_{BC}=\frac{6-3}{3-4}=-3", r"m_{AB}\,m_{BC}&=-1\Rightarrow AB\perp BC",
      r"\text{b}\quad AB&=\sqrt{40},\quad BC=\sqrt{10}", r"\text{area}&=\tfrac12\sqrt{40}\sqrt{10}=\tfrac12\sqrt{400}=\boxed{10}")),
 dict(id="d64q6", sec="11B", kind="drill", tech="TF", q=r"State the maximal domain of each function.",
  parts=[r"\(f(x)=\sqrt{2x-5}\)", r"\(g(x)=\dfrac{1}{x^2-9}\)", r"\(h(x)=\log_e(3-x)\)", r"\(k(x)=\sqrt{x+4}+\dfrac1x\)"],
  chk=[("continuous_domain(sqrt(2*x-5),x,S.Reals)", "Interval(Rational(5,2),oo)"),
       ("continuous_domain(1/(x**2-9),x,S.Reals)", "S.Reals-FiniteSet(-3,3)"),
       ("continuous_domain(log(3-x),x,S.Reals)", "Interval.open(-oo,3)"),
       ("continuous_domain(sqrt(x+4)+1/x,x,S.Reals)", "Union(Interval.Ropen(-4,0),Interval.open(0,oo))")],
  s=A(r"\text{a}\quad 2x-5&\ge0\Rightarrow\boxed{\left[\tfrac52,\infty\right)}", r"\text{b}\quad x^2&\ne9\Rightarrow\boxed{\mathbb{R}\setminus\{-3,3\}}",
      r"\text{c}\quad 3-x&\gt0\Rightarrow\boxed{(-\infty,3)}", r"\text{d}\quad x&\ge-4,\ x\ne0\Rightarrow\boxed{[-4,0)\cup(0,\infty)}")),
 dict(id="d64q7", sec="11B", kind="drill", tech="TF", q=r"State the range of each function, defined on its maximal domain.",
  parts=[r"\(y=(x-1)^2+3\)", r"\(y=2e^{x}-1\)", r"\(y=3-\sqrt{x+2}\)", r"\(y=\dfrac{1}{x-2}+4\)", r"\(y=2\sin(x)+1\)"],
  chk=[("function_range((x-1)**2+3,x,S.Reals)", "Interval(3,oo)"), ("function_range(2*exp(x)-1,x,S.Reals)", "Interval.open(-1,oo)"),
       ("function_range(3-sqrt(x+2),x,Interval(-2,oo))", "Interval(-oo,3)"), ("function_range(1/(x-2)+4,x,S.Reals-FiniteSet(2))", "S.Reals-FiniteSet(4)"),
       ("function_range(2*sin(x)+1,x,S.Reals)", "Interval(-1,3)")],
  s=A(r"\text{a}\quad&\boxed{[3,\infty)}&&\text{minimum at the turning point }(1,3)", r"\text{b}\quad&\boxed{(-1,\infty)}&&\text{asymptote }y=-1",
      r"\text{c}\quad&\boxed{(-\infty,3]}&&\text{endpoint }(-2,3)\text{, then decreasing}", r"\text{d}\quad&\boxed{\mathbb{R}\setminus\{4\}}&&\text{asymptote }y=4",
      r"\text{e}\quad&\boxed{[-1,3]}&&1\pm2")),
 dict(id="d64q8", sec="11B", kind="worded", tech="TF", q=r"Let \(f:[-2,3)\to\mathbb{R},\ f(x)=x^2+2x-3\). Find the range of \(f\).",
  chk=[("function_range(x**2+2*x-3,x,Interval.Ropen(-2,3))", "Interval.Ropen(-4,12)")],
  s=A(r"f(x)&=(x+1)^2-4&&\text{turning point }(-1,-4)\text{ is in the domain}", r"f(-2)&=-3,\quad f(3)=12\ (\text{not included})",
      r"\text{range}&=\boxed{[-4,12)}")),
 dict(id="d64q9", sec="11B", kind="worded", tech="TF", q=r"Let \(f(x)=\log_e(x+3)-1\).",
  parts=[r"State the maximal domain and the range of \(f\).", r"Find the exact \(x\)-intercept and \(y\)-intercept of the graph."],
  chk=[("continuous_domain(log(x+3)-1,x,S.Reals)", "Interval.open(-3,oo)"), ("solve(log(x+3)-1,x)", "[E-3]")],
  s=A(r"\text{a}\quad x+3&\gt0:\ \text{domain }\boxed{(-3,\infty)},\ \text{range }\boxed{\mathbb{R}}",
      r"\text{b}\quad\log_e(x+3)&=1\Rightarrow x+3=e\Rightarrow\boxed{(e-3,0)}", r"f(0)&=\log_e3-1\Rightarrow\boxed{(0,\log_e3-1)}")),
 dict(id="d64q10", sec="11B", kind="worded", tech="TF", q=r"Let \(g:(0,\pi]\to\mathbb{R},\ g(x)=2\cos(x)+1\). Find the range of \(g\).",
  chk=[("function_range(2*cos(x)+1,x,Interval.Lopen(0,pi))", "Interval.Ropen(-1,3)")],
  s=A(r"x\in(0,\pi]&\Rightarrow\cos x\in[-1,1)&&\cos0=1\text{ is left out}", r"2\cos x+1&\in[-1,3)", r"\text{range}&=\boxed{[-1,3)}")),
 dict(id="d64q11", sec="11B", kind="mc", tech="TF", q=r"The maximal domain of \(y=\dfrac{1}{\sqrt{4-x^2}}\) is",
  opts=[r"\((-2,2)\)", r"\([-2,2]\)", r"\(\mathbb{R}\setminus\{-2,2\}\)", r"\((-\infty,-2)\cup(2,\infty)\)", r"\((0,2)\)"],
  chk=[("continuous_domain(1/sqrt(4-x**2),x,S.Reals)", "Interval.open(-2,2)")],
  s=A(r"4-x^2&\gt0&&\text{strictly: it is also a denominator}", r"-2&\lt x\lt2") + r"<p>\(\boxed{\text{A}}\)</p>"),
 dict(id="d64q12", sec="11A", kind="worded", tech="TF", q=r"The line \(y=mx+2\) is perpendicular to the line through \((1,4)\) and \((5,6)\).",
  parts=[r"Find \(m\).", r"Find the point where the two lines meet."],
  chk=[("solve(Eq(-2*x+2,x/2+Rational(7,2)),x)", "[-Rational(3,5)]"), ("-2*(-Rational(3,5))+2", "Rational(16,5)")],
  s=A(r"\text{a}\quad\text{gradient}&=\frac{6-4}{5-1}=\frac12\Rightarrow m=\boxed{-2}", r"\text{b}\quad\text{other line: }y-4&=\tfrac12(x-1)\Rightarrow y=\tfrac12x+\tfrac72",
      r"-2x+2&=\tfrac12x+\tfrac72\Rightarrow-\tfrac52x=\tfrac32\Rightarrow x=-\tfrac35", r"y&=\tfrac65+2=\tfrac{16}5\Rightarrow\boxed{\left(-\tfrac35,\tfrac{16}5\right)}")),
]))

# ---------------- Lesson 65: chain, product and quotient rules ----------------
L.append(dict(type="learn", secs=["11C"],
focus="Orientation Test prep, part 2 of 5: the three rules that most test questions start with. Chain, product and quotient rules, how to combine them, and how to use them when a function is given only by values.",
summary=r"""<ul>
<li><b>Chain rule</b>: \(\dfrac{d}{dx}f(g(x))=f'(g(x))\,g'(x)\), or \(\dfrac{dy}{dx}=\dfrac{dy}{du}\cdot\dfrac{du}{dx}\). Powers of a function: \(\dfrac{d}{dx}[g(x)]^n=n[g(x)]^{n-1}g'(x)\).</li>
<li><b>Product rule</b>: \(\dfrac{d}{dx}(uv)=u'v+uv'\).</li>
<li><b>Quotient rule</b>: \(\dfrac{d}{dx}\left(\dfrac{u}{v}\right)=\dfrac{u'v-uv'}{v^2}\). The order matters: the top starts with \(u'v\).</li>
<li>All three are on the VCAA formula sheet, but in the test you need them fast. Write \(u\), \(v\), \(u'\), \(v'\) in a little table before you substitute.</li>
<li>Roots and reciprocals become powers first: \(\sqrt{x+1}=(x+1)^{\frac12}\), \(\dfrac{3}{(2x+1)^2}=3(2x+1)^{-2}\). A quotient with a constant top is easier as a chain rule.</li>
<li><b>Tidy by factorising</b>: \(2x(3x-1)^4+12x^2(3x-1)^3=2x(3x-1)^3(9x-1)\). Take out the lowest power of each repeated factor. Tidy answers make "find where \(f'(x)=0\)" easy.</li>
<li><b>Functions given by values</b>: if you only know \(f(2)\), \(f'(2)\) and so on, apply the rule with letters first, then substitute numbers.</li>
</ul>
<p><b>Method</b></p>
<ol><li>Decide the outermost structure: is the whole thing a product, a quotient, or one function inside another?</li><li>Write \(u,\ v,\ u',\ v'\) (using the chain rule inside each if needed).</li><li>Substitute into the rule.</li><li>Factorise common factors, especially before solving \(f'(x)=0\) or evaluating.</li></ol>
""" + WARN + r"""Forgetting the inside derivative: \(\frac{d}{dx}(2x+1)^3\) is \(6(2x+1)^2\). Writing the quotient rule top as \(uv'-u'v\) (wrong sign). Squaring only part of the denominator. Expanding huge brackets instead of factorising. In value questions, using \(f'(2)\) where the chain rule needs \(f'(g(2))\).</p>""",
examples=[
 dict(q=r"Differentiate \(y=x^2(3x-1)^4\), giving the answer in factorised form.",
  s=A(r"u&=x^2,\ v=(3x-1)^4,\ u'=2x,\ v'=4(3x-1)^3\cdot3=12(3x-1)^3", r"\frac{dy}{dx}&=2x(3x-1)^4+12x^2(3x-1)^3",
      r"&=2x(3x-1)^3\big[(3x-1)+6x\big]=\boxed{2x(3x-1)^3(9x-1)}")),
 dict(q=r"Differentiate \(y=\dfrac{2x+1}{x^2+3}\).",
  s=A(r"u&=2x+1,\ v=x^2+3,\ u'=2,\ v'=2x", r"\frac{dy}{dx}&=\frac{2(x^2+3)-(2x+1)(2x)}{(x^2+3)^2}",
      r"&=\frac{2x^2+6-4x^2-2x}{(x^2+3)^2}=\boxed{\frac{-2(x^2+x-3)}{(x^2+3)^2}}")),
 dict(q=r"Given \(f(2)=3\), \(f'(2)=-1\), \(g(2)=5\) and \(g'(2)=4\), find the derivative at \(x=2\) of \(f(x)g(x)\), of \(\dfrac{f(x)}{g(x)}\) and of \(f(x^2-2)\).",
  s=A(r"(fg)'(2)&=f'(2)g(2)+f(2)g'(2)=-5+12=\boxed{7}", r"\left(\tfrac fg\right)'(2)&=\frac{f'(2)g(2)-f(2)g'(2)}{g(2)^2}=\frac{-5-12}{25}=\boxed{-\tfrac{17}{25}}",
      r"\tfrac{d}{dx}f(x^2-2)&=2x\,f'(x^2-2)", r"\text{at }x=2:\ &4f'(2)=\boxed{-4}")),
],
qs=[
 dict(id="d65q1", sec="11C", kind="drill", tech="TF", q=r"Differentiate using the chain rule.",
  parts=[r"\((4x-3)^5\)", r"\(\sqrt{1-2x^2}\)", r"\(\dfrac{3}{(2x+1)^2}\)", r"\((x^2+1)^{\frac32}\)"],
  chk=[("diff((4*x-3)**5,x)", "20*(4*x-3)**4"), ("diff(sqrt(1-2*x**2),x)", "-2*x/sqrt(1-2*x**2)"),
       ("diff(3/(2*x+1)**2,x)", "-12/(2*x+1)**3"), ("diff((x**2+1)**Rational(3,2),x)", "3*x*sqrt(x**2+1)")],
  s=A(r"\text{a}\quad&5(4x-3)^4\cdot4=\boxed{20(4x-3)^4}", r"\text{b}\quad&\tfrac12(1-2x^2)^{-\frac12}\cdot(-4x)=\boxed{-\frac{2x}{\sqrt{1-2x^2}}}",
      r"\text{c}\quad&3\cdot(-2)(2x+1)^{-3}\cdot2=\boxed{-\frac{12}{(2x+1)^3}}", r"\text{d}\quad&\tfrac32(x^2+1)^{\frac12}\cdot2x=\boxed{3x\sqrt{x^2+1}}")),
 dict(id="d65q2", sec="11C", kind="drill", tech="TF", q=r"Differentiate using the product rule. Factorise your answers.",
  parts=[r"\(x^3(x-2)^2\)", r"\((x+1)\sqrt{2x+3}\)", r"\((2x-1)^3(x+4)^2\)"],
  chk=[("diff(x**3*(x-2)**2,x)", "x**2*(x-2)*(5*x-6)"), ("diff((x+1)*sqrt(2*x+3),x)", "(3*x+4)/sqrt(2*x+3)"),
       ("diff((2*x-1)**3*(x+4)**2,x)", "2*(2*x-1)**2*(x+4)*(5*x+11)")],
  s=A(r"\text{a}\quad&3x^2(x-2)^2+2x^3(x-2)=x^2(x-2)\big[3(x-2)+2x\big]=\boxed{x^2(x-2)(5x-6)}",
      r"\text{b}\quad&\sqrt{2x+3}+\frac{x+1}{\sqrt{2x+3}}=\frac{(2x+3)+(x+1)}{\sqrt{2x+3}}=\boxed{\frac{3x+4}{\sqrt{2x+3}}}",
      r"\text{c}\quad&6(2x-1)^2(x+4)^2+2(2x-1)^3(x+4)", r"&=2(2x-1)^2(x+4)\big[3(x+4)+(2x-1)\big]=\boxed{2(2x-1)^2(x+4)(5x+11)}")),
 dict(id="d65q3", sec="11C", kind="drill", tech="TF", q=r"Differentiate using the quotient rule.",
  parts=[r"\(\dfrac{x}{x+2}\)", r"\(\dfrac{x^2-1}{x^2+1}\)", r"\(\dfrac{3x+1}{\sqrt x}\)"],
  chk=[("diff(x/(x+2),x)", "2/(x+2)**2"), ("diff((x**2-1)/(x**2+1),x)", "4*x/(x**2+1)**2"), ("diff((3*x+1)/sqrt(x),x).subs(x,4)", "Rational(11,16)")],
  s=A(r"\text{a}\quad&\frac{(x+2)-x}{(x+2)^2}=\boxed{\frac{2}{(x+2)^2}}", r"\text{b}\quad&\frac{2x(x^2+1)-(x^2-1)2x}{(x^2+1)^2}=\boxed{\frac{4x}{(x^2+1)^2}}",
      r"\text{c}\quad&\frac{3\sqrt x-(3x+1)\cdot\frac{1}{2\sqrt x}}{x}=\frac{6x-(3x+1)}{2x\sqrt x}=\boxed{\frac{3x-1}{2x^{\frac32}}}")),
 dict(id="d65q4", sec="11C", kind="worded", tech="TF", q=r"Let \(f(x)=x\sqrt{4-x}\), \(x\le4\).",
  parts=[r"Show that \(f'(x)=\dfrac{8-3x}{2\sqrt{4-x}}\).", r"Evaluate \(f'(3)\).", r"Find the \(x\)-value where \(f'(x)=0\)."],
  chk=[("diff(x*sqrt(4-x),x)", "(8-3*x)/(2*sqrt(4-x))"), ("((8-3*x)/(2*sqrt(4-x))).subs(x,3)", "-Rational(1,2)")],
  s=A(r"\text{a}\quad f'(x)&=\sqrt{4-x}+x\cdot\frac{-1}{2\sqrt{4-x}}=\frac{2(4-x)-x}{2\sqrt{4-x}}=\frac{8-3x}{2\sqrt{4-x}}",
      r"\text{b}\quad f'(3)&=\frac{8-9}{2\sqrt1}=\boxed{-\tfrac12}", r"\text{c}\quad 8-3x&=0\Rightarrow x=\boxed{\tfrac83}")),
 dict(id="d65q5", sec="11C", kind="worded", tech="TF", q=r"Functions \(f\) and \(g\) are differentiable with \(f(1)=2\), \(f'(1)=3\), \(g(1)=-1\), \(g'(1)=4\) and \(f'(-1)=5\). Find the value at \(x=1\) of the derivative of",
  parts=[r"\(f(x)g(x)\)", r"\(\dfrac{f(x)}{g(x)}\)", r"\(f(g(x))\)", r"\([f(x)]^3\)"],
  chk=[("3*(-1)+2*4", "5"), ("(3*(-1)-2*4)/(-1)**2", "-11"), ("5*4", "20"), ("3*2**2*3", "36")],
  s=A(r"\text{a}\quad&f'(1)g(1)+f(1)g'(1)=-3+8=\boxed{5}", r"\text{b}\quad&\frac{f'(1)g(1)-f(1)g'(1)}{g(1)^2}=\frac{-3-8}{1}=\boxed{-11}",
      r"\text{c}\quad&f'(g(1))\,g'(1)=f'(-1)\cdot4=\boxed{20}", r"\text{d}\quad&3[f(1)]^2f'(1)=3\cdot4\cdot3=\boxed{36}")),
 dict(id="d65q6", sec="11C", kind="worded", tech="TF", q=r"Show that \(\dfrac{d}{dx}\left(\dfrac{x-1}{x+1}\right)^2=\dfrac{4(x-1)}{(x+1)^3}\).",
  chk=[("diff(((x-1)/(x+1))**2,x)", "4*(x-1)/(x+1)**3")],
  s=A(r"\frac{d}{dx}\left(\frac{x-1}{x+1}\right)&=\frac{(x+1)-(x-1)}{(x+1)^2}=\frac{2}{(x+1)^2}", r"\frac{d}{dx}\left(\frac{x-1}{x+1}\right)^2&=2\cdot\frac{x-1}{x+1}\cdot\frac{2}{(x+1)^2}=\frac{4(x-1)}{(x+1)^3}")),
 dict(id="d65q7", sec="11C", kind="drill", tech="TF", q=r"Let \(y=\dfrac{x^2}{x-1}\), \(x\ne1\). Find \(\dfrac{dy}{dx}\) and the values of \(x\) where \(\dfrac{dy}{dx}=0\).",
  chk=[("diff(x**2/(x-1),x)", "x*(x-2)/(x-1)**2"), ("solve(diff(x**2/(x-1),x),x)", "[0,2]")],
  s=A(r"\frac{dy}{dx}&=\frac{2x(x-1)-x^2}{(x-1)^2}=\boxed{\frac{x(x-2)}{(x-1)^2}}", r"x(x-2)&=0\Rightarrow\boxed{x=0\text{ or }x=2}")),
 dict(id="d65q8", sec="11C", kind="drill", tech="TF", q=r"Let \(f(x)=(x^2+1)^3\). Find \(f'(x)\), \(f'(1)\) and \(f'(-1)\).",
  chk=[("diff((x**2+1)**3,x)", "6*x*(x**2+1)**2"), ("diff((x**2+1)**3,x).subs(x,1)", "24"), ("diff((x**2+1)**3,x).subs(x,-1)", "-24")],
  s=A(r"f'(x)&=3(x^2+1)^2\cdot2x=\boxed{6x(x^2+1)^2}", r"f'(1)&=6\cdot4=\boxed{24},\quad f'(-1)=\boxed{-24}")),
 dict(id="d65q9", sec="11C", kind="worded", tech="TF", q=r"Let \(y=(ax+1)^3\), where \(a\) is a constant. The gradient of the graph at \(x=0\) is \(12\). Find \(a\).",
  chk=[("solve(Eq(diff((a*x+1)**3,x).subs(x,0),12),a)", "[4]")],
  s=A(r"\frac{dy}{dx}&=3a(ax+1)^2", r"\text{at }x=0:\ 3a&=12\Rightarrow a=\boxed{4}")),
 dict(id="d65q10", sec="11C", kind="mc", tech="TF", q=r"The derivative of \(\dfrac{x}{(1+x)^2}\) is",
  opts=[r"\(\dfrac{1}{2(1+x)}\)", r"\(\dfrac{1-x}{(1+x)^3}\)", r"\(\dfrac{1+3x}{(1+x)^3}\)", r"\(\dfrac{1-x}{(1+x)^4}\)", r"\(\dfrac{-1}{(1+x)^3}\)"],
  chk=[("diff(x/(1+x)**2,x)", "(1-x)/(1+x)**3")],
  s=A(r"&\frac{(1+x)^2-x\cdot2(1+x)}{(1+x)^4}=\frac{(1+x)-2x}{(1+x)^3}=\frac{1-x}{(1+x)^3}") + r"<p>\(\boxed{\text{B}}\)</p>"),
 dict(id="d65q11", sec="11C", kind="drill", tech="TF", q=r"Differentiate \(f(x)=x^2\sqrt{x+1}\) and write \(f'(x)\) as a single fraction.",
  chk=[("diff(x**2*sqrt(x+1),x)", "x*(5*x+4)/(2*sqrt(x+1))")],
  s=A(r"f'(x)&=2x\sqrt{x+1}+\frac{x^2}{2\sqrt{x+1}}", r"&=\frac{4x(x+1)+x^2}{2\sqrt{x+1}}=\boxed{\frac{x(5x+4)}{2\sqrt{x+1}}}")),
 dict(id="d65q12", sec="11C", kind="worded", tech="TF", q=r"A function \(f\) has \(f(3)=16\) and \(f'(3)=-8\). Find",
  parts=[r"\(h'(3)\), where \(h(x)=\sqrt{f(x)}\)", r"\(g'(3)\), where \(g(x)=xf(x)\)"],
  chk=[("-8/(2*sqrt(16))", "-1"), ("16+3*(-8)", "-8")],
  s=A(r"\text{a}\quad h'(x)&=\frac{f'(x)}{2\sqrt{f(x)}}\Rightarrow h'(3)=\frac{-8}{2\cdot4}=\boxed{-1}", r"\text{b}\quad g'(x)&=f(x)+xf'(x)\Rightarrow g'(3)=16-24=\boxed{-8}")),
]))

# ---------------- Lesson 66: exponential, logarithmic and circular functions ----------------
L.append(dict(type="learn", secs=["11D"],
focus="Orientation Test prep, part 3 of 5: derivatives of e^x, log_e x, sin, cos and tan, combined with the chain, product and quotient rules, and evaluated at exact values.",
summary=r"""<ul>
<li><b>Exponential</b>: \(\dfrac{d}{dx}e^{kx}=ke^{kx}\), and \(\dfrac{d}{dx}e^{g(x)}=g'(x)e^{g(x)}\).</li>
<li><b>Logarithm</b>: \(\dfrac{d}{dx}\log_e x=\dfrac1x\), and \(\dfrac{d}{dx}\log_e g(x)=\dfrac{g'(x)}{g(x)}\). So \(\dfrac{d}{dx}\log_e(kx)=\dfrac1x\): the \(k\) cancels.</li>
<li><b>Use log laws first</b>: \(\log_e\left(\dfrac{\sqrt{2x+1}}{x}\right)=\tfrac12\log_e(2x+1)-\log_e x\), and \(\log_e(3x-1)^4=4\log_e(3x-1)\). Far quicker than the quotient rule.</li>
<li><b>Circular</b> (\(x\) in radians): \(\dfrac{d}{dx}\sin(kx)=k\cos(kx)\), \(\dfrac{d}{dx}\cos(kx)=-k\sin(kx)\), \(\dfrac{d}{dx}\tan(kx)=\dfrac{k}{\cos^2(kx)}\).</li>
<li>Powers of trig functions are chain rules: \(\dfrac{d}{dx}\sin^2x=2\sin x\cos x=\sin(2x)\); \(\dfrac{d}{dx}\cos^3(2x)=-6\cos^2(2x)\sin(2x)\).</li>
<li>Exact values you need: \(\sin\frac\pi6=\frac12\), \(\cos\frac\pi6=\frac{\sqrt3}2\), \(\sin\frac\pi4=\cos\frac\pi4=\frac{1}{\sqrt2}\), \(\tan\frac\pi4=1\), \(\tan\frac\pi3=\sqrt3\), \(e^{0}=1\), \(\log_e1=0\), \(\log_e e=1\).</li>
</ul>
<p><b>Method</b></p>
<ol><li>Simplify first: log laws, index laws (\(\frac{1}{e^x}=e^{-x}\)).</li><li>Spot the structure (product, quotient, composite) and apply the rule, with the inside derivative.</li><li>Take out common factors such as \(e^{2x}\) or \(\frac1x\).</li><li>For "evaluate", substitute exact values and simplify; never give a decimal in a tech-free test unless asked.</li></ol>
""" + WARN + r"""\(\frac{d}{dx}e^{x^2}=e^{x^2}\) (missing the \(2x\)). \(\frac{d}{dx}\log_e(x^2+5)=\frac{1}{x^2+5}\) (missing the top \(2x\)). Getting the sign of the cosine derivative wrong. Using degrees: calculus needs radians. Writing \(\log_e(a+b)=\log_e a+\log_e b\), which is false.</p>""",
examples=[
 dict(q=r"Differentiate \(y=e^{2x}\sin(3x)\).",
  s=A(r"u&=e^{2x},\ u'=2e^{2x},\ v=\sin3x,\ v'=3\cos3x", r"\frac{dy}{dx}&=2e^{2x}\sin3x+3e^{2x}\cos3x=\boxed{e^{2x}(2\sin3x+3\cos3x)}")),
 dict(q=r"Differentiate \(y=\log_e\left(\dfrac{\sqrt{2x+1}}{x}\right)\), \(x\gt0\).",
  s=A(r"y&=\tfrac12\log_e(2x+1)-\log_e x&&\text{log laws first}", r"\frac{dy}{dx}&=\tfrac12\cdot\frac{2}{2x+1}-\frac1x=\frac{1}{2x+1}-\frac1x",
      r"&=\frac{x-(2x+1)}{x(2x+1)}=\boxed{-\frac{x+1}{x(2x+1)}}")),
 dict(q=r"Let \(f(x)=\tan(2x)\). Find \(f'\!\left(\frac\pi8\right)\).",
  s=A(r"f'(x)&=\frac{2}{\cos^2(2x)}", r"f'\!\left(\tfrac\pi8\right)&=\frac{2}{\cos^2\frac\pi4}=\frac{2}{\frac12}=\boxed{4}")),
],
qs=[
 dict(id="d66q1", sec="11D", kind="drill", tech="TF", q=r"Differentiate.",
  parts=[r"\(e^{5x}\)", r"\(3e^{1-2x}\)", r"\(e^{x^2}\)", r"\((e^{x}+e^{-x})^2\)"],
  chk=[("diff(exp(5*x),x)", "5*exp(5*x)"), ("diff(3*exp(1-2*x),x)", "-6*exp(1-2*x)"), ("diff(exp(x**2),x)", "2*x*exp(x**2)"),
       ("diff((exp(x)+exp(-x))**2,x)", "2*(exp(2*x)-exp(-2*x))")],
  s=A(r"\text{a}\quad&\boxed{5e^{5x}}", r"\text{b}\quad&3e^{1-2x}\cdot(-2)=\boxed{-6e^{1-2x}}", r"\text{c}\quad&\boxed{2xe^{x^2}}",
      r"\text{d}\quad&(e^x+e^{-x})^2=e^{2x}+2+e^{-2x}\Rightarrow\boxed{2e^{2x}-2e^{-2x}}")),
 dict(id="d66q2", sec="11D", kind="drill", tech="TF", q=r"Differentiate. Use log laws where they help.",
  parts=[r"\(\log_e(4x)\)", r"\(\log_e(x^2+5)\)", r"\(\log_e\big((3x-1)^4\big)\)", r"\(\log_e\sqrt x\)"],
  chk=[("diff(log(4*x),x)", "1/x"), ("diff(log(x**2+5),x)", "2*x/(x**2+5)"), ("diff(4*log(3*x-1),x)", "12/(3*x-1)"), ("diff(log(sqrt(x)),x)", "1/(2*x)")],
  s=A(r"\text{a}\quad&\log_e4+\log_ex\Rightarrow\boxed{\frac1x}", r"\text{b}\quad&\boxed{\frac{2x}{x^2+5}}", r"\text{c}\quad&4\log_e(3x-1)\Rightarrow4\cdot\frac{3}{3x-1}=\boxed{\frac{12}{3x-1}}",
      r"\text{d}\quad&\tfrac12\log_ex\Rightarrow\boxed{\frac{1}{2x}}")),
 dict(id="d66q3", sec="11D", kind="drill", tech="TF", q=r"Differentiate.",
  parts=[r"\(\sin(4x)\)", r"\(3\cos\left(\dfrac x2\right)\)", r"\(\tan(3x)\)", r"\(\sin^2x\)"],
  chk=[("diff(sin(4*x),x)", "4*cos(4*x)"), ("diff(3*cos(x/2),x)", "-Rational(3,2)*sin(x/2)"), ("diff(tan(3*x),x)", "3/cos(3*x)**2"), ("diff(sin(x)**2,x)", "sin(2*x)")],
  s=A(r"\text{a}\quad&\boxed{4\cos(4x)}", r"\text{b}\quad&-3\sin\left(\tfrac x2\right)\cdot\tfrac12=\boxed{-\tfrac32\sin\left(\tfrac x2\right)}", r"\text{c}\quad&\boxed{\frac{3}{\cos^2(3x)}}",
      r"\text{d}\quad&2\sin x\cos x=\boxed{\sin(2x)}")),
 dict(id="d66q4", sec="11D", kind="drill", tech="TF", q=r"Differentiate, using the product or quotient rule.",
  parts=[r"\(xe^{-x}\)", r"\(x^2\log_e x\)", r"\(e^{x}\cos x\)", r"\(\dfrac{\sin x}{x}\)"],
  chk=[("diff(x*exp(-x),x)", "(1-x)*exp(-x)"), ("diff(x**2*log(x),x)", "x*(2*log(x)+1)"), ("diff(exp(x)*cos(x),x)", "exp(x)*(cos(x)-sin(x))"),
       ("diff(sin(x)/x,x)", "(x*cos(x)-sin(x))/x**2")],
  s=A(r"\text{a}\quad&e^{-x}-xe^{-x}=\boxed{(1-x)e^{-x}}", r"\text{b}\quad&2x\log_ex+x^2\cdot\tfrac1x=\boxed{x(2\log_ex+1)}",
      r"\text{c}\quad&e^x\cos x-e^x\sin x=\boxed{e^x(\cos x-\sin x)}", r"\text{d}\quad&\boxed{\frac{x\cos x-\sin x}{x^2}}")),
 dict(id="d66q5", sec="11D", kind="drill", tech="TF", q=r"Evaluate exactly.",
  parts=[r"\(f'(0)\) for \(f(x)=e^{2x}\cos x\)", r"\(g'\!\left(\frac\pi4\right)\) for \(g(x)=\log_e(\cos x)\)", r"\(h'\!\left(\frac\pi8\right)\) for \(h(x)=\sin(2x)+\cos(2x)\)"],
  chk=[("diff(exp(2*x)*cos(x),x).subs(x,0)", "2"), ("diff(log(cos(x)),x).subs(x,pi/4)", "-1"), ("diff(sin(2*x)+cos(2*x),x).subs(x,pi/8)", "0")],
  s=A(r"\text{a}\quad f'(x)&=e^{2x}(2\cos x-\sin x)\Rightarrow f'(0)=\boxed{2}", r"\text{b}\quad g'(x)&=\frac{-\sin x}{\cos x}=-\tan x\Rightarrow g'\!\left(\tfrac\pi4\right)=\boxed{-1}",
      r"\text{c}\quad h'(x)&=2\cos2x-2\sin2x\Rightarrow h'\!\left(\tfrac\pi8\right)=2\cdot\tfrac{1}{\sqrt2}-2\cdot\tfrac1{\sqrt2}=\boxed{0}")),
 dict(id="d66q6", sec="11D", kind="worded", tech="TF", q=r"Let \(f(x)=x\log_e x-x\), \(x\gt0\).",
  parts=[r"Show that \(f'(x)=\log_e x\).", r"Find the exact value of \(x\) for which \(f'(x)=2\)."],
  chk=[("diff(x*log(x)-x,x)", "log(x)"), ("solve(log(x)-2,x)", "[exp(2)]")],
  s=A(r"\text{a}\quad f'(x)&=\log_ex+x\cdot\tfrac1x-1=\log_ex", r"\text{b}\quad\log_ex&=2\Rightarrow x=\boxed{e^2}")),
 dict(id="d66q7", sec="11D", kind="drill", tech="TF", q=r"Let \(f(x)=\dfrac{e^x}{e^x+1}\). Find \(f'(x)\) and \(f'(0)\).",
  chk=[("diff(exp(x)/(exp(x)+1),x)", "exp(x)/(exp(x)+1)**2"), ("diff(exp(x)/(exp(x)+1),x).subs(x,0)", "Rational(1,4)")],
  s=A(r"f'(x)&=\frac{e^x(e^x+1)-e^x\cdot e^x}{(e^x+1)^2}=\boxed{\frac{e^x}{(e^x+1)^2}}", r"f'(0)&=\frac{1}{2^2}=\boxed{\tfrac14}")),
 dict(id="d66q8", sec="11D", kind="drill", tech="TF", q=r"Let \(y=\log_e(\sin x)\), \(0\lt x\lt\pi\). Find \(\dfrac{dy}{dx}\) and its exact value at \(x=\frac\pi6\).",
  chk=[("diff(log(sin(x)),x)", "cos(x)/sin(x)"), ("diff(log(sin(x)),x).subs(x,pi/6)", "sqrt(3)")],
  s=A(r"\frac{dy}{dx}&=\boxed{\frac{\cos x}{\sin x}}", r"\text{at }x=\tfrac\pi6:\ &\frac{\sqrt3/2}{1/2}=\boxed{\sqrt3}")),
 dict(id="d66q9", sec="11D", kind="worded", tech="TF", q=r"Let \(y=e^{kx}\). Find the values of \(k\) for which \(\dfrac{d^2y}{dx^2}-\dfrac{dy}{dx}-6y=0\) for all \(x\).",
  chk=[("solve(simplify((diff(exp(k*x),x,2)-diff(exp(k*x),x)-6*exp(k*x))/exp(k*x)),k)", "[-2,3]")],
  s=A(r"\frac{dy}{dx}&=ke^{kx},\quad\frac{d^2y}{dx^2}=k^2e^{kx}", r"(k^2-k-6)e^{kx}&=0", r"e^{kx}\gt0\Rightarrow(k-3)(k+2)&=0\Rightarrow\boxed{k=3\text{ or }k=-2}")),
 dict(id="d66q10", sec="11D", kind="worded", tech="TF", q=r"Let \(f:[0,\pi]\to\mathbb{R},\ f(x)=\sin(2x)\). Find the values of \(x\) for which \(f'(x)=1\).",
  chk=[("solveset(Eq(diff(sin(2*x),x),1),x,Interval(0,pi))", "FiniteSet(pi/6,5*pi/6)")],
  s=A(r"2\cos(2x)&=1\Rightarrow\cos(2x)=\tfrac12", r"2x&\in[0,2\pi]:\ 2x=\tfrac\pi3,\ \tfrac{5\pi}3", r"x&=\boxed{\tfrac\pi6,\ \tfrac{5\pi}6}")),
 dict(id="d66q11", sec="11D", kind="worded", tech="TF", q=r"Show that \(\dfrac{d}{dx}\log_e\left(\dfrac{1+x}{1-x}\right)=\dfrac{2}{1-x^2}\) for \(-1\lt x\lt1\).",
  chk=[("diff(log(1+x)-log(1-x),x)", "2/(1-x**2)")],
  s=A(r"\log_e\left(\frac{1+x}{1-x}\right)&=\log_e(1+x)-\log_e(1-x)", r"\frac{d}{dx}&=\frac{1}{1+x}-\frac{-1}{1-x}=\frac{1}{1+x}+\frac{1}{1-x}",
      r"&=\frac{(1-x)+(1+x)}{(1+x)(1-x)}=\frac{2}{1-x^2}")),
 dict(id="d66q12", sec="11D", kind="mc", tech="TF", q=r"The derivative of \(\cos^3(2x)\) is",
  opts=[r"\(3\cos^2(2x)\)", r"\(-3\cos^2(2x)\sin(2x)\)", r"\(-6\cos^2(2x)\sin(2x)\)", r"\(6\cos^2(2x)\sin(2x)\)", r"\(-6\sin^2(2x)\)"],
  chk=[("diff(cos(2*x)**3,x)", "-6*cos(2*x)**2*sin(2*x)")],
  s=A(r"&3\cos^2(2x)\cdot(-\sin(2x))\cdot2=-6\cos^2(2x)\sin(2x)") + r"<p>\(\boxed{\text{C}}\)</p>"),
]))

# ---------------- Lesson 67: applications ----------------
L.append(dict(type="learn", secs=["11E", "11F"],
focus="Orientation Test prep, part 4 of 5: use derivatives. Tangents and normals, rates of change, stationary points and their nature, and where a function is increasing or decreasing.",
summary=r"""<p><b>Tangents, normals and rates</b> (11E)</p>
<ul>
<li>The <b>tangent</b> at \(x=a\) has gradient \(f'(a)\) and passes through \((a,f(a))\): \(y-f(a)=f'(a)(x-a)\).</li>
<li>The <b>normal</b> is perpendicular to the tangent: gradient \(-\dfrac{1}{f'(a)}\). If \(f'(a)=0\) the normal is the vertical line \(x=a\).</li>
<li>"Tangent parallel to a line": set \(f'(x)\) equal to that line's gradient and solve for \(x\).</li>
<li><b>Rate of change</b> of \(V\) with respect to \(r\) is \(\dfrac{dV}{dr}\). Velocity is the rate of change of position: \(v=\dfrac{dx}{dt}\).</li>
</ul>
<p><b>Stationary points</b> (11F)</p>
<ul>
<li>Stationary points are where \(f'(x)=0\). Find \(x\), then the \(y\)-coordinate from \(f\) (not \(f'\)).</li>
<li>Decide the nature with a <b>sign diagram of \(f'\)</b>: \(+\) then \(-\) is a local maximum, \(-\) then \(+\) a local minimum, same sign both sides a stationary point of inflection.</li>
<li>\(f\) is <b>strictly increasing</b> where \(f'(x)\gt0\) and <b>strictly decreasing</b> where \(f'(x)\lt0\). VCAA includes the endpoints where \(f'=0\): \(x^3-12x\) is strictly decreasing on \([-2,2]\).</li>
<li><b>Optimisation</b>: write the quantity as a function of one variable, state its domain, solve derivative \(=0\), and check the answer is a maximum (or minimum).</li>
</ul>
<p><b>Method</b></p>
<ol><li>Differentiate and factorise \(f'(x)\).</li><li>Solve \(f'(x)=0\) (or \(f'(x)=m\) for a given gradient).</li><li>Substitute back into \(f\) for coordinates; for a tangent, use \(y-y_1=m(x-x_1)\).</li><li>Sign diagram of \(f'\) for nature and for increasing or decreasing intervals.</li></ol>
""" + WARN + r"""Substituting into \(f'\) to get the \(y\)-coordinate. Using the gradient of the tangent for the normal. Saying "\(f'(x)=0\) so it's a turning point" without checking the sign either side (it might be an inflection). Missing a factor like \(e^x\) or \(x^2\) when solving \(f'(x)=0\): \(e^x\) is never \(0\), but \(x^2\) is \(0\) at \(x=0\).</p>""",
examples=[
 dict(q=r"Find the equations of the tangent and the normal to \(y=x^3-2x+1\) at \(x=1\).",
  s=A(r"y(1)&=0,\quad\frac{dy}{dx}=3x^2-2\Rightarrow m=1", r"\text{tangent: }y-0&=1(x-1)\Rightarrow\boxed{y=x-1}", r"\text{normal: }m&=-1\Rightarrow\boxed{y=-x+1}")),
 dict(q=r"Find the stationary points of \(f(x)=x^3-3x^2-9x+2\), state their nature, and state where \(f\) is strictly decreasing.",
  s=A(r"f'(x)&=3x^2-6x-9=3(x-3)(x+1)", r"f'(x)&=0\Rightarrow x=-1\text{ or }3", r"f(-1)&=-1-3+9+2=7,\quad f(3)=27-27-27+2=-25",
      r"\text{sign of }f'&:\ +\ (x\lt-1),\ -\ (-1\lt x\lt3),\ +\ (x\gt3)", r"&\boxed{(-1,7)\text{ local max},\ (3,-25)\text{ local min}}", r"&\text{strictly decreasing on }\boxed{[-1,3]}")),
 dict(q=r"For \(f(x)=xe^{-x}\), find the stationary point and its nature, and the equation of the tangent at the origin.",
  s=A(r"f'(x)&=e^{-x}-xe^{-x}=(1-x)e^{-x}", r"f'(x)&=0\Rightarrow x=1\ (e^{-x}\ne0),\quad f(1)=e^{-1}", r"\text{sign: }&+\text{ for }x\lt1,\ -\text{ for }x\gt1\Rightarrow\boxed{\left(1,\tfrac1e\right)\text{ local max}}",
      r"f'(0)&=1\Rightarrow\text{tangent }\boxed{y=x}")),
],
qs=[
 dict(id="d67q1", sec="11E", kind="drill", tech="TF", q=r"Find the equation of the tangent to each curve at the given point.",
  parts=[r"\(y=x^2-3x\) at \(x=4\)", r"\(y=\sqrt{2x+1}\) at \(x=4\)", r"\(y=e^{2x}\) at \(x=0\)", r"\(y=\log_e x\) at \(x=e\)"],
  chk=[("4**2-3*4+diff(x**2-3*x,x).subs(x,4)*(x-4)", "5*x-16"), ("3+diff(sqrt(2*x+1),x).subs(x,4)*(x-4)", "x/3+Rational(5,3)"),
       ("1+diff(exp(2*x),x).subs(x,0)*x", "2*x+1"), ("1+diff(log(x),x).subs(x,E)*(x-E)", "x/E")],
  s=A(r"\text{a}\quad&y(4)=4,\ y'=2x-3=5:\ y-4=5(x-4)\Rightarrow\boxed{y=5x-16}", r"\text{b}\quad&y(4)=3,\ y'=\frac{1}{\sqrt{2x+1}}=\frac13:\ \boxed{y=\tfrac13x+\tfrac53}",
      r"\text{c}\quad&y(0)=1,\ y'=2e^{2x}=2:\ \boxed{y=2x+1}", r"\text{d}\quad&y(e)=1,\ y'=\tfrac1x=\tfrac1e:\ y-1=\tfrac1e(x-e)\Rightarrow\boxed{y=\tfrac xe}")),
 dict(id="d67q2", sec="11E", kind="drill", tech="TF", q=r"Find the equation of the normal to each curve at the given point.",
  parts=[r"\(y=x^3\) at \((1,1)\)", r"\(y=\sin x\) at \((\pi,0)\)"],
  chk=[("-1/diff(x**3,x).subs(x,1)", "-Rational(1,3)"), ("-1/diff(sin(x),x).subs(x,pi)", "1")],
  s=A(r"\text{a}\quad&m_T=3,\ m_N=-\tfrac13:\ y-1=-\tfrac13(x-1)\Rightarrow\boxed{y=-\tfrac13x+\tfrac43}", r"\text{b}\quad&m_T=\cos\pi=-1,\ m_N=1:\ \boxed{y=x-\pi}")),
 dict(id="d67q3", sec="11E", kind="worded", tech="TF", q=r"Find the coordinates of the points on \(y=x^3-6x^2+10\) where the tangent is parallel to the line \(y=-9x+1\).",
  chk=[("solve(Eq(diff(x**3-6*x**2+10,x),-9),x)", "[1,3]"), ("(x**3-6*x**2+10).subs(x,3)", "-17")],
  s=A(r"3x^2-12x&=-9", r"x^2-4x+3&=0\Rightarrow(x-1)(x-3)=0", r"y(1)&=5,\quad y(3)=27-54+10=-17", r"&\boxed{(1,5)\text{ and }(3,-17)}")),
 dict(id="d67q4", sec="11E", kind="worded", tech="TF", q=r"The tangent to \(y=x^2+k\) at \(x=1\) passes through the origin. Find \(k\) and the equation of the tangent.",
  chk=[("solve((1+k)+2*(0-1),k)", "[1]")],
  s=A(r"\text{point }(1,1+k),\quad m&=2x=2", r"\text{tangent: }y&=(1+k)+2(x-1)=2x+k-1", r"\text{through }(0,0):\ k-1&=0\Rightarrow k=\boxed{1}", r"\text{tangent: }&\boxed{y=2x}")),
 dict(id="d67q5", sec="11E", kind="worded", tech="TF", q=r"Rates of change.",
  parts=[r"The volume of a sphere is \(V=\tfrac43\pi r^3\). Find the rate of change of \(V\) with respect to \(r\) when \(r=3\).",
         r"A ball's height, in metres, after \(t\) seconds is \(h(t)=20t-5t^2\). Find its velocity at \(t=1\), and its maximum height."],
  chk=[("diff(Rational(4,3)*pi*x**3,x).subs(x,3)", "36*pi"), ("diff(20*t-5*t**2,t).subs(t,1)", "10"), ("(20*t-5*t**2).subs(t,2)", "20")],
  s=A(r"\text{a}\quad\frac{dV}{dr}&=4\pi r^2=\boxed{36\pi}", r"\text{b}\quad h'(t)&=20-10t\Rightarrow h'(1)=\boxed{10\text{ m/s}}", r"h'(t)&=0\Rightarrow t=2,\quad h(2)=40-20=\boxed{20\text{ m}}")),
 dict(id="d67q6", sec="11F", kind="drill", tech="TF", q=r"Find the coordinates and nature of each stationary point.",
  parts=[r"\(y=x^2-6x+5\)", r"\(y=2x^3-3x^2-12x+1\)", r"\(y=x^4-4x^3\)"],
  chk=[("solve(diff(2*x**3-3*x**2-12*x+1,x),x)", "[-1,2]"), ("(2*x**3-3*x**2-12*x+1).subs(x,-1)", "8"), ("(2*x**3-3*x**2-12*x+1).subs(x,2)", "-19"),
       ("solve(diff(x**4-4*x**3,x),x)", "[0,3]"), ("(x**4-4*x**3).subs(x,3)", "-27")],
  s=A(r"\text{a}\quad&y'=2x-6=0\Rightarrow\boxed{(3,-4)\text{ local min}}",
      r"\text{b}\quad&y'=6(x-2)(x+1):\ \boxed{(-1,8)\text{ local max},\ (2,-19)\text{ local min}}",
      r"\text{c}\quad&y'=4x^2(x-3):\ \text{sign }-,-,+", r"&\boxed{(0,0)\text{ stationary point of inflection},\ (3,-27)\text{ local min}}")),
 dict(id="d67q7", sec="11F", kind="drill", tech="TF", q=r"Let \(f(x)=x^3-12x\). State the intervals on which \(f\) is strictly increasing and strictly decreasing.",
  chk=[("solve(diff(x**3-12*x,x),x)", "[-2,2]")],
  s=A(r"f'(x)&=3x^2-12=3(x-2)(x+2)", r"\text{strictly increasing on }&\boxed{(-\infty,-2]\text{ and }[2,\infty)}", r"\text{strictly decreasing on }&\boxed{[-2,2]}")),
 dict(id="d67q8", sec="11F", kind="drill", tech="TF", q=r"Find the stationary points of \(f(x)=x^2e^{x}\) and their nature.",
  chk=[("factor(diff(x**2*exp(x),x))", "x*(x+2)*exp(x)"), ("(x**2*exp(x)).subs(x,-2)", "4*exp(-2)")],
  s=A(r"f'(x)&=2xe^x+x^2e^x=x(x+2)e^x", r"x&=0\text{ or }-2\quad(e^x\ne0)", r"\text{sign: }&+\ (x\lt-2),\ -\ (-2\lt x\lt0),\ +\ (x\gt0)",
      r"&\boxed{\left(-2,\tfrac{4}{e^2}\right)\text{ local max},\ (0,0)\text{ local min}}")),
 dict(id="d67q9", sec="11F", kind="worded", tech="TF", q=r"Let \(f(x)=\dfrac{\log_e x}{x}\), \(x\gt0\). Find the stationary point and show it is a local maximum.",
  chk=[("diff(log(x)/x,x)", "(1-log(x))/x**2"), ("solve(1-log(x),x)", "[E]")],
  s=A(r"f'(x)&=\frac{\frac1x\cdot x-\log_ex}{x^2}=\frac{1-\log_ex}{x^2}", r"f'(x)&=0\Rightarrow\log_ex=1\Rightarrow x=e,\quad f(e)=\tfrac1e",
      r"x\lt e&:\ \log_ex\lt1,\ f'\gt0;\quad x\gt e:\ f'\lt0", r"&\boxed{\left(e,\tfrac1e\right)\text{ local max}}")),
 dict(id="d67q10", sec="11F", kind="worded", tech="TF", q=r"Let \(f:[0,2\pi]\to\mathbb{R},\ f(x)=\sin x+\cos x\). Find the coordinates of the stationary points and state their nature.",
  chk=[("solveset(diff(sin(x)+cos(x),x),x,Interval(0,2*pi))", "FiniteSet(pi/4,5*pi/4)"), ("sin(pi/4)+cos(pi/4)", "sqrt(2)")],
  s=A(r"f'(x)&=\cos x-\sin x=0\Rightarrow\tan x=1", r"x&=\tfrac\pi4,\ \tfrac{5\pi}4", r"f\left(\tfrac\pi4\right)&=\tfrac{2}{\sqrt2}=\sqrt2,\quad f\left(\tfrac{5\pi}4\right)=-\sqrt2",
      r"&\boxed{\left(\tfrac\pi4,\sqrt2\right)\text{ local max},\ \left(\tfrac{5\pi}4,-\sqrt2\right)\text{ local min}}")),
 dict(id="d67q11", sec="11F", kind="worded", tech="TF", q=r"The graph of \(f(x)=x^3+ax^2+bx\) has a stationary point at \((1,-2)\). Find \(a\) and \(b\).",
  chk=[("solve([1+a+b+2,3+2*a+b],[a,b])", "{a:0,b:-3}")],
  s=A(r"f(1)=-2:\ 1+a+b&=-2\Rightarrow a+b=-3", r"f'(1)=0:\ 3+2a+b&=0\Rightarrow2a+b=-3", r"\text{subtract: }a&=0,\ b=-3", r"&\boxed{a=0,\ b=-3}")),
 dict(id="d67q12", sec="11F", kind="worded", tech="TF", q=r"An open box is made from a \(12\) cm by \(12\) cm sheet by cutting an \(x\) cm square from each corner and folding up the sides.",
  parts=[r"Show that the volume is \(V=x(12-2x)^2\) and state the domain.", r"Find the value of \(x\) that gives the largest volume, and that volume."],
  chk=[("solve(diff(x*(12-2*x)**2,x),x)", "[2,6]"), ("(x*(12-2*x)**2).subs(x,2)", "128")],
  s=A(r"\text{a}\quad&\text{base }(12-2x)\times(12-2x),\ \text{height }x;\ \text{domain }(0,6)", r"\text{b}\quad\frac{dV}{dx}&=(12-2x)^2-4x(12-2x)=(12-2x)(12-6x)",
      r"&=0\Rightarrow x=2\ (x=6\text{ is not in the domain})", r"V'&\gt0\text{ for }x\lt2,\ V'\lt0\text{ for }2\lt x\lt6\Rightarrow\text{max}", r"&\boxed{x=2,\ V=2\times8^2=128\text{ cm}^3}")),
]))

# ---------------- Lesson 68: timed practice test ----------------
# min values add up to 50: the test's writing time.
L.append(dict(type="review", secs=[],
focus="Orientation Test prep, part 5 of 5: a full 50-minute technology-free practice test on differentiation, coordinate geometry, and domain and range, in the same conditions as the real test.",
summary=r"""<p><b>Conditions.</b> 5 minutes reading (no writing), then 50 minutes writing. No calculator, no notes; the VCAA formula sheet is allowed. 34 marks. Give exact answers and show working: in the real test most marks are for method.</p>
<p>Set a timer, use <b>Print this lesson</b> for a paper copy if you like, and don't open any answer until the time is up. Then mark it, tick what you got right, and mark everything else <i>Got wrong / redo</i> so it comes back in your redo pile. Each question's time is in its header: if you're far over on one, move on and come back.</p>""",
examples=[],
qs=[
 dict(id="d68q1", sec="Test", kind="drill", tech="TF", min=4, q=r"<b>Q1 (3 marks).</b>",
  parts=[r"Differentiate \(y=x^3e^{2x}\).", r"Let \(f(x)=\log_e(2x^2+1)\). Evaluate \(f'(1)\)."],
  chk=[("diff(x**3*exp(2*x),x)", "x**2*exp(2*x)*(3+2*x)"), ("diff(log(2*x**2+1),x).subs(x,1)", "Rational(4,3)")],
  s=A(r"\text{a}\quad&3x^2e^{2x}+2x^3e^{2x}=\boxed{x^2e^{2x}(2x+3)}&&\text{1 mark}", r"\text{b}\quad&f'(x)=\frac{4x}{2x^2+1}&&\text{1 mark}", r"&f'(1)=\boxed{\tfrac43}&&\text{1 mark}")),
 dict(id="d68q2", sec="Test", kind="drill", tech="TF", min=4, q=r"<b>Q2 (3 marks).</b> Let \(g(x)=\dfrac{2x+1}{x-3}\).",
  parts=[r"Find \(g'(x)\).", r"State the maximal domain of \(g'\) and explain why \(g\) has no stationary points."],
  chk=[("diff((2*x+1)/(x-3),x)", "-7/(x-3)**2")],
  s=A(r"\text{a}\quad g'(x)&=\frac{2(x-3)-(2x+1)}{(x-3)^2}=\boxed{\frac{-7}{(x-3)^2}}&&\text{2 marks}",
      r"\text{b}\quad&\boxed{\mathbb{R}\setminus\{3\}};\ \text{the numerator is }-7\ne0\text{, so }g'(x)\ne0&&\text{1 mark}")),
 dict(id="d68q3", sec="Test", kind="drill", tech="TF", min=3, q=r"<b>Q3 (2 marks).</b> Find \(\dfrac{d}{dx}\sin^2(3x)\) and evaluate it at \(x=\frac{\pi}{12}\).",
  chk=[("diff(sin(3*x)**2,x)", "3*sin(6*x)"), ("diff(sin(3*x)**2,x).subs(x,pi/12)", "3")],
  s=A(r"&2\sin(3x)\cos(3x)\cdot3=6\sin3x\cos3x=\boxed{3\sin(6x)}&&\text{1 mark}", r"&\text{at }x=\tfrac\pi{12}:\ 3\sin\tfrac\pi2=\boxed{3}&&\text{1 mark}")),
 dict(id="d68q4", sec="Test", kind="worded", tech="TF", min=6, q=r"<b>Q4 (4 marks).</b> Let \(A(-1,3)\) and \(B(5,-1)\).",
  parts=[r"Find the midpoint of \(AB\).", r"Find the equation of the perpendicular bisector of \(AB\).", r"The perpendicular bisector meets the \(y\)-axis at \(C\). Find the exact distance \(AC\)."],
  chk=[("Rational(3,2)*0-2", "-2"), ("sqrt((0+1)**2+(-2-3)**2)", "sqrt(26)"), ("sqrt((0-5)**2+(-2+1)**2)", "sqrt(26)")],
  s=A(r"\text{a}\quad&\left(\tfrac{-1+5}{2},\tfrac{3-1}{2}\right)=\boxed{(2,1)}&&\text{1 mark}", r"\text{b}\quad&m_{AB}=\frac{-1-3}{5+1}=-\tfrac23,\ m_\perp=\tfrac32&&\text{1 mark}",
      r"&y-1=\tfrac32(x-2)\Rightarrow\boxed{y=\tfrac32x-2}&&\text{1 mark}", r"\text{c}\quad&C=(0,-2),\ AC=\sqrt{1^2+5^2}=\boxed{\sqrt{26}}&&\text{1 mark}")),
 dict(id="d68q5", sec="Test", kind="worded", tech="TF", min=6, q=r"<b>Q5 (4 marks).</b>",
  parts=[r"State the maximal domain and the range of \(f(x)=\sqrt{9-x^2}\).", r"State the maximal domain and the range of \(h(x)=\log_e(x-1)+2\).", r"Find the range of \(g:[0,3)\to\mathbb{R},\ g(x)=(x-1)^2-4\)."],
  chk=[("continuous_domain(sqrt(9-x**2),x,S.Reals)", "Interval(-3,3)"), ("function_range(sqrt(9-x**2),x,Interval(-3,3))", "Interval(0,3)"),
       ("continuous_domain(log(x-1)+2,x,S.Reals)", "Interval.open(1,oo)"), ("function_range((x-1)**2-4,x,Interval.Ropen(0,3))", "Interval.Ropen(-4,0)")],
  s=A(r"\text{a}\quad&\text{domain }\boxed{[-3,3]},\ \text{range }\boxed{[0,3]}&&\text{1 mark}", r"\text{b}\quad&\text{domain }\boxed{(1,\infty)},\ \text{range }\boxed{\mathbb{R}}&&\text{1 mark}",
      r"\text{c}\quad&\text{min }-4\text{ at }x=1;\ g(0)=-3,\ g(3)=0\text{ not included}&&\text{1 mark}", r"&\boxed{[-4,0)}&&\text{1 mark}")),
 dict(id="d68q6", sec="Test", kind="worded", tech="TF", min=6, q=r"<b>Q6 (4 marks).</b> Let \(f(x)=x\log_e x\), \(x\gt0\).",
  parts=[r"Find the equation of the tangent to the graph of \(f\) at \(x=e\).", r"Find where this tangent crosses the \(x\)-axis.", r"Find the equation of the normal to the graph of \(f\) at \(x=e\)."],
  chk=[("diff(x*log(x),x).subs(x,E)", "2"), ("solve(2*x-E,x)", "[E/2]")],
  s=A(r"\text{a}\quad&f(e)=e,\ f'(x)=\log_ex+1\Rightarrow f'(e)=2&&\text{1 mark}", r"&y-e=2(x-e)\Rightarrow\boxed{y=2x-e}&&\text{1 mark}",
      r"\text{b}\quad&2x-e=0\Rightarrow\boxed{x=\tfrac e2}&&\text{1 mark}", r"\text{c}\quad&y-e=-\tfrac12(x-e)\Rightarrow\boxed{y=-\tfrac12x+\tfrac{3e}2}&&\text{1 mark}")),
 dict(id="d68q7", sec="Test", kind="worded", tech="TF", min=8, q=r"<b>Q7 (5 marks).</b> Let \(f(x)=x^3-3x^2+4\).",
  parts=[r"Find the coordinates of the stationary points and state their nature.", r"State the interval on which \(f\) is strictly decreasing.", r"Show that \(f(x)=(x+1)(x-2)^2\) and hence state the \(x\)-intercepts."],
  chk=[("solve(diff(x**3-3*x**2+4,x),x)", "[0,2]"), ("expand((x+1)*(x-2)**2)", "x**3-3*x**2+4")],
  s=A(r"\text{a}\quad&f'(x)=3x^2-6x=3x(x-2)=0\Rightarrow x=0,2&&\text{1 mark}", r"&f(0)=4,\ f(2)=8-12+4=0;\ \text{sign }+,-,+&&",
      r"&\boxed{(0,4)\text{ local max},\ (2,0)\text{ local min}}&&\text{2 marks}", r"\text{b}\quad&\boxed{[0,2]}&&\text{1 mark}",
      r"\text{c}\quad&(x+1)(x^2-4x+4)=x^3-3x^2+4;\ \boxed{x=-1,\ x=2}&&\text{1 mark}")),
 dict(id="d68q8", sec="Test", kind="worded", tech="TF", min=6, q=r"<b>Q8 (4 marks).</b> A differentiable function \(f\) has \(f(2)=3\) and \(f'(2)=-2\). Find the derivative at \(x=2\) of",
  parts=[r"\(x^2f(x)\)", r"\(e^{f(x)}\)", r"\(\dfrac{f(x)}{x}\)"],
  chk=[("2*2*3+2**2*(-2)", "4"), ("-2*exp(3)", "-2*exp(3)"), ("(-2*2-3)/Integer(2)**2", "-Rational(7,4)")],
  s=A(r"\text{a}\quad&2xf(x)+x^2f'(x)\Rightarrow12-8=\boxed{4}&&\text{1 mark}", r"\text{b}\quad&f'(x)e^{f(x)}\Rightarrow\boxed{-2e^{3}}&&\text{1 mark}",
      r"\text{c}\quad&\frac{xf'(x)-f(x)}{x^2}\Rightarrow\frac{-4-3}{4}=\boxed{-\tfrac74}&&\text{2 marks}")),
 dict(id="d68q9", sec="Test", kind="worded", tech="TF", min=7, q=r"<b>Q9 (5 marks).</b> Let \(f(x)=e^{2x}-4e^{x}\).",
  parts=[r"Find \(f'(x)\).", r"Find the exact coordinates of the stationary point and state its nature.", r"State the range of \(f\).", r"Find the equation of the tangent at \(x=0\)."],
  chk=[("solve(diff(exp(2*x)-4*exp(x),x),x)", "[log(2)]"), ("(exp(2*x)-4*exp(x)).subs(x,log(2))", "-4"),
       ("function_range(exp(2*x)-4*exp(x),x,S.Reals)", "Interval(-4,oo)"), ("-3+diff(exp(2*x)-4*exp(x),x).subs(x,0)*x", "-2*x-3")],
  s=A(r"\text{a}\quad&\boxed{f'(x)=2e^{2x}-4e^{x}}&&\text{1 mark}", r"\text{b}\quad&2e^x(e^x-2)=0\Rightarrow e^x=2\Rightarrow x=\log_e2&&",
      r"&f(\log_e2)=4-8=-4;\ f'\lt0\text{ then }\gt0\Rightarrow\boxed{(\log_e2,-4)\text{ local min}}&&\text{2 marks}",
      r"\text{c}\quad&\boxed{[-4,\infty)}&&\text{1 mark}", r"\text{d}\quad&f(0)=-3,\ f'(0)=-2\Rightarrow\boxed{y=-2x-3}&&\text{1 mark}")),
]))


# ---------------- checks and output ----------------
x, t = sympy.Symbol('x', real=True), sympy.Symbol('t', real=True)
NS = dict(vars(sympy)); NS.update(x=x, t=t, a=sympy.Symbol('a'), b=sympy.Symbol('b'), k=sympy.Symbol('k'),
                                  continuous_domain=continuous_domain, function_range=function_range)


def check(lhs, rhs, where):
    L, R = eval(lhs, NS), eval(rhs, NS)
    if isinstance(L, sympy.Set) or isinstance(R, sympy.Set):
        ok = L == R
    elif isinstance(L, dict):
        ok = L == R
    elif isinstance(L, (list, tuple)):
        ok = len(L) == len(R) and all(sympy.simplify(p - q) == 0 for p, q in zip(sorted(L, key=sympy.default_sort_key), sorted(map(sympy.sympify, R), key=sympy.default_sort_key)))
    else:
        ok = sympy.simplify(sympy.sympify(L) - sympy.sympify(R)) == 0
    assert ok, f'answer check failed at {where}: {lhs} = {L}, expected {rhs}'


days, nchk, ids = [], 0, set()
for j, les in enumerate(L):
    n = FIRST + j
    assert les['type'] in ('learn', 'review') and all(s in SECTIONS for s in les['secs']), n
    if les['type'] == 'learn':
        assert len(les['examples']) == 3, n
    qs = []
    for i, q in enumerate(les['qs'], 1):
        q = dict(q)
        assert q['id'] == f'd{n}q{i}' and q['id'] not in ids, q['id']  # true when written; never renumber after release
        ids.add(q['id'])
        assert q['kind'] in ('drill', 'worded', 'mc', 'ext') and q['tech'] == 'TF', q['id']
        assert q['kind'] != 'mc' or len(q['opts']) == 5, q['id']
        assert q.get('chk'), q['id'] + ': every answer needs a SymPy check'
        for lhs, rhs in q.pop('chk'):
            check(lhs, rhs, q['id']); nchk += 1
        qs.append(q)
    days.append(dict(d=n, type=les['type'], ch=int(CH), secs=les['secs'], focus=les['focus'], est=0, refs='',
                     summary=les['summary'], examples=les['examples'], qs=qs))
test = days[-1]
assert sum(q['min'] for q in test['qs']) == 50, 'the practice test should fill 50 minutes'

# KaTeX treats < and > inside maths as HTML in this page: use \lt and \gt.
for s in re.findall(r'\\\((.*?)\\\)|\\\[(.*?)\\\]', json.dumps(days), flags=re.S):
    assert not re.search(r'[<>]', ''.join(s)), s

js = ('// Generated by src/methods/testprep.py: do not edit by hand.\n'
      f'DATA.chapters[{json.dumps(CH)}]={json.dumps(CHAPTER)};\n'
      f'Object.assign(DATA.sections,{json.dumps(SECTIONS, ensure_ascii=False)});\n'
      f'if(DATA.days.length!=={FIRST - 1})throw new Error("testprep.js expects {FIRST - 1} lessons before it");\n'
      f'DATA.days.push(...{json.dumps(days, ensure_ascii=False)});\n')
open(os.path.join(here, 'testprep.js'), 'w', encoding='utf-8').write(js)
print(f'testprep.js: lessons {FIRST}-{FIRST + len(days) - 1}, {sum(len(d["qs"]) for d in days)} questions, {nchk} answer checks passed')
