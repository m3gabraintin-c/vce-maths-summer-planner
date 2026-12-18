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
  s=P("a")+A(r"&=2xe^{3x}+3x^2e^{3x}=\boxed{xe^{3x}(2+3x)}&&\text{product rule}")+
    P("b")+A(r"&=\frac{-\sin x}{\cos x}=\boxed{-\tan x}&&\text{chain rule}")+
    P("c")+A(r"&=\boxed{\frac{x\cos x-\sin x}{x^2}}&&\text{quotient rule}")),
 dict(id="d22q2",sec="8A",kind="drill",tech="TF",q=r"Differentiate with respect to \(x\).",
  parts=[r"\(\sec x\)", r"\((2x+1)^5\)", r"\(\sqrt{1+x^2}\)"],
  chk=[("diff(1/cos(x),x)","sin(x)/cos(x)**2"),("diff((2*x+1)**5,x)","10*(2*x+1)**4"),("diff(sqrt(1+x**2),x)","x/sqrt(1+x**2)")],
  s=P("a")+A(r"\frac{d}{dx}(\cos x)^{-1}&=-(\cos x)^{-2}(-\sin x)=\frac{\sin x}{\cos^2x}=\boxed{\sec x\tan x}")+
    P("b")+A(r"&=5(2x+1)^4\times2=\boxed{10(2x+1)^4}")+P("c")+A(r"&=\tfrac12(1+x^2)^{-\frac12}\times2x=\boxed{\frac{x}{\sqrt{1+x^2}}}")),
 dict(id="d22q3",sec="8A",kind="worded",tech="TF",q=r"Find the equation of the tangent to \(y=x\ln x\) at \(x=e\).",
  chk=[("diff(x*log(x),x).subs(x,E)","2"),("E*log(E)","E")],
  s=A(r"\frac{dy}{dx}&=\ln x+1,\quad x=e:\ 2",r"y(e)&=e",r"y-e&=2(x-e)",r"&\boxed{y=2x-e}")),
 dict(id="d22q4",sec="8B",kind="worded",tech="TF",q=r"A curve is given by \(x=y^3+y\). Find \(\dfrac{dy}{dx}\) in terms of \(y\), and the gradient at \((2,1)\).",
  chk=[("1/diff(y**3+y,y)","1/(3*y**2+1)"),("(1/(3*y**2+1)).subs(y,1)","Rational(1,4)")],
  s=A(r"\frac{dx}{dy}&=3y^2+1",r"\frac{dy}{dx}&=\frac{1}{3y^2+1}",r"(2,1):&\ \boxed{\tfrac14}")),
 dict(id="d22q5",sec="8B",kind="worded",tech="TF",q=r"Let \(x=\tan y\), \(-\frac\pi2\lt y\lt\frac\pi2\). Find \(\dfrac{dy}{dx}\) in terms of \(x\), and explain why this gives the derivative of \(\tan^{-1}x\).",
  chk=[("simplify(cos(y)**2-1/(1+tan(y)**2))","0"),("diff(atan(x),x)","1/(1+x**2)")],
  s=A(r"\frac{dx}{dy}&=\sec^2y=1+\tan^2y=1+x^2",r"\frac{dy}{dx}&=\boxed{\frac{1}{1+x^2}}")+P(r"Here \(y=\tan^{-1}x\), so this is \(\frac{d}{dx}\tan^{-1}x\).")),
 dict(id="d22q6",sec="8C",kind="drill",tech="TF",q=r"Differentiate with respect to \(x\).",
  parts=[r"\(\sin^{-1}(3x)\)", r"\(\cos^{-1}\dfrac x2\)", r"\(\tan^{-1}(x^2)\)"],
  chk=[("diff(asin(3*x),x)","3/sqrt(1-9*x**2)"),("diff(acos(x/2),x)","-1/sqrt(4-x**2)"),("diff(atan(x**2),x)","2*x/(1+x**4)")],
  s=P("a")+A(r"&=\frac{3}{\sqrt{1-9x^2}},\quad|x|\lt\tfrac13")+P("b")+A(r"&=\frac{-1}{\sqrt{4-x^2}},\quad|x|\lt2")+P("c")+A(r"&=\frac{2x}{1+x^4}")),
 dict(id="d22q7",sec="8C",kind="worded",tech="TF",q=r"Show that \(\dfrac{d}{dx}\left(x\sin^{-1}x+\sqrt{1-x^2}\right)=\sin^{-1}x\), and hence write down an antiderivative of \(\sin^{-1}x\).",
  chk=[("diff(x*asin(x)+sqrt(1-x**2),x)","asin(x)")],
  s=A(r"\frac{d}{dx}\left(x\sin^{-1}x\right)&=\sin^{-1}x+\frac{x}{\sqrt{1-x^2}}",r"\frac{d}{dx}\sqrt{1-x^2}&=\frac{-x}{\sqrt{1-x^2}}",r"\text{sum}&=\sin^{-1}x")+
    P(r"\(\boxed{\int\sin^{-1}x\,dx=x\sin^{-1}x+\sqrt{1-x^2}+c}\)")),
 dict(id="d22q8",sec="8C",kind="worded",tech="TF",q=r"Find the equation of the tangent to \(y=\tan^{-1}x\) at \(x=1\).",
  chk=[("diff(atan(x),x).subs(x,1)","Rational(1,2)"),("atan(1)","pi/4")],
  s=A(r"\frac{dy}{dx}&=\frac{1}{1+x^2}=\frac12\ \text{at }x=1,\quad y=\tfrac\pi4",r"y-\tfrac\pi4&=\tfrac12(x-1)",r"&\boxed{y=\tfrac12x-\tfrac12+\tfrac\pi4}")),
 dict(id="d22q9",sec="8C",kind="worded",tech="TF",q=r"For \(f(x)=2\cos^{-1}\dfrac x3\), find the values of \(x\) where the gradient is \(-1\).",
  chk=[("solve(Eq(-2/sqrt(9-m**2),-1),m)","[-sqrt(5),sqrt(5)]")],
  s=A(r"f'(x)&=\frac{-2}{\sqrt{9-x^2}}=-1",r"\sqrt{9-x^2}&=2\Rightarrow x^2=5",r"&\boxed{x=\pm\sqrt5}")),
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
  s=P("a")+A(r"f'(x)&=e^{-x}-xe^{-x}=e^{-x}(1-x)",r"f''(x)&=-e^{-x}(1-x)-e^{-x}=\boxed{e^{-x}(x-2)}")+
    P("b")+A(r"f'(x)&=\frac{2x}{1+x^2}",r"f''(x)&=\frac{2(1+x^2)-2x(2x)}{(1+x^2)^2}=\boxed{\frac{2(1-x^2)}{(1+x^2)^2}}")),
 dict(id="d23q2",sec="8E",kind="worded",tech="TF",q=r"For \(f(x)=x^3-6x^2+9x+1\), find the stationary points and their nature, and the point of inflection.",
  chk=[("solve(diff(x**3-6*x**2+9*x+1,x),x)","[1,3]"),("[(m**3-6*m**2+9*m+1) for m in (1,3,2)]","[5,1,3]"),("solve(diff(x**3-6*x**2+9*x+1,x,2),x)","[2]")],
  s=A(r"f'(x)&=3x^2-12x+9=3(x-1)(x-3)",r"f''(x)&=6x-12",r"x=1:&\ f''=-6\lt0,\ \text{local max }(1,5)",r"x=3:&\ f''=6\gt0,\ \text{local min }(3,1)",r"f''=0:&\ x=2,\ \text{sign changes}",
      r"&\boxed{\max(1,5),\ \min(3,1),\ \text{inflection }(2,3)}")),
 dict(id="d23q3",sec="8E",kind="worded",tech="TF",q=r"Find the point of inflection of \(f(x)=xe^{-x}\) and state where \(f\) is concave up.",
  chk=[("solve(exp(-x)*(x-2),x)","[2]"),("2*exp(-2)","2*exp(-2)")],
  s=A(r"f''(x)&=e^{-x}(x-2)&&\text{previous question}",r"f''\lt0\text{ for }x\lt2,\ f''&\gt0\text{ for }x\gt2",r"&\boxed{\text{inflection }\left(2,\tfrac{2}{e^2}\right);\ \text{concave up for }x\gt2}")),
 dict(id="d23q4",sec="8E",kind="worded",tech="TF",q=r"For \(y=x^4-4x^3\), find all stationary points and points of inflection, and classify each.",
  chk=[("factor(diff(m**4-4*m**3,m))","4*m**2*(m-3)"),("factor(diff(m**4-4*m**3,m,2))","12*m*(m-2)"),("[(v**4-4*v**3) for v in (0,2,3)]","[0,-16,-27]")],
  s=A(r"y'&=4x^3-12x^2=4x^2(x-3)",r"y''&=12x^2-24x=12x(x-2)",r"x=3:&\ y''\gt0,\ \text{local min }(3,-27)",r"x=0:&\ y'\le0\text{ on both sides, }y''\text{ changes sign: stationary inflection }(0,0)",
      r"x=2:&\ y''\text{ changes sign, }y'\ne0:\ \text{non-stationary inflection }(2,-16)",r"&\boxed{\min(3,-27);\ \text{inflections }(0,0)\text{ (stationary)},\ (2,-16)}")),
 dict(id="d23q5",sec="8F",kind="worded",tech="TF",q=r"Air is pumped into a spherical balloon at \(100\) cm³/s. Find the rate at which the radius and the surface area are increasing when the radius is \(10\) cm.",
  chk=[("100/(4*pi*10**2)","1/(4*pi)"),("8*pi*10/(4*pi)","20")],
  s=A(r"V&=\tfrac43\pi r^3\Rightarrow\frac{dV}{dr}=4\pi r^2",r"\frac{dr}{dt}&=\frac{100}{4\pi(100)}=\frac{1}{4\pi}\text{ cm/s}",r"S&=4\pi r^2\Rightarrow\frac{dS}{dt}=8\pi r\frac{dr}{dt}=8\pi(10)\cdot\frac1{4\pi}=20",
      r"&\boxed{\tfrac{1}{4\pi}\text{ cm/s};\ 20\text{ cm}^2/\text{s}}")),
 dict(id="d23q6",sec="8F",kind="worded",tech="TF",q=r"A \(5\) m ladder leans against a vertical wall. Its foot slides away from the wall at \(0.5\) m/s. How fast is the top sliding down when the foot is \(3\) m from the wall?",
  chk=[("-3*Rational(1,2)/4","-Rational(3,8)")],
  s=A(r"x^2+y^2&=25",r"2x\frac{dx}{dt}+2y\frac{dy}{dt}&=0",r"x=3,\ y=4:\quad3(0.5)+4\frac{dy}{dt}&=0\Rightarrow\frac{dy}{dt}=-\frac38",r"&\boxed{\text{falling at }\tfrac38\text{ m/s}}")),
 dict(id="d23q7",sec="8F",kind="worded",tech="TF",q=r"A conical tank, vertex down, is \(6\) m deep with top radius \(3\) m. Water flows in at \(2\) m³/min. How fast is the depth rising when the water is \(4\) m deep?",
  chk=[("2/(pi*4**2/4)","1/(2*pi)")],
  s=A(r"r&=\tfrac h2&&\text{similar triangles}",r"V&=\tfrac13\pi r^2h=\frac{\pi h^3}{12}\Rightarrow\frac{dV}{dh}=\frac{\pi h^2}{4}",r"\frac{dh}{dt}&=\frac{2}{\pi(16)/4}=\frac{1}{2\pi}",r"&\boxed{\tfrac{1}{2\pi}\approx0.16\text{ m/min}}")),
 dict(id="d23q8",sec="8E",kind="worded",tech="TF",q=r"Find the points of inflection of \(f(x)=\dfrac{x}{1+x^2}\), given \(f''(x)=\dfrac{2x(x^2-3)}{(1+x^2)^3}\).",
  chk=[("simplify(diff(m/(1+m**2),m,2)-2*m*(m**2-3)/(1+m**2)**3)","0"),("sqrt(3)/(1+3)","sqrt(3)/4")],
  s=A(r"f''(x)&=0\Rightarrow x=0,\ \pm\sqrt3&&\text{each a simple root, so }f''\text{ changes sign}",r"f(\pm\sqrt3)&=\pm\frac{\sqrt3}{4}",r"&\boxed{(0,0),\ \left(\sqrt3,\tfrac{\sqrt3}4\right),\ \left(-\sqrt3,-\tfrac{\sqrt3}4\right)}")),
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
  s=A(r"\text{asymptotes: }&x=0\ \text{and}\ y=x",r"y'&=1-\frac1{x^2}=0\Rightarrow x=\pm1",r"y''&=\frac2{x^3}",r"&\boxed{\text{local min }(1,2),\ \text{local max }(-1,-2)}")+P(r"No intercepts: \(x+\frac1x=0\) has no real solution.")),
 dict(id="d24q2",sec="8G",kind="worded",tech="TF",q=r"For \(y=\dfrac{x^2+3}{x-1}\), find the asymptotes and the stationary points.",
  chk=[("simplify((x**2+3)/(x-1)-(x+1+4/(x-1)))","0"),("solve(1-4/(m-1)**2,m)","[-1,3]"),("[(v**2+3)/(v-1) for v in (Integer(3),Integer(-1))]","[6,-2]")],
  s=A(r"\frac{x^2+3}{x-1}&=x+1+\frac{4}{x-1}",r"\text{asymptotes: }&x=1,\ y=x+1",r"y'&=1-\frac{4}{(x-1)^2}=0\Rightarrow x-1=\pm2",
      r"&\boxed{\text{local min }(3,6),\ \text{local max }(-1,-2)}")),
 dict(id="d24q3",sec="8G",kind="worded",tech="TF",q=r"For \(y=\dfrac{1}{x^2-4}\), find the asymptotes, the stationary point and its nature, and the range.",
  chk=[("diff(1/(m**2-4),m).subs(m,0)","0"),("1/(0-4)","-Rational(1,4)")],
  s=A(r"\text{asymptotes: }&x=\pm2,\ y=0",r"y'&=\frac{-2x}{(x^2-4)^2}=0\Rightarrow x=0,\ y=-\tfrac14",r"&y'\gt0\text{ just left of }0,\ y'\lt0\text{ just right: local max}",
      r"&\boxed{\max\left(0,-\tfrac14\right);\ \text{range }\left(-\infty,-\tfrac14\right]\cup(0,\infty)}")),
 dict(id="d24q4",sec="8G",kind="worded",tech="TF",q=r"For \(y=x^2+\dfrac2x\), find the stationary point and describe the behaviour of the graph as \(x\to0\) and as \(x\to\pm\infty\).",
  chk=[("solve(2*m-2/m**2,m)","[1]"),("1+2","3")],
  s=A(r"y'&=2x-\frac2{x^2}=0\Rightarrow x^3=1\Rightarrow x=1,\ y=3",r"y''&=2+\frac4{x^3}\gt0\ \text{at }x=1:\ \text{local min}")+
    P(r"As \(x\to0^\pm\), \(y\to\pm\infty\) (vertical asymptote \(x=0\)). For large \(|x|\) the graph approaches the parabola \(y=x^2\), a curved asymptote. \(\boxed{\min(1,3)}\)")),
 dict(id="d24q5",sec="8I",kind="drill",tech="TF",q=r"Find \(\dfrac{dy}{dx}\) by implicit differentiation.",
  parts=[r"\(x^2+y^2=25\)", r"\(x^2+xy+y^2=7\)"],
  chk=[("idiff(x**2+y**2-25,y,x)","-x/y"),("idiff(x**2+x*y+y**2-7,y,x)","-(2*x+y)/(x+2*y)")],
  s=P("a")+A(r"2x+2y\frac{dy}{dx}&=0\Rightarrow\boxed{\frac{dy}{dx}=-\frac xy}")+
    P("b")+A(r"2x+y+x\frac{dy}{dx}+2y\frac{dy}{dx}&=0\Rightarrow\boxed{\frac{dy}{dx}=-\frac{2x+y}{x+2y}}")),
 dict(id="d24q6",sec="8I",kind="worded",tech="TF",q=r"Find the equation of the tangent to \(x^2+xy+y^2=7\) at \((1,2)\).",
  chk=[("idiff(x**2+x*y+y**2-7,y,x).subs({x:1,y:2})","-Rational(4,5)")],
  s=A(r"\frac{dy}{dx}&=-\frac{2+2}{1+4}=-\frac45",r"y-2&=-\tfrac45(x-1)",r"&\boxed{y=-\tfrac45x+\tfrac{14}5}")),
 dict(id="d24q7",sec="8I",kind="worded",tech="TF",q=r"Find the points on \(x^2-xy+y^2=3\) where the tangent is horizontal.",
  chk=[("idiff(x**2-x*y+y**2-3,y,x)","(2*x-y)/(x-2*y)"),("solve(m**2-m*(2*m)+(2*m)**2-3,m)","[-1,1]")],
  s=A(r"2x-y-x\frac{dy}{dx}+2y\frac{dy}{dx}&=0\Rightarrow\frac{dy}{dx}=\frac{y-2x}{2y-x}",r"\frac{dy}{dx}=0&\Rightarrow y=2x",r"x^2-2x^2+4x^2&=3\Rightarrow x=\pm1",r"&\boxed{(1,2)\ \text{and}\ (-1,-2)}")),
 dict(id="d24q8",sec="8H",kind="worded",tech="CAS",q=r"For \(f(x)=e^{2x}\sin x\), \(x\in[0,\pi]\), find \(f'(x)\) and the coordinates of the stationary point, correct to three decimal places.",
  chk=[("diff(exp(2*x)*sin(x),x)","exp(2*x)*(2*sin(x)+cos(x))"),("pi-atan(Rational(1,2))","2.678"),("exp(2*(pi-atan(Rational(1,2))))*sin(pi-atan(Rational(1,2)))","94.743")],
  s=A(r"f'(x)&=e^{2x}(2\sin x+\cos x)",r"f'=0&\Rightarrow\tan x=-\tfrac12\Rightarrow x=\pi-\tan^{-1}\tfrac12\approx2.678",r"f(2.678)&\approx94.743",r"&\boxed{(2.678,\ 94.743),\ \text{a local max}}")+
    CAS("solve(d/dx(e^(2x)·sin(x))=0,x) | 0≤x≤π", "solve(diff(e^(2x)×sin(x),x)=0,x,0,π)")),
])

