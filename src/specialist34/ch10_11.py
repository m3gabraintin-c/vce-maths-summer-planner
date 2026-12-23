# Specialist 3&4 lessons 31-38: applications of integration, differential equations.
# Same conventions as ch01_03.py. Antiderivatives are checked by differentiating them back.
from ch01_03 import A, P, CAS

W = {}

# ---------------- Lesson 31: FTC, area between curves, CAS integration ----------------
W[31] = dict(
summary=r"""
<ul>
<li><b>Fundamental theorem</b> (10A): if \(F'=f\) then \(\int_a^bf(x)\,dx=F(b)-F(a)\). Also \(\dfrac{d}{dx}\int_a^xf(t)\,dt=f(x)\).</li>
<li><b>Signed area</b>: an integral counts area below the \(x\)-axis as negative. For total area, split at the \(x\)-intercepts and add the absolute values.</li>
<li><b>Between two curves</b> (10B): area \(=\int_a^b(\text{top}-\text{bottom})\,dx\), with \(a,b\) where the curves meet. If they swap over, split the interval.</li>
<li><b>Area against the \(y\)-axis</b>: \(\int_c^d(\text{right}-\text{left})\,dy\), useful when \(x\) is easier as a function of \(y\).</li>
<li><b>CAS</b> (10C): use it for intersections and integrals that have no tidy antiderivative; give decimals to the accuracy asked.</li>
</ul>""",
examples=[
 dict(q=r"Find the area enclosed by \(y=x^2\) and \(y=2x\).",
      s=A(r"x^2&=2x\Rightarrow x=0,\ 2",r"\text{area}&=\int_0^2(2x-x^2)\,dx=\left[x^2-\tfrac{x^3}3\right]_0^2=\boxed{\tfrac43}")),
 dict(q=r"Find the total area between \(y=\sin x\) and the \(x\)-axis for \(0\le x\le2\pi\).",
      s=A(r"\int_0^\pi\sin x\,dx&=2,\quad\int_\pi^{2\pi}\sin x\,dx=-2",r"\text{area}&=2+|-2|=\boxed{4}")),
],
qs=[
 dict(id="d31q1",sec="10A",kind="drill",tech="TF",q=r"Evaluate.",
  parts=[r"\(\displaystyle\int_1^e\frac{2}{x}\,dx\)", r"\(\displaystyle\int_0^{\pi/4}\sec^2x\,dx\)", r"\(\displaystyle\int_0^{1}\frac{1}{1+x^2}\,dx\)"],
  chk=[("integrate(2/x,(x,1,E))","2"),("integrate(1/cos(x)**2,(x,0,pi/4))","1"),("integrate(1/(1+x**2),(x,0,1))","pi/4")],
  s=P(r"<b>a.</b>")+
    A(r"\int_1^e\frac2x\,dx&=\left[2\ln x\right]_1^e",
      r"&=2\ln e-2\ln1",
      r"&=\boxed{2}")+
    P(r"<b>b.</b>")+
    A(r"\int_0^{\pi/4}\sec^2x\,dx&=\left[\tan x\right]_0^{\pi/4}",
      r"&=\tan\tfrac\pi4-\tan0",
      r"&=\boxed{1}")+
    P(r"<b>c.</b>")+
    A(r"\int_0^1\frac1{1+x^2}\,dx&=\left[\tan^{-1}x\right]_0^1",
      r"&=\tan^{-1}1-\tan^{-1}0",
      r"&=\boxed{\tfrac\pi4}")),
 dict(id="d31q2",sec="10A",kind="worded",tech="TF",q=r"Let \(F(x)=\displaystyle\int_0^x\sqrt{1+t^3}\,dt\). Find \(F'(2)\) and \(F(0)\).",
  chk=[("sqrt(1+Integer(2)**3)","3")],
  s=A(r"F'(x)&=\sqrt{1+x^3}&&\text{fundamental theorem of calculus}",
      r"F'(2)&=\sqrt{1+8}",
      r"&=3",
      r"F(0)&=\int_0^0\sqrt{1+t^3}\,dt",
      r"&=0&&\text{equal limits}",
      r"&\boxed{F'(2)=3,\ F(0)=0}")),
 dict(id="d31q3",sec="10A",kind="worded",tech="TF",q=r"Find the total area enclosed between \(y=x^3-4x\) and the \(x\)-axis.",
  chk=[("integrate(x**3-4*x,(x,0,2))","-4"),("integrate(m**3-4*m,(m,-2,0))","4")],
  s=P(r"Find the \(x\)-intercepts.")+
    A(r"x^3-4x&=0",
      r"x(x-2)(x+2)&=0",
      r"x&=0,\ \pm2")+
    P(r"The graph is above the axis on \((-2,0)\) and below it on \((0,2)\).")+
    A(r"\int_{-2}^0(x^3-4x)\,dx&=\left[\tfrac{x^4}4-2x^2\right]_{-2}^0",
      r"&=0-(4-8)",
      r"&=4",
      r"\int_0^2(x^3-4x)\,dx&=\left[\tfrac{x^4}4-2x^2\right]_0^2",
      r"&=-4",
      r"\text{area}&=4+|{-4}|",
      r"&=\boxed{8}")),
 dict(id="d31q4",sec="10B",kind="worded",tech="TF",q=r"Find the area enclosed by \(y=x^2-2x\) and \(y=x\).",
  chk=[("solve(m**2-3*m,m)","[0,3]"),("integrate(x-(x**2-2*x),(x,0,3))","Rational(9,2)")],
  s=A(r"x^2-2x&=x&&\text{intersections}",
      r"x^2-3x&=0",
      r"x(x-3)&=0",
      r"x&=0\ \text{or}\ x=3")+
    P(r"On \([0,3]\) the line is above the parabola (at \(x=1\): \(1\gt-1\)).")+
    A(r"\text{area}&=\int_0^3\left(x-(x^2-2x)\right)dx&&\text{upper minus lower}",
      r"&=\int_0^3(3x-x^2)\,dx",
      r"&=\left[\tfrac32x^2-\tfrac{x^3}3\right]_0^3",
      r"&=\tfrac{27}2-9",
      r"&=\boxed{\tfrac92}")),
 dict(id="d31q5",sec="10B",kind="worded",tech="TF",q=r"Find the area of the region bounded by \(y=e^x\), \(y=e^{-x}\) and \(x=1\).",
  chk=[("integrate(exp(x)-exp(-x),(x,0,1))","E+exp(-1)-2")],
  s=A(r"e^x&=e^{-x}&&\text{intersection}",
      r"e^{2x}&=1",
      r"x&=0")+
    P(r"For \(0\le x\le1\), \(e^x\ge e^{-x}\).")+
    A(r"\text{area}&=\int_0^1(e^x-e^{-x})\,dx&&\text{upper minus lower}",
      r"&=\left[e^x+e^{-x}\right]_0^1",
      r"&=(e+e^{-1})-(1+1)",
      r"&=\boxed{e+e^{-1}-2}")),
 dict(id="d31q6",sec="10B",kind="worded",tech="TF",q=r"Find the area enclosed by the curve \(x=y^2\) and the line \(x=4\) by integrating with respect to \(y\).",
  chk=[("integrate(4-y**2,(y,-2,2))","Rational(32,3)")],
  s=A(r"y^2&=4&&\text{intersections}",
      r"y&=\pm2")+
    P(r"For \(-2\le y\le2\), the line \(x=4\) is to the right of the curve.")+
    A(r"\text{area}&=\int_{-2}^2(4-y^2)\,dy&&\text{right minus left}",
      r"&=\left[4y-\tfrac{y^3}3\right]_{-2}^2",
      r"&=\left(8-\tfrac83\right)-\left(-8+\tfrac83\right)",
      r"&=\boxed{\tfrac{32}3}")),
 dict(id="d31q7",sec="10B",kind="worded",tech="TF",q=r"Find the area enclosed by \(y=\sin x\) and \(y=\cos x\) between \(x=\frac\pi4\) and \(x=\frac{5\pi}4\).",
  chk=[("integrate(sin(x)-cos(x),(x,pi/4,5*pi/4))","2*sqrt(2)")],
  s=P(r"On \(\left[\frac\pi4,\frac{5\pi}4\right]\), \(\sin x\ge\cos x\).")+
    A(r"\text{area}&=\int_{\pi/4}^{5\pi/4}(\sin x-\cos x)\,dx&&\text{upper minus lower}",
      r"&=\left[-\cos x-\sin x\right]_{\pi/4}^{5\pi/4}",
      r"&=\left(\tfrac{\sqrt2}2+\tfrac{\sqrt2}2\right)-\left(-\tfrac{\sqrt2}2-\tfrac{\sqrt2}2\right)",
      r"&=\sqrt2+\sqrt2",
      r"&=\boxed{2\sqrt2}")),
 dict(id="d31q8",sec="10C",kind="worded",tech="CAS",q=r"The curves \(y=e^{-x^2}\) and \(y=x^2\) meet at two points. Find their \(x\)-coordinates and the area enclosed, both correct to three decimal places.",
  chk=[("nsolve(exp(-x**2)-x**2,x,0.7)","0.753"),("2*Integral(exp(-x**2)-x**2,(x,0,nsolve(exp(-x**2)-x**2,x,0.7))).evalf()","0.979")],
  s=A(r"e^{-x^2}&=x^2",
      r"x&\approx\pm0.753",
      r"\text{area}&=\int_{-0.753}^{0.753}(e^{-x^2}-x^2)\,dx",
      r"&\approx\boxed{0.979}")+
    P(r"There's no elementary antiderivative of \(e^{-x^2}\), so this one is CAS only.")+
    CAS("solve(e^(-x^2)=x^2,x) then ∫(e^(-x^2)-x^2,x,-0.753…,0.753…)", "solve(e^(-x^2)=x^2,x) then ∫(e^(-x^2)-x^2,x,a,b) with the stored roots")),
 dict(id="d31q9",sec="10C",kind="worded",tech="CAS",q=r"Find the area enclosed by \(y=\ln x\), \(y=x-2\), correct to three decimal places (the curves meet twice).",
  chk=[("nsolve(log(x)-x+2,x,0.15)","0.159"),("nsolve(log(x)-x+2,x,3.1)","3.146"),("Integral(log(x)-x+2,(x,nsolve(log(x)-x+2,x,0.15),nsolve(log(x)-x+2,x,3.1))).evalf()","1.949")],
  s=A(r"\ln x&=x-2",
      r"x&\approx0.159,\ 3.146",
      r"\text{area}&=\int_{0.159}^{3.146}(\ln x-x+2)\,dx",
      r"&\approx\boxed{1.949}")+
    CAS("solve(ln(x)=x-2,x) | x>0, then ∫(ln(x)-(x-2),x,a,b)", "solve(ln(x)=x-2,x), then ∫ with the stored roots")),
])

