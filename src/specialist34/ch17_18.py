# Specialist 3&4 lessons 54-58: whole-course revision, two timed practice exams, final redo.
# Same conventions as ch01_03.py. Exams use timed=N: their question minutes add up to N.
from ch01_03 import A, P, CAS
from ch15_16 import Phi, zq

W = {}

# ---------------- Lesson 54: Mixed revision, Unit 3 chapters ----------------
W[54] = dict(
summary=r"""<p>Mixed revision of the Unit 3 chapters: logic and proof, circular functions, complex numbers, differentiation, integration techniques and their applications. Do it without notes, then mark it and flag what you got wrong.</p>""",
examples=[],
qs=[
 dict(id="d54q1",sec="2E",kind="proof",tech="TF",q=r"Prove by induction that \(7^n-1\) is divisible by 6 for every natural number \(n\).",
  chk=[("(7**1-1)%6","0"),("expand(7*(6*w+1)-1)","42*w+6")],
  s=P(r"Base case \(n=1\): \(7^1-1=6\), which is divisible by \(6\). True.")+
    P(r"Assume \(7^k-1=6w\) for some integer \(w\). Then \(7^k=6w+1\), and")+
    A(r"7^{k+1}-1&=7\cdot7^k-1",
      r"&=7(6w+1)-1&&\text{assumption}",
      r"&=42w+6",
      r"&=6(7w+1)")+
    P(r"\(7w+1\) is an integer, so \(7^{k+1}-1\) is divisible by \(6\). By induction the result holds for all \(n\in\mathbb N\). \(\blacksquare\)")),
 dict(id="d54q2",sec="3C",kind="worded",tech="TF",q=r"Solve \(\sec^2x=4\) for \(x\in[0,\pi]\), \(x\ne\frac\pi2\).",
  chk=[("[1/cos(v)**2 for v in (pi/3,2*pi/3)]","[4,4]")],
  s=A(r"\cos^2x&=\tfrac14&&\text{$\sec x=\frac1{\cos x}$}",
      r"\cos x&=\pm\tfrac12",
      r"\cos x=\tfrac12:\ x&=\tfrac\pi3",
      r"\cos x=-\tfrac12:\ x&=\tfrac{2\pi}3&&\text{second quadrant}",
      r"&\boxed{x=\tfrac\pi3,\ \tfrac{2\pi}3}")),
 dict(id="d54q3",sec="6E",kind="worded",tech="TF",q=r"Given that \(z=1-i\) is a root of \(z^3-4z^2+6z-4=0\), find the other roots.",
  chk=[("factor(w**3-4*w**2+6*w-4,extension=I)","(w-2)*(w-1-I)*(w-1+I)")],
  s=P(r"The coefficients are real, so \(1+i\) is also a root (conjugate root theorem).")+
    A(r"(z-(1-i))(z-(1+i))&=(z-1)^2-i^2",
      r"&=z^2-2z+2&&\text{a quadratic factor}",
      r"z^3-4z^2+6z-4&=(z^2-2z+2)(z-2)&&\text{constant: $2\times(-2)=-4$}",
      r"z-2&=0",
      r"z&=2",
      r"&\boxed{z=1+i,\ 2}")),
 dict(id="d54q4",sec="6G",kind="worded",tech="TF",q=r"Sketch \(\{z:|z-2i|\le2\}\cap\{z:\operatorname{Re}(z)\ge0\}\) and find its area.",
  chk=[("pi*4/2","2*pi")],
  s=P(r"\(|z-2i|\le2\) is the disc with centre \(2i\) and radius \(2\). \(\operatorname{Re}(z)\ge0\) keeps the part on or to the right of the imaginary axis. The axis passes through the centre, so the region is the right half of the disc.")+
    A(r"\text{Area}&=\tfrac12\pi(2)^2",
      r"&=\boxed{2\pi}")),
 dict(id="d54q5",sec="8F",kind="worded",tech="TF",q=r"Water drains from a cone (vertex down) of height 12 cm and radius 4 cm at 2 cm³/s. How fast is the depth falling when it's 6 cm?",
  chk=[("(2/(pi*h**2/9)).subs(h,6)","1/(2*pi)")],
  s=A(r"\frac rh&=\frac4{12}&&\text{similar triangles}",
      r"r&=\tfrac h3",
      r"V&=\tfrac13\pi r^2h",
      r"&=\frac{\pi h^3}{27}",
      r"\frac{dV}{dh}&=\frac{\pi h^2}9",
      r"\text{At }h=6:\ \frac{dV}{dh}&=4\pi",
      r"\frac{dh}{dt}&=\frac{dh}{dV}\times\frac{dV}{dt}&&\text{chain rule, $\frac{dV}{dt}=-2$}",
      r"&=\frac1{4\pi}\times(-2)",
      r"&=-\frac1{2\pi}")+
    P(r"\(\boxed{\text{falling at }\tfrac1{2\pi}\text{ cm/s}}\)")),
 dict(id="d54q6",sec="9H",kind="worded",tech="TF",q=r"Evaluate \(\displaystyle\int_0^{\pi}x\sin x\,dx\).",
  chk=[("integrate(x*sin(x),(x,0,pi))","pi")],
  s=P(r"Use integration by parts with \(u=x\) and \(\dfrac{dv}{dx}=\sin x\), so \(v=-\cos x\).")+
    A(r"\int_0^\pi x\sin x\,dx&=\left[-x\cos x\right]_0^\pi+\int_0^\pi\cos x\,dx",
      r"&=(\pi-0)+\left[\sin x\right]_0^\pi",
      r"&=\pi+0",
      r"&=\boxed{\pi}")),
 dict(id="d54q7",sec="10D",kind="ext",tech="CAS",min=20,q=r"Let \(f(x)=\dfrac{4}{x^2+4}\).",
  parts=[r"Show that \(f''(x)=\dfrac{8(3x^2-4)}{(x^2+4)^3}\) and find the exact coordinates of the points of inflection.", r"Find the exact area between the graph of \(f\), the \(x\)-axis and the lines \(x=\pm2\).", r"The same region is rotated about the \(x\)-axis. Find the volume, correct to three decimal places."],
  chk=[("simplify(diff(4/(m**2+4),m,2)-8*(3*m**2-4)/(m**2+4)**3)","0"),("4/(Rational(4,3)+4)","Rational(3,4)"),("integrate(4/(m**2+4),(m,-2,2))","pi"),("(pi*Integral(16/(m**2+4)**2,(m,-2,2))).evalf()","8.076")],
  s=P(r"<b>a.</b>")+
    A(r"f(x)&=4(x^2+4)^{-1}",
      r"f'(x)&=\frac{-8x}{(x^2+4)^2}&&\text{chain rule}",
      r"f''(x)&=\frac{-8(x^2+4)^2+8x\cdot4x(x^2+4)}{(x^2+4)^4}&&\text{quotient rule}",
      r"&=\frac{-8(x^2+4)+32x^2}{(x^2+4)^3}",
      r"&=\frac{8(3x^2-4)}{(x^2+4)^3}")+
    P(r"as required. For points of inflection, solve \(f''(x)=0\).")+
    A(r"3x^2-4&=0",
      r"x&=\pm\tfrac2{\sqrt3}",
      r"f\left(\pm\tfrac2{\sqrt3}\right)&=\frac4{\frac43+4}",
      r"&=\tfrac34")+
    P(r"\(f''(x)\) changes sign at both values, so both are points of inflection.")+
    A(r"&\boxed{\left(\pm\tfrac{2}{\sqrt3},\ \tfrac34\right)}")+
    P(r"<b>b.</b>")+
    A(r"\text{area}&=\int_{-2}^2\frac4{x^2+4}\,dx&&\text{$f(x)\gt0$}",
      r"&=2\int_{-2}^2\frac2{x^2+2^2}\,dx",
      r"&=2\left[\tan^{-1}\tfrac x2\right]_{-2}^2",
      r"&=2\left(\tfrac\pi4+\tfrac\pi4\right)",
      r"&=\boxed{\pi}")+
    P(r"<b>c.</b>")+
    A(r"V&=\pi\int_{-2}^2\left(f(x)\right)^2dx",
      r"&=\pi\int_{-2}^2\frac{16}{(x^2+4)^2}\,dx",
      r"&\approx\boxed{8.076}&&\text{CAS}")),
])