# ---------------- Lesson 25: Chapter 8 review ----------------
W[25] = dict(
summary=r"""<p>Checklist: chain, product and quotient rules; inverse circular derivatives; \(\frac{dy}{dx}=1/\frac{dx}{dy}\); second derivatives and points of inflection; related rates; rational functions with their asymptotes; implicit differentiation. Technology-free.</p>""",
examples=[],
qs=[
 dict(id="d25q1",sec="8C",kind="mc",tech="TF",q=r"\(\dfrac{d}{dx}\cos^{-1}(2x)\) is",
  opts=[r"\(\frac{2}{\sqrt{1-4x^2}}\)",r"\(\frac{-2}{\sqrt{1-4x^2}}\)",r"\(\frac{-1}{\sqrt{1-4x^2}}\)",r"\(\frac{-2}{\sqrt{1-2x^2}}\)",r"\(-2\sin^{-1}(2x)\)"],chk=[("diff(acos(2*x),x)","-2/sqrt(1-4*x**2)")],
  s=P(r"\(\frac{-1}{\sqrt{1-(2x)^2}}\times2\). \(\boxed{\text{B}}\)")),
 dict(id="d25q2",sec="8D",kind="mc",tech="TF",q=r"If \(f(x)=e^{x^2}\), then \(f''(0)\) is",
  opts=[r"\(0\)",r"\(1\)",r"\(2\)",r"\(4\)",r"\(e\)"],chk=[("diff(exp(x**2),x,2).subs(x,0)","2")],
  s=A(r"f'(x)&=2xe^{x^2},\quad f''(x)=(2+4x^2)e^{x^2}")+P(r"\(f''(0)=2\). \(\boxed{\text{C}}\)")),
 dict(id="d25q3",sec="8G",kind="mc",tech="TF",q=r"The graph of \(y=\dfrac{2x^2-x+1}{x}\) has an oblique asymptote with equation",
  opts=[r"\(y=2x\)",r"\(y=2x-1\)",r"\(y=2x+1\)",r"\(x=0\)",r"\(y=x-1\)"],chk=[("simplify((2*x**2-x+1)/x-(2*x-1+1/x))","0")],
  s=A(r"\frac{2x^2-x+1}{x}&=2x-1+\frac1x")+P(r"\(\boxed{\text{B}}\)")),
 dict(id="d25q4",sec="8I",kind="mc",tech="TF",q=r"For the curve \(x^3+y^3=9\), the gradient at \((1,2)\) is",
  opts=[r"\(-\frac14\)",r"\(-4\)",r"\(\frac14\)",r"\(-\frac12\)",r"\(-2\)"],chk=[("idiff(x**3+y**3-9,y,x).subs({x:1,y:2})","-Rational(1,4)")],
  s=A(r"3x^2+3y^2\frac{dy}{dx}&=0\Rightarrow\frac{dy}{dx}=-\frac{x^2}{y^2}=-\frac14")+P(r"\(\boxed{\text{A}}\)")),
 dict(id="d25q5",sec="8E",kind="mc",tech="TF",q=r"The number of points of inflection on the graph of \(y=x^5-5x^4\) is",
  opts=[r"\(0\)",r"\(1\)",r"\(2\)",r"\(3\)",r"\(4\)"],chk=[("factor(diff(m**5-5*m**4,m,2))","20*m**2*(m-3)")],
  s=P(r"\(y''=20x^2(x-3)\). It changes sign at \(x=3\) only: at \(x=0\) it's negative on both sides. \(\boxed{\text{B}}\)")),
 dict(id="d25q6",sec="8F",kind="mc",tech="TF",q=r"The area of a square grows at \(8\) cm²/s. When the side is \(4\) cm, the side grows at",
  opts=[r"\(\frac12\) cm/s",r"\(1\) cm/s",r"\(2\) cm/s",r"\(4\) cm/s",r"\(32\) cm/s"],chk=[("8/(2*4)","1")],
  s=A(r"\frac{dA}{dt}&=2s\frac{ds}{dt}\Rightarrow8=8\frac{ds}{dt}")+P(r"\(\boxed{\text{B}}\)")),
 dict(id="d25q7",sec="8B",kind="worded",tech="TF",q=r"Given \(x=ye^y\), find \(\dfrac{dy}{dx}\) in terms of \(y\), and its value at the origin.",
  chk=[("1/diff(y*exp(y),y)","exp(-y)/(1+y)"),("1/diff(m*exp(m),m).subs(m,0)","1")],
  s=A(r"\frac{dx}{dy}&=e^y+ye^y=e^y(1+y)",r"\frac{dy}{dx}&=\frac{1}{e^y(1+y)},\quad y=0:\ 1",r"&\boxed{\tfrac{1}{e^y(1+y)};\ 1}")),
 dict(id="d25q8",sec="8G",kind="ext",tech="TF",min=15,q=r"Let \(f(x)=\dfrac{x^2}{x-1}\).",
  parts=[r"Show that \(f(x)=x+1+\dfrac{1}{x-1}\) and state the equations of the asymptotes.", r"Find the stationary points and their nature.", r"Find \(f''(x)\) and describe the concavity.", r"State the range of \(f\)."],
  chk=[("simplify(x**2/(x-1)-(x+1+1/(x-1)))","0"),("solve(1-1/(m-1)**2,m)","[0,2]"),("[v**2/(v-1) for v in (Integer(0),Integer(2))]","[0,4]"),("simplify(diff(m**2/(m-1),m,2)-2/(m-1)**3)","0")],
  s=P("a")+A(r"x^2&=(x-1)(x+1)+1",r"&\boxed{x=1,\ y=x+1}")+
    P("b")+A(r"f'(x)&=1-\frac{1}{(x-1)^2}=0\Rightarrow x=0,\ 2",r"&\boxed{\text{local max }(0,0),\ \text{local min }(2,4)}")+
    P("c")+A(r"f''(x)&=\frac{2}{(x-1)^3}",r"&\boxed{\text{concave down for }x\lt1,\ \text{up for }x\gt1};\ \text{no inflection (}x=1\text{ isn't in the domain)}")+
    P("d")+A(r"&\boxed{(-\infty,0]\cup[4,\infty)}")),
 dict(id="d25q9",sec="8I",kind="ext",tech="TF",min=15,q=r"A point \(P\) moves on the circle \(x^2+y^2=25\).",
  parts=[r"Find \(\dfrac{dy}{dx}\) and the tangent at \((3,4)\).", r"Show that \(\dfrac{d^2y}{dx^2}=-\dfrac{25}{y^3}\).", r"When \(P\) is at \((3,4)\), its \(x\)-coordinate increases at \(3\) units/s. Find the rate of change of its \(y\)-coordinate."],
  chk=[("idiff(x**2+y**2-25,y,x).subs({x:3,y:4})","-Rational(3,4)"),("simplify(idiff(x**2+y**2-25,y,x,2).subs(x**2,25-y**2)+25/y**3)","0"),("-Rational(3,4)*3","-Rational(9,4)")],
  s=P("a")+A(r"\frac{dy}{dx}&=-\frac xy=-\frac34\ \text{at }(3,4)",r"y-4&=-\tfrac34(x-3)\Rightarrow\boxed{3x+4y=25}")+
    P("b")+A(r"\frac{d^2y}{dx^2}&=-\frac{y-x\frac{dy}{dx}}{y^2}=-\frac{y+\frac{x^2}{y}}{y^2}=-\frac{x^2+y^2}{y^3}=-\frac{25}{y^3}")+
    P("c")+A(r"\frac{dy}{dt}&=\frac{dy}{dx}\cdot\frac{dx}{dt}=-\tfrac34\times3=\boxed{-\tfrac94\text{ units/s}}")),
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
  s=P("a")+A(r"&=\boxed{x^3+2\ln x+\tfrac12e^{-2x}+c}")+P("b")+A(r"&=\boxed{\tfrac13\tan(3x)+c}")+P("c")+A(r"&=\frac{(2x+1)^5}{5\times2}+c=\boxed{\tfrac{1}{10}(2x+1)^5+c}")),
 dict(id="d26q2",sec="9A",kind="worded",tech="TF",q=r"Given \(f'(x)=6x-4\sin2x\) and \(f(0)=1\), find \(f(x)\).",
  chk=[("diff(3*x**2+2*cos(2*x)-1,x)","6*x-4*sin(2*x)"),("(3*m**2+2*cos(2*m)-1).subs(m,0)","1")],
  s=A(r"f(x)&=3x^2+2\cos2x+c",r"f(0)&=2+c=1\Rightarrow c=-1",r"&\boxed{f(x)=3x^2+2\cos2x-1}")),
 dict(id="d26q3",sec="9B",kind="drill",tech="TF",q=r"Find each antiderivative.",
  parts=[r"\(\displaystyle\int\frac{dx}{\sqrt{9-x^2}}\)", r"\(\displaystyle\int\frac{4}{4+x^2}\,dx\)", r"\(\displaystyle\int\frac{-1}{\sqrt{1-4x^2}}\,dx\)"],
  chk=[("diff(asin(x/3),x)","1/sqrt(9-x**2)"),("diff(2*atan(x/2),x)","4/(4+x**2)"),("diff(acos(2*x)/2,x)","-1/sqrt(1-4*x**2)")],
  s=P("a")+A(r"&=\boxed{\sin^{-1}\tfrac x3+c}")+P("b")+A(r"\int\frac{4}{4+x^2}dx&=2\int\frac{2}{2^2+x^2}dx=\boxed{2\tan^{-1}\tfrac x2+c}")+
    P("c")+A(r"\int\frac{-1}{\sqrt{1-4x^2}}dx&=\int\frac{-1}{2\sqrt{\frac14-x^2}}dx=\boxed{\tfrac12\cos^{-1}(2x)+c}")),
 dict(id="d26q4",sec="9B",kind="worded",tech="TF",q=r"Evaluate \(\displaystyle\int_0^3\frac{dx}{9+x^2}\).",
  chk=[("integrate(1/(9+x**2),(x,0,3))","pi/12")],
  s=A(r"&=\frac13\left[\tan^{-1}\frac x3\right]_0^3=\frac13\left(\frac\pi4-0\right)=\boxed{\frac{\pi}{12}}")),
 dict(id="d26q5",sec="9B",kind="worded",tech="TF",q=r"Evaluate \(\displaystyle\int_0^1\frac{dx}{\sqrt{4-x^2}}\) and \(\displaystyle\int_0^{\sqrt3}\frac{-2}{\sqrt{4-x^2}}\,dx\).",
  chk=[("integrate(1/sqrt(4-x**2),(x,0,1))","pi/6"),("integrate(-2/sqrt(4-x**2),(x,0,sqrt(3)))","-2*pi/3")],
  s=A(r"\left[\sin^{-1}\tfrac x2\right]_0^1&=\tfrac\pi6",r"2\left[\cos^{-1}\tfrac x2\right]_0^{\sqrt3}&=2\left(\tfrac\pi6-\tfrac\pi2\right)=-\tfrac{2\pi}3",r"&\boxed{\tfrac\pi6;\ -\tfrac{2\pi}{3}}")),
 dict(id="d26q6",sec="9C",kind="drill",tech="TF",q=r"Use a substitution to find each antiderivative.",
  parts=[r"\(\displaystyle\int x(x^2+1)^3\,dx\)", r"\(\displaystyle\int\sin x\cos^4x\,dx\)", r"\(\displaystyle\int\frac{e^x}{1+e^x}\,dx\)"],
  chk=[("diff((x**2+1)**4/8,x)","x*(x**2+1)**3"),("diff(-cos(x)**5/5,x)","sin(x)*cos(x)**4"),("diff(log(1+exp(x)),x)","exp(x)/(1+exp(x))")],
  s=P("a")+A(r"u=x^2+1,\ du=2x\,dx:\quad\tfrac12\int u^3du&=\boxed{\tfrac18(x^2+1)^4+c}")+
    P("b")+A(r"u=\cos x,\ du=-\sin x\,dx:\quad-\int u^4du&=\boxed{-\tfrac15\cos^5x+c}")+
    P("c")+A(r"u=1+e^x:\quad\int\frac{du}{u}&=\boxed{\ln(1+e^x)+c}")),
 dict(id="d26q7",sec="9C",kind="worded",tech="TF",q=r"Use the substitution \(u=x+1\) to find \(\displaystyle\int\frac{x}{\sqrt{x+1}}\,dx\).",
  chk=[("diff(Rational(2,3)*(x+1)**Rational(3,2)-2*sqrt(x+1),x)","x/sqrt(x+1)")],
  s=A(r"x&=u-1,\ dx=du",r"\int\frac{u-1}{\sqrt u}du&=\int\left(u^{\frac12}-u^{-\frac12}\right)du=\tfrac23u^{\frac32}-2u^{\frac12}+c",r"&\boxed{\tfrac23(x+1)^{\frac32}-2\sqrt{x+1}+c}")),
 dict(id="d26q8",sec="9C",kind="worded",tech="TF",q=r"Find \(\displaystyle\int\frac{\ln x}{x}\,dx\) and \(\displaystyle\int\tan x\,dx\) (for \(0\lt x\lt\frac\pi2\)).",
  chk=[("diff(log(x)**2/2,x)","log(x)/x"),("diff(-log(cos(x)),x)","tan(x)")],
  s=A(r"u=\ln x,\ du=\tfrac1xdx:\quad\int u\,du&=\tfrac12(\ln x)^2+c",r"\int\frac{\sin x}{\cos x}dx&=-\int\frac{du}{u}=-\ln(\cos x)+c&&u=\cos x",r"&\boxed{\tfrac12(\ln x)^2+c;\ \ -\ln(\cos x)+c}")),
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
  s=A(r"u&=x^2,\ du=2x\,dx;\ 0\to0,\ 1\to1",r"&=\tfrac12\int_0^1e^udu=\boxed{\tfrac12(e-1)}")),
 dict(id="d27q2",sec="9D",kind="worded",tech="TF",q=r"Evaluate \(\displaystyle\int_0^{\pi/2}\sin x\cos^2x\,dx\).",
  chk=[("integrate(sin(x)*cos(x)**2,(x,0,pi/2))","Rational(1,3)")],
  s=A(r"u&=\cos x,\ du=-\sin x\,dx;\ 0\to1,\ \tfrac\pi2\to0",r"&=-\int_1^0u^2du=\int_0^1u^2du=\boxed{\tfrac13}")),
 dict(id="d27q3",sec="9D",kind="worded",tech="TF",q=r"Evaluate \(\displaystyle\int_1^e\frac{(\ln x)^2}{x}\,dx\).",
  chk=[("integrate(log(x)**2/x,(x,1,E))","Rational(1,3)")],
  s=A(r"u&=\ln x;\ 1\to0,\ e\to1",r"&=\int_0^1u^2du=\boxed{\tfrac13}")),
 dict(id="d27q4",sec="9E",kind="drill",tech="TF",q=r"Find each antiderivative.",
  parts=[r"\(\displaystyle\int\sin^2x\,dx\)", r"\(\displaystyle\int\cos^2(3x)\,dx\)"],
  chk=[("simplify(diff(x/2-sin(2*x)/4,x)-sin(x)**2)","0"),("simplify(diff(x/2+sin(6*x)/12,x)-cos(3*x)**2)","0")],
  s=P("a")+A(r"\tfrac12\int(1-\cos2x)\,dx&=\boxed{\tfrac x2-\tfrac14\sin2x+c}")+P("b")+A(r"\tfrac12\int(1+\cos6x)\,dx&=\boxed{\tfrac x2+\tfrac1{12}\sin6x+c}")),
 dict(id="d27q5",sec="9E",kind="worded",tech="TF",q=r"Evaluate \(\displaystyle\int_0^{\pi/2}\sin^3x\,dx\).",
  chk=[("integrate(sin(x)**3,(x,0,pi/2))","Rational(2,3)")],
  s=A(r"\sin^3x&=\sin x(1-\cos^2x),\quad u=\cos x;\ 0\to1,\ \tfrac\pi2\to0",r"&=\int_0^1(1-u^2)\,du=1-\tfrac13=\boxed{\tfrac23}")),
 dict(id="d27q6",sec="9E",kind="worded",tech="TF",q=r"Find \(\displaystyle\int\sin3x\cos x\,dx\).",
  chk=[("simplify(diff(-cos(4*x)/8-cos(2*x)/4,x)-sin(3*x)*cos(x))","0")],
  s=A(r"\sin3x\cos x&=\tfrac12(\sin4x+\sin2x)",r"&\boxed{-\tfrac18\cos4x-\tfrac14\cos2x+c}")),
 dict(id="d27q7",sec="9E",kind="worded",tech="TF",q=r"Evaluate \(\displaystyle\int_0^{\pi/4}\tan^2x\,dx\).",
  chk=[("integrate(tan(x)**2,(x,0,pi/4))","1-pi/4")],
  s=A(r"\int(\sec^2x-1)\,dx&=\left[\tan x-x\right]_0^{\pi/4}",r"&=\boxed{1-\tfrac\pi4}")),
 dict(id="d27q8",sec="9F",kind="worded",tech="TF",q=r"Use the substitution \(u=2x-1\) to find \(\displaystyle\int x\sqrt{2x-1}\,dx\).",
  chk=[("simplify(diff((2*x-1)**Rational(5,2)/10+(2*x-1)**Rational(3,2)/6,x)-x*sqrt(2*x-1))","0")],
  s=A(r"x&=\tfrac{u+1}2,\ dx=\tfrac12du",r"\int\tfrac{u+1}{2}\sqrt u\cdot\tfrac12du&=\tfrac14\int\left(u^{\frac32}+u^{\frac12}\right)du=\tfrac14\left(\tfrac25u^{\frac52}+\tfrac23u^{\frac32}\right)+c",
      r"&\boxed{\tfrac1{10}(2x-1)^{\frac52}+\tfrac16(2x-1)^{\frac32}+c}")),
 dict(id="d27q9",sec="9F",kind="worded",tech="TF",q=r"Use \(x=\sin\theta\) to evaluate \(\displaystyle\int_0^1\sqrt{1-x^2}\,dx\), and explain the answer geometrically.",
  chk=[("integrate(sqrt(1-x**2),(x,0,1))","pi/4")],
  s=A(r"dx&=\cos\theta\,d\theta;\ 0\to0,\ 1\to\tfrac\pi2",r"&=\int_0^{\pi/2}\cos^2\theta\,d\theta=\tfrac12\left[\theta+\tfrac12\sin2\theta\right]_0^{\pi/2}=\boxed{\tfrac\pi4}")+
    P(r"It's the area of a quarter of the unit circle.")),
])

