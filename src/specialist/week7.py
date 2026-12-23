# Week 7 content (Days 43-49).
from common import A, P, M, SVG
W = {}

def ARGAND(pts, lim=4):
    """Argand diagram: pts list of (label, re, im)."""
    s = lambda v: 100 + v * 90 / lim
    t = lambda v: 100 - v * 90 / lim
    b = '<line x1="5" y1="100" x2="195" y2="100" stroke-width="0.8"/><line x1="100" y1="5" x2="100" y2="195" stroke-width="0.8"/>'
    b += '<text x="188" y="94" stroke="none" fill="currentColor">Re</text><text x="104" y="14" stroke="none" fill="currentColor">Im</text>'
    for lab, x, y in pts:
        b += f'<circle cx="{s(x):.1f}" cy="{t(y):.1f}" r="3" fill="var(--blue)" stroke="none"/><text x="{s(x)+5:.1f}" y="{t(y)-5:.1f}" stroke="none" fill="currentColor">{lab}</text>'
    return SVG(b, "0 0 200 200", 200)

R3 = 3 ** 0.5

# ---------------- DAY 43: Review Ch 17 ----------------
W[43] = dict(
summary=r"""<p>Checklist: domains and ranges of inverse circular functions, sketching \(\frac1{f}\) and \(|f|\), loci and conics (parabola, ellipse, hyperbola), eliminating parameters, and converting between polar and Cartesian forms.</p>""",
examples=[],
qs=[
 dict(id="d43q1",sec="Review",kind="drill",tech="TF",q=r"<b>Section A.</b>",
  parts=[r"Evaluate \(\cos^{-1}\left(\cos\frac{4\pi}3\right)\).",r"Write \(r=8\sin\theta\) in Cartesian form."],
  s=P(r"<b>a.</b>")+
    A(r"\cos\tfrac{4\pi}3&=-\tfrac12",
      r"\cos^{-1}\left(-\tfrac12\right)&=\boxed{\tfrac{2\pi}3}&&\text{range of $\cos^{-1}$ is $[0,\pi]$}")+
    P(r"The answer isn't \(\frac{4\pi}3\), because that's outside \([0,\pi]\).")+
    P(r"<b>b.</b>")+
    A(r"r^2&=8r\sin\theta&&\text{multiply by $r$}",
      r"x^2+y^2&=8y",
      r"x^2+y^2-8y+16&=16&&\text{complete the square}",
      r"&\boxed{x^2+(y-4)^2=16}")),
 dict(id="d43q2",sec="Review",kind="worded",tech="TF",q=r"Solve \(|3-x|\gt2\).",
  s=P(r"\(|A|\gt2\) means \(A\gt2\) or \(A\lt-2\).")+
    P(r"Case 1:")+
    A(r"3-x&\gt2",
      r"-x&\gt-1",
      r"x&\lt1&&\text{dividing by $-1$ reverses the sign}")+
    P(r"Case 2:")+
    A(r"3-x&\lt-2",
      r"-x&\lt-5",
      r"x&\gt5")+
    P(r"\(\boxed{x\lt1\text{ or }x\gt5}\)")),
 dict(id="d43q3",sec="Review",kind="worded",tech="TF",q=r"Point \(P\) moves so that its distance from \((3,0)\) is half its distance from the line \(x=12\). Find the equation of its path and identify the curve.",
  s=P(r"Let \(P\) be \((x,y)\). Its distance from the line \(x=12\) is \(|x-12|\).")+
    A(r"\sqrt{(x-3)^2+y^2}&=\tfrac12|x-12|",
      r"(x-3)^2+y^2&=\tfrac14(x-12)^2&&\text{square both sides}",
      r"4(x^2-6x+9)+4y^2&=x^2-24x+144",
      r"4x^2-24x+36+4y^2&=x^2-24x+144",
      r"3x^2+4y^2&=108",
      r"\frac{x^2}{36}+\frac{y^2}{27}&=1&&\text{divide by $108$}")+
    P(r"\(\boxed{\frac{x^2}{36}+\frac{y^2}{27}=1}\)")+
    P(r"The path is an ellipse with centre \((0,0)\).")),
 dict(id="d43q4",sec="Review",kind="mc",tech="TF",q=r"The range of \(y=2\tan^{-1}x\) is",opts=[r"\(\mathbb R\)",r"\((-\pi,\pi)\)",r"\(\left(-\frac\pi2,\frac\pi2\right)\)",r"\([-\pi,\pi]\)",r"\((0,2\pi)\)"],s=A(r"-\tfrac\pi2&\lt\tan^{-1}x\lt\tfrac\pi2&&\text{range of $\tan^{-1}$}",
      r"-\pi&\lt2\tan^{-1}x\lt\pi&&\text{multiply by $2$}")+
    P(r"The endpoints are never reached, so the range is \((-\pi,\pi)\).")+
    P(r"\(\boxed{\text{B}}\)")),
 dict(id="d43q5",sec="Review",kind="mc",tech="TF",q=r"For \(x\in[0,2\pi]\), the vertical asymptotes of \(y=\operatorname{cosec}x\) are",opts=[r"\(x=\frac\pi2,\frac{3\pi}2\)",r"\(x=0,\pi,2\pi\)",r"\(x=\pi\) only",r"\(x=\frac\pi4,\frac{5\pi}4\)",r"none"],s=A(r"\operatorname{cosec}x&=\frac1{\sin x}")+
    P(r"The asymptotes are where the denominator is zero.")+
    A(r"\sin x&=0",
      r"x&=0,\ \pi,\ 2\pi")+
    P(r"\(\boxed{\text{B}}\)")),
 dict(id="d43q6",sec="Review",kind="mc",tech="TF",q=r"The asymptotes of \(\frac{x^2}9-\frac{y^2}4=1\) are",opts=[r"\(y=\pm\frac32x\)",r"\(y=\pm\frac23x\)",r"\(y=\pm\frac49x\)",r"\(y=\pm\frac94x\)",r"\(x=\pm3\)"],s=A(r"a&=3",
      r"b&=2",
      r"y&=\pm\frac bax&&\text{asymptotes of $\frac{x^2}{a^2}-\frac{y^2}{b^2}=1$}",
      r"&=\pm\tfrac23x")+
    P(r"\(\boxed{\text{B}}\)")),
 dict(id="d43q7",sec="Review",kind="mc",tech="TF",q=r"The curve \(x=2\cos t,\ y=2\sin t\), \(t\in[0,\pi]\), is",opts=[r"a full circle",r"the upper semicircle of radius \(2\)",r"the right semicircle of radius \(2\)",r"a quarter circle",r"an ellipse"],s=A(r"x^2+y^2&=4\cos^2t+4\sin^2t",
      r"&=4&&\text{circle of radius $2$}")+
    P(r"For \(t\in[0,\pi]\), \(\sin t\ge0\), so \(y\ge0\). \(x\) goes from \(2\) to \(-2\), so it's the whole upper half.")+
    P(r"\(\boxed{\text{B}}\)")),
 dict(id="d43q8",sec="Review",kind="mc",tech="TF",q=r"The polar point \(\left(-2,\frac\pi3\right)\) has Cartesian coordinates",opts=[r"\((1,\sqrt3)\)",r"\((-1,-\sqrt3)\)",r"\((-1,\sqrt3)\)",r"\((1,-\sqrt3)\)",r"\((-\sqrt3,-1)\)"],s=A(r"x&=r\cos\theta",
      r"&=-2\cos\tfrac\pi3",
      r"&=-1",
      r"y&=r\sin\theta",
      r"&=-2\sin\tfrac\pi3",
      r"&=-\sqrt3")+
    P(r"\(\boxed{\text{B}}\)")),
 dict(id="d43q9",sec="Review",kind="mc",tech="TF",q=r"The solution set of \(|x-2|\le3\) is",opts=[r"\([-1,5]\)",r"\((-1,5)\)",r"\([-5,1]\)",r"\((-\infty,-1]\cup[5,\infty)\)",r"\([2,5]\)"],s=A(r"-3&\le x-2\le3&&\text{$|A|\le3$ means $-3\le A\le3$}",
      r"-1&\le x\le5&&\text{add $2$}")+
    P(r"\(\boxed{\text{A}}\)")),
 dict(id="d43q10",sec="Review",kind="ext",tech="TF",min=20,q=r"<b>Extended response.</b> Let \(f(x)=x^2-2x-3\) and \(g(x)=\dfrac1{f(x)}\).",
  parts=[r"State the equations of the asymptotes of \(y=g(x)\).",r"Find the coordinates of the turning point of \(y=g(x)\) and its \(y\)-intercept.",r"Solve \(g(x)=\frac15\).",r"Find the values of \(k\) for which \(g(x)=k\) has no solution."],
  s=P(r"<b>a.</b>")+
    P(r"Vertical asymptotes are where \(f(x)=0\).")+
    A(r"x^2-2x-3&=0",
      r"(x-3)(x+1)&=0",
      r"x&=3\ \text{or}\ x=-1")+
    P(r"As \(x\to\pm\infty\), \(f(x)\to\infty\), so \(g(x)\to0\). The horizontal asymptote is \(y=0\).")+
    A(r"&\boxed{x=-1,\ x=3,\ y=0}")+
    P(r"<b>b.</b>")+
    A(r"f(x)&=(x-1)^2-4&&\text{complete the square}")+
    P(r"\(f\) has a local minimum at \((1,-4)\). The reciprocal has a local maximum there.")+
    A(r"g(1)&=\frac1{-4}",
      r"&=-\tfrac14")+
    P(r"Turning point: \(\boxed{\left(1,-\tfrac14\right)}\)")+
    A(r"g(0)&=\frac1{f(0)}",
      r"&=\boxed{-\tfrac13}&&\text{$y$-intercept}")+
    P(r"<b>c.</b>")+
    A(r"\frac1{f(x)}&=\frac15",
      r"f(x)&=5",
      r"x^2-2x-3&=5",
      r"x^2-2x-8&=0",
      r"(x-4)(x+2)&=0")+
    P(r"\(\boxed{x=4\text{ or }-2}\)")+
    P(r"<b>d.</b>")+
    P(r"Find the range of \(g\) from the range of \(f\), which is \([-4,\infty)\).")+
    P(r"When \(-4\le f(x)\lt0\), \(g(x)\le-\tfrac14\). When \(f(x)\gt0\), \(g(x)\gt0\).")+
    A(r"\operatorname{ran}g&=\left(-\infty,-\tfrac14\right]\cup(0,\infty)")+
    P(r"There's no solution when \(k\) is outside this range.")+
    P(r"\(\boxed{-\tfrac14\lt k\le0}\)")),
 dict(id="d43q11",sec="Review",kind="ext",tech="TF",min=20,q=r"<b>Extended response.</b> A curve has parametric equations \(x=2+3\cos t,\ y=3\sin t\), \(t\in[0,2\pi]\).",
  parts=[r"Find its Cartesian equation and describe it.",r"Show that its polar equation satisfies \(r^2-4r\cos\theta-5=0\).",r"Find where the curve crosses the \(y\)-axis.",r"Find the values of \(t\) at those points."],
  s=P(r"<b>a.</b>")+
    A(r"x-2&=3\cos t",
      r"y&=3\sin t",
      r"(x-2)^2+y^2&=9\cos^2t+9\sin^2t",
      r"&\boxed{(x-2)^2+y^2=9}")+
    P(r"It's a circle with centre \((2,0)\) and radius \(3\).")+
    P(r"<b>b.</b>")+
    A(r"x^2-4x+4+y^2&=9&&\text{expand}",
      r"(x^2+y^2)-4x-5&=0",
      r"r^2-4r\cos\theta-5&=0&&\text{$x^2+y^2=r^2$, $x=r\cos\theta$}")+
    P(r"as required.")+
    P(r"<b>c.</b>")+
    P(r"On the \(y\)-axis, \(x=0\).")+
    A(r"(0-2)^2+y^2&=9",
      r"y^2&=5",
      r"y&=\pm\sqrt5",
      r"&\boxed{(0,\pm\sqrt5)}")+
    P(r"<b>d.</b>")+
    A(r"2+3\cos t&=0&&\text{$x=0$}",
      r"\cos t&=-\tfrac23")+
    P(r"Cosine is negative in Q2 and Q3.")+
    A(r"t&=\boxed{\cos^{-1}\left(-\tfrac23\right),\ 2\pi-\cos^{-1}\left(-\tfrac23\right)}")),
])

