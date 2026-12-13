# Week 6 content (Days 36-42).
import math
from common import A, P, M, PLOT
W = {}

RECIP = PLOT([lambda x: 1 / (x * x - 4)], (-5, 5), (-2, 2), asym=[('x', -2), ('x', 2)])
MODQ = PLOT([lambda x: abs(x * x - 4 * x), lambda x: 3], (-1.5, 5.5), (-1, 7))
HYP = PLOT([lambda x: 0.75 * math.sqrt(x * x - 16), lambda x: -0.75 * math.sqrt(x * x - 16), lambda x: 0.75 * x, lambda x: -0.75 * x], (-10, 10), (-7, 7))
CARD = PLOT([lambda t: 2 * (1 + math.cos(t))], (0, 2 * math.pi), (-4.5, 4.5), polar=True, w=220, h=220)
ROSE = PLOT([lambda t: 2 * math.sin(2 * t)], (0, 2 * math.pi), (-2.5, 2.5), polar=True, w=220, h=220)

# ---------------- DAY 36: Review Ch 15 ----------------
W[36] = dict(
summary=r"""<p>Checklist: exact values and ASTC, the sine rule (watch for the ambiguous case), the cosine rule, \(\tfrac12ab\sin C\), radians with arcs, sectors and segments, bearings, and finding right-angled triangles in 3D.</p>""",
examples=[],
qs=[
 dict(id="d36q1",sec="Review",kind="drill",tech="TF",q=r"<b>Section A.</b>",
  parts=[r"Find the exact area of a sector with radius \(4\) and angle \(\frac\pi3\).",r"Find the area of a triangle with sides \(5\) and \(6\) and included angle \(30^\circ\)."],
  s=A(r"\text{a}\quad\tfrac12(16)\tfrac\pi3&=\boxed{\tfrac{8\pi}{3}}",r"\text{b}\quad\tfrac12(5)(6)\tfrac12&=\boxed{\tfrac{15}{2}}")),
 dict(id="d36q2",sec="Review",kind="worded",tech="TF",q=r"A triangle has sides \(7\), \(8\) and \(13\). Find its largest angle and its exact area.",
  s=A(r"\cos\theta&=\frac{49+64-169}{2(7)(8)}=\frac{-56}{112}=-\tfrac12",r"\theta&=120^\circ",r"\text{Area}&=\tfrac12(7)(8)\sin120^\circ=28\times\tfrac{\sqrt3}{2}")+P(r"\(\boxed{120^\circ;\ 14\sqrt3}\)")),
 dict(id="d36q3",sec="Review",kind="worded",tech="TF",q=r"A chord of a circle of radius \(6\) subtends an angle of \(\frac\pi3\) at the centre. Find the exact area of the minor segment and the length of the chord.",
  s=A(r"A&=\tfrac12(36)\left(\tfrac\pi3-\tfrac{\sqrt3}{2}\right)=\boxed{6\pi-9\sqrt3}",r"\text{chord}&=2(6)\sin\tfrac\pi6=\boxed{6}&&\text{the triangle is equilateral}")),
 dict(id="d36q4",sec="Review",kind="mc",tech="TF",q=r"\(\cos300^\circ\) equals",opts=[r"\(-\frac12\)",r"\(\frac12\)",r"\(\frac{\sqrt3}{2}\)",r"\(-\frac{\sqrt3}{2}\)",r"\(-\sqrt3\)"],s=P(r"Q4, where cos is positive, with reference angle \(60^\circ\). \(\boxed{\text{B}}\)")),
 dict(id="d36q5",sec="Review",kind="mc",tech="TF",q=r"\(\frac{2\pi}{5}\) radians in degrees is",opts=[r"\(36^\circ\)",r"\(72^\circ\)",r"\(144^\circ\)",r"\(40^\circ\)",r"\(80^\circ\)"],s=P(r"\(\boxed{\text{B}}\)")),
 dict(id="d36q6",sec="Review",kind="mc",tech="TF",q=r"A sector has radius \(3\) and angle \(2\) radians. Its area is",opts=[r"\(6\)",r"\(9\)",r"\(18\)",r"\(3\pi\)",r"\(12\)"],s=A(r"\tfrac12(9)(2)&=9")+P(r"\(\boxed{\text{B}}\)")),
 dict(id="d36q7",sec="Review",kind="mc",tech="TF",q=r"How many triangles have \(a=5\), \(b=8\) and \(A=30^\circ\)?",opts=[r"none",r"one",r"two",r"infinitely many",r"cannot be determined"],s=A(r"b\sin A&=4\lt a=5\lt b=8")+P(r"This is the ambiguous case. \(\boxed{\text{C}}\)")),
 dict(id="d36q8",sec="Review",kind="mc",tech="TF",q=r"The bearing of \(B\) from \(A\) is \(070^\circ\mathrm T\). The bearing of \(A\) from \(B\) is",opts=[r"\(110^\circ\mathrm T\)",r"\(250^\circ\mathrm T\)",r"\(290^\circ\mathrm T\)",r"\(160^\circ\mathrm T\)",r"\(340^\circ\mathrm T\)"],s=A(r"70^\circ+180^\circ&=250^\circ")+P(r"\(\boxed{\text{B}}\)")),
 dict(id="d36q9",sec="Review",kind="mc",tech="TF",q=r"A triangle has sides \(4,5,6\). The cosine of the angle opposite the side of length \(6\) is",opts=[r"\(\frac18\)",r"\(\frac34\)",r"\(-\frac18\)",r"\(\frac{9}{16}\)",r"\(\frac{5}{8}\)"],s=A(r"\frac{16+25-36}{40}&=\tfrac18")+P(r"\(\boxed{\text{A}}\)")),
 dict(id="d36q10",sec="Review",kind="ext",tech="CAS",min=20,q=r"<b>Extended response (CAS allowed).</b> Surveyors at \(A\) and \(B\), \(100\) m apart on level ground, sight the foot \(F\) of a tower. \(\angle FAB=50^\circ\) and \(\angle FBA=60^\circ\).",
  parts=[r"Find \(AF\) and \(BF\) to two decimal places.",r"From \(A\), the angle of elevation of the top of the tower is \(20^\circ\). Find the height of the tower.",r"Find the angle of elevation of the top from \(B\).",r"Find the area of triangle \(ABF\) to the nearest m²."],
  s=A(r"\text{a}\quad\angle AFB&=70^\circ",r"AF&=\frac{100\sin60^\circ}{\sin70^\circ}\approx\boxed{92.16\text{ m}}",r"BF&=\frac{100\sin50^\circ}{\sin70^\circ}\approx\boxed{81.52\text{ m}}",r"\text{b}\quad h&=AF\tan20^\circ\approx\boxed{33.54\text{ m}}",r"\text{c}\quad\tan\beta&=\frac{33.54}{81.52}\Rightarrow\beta\approx\boxed{22.4^\circ}",r"\text{d}\quad\tfrac12(100)(92.16)\sin50^\circ&\approx\boxed{3530\text{ m}^2}")),
 dict(id="d36q11",sec="Review",kind="ext",tech="TF",min=20,q=r"<b>Extended response.</b> A right pyramid has a square base of side \(6\) and slant edges of length \(5\).",
  parts=[r"Show that its height is \(\sqrt7\).",r"Find the exact cosine of the angle between a slant edge and the base.",r"Find the exact tangent of the angle between a triangular face and the base.",r"Find the total surface area."],
  s=A(r"\text{a}\quad\text{half-diagonal}&=\tfrac12\sqrt{36+36}=3\sqrt2",r"h&=\sqrt{25-18}=\boxed{\sqrt7}",r"\text{b}\quad\cos\alpha&=\frac{3\sqrt2}{5}",r"\text{c}\quad\tan\beta&=\frac{\sqrt7}{3}&&\text{centre to edge midpoint is }3",r"\text{d}\quad\text{slant height}&=\sqrt{7+9}=4",r"S&=36+4\times\tfrac12(6)(4)=\boxed{84}")),
])

