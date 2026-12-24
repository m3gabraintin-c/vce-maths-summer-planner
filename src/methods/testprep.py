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
  s=(r"<p><b>a.</b></p>\[\begin{aligned}m&=\frac{y_2-y_1}{x_2-x_1}\\&=\frac{5-(-3)}{6-2}\\&=\frac84\\&=\boxed{2}\end{aligned}\]"
   r"<p><b>b.</b></p>\[\begin{aligned}M&=\left(\frac{x_1+x_2}{2},\frac{y_1+y_2}{2}\right)\\&=\left(\frac{2+6}{2},\frac{-3+5}{2}\right)\\&=\boxed{(4,1)}\end{aligned}\]"
   r"<p><b>c.</b></p>\[\begin{aligned}AB&=\sqrt{(x_2-x_1)^2+(y_2-y_1)^2}\\&=\sqrt{4^2+8^2}\\&=\sqrt{80}\\&=\boxed{4\sqrt5}&&\text{$\sqrt{80}=\sqrt{16\times5}$}\end{aligned}\]")),
 dict(id="d64q2", sec="11A", kind="drill", tech="TF", q=r"Find the equation of the line",
  parts=[r"through \((-2,5)\), parallel to \(3x+y=4\)", r"through \((4,-1)\), perpendicular to \(y=2x-7\)", r"with \(x\)-intercept \(3\) and \(y\)-intercept \(-6\)"],
  chk=[("-3*(-2)-1", "5"), ("-Rational(1,2)*4+1", "-1"), ("2*(-Rational(1,2))", "-1"), ("2*3-6", "0")],
  s=(r"<p>Use \(y-y_1=m(x-x_1)\).</p>"
   r"<p><b>a.</b></p>\[\begin{aligned}3x+y=4\ &\Rightarrow\ y=-3x+4\\m&=-3&&\text{parallel lines have equal gradients}\\y-5&=-3(x-(-2))\\y-5&=-3x-6\\&\boxed{y=-3x-1}\end{aligned}\]"
   r"<p><b>b.</b></p>\[\begin{aligned}m&=-\tfrac12&&\text{negative reciprocal of 2}\\y-(-1)&=-\tfrac12(x-4)\\y+1&=-\tfrac12x+2\\&\boxed{y=-\tfrac12x+1}\end{aligned}\]"
   r"<p><b>c.</b></p><p>The line passes through \((3,0)\) and \((0,-6)\).</p>\[\begin{aligned}m&=\frac{0-(-6)}{3-0}=2\\c&=-6&&\text{$y$-intercept}\\&\boxed{y=2x-6}\end{aligned}\]")),
 dict(id="d64q3", sec="11A", kind="worded", tech="TF", q=r"The line through \(P(1,2)\) and \(Q(k,8)\) is perpendicular to the line \(2x+3y=6\). Find \(k\).",
  chk=[("solve(Eq((8-2)/(k-1),Rational(3,2)),k)", "[5]")],
  s=(r"\[\begin{aligned}2x+3y&=6\\y&=-\tfrac23x+2&&\text{gradient $-\frac23$}\\m_{PQ}&=\tfrac32&&\text{perpendicular: negative reciprocal}\\\frac{8-2}{k-1}&=\frac32&&\text{gradient formula}\\12&=3(k-1)\\k-1&=4\\k&=\boxed{5}\end{aligned}\]")),
 dict(id="d64q4", sec="11A", kind="drill", tech="TF", q=r"Angles of inclination.",
  parts=[r"Find the angle the line \(y=\sqrt3x+2\) makes with the positive \(x\)-axis.", r"Find the equation of the line through the origin that makes an angle of \(135^\circ\) with the positive \(x\)-axis."],
  chk=[("atan(sqrt(3))", "pi/3"), ("tan(3*pi/4)", "-1")],
  s=(r"<p>Use \(m=\tan\theta\).</p>"
   r"<p><b>a.</b></p>\[\begin{aligned}m&=\sqrt3\\\tan\theta&=\sqrt3\\\theta&=\boxed{60^\circ}\end{aligned}\]"
   r"<p><b>b.</b></p>\[\begin{aligned}m&=\tan135^\circ\\&=-\tan45^\circ=-1\\y&=mx&&\text{passes through the origin}\\&\boxed{y=-x}\end{aligned}\]")),
 dict(id="d64q5", sec="11A", kind="worded", tech="TF", q=r"The points are \(A(-2,1)\), \(B(4,3)\) and \(C(3,6)\).",
  parts=[r"Show that the triangle \(ABC\) has a right angle at \(B\).", r"Find the area of triangle \(ABC\)."],
  chk=[("Rational(3-1,4+2)*Rational(6-3,3-4)", "-1"), ("sqrt(6**2+2**2)*sqrt(1**2+3**2)/2", "10")],
  s=(r"<p><b>a.</b></p>\[\begin{aligned}m_{AB}&=\frac{3-1}{4-(-2)}=\frac26=\frac13\\m_{BC}&=\frac{6-3}{3-4}=-3\\m_{AB}\times m_{BC}&=\tfrac13\times(-3)=-1\end{aligned}\]<p>The product is \(-1\), so \(AB\) is perpendicular to \(BC\) and there is a right angle at \(B\), as required.</p>"
   r"<p><b>b.</b></p><p>\(AB\) and \(BC\) are the base and height.</p>\[\begin{aligned}AB&=\sqrt{6^2+2^2}=\sqrt{40}\\BC&=\sqrt{(-1)^2+3^2}=\sqrt{10}\\\text{area}&=\tfrac12\times AB\times BC\\&=\tfrac12\sqrt{40}\sqrt{10}\\&=\tfrac12\sqrt{400}\\&=\boxed{10}\end{aligned}\]")),
 dict(id="d64q6", sec="11B", kind="drill", tech="TF", q=r"State the maximal domain of each function.",
  parts=[r"\(f(x)=\sqrt{2x-5}\)", r"\(g(x)=\dfrac{1}{x^2-9}\)", r"\(h(x)=\log_e(3-x)\)", r"\(k(x)=\sqrt{x+4}+\dfrac1x\)"],
  chk=[("continuous_domain(sqrt(2*x-5),x,S.Reals)", "Interval(Rational(5,2),oo)"),
       ("continuous_domain(1/(x**2-9),x,S.Reals)", "S.Reals-FiniteSet(-3,3)"),
       ("continuous_domain(log(3-x),x,S.Reals)", "Interval.open(-oo,3)"),
       ("continuous_domain(sqrt(x+4)+1/x,x,S.Reals)", "Union(Interval.Ropen(-4,0),Interval.open(0,oo))")],
  s=(r"<p><b>a.</b></p>\[\begin{aligned}2x-5&\ge0&&\text{cannot take the square root of a negative}\\x&\ge\tfrac52\\&\boxed{\left[\tfrac52,\infty\right)}\end{aligned}\]"
   r"<p><b>b.</b></p>\[\begin{aligned}x^2-9&\ne0&&\text{denominator cannot be zero}\\x&\ne\pm3\\&\boxed{\mathbb{R}\setminus\{-3,3\}}\end{aligned}\]"
   r"<p><b>c.</b></p>\[\begin{aligned}3-x&\gt0&&\text{log of a positive number only}\\x&\lt3\\&\boxed{(-\infty,3)}\end{aligned}\]"
   r"<p><b>d.</b></p>\[\begin{aligned}x+4\ge0\ &\Rightarrow\ x\ge-4&&\text{square root}\\x&\ne0&&\text{denominator}\end{aligned}\]<p>Both conditions must hold:</p>\[\begin{aligned}&\boxed{[-4,0)\cup(0,\infty)}\end{aligned}\]")),
 dict(id="d64q7", sec="11B", kind="drill", tech="TF", q=r"State the range of each function, defined on its maximal domain.",
  parts=[r"\(y=(x-1)^2+3\)", r"\(y=2e^{x}-1\)", r"\(y=3-\sqrt{x+2}\)", r"\(y=\dfrac{1}{x-2}+4\)", r"\(y=2\sin(x)+1\)"],
  chk=[("function_range((x-1)**2+3,x,S.Reals)", "Interval(3,oo)"), ("function_range(2*exp(x)-1,x,S.Reals)", "Interval.open(-1,oo)"),
       ("function_range(3-sqrt(x+2),x,Interval(-2,oo))", "Interval(-oo,3)"), ("function_range(1/(x-2)+4,x,S.Reals-FiniteSet(2))", "S.Reals-FiniteSet(4)"),
       ("function_range(2*sin(x)+1,x,S.Reals)", "Interval(-1,3)")],
  s=(r"<p><b>a.</b></p>\[\begin{aligned}(x-1)^2&\ge0\\(x-1)^2+3&\ge3&&\text{minimum at the turning point $(1,3)$}\\&\boxed{[3,\infty)}\end{aligned}\]"
   r"<p><b>b.</b></p>\[\begin{aligned}2e^x&\gt0\\2e^x-1&\gt-1&&\text{asymptote $y=-1$ is never reached}\\&\boxed{(-1,\infty)}\end{aligned}\]"
   r"<p><b>c.</b></p>\[\begin{aligned}\sqrt{x+2}&\ge0\\3-\sqrt{x+2}&\le3&&\text{maximum at the endpoint $(-2,3)$}\\&\boxed{(-\infty,3]}\end{aligned}\]"
   r"<p><b>d.</b></p>\[\begin{aligned}\frac{1}{x-2}&\ne0\\\frac{1}{x-2}+4&\ne4&&\text{asymptote $y=4$}\\&\boxed{\mathbb{R}\setminus\{4\}}\end{aligned}\]"
   r"<p><b>e.</b></p>\[\begin{aligned}-1\le\sin(x)&\le1\\-2\le2\sin(x)&\le2\\-1\le2\sin(x)+1&\le3\\&\boxed{[-1,3]}\end{aligned}\]")),
 dict(id="d64q8", sec="11B", kind="worded", tech="TF", q=r"Let \(f:[-2,3)\to\mathbb{R},\ f(x)=x^2+2x-3\). Find the range of \(f\).",
  chk=[("function_range(x**2+2*x-3,x,Interval.Ropen(-2,3))", "Interval.Ropen(-4,12)")],
  s=(r"<p>Find the turning point:</p>\[\begin{aligned}f(x)&=x^2+2x-3\\&=(x+1)^2-4&&\text{complete the square}\end{aligned}\]<p>The turning point is \((-1,-4)\), and \(x=-1\) is in the domain, so the minimum value is \(-4\).</p><p>Find the endpoints:</p>\[\begin{aligned}f(-2)&=4-4-3=-3&&\text{included}\\f(3)&=9+6-3=12&&\text{not included}\\\text{range}&=\boxed{[-4,12)}\end{aligned}\]")),
 dict(id="d64q9", sec="11B", kind="worded", tech="TF", q=r"Let \(f(x)=\log_e(x+3)-1\).",
  parts=[r"State the maximal domain and the range of \(f\).", r"Find the exact \(x\)-intercept and \(y\)-intercept of the graph."],
  chk=[("continuous_domain(log(x+3)-1,x,S.Reals)", "Interval.open(-3,oo)"), ("solve(log(x+3)-1,x)", "[E-3]")],
  s=(r"<p><b>a.</b></p>\[\begin{aligned}x+3&\gt0&&\text{log of a positive number only}\\x&\gt-3\\\text{domain}&=\boxed{(-3,\infty)}\end{aligned}\]<p>A log function takes every real value, and subtracting \(1\) does not change that.</p>\[\begin{aligned}\text{range}&=\boxed{\mathbb{R}}\end{aligned}\]"
   r"<p><b>b.</b></p><p>\(x\)-intercept, \(f(x)=0\):</p>\[\begin{aligned}\log_e(x+3)-1&=0\\\log_e(x+3)&=1\\x+3&=e\\x&=e-3\\&\boxed{(e-3,0)}\end{aligned}\]<p>\(y\)-intercept, \(x=0\):</p>\[\begin{aligned}f(0)&=\log_e(0+3)-1\\&\boxed{(0,\log_e3-1)}\end{aligned}\]")),
 dict(id="d64q10", sec="11B", kind="worded", tech="TF", q=r"Let \(g:(0,\pi]\to\mathbb{R},\ g(x)=2\cos(x)+1\). Find the range of \(g\).",
  chk=[("function_range(2*cos(x)+1,x,Interval.Lopen(0,pi))", "Interval.Ropen(-1,3)")],
  s=(r"<p>For \(x\in(0,\pi]\), \(\cos x\) decreases from \(1\) to \(-1\). \(\cos0=1\) is not reached, because \(x=0\) is not in the domain.</p>\[\begin{aligned}-1\le\cos x&\lt1\\-2\le2\cos x&\lt2\\-1\le2\cos x+1&\lt3\\\text{range}&=\boxed{[-1,3)}\end{aligned}\]")),
 dict(id="d64q11", sec="11B", kind="mc", tech="TF", q=r"The maximal domain of \(y=\dfrac{1}{\sqrt{4-x^2}}\) is",
  opts=[r"\((-2,2)\)", r"\([-2,2]\)", r"\(\mathbb{R}\setminus\{-2,2\}\)", r"\((-\infty,-2)\cup(2,\infty)\)", r"\((0,2)\)"],
  chk=[("continuous_domain(1/sqrt(4-x**2),x,S.Reals)", "Interval.open(-2,2)")],
  s=(r"<p>The expression under the square root must be positive. It cannot be zero, because it is also in the denominator.</p>\[\begin{aligned}4-x^2&\gt0\\x^2&\lt4\\-2&\lt x\lt2\end{aligned}\]<p>\(\boxed{\text{A}}\)</p>")),
 dict(id="d64q12", sec="11A", kind="worded", tech="TF", q=r"The line \(y=mx+2\) is perpendicular to the line through \((1,4)\) and \((5,6)\).",
  parts=[r"Find \(m\).", r"Find the point where the two lines meet."],
  chk=[("solve(Eq(-2*x+2,x/2+Rational(7,2)),x)", "[-Rational(3,5)]"), ("-2*(-Rational(3,5))+2", "Rational(16,5)")],
  s=(r"<p><b>a.</b></p>\[\begin{aligned}\text{gradient}&=\frac{6-4}{5-1}=\frac12\\m&=-\frac{1}{1/2}&&\text{perpendicular: negative reciprocal}\\&=\boxed{-2}\end{aligned}\]"
   r"<p><b>b.</b></p><p>Equation of the line through \((1,4)\) and \((5,6)\):</p>\[\begin{aligned}y-4&=\tfrac12(x-1)\\y&=\tfrac12x+\tfrac72\end{aligned}\]<p>Set the two equations equal:</p>\[\begin{aligned}-2x+2&=\tfrac12x+\tfrac72\\-\tfrac52x&=\tfrac32\\x&=-\tfrac35\\y&=-2\left(-\tfrac35\right)+2=\tfrac{16}5\\&\boxed{\left(-\tfrac35,\tfrac{16}5\right)}\end{aligned}\]")),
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
  s=(r"<p>Write each one as a power, then use the chain rule.</p>"
   r"<p><b>a.</b></p>\[\begin{aligned}\frac{d}{dx}(4x-3)^5&=5(4x-3)^4\cdot4&&\text{inside derivative 4}\\&=\boxed{20(4x-3)^4}\end{aligned}\]"
   r"<p><b>b.</b></p>\[\begin{aligned}\sqrt{1-2x^2}&=(1-2x^2)^{\frac12}\\\frac{d}{dx}(1-2x^2)^{\frac12}&=\tfrac12(1-2x^2)^{-\frac12}\cdot(-4x)\\&=-2x(1-2x^2)^{-\frac12}\\&=\boxed{-\frac{2x}{\sqrt{1-2x^2}}}\end{aligned}\]"
   r"<p><b>c.</b></p>\[\begin{aligned}\frac{3}{(2x+1)^2}&=3(2x+1)^{-2}\\\frac{d}{dx}\,3(2x+1)^{-2}&=3\cdot(-2)(2x+1)^{-3}\cdot2\\&=\boxed{-\frac{12}{(2x+1)^3}}\end{aligned}\]"
   r"<p><b>d.</b></p>\[\begin{aligned}\frac{d}{dx}(x^2+1)^{\frac32}&=\tfrac32(x^2+1)^{\frac12}\cdot2x\\&=\boxed{3x\sqrt{x^2+1}}\end{aligned}\]")),
 dict(id="d65q2", sec="11C", kind="drill", tech="TF", q=r"Differentiate using the product rule. Factorise your answers.",
  parts=[r"\(x^3(x-2)^2\)", r"\((x+1)\sqrt{2x+3}\)", r"\((2x-1)^3(x+4)^2\)"],
  chk=[("diff(x**3*(x-2)**2,x)", "x**2*(x-2)*(5*x-6)"), ("diff((x+1)*sqrt(2*x+3),x)", "(3*x+4)/sqrt(2*x+3)"),
       ("diff((2*x-1)**3*(x+4)**2,x)", "2*(2*x-1)**2*(x+4)*(5*x+11)")],
  s=(r"<p>Product rule: \((uv)'=u'v+uv'\).</p>"
   r"<p><b>a.</b></p>\[\begin{aligned}u&=x^3,\quad u'=3x^2\\v&=(x-2)^2,\quad v'=2(x-2)\\\frac{dy}{dx}&=3x^2(x-2)^2+2x^3(x-2)\\&=x^2(x-2)\big[3(x-2)+2x\big]&&\text{common factor}\\&=\boxed{x^2(x-2)(5x-6)}\end{aligned}\]"
   r"<p><b>b.</b></p>\[\begin{aligned}u&=x+1,\quad u'=1\\v&=(2x+3)^{\frac12},\quad v'=\tfrac12(2x+3)^{-\frac12}\cdot2=\frac{1}{\sqrt{2x+3}}\\\frac{dy}{dx}&=\sqrt{2x+3}+\frac{x+1}{\sqrt{2x+3}}\\&=\frac{(2x+3)+(x+1)}{\sqrt{2x+3}}&&\text{common denominator}\\&=\boxed{\frac{3x+4}{\sqrt{2x+3}}}\end{aligned}\]"
   r"<p><b>c.</b></p>\[\begin{aligned}u&=(2x-1)^3,\quad u'=3(2x-1)^2\cdot2=6(2x-1)^2\\v&=(x+4)^2,\quad v'=2(x+4)\\\frac{dy}{dx}&=6(2x-1)^2(x+4)^2+2(2x-1)^3(x+4)\\&=2(2x-1)^2(x+4)\big[3(x+4)+(2x-1)\big]&&\text{common factor}\\&=\boxed{2(2x-1)^2(x+4)(5x+11)}\end{aligned}\]")),
 dict(id="d65q3", sec="11C", kind="drill", tech="TF", q=r"Differentiate using the quotient rule.",
  parts=[r"\(\dfrac{x}{x+2}\)", r"\(\dfrac{x^2-1}{x^2+1}\)", r"\(\dfrac{3x+1}{\sqrt x}\)"],
  chk=[("diff(x/(x+2),x)", "2/(x+2)**2"), ("diff((x**2-1)/(x**2+1),x)", "4*x/(x**2+1)**2"), ("diff((3*x+1)/sqrt(x),x).subs(x,4)", "Rational(11,16)")],
  s=(r"<p>Quotient rule: \(\left(\dfrac uv\right)'=\dfrac{u'v-uv'}{v^2}\).</p>"
   r"<p><b>a.</b></p>\[\begin{aligned}u&=x,\ u'=1;\quad v=x+2,\ v'=1\\\frac{dy}{dx}&=\frac{1(x+2)-x(1)}{(x+2)^2}\\&=\boxed{\frac{2}{(x+2)^2}}\end{aligned}\]"
   r"<p><b>b.</b></p>\[\begin{aligned}u&=x^2-1,\ u'=2x;\quad v=x^2+1,\ v'=2x\\\frac{dy}{dx}&=\frac{2x(x^2+1)-(x^2-1)(2x)}{(x^2+1)^2}\\&=\frac{2x^3+2x-2x^3+2x}{(x^2+1)^2}&&\text{expand}\\&=\boxed{\frac{4x}{(x^2+1)^2}}\end{aligned}\]"
   r"<p><b>c.</b></p>\[\begin{aligned}u&=3x+1,\ u'=3;\quad v=\sqrt x,\ v'=\frac{1}{2\sqrt x}\\\frac{dy}{dx}&=\frac{3\sqrt x-(3x+1)\cdot\frac{1}{2\sqrt x}}{x}&&\text{$(\sqrt x)^2=x$}\\&=\frac{6x-(3x+1)}{2x\sqrt x}&&\text{multiply top and bottom by $2\sqrt x$}\\&=\boxed{\frac{3x-1}{2x^{\frac32}}}\end{aligned}\]")),
 dict(id="d65q4", sec="11C", kind="worded", tech="TF", q=r"Let \(f(x)=x\sqrt{4-x}\), \(x\le4\).",
  parts=[r"Show that \(f'(x)=\dfrac{8-3x}{2\sqrt{4-x}}\).", r"Evaluate \(f'(3)\).", r"Find the \(x\)-value where \(f'(x)=0\)."],
  chk=[("diff(x*sqrt(4-x),x)", "(8-3*x)/(2*sqrt(4-x))"), ("((8-3*x)/(2*sqrt(4-x))).subs(x,3)", "-Rational(1,2)")],
  s=(r"<p><b>a.</b></p>\[\begin{aligned}u&=x,\quad u'=1\\v&=(4-x)^{\frac12},\quad v'=\tfrac12(4-x)^{-\frac12}\cdot(-1)=\frac{-1}{2\sqrt{4-x}}\\f'(x)&=\sqrt{4-x}-\frac{x}{2\sqrt{4-x}}&&\text{product rule}\\&=\frac{2(4-x)-x}{2\sqrt{4-x}}&&\text{common denominator}\\&=\frac{8-3x}{2\sqrt{4-x}}&&\text{as required}\end{aligned}\]"
   r"<p><b>b.</b></p>\[\begin{aligned}f'(3)&=\frac{8-3(3)}{2\sqrt{4-3}}\\&=\boxed{-\tfrac12}\end{aligned}\]"
   r"<p><b>c.</b></p>\[\begin{aligned}8-3x&=0&&\text{numerator zero}\\x&=\boxed{\tfrac83}\end{aligned}\]")),
 dict(id="d65q5", sec="11C", kind="worded", tech="TF", q=r"Functions \(f\) and \(g\) are differentiable with \(f(1)=2\), \(f'(1)=3\), \(g(1)=-1\), \(g'(1)=4\) and \(f'(-1)=5\). Find the value at \(x=1\) of the derivative of",
  parts=[r"\(f(x)g(x)\)", r"\(\dfrac{f(x)}{g(x)}\)", r"\(f(g(x))\)", r"\([f(x)]^3\)"],
  chk=[("3*(-1)+2*4", "5"), ("(3*(-1)-2*4)/(-1)**2", "-11"), ("5*4", "20"), ("3*2**2*3", "36")],
  s=(r"<p><b>a.</b></p>\[\begin{aligned}\frac{d}{dx}(fg)&=f'(1)g(1)+f(1)g'(1)&&\text{product rule}\\&=3(-1)+2(4)\\&=\boxed{5}\end{aligned}\]"
   r"<p><b>b.</b></p>\[\begin{aligned}\frac{d}{dx}\left(\frac fg\right)&=\frac{f'(1)g(1)-f(1)g'(1)}{[g(1)]^2}&&\text{quotient rule}\\&=\frac{3(-1)-2(4)}{(-1)^2}\\&=\boxed{-11}\end{aligned}\]"
   r"<p><b>c.</b></p>\[\begin{aligned}\frac{d}{dx}f(g(x))&=f'(g(1))\cdot g'(1)&&\text{chain rule}\\&=f'(-1)\times4&&\text{$g(1)=-1$}\\&=5\times4\\&=\boxed{20}\end{aligned}\]"
   r"<p><b>d.</b></p>\[\begin{aligned}\frac{d}{dx}[f(x)]^3&=3[f(1)]^2\cdot f'(1)&&\text{chain rule}\\&=3(2)^2(3)\\&=\boxed{36}\end{aligned}\]")),
 dict(id="d65q6", sec="11C", kind="worded", tech="TF", q=r"Show that \(\dfrac{d}{dx}\left(\dfrac{x-1}{x+1}\right)^2=\dfrac{4(x-1)}{(x+1)^3}\).",
  chk=[("diff(((x-1)/(x+1))**2,x)", "4*(x-1)/(x+1)**3")],
  s=(r"<p>Differentiate the inside function with the quotient rule:</p>\[\begin{aligned}\frac{d}{dx}\left(\frac{x-1}{x+1}\right)&=\frac{1(x+1)-(x-1)(1)}{(x+1)^2}\\&=\frac{2}{(x+1)^2}\end{aligned}\]<p>Then use the chain rule:</p>\[\begin{aligned}\frac{d}{dx}\left(\frac{x-1}{x+1}\right)^2&=2\left(\frac{x-1}{x+1}\right)\cdot\frac{2}{(x+1)^2}\\&=\frac{4(x-1)}{(x+1)^3}&&\text{as required}\end{aligned}\]")),
 dict(id="d65q7", sec="11C", kind="drill", tech="TF", q=r"Let \(y=\dfrac{x^2}{x-1}\), \(x\ne1\). Find \(\dfrac{dy}{dx}\) and the values of \(x\) where \(\dfrac{dy}{dx}=0\).",
  chk=[("diff(x**2/(x-1),x)", "x*(x-2)/(x-1)**2"), ("solve(diff(x**2/(x-1),x),x)", "[0,2]")],
  s=(r"\[\begin{aligned}u&=x^2,\ u'=2x;\quad v=x-1,\ v'=1\\\frac{dy}{dx}&=\frac{2x(x-1)-x^2(1)}{(x-1)^2}&&\text{quotient rule}\\&=\frac{x^2-2x}{(x-1)^2}\\&=\boxed{\frac{x(x-2)}{(x-1)^2}}\end{aligned}\]<p>Set the numerator equal to zero:</p>\[\begin{aligned}x(x-2)&=0\end{aligned}\]<p>\(\boxed{x=0\text{ or }x=2}\)</p>")),
 dict(id="d65q8", sec="11C", kind="drill", tech="TF", q=r"Let \(f(x)=(x^2+1)^3\). Find \(f'(x)\), \(f'(1)\) and \(f'(-1)\).",
  chk=[("diff((x**2+1)**3,x)", "6*x*(x**2+1)**2"), ("diff((x**2+1)**3,x).subs(x,1)", "24"), ("diff((x**2+1)**3,x).subs(x,-1)", "-24")],
  s=(r"\[\begin{aligned}f'(x)&=3(x^2+1)^2\cdot2x&&\text{chain rule}\\&=\boxed{6x(x^2+1)^2}\\f'(1)&=6(1)(1+1)^2=6\times4\\&=\boxed{24}\\f'(-1)&=6(-1)(1+1)^2=-6\times4\\&=\boxed{-24}\end{aligned}\]")),
 dict(id="d65q9", sec="11C", kind="worded", tech="TF", q=r"Let \(y=(ax+1)^3\), where \(a\) is a constant. The gradient of the graph at \(x=0\) is \(12\). Find \(a\).",
  chk=[("solve(Eq(diff((a*x+1)**3,x).subs(x,0),12),a)", "[4]")],
  s=(r"\[\begin{aligned}\frac{dy}{dx}&=3(ax+1)^2\cdot a&&\text{chain rule}\\&=3a(ax+1)^2\\x=0:\quad\frac{dy}{dx}&=3a(0+1)^2=3a\\3a&=12\\a&=\boxed{4}\end{aligned}\]")),
 dict(id="d65q10", sec="11C", kind="mc", tech="TF", q=r"The derivative of \(\dfrac{x}{(1+x)^2}\) is",
  opts=[r"\(\dfrac{1}{2(1+x)}\)", r"\(\dfrac{1-x}{(1+x)^3}\)", r"\(\dfrac{1+3x}{(1+x)^3}\)", r"\(\dfrac{1-x}{(1+x)^4}\)", r"\(\dfrac{-1}{(1+x)^3}\)"],
  chk=[("diff(x/(1+x)**2,x)", "(1-x)/(1+x)**3")],
  s=(r"\[\begin{aligned}u&=x,\ u'=1;\quad v=(1+x)^2,\ v'=2(1+x)\\\frac{dy}{dx}&=\frac{(1+x)^2-2x(1+x)}{(1+x)^4}&&\text{quotient rule}\\&=\frac{(1+x)\big[(1+x)-2x\big]}{(1+x)^4}&&\text{factorise}\\&=\frac{1-x}{(1+x)^3}&&\text{cancel $(1+x)$}\end{aligned}\]<p>\(\boxed{\text{B}}\)</p>")),
 dict(id="d65q11", sec="11C", kind="drill", tech="TF", q=r"Differentiate \(f(x)=x^2\sqrt{x+1}\) and write \(f'(x)\) as a single fraction.",
  chk=[("diff(x**2*sqrt(x+1),x)", "x*(5*x+4)/(2*sqrt(x+1))")],
  s=(r"\[\begin{aligned}u&=x^2,\quad u'=2x\\v&=(x+1)^{\frac12},\quad v'=\frac{1}{2\sqrt{x+1}}\\f'(x)&=2x\sqrt{x+1}+\frac{x^2}{2\sqrt{x+1}}&&\text{product rule}\\&=\frac{4x(x+1)+x^2}{2\sqrt{x+1}}&&\text{common denominator}\\&=\frac{5x^2+4x}{2\sqrt{x+1}}\\&=\boxed{\frac{x(5x+4)}{2\sqrt{x+1}}}\end{aligned}\]")),
 dict(id="d65q12", sec="11C", kind="worded", tech="TF", q=r"A function \(f\) has \(f(3)=16\) and \(f'(3)=-8\). Find",
  parts=[r"\(h'(3)\), where \(h(x)=\sqrt{f(x)}\)", r"\(g'(3)\), where \(g(x)=xf(x)\)"],
  chk=[("-8/(2*sqrt(16))", "-1"), ("16+3*(-8)", "-8")],
  s=(r"<p><b>a.</b></p>\[\begin{aligned}h(x)&=[f(x)]^{\frac12}\\h'(x)&=\tfrac12[f(x)]^{-\frac12}\cdot f'(x)&&\text{chain rule}\\&=\frac{f'(x)}{2\sqrt{f(x)}}\\h'(3)&=\frac{-8}{2\sqrt{16}}\\&=\boxed{-1}\end{aligned}\]"
   r"<p><b>b.</b></p>\[\begin{aligned}g'(x)&=1\cdot f(x)+x\cdot f'(x)&&\text{product rule}\\g'(3)&=f(3)+3f'(3)\\&=16+3(-8)\\&=\boxed{-8}\end{aligned}\]")),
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
  s=(r"<p>Use \(\dfrac{d}{dx}e^{f(x)}=f'(x)\,e^{f(x)}\).</p>"
   r"<p><b>a.</b></p>\[\begin{aligned}\frac{d}{dx}e^{5x}&=\boxed{5e^{5x}}&&\text{derivative of $5x$ is 5}\end{aligned}\]"
   r"<p><b>b.</b></p>\[\begin{aligned}\frac{d}{dx}\,3e^{1-2x}&=3\cdot(-2)e^{1-2x}&&\text{derivative of $1-2x$ is $-$2}\\&=\boxed{-6e^{1-2x}}\end{aligned}\]"
   r"<p><b>c.</b></p>\[\begin{aligned}\frac{d}{dx}e^{x^2}&=\boxed{2xe^{x^2}}&&\text{derivative of $x^2$ is $2x$}\end{aligned}\]"
   r"<p><b>d.</b></p>\[\begin{aligned}(e^x+e^{-x})^2&=e^{2x}+2e^xe^{-x}+e^{-2x}&&\text{expand}\\&=e^{2x}+2+e^{-2x}&&\text{$e^xe^{-x}=1$}\\\frac{dy}{dx}&=\boxed{2e^{2x}-2e^{-2x}}\end{aligned}\]")),
 dict(id="d66q2", sec="11D", kind="drill", tech="TF", q=r"Differentiate. Use log laws where they help.",
  parts=[r"\(\log_e(4x)\)", r"\(\log_e(x^2+5)\)", r"\(\log_e\big((3x-1)^4\big)\)", r"\(\log_e\sqrt x\)"],
  chk=[("diff(log(4*x),x)", "1/x"), ("diff(log(x**2+5),x)", "2*x/(x**2+5)"), ("diff(4*log(3*x-1),x)", "12/(3*x-1)"), ("diff(log(sqrt(x)),x)", "1/(2*x)")],
  s=(r"<p>Use \(\dfrac{d}{dx}\log_e(f(x))=\dfrac{f'(x)}{f(x)}\).</p>"
   r"<p><b>a.</b></p>\[\begin{aligned}\log_e(4x)&=\log_e4+\log_ex&&\text{log law}\\\frac{dy}{dx}&=0+\frac1x\\&=\boxed{\frac1x}\end{aligned}\]"
   r"<p><b>b.</b></p>\[\begin{aligned}\frac{d}{dx}\log_e(x^2+5)&=\boxed{\frac{2x}{x^2+5}}\end{aligned}\]"
   r"<p><b>c.</b></p>\[\begin{aligned}\log_e\big((3x-1)^4\big)&=4\log_e(3x-1)&&\text{log law}\\\frac{dy}{dx}&=4\cdot\frac{3}{3x-1}\\&=\boxed{\frac{12}{3x-1}}\end{aligned}\]"
   r"<p><b>d.</b></p>\[\begin{aligned}\log_e\sqrt x&=\tfrac12\log_ex&&\text{log law}\\\frac{dy}{dx}&=\tfrac12\cdot\frac1x\\&=\boxed{\frac{1}{2x}}\end{aligned}\]")),
 dict(id="d66q3", sec="11D", kind="drill", tech="TF", q=r"Differentiate.",
  parts=[r"\(\sin(4x)\)", r"\(3\cos\left(\dfrac x2\right)\)", r"\(\tan(3x)\)", r"\(\sin^2x\)"],
  chk=[("diff(sin(4*x),x)", "4*cos(4*x)"), ("diff(3*cos(x/2),x)", "-Rational(3,2)*sin(x/2)"), ("diff(tan(3*x),x)", "3/cos(3*x)**2"), ("diff(sin(x)**2,x)", "sin(2*x)")],
  s=(r"<p><b>a.</b></p>\[\begin{aligned}\frac{d}{dx}\sin(4x)&=\cos(4x)\cdot4\\&=\boxed{4\cos(4x)}\end{aligned}\]"
   r"<p><b>b.</b></p>\[\begin{aligned}\frac{d}{dx}\,3\cos\left(\tfrac x2\right)&=3\cdot\left(-\sin\left(\tfrac x2\right)\right)\cdot\tfrac12\\&=\boxed{-\tfrac32\sin\left(\tfrac x2\right)}\end{aligned}\]"
   r"<p><b>c.</b></p>\[\begin{aligned}\frac{d}{dx}\tan(3x)&=\frac{1}{\cos^2(3x)}\cdot3\\&=\boxed{\frac{3}{\cos^2(3x)}}\end{aligned}\]"
   r"<p><b>d.</b></p>\[\begin{aligned}\sin^2x&=(\sin x)^2\\\frac{d}{dx}(\sin x)^2&=2\sin x\cdot\cos x&&\text{chain rule}\\&=\boxed{\sin(2x)}\end{aligned}\]")),
 dict(id="d66q4", sec="11D", kind="drill", tech="TF", q=r"Differentiate, using the product or quotient rule.",
  parts=[r"\(xe^{-x}\)", r"\(x^2\log_e x\)", r"\(e^{x}\cos x\)", r"\(\dfrac{\sin x}{x}\)"],
  chk=[("diff(x*exp(-x),x)", "(1-x)*exp(-x)"), ("diff(x**2*log(x),x)", "x*(2*log(x)+1)"), ("diff(exp(x)*cos(x),x)", "exp(x)*(cos(x)-sin(x))"),
       ("diff(sin(x)/x,x)", "(x*cos(x)-sin(x))/x**2")],
  s=(r"<p><b>a.</b></p>\[\begin{aligned}u&=x,\ u'=1;\quad v=e^{-x},\ v'=-e^{-x}\\\frac{dy}{dx}&=e^{-x}-xe^{-x}&&\text{product rule}\\&=\boxed{(1-x)e^{-x}}\end{aligned}\]"
   r"<p><b>b.</b></p>\[\begin{aligned}u&=x^2,\ u'=2x;\quad v=\log_ex,\ v'=\tfrac1x\\\frac{dy}{dx}&=2x\log_ex+x^2\cdot\tfrac1x&&\text{product rule}\\&=2x\log_ex+x\\&=\boxed{x(2\log_ex+1)}\end{aligned}\]"
   r"<p><b>c.</b></p>\[\begin{aligned}u&=e^x,\ u'=e^x;\quad v=\cos x,\ v'=-\sin x\\\frac{dy}{dx}&=e^x\cos x-e^x\sin x&&\text{product rule}\\&=\boxed{e^x(\cos x-\sin x)}\end{aligned}\]"
   r"<p><b>d.</b></p>\[\begin{aligned}u&=\sin x,\ u'=\cos x;\quad v=x,\ v'=1\\\frac{dy}{dx}&=\frac{\cos x\cdot x-\sin x\cdot1}{x^2}&&\text{quotient rule}\\&=\boxed{\frac{x\cos x-\sin x}{x^2}}\end{aligned}\]")),
 dict(id="d66q5", sec="11D", kind="drill", tech="TF", q=r"Evaluate exactly.",
  parts=[r"\(f'(0)\) for \(f(x)=e^{2x}\cos x\)", r"\(g'\!\left(\frac\pi4\right)\) for \(g(x)=\log_e(\cos x)\)", r"\(h'\!\left(\frac\pi8\right)\) for \(h(x)=\sin(2x)+\cos(2x)\)"],
  chk=[("diff(exp(2*x)*cos(x),x).subs(x,0)", "2"), ("diff(log(cos(x)),x).subs(x,pi/4)", "-1"), ("diff(sin(2*x)+cos(2*x),x).subs(x,pi/8)", "0")],
  s=(r"<p><b>a.</b></p>\[\begin{aligned}u&=e^{2x},\ u'=2e^{2x};\quad v=\cos x,\ v'=-\sin x\\f'(x)&=2e^{2x}\cos x-e^{2x}\sin x&&\text{product rule}\\f'(0)&=2e^0\cos0-e^0\sin0\\&=2(1)(1)-0\\&=\boxed{2}\end{aligned}\]"
   r"<p><b>b.</b></p>\[\begin{aligned}g'(x)&=\frac{-\sin x}{\cos x}&&\text{$\frac{f'(x)}{f(x)}$}\\&=-\tan x\\g'\!\left(\tfrac\pi4\right)&=-\tan\tfrac\pi4\\&=\boxed{-1}\end{aligned}\]"
   r"<p><b>c.</b></p>\[\begin{aligned}h'(x)&=2\cos(2x)-2\sin(2x)&&\text{chain rule}\\h'\!\left(\tfrac\pi8\right)&=2\cos\tfrac\pi4-2\sin\tfrac\pi4\\&=2\cdot\tfrac{1}{\sqrt2}-2\cdot\tfrac{1}{\sqrt2}\\&=\boxed{0}\end{aligned}\]")),
 dict(id="d66q6", sec="11D", kind="worded", tech="TF", q=r"Let \(f(x)=x\log_e x-x\), \(x\gt0\).",
  parts=[r"Show that \(f'(x)=\log_e x\).", r"Find the exact value of \(x\) for which \(f'(x)=2\)."],
  chk=[("diff(x*log(x)-x,x)", "log(x)"), ("solve(log(x)-2,x)", "[exp(2)]")],
  s=(r"<p><b>a.</b></p><p>For \(x\log_ex\): \(u=x\), \(u'=1\), \(v=\log_ex\), \(v'=\frac1x\).</p>\[\begin{aligned}f'(x)&=\left(1\cdot\log_ex+x\cdot\tfrac1x\right)-1&&\text{product rule}\\&=\log_ex+1-1\\&=\log_ex&&\text{as required}\end{aligned}\]"
   r"<p><b>b.</b></p>\[\begin{aligned}\log_ex&=2\\x&=\boxed{e^2}\end{aligned}\]")),
 dict(id="d66q7", sec="11D", kind="drill", tech="TF", q=r"Let \(f(x)=\dfrac{e^x}{e^x+1}\). Find \(f'(x)\) and \(f'(0)\).",
  chk=[("diff(exp(x)/(exp(x)+1),x)", "exp(x)/(exp(x)+1)**2"), ("diff(exp(x)/(exp(x)+1),x).subs(x,0)", "Rational(1,4)")],
  s=(r"\[\begin{aligned}u&=e^x,\ u'=e^x;\quad v=e^x+1,\ v'=e^x\\f'(x)&=\frac{e^x(e^x+1)-e^x\cdot e^x}{(e^x+1)^2}&&\text{quotient rule}\\&=\frac{e^{2x}+e^x-e^{2x}}{(e^x+1)^2}\\&=\boxed{\frac{e^x}{(e^x+1)^2}}\\f'(0)&=\frac{e^0}{(e^0+1)^2}\\&=\frac{1}{2^2}\\&=\boxed{\tfrac14}\end{aligned}\]")),
 dict(id="d66q8", sec="11D", kind="drill", tech="TF", q=r"Let \(y=\log_e(\sin x)\), \(0\lt x\lt\pi\). Find \(\dfrac{dy}{dx}\) and its exact value at \(x=\frac\pi6\).",
  chk=[("diff(log(sin(x)),x)", "cos(x)/sin(x)"), ("diff(log(sin(x)),x).subs(x,pi/6)", "sqrt(3)")],
  s=(r"<p>Use \(\dfrac{d}{dx}\log_e(f(x))=\dfrac{f'(x)}{f(x)}\) with \(f(x)=\sin x\), \(f'(x)=\cos x\).</p>\[\begin{aligned}\frac{dy}{dx}&=\boxed{\frac{\cos x}{\sin x}}\\x=\tfrac\pi6:\quad\frac{dy}{dx}&=\frac{\cos\frac\pi6}{\sin\frac\pi6}\\&=\frac{\sqrt3/2}{1/2}\\&=\boxed{\sqrt3}\end{aligned}\]")),
 dict(id="d66q9", sec="11D", kind="worded", tech="TF", q=r"Let \(y=e^{kx}\). Find the values of \(k\) for which \(\dfrac{d^2y}{dx^2}-\dfrac{dy}{dx}-6y=0\) for all \(x\).",
  chk=[("solve(simplify((diff(exp(k*x),x,2)-diff(exp(k*x),x)-6*exp(k*x))/exp(k*x)),k)", "[-2,3]")],
  s=(r"\[\begin{aligned}\frac{dy}{dx}&=ke^{kx}\\\frac{d^2y}{dx^2}&=k^2e^{kx}\end{aligned}\]<p>Substitute into the equation:</p>\[\begin{aligned}k^2e^{kx}-ke^{kx}-6e^{kx}&=0\\(k^2-k-6)e^{kx}&=0\\k^2-k-6&=0&&\text{$e^{kx}\gt0$}\\(k-3)(k+2)&=0\end{aligned}\]<p>\(\boxed{k=3\text{ or }k=-2}\)</p>")),
 dict(id="d66q10", sec="11D", kind="worded", tech="TF", q=r"Let \(f:[0,\pi]\to\mathbb{R},\ f(x)=\sin(2x)\). Find the values of \(x\) for which \(f'(x)=1\).",
  chk=[("solveset(Eq(diff(sin(2*x),x),1),x,Interval(0,pi))", "FiniteSet(pi/6,5*pi/6)")],
  s=(r"\[\begin{aligned}f'(x)&=2\cos(2x)&&\text{chain rule}\\2\cos(2x)&=1\\\cos(2x)&=\tfrac12\end{aligned}\]<p>Since \(x\in[0,\pi]\), \(2x\in[0,2\pi]\). \(\cos\) is positive in quadrants 1 and 4, and the base angle is \(\frac\pi3\).</p>\[\begin{aligned}2x&=\tfrac\pi3\ \text{or}\ 2\pi-\tfrac\pi3\\2x&=\tfrac\pi3,\ \tfrac{5\pi}3\\x&=\boxed{\tfrac\pi6,\ \tfrac{5\pi}6}\end{aligned}\]")),
 dict(id="d66q11", sec="11D", kind="worded", tech="TF", q=r"Show that \(\dfrac{d}{dx}\log_e\left(\dfrac{1+x}{1-x}\right)=\dfrac{2}{1-x^2}\) for \(-1\lt x\lt1\).",
  chk=[("diff(log(1+x)-log(1-x),x)", "2/(1-x**2)")],
  s=(r"\[\begin{aligned}\log_e\left(\frac{1+x}{1-x}\right)&=\log_e(1+x)-\log_e(1-x)&&\text{log law}\\\frac{dy}{dx}&=\frac{1}{1+x}-\frac{-1}{1-x}&&\text{$\frac{f'(x)}{f(x)}$ on each term}\\&=\frac{1}{1+x}+\frac{1}{1-x}\\&=\frac{(1-x)+(1+x)}{(1+x)(1-x)}&&\text{common denominator}\\&=\frac{2}{1-x^2}&&\text{as required}\end{aligned}\]")),
 dict(id="d66q12", sec="11D", kind="mc", tech="TF", q=r"The derivative of \(\cos^3(2x)\) is",
  opts=[r"\(3\cos^2(2x)\)", r"\(-3\cos^2(2x)\sin(2x)\)", r"\(-6\cos^2(2x)\sin(2x)\)", r"\(6\cos^2(2x)\sin(2x)\)", r"\(-6\sin^2(2x)\)"],
  chk=[("diff(cos(2*x)**3,x)", "-6*cos(2*x)**2*sin(2*x)")],
  s=(r"\[\begin{aligned}\cos^3(2x)&=(\cos(2x))^3\\\frac{d}{dx}\cos(2x)&=-2\sin(2x)&&\text{inside derivative}\\\frac{d}{dx}(\cos(2x))^3&=3\cos^2(2x)\cdot(-2\sin(2x))&&\text{chain rule}\\&=-6\cos^2(2x)\sin(2x)\end{aligned}\]<p>\(\boxed{\text{C}}\)</p>")),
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
  s=(r"<p>Find the point, then the gradient, then use \(y-y_1=m(x-x_1)\).</p>"
   r"<p><b>a.</b></p>\[\begin{aligned}x=4:\quad y&=16-12=4\\\frac{dy}{dx}&=2x-3\\m&=2(4)-3=5\\y-4&=5(x-4)\\&\boxed{y=5x-16}\end{aligned}\]"
   r"<p><b>b.</b></p>\[\begin{aligned}x=4:\quad y&=\sqrt9=3\\\frac{dy}{dx}&=\tfrac12(2x+1)^{-\frac12}\cdot2=\frac{1}{\sqrt{2x+1}}\\m&=\frac{1}{\sqrt9}=\tfrac13\\y-3&=\tfrac13(x-4)\\&\boxed{y=\tfrac13x+\tfrac53}\end{aligned}\]"
   r"<p><b>c.</b></p>\[\begin{aligned}x=0:\quad y&=e^0=1\\\frac{dy}{dx}&=2e^{2x}\\m&=2e^0=2\\y-1&=2(x-0)\\&\boxed{y=2x+1}\end{aligned}\]"
   r"<p><b>d.</b></p>\[\begin{aligned}x=e:\quad y&=\log_ee=1\\\frac{dy}{dx}&=\frac1x\\m&=\tfrac1e\\y-1&=\tfrac1e(x-e)\\y-1&=\tfrac xe-1\\&\boxed{y=\tfrac xe}\end{aligned}\]")),
 dict(id="d67q2", sec="11E", kind="drill", tech="TF", q=r"Find the equation of the normal to each curve at the given point.",
  parts=[r"\(y=x^3\) at \((1,1)\)", r"\(y=\sin x\) at \((\pi,0)\)"],
  chk=[("-1/diff(x**3,x).subs(x,1)", "-Rational(1,3)"), ("-1/diff(sin(x),x).subs(x,pi)", "1")],
  s=(r"<p>The normal is perpendicular to the tangent, so \(m_N=-\dfrac{1}{m_T}\).</p>"
   r"<p><b>a.</b></p>\[\begin{aligned}\frac{dy}{dx}&=3x^2\\m_T&=3(1)^2=3\\m_N&=-\tfrac13\\y-1&=-\tfrac13(x-1)\\&\boxed{y=-\tfrac13x+\tfrac43}\end{aligned}\]"
   r"<p><b>b.</b></p>\[\begin{aligned}\frac{dy}{dx}&=\cos x\\m_T&=\cos\pi=-1\\m_N&=1\\y-0&=1(x-\pi)\\&\boxed{y=x-\pi}\end{aligned}\]")),
 dict(id="d67q3", sec="11E", kind="worded", tech="TF", q=r"Find the coordinates of the points on \(y=x^3-6x^2+10\) where the tangent is parallel to the line \(y=-9x+1\).",
  chk=[("solve(Eq(diff(x**3-6*x**2+10,x),-9),x)", "[1,3]"), ("(x**3-6*x**2+10).subs(x,3)", "-17")],
  s=(r"<p>Parallel lines have equal gradients, so the tangent has gradient \(-9\).</p>\[\begin{aligned}\frac{dy}{dx}&=3x^2-12x\\3x^2-12x&=-9\\x^2-4x+3&=0&&\text{divide by 3 and rearrange}\\(x-1)(x-3)&=0\\x&=1\ \text{or}\ x=3\end{aligned}\]<p>Find the \(y\)-coordinates:</p>\[\begin{aligned}x=1:\quad y&=1-6+10=5\\x=3:\quad y&=27-54+10=-17\end{aligned}\]<p>\(\boxed{(1,5)\text{ and }(3,-17)}\)</p>")),
 dict(id="d67q4", sec="11E", kind="worded", tech="TF", q=r"The tangent to \(y=x^2+k\) at \(x=1\) passes through the origin. Find \(k\) and the equation of the tangent.",
  chk=[("solve((1+k)+2*(0-1),k)", "[1]")],
  s=(r"\[\begin{aligned}x=1:\quad y&=1+k&&\text{point $(1,1+k)$}\\\frac{dy}{dx}&=2x\\m&=2\\y-(1+k)&=2(x-1)&&\text{equation of the tangent}\\y&=2x+k-1\end{aligned}\]<p>The tangent passes through \((0,0)\):</p>\[\begin{aligned}0&=0+k-1\\k&=\boxed{1}\end{aligned}\]<p>Substitute \(k=1\):</p>\[\begin{aligned}&\boxed{y=2x}\end{aligned}\]")),
 dict(id="d67q5", sec="11E", kind="worded", tech="TF", q=r"Rates of change.",
  parts=[r"The volume of a sphere is \(V=\tfrac43\pi r^3\). Find the rate of change of \(V\) with respect to \(r\) when \(r=3\).",
         r"A ball's height, in metres, after \(t\) seconds is \(h(t)=20t-5t^2\). Find its velocity at \(t=1\), and its maximum height."],
  chk=[("diff(Rational(4,3)*pi*x**3,x).subs(x,3)", "36*pi"), ("diff(20*t-5*t**2,t).subs(t,1)", "10"), ("(20*t-5*t**2).subs(t,2)", "20")],
  s=(r"<p><b>a.</b></p>\[\begin{aligned}\frac{dV}{dr}&=\tfrac43\pi\cdot3r^2=4\pi r^2\\r=3:\quad\frac{dV}{dr}&=4\pi(9)\\&=\boxed{36\pi}\end{aligned}\]"
   r"<p><b>b.</b></p><p>Velocity is the derivative of height:</p>\[\begin{aligned}h'(t)&=20-10t\\h'(1)&=20-10\\&=\boxed{10\text{ m/s}}\end{aligned}\]<p>The height is greatest when the velocity is zero:</p>\[\begin{aligned}20-10t&=0\\t&=2\\h(2)&=20(2)-5(2)^2=40-20\\&=\boxed{20\text{ m}}\end{aligned}\]")),
 dict(id="d67q6", sec="11F", kind="drill", tech="TF", q=r"Find the coordinates and nature of each stationary point.",
  parts=[r"\(y=x^2-6x+5\)", r"\(y=2x^3-3x^2-12x+1\)", r"\(y=x^4-4x^3\)"],
  chk=[("solve(diff(2*x**3-3*x**2-12*x+1,x),x)", "[-1,2]"), ("(2*x**3-3*x**2-12*x+1).subs(x,-1)", "8"), ("(2*x**3-3*x**2-12*x+1).subs(x,2)", "-19"),
       ("solve(diff(x**4-4*x**3,x),x)", "[0,3]"), ("(x**4-4*x**3).subs(x,3)", "-27")],
  s=(r"<p><b>a.</b></p>\[\begin{aligned}\frac{dy}{dx}&=2x-6\\2x-6&=0\\x&=3\\y&=9-18+5=-4\end{aligned}\]<p>The parabola is upright, so this is a minimum.</p><p>\(\boxed{(3,-4)\text{ local min}}\)</p>"
   r"<p><b>b.</b></p>\[\begin{aligned}\frac{dy}{dx}&=6x^2-6x-12\\&=6(x-2)(x+1)\\\frac{dy}{dx}=0:\quad x&=-1\ \text{or}\ x=2\\x=-1:\quad y&=-2-3+12+1=8\\x=2:\quad y&=16-12-24+1=-19\end{aligned}\]<p>Sign of \(\frac{dy}{dx}\): positive for \(x\lt-1\), negative for \(-1\lt x\lt2\), positive for \(x\gt2\).</p><p>\(\boxed{(-1,8)\text{ local max},\ (2,-19)\text{ local min}}\)</p>"
   r"<p><b>c.</b></p>\[\begin{aligned}\frac{dy}{dx}&=4x^3-12x^2\\&=4x^2(x-3)\\\frac{dy}{dx}=0:\quad x&=0\ \text{or}\ x=3\\x=0:\quad y&=0\\x=3:\quad y&=81-108=-27\end{aligned}\]<p>\(4x^2\ge0\), so the sign is the sign of \(x-3\): negative for \(x\lt0\), negative for \(0\lt x\lt3\), positive for \(x\gt3\). There is no sign change at \(x=0\).</p><p>\(\boxed{(0,0)\text{ stationary point of inflection},\ (3,-27)\text{ local min}}\)</p>")),
 dict(id="d67q7", sec="11F", kind="drill", tech="TF", q=r"Let \(f(x)=x^3-12x\). State the intervals on which \(f\) is strictly increasing and strictly decreasing.",
  chk=[("solve(diff(x**3-12*x,x),x)", "[-2,2]")],
  s=(r"\[\begin{aligned}f'(x)&=3x^2-12\\&=3(x-2)(x+2)\\f'(x)=0:\quad x&=\pm2\end{aligned}\]<p>\(f'(x)\) is an upright parabola: positive for \(x\lt-2\), negative for \(-2\lt x\lt2\), positive for \(x\gt2\). Include the endpoints.</p>\[\begin{aligned}\text{strictly increasing on }&\boxed{(-\infty,-2]\text{ and }[2,\infty)}\\\text{strictly decreasing on }&\boxed{[-2,2]}\end{aligned}\]")),
 dict(id="d67q8", sec="11F", kind="drill", tech="TF", q=r"Find the stationary points of \(f(x)=x^2e^{x}\) and their nature.",
  chk=[("factor(diff(x**2*exp(x),x))", "x*(x+2)*exp(x)"), ("(x**2*exp(x)).subs(x,-2)", "4*exp(-2)")],
  s=(r"\[\begin{aligned}u&=x^2,\ u'=2x;\quad v=e^x,\ v'=e^x\\f'(x)&=2xe^x+x^2e^x&&\text{product rule}\\&=x(x+2)e^x\\f'(x)=0:\quad x&=0\ \text{or}\ x=-2&&\text{$e^x\gt0$}\\f(0)&=0\\f(-2)&=4e^{-2}=\frac{4}{e^2}\end{aligned}\]<p>Sign of \(f'(x)\): positive for \(x\lt-2\), negative for \(-2\lt x\lt0\), positive for \(x\gt0\).</p><p>\(\boxed{\left(-2,\tfrac{4}{e^2}\right)\text{ local max},\ (0,0)\text{ local min}}\)</p>")),
 dict(id="d67q9", sec="11F", kind="worded", tech="TF", q=r"Let \(f(x)=\dfrac{\log_e x}{x}\), \(x\gt0\). Find the stationary point and show it is a local maximum.",
  chk=[("diff(log(x)/x,x)", "(1-log(x))/x**2"), ("solve(1-log(x),x)", "[E]")],
  s=(r"\[\begin{aligned}u&=\log_ex,\ u'=\tfrac1x;\quad v=x,\ v'=1\\f'(x)&=\frac{\frac1x\cdot x-\log_ex}{x^2}&&\text{quotient rule}\\&=\frac{1-\log_ex}{x^2}\\1-\log_ex&=0&&\text{numerator zero}\\x&=e\\f(e)&=\frac{\log_ee}{e}=\tfrac1e\end{aligned}\]<p>Check the sign on each side (\(x^2\gt0\)):</p>\[\begin{aligned}x\lt e:&\quad\log_ex\lt1,\ \text{so }f'(x)\gt0\\x\gt e:&\quad\log_ex\gt1,\ \text{so }f'(x)\lt0\end{aligned}\]<p>The gradient goes from positive to negative, so it is a local maximum, as required.</p><p>\(\boxed{\left(e,\tfrac1e\right)\text{ local max}}\)</p>")),
 dict(id="d67q10", sec="11F", kind="worded", tech="TF", q=r"Let \(f:[0,2\pi]\to\mathbb{R},\ f(x)=\sin x+\cos x\). Find the coordinates of the stationary points and state their nature.",
  chk=[("solveset(diff(sin(x)+cos(x),x),x,Interval(0,2*pi))", "FiniteSet(pi/4,5*pi/4)"), ("sin(pi/4)+cos(pi/4)", "sqrt(2)")],
  s=(r"\[\begin{aligned}f'(x)&=\cos x-\sin x\\\cos x-\sin x&=0\\\tan x&=1&&\text{divide by $\cos x$}\\x&=\tfrac\pi4,\ \tfrac{5\pi}4&&\text{quadrants 1 and 3}\end{aligned}\]<p>Find the \(y\)-coordinates:</p>\[\begin{aligned}f\left(\tfrac\pi4\right)&=\tfrac{1}{\sqrt2}+\tfrac{1}{\sqrt2}=\sqrt2\\f\left(\tfrac{5\pi}4\right)&=-\tfrac{1}{\sqrt2}-\tfrac{1}{\sqrt2}=-\sqrt2\end{aligned}\]<p>Second derivative test:</p>\[\begin{aligned}f''(x)&=-\sin x-\cos x\\f''\left(\tfrac\pi4\right)&=-\sqrt2\lt0&&\text{maximum}\\f''\left(\tfrac{5\pi}4\right)&=\sqrt2\gt0&&\text{minimum}\end{aligned}\]<p>\(\boxed{\left(\tfrac\pi4,\sqrt2\right)\text{ local max},\ \left(\tfrac{5\pi}4,-\sqrt2\right)\text{ local min}}\)</p>")),
 dict(id="d67q11", sec="11F", kind="worded", tech="TF", q=r"The graph of \(f(x)=x^3+ax^2+bx\) has a stationary point at \((1,-2)\). Find \(a\) and \(b\).",
  chk=[("solve([1+a+b+2,3+2*a+b],[a,b])", "{a:0,b:-3}")],
  s=(r"<p>The point \((1,-2)\) is on the graph:</p>\[\begin{aligned}1+a+b&=-2\\a+b&=-3&&\text{equation 1}\end{aligned}\]<p>The gradient is zero at \(x=1\):</p>\[\begin{aligned}f'(x)&=3x^2+2ax+b\\3+2a+b&=0\\2a+b&=-3&&\text{equation 2}\end{aligned}\]<p>Solve simultaneously:</p>\[\begin{aligned}a&=0&&\text{equation 2 $-$ equation 1}\\b&=-3&&\text{substitute into equation 1}\\&\boxed{a=0,\ b=-3}\end{aligned}\]")),
 dict(id="d67q12", sec="11F", kind="worded", tech="TF", q=r"An open box is made from a \(12\) cm by \(12\) cm sheet by cutting an \(x\) cm square from each corner and folding up the sides.",
  parts=[r"Show that the volume is \(V=x(12-2x)^2\) and state the domain.", r"Find the value of \(x\) that gives the largest volume, and that volume."],
  chk=[("solve(diff(x*(12-2*x)**2,x),x)", "[2,6]"), ("(x*(12-2*x)**2).subs(x,2)", "128")],
  s=(r"<p><b>a.</b></p><p>Cutting \(x\) cm from both ends leaves a base of \(12-2x\) by \(12-2x\), and folding gives height \(x\).</p>\[\begin{aligned}V&=\text{length}\times\text{width}\times\text{height}\\&=x(12-2x)^2&&\text{as required}\end{aligned}\]<p>All lengths must be positive, so \(x\gt0\) and \(12-2x\gt0\). The domain is \((0,6)\).</p>"
   r"<p><b>b.</b></p>\[\begin{aligned}u&=x,\ u'=1;\quad v=(12-2x)^2,\ v'=-4(12-2x)\\\frac{dV}{dx}&=(12-2x)^2-4x(12-2x)&&\text{product rule}\\&=(12-2x)(12-2x-4x)\\&=(12-2x)(12-6x)\\\frac{dV}{dx}=0:\quad x&=6\ \text{or}\ x=2\\x&=2&&\text{$x=6$ is not in the domain}\end{aligned}\]<p>\(\frac{dV}{dx}\gt0\) for \(0\lt x\lt2\) and \(\frac{dV}{dx}\lt0\) for \(2\lt x\lt6\), so this is a maximum.</p><p>\(\boxed{x=2,\ V=2\times8^2=128\text{ cm}^3}\)</p>")),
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
  s=(r"<p><b>a.</b></p>\[\begin{aligned}u&=x^3,\ u'=3x^2;\quad v=e^{2x},\ v'=2e^{2x}\\\frac{dy}{dx}&=3x^2e^{2x}+2x^3e^{2x}&&\text{product rule: 1 mark}\\&=\boxed{x^2e^{2x}(2x+3)}\end{aligned}\]"
   r"<p><b>b.</b></p>\[\begin{aligned}f'(x)&=\frac{4x}{2x^2+1}&&\text{$\frac{f'(x)}{f(x)}$ rule: 1 mark}\\f'(1)&=\frac{4}{2+1}\\&=\boxed{\tfrac43}&&\text{1 mark}\end{aligned}\]")),
 dict(id="d68q2", sec="Test", kind="drill", tech="TF", min=4, q=r"<b>Q2 (3 marks).</b> Let \(g(x)=\dfrac{2x+1}{x-3}\).",
  parts=[r"Find \(g'(x)\).", r"State the maximal domain of \(g'\) and explain why \(g\) has no stationary points."],
  chk=[("diff((2*x+1)/(x-3),x)", "-7/(x-3)**2")],
  s=(r"<p><b>a.</b></p>\[\begin{aligned}u&=2x+1,\ u'=2;\quad v=x-3,\ v'=1\\g'(x)&=\frac{2(x-3)-(2x+1)(1)}{(x-3)^2}&&\text{quotient rule: 1 mark}\\&=\frac{2x-6-2x-1}{(x-3)^2}\\&=\boxed{\frac{-7}{(x-3)^2}}&&\text{1 mark}\end{aligned}\]"
   r"<p><b>b.</b></p>\[\begin{aligned}x-3&\ne0\\&\boxed{\mathbb{R}\setminus\{3\}}\end{aligned}\]<p>A stationary point needs \(g'(x)=0\), so the numerator would have to be zero. The numerator is \(-7\ne0\), so \(g'(x)\ne0\) and \(g\) has no stationary points. (1 mark for domain and reason)</p>")),
 dict(id="d68q3", sec="Test", kind="drill", tech="TF", min=3, q=r"<b>Q3 (2 marks).</b> Find \(\dfrac{d}{dx}\sin^2(3x)\) and evaluate it at \(x=\frac{\pi}{12}\).",
  chk=[("diff(sin(3*x)**2,x)", "3*sin(6*x)"), ("diff(sin(3*x)**2,x).subs(x,pi/12)", "3")],
  s=(r"\[\begin{aligned}\frac{d}{dx}(\sin(3x))^2&=2\sin(3x)\cdot3\cos(3x)&&\text{chain rule}\\&=6\sin(3x)\cos(3x)&&\text{1 mark}\\&=\boxed{3\sin(6x)}&&\text{$2\sin\theta\cos\theta=\sin(2\theta)$}\\x=\tfrac\pi{12}:\quad3\sin\tfrac{6\pi}{12}&=3\sin\tfrac\pi2\\&=\boxed{3}&&\text{1 mark}\end{aligned}\]")),
 dict(id="d68q4", sec="Test", kind="worded", tech="TF", min=6, q=r"<b>Q4 (4 marks).</b> Let \(A(-1,3)\) and \(B(5,-1)\).",
  parts=[r"Find the midpoint of \(AB\).", r"Find the equation of the perpendicular bisector of \(AB\).", r"The perpendicular bisector meets the \(y\)-axis at \(C\). Find the exact distance \(AC\)."],
  chk=[("Rational(3,2)*0-2", "-2"), ("sqrt((0+1)**2+(-2-3)**2)", "sqrt(26)"), ("sqrt((0-5)**2+(-2+1)**2)", "sqrt(26)")],
  s=(r"<p><b>a.</b></p>\[\begin{aligned}M&=\left(\tfrac{-1+5}{2},\tfrac{3+(-1)}{2}\right)\\&=\boxed{(2,1)}&&\text{1 mark}\end{aligned}\]"
   r"<p><b>b.</b></p>\[\begin{aligned}m_{AB}&=\frac{-1-3}{5-(-1)}=-\tfrac23\\m_\perp&=\tfrac32&&\text{negative reciprocal: 1 mark}\end{aligned}\]<p>The perpendicular bisector passes through the midpoint \((2,1)\):</p>\[\begin{aligned}y-1&=\tfrac32(x-2)\\&\boxed{y=\tfrac32x-2}&&\text{1 mark}\end{aligned}\]"
   r"<p><b>c.</b></p>\[\begin{aligned}x=0:\quad y&=-2&&\text{so $C$ is $(0,-2)$}\\AC&=\sqrt{(0-(-1))^2+(-2-3)^2}\\&=\sqrt{1+25}\\&=\boxed{\sqrt{26}}&&\text{1 mark}\end{aligned}\]")),
 dict(id="d68q5", sec="Test", kind="worded", tech="TF", min=6, q=r"<b>Q5 (4 marks).</b>",
  parts=[r"State the maximal domain and the range of \(f(x)=\sqrt{9-x^2}\).", r"State the maximal domain and the range of \(h(x)=\log_e(x-1)+2\).", r"Find the range of \(g:[0,3)\to\mathbb{R},\ g(x)=(x-1)^2-4\)."],
  chk=[("continuous_domain(sqrt(9-x**2),x,S.Reals)", "Interval(-3,3)"), ("function_range(sqrt(9-x**2),x,Interval(-3,3))", "Interval(0,3)"),
       ("continuous_domain(log(x-1)+2,x,S.Reals)", "Interval.open(1,oo)"), ("function_range((x-1)**2-4,x,Interval.Ropen(0,3))", "Interval.Ropen(-4,0)")],
  s=(r"<p><b>a.</b></p>\[\begin{aligned}9-x^2&\ge0\\x^2&\le9\\-3&\le x\le3\\\text{domain}&=\boxed{[-3,3]}\end{aligned}\]<p>The graph is the top half of the circle \(x^2+y^2=9\), so \(y\) goes from \(0\) to \(3\).</p>\[\begin{aligned}\text{range}&=\boxed{[0,3]}&&\text{1 mark}\end{aligned}\]"
   r"<p><b>b.</b></p>\[\begin{aligned}x-1&\gt0\\x&\gt1\\\text{domain}&=\boxed{(1,\infty)}\\\text{range}&=\boxed{\mathbb{R}}&&\text{1 mark}\end{aligned}\]"
   r"<p><b>c.</b></p><p>The turning point is \((1,-4)\), and \(x=1\) is in the domain, so the minimum is \(-4\).</p>\[\begin{aligned}g(0)&=1-4=-3&&\text{included}\\g(3)&=4-4=0&&\text{not included: 1 mark}\\\text{range}&=\boxed{[-4,0)}&&\text{1 mark}\end{aligned}\]")),
 dict(id="d68q6", sec="Test", kind="worded", tech="TF", min=6, q=r"<b>Q6 (4 marks).</b> Let \(f(x)=x\log_e x\), \(x\gt0\).",
  parts=[r"Find the equation of the tangent to the graph of \(f\) at \(x=e\).", r"Find where this tangent crosses the \(x\)-axis.", r"Find the equation of the normal to the graph of \(f\) at \(x=e\)."],
  chk=[("diff(x*log(x),x).subs(x,E)", "2"), ("solve(2*x-E,x)", "[E/2]")],
  s=(r"<p><b>a.</b></p>\[\begin{aligned}f(e)&=e\log_ee=e&&\text{point $(e,e)$}\\f'(x)&=\log_ex+x\cdot\tfrac1x=\log_ex+1&&\text{product rule}\\f'(e)&=1+1=2&&\text{1 mark}\\y-e&=2(x-e)\\&\boxed{y=2x-e}&&\text{1 mark}\end{aligned}\]"
   r"<p><b>b.</b></p>\[\begin{aligned}2x-e&=0\\&\boxed{x=\tfrac e2}&&\text{1 mark}\end{aligned}\]"
   r"<p><b>c.</b></p>\[\begin{aligned}m_N&=-\tfrac12&&\text{perpendicular to the tangent}\\y-e&=-\tfrac12(x-e)\\&\boxed{y=-\tfrac12x+\tfrac{3e}2}&&\text{1 mark}\end{aligned}\]")),
 dict(id="d68q7", sec="Test", kind="worded", tech="TF", min=8, q=r"<b>Q7 (5 marks).</b> Let \(f(x)=x^3-3x^2+4\).",
  parts=[r"Find the coordinates of the stationary points and state their nature.", r"State the interval on which \(f\) is strictly decreasing.", r"Show that \(f(x)=(x+1)(x-2)^2\) and hence state the \(x\)-intercepts."],
  chk=[("solve(diff(x**3-3*x**2+4,x),x)", "[0,2]"), ("expand((x+1)*(x-2)**2)", "x**3-3*x**2+4")],
  s=(r"<p><b>a.</b></p>\[\begin{aligned}f'(x)&=3x^2-6x\\&=3x(x-2)\\f'(x)=0:\quad x&=0\ \text{or}\ x=2&&\text{1 mark}\\f(0)&=4\\f(2)&=8-12+4=0\end{aligned}\]<p>Sign of \(f'(x)\): positive for \(x\lt0\), negative for \(0\lt x\lt2\), positive for \(x\gt2\).</p>\[\begin{aligned}&\boxed{(0,4)\text{ local max},\ (2,0)\text{ local min}}&&\text{2 marks}\end{aligned}\]"
   r"<p><b>b.</b></p><p>\(f'(x)\lt0\) for \(0\lt x\lt2\). Include the endpoints.</p>\[\begin{aligned}&\boxed{[0,2]}&&\text{1 mark}\end{aligned}\]"
   r"<p><b>c.</b></p>\[\begin{aligned}(x+1)(x-2)^2&=(x+1)(x^2-4x+4)\\&=x^3-4x^2+4x+x^2-4x+4\\&=x^3-3x^2+4=f(x)&&\text{as required}\\(x+1)(x-2)^2&=0\\&\boxed{x=-1,\ x=2}&&\text{1 mark}\end{aligned}\]")),
 dict(id="d68q8", sec="Test", kind="worded", tech="TF", min=6, q=r"<b>Q8 (4 marks).</b> A differentiable function \(f\) has \(f(2)=3\) and \(f'(2)=-2\). Find the derivative at \(x=2\) of",
  parts=[r"\(x^2f(x)\)", r"\(e^{f(x)}\)", r"\(\dfrac{f(x)}{x}\)"],
  chk=[("2*2*3+2**2*(-2)", "4"), ("-2*exp(3)", "-2*exp(3)"), ("(-2*2-3)/Integer(2)**2", "-Rational(7,4)")],
  s=(r"<p><b>a.</b></p>\[\begin{aligned}\frac{d}{dx}\big(x^2f(x)\big)&=2xf(x)+x^2f'(x)&&\text{product rule}\\x=2:\quad&=4(3)+4(-2)\\&=\boxed{4}&&\text{1 mark}\end{aligned}\]"
   r"<p><b>b.</b></p>\[\begin{aligned}\frac{d}{dx}e^{f(x)}&=f'(x)\,e^{f(x)}&&\text{chain rule}\\x=2:\quad&=\boxed{-2e^{3}}&&\text{1 mark}\end{aligned}\]"
   r"<p><b>c.</b></p>\[\begin{aligned}\frac{d}{dx}\left(\frac{f(x)}{x}\right)&=\frac{xf'(x)-f(x)}{x^2}&&\text{quotient rule: 1 mark}\\x=2:\quad&=\frac{2(-2)-3}{2^2}\\&=\boxed{-\tfrac74}&&\text{1 mark}\end{aligned}\]")),
 dict(id="d68q9", sec="Test", kind="worded", tech="TF", min=7, q=r"<b>Q9 (5 marks).</b> Let \(f(x)=e^{2x}-4e^{x}\).",
  parts=[r"Find \(f'(x)\).", r"Find the exact coordinates of the stationary point and state its nature.", r"State the range of \(f\).", r"Find the equation of the tangent at \(x=0\)."],
  chk=[("solve(diff(exp(2*x)-4*exp(x),x),x)", "[log(2)]"), ("(exp(2*x)-4*exp(x)).subs(x,log(2))", "-4"),
       ("function_range(exp(2*x)-4*exp(x),x,S.Reals)", "Interval(-4,oo)"), ("-3+diff(exp(2*x)-4*exp(x),x).subs(x,0)*x", "-2*x-3")],
  s=(r"<p><b>a.</b></p>\[\begin{aligned}&\boxed{f'(x)=2e^{2x}-4e^{x}}&&\text{1 mark}\end{aligned}\]"
   r"<p><b>b.</b></p>\[\begin{aligned}2e^{2x}-4e^x&=0\\2e^x(e^x-2)&=0&&\text{factorise}\\e^x&=2&&\text{$e^x\gt0$}\\x&=\log_e2\\f(\log_e2)&=e^{2\log_e2}-4e^{\log_e2}\\&=4-8=-4&&\text{1 mark}\end{aligned}\]<p>\(2e^x\gt0\), so the sign of \(f'(x)\) is the sign of \(e^x-2\): negative for \(x\lt\log_e2\), positive for \(x\gt\log_e2\).</p>\[\begin{aligned}&\boxed{(\log_e2,-4)\text{ local min}}&&\text{1 mark}\end{aligned}\]"
   r"<p><b>c.</b></p><p>The minimum value is \(-4\), and \(f(x)\to\infty\) as \(x\to\infty\).</p>\[\begin{aligned}&\boxed{[-4,\infty)}&&\text{1 mark}\end{aligned}\]"
   r"<p><b>d.</b></p>\[\begin{aligned}f(0)&=1-4=-3&&\text{point $(0,-3)$}\\f'(0)&=2-4=-2\\y-(-3)&=-2(x-0)\\&\boxed{y=-2x-3}&&\text{1 mark}\end{aligned}\]")),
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