# ---------------- DAY 44: 18A-18D ----------------
W[44] = dict(
summary=r"""
<ul>
<li><b>Complex numbers</b> (18A): \(i^2=-1\), \(z=a+bi\) with \(\operatorname{Re}z=a\), \(\operatorname{Im}z=b\). Equal complex numbers have equal real parts and equal imaginary parts. Powers of \(i\) cycle with period \(4\).</li>
<li><b>Multiplication and division</b> (18B): expand as usual and replace \(i^2\) by \(-1\). The conjugate is \(\bar z=a-bi\), and \(z\bar z=a^2+b^2=|z|^2\). Divide by multiplying top and bottom by the conjugate of the denominator.</li>
<li><b>Argand diagram</b> (18C): plot \(a+bi\) at \((a,b)\). \(\bar z\) is the reflection in the real axis, and multiplying by \(i\) rotates \(90^\circ\) anticlockwise.</li>
<li><b>Quadratics</b> (18D): when \(\Delta\lt0\), \(z=\dfrac{-b\pm i\sqrt{-\Delta}}{2a}\). Real-coefficient quadratics have conjugate roots.</li>
</ul>""",
examples=[
 dict(q=r"Simplify \((2+3i)(1-i)\).",s=A(r"&=2-2i+3i-3i^2",r"&=2+i+3=\boxed{5+i}")),
 dict(q=r"Solve \(z^2+4z+13=0\).",s=A(r"z&=\frac{-4\pm\sqrt{16-52}}2=\frac{-4\pm6i}2",r"&=\boxed{-2\pm3i}")),
],
qs=[
 dict(id="d44q1",sec="18A",kind="drill",tech="TF",q=r"Simplify.",
  parts=[r"\(i^7\)",r"\((3-2i)+2(1+4i)\)",r"\(\operatorname{Re}\) and \(\operatorname{Im}\) of \((1+i)^2\)"],
  s=P(r"<b>a.</b>")+
    A(r"i^7&=i^4\times i^3",
      r"&=1\times(-i)&&\text{$i^4=1$, $i^3=-i$}",
      r"&=\boxed{-i}")+
    P(r"<b>b.</b>")+
    A(r"(3-2i)+2(1+4i)&=3-2i+2+8i",
      r"&=\boxed{5+6i}")+
    P(r"<b>c.</b>")+
    A(r"(1+i)^2&=1+2i+i^2",
      r"&=1+2i-1",
      r"&=2i",
      r"&\boxed{\operatorname{Re}=0,\ \operatorname{Im}=2}")),
 dict(id="d44q2",sec="18B",kind="drill",tech="TF",q=r"Express in the form \(a+bi\).",
  parts=[r"\((2+i)(3-4i)\)",r"\(\dfrac{1+2i}{3-i}\)"],
  s=P(r"<b>a.</b>")+
    A(r"(2+i)(3-4i)&=6-8i+3i-4i^2",
      r"&=6-5i+4&&\text{$i^2=-1$}",
      r"&=\boxed{10-5i}")+
    P(r"<b>b.</b>")+
    A(r"\frac{1+2i}{3-i}&=\frac{(1+2i)(3+i)}{(3-i)(3+i)}&&\text{multiply by the conjugate}",
      r"&=\frac{3+i+6i+2i^2}{9+1}",
      r"&=\frac{1+7i}{10}",
      r"&=\boxed{\tfrac1{10}+\tfrac7{10}i}")),
 dict(id="d44q3",sec="18B",kind="worded",tech="TF",q=r"Find real \(x\) and \(y\) such that \((x+yi)(2-i)=8+i\).",
  s=A(r"x+yi&=\frac{8+i}{2-i}",
      r"&=\frac{(8+i)(2+i)}{5}",
      r"&=\frac{16+10i+i^2}{5}",
      r"&=\frac{15+10i}5",
      r"&=3+2i")+
    P(r"\(\boxed{x=3,\ y=2}\)")),
 dict(id="d44q4",sec="18B",kind="worded",tech="TF",q=r"Find \(z\) if \(z+2\bar z=6-3i\).",
  s=P(r"Let \(z=a+bi\) with \(a,b\in\mathbb R\), so \(\bar z=a-bi\).")+
    A(r"(a+bi)+2(a-bi)&=6-3i",
      r"3a-bi&=6-3i")+
    P(r"Equate real parts.")+
    A(r"3a&=6",
      r"a&=2")+
    P(r"Equate imaginary parts.")+
    A(r"-b&=-3",
      r"b&=3",
      r"&\boxed{z=2+3i}")),
 dict(id="d44q5",sec="18B",kind="worded",tech="TF",q=r"Find the square roots of \(-5+12i\).",
  s=A(r"(a+bi)^2&=a^2-b^2+2abi",
      r"&=-5+12i",
      r"a^2-b^2&=-5",
      r"ab&=6",
      r"a^2-\tfrac{36}{a^2}&=-5",
      r"a^4+5a^2-36&=0",
      r"(a^2+9)(a^2-4)&=0",
      r"a&=\pm2,\ b=\pm3",
      r"&\boxed{\pm(2+3i)}")),
 dict(id="d44q6",sec="18C",kind="worded",tech="TF",q=r"Let \(z=1+\sqrt3\,i\). Find \(|z|\), \(\bar z\) and \(iz\), plot all three on an Argand diagram and describe the geometric effect of conjugating and of multiplying by \(i\).",
  s=A(r"|z|&=\sqrt{1+3}=2",
      r"\bar z&=1-\sqrt3\,i",
      r"iz&=i-\sqrt3=-\sqrt3+i")+
    ARGAND([("z",1,R3),("z̄",1,-R3),("iz",-R3,1)],3)+
    P(r"\(\boxed{|z|=2}\). \(\bar z\) is the reflection of \(z\) in the real axis; \(iz\) is \(z\) rotated \(90^\circ\) anticlockwise about \(0\).")),
 dict(id="d44q7",sec="18D",kind="drill",tech="TF",q=r"Solve over \(\mathbb C\).",
  parts=[r"\(z^2+6z+13=0\)",r"\(z^2-2z+5=0\)"],
  s=P(r"<b>a.</b>")+
    A(r"(z+3)^2&=-4",
      r"&\boxed{z=-3\pm2i}")+
    P(r"<b>b.</b>")+
    A(r"(z-1)^2&=-4",
      r"&\boxed{z=1\pm2i}")),
 dict(id="d44q8",sec="18D",kind="worded",tech="TF",q=r"One root of \(z^2+bz+c=0\), where \(b,c\in\mathbb R\), is \(3-i\). Find \(b\) and \(c\).",
  s=P(r"The coefficients are real, so the roots are a conjugate pair: \(3-i\) and \(3+i\).")+
    A(r"\text{sum of roots}&=(3-i)+(3+i)",
      r"&=6",
      r"-b&=6&&\text{sum $=-b$}",
      r"b&=-6",
      r"\text{product of roots}&=(3-i)(3+i)",
      r"&=9+1",
      r"&=10",
      r"c&=10&&\text{product $=c$}")+
    P(r"\(\boxed{b=-6,\ c=10}\)")),
 dict(id="d44q9",sec="18B",kind="proof",tech="TF",q=r"Prove that for every complex number \(z\), \(z\bar z=|z|^2\) and \(z+\bar z\) is real.",
  s=P(r"Let \(z=a+bi\) with \(a,b\in\mathbb R\), so \(\bar z=a-bi\).")+
    A(r"z\bar z&=(a+bi)(a-bi)",
      r"&=a^2-b^2i^2&&\text{difference of two squares}",
      r"&=a^2+b^2",
      r"&=\left(\sqrt{a^2+b^2}\right)^2",
      r"&=|z|^2")+
    P(r"Now the sum.")+
    A(r"z+\bar z&=(a+bi)+(a-bi)",
      r"&=2a&&\text{real, as $a\in\mathbb R$}")+
    P(r"\(\boxed{\text{Proved}}\)")),
])