# ---------------- Lesson 55: Mixed revision, Unit 4 chapters ----------------
W[55] = dict(
summary=r"""<p>Mixed revision of the Unit 4 chapters: vectors, lines and planes, differential equations, kinematics, vector calculus and statistics. Do it without notes, then mark it and flag what you got wrong.</p>""",
examples=[],
qs=[
 dict(id="d55q1",sec="4D",kind="worded",tech="TF",q=r"Find the vector resolute of \(\boldsymbol a=3\boldsymbol i+\boldsymbol j-2\boldsymbol k\) in the direction of \(\boldsymbol b=\boldsymbol i+2\boldsymbol j+2\boldsymbol k\).",
  chk=[("Matrix([3,1,-2]).dot(Matrix([1,2,2]))/9*Matrix([1,2,2])","Matrix([Rational(1,9),Rational(2,9),Rational(2,9)])")],
  s=A(r"\boldsymbol a\cdot\boldsymbol b&=(3)(1)+(1)(2)+(-2)(2)",
      r"&=1",
      r"|\boldsymbol b|^2&=1+4+4",
      r"&=9",
      r"\text{vector resolute}&=\frac{\boldsymbol a\cdot\boldsymbol b}{|\boldsymbol b|^2}\,\boldsymbol b")+
    P(r"\(\boxed{\tfrac19(\boldsymbol i+2\boldsymbol j+2\boldsymbol k)}\)")),
 dict(id="d55q2",sec="5C",kind="worded",tech="TF",q=r"Find the Cartesian equation of the plane through \(A(1,0,2)\), \(B(2,1,0)\) and \(C(0,1,1)\).",
  chk=[("(Matrix([1,1,-2]).cross(Matrix([-1,1,-1])))","Matrix([1,3,2])"),("[1*p+3*q+2*s for (p,q,s) in ((1,0,2),(2,1,0),(0,1,1))]","[5,5,5]")],
  s=A(r"\overrightarrow{AB}&=\boldsymbol i+\boldsymbol j-2\boldsymbol k",
      r"\overrightarrow{AC}&=-\boldsymbol i+\boldsymbol j-\boldsymbol k",
      r"\boldsymbol n&=\overrightarrow{AB}\times\overrightarrow{AC}",
      r"&=(-1+2)\boldsymbol i-(-1-2)\boldsymbol j+(1+1)\boldsymbol k",
      r"&=\boldsymbol i+3\boldsymbol j+2\boldsymbol k",
      r"x+3y+2z&=1+3(0)+2(2)&&\text{through $A(1,0,2)$}",
      r"&\boxed{x+3y+2z=5}")+
    P(r"Check with \(B\): \(2+3+0=5\).")),
 dict(id="d55q3",sec="11F",kind="worded",tech="TF",q=r"Solve \(\dfrac{dy}{dx}=\dfrac{2x}{y+1}\), \(y(0)=1\), \(y\gt-1\), giving \(y\) in terms of \(x\).",
  chk=[("simplify(diff(-1+sqrt(2*x**2+4),x)-2*x/sqrt(2*x**2+4))","0")],
  s=A(r"\int(y+1)\,dy&=\int2x\,dx&&\text{separate the variables}",
      r"\tfrac12(y+1)^2&=x^2+c",
      r"\tfrac12(2)^2&=0+c&&\text{$y(0)=1$}",
      r"c&=2",
      r"(y+1)^2&=2x^2+4",
      r"y+1&=\sqrt{2x^2+4}&&\text{$y\gt-1$}",
      r"&\boxed{y=-1+\sqrt{2x^2+4}}")),
 dict(id="d55q4",sec="12D",kind="worded",tech="TF",q=r"A particle has \(a=-2v\), \(v(0)=6\), \(x(0)=0\). Find \(v\) in terms of \(x\) and the limiting position.",
  chk=[("6-2*3","0")],
  s=A(r"v\frac{dv}{dx}&=-2v&&\text{$a=v\frac{dv}{dx}$}",
      r"\frac{dv}{dx}&=-2",
      r"v&=-2x+c",
      r"6&=0+c&&\text{$v=6$ when $x=0$}",
      r"v&=6-2x")+
    P(r"The particle slows down as \(v\to0\).")+
    A(r"6-2x&=0",
      r"x&=3")+
    P(r"So \(\boxed{x\to3}\).")),
 dict(id="d55q5",sec="13D",kind="worded",tech="TF",q=r"A particle has \(\boldsymbol r(t)=(t^2-1)\boldsymbol i+2t\,\boldsymbol j\). Find the Cartesian equation of its path and the minimum speed.",
  chk=[("expand(y**2/4-1)","y**2/4-1"),("Matrix([0,2]).norm()","2")],
  s=A(r"t&=\tfrac y2&&\text{from $y=2t$}",
      r"x&=\left(\tfrac y2\right)^2-1",
      r"&=\tfrac{y^2}4-1",
      r"\boldsymbol v&=2t\,\boldsymbol i+2\boldsymbol j",
      r"|\boldsymbol v|&=\sqrt{4t^2+4}")+
    P(r"\(4t^2+4\) is least when \(t=0\).")+
    A(r"|\boldsymbol v(0)|&=\sqrt4",
      r"&=2")+
    P(r"\(\boxed{\text{min speed }2\text{ at }t=0}\)")),
 dict(id="d55q6",sec="15C",kind="worded",tech="CAS",q=r"Parcel masses are \(N(2.5,0.4^2)\) kg. A courier van takes 40 parcels. Find the probability the total exceeds 102 kg, correct to four decimal places.",
  chk=[("1-"+Phi("2/(0.4*sqrt(40))")+".evalf()","0.2146")],
  s=P(r"Let \(T\) be the total mass of \(40\) independent parcels.")+
    A(r"\mathrm E(T)&=40\times2.5",
      r"&=100",
      r"\mathrm{Var}(T)&=40\times0.4^2",
      r"&=6.4",
      r"\Pr(T\gt102)&=\Pr\left(Z\gt\tfrac{102-100}{\sqrt{6.4}}\right)",
      r"&\approx\boxed{0.2146}")),
 dict(id="d55q7",sec="16B",kind="ext",tech="CAS",min=20,q=r"A supplier claims mean battery capacity is 3000 mAh with sd 120 mAh. A sample of 36 has mean 2955 mAh.",
  parts=[r"Test the claim against \(H_1:\mu\lt3000\) at the 5% level: give the p-value correct to four decimal places.", r"Find an approximate 95% confidence interval for \(\mu\), correct to one decimal place.", r"If the true mean is 2950, find the probability of a type II error for this test, correct to four decimal places."],
  chk=[(Phi("-45/20")+".evalf()","0.0122"),("2955-Rational(196,100)*20","2915.8"),("2955+Rational(196,100)*20","2994.2"),("1-"+Phi("(3000-20*"+zq("0.95")+"-2950)/20")+".evalf()","0.1962")],
  s=P(r"<b>a.</b>")+
    A(r"H_0:\ \mu&=3000",
      r"H_1:\ \mu&\lt3000",
      r"\mathrm{sd}(\bar X)&=\frac{120}{\sqrt{36}}",
      r"&=20",
      r"p&=\Pr\left(Z\le\tfrac{2955-3000}{20}\right)",
      r"&=\Pr(Z\le-2.25)",
      r"&\approx\boxed{0.0122}")+
    P(r"\(p\lt0.05\), so reject \(H_0\). There's evidence that the mean capacity is below the claimed \(3000\) mAh.")+
    P(r"<b>b.</b>")+
    A(r"2955\pm1.96(20)&=2955\pm39.2",
      r"&=\boxed{(2915.8,\ 2994.2)}")+
    P(r"<b>c.</b>")+
    P(r"Find the critical value first.")+
    A(r"3000-1.6449(20)&\approx2967.1")+
    P(r"\(H_0\) is rejected when \(\bar x\lt2967.1\). A type II error is not rejecting it when \(\mu=2950\).")+
    A(r"\Pr(\bar X\ge2967.1\mid\mu=2950)&=\Pr\left(Z\ge\tfrac{2967.1-2950}{20}\right)",
      r"&=\Pr(Z\ge0.855)",
      r"&\approx\boxed{0.1962}")),
])

