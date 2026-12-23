# Specialist 3&4 lessons 22-30: differentiation and rational functions, techniques of integration.
# Same conventions as ch01_03.py. Antiderivatives are checked by differentiating them back.
from ch01_03 import A, P, CAS

W = {}
D = lambda f: r"\dfrac{d}{dx}\left(" + f + r"\right)"

# ---------------- Lesson 22: Differentiation review, x = f(y), inverse circular derivatives ----------------
W[22] = dict(
summary=r"""
<ul>
<li><b>Rules</b> (8A): chain \(\frac{d}{dx}f(g(x))=f'(g(x))g'(x)\); product \((uv)'=u'v+uv'\); quotient \(\left(\frac uv\right)'=\frac{u'v-uv'}{v^2}\). Standard derivatives: \(e^{kx}\to ke^{kx}\), \(\ln|x|\to\frac1x\), \(\sin\to\cos\), \(\cos\to-\sin\), \(\tan x\to\sec^2x\).</li>
<li><b>\(x\) as a function of \(y\)</b> (8B): \(\dfrac{dy}{dx}=\dfrac{1}{dx/dy}\), provided \(\frac{dx}{dy}\ne0\).</li>
<li><b>Inverse circular</b> (8C): \(\dfrac{d}{dx}\sin^{-1}\dfrac xa=\dfrac{1}{\sqrt{a^2-x^2}}\), \(\dfrac{d}{dx}\cos^{-1}\dfrac xa=\dfrac{-1}{\sqrt{a^2-x^2}}\) (both for \(|x|\lt a\)), \(\dfrac{d}{dx}\tan^{-1}\dfrac xa=\dfrac{a}{a^2+x^2}\). With an inner function, multiply by its derivative.</li>
</ul>""",
examples=[
 dict(q=r"Differentiate \(y=\tan^{-1}(3x)\).",
      s=A(r"\frac{dy}{dx}&=\frac{1}{1+(3x)^2}\times3=\boxed{\frac{3}{1+9x^2}}")),
 dict(q=r"Given \(x=y^2+2y\), find \(\dfrac{dy}{dx}\) in terms of \(y\), and at \(y=1\).",
      s=A(r"\frac{dx}{dy}&=2y+2",r"\frac{dy}{dx}&=\frac{1}{2y+2},\quad y=1:\ \boxed{\tfrac14}")),
],
qs=[
 dict(id="d22q1",sec="8A",kind="drill",tech="TF",q=r"Differentiate with respect to \(x\).",
  parts=[r"\(x^2e^{3x}\)", r"\(\ln(\cos x)\), \(0\lt x\lt\frac\pi2\)", r"\(\dfrac{\sin x}{x}\)"],
  chk=[("diff(x**2*exp(3*x),x)","exp(3*x)*(2*x+3*x**2)"),("diff(log(cos(x)),x)","-tan(x)"),("diff(sin(x)/x,x)","(x*cos(x)-sin(x))/x**2")],
  s=P(r"<b>a.</b>")+
    P(r"Use the product rule with \(u=x^2\) and \(v=e^{3x}\).")+
    A(r"\frac{d}{dx}\left(x^2e^{3x}\right)&=u'v+uv'",
      r"&=2x\,e^{3x}+x^2\cdot3e^{3x}",
      r"&=\boxed{xe^{3x}(2+3x)}")+
    P(r"<b>b.</b>")+
    P(r"Use the chain rule with \(u=\cos x\).")+
    A(r"\frac{d}{dx}\ln(\cos x)&=\frac1{\cos x}\times(-\sin x)",
      r"&=-\frac{\sin x}{\cos x}",
      r"&=\boxed{-\tan x}")+
    P(r"<b>c.</b>")+
    P(r"Use the quotient rule with \(u=\sin x\) and \(v=x\).")+
    A(r"\frac{d}{dx}\left(\frac{\sin x}x\right)&=\frac{u'v-uv'}{v^2}",
      r"&=\boxed{\frac{x\cos x-\sin x}{x^2}}")),
 dict(id="d22q2",sec="8A",kind="drill",tech="TF",q=r"Differentiate with respect to \(x\).",
  parts=[r"\(\sec x\)", r"\((2x+1)^5\)", r"\(\sqrt{1+x^2}\)"],
  chk=[("diff(1/cos(x),x)","sin(x)/cos(x)**2"),("diff((2*x+1)**5,x)","10*(2*x+1)**4"),("diff(sqrt(1+x**2),x)","x/sqrt(1+x**2)")],
  s=P(r"<b>a.</b>")+
    P(r"Write \(\sec x=(\cos x)^{-1}\) and use the chain rule.")+
    A(r"\frac{d}{dx}(\cos x)^{-1}&=-(\cos x)^{-2}\times(-\sin x)",
      r"&=\frac{\sin x}{\cos^2x}",
      r"&=\frac1{\cos x}\times\frac{\sin x}{\cos x}",
      r"&=\boxed{\sec x\tan x}")+
    P(r"<b>b.</b>")+
    A(r"\frac{d}{dx}(2x+1)^5&=5(2x+1)^4\times2&&\text{chain rule}",
      r"&=\boxed{10(2x+1)^4}")+
    P(r"<b>c.</b>")+
    A(r"\frac{d}{dx}(1+x^2)^{\frac12}&=\tfrac12(1+x^2)^{-\frac12}\times2x&&\text{chain rule}",
      r"&=\boxed{\frac{x}{\sqrt{1+x^2}}}")),
 dict(id="d22q3",sec="8A",kind="worded",tech="TF",q=r"Find the equation of the tangent to \(y=x\ln x\) at \(x=e\).",
  chk=[("diff(x*log(x),x).subs(x,E)","2"),("E*log(E)","E")],
  s=A(r"\frac{dy}{dx}&=1\times\ln x+x\times\frac1x&&\text{product rule}",
      r"&=\ln x+1",
      r"\text{At }x=e:\ \frac{dy}{dx}&=\ln e+1",
      r"&=2",
      r"y&=e\ln e",
      r"&=e",
      r"y-e&=2(x-e)&&\text{tangent through $(e,e)$}",
      r"&\boxed{y=2x-e}")),
 dict(id="d22q4",sec="8B",kind="worded",tech="TF",q=r"A curve is given by \(x=y^3+y\). Find \(\dfrac{dy}{dx}\) in terms of \(y\), and the gradient at \((2,1)\).",
  chk=[("1/diff(y**3+y,y)","1/(3*y**2+1)"),("(1/(3*y**2+1)).subs(y,1)","Rational(1,4)")],
  s=A(r"\frac{dx}{dy}&=3y^2+1&&\text{differentiate with respect to $y$}",
      r"\frac{dy}{dx}&=\frac{1}{3y^2+1}&&\text{reciprocal of $\frac{dx}{dy}$}")+
    P(r"At \((2,1)\), \(y=1\).")+
    A(r"\frac{dy}{dx}&=\frac1{3+1}",
      r"&=\boxed{\tfrac14}")),
 dict(id="d22q5",sec="8B",kind="worded",tech="TF",q=r"Let \(x=\tan y\), \(-\frac\pi2\lt y\lt\frac\pi2\). Find \(\dfrac{dy}{dx}\) in terms of \(x\), and explain why this gives the derivative of \(\tan^{-1}x\).",
  chk=[("simplify(cos(y)**2-1/(1+tan(y)**2))","0"),("diff(atan(x),x)","1/(1+x**2)")],
  s=A(r"\frac{dx}{dy}&=\sec^2y",
      r"&=1+\tan^2y&&\text{identity}",
      r"&=1+x^2&&\text{$x=\tan y$}",
      r"\frac{dy}{dx}&=\boxed{\frac{1}{1+x^2}}")+
    P(r"Since \(-\frac\pi2\lt y\lt\frac\pi2\), \(x=\tan y\) means \(y=\tan^{-1}x\). So this is the derivative of \(\tan^{-1}x\).")),
 dict(id="d22q6",sec="8C",kind="drill",tech="TF",q=r"Differentiate with respect to \(x\).",
  parts=[r"\(\sin^{-1}(3x)\)", r"\(\cos^{-1}\dfrac x2\)", r"\(\tan^{-1}(x^2)\)"],
  chk=[("diff(asin(3*x),x)","3/sqrt(1-9*x**2)"),("diff(acos(x/2),x)","-1/sqrt(4-x**2)"),("diff(atan(x**2),x)","2*x/(1+x**4)")],
  s=P(r"<b>a.</b>")+
    A(r"\frac{d}{dx}\sin^{-1}(3x)&=\frac{1}{\sqrt{1-(3x)^2}}\times3&&\text{chain rule}",
      r"&=\frac{3}{\sqrt{1-9x^2}},\quad|x|\lt\tfrac13")+
    P(r"<b>b.</b>")+
    A(r"\frac{d}{dx}\cos^{-1}\frac xa&=\frac{-1}{\sqrt{a^2-x^2}}&&\text{standard form, $a=2$}",
      r"\frac{d}{dx}\cos^{-1}\frac x2&=\frac{-1}{\sqrt{4-x^2}},\quad|x|\lt2")+
    P(r"<b>c.</b>")+
    A(r"\frac{d}{dx}\tan^{-1}(x^2)&=\frac1{1+(x^2)^2}\times2x&&\text{chain rule}",
      r"&=\frac{2x}{1+x^4}")),
 dict(id="d22q7",sec="8C",kind="worded",tech="TF",q=r"Show that \(\dfrac{d}{dx}\left(x\sin^{-1}x+\sqrt{1-x^2}\right)=\sin^{-1}x\), and hence write down an antiderivative of \(\sin^{-1}x\).",
  chk=[("diff(x*asin(x)+sqrt(1-x**2),x)","asin(x)")],
  s=A(r"\frac{d}{dx}\left(x\sin^{-1}x\right)&=\sin^{-1}x+\frac{x}{\sqrt{1-x^2}}&&\text{product rule}",
      r"\frac{d}{dx}(1-x^2)^{\frac12}&=\tfrac12(1-x^2)^{-\frac12}\times(-2x)&&\text{chain rule}",
      r"&=\frac{-x}{\sqrt{1-x^2}}")+
    P(r"Add the two results.")+
    A(r"\frac{d}{dx}\left(x\sin^{-1}x+\sqrt{1-x^2}\right)&=\sin^{-1}x+\frac{x}{\sqrt{1-x^2}}-\frac{x}{\sqrt{1-x^2}}",
      r"&=\sin^{-1}x")+
    P(r"as required. Reversing the differentiation gives an antiderivative.")+
    P(r"\(\boxed{\int\sin^{-1}x\,dx=x\sin^{-1}x+\sqrt{1-x^2}+c}\)")),
 dict(id="d22q8",sec="8C",kind="worded",tech="TF",q=r"Find the equation of the tangent to \(y=\tan^{-1}x\) at \(x=1\).",
  chk=[("diff(atan(x),x).subs(x,1)","Rational(1,2)"),("atan(1)","pi/4")],
  s=A(r"\frac{dy}{dx}&=\frac{1}{1+x^2}",
      r"\text{At }x=1:\ \frac{dy}{dx}&=\tfrac12",
      r"y&=\tan^{-1}1",
      r"&=\tfrac\pi4",
      r"y-\tfrac\pi4&=\tfrac12(x-1)&&\text{tangent through $\left(1,\frac\pi4\right)$}",
      r"&\boxed{y=\tfrac12x-\tfrac12+\tfrac\pi4}")),
 dict(id="d22q9",sec="8C",kind="worded",tech="TF",q=r"For \(f(x)=2\cos^{-1}\dfrac x3\), find the values of \(x\) where the gradient is \(-1\).",
  chk=[("solve(Eq(-2/sqrt(9-m**2),-1),m)","[-sqrt(5),sqrt(5)]")],
  s=A(r"f'(x)&=2\times\frac{-1}{\sqrt{9-x^2}}&&\text{$\cos^{-1}\frac xa$ with $a=3$}",
      r"\frac{-2}{\sqrt{9-x^2}}&=-1",
      r"\sqrt{9-x^2}&=2",
      r"9-x^2&=4",
      r"x^2&=5",
      r"&\boxed{x=\pm\sqrt5}")+
    P(r"Both values are in the domain \([-3,3]\).")),
])

