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
  s=A(r"\text{a}\quad\cos\tfrac{4\pi}3&=-\tfrac12,\quad\cos^{-1}\left(-\tfrac12\right)=\boxed{\tfrac{2\pi}3}",r"\text{b}\quad x^2+y^2&=8y\Rightarrow\boxed{x^2+(y-4)^2=16}")),
 dict(id="d43q2",sec="Review",kind="worded",tech="TF",q=r"Solve \(|3-x|\gt2\).",
  s=A(r"3-x\gt2&\text{ or }3-x\lt-2",r"x\lt1&\text{ or }x\gt5")+P(r"\(\boxed{x\lt1\text{ or }x\gt5}\)")),
 dict(id="d43q3",sec="Review",kind="worded",tech="TF",q=r"Point \(P\) moves so that its distance from \((3,0)\) is half its distance from the line \(x=12\). Find the equation of its path and identify the curve.",
  s=A(r"(x-3)^2+y^2&=\tfrac14(x-12)^2",r"4x^2-24x+36+4y^2&=x^2-24x+144",r"3x^2+4y^2&=108")+P(r"\(\boxed{\frac{x^2}{36}+\frac{y^2}{27}=1}\), an ellipse.")),
 dict(id="d43q4",sec="Review",kind="mc",tech="TF",q=r"The range of \(y=2\tan^{-1}x\) is",opts=[r"\(\mathbb R\)",r"\((-\pi,\pi)\)",r"\(\left(-\frac\pi2,\frac\pi2\right)\)",r"\([-\pi,\pi]\)",r"\((0,2\pi)\)"],s=P(r"\(\boxed{\text{B}}\)")),
 dict(id="d43q5",sec="Review",kind="mc",tech="TF",q=r"For \(x\in[0,2\pi]\), the vertical asymptotes of \(y=\operatorname{cosec}x\) are",opts=[r"\(x=\frac\pi2,\frac{3\pi}2\)",r"\(x=0,\pi,2\pi\)",r"\(x=\pi\) only",r"\(x=\frac\pi4,\frac{5\pi}4\)",r"none"],s=P(r"Where \(\sin x=0\). \(\boxed{\text{B}}\)")),
 dict(id="d43q6",sec="Review",kind="mc",tech="TF",q=r"The asymptotes of \(\frac{x^2}9-\frac{y^2}4=1\) are",opts=[r"\(y=\pm\frac32x\)",r"\(y=\pm\frac23x\)",r"\(y=\pm\frac49x\)",r"\(y=\pm\frac94x\)",r"\(x=\pm3\)"],s=P(r"\(\boxed{\text{B}}\)")),
 dict(id="d43q7",sec="Review",kind="mc",tech="TF",q=r"The curve \(x=2\cos t,\ y=2\sin t\), \(t\in[0,\pi]\), is",opts=[r"a full circle",r"the upper semicircle of radius \(2\)",r"the right semicircle of radius \(2\)",r"a quarter circle",r"an ellipse"],s=P(r"\(y=2\sin t\ge0\). \(\boxed{\text{B}}\)")),
 dict(id="d43q8",sec="Review",kind="mc",tech="TF",q=r"The polar point \(\left(-2,\frac\pi3\right)\) has Cartesian coordinates",opts=[r"\((1,\sqrt3)\)",r"\((-1,-\sqrt3)\)",r"\((-1,\sqrt3)\)",r"\((1,-\sqrt3)\)",r"\((-\sqrt3,-1)\)"],s=A(r"x&=-2\cdot\tfrac12,\ y=-2\cdot\tfrac{\sqrt3}2")+P(r"\(\boxed{\text{B}}\)")),
 dict(id="d43q9",sec="Review",kind="mc",tech="TF",q=r"The solution set of \(|x-2|\le3\) is",opts=[r"\([-1,5]\)",r"\((-1,5)\)",r"\([-5,1]\)",r"\((-\infty,-1]\cup[5,\infty)\)",r"\([2,5]\)"],s=P(r"\(\boxed{\text{A}}\)")),
 dict(id="d43q10",sec="Review",kind="ext",tech="TF",min=20,q=r"<b>Extended response.</b> Let \(f(x)=x^2-2x-3\) and \(g(x)=\dfrac1{f(x)}\).",
  parts=[r"State the equations of the asymptotes of \(y=g(x)\).",r"Find the coordinates of the turning point of \(y=g(x)\) and its \(y\)-intercept.",r"Solve \(g(x)=\frac15\).",r"Find the values of \(k\) for which \(g(x)=k\) has no solution."],
  s=A(r"\text{a}\quad f(x)&=(x-3)(x+1)\Rightarrow\boxed{x=-1,\ x=3,\ y=0}",r"\text{b}\quad f\text{ min }(1,-4)&\Rightarrow g\text{ local max }\boxed{\left(1,-\tfrac14\right)},\quad g(0)=\boxed{-\tfrac13}",r"\text{c}\quad f(x)&=5\Rightarrow x^2-2x-8=0\Rightarrow\boxed{x=4\text{ or }-2}",r"\text{d}\quad\operatorname{ran}f&=[-4,\infty)",r"\operatorname{ran}g&=\left(-\infty,-\tfrac14\right]\cup(0,\infty)")+P(r"\(\boxed{-\tfrac14\lt k\le0}\)")),
 dict(id="d43q11",sec="Review",kind="ext",tech="TF",min=20,q=r"<b>Extended response.</b> A curve has parametric equations \(x=2+3\cos t,\ y=3\sin t\), \(t\in[0,2\pi]\).",
  parts=[r"Find its Cartesian equation and describe it.",r"Show that its polar equation satisfies \(r^2-4r\cos\theta-5=0\).",r"Find where the curve crosses the \(y\)-axis.",r"Find the values of \(t\) at those points."],
  s=A(r"\text{a}\quad&\boxed{(x-2)^2+y^2=9},\ \text{circle, centre }(2,0),\ \text{radius }3",r"\text{b}\quad x^2-4x+4+y^2&=9\Rightarrow r^2-4r\cos\theta-5=0",r"\text{c}\quad x=0&\Rightarrow4+y^2=9\Rightarrow\boxed{(0,\pm\sqrt5)}",r"\text{d}\quad\cos t&=-\tfrac23",r"t&=\boxed{\cos^{-1}\left(-\tfrac23\right),\ 2\pi-\cos^{-1}\left(-\tfrac23\right)}")),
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
  s=A(r"\text{a}\quad i^4\cdot i^3&=\boxed{-i}",r"\text{b}\quad&\boxed{5+6i}",r"\text{c}\quad1+2i+i^2&=2i:\ \boxed{\operatorname{Re}=0,\ \operatorname{Im}=2}")),
 dict(id="d44q2",sec="18B",kind="drill",tech="TF",q=r"Express in the form \(a+bi\).",
  parts=[r"\((2+i)(3-4i)\)",r"\(\dfrac{1+2i}{3-i}\)"],
  s=A(r"\text{a}\quad6-8i+3i-4i^2&=\boxed{10-5i}",r"\text{b}\quad\frac{(1+2i)(3+i)}{(3-i)(3+i)}&=\frac{3+7i+2i^2}{10}=\boxed{\tfrac1{10}+\tfrac7{10}i}")),
 dict(id="d44q3",sec="18B",kind="worded",tech="TF",q=r"Find real \(x\) and \(y\) such that \((x+yi)(2-i)=8+i\).",
  s=A(r"x+yi&=\frac{8+i}{2-i}=\frac{(8+i)(2+i)}{5}",r"&=\frac{16+10i+i^2}{5}=\frac{15+10i}5=3+2i")+P(r"\(\boxed{x=3,\ y=2}\)")),
 dict(id="d44q4",sec="18B",kind="worded",tech="TF",q=r"Find \(z\) if \(z+2\bar z=6-3i\).",
  s=A(r"z=a+bi:\ a+bi+2a-2bi&=3a-bi",r"3a=6,\ -b&=-3",r"&\boxed{z=2+3i}")),
 dict(id="d44q5",sec="18B",kind="worded",tech="TF",q=r"Find the square roots of \(-5+12i\).",
  s=A(r"(a+bi)^2&=a^2-b^2+2abi=-5+12i",r"a^2-b^2&=-5,\quad ab=6",r"a^2-\tfrac{36}{a^2}&=-5\Rightarrow a^4+5a^2-36=0",r"(a^2+9)(a^2-4)&=0\Rightarrow a=\pm2,\ b=\pm3",r"&\boxed{\pm(2+3i)}")),
 dict(id="d44q6",sec="18C",kind="worded",tech="TF",q=r"Let \(z=1+\sqrt3\,i\). Find \(|z|\), \(\bar z\) and \(iz\), plot all three on an Argand diagram and describe the geometric effect of conjugating and of multiplying by \(i\).",
  s=A(r"|z|&=\sqrt{1+3}=2",r"\bar z&=1-\sqrt3\,i,\quad iz=i-\sqrt3=-\sqrt3+i")+ARGAND([("z",1,R3),("z̄",1,-R3),("iz",-R3,1)],3)+P(r"\(\boxed{|z|=2}\). \(\bar z\) is the reflection of \(z\) in the real axis; \(iz\) is \(z\) rotated \(90^\circ\) anticlockwise about \(0\).")),
 dict(id="d44q7",sec="18D",kind="drill",tech="TF",q=r"Solve over \(\mathbb C\).",
  parts=[r"\(z^2+6z+13=0\)",r"\(z^2-2z+5=0\)"],
  s=A(r"\text{a}\quad(z+3)^2&=-4\Rightarrow\boxed{z=-3\pm2i}",r"\text{b}\quad(z-1)^2&=-4\Rightarrow\boxed{z=1\pm2i}")),
 dict(id="d44q8",sec="18D",kind="worded",tech="TF",q=r"One root of \(z^2+bz+c=0\), where \(b,c\in\mathbb R\), is \(3-i\). Find \(b\) and \(c\).",
  s=A(r"\text{other root}&=3+i&&\text{real coefficients}",r"\text{sum}&=6=-b,\quad\text{product}=9+1=10=c")+P(r"\(\boxed{b=-6,\ c=10}\)")),
 dict(id="d44q9",sec="18B",kind="proof",tech="TF",q=r"Prove that for every complex number \(z\), \(z\bar z=|z|^2\) and \(z+\bar z\) is real.",
  s=A(r"z=a+bi:\ z\bar z&=(a+bi)(a-bi)=a^2-b^2i^2=a^2+b^2=|z|^2",r"z+\bar z&=2a\in\mathbb R")+P(r"\(\boxed{\text{Proved}}\)")),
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
  s=A(r"P(1)&=1-3+4-2=0",r"P(z)&=(z-1)(z^2-2z+2)",r"(z-1)^2&=-1\Rightarrow z=1\pm i")+P(r"\(\boxed{z=1,\ 1\pm i}\)")),
 dict(id="d45q2",sec="18E",kind="worded",tech="TF",q=r"Show that \(2i\) is a root of \(z^3+2z^2+4z+8=0\) and find the other roots.",
  s=A(r"(2i)^3+2(2i)^2+4(2i)+8&=-8i-8+8i+8=0",r"-2i\text{ is also a root}&\Rightarrow z^2+4\text{ is a factor}",r"z^3+2z^2+4z+8&=(z^2+4)(z+2)")+P(r"\(\boxed{z=\pm2i,\ -2}\)")),
 dict(id="d45q3",sec="18E",kind="worded",tech="TF",q=r"Solve \(z^4-16=0\) over \(\mathbb C\) and plot the roots.",
  s=A(r"(z^2-4)(z^2+4)&=0",r"&\boxed{z=\pm2,\ \pm2i}")+P(r"The roots lie on the circle \(|z|=2\) at the corners of a square.")),
 dict(id="d45q4",sec="18F",kind="drill",tech="TF",q=r"Write in polar form, with \(\operatorname{Arg}\in(-\pi,\pi]\).",
  parts=[r"\(-1+\sqrt3\,i\)",r"\(-2-2i\)",r"\(3i\)"],
  s=A(r"\text{a}\quad r&=2,\ \text{Q2, ref }\tfrac\pi3:\ \boxed{2\operatorname{cis}\tfrac{2\pi}3}",r"\text{b}\quad r&=2\sqrt2,\ \text{Q3}:\ \boxed{2\sqrt2\operatorname{cis}\left(-\tfrac{3\pi}4\right)}",r"\text{c}\quad&\boxed{3\operatorname{cis}\tfrac\pi2}")),
 dict(id="d45q5",sec="18F",kind="drill",tech="TF",q=r"Write in Cartesian form.",
  parts=[r"\(4\operatorname{cis}\left(-\frac\pi6\right)\)",r"\(\sqrt2\operatorname{cis}\frac{3\pi}4\)"],
  s=A(r"\text{a}\quad4\left(\tfrac{\sqrt3}2-\tfrac12i\right)&=\boxed{2\sqrt3-2i}",r"\text{b}\quad\sqrt2\left(-\tfrac{\sqrt2}2+\tfrac{\sqrt2}2i\right)&=\boxed{-1+i}")),
 dict(id="d45q6",sec="18F",kind="worded",tech="TF",q=r"Let \(z=2\operatorname{cis}\frac\pi3\) and \(w=3\operatorname{cis}\frac\pi4\). Find \(zw\), \(\frac zw\) and \(z^3\) in polar form, and write \(z^3\) in Cartesian form.",
  s=A(r"zw&=6\operatorname{cis}\left(\tfrac\pi3+\tfrac\pi4\right)=6\operatorname{cis}\tfrac{7\pi}{12}",r"\tfrac zw&=\tfrac23\operatorname{cis}\left(\tfrac\pi3-\tfrac\pi4\right)=\tfrac23\operatorname{cis}\tfrac\pi{12}",r"z^3&=8\operatorname{cis}\pi=-8")+P(r"\(\boxed{6\operatorname{cis}\tfrac{7\pi}{12};\ \tfrac23\operatorname{cis}\tfrac\pi{12};\ -8}\)")),
 dict(id="d45q7",sec="18F",kind="worded",tech="TF",q=r"Use polar form to evaluate \((1+i)^8\).",
  s=A(r"1+i&=\sqrt2\operatorname{cis}\tfrac\pi4",r"(1+i)^8&=(\sqrt2)^8\operatorname{cis}2\pi=16")+P(r"\(\boxed{16}\)")),
 dict(id="d45q8",sec="18G",kind="worded",tech="TF",q=r"Describe and give the Cartesian equation of (i) \(\{z:|z-2+i|=3\}\) and (ii) \(\{z:|z-1|=|z+i|\}\).",
  s=A(r"\text{(i)}\quad|z-(2-i)|&=3:\ (x-2)^2+(y+1)^2=9",r"\text{(ii)}\quad(x-1)^2+y^2&=x^2+(y+1)^2",r"-2x+1&=2y+1\Rightarrow y=-x")+P(r"\(\boxed{\text{(i) circle centre }2-i,\ r=3;\ \text{(ii) the line }y=-x}\)")),
 dict(id="d45q9",sec="18G",kind="worded",tech="TF",q=r"Sketch \(S=\{z:|z|\le2\}\cap\left\{z:0\le\operatorname{Arg}z\le\frac\pi2\right\}\) and find its area.",
  s=P(r"The closed disc of radius \(2\) intersected with the first quadrant (including the positive axes): a quarter disc.")+A(r"\text{Area}&=\tfrac14\pi(2)^2=\boxed{\pi}")),
])