# ---------------- DAY 37: 16A-16D ----------------
W[37] = dict(
summary=r"""
<ul>
<li><b>Reciprocal functions</b> (16A): \(\sec x=\frac1{\cos x}\), \(\operatorname{cosec}x=\frac1{\sin x}\), \(\cot x=\frac{\cos x}{\sin x}\). Pythagorean identities: \(\sin^2x+\cos^2x=1\), \(1+\tan^2x=\sec^2x\), \(1+\cot^2x=\operatorname{cosec}^2x\).</li>
<li><b>Compound angles</b> (16B): \(\sin(x\pm y)=\sin x\cos y\pm\cos x\sin y\), \(\cos(x\pm y)=\cos x\cos y\mp\sin x\sin y\), \(\tan(x\pm y)=\dfrac{\tan x\pm\tan y}{1\mp\tan x\tan y}\).</li>
<li><b>Double angles</b>: \(\sin2x=2\sin x\cos x\), \(\cos2x=\cos^2x-\sin^2x=2\cos^2x-1=1-2\sin^2x\), \(\tan2x=\dfrac{2\tan x}{1-\tan^2x}\).</li>
<li><b>\(a\cos x+b\sin x\)</b> (16C): write it as \(R\cos(x-\alpha)\) with \(R=\sqrt{a^2+b^2}\), \(\cos\alpha=\frac aR\), \(\sin\alpha=\frac bR\). The maximum is \(R\) and the minimum is \(-R\).</li>
<li><b>Sums and products</b> (16D): \(\sin A+\sin B=2\sin\frac{A+B}2\cos\frac{A-B}2\), \(\cos A+\cos B=2\cos\frac{A+B}2\cos\frac{A-B}2\), and \(2\sin x\sin y=\cos(x-y)-\cos(x+y)\).</li>
</ul>""",
examples=[
 dict(q=r"Find the exact value of \(\cos15^\circ\).",
      s=A(r"\cos(45^\circ-30^\circ)&=\cos45^\circ\cos30^\circ+\sin45^\circ\sin30^\circ",r"&=\tfrac{\sqrt2}{2}\cdot\tfrac{\sqrt3}{2}+\tfrac{\sqrt2}{2}\cdot\tfrac12",r"&=\boxed{\frac{\sqrt6+\sqrt2}{4}}")),
 dict(q=r"Express \(\sqrt3\cos x+\sin x\) in the form \(R\cos(x-\alpha)\).",
      s=A(r"R&=\sqrt{3+1}=2",r"\cos\alpha&=\tfrac{\sqrt3}{2},\ \sin\alpha=\tfrac12\Rightarrow\alpha=\tfrac\pi6",r"&\boxed{2\cos\left(x-\tfrac\pi6\right)}")),
],
qs=[
 dict(id="d37q1",sec="16A",kind="drill",tech="TF",q=r"Give exact values.",
  parts=[r"\(\sec\frac\pi3\)",r"\(\cot\frac{3\pi}4\)",r"\(\operatorname{cosec}\frac{7\pi}6\)"],
  s=A(r"\text{a}\quad\frac1{\cos\frac\pi3}&=\boxed{2}",r"\text{b}\quad\frac1{\tan\frac{3\pi}4}&=\boxed{-1}",r"\text{c}\quad\frac1{\sin\frac{7\pi}6}&=\frac1{-\frac12}=\boxed{-2}")),
 dict(id="d37q2",sec="16A",kind="worded",tech="TF",q=r"Given \(\tan x=\frac34\) and \(\pi\lt x\lt\frac{3\pi}2\), find \(\sec x\), \(\sin2x\) and \(\cos2x\).",
  s=A(r"\sec^2x&=1+\tfrac9{16}=\tfrac{25}{16}",r"\sec x&=-\tfrac54&&\text{Q3: cos negative}",r"\cos x&=-\tfrac45,\quad\sin x=-\tfrac35",r"\sin2x&=2\left(-\tfrac35\right)\left(-\tfrac45\right)=\tfrac{24}{25}",r"\cos2x&=\tfrac{16}{25}-\tfrac9{25}=\tfrac7{25}")+P(r"\(\boxed{\sec x=-\tfrac54,\ \sin2x=\tfrac{24}{25},\ \cos2x=\tfrac7{25}}\)")),
 dict(id="d37q3",sec="16B",kind="proof",tech="TF",q=r"Prove that \(\dfrac{1-\cos2x}{\sin2x}=\tan x\).",
  s=A(r"\text{LHS}&=\frac{1-(1-2\sin^2x)}{2\sin x\cos x}",r"&=\frac{2\sin^2x}{2\sin x\cos x}",r"&=\frac{\sin x}{\cos x}=\tan x=\text{RHS}")+P(r"\(\boxed{\text{Proved}}\)")),
 dict(id="d37q4",sec="16B",kind="drill",tech="TF",q=r"Find exact values.",
  parts=[r"\(\sin75^\circ\)",r"\(\tan15^\circ\)"],
  s=A(r"\text{a}\quad\sin(45^\circ+30^\circ)&=\tfrac{\sqrt2}{2}\cdot\tfrac{\sqrt3}{2}+\tfrac{\sqrt2}{2}\cdot\tfrac12=\boxed{\frac{\sqrt6+\sqrt2}{4}}",r"\text{b}\quad\tan(45^\circ-30^\circ)&=\frac{1-\frac1{\sqrt3}}{1+\frac1{\sqrt3}}=\frac{\sqrt3-1}{\sqrt3+1}",r"&=\frac{(\sqrt3-1)^2}{2}=\frac{4-2\sqrt3}{2}=\boxed{2-\sqrt3}")),
 dict(id="d37q5",sec="16B",kind="worded",tech="TF",q=r"\(A\) and \(B\) are acute angles with \(\sin A=\frac35\) and \(\cos B=\frac5{13}\). Find \(\sin(A+B)\) and \(\cos(A-B)\).",
  s=A(r"\cos A&=\tfrac45,\quad\sin B=\tfrac{12}{13}",r"\sin(A+B)&=\tfrac35\cdot\tfrac5{13}+\tfrac45\cdot\tfrac{12}{13}=\tfrac{63}{65}",r"\cos(A-B)&=\tfrac45\cdot\tfrac5{13}+\tfrac35\cdot\tfrac{12}{13}=\tfrac{56}{65}")+P(r"\(\boxed{\tfrac{63}{65};\ \tfrac{56}{65}}\)")),
 dict(id="d37q6",sec="16B",kind="worded",tech="TF",q=r"Solve \(\cos2x=\sin x\) for \(x\in[0,2\pi]\).",
  s=A(r"1-2\sin^2x&=\sin x",r"2\sin^2x+\sin x-1&=0",r"(2\sin x-1)(\sin x+1)&=0",r"\sin x=\tfrac12&\text{ or }\sin x=-1",r"x&=\boxed{\tfrac\pi6,\ \tfrac{5\pi}6,\ \tfrac{3\pi}2}")),
 dict(id="d37q7",sec="16C",kind="worded",tech="TF",q=r"Express \(\sin x-\sqrt3\cos x\) in the form \(R\sin(x-\alpha)\). State its maximum and where it occurs in \([0,2\pi]\), and solve \(\sin x-\sqrt3\cos x=1\) for \(x\in[0,2\pi]\).",
  s=A(r"R\sin(x-\alpha)&=R\sin x\cos\alpha-R\cos x\sin\alpha",r"R\cos\alpha&=1,\ R\sin\alpha=\sqrt3\Rightarrow R=2,\ \alpha=\tfrac\pi3",r"&=2\sin\left(x-\tfrac\pi3\right)",r"\text{max }2&\text{ when }x-\tfrac\pi3=\tfrac\pi2,\ x=\tfrac{5\pi}6",r"\sin\left(x-\tfrac\pi3\right)&=\tfrac12\Rightarrow x-\tfrac\pi3=\tfrac\pi6,\ \tfrac{5\pi}6",r"x&=\boxed{\tfrac\pi2,\ \tfrac{7\pi}6}")),
 dict(id="d37q8",sec="16D",kind="worded",tech="TF",q=r"Use a sum-to-product identity to solve \(\sin3x+\sin x=0\) for \(x\in[0,\pi]\).",
  s=A(r"2\sin\tfrac{3x+x}{2}\cos\tfrac{3x-x}{2}&=0",r"2\sin2x\cos x&=0",r"\sin2x=0&\Rightarrow x=0,\ \tfrac\pi2,\ \pi",r"\cos x=0&\Rightarrow x=\tfrac\pi2",r"x&=\boxed{0,\ \tfrac\pi2,\ \pi}")),
 dict(id="d37q9",sec="16B",kind="proof",tech="TF",q=r"Prove that \(\sin3x=3\sin x-4\sin^3x\).",
  s=A(r"\sin(2x+x)&=\sin2x\cos x+\cos2x\sin x",r"&=2\sin x\cos^2x+(1-2\sin^2x)\sin x",r"&=2\sin x(1-\sin^2x)+\sin x-2\sin^3x",r"&=3\sin x-4\sin^3x")+P(r"\(\boxed{\text{Proved}}\)")),
])

