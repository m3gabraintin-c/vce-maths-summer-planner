# Specialist 3&4 lessons 16-21: complex numbers, then revision of Chapters 1-6.
# Same conventions as ch01_03.py. In chk, I is the imaginary unit and w is an unrestricted (complex) symbol.
from ch01_03 import A, P, CAS

W = {}
cis = lambda t: r"\operatorname{cis}\left(" + t + r"\right)"

# ---------------- Lesson 16: Complex arithmetic, modulus, conjugate, polar form ----------------
W[16] = dict(
summary=r"""
<ul>
<li><b>Arithmetic</b> (6A): \(i^2=-1\). Add and multiply like binomials, replacing \(i^2\) by \(-1\). Powers of \(i\) repeat every four: \(i,-1,-i,1\). Two complex numbers are equal exactly when their real parts and imaginary parts are equal.</li>
<li><b>Modulus and conjugate</b> (6B): for \(z=a+bi\), \(\bar z=a-bi\), \(|z|=\sqrt{a^2+b^2}\) and \(z\bar z=|z|^2\). Divide by multiplying top and bottom by the conjugate of the bottom. \(\overline{z+w}=\bar z+\bar w\), \(\overline{zw}=\bar z\,\bar w\), \(|zw|=|z||w|\).</li>
<li><b>Polar form</b> (6C): \(z=r\operatorname{cis}\theta=r(\cos\theta+i\sin\theta)\) with \(r=|z|\). The principal argument \(\operatorname{Arg}z\) lies in \((-\pi,\pi]\). Find the basic angle from \(\tan^{-1}\left|\frac ba\right|\), then place it by quadrant.</li>
</ul>""",
examples=[
 dict(q=r"Write \(\dfrac{2+i}{1-i}\) in the form \(a+bi\).",
      s=A(r"\frac{2+i}{1-i}\times\frac{1+i}{1+i}&=\frac{2+2i+i+i^2}{1-i^2}",r"&=\frac{1+3i}{2}=\boxed{\tfrac12+\tfrac32i}")),
 dict(q=r"Write \(z=-\sqrt3-i\) in polar form.",
      s=A(r"r&=\sqrt{3+1}=2",r"\text{basic angle}&=\tan^{-1}\tfrac{1}{\sqrt3}=\tfrac\pi6,\ \text{third quadrant}",r"\operatorname{Arg}z&=-\pi+\tfrac\pi6=-\tfrac{5\pi}6",r"z&=\boxed{2\operatorname{cis}\left(-\tfrac{5\pi}{6}\right)}")),
],
qs=[
 dict(id="d16q1",sec="6A",kind="drill",tech="TF",q=r"Let \(z=3-2i\) and \(w=1+4i\).",
  parts=[r"Find \(z+2w\).", r"Find \(zw\).", r"Find \(\operatorname{Im}(z^2)\)."],
  chk=[("(3-2*I)+2*(1+4*I)","5+6*I"),("expand((3-2*I)*(1+4*I))","11+10*I"),("im(expand((3-2*I)**2))","-12")],
  s=P(r"<b>a.</b>")+
    A(r"3-2i+2+8i&=\boxed{5+6i}")+
    P(r"<b>b.</b>")+
    A(r"(3-2i)(1+4i)&=3+12i-2i-8i^2",
      r"&=\boxed{11+10i}")+
    P(r"<b>c.</b>")+
    A(r"z^2&=9-12i+4i^2",
      r"&=5-12i",
      r"\operatorname{Im}(z^2)&=\boxed{-12}")),
 dict(id="d16q2",sec="6A",kind="worded",tech="TF",q=r"Find real numbers \(x\) and \(y\) such that \((x+yi)(2-i)=7+4i\).",
  chk=[("expand((7+4*I)*(2+I)/5)","2+3*I")],
  s=A(r"2x-xi+2yi-yi^2&=7+4i&&\text{expand}",
      r"(2x+y)+(2y-x)i&=7+4i&&\text{$i^2=-1$}",
      r"2x+y&=7&&\text{real parts}",
      r"-x+2y&=4&&\text{imaginary parts}")+
    P(r"From the second equation, \(x=2y-4\). Substitute into the first.")+
    A(r"2(2y-4)+y&=7",
      r"5y&=15",
      r"y&=3",
      r"x&=2",
      r"&\boxed{x=2,\ y=3}")),
 dict(id="d16q3",sec="6A",kind="worded",tech="TF",q=r"Powers of \(i\).",
  parts=[r"Simplify \(i^{2027}\).", r"Simplify \(i+i^2+i^3+\dots+i^{10}\)."],
  chk=[("I**2027","-I"),("sum(I**j for j in range(1,11))","-1+I")],
  s=P(r"<b>a.</b>")+
    P(r"Powers of \(i\) repeat every four, so divide the power by \(4\).")+
    A(r"2027&=4\times506+3",
      r"i^{2027}&=(i^4)^{506}\times i^3",
      r"&=1\times(-i)",
      r"&=\boxed{-i}")+
    P(r"<b>b.</b>")+
    A(r"i+i^2+i^3+i^4&=i-1-i+1",
      r"&=0&&\text{every block of four adds to zero}")+
    P(r"The first eight terms add to zero, leaving two.")+
    A(r"\text{sum}&=i^9+i^{10}",
      r"&=i-1",
      r"&=\boxed{-1+i}")),
 dict(id="d16q4",sec="6B",kind="drill",tech="TF",q=r"Let \(z=4-3i\).",
  parts=[r"Find \(|z|\).", r"Find \(\bar z\) and \(z\bar z\).", r"Write \(\dfrac1z\) in the form \(a+bi\)."],
  chk=[("Abs(4-3*I)","5"),("expand((4-3*I)*(4+3*I))","25"),("simplify(1/(4-3*I))","Rational(4,25)+Rational(3,25)*I")],
  s=P(r"<b>a.</b>")+
    A(r"|z|&=\sqrt{4^2+(-3)^2}",
      r"&=\boxed{5}")+
    P(r"<b>b.</b>")+
    A(r"\bar z&=4+3i&&\text{change the sign of the imaginary part}",
      r"z\bar z&=(4-3i)(4+3i)",
      r"&=16+9",
      r"&=\boxed{25}")+
    P(r"<b>c.</b>")+
    A(r"\frac1z&=\frac{1}{4-3i}\times\frac{4+3i}{4+3i}&&\text{multiply by the conjugate}",
      r"&=\frac{4+3i}{25}",
      r"&=\boxed{\tfrac{4}{25}+\tfrac{3}{25}i}")),
 dict(id="d16q5",sec="6B",kind="worded",tech="TF",q=r"Write \(\dfrac{3+i}{1-2i}\) in the form \(a+bi\), and find its modulus.",
  chk=[("simplify((3+I)/(1-2*I))","Rational(1,5)+Rational(7,5)*I"),("Abs((3+I)/(1-2*I))","sqrt(2)")],
  s=A(r"\frac{(3+i)(1+2i)}{(1-2i)(1+2i)}&=\frac{3+6i+i+2i^2}{5}",
      r"&=\frac{1+7i}{5}",
      r"\left|\frac{3+i}{1-2i}\right|&=\frac{|3+i|}{|1-2i|}",
      r"&=\frac{\sqrt{10}}{\sqrt5}",
      r"&=\sqrt2",
      r"&\boxed{\tfrac15+\tfrac75i,\ \ \sqrt2}")),
 dict(id="d16q6",sec="6B",kind="proof",tech="TF",q=r"Let \(z=a+bi\) and \(w=c+di\). Prove that \(z\bar z=|z|^2\) and \(\overline{zw}=\bar z\,\bar w\).",
  chk=[("expand((a+b*I)*(a-b*I))","a**2+b**2"),("expand(conjugate((a+b*I)*(c+k*I))-(a-b*I)*(c-k*I))","0")],
  s=A(r"z\bar z&=(a+bi)(a-bi)",
      r"&=a^2-b^2i^2",
      r"&=a^2+b^2",
      r"&=|z|^2",
      r"zw&=(ac-bd)+(ad+bc)i",
      r"\overline{zw}&=(ac-bd)-(ad+bc)i",
      r"\bar z\,\bar w&=(a-bi)(c-di)",
      r"&=(ac-bd)-(ad+bc)i")+
    P(r"The two are equal. \(\blacksquare\)")),
 dict(id="d16q7",sec="6C",kind="drill",tech="TF",q=r"Write each in polar form using the principal argument.",
  parts=[r"\(-1+\sqrt3i\)", r"\(-2-2i\)"],
  chk=[("Abs(-1+sqrt(3)*I)","2"),("arg(-1+sqrt(3)*I)","2*pi/3"),("Abs(-2-2*I)","2*sqrt(2)"),("arg(-2-2*I)","-3*pi/4")],
  s=P(r"<b>a.</b>")+
    A(r"r&=\sqrt{(-1)^2+(\sqrt3)^2}",
      r"&=2")+
    P(r"The point is in the second quadrant, with basic angle \(\tan^{-1}\sqrt3=\frac\pi3\).")+
    A(r"\theta&=\pi-\tfrac\pi3",
      r"&=\tfrac{2\pi}3",
      r"&\boxed{2\operatorname{cis}\tfrac{2\pi}{3}}")+
    P(r"<b>b.</b>")+
    A(r"r&=\sqrt{(-2)^2+(-2)^2}",
      r"&=2\sqrt2")+
    P(r"The point is in the third quadrant, with basic angle \(\tan^{-1}1=\frac\pi4\).")+
    A(r"\theta&=-\left(\pi-\tfrac\pi4\right)",
      r"&=-\tfrac{3\pi}4")+
    P(r"\(\boxed{2\sqrt2\operatorname{cis}\left(-\tfrac{3\pi}{4}\right)}\)")),
 dict(id="d16q8",sec="6C",kind="worded",tech="TF",q=r"Write \(4\operatorname{cis}\left(-\dfrac\pi6\right)\) and \(\sqrt2\operatorname{cis}\dfrac{3\pi}{4}\) in Cartesian form.",
  chk=[("expand(4*(cos(-pi/6)+I*sin(-pi/6)))","2*sqrt(3)-2*I"),("expand(sqrt(2)*(cos(3*pi/4)+I*sin(3*pi/4)))","-1+I")],
  s=P(r"Use \(r\operatorname{cis}\theta=r\cos\theta+r\sin\theta\,i\).")+
    A(r"4\operatorname{cis}\left(-\tfrac\pi6\right)&=4\left(\tfrac{\sqrt3}{2}-\tfrac12i\right)",
      r"&=2\sqrt3-2i",
      r"\sqrt2\operatorname{cis}\tfrac{3\pi}4&=\sqrt2\left(-\tfrac{\sqrt2}{2}+\tfrac{\sqrt2}{2}i\right)",
      r"&=-1+i",
      r"&\boxed{2\sqrt3-2i;\ \ -1+i}")),
 dict(id="d16q9",sec="6C",kind="drill",tech="TF",q=r"State the principal argument of each.",
  parts=[r"\(-3\)", r"\(-i\)", r"\(\sqrt3-3i\)"],
  chk=[("arg(-3)","pi"),("arg(-I)","-pi/2"),("arg(sqrt(3)-3*I)","-pi/3")],
  s=P(r"<b>a.</b>")+
    P(r"\(-3\) is on the negative real axis.")+
    A(r"&\boxed{\pi}")+
    P(r"<b>b.</b>")+
    P(r"\(-i\) is on the negative imaginary axis.")+
    A(r"&\boxed{-\tfrac\pi2}")+
    P(r"<b>c.</b>")+
    P(r"\(\sqrt3-3i\) is in the fourth quadrant.")+
    A(r"\text{basic angle}&=\tan^{-1}\frac3{\sqrt3}",
      r"&=\tan^{-1}\sqrt3",
      r"&=\tfrac\pi3",
      r"\operatorname{Arg}(\sqrt3-3i)&=\boxed{-\tfrac\pi3}&&\text{below the real axis}")),
])