# ---------------- Lesson 32: Volumes, arc length, surface area ----------------
W[32] = dict(
summary=r"""
<ul>
<li><b>Volume about the \(x\)-axis</b> (10D): \(V=\pi\int_a^by^2\,dx\). About the \(y\)-axis: \(V=\pi\int_c^dx^2\,dy\).</li>
<li><b>Region between two curves</b> rotated about the \(x\)-axis: \(V=\pi\int_a^b(y_{\text{outer}}^2-y_{\text{inner}}^2)\,dx\) (a washer, not \(\pi\int(\text{outer}-\text{inner})^2\)).</li>
<li><b>Arc length</b> (10E): \(s=\int_a^b\sqrt{1+\left(\frac{dy}{dx}\right)^2}\,dx\). For \(x=x(t),y=y(t)\): \(s=\int\sqrt{\dot x^2+\dot y^2}\,dt\). Most need CAS.</li>
<li><b>Surface area</b> (10F) rotating \(y=f(x)\ge0\) about the \(x\)-axis: \(S=2\pi\int_a^by\sqrt{1+\left(\frac{dy}{dx}\right)^2}\,dx\).</li>
</ul>""",
examples=[
 dict(q=r"Find the volume when the region under \(y=\sqrt x\), \(0\le x\le4\), is rotated about the \(x\)-axis.",
      s=A(r"V&=\pi\int_0^4x\,dx=\pi\left[\tfrac{x^2}2\right]_0^4=\boxed{8\pi}")),
 dict(q=r"Find the length of \(y=\tfrac23x^{3/2}\) from \(x=0\) to \(x=3\).",
      s=A(r"\frac{dy}{dx}&=x^{1/2},\quad1+\left(\tfrac{dy}{dx}\right)^2=1+x",r"s&=\int_0^3\sqrt{1+x}\,dx=\left[\tfrac23(1+x)^{3/2}\right]_0^3=\tfrac23(8-1)=\boxed{\tfrac{14}3}")),
],
qs=[
 dict(id="d32q1",sec="10D",kind="worded",tech="TF",q=r"The region under \(y=e^{x}\), \(0\le x\le1\), is rotated about the \(x\)-axis. Find the volume.",
  chk=[("pi*integrate(exp(2*x),(x,0,1))","pi*(exp(2)-1)/2")],
  s=A(r"V&=\pi\int_a^by^2\,dx&&\text{rotation about the $x$-axis}",
      r"&=\pi\int_0^1e^{2x}\,dx",
      r"&=\pi\left[\tfrac12e^{2x}\right]_0^1",
      r"&=\boxed{\tfrac\pi2(e^2-1)}")),
 dict(id="d32q2",sec="10D",kind="worded",tech="TF",q=r"Use integration to show that a sphere of radius \(r\) has volume \(\tfrac43\pi r^3\).",
  chk=[("pi*integrate(r**2-m**2,(m,-r,r))","4*pi*r**3/3")],
  s=P(r"Rotate the semicircle \(x^2+y^2=r^2\), \(y\ge0\), about the \(x\)-axis.")+
    A(r"y^2&=r^2-x^2",
      r"V&=\pi\int_{-r}^r(r^2-x^2)\,dx",
      r"&=\pi\left[r^2x-\tfrac{x^3}3\right]_{-r}^r",
      r"&=\pi\left(\left(r^3-\tfrac{r^3}3\right)-\left(-r^3+\tfrac{r^3}3\right)\right)",
      r"&=\pi\left(2r^3-\tfrac23r^3\right)",
      r"&=\boxed{\tfrac43\pi r^3}")+
    P(r"as required.")),
 dict(id="d32q3",sec="10D",kind="worded",tech="TF",q=r"The region enclosed by \(y=x\) and \(y=x^2\) is rotated about the \(x\)-axis. Find the volume.",
  chk=[("pi*integrate(x**2-x**4,(x,0,1))","2*pi/15")],
  s=A(r"x&=x^2&&\text{intersections}",
      r"x&=0\ \text{or}\ x=1")+
    P(r"On \([0,1]\), \(x\ge x^2\), so the outer curve is \(y=x\) and the inner curve is \(y=x^2\).")+
    A(r"V&=\pi\int_0^1\left(x^2-(x^2)^2\right)dx&&\text{outer squared minus inner squared}",
      r"&=\pi\int_0^1(x^2-x^4)\,dx",
      r"&=\pi\left[\tfrac{x^3}3-\tfrac{x^5}5\right]_0^1",
      r"&=\pi\left(\tfrac13-\tfrac15\right)",
      r"&=\boxed{\tfrac{2\pi}{15}}")),
 dict(id="d32q4",sec="10D",kind="worded",tech="TF",q=r"The region bounded by \(y=x^2\), the \(y\)-axis and \(y=4\) is rotated about the \(y\)-axis to form a bowl. Find its volume.",
  chk=[("pi*integrate(y,(y,0,4))","8*pi")],
  s=A(r"V&=\pi\int_c^dx^2\,dy&&\text{rotation about the $y$-axis}",
      r"&=\pi\int_0^4y\,dy&&\text{$x^2=y$}",
      r"&=\pi\left[\tfrac{y^2}2\right]_0^4",
      r"&=\boxed{8\pi}")),
 dict(id="d32q5",sec="10D",kind="worded",tech="TF",q=r"The region under \(y=\sec x\), \(0\le x\le\frac\pi3\), is rotated about the \(x\)-axis. Find the exact volume.",
  chk=[("pi*integrate(1/cos(x)**2,(x,0,pi/3))","sqrt(3)*pi")],
  s=A(r"V&=\pi\int_0^{\pi/3}\sec^2x\,dx&&\text{$V=\pi\int y^2\,dx$}",
      r"&=\pi\left[\tan x\right]_0^{\pi/3}",
      r"&=\pi\left(\sqrt3-0\right)",
      r"&=\boxed{\sqrt3\,\pi}")),
 dict(id="d32q6",sec="10E",kind="worded",tech="TF",q=r"Find the length of the curve \(y=\tfrac13(x^2+2)^{3/2}\) from \(x=0\) to \(x=3\).",
  chk=[("simplify(1+diff((x**2+2)**Rational(3,2)/3,x)**2-(x**2+1)**2)","0"),("integrate(x**2+1,(x,0,3))","12")],
  s=A(r"\frac{dy}{dx}&=\tfrac13\times\tfrac32(x^2+2)^{\frac12}\times2x&&\text{chain rule}",
      r"&=x\sqrt{x^2+2}",
      r"1+\left(\tfrac{dy}{dx}\right)^2&=1+x^2(x^2+2)",
      r"&=x^4+2x^2+1",
      r"&=(x^2+1)^2",
      r"s&=\int_0^3\sqrt{1+\left(\tfrac{dy}{dx}\right)^2}\,dx&&\text{arc length}",
      r"&=\int_0^3(x^2+1)\,dx",
      r"&=\left[\tfrac{x^3}3+x\right]_0^3",
      r"&=9+3",
      r"&=\boxed{12}")),
 dict(id="d32q7",sec="10E",kind="worded",tech="CAS",q=r"Find the length of the parabola \(y=x^2\) from \(x=0\) to \(x=2\), correct to three decimal places.",
  chk=[("Integral(sqrt(1+4*x**2),(x,0,2)).evalf()","4.647")],
  s=A(r"\frac{dy}{dx}&=2x",
      r"s&=\int_0^2\sqrt{1+\left(\tfrac{dy}{dx}\right)^2}\,dx&&\text{arc length}",
      r"&=\int_0^2\sqrt{1+4x^2}\,dx",
      r"&\approx\boxed{4.647}&&\text{CAS}")+
    CAS("∫(√(1+(d/dx(x^2))^2),x,0,2)", "∫(√(1+(diff(x^2,x))^2),x,0,2)")),
 dict(id="d32q8",sec="10E",kind="worded",tech="TF",q=r"A curve is given by \(x=3\cos t\), \(y=3\sin t\), \(0\le t\le\frac\pi2\). Use the parametric arc length formula to find its length, and check your answer geometrically.",
  chk=[("integrate(sqrt(simplify(diff(3*cos(t),t)**2+diff(3*sin(t),t)**2)),(t,0,pi/2))","3*pi/2")],
  s=A(r"\dot x&=-3\sin t",
      r"\dot y&=3\cos t",
      r"\dot x^2+\dot y^2&=9\sin^2t+9\cos^2t",
      r"&=9",
      r"s&=\int_0^{\pi/2}\sqrt{\dot x^2+\dot y^2}\,dt&&\text{arc length}",
      r"&=\int_0^{\pi/2}3\,dt",
      r"&=\boxed{\tfrac{3\pi}2}")+
    P(r"Check: the curve is a quarter of a circle of radius \(3\), with length \(\tfrac14\times6\pi=\tfrac{3\pi}2\).")),
 dict(id="d32q9",sec="10F",kind="worded",tech="TF",q=r"The line \(y=x\), \(0\le x\le3\), is rotated about the \(x\)-axis to form a cone. Find its curved surface area using \(S=2\pi\int y\sqrt{1+(y')^2}\,dx\).",
  chk=[("2*pi*integrate(x*sqrt(2),(x,0,3))","9*sqrt(2)*pi")],
  s=A(r"y'&=1",
      r"S&=2\pi\int_0^3y\sqrt{1+(y')^2}\,dx",
      r"&=2\pi\int_0^3x\sqrt2\,dx",
      r"&=2\sqrt2\pi\left[\tfrac{x^2}2\right]_0^3",
      r"&=\boxed{9\sqrt2\,\pi}")+
    P(r"Check: the cone has radius \(3\) and slant height \(3\sqrt2\), so \(\pi rl=9\sqrt2\,\pi\).")),
 dict(id="d32q10",sec="10F",kind="worded",tech="CAS",q=r"The curve \(y=x^3\), \(0\le x\le1\), is rotated about the \(x\)-axis. Find the area of the surface formed, correct to three decimal places.",
  chk=[("(2*pi*Integral(x**3*sqrt(1+9*x**4),(x,0,1))).evalf()","3.563"),("simplify(2*pi*integrate(x**3*sqrt(1+9*x**4),(x,0,1))-pi*(10*sqrt(10)-1)/27)","0")],
  s=A(r"y'&=3x^2",
      r"S&=2\pi\int_0^1y\sqrt{1+(y')^2}\,dx",
      r"&=2\pi\int_0^1x^3\sqrt{1+9x^4}\,dx",
      r"&\approx\boxed{3.563}&&\text{CAS}")+
    P(r"By hand, let \(u=1+9x^4\), so \(du=36x^3\,dx\).")+
    A(r"S&=\tfrac{2\pi}{36}\int_1^{10}\sqrt u\,du",
      r"&=\tfrac{\pi}{18}\left[\tfrac23u^{\frac32}\right]_1^{10}",
      r"&=\tfrac{\pi}{27}\left(10\sqrt{10}-1\right)")+
    CAS("2π·∫(x^3·√(1+(3x^2)^2),x,0,1)")),
])