# ---------------- Lesson 56: Practice Exam 1 (technology-free, 60 minutes) ----------------
W[56] = dict(timed=60,
summary=r"""<p>Technology-free, 1 hour, no notes (just the formula sheet). Set a timer and do every question before you look at any solution. Then mark it, and flag each question you lost marks on: they go to the redo pile for lesson 58.</p>""",
examples=[],
qs=[
 dict(id="d56q1",sec="6F",kind="worded",tech="TF",min=6,q=r"Express \(\dfrac{(1+i)^6}{(\sqrt3-i)^2}\) in the form \(r\operatorname{cis}\theta\), \(\theta\in(-\pi,\pi]\).",
  chk=[("expand_complex(simplify((1+I)**6/(sqrt(3)-I)**2))","sqrt(3)-I")],
  s=A(r"1+i&=\sqrt2\operatorname{cis}\tfrac\pi4",
      r"(1+i)^6&=(\sqrt2)^6\operatorname{cis}\tfrac{6\pi}4&&\text{De Moivre's theorem}",
      r"&=8\operatorname{cis}\tfrac{3\pi}2",
      r"\sqrt3-i&=2\operatorname{cis}\left(-\tfrac\pi6\right)",
      r"(\sqrt3-i)^2&=4\operatorname{cis}\left(-\tfrac\pi3\right)",
      r"\frac{(1+i)^6}{(\sqrt3-i)^2}&=\tfrac84\operatorname{cis}\left(\tfrac{3\pi}2+\tfrac\pi3\right)&&\text{subtract arguments}",
      r"&=2\operatorname{cis}\tfrac{11\pi}6",
      r"&=\boxed{2\operatorname{cis}\left(-\tfrac\pi6\right)}&&\text{principal argument}")),
 dict(id="d56q2",sec="9G",kind="worded",tech="TF",min=6,q=r"Find \(\displaystyle\int\frac{x+5}{x^2+x-2}\,dx\).",
  chk=[("apart((x+5)/(x**2+x-2),x)","2/(x-1)-1/(x+2)")],
  s=A(r"\frac{x+5}{(x-1)(x+2)}&=\frac A{x-1}+\frac B{x+2}&&\text{factorise first}",
      r"x+5&=A(x+2)+B(x-1)",
      r"x=1:\ 6&=3A",
      r"A&=2",
      r"x=-2:\ 3&=-3B",
      r"B&=-1",
      r"\int\frac{x+5}{x^2+x-2}\,dx&=\int\left(\frac2{x-1}-\frac1{x+2}\right)dx",
      r"&\boxed{2\ln|x-1|-\ln|x+2|+c}")),
 dict(id="d56q3",sec="8I",kind="worded",tech="TF",min=7,q=r"Find the gradient of the curve \(xe^y+y^2=1\) at the point \((1,0)\).",
  chk=[("idiff(x*exp(y)+y**2-1,y,x).subs({x:1,y:0})","-1")],
  s=A(r"e^y+xe^y\frac{dy}{dx}+2y\frac{dy}{dx}&=0&&\text{implicit, product rule on $xe^y$}")+
    P(r"Substitute \(x=1\) and \(y=0\).")+
    A(r"1+\frac{dy}{dx}+0&=0",
      r"\frac{dy}{dx}&=\boxed{-1}")),
 dict(id="d56q4",sec="5B",kind="worded",tech="TF",min=7,q=r"Find the shortest distance from \(P(2,1,3)\) to the line \(\boldsymbol r=\boldsymbol i+t(\boldsymbol i+\boldsymbol j-\boldsymbol k)\).",
  chk=[("Matrix([1,1,3]).cross(Matrix([1,1,-1])).norm()/Matrix([1,1,-1]).norm()","4*sqrt(6)/3")],
  s=P(r"The line passes through \(A(1,0,0)\) with direction \(\boldsymbol d=\boldsymbol i+\boldsymbol j-\boldsymbol k\).")+
    A(r"\overrightarrow{AP}&=\boldsymbol i+\boldsymbol j+3\boldsymbol k",
      r"\overrightarrow{AP}\times\boldsymbol d&=(-1-3)\boldsymbol i-(-1-3)\boldsymbol j+(1-1)\boldsymbol k",
      r"&=-4\boldsymbol i+4\boldsymbol j",
      r"|\overrightarrow{AP}\times\boldsymbol d|&=\sqrt{16+16}",
      r"&=4\sqrt2",
      r"d&=\frac{|\overrightarrow{AP}\times\boldsymbol d|}{|\boldsymbol d|}&&\text{distance from a point to a line}",
      r"&=\frac{4\sqrt2}{\sqrt3}",
      r"&=\boxed{\tfrac{4\sqrt6}3}")),
 dict(id="d56q5",sec="9D",kind="worded",tech="TF",min=8,q=r"Using a suitable substitution, evaluate \(\displaystyle\int_0^{\pi/2}\sin^3x\cos^2x\,dx\).",
  chk=[("integrate(sin(x)**3*cos(x)**2,(x,0,pi/2))","Rational(2,15)")],
  s=A(r"\sin^3x\cos^2x&=(1-\cos^2x)\cos^2x\sin x&&\text{split off one $\sin x$}")+
    P(r"Let \(u=\cos x\), so \(du=-\sin x\,dx\). When \(x=0\), \(u=1\); when \(x=\frac\pi2\), \(u=0\).")+
    A(r"\int_0^{\pi/2}\sin^3x\cos^2x\,dx&=-\int_1^0(1-u^2)u^2\,du",
      r"&=\int_0^1(u^2-u^4)\,du",
      r"&=\left[\tfrac{u^3}3-\tfrac{u^5}5\right]_0^1",
      r"&=\tfrac13-\tfrac15",
      r"&=\boxed{\tfrac2{15}}")),
 dict(id="d56q6",sec="11F",kind="worded",tech="TF",min=8,q=r"Solve \(\dfrac{dy}{dx}=\dfrac{y^2}{x^2}\), given \(y(1)=\tfrac12\), giving \(y\) in terms of \(x\).",
  chk=[("simplify(diff(x/(x+1),x)-(x/(x+1))**2/x**2)","0")],
  s=A(r"\int y^{-2}\,dy&=\int x^{-2}\,dx&&\text{separate the variables}",
      r"-\frac1y&=-\frac1x+c",
      r"-2&=-1+c&&\text{$y=\frac12$ when $x=1$}",
      r"c&=-1",
      r"\frac1y&=\frac1x+1",
      r"\frac1y&=\frac{1+x}x",
      r"&\boxed{y=\frac{x}{x+1}}")),
 dict(id="d56q7",sec="2E",kind="proof",tech="TF",min=9,q=r"Prove by induction that \(\displaystyle\sum_{k=1}^{n}k\cdot k!=(n+1)!-1\) for all \(n\in\mathbb N\).",
  chk=[("summation(k*factorial(k),(k,1,5))","factorial(6)-1")],
  s=P(r"Base case \(n=1\): the left side is \(1\cdot1!=1\) and the right side is \(2!-1=1\). True.")+
    P(r"Assume \(\displaystyle\sum_{k=1}^{m}k\cdot k!=(m+1)!-1\) for some \(m\in\mathbb N\). Then")+
    A(r"\sum_{k=1}^{m+1}k\cdot k!&=\sum_{k=1}^{m}k\cdot k!+(m+1)(m+1)!",
      r"&=(m+1)!-1+(m+1)(m+1)!&&\text{assumption}",
      r"&=(m+1)!\,(1+m+1)-1",
      r"&=(m+2)(m+1)!-1",
      r"&=(m+2)!-1")+
    P(r"This is the statement for \(n=m+1\). By induction it holds for all \(n\in\mathbb N\). \(\blacksquare\)")),
 dict(id="d56q8",sec="16A",kind="worded",tech="TF",min=9,q=r"A random sample of 100 has \(\bar x=24\). The population sd is 5. Using \(z=1.96\), find an approximate 95% confidence interval for \(\mu\). Then state whether a two-tail test at the 5% level would reject \(H_0:\mu=25\), with a reason.",
  chk=[("24-Rational(196,100)*Rational(5,10)","23.02"),("24+Rational(196,100)*Rational(5,10)","24.98")],
  s=A(r"\bar x\pm1.96\frac\sigma{\sqrt n}&=24\pm1.96\times\frac5{\sqrt{100}}",
      r"&=24\pm0.98",
      r"&=\boxed{(23.02,\ 24.98)}")+
    P(r"A two-tail test at the \(5\%\) level rejects any value of \(\mu\) outside the \(95\%\) confidence interval. \(25\gt24.98\), so it's outside.")+
    P(r"\(\boxed{\text{reject }H_0}\)")),
])