# ---------------- Lesson 23: Second derivatives, inflection, related rates ----------------
W[23] = dict(
summary=r"""
<ul>
<li><b>Second derivative</b> (8D): \(f''(x)\gt0\) means concave up (gradient increasing); \(f''(x)\lt0\) concave down. At a stationary point, \(f''\gt0\) is a local minimum and \(f''\lt0\) a local maximum; \(f''=0\) tells you nothing, so use a sign table of \(f'\).</li>
<li><b>Points of inflection</b> (8E): where the concavity changes, so \(f''\) changes sign. \(f''(a)=0\) alone isn't enough: \(y=x^4\) has \(f''(0)=0\) but no inflection. If also \(f'(a)=0\) it's a stationary point of inflection.</li>
<li><b>Related rates</b> (8F): write a relation between the quantities, differentiate with respect to \(t\) (chain rule), substitute the values at the instant asked, solve. \(\dfrac{dV}{dt}=\dfrac{dV}{dr}\cdot\dfrac{dr}{dt}\).</li>
</ul>""",
examples=[
 dict(q=r"Find the point of inflection of \(y=x^3-3x^2+4\).",
      s=A(r"y'&=3x^2-6x,\quad y''=6x-6",r"y''&=0\Rightarrow x=1,\ \text{and }y''\text{ changes sign there}",r"&\boxed{(1,2)}")),
 dict(q=r"The radius of a circle grows at \(2\) cm/s. How fast is its area growing when \(r=5\) cm?",
      s=A(r"\frac{dA}{dt}&=\frac{dA}{dr}\cdot\frac{dr}{dt}=2\pi r\times2",r"r=5:&\ \boxed{20\pi\text{ cm}^2/\text{s}}")),
],
qs=[
 dict(id="d23q1",sec="8D",kind="drill",tech="TF",q=r"Find \(f''(x)\).",
  parts=[r"\(f(x)=xe^{-x}\)", r"\(f(x)=\ln(1+x^2)\)"],
  chk=[("diff(x*exp(-x),x,2)","exp(-x)*(x-2)"),("diff(log(1+x**2),x,2)","2*(1-x**2)/(1+x**2)**2")],
  s=P(r"<b>a.</b>")+
    A(r"f'(x)&=e^{-x}-xe^{-x}",
      r"&=e^{-x}(1-x)",
      r"f''(x)&=-e^{-x}(1-x)-e^{-x}",
      r"&=\boxed{e^{-x}(x-2)}")+
    P(r"<b>b.</b>")+
    A(r"f'(x)&=\frac{2x}{1+x^2}",
      r"f''(x)&=\frac{2(1+x^2)-2x(2x)}{(1+x^2)^2}",
      r"&=\boxed{\frac{2(1-x^2)}{(1+x^2)^2}}")),
 dict(id="d23q2",sec="8E",kind="worded",tech="TF",q=r"For \(f(x)=x^3-6x^2+9x+1\), find the stationary points and their nature, and the point of inflection.",
  chk=[("solve(diff(x**3-6*x**2+9*x+1,x),x)","[1,3]"),("[(m**3-6*m**2+9*m+1) for m in (1,3,2)]","[5,1,3]"),("solve(diff(x**3-6*x**2+9*x+1,x,2),x)","[2]")],
  s=A(r"f'(x)&=3x^2-12x+9",
      r"&=3(x-1)(x-3)",
      r"3(x-1)(x-3)&=0&&\text{stationary points}",
      r"x&=1\ \text{or}\ x=3",
      r"f(1)&=5",
      r"f(3)&=1")+
    P(r"Use the second derivative to find the nature.")+
    A(r"f''(x)&=6x-12",
      r"f''(1)&=-6&&\text{negative: local maximum}",
      r"f''(3)&=6&&\text{positive: local minimum}")+
    P(r"For the point of inflection, solve \(f''(x)=0\).")+
    A(r"6x-12&=0",
      r"x&=2",
      r"f(2)&=3")+
    P(r"\(f''(x)\) changes from negative to positive at \(x=2\), so it is a point of inflection.")+
    P(r"\(\boxed{\max(1,5),\ \min(3,1),\ \text{inflection }(2,3)}\)")),
 dict(id="d23q3",sec="8E",kind="worded",tech="TF",q=r"Find the point of inflection of \(f(x)=xe^{-x}\) and state where \(f\) is concave up.",
  chk=[("solve(exp(-x)*(x-2),x)","[2]"),("2*exp(-2)","2*exp(-2)")],
  s=A(r"f'(x)&=e^{-x}(1-x)&&\text{product rule}",
      r"f''(x)&=-e^{-x}(1-x)-e^{-x}",
      r"&=e^{-x}(x-2)",
      r"e^{-x}(x-2)&=0",
      r"x&=2&&\text{$e^{-x}\ne0$}",
      r"f(2)&=\frac2{e^2}")+
    P(r"\(e^{-x}\) is always positive, so \(f''(x)\lt0\) for \(x\lt2\) and \(f''(x)\gt0\) for \(x\gt2\). The concavity changes at \(x=2\).")+
    P(r"\(\boxed{\text{inflection }\left(2,\tfrac{2}{e^2}\right);\ \text{concave up for }x\gt2}\)")),
 dict(id="d23q4",sec="8E",kind="worded",tech="TF",q=r"For \(y=x^4-4x^3\), find all stationary points and points of inflection, and classify each.",
  chk=[("factor(diff(m**4-4*m**3,m))","4*m**2*(m-3)"),("factor(diff(m**4-4*m**3,m,2))","12*m*(m-2)"),("[(v**4-4*v**3) for v in (0,2,3)]","[0,-16,-27]")],
  s=A(r"y'&=4x^3-12x^2",
      r"&=4x^2(x-3)",
      r"4x^2(x-3)&=0&&\text{stationary points}",
      r"x&=0\ \text{or}\ x=3",
      r"y''&=12x^2-24x",
      r"&=12x(x-2)")+
    P(r"At \(x=3\), \(y''=36\gt0\) and \(y=-27\), so \((3,-27)\) is a local minimum.")+
    P(r"At \(x=0\), \(y''=0\), so check the signs. \(y'\lt0\) on both sides of \(0\), and \(y''\) changes from positive to negative. So \((0,0)\) is a stationary point of inflection.")+
    P(r"At \(x=2\), \(y''=0\) and changes from negative to positive, while \(y'=-16\ne0\). So \((2,-16)\) is a non-stationary point of inflection.")+
    P(r"\(\boxed{\min(3,-27);\ \text{inflections }(0,0)\text{ (stationary)},\ (2,-16)}\)")),
 dict(id="d23q5",sec="8F",kind="worded",tech="TF",q=r"Air is pumped into a spherical balloon at \(100\) cm³/s. Find the rate at which the radius and the surface area are increasing when the radius is \(10\) cm.",
  chk=[("100/(4*pi*10**2)","1/(4*pi)"),("8*pi*10/(4*pi)","20")],
  s=A(r"V&=\tfrac43\pi r^3",
      r"\frac{dV}{dr}&=4\pi r^2",
      r"\frac{dr}{dt}&=\frac{dr}{dV}\times\frac{dV}{dt}&&\text{chain rule}",
      r"&=\frac{1}{4\pi r^2}\times100",
      r"\text{At }r=10:\ \frac{dr}{dt}&=\frac{100}{400\pi}",
      r"&=\frac1{4\pi}\text{ cm/s}",
      r"S&=4\pi r^2",
      r"\frac{dS}{dr}&=8\pi r",
      r"\frac{dS}{dt}&=\frac{dS}{dr}\times\frac{dr}{dt}&&\text{chain rule}",
      r"&=80\pi\times\frac1{4\pi}",
      r"&=20\text{ cm}^2/\text{s}")+
    P(r"\(\boxed{\tfrac{1}{4\pi}\text{ cm/s};\ 20\text{ cm}^2/\text{s}}\)")),
 dict(id="d23q6",sec="8F",kind="worded",tech="TF",q=r"A \(5\) m ladder leans against a vertical wall. Its foot slides away from the wall at \(0.5\) m/s. How fast is the top sliding down when the foot is \(3\) m from the wall?",
  chk=[("-3*Rational(1,2)/4","-Rational(3,8)")],
  s=P(r"Let the foot be \(x\) m from the wall and the top \(y\) m above the ground.")+
    A(r"x^2+y^2&=25&&\text{Pythagoras}",
      r"2x\frac{dx}{dt}+2y\frac{dy}{dt}&=0&&\text{differentiate with respect to $t$}")+
    P(r"When \(x=3\), \(y=4\). Also \(\dfrac{dx}{dt}=0.5\).")+
    A(r"2(3)(0.5)+2(4)\frac{dy}{dt}&=0",
      r"3+8\frac{dy}{dt}&=0",
      r"\frac{dy}{dt}&=-\frac38")+
    P(r"The negative sign means \(y\) is decreasing.")+
    P(r"\(\boxed{\text{falling at }\tfrac38\text{ m/s}}\)")),
 dict(id="d23q7",sec="8F",kind="worded",tech="TF",q=r"A conical tank, vertex down, is \(6\) m deep with top radius \(3\) m. Water flows in at \(2\) m³/min. How fast is the depth rising when the water is \(4\) m deep?",
  chk=[("2/(pi*4**2/4)","1/(2*pi)")],
  s=P(r"Let the water have depth \(h\) m and surface radius \(r\) m.")+
    A(r"\frac rh&=\frac36&&\text{similar triangles}",
      r"r&=\tfrac h2",
      r"V&=\tfrac13\pi r^2h",
      r"&=\tfrac13\pi\left(\tfrac h2\right)^2h",
      r"&=\frac{\pi h^3}{12}",
      r"\frac{dV}{dh}&=\frac{\pi h^2}{4}",
      r"\frac{dh}{dt}&=\frac{dh}{dV}\times\frac{dV}{dt}&&\text{chain rule}",
      r"&=\frac{4}{\pi h^2}\times2",
      r"&=\frac8{\pi h^2}",
      r"\text{At }h=4:\ \frac{dh}{dt}&=\frac8{16\pi}")+
    P(r"\(\boxed{\tfrac{1}{2\pi}\approx0.16\text{ m/min}}\)")),
 dict(id="d23q8",sec="8E",kind="worded",tech="TF",q=r"Find the points of inflection of \(f(x)=\dfrac{x}{1+x^2}\), given \(f''(x)=\dfrac{2x(x^2-3)}{(1+x^2)^3}\).",
  chk=[("simplify(diff(m/(1+m**2),m,2)-2*m*(m**2-3)/(1+m**2)**3)","0"),("sqrt(3)/(1+3)","sqrt(3)/4")],
  s=A(r"\frac{2x(x^2-3)}{(1+x^2)^3}&=0&&\text{solve $f''(x)=0$}",
      r"2x(x^2-3)&=0",
      r"x&=0\ \text{or}\ x=\pm\sqrt3")+
    P(r"The denominator is always positive, and each root is a simple one, so \(f''(x)\) changes sign at all three.")+
    A(r"f(0)&=0",
      r"f(\sqrt3)&=\frac{\sqrt3}{1+3}",
      r"&=\frac{\sqrt3}4",
      r"f(-\sqrt3)&=-\frac{\sqrt3}4")+
    P(r"\(\boxed{(0,0),\ \left(\sqrt3,\tfrac{\sqrt3}4\right),\ \left(-\sqrt3,-\tfrac{\sqrt3}4\right)}\)")),
])