# ---------------- DAY 46: Review Ch 18 ----------------
W[46] = dict(
summary=r"""<p>Checklist: arithmetic and conjugates, division, solving quadratics and higher polynomials over \(\mathbb C\) (conjugate roots), polar form with the principal argument, multiplying in polar form, and regions of the complex plane.</p>""",
examples=[],
qs=[
 dict(id="d46q1",sec="Review",kind="drill",tech="TF",q=r"<b>Section A.</b>",
  parts=[r"Expand \((3-i)^2\).",r"Find \(|8-6i|\)."],
  s=A(r"\text{a}\quad9-6i+i^2&=\boxed{8-6i}",r"\text{b}\quad\sqrt{64+36}&=\boxed{10}")),
 dict(id="d46q2",sec="Review",kind="worded",tech="TF",q=r"Solve \(z^2+2z+5=0\) and show the roots on an Argand diagram.",
  s=A(r"(z+1)^2&=-4\Rightarrow\boxed{z=-1\pm2i}")+ARGAND([("−1+2i",-1,2),("−1−2i",-1,-2)],3)+P(r"The roots are reflections of each other in the real axis.")),
 dict(id="d46q3",sec="Review",kind="worded",tech="TF",q=r"Given that \(1+i\) is a root of \(z^3+az+b=0\) with \(a,b\in\mathbb R\), find \(a\), \(b\) and the other roots.",
  s=A(r"(1+i)^3&=(1+i)(2i)=-2+2i",r"-2+2i+a(1+i)+b&=0",r"\operatorname{Im}:\ 2+a=0&\Rightarrow a=-2",r"\operatorname{Re}:\ -2+a+b=0&\Rightarrow b=4",r"z^3-2z+4&=(z^2-2z+2)(z+2)")+P(r"\(\boxed{a=-2,\ b=4;\ \text{roots }1\pm i,\ -2}\)")),
 dict(id="d46q4",sec="Review",kind="mc",tech="TF",q=r"\(i^{23}\) equals",opts=[r"\(1\)",r"\(i\)",r"\(-1\)",r"\(-i\)",r"\(23i\)"],s=P(r"\(23=4\times5+3\). \(\boxed{\text{D}}\)")),
 dict(id="d46q5",sec="Review",kind="mc",tech="TF",q=r"The conjugate of \(2-3i\) is",opts=[r"\(-2+3i\)",r"\(2+3i\)",r"\(-2-3i\)",r"\(3-2i\)",r"\(\frac1{2-3i}\)"],s=P(r"\(\boxed{\text{B}}\)")),
 dict(id="d46q6",sec="Review",kind="mc",tech="TF",q=r"\(|3+4i|\) is",opts=[r"\(7\)",r"\(25\)",r"\(5\)",r"\(\sqrt7\)",r"\(1\)"],s=P(r"\(\boxed{\text{C}}\)")),
 dict(id="d46q7",sec="Review",kind="mc",tech="TF",q=r"\(\operatorname{Arg}(-1-i)\) is",opts=[r"\(\frac\pi4\)",r"\(\frac{5\pi}4\)",r"\(-\frac{3\pi}4\)",r"\(-\frac\pi4\)",r"\(\frac{3\pi}4\)"],s=P(r"Third quadrant, principal value in \((-\pi,\pi]\). \(\boxed{\text{C}}\)")),
 dict(id="d46q8",sec="Review",kind="mc",tech="TF",q=r"\(\frac1i\) equals",opts=[r"\(i\)",r"\(-i\)",r"\(1\)",r"\(-1\)",r"undefined"],s=A(r"\frac1i\cdot\frac{-i}{-i}&=\frac{-i}{1}")+P(r"\(\boxed{\text{B}}\)")),
 dict(id="d46q9",sec="Review",kind="mc",tech="TF",q=r"\(2\operatorname{cis}\frac\pi2\times3\operatorname{cis}\frac\pi3\) equals",opts=[r"\(6\operatorname{cis}\frac\pi6\)",r"\(5\operatorname{cis}\frac{5\pi}6\)",r"\(6\operatorname{cis}\frac{5\pi}6\)",r"\(6\operatorname{cis}\frac{\pi^2}6\)",r"\(\frac23\operatorname{cis}\frac\pi6\)"],s=P(r"\(\boxed{\text{C}}\)")),
 dict(id="d46q10",sec="Review",kind="ext",tech="TF",min=20,q=r"<b>Extended response.</b> Let \(P(z)=z^3-5z^2+9z-5\).",
  parts=[r"Show that \(z=1\) is a root, and hence solve \(P(z)=0\).",r"Plot the three roots \(A,B,C\) on an Argand diagram.",r"Show that triangle \(ABC\) is right-angled and isosceles, and find its area.",r"Check that the sum of the roots equals \(5\), and explain why."],
  s=A(r"\text{a}\quad P(1)&=1-5+9-5=0",r"P(z)&=(z-1)(z^2-4z+5)",r"(z-2)^2&=-1\Rightarrow\boxed{z=1,\ 2\pm i}")+ARGAND([("A",1,0),("B",2,1),("C",2,-1)],3)+
    A(r"\text{c}\quad\vec{AB}&=(1,1),\ \vec{AC}=(1,-1)",r"\vec{AB}\cdot\vec{AC}&=0,\quad|AB|=|AC|=\sqrt2",r"\text{Area}&=\tfrac12\sqrt2\sqrt2=\boxed{1}",r"\text{d}\quad1+(2+i)+(2-i)&=5")+P(r"Expanding \((z-\alpha)(z-\beta)(z-\gamma)\) gives \(z^2\)-coefficient \(-(\alpha+\beta+\gamma)=-5\).")),
 dict(id="d46q11",sec="Review",kind="ext",tech="TF",min=20,q=r"<b>Extended response.</b> Let \(z=1+\sqrt3\,i\).",
  parts=[r"Write \(z\) in polar form.",r"Find \(z^6\).",r"Find the smallest positive integer \(n\) for which \(z^n\) is a negative real number, and evaluate \(z^n\).",r"Describe the set \(\{w:|w-z|\le1\}\) and find the least and greatest values of \(|w|\) in it."],
  s=A(r"\text{a}\quad&\boxed{2\operatorname{cis}\tfrac\pi3}",r"\text{b}\quad z^6&=64\operatorname{cis}2\pi=\boxed{64}",r"\text{c}\quad\tfrac{n\pi}3&=\pi\Rightarrow n=\boxed{3},\quad z^3=8\operatorname{cis}\pi=\boxed{-8}")+
    P(r"d. A closed disc with centre \(z\) and radius \(1\). Since \(|z|=2\), the points closest to and furthest from \(0\) lie on the line through \(0\) and \(z\). \(\boxed{\min|w|=1,\ \max|w|=3}\)")),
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
  s=A(r"\text{a}\quad"+M([[3,1],[0,2]])+M([[2],[-1]])+"&="+M([[5],[-2]])+r"\Rightarrow\boxed{(5,-2)}",r"\text{b}\quad&\boxed{(-2,-1)}")),
 dict(id="d47q2",sec="20A",kind="worded",tech="TF",q=r"\(T\) is linear with \(T(1,0)=(1,2)\) and \(T(0,1)=(3,-1)\). Find the matrix of \(T\) and the image of \((2,5)\).",
  s=A(r"A&="+M([[1,3],[2,-1]]),r"A"+M([[2],[5]])+"&="+M([["2+15"],["4-5"]])+"="+M([[17],[-1]]))+P(r"\(\boxed{(17,-1)}\)")),
 dict(id="d47q3",sec="20A",kind="worded",tech="TF",q=r"\(T\) is linear with \(T(1,1)=(3,1)\) and \(T(1,-1)=(1,-1)\). Find the matrix of \(T\).",
  s=A(r"(1,0)&=\tfrac12\left[(1,1)+(1,-1)\right]\Rightarrow T(1,0)=\tfrac12(4,0)=(2,0)",r"(0,1)&=\tfrac12\left[(1,1)-(1,-1)\right]\Rightarrow T(0,1)=\tfrac12(2,2)=(1,1)")+P(r"\(\boxed{"+M([[2,1],[0,1]])+r"}\)")),
 dict(id="d47q4",sec="20B",kind="drill",tech="TF",q=r"Write the matrix of each transformation.",
  parts=[r"Dilation of factor \(3\) from the \(y\)-axis.",r"Reflection in the line \(y=x\).",r"Shear of factor \(2\) parallel to the \(x\)-axis."],
  s=A(r"\text{a}\quad&\boxed{"+M([[3,0],[0,1]])+"}",r"\text{b}\quad&\boxed{"+M([[0,1],[1,0]])+"}",r"\text{c}\quad&\boxed{"+M([[1,2],[0,1]])+"}")),
 dict(id="d47q5",sec="20C",kind="worded",tech="TF",q=r"Write the matrix of the rotation by \(60^\circ\) anticlockwise about the origin, and find the images of \((2,0)\) and \((0,4)\).",
  s=A(r"R&="+M([[r"\frac12",r"-\frac{\sqrt3}2"],[r"\frac{\sqrt3}2",r"\frac12"]]),r"R"+M([[2],[0]])+"&="+M([[1],[r"\sqrt3"]])+r",\quad R"+M([[0],[4]])+"="+M([[r"-2\sqrt3"],[2]]))+P(r"\(\boxed{(1,\sqrt3),\ (-2\sqrt3,2)}\)")),
 dict(id="d47q6",sec="20C",kind="worded",tech="TF",q=r"Find the matrix of reflection in the line \(y=\sqrt3x\), and the image of \((1,0)\).",
  s=A(r"\theta&=60^\circ,\ 2\theta=120^\circ",r"F&="+M([[r"-\frac12",r"\frac{\sqrt3}2"],[r"\frac{\sqrt3}2",r"\frac12"]]),r"F"+M([[1],[0]])+"&="+M([[r"-\frac12"],[r"\frac{\sqrt3}2"]]))+P(r"\(\boxed{\left(-\tfrac12,\tfrac{\sqrt3}2\right)}\): the point at angle \(0^\circ\) reflects to angle \(120^\circ\).")),
 dict(id="d47q7",sec="20D",kind="worded",tech="TF",q=r"Find the single transformation equivalent to (i) reflection in the \(x\)-axis followed by rotation of \(90^\circ\) anticlockwise, and (ii) the same two in the reverse order.",
  s=A(r"\text{(i)}\quad"+M([[0,-1],[1,0]])+M([[1,0],[0,-1]])+"&="+M([[0,1],[1,0]]),r"\text{(ii)}\quad"+M([[1,0],[0,-1]])+M([[0,-1],[1,0]])+"&="+M([[0,-1],[-1,0]]))+P(r"\(\boxed{\text{(i) reflection in }y=x;\ \text{(ii) reflection in }y=-x}\). The order matters.")),
 dict(id="d47q8",sec="20D",kind="proof",tech="TF",q=r"Prove that rotation by \(\alpha\) followed by rotation by \(\beta\) is rotation by \(\alpha+\beta\).",
  s=A(r"R_\beta R_\alpha&="+M([[r"\cos\beta",r"-\sin\beta"],[r"\sin\beta",r"\cos\beta"]])+M([[r"\cos\alpha",r"-\sin\alpha"],[r"\sin\alpha",r"\cos\alpha"]]),r"&="+M([[r"\cos\beta\cos\alpha-\sin\beta\sin\alpha",r"-(\cos\beta\sin\alpha+\sin\beta\cos\alpha)"],[r"\sin\beta\cos\alpha+\cos\beta\sin\alpha",r"\cos\beta\cos\alpha-\sin\beta\sin\alpha"]]),r"&="+M([[r"\cos(\alpha+\beta)",r"-\sin(\alpha+\beta)"],[r"\sin(\alpha+\beta)",r"\cos(\alpha+\beta)"]]))+P(r"\(\boxed{=R_{\alpha+\beta}}\) by the compound angle formulas.")),
 dict(id="d47q9",sec="20D",kind="worded",tech="TF",q=r"Find the matrix of a dilation of factor \(2\) from the \(x\)-axis followed by reflection in \(y=x\), and the image of \((3,4)\).",
  s=A(r""+M([[0,1],[1,0]])+M([[1,0],[0,2]])+"&="+M([[0,2],[1,0]]),r""+M([[0,2],[1,0]])+M([[3],[4]])+"&="+M([[8],[3]]))+P(r"\(\boxed{"+M([[0,2],[1,0]])+r";\ (8,3)}\)")),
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
  s=A(r"\text{a}\quad&\boxed{"+M([[1,-2],[0,1]])+"}",r"\text{b}\quad R_{-30^\circ}&=\boxed{"+M([[r"\frac{\sqrt3}2",r"\frac12"],[r"-\frac12",r"\frac{\sqrt3}2"]])+"}")),
 dict(id="d48q2",sec="20E",kind="worded",tech="TF",q=r"\(T\) has matrix \("+M([[2,1],[1,1]])+r"\). Which point is mapped to \((5,3)\)?",
  s=A(r"A^{-1}&="+M([[1,-1],[-1,2]]),r"A^{-1}"+M([[5],[3]])+"&="+M([[2],[1]]))+P(r"\(\boxed{(2,1)}\). Check: \((4+1,\ 2+1)=(5,3)\).")),
 dict(id="d48q3",sec="20F",kind="worded",tech="TF",q=r"Find the image of the line \(y=2x+1\) under a dilation of factor \(3\) from the \(x\)-axis.",
  s=A(r"x'&=x,\ y'=3y\Rightarrow y=\tfrac{y'}3",r"\tfrac{y'}3&=2x'+1")+P(r"\(\boxed{y=6x+3}\)")),
 dict(id="d48q4",sec="20F",kind="worded",tech="TF",q=r"Find the image of the line \(y=2x+1\) under the transformation with matrix \("+M([[2,1],[1,1]])+r"\).",
  s=A(r""+M([["x"],["y"]])+"&=A^{-1}"+M([["x'"],["y'"]])+"="+M([["x'-y'"],["-x'+2y'"]]),r"-x'+2y'&=2(x'-y')+1",r"4y'&=3x'+1")+P(r"\(\boxed{y=\tfrac{3x+1}4}\)")),
 dict(id="d48q5",sec="20F",kind="worded",tech="TF",q=r"Find the image of the unit circle \(x^2+y^2=1\) under \("+M([[3,0],[0,2]])+r"\), and compare the areas enclosed.",
  s=A(r"x&=\tfrac{x'}3,\ y=\tfrac{y'}2",r"&\boxed{\frac{x^2}9+\frac{y^2}4=1}",r"\text{area}&=\pi\times|\det|=6\pi")+P(r"The area grows from \(\pi\) to \(6\pi\).")),
 dict(id="d48q6",sec="20G",kind="drill",tech="TF",q=r"The triangle with vertices \((0,0)\), \((2,0)\), \((0,3)\) is transformed. Find the area of the image under",
  parts=[r"\("+M([[2,1],[-1,3]])+r"\)",r"\("+M([[1,2],[2,4]])+r"\)"],
  s=A(r"\text{original area}&=3",r"\text{a}\quad\det&=6+1=7\Rightarrow\boxed{21}",r"\text{b}\quad\det&=4-4=0\Rightarrow\boxed{0}&&\text{collapses onto a line}")),
 dict(id="d48q7",sec="20G",kind="worded",tech="TF",q=r"A linear transformation maps the unit square to the parallelogram with vertices \((0,0)\), \((3,1)\), \((1,2)\), \((4,3)\). Find its matrix and the area of the parallelogram.",
  s=A(r"A&="+M([[3,1],[1,2]])+r"&&(1,0)\mapsto(3,1),\ (0,1)\mapsto(1,2)",r"\text{area}&=|\det A|=6-1=5")+P(r"\(\boxed{"+M([[3,1],[1,2]])+r";\ 5}\)")),
 dict(id="d48q8",sec="20H",kind="worded",tech="TF",q=r"Find the image of \(y=x^2\) under \(x'=2x+1,\ y'=-y+3\), and describe the transformation in words.",
  s=A(r"x&=\tfrac{x'-1}2,\quad y=3-y'",r"3-y'&=\tfrac{(x'-1)^2}4",r"&\boxed{y=3-\tfrac{(x-1)^2}4}")+P(r"A dilation of factor \(2\) from the \(y\)-axis, a reflection in the \(x\)-axis, then a translation of \(1\) right and \(3\) up.")),
 dict(id="d48q9",sec="20H",kind="worded",tech="TF",q=r"Find a transformation of the form \(x'=ax+b,\ y'=cy+d\) that maps \(y=x^2\) onto \(y=2(x-1)^2+3\).",
  s=A(r"x'&=x+1,\ y'=2y+3",r"\text{check: }y=x^2&\Rightarrow\tfrac{y'-3}2=(x'-1)^2")+P(r"\(\boxed{x'=x+1,\ y'=2y+3}\): dilation of factor \(2\) from the \(x\)-axis, then translation \(1\) right and \(3\) up.")),
])