# ---------------- DAY 45: 18E-18G ----------------
W[45] = dict(
summary=r"""
<ul>
<li><b>Polynomials over \(\mathbb C\)</b> (18E): if \(P(a)=0\), then \(z-a\) is a factor. A polynomial of degree \(n\) has \(n\) roots over \(\mathbb C\) (counting repeats), and non-real roots of real polynomials come in conjugate pairs.</li>
<li><b>Polar form</b> (18F): \(z=r\operatorname{cis}\theta=r(\cos\theta+i\sin\theta)\) with \(r=|z|\) and \(\theta=\operatorname{Arg}z\in(-\pi,\pi]\). Multiply: multiply moduli and add arguments. Divide: divide moduli and subtract arguments. So \((r\operatorname{cis}\theta)^n=r^n\operatorname{cis}n\theta\).</li>
<li><b>Subsets of the plane</b> (18G): \(|z-a|=r\) is a circle centre \(a\), radius \(r\). \(|z-a|=|z-b|\) is the perpendicular bisector of \(a\) and \(b\). \(\operatorname{Arg}(z-a)=\theta\) is a ray from \(a\) (not including \(a\)).</li>
</ul>""",
examples=[
 dict(q=r"Solve \(z^3=1\) over \(\mathbb C\).",
      s=A(r"z^3-1&=(z-1)(z^2+z+1)=0",r"z&=1\text{ or }z=\frac{-1\pm\sqrt{-3}}2",r"&\boxed{1,\ -\tfrac12\pm\tfrac{\sqrt3}2i}")),
 dict(q=r"Write \(1+i\) in polar form.",s=A(r"r&=\sqrt2,\ \theta=\tfrac\pi4",r"&\boxed{\sqrt2\operatorname{cis}\tfrac\pi4}")),
],
qs=[
 dict(id="d45q1",sec="18E",kind="worded",tech="TF",q=r"Let \(P(z)=z^3-3z^2+4z-2\). Show that \(z-1\) is a factor and solve \(P(z)=0\).",
  s=A(r"P(1)&=1-3+4-2",
      r"&=0")+
    P(r"So \(z-1\) is a factor (factor theorem), as required.")+
    A(r"P(z)&=(z-1)(z^2-2z+2)&&\text{divide by $z-1$}")+
    P(r"Solve the quadratic factor by completing the square.")+
    A(r"z^2-2z+2&=0",
      r"(z-1)^2&=-1",
      r"z-1&=\pm i",
      r"z&=1\pm i")+
    P(r"\(\boxed{z=1,\ 1\pm i}\)")),
 dict(id="d45q2",sec="18E",kind="worded",tech="TF",q=r"Show that \(2i\) is a root of \(z^3+2z^2+4z+8=0\) and find the other roots.",
  s=A(r"(2i)^3+2(2i)^2+4(2i)+8&=-8i-8+8i+8",
      r"&=0")+
    P(r"So \(2i\) is a root, as required.")+
    P(r"The coefficients are real, so the conjugate \(-2i\) is also a root.")+
    A(r"(z-2i)(z+2i)&=z^2+4&&\text{a factor}",
      r"z^3+2z^2+4z+8&=(z^2+4)(z+2)",
      r"z+2&=0",
      r"z&=-2")+
    P(r"\(\boxed{z=\pm2i,\ -2}\)")),
 dict(id="d45q3",sec="18E",kind="worded",tech="TF",q=r"Solve \(z^4-16=0\) over \(\mathbb C\) and plot the roots.",
  s=A(r"z^4-16&=0",
      r"(z^2-4)(z^2+4)&=0&&\text{difference of two squares}",
      r"z^2&=4\ \text{or}\ z^2=-4",
      r"&\boxed{z=\pm2,\ \pm2i}")+
    P(r"Every root has modulus \(2\). On an Argand diagram they're at \(2\), \(2i\), \(-2\) and \(-2i\), spaced \(90^\circ\) apart on the circle \(|z|=2\), so they're the corners of a square.")),
 dict(id="d45q4",sec="18F",kind="drill",tech="TF",q=r"Write in polar form, with \(\operatorname{Arg}\in(-\pi,\pi]\).",
  parts=[r"\(-1+\sqrt3\,i\)",r"\(-2-2i\)",r"\(3i\)"],
  s=P(r"<b>a.</b>")+
    A(r"r&=\sqrt{(-1)^2+(\sqrt3)^2}",
      r"&=2")+
    P(r"The point is in Q2, with reference angle \(\tan^{-1}\sqrt3=\frac\pi3\).")+
    A(r"\theta&=\pi-\tfrac\pi3",
      r"&=\tfrac{2\pi}3",
      r"&\boxed{2\operatorname{cis}\tfrac{2\pi}3}")+
    P(r"<b>b.</b>")+
    A(r"r&=\sqrt{(-2)^2+(-2)^2}",
      r"&=2\sqrt2")+
    P(r"The point is in Q3, with reference angle \(\tan^{-1}1=\frac\pi4\).")+
    A(r"\theta&=-\left(\pi-\tfrac\pi4\right)",
      r"&=-\tfrac{3\pi}4")+
    P(r"\(\boxed{2\sqrt2\operatorname{cis}\left(-\tfrac{3\pi}4\right)}\)")+
    P(r"<b>c.</b>")+
    P(r"\(3i\) is on the positive imaginary axis, \(3\) units from the origin.")+
    A(r"r&=3",
      r"\theta&=\tfrac\pi2",
      r"&\boxed{3\operatorname{cis}\tfrac\pi2}")),
 dict(id="d45q5",sec="18F",kind="drill",tech="TF",q=r"Write in Cartesian form.",
  parts=[r"\(4\operatorname{cis}\left(-\frac\pi6\right)\)",r"\(\sqrt2\operatorname{cis}\frac{3\pi}4\)"],
  s=P(r"Use \(r\operatorname{cis}\theta=r(\cos\theta+i\sin\theta)\).")+
    P(r"<b>a.</b>")+
    A(r"4\operatorname{cis}\left(-\tfrac\pi6\right)&=4\left(\cos\left(-\tfrac\pi6\right)+i\sin\left(-\tfrac\pi6\right)\right)",
      r"&=4\left(\tfrac{\sqrt3}2-\tfrac12i\right)",
      r"&=\boxed{2\sqrt3-2i}")+
    P(r"<b>b.</b>")+
    A(r"\sqrt2\operatorname{cis}\tfrac{3\pi}4&=\sqrt2\left(\cos\tfrac{3\pi}4+i\sin\tfrac{3\pi}4\right)",
      r"&=\sqrt2\left(-\tfrac{\sqrt2}2+\tfrac{\sqrt2}2i\right)",
      r"&=\boxed{-1+i}")),
 dict(id="d45q6",sec="18F",kind="worded",tech="TF",q=r"Let \(z=2\operatorname{cis}\frac\pi3\) and \(w=3\operatorname{cis}\frac\pi4\). Find \(zw\), \(\frac zw\) and \(z^3\) in polar form, and write \(z^3\) in Cartesian form.",
  s=A(r"zw&=6\operatorname{cis}\left(\tfrac\pi3+\tfrac\pi4\right)",
      r"&=6\operatorname{cis}\tfrac{7\pi}{12}",
      r"\tfrac zw&=\tfrac23\operatorname{cis}\left(\tfrac\pi3-\tfrac\pi4\right)",
      r"&=\tfrac23\operatorname{cis}\tfrac\pi{12}",
      r"z^3&=8\operatorname{cis}\pi=-8")+
    P(r"\(\boxed{6\operatorname{cis}\tfrac{7\pi}{12};\ \tfrac23\operatorname{cis}\tfrac\pi{12};\ -8}\)")),
 dict(id="d45q7",sec="18F",kind="worded",tech="TF",q=r"Use polar form to evaluate \((1+i)^8\).",
  s=A(r"|1+i|&=\sqrt{1^2+1^2}",
      r"&=\sqrt2",
      r"\operatorname{Arg}(1+i)&=\tfrac\pi4&&\text{Q1}",
      r"1+i&=\sqrt2\operatorname{cis}\tfrac\pi4",
      r"(1+i)^8&=(\sqrt2)^8\operatorname{cis}\left(8\times\tfrac\pi4\right)&&\text{de Moivre's theorem}",
      r"&=16\operatorname{cis}2\pi",
      r"&=16")+
    P(r"\(\boxed{16}\)")),
 dict(id="d45q8",sec="18G",kind="worded",tech="TF",q=r"Describe and give the Cartesian equation of (i) \(\{z:|z-2+i|=3\}\) and (ii) \(\{z:|z-1|=|z+i|\}\).",
  s=P(r"(i) \(|z-(2-i)|=3\) is all points \(3\) units from \(2-i\). Let \(z=x+yi\).")+
    A(r"|(x-2)+(y+1)i|&=3",
      r"(x-2)^2+(y+1)^2&=9")+
    P(r"(ii) \(|z-1|=|z+i|\) is all points the same distance from \(1\) and \(-i\), which is a perpendicular bisector.")+
    A(r"(x-1)^2+y^2&=x^2+(y+1)^2",
      r"-2x+1&=2y+1",
      r"y&=-x")+
    P(r"\(\boxed{\text{(i) circle centre }2-i,\ r=3;\ \text{(ii) the line }y=-x}\)")),
 dict(id="d45q9",sec="18G",kind="worded",tech="TF",q=r"Sketch \(S=\{z:|z|\le2\}\cap\left\{z:0\le\operatorname{Arg}z\le\frac\pi2\right\}\) and find its area.",
  s=P(r"The closed disc of radius \(2\) intersected with the first quadrant (including the positive axes): a quarter disc.")+
    A(r"\text{Area}&=\tfrac14\pi(2)^2",
      r"&=\boxed{\pi}")),
])