# ---------------- Lesson 24: Rational functions, implicit differentiation ----------------
W[24] = dict(
summary=r"""
<ul>
<li><b>Rational functions</b> (8G): vertical asymptotes where the denominator is zero (and the numerator isn't). Divide to find the behaviour for large \(|x|\): \(\frac{x^2+3}{x-1}=x+1+\frac{4}{x-1}\) has oblique asymptote \(y=x+1\). The sum of the ordinates: graph each part and add heights.</li>
<li><b>Sketching</b> (8H): intercepts, asymptotes, stationary points (nature), points of inflection when asked, behaviour near the asymptotes. Label everything with coordinates.</li>
<li><b>Implicit differentiation</b> (8I): differentiate both sides with respect to \(x\), treating \(y\) as a function of \(x\): \(\frac{d}{dx}y^2=2y\frac{dy}{dx}\), \(\frac{d}{dx}(xy)=y+x\frac{dy}{dx}\). Collect the \(\frac{dy}{dx}\) terms and solve.</li>
</ul>""",
examples=[
 dict(q=r"Find the asymptotes and stationary points of \(y=x+\dfrac{4}{x}\).",
      s=A(r"\text{asymptotes: }&x=0,\ y=x",r"y'&=1-\frac{4}{x^2}=0\Rightarrow x=\pm2",r"&\boxed{\text{min }(2,4),\ \text{max }(-2,-4)}")),
 dict(q=r"Find \(\dfrac{dy}{dx}\) for \(x^2y+y^3=2\).",
      s=A(r"2xy+x^2\frac{dy}{dx}+3y^2\frac{dy}{dx}&=0",r"\frac{dy}{dx}&=\boxed{\frac{-2xy}{x^2+3y^2}}")),
],
qs=[
 dict(id="d24q1",sec="8G",kind="worded",tech="TF",q=r"Sketch \(y=x+\dfrac1x\), giving the asymptotes and the coordinates and nature of the stationary points.",
  chk=[("solve(1-1/m**2,m)","[-1,1]"),("[(v+1/v) for v in (Integer(1),Integer(-1))]","[2,-2]")],
  s=P(r"The graph is undefined at \(x=0\), and \(\frac1x\to0\) as \(x\to\pm\infty\).")+
    A(r"\text{asymptotes: }x&=0\ \text{and}\ y=x",
      r"y'&=1-\frac1{x^2}",
      r"1-\frac1{x^2}&=0&&\text{stationary points}",
      r"x^2&=1",
      r"x&=\pm1",
      r"y''&=\frac2{x^3}")+
    P(r"At \(x=1\), \(y=2\) and \(y''=2\gt0\): a local minimum. At \(x=-1\), \(y=-2\) and \(y''=-2\lt0\): a local maximum.")+
    P(r"\(\boxed{\text{local min }(1,2),\ \text{local max }(-1,-2)}\)")+
    P(r"There are no axis intercepts: \(x\ne0\), and \(x+\frac1x=0\) has no real solution.")),
 dict(id="d24q2",sec="8G",kind="worded",tech="TF",q=r"For \(y=\dfrac{x^2+3}{x-1}\), find the asymptotes and the stationary points.",
  chk=[("simplify((x**2+3)/(x-1)-(x+1+4/(x-1)))","0"),("solve(1-4/(m-1)**2,m)","[-1,3]"),("[(v**2+3)/(v-1) for v in (Integer(3),Integer(-1))]","[6,-2]")],
  s=P(r"Divide first.")+
    A(r"\frac{x^2+3}{x-1}&=\frac{(x-1)(x+1)+4}{x-1}",
      r"&=x+1+\frac{4}{x-1}",
      r"\text{asymptotes: }x&=1\ \text{and}\ y=x+1",
      r"y'&=1-\frac{4}{(x-1)^2}",
      r"1-\frac4{(x-1)^2}&=0&&\text{stationary points}",
      r"(x-1)^2&=4",
      r"x-1&=\pm2",
      r"x&=3\ \text{or}\ x=-1",
      r"y''&=\frac8{(x-1)^3}")+
    P(r"At \(x=3\), \(y=6\) and \(y''=1\gt0\): a local minimum. At \(x=-1\), \(y=-2\) and \(y''=-1\lt0\): a local maximum.")+
    P(r"\(\boxed{\text{local min }(3,6),\ \text{local max }(-1,-2)}\)")),
 dict(id="d24q3",sec="8G",kind="worded",tech="TF",q=r"For \(y=\dfrac{1}{x^2-4}\), find the asymptotes, the stationary point and its nature, and the range.",
  chk=[("diff(1/(m**2-4),m).subs(m,0)","0"),("1/(0-4)","-Rational(1,4)")],
  s=P(r"The denominator is zero when \(x=\pm2\), and \(y\to0\) as \(x\to\pm\infty\).")+
    A(r"\text{asymptotes: }x&=\pm2\ \text{and}\ y=0",
      r"y'&=-(x^2-4)^{-2}\times2x&&\text{chain rule}",
      r"&=\frac{-2x}{(x^2-4)^2}",
      r"-2x&=0&&\text{stationary point}",
      r"x&=0",
      r"y&=-\tfrac14")+
    P(r"Just left of \(0\), \(y'\gt0\). Just right of \(0\), \(y'\lt0\). So \(\left(0,-\frac14\right)\) is a local maximum.")+
    P(r"For \(-2\lt x\lt2\), \(y\le-\frac14\). For \(|x|\gt2\), \(y\) takes every positive value.")+
    P(r"\(\boxed{\max\left(0,-\tfrac14\right);\ \text{range }\left(-\infty,-\tfrac14\right]\cup(0,\infty)}\)")),
 dict(id="d24q4",sec="8G",kind="worded",tech="TF",q=r"For \(y=x^2+\dfrac2x\), find the stationary point and describe the behaviour of the graph as \(x\to0\) and as \(x\to\pm\infty\).",
  chk=[("solve(2*m-2/m**2,m)","[1]"),("1+2","3")],
  s=A(r"y'&=2x-\frac2{x^2}",
      r"2x-\frac2{x^2}&=0&&\text{stationary point}",
      r"x^3&=1",
      r"x&=1",
      r"y&=3",
      r"y''&=2+\frac4{x^3}",
      r"\text{At }x=1:\ y''&=6&&\text{positive: local minimum}")+
    P(r"As \(x\to0^\pm\), \(y\to\pm\infty\) (vertical asymptote \(x=0\)). For large \(|x|\), \(\frac2x\to0\), so the graph approaches the parabola \(y=x^2\), a curved asymptote.")+
    P(r"\(\boxed{\min(1,3)}\)")),
 dict(id="d24q5",sec="8I",kind="drill",tech="TF",q=r"Find \(\dfrac{dy}{dx}\) by implicit differentiation.",
  parts=[r"\(x^2+y^2=25\)", r"\(x^2+xy+y^2=7\)"],
  chk=[("idiff(x**2+y**2-25,y,x)","-x/y"),("idiff(x**2+x*y+y**2-7,y,x)","-(2*x+y)/(x+2*y)")],
  s=P(r"<b>a.</b>")+
    A(r"2x+2y\frac{dy}{dx}&=0&&\text{differentiate both sides}",
      r"2y\frac{dy}{dx}&=-2x",
      r"&\boxed{\frac{dy}{dx}=-\frac xy}")+
    P(r"<b>b.</b>")+
    A(r"2x+\left(y+x\frac{dy}{dx}\right)+2y\frac{dy}{dx}&=0&&\text{product rule on $xy$}",
      r"(x+2y)\frac{dy}{dx}&=-(2x+y)",
      r"&\boxed{\frac{dy}{dx}=-\frac{2x+y}{x+2y}}")),
 dict(id="d24q6",sec="8I",kind="worded",tech="TF",q=r"Find the equation of the tangent to \(x^2+xy+y^2=7\) at \((1,2)\).",
  chk=[("idiff(x**2+x*y+y**2-7,y,x).subs({x:1,y:2})","-Rational(4,5)")],
  s=A(r"2x+y+x\frac{dy}{dx}+2y\frac{dy}{dx}&=0&&\text{implicit differentiation}",
      r"\frac{dy}{dx}&=-\frac{2x+y}{x+2y}",
      r"\text{At }(1,2):\ \frac{dy}{dx}&=-\frac{2+2}{1+4}",
      r"&=-\frac45",
      r"y-2&=-\tfrac45(x-1)",
      r"&\boxed{y=-\tfrac45x+\tfrac{14}5}")),
 dict(id="d24q7",sec="8I",kind="worded",tech="TF",q=r"Find the points on \(x^2-xy+y^2=3\) where the tangent is horizontal.",
  chk=[("idiff(x**2-x*y+y**2-3,y,x)","(2*x-y)/(x-2*y)"),("solve(m**2-m*(2*m)+(2*m)**2-3,m)","[-1,1]")],
  s=A(r"2x-\left(y+x\frac{dy}{dx}\right)+2y\frac{dy}{dx}&=0&&\text{implicit differentiation}",
      r"(2y-x)\frac{dy}{dx}&=y-2x",
      r"\frac{dy}{dx}&=\frac{y-2x}{2y-x}")+
    P(r"The tangent is horizontal when \(\dfrac{dy}{dx}=0\).")+
    A(r"y-2x&=0",
      r"y&=2x")+
    P(r"Substitute into the curve.")+
    A(r"x^2-x(2x)+(2x)^2&=3",
      r"3x^2&=3",
      r"x&=\pm1",
      r"y&=\pm2")+
    P(r"\(2y-x\ne0\) at both points.")+
    P(r"\(\boxed{(1,2)\ \text{and}\ (-1,-2)}\)")),
 dict(id="d24q8",sec="8H",kind="worded",tech="CAS",q=r"For \(f(x)=e^{2x}\sin x\), \(x\in[0,\pi]\), find \(f'(x)\) and the coordinates of the stationary point, correct to three decimal places.",
  chk=[("diff(exp(2*x)*sin(x),x)","exp(2*x)*(2*sin(x)+cos(x))"),("pi-atan(Rational(1,2))","2.678"),("exp(2*(pi-atan(Rational(1,2))))*sin(pi-atan(Rational(1,2)))","94.743")],
  s=A(r"f'(x)&=2e^{2x}\sin x+e^{2x}\cos x&&\text{product rule}",
      r"&=e^{2x}(2\sin x+\cos x)",
      r"2\sin x+\cos x&=0&&\text{$e^{2x}\ne0$}",
      r"\tan x&=-\tfrac12",
      r"x&=\pi-\tan^{-1}\tfrac12&&\text{$x\in[0,\pi]$: second quadrant}",
      r"&\approx2.678",
      r"f(2.678)&\approx94.743")+
    P(r"\(f'(x)\) changes from positive to negative there, so it's a local maximum.")+
    P(r"\(\boxed{(2.678,\ 94.743),\ \text{a local max}}\)")+
    CAS("solve(d/dx(e^(2x)·sin(x))=0,x) | 0≤x≤π", "solve(diff(e^(2x)×sin(x),x)=0,x,0,π)")),
])