# ---------------- DAY 49: consolidation ----------------
W[49] = dict(
summary=r"""<p>Redo your flagged questions above, then do this mixed set on complex numbers, transformations and graphs.</p>""",
examples=[],
qs=[
 dict(id="d49q1",sec="18B",kind="drill",tech="TF",q=r"Simplify \((1-i)(1+i)\).",s=A(r"&=1-i^2=\boxed{2}")),
 dict(id="d49q2",sec="20G",kind="drill",tech="TF",q=r"Find the determinant of a rotation matrix and say what it tells you.",s=A(r"\cos^2\theta+\sin^2\theta&=\boxed{1}")+P(r"Rotations preserve area and orientation.")),
 dict(id="d49q3",sec="18D",kind="worded",tech="TF",q=r"Solve over \(\mathbb C\): (i) \(z^2+9=0\); (ii) \(z^2-4z+8=0\).",
  s=A(r"\text{(i)}\quad z&=\pm3i",r"\text{(ii)}\quad(z-2)^2&=-4\Rightarrow z=2\pm2i")+P(r"\(\boxed{\pm3i;\ 2\pm2i}\)")),
 dict(id="d49q4",sec="20C",kind="worded",tech="TF",q=r"Show that multiplying a complex number \(x+yi\) by \(i\) corresponds to the linear transformation \("+M([[0,-1],[1,0]])+r"\), and find the image of \(1+i\).",
  s=A(r"i(x+yi)&=-y+xi\ \leftrightarrow\ (x,y)\mapsto(-y,x)",r""+M([[0,-1],[1,0]])+M([["x"],["y"]])+"&="+M([["-y"],["x"]]))+P(r"This is rotation by \(90^\circ\). \(\boxed{i(1+i)=-1+i}\)")),
 dict(id="d49q5",sec="18G",kind="worded",tech="TF",q=r"Find the Cartesian equation of \(\{z:|z-3|=2|z|\}\) and describe it.",
  s=A(r"(x-3)^2+y^2&=4(x^2+y^2)",r"3x^2+6x+3y^2-9&=0",r"x^2+2x+y^2&=3",r"&\boxed{(x+1)^2+y^2=4}")+P(r"A circle with centre \(-1\) and radius \(2\).")),
 dict(id="d49q6",sec="20C",kind="proof",tech="TF",q=r"Prove that reflecting twice in the same line through the origin gives the identity.",
  s=A(r"F^2&="+M([[r"\cos2\theta",r"\sin2\theta"],[r"\sin2\theta",r"-\cos2\theta"]])+"^2",r"&="+M([[r"\cos^22\theta+\sin^22\theta",r"\cos2\theta\sin2\theta-\sin2\theta\cos2\theta"],[r"\sin2\theta\cos2\theta-\cos2\theta\sin2\theta",r"\sin^22\theta+\cos^22\theta"]]),r"&="+M([[1,0],[0,1]])+"=I")+P(r"\(\boxed{\text{Proved}}\)")),
])