# ---------------- DAY 38: Review Ch 16 ----------------
W[38] = dict(
summary=r"""<p>Checklist: reciprocal functions and Pythagorean identities, compound and double angle formulas, \(R\cos(x-\alpha)\) form, sum–product identities, and checking solutions against the domain.</p>""",
examples=[],
qs=[
 dict(id="d38q1",sec="Review",kind="drill",tech="TF",q=r"<b>Section A.</b>",
  parts=[r"Find the exact value of \(\cos105^\circ\).",r"Given \(\cos x=-\frac13\) with \(x\) in the second quadrant, find \(\sin2x\)."],
  s=A(r"\text{a}\quad\cos(60^\circ+45^\circ)&=\tfrac12\cdot\tfrac{\sqrt2}{2}-\tfrac{\sqrt3}{2}\cdot\tfrac{\sqrt2}{2}=\boxed{\frac{\sqrt2-\sqrt6}{4}}",r"\text{b}\quad\sin x&=\sqrt{1-\tfrac19}=\tfrac{2\sqrt2}{3}",r"\sin2x&=2\cdot\tfrac{2\sqrt2}3\cdot\left(-\tfrac13\right)=\boxed{-\tfrac{4\sqrt2}{9}}")),
 dict(id="d38q2",sec="Review",kind="proof",tech="TF",q=r"Prove that \((\sin x+\cos x)^2=1+\sin2x\).",
  s=A(r"\text{LHS}&=\sin^2x+2\sin x\cos x+\cos^2x",r"&=1+\sin2x=\text{RHS}")+P(r"\(\boxed{\text{Proved}}\)")),
 dict(id="d38q3",sec="Review",kind="worded",tech="TF",q=r"Solve \(2\sin^2x=1-\cos x\) for \(x\in[0,2\pi]\).",
  s=A(r"2(1-\cos^2x)&=1-\cos x",r"2\cos^2x-\cos x-1&=0",r"(2\cos x+1)(\cos x-1)&=0",r"x&=\boxed{0,\ \tfrac{2\pi}3,\ \tfrac{4\pi}3,\ 2\pi}")),
 dict(id="d38q4",sec="Review",kind="mc",tech="TF",q=r"\(\sec^2x-1\) equals",opts=[r"\(\tan^2x\)",r"\(\cot^2x\)",r"\(\sin^2x\)",r"\(\operatorname{cosec}^2x\)",r"\(-\tan^2x\)"],s=P(r"\(\boxed{\text{A}}\)")),
 dict(id="d38q5",sec="Review",kind="mc",tech="TF",q=r"\(\cos\frac\pi{12}\) equals",opts=[r"\(\frac{\sqrt6-\sqrt2}4\)",r"\(\frac{\sqrt6+\sqrt2}4\)",r"\(\frac{\sqrt3+1}2\)",r"\(\frac{\sqrt2}{4}\)",r"\(2-\sqrt3\)"],s=P(r"\(\frac\pi{12}=15^\circ\). \(\boxed{\text{B}}\)")),
 dict(id="d38q6",sec="Review",kind="mc",tech="TF",q=r"\(\sin x\cos x\) equals",opts=[r"\(\sin2x\)",r"\(2\sin2x\)",r"\(\frac12\sin2x\)",r"\(\frac12\cos2x\)",r"\(\sin x^2\)"],s=P(r"\(\boxed{\text{C}}\)")),
 dict(id="d38q7",sec="Review",kind="mc",tech="TF",q=r"The maximum value of \(3\sin x+4\cos x\) is",opts=[r"\(3\)",r"\(4\)",r"\(5\)",r"\(7\)",r"\(12\)"],s=A(r"R&=\sqrt{9+16}=5")+P(r"\(\boxed{\text{C}}\)")),
 dict(id="d38q8",sec="Review",kind="mc",tech="TF",q=r"If \(\tan x=\frac12\), then \(\tan2x\) is",opts=[r"\(1\)",r"\(\frac43\)",r"\(\frac34\)",r"\(\frac14\)",r"\(\frac23\)"],s=A(r"\frac{2\cdot\frac12}{1-\frac14}&=\tfrac43")+P(r"\(\boxed{\text{B}}\)")),
 dict(id="d38q9",sec="Review",kind="mc",tech="TF",q=r"\(\cos5x+\cos x\) equals",opts=[r"\(2\cos3x\cos2x\)",r"\(2\sin3x\sin2x\)",r"\(\cos6x\)",r"\(2\cos6x\cos4x\)",r"\(-2\sin3x\sin2x\)"],s=P(r"\(2\cos\frac{6x}2\cos\frac{4x}2\). \(\boxed{\text{A}}\)")),
 dict(id="d38q10",sec="Review",kind="ext",tech="TF",min=20,q=r"<b>Extended response.</b> Let \(f(x)=\sqrt3\sin2x+\cos2x\) for \(x\in[0,\pi]\).",
  parts=[r"Write \(f(x)\) in the form \(R\sin(2x+\alpha)\).",r"State the period, maximum and minimum of \(f\).",r"Solve \(f(x)=1\).",r"Find the values of \(k\) for which \(f(x)=k\) has exactly two solutions in \([0,\pi]\)."],
  s=A(r"\text{a}\quad R\cos\alpha&=\sqrt3,\ R\sin\alpha=1\Rightarrow R=2,\ \alpha=\tfrac\pi6",r"f(x)&=\boxed{2\sin\left(2x+\tfrac\pi6\right)}",r"\text{b}\quad&\text{period }\pi,\ \max 2,\ \min-2",r"\text{c}\quad\sin\left(2x+\tfrac\pi6\right)&=\tfrac12,\quad2x+\tfrac\pi6\in\left[\tfrac\pi6,\tfrac{13\pi}6\right]",r"2x+\tfrac\pi6&=\tfrac\pi6,\ \tfrac{5\pi}6,\ \tfrac{13\pi}6\Rightarrow x=\boxed{0,\ \tfrac\pi3,\ \pi}")+
    P(r"d. As \(\theta=2x+\frac\pi6\) runs over exactly one period starting at \(\frac\pi6\), \(\sin\theta=c\) has one solution at \(c=\pm1\), three at \(c=\frac12\) (both endpoints count) and two otherwise. So \(f(x)=k=2c\) has exactly two solutions for \(\boxed{k\in(-2,1)\cup(1,2)}\).")),
 dict(id="d38q11",sec="Review",kind="ext",tech="TF",min=20,q=r"<b>Extended response.</b> Let \(t=\tan\frac x2\).",
  parts=[r"Show that \(\sin x=\dfrac{2t}{1+t^2}\) and \(\cos x=\dfrac{1-t^2}{1+t^2}\).",r"Hence solve \(3\sin x+4\cos x=4\) for \(x\in[0,2\pi]\), giving any non-exact answer to three decimal places.",r"Explain why you must check \(x=\pi\) separately.",r"Express \(\sin5x\sin3x\) as a difference of cosines."],
  s=A(r"\text{a}\quad\sin x&=2\sin\tfrac x2\cos\tfrac x2=\frac{2\tan\frac x2}{\sec^2\frac x2}=\frac{2t}{1+t^2}",r"\cos x&=\cos^2\tfrac x2-\sin^2\tfrac x2=\frac{1-\tan^2\frac x2}{\sec^2\frac x2}=\frac{1-t^2}{1+t^2}",r"\text{b}\quad6t+4(1-t^2)&=4(1+t^2)",r"6t-8t^2&=0\Rightarrow t=0\text{ or }t=\tfrac34",r"x&=\boxed{0,\ 2\pi,\ 2\tan^{-1}\tfrac34\approx1.287}")+
    P(r"c. \(t=\tan\frac x2\) is undefined at \(x=\pi\), so that value is lost by the substitution. Here \(3\sin\pi+4\cos\pi=-4\ne4\), so it is not a solution.")+
    A(r"\text{d}\quad\sin5x\sin3x&=\boxed{\tfrac12(\cos2x-\cos8x)}")),
])