# ---------------- Lesson 25: Chapter 8 review ----------------
W[25] = dict(
summary=r"""<p>Checklist: chain, product and quotient rules; inverse circular derivatives; \(\frac{dy}{dx}=1/\frac{dx}{dy}\); second derivatives and points of inflection; related rates; rational functions with their asymptotes; implicit differentiation. Technology-free.</p>""",
examples=[],
qs=[
 dict(id="d25q1",sec="8C",kind="mc",tech="TF",q=r"\(\dfrac{d}{dx}\cos^{-1}(2x)\) is",
  opts=[r"\(\frac{2}{\sqrt{1-4x^2}}\)",r"\(\frac{-2}{\sqrt{1-4x^2}}\)",r"\(\frac{-1}{\sqrt{1-4x^2}}\)",r"\(\frac{-2}{\sqrt{1-2x^2}}\)",r"\(-2\sin^{-1}(2x)\)"],chk=[("diff(acos(2*x),x)","-2/sqrt(1-4*x**2)")],
  s=A(r"\frac{d}{dx}\cos^{-1}(2x)&=\frac{-1}{\sqrt{1-(2x)^2}}\times2&&\text{chain rule}",
      r"&=\frac{-2}{\sqrt{1-4x^2}}")+
    P(r"\(\boxed{\text{B}}\)")),
 dict(id="d25q2",sec="8D",kind="mc",tech="TF",q=r"If \(f(x)=e^{x^2}\), then \(f''(0)\) is",
  opts=[r"\(0\)",r"\(1\)",r"\(2\)",r"\(4\)",r"\(e\)"],chk=[("diff(exp(x**2),x,2).subs(x,0)","2")],
  s=A(r"f'(x)&=2xe^{x^2}&&\text{chain rule}",
      r"f''(x)&=2e^{x^2}+2x\cdot2xe^{x^2}&&\text{product rule}",
      r"&=(2+4x^2)e^{x^2}",
      r"f''(0)&=2")+
    P(r"\(\boxed{\text{C}}\)")),
 dict(id="d25q3",sec="8G",kind="mc",tech="TF",q=r"The graph of \(y=\dfrac{2x^2-x+1}{x}\) has an oblique asymptote with equation",
  opts=[r"\(y=2x\)",r"\(y=2x-1\)",r"\(y=2x+1\)",r"\(x=0\)",r"\(y=x-1\)"],chk=[("simplify((2*x**2-x+1)/x-(2*x-1+1/x))","0")],
  s=A(r"\frac{2x^2-x+1}{x}&=2x-1+\frac1x&&\text{divide each term by $x$}")+
    P(r"As \(x\to\pm\infty\), \(\frac1x\to0\), so the graph approaches \(y=2x-1\).")+
    P(r"\(\boxed{\text{B}}\)")),
 dict(id="d25q4",sec="8I",kind="mc",tech="TF",q=r"For the curve \(x^3+y^3=9\), the gradient at \((1,2)\) is",
  opts=[r"\(-\frac14\)",r"\(-4\)",r"\(\frac14\)",r"\(-\frac12\)",r"\(-2\)"],chk=[("idiff(x**3+y**3-9,y,x).subs({x:1,y:2})","-Rational(1,4)")],
  s=A(r"3x^2+3y^2\frac{dy}{dx}&=0&&\text{implicit differentiation}",
      r"\frac{dy}{dx}&=-\frac{x^2}{y^2}",
      r"\text{At }(1,2):\ \frac{dy}{dx}&=-\frac14")+
    P(r"\(\boxed{\text{A}}\)")),
 dict(id="d25q5",sec="8E",kind="mc",tech="TF",q=r"The number of points of inflection on the graph of \(y=x^5-5x^4\) is",
  opts=[r"\(0\)",r"\(1\)",r"\(2\)",r"\(3\)",r"\(4\)"],chk=[("factor(diff(m**5-5*m**4,m,2))","20*m**2*(m-3)")],
  s=A(r"y'&=5x^4-20x^3",
      r"y''&=20x^3-60x^2",
      r"&=20x^2(x-3)")+
    P(r"\(y''=0\) at \(x=0\) and \(x=3\). At \(x=0\), \(y''\) is negative on both sides, so the concavity doesn't change. At \(x=3\) it changes from negative to positive. There's one point of inflection.")+
    P(r"\(\boxed{\text{B}}\)")),
 dict(id="d25q6",sec="8F",kind="mc",tech="TF",q=r"The area of a square grows at \(8\) cm²/s. When the side is \(4\) cm, the side grows at",
  opts=[r"\(\frac12\) cm/s",r"\(1\) cm/s",r"\(2\) cm/s",r"\(4\) cm/s",r"\(32\) cm/s"],chk=[("8/(2*4)","1")],
  s=A(r"A&=s^2",
      r"\frac{dA}{ds}&=2s",
      r"\frac{dA}{dt}&=2s\,\frac{ds}{dt}&&\text{chain rule}",
      r"8&=2(4)\,\frac{ds}{dt}",
      r"\frac{ds}{dt}&=1")+
    P(r"\(\boxed{\text{B}}\)")),
 dict(id="d25q7",sec="8B",kind="worded",tech="TF",q=r"Given \(x=ye^y\), find \(\dfrac{dy}{dx}\) in terms of \(y\), and its value at the origin.",
  chk=[("1/diff(y*exp(y),y)","exp(-y)/(1+y)"),("1/diff(m*exp(m),m).subs(m,0)","1")],
  s=A(r"\frac{dx}{dy}&=e^y+ye^y&&\text{product rule}",
      r"&=e^y(1+y)",
      r"\frac{dy}{dx}&=\frac{1}{e^y(1+y)}&&\text{reciprocal}",
      r"\text{At }y=0:\ \frac{dy}{dx}&=\frac{1}{1\times1}",
      r"&=1",
      r"&\boxed{\tfrac{1}{e^y(1+y)};\ 1}")),
 dict(id="d25q8",sec="8G",kind="ext",tech="TF",min=15,q=r"Let \(f(x)=\dfrac{x^2}{x-1}\).",
  parts=[r"Show that \(f(x)=x+1+\dfrac{1}{x-1}\) and state the equations of the asymptotes.", r"Find the stationary points and their nature.", r"Find \(f''(x)\) and describe the concavity.", r"State the range of \(f\)."],
  chk=[("simplify(x**2/(x-1)-(x+1+1/(x-1)))","0"),("solve(1-1/(m-1)**2,m)","[0,2]"),("[v**2/(v-1) for v in (Integer(0),Integer(2))]","[0,4]"),("simplify(diff(m**2/(m-1),m,2)-2/(m-1)**3)","0")],
  s=P(r"<b>a.</b>")+
    A(r"x^2&=(x-1)(x+1)+1",
      r"\frac{x^2}{x-1}&=\frac{(x-1)(x+1)+1}{x-1}",
      r"&=x+1+\frac1{x-1}")+
    P(r"as required. The graph is undefined at \(x=1\), and \(\frac1{x-1}\to0\) as \(x\to\pm\infty\).")+
    A(r"&\boxed{x=1,\ y=x+1}")+
    P(r"<b>b.</b>")+
    A(r"f'(x)&=1-\frac{1}{(x-1)^2}",
      r"1-\frac1{(x-1)^2}&=0&&\text{stationary points}",
      r"(x-1)^2&=1",
      r"x&=0\ \text{or}\ x=2",
      r"f''(x)&=\frac{2}{(x-1)^3}",
      r"f''(0)&=-2&&\text{negative: local maximum, $f(0)=0$}",
      r"f''(2)&=2&&\text{positive: local minimum, $f(2)=4$}")+
    P(r"\(\boxed{\text{local max }(0,0),\ \text{local min }(2,4)}\)")+
    P(r"<b>c.</b>")+
    A(r"f''(x)&=\frac{2}{(x-1)^3}")+
    P(r"The sign of \(f''(x)\) is the sign of \(x-1\).")+
    P(r"\(\boxed{\text{concave down for }x\lt1,\ \text{up for }x\gt1}\)")+
    P(r"There's no point of inflection, because \(x=1\) isn't in the domain.")+
    P(r"<b>d.</b>")+
    P(r"For \(x\lt1\) the greatest value is \(0\), and for \(x\gt1\) the least value is \(4\).")+
    A(r"&\boxed{(-\infty,0]\cup[4,\infty)}")),
 dict(id="d25q9",sec="8I",kind="ext",tech="TF",min=15,q=r"A point \(P\) moves on the circle \(x^2+y^2=25\).",
  parts=[r"Find \(\dfrac{dy}{dx}\) and the tangent at \((3,4)\).", r"Show that \(\dfrac{d^2y}{dx^2}=-\dfrac{25}{y^3}\).", r"When \(P\) is at \((3,4)\), its \(x\)-coordinate increases at \(3\) units/s. Find the rate of change of its \(y\)-coordinate."],
  chk=[("idiff(x**2+y**2-25,y,x).subs({x:3,y:4})","-Rational(3,4)"),("simplify(idiff(x**2+y**2-25,y,x,2).subs(x**2,25-y**2)+25/y**3)","0"),("-Rational(3,4)*3","-Rational(9,4)")],
  s=P(r"<b>a.</b>")+
    A(r"2x+2y\frac{dy}{dx}&=0&&\text{implicit differentiation}",
      r"\frac{dy}{dx}&=-\frac xy",
      r"\text{At }(3,4):\ \frac{dy}{dx}&=-\frac34",
      r"y-4&=-\tfrac34(x-3)",
      r"4y-16&=-3x+9",
      r"&\boxed{3x+4y=25}")+
    P(r"<b>b.</b>")+
    A(r"\frac{d^2y}{dx^2}&=-\frac{y-x\frac{dy}{dx}}{y^2}&&\text{quotient rule on $-\frac xy$}",
      r"&=-\frac{y+\frac{x^2}{y}}{y^2}&&\text{$\frac{dy}{dx}=-\frac xy$}",
      r"&=-\frac{y^2+x^2}{y^3}",
      r"&=-\frac{25}{y^3}&&\text{$x^2+y^2=25$}")+
    P(r"as required.")+
    P(r"<b>c.</b>")+
    A(r"\frac{dy}{dt}&=\frac{dy}{dx}\times\frac{dx}{dt}&&\text{chain rule}",
      r"&=-\tfrac34\times3",
      r"&=\boxed{-\tfrac94\text{ units/s}}")),
])