# ---------------- DAY 46: Review Ch 18 ----------------
W[46] = dict(
summary=r"""<p>Checklist: arithmetic and conjugates, division, solving quadratics and higher polynomials over \(\mathbb C\) (conjugate roots), polar form with the principal argument, multiplying in polar form, and regions of the complex plane.</p>""",
examples=[],
qs=[
 dict(id="d46q1",sec="Review",kind="drill",tech="TF",q=r"<b>Section A.</b>",
  parts=[r"Expand \((3-i)^2\).",r"Find \(|8-6i|\)."],
  s=P(r"<b>a.</b>")+
    A(r"(3-i)^2&=9-6i+i^2",
      r"&=9-6i-1&&\text{$i^2=-1$}",
      r"&=\boxed{8-6i}")+
    P(r"<b>b.</b>")+
    A(r"|8-6i|&=\sqrt{8^2+(-6)^2}",
      r"&=\sqrt{100}",
      r"&=\boxed{10}")),
 dict(id="d46q2",sec="Review",kind="worded",tech="TF",q=r"Solve \(z^2+2z+5=0\) and show the roots on an Argand diagram.",
  s=P(r"Complete the square.")+
    A(r"z^2+2z+1+4&=0",
      r"(z+1)^2&=-4",
      r"z+1&=\pm2i",
      r"&\boxed{z=-1\pm2i}")+
    ARGAND([("−1+2i",-1,2),("−1−2i",-1,-2)],3)+
    P(r"The roots are conjugates, so they're reflections of each other in the real axis.")),
 dict(id="d46q3",sec="Review",kind="worded",tech="TF",q=r"Given that \(1+i\) is a root of \(z^3+az+b=0\) with \(a,b\in\mathbb R\), find \(a\), \(b\) and the other roots.",
  s=A(r"(1+i)^3&=(1+i)(2i)",
      r"&=-2+2i",
      r"-2+2i+a(1+i)+b&=0",
      r"\operatorname{Im}:\ 2+a&=0",
      r"a&=-2",
      r"\operatorname{Re}:\ -2+a+b&=0",
      r"b&=4",
      r"z^3-2z+4&=(z^2-2z+2)(z+2)")+
    P(r"\(\boxed{a=-2,\ b=4;\ \text{roots }1\pm i,\ -2}\)")),
 dict(id="d46q4",sec="Review",kind="mc",tech="TF",q=r"\(i^{23}\) equals",opts=[r"\(1\)",r"\(i\)",r"\(-1\)",r"\(-i\)",r"\(23i\)"],s=P(r"The powers of \(i\) repeat every \(4\).")+
    A(r"23&=4\times5+3",
      r"i^{23}&=(i^4)^5\times i^3",
      r"&=1\times(-i)",
      r"&=-i")+
    P(r"\(\boxed{\text{D}}\)")),
 dict(id="d46q5",sec="Review",kind="mc",tech="TF",q=r"The conjugate of \(2-3i\) is",opts=[r"\(-2+3i\)",r"\(2+3i\)",r"\(-2-3i\)",r"\(3-2i\)",r"\(\frac1{2-3i}\)"],s=P(r"The conjugate of \(a+bi\) is \(a-bi\): only the sign of the imaginary part changes.")+
    A(r"\overline{2-3i}&=2+3i")+
    P(r"\(\boxed{\text{B}}\)")),
 dict(id="d46q6",sec="Review",kind="mc",tech="TF",q=r"\(|3+4i|\) is",opts=[r"\(7\)",r"\(25\)",r"\(5\)",r"\(\sqrt7\)",r"\(1\)"],s=A(r"|3+4i|&=\sqrt{3^2+4^2}",
      r"&=\sqrt{25}",
      r"&=5")+
    P(r"\(\boxed{\text{C}}\)")),
 dict(id="d46q7",sec="Review",kind="mc",tech="TF",q=r"\(\operatorname{Arg}(-1-i)\) is",opts=[r"\(\frac\pi4\)",r"\(\frac{5\pi}4\)",r"\(-\frac{3\pi}4\)",r"\(-\frac\pi4\)",r"\(\frac{3\pi}4\)"],s=P(r"\(-1-i\) is in Q3, with reference angle \(\tan^{-1}1=\frac\pi4\). The principal argument is in \((-\pi,\pi]\), so measure clockwise from the positive real axis.")+
    A(r"\operatorname{Arg}(-1-i)&=-\left(\pi-\tfrac\pi4\right)",
      r"&=-\tfrac{3\pi}4")+
    P(r"\(\boxed{\text{C}}\)")),
 dict(id="d46q8",sec="Review",kind="mc",tech="TF",q=r"\(\frac1i\) equals",opts=[r"\(i\)",r"\(-i\)",r"\(1\)",r"\(-1\)",r"undefined"],s=A(r"\frac1i&=\frac1i\times\frac{-i}{-i}&&\text{multiply by the conjugate}",
      r"&=\frac{-i}{-i^2}",
      r"&=\frac{-i}{1}",
      r"&=-i")+
    P(r"\(\boxed{\text{B}}\)")),
 dict(id="d46q9",sec="Review",kind="mc",tech="TF",q=r"\(2\operatorname{cis}\frac\pi2\times3\operatorname{cis}\frac\pi3\) equals",opts=[r"\(6\operatorname{cis}\frac\pi6\)",r"\(5\operatorname{cis}\frac{5\pi}6\)",r"\(6\operatorname{cis}\frac{5\pi}6\)",r"\(6\operatorname{cis}\frac{\pi^2}6\)",r"\(\frac23\operatorname{cis}\frac\pi6\)"],s=P(r"Multiply the moduli and add the arguments.")+
    A(r"2\operatorname{cis}\tfrac\pi2\times3\operatorname{cis}\tfrac\pi3&=(2\times3)\operatorname{cis}\left(\tfrac\pi2+\tfrac\pi3\right)",
      r"&=6\operatorname{cis}\tfrac{5\pi}6")+
    P(r"\(\boxed{\text{C}}\)")),
 dict(id="d46q10",sec="Review",kind="ext",tech="TF",min=20,q=r"<b>Extended response.</b> Let \(P(z)=z^3-5z^2+9z-5\).",
  parts=[r"Show that \(z=1\) is a root, and hence solve \(P(z)=0\).",r"Plot the three roots \(A,B,C\) on an Argand diagram.",r"Show that triangle \(ABC\) is right-angled and isosceles, and find its area.",r"Check that the sum of the roots equals \(5\), and explain why."],
  s=P(r"<b>a.</b>")+
    A(r"P(1)&=1-5+9-5",
      r"&=0")+
    P(r"So \(z=1\) is a root, and \(z-1\) is a factor.")+
    A(r"P(z)&=(z-1)(z^2-4z+5)&&\text{divide by $z-1$}",
      r"z^2-4z+5&=0",
      r"(z-2)^2&=-1&&\text{complete the square}",
      r"z-2&=\pm i",
      r"&\boxed{z=1,\ 2\pm i}")+
    P(r"<b>b.</b>")+
    ARGAND([("A",1,0),("B",2,1),("C",2,-1)],3)+
    P(r"<b>c.</b>")+
    P(r"Let \(A=(1,0)\), \(B=(2,1)\) and \(C=(2,-1)\).")+
    A(r"\vec{AB}&=(1,1)",
      r"\vec{AC}&=(1,-1)",
      r"\vec{AB}\cdot\vec{AC}&=1-1",
      r"&=0&&\text{right angle at $A$}",
      r"|AB|&=\sqrt2",
      r"|AC|&=\sqrt2&&\text{two equal sides}")+
    P(r"So the triangle is right-angled and isosceles, as required.")+
    A(r"\text{Area}&=\tfrac12\times\sqrt2\times\sqrt2",
      r"&=\boxed{1}")+
    P(r"<b>d.</b>")+
    A(r"1+(2+i)+(2-i)&=5")+
    P(r"To see why, let the roots be \(\alpha\), \(\beta\) and \(\gamma\).")+
    A(r"P(z)&=(z-\alpha)(z-\beta)(z-\gamma)")+
    P(r"When this is expanded, the coefficient of \(z^2\) is \(-(\alpha+\beta+\gamma)\). In \(P(z)\) it is \(-5\).")+
    A(r"\alpha+\beta+\gamma&=5")),
 dict(id="d46q11",sec="Review",kind="ext",tech="TF",min=20,q=r"<b>Extended response.</b> Let \(z=1+\sqrt3\,i\).",
  parts=[r"Write \(z\) in polar form.",r"Find \(z^6\).",r"Find the smallest positive integer \(n\) for which \(z^n\) is a negative real number, and evaluate \(z^n\).",r"Describe the set \(\{w:|w-z|\le1\}\) and find the least and greatest values of \(|w|\) in it."],
  s=P(r"<b>a.</b>")+
    A(r"|z|&=\sqrt{1^2+(\sqrt3)^2}",
      r"&=2",
      r"\operatorname{Arg}(z)&=\tan^{-1}\sqrt3&&\text{Q1}",
      r"&=\tfrac\pi3",
      r"&\boxed{2\operatorname{cis}\tfrac\pi3}")+
    P(r"<b>b.</b>")+
    A(r"z^6&=2^6\operatorname{cis}\left(6\times\tfrac\pi3\right)&&\text{de Moivre's theorem}",
      r"&=64\operatorname{cis}2\pi",
      r"&=\boxed{64}")+
    P(r"<b>c.</b>")+
    A(r"z^n&=2^n\operatorname{cis}\tfrac{n\pi}3")+
    P(r"\(z^n\) is a negative real number when its argument is \(\pi\), or \(\pi\) plus a multiple of \(2\pi\). The smallest \(n\) gives \(\pi\).")+
    A(r"\tfrac{n\pi}3&=\pi",
      r"n&=\boxed{3}",
      r"z^3&=2^3\operatorname{cis}\pi",
      r"&=\boxed{-8}")+
    P(r"<b>d.</b>")+
    P(r"\(|w-z|\le1\) is every point within \(1\) unit of \(z\): a closed disc with centre \(z\) and radius \(1\).")+
    P(r"\(|w|\) is the distance from the origin. The closest and furthest points of the disc are on the line through \(0\) and \(z\), and \(|z|=2\).")+
    A(r"\min|w|&=2-1",
      r"&=1",
      r"\max|w|&=2+1",
      r"&=3")+
    P(r"\(\boxed{\min|w|=1,\ \max|w|=3}\)")),
])