# ---------------- DAY 39: 17A-17D ----------------
W[39] = dict(
summary=r"""
<ul>
<li><b>Inverse circular functions</b> (17A): \(\sin^{-1}:[-1,1]\to\left[-\frac\pi2,\frac\pi2\right]\), \(\cos^{-1}:[-1,1]\to[0,\pi]\), \(\tan^{-1}:\mathbb R\to\left(-\frac\pi2,\frac\pi2\right)\). \(\sin(\sin^{-1}x)=x\) always, but \(\sin^{-1}(\sin x)=x\) only for \(x\in\left[-\frac\pi2,\frac\pi2\right]\).</li>
<li><b>Reciprocal functions</b> (17B): to sketch \(y=\frac1{f(x)}\), zeros of \(f\) become vertical asymptotes, \(f\to\pm\infty\) gives \(y\to0\), and the points where \(f=\pm1\) are fixed. Local max of \(f\) becomes local min of \(\frac1f\).</li>
<li><b>Reciprocal circular graphs</b> (17C): \(\sec x\) has asymptotes where \(\cos x=0\), \(\operatorname{cosec}x\) and \(\cot x\) where \(\sin x=0\).</li>
<li><b>Modulus</b> (17D): \(|x|=x\) for \(x\ge0\) and \(-x\) for \(x\lt0\). For \(y=|f(x)|\), reflect the parts below the axis. \(|x-a|\lt b\iff a-b\lt x\lt a+b\).</li>
</ul>""",
examples=[
 dict(q=r"Evaluate \(\sin^{-1}\left(-\frac12\right)\) and \(\cos\left(\sin^{-1}\frac35\right)\).",
      s=A(r"\sin^{-1}\left(-\tfrac12\right)&=-\tfrac\pi6",r"\theta=\sin^{-1}\tfrac35&\in\left[0,\tfrac\pi2\right]\Rightarrow\cos\theta=\tfrac45")+P(r"\(\boxed{-\tfrac\pi6;\ \tfrac45}\)")),
 dict(q=r"Solve \(|x-3|=2x\).",
      s=A(r"x-3=2x&\Rightarrow x=-3\quad(2x\lt0,\text{ reject})",r"x-3=-2x&\Rightarrow x=1\quad(\text{check: }2=2)")+P(r"\(\boxed{x=1}\)")),
],
qs=[
 dict(id="d39q1",sec="17A",kind="drill",tech="TF",q=r"Evaluate.",
  parts=[r"\(\sin^{-1}\frac{\sqrt3}2\)",r"\(\cos^{-1}\left(-\frac12\right)\)",r"\(\tan^{-1}(-1)\)"],
  s=A(r"\text{a}\quad&\boxed{\tfrac\pi3}",r"\text{b}\quad&\boxed{\tfrac{2\pi}3}&&\text{range }[0,\pi]",r"\text{c}\quad&\boxed{-\tfrac\pi4}&&\text{range }\left(-\tfrac\pi2,\tfrac\pi2\right)")),
 dict(id="d39q2",sec="17A",kind="worded",tech="TF",q=r"State the maximal domain and the range of (i) \(y=2\cos^{-1}(x-1)\) and (ii) \(y=3\sin^{-1}(2x)\).",
  s=A(r"\text{(i)}\quad-1\le x-1\le1&\Rightarrow\text{dom }[0,2],\ \text{ran }[0,2\pi]",r"\text{(ii)}\quad-1\le2x\le1&\Rightarrow\text{dom }\left[-\tfrac12,\tfrac12\right],\ \text{ran }\left[-\tfrac{3\pi}2,\tfrac{3\pi}2\right]")+P(r"\(\boxed{\text{as above}}\)")),
 dict(id="d39q3",sec="17A",kind="worded",tech="TF",q=r"Find \(\sin\left(\cos^{-1}\left(-\frac13\right)\right)\) and \(\tan\left(\sin^{-1}\frac5{13}\right)\). Explain why \(\sin^{-1}\left(\sin\frac{5\pi}6\right)\ne\frac{5\pi}6\).",
  s=A(r"\theta=\cos^{-1}\left(-\tfrac13\right)&\in[0,\pi]\Rightarrow\sin\theta=\sqrt{1-\tfrac19}=\tfrac{2\sqrt2}3",r"\phi=\sin^{-1}\tfrac5{13}&\Rightarrow\cos\phi=\tfrac{12}{13},\ \tan\phi=\tfrac5{12}")+P(r"\(\sin\frac{5\pi}6=\frac12\), and \(\sin^{-1}\frac12=\frac\pi6\), because the range of \(\sin^{-1}\) is \(\left[-\frac\pi2,\frac\pi2\right]\). \(\boxed{\tfrac{2\sqrt2}3;\ \tfrac5{12};\ \tfrac\pi6}\)")),
 dict(id="d39q4",sec="17B",kind="worded",tech="TF",q=r"Let \(f(x)=x^2-4\). Describe the graph of \(y=\dfrac1{f(x)}\): asymptotes, turning point and the points where \(y=\pm1\).",
  s=A(r"f(x)=0&\Rightarrow\text{vertical asymptotes }x=\pm2",r"f\to\infty&\Rightarrow\text{horizontal asymptote }y=0",r"f\text{ min }(0,-4)&\Rightarrow\text{local max }\left(0,-\tfrac14\right)",r"f=1&\Rightarrow x=\pm\sqrt5,\quad f=-1\Rightarrow x=\pm\sqrt3")+RECIP+P(r"\(\boxed{x=\pm2,\ y=0;\ \left(0,-\tfrac14\right)}\)")),
 dict(id="d39q5",sec="17C",kind="drill",tech="TF",q=r"For \(x\in[0,2\pi]\):",
  parts=[r"State the vertical asymptotes of \(y=\sec x\) and its range.",r"State the vertical asymptotes of \(y=\cot x\)."],
  s=A(r"\text{a}\quad x&=\tfrac\pi2,\ \tfrac{3\pi}2;\quad\text{range }(-\infty,-1]\cup[1,\infty)",r"\text{b}\quad x&=0,\ \pi,\ 2\pi")+P(r"\(\boxed{\text{as above}}\)")),
 dict(id="d39q6",sec="17D",kind="worded",tech="TF",q=r"Solve (i) \(|2x-3|=5\) and (ii) \(|x-1|\lt3\).",
  s=A(r"\text{(i)}\quad2x-3=\pm5&\Rightarrow x=4\text{ or }x=-1",r"\text{(ii)}\quad-3\lt x-1\lt3&\Rightarrow-2\lt x\lt4")+P(r"\(\boxed{x=-1,4;\ -2\lt x\lt4}\)")),
 dict(id="d39q7",sec="17D",kind="worded",tech="TF",q=r"Sketch \(y=|x^2-4x|\) and hence solve \(|x^2-4x|=3\).",
  s=MODQ+P(r"The parabola \(y=x^2-4x\) dips below the axis on \((0,4)\) with minimum \(-4\); the modulus reflects it to a hump with maximum \(4\) at \(x=2\).")+A(r"x^2-4x=3&\Rightarrow x=2\pm\sqrt7",r"x^2-4x=-3&\Rightarrow(x-1)(x-3)=0")+P(r"\(\boxed{x=2-\sqrt7,\ 1,\ 3,\ 2+\sqrt7}\)")),
 dict(id="d39q8",sec="17A",kind="proof",tech="TF",q=r"Prove that \(\sin^{-1}x+\cos^{-1}x=\frac\pi2\) for \(x\in[-1,1]\).",
  s=P(r"Let \(\theta=\sin^{-1}x\), so \(\theta\in\left[-\frac\pi2,\frac\pi2\right]\) and \(\sin\theta=x\).")+A(r"\cos\left(\tfrac\pi2-\theta\right)&=\sin\theta=x",r"\tfrac\pi2-\theta&\in[0,\pi]")+P(r"Since \(\frac\pi2-\theta\) is in the range of \(\cos^{-1}\), \(\cos^{-1}x=\frac\pi2-\theta\). \(\boxed{\sin^{-1}x+\cos^{-1}x=\tfrac\pi2}\)")),
])