# ---------------- Lesson 17: Polar operations, quadratics and polynomials over C ----------------
W[17] = dict(
summary=r"""
<ul>
<li><b>Polar operations</b> (6D): multiply moduli and add arguments; divide moduli and subtract arguments. De Moivre: \((r\operatorname{cis}\theta)^n=r^n\operatorname{cis}(n\theta)\). Bring the argument back into \((-\pi,\pi]\) by adding or subtracting \(2\pi\).</li>
<li><b>Quadratics</b> (6E): with \(\Delta\lt0\), \(z=\dfrac{-b\pm i\sqrt{-\Delta}}{2a}\). Completing the square works too: \(z^2+4z+13=(z+2)^2+9=(z+2-3i)(z+2+3i)\). Square roots of \(a+bi\): solve \((x+yi)^2=a+bi\) by equating parts.</li>
<li><b>Polynomials</b> (6F): with real coefficients, non-real roots come in conjugate pairs, and \((z-\alpha)(z-\bar\alpha)=z^2-2\operatorname{Re}(\alpha)z+|\alpha|^2\) is a real quadratic factor. Use the factor theorem to find a real root, then divide. A degree-\(n\) polynomial has \(n\) roots over \(\mathbb C\), counting repeats.</li>
</ul>""",
examples=[
 dict(q=r"Simplify \(\dfrac{6\operatorname{cis}\frac{3\pi}{4}}{2\operatorname{cis}\left(-\frac{\pi}{2}\right)}\).",
      s=A(r"&=3\operatorname{cis}\left(\tfrac{3\pi}4+\tfrac\pi2\right)=3\operatorname{cis}\tfrac{5\pi}{4}",r"&=\boxed{3\operatorname{cis}\left(-\tfrac{3\pi}{4}\right)}&&\text{subtract }2\pi")),
 dict(q=r"Given that \(z=1\) is a root, solve \(z^3-z^2+4z-4=0\).",
      s=A(r"z^3-z^2+4z-4&=z^2(z-1)+4(z-1)=(z-1)(z^2+4)",r"&\boxed{z=1,\ \pm2i}")),
],
qs=[
 dict(id="d17q1",sec="6D",kind="drill",tech="TF",q=r"Let \(z=2\operatorname{cis}\dfrac\pi3\) and \(w=3\operatorname{cis}\dfrac\pi4\). Write each in polar form with the principal argument.",
  parts=[r"\(zw\)", r"\(\dfrac zw\)", r"\(z^4\)"],
  chk=[("simplify(2*exp(I*pi/3)*3*exp(I*pi/4)-6*exp(7*I*pi/12))","0"),("simplify(2*exp(I*pi/3)/(3*exp(I*pi/4))-Rational(2,3)*exp(I*pi/12))","0"),("simplify((2*exp(I*pi/3))**4-16*exp(-2*I*pi/3))","0")],
  s=P(r"<b>a.</b>")+
    A(r"zw&=2\times3\operatorname{cis}\left(\tfrac\pi3+\tfrac\pi4\right)&&\text{multiply moduli, add arguments}",
      r"&=\boxed{6\operatorname{cis}\tfrac{7\pi}{12}}")+
    P(r"<b>b.</b>")+
    A(r"\frac zw&=\tfrac23\operatorname{cis}\left(\tfrac\pi3-\tfrac\pi4\right)&&\text{divide moduli, subtract arguments}",
      r"&=\boxed{\tfrac23\operatorname{cis}\tfrac{\pi}{12}}")+
    P(r"<b>c.</b>")+
    A(r"z^4&=2^4\operatorname{cis}\left(4\times\tfrac\pi3\right)&&\text{De Moivre's theorem}",
      r"&=16\operatorname{cis}\tfrac{4\pi}3",
      r"&=16\operatorname{cis}\left(\tfrac{4\pi}3-2\pi\right)&&\text{principal argument}",
      r"&=\boxed{16\operatorname{cis}\left(-\tfrac{2\pi}{3}\right)}")),
 dict(id="d17q2",sec="6D",kind="worded",tech="TF",q=r"Use polar form to evaluate \((1+i)^8\) and \((\sqrt3+i)^6\).",
  chk=[("expand((1+I)**8)","16"),("expand((sqrt(3)+I)**6)","-64")],
  s=A(r"1+i&=\sqrt2\operatorname{cis}\tfrac\pi4",
      r"(1+i)^8&=(\sqrt2)^8\operatorname{cis}\left(8\times\tfrac\pi4\right)&&\text{De Moivre's theorem}",
      r"&=16\operatorname{cis}2\pi",
      r"&=16",
      r"\sqrt3+i&=2\operatorname{cis}\tfrac\pi6",
      r"(\sqrt3+i)^6&=2^6\operatorname{cis}\left(6\times\tfrac\pi6\right)",
      r"&=64\operatorname{cis}\pi",
      r"&=-64",
      r"&\boxed{16;\ \ -64}")),
 dict(id="d17q3",sec="6D",kind="worded",tech="TF",q=r"Find the smallest positive integer \(n\) for which \((1-\sqrt3i)^n\) is real and positive, and give its value.",
  chk=[("expand((1-sqrt(3)*I)**6)","64"),("[im(expand((1-sqrt(3)*I)**j)) for j in (1,2,3)]","[-sqrt(3),-2*sqrt(3),0]"),("expand((1-sqrt(3)*I)**3)","-8")],
  s=A(r"1-\sqrt3i&=2\operatorname{cis}\left(-\tfrac\pi3\right)",
      r"(1-\sqrt3i)^n&=2^n\operatorname{cis}\left(-\tfrac{n\pi}3\right)&&\text{De Moivre's theorem}")+
    P(r"The result is real and positive when the argument is a multiple of \(2\pi\).")+
    A(r"\tfrac{n\pi}3&=2\pi k,\quad k\in\mathbb Z",
      r"n&=6k")+
    P(r"The smallest positive value is \(n=6\).")+
    A(r"(1-\sqrt3i)^6&=2^6",
      r"&=64",
      r"&\boxed{n=6,\ (1-\sqrt3i)^6=64}")),
 dict(id="d17q4",sec="6E",kind="drill",tech="TF",q=r"Solve over \(\mathbb C\).",
  parts=[r"\(z^2+4z+13=0\)", r"\(2z^2-2z+5=0\)"],
  chk=[("solve(w**2+4*w+13,w)","[-2-3*I,-2+3*I]"),("solve(2*w**2-2*w+5,w)","[Rational(1,2)-3*I/2,Rational(1,2)+3*I/2]")],
  s=P(r"<b>a.</b>")+
    A(r"z^2+4z+4+9&=0&&\text{complete the square}",
      r"(z+2)^2&=-9",
      r"z+2&=\pm3i",
      r"z&=\boxed{-2\pm3i}")+
    P(r"<b>b.</b>")+
    A(r"z&=\frac{2\pm\sqrt{(-2)^2-4(2)(5)}}{2(2)}&&\text{quadratic formula}",
      r"&=\frac{2\pm\sqrt{-36}}{4}",
      r"&=\frac{2\pm6i}{4}",
      r"&=\boxed{\tfrac12\pm\tfrac32i}")),
 dict(id="d17q5",sec="6E",kind="worded",tech="TF",q=r"Find the square roots of \(3-4i\).",
  chk=[("expand((2-I)**2)","3-4*I")],
  s=P(r"Let \(x+yi\) be a square root, with \(x,y\in\mathbb R\).")+
    A(r"(x+yi)^2&=3-4i",
      r"x^2-y^2+2xyi&=3-4i",
      r"x^2-y^2&=3&&\text{real parts}",
      r"2xy&=-4&&\text{imaginary parts}",
      r"y&=-\frac2x",
      r"x^2-\frac4{x^2}&=3&&\text{substitute}",
      r"x^4-3x^2-4&=0",
      r"(x^2-4)(x^2+1)&=0",
      r"x^2&=4&&\text{$x$ is real}",
      r"x&=\pm2")+
    P(r"When \(x=2\), \(y=-1\). When \(x=-2\), \(y=1\).")+
    A(r"&\boxed{\pm(2-i)}")),
 dict(id="d17q6",sec="6E",kind="worded",tech="TF",q=r"Solve \(z^2+2iz+3=0\) and write the left side as a product of linear factors.",
  chk=[("solve(w**2+2*I*w+3,w)","[-3*I,I]"),("expand((w-I)*(w+3*I))","w**2+2*I*w+3")],
  s=A(r"z&=\frac{-2i\pm\sqrt{(2i)^2-12}}{2}",
      r"&=\frac{-2i\pm\sqrt{-16}}{2}",
      r"&=\frac{-2i\pm4i}{2}",
      r"z&=i\ \text{or}\ -3i",
      r"&\boxed{z^2+2iz+3=(z-i)(z+3i)}")+
    P(r"The coefficients aren't all real, so the roots needn't be conjugates.")),
 dict(id="d17q7",sec="6F",kind="worded",tech="TF",q=r"Solve \(z^3-3z^2+7z-5=0\) over \(\mathbb C\).",
  chk=[("1-3+7-5","0"),("solve(w**3-3*w**2+7*w-5,w)","[1,1-2*I,1+2*I]")],
  s=P(r"Look for an integer root first.")+
    A(r"P(1)&=1-3+7-5",
      r"&=0")+
    P(r"So \(z-1\) is a factor. Divide to find the quadratic.")+
    A(r"P(z)&=(z-1)(z^2-2z+5)",
      r"z^2-2z+5&=0",
      r"(z-1)^2&=-4&&\text{complete the square}",
      r"z-1&=\pm2i",
      r"z&=1\pm2i",
      r"&\boxed{z=1,\ 1\pm2i}")),
 dict(id="d17q8",sec="6F",kind="worded",tech="TF",q=r"The polynomial \(P(z)=z^3+az^2+bz+10\), with \(a,b\in\mathbb R\), has \(z=2-i\) as a root. Find \(a\), \(b\) and the other roots.",
  chk=[("expand((w**2-4*w+5)*(w+2))","w**3-2*w**2-3*w+10")],
  s=P(r"The coefficients are real, so the conjugate \(2+i\) is also a root (conjugate root theorem).")+
    A(r"(z-(2-i))(z-(2+i))&=(z-2)^2-i^2",
      r"&=z^2-4z+5&&\text{a quadratic factor}",
      r"P(z)&=(z^2-4z+5)(z+c)",
      r"5c&=10&&\text{constant terms}",
      r"c&=2",
      r"P(z)&=(z^2-4z+5)(z+2)",
      r"&=z^3-2z^2-3z+10&&\text{expand}")+
    P(r"Compare with \(z^3+az^2+bz+10\).")+
    P(r"\(\boxed{a=-2,\ b=-3;\ \text{roots }2\pm i,\ -2}\)")),
 dict(id="d17q9",sec="6F",kind="worded",tech="TF",q=r"Factorise \(z^4+4\) into real quadratic factors, and hence solve \(z^4+4=0\).",
  chk=[("expand((w**2+2*w+2)*(w**2-2*w+2))","w**4+4"),("solve(w**4+4,w)","[-1-I,-1+I,1-I,1+I]")],
  s=A(r"z^4+4&=z^4+4z^2+4-4z^2&&\text{add and subtract $4z^2$}",
      r"&=(z^2+2)^2-(2z)^2",
      r"&=(z^2+2z+2)(z^2-2z+2)&&\text{difference of squares}")+
    P(r"Solve each quadratic by completing the square.")+
    A(r"z^2+2z+2&=0",
      r"(z+1)^2&=-1",
      r"z&=-1\pm i",
      r"z^2-2z+2&=0",
      r"(z-1)^2&=-1",
      r"z&=1\pm i",
      r"&\boxed{z=\pm1\pm i}")),
])