# ---------------- Lesson 26: Antidifferentiation, inverse circular forms, substitution ----------------
W[26] = dict(
summary=r"""
<ul>
<li><b>Standard forms</b> (9A): \(\int x^n\,dx=\frac{x^{n+1}}{n+1}\) (\(n\ne-1\)), \(\int\frac1x\,dx=\ln|x|\), \(\int e^{kx}dx=\frac1ke^{kx}\), \(\int\sin kx\,dx=-\frac1k\cos kx\), \(\int\cos kx\,dx=\frac1k\sin kx\), \(\int\sec^2kx\,dx=\frac1k\tan kx\). Use an initial condition to find \(c\).</li>
<li><b>Inverse circular forms</b> (9B): \(\int\dfrac{dx}{\sqrt{a^2-x^2}}=\sin^{-1}\dfrac xa+c\), \(\int\dfrac{-dx}{\sqrt{a^2-x^2}}=\cos^{-1}\dfrac xa+c\), \(\int\dfrac{a\,dx}{a^2+x^2}=\tan^{-1}\dfrac xa+c\).</li>
<li><b>Substitution</b> (9C): spot an inner function \(u\) whose derivative is also there (up to a constant): \(\int f(g(x))g'(x)\,dx=\int f(u)\,du\). Write \(du=g'(x)\,dx\), change everything to \(u\), integrate, substitute back. \(\int\frac{f'(x)}{f(x)}dx=\ln|f(x)|+c\).</li>
</ul>""",
examples=[
 dict(q=r"Find \(\displaystyle\int\frac{2x}{x^2+3}\,dx\).",
      s=A(r"u&=x^2+3,\ du=2x\,dx",r"\int\frac{du}{u}&=\ln u+c=\boxed{\ln(x^2+3)+c}")),
 dict(q=r"Find \(\displaystyle\int\frac{dx}{\sqrt{25-x^2}}\).",
      s=A(r"&=\boxed{\sin^{-1}\frac x5+c}&&a=5")),
],
qs=[
 dict(id="d26q1",sec="9A",kind="drill",tech="TF",q=r"Find each antiderivative.",
  parts=[r"\(\displaystyle\int\left(3x^2+\frac2x-e^{-2x}\right)dx\), \(x\gt0\)", r"\(\displaystyle\int\sec^2(3x)\,dx\)", r"\(\displaystyle\int(2x+1)^4\,dx\)"],
  chk=[("diff(x**3+2*log(x)+exp(-2*x)/2,x)","3*x**2+2/x-exp(-2*x)"),("diff(tan(3*x)/3,x)","1/cos(3*x)**2"),("diff((2*x+1)**5/10,x)","(2*x+1)**4")],
  s=P(r"<b>a.</b>")+
    P(r"Antidifferentiate each term.")+
    A(r"\int3x^2\,dx&=x^3",
      r"\int\frac2x\,dx&=2\ln x&&\text{$x\gt0$}",
      r"\int-e^{-2x}\,dx&=\tfrac12e^{-2x}",
      r"&\boxed{x^3+2\ln x+\tfrac12e^{-2x}+c}")+
    P(r"<b>b.</b>")+
    A(r"\int\sec^2(kx)\,dx&=\tfrac1k\tan(kx)+c&&\text{standard form, $k=3$}",
      r"\int\sec^2(3x)\,dx&=\boxed{\tfrac13\tan(3x)+c}")+
    P(r"<b>c.</b>")+
    A(r"\int(ax+b)^n\,dx&=\frac{(ax+b)^{n+1}}{a(n+1)}+c&&\text{standard form}",
      r"\int(2x+1)^4\,dx&=\frac{(2x+1)^5}{2\times5}+c",
      r"&=\boxed{\tfrac{1}{10}(2x+1)^5+c}")),
 dict(id="d26q2",sec="9A",kind="worded",tech="TF",q=r"Given \(f'(x)=6x-4\sin2x\) and \(f(0)=1\), find \(f(x)\).",
  chk=[("diff(3*x**2+2*cos(2*x)-1,x)","6*x-4*sin(2*x)"),("(3*m**2+2*cos(2*m)-1).subs(m,0)","1")],
  s=A(r"f(x)&=3x^2+2\cos2x+c",
      r"f(0)&=2+c=1",
      r"c&=-1",
      r"&\boxed{f(x)=3x^2+2\cos2x-1}")),
 dict(id="d26q3",sec="9B",kind="drill",tech="TF",q=r"Find each antiderivative.",
  parts=[r"\(\displaystyle\int\frac{dx}{\sqrt{9-x^2}}\)", r"\(\displaystyle\int\frac{4}{4+x^2}\,dx\)", r"\(\displaystyle\int\frac{-1}{\sqrt{1-4x^2}}\,dx\)"],
  chk=[("diff(asin(x/3),x)","1/sqrt(9-x**2)"),("diff(2*atan(x/2),x)","4/(4+x**2)"),("diff(acos(2*x)/2,x)","-1/sqrt(1-4*x**2)")],
  s=P(r"<b>a.</b>")+
    A(r"\int\frac{dx}{\sqrt{a^2-x^2}}&=\sin^{-1}\frac xa+c&&\text{standard form, $a=3$}",
      r"\int\frac{dx}{\sqrt{9-x^2}}&=\boxed{\sin^{-1}\tfrac x3+c}")+
    P(r"<b>b.</b>")+
    A(r"\int\frac{a}{a^2+x^2}dx&=\tan^{-1}\frac xa+c&&\text{standard form, $a=2$}",
      r"\int\frac{4}{4+x^2}dx&=2\int\frac{2}{2^2+x^2}dx",
      r"&=\boxed{2\tan^{-1}\tfrac x2+c}")+
    P(r"<b>c.</b>")+
    A(r"\int\frac{-1}{\sqrt{1-4x^2}}dx&=\int\frac{-1}{\sqrt{4\left(\frac14-x^2\right)}}dx&&\text{take out a factor of $4$}",
      r"&=\frac12\int\frac{-1}{\sqrt{\left(\frac12\right)^2-x^2}}dx",
      r"&=\boxed{\tfrac12\cos^{-1}(2x)+c}")),
 dict(id="d26q4",sec="9B",kind="worded",tech="TF",q=r"Evaluate \(\displaystyle\int_0^3\frac{dx}{9+x^2}\).",
  chk=[("integrate(1/(9+x**2),(x,0,3))","pi/12")],
  s=A(r"\int_0^3\frac{dx}{9+x^2}&=\frac13\int_0^3\frac{3}{3^2+x^2}dx&&\text{standard form, $a=3$}",
      r"&=\frac13\left[\tan^{-1}\frac x3\right]_0^3",
      r"&=\frac13\left(\tan^{-1}1-\tan^{-1}0\right)",
      r"&=\frac13\times\frac\pi4",
      r"&=\boxed{\frac{\pi}{12}}")),
 dict(id="d26q5",sec="9B",kind="worded",tech="TF",q=r"Evaluate \(\displaystyle\int_0^1\frac{dx}{\sqrt{4-x^2}}\) and \(\displaystyle\int_0^{\sqrt3}\frac{-2}{\sqrt{4-x^2}}\,dx\).",
  chk=[("integrate(1/sqrt(4-x**2),(x,0,1))","pi/6"),("integrate(-2/sqrt(4-x**2),(x,0,sqrt(3)))","-2*pi/3")],
  s=A(r"\int_0^1\frac{dx}{\sqrt{4-x^2}}&=\left[\sin^{-1}\tfrac x2\right]_0^1&&\text{$a=2$}",
      r"&=\sin^{-1}\tfrac12-\sin^{-1}0",
      r"&=\tfrac\pi6",
      r"\int_0^{\sqrt3}\frac{-2}{\sqrt{4-x^2}}\,dx&=2\left[\cos^{-1}\tfrac x2\right]_0^{\sqrt3}",
      r"&=2\left(\cos^{-1}\tfrac{\sqrt3}2-\cos^{-1}0\right)",
      r"&=2\left(\tfrac\pi6-\tfrac\pi2\right)",
      r"&=-\tfrac{2\pi}3",
      r"&\boxed{\tfrac\pi6;\ -\tfrac{2\pi}{3}}")),
 dict(id="d26q6",sec="9C",kind="drill",tech="TF",q=r"Use a substitution to find each antiderivative.",
  parts=[r"\(\displaystyle\int x(x^2+1)^3\,dx\)", r"\(\displaystyle\int\sin x\cos^4x\,dx\)", r"\(\displaystyle\int\frac{e^x}{1+e^x}\,dx\)"],
  chk=[("diff((x**2+1)**4/8,x)","x*(x**2+1)**3"),("diff(-cos(x)**5/5,x)","sin(x)*cos(x)**4"),("diff(log(1+exp(x)),x)","exp(x)/(1+exp(x))")],
  s=P(r"<b>a.</b>")+
    P(r"Let \(u=x^2+1\), so \(du=2x\,dx\).")+
    A(r"\int x(x^2+1)^3\,dx&=\tfrac12\int u^3\,du",
      r"&=\tfrac12\times\tfrac{u^4}4+c",
      r"&=\boxed{\tfrac18(x^2+1)^4+c}")+
    P(r"<b>b.</b>")+
    P(r"Let \(u=\cos x\), so \(du=-\sin x\,dx\).")+
    A(r"\int\sin x\cos^4x\,dx&=-\int u^4\,du",
      r"&=-\tfrac{u^5}5+c",
      r"&=\boxed{-\tfrac15\cos^5x+c}")+
    P(r"<b>c.</b>")+
    P(r"Let \(u=1+e^x\), so \(du=e^x\,dx\).")+
    A(r"\int\frac{e^x}{1+e^x}\,dx&=\int\frac1u\,du",
      r"&=\ln|u|+c",
      r"&=\boxed{\ln(1+e^x)+c}&&\text{$1+e^x\gt0$}")),
 dict(id="d26q7",sec="9C",kind="worded",tech="TF",q=r"Use the substitution \(u=x+1\) to find \(\displaystyle\int\frac{x}{\sqrt{x+1}}\,dx\).",
  chk=[("diff(Rational(2,3)*(x+1)**Rational(3,2)-2*sqrt(x+1),x)","x/sqrt(x+1)")],
  s=P(r"Let \(u=x+1\), so \(x=u-1\) and \(dx=du\).")+
    A(r"\int\frac{x}{\sqrt{x+1}}\,dx&=\int\frac{u-1}{\sqrt u}\,du",
      r"&=\int\left(u^{\frac12}-u^{-\frac12}\right)du",
      r"&=\tfrac23u^{\frac32}-2u^{\frac12}+c",
      r"&\boxed{\tfrac23(x+1)^{\frac32}-2\sqrt{x+1}+c}")),
 dict(id="d26q8",sec="9C",kind="worded",tech="TF",q=r"Find \(\displaystyle\int\frac{\ln x}{x}\,dx\) and \(\displaystyle\int\tan x\,dx\) (for \(0\lt x\lt\frac\pi2\)).",
  chk=[("diff(log(x)**2/2,x)","log(x)/x"),("diff(-log(cos(x)),x)","tan(x)")],
  s=P(r"For the first, let \(u=\ln x\), so \(du=\frac1x\,dx\).")+
    A(r"\int\frac{\ln x}{x}\,dx&=\int u\,du",
      r"&=\tfrac12u^2+c",
      r"&=\tfrac12(\ln x)^2+c")+
    P(r"For the second, let \(u=\cos x\), so \(du=-\sin x\,dx\).")+
    A(r"\int\tan x\,dx&=\int\frac{\sin x}{\cos x}\,dx",
      r"&=-\int\frac1u\,du",
      r"&=-\ln(\cos x)+c&&\text{$\cos x\gt0$ here}",
      r"&\boxed{\tfrac12(\ln x)^2+c;\ \ -\ln(\cos x)+c}")),
])