# ---------------- Lesson 57: Practice Exam 2 (technology-active, 120 minutes) ----------------
W[57] = dict(timed=120,
summary=r"""<p>Technology-active, 2 hours, with CAS and the formula sheet. Section A is 10 multiple-choice questions (about 4 minutes each); Section B is four extended-response questions (about 20 minutes each). Do it in one sitting, mark it, and flag what you lost marks on.</p>""",
examples=[],
qs=[
 dict(id="d57q1",sec="3C",kind="mc",tech="CAS",q=r"The graph of \(y=\operatorname{cosec}(2x)\), \(0\lt x\lt\pi\), has a local minimum at",
  opts=[r"\(\left(\tfrac\pi4,1\right)\)",r"\(\left(\tfrac\pi2,1\right)\)",r"\(\left(\tfrac{3\pi}4,-1\right)\)",r"\(\left(\tfrac\pi4,-1\right)\)",r"\(\left(\tfrac\pi8,\sqrt2\right)\)"],chk=[("1/sin(2*pi/4)","1")],
  s=A(r"y&=\frac1{\sin2x}")+
    P(r"\(y\) has a local minimum where \(\sin2x\) has a local maximum, on the interval where \(\sin2x\gt0\).")+
    A(r"\sin2x&=1",
      r"2x&=\frac\pi2",
      r"x&=\frac\pi4",
      r"y&=1")+
    P(r"\(\boxed{\text{A}}\)")),
 dict(id="d57q2",sec="6G",kind="mc",tech="CAS",q=r"The set \(\{z:|z-1|=|z+i|\}\) is the line",
  opts=[r"\(y=x\)",r"\(y=-x\)",r"\(y=x-1\)",r"\(x=1\)",r"\(y=-1\)"],chk=[("expand((m-1)**2+w**2-(m**2+(w+1)**2))","-2*m-2*w")],
  s=P(r"Let \(z=x+yi\).")+
    A(r"|(x-1)+yi|&=|x+(y+1)i|",
      r"(x-1)^2+y^2&=x^2+(y+1)^2",
      r"-2x+1&=2y+1",
      r"y&=-x")+
    P(r"\(\boxed{\text{B}}\)")),
 dict(id="d57q3",sec="4E",kind="mc",tech="CAS",q=r"The vectors \(\boldsymbol i+2\boldsymbol j+a\boldsymbol k\), \(2\boldsymbol i-\boldsymbol j\) and \(\boldsymbol j+\boldsymbol k\) are linearly dependent when \(a\) equals",
  opts=[r"\(-1\)",r"\(0\)",r"\(\tfrac12\)",r"\(\tfrac52\)",r"\(-\tfrac52\)"],chk=[("solve(Matrix([[1,2,m],[2,-1,0],[0,1,1]]).det(),m)","[Rational(5,2)]")],
  s=P(r"Three vectors are linearly dependent when one is a combination of the others. Let \(\boldsymbol i+2\boldsymbol j+a\boldsymbol k=p(2\boldsymbol i-\boldsymbol j)+q(\boldsymbol j+\boldsymbol k)\).")+
    A(r"2p&=1&&\text{$\boldsymbol i$}",
      r"p&=\tfrac12",
      r"-p+q&=2&&\text{$\boldsymbol j$}",
      r"q&=\tfrac52",
      r"a&=q&&\text{$\boldsymbol k$}",
      r"&=\tfrac52")+
    P(r"\(\boxed{\text{D}}\)")),
 dict(id="d57q4",sec="8G",kind="mc",tech="CAS",q=r"The graph of \(y=\dfrac{x^2-4}{x^2-1}\) has",
  opts=[r"one vertical asymptote and no horizontal asymptote",r"two vertical asymptotes and the horizontal asymptote \(y=1\)",r"two vertical asymptotes and the horizontal asymptote \(y=4\)",r"an oblique asymptote \(y=x\)",r"no asymptotes"],chk=[("limit((m**2-4)/(m**2-1),m,oo)","1"),("solve(m**2-1,m)","[-1,1]")],
  s=A(r"x^2-1&=0&&\text{denominator is zero}",
      r"x&=\pm1")+
    P(r"The numerator is \(-3\) at both, not zero, so these are two vertical asymptotes.")+
    A(r"\frac{x^2-4}{x^2-1}&=1-\frac3{x^2-1}&&\text{divide}")+
    P(r"As \(x\to\pm\infty\), \(y\to1\), so \(y=1\) is a horizontal asymptote.")+
    P(r"\(\boxed{\text{B}}\)")),
 dict(id="d57q5",sec="9I",kind="mc",tech="CAS",q=r"\(\displaystyle\int_1^ex^2\ln x\,dx\) equals",
  opts=[r"\(\tfrac{2e^3+1}{9}\)",r"\(\tfrac{e^3}{3}\)",r"\(\tfrac{2e^3-1}{9}\)",r"\(\tfrac{e^3+1}{9}\)",r"\(\tfrac{e^3-1}3\)"],chk=[("integrate(x**2*log(x),(x,1,E))","(2*exp(3)+1)/9")],
  s=P(r"Use integration by parts with \(u=\ln x\) and \(\dfrac{dv}{dx}=x^2\), or CAS.")+
    A(r"\int_1^ex^2\ln x\,dx&=\left[\tfrac{x^3}3\ln x\right]_1^e-\int_1^e\tfrac{x^2}3\,dx",
      r"&=\tfrac{e^3}3-\left[\tfrac{x^3}9\right]_1^e",
      r"&=\tfrac{e^3}3-\tfrac{e^3}9+\tfrac19",
      r"&=\tfrac{2e^3+1}9")+
    P(r"\(\boxed{\text{A}}\)")),
 dict(id="d57q6",sec="10E",kind="mc",tech="CAS",q=r"The length of the curve \(y=\ln(\cos x)\) from \(x=0\) to \(x=\frac\pi4\) is closest to",
  opts=[r"\(0.785\)",r"\(0.881\)",r"\(0.347\)",r"\(1.000\)",r"\(1.414\)"],chk=[("Integral(1/cos(x),(x,0,pi/4)).evalf()","0.881")],
  s=A(r"\frac{dy}{dx}&=\frac{-\sin x}{\cos x}&&\text{chain rule}",
      r"&=-\tan x",
      r"1+\left(\tfrac{dy}{dx}\right)^2&=1+\tan^2x",
      r"&=\sec^2x",
      r"s&=\int_0^{\pi/4}\sec x\,dx&&\text{arc length}",
      r"&\approx0.881&&\text{CAS}")+
    P(r"\(\boxed{\text{B}}\)")),
 dict(id="d57q7",sec="11I",kind="mc",tech="CAS",q=r"Euler's method with step 0.1 on \(\dfrac{dy}{dx}=\sqrt{1+y}\), \(y(0)=0\), gives \(y(0.2)\) closest to",
  opts=[r"\(0.2\)",r"\(0.2049\)",r"\(0.2100\)",r"\(0.1950\)",r"\(0.2200\)"],chk=[("(Rational(1,10)+Rational(1,10)*sqrt(1+Rational(1,10))).evalf()","0.2049")],
  s=A(r"y_{n+1}&=y_n+0.1\sqrt{1+y_n}&&\text{Euler's method}",
      r"y_1&=0+0.1\sqrt{1+0}",
      r"&=0.1",
      r"y_2&=0.1+0.1\sqrt{1.1}",
      r"&\approx0.2049")+
    P(r"\(\boxed{\text{B}}\)")),
 dict(id="d57q8",sec="12B",kind="mc",tech="CAS",q=r"A car travelling at 72 km/h brakes uniformly to rest in 4 s. The distance it travels while braking is",
  opts=[r"\(20\) m",r"\(40\) m",r"\(80\) m",r"\(144\) m",r"\(288\) m"],chk=[("Rational(1,2)*(20+0)*4","40")],
  s=A(r"72\text{ km/h}&=\frac{72}{3.6}\text{ m/s}",
      r"&=20\text{ m/s}",
      r"s&=\tfrac12(u+v)t",
      r"&=\tfrac12(20+0)(4)",
      r"&=40\text{ m}")+
    P(r"\(\boxed{\text{B}}\)")),
 dict(id="d57q9",sec="15B",kind="mc",tech="CAS",q=r"\(X\) and \(Y\) are independent with \(\mathrm{sd}(X)=3\) and \(\mathrm{sd}(Y)=4\). The sd of \(2X-3Y+1\) is",
  opts=[r"\(6\)",r"\(\sqrt{145}\)",r"\(\sqrt{180}\)",r"\(18\)",r"\(\sqrt{181}\)"],chk=[("sqrt(4*9+9*16)","sqrt(180)")],
  s=A(r"\mathrm{Var}(2X-3Y+1)&=2^2\,\mathrm{Var}(X)+(-3)^2\,\mathrm{Var}(Y)&&\text{the $+1$ has no effect}",
      r"&=4(9)+9(16)",
      r"&=180",
      r"\mathrm{sd}(2X-3Y+1)&=\sqrt{180}")+
    P(r"\(\boxed{\text{C}}\)")),
 dict(id="d57q10",sec="16E",kind="mc",tech="CAS",q=r"\(H_0:\mu=10\), \(H_1:\mu\gt10\), \(\sigma=2\), \(n=25\), \(\alpha=0.05\). If \(\mu=11\), the probability of a type II error is closest to",
  opts=[r"\(0.05\)",r"\(0.0398\)",r"\(0.1962\)",r"\(0.3612\)",r"\(0.8038\)"],chk=[(Phi("(10+0.4*"+zq("0.95")+"-11)/0.4")+".evalf()","0.1962")],
  s=A(r"\mathrm{sd}(\bar X)&=\frac2{\sqrt{25}}",
      r"&=0.4",
      r"10+1.6449(0.4)&\approx10.658&&\text{critical value}")+
    P(r"A type II error is not rejecting \(H_0\) when \(\mu=11\).")+
    A(r"\Pr(\bar X\le10.658\mid\mu=11)&=\Pr\left(Z\le\tfrac{10.658-11}{0.4}\right)",
      r"&=\Pr(Z\le-0.855)",
      r"&\approx0.196")+
    P(r"\(\boxed{\text{C}}\)")),
 dict(id="d57q11",sec="13D",kind="ext",tech="CAS",min=20,q=r"A drone's position (metres) at time \(t\) seconds is \(\boldsymbol r(t)=4\sin\left(\tfrac{t}{2}\right)\boldsymbol i+2\cos\left(\tfrac t2\right)\boldsymbol j+t\boldsymbol k\), \(0\le t\le4\pi\).",
  parts=[r"Find the velocity and the speed at \(t=0\).", r"Show that the projection of the path onto the \(xy\)-plane is an ellipse and give its equation.", r"Find the maximum speed and when it occurs.", r"Find the distance travelled for \(0\le t\le4\pi\), correct to two decimal places."],
  chk=[("diff(Matrix([4*sin(t/2),2*cos(t/2),t]),t).subs(t,0).norm()","sqrt(5)"),("simplify((4*sin(t/2))**2/16+(2*cos(t/2))**2/4)","1"),("sqrt(4+1)","sqrt(5)"),("Integral(sqrt(4*cos(t/2)**2+sin(t/2)**2+1),(t,0,4*pi)).evalf()","23.23")],
  s=P(r"<b>a.</b>")+
    A(r"\boldsymbol v&=2\cos\tfrac t2\,\boldsymbol i-\sin\tfrac t2\,\boldsymbol j+\boldsymbol k&&\text{differentiate}",
      r"\boldsymbol v(0)&=2\boldsymbol i+\boldsymbol k",
      r"|\boldsymbol v(0)|&=\sqrt{4+1}")+
    P(r"\(\boxed{\text{speed }\sqrt5}\)")+
    P(r"<b>b.</b>")+
    A(r"x&=4\sin\tfrac t2",
      r"y&=2\cos\tfrac t2",
      r"\sin^2\tfrac t2+\cos^2\tfrac t2&=1&&\text{identity}",
      r"&\boxed{\frac{x^2}{16}+\frac{y^2}4=1}")+
    P(r"This is the equation of an ellipse, as required.")+
    P(r"<b>c.</b>")+
    A(r"|\boldsymbol v|^2&=4\cos^2\tfrac t2+\sin^2\tfrac t2+1",
      r"&=4\cos^2\tfrac t2+\left(1-\cos^2\tfrac t2\right)+1",
      r"&=2+3\cos^2\tfrac t2")+
    P(r"The greatest value is \(5\), when \(\cos^2\frac t2=1\).")+
    A(r"\tfrac t2&=0,\ \pi,\ 2\pi")+
    P(r"\(\boxed{\text{max }\sqrt5\text{ at }t=0,\ 2\pi,\ 4\pi}\)")+
    P(r"<b>d.</b>")+
    A(r"\text{distance}&=\int_0^{4\pi}|\boldsymbol v|\,dt",
      r"&=\int_0^{4\pi}\sqrt{2+3\cos^2\tfrac t2}\,dt",
      r"&\approx\boxed{23.23\text{ m}}&&\text{CAS}")),
 dict(id="d57q12",sec="11E",kind="ext",tech="CAS",min=20,q=r"A rumour spreads through a school of 1200 students. The number \(N\) who have heard it after \(t\) hours satisfies \(\dfrac{dN}{dt}=0.0005N(1200-N)\), with \(N(0)=20\).",
  parts=[r"Show that \(N=\dfrac{1200}{1+59e^{-0.6t}}\).", r"Find when half the school has heard it, correct to two decimal places.", r"Find the maximum rate of spread, in students per hour.", r"Use Euler's method with \(h=1\) to estimate \(N(2)\), correct to one decimal place, and compare with the exact value."],
  chk=[("simplify(diff(1200/(1+59*exp(-3*t/5)),t)-Rational(5,10000)*(1200/(1+59*exp(-3*t/5)))*(1200-1200/(1+59*exp(-3*t/5))))","0"),("(5*log(59)/3).evalf()","6.80"),("Rational(5,10000)*600*600","180"),("(lambda a: a+Rational(5,10000)*a*(1200-a))(20+Rational(5,10000)*20*1180)","50.4"),("(1200/(1+59*exp(-Rational(6,5)))).evalf()","63.9")],
  s=P(r"<b>a.</b>")+
    P(r"Separate the variables and use partial fractions.")+
    A(r"\int\frac1{N(1200-N)}\,dN&=\int0.0005\,dt",
      r"\frac1{N(1200-N)}&=\frac1{1200}\left(\frac1N+\frac1{1200-N}\right)",
      r"\frac1{1200}\left(\ln N-\ln(1200-N)\right)&=0.0005t+c&&\text{$0\lt N\lt1200$}",
      r"\ln\frac N{1200-N}&=0.6t+c_1",
      r"\frac{N}{1200-N}&=Ae^{0.6t}",
      r"A&=\tfrac{20}{1180}&&\text{$N(0)=20$}",
      r"&=\tfrac1{59}",
      r"\frac{1200-N}N&=59e^{-0.6t}&&\text{take reciprocals}",
      r"\frac{1200}N&=1+59e^{-0.6t}",
      r"N&=\frac{1200}{1+59e^{-0.6t}}")+
    P(r"as required.")+
    P(r"<b>b.</b>")+
    A(r"\frac{1200}{1+59e^{-0.6t}}&=600",
      r"59e^{-0.6t}&=1",
      r"0.6t&=\ln59",
      r"t&=\frac{\ln59}{0.6}",
      r"&\approx\boxed{6.80\text{ h}}")+
    P(r"<b>c.</b>")+
    P(r"The rate \(0.0005N(1200-N)\) is a downward parabola in \(N\), so it's greatest halfway between its zeros, at \(N=600\).")+
    A(r"0.0005(600)(1200-600)&=\boxed{180\text{ per hour}}")+
    P(r"<b>d.</b>")+
    A(r"N_1&=20+0.0005(20)(1200-20)&&\text{Euler's method, $h=1$}",
      r"&=31.8",
      r"N_2&=31.8+0.0005(31.8)(1200-31.8)",
      r"&\approx\boxed{50.4}")+
    P(r"The exact value is \(N(2)\approx63.9\). Euler's method underestimates because the solution is concave up here.")),
 dict(id="d57q13",sec="6F",kind="ext",tech="CAS",min=20,q=r"Let \(P(z)=z^4-2z^3+6z^2-8z+8\).",
  parts=[r"Show that \(z=2i\) is a root of \(P(z)=0\).", r"Hence write \(P(z)\) as a product of two real quadratic factors.", r"Find all four roots, and plot them on an Argand diagram.", r"Find the area of the quadrilateral whose vertices are the four roots."],
  chk=[("expand((2*I)**4-2*(2*I)**3+6*(2*I)**2-8*(2*I)+8)","0"),("expand((w**2+4)*(w**2-2*w+2))","w**4-2*w**3+6*w**2-8*w+8"),("Polygon(Point(0,2),Point(-0,-2),Point(1,-1),Point(1,1)).area","3")],
  s=P(r"<b>a.</b>")+
    A(r"P(2i)&=(2i)^4-2(2i)^3+6(2i)^2-8(2i)+8",
      r"&=16+16i-24-16i+8",
      r"&=0")+
    P(r"as required.")+
    P(r"<b>b.</b>")+
    P(r"The coefficients are real, so \(-2i\) is also a root.")+
    A(r"(z-2i)(z+2i)&=z^2+4&&\text{a quadratic factor}",
      r"P(z)&=(z^2+4)(z^2+pz+2)&&\text{constant term is $8$}",
      r"p&=-2&&\text{coefficient of $z^3$}",
      r"&\boxed{P(z)=(z^2+4)(z^2-2z+2)}")+
    P(r"<b>c.</b>")+
    A(r"z^2+4&=0",
      r"z&=\pm2i",
      r"z^2-2z+2&=0",
      r"(z-1)^2&=-1",
      r"z&=1\pm i",
      r"&\boxed{z=\pm2i,\ 1\pm i}")+
    P(r"On the Argand diagram, plot \((0,2)\), \((0,-2)\), \((1,1)\) and \((1,-1)\).")+
    P(r"<b>d.</b>")+
    P(r"The vertices \(\pm2i\) are on the imaginary axis, \(4\) apart. The vertices \(1\pm i\) are on the line \(x=1\), \(2\) apart. The shape is a trapezium with height \(1\).")+
    A(r"\text{area}&=\tfrac12(4+2)(1)",
      r"&=\boxed{3}")),
 dict(id="d57q14",sec="10D",kind="ext",tech="CAS",min=20,q=r"A bowl is formed by rotating the curve \(y=x^2\), \(0\le x\le3\), about the \(y\)-axis (units cm). Water is poured in at 5 cm³/s.",
  parts=[r"Show that the volume of water at depth \(h\) cm is \(V=\tfrac\pi2h^2\).", r"Find the capacity of the bowl.", r"Find \(\dfrac{dh}{dt}\) when \(h=4\).", r"Find how long the bowl takes to fill, correct to one decimal place."],
  chk=[("pi*integrate(y,(y,0,h))","pi*h**2/2"),("pi*81/2","81*pi/2"),("(5/(pi*h)).subs(h,4)","5/(4*pi)"),("(81*pi/2/5).evalf()","25.4")],
  s=P(r"<b>a.</b>")+
    A(r"V&=\pi\int_0^hx^2\,dy&&\text{rotation about the $y$-axis}",
      r"&=\pi\int_0^hy\,dy&&\text{$x^2=y$}",
      r"&=\pi\left[\tfrac{y^2}2\right]_0^h",
      r"&=\tfrac\pi2h^2")+
    P(r"as required.")+
    P(r"<b>b.</b>")+
    P(r"When \(x=3\), \(y=9\), so the bowl is \(9\) cm deep.")+
    A(r"V&=\tfrac\pi2(9)^2",
      r"&=\boxed{\tfrac{81\pi}2\text{ cm}^3}")+
    P(r"<b>c.</b>")+
    A(r"\frac{dV}{dh}&=\pi h",
      r"\frac{dh}{dt}&=\frac{dh}{dV}\times\frac{dV}{dt}&&\text{chain rule}",
      r"&=\frac1{\pi h}\times5",
      r"\text{At }h=4:\ \frac{dh}{dt}&=\boxed{\tfrac{5}{4\pi}\text{ cm/s}}")+
    P(r"<b>d.</b>")+
    A(r"t&=\frac{\text{capacity}}{\text{rate}}",
      r"&=\frac{81\pi/2}5",
      r"&\approx\boxed{25.4\text{ s}}")),
])