# ---------------- DAY 47: 20A-20D ----------------
W[47] = dict(
summary=r"""
<ul>
<li><b>Linear transformations</b> (20A): \(T\begin{bmatrix}x\\y\end{bmatrix}=A\begin{bmatrix}x\\y\end{bmatrix}\). The columns of \(A\) are the images of \((1,0)\) and \((0,1)\).</li>
<li><b>Geometric transformations</b> (20B): dilation factor \(k\) from the \(y\)-axis \(\begin{bmatrix}k&0\\0&1\end{bmatrix}\); reflection in the \(x\)-axis \(\begin{bmatrix}1&0\\0&-1\end{bmatrix}\); reflection in \(y=x\) \(\begin{bmatrix}0&1\\1&0\end{bmatrix}\); shear parallel to the \(x\)-axis \(\begin{bmatrix}1&k\\0&1\end{bmatrix}\).</li>
<li><b>Rotations and reflections</b> (20C): rotation by \(\theta\) anticlockwise \(\begin{bmatrix}\cos\theta&-\sin\theta\\\sin\theta&\cos\theta\end{bmatrix}\); reflection in the line through \(O\) at angle \(\theta\) \(\begin{bmatrix}\cos2\theta&\sin2\theta\\\sin2\theta&-\cos2\theta\end{bmatrix}\).</li>
<li><b>Composition</b> (20D): \(S\) then \(T\) has matrix \(TS\). The first transformation is on the right.</li>
</ul>""",
examples=[
 dict(q=r"A linear transformation maps \((1,0)\) to \((2,1)\) and \((0,1)\) to \((-1,3)\). Find its matrix.",s=P(r"The images are the columns. \(\boxed{"+M([[2,-1],[1,3]])+r"}\)")),
 dict(q=r"Rotate \((3,1)\) by \(90^\circ\) anticlockwise about the origin.",s=A(r""+M([[0,-1],[1,0]])+M([[3],[1]])+"&="+M([[-1],[3]]))+P(r"\(\boxed{(-1,3)}\)")),
],
qs=[
 dict(id="d47q1",sec="20A",kind="drill",tech="TF",q=r"Find the image of \((2,-1)\) under",
  parts=[r"\("+M([[3,1],[0,2]])+r"\)",r"reflection in the \(y\)-axis"],
  s=P(r"<b>a.</b>")+
    A(r"\begin{bmatrix}3&1\\0&2\end{bmatrix}\begin{bmatrix}2\\-1\end{bmatrix}&=\begin{bmatrix}5\\-2\end{bmatrix}",
      r"&\boxed{(5,-2)}")+
    P(r"<b>b.</b>")+
    A(r"&\boxed{(-2,-1)}")),
 dict(id="d47q2",sec="20A",kind="worded",tech="TF",q=r"\(T\) is linear with \(T(1,0)=(1,2)\) and \(T(0,1)=(3,-1)\). Find the matrix of \(T\) and the image of \((2,5)\).",
  s=A(r"A&=\begin{bmatrix}1&3\\2&-1\end{bmatrix}",
      r"A\begin{bmatrix}2\\5\end{bmatrix}&=\begin{bmatrix}2+15\\4-5\end{bmatrix}",
      r"&=\begin{bmatrix}17\\-1\end{bmatrix}")+
    P(r"\(\boxed{(17,-1)}\)")),
 dict(id="d47q3",sec="20A",kind="worded",tech="TF",q=r"\(T\) is linear with \(T(1,1)=(3,1)\) and \(T(1,-1)=(1,-1)\). Find the matrix of \(T\).",
  s=A(r"(1,0)&=\tfrac12\left[(1,1)+(1,-1)\right]",
      r"T(1,0)&=\tfrac12(4,0)",
      r"&=(2,0)",
      r"(0,1)&=\tfrac12\left[(1,1)-(1,-1)\right]",
      r"T(0,1)&=\tfrac12(2,2)",
      r"&=(1,1)")+
    P(r"\(\boxed{\begin{bmatrix}2&1\\0&1\end{bmatrix}}\)")),
 dict(id="d47q4",sec="20B",kind="drill",tech="TF",q=r"Write the matrix of each transformation.",
  parts=[r"Dilation of factor \(3\) from the \(y\)-axis.",r"Reflection in the line \(y=x\).",r"Shear of factor \(2\) parallel to the \(x\)-axis."],
  s=P(r"<b>a.</b>")+
    A(r"&\boxed{\begin{bmatrix}3&0\\0&1\end{bmatrix}}")+
    P(r"<b>b.</b>")+
    A(r"&\boxed{\begin{bmatrix}0&1\\1&0\end{bmatrix}}")+
    P(r"<b>c.</b>")+
    A(r"&\boxed{\begin{bmatrix}1&2\\0&1\end{bmatrix}}")),
 dict(id="d47q5",sec="20C",kind="worded",tech="TF",q=r"Write the matrix of the rotation by \(60^\circ\) anticlockwise about the origin, and find the images of \((2,0)\) and \((0,4)\).",
  s=A(r"R&=\begin{bmatrix}\frac12&-\frac{\sqrt3}2\\\frac{\sqrt3}2&\frac12\end{bmatrix}",
      r"R\begin{bmatrix}2\\0\end{bmatrix}&=\begin{bmatrix}1\\\sqrt3\end{bmatrix}",
      r"R\begin{bmatrix}0\\4\end{bmatrix}&=\begin{bmatrix}-2\sqrt3\\2\end{bmatrix}")+
    P(r"\(\boxed{(1,\sqrt3),\ (-2\sqrt3,2)}\)")),
 dict(id="d47q6",sec="20C",kind="worded",tech="TF",q=r"Find the matrix of reflection in the line \(y=\sqrt3x\), and the image of \((1,0)\).",
  s=A(r"\theta&=60^\circ,\ 2\theta=120^\circ",
      r"F&=\begin{bmatrix}-\frac12&\frac{\sqrt3}2\\\frac{\sqrt3}2&\frac12\end{bmatrix}",
      r"F\begin{bmatrix}1\\0\end{bmatrix}&=\begin{bmatrix}-\frac12\\\frac{\sqrt3}2\end{bmatrix}")+
    P(r"\(\boxed{\left(-\tfrac12,\tfrac{\sqrt3}2\right)}\): the point at angle \(0^\circ\) reflects to angle \(120^\circ\).")),
 dict(id="d47q7",sec="20D",kind="worded",tech="TF",q=r"Find the single transformation equivalent to (i) reflection in the \(x\)-axis followed by rotation of \(90^\circ\) anticlockwise, and (ii) the same two in the reverse order.",
  s=A(r"\text{(i)}\quad\begin{bmatrix}0&-1\\1&0\end{bmatrix}\begin{bmatrix}1&0\\0&-1\end{bmatrix}&=\begin{bmatrix}0&1\\1&0\end{bmatrix}",
      r"\text{(ii)}\quad\begin{bmatrix}1&0\\0&-1\end{bmatrix}\begin{bmatrix}0&-1\\1&0\end{bmatrix}&=\begin{bmatrix}0&-1\\-1&0\end{bmatrix}")+
    P(r"\(\boxed{\text{(i) reflection in }y=x;\ \text{(ii) reflection in }y=-x}\). The order matters.")),
 dict(id="d47q8",sec="20D",kind="proof",tech="TF",q=r"Prove that rotation by \(\alpha\) followed by rotation by \(\beta\) is rotation by \(\alpha+\beta\).",
  s=A(r"R_\beta R_\alpha&=\begin{bmatrix}\cos\beta&-\sin\beta\\\sin\beta&\cos\beta\end{bmatrix}\begin{bmatrix}\cos\alpha&-\sin\alpha\\\sin\alpha&\cos\alpha\end{bmatrix}",
      r"&=\begin{bmatrix}\cos\beta\cos\alpha-\sin\beta\sin\alpha&-(\cos\beta\sin\alpha+\sin\beta\cos\alpha)\\\sin\beta\cos\alpha+\cos\beta\sin\alpha&\cos\beta\cos\alpha-\sin\beta\sin\alpha\end{bmatrix}",
      r"&=\begin{bmatrix}\cos(\alpha+\beta)&-\sin(\alpha+\beta)\\\sin(\alpha+\beta)&\cos(\alpha+\beta)\end{bmatrix}")+
    P(r"\(\boxed{=R_{\alpha+\beta}}\) by the compound angle formulas.")),
 dict(id="d47q9",sec="20D",kind="worded",tech="TF",q=r"Find the matrix of a dilation of factor \(2\) from the \(x\)-axis followed by reflection in \(y=x\), and the image of \((3,4)\).",
  s=A(r"\begin{bmatrix}0&1\\1&0\end{bmatrix}\begin{bmatrix}1&0\\0&2\end{bmatrix}&=\begin{bmatrix}0&2\\1&0\end{bmatrix}",
      r"\begin{bmatrix}0&2\\1&0\end{bmatrix}\begin{bmatrix}3\\4\end{bmatrix}&=\begin{bmatrix}8\\3\end{bmatrix}")+
    P(r"\(\boxed{\begin{bmatrix}0&2\\1&0\end{bmatrix};\ (8,3)}\)")),
])