# ---------------- Lesson 33: Chapter 10 review ----------------
W[33] = dict(
summary=r"""<p>Checklist: fundamental theorem; signed versus total area; area between curves (with respect to \(x\) or \(y\)); volumes of revolution including washers; arc length; surface area. Questions marked CAS expect a calculator.</p>""",
examples=[],
qs=[
 dict(id="d33q1",sec="10A",kind="mc",tech="TF",q=r"\(\displaystyle\int_{-1}^{2}(x^2-1)\,dx\) equals",
  opts=[r"\(0\)",r"\(1\)",r"\(2\)",r"\(\frac83\)",r"\(3\)"],chk=[("integrate(m**2-1,(m,-1,2))","0")],
  s=A(r"\left[\tfrac{x^3}3-x\right]_{-1}^2&=\left(\tfrac83-2\right)-\left(-\tfrac13+1\right)",
      r"&=0")+
    P(r"\(\boxed{\text{A}}\). It's zero, yet the region it describes has positive area.")),
 dict(id="d33q2",sec="10A",kind="mc",tech="TF",q=r"If \(G(x)=\displaystyle\int_1^{x^2}\ln t\,dt\), then \(G'(x)\) is",
  opts=[r"\(\ln x\)",r"\(\ln(x^2)\)",r"\(2x\ln(x^2)\)",r"\(\frac1x\)",r"\(x^2\ln(x^2)-x^2\)"],chk=[("diff(Integral(log(t),(t,1,x**2)).doit(),x)","2*x*log(x**2)")],
  s=P(r"Let \(u=x^2\), so \(G=\int_1^u\ln t\,dt\).")+
    A(r"\frac{dG}{du}&=\ln u&&\text{fundamental theorem of calculus}",
      r"G'(x)&=\frac{dG}{du}\times\frac{du}{dx}&&\text{chain rule}",
      r"&=\ln(x^2)\times2x")+
    P(r"\(\boxed{\text{C}}\)")),
 dict(id="d33q3",sec="10B",kind="mc",tech="TF",q=r"The area enclosed by \(y=4-x^2\) and \(y=0\) is",
  opts=[r"\(\frac{16}3\)",r"\(8\)",r"\(\frac{32}3\)",r"\(16\)",r"\(\frac{64}3\)"],chk=[("integrate(4-m**2,(m,-2,2))","Rational(32,3)")],
  s=A(r"4-x^2&=0&&\text{$x$-intercepts}",
      r"x&=\pm2",
      r"\text{area}&=\int_{-2}^2(4-x^2)\,dx",
      r"&=\left[4x-\tfrac{x^3}3\right]_{-2}^2",
      r"&=\tfrac{32}3")+
    P(r"\(\boxed{\text{C}}\)")),
 dict(id="d33q4",sec="10D",kind="mc",tech="TF",q=r"The region under \(y=\frac1x\), \(1\le x\le2\), is rotated about the \(x\)-axis. The volume is",
  opts=[r"\(\pi\ln2\)",r"\(\frac\pi2\)",r"\(\frac{\pi}{4}\)",r"\(2\pi\)",r"\(\pi\ln4\)"],chk=[("pi*integrate(1/x**2,(x,1,2))","pi/2")],
  s=A(r"V&=\pi\int_1^2\left(\tfrac1x\right)^2dx",
      r"&=\pi\int_1^2x^{-2}\,dx",
      r"&=\pi\left[-\tfrac1x\right]_1^2",
      r"&=\pi\left(-\tfrac12+1\right)",
      r"&=\tfrac\pi2")+
    P(r"\(\boxed{\text{B}}\)")),
 dict(id="d33q5",sec="10D",kind="mc",tech="TF",q=r"The region between \(y=2\) and \(y=1\), \(0\le x\le3\), is rotated about the \(x\)-axis. The volume is",
  opts=[r"\(3\pi\)",r"\(6\pi\)",r"\(9\pi\)",r"\(12\pi\)",r"\(15\pi\)"],chk=[("pi*integrate(4-1,(x,0,3))","9*pi")],
  s=A(r"V&=\pi\int_0^3(2^2-1^2)\,dx",
      r"&=9\pi")+
    P(r"\(\boxed{\text{C}}\). Option A comes from \(\pi\int(2-1)^2\), the washer mistake.")),
 dict(id="d33q6",sec="10E",kind="mc",tech="TF",q=r"The length of \(y=f(x)\) from \(x=0\) to \(x=1\), where \(f'(x)=\sqrt{x^2+2x}\), is",
  opts=[r"\(1\)",r"\(\frac32\)",r"\(2\)",r"\(\frac52\)",r"\(3\)"],chk=[("integrate(sqrt((x+1)**2),(x,0,1))","Rational(3,2)")],
  s=A(r"1+(f'(x))^2&=1+x^2+2x",
      r"&=(x+1)^2",
      r"s&=\int_0^1\sqrt{1+(f'(x))^2}\,dx&&\text{arc length}",
      r"&=\int_0^1(x+1)\,dx",
      r"&=\left[\tfrac{x^2}2+x\right]_0^1",
      r"&=\tfrac32")+
    P(r"\(\boxed{\text{B}}\)")),
 dict(id="d33q7",sec="10B",kind="ext",tech="TF",min=15,q=r"Let \(f(x)=x(x-3)^2\) and \(g(x)=x\).",
  parts=[r"Find the coordinates of the points where the graphs meet.", r"Find the area enclosed between the graphs for \(0\le x\le2\).", r"Find the area enclosed between the graphs for \(2\le x\le4\).", r"Hence state the total area enclosed by the two graphs."],
  chk=[("solve(m*(m-3)**2-m,m)","[0,2,4]"),("integrate(x*(x-3)**2-x,(x,0,2))","4"),("integrate(x-x*(x-3)**2,(x,2,4))","4")],
  s=P(r"<b>a.</b>")+
    A(r"f(x)-g(x)&=x^3-6x^2+8x",
      r"&=x(x-2)(x-4)",
      r"&=0",
      r"&\boxed{(0,0),\ (2,2),\ (4,4)}")+
    P(r"<b>b.</b>")+
    P(r"On \([0,2]\), \(f\ge g\) (test \(x=1\): \(f=4\), \(g=1\)).")+
    A(r"\int_0^2\left(x^3-6x^2+8x\right)dx&=\left[\tfrac{x^4}4-2x^3+4x^2\right]_0^2",
      r"&=4-16+16",
      r"&=\boxed{4}")+
    P(r"<b>c.</b>")+
    P(r"On \([2,4]\), \(g\ge f\) (test \(x=3\): \(f=0\), \(g=3\)).")+
    A(r"\int_2^4\left(-x^3+6x^2-8x\right)dx&=-\left[\tfrac{x^4}4-2x^3+4x^2\right]_2^4",
      r"&=-(0-4)",
      r"&=\boxed{4}")+
    P(r"<b>d.</b>")+
    A(r"&\boxed{4+4=8}")),
 dict(id="d33q8",sec="10D",kind="ext",tech="TF",min=15,q=r"The region \(R\) is bounded by \(y=\sqrt{x}\), the \(x\)-axis and \(x=4\).",
  parts=[r"Find the area of \(R\).", r"Find the volume when \(R\) is rotated about the \(x\)-axis.", r"Find the volume when \(R\) is rotated about the \(y\)-axis. (Think of a cylinder of radius 4 and height 2 with a bowl removed.)", r"A vase is modelled by rotating \(y=\sqrt x\), \(0\le x\le h\), about the \(x\)-axis. Find \(h\) so that its volume is \(18\pi\)."],
  chk=[("integrate(sqrt(x),(x,0,4))","Rational(16,3)"),("pi*integrate(x,(x,0,4))","8*pi"),("pi*4**2*2-pi*integrate(y**4,(y,0,2))","128*pi/5"),("solve(pi*h**2/2-18*pi,h)","[6]")],
  s=P(r"<b>a.</b>")+
    A(r"\text{area}&=\int_0^4x^{\frac12}\,dx",
      r"&=\left[\tfrac23x^{\frac32}\right]_0^4",
      r"&=\tfrac23\times8",
      r"&=\boxed{\tfrac{16}3}")+
    P(r"<b>b.</b>")+
    A(r"V&=\pi\int_0^4(\sqrt x)^2\,dx",
      r"&=\pi\int_0^4x\,dx",
      r"&=\pi\left[\tfrac{x^2}2\right]_0^4",
      r"&=\boxed{8\pi}")+
    P(r"<b>c.</b>")+
    P(r"The solid is a cylinder of radius \(4\) and height \(2\), with the bowl formed by \(x=y^2\), \(0\le y\le2\), removed.")+
    A(r"V&=\pi(4^2)(2)-\pi\int_0^2(y^2)^2\,dy",
      r"&=32\pi-\pi\left[\tfrac{y^5}5\right]_0^2",
      r"&=32\pi-\tfrac{32\pi}5",
      r"&=\boxed{\tfrac{128\pi}5}")+
    P(r"<b>d.</b>")+
    A(r"\pi\int_0^hx\,dx&=18\pi",
      r"\tfrac{\pi h^2}2&=18\pi",
      r"h^2&=36",
      r"&\boxed{h=6}&&\text{$h\gt0$}")),
 dict(id="d33q9",sec="10C",kind="worded",tech="CAS",q=r"Find the area enclosed by \(y=\cos x\) and \(y=x^2\), correct to three decimal places.",
  chk=[("nsolve(cos(x)-x**2,x,0.8)","0.824"),("2*Integral(cos(x)-x**2,(x,0,nsolve(cos(x)-x**2,x,0.8))).evalf()","1.095")],
  s=A(r"\cos x&=x^2",
      r"x&\approx\pm0.824",
      r"\text{area}&=\int_{-0.824}^{0.824}(\cos x-x^2)\,dx",
      r"&\approx\boxed{1.095}")+
    CAS("solve(cos(x)=x^2,x), then ∫(cos(x)-x^2,x,-a,a)")),
])