# ---------------- Lesson 18: De Moivre, roots, subsets of the plane ----------------
W[18] = dict(
summary=r"""
<ul>
<li><b>Roots</b> (6G): to solve \(z^n=r\operatorname{cis}\theta\), write \(z=\rho\operatorname{cis}\phi\). Then \(\rho=r^{1/n}\) and \(\phi=\dfrac{\theta+2k\pi}{n}\), \(k\in\mathbb Z\). Pick the \(n\) values of \(k\) that put \(\phi\) in \((-\pi,\pi]\). The roots sit evenly spaced on a circle, \(\frac{2\pi}{n}\) apart, and add to zero for \(n\ge2\).</li>
<li><b>Identities</b>: expand \((\cos\theta+i\sin\theta)^n\) by the binomial theorem and compare with \(\cos n\theta+i\sin n\theta\).</li>
<li><b>Subsets</b> (6H): \(|z-a|=r\) is a circle centre \(a\), radius \(r\); \(|z-a|=|z-b|\) is the perpendicular bisector of \(a\) and \(b\); \(\operatorname{Arg}(z-a)=\theta\) is a ray from \(a\) (with \(a\) left out); \(\operatorname{Re}\) and \(\operatorname{Im}\) conditions give lines. Use \(z=x+yi\) to turn a condition into a Cartesian equation.</li>
</ul>""",
examples=[
 dict(q=r"Solve \(z^3=-8\).",
      s=A(r"-8&=8\operatorname{cis}\pi",r"z&=2\operatorname{cis}\tfrac{\pi+2k\pi}{3},\quad k=-1,0,1",r"&=2\operatorname{cis}\left(-\tfrac\pi3\right),\ 2\operatorname{cis}\tfrac\pi3,\ 2\operatorname{cis}\pi",r"&\boxed{z=1\pm\sqrt3i,\ -2}")),
 dict(q=r"Find the Cartesian equation of \(\{z:|z-1|=|z+i|\}\).",
      s=A(r"(x-1)^2+y^2&=x^2+(y+1)^2",r"-2x+1&=2y+1",r"&\boxed{y=-x}")),
],
qs=[
 dict(id="d18q1",sec="6G",kind="worded",tech="TF",q=r"Find the cube roots of \(8i\) in Cartesian form.",
  chk=[("[expand(v**3) for v in (sqrt(3)+I,-sqrt(3)+I,-2*I)]","[8*I,8*I,8*I]")],
  s=A(r"8i&=8\operatorname{cis}\tfrac\pi2")+
    P(r"Let \(z=r\operatorname{cis}\theta\), so \(z^3=r^3\operatorname{cis}3\theta\).")+
    A(r"r^3&=8",
      r"r&=2",
      r"3\theta&=\tfrac\pi2+2k\pi",
      r"\theta&=\tfrac\pi6+\tfrac{2k\pi}3",
      r"k=0:\ z&=2\operatorname{cis}\tfrac\pi6",
      r"&=\sqrt3+i",
      r"k=1:\ z&=2\operatorname{cis}\tfrac{5\pi}6",
      r"&=-\sqrt3+i",
      r"k=-1:\ z&=2\operatorname{cis}\left(-\tfrac\pi2\right)",
      r"&=-2i",
      r"&\boxed{\sqrt3+i,\ -\sqrt3+i,\ -2i}")),
 dict(id="d18q2",sec="6G",kind="worded",tech="TF",q=r"Solve \(z^4=-16\), giving answers in Cartesian form.",
  chk=[("solve(w**4+16,w)","[-sqrt(2)-sqrt(2)*I,-sqrt(2)+sqrt(2)*I,sqrt(2)-sqrt(2)*I,sqrt(2)+sqrt(2)*I]")],
  s=A(r"-16&=16\operatorname{cis}\pi")+
    P(r"Let \(z=r\operatorname{cis}\theta\), so \(z^4=r^4\operatorname{cis}4\theta\).")+
    A(r"r&=16^{\frac14}",
      r"&=2",
      r"4\theta&=\pi+2k\pi",
      r"\theta&=\tfrac\pi4+\tfrac{k\pi}2")+
    P(r"The four principal arguments are \(\pm\frac\pi4\) and \(\pm\frac{3\pi}4\).")+
    A(r"2\operatorname{cis}\left(\pm\tfrac\pi4\right)&=\sqrt2\pm\sqrt2i",
      r"2\operatorname{cis}\left(\pm\tfrac{3\pi}4\right)&=-\sqrt2\pm\sqrt2i",
      r"&\boxed{z=\pm\sqrt2\pm\sqrt2i}")),
 dict(id="d18q3",sec="6G",kind="worded",tech="TF",q=r"Let \(\omega=\operatorname{cis}\dfrac{2\pi}{5}\).",
  parts=[r"Show that \(\omega^5=1\).", r"Hence show that \(1+\omega+\omega^2+\omega^3+\omega^4=0\)."],
  chk=[("simplify(exp(2*I*pi/5)**5)","1"),("Abs(sum(exp(2*I*pi*j/5) for j in range(5)).evalf())","0.0000")],
  s=P(r"<b>a.</b>")+
    A(r"\omega^5&=\operatorname{cis}\left(5\times\tfrac{2\pi}5\right)&&\text{De Moivre's theorem}",
      r"&=\operatorname{cis}2\pi",
      r"&=1")+
    P(r"as required.")+
    P(r"<b>b.</b>")+
    A(r"\omega^5-1&=0&&\text{part a}",
      r"(\omega-1)(1+\omega+\omega^2+\omega^3+\omega^4)&=0&&\text{factorise}")+
    P(r"\(\omega\ne1\), so the second factor must be zero.")+
    A(r"1+\omega+\omega^2+\omega^3+\omega^4&=0")+
    P(r"as required. \(\blacksquare\)")),
 dict(id="d18q4",sec="6G",kind="proof",tech="TF",q=r"Use De Moivre's theorem to prove that \(\cos3\theta=4\cos^3\theta-3\cos\theta\).",
  chk=[("expand(expand_trig(cos(3*x))-(4*cos(x)**3-3*cos(x)))","0")],
  s=P(r"Let \(c=\cos\theta\) and \(s=\sin\theta\). By De Moivre's theorem,")+
    A(r"\cos3\theta+i\sin3\theta&=(c+is)^3",
      r"&=c^3+3c^2(is)+3c(is)^2+(is)^3&&\text{expand}",
      r"&=(c^3-3cs^2)+i(3c^2s-s^3)&&\text{$i^2=-1$, $i^3=-i$}")+
    P(r"Equate the real parts.")+
    A(r"\cos3\theta&=c^3-3cs^2",
      r"&=c^3-3c(1-c^2)&&\text{$s^2=1-c^2$}",
      r"&=4c^3-3c",
      r"&=4\cos^3\theta-3\cos\theta")+
    P(r"as required. \(\blacksquare\)")),
 dict(id="d18q5",sec="6H",kind="drill",tech="TF",q=r"Describe each subset of the complex plane and give its Cartesian equation.",
  parts=[r"\(|z-2+i|=3\)", r"\(\operatorname{Arg}z=\dfrac\pi4\)", r"\(|z-1|=|z+i|\)"],
  chk=[("expand((x-1)**2+y**2-(x**2+(y+1)**2))","-2*x-2*y")],
  s=P(r"<b>a.</b>")+
    A(r"|z-(2-i)|&=3&&\text{distance from $2-i$ is $3$}",
      r"|(x-2)+(y+1)i|&=3",
      r"&\boxed{(x-2)^2+(y+1)^2=9}")+
    P(r"A circle with centre \((2,-1)\) and radius \(3\).")+
    P(r"<b>b.</b>")+
    P(r"Every point on the ray makes an angle of \(\frac\pi4\) with the positive real axis.")+
    A(r"\frac yx&=\tan\tfrac\pi4,\quad x\gt0",
      r"&\boxed{y=x,\ x\gt0}")+
    P(r"A ray from the origin, with the origin excluded.")+
    P(r"<b>c.</b>")+
    A(r"|(x-1)+yi|&=|x+(y+1)i|&&\text{let $z=x+yi$}",
      r"(x-1)^2+y^2&=x^2+(y+1)^2",
      r"x^2-2x+1+y^2&=x^2+y^2+2y+1",
      r"-2x&=2y",
      r"&\boxed{y=-x}")+
    P(r"The perpendicular bisector of the segment joining \(1\) and \(-i\).")),
 dict(id="d18q6",sec="6H",kind="worded",tech="TF",q=r"Sketch \(S=\{z:|z-3i|\le2\}\) and find the maximum and minimum values of \(|z|\) for \(z\in S\).",
  chk=[("3+2","5"),("3-2","1")],
  s=P(r"\(S\) is the closed disc with centre \(3i\) and radius \(2\). The origin is outside it, \(3\) units from the centre, along the imaginary axis.")+
    A(r"\max|z|&=3+2=5\ \text{at }z=5i",
      r"\min|z|&=3-2=1\ \text{at }z=i",
      r"&\boxed{\max5,\ \min1}")),
 dict(id="d18q7",sec="6H",kind="worded",tech="TF",q=r"Show that \(\{z:|z|^2=2\operatorname{Re}(z)\}\) is a circle, and give its centre and radius.",
  chk=[("expand((x-1)**2+y**2-1-(x**2+y**2-2*x))","0")],
  s=P(r"Let \(z=x+yi\).")+
    A(r"x^2+y^2&=2x",
      r"x^2-2x+1+y^2&=1&&\text{complete the square}",
      r"(x-1)^2+y^2&=1")+
    P(r"This is the equation of a circle, as required.")+
    P(r"\(\boxed{\text{circle centre }1,\ \text{radius }1}\)")),
 dict(id="d18q8",sec="6H",kind="worded",tech="TF",q=r"Find the point of intersection of the ray \(\operatorname{Arg}(z-1)=\dfrac\pi3\) and the circle \(|z|=\sqrt7\).",
  chk=[("solve(k**2+k-6,k)","[2]"),("Abs(2+sqrt(3)*I)","sqrt(7)")],
  s=P(r"Points on the ray start at \(1\) and go in the direction \(\operatorname{cis}\frac\pi3\).")+
    A(r"z&=1+t\operatorname{cis}\tfrac\pi3,\quad t\gt0",
      r"&=\left(1+\tfrac t2\right)+\tfrac{\sqrt3t}{2}i",
      r"|z|^2&=\left(1+\tfrac t2\right)^2+\left(\tfrac{\sqrt3t}2\right)^2",
      r"&=1+t+\tfrac{t^2}4+\tfrac{3t^2}4",
      r"&=1+t+t^2")+
    P(r"On the circle, \(|z|^2=7\).")+
    A(r"1+t+t^2&=7",
      r"t^2+t-6&=0",
      r"(t+3)(t-2)&=0",
      r"t&=2&&\text{$t\gt0$}",
      r"z&=\left(1+1\right)+\sqrt3i",
      r"&\boxed{z=2+\sqrt3i}")),
])