# ---------------- Lesson 58: Final redo + mixed set across the course ----------------
W[58] = dict(
summary=r"""<p>Everything still flagged across the course is listed above: redo each one cold, then check. Then do the short mixed set below. When the redo pile is empty, you're done with Specialist 3&4.</p>""",
examples=[],
qs=[
 dict(id="d58q1",sec="2B",kind="proof",tech="TF",q=r"Prove by contradiction that \(\sqrt3\) is irrational.",
  s=P(r"Suppose \(\sqrt3\) is rational, so \(\sqrt3=\frac pq\) where \(p\) and \(q\) are integers with no common factor.")+
    A(r"p^2&=3q^2&&\text{square both sides}")+
    P(r"So \(3\) divides \(p^2\). Since \(3\) is prime, \(3\) divides \(p\). Let \(p=3k\).")+
    A(r"9k^2&=3q^2",
      r"q^2&=3k^2")+
    P(r"So \(3\) divides \(q^2\), and hence \(3\) divides \(q\).")+
    P(r"Then \(3\) divides both \(p\) and \(q\), which contradicts them having no common factor. So \(\sqrt3\) is irrational. \(\blacksquare\)")),
 dict(id="d58q2",sec="6H",kind="worded",tech="TF",q=r"Find the cube roots of \(8i\) in Cartesian form.",
  chk=[("[expand(v**3) for v in (sqrt(3)+I,-sqrt(3)+I,-2*I)]","[8*I,8*I,8*I]")],
  s=A(r"8i&=8\operatorname{cis}\tfrac\pi2")+
    P(r"Let \(z=r\operatorname{cis}\theta\), so \(r^3\operatorname{cis}3\theta=8\operatorname{cis}\frac\pi2\) (De Moivre's theorem).")+
    A(r"r&=2",
      r"\theta&=\tfrac\pi6+\tfrac{2k\pi}3,\quad k=0,1,-1",
      r"k=0:\ z&=2\operatorname{cis}\tfrac\pi6",
      r"&=\sqrt3+i",
      r"k=1:\ z&=2\operatorname{cis}\tfrac{5\pi}6",
      r"&=-\sqrt3+i",
      r"k=-1:\ z&=2\operatorname{cis}\left(-\tfrac\pi2\right)",
      r"&=-2i",
      r"&\boxed{\sqrt3+i,\ -\sqrt3+i,\ -2i}")),
 dict(id="d58q3",sec="9B",kind="worded",tech="TF",q=r"Find \(\displaystyle\int\frac{dx}{\sqrt{9-4x^2}}\).",
  chk=[("simplify(diff(asin(2*m/3)/2,m)-1/sqrt(9-4*m**2))","0")],
  s=A(r"\int\frac{dx}{\sqrt{9-4x^2}}&=\int\frac{dx}{\sqrt{4\left(\frac94-x^2\right)}}&&\text{take out a factor of $4$}",
      r"&=\tfrac12\int\frac{dx}{\sqrt{\left(\frac32\right)^2-x^2}}&&\text{$\sin^{-1}\frac xa$ with $a=\frac32$}",
      r"&=\boxed{\tfrac12\sin^{-1}\tfrac{2x}3+c}")),
 dict(id="d58q4",sec="12E",kind="worded",tech="TF",q=r"A particle has \(v^2=9-x^2\). Find its acceleration when \(x=2\), and the endpoints of its motion.",
  chk=[("diff((9-x**2)/2,x).subs(x,2)","-2"),("solve(9-m**2,m)","[-3,3]")],
  s=A(r"a&=\frac{d}{dx}\left(\tfrac12v^2\right)",
      r"&=\frac{d}{dx}\left(\tfrac92-\tfrac12x^2\right)",
      r"&=-x",
      r"\text{At }x=2:\ a&=\boxed{-2}")+
    P(r"The endpoints are where \(v=0\).")+
    A(r"9-x^2&=0",
      r"&\boxed{x=\pm3}")),
 dict(id="d58q5",sec="15F",kind="worded",tech="CAS",q=r"Times to complete a puzzle have mean 12 min and sd 4 min. Find approximately the probability that the mean time of 32 people exceeds 13 min, correct to four decimal places.",
  chk=[("1-"+Phi("1/(4/sqrt(32))")+".evalf()","0.0786")],
  s=P(r"\(n=32\) is large, so \(\bar X\) is approximately normal (central limit theorem).")+
    A(r"\mathrm{sd}(\bar X)&=\frac4{\sqrt{32}}",
      r"&\approx0.7071",
      r"\Pr(\bar X\gt13)&=\Pr\left(Z\gt\tfrac{13-12}{0.7071}\right)",
      r"&=\Pr(Z\gt1.414)",
      r"&\approx\boxed{0.0786}")),
])