# ---------------- Lesson 34: Intro to DEs, dy/dx = f(x), dy/dx = g(y), growth and decay ----------------
W[34] = dict(
summary=r"""
<ul>
<li><b>Verifying</b> (11A): substitute the proposed solution and its derivatives into the equation; both sides must match for every \(x\). The <b>order</b> is the highest derivative.</li>
<li><b>\(\frac{dy}{dx}=f(x)\)</b> (11B): \(y=\int f(x)\,dx\). An initial condition fixes \(c\). For \(\frac{d^2y}{dx^2}=f(x)\), integrate twice (two constants).</li>
<li><b>\(\frac{dy}{dx}=g(y)\)</b> (11C): flip it: \(\frac{dx}{dy}=\frac1{g(y)}\), so \(x=\int\frac{dy}{g(y)}\), then rearrange for \(y\).</li>
<li><b>Growth and decay</b> (11D): \(\frac{dN}{dt}=kN\Rightarrow N=N_0e^{kt}\). Newton's law of cooling: \(\frac{dT}{dt}=-k(T-T_s)\Rightarrow T=T_s+(T_0-T_s)e^{-kt}\).</li>
</ul>""",
examples=[
 dict(q=r"Solve \(\dfrac{dy}{dx}=2y\), given \(y=3\) when \(x=0\).",
      s=A(r"\frac{dx}{dy}&=\frac1{2y}\Rightarrow x=\tfrac12\ln y+c",r"y&=Ae^{2x},\quad y(0)=3\Rightarrow\boxed{y=3e^{2x}}")),
 dict(q=r"Verify that \(y=e^{-x}\sin x\) satisfies \(y''+2y'+2y=0\).",
      s=A(r"y'&=e^{-x}(\cos x-\sin x)",r"y''&=e^{-x}(-2\cos x)",r"y''+2y'+2y&=e^{-x}\left(-2\cos x+2\cos x-2\sin x+2\sin x\right)=0")),
],
qs=[
 dict(id="d34q1",sec="11A",kind="worded",tech="TF",q=r"Verify that \(y=x^2+\dfrac{c}{x}\) satisfies \(x\dfrac{dy}{dx}+y=3x^2\) for any constant \(c\), and state the order of the equation.",
  chk=[("simplify(x*diff(x**2+c/x,x)+x**2+c/x)","3*x**2")],
  s=A(r"y&=x^2+cx^{-1}",
      r"\frac{dy}{dx}&=2x-\frac{c}{x^2}")+
    P(r"Substitute into the left side.")+
    A(r"x\frac{dy}{dx}+y&=x\left(2x-\frac c{x^2}\right)+x^2+\frac cx",
      r"&=2x^2-\frac cx+x^2+\frac cx",
      r"&=3x^2")+
    P(r"This equals the right side for any constant \(c\), as required.")+
    P(r"The highest derivative is \(\dfrac{dy}{dx}\), so the equation is first order.")),
 dict(id="d34q2",sec="11A",kind="worded",tech="TF",q=r"Find the values of \(k\) for which \(y=e^{kx}\) satisfies \(y''-y'-6y=0\).",
  chk=[("solve(m**2-m-6,m)","[-2,3]")],
  s=A(r"y'&=ke^{kx}",
      r"y''&=k^2e^{kx}",
      r"k^2e^{kx}-ke^{kx}-6e^{kx}&=0&&\text{substitute}",
      r"(k^2-k-6)e^{kx}&=0",
      r"k^2-k-6&=0&&\text{$e^{kx}\ne0$}",
      r"(k-3)(k+2)&=0")+
    P(r"\(\boxed{k=3\ \text{or}\ k=-2}\)")),
 dict(id="d34q3",sec="11B",kind="worded",tech="TF",q=r"Solve \(\dfrac{dy}{dx}=\dfrac{1}{x^2+4}\), given \(y(0)=1\).",
  chk=[("simplify(diff(atan(x/2)/2+1,x)-1/(x**2+4))","0")],
  s=A(r"y&=\int\frac1{x^2+4}\,dx",
      r"&=\tfrac12\int\frac2{x^2+2^2}\,dx",
      r"&=\tfrac12\tan^{-1}\tfrac x2+c")+
    P(r"Use \(y(0)=1\).")+
    A(r"1&=\tfrac12\tan^{-1}0+c",
      r"c&=1",
      r"&\boxed{y=\tfrac12\tan^{-1}\tfrac x2+1}")),
 dict(id="d34q4",sec="11B",kind="worded",tech="TF",q=r"Solve \(\dfrac{d^2y}{dx^2}=6x-\sin x\), given \(y'(0)=2\) and \(y(0)=0\).",
  chk=[("diff(x**3+sin(x)+x,x,2)","6*x-sin(x)"),("diff(x**3+sin(x)+x,x).subs(x,0)","2")],
  s=A(r"\frac{dy}{dx}&=\int(6x-\sin x)\,dx",
      r"&=3x^2+\cos x+c_1",
      r"2&=0+1+c_1&&\text{$y'(0)=2$}",
      r"c_1&=1",
      r"y&=\int(3x^2+\cos x+1)\,dx",
      r"&=x^3+\sin x+x+c_2",
      r"0&=0+0+0+c_2&&\text{$y(0)=0$}",
      r"c_2&=0",
      r"&\boxed{y=x^3+\sin x+x}")),
 dict(id="d34q5",sec="11C",kind="worded",tech="TF",q=r"Solve \(\dfrac{dy}{dx}=y^2\), given \(y=1\) when \(x=0\), and state where the solution is defined.",
  chk=[("simplify(diff(1/(1-x),x)-(1/(1-x))**2)","0")],
  s=P(r"The right side depends only on \(y\), so take reciprocals.")+
    A(r"\frac{dx}{dy}&=y^{-2}",
      r"x&=\int y^{-2}\,dy",
      r"&=-\frac1y+c",
      r"0&=-1+c&&\text{$y=1$ when $x=0$}",
      r"c&=1",
      r"x&=1-\frac1y",
      r"\frac1y&=1-x",
      r"&\boxed{y=\frac{1}{1-x}},\ x\lt1")+
    P(r"The solution is undefined at \(x=1\), and the branch through \((0,1)\) is the one with \(x\lt1\).")),
 dict(id="d34q6",sec="11C",kind="worded",tech="TF",q=r"Solve \(\dfrac{dy}{dx}=3-y\), given \(y(0)=1\). What happens to \(y\) as \(x\to\infty\)?",
  chk=[("simplify(diff(3-2*exp(-x),x)-(3-(3-2*exp(-x))))","0"),("limit(3-2*exp(-x),x,oo)","3")],
  s=A(r"\frac{dx}{dy}&=\frac1{3-y}",
      r"x&=-\ln|3-y|+c",
      r"|3-y|&=e^{c-x}",
      r"3-y&=Ae^{-x}",
      r"3-1&=A&&\text{$y(0)=1$}",
      r"A&=2",
      r"&\boxed{y=3-2e^{-x}}")+
    P(r"As \(x\to\infty\), \(e^{-x}\to0\), so \(y\to3\).")),
 dict(id="d34q7",sec="11D",kind="worded",tech="TF",q=r"A radioactive substance decays at a rate proportional to the amount present. Its half-life is 5 years. How long until only 10% remains? Give an exact answer.",
  chk=[("simplify(exp(-log(2)/5*(5*log(10)/log(2))))","Rational(1,10)")],
  s=A(r"\frac{dN}{dt}&=-kN",
      r"N&=N_0e^{-kt}")+
    P(r"Half remains after \(5\) years.")+
    A(r"\tfrac12&=e^{-5k}",
      r"5k&=\ln2",
      r"k&=\tfrac{\ln2}5")+
    P(r"Now find when \(10\%\) remains.")+
    A(r"\tfrac1{10}&=e^{-kt}",
      r"kt&=\ln10",
      r"t&=\frac{\ln10}{k}",
      r"&=\boxed{\frac{5\ln10}{\ln2}\text{ years}}\ (\approx16.6)")),
 dict(id="d34q8",sec="11D",kind="worded",tech="CAS",q=r"A cup of coffee at \(90^\circ\)C is left in a \(20^\circ\)C room. After 5 minutes it's \(70^\circ\)C. Using Newton's law of cooling, find when it reaches \(40^\circ\)C, correct to one decimal place.",
  chk=[("simplify(20+70*exp(-5*log(Rational(7,5))/5))","70"),("(5*log(Rational(7,2))/log(Rational(7,5))).evalf()","18.6")],
  s=A(r"\frac{dT}{dt}&=-k(T-20)&&\text{Newton's law of cooling}",
      r"T&=20+Ae^{-kt}",
      r"90&=20+A&&\text{$T=90$ when $t=0$}",
      r"A&=70",
      r"70&=20+70e^{-5k}&&\text{$T=70$ when $t=5$}",
      r"e^{-5k}&=\tfrac57",
      r"k&=\tfrac15\ln\tfrac75",
      r"40&=20+70e^{-kt}&&\text{find $t$ when $T=40$}",
      r"e^{-kt}&=\tfrac27",
      r"t&=\frac{\ln\frac72}{k}")+
    P(r"\(\boxed{t\approx18.6\text{ minutes}}\)")+
    CAS("solve(20+70·e^(-k·5)=70,k) then solve(20+70·e^(-k·t)=40,t)")),
 dict(id="d34q9",sec="11D",kind="worded",tech="TF",q=r"A population grows so that \(\dfrac{dP}{dt}=0.04P\), with \(P=2000\) at \(t=0\). Find \(P\) in terms of \(t\) and the time for it to double.",
  chk=[("simplify(exp(Rational(4,100)*25*log(2)))","2")],
  s=A(r"\frac{dt}{dP}&=\frac1{0.04P}",
      r"t&=25\ln P+c&&\text{$P\gt0$}",
      r"P&=Ae^{0.04t}",
      r"P&=2000e^{0.04t}&&\text{$P=2000$ when $t=0$}")+
    P(r"The population has doubled when \(P=4000\).")+
    A(r"4000&=2000e^{0.04t}",
      r"e^{0.04t}&=2",
      r"0.04t&=\ln2",
      r"&\boxed{t=25\ln2\approx17.3}")),
])