# ---------------- Lesson 19: Chapter 6 review ----------------
W[19] = dict(
summary=r"""<p>Checklist: arithmetic and division in Cartesian form; modulus, conjugate and principal argument; multiplying and powers in polar form; quadratics and polynomials over \(\mathbb C\) with conjugate pairs; \(n\)th roots; circles, lines and rays in the complex plane. Technology-free.</p>""",
examples=[],
qs=[
 dict(id="d19q1",sec="6A",kind="mc",tech="TF",q=r"\((2-i)(3+2i)\) is equal to",
  opts=[r"\(6-2i\)",r"\(4+i\)",r"\(8+i\)",r"\(8-i\)",r"\(6+i\)"],chk=[("expand((2-I)*(3+2*I))","8+I")],
  s=A(r"(2-i)(3+2i)&=6+4i-3i-2i^2&&\text{expand}",
      r"&=6+i+2&&\text{$i^2=-1$}",
      r"&=8+i")+
    P(r"\(\boxed{\text{C}}\)")),
 dict(id="d19q2",sec="6C",kind="mc",tech="TF",q=r"\(\operatorname{Arg}(-1-\sqrt3i)\) is",
  opts=[r"\(\frac{\pi}{3}\)",r"\(\frac{4\pi}{3}\)",r"\(-\frac{\pi}{3}\)",r"\(-\frac{2\pi}{3}\)",r"\(-\frac{\pi}{6}\)"],chk=[("arg(-1-sqrt(3)*I)","-2*pi/3")],
  s=P(r"The point \(-1-\sqrt3i\) is in the third quadrant.")+
    A(r"\text{basic angle}&=\tan^{-1}\sqrt3",
      r"&=\frac\pi3",
      r"\operatorname{Arg}(-1-\sqrt3i)&=-\left(\pi-\frac\pi3\right)",
      r"&=-\frac{2\pi}3")+
    P(r"(B gives the same direction, but it isn't in \((-\pi,\pi]\), so it isn't the principal value.)")+
    P(r"\(\boxed{\text{D}}\)")),
 dict(id="d19q3",sec="6B",kind="mc",tech="TF",q=r"\(\dfrac{1}{1+i}\) is equal to",
  opts=[r"\(1-i\)",r"\(\frac12-\frac12i\)",r"\(\frac12+\frac12i\)",r"\(-\frac12+\frac12i\)",r"\(\frac{1}{\sqrt2}\)"],chk=[("simplify(1/(1+I))","Rational(1,2)-I/2")],
  s=A(r"\frac1{1+i}&=\frac{1}{1+i}\times\frac{1-i}{1-i}&&\text{multiply by the conjugate}",
      r"&=\frac{1-i}{2}",
      r"&=\frac12-\frac12i")+
    P(r"\(\boxed{\text{B}}\)")),
 dict(id="d19q4",sec="6F",kind="mc",tech="TF",q=r"If \(1+2i\) is a root of \(z^2+bz+c=0\) with \(b,c\in\mathbb R\), then",
  opts=[r"\(b=2,\ c=5\)",r"\(b=-2,\ c=5\)",r"\(b=-2,\ c=-3\)",r"\(b=2,\ c=-3\)",r"\(b=-1,\ c=2\)"],chk=[("expand((w-1-2*I)*(w-1+2*I))","w**2-2*w+5")],
  s=P(r"The coefficients are real, so \(1-2i\) is also a root.")+
    A(r"-b&=(1+2i)+(1-2i)&&\text{sum of the roots}",
      r"b&=-2",
      r"c&=(1+2i)(1-2i)&&\text{product of the roots}",
      r"&=1+4",
      r"&=5")+
    P(r"\(\boxed{\text{B}}\)")),
 dict(id="d19q5",sec="6G",kind="mc",tech="TF",q=r"How many solutions of \(z^5=1\) have \(0\lt\operatorname{Arg}z\lt\dfrac\pi2\)?",
  opts=[r"\(0\)",r"\(1\)",r"\(2\)",r"\(3\)",r"\(5\)"],chk=[("len([j for j in (-2,-1,0,1,2) if 0 < 2*pi*j/5 < pi/2])","1")],
  s=P(r"The five solutions are equally spaced by \(\frac{2\pi}5\), starting at argument \(0\).")+
    A(r"\operatorname{Arg}z&=0,\ \pm\frac{2\pi}5,\ \pm\frac{4\pi}5")+
    P(r"Only \(\frac{2\pi}5\) is strictly between \(0\) and \(\frac\pi2\), so there's one solution.")+
    P(r"\(\boxed{\text{B}}\)")),
 dict(id="d19q6",sec="6H",kind="mc",tech="TF",q=r"The set \(\{z:|z-i|=|z+1|\}\) is",
  opts=[r"the line \(y=x\)",r"the line \(y=-x\)",r"a circle centre \(i\)",r"the line \(y=1\)",r"a ray from \(-1\)"],chk=[("expand(x**2+(y-1)**2-((x+1)**2+y**2))","-2*x-2*y")],
  s=P(r"Let \(z=x+yi\).")+
    A(r"|x+(y-1)i|&=|(x+1)+yi|",
      r"x^2+(y-1)^2&=(x+1)^2+y^2",
      r"x^2+y^2-2y+1&=x^2+2x+1+y^2",
      r"-2y&=2x",
      r"y&=-x")+
    P(r"\(\boxed{\text{B}}\)")),
 dict(id="d19q7",sec="6D",kind="worded",tech="TF",q=r"Use polar form to evaluate \((1-i)^{10}\).",
  chk=[("expand((1-I)**10)","-32*I")],
  s=A(r"|1-i|&=\sqrt2",
      r"\operatorname{Arg}(1-i)&=-\tfrac\pi4&&\text{fourth quadrant}",
      r"1-i&=\sqrt2\operatorname{cis}\left(-\tfrac\pi4\right)",
      r"(1-i)^{10}&=(\sqrt2)^{10}\operatorname{cis}\left(-\tfrac{10\pi}4\right)&&\text{De Moivre's theorem}",
      r"&=32\operatorname{cis}\left(-\tfrac{5\pi}2\right)",
      r"&=32\operatorname{cis}\left(-\tfrac\pi2\right)&&\text{add $2\pi$}",
      r"&=\boxed{-32i}")),
 dict(id="d19q8",sec="6F",kind="ext",tech="TF",min=15,q=r"Let \(P(z)=z^4-2z^3+6z^2-2z+5\).",
  parts=[r"Show that \(P(i)=0\).", r"Hence write \(P(z)\) as a product of two real quadratic factors.", r"Solve \(P(z)=0\).", r"The four roots are the vertices of a quadrilateral in the complex plane. Find its area."],
  chk=[("expand(I**4-2*I**3+6*I**2-2*I+5)","0"),("expand((w**2+1)*(w**2-2*w+5))","w**4-2*w**3+6*w**2-2*w+5"),("Rational(1,2)*(2+4)*1","3")],
  s=P(r"<b>a.</b>")+
    A(r"P(i)&=i^4-2i^3+6i^2-2i+5",
      r"&=1+2i-6-2i+5&&\text{$i^2=-1$, $i^3=-i$, $i^4=1$}",
      r"&=0")+
    P(r"as required.")+
    P(r"<b>b.</b>")+
    P(r"The coefficients are real, so \(-i\) is also a root.")+
    A(r"(z-i)(z+i)&=z^2+1&&\text{a quadratic factor}",
      r"P(z)&=(z^2+1)(z^2+pz+5)&&\text{constant term is $5$}",
      r"p&=-2&&\text{coefficient of $z^3$}",
      r"P(z)&=\boxed{(z^2+1)(z^2-2z+5)}")+
    P(r"Check the \(z^2\) coefficient: \(5+1=6\).")+
    P(r"<b>c.</b>")+
    A(r"z^2+1&=0",
      r"z&=\pm i",
      r"z^2-2z+5&=0",
      r"(z-1)^2&=-4",
      r"z&=1\pm2i",
      r"&\boxed{z=\pm i,\ 1\pm2i}")+
    P(r"<b>d.</b>")+
    P(r"The vertices \(\pm i\) are on the line \(x=0\), \(2\) units apart. The vertices \(1\pm2i\) are on the line \(x=1\), \(4\) units apart. The shape is a trapezium with height \(1\).")+
    A(r"\text{Area}&=\tfrac12(a+b)h",
      r"&=\tfrac12(2+4)\times1",
      r"&=\boxed{3}")),
 dict(id="d19q9",sec="6G",kind="ext",tech="TF",min=15,q=r"Let \(u=1+\sqrt3i\).",
  parts=[r"Write \(u\) in polar form.", r"Find the smallest positive integer \(n\) such that \(u^n\) is real and positive, and the value of \(u^n\).", r"Solve \(z^3=u\), giving answers in polar form.", r"Find the area of the region \(\{z:|z|\le2,\ 0\le\operatorname{Arg}z\le\operatorname{Arg}u\}\)."],
  chk=[("Abs(1+sqrt(3)*I)","2"),("arg(1+sqrt(3)*I)","pi/3"),("expand((1+sqrt(3)*I)**6)","64"),("expand(expand_complex((2**Rational(1,3)*exp(I*pi/9))**3))","1+sqrt(3)*I"),("Rational(1,2)*2**2*pi/3","2*pi/3")],
  s=P(r"<b>a.</b>")+
    A(r"|u|&=\sqrt{1+3}",
      r"&=2",
      r"\operatorname{Arg}u&=\tan^{-1}\sqrt3&&\text{first quadrant}",
      r"&=\tfrac\pi3",
      r"&\boxed{u=2\operatorname{cis}\tfrac\pi3}")+
    P(r"<b>b.</b>")+
    A(r"u^n&=2^n\operatorname{cis}\tfrac{n\pi}{3}&&\text{De Moivre's theorem}")+
    P(r"For a real, positive value the argument is a multiple of \(2\pi\). The smallest is:")+
    A(r"\tfrac{n\pi}3&=2\pi",
      r"n&=6",
      r"u^6&=2^6",
      r"&=64",
      r"&\boxed{n=6,\ u^6=64}")+
    P(r"<b>c.</b>")+
    P(r"Let \(z=r\operatorname{cis}\theta\), so \(r^3\operatorname{cis}3\theta=2\operatorname{cis}\frac\pi3\).")+
    A(r"r&=2^{\frac13}",
      r"3\theta&=\tfrac\pi3+2k\pi",
      r"\theta&=\tfrac\pi9+\tfrac{2k\pi}3,\quad k=-1,0,1")+
    P(r"\(\boxed{2^{\frac13}\operatorname{cis}\left(-\tfrac{5\pi}9\right),\ 2^{\frac13}\operatorname{cis}\tfrac\pi9,\ 2^{\frac13}\operatorname{cis}\tfrac{7\pi}9}\)")+
    P(r"<b>d.</b>")+
    P(r"The region is a sector of a circle with radius \(2\) and angle \(\frac\pi3\).")+
    A(r"\text{Area}&=\tfrac12r^2\theta",
      r"&=\tfrac12\times2^2\times\tfrac\pi3",
      r"&=\boxed{\tfrac{2\pi}{3}}")),
])