# ---------------- Lesson 28: Redo flagged + mixed set, differentiation and integration ----------------
W[28] = dict(
summary=r"""<p>Start with the flagged questions listed above: re-attempt each before you look at the solution. Then do the new mixed set below.</p>""",
examples=[],
qs=[
 dict(id="d28q1",sec="8C",kind="worded",tech="TF",q=r"Differentiate \(x\tan^{-1}x\), and hence find \(\displaystyle\int\tan^{-1}x\,dx\).",
  chk=[("diff(x*atan(x),x)","atan(x)+x/(1+x**2)"),("diff(x*atan(x)-log(1+x**2)/2,x)","atan(x)")],
  s=A(r"\frac{d}{dx}\left(x\tan^{-1}x\right)&=\tan^{-1}x+\frac{x}{1+x^2}",r"\int\tan^{-1}x\,dx&=x\tan^{-1}x-\int\frac{x}{1+x^2}dx",r"&\boxed{x\tan^{-1}x-\tfrac12\ln(1+x^2)+c}")),
 dict(id="d28q2",sec="8I",kind="worded",tech="TF",q=r"Find the gradient of \(y^3+xy=10\) at \((2,2)\).",
  chk=[("idiff(y**3+x*y-10,y,x).subs({x:2,y:2})","-Rational(1,7)")],
  s=A(r"3y^2\frac{dy}{dx}+y+x\frac{dy}{dx}&=0",r"\frac{dy}{dx}&=\frac{-y}{3y^2+x}=\frac{-2}{12+2}=\boxed{-\tfrac17}")),
 dict(id="d28q3",sec="9B",kind="worded",tech="TF",q=r"Complete the square to find \(\displaystyle\int\frac{dx}{x^2+2x+5}\).",
  chk=[("diff(atan((x+1)/2)/2,x)","1/(x**2+2*x+5)")],
  s=A(r"x^2+2x+5&=(x+1)^2+4",r"\int\frac{dx}{(x+1)^2+2^2}&=\boxed{\tfrac12\tan^{-1}\tfrac{x+1}{2}+c}")),
 dict(id="d28q4",sec="9C",kind="worded",tech="TF",q=r"Evaluate \(\displaystyle\int_0^{\pi/2}\cos x\,e^{\sin x}\,dx\).",
  chk=[("integrate(cos(x)*exp(sin(x)),(x,0,pi/2))","E-1")],
  s=A(r"u&=\sin x;\ 0\to0,\ \tfrac\pi2\to1",r"\int_0^1e^udu&=\boxed{e-1}")),
 dict(id="d28q5",sec="9E",kind="worded",tech="TF",q=r"Evaluate \(\displaystyle\int_0^{\pi}\cos^2x\,dx\).",
  chk=[("integrate(cos(x)**2,(x,0,pi))","pi/2")],
  s=A(r"\tfrac12\left[x+\tfrac12\sin2x\right]_0^\pi&=\boxed{\tfrac\pi2}")),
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
  s=P("a")+A(r"\frac{2}{(x-1)(x+1)}&=\frac{1}{x-1}-\frac1{x+1}",r"&\boxed{\ln(x-1)-\ln(x+1)+c=\ln\tfrac{x-1}{x+1}+c}")+
    P("b")+A(r"3x+1&=A(x-1)+B(x+1)",r"x=1:\ 4=2B&\Rightarrow B=2;\quad x=-1:\ -2=-2A\Rightarrow A=1",r"&\boxed{\ln(x+1)+2\ln(x-1)+c}")),
 dict(id="d29q2",sec="9G",kind="worded",tech="TF",q=r"Evaluate \(\displaystyle\int_2^3\frac{x+5}{(x-1)(x+2)}\,dx\), giving your answer as a single logarithm.",
  chk=[("simplify(integrate((x+5)/((x-1)*(x+2)),(x,2,3))-log(Rational(16,5)))","0")],
  s=A(r"x+5&=A(x+2)+B(x-1)",r"x=1:\ 6=3A&\Rightarrow A=2;\quad x=-2:\ 3=-3B\Rightarrow B=-1",r"&=\left[2\ln(x-1)-\ln(x+2)\right]_2^3",r"&=(2\ln2-\ln5)-(0-\ln4)=4\ln2-\ln5",r"&=\boxed{\ln\tfrac{16}{5}}")),
 dict(id="d29q3",sec="9G",kind="worded",tech="TF",q=r"Express \(\dfrac{1}{x(x+1)^2}\) in partial fractions and hence find its antiderivative for \(x\gt0\).",
  chk=[("simplify(1/x-1/(x+1)-1/(x+1)**2-1/(x*(x+1)**2))","0"),("simplify(diff(log(x)-log(x+1)+1/(x+1),x)-1/(x*(x+1)**2))","0")],
  s=A(r"1&=A(x+1)^2+Bx(x+1)+Cx",r"x=0:\ A=1;\quad x=-1:\ C&=-1;\quad x^2\text{ coefficient: }A+B=0\Rightarrow B=-1",r"\frac{1}{x(x+1)^2}&=\frac1x-\frac1{x+1}-\frac1{(x+1)^2}",
      r"&\boxed{\ln x-\ln(x+1)+\frac{1}{x+1}+c}")),
 dict(id="d29q4",sec="9G",kind="worded",tech="TF",q=r"Find \(\displaystyle\int\frac{x^2}{x+1}\,dx\), \(x\gt-1\).",
  chk=[("simplify(diff(x**2/2-x+log(x+1),x)-x**2/(x+1))","0")],
  s=A(r"\frac{x^2}{x+1}&=x-1+\frac{1}{x+1}&&\text{divide first}",r"&\boxed{\tfrac{x^2}2-x+\ln(x+1)+c}")),
 dict(id="d29q5",sec="9H",kind="drill",tech="TF",q=r"Integrate by parts.",
  parts=[r"\(\displaystyle\int xe^{2x}\,dx\)", r"\(\displaystyle\int x\cos x\,dx\)", r"\(\displaystyle\int\ln x\,dx\)"],
  chk=[("diff(exp(2*x)*(x/2-Rational(1,4)),x)","x*exp(2*x)"),("diff(x*sin(x)+cos(x),x)","x*cos(x)"),("diff(x*log(x)-x,x)","log(x)")],
  s=P("a")+A(r"u=x,\ v=\tfrac12e^{2x}:\quad\tfrac12xe^{2x}-\tfrac12\int e^{2x}dx&=\boxed{\tfrac12xe^{2x}-\tfrac14e^{2x}+c}")+
    P("b")+A(r"u=x,\ v=\sin x:\quad x\sin x-\int\sin x\,dx&=\boxed{x\sin x+\cos x+c}")+
    P("c")+A(r"u=\ln x,\ v=x:\quad x\ln x-\int x\cdot\tfrac1x\,dx&=\boxed{x\ln x-x+c}")),
 dict(id="d29q6",sec="9H",kind="worded",tech="TF",q=r"Evaluate \(\displaystyle\int_0^1x^2e^x\,dx\).",
  chk=[("integrate(x**2*exp(x),(x,0,1))","E-2")],
  s=A(r"\int x^2e^xdx&=x^2e^x-2\int xe^xdx=x^2e^x-2(xe^x-e^x)",r"&=e^x(x^2-2x+2)",r"\left[e^x(x^2-2x+2)\right]_0^1&=e-2=\boxed{e-2}")),
 dict(id="d29q7",sec="9H",kind="worded",tech="TF",q=r"Find \(\displaystyle\int e^x\sin x\,dx\).",
  chk=[("simplify(diff(exp(x)*(sin(x)-cos(x))/2,x)-exp(x)*sin(x))","0")],
  s=A(r"I&=e^x\sin x-\int e^x\cos x\,dx&&u=\sin x",r"&=e^x\sin x-\left(e^x\cos x+\int e^x\sin x\,dx\right)&&u=\cos x",r"2I&=e^x(\sin x-\cos x)",r"&\boxed{I=\tfrac12e^x(\sin x-\cos x)+c}")),
 dict(id="d29q8",sec="9I",kind="worded",tech="TF",q=r"Find \(\displaystyle\int x\tan^{-1}x\,dx\).",
  chk=[("simplify(diff((x**2+1)/2*atan(x)-x/2,x)-x*atan(x))","0")],
  s=A(r"u=\tan^{-1}x,\ v=\tfrac{x^2}2:\quad&\tfrac{x^2}2\tan^{-1}x-\tfrac12\int\frac{x^2}{1+x^2}dx",r"\frac{x^2}{1+x^2}&=1-\frac{1}{1+x^2}",r"&=\tfrac{x^2}2\tan^{-1}x-\tfrac12x+\tfrac12\tan^{-1}x+c",
      r"&\boxed{\tfrac12(x^2+1)\tan^{-1}x-\tfrac x2+c}")),
 dict(id="d29q9",sec="9I",kind="worded",tech="TF",q=r"Find \(\displaystyle\int\frac{dx}{x\ln x}\) for \(x\gt1\), and evaluate \(\displaystyle\int_e^{e^2}\frac{dx}{x\ln x}\).",
  chk=[("diff(log(log(x)),x)","1/(x*log(x))"),("integrate(1/(x*log(x)),(x,E,E**2))","log(2)")],
  s=A(r"u&=\ln x,\ du=\tfrac1xdx:\quad\int\frac{du}u=\ln(\ln x)+c",r"\left[\ln(\ln x)\right]_e^{e^2}&=\ln2-\ln1",r"&\boxed{\ln(\ln x)+c;\ \ln2}")),
])