# ---------------- Lesson 35: Redo flagged + mixed set, integration and DEs ----------------
W[35] = dict(
summary=r"""<p>Start with the flagged questions listed above: re-attempt each before you look at the solution. Then do the new mixed set below.</p>""",
examples=[],
qs=[
 dict(id="d35q1",sec="9H",kind="worded",tech="TF",q=r"Find \(\displaystyle\int x^2\ln x\,dx\).",
  chk=[("simplify(diff(x**3*log(x)/3-x**3/9,x)-x**2*log(x))","0")],
  s=P(r"Use integration by parts with \(u=\ln x\) and \(\dfrac{dv}{dx}=x^2\), so \(\dfrac{du}{dx}=\dfrac1x\) and \(v=\dfrac{x^3}3\).")+
    A(r"\int x^2\ln x\,dx&=\tfrac{x^3}3\ln x-\int\tfrac{x^3}3\times\tfrac1x\,dx",
      r"&=\tfrac{x^3}3\ln x-\int\tfrac{x^2}3\,dx",
      r"&=\boxed{\tfrac{x^3}3\ln x-\tfrac{x^3}9+c}")),
 dict(id="d35q2",sec="10B",kind="worded",tech="TF",q=r"Find the area enclosed by \(y=x^2\) and \(y=8-x^2\).",
  chk=[("integrate(8-2*m**2,(m,-2,2))","Rational(64,3)")],
  s=A(r"x^2&=8-x^2&&\text{intersections}",
      r"x^2&=4",
      r"x&=\pm2")+
    P(r"At \(x=0\), \(8\gt0\), so \(y=8-x^2\) is the upper curve.")+
    A(r"\text{area}&=\int_{-2}^2\left((8-x^2)-x^2\right)dx&&\text{upper minus lower}",
      r"&=\int_{-2}^2(8-2x^2)\,dx",
      r"&=\left[8x-\tfrac23x^3\right]_{-2}^2",
      r"&=\left(16-\tfrac{16}3\right)-\left(-16+\tfrac{16}3\right)",
      r"&=\boxed{\tfrac{64}3}")),
 dict(id="d35q3",sec="10D",kind="worded",tech="TF",q=r"The region under \(y=\dfrac{1}{\sqrt{1+x^2}}\), \(0\le x\le1\), is rotated about the \(x\)-axis. Find the volume.",
  chk=[("pi*integrate(1/(1+x**2),(x,0,1))","pi**2/4")],
  s=A(r"V&=\pi\int_0^1\frac{dx}{1+x^2}",
      r"&=\pi\left[\tan^{-1}x\right]_0^1",
      r"&=\boxed{\tfrac{\pi^2}4}")),
 dict(id="d35q4",sec="11C",kind="worded",tech="TF",q=r"Solve \(\dfrac{dy}{dx}=1+y^2\), given \(y(0)=1\).",
  chk=[("simplify(diff(tan(x+pi/4),x)-1-tan(x+pi/4)**2)","0"),("tan(pi/4)","1")],
  s=A(r"\frac{dx}{dy}&=\frac1{1+y^2}&&\text{take reciprocals}",
      r"x&=\int\frac1{1+y^2}\,dy",
      r"&=\tan^{-1}y+c",
      r"0&=\tan^{-1}1+c&&\text{$y(0)=1$}",
      r"c&=-\tfrac\pi4",
      r"\tan^{-1}y&=x+\tfrac\pi4",
      r"&\boxed{y=\tan\left(x+\tfrac\pi4\right)}")),
 dict(id="d35q5",sec="11D",kind="worded",tech="TF",q=r"Bacteria double every 3 hours. If \(\dfrac{dN}{dt}=kN\), find the exact value of \(k\) (per hour).",
  chk=[("simplify(exp(3*log(2)/3))","2")],
  s=A(r"N&=N_0e^{kt}&&\text{solution of $\frac{dN}{dt}=kN$}",
      r"2N_0&=N_0e^{3k}&&\text{doubles after $3$ hours}",
      r"e^{3k}&=2",
      r"3k&=\ln2",
      r"&\boxed{k=\tfrac13\ln2}")),
])