# ---------------- DAY 48: 20E-20H ----------------
W[48] = dict(
summary=r"""
<ul>
<li><b>Inverses</b> (20E): if \(T\) has matrix \(A\) with \(\det A\ne0\), the inverse transformation has matrix \(A^{-1}\). For example, the inverse of rotation by \(\theta\) is rotation by \(-\theta\).</li>
<li><b>Images of graphs</b> (20F): write \((x,y)=A^{-1}(x',y')\), substitute into the equation of the curve, then drop the dashes.</li>
<li><b>Area</b> (20G): areas are multiplied by \(|\det A|\). If \(\det A\lt0\) the orientation is reversed; if \(\det A=0\) the plane collapses onto a line.</li>
<li><b>General transformations</b> (20H): \(x'=Ax+b\) is a linear transformation followed by a translation by \(b\).</li>
</ul>""",
examples=[
 dict(q=r"Find the image of \(y=x^2\) under a dilation of factor \(2\) from the \(y\)-axis.",
      s=A(r"x'&=2x,\ y'=y\Rightarrow x=\tfrac{x'}2",r"y'&=\left(\tfrac{x'}2\right)^2")+P(r"\(\boxed{y=\tfrac{x^2}4}\)")),
 dict(q=r"A triangle of area \(5\) is mapped by \("+M([[3,1],[2,4]])+r"\). Find the area of its image.",s=A(r"\det&=12-2=10",r"\text{area}&=5\times10=\boxed{50}")),
],
qs=[
 dict(id="d48q1",sec="20E",kind="drill",tech="TF",q=r"Find the matrix of the inverse transformation.",
  parts=[r"The shear \("+M([[1,2],[0,1]])+r"\).",r"Rotation by \(30^\circ\) anticlockwise."],
  s=P(r"<b>a.</b>")+
    A(r"&\boxed{\begin{bmatrix}1&-2\\0&1\end{bmatrix}}")+
    P(r"<b>b.</b>")+
    A(r" R_{-30^\circ}&=\boxed{\begin{bmatrix}\frac{\sqrt3}2&\frac12\\-\frac12&\frac{\sqrt3}2\end{bmatrix}}")),
 dict(id="d48q2",sec="20E",kind="worded",tech="TF",q=r"\(T\) has matrix \("+M([[2,1],[1,1]])+r"\). Which point is mapped to \((5,3)\)?",
  s=A(r"A^{-1}&=\begin{bmatrix}1&-1\\-1&2\end{bmatrix}",
      r"A^{-1}\begin{bmatrix}5\\3\end{bmatrix}&=\begin{bmatrix}2\\1\end{bmatrix}")+
    P(r"\(\boxed{(2,1)}\). Check: \((4+1,\ 2+1)=(5,3)\).")),
 dict(id="d48q3",sec="20F",kind="worded",tech="TF",q=r"Find the image of the line \(y=2x+1\) under a dilation of factor \(3\) from the \(x\)-axis.",
  s=P(r"A dilation of factor \(3\) from the \(x\)-axis multiplies \(y\)-values by \(3\).")+
    A(r"x'&=x",
      r"y'&=3y",
      r"y&=\frac{y'}3")+
    P(r"Substitute into \(y=2x+1\).")+
    A(r"\frac{y'}3&=2x'+1",
      r"y'&=6x'+3")+
    P(r"\(\boxed{y=6x+3}\)")),
 dict(id="d48q4",sec="20F",kind="worded",tech="TF",q=r"Find the image of the line \(y=2x+1\) under the transformation with matrix \("+M([[2,1],[1,1]])+r"\).",
  s=A(r"\begin{bmatrix}x\\y\end{bmatrix}&=A^{-1}\begin{bmatrix}x'\\y'\end{bmatrix}",
      r"&=\begin{bmatrix}x'-y'\\-x'+2y'\end{bmatrix}",
      r"-x'+2y'&=2(x'-y')+1",
      r"4y'&=3x'+1")+
    P(r"\(\boxed{y=\tfrac{3x+1}4}\)")),
 dict(id="d48q5",sec="20F",kind="worded",tech="TF",q=r"Find the image of the unit circle \(x^2+y^2=1\) under \("+M([[3,0],[0,2]])+r"\), and compare the areas enclosed.",
  s=A(r"x'&=3x",
      r"y'&=2y",
      r"x&=\frac{x'}3",
      r"y&=\frac{y'}2")+
    P(r"Substitute into \(x^2+y^2=1\).")+
    A(r"\left(\frac{x'}3\right)^2+\left(\frac{y'}2\right)^2&=1",
      r"&\boxed{\frac{x^2}9+\frac{y^2}4=1}")+
    P(r"Compare the areas.")+
    A(r"\det&=3\times2-0",
      r"&=6",
      r"\text{image area}&=\pi(1)^2\times6&&\text{original area $\times|\det|$}",
      r"&=6\pi")+
    P(r"The area grows from \(\pi\) to \(6\pi\).")),
 dict(id="d48q6",sec="20G",kind="drill",tech="TF",q=r"The triangle with vertices \((0,0)\), \((2,0)\), \((0,3)\) is transformed. Find the area of the image under",
  parts=[r"\("+M([[2,1],[-1,3]])+r"\)",r"\("+M([[1,2],[2,4]])+r"\)"],
  s=A(r"\text{original area}&=3")+
    P(r"<b>a.</b>")+
    A(r"\det&=6+1=7",
      r"&\boxed{21}")+
    P(r"<b>b.</b>")+
    A(r"\det&=4-4=0&&\text{collapses onto a line}",
      r"&\boxed{0}")),
 dict(id="d48q7",sec="20G",kind="worded",tech="TF",q=r"A linear transformation maps the unit square to the parallelogram with vertices \((0,0)\), \((3,1)\), \((1,2)\), \((4,3)\). Find its matrix and the area of the parallelogram.",
  s=A(r"A&=\begin{bmatrix}3&1\\1&2\end{bmatrix}&&(1,0)\mapsto(3,1),\ (0,1)\mapsto(1,2)",
      r"\text{area}&=|\det A|",
      r"&=6-1",
      r"&=5")+
    P(r"\(\boxed{\begin{bmatrix}3&1\\1&2\end{bmatrix};\ 5}\)")),
 dict(id="d48q8",sec="20H",kind="worded",tech="TF",q=r"Find the image of \(y=x^2\) under \(x'=2x+1,\ y'=-y+3\), and describe the transformation in words.",
  s=A(r"x&=\tfrac{x'-1}2",
      r"y&=3-y'",
      r"3-y'&=\tfrac{(x'-1)^2}4",
      r"&\boxed{y=3-\tfrac{(x-1)^2}4}")+
    P(r"A dilation of factor \(2\) from the \(y\)-axis, a reflection in the \(x\)-axis, then a translation of \(1\) right and \(3\) up.")),
 dict(id="d48q9",sec="20H",kind="worded",tech="TF",q=r"Find a transformation of the form \(x'=ax+b,\ y'=cy+d\) that maps \(y=x^2\) onto \(y=2(x-1)^2+3\).",
  s=A(r"x'&=x+1,\ y'=2y+3",
      r"\text{check: }y&=x^2",
      r"\tfrac{y'-3}2&=(x'-1)^2")+
    P(r"\(\boxed{x'=x+1,\ y'=2y+3}\): dilation of factor \(2\) from the \(x\)-axis, then translation \(1\) right and \(3\) up.")),
])