# ---------------- Lesson 27: Definite integrals by substitution, trig identities, further substitution ----------------
W[27] = dict(
summary=r"""
<ul>
<li><b>Definite integrals by substitution</b> (9D): change the limits to \(u\)-values as you substitute, then never go back to \(x\).</li>
<li><b>Trigonometric identities</b> (9E): even powers: \(\sin^2x=\tfrac12(1-\cos2x)\), \(\cos^2x=\tfrac12(1+\cos2x)\). Odd powers: keep one factor and convert the rest, \(\sin^3x=\sin x(1-\cos^2x)\), then \(u=\cos x\). Products: \(2\sin A\cos B=\sin(A+B)+\sin(A-B)\). \(\tan^2x=\sec^2x-1\).</li>
<li><b>Further substitution</b> (9F): when the derivative of the inner function isn't there, write \(x\) in terms of \(u\) and replace every \(x\), including in \(dx\). For \(\sqrt{a^2-x^2}\), try \(x=a\sin\theta\).</li>
</ul>""",
examples=[
 dict(q=r"Evaluate \(\displaystyle\int_0^{\pi/2}\cos^2x\,dx\).",
      s=A(r"&=\tfrac12\int_0^{\pi/2}(1+\cos2x)\,dx=\tfrac12\left[x+\tfrac12\sin2x\right]_0^{\pi/2}=\boxed{\tfrac\pi4}")),
 dict(q=r"Evaluate \(\displaystyle\int_0^2x(x^2+1)^2\,dx\).",
      s=A(r"u&=x^2+1:\ x=0\to u=1,\ x=2\to u=5",r"&=\tfrac12\int_1^5u^2du=\tfrac16\left[u^3\right]_1^5=\tfrac{124}{6}=\boxed{\tfrac{62}{3}}")),
],
qs=[
 dict(id="d27q1",sec="9D",kind="worded",tech="TF",q=r"Evaluate \(\displaystyle\int_0^1xe^{x^2}\,dx\).",
  chk=[("integrate(x*exp(x**2),(x,0,1))","(E-1)/2")],
  s=P(r"Let \(u=x^2\), so \(du=2x\,dx\). When \(x=0\), \(u=0\); when \(x=1\), \(u=1\).")+
    A(r"\int_0^1xe^{x^2}\,dx&=\tfrac12\int_0^1e^u\,du",
      r"&=\tfrac12\left[e^u\right]_0^1",
      r"&=\boxed{\tfrac12(e-1)}")),
 dict(id="d27q2",sec="9D",kind="worded",tech="TF",q=r"Evaluate \(\displaystyle\int_0^{\pi/2}\sin x\cos^2x\,dx\).",
  chk=[("integrate(sin(x)*cos(x)**2,(x,0,pi/2))","Rational(1,3)")],
  s=P(r"Let \(u=\cos x\), so \(du=-\sin x\,dx\). When \(x=0\), \(u=1\); when \(x=\frac\pi2\), \(u=0\).")+
    A(r"\int_0^{\pi/2}\sin x\cos^2x\,dx&=-\int_1^0u^2\,du",
      r"&=\int_0^1u^2\,du&&\text{swap the limits}",
      r"&=\left[\tfrac{u^3}3\right]_0^1",
      r"&=\boxed{\tfrac13}")),
 dict(id="d27q3",sec="9D",kind="worded",tech="TF",q=r"Evaluate \(\displaystyle\int_1^e\frac{(\ln x)^2}{x}\,dx\).",
  chk=[("integrate(log(x)**2/x,(x,1,E))","Rational(1,3)")],
  s=P(r"Let \(u=\ln x\), so \(du=\frac1x\,dx\). When \(x=1\), \(u=0\); when \(x=e\), \(u=1\).")+
    A(r"\int_1^e\frac{(\ln x)^2}{x}\,dx&=\int_0^1u^2\,du",
      r"&=\left[\tfrac{u^3}3\right]_0^1",
      r"&=\boxed{\tfrac13}")),
 dict(id="d27q4",sec="9E",kind="drill",tech="TF",q=r"Find each antiderivative.",
  parts=[r"\(\displaystyle\int\sin^2x\,dx\)", r"\(\displaystyle\int\cos^2(3x)\,dx\)"],
  chk=[("simplify(diff(x/2-sin(2*x)/4,x)-sin(x)**2)","0"),("simplify(diff(x/2+sin(6*x)/12,x)-cos(3*x)**2)","0")],
  s=P(r"<b>a.</b>")+
    A(r"\sin^2x&=\tfrac12(1-\cos2x)&&\text{double angle}",
      r"\int\sin^2x\,dx&=\tfrac12\int(1-\cos2x)\,dx",
      r"&=\tfrac12\left(x-\tfrac12\sin2x\right)+c",
      r"&=\boxed{\tfrac x2-\tfrac14\sin2x+c}")+
    P(r"<b>b.</b>")+
    A(r"\cos^2(3x)&=\tfrac12(1+\cos6x)&&\text{double angle}",
      r"\int\cos^2(3x)\,dx&=\tfrac12\int(1+\cos6x)\,dx",
      r"&=\tfrac12\left(x+\tfrac16\sin6x\right)+c",
      r"&=\boxed{\tfrac x2+\tfrac1{12}\sin6x+c}")),
 dict(id="d27q5",sec="9E",kind="worded",tech="TF",q=r"Evaluate \(\displaystyle\int_0^{\pi/2}\sin^3x\,dx\).",
  chk=[("integrate(sin(x)**3,(x,0,pi/2))","Rational(2,3)")],
  s=P(r"The power is odd, so split off one \(\sin x\).")+
    A(r"\sin^3x&=\sin x(1-\cos^2x)")+
    P(r"Let \(u=\cos x\), so \(du=-\sin x\,dx\). When \(x=0\), \(u=1\); when \(x=\frac\pi2\), \(u=0\).")+
    A(r"\int_0^{\pi/2}\sin^3x\,dx&=-\int_1^0(1-u^2)\,du",
      r"&=\int_0^1(1-u^2)\,du",
      r"&=\left[u-\tfrac{u^3}3\right]_0^1",
      r"&=1-\tfrac13",
      r"&=\boxed{\tfrac23}")),
 dict(id="d27q6",sec="9E",kind="worded",tech="TF",q=r"Find \(\displaystyle\int\sin3x\cos x\,dx\).",
  chk=[("simplify(diff(-cos(4*x)/8-cos(2*x)/4,x)-sin(3*x)*cos(x))","0")],
  s=A(r"2\sin A\cos B&=\sin(A+B)+\sin(A-B)&&\text{product to sum}",
      r"\sin3x\cos x&=\tfrac12(\sin4x+\sin2x)",
      r"\int\sin3x\cos x\,dx&=\tfrac12\int(\sin4x+\sin2x)\,dx",
      r"&=\tfrac12\left(-\tfrac14\cos4x-\tfrac12\cos2x\right)+c",
      r"&\boxed{-\tfrac18\cos4x-\tfrac14\cos2x+c}")),
 dict(id="d27q7",sec="9E",kind="worded",tech="TF",q=r"Evaluate \(\displaystyle\int_0^{\pi/4}\tan^2x\,dx\).",
  chk=[("integrate(tan(x)**2,(x,0,pi/4))","1-pi/4")],
  s=A(r"\int_0^{\pi/4}\tan^2x\,dx&=\int_0^{\pi/4}(\sec^2x-1)\,dx&&\text{identity}",
      r"&=\left[\tan x-x\right]_0^{\pi/4}",
      r"&=\left(1-\tfrac\pi4\right)-0",
      r"&=\boxed{1-\tfrac\pi4}")),
 dict(id="d27q8",sec="9F",kind="worded",tech="TF",q=r"Use the substitution \(u=2x-1\) to find \(\displaystyle\int x\sqrt{2x-1}\,dx\).",
  chk=[("simplify(diff((2*x-1)**Rational(5,2)/10+(2*x-1)**Rational(3,2)/6,x)-x*sqrt(2*x-1))","0")],
  s=P(r"Let \(u=2x-1\), so \(x=\frac{u+1}2\) and \(dx=\frac12du\).")+
    A(r"\int x\sqrt{2x-1}\,dx&=\int\frac{u+1}{2}\,u^{\frac12}\times\tfrac12\,du",
      r"&=\tfrac14\int\left(u^{\frac32}+u^{\frac12}\right)du",
      r"&=\tfrac14\left(\tfrac25u^{\frac52}+\tfrac23u^{\frac32}\right)+c",
      r"&=\tfrac1{10}u^{\frac52}+\tfrac16u^{\frac32}+c")+
    P(r"\(\boxed{\tfrac1{10}(2x-1)^{\frac52}+\tfrac16(2x-1)^{\frac32}+c}\)")),
 dict(id="d27q9",sec="9F",kind="worded",tech="TF",q=r"Use \(x=\sin\theta\) to evaluate \(\displaystyle\int_0^1\sqrt{1-x^2}\,dx\), and explain the answer geometrically.",
  chk=[("integrate(sqrt(1-x**2),(x,0,1))","pi/4")],
  s=P(r"Let \(x=\sin\theta\), so \(dx=\cos\theta\,d\theta\). When \(x=0\), \(\theta=0\); when \(x=1\), \(\theta=\frac\pi2\).")+
    A(r"\int_0^1\sqrt{1-x^2}\,dx&=\int_0^{\pi/2}\sqrt{1-\sin^2\theta}\,\cos\theta\,d\theta",
      r"&=\int_0^{\pi/2}\cos^2\theta\,d\theta&&\text{$\cos\theta\ge0$ here}",
      r"&=\tfrac12\int_0^{\pi/2}(1+\cos2\theta)\,d\theta",
      r"&=\tfrac12\left[\theta+\tfrac12\sin2\theta\right]_0^{\pi/2}",
      r"&=\boxed{\tfrac\pi4}")+
    P(r"\(y=\sqrt{1-x^2}\) is the top half of the unit circle, so the integral is the area of a quarter of that circle: \(\frac14\times\pi\times1^2=\frac\pi4\).")),
])

# ---------------- Lesson 28: Redo flagged + mixed set, differentiation and integration ----------------
W[28] = dict(
summary=r"""<p>Start with the flagged questions listed above: re-attempt each before you look at the solution. Then do the new mixed set below.</p>""",
examples=[],
qs=[
 dict(id="d28q1",sec="8C",kind="worded",tech="TF",q=r"Differentiate \(x\tan^{-1}x\), and hence find \(\displaystyle\int\tan^{-1}x\,dx\).",
  chk=[("diff(x*atan(x),x)","atan(x)+x/(1+x**2)"),("diff(x*atan(x)-log(1+x**2)/2,x)","atan(x)")],
  s=A(r"\frac{d}{dx}\left(x\tan^{-1}x\right)&=\tan^{-1}x+\frac{x}{1+x^2}&&\text{product rule}")+
    P(r"Integrate both sides, then make \(\int\tan^{-1}x\,dx\) the subject.")+
    A(r"x\tan^{-1}x&=\int\tan^{-1}x\,dx+\int\frac x{1+x^2}\,dx",
      r"\int\tan^{-1}x\,dx&=x\tan^{-1}x-\int\frac{x}{1+x^2}\,dx",
      r"\int\frac x{1+x^2}\,dx&=\tfrac12\ln(1+x^2)&&\text{$u=1+x^2$}",
      r"&\boxed{x\tan^{-1}x-\tfrac12\ln(1+x^2)+c}")),
 dict(id="d28q2",sec="8I",kind="worded",tech="TF",q=r"Find the gradient of \(y^3+xy=10\) at \((2,2)\).",
  chk=[("idiff(y**3+x*y-10,y,x).subs({x:2,y:2})","-Rational(1,7)")],
  s=A(r"3y^2\frac{dy}{dx}+y+x\frac{dy}{dx}&=0&&\text{implicit, product rule on $xy$}",
      r"(3y^2+x)\frac{dy}{dx}&=-y",
      r"\frac{dy}{dx}&=\frac{-y}{3y^2+x}",
      r"\text{At }(2,2):\ \frac{dy}{dx}&=\frac{-2}{12+2}",
      r"&=\boxed{-\tfrac17}")),
 dict(id="d28q3",sec="9B",kind="worded",tech="TF",q=r"Complete the square to find \(\displaystyle\int\frac{dx}{x^2+2x+5}\).",
  chk=[("diff(atan((x+1)/2)/2,x)","1/(x**2+2*x+5)")],
  s=A(r"x^2+2x+5&=x^2+2x+1+4&&\text{complete the square}",
      r"&=(x+1)^2+2^2",
      r"\int\frac{dx}{x^2+2x+5}&=\tfrac12\int\frac{2}{(x+1)^2+2^2}\,dx&&\text{$\tan^{-1}\frac ua$ with $u=x+1$, $a=2$}",
      r"&=\boxed{\tfrac12\tan^{-1}\tfrac{x+1}{2}+c}")),
 dict(id="d28q4",sec="9C",kind="worded",tech="TF",q=r"Evaluate \(\displaystyle\int_0^{\pi/2}\cos x\,e^{\sin x}\,dx\).",
  chk=[("integrate(cos(x)*exp(sin(x)),(x,0,pi/2))","E-1")],
  s=P(r"Let \(u=\sin x\), so \(du=\cos x\,dx\). When \(x=0\), \(u=0\); when \(x=\frac\pi2\), \(u=1\).")+
    A(r"\int_0^{\pi/2}\cos x\,e^{\sin x}\,dx&=\int_0^1e^u\,du",
      r"&=\left[e^u\right]_0^1",
      r"&=\boxed{e-1}")),
 dict(id="d28q5",sec="9E",kind="worded",tech="TF",q=r"Evaluate \(\displaystyle\int_0^{\pi}\cos^2x\,dx\).",
  chk=[("integrate(cos(x)**2,(x,0,pi))","pi/2")],
  s=A(r"\int_0^\pi\cos^2x\,dx&=\tfrac12\int_0^\pi(1+\cos2x)\,dx&&\text{double angle}",
      r"&=\tfrac12\left[x+\tfrac12\sin2x\right]_0^\pi",
      r"&=\tfrac12(\pi+0-0)",
      r"&=\boxed{\tfrac\pi2}")),
])