# ---------------- Lesson 36: Logistic equation, separation of variables, related-rates DEs ----------------
W[36] = dict(
summary=r"""
<ul>
<li><b>Logistic</b> (11E): \(\frac{dP}{dt}=rP\left(1-\frac PK\right)\) has solution \(P=\dfrac{K}{1+Ae^{-rt}}\) with \(A=\frac{K-P_0}{P_0}\). \(P\to K\) (carrying capacity); growth is fastest at \(P=\frac K2\).</li>
<li><b>Separation of variables</b> (11F): \(\frac{dy}{dx}=f(x)g(y)\Rightarrow\int\frac{dy}{g(y)}=\int f(x)\,dx\). One constant, added on one side.</li>
<li><b>Related-rates and mixing DEs</b> (11G): write the rate of change as (rate in) \(-\) (rate out). For a tank, the amount of salt \(Q\) leaves at \(\frac{Q}{V}\times\) outflow rate.</li>
</ul>""",
examples=[
 dict(q=r"Solve \(\dfrac{dy}{dx}=xy\), given \(y(0)=2\).",
      s=A(r"\int\frac{dy}{y}&=\int x\,dx\Rightarrow\ln y=\tfrac{x^2}2+c",r"y&=Ae^{x^2/2},\quad y(0)=2\Rightarrow\boxed{y=2e^{x^2/2}}")),
 dict(q=r"Use partial fractions to solve \(\dfrac{dP}{dt}=P(1-P)\), \(P(0)=\tfrac12\).",
      s=A(r"\int\left(\frac1P+\frac1{1-P}\right)dP&=\int dt\Rightarrow\ln\frac{P}{1-P}=t+c",r"P(0)=\tfrac12&\Rightarrow c=0,\quad\frac P{1-P}=e^t",r"&\boxed{P=\frac{1}{1+e^{-t}}}")),
],
qs=[
 dict(id="d36q1",sec="11E",kind="worded",tech="TF",q=r"Verify that \(P=\dfrac{100}{1+4e^{-t}}\) satisfies \(\dfrac{dP}{dt}=P\left(1-\dfrac{P}{100}\right)\), and state \(P(0)\) and the limiting value.",
  chk=[("simplify(diff(100/(1+4*exp(-t)),t)-100/(1+4*exp(-t))*(1-1/(1+4*exp(-t))))","0"),("100/(1+4)","20")],
  s=P(r"Differentiate \(P=100(1+4e^{-t})^{-1}\) with the chain rule.")+
    A(r"\frac{dP}{dt}&=-100(1+4e^{-t})^{-2}\times(-4e^{-t})",
      r"&=\frac{400e^{-t}}{(1+4e^{-t})^2}&&\text{left side}",
      r"1-\frac P{100}&=1-\frac1{1+4e^{-t}}",
      r"&=\frac{4e^{-t}}{1+4e^{-t}}",
      r"P\left(1-\tfrac P{100}\right)&=\frac{100}{1+4e^{-t}}\times\frac{4e^{-t}}{1+4e^{-t}}",
      r"&=\frac{400e^{-t}}{(1+4e^{-t})^2}&&\text{right side}")+
    P(r"The two sides are equal, as required.")+
    A(r"P(0)&=\frac{100}{1+4}",
      r"&=20")+
    P(r"As \(t\to\infty\), \(e^{-t}\to0\), so \(P\to100\).")+
    A(r"&\boxed{P(0)=20,\ P\to100}")),
 dict(id="d36q2",sec="11E",kind="worded",tech="TF",q=r"A fish population follows \(\dfrac{dN}{dt}=0.5N\left(1-\dfrac N{1000}\right)\), \(N(0)=200\). Write down \(N(t)\) and find the population when it's growing fastest.",
  chk=[("simplify(diff(1000/(1+4*exp(-t/2)),t)-Rational(1,2)*1000/(1+4*exp(-t/2))*(1-1/(1+4*exp(-t/2))))","0"),("solve(diff(m*(1-m/1000)/2,m),m)","[500]")],
  s=P(r"The solution of a logistic equation with carrying capacity \(K\) is \(N=\dfrac{K}{1+Ae^{-kt}}\), where \(A=\dfrac{K-N_0}{N_0}\).")+
    A(r"A&=\frac{1000-200}{200}",
      r"&=4",
      r"&\boxed{N=\frac{1000}{1+4e^{-0.5t}}}")+
    P(r"The growth rate is a quadratic in \(N\), so find where its derivative is zero.")+
    A(r"R&=0.5N-0.0005N^2",
      r"\frac{dR}{dN}&=0.5-0.001N",
      r"0.5-0.001N&=0",
      r"&\boxed{N=500}&&\text{maximum: $R$ is a downward parabola}")),
 dict(id="d36q3",sec="11E",kind="worded",tech="CAS",q=r"For the fish population in the previous question, find when it reaches 900, correct to two decimal places.",
  chk=[("(2*log(36)).evalf()","7.17")],
  s=A(r"\frac{1000}{1+4e^{-0.5t}}&=900",
      r"1+4e^{-0.5t}&=\tfrac{10}9",
      r"4e^{-0.5t}&=\tfrac19",
      r"e^{-0.5t}&=\tfrac1{36}",
      r"0.5t&=\ln36",
      r"t&=2\ln36",
      r"&\approx\boxed{7.17}")+
    CAS("solve(1000/(1+4·e^(-0.5t))=900,t)")),
 dict(id="d36q4",sec="11F",kind="worded",tech="TF",q=r"Solve \(\dfrac{dy}{dx}=\dfrac{x}{y}\), given \(y(0)=2\), \(y\gt0\).",
  chk=[("simplify(diff(sqrt(x**2+4),x)-x/sqrt(x**2+4))","0")],
  s=A(r"y\frac{dy}{dx}&=x&&\text{separate the variables}",
      r"\int y\,dy&=\int x\,dx",
      r"\tfrac12y^2&=\tfrac12x^2+c",
      r"2&=0+c&&\text{$y(0)=2$}",
      r"c&=2",
      r"y^2&=x^2+4",
      r"&\boxed{y=\sqrt{x^2+4}}&&\text{$y\gt0$}")),
 dict(id="d36q5",sec="11F",kind="worded",tech="TF",q=r"Solve \(\dfrac{dy}{dx}=e^{x-y}\), given \(y(0)=0\).",
  chk=[("simplify(diff(x,x)-exp(x-x))","0")],
  s=A(r"\frac{dy}{dx}&=\frac{e^x}{e^y}",
      r"\int e^y\,dy&=\int e^x\,dx&&\text{separate the variables}",
      r"e^y&=e^x+c",
      r"1&=1+c&&\text{$y(0)=0$}",
      r"c&=0",
      r"e^y&=e^x",
      r"&\boxed{y=x}")),
 dict(id="d36q6",sec="11F",kind="worded",tech="TF",q=r"Solve \(\dfrac{dy}{dx}=y\cos x\), given \(y(0)=3\).",
  chk=[("simplify(diff(3*exp(sin(x)),x)-3*exp(sin(x))*cos(x))","0")],
  s=A(r"\int\frac1y\,dy&=\int\cos x\,dx&&\text{separate the variables}",
      r"\ln|y|&=\sin x+c",
      r"y&=Ae^{\sin x}",
      r"3&=Ae^0&&\text{$y(0)=3$}",
      r"A&=3",
      r"&\boxed{y=3e^{\sin x}}")),
 dict(id="d36q7",sec="11G",kind="worded",tech="TF",q=r"A tank holds 100 L of pure water. Brine with 2 g of salt per litre flows in at 5 L/min, and the mixture flows out at 5 L/min. Let \(Q\) grams be the salt at time \(t\) minutes. Set up and solve the differential equation, and find the limiting amount of salt.",
  chk=[("simplify(diff(200-200*exp(-t/20),t)-(10-(200-200*exp(-t/20))/20))","0")],
  s=A(r"\text{rate in}&=2\times5",
      r"&=10\text{ g/min}",
      r"\text{rate out}&=\frac{Q}{100}\times5&&\text{concentration $\times$ flow rate}",
      r"&=\frac Q{20}\text{ g/min}",
      r"\frac{dQ}{dt}&=10-\frac Q{20}&&\text{rate in minus rate out}",
      r"&=\frac{200-Q}{20}")+
    P(r"Separate the variables.")+
    A(r"\int\frac{1}{200-Q}\,dQ&=\int\frac1{20}\,dt",
      r"-\ln|200-Q|&=\frac t{20}+c",
      r"200-Q&=Ae^{-t/20}",
      r"A&=200&&\text{pure water: $Q(0)=0$}",
      r"&\boxed{Q=200\left(1-e^{-t/20}\right)}")+
    P(r"As \(t\to\infty\), \(e^{-t/20}\to0\), so \(Q\to200\) g.")),
 dict(id="d36q8",sec="11G",kind="worded",tech="TF",q=r"A spherical balloon is inflated so its volume increases at \(10\) cm³/s. Write a differential equation for \(\dfrac{dr}{dt}\) in terms of \(r\), and find \(\dfrac{dr}{dt}\) when \(r=5\).",
  chk=[("(10/(4*pi*r**2)).subs(r,5)","1/(10*pi)")],
  s=A(r"V&=\tfrac43\pi r^3",
      r"\frac{dV}{dr}&=4\pi r^2",
      r"\frac{dr}{dt}&=\frac{dr}{dV}\times\frac{dV}{dt}&&\text{chain rule}",
      r"&=\frac{1}{4\pi r^2}\times10",
      r"&=\frac5{2\pi r^2}",
      r"\text{At }r=5:\ \frac{dr}{dt}&=\frac5{50\pi}",
      r"&=\boxed{\frac{1}{10\pi}\text{ cm/s}}")),
])