# ---------------- DAY 40: 17E-17H ----------------
W[40] = dict(
summary=r"""
<ul>
<li><b>Locus</b> (17E): let \(P(x,y)\), write the condition with the distance formula, square and simplify.</li>
<li><b>Parabola</b> (17F): points equidistant from a focus and a directrix. Focus \((0,a)\), directrix \(y=-a\): \(x^2=4ay\).</li>
<li><b>Ellipse</b> (17G): \(\dfrac{(x-h)^2}{a^2}+\dfrac{(y-k)^2}{b^2}=1\), centre \((h,k)\), semi-axes \(a\) and \(b\). It is the locus where the sum of distances to two foci is constant, \(2a\), with \(c^2=a^2-b^2\).</li>
<li><b>Hyperbola</b> (17H): \(\dfrac{(x-h)^2}{a^2}-\dfrac{(y-k)^2}{b^2}=1\), asymptotes \(y-k=\pm\frac ba(x-h)\). It is the locus where the difference of distances to two foci is \(2a\).</li>
</ul>""",
examples=[
 dict(q=r"Find the locus of points equidistant from \((0,2)\) and the line \(y=-2\).",
      s=A(r"\sqrt{x^2+(y-2)^2}&=|y+2|",r"x^2+y^2-4y+4&=y^2+4y+4",r"&\boxed{x^2=8y}")),
 dict(q=r"State the centre and the intercepts of \(\dfrac{x^2}{25}+\dfrac{y^2}9=1\).",
      s=P(r"Centre \((0,0)\), \(a=5\), \(b=3\). \(\boxed{(\pm5,0),\ (0,\pm3)}\)")),
],
qs=[
 dict(id="d40q1",sec="17E",kind="drill",tech="TF",q=r"Find the equation of each locus.",
  parts=[r"Points equidistant from \(A(1,2)\) and \(B(3,6)\).",r"Points at distance \(3\) from \((2,-1)\)."],
  s=A(r"\text{a}\quad(x-1)^2+(y-2)^2&=(x-3)^2+(y-6)^2",r"-2x-4y+5&=-6x-12y+45",r"4x+8y&=40\Rightarrow\boxed{x+2y=10}",r"\text{b}\quad&\boxed{(x-2)^2+(y+1)^2=9}")),
 dict(id="d40q2",sec="17E",kind="worded",tech="TF",q=r"Point \(P\) moves so that its distance from \(A(0,0)\) is twice its distance from \(B(3,0)\). Find and describe the locus of \(P\).",
  s=A(r"x^2+y^2&=4\left[(x-3)^2+y^2\right]",r"0&=3x^2+3y^2-24x+36",r"x^2-8x+y^2+12&=0",r"&\boxed{(x-4)^2+y^2=4}")+P(r"A circle with centre \((4,0)\) and radius \(2\).")),
 dict(id="d40q3",sec="17F",kind="worded",tech="TF",q=r"",
  parts=[r"Find the equation of the parabola with focus \((0,3)\) and directrix \(y=-3\).",r"State the focus and directrix of \(y^2=8x\)."],
  s=A(r"\text{a}\quad x^2+(y-3)^2&=(y+3)^2\Rightarrow\boxed{x^2=12y}",r"\text{b}\quad y^2&=4(2)x\Rightarrow\boxed{\text{focus }(2,0),\ x=-2}")),
 dict(id="d40q4",sec="17F",kind="worded",tech="TF",q=r"A parabola has vertex \((1,2)\) and focus \((1,4)\). Find its equation and its directrix.",
  s=A(r"a&=4-2=2&&\text{vertex to focus}",r"\text{directrix}&:y=2-2=0",r"(x-1)^2&=4(2)(y-2)")+P(r"\(\boxed{(x-1)^2=8(y-2),\ \text{directrix }y=0}\)")),
 dict(id="d40q5",sec="17G",kind="drill",tech="TF",q=r"For the ellipse \(\dfrac{(x-1)^2}{16}+\dfrac{(y+2)^2}9=1\):",
  parts=[r"State the centre and the lengths of the semi-axes.",r"State the four vertices (ends of the axes)."],
  s=A(r"\text{a}\quad&\text{centre }(1,-2),\ a=4,\ b=3",r"\text{b}\quad&(-3,-2),\ (5,-2),\ (1,1),\ (1,-5)")+P(r"\(\boxed{\text{as above}}\)")),
 dict(id="d40q6",sec="17G",kind="worded",tech="TF",q=r"Show that \(4x^2+9y^2-16x+18y-11=0\) is an ellipse, and find its centre and semi-axes.",
  s=A(r"4(x^2-4x)+9(y^2+2y)&=11",r"4(x-2)^2-16+9(y+1)^2-9&=11",r"4(x-2)^2+9(y+1)^2&=36",r"\frac{(x-2)^2}9+\frac{(y+1)^2}4&=1")+P(r"\(\boxed{\text{centre }(2,-1),\ a=3,\ b=2}\)")),
 dict(id="d40q7",sec="17G",kind="worded",tech="TF",q=r"A point moves so that the sum of its distances from \((-4,0)\) and \((4,0)\) is \(10\). Find the Cartesian equation of its path.",
  s=A(r"2a&=10\Rightarrow a=5,\quad c=4",r"b^2&=a^2-c^2=9")+P(r"\(\boxed{\frac{x^2}{25}+\frac{y^2}9=1}\)")),
 dict(id="d40q8",sec="17H",kind="drill",tech="TF",q=r"For the hyperbola \(\dfrac{x^2}{16}-\dfrac{y^2}9=1\):"+HYP,
  parts=[r"State the vertices.",r"State the equations of the asymptotes."],
  s=A(r"\text{a}\quad&\boxed{(\pm4,0)}",r"\text{b}\quad&\boxed{y=\pm\tfrac34x}")),
 dict(id="d40q9",sec="17H",kind="worded",tech="TF",q=r"For \(\dfrac{(y-1)^2}4-\dfrac{(x+2)^2}9=1\), state the centre, the vertices and the asymptotes.",
  s=A(r"\text{centre}&\ (-2,1),\quad\text{opens up and down}",r"\text{vertices}&\ (-2,1\pm2)=(-2,3),\ (-2,-1)",r"y-1&=\pm\tfrac23(x+2)")+P(r"\(\boxed{\text{as above}}\)")),
])
W[40]["qs"][2]["q"] = r"Parabolas from focus and directrix."