# ---------------- Lesson 20: Revision of Chapters 1-6 ----------------
W[20] = dict(
summary=r"""<p>A mixed set across Chapters 1 to 6, standing in for the textbook's revision chapter. Don't look back at the lessons: deciding which tool a question needs is part of the practice.</p>""",
examples=[],
qs=[
 dict(id="d20q1",sec="3D",kind="worded",tech="TF",q=r"Solve \(\tan2x=\sqrt3\) for \(x\in[0,\pi]\).",
  chk=[("list(solveset(tan(2*m)-sqrt(3),m,Interval(0,pi)))","[pi/6,2*pi/3]")],
  s=P(r"For \(x\in[0,\pi]\), \(2x\in[0,2\pi]\).")+
    A(r"2x&=\tan^{-1}\sqrt3\ \text{or}\ \pi+\tan^{-1}\sqrt3&&\text{first and third quadrants}",
      r"2x&=\tfrac\pi3,\ \tfrac{4\pi}3",
      r"&\boxed{x=\tfrac\pi6,\ \tfrac{2\pi}3}")),
 dict(id="d20q2",sec="2E",kind="proof",tech="TF",q=r"Prove by induction that \(4^n+5\) is divisible by \(3\) for all \(n\in\mathbb N\).",
  chk=[("expand(4*(4**k+5)-15)","4**(k+1)+5")],
  s=P(r"Base case \(n=1\): \(4^1+5=9\), which is divisible by \(3\). True.")+
    P(r"Assume \(4^k+5=3p\) for some integer \(p\). Then \(4^k=3p-5\), and")+
    A(r"4^{k+1}+5&=4\cdot4^k+5",
      r"&=4(3p-5)+5&&\text{assumption}",
      r"&=12p-15",
      r"&=3(4p-5)")+
    P(r"\(4p-5\) is an integer, so \(4^{k+1}+5\) is divisible by \(3\). By induction the result holds for all \(n\in\mathbb N\). \(\blacksquare\)")),
 dict(id="d20q3",sec="3C",kind="worded",tech="TF",q=r"State the implied domain and the range of \(f(x)=\sin^{-1}(2x-1)+\dfrac\pi2\), and find \(f\left(\frac34\right)\).",
  chk=[("asin(2*Rational(3,4)-1)+pi/2","2*pi/3")],
  s=A(r"-1&\le2x-1\le1&&\text{domain of $\sin^{-1}$}",
      r"0&\le2x\le2",
      r"0&\le x\le1",
      r"-\tfrac\pi2&\le\sin^{-1}(2x-1)\le\tfrac\pi2&&\text{range of $\sin^{-1}$}",
      r"0&\le f(x)\le\pi&&\text{add $\frac\pi2$}",
      r"f\left(\tfrac34\right)&=\sin^{-1}\left(\tfrac32-1\right)+\tfrac\pi2",
      r"&=\sin^{-1}\tfrac12+\tfrac\pi2",
      r"&=\tfrac\pi6+\tfrac\pi2",
      r"&=\tfrac{2\pi}{3}",
      r"&\boxed{[0,1];\ [0,\pi];\ \tfrac{2\pi}3}")),
 dict(id="d20q4",sec="4C",kind="worded",tech="TF",q=r"\(|\boldsymbol a|=3\), \(|\boldsymbol b|=4\) and \(\boldsymbol a\cdot\boldsymbol b=6\). Find \(|\boldsymbol a+\boldsymbol b|\), \(|2\boldsymbol a-\boldsymbol b|\) and the angle between \(\boldsymbol a\) and \(\boldsymbol b\).",
  chk=[("sqrt(9+2*6+16)","sqrt(37)"),("sqrt(4*9-4*6+16)","2*sqrt(7)"),("acos(Rational(6,12))","pi/3")],
  s=P(r"Square each magnitude and expand using the dot product.")+
    A(r"|\boldsymbol a+\boldsymbol b|^2&=|\boldsymbol a|^2+2\boldsymbol a\cdot\boldsymbol b+|\boldsymbol b|^2",
      r"&=9+12+16",
      r"&=37",
      r"|2\boldsymbol a-\boldsymbol b|^2&=4|\boldsymbol a|^2-4\boldsymbol a\cdot\boldsymbol b+|\boldsymbol b|^2",
      r"&=36-24+16",
      r"&=28",
      r"\cos\theta&=\frac{\boldsymbol a\cdot\boldsymbol b}{|\boldsymbol a||\boldsymbol b|}",
      r"&=\frac{6}{12}",
      r"&=\frac12",
      r"&\boxed{\sqrt{37};\ 2\sqrt7;\ 60^\circ}")),
 dict(id="d20q5",sec="5E",kind="worded",tech="TF",q=r"Find the distance from \(P(1,1,1)\) to the line through the origin with direction \(\boldsymbol i+2\boldsymbol j+2\boldsymbol k\).",
  chk=[("sqrt(3-Rational(5,3)**2)","sqrt(2)/3")],
  s=A(r"\overrightarrow{OP}\cdot\hat{\boldsymbol d}&=\frac{1+2+2}{3}",
      r"&=\frac53",
      r"d&=\sqrt{|\overrightarrow{OP}|^2-\left(\tfrac53\right)^2}",
      r"&=\sqrt{3-\tfrac{25}{9}}",
      r"&=\boxed{\tfrac{\sqrt2}{3}}")),
 dict(id="d20q6",sec="6G",kind="worded",tech="TF",q=r"Solve \(z^3+8=0\) over \(\mathbb C\) and show the roots form an equilateral triangle.",
  chk=[("solve(w**3+8,w)","[-2,1-sqrt(3)*I,1+sqrt(3)*I]"),("Abs((1+sqrt(3)*I)-(-2))","2*sqrt(3)"),("Abs((1+sqrt(3)*I)-(1-sqrt(3)*I))","2*sqrt(3)")],
  s=A(r"z^3&=-8",
      r"&=8\operatorname{cis}\pi",
      r"z&=2\operatorname{cis}\left(\tfrac{\pi+2k\pi}3\right),\quad k=-1,0,1",
      r"k=0:\ z&=2\operatorname{cis}\tfrac\pi3",
      r"&=1+\sqrt3i",
      r"k=-1:\ z&=2\operatorname{cis}\left(-\tfrac\pi3\right)",
      r"&=1-\sqrt3i",
      r"k=1:\ z&=2\operatorname{cis}\pi",
      r"&=-2")+
    P(r"Find the side lengths of the triangle.")+
    A(r"|(1+\sqrt3i)-(1-\sqrt3i)|&=2\sqrt3",
      r"|(1+\sqrt3i)-(-2)|&=\sqrt{9+3}",
      r"&=2\sqrt3",
      r"|(1-\sqrt3i)-(-2)|&=2\sqrt3")+
    P(r"All three sides are equal, so the triangle is equilateral, as required.")+
    P(r"\(\boxed{z=-2,\ 1\pm\sqrt3i}\)")),
 dict(id="d20q7",sec="1G",kind="worded",tech="TF",q=r"Find the Cartesian equation of \(x=1+3\cos t\), \(y=-2+2\sin t\), \(t\in[0,\pi]\), and describe the part of the curve traced.",
  chk=[("simplify((3*cos(x))**2/9+(2*sin(x))**2/4)","1")],
  s=A(r"\cos t&=\frac{x-1}3",
      r"\sin t&=\frac{y+2}2",
      r"\frac{(x-1)^2}{9}+\frac{(y+2)^2}{4}&=1&&\text{$\cos^2t+\sin^2t=1$}")+
    P(r"For \(t\in[0,\pi]\), \(\sin t\ge0\), so \(y\ge-2\). The curve starts at \((4,-2)\) when \(t=0\) and ends at \((-2,-2)\) when \(t=\pi\).")+
    P(r"\(\boxed{\text{the upper half of the ellipse, from }(4,-2)\text{ to }(-2,-2)}\)")),
 dict(id="d20q8",sec="6H",kind="worded",tech="TF",q=r"Find the area of the region \(\{z:|z-1|\le1\}\cap\{z:\operatorname{Re}(z)\ge1\}\), and the greatest value of \(|z|\) in it.",
  chk=[("pi*1**2/2","pi/2"),("1+1","2")],
  s=P(r"The disc has centre \(1\) and radius \(1\). \(\operatorname{Re}(z)\ge1\) keeps the half to the right of its centre.")+
    A(r"\text{Area}&=\tfrac12\pi(1)^2",
      r"&=\tfrac\pi2",
      r"\max|z|&=2\ \text{at }z=2",
      r"&\boxed{\tfrac\pi2;\ 2}")),
])