# ---------------- Lesson 37: Definite integral solutions, Euler's method, slope fields ----------------
W[37] = dict(
summary=r"""
<ul>
<li><b>Definite integral solution</b> (11H): \(\frac{dy}{dx}=f(x)\), \(y(a)=b\) gives \(y(x)=b+\int_a^xf(t)\,dt\). Use it when \(f\) has no tidy antiderivative, with CAS for values.</li>
<li><b>Euler's method</b> (11I): \(x_{n+1}=x_n+h\), \(y_{n+1}=y_n+h\,f(x_n,y_n)\). It follows the tangent, so it undershoots a concave-up solution and overshoots a concave-down one.</li>
<li><b>Slope fields</b> (11J): at each point draw a short segment of gradient \(\frac{dy}{dx}\). Solutions follow the segments. If \(\frac{dy}{dx}\) depends only on \(x\), the segments match up each vertical line; only on \(y\), along each horizontal line.</li>
</ul>""",
examples=[
 dict(q=r"Use Euler's method with \(h=0.1\) to estimate \(y(0.2)\) for \(\dfrac{dy}{dx}=x+y\), \(y(0)=1\).",
      s=A(r"y_1&=1+0.1(0+1)=1.1",r"y_2&=1.1+0.1(0.1+1.1)=\boxed{1.22}")),
 dict(q=r"Express the solution of \(\dfrac{dy}{dx}=e^{-x^2}\), \(y(0)=1\), as a definite integral.",
      s=A(r"&\boxed{y=1+\int_0^xe^{-t^2}\,dt}")),
],
qs=[
 dict(id="d37q1",sec="11H",kind="worded",tech="CAS",q=r"Given \(\dfrac{dy}{dx}=\sin(x^2)\) and \(y(0)=2\), write \(y\) as a definite integral and find \(y(1)\) correct to three decimal places.",
  chk=[("(2+Integral(sin(x**2),(x,0,1))).evalf()","2.310")],
  s=P(r"There's no antiderivative of \(\sin(x^2)\) in terms of standard functions, so write \(y\) as a definite integral starting from the known point.")+
    A(r"y&=y(0)+\int_0^x\sin(t^2)\,dt",
      r"&=2+\int_0^x\sin(t^2)\,dt",
      r"y(1)&=2+\int_0^1\sin(t^2)\,dt",
      r"&\approx\boxed{2.310}&&\text{CAS}")+
    CAS("2+∫(sin(t^2),t,0,1)")),
 dict(id="d37q2",sec="11H",kind="worded",tech="CAS",q=r"Given \(\dfrac{dy}{dx}=\sqrt{1+x^3}\) and \(y(2)=5\), find \(y(0)\) correct to three decimal places.",
  chk=[("(5-Integral(sqrt(1+x**3),(x,0,2))).evalf()","1.759")],
  s=A(r"y(x)&=y(2)+\int_2^x\sqrt{1+t^3}\,dt",
      r"y(0)&=5+\int_2^0\sqrt{1+t^3}\,dt",
      r"&=5-\int_0^2\sqrt{1+t^3}\,dt&&\text{swap the limits}",
      r"&\approx\boxed{1.759}&&\text{CAS}")+
    CAS("5-∫(√(1+t^3),t,0,2)")),
 dict(id="d37q3",sec="11I",kind="drill",tech="TF",q=r"Use Euler's method with the given step to estimate the value.",
  parts=[r"\(\dfrac{dy}{dx}=2x\), \(y(1)=1\), \(h=0.5\): estimate \(y(2)\).", r"\(\dfrac{dy}{dx}=y\), \(y(0)=1\), \(h=0.5\): estimate \(y(1)\).", r"\(\dfrac{dy}{dx}=\dfrac{1}{x}\), \(y(1)=0\), \(h=0.5\): estimate \(y(2)\)."],
  chk=[("1+Rational(1,2)*2*1+Rational(1,2)*2*Rational(3,2)","Rational(7,2)"),("(1+Rational(1,2))**2","Rational(9,4)"),("0+Rational(1,2)*1+Rational(1,2)/Rational(3,2)","Rational(5,6)")],
  s=P(r"Euler's method: \(y_{n+1}=y_n+h\,f(x_n,y_n)\). Each part takes two steps of \(0.5\).")+
    P(r"<b>a.</b>")+
    A(r"x_0=1:\ y_1&=1+0.5(2\times1)",
      r"&=2",
      r"x_1=1.5:\ y_2&=2+0.5(2\times1.5)",
      r"&=\boxed{3.5}")+
    P(r"<b>b.</b>")+
    A(r"x_0=0:\ y_1&=1+0.5(1)",
      r"&=1.5",
      r"x_1=0.5:\ y_2&=1.5+0.5(1.5)",
      r"&=\boxed{2.25}")+
    P(r"<b>c.</b>")+
    A(r"x_0=1:\ y_1&=0+0.5\times\tfrac11",
      r"&=0.5",
      r"x_1=1.5:\ y_2&=0.5+0.5\times\tfrac1{1.5}",
      r"&=\tfrac12+\tfrac13",
      r"&=\boxed{\tfrac56}")),
 dict(id="d37q4",sec="11I",kind="worded",tech="TF",q=r"For part (a) of the previous question, the exact value is \(y(2)=4\). Explain why Euler's method underestimated it.",
  chk=[("1+integrate(2*x,(x,1,2))","4")],
  s=A(r"y&=x^2+c&&\text{solve $\frac{dy}{dx}=2x$}",
      r"1&=1+c&&\text{$y(1)=1$}",
      r"c&=0",
      r"y(2)&=\boxed{4}")+
    P(r"\(\dfrac{d^2y}{dx^2}=2\gt0\), so the curve is concave up. Each Euler step follows a tangent, which lies below a concave-up curve, and the errors add up. So the estimate \(3.5\) is less than \(4\).")),
 dict(id="d37q5",sec="11I",kind="worded",tech="TF",q=r"Use Euler's method with \(h=0.1\) to estimate \(y(0.3)\) for \(\dfrac{dy}{dx}=x-y\), \(y(0)=1\), correct to three decimal places.",
  chk=[("(lambda f: f(f(f((Integer(0),Integer(1)))))) (lambda p: (p[0]+Rational(1,10), p[1]+Rational(1,10)*(p[0]-p[1])))[1]","0.758")],
  s=A(r"y_{n+1}&=y_n+0.1(x_n-y_n)&&\text{Euler's method}",
      r"x_0=0:\ y_1&=1+0.1(0-1)",
      r"&=0.9",
      r"x_1=0.1:\ y_2&=0.9+0.1(0.1-0.9)",
      r"&=0.82",
      r"x_2=0.2:\ y_3&=0.82+0.1(0.2-0.82)",
      r"&=\boxed{0.758}")),
 dict(id="d37q6",sec="11J",kind="mc",tech="TF",q=r"A slope field has segments that are identical along every horizontal line, and horizontal segments along \(y=2\). It could be the slope field of",
  opts=[r"\(\dfrac{dy}{dx}=x-2\)",r"\(\dfrac{dy}{dx}=y-2\)",r"\(\dfrac{dy}{dx}=x(y-2)\)",r"\(\dfrac{dy}{dx}=y+2\)",r"\(\dfrac{dy}{dx}=2y\)"],chk=[("solve(m-2,m)","[2]")],
  s=P(r"The segments are the same along every horizontal line, so \(\dfrac{dy}{dx}\) depends only on \(y\). That rules out A and C.")+
    P(r"The segments along \(y=2\) are horizontal, so \(\dfrac{dy}{dx}=0\) when \(y=2\).")+
    A(r"\text{B: }2-2&=0&&\text{works}",
      r"\text{D: }2+2&=4",
      r"\text{E: }2\times2&=4")+
    P(r"\(\boxed{\text{B}}\)")),
 dict(id="d37q7",sec="11J",kind="worded",tech="TF",q=r"For \(\dfrac{dy}{dx}=y(2-y)\), describe the slope field: where are the segments horizontal, and where do they slope up? Sketch the solution through \((0,1)\) and state its long-term behaviour.",
  chk=[("solve(m*(2-m),m)","[0,2]"),("limit(2/(1+exp(-2*x)),x,oo)","2")],
  s=P(r"Segments are horizontal where \(\dfrac{dy}{dx}=0\).")+
    A(r"y(2-y)&=0",
      r"y&=0\ \text{or}\ y=2")+
    P(r"These two lines are equilibrium solutions. Now check the sign of \(y(2-y)\) elsewhere.")+
    A(r"0\lt y\lt2:\ \frac{dy}{dx}&\gt0&&\text{slopes up}",
      r"y\gt2:\ \frac{dy}{dx}&\lt0&&\text{slopes down}",
      r"y\lt0:\ \frac{dy}{dx}&\lt0&&\text{slopes down}")+
    P(r"The solution through \((0,1)\) rises in an S-shape. The gradient \(y(2-y)\) is greatest at \(y=1\), so there's a point of inflection at \((0,1)\). The curve flattens as it approaches \(y=2\).")+
    P(r"So \(\boxed{y\to2}\) as \(x\to\infty\). (It's logistic: \(y=\frac{2}{1+e^{-2x}}\).)")),
 dict(id="d37q8",sec="11I",kind="worded",tech="CAS",q=r"Use Euler's method with \(h=0.25\) to estimate \(y(1)\) for \(\dfrac{dy}{dx}=\sqrt{x+y}\), \(y(0)=1\), correct to three decimal places. A CAS sequence or spreadsheet helps.",
  chk=[("(lambda s: s(s(s(s((0.0,1.0))))))(lambda p: (p[0]+0.25, p[1]+0.25*sqrt(p[0]+p[1])))[1]","2.323")],
  s=A(r"y_{n+1}&=y_n+0.25\sqrt{x_n+y_n}&&\text{Euler's method}",
      r"x_0=0:\ y_1&=1+0.25\sqrt{0+1}",
      r"&=1.25",
      r"x_1=0.25:\ y_2&=1.25+0.25\sqrt{0.25+1.25}",
      r"&\approx1.556",
      r"x_2=0.5:\ y_3&\approx1.556+0.25\sqrt{0.5+1.556}",
      r"&\approx1.915",
      r"x_3=0.75:\ y_4&\approx1.915+0.25\sqrt{0.75+1.915}",
      r"&\approx\boxed{2.323}")+
    CAS("In a Lists & Spreadsheet page: x: =a1+0.25, y: =b1+0.25·√(a1+b1), fill down", "Sequence: an+1 = an + 0.25√(0.25n + an), a0 = 1")),
])