# ---------------- DAY 41: 17I-17K ----------------
W[41] = dict(
summary=r"""
<ul>
<li><b>Parametric equations</b> (17I): \(x=f(t)\), \(y=g(t)\). To get a Cartesian equation, eliminate \(t\) by solving for \(t\), or use an identity such as \(\cos^2t+\sin^2t=1\) or \(\sec^2t-\tan^2t=1\). The domain of \(t\) can restrict the graph to part of a curve.</li>
<li><b>Polar coordinates</b> (17J): \(x=r\cos\theta\), \(y=r\sin\theta\), \(r^2=x^2+y^2\), \(\tan\theta=\frac yx\) (choose the quadrant carefully).</li>
<li><b>Polar graphs</b> (17K): tabulate \(r\) for key \(\theta\), or convert to Cartesian form. A negative \(r\) is plotted in the opposite direction.</li>
</ul>""",
examples=[
 dict(q=r"Find the Cartesian equation of \(x=2\cos t,\ y=3\sin t\).",
      s=A(r"\left(\tfrac x2\right)^2+\left(\tfrac y3\right)^2&=\cos^2t+\sin^2t=1")+P(r"\(\boxed{\frac{x^2}4+\frac{y^2}9=1}\)")),
 dict(q=r"Convert the polar point \(\left(2,\frac{2\pi}3\right)\) to Cartesian coordinates.",
      s=A(r"x&=2\cos\tfrac{2\pi}3=-1,\quad y=2\sin\tfrac{2\pi}3=\sqrt3")+P(r"\(\boxed{(-1,\sqrt3)}\)")),
],
qs=[
 dict(id="d41q1",sec="17J",kind="drill",tech="TF",q=r"Convert.",
  parts=[r"Polar \(\left(4,\frac\pi6\right)\) to Cartesian.",r"Polar \(\left(3,-\frac\pi2\right)\) to Cartesian.",r"Cartesian \((-1,-1)\) to polar, with \(\theta\in(-\pi,\pi]\)."],
  s=A(r"\text{a}\quad&\left(4\cdot\tfrac{\sqrt3}2,\ 4\cdot\tfrac12\right)=\boxed{(2\sqrt3,2)}",r"\text{b}\quad&\boxed{(0,-3)}",r"\text{c}\quad r&=\sqrt2,\ \theta=-\tfrac{3\pi}4&&\text{Q3}",r"&\boxed{\left(\sqrt2,-\tfrac{3\pi}4\right)}")),
 dict(id="d41q2",sec="17I",kind="worded",tech="TF",q=r"Find the Cartesian equation of \(x=1+2t,\ y=3-t\) and describe the graph.",
  s=A(r"t&=\tfrac{x-1}2",r"y&=3-\tfrac{x-1}2",r"&\boxed{x+2y=7}")+P(r"A straight line.")),
 dict(id="d41q3",sec="17I",kind="worded",tech="TF",q=r"A curve is given by \(x=3\cos t+1,\ y=2\sin t-1\). Find its Cartesian equation, and describe the part traced for \(t\in[0,\pi]\).",
  s=A(r"\cos t&=\tfrac{x-1}3,\quad\sin t=\tfrac{y+1}2",r"&\boxed{\frac{(x-1)^2}9+\frac{(y+1)^2}4=1}")+P(r"For \(t\in[0,\pi]\), \(\sin t\ge0\), so \(y\ge-1\): the upper half of the ellipse, traced from \((4,-1)\) to \((-2,-1)\).")),
 dict(id="d41q4",sec="17I",kind="worded",tech="TF",q=r"Show that \(x=\sec t,\ y=\tan t\) with \(t\in\left(-\frac\pi2,\frac\pi2\right)\) traces one branch of a hyperbola. Which branch?",
  s=A(r"\sec^2t-\tan^2t&=1\Rightarrow\boxed{x^2-y^2=1}",r"\cos t&\gt0\Rightarrow x=\sec t\ge1")+P(r"The right-hand branch.")),
 dict(id="d41q5",sec="17I",kind="worded",tech="TF",q=r"A ball's position after \(t\) seconds is \(x=20t\), \(y=15t-5t^2\) (metres). Find the Cartesian equation of its path, how far away it lands, and its maximum height.",
  s=A(r"t&=\tfrac x{20}\Rightarrow y=\tfrac{3x}4-\tfrac{x^2}{80}",r"y=0&\Rightarrow t=3,\ x=60",r"\text{max at }t&=\tfrac{15}{10}=1.5:\ y=22.5-11.25=11.25")+P(r"\(\boxed{y=\tfrac34x-\tfrac{x^2}{80};\ 60\text{ m};\ 11.25\text{ m}}\)")),
 dict(id="d41q6",sec="17J",kind="drill",tech="TF",q=r"Write each polar equation in Cartesian form.",
  parts=[r"\(r=4\)",r"\(r=2\sec\theta\)",r"\(r=6\cos\theta\)"],
  s=A(r"\text{a}\quad&\boxed{x^2+y^2=16}",r"\text{b}\quad r\cos\theta&=2\Rightarrow\boxed{x=2}",r"\text{c}\quad r^2&=6r\cos\theta\Rightarrow x^2+y^2=6x\Rightarrow\boxed{(x-3)^2+y^2=9}")),
 dict(id="d41q7",sec="17J",kind="worded",tech="TF",q=r"Write \(x^2+y^2-4y=0\) in polar form and describe the curve.",
  s=A(r"r^2-4r\sin\theta&=0",r"&\boxed{r=4\sin\theta}")+P(r"A circle with centre \((0,2)\) and radius \(2\), traced once for \(\theta\in[0,\pi]\).")),
 dict(id="d41q8",sec="17K",kind="worded",tech="TF",q=r"Sketch the cardioid \(r=2(1+\cos\theta)\) by tabulating \(r\) at \(\theta=0,\frac\pi2,\pi,\frac{3\pi}2\), and state its greatest distance from the pole.",
  s=A(r"\theta=0&:r=4\quad(4,0)",r"\theta=\tfrac\pi2&:r=2\quad(0,2)",r"\theta=\pi&:r=0\quad\text{pole}",r"\theta=\tfrac{3\pi}2&:r=2\quad(0,-2)")+CARD+P(r"\(\boxed{\text{max distance }4\text{ at }\theta=0}\)")),
 dict(id="d41q9",sec="17K",kind="worded",tech="TF",q=r"Describe the graph of \(r=2\sin2\theta\) for \(\theta\in[0,2\pi]\): how many petals, their length, and the directions of their tips.",
  s=ROSE+P(r"\(|r|\) reaches \(2\) when \(2\theta=\frac\pi2+k\pi\), i.e. \(\theta=\frac\pi4,\frac{3\pi}4,\frac{5\pi}4,\frac{7\pi}4\). On \(\left(\frac\pi2,\pi\right)\), \(r\lt0\), so that petal is drawn in the opposite (4th) quadrant, and similarly for the others. \(\boxed{4\text{ petals of length }2,\ \text{tips along }y=\pm x}\)")),
])