# ---------------- Lesson 30: Chapter 9 review ----------------
W[30] = dict(
summary=r"""<p>Checklist: standard antiderivatives including inverse circular forms; substitution with changed limits; trig powers via identities; partial fractions (including repeated factors and dividing first); integration by parts; picking the method. Technology-free.</p>""",
examples=[],
qs=[
 dict(id="d30q1",sec="9B",kind="mc",tech="TF",q=r"An antiderivative of \(\dfrac{1}{\sqrt{16-x^2}}\) is",
  opts=[r"\(\sin^{-1}(4x)\)",r"\(\frac14\sin^{-1}\frac x4\)",r"\(\sin^{-1}\frac x4\)",r"\(\tan^{-1}\frac x4\)",r"\(4\sin^{-1}\frac x4\)"],chk=[("diff(asin(x/4),x)","1/sqrt(16-x**2)")],
  s=P(r"\(\int\frac{dx}{\sqrt{a^2-x^2}}=\sin^{-1}\frac xa\) with \(a=4\). \(\boxed{\text{C}}\)")),
 dict(id="d30q2",sec="9A",kind="mc",tech="TF",q=r"\(\displaystyle\int_0^{\pi/4}\sec^2x\,dx\) is",
  opts=[r"\(0\)",r"\(1\)",r"\(\sqrt2\)",r"\(\frac\pi4\)",r"\(2\)"],chk=[("integrate(1/cos(x)**2,(x,0,pi/4))","1")],
  s=A(r"\left[\tan x\right]_0^{\pi/4}&=1")+P(r"\(\boxed{\text{B}}\)")),
 dict(id="d30q3",sec="9D",kind="mc",tech="TF",q=r"Using \(u=x^2+1\), \(\displaystyle\int_0^1\frac{x}{x^2+1}\,dx\) equals",
  opts=[r"\(\displaystyle\int_0^1\frac1u\,du\)",r"\(\displaystyle\frac12\int_1^2\frac1u\,du\)",r"\(\displaystyle2\int_1^2\frac1u\,du\)",r"\(\displaystyle\frac12\int_0^1\frac1u\,du\)",r"\(\displaystyle\int_1^2\frac1u\,du\)"],
  chk=[("integrate(x/(x**2+1),(x,0,1))","log(2)/2")],
  s=P(r"\(du=2x\,dx\) and the limits become \(1\) and \(2\). \(\boxed{\text{B}}\)")),
 dict(id="d30q4",sec="9H",kind="mc",tech="TF",q=r"\(\displaystyle\int xe^x\,dx\) is",
  opts=[r"\(xe^x+c\)",r"\(\frac{x^2}2e^x+c\)",r"\((x-1)e^x+c\)",r"\((x+1)e^x+c\)",r"\(e^x+c\)"],chk=[("diff((x-1)*exp(x),x)","x*exp(x)")],
  s=A(r"xe^x-\int e^xdx&=(x-1)e^x+c")+P(r"\(\boxed{\text{C}}\)")),
 dict(id="d30q5",sec="9G",kind="mc",tech="TF",q=r"\(\dfrac{5}{(x-2)(x+3)}\) is equal to",
  opts=[r"\(\frac{1}{x-2}+\frac{1}{x+3}\)",r"\(\frac{1}{x-2}-\frac{1}{x+3}\)",r"\(\frac{5}{x-2}-\frac{5}{x+3}\)",r"\(\frac{-1}{x-2}+\frac{1}{x+3}\)",r"\(\frac{2}{x-2}+\frac{3}{x+3}\)"],
  chk=[("simplify(1/(x-2)-1/(x+3)-5/((x-2)*(x+3)))","0")],s=P(r"Cover-up: \(x=2\) gives \(\frac55=1\); \(x=-3\) gives \(\frac{5}{-5}=-1\). \(\boxed{\text{B}}\)")),
 dict(id="d30q6",sec="9E",kind="mc",tech="TF",q=r"\(\displaystyle\int_0^\pi\sin^2x\,dx\) is",
  opts=[r"\(0\)",r"\(1\)",r"\(\frac\pi4\)",r"\(\frac\pi2\)",r"\(\pi\)"],chk=[("integrate(sin(x)**2,(x,0,pi))","pi/2")],
  s=A(r"\tfrac12\left[x-\tfrac12\sin2x\right]_0^\pi&=\tfrac\pi2")+P(r"\(\boxed{\text{D}}\)")),
 dict(id="d30q7",sec="9B",kind="worded",tech="TF",q=r"Evaluate \(\displaystyle\int_0^1\frac{1+2x}{1+x^2}\,dx\).",
  chk=[("integrate((1+2*x)/(1+x**2),(x,0,1))","pi/4+log(2)")],
  s=A(r"&=\int_0^1\frac{1}{1+x^2}dx+\int_0^1\frac{2x}{1+x^2}dx",r"&=\left[\tan^{-1}x\right]_0^1+\left[\ln(1+x^2)\right]_0^1",r"&=\boxed{\tfrac\pi4+\ln2}")),
 dict(id="d30q8",sec="9H",kind="ext",tech="TF",min=15,q=r"Logarithms and integration by parts.",
  parts=[r"Find \(\dfrac{d}{dx}(x\ln x)\).", r"Hence find \(\displaystyle\int\ln x\,dx\).", r"Evaluate \(\displaystyle\int_1^ex\ln x\,dx\).", r"Evaluate \(\displaystyle\int_1^e(\ln x)^2\,dx\)."],
  chk=[("diff(x*log(x),x)","log(x)+1"),("integrate(x*log(x),(x,1,E))","(E**2+1)/4"),("integrate(log(x)**2,(x,1,E))","E-2")],
  s=P("a")+A(r"&=\ln x+x\cdot\tfrac1x=\boxed{\ln x+1}")+
    P("b")+A(r"\int(\ln x+1)\,dx&=x\ln x\Rightarrow\int\ln x\,dx=\boxed{x\ln x-x+c}")+
    P("c")+A(r"u=\ln x,\ v=\tfrac{x^2}2:\quad&\left[\tfrac{x^2}2\ln x\right]_1^e-\int_1^e\tfrac x2dx=\tfrac{e^2}2-\tfrac{e^2-1}{4}=\boxed{\tfrac{e^2+1}{4}}")+
    P("d")+A(r"u=(\ln x)^2,\ v=x:\quad&\left[x(\ln x)^2\right]_1^e-2\int_1^e\ln x\,dx",r"&=e-2\left[x\ln x-x\right]_1^e=e-2(0-(-1))=\boxed{e-2}")),
 dict(id="d30q9",sec="9G",kind="ext",tech="TF",min=15,q=r"Let \(f(x)=\dfrac{2x+3}{x^2+3x+2}\).",
  parts=[r"Express \(f(x)\) in partial fractions.", r"Hence evaluate \(\displaystyle\int_0^1f(x)\,dx\).", r"Check your answer to part b with the substitution \(u=x^2+3x+2\).", r"Evaluate \(\displaystyle\int_0^1\frac{2x+3}{(x^2+3x+2)^2}\,dx\)."],
  chk=[("simplify(1/(x+1)+1/(x+2)-(2*x+3)/(x**2+3*x+2))","0"),("simplify(integrate((2*x+3)/(x**2+3*x+2),(x,0,1))-log(3))","0"),("integrate((2*x+3)/(x**2+3*x+2)**2,(x,0,1))","Rational(1,3)")],
  s=P("a")+A(r"2x+3&=A(x+2)+B(x+1);\ x=-1:\ A=1;\ x=-2:\ B=1",r"&\boxed{\frac{1}{x+1}+\frac{1}{x+2}}")+
    P("b")+A(r"\left[\ln(x+1)+\ln(x+2)\right]_0^1&=\ln2+\ln3-\ln2=\boxed{\ln3}")+
    P("c")+A(r"du=(2x+3)dx;\ 0\to2,\ 1\to6:\quad\int_2^6\frac{du}{u}&=\ln3\ \checkmark")+
    P("d")+A(r"\int_2^6u^{-2}du&=\left[-\tfrac1u\right]_2^6=-\tfrac16+\tfrac12=\boxed{\tfrac13}")),
])