# ---------------- Lesson 38: Chapter 11 review ----------------
W[38] = dict(
summary=r"""<p>Checklist: verifying solutions; \(\frac{dy}{dx}=f(x)\), \(\frac{dy}{dx}=g(y)\) and separable equations; growth, decay and cooling; the logistic equation; mixing problems; definite integral solutions; Euler's method; slope fields. Questions marked CAS expect a calculator.</p>""",
examples=[],
qs=[
 dict(id="d38q1",sec="11A",kind="mc",tech="TF",q=r"Which function satisfies \(\dfrac{d^2y}{dx^2}+4y=0\)?",
  opts=[r"\(y=e^{2x}\)",r"\(y=\sin2x\)",r"\(y=\cos4x\)",r"\(y=x^2\)",r"\(y=e^{-2x}\)"],chk=[("simplify(diff(sin(2*x),x,2)+4*sin(2*x))","0")],
  s=P(r"Differentiate each option twice and substitute. For \(y=\sin2x\):")+
    A(r"y'&=2\cos2x",
      r"y''&=-4\sin2x",
      r"y''+4y&=-4\sin2x+4\sin2x",
      r"&=0")+
    P(r"\(\boxed{\text{B}}\)")),
 dict(id="d38q2",sec="11C",kind="mc",tech="TF",q=r"The solution of \(\dfrac{dy}{dx}=2y\), \(y(0)=5\), is",
  opts=[r"\(y=5e^{2x}\)",r"\(y=2e^{5x}\)",r"\(y=e^{2x}+4\)",r"\(y=5+2x\)",r"\(y=5e^{x/2}\)"],chk=[("simplify(diff(5*exp(2*x),x)-2*5*exp(2*x))","0")],
  s=A(r"\frac{dx}{dy}&=\frac1{2y}&&\text{take reciprocals}",
      r"x&=\tfrac12\ln y+c&&\text{$y\gt0$}",
      r"y&=Ae^{2x}",
      r"5&=Ae^0&&\text{$y(0)=5$}",
      r"A&=5",
      r"y&=5e^{2x}")+
    P(r"\(\boxed{\text{A}}\)")),
 dict(id="d38q3",sec="11E",kind="mc",tech="TF",q=r"For \(\dfrac{dP}{dt}=0.2P\left(1-\dfrac{P}{600}\right)\), \(P(0)=100\), the population is growing fastest when \(P\) equals",
  opts=[r"\(100\)",r"\(120\)",r"\(300\)",r"\(500\)",r"\(600\)"],chk=[("solve(diff(m*(1-m/600),m),m)","[300]")],
  s=P(r"Logistic growth is fastest when the population is half the carrying capacity.")+
    A(r"\frac{dP}{dt}&=0.2P-\frac{0.2P^2}{600}&&\text{a downward parabola in $P$}",
      r"P&=0\ \text{or}\ P=600&&\text{zeros}",
      r"\text{maximum at }P&=\frac{0+600}2&&\text{halfway between the zeros}",
      r"&=300")+
    P(r"\(\boxed{\text{C}}\)")),
 dict(id="d38q4",sec="11I",kind="mc",tech="TF",q=r"Euler's method with \(h=0.2\) is used on \(\dfrac{dy}{dx}=x^2\), \(y(0)=1\). The estimate of \(y(0.4)\) is",
  opts=[r"\(1\)",r"\(1.008\)",r"\(1.016\)",r"\(1.021\)",r"\(1.04\)"],chk=[("1+Rational(2,10)*0+Rational(2,10)*Rational(4,100)","1.008")],
  s=A(r"y_{n+1}&=y_n+0.2x_n^2&&\text{Euler's method}",
      r"x_0=0:\ y_1&=1+0.2(0)^2",
      r"&=1",
      r"x_1=0.2:\ y_2&=1+0.2(0.2)^2",
      r"&=1.008")+
    P(r"\(\boxed{\text{B}}\)")),
 dict(id="d38q5",sec="11J",kind="mc",tech="TF",q=r"A slope field has every segment along the line \(y=x\) horizontal. The differential equation could be",
  opts=[r"\(\dfrac{dy}{dx}=x+y\)",r"\(\dfrac{dy}{dx}=xy\)",r"\(\dfrac{dy}{dx}=y-x\)",r"\(\dfrac{dy}{dx}=\dfrac yx\)",r"\(\dfrac{dy}{dx}=x^2\)"],chk=[("(y-x).subs(y,x)","0")],
  s=P(r"Horizontal segments mean \(\dfrac{dy}{dx}=0\). Substitute \(y=x\) into each option.")+
    A(r"\text{A: }x+x&=2x",
      r"\text{B: }x\times x&=x^2",
      r"\text{C: }x-x&=0&&\text{zero for every $x$}",
      r"\text{D: }\frac xx&=1",
      r"\text{E: }x^2&=x^2")+
    P(r"\(\boxed{\text{C}}\)")),
 dict(id="d38q6",sec="11G",kind="mc",tech="TF",q=r"A 50 L tank of brine loses solution at 2 L/min and gains pure water at 2 L/min. If \(Q\) is the salt in grams, then \(\dfrac{dQ}{dt}\) is",
  opts=[r"\(-\dfrac{Q}{25}\)",r"\(-\dfrac{Q}{50}\)",r"\(2-\dfrac{Q}{25}\)",r"\(-2Q\)",r"\(-\dfrac{Q}{100}\)"],chk=[("-(w/50)*2","-w/25")],
  s=A(r"\text{rate in}&=0&&\text{pure water}")+
    P(r"The volume stays at \(50\) L.")+
    A(r"\text{rate out}&=\frac Q{50}\times2&&\text{concentration $\times$ flow rate}",
      r"&=\frac Q{25}",
      r"\frac{dQ}{dt}&=0-\frac Q{25}",
      r"&=-\frac Q{25}")+
    P(r"\(\boxed{\text{A}}\)")),
 dict(id="d38q7",sec="11F",kind="ext",tech="TF",min=15,q=r"Consider \(\dfrac{dy}{dx}=\dfrac{2x}{\cos y}\), \(y(0)=0\), for \(-\frac\pi2\lt y\lt\frac\pi2\).",
  parts=[r"Separate the variables and find \(y\) in terms of \(x\).", r"State the largest interval containing \(x=0\) on which the solution is defined.", r"Find \(\dfrac{dy}{dx}\) at \(x=\frac12\) using the original equation, and check it by differentiating your answer to (a)."],
  chk=[("simplify(diff(asin(m**2),m)-2*m/sqrt(1-m**4))","0"),("(2*Rational(1,2)/cos(asin(Rational(1,4))))","4/sqrt(15)")],
  s=P(r"<b>a.</b>")+
    A(r"\cos y\,\frac{dy}{dx}&=2x&&\text{separate the variables}",
      r"\int\cos y\,dy&=\int2x\,dx",
      r"\sin y&=x^2+c",
      r"0&=0+c&&\text{$y(0)=0$}",
      r"c&=0",
      r"\sin y&=x^2",
      r"&\boxed{y=\sin^{-1}(x^2)}")+
    P(r"<b>b.</b>")+
    P(r"\(y\) must stay strictly between \(-\frac\pi2\) and \(\frac\pi2\), so \(\sin y=x^2\) must be less than \(1\).")+
    A(r"x^2&\lt1",
      r"&\boxed{-1\lt x\lt1}")+
    P(r"<b>c.</b>")+
    A(r"\text{At }x=\tfrac12:\ \sin y&=\tfrac14",
      r"\cos y&=\sqrt{1-\tfrac1{16}}&&\text{$\cos y\gt0$}",
      r"&=\tfrac{\sqrt{15}}4",
      r"\frac{dy}{dx}&=\frac{2\times\frac12}{\frac{\sqrt{15}}4}",
      r"&=\boxed{\tfrac{4}{\sqrt{15}}}")+
    P(r"Check by differentiating part a.")+
    A(r"\frac{d}{dx}\sin^{-1}(x^2)&=\frac{2x}{\sqrt{1-x^4}}&&\text{chain rule}",
      r"\text{At }x=\tfrac12:\ \frac1{\sqrt{1-\frac1{16}}}&=\tfrac4{\sqrt{15}}&&\text{agrees}")),
 dict(id="d38q8",sec="11G",kind="ext",tech="CAS",min=20,q=r"A 200 L tank initially holds 20 g of salt dissolved in water. Brine containing 0.5 g/L flows in at 4 L/min, and the well-mixed solution flows out at 4 L/min.",
  parts=[r"Show that \(\dfrac{dQ}{dt}=2-\dfrac{Q}{50}\).", r"Solve to find \(Q\) in terms of \(t\).", r"Find when the tank holds 80 g of salt, correct to one decimal place.", r"Now suppose the outflow is only 2 L/min (so the volume grows). Write the new differential equation. Don't solve it."],
  chk=[("simplify(diff(100-80*exp(-t/50),t)-(2-(100-80*exp(-t/50))/50))","0"),("(50*log(4)).evalf()","69.3")],
  s=P(r"<b>a.</b>")+
    A(r"\text{rate in}&=0.5\times4",
      r"&=2\text{ g/min}",
      r"\text{rate out}&=\frac Q{200}\times4&&\text{concentration $\times$ flow rate}",
      r"&=\frac Q{50}\text{ g/min}",
      r"\frac{dQ}{dt}&=2-\frac Q{50}&&\text{rate in minus rate out}")+
    P(r"as required.")+
    P(r"<b>b.</b>")+
    A(r"\frac{dQ}{dt}&=\frac{100-Q}{50}",
      r"\int\frac1{100-Q}\,dQ&=\int\frac1{50}\,dt&&\text{separate the variables}",
      r"-\ln|100-Q|&=\frac t{50}+c",
      r"100-Q&=Ae^{-t/50}",
      r"100-20&=A&&\text{$Q(0)=20$}",
      r"A&=80",
      r"&\boxed{Q=100-80e^{-t/50}}")+
    P(r"<b>c.</b>")+
    A(r"100-80e^{-t/50}&=80",
      r"80e^{-t/50}&=20",
      r"e^{-t/50}&=\tfrac14",
      r"\frac t{50}&=\ln4",
      r"t&=50\ln4",
      r"&\approx\boxed{69.3\text{ min}}")+
    P(r"<b>d.</b>")+
    P(r"Each minute \(4\) L flows in and \(2\) L flows out, so the volume grows by \(2\) L/min.")+
    A(r"V&=200+2t",
      r"\text{rate out}&=\frac Q{200+2t}\times2",
      r"&\boxed{\frac{dQ}{dt}=2-\frac{2Q}{200+2t}}")),
 dict(id="d38q9",sec="11H",kind="worded",tech="CAS",q=r"Given \(\dfrac{dy}{dx}=\dfrac{1}{\ln x}\), \(x\gt1\), and \(y(2)=0\), find \(y(5)\) correct to three decimal places.",
  chk=[("Integral(1/log(x),(x,2,5)).evalf()","2.589")],
  s=P(r"\(\dfrac1{\ln x}\) has no antiderivative in terms of standard functions, so use a definite integral.")+
    A(r"y(5)&=y(2)+\int_2^5\frac{1}{\ln t}\,dt",
      r"&=0+\int_2^5\frac1{\ln t}\,dt",
      r"&\approx\boxed{2.589}&&\text{CAS}")+
    CAS("∫(1/ln(t),t,2,5)")),
])