# ---------------- DAY 42: consolidation ----------------
W[42] = dict(
summary=r"""<p>Redo your flagged questions above, then do this mixed set on identities and graphs.</p>""",
examples=[],
qs=[
 dict(id="d42q1",sec="17A",kind="drill",tech="TF",q=r"Evaluate \(\tan^{-1}\sqrt3+\cos^{-1}0\).",s=A(r"&=\tfrac\pi3+\tfrac\pi2=\boxed{\tfrac{5\pi}6}")),
 dict(id="d42q2",sec="16B",kind="drill",tech="TF",q=r"Evaluate \(\sin15^\circ\cos15^\circ\) exactly.",s=A(r"&=\tfrac12\sin30^\circ=\boxed{\tfrac14}")),
 dict(id="d42q3",sec="17D",kind="worded",tech="TF",q=r"Solve \(|x+2|=2x-1\).",
  s=A(r"x+2=2x-1&\Rightarrow x=3\quad(2x-1=5\ge0\ \checkmark)",r"-(x+2)=2x-1&\Rightarrow x=-\tfrac13\quad(2x-1\lt0,\ \text{reject})")+P(r"\(\boxed{x=3}\)")),
 dict(id="d42q4",sec="15D",kind="worded",tech="TF",q=r"A triangle has sides \(5\), \(5\) and \(6\). Use the cosine rule to find the exact sine of the angle between the two equal sides, and hence the area.",
  s=A(r"\cos\theta&=\frac{25+25-36}{50}=\tfrac7{25}",r"\sin\theta&=\tfrac{24}{25}",r"\text{Area}&=\tfrac12(5)(5)\tfrac{24}{25}=\boxed{12}")),
 dict(id="d42q5",sec="17I",kind="worded",tech="TF",q=r"Eliminate the parameter from \(x=t^2,\ y=t^3\), and explain why the graph has no part with \(x\lt0\).",
  s=A(r"y^2&=t^6=(t^2)^3=x^3")+P(r"\(x=t^2\ge0\) for every \(t\). \(\boxed{y^2=x^3,\ x\ge0}\)")),
 dict(id="d42q6",sec="16C",kind="worded",tech="TF",q=r"Write \(\cos x-\sin x\) as \(\sqrt2\cos(x+\alpha)\) and solve \(\cos x-\sin x=1\) for \(x\in[0,2\pi]\).",
  s=A(r"\sqrt2\cos(x+\alpha)&=\sqrt2\cos x\cos\alpha-\sqrt2\sin x\sin\alpha\Rightarrow\alpha=\tfrac\pi4",r"\cos\left(x+\tfrac\pi4\right)&=\tfrac1{\sqrt2}",r"x+\tfrac\pi4&=\tfrac\pi4,\ \tfrac{7\pi}4,\ \tfrac{9\pi}4",r"x&=\boxed{0,\ \tfrac{3\pi}2,\ 2\pi}")),
])