# ---------------- DAY 49: consolidation ----------------
W[49] = dict(
summary=r"""<p>Redo your flagged questions above, then do this mixed set on complex numbers, transformations and graphs.</p>""",
examples=[],
qs=[
 dict(id="d49q1",sec="18B",kind="drill",tech="TF",q=r"Simplify \((1-i)(1+i)\).",s=A(r"(1-i)(1+i)&=1^2-i^2&&\text{difference of two squares}",
      r"&=1-(-1)",
      r"&=\boxed{2}")),
 dict(id="d49q2",sec="20G",kind="drill",tech="TF",q=r"Find the determinant of a rotation matrix and say what it tells you.",s=A(r"\det\begin{bmatrix}\cos\theta&-\sin\theta\\\sin\theta&\cos\theta\end{bmatrix}&=\cos\theta\cos\theta-(-\sin\theta)\sin\theta",
      r"&=\cos^2\theta+\sin^2\theta",
      r"&=\boxed{1}")+
    P(r"\(|\det|=1\), so rotations keep area the same. The determinant is positive, so they keep orientation too.")),
 dict(id="d49q3",sec="18D",kind="worded",tech="TF",q=r"Solve over \(\mathbb C\): (i) \(z^2+9=0\); (ii) \(z^2-4z+8=0\).",
  s=P(r"(i)")+
    A(r"z^2&=-9",
      r"z&=\pm3i")+
    P(r"(ii) Complete the square.")+
    A(r"z^2-4z+4+4&=0",
      r"(z-2)^2&=-4",
      r"z-2&=\pm2i",
      r"z&=2\pm2i")+
    P(r"\(\boxed{\pm3i;\ 2\pm2i}\)")),
 dict(id="d49q4",sec="20C",kind="worded",tech="TF",q=r"Show that multiplying a complex number \(x+yi\) by \(i\) corresponds to the linear transformation \("+M([[0,-1],[1,0]])+r"\), and find the image of \(1+i\).",
  s=A(r"i(x+yi)&=xi+yi^2",
      r"&=-y+xi")+
    P(r"So multiplying by \(i\) sends the point \((x,y)\) to \((-y,x)\). Compare with the matrix.")+
    A(r"\begin{bmatrix}0&-1\\1&0\end{bmatrix}\begin{bmatrix}x\\y\end{bmatrix}&=\begin{bmatrix}-y\\x\end{bmatrix}")+
    P(r"The two match, as required. It's a rotation by \(90^\circ\) anticlockwise about the origin.")+
    P(r"For \(1+i\), \(x=1\) and \(y=1\).")+
    P(r"\(\boxed{i(1+i)=-1+i}\)")),
 dict(id="d49q5",sec="18G",kind="worded",tech="TF",q=r"Find the Cartesian equation of \(\{z:|z-3|=2|z|\}\) and describe it.",
  s=A(r"(x-3)^2+y^2&=4(x^2+y^2)",
      r"3x^2+6x+3y^2-9&=0",
      r"x^2+2x+y^2&=3",
      r"&\boxed{(x+1)^2+y^2=4}")+
    P(r"A circle with centre \(-1\) and radius \(2\).")),
 dict(id="d49q6",sec="20C",kind="proof",tech="TF",q=r"Prove that reflecting twice in the same line through the origin gives the identity.",
  s=A(r"F^2&=\begin{bmatrix}\cos2\theta&\sin2\theta\\\sin2\theta&-\cos2\theta\end{bmatrix}^2",
      r"&=\begin{bmatrix}\cos^22\theta+\sin^22\theta&\cos2\theta\sin2\theta-\sin2\theta\cos2\theta\\\sin2\theta\cos2\theta-\cos2\theta\sin2\theta&\sin^22\theta+\cos^22\theta\end{bmatrix}",
      r"&=\begin{bmatrix}1&0\\0&1\end{bmatrix}",
      r"&=I")+
    P(r"\(\boxed{\text{Proved}}\)")),
])