# ---------------- Lesson 21: Redo flagged + mixed set, Chapters 1-6 ----------------
W[21] = dict(
summary=r"""<p>Start with the flagged questions listed above: re-attempt each before you look at the solution. Then do the new mixed set below.</p>""",
examples=[],
qs=[
 dict(id="d21q1",sec="2C",kind="proof",tech="TF",q=r"Prove that \(x^2+4\ge4x\) for all real \(x\), and state when equality holds.",
  chk=[("expand((x-2)**2)","x**2-4*x+4")],
  s=A(r"(x-2)^2&\ge0&&\text{a square is never negative}",
      r"x^2-4x+4&\ge0",
      r"x^2+4&\ge4x")+
    P(r"Equality holds when \(x-2=0\), that is \(x=2\). \(\blacksquare\)")),
 dict(id="d21q2",sec="3B",kind="worded",tech="TF",q=r"Find the exact value of \(\sin\dfrac{\pi}{12}\cos\dfrac{\pi}{12}\) and of \(\cos^2\dfrac{\pi}{12}-\sin^2\dfrac{\pi}{12}\).",
  chk=[("simplify(sin(pi/12)*cos(pi/12))","Rational(1,4)"),("simplify(cos(pi/12)**2-sin(pi/12)**2)","sqrt(3)/2")],
  s=A(r"\sin\tfrac\pi{12}\cos\tfrac\pi{12}&=\tfrac12\sin\tfrac\pi6",
      r"&=\tfrac14",
      r"\cos^2\tfrac\pi{12}-\sin^2\tfrac\pi{12}&=\cos\tfrac\pi6",
      r"&=\tfrac{\sqrt3}2",
      r"&\boxed{\tfrac14;\ \tfrac{\sqrt3}2}")),
 dict(id="d21q3",sec="4C",kind="worded",tech="CAS",q=r"Find the acute angle between two diagonals of a cube, correct to two decimal places.",
  chk=[("acos(Rational(1,3))*180/pi","70.53")],
  s=P(r"Place the unit cube with a vertex at the origin. Two diagonals: \(\boldsymbol i+\boldsymbol j+\boldsymbol k\) (from \(O\)) and \(-\boldsymbol i+\boldsymbol j+\boldsymbol k\) (from \((1,0,0)\)).")+
    A(r"\cos\theta&=\frac{-1+1+1}{\sqrt3\sqrt3}",
      r"&=\frac13",
      r"&\boxed{\theta\approx70.53^\circ}")+
    CAS("cos⁻¹(1/3) (Degree mode)")),
 dict(id="d21q4",sec="5D",kind="worded",tech="TF",q=r"A plane cuts the axes at \((2,0,0)\), \((0,4,0)\) and \((0,0,4)\). Find its Cartesian equation and a unit normal.",
  chk=[("[Matrix(p).dot(Matrix([2,1,1])) for p in ([2,0,0],[0,4,0],[0,0,4])]","[4,4,4]"),("Matrix([2,1,1]).norm()","sqrt(6)")],
  s=A(r"\frac x2+\frac y4+\frac z4&=1",
      r"2x+y+z&=4",
      r"\hat{\boldsymbol n}&=\tfrac{1}{\sqrt6}(2\boldsymbol i+\boldsymbol j+\boldsymbol k)",
      r"&\boxed{2x+y+z=4;\ \tfrac{1}{\sqrt6}(2,1,1)}")),
 dict(id="d21q5",sec="6D",kind="worded",tech="TF",q=r"Simplify \(\dfrac{\left(\operatorname{cis}\frac\pi5\right)^{10}}{\operatorname{cis}\frac\pi2}\) and write it in Cartesian form.",
  chk=[("simplify(exp(I*pi/5)**10/exp(I*pi/2))","-I")],
  s=A(r"\frac{\left(\operatorname{cis}\frac\pi5\right)^{10}}{\operatorname{cis}\frac\pi2}&=\frac{\operatorname{cis}2\pi}{\operatorname{cis}\frac\pi2}&&\text{De Moivre's theorem}",
      r"&=\operatorname{cis}\left(2\pi-\tfrac\pi2\right)&&\text{subtract arguments}",
      r"&=\operatorname{cis}\tfrac{3\pi}2",
      r"&=\operatorname{cis}\left(-\tfrac\pi2\right)",
      r"&=\boxed{-i}")),
])