# ---------------- Lesson 29: Partial fractions, integration by parts, mixed techniques ----------------
W[29] = dict(
summary=r"""
<ul>
<li><b>Partial fractions</b> (9G): for \(\frac{P(x)}{Q(x)}\) with \(\deg P\lt\deg Q\): \(\frac{A}{x-a}\) for each linear factor; \(\frac{A}{x-a}+\frac{B}{(x-a)^2}\) for a repeated factor; \(\frac{Ax+B}{x^2+bx+c}\) for an irreducible quadratic. If \(\deg P\ge\deg Q\), divide first. Each \(\frac{A}{x-a}\) integrates to \(A\ln|x-a|\).</li>
<li><b>By parts</b> (9H): \(\int u\frac{dv}{dx}dx=uv-\int v\frac{du}{dx}dx\). Choose \(u\) to get simpler when differentiated (\(\ln x\), \(x^n\), \(\tan^{-1}x\)); \(\frac{dv}{dx}\) is what you can integrate (\(e^x\), \(\sin x\)). For \(\int e^x\sin x\,dx\), use parts twice and solve for the integral.</li>
<li><b>Choosing a method</b> (9I): standard form? derivative of the inside present (substitution)? rational function (partial fractions)? product of unlike types (parts)? trig powers (identities)?</li>
</ul>""",
examples=[
 dict(q=r"Find \(\displaystyle\int\frac{5}{(x-2)(x+3)}\,dx\).",
      s=A(r"\frac{5}{(x-2)(x+3)}&=\frac{1}{x-2}-\frac{1}{x+3}&&\text{cover-up: }x=2\to1,\ x=-3\to-1",r"&\boxed{\ln|x-2|-\ln|x+3|+c}")),
 dict(q=r"Find \(\displaystyle\int x\sin x\,dx\).",
      s=A(r"u=x,\ \tfrac{dv}{dx}=\sin x&\Rightarrow v=-\cos x",r"&=-x\cos x+\int\cos x\,dx=\boxed{\sin x-x\cos x+c}")),
],
qs=[
 dict(id="d29q1",sec="9G",kind="drill",tech="TF",q=r"Find each antiderivative, for \(x\gt1\).",
  parts=[r"\(\displaystyle\int\frac{2}{x^2-1}\,dx\)", r"\(\displaystyle\int\frac{3x+1}{(x+1)(x-1)}\,dx\)"],
  chk=[("simplify(diff(log(x-1)-log(x+1),x)-2/(x**2-1))","0"),("simplify(diff(log(x+1)+2*log(x-1),x)-(3*x+1)/((x+1)*(x-1)))","0")],
  s=P(r"<b>a.</b>")+
    P(r"Use partial fractions.")+
    A(r"\frac{2}{(x-1)(x+1)}&=\frac A{x-1}+\frac B{x+1}",
      r"2&=A(x+1)+B(x-1)",
      r"x=1:\ 2&=2A",
      r"A&=1",
      r"x=-1:\ 2&=-2B",
      r"B&=-1",
      r"\int\frac2{x^2-1}\,dx&=\int\left(\frac1{x-1}-\frac1{x+1}\right)dx",
      r"&\boxed{\ln(x-1)-\ln(x+1)+c=\ln\tfrac{x-1}{x+1}+c}")+
    P(r"<b>b.</b>")+
    A(r"\frac{3x+1}{(x+1)(x-1)}&=\frac A{x+1}+\frac B{x-1}",
      r"3x+1&=A(x-1)+B(x+1)",
      r"x=1:\ 4&=2B",
      r"B&=2",
      r"x=-1:\ -2&=-2A",
      r"A&=1",
      r"\int\frac{3x+1}{(x+1)(x-1)}\,dx&=\int\left(\frac1{x+1}+\frac2{x-1}\right)dx",
      r"&\boxed{\ln(x+1)+2\ln(x-1)+c}")),
 dict(id="d29q2",sec="9G",kind="worded",tech="TF",q=r"Evaluate \(\displaystyle\int_2^3\frac{x+5}{(x-1)(x+2)}\,dx\), giving your answer as a single logarithm.",
  chk=[("simplify(integrate((x+5)/((x-1)*(x+2)),(x,2,3))-log(Rational(16,5)))","0")],
  s=A(r"\frac{x+5}{(x-1)(x+2)}&=\frac A{x-1}+\frac B{x+2}",
      r"x+5&=A(x+2)+B(x-1)",
      r"x=1:\ 6&=3A",
      r"A&=2",
      r"x=-2:\ 3&=-3B",
      r"B&=-1")+
    P(r"Now integrate.")+
    A(r"\int_2^3\frac{x+5}{(x-1)(x+2)}\,dx&=\int_2^3\left(\frac2{x-1}-\frac1{x+2}\right)dx",
      r"&=\left[2\ln(x-1)-\ln(x+2)\right]_2^3",
      r"&=(2\ln2-\ln5)-(0-\ln4)",
      r"&=4\ln2-\ln5&&\text{$\ln4=2\ln2$}",
      r"&=\boxed{\ln\tfrac{16}{5}}")),
 dict(id="d29q3",sec="9G",kind="worded",tech="TF",q=r"Express \(\dfrac{1}{x(x+1)^2}\) in partial fractions and hence find its antiderivative for \(x\gt0\).",
  chk=[("simplify(1/x-1/(x+1)-1/(x+1)**2-1/(x*(x+1)**2))","0"),("simplify(diff(log(x)-log(x+1)+1/(x+1),x)-1/(x*(x+1)**2))","0")],
  s=A(r"\frac1{x(x+1)^2}&=\frac Ax+\frac B{x+1}+\frac C{(x+1)^2}",
      r"1&=A(x+1)^2+Bx(x+1)+Cx",
      r"x=0:\ A&=1",
      r"x=-1:\ 1&=-C",
      r"C&=-1",
      r"0&=A+B&&\text{coefficients of $x^2$}",
      r"B&=-1",
      r"\frac{1}{x(x+1)^2}&=\frac1x-\frac1{x+1}-\frac1{(x+1)^2}")+
    P(r"Integrate each term. For the last one, \(\int-(x+1)^{-2}\,dx=(x+1)^{-1}\).")+
    A(r"&\boxed{\ln x-\ln(x+1)+\frac{1}{x+1}+c}")),
 dict(id="d29q4",sec="9G",kind="worded",tech="TF",q=r"Find \(\displaystyle\int\frac{x^2}{x+1}\,dx\), \(x\gt-1\).",
  chk=[("simplify(diff(x**2/2-x+log(x+1),x)-x**2/(x+1))","0")],
  s=P(r"The numerator's degree is higher than the denominator's, so divide first.")+
    A(r"\frac{x^2}{x+1}&=\frac{(x+1)(x-1)+1}{x+1}",
      r"&=x-1+\frac{1}{x+1}",
      r"\int\frac{x^2}{x+1}\,dx&=\int\left(x-1+\frac1{x+1}\right)dx",
      r"&\boxed{\tfrac{x^2}2-x+\ln(x+1)+c}")),
 dict(id="d29q5",sec="9H",kind="drill",tech="TF",q=r"Integrate by parts.",
  parts=[r"\(\displaystyle\int xe^{2x}\,dx\)", r"\(\displaystyle\int x\cos x\,dx\)", r"\(\displaystyle\int\ln x\,dx\)"],
  chk=[("diff(exp(2*x)*(x/2-Rational(1,4)),x)","x*exp(2*x)"),("diff(x*sin(x)+cos(x),x)","x*cos(x)"),("diff(x*log(x)-x,x)","log(x)")],
  s=P(r"Use \(\displaystyle\int u\frac{dv}{dx}\,dx=uv-\int v\frac{du}{dx}\,dx\).")+
    P(r"<b>a.</b>")+
    P(r"Let \(u=x\) and \(\dfrac{dv}{dx}=e^{2x}\), so \(\dfrac{du}{dx}=1\) and \(v=\frac12e^{2x}\).")+
    A(r"\int xe^{2x}\,dx&=\tfrac12xe^{2x}-\int\tfrac12e^{2x}\,dx",
      r"&=\boxed{\tfrac12xe^{2x}-\tfrac14e^{2x}+c}")+
    P(r"<b>b.</b>")+
    P(r"Let \(u=x\) and \(\dfrac{dv}{dx}=\cos x\), so \(\dfrac{du}{dx}=1\) and \(v=\sin x\).")+
    A(r"\int x\cos x\,dx&=x\sin x-\int\sin x\,dx",
      r"&=\boxed{x\sin x+\cos x+c}")+
    P(r"<b>c.</b>")+
    P(r"Let \(u=\ln x\) and \(\dfrac{dv}{dx}=1\), so \(\dfrac{du}{dx}=\dfrac1x\) and \(v=x\).")+
    A(r"\int\ln x\,dx&=x\ln x-\int x\times\tfrac1x\,dx",
      r"&=x\ln x-\int1\,dx",
      r"&=\boxed{x\ln x-x+c}")),
 dict(id="d29q6",sec="9H",kind="worded",tech="TF",q=r"Evaluate \(\displaystyle\int_0^1x^2e^x\,dx\).",
  chk=[("integrate(x**2*exp(x),(x,0,1))","E-2")],
  s=P(r"Integrate by parts twice. First let \(u=x^2\) and \(\dfrac{dv}{dx}=e^x\).")+
    A(r"\int x^2e^x\,dx&=x^2e^x-2\int xe^x\,dx")+
    P(r"Now let \(u=x\) and \(\dfrac{dv}{dx}=e^x\).")+
    A(r"\int xe^x\,dx&=xe^x-\int e^x\,dx",
      r"&=xe^x-e^x")+
    P(r"Substitute back.")+
    A(r"\int x^2e^x\,dx&=x^2e^x-2(xe^x-e^x)",
      r"&=e^x(x^2-2x+2)",
      r"\int_0^1x^2e^x\,dx&=\left[e^x(x^2-2x+2)\right]_0^1",
      r"&=e(1-2+2)-1(2)",
      r"&=\boxed{e-2}")),
 dict(id="d29q7",sec="9H",kind="worded",tech="TF",q=r"Find \(\displaystyle\int e^x\sin x\,dx\).",
  chk=[("simplify(diff(exp(x)*(sin(x)-cos(x))/2,x)-exp(x)*sin(x))","0")],
  s=P(r"Let \(I\) be the integral and use parts twice, integrating \(e^x\) each time.")+
    A(r"I&=e^x\sin x-\int e^x\cos x\,dx&&\text{$u=\sin x$}",
      r"\int e^x\cos x\,dx&=e^x\cos x+\int e^x\sin x\,dx&&\text{$u=\cos x$}",
      r"&=e^x\cos x+I")+
    P(r"Substitute back. \(I\) appears on both sides, so solve for it.")+
    A(r"I&=e^x\sin x-e^x\cos x-I",
      r"2I&=e^x(\sin x-\cos x)",
      r"&\boxed{I=\tfrac12e^x(\sin x-\cos x)+c}")),
 dict(id="d29q8",sec="9I",kind="worded",tech="TF",q=r"Find \(\displaystyle\int x\tan^{-1}x\,dx\).",
  chk=[("simplify(diff((x**2+1)/2*atan(x)-x/2,x)-x*atan(x))","0")],
  s=P(r"Let \(u=\tan^{-1}x\) and \(\dfrac{dv}{dx}=x\), so \(\dfrac{du}{dx}=\dfrac1{1+x^2}\) and \(v=\dfrac{x^2}2\).")+
    A(r"\int x\tan^{-1}x\,dx&=\tfrac{x^2}2\tan^{-1}x-\tfrac12\int\frac{x^2}{1+x^2}\,dx&&\text{by parts}",
      r"\frac{x^2}{1+x^2}&=\frac{(1+x^2)-1}{1+x^2}",
      r"&=1-\frac{1}{1+x^2}",
      r"\int\frac{x^2}{1+x^2}\,dx&=x-\tan^{-1}x")+
    P(r"Substitute back.")+
    A(r"\int x\tan^{-1}x\,dx&=\tfrac{x^2}2\tan^{-1}x-\tfrac12\left(x-\tan^{-1}x\right)+c",
      r"&\boxed{\tfrac12(x^2+1)\tan^{-1}x-\tfrac x2+c}")),
 dict(id="d29q9",sec="9I",kind="worded",tech="TF",q=r"Find \(\displaystyle\int\frac{dx}{x\ln x}\) for \(x\gt1\), and evaluate \(\displaystyle\int_e^{e^2}\frac{dx}{x\ln x}\).",
  chk=[("diff(log(log(x)),x)","1/(x*log(x))"),("integrate(1/(x*log(x)),(x,E,E**2))","log(2)")],
  s=P(r"Let \(u=\ln x\), so \(du=\frac1x\,dx\).")+
    A(r"\int\frac{dx}{x\ln x}&=\int\frac1u\,du",
      r"&=\ln|u|+c",
      r"&=\ln(\ln x)+c&&\text{$\ln x\gt0$ for $x\gt1$}",
      r"\int_e^{e^2}\frac{dx}{x\ln x}&=\left[\ln(\ln x)\right]_e^{e^2}",
      r"&=\ln2-\ln1",
      r"&=\ln2",
      r"&\boxed{\ln(\ln x)+c;\ \ln2}")),
])

# ---------------- Lesson 30: Chapter 9 review ----------------
W[30] = dict(
summary=r"""<p>Checklist: standard antiderivatives including inverse circular forms; substitution with changed limits; trig powers via identities; partial fractions (including repeated factors and dividing first); integration by parts; picking the method. Technology-free.</p>""",
examples=[],
qs=[
 dict(id="d30q1",sec="9B",kind="mc",tech="TF",q=r"An antiderivative of \(\dfrac{1}{\sqrt{16-x^2}}\) is",
  opts=[r"\(\sin^{-1}(4x)\)",r"\(\frac14\sin^{-1}\frac x4\)",r"\(\sin^{-1}\frac x4\)",r"\(\tan^{-1}\frac x4\)",r"\(4\sin^{-1}\frac x4\)"],chk=[("diff(asin(x/4),x)","1/sqrt(16-x**2)")],
  s=A(r"\int\frac{dx}{\sqrt{a^2-x^2}}&=\sin^{-1}\frac xa+c&&\text{standard form}",
      r"a^2&=16",
      r"a&=4",
      r"\int\frac{dx}{\sqrt{16-x^2}}&=\sin^{-1}\frac x4+c")+
    P(r"\(\boxed{\text{C}}\)")),
 dict(id="d30q2",sec="9A",kind="mc",tech="TF",q=r"\(\displaystyle\int_0^{\pi/4}\sec^2x\,dx\) is",
  opts=[r"\(0\)",r"\(1\)",r"\(\sqrt2\)",r"\(\frac\pi4\)",r"\(2\)"],chk=[("integrate(1/cos(x)**2,(x,0,pi/4))","1")],
  s=A(r"\int_0^{\pi/4}\sec^2x\,dx&=\left[\tan x\right]_0^{\pi/4}",
      r"&=\tan\tfrac\pi4-\tan0",
      r"&=1")+
    P(r"\(\boxed{\text{B}}\)")),
 dict(id="d30q3",sec="9D",kind="mc",tech="TF",q=r"Using \(u=x^2+1\), \(\displaystyle\int_0^1\frac{x}{x^2+1}\,dx\) equals",
  opts=[r"\(\displaystyle\int_0^1\frac1u\,du\)",r"\(\displaystyle\frac12\int_1^2\frac1u\,du\)",r"\(\displaystyle2\int_1^2\frac1u\,du\)",r"\(\displaystyle\frac12\int_0^1\frac1u\,du\)",r"\(\displaystyle\int_1^2\frac1u\,du\)"],
  chk=[("integrate(x/(x**2+1),(x,0,1))","log(2)/2")],
  s=A(r"u&=x^2+1",
      r"du&=2x\,dx",
      r"x\,dx&=\tfrac12\,du")+
    P(r"When \(x=0\), \(u=1\); when \(x=1\), \(u=2\).")+
    A(r"\int_0^1\frac x{x^2+1}\,dx&=\frac12\int_1^2\frac1u\,du")+
    P(r"\(\boxed{\text{B}}\)")),
 dict(id="d30q4",sec="9H",kind="mc",tech="TF",q=r"\(\displaystyle\int xe^x\,dx\) is",
  opts=[r"\(xe^x+c\)",r"\(\frac{x^2}2e^x+c\)",r"\((x-1)e^x+c\)",r"\((x+1)e^x+c\)",r"\(e^x+c\)"],chk=[("diff((x-1)*exp(x),x)","x*exp(x)")],
  s=P(r"Use integration by parts with \(u=x\) and \(\dfrac{dv}{dx}=e^x\).")+
    A(r"\int xe^x\,dx&=xe^x-\int e^x\,dx",
      r"&=xe^x-e^x+c",
      r"&=(x-1)e^x+c")+
    P(r"\(\boxed{\text{C}}\)")),
 dict(id="d30q5",sec="9G",kind="mc",tech="TF",q=r"\(\dfrac{5}{(x-2)(x+3)}\) is equal to",
  opts=[r"\(\frac{1}{x-2}+\frac{1}{x+3}\)",r"\(\frac{1}{x-2}-\frac{1}{x+3}\)",r"\(\frac{5}{x-2}-\frac{5}{x+3}\)",r"\(\frac{-1}{x-2}+\frac{1}{x+3}\)",r"\(\frac{2}{x-2}+\frac{3}{x+3}\)"],
  chk=[("simplify(1/(x-2)-1/(x+3)-5/((x-2)*(x+3)))","0")],s=A(r"\frac5{(x-2)(x+3)}&=\frac A{x-2}+\frac B{x+3}",
      r"5&=A(x+3)+B(x-2)",
      r"x=2:\ 5&=5A",
      r"A&=1",
      r"x=-3:\ 5&=-5B",
      r"B&=-1")+
    P(r"\(\boxed{\text{B}}\)")),
 dict(id="d30q6",sec="9E",kind="mc",tech="TF",q=r"\(\displaystyle\int_0^\pi\sin^2x\,dx\) is",
  opts=[r"\(0\)",r"\(1\)",r"\(\frac\pi4\)",r"\(\frac\pi2\)",r"\(\pi\)"],chk=[("integrate(sin(x)**2,(x,0,pi))","pi/2")],
  s=A(r"\int_0^\pi\sin^2x\,dx&=\tfrac12\int_0^\pi(1-\cos2x)\,dx&&\text{double angle}",
      r"&=\tfrac12\left[x-\tfrac12\sin2x\right]_0^\pi",
      r"&=\tfrac\pi2")+
    P(r"\(\boxed{\text{D}}\)")),
 dict(id="d30q7",sec="9B",kind="worded",tech="TF",q=r"Evaluate \(\displaystyle\int_0^1\frac{1+2x}{1+x^2}\,dx\).",
  chk=[("integrate((1+2*x)/(1+x**2),(x,0,1))","pi/4+log(2)")],
  s=P(r"Split the fraction.")+
    A(r"\int_0^1\frac{1+2x}{1+x^2}\,dx&=\int_0^1\frac{1}{1+x^2}\,dx+\int_0^1\frac{2x}{1+x^2}\,dx",
      r"&=\left[\tan^{-1}x\right]_0^1+\left[\ln(1+x^2)\right]_0^1",
      r"&=\left(\tfrac\pi4-0\right)+(\ln2-0)",
      r"&=\boxed{\tfrac\pi4+\ln2}")),
 dict(id="d30q8",sec="9H",kind="ext",tech="TF",min=15,q=r"Logarithms and integration by parts.",
  parts=[r"Find \(\dfrac{d}{dx}(x\ln x)\).", r"Hence find \(\displaystyle\int\ln x\,dx\).", r"Evaluate \(\displaystyle\int_1^ex\ln x\,dx\).", r"Evaluate \(\displaystyle\int_1^e(\ln x)^2\,dx\)."],
  chk=[("diff(x*log(x),x)","log(x)+1"),("integrate(x*log(x),(x,1,E))","(E**2+1)/4"),("integrate(log(x)**2,(x,1,E))","E-2")],
  s=P(r"<b>a.</b>")+
    A(r"\frac{d}{dx}(x\ln x)&=1\times\ln x+x\times\tfrac1x&&\text{product rule}",
      r"&=\boxed{\ln x+1}")+
    P(r"<b>b.</b>")+
    P(r"Integrate both sides of part a.")+
    A(r"x\ln x&=\int(\ln x+1)\,dx",
      r"&=\int\ln x\,dx+x",
      r"\int\ln x\,dx&=\boxed{x\ln x-x+c}")+
    P(r"<b>c.</b>")+
    P(r"Use parts with \(u=\ln x\) and \(\dfrac{dv}{dx}=x\), so \(v=\dfrac{x^2}2\).")+
    A(r"\int_1^ex\ln x\,dx&=\left[\tfrac{x^2}2\ln x\right]_1^e-\int_1^e\tfrac x2\,dx",
      r"&=\tfrac{e^2}2-\left[\tfrac{x^2}4\right]_1^e",
      r"&=\tfrac{e^2}2-\tfrac{e^2-1}{4}",
      r"&=\boxed{\tfrac{e^2+1}{4}}")+
    P(r"<b>d.</b>")+
    P(r"Use parts with \(u=(\ln x)^2\) and \(\dfrac{dv}{dx}=1\), so \(\dfrac{du}{dx}=\dfrac{2\ln x}x\) and \(v=x\).")+
    A(r"\int_1^e(\ln x)^2\,dx&=\left[x(\ln x)^2\right]_1^e-2\int_1^e\ln x\,dx",
      r"&=e-2\left[x\ln x-x\right]_1^e&&\text{part b}",
      r"&=e-2\left(0-(-1)\right)",
      r"&=\boxed{e-2}")),
 dict(id="d30q9",sec="9G",kind="ext",tech="TF",min=15,q=r"Let \(f(x)=\dfrac{2x+3}{x^2+3x+2}\).",
  parts=[r"Express \(f(x)\) in partial fractions.", r"Hence evaluate \(\displaystyle\int_0^1f(x)\,dx\).", r"Check your answer to part b with the substitution \(u=x^2+3x+2\).", r"Evaluate \(\displaystyle\int_0^1\frac{2x+3}{(x^2+3x+2)^2}\,dx\)."],
  chk=[("simplify(1/(x+1)+1/(x+2)-(2*x+3)/(x**2+3*x+2))","0"),("simplify(integrate((2*x+3)/(x**2+3*x+2),(x,0,1))-log(3))","0"),("integrate((2*x+3)/(x**2+3*x+2)**2,(x,0,1))","Rational(1,3)")],
  s=P(r"<b>a.</b>")+
    A(r"\frac{2x+3}{(x+1)(x+2)}&=\frac A{x+1}+\frac B{x+2}",
      r"2x+3&=A(x+2)+B(x+1)",
      r"x=-1:\ 1&=A",
      r"x=-2:\ -1&=-B",
      r"B&=1",
      r"&\boxed{\frac{1}{x+1}+\frac{1}{x+2}}")+
    P(r"<b>b.</b>")+
    A(r"\int_0^1f(x)\,dx&=\left[\ln(x+1)+\ln(x+2)\right]_0^1",
      r"&=(\ln2+\ln3)-(\ln1+\ln2)",
      r"&=\boxed{\ln3}")+
    P(r"<b>c.</b>")+
    P(r"Let \(u=x^2+3x+2\), so \(du=(2x+3)\,dx\). When \(x=0\), \(u=2\); when \(x=1\), \(u=6\).")+
    A(r"\int_0^1f(x)\,dx&=\int_2^6\frac1u\,du",
      r"&=\ln6-\ln2",
      r"&=\ln3&&\text{agrees with part b}")+
    P(r"<b>d.</b>")+
    P(r"Use the same substitution.")+
    A(r"\int_0^1\frac{2x+3}{(x^2+3x+2)^2}\,dx&=\int_2^6u^{-2}\,du",
      r"&=\left[-\tfrac1u\right]_2^6",
      r"&=-\tfrac16+\tfrac12",
      r"&=\boxed{\tfrac13}")),
])
