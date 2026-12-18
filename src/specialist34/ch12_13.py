# Specialist 3&4 lessons 39-45: kinematics, vector calculus, calculus revision.
# Same conventions as ch01_03.py.
from ch01_03 import A, P, CAS

W = {}

# ---------------- Lesson 39: Position, velocity, acceleration; constant acceleration; v-t graphs ----------------
W[39] = dict(
summary=r"""
<ul>
<li><b>Rectilinear motion</b> (12A): \(v=\frac{dx}{dt}\), \(a=\frac{dv}{dt}=\frac{d^2x}{dt^2}\). Speed is \(|v|\). The particle changes direction when \(v\) changes sign.</li>
<li><b>Distance versus displacement</b>: displacement \(=\int_{t_1}^{t_2}v\,dt\); distance \(=\int_{t_1}^{t_2}|v|\,dt\) (split where \(v=0\)). Average velocity = displacement / time.</li>
<li><b>Constant acceleration</b> (12B): \(v=u+at\), \(s=ut+\tfrac12at^2\), \(v^2=u^2+2as\), \(s=\tfrac12(u+v)t\), \(s=vt-\tfrac12at^2\). Under gravity, \(a=-9.8\) m/s² (upwards positive).</li>
<li><b>Velocity-time graphs</b> (12C): gradient = acceleration; signed area = displacement.</li>
</ul>""",
examples=[
 dict(q=r"A particle moves with \(x=t^3-6t^2+9t\) m, \(t\ge0\). Find when it's at rest and the distance travelled in the first 4 s.",
      s=A(r"v&=3t^2-12t+9=3(t-1)(t-3)=0\Rightarrow t=1,3",r"x(0)&=0,\ x(1)=4,\ x(3)=0,\ x(4)=4",r"\text{distance}&=4+4+4=\boxed{12\text{ m}}")),
 dict(q=r"A ball is thrown up at 14.7 m/s. Find its greatest height.",
      s=A(r"v^2&=u^2+2as\Rightarrow0=14.7^2-19.6s",r"s&=\boxed{11.025\text{ m}}")),
],
qs=[
 dict(id="d39q1",sec="12A",kind="worded",tech="TF",q=r"A particle moves so that \(x=t^2-4t+3\) m at \(t\) s, \(t\ge0\). Find its initial velocity, when it's at rest, its acceleration, and the distance it travels in the first 5 s.",
  chk=[("diff(t**2-4*t+3,t).subs(t,0)","-4"),("solve(2*m-4,m)","[2]"),("integrate(Abs(2*t-4),(t,0,5))","13")],
  s=A(r"v&=2t-4,\ v(0)=-4\text{ m/s};\ v=0\text{ at }t=2;\ a=2\text{ m/s}^2",r"x(0)&=3,\ x(2)=-1,\ x(5)=8",r"\text{distance}&=4+9=\boxed{13\text{ m}}")),
 dict(id="d39q2",sec="12A",kind="worded",tech="TF",q=r"A particle has velocity \(v=6t-3t^2\) m/s and starts at \(x=2\). Find \(x\) in terms of \(t\), its displacement over \(0\le t\le3\), and its average velocity over that time.",
  chk=[("2+integrate(6*u-3*u**2,(u,0,t))","2+3*t**2-t**3"),("integrate(6*t-3*t**2,(t,0,3))","0")],
  s=A(r"x&=3t^2-t^3+2",r"\text{displacement}&=x(3)-x(0)=0",r"\text{average velocity}&=\boxed{0\text{ m/s}}")+P(r"It travels out and back: distance is \(8\) m, but displacement is zero.")),
 dict(id="d39q3",sec="12A",kind="worded",tech="TF",q=r"A particle moves with \(v=\cos\left(\frac{\pi t}{2}\right)\) m/s. Find the distance travelled for \(0\le t\le2\).",
  chk=[("integrate(cos(pi*t/2),(t,0,1))-integrate(cos(pi*t/2),(t,1,2))","4/pi")],
  s=A(r"v&=0\text{ at }t=1",r"\int_0^1v\,dt&=\tfrac2\pi,\quad\int_1^2v\,dt=-\tfrac2\pi",r"\text{distance}&=\boxed{\tfrac4\pi\text{ m}}")),
 dict(id="d39q4",sec="12B",kind="drill",tech="TF",q=r"Use the constant acceleration formulas.",
  parts=[r"A car accelerates from 10 m/s to 30 m/s in 5 s. Find its acceleration and the distance covered.", r"A train at 20 m/s brakes at 2 m/s². Find its stopping distance.", r"A stone is dropped from a 44.1 m cliff. How long until it hits the water?"],
  chk=[("(30-10)/Integer(5)","4"),("(10+30)*Integer(5)/2","100"),("20**2/(2*Integer(2))","100"),("sqrt(2*Rational(441,10)/Rational(98,10))","3")],
  s=P("a")+A(r"a&=\tfrac{30-10}5=\boxed{4\text{ m/s}^2},\quad s=\tfrac12(10+30)(5)=\boxed{100\text{ m}}")+
    P("b")+A(r"0&=20^2-2(2)s\Rightarrow\boxed{s=100\text{ m}}")+
    P("c")+A(r"44.1&=\tfrac12(9.8)t^2\Rightarrow t^2=9,\ \boxed{t=3\text{ s}}")),
 dict(id="d39q5",sec="12B",kind="worded",tech="TF",q=r"A ball is thrown vertically up at 19.6 m/s from the top of a 24.5 m tower. Find when it hits the ground and its speed then.",
  chk=[("solve(Rational(49,10)*m**2-Rational(196,10)*m-Rational(245,10),m)","[-1,5]"),("Abs(Rational(196,10)-Rational(98,10)*5)","29.4")],
  s=A(r"-24.5&=19.6t-4.9t^2\Rightarrow t^2-4t-5=0\Rightarrow t=5",r"v&=19.6-9.8(5)=-29.4",r"&\boxed{t=5\text{ s, speed }29.4\text{ m/s}}")),
 dict(id="d39q6",sec="12B",kind="worded",tech="TF",q=r"Car A passes a point at a constant 20 m/s. At that moment car B starts from rest there, accelerating at 2 m/s². When and where does B catch A?",
  chk=[("solve(m**2-20*m,m)","[0,20]"),("20*20","400")],
  s=A(r"20t&=\tfrac12(2)t^2\Rightarrow t(t-20)=0",r"&\boxed{t=20\text{ s, }400\text{ m away}}")),
 dict(id="d39q7",sec="12C",kind="worded",tech="TF",q=r"A cyclist accelerates uniformly from rest to 8 m/s in 4 s, holds 8 m/s for 10 s, then slows uniformly to rest in 6 s. Sketch the velocity-time graph and find the total distance and the average speed.",
  chk=[("Rational(1,2)*4*8+10*8+Rational(1,2)*6*8","120"),("120/Integer(20)","6")],
  s=A(r"\text{distance}&=\text{area of the trapezium}=\tfrac12(4)(8)+10(8)+\tfrac12(6)(8)=\boxed{120\text{ m}}",r"\text{average speed}&=\tfrac{120}{20}=\boxed{6\text{ m/s}}")),
 dict(id="d39q8",sec="12C",kind="worded",tech="TF",q=r"A particle's velocity-time graph is a straight line from \((0,6)\) to \((5,-4)\). Find its acceleration, when it's at rest, and the distance travelled in the 5 s.",
  chk=[("(-4-6)/Integer(5)","-2"),("solve(6-2*m,m)","[3]"),("integrate(Abs(6-2*t),(t,0,5))","13")],
  s=A(r"a&=\tfrac{-4-6}5=-2\text{ m/s}^2,\ v=6-2t=0\text{ at }t=3",r"\text{distance}&=\tfrac12(3)(6)+\tfrac12(2)(4)=\boxed{13\text{ m}}")),
])

# ---------------- Lesson 40: v = f(x), a = f(v), other forms of acceleration ----------------
W[40] = dict(
summary=r"""
<ul>
<li><b>Forms of acceleration</b> (12E): \(a=\dfrac{dv}{dt}=v\dfrac{dv}{dx}=\dfrac{d}{dx}\left(\tfrac12v^2\right)\). Pick the form that matches the information.</li>
<li><b>\(a=f(x)\)</b>: \(\frac{d}{dx}\left(\tfrac12v^2\right)=f(x)\Rightarrow\tfrac12v^2=\int f(x)\,dx\).</li>
<li><b>\(v=f(x)\)</b> (12D): \(\frac{dx}{dt}=f(x)\Rightarrow t=\int\frac{dx}{f(x)}\); also \(a=v\frac{dv}{dx}\).</li>
<li><b>\(a=f(v)\)</b>: for \(v\) against \(t\) use \(\frac{dt}{dv}=\frac{1}{f(v)}\); for \(v\) against \(x\) use \(\frac{dx}{dv}=\frac{v}{f(v)}\).</li>
</ul>""",
examples=[
 dict(q=r"A particle has \(a=-4x\) and \(v=6\) at \(x=0\). Find \(v^2\) in terms of \(x\) and the particle's range of motion.",
      s=A(r"\tfrac12v^2&=-2x^2+c,\ c=18",r"v^2&=36-4x^2\ge0\Rightarrow\boxed{-3\le x\le3}")),
 dict(q=r"A particle has \(a=-v^2\) and \(v=2\) at \(t=0\). Find \(v\) in terms of \(t\).",
      s=A(r"\frac{dt}{dv}&=-\frac1{v^2}\Rightarrow t=\frac1v-\frac12",r"&\boxed{v=\frac{2}{1+2t}}")),
],
qs=[
 dict(id="d40q1",sec="12E",kind="worded",tech="TF",q=r"A particle moves with \(a=2x\) and \(v=1\) when \(x=0\). Find \(v\) when \(x=2\), given \(v\gt0\).",
  chk=[("sqrt(2*Integer(2)**2+1)","3")],
  s=A(r"\tfrac12v^2&=x^2+c,\ c=\tfrac12\Rightarrow v^2=2x^2+1",r"x=2:&\ \boxed{v=3\text{ m/s}}")),
 dict(id="d40q2",sec="12E",kind="worded",tech="TF",q=r"A particle has \(v=x^2+1\). Find \(a\) when \(x=1\).",
  chk=[("((x**2+1)*diff(x**2+1,x)).subs(x,1)","4")],
  s=A(r"a&=v\frac{dv}{dx}=(x^2+1)(2x)",r"x=1:&\ \boxed{a=4}")),
 dict(id="d40q3",sec="12D",kind="worded",tech="TF",q=r"A particle starts at \(x=1\) with \(v=\dfrac1x\), \(x\gt0\). Find \(x\) in terms of \(t\).",
  chk=[("simplify(diff(sqrt(2*t+1),t)-1/sqrt(2*t+1))","0")],
  s=A(r"\frac{dt}{dx}&=x\Rightarrow t=\tfrac12x^2+c,\ c=-\tfrac12",r"x^2&=2t+1\Rightarrow\boxed{x=\sqrt{2t+1}}")),
 dict(id="d40q4",sec="12D",kind="worded",tech="TF",q=r"A particle moves with \(v=e^{-x}\), starting at the origin. Find \(x\) in terms of \(t\), and \(a\) in terms of \(x\).",
  chk=[("simplify(diff(log(t+1),t)-exp(-log(t+1)))","0"),("simplify(exp(-x)*diff(exp(-x),x))","-exp(-2*x)")],
  s=A(r"\frac{dt}{dx}&=e^x\Rightarrow t=e^x-1",r"&\boxed{x=\ln(t+1)}",r"a&=v\frac{dv}{dx}=e^{-x}(-e^{-x})=\boxed{-e^{-2x}}")),
 dict(id="d40q5",sec="12D",kind="worded",tech="TF",q=r"A boat cuts its engine at 10 m/s and then slows with \(a=-0.5v\). Find \(v\) in terms of \(t\), and how far it drifts before stopping.",
  chk=[("simplify(diff(10*exp(-t/2),t)+Rational(1,2)*10*exp(-t/2))","0"),("integrate(10*exp(-t/2),(t,0,oo))","20")],
  s=A(r"\frac{dt}{dv}&=-\frac2v\Rightarrow t=-2\ln\tfrac v{10}",r"&\boxed{v=10e^{-t/2}}",r"\frac{dx}{dv}&=\frac{v}{-0.5v}=-2\Rightarrow x=2(10-v)",r"v\to0:&\ \boxed{20\text{ m}}")),
 dict(id="d40q6",sec="12D",kind="worded",tech="TF",q=r"A particle has \(a=-(1+v^2)\) and initial velocity \(1\). Find the time it takes to stop.",
  chk=[("integrate(1/(1+v**2),(v,0,1))","pi/4")],
  s=A(r"\frac{dt}{dv}&=-\frac{1}{1+v^2}",r"t&=\int_1^0\frac{-dv}{1+v^2}=\tan^{-1}1=\boxed{\tfrac\pi4\text{ s}}")),
 dict(id="d40q7",sec="12D",kind="worded",tech="TF",q=r"For the particle in the previous question, find the distance travelled before it stops.",
  chk=[("integrate(v/(1+v**2),(v,0,1))","log(2)/2")],
  s=A(r"\frac{dx}{dv}&=\frac{v}{-(1+v^2)}",r"x&=\int_1^0\frac{-v}{1+v^2}dv=\tfrac12\ln(1+v^2)\Big|_0^1=\boxed{\tfrac12\ln2\text{ m}}")),
 dict(id="d40q8",sec="12E",kind="worded",tech="TF",q=r"A particle oscillates with \(a=-9x\), passing the origin at 6 m/s. Find the amplitude and the speed when \(x=1\).",
  chk=[("solve(36-9*m**2,m)","[-2,2]"),("sqrt(36-9*Integer(1))","3*sqrt(3)")],
  s=A(r"\tfrac12v^2&=-\tfrac92x^2+18\Rightarrow v^2=36-9x^2",r"v=0&\Rightarrow x=\pm2:\ \boxed{\text{amplitude }2\text{ m}}",r"x=1:&\ \boxed{v=3\sqrt3\text{ m/s}}")),
])

# ---------------- Lesson 41: Chapter 12 review ----------------
W[41] = dict(
summary=r"""<p>Checklist: \(x,v,a\) by differentiating and integrating; distance versus displacement; constant acceleration formulas; velocity-time graphs; \(a=v\frac{dv}{dx}=\frac{d}{dx}(\frac12v^2)\); motion with \(v=f(x)\) and \(a=f(v)\).</p>""",
examples=[],
qs=[
 dict(id="d41q1",sec="12A",kind="mc",tech="TF",q=r"A particle has \(x=t^3-3t\). Its acceleration when it's at rest (\(t\gt0\)) is",
  opts=[r"\(0\)",r"\(3\)",r"\(6\)",r"\(-6\)",r"\(-2\)"],chk=[("diff(t**3-3*t,t,2).subs(t,1)","6")],
  s=A(r"v&=3t^2-3=0\Rightarrow t=1,\quad a=6t=6")+P(r"\(\boxed{\text{C}}\)")),
 dict(id="d41q2",sec="12B",kind="mc",tech="TF",q=r"A car slows uniformly from 25 m/s to rest over 50 m. Its acceleration is",
  opts=[r"\(-12.5\) m/s²",r"\(-6.25\) m/s²",r"\(-2.5\) m/s²",r"\(-0.5\) m/s²",r"\(-25\) m/s²"],chk=[("-25**2/(2*Integer(50))","-6.25")],
  s=A(r"0&=625+2a(50)\Rightarrow a=-6.25")+P(r"\(\boxed{\text{B}}\)")),
 dict(id="d41q3",sec="12C",kind="mc",tech="TF",q=r"A velocity-time graph is a triangle with base 0 to 6 s and peak 4 m/s at \(t=2\). The distance travelled is",
  opts=[r"\(8\) m",r"\(12\) m",r"\(16\) m",r"\(24\) m",r"\(6\) m"],chk=[("Rational(1,2)*6*4","12")],
  s=P(r"Area \(=\tfrac12\times6\times4=12\). \(\boxed{\text{B}}\)")),
 dict(id="d41q4",sec="12E",kind="mc",tech="TF",q=r"If \(v^2=16-x^2\), the acceleration is",
  opts=[r"\(-x\)",r"\(-2x\)",r"\(x\)",r"\(-\frac x2\)",r"\(16-2x\)"],chk=[("diff((16-x**2)/2,x)","-x")],
  s=P(r"\(a=\frac{d}{dx}\left(\tfrac12v^2\right)=-x\). \(\boxed{\text{A}}\)")),
 dict(id="d41q5",sec="12D",kind="mc",tech="TF",q=r"A particle has \(v=2x\) and starts at \(x=3\). At time \(t\), \(x\) is",
  opts=[r"\(3e^{2t}\)",r"\(3+2t\)",r"\(e^{2t}+2\)",r"\(3e^{t/2}\)",r"\(2e^{3t}\)"],chk=[("simplify(diff(3*exp(2*t),t)-2*3*exp(2*t))","0")],
  s=P(r"\(\frac{dx}{dt}=2x\Rightarrow x=Ae^{2t}\), \(A=3\). \(\boxed{\text{A}}\)")),
 dict(id="d41q6",sec="12A",kind="mc",tech="TF",q=r"A particle has \(v=t^2-4\) for \(0\le t\le3\). The distance it travels is",
  opts=[r"\(3\)",r"\(\frac{16}3\)",r"\(\frac{23}3\)",r"\(7\)",r"\(\frac{25}{3}\)"],chk=[("integrate(4-t**2,(t,0,2))+integrate(t**2-4,(t,2,3))","Rational(23,3)")],
  s=A(r"\int_0^2(4-t^2)dt&=\tfrac{16}3,\quad\int_2^3(t^2-4)dt=\tfrac73")+P(r"Total \(\tfrac{23}3\). \(\boxed{\text{C}}\)")),
 dict(id="d41q7",sec="12B",kind="ext",tech="TF",min=15,q=r"A ball is thrown vertically upwards from ground level at 24.5 m/s. Take \(g=9.8\) m/s².",
  parts=[r"Find its maximum height.", r"Find when it lands.", r"A second ball is dropped from rest from a height of 49 m at the same moment. When are the two balls at the same height, and what is that height?"],
  chk=[("Rational(245,10)**2/(2*Rational(98,10))","30.625"),("solve(Rational(245,10)*m-Rational(49,10)*m**2,m)","[0,5]"),("Integer(49)/Rational(245,10)","2"),("Rational(245,10)*2-Rational(49,10)*4","29.4")],
  s=P("a")+A(r"0&=24.5^2-19.6h\Rightarrow\boxed{h=30.625\text{ m}}")+
    P("b")+A(r"24.5t-4.9t^2&=0\Rightarrow\boxed{t=5\text{ s}}")+
    P("c")+A(r"24.5t-4.9t^2&=49-4.9t^2\Rightarrow t=2",r"\text{height}&=49-4.9(4)=\boxed{29.4\text{ m}}")),
 dict(id="d41q8",sec="12D",kind="ext",tech="CAS",min=20,q=r"A sky-diver's velocity \(v\) m/s (down positive) after leaving a plane at rest satisfies \(\dfrac{dv}{dt}=9.8-0.2v\).",
  parts=[r"Find the terminal velocity.", r"Find \(v\) in terms of \(t\).", r"Find the time to reach 40 m/s, correct to two decimal places.", r"Find the distance fallen in the first 10 s, correct to one decimal place."],
  chk=[("solve(Rational(98,10)-Rational(2,10)*m,m)","[49]"),("simplify(diff(49*(1-exp(-t/5)),t)-(Rational(98,10)-Rational(2,10)*49*(1-exp(-t/5))))","0"),("(5*log(Rational(49,9))).evalf()","8.47"),("integrate(49*(1-exp(-t/5)),(t,0,10)).evalf()","278.2")],
  s=P("a")+A(r"\frac{dv}{dt}&=0\Rightarrow\boxed{v=49\text{ m/s}}")+
    P("b")+A(r"\frac{dt}{dv}&=\frac{1}{9.8-0.2v}\Rightarrow t=-5\ln\frac{49-v}{49}",r"&\boxed{v=49\left(1-e^{-t/5}\right)}")+
    P("c")+A(r"t&=5\ln\tfrac{49}{9}\approx\boxed{8.47\text{ s}}")+
    P("d")+A(r"x&=\int_0^{10}49\left(1-e^{-t/5}\right)dt=490-245(1-e^{-2})\approx\boxed{278.2\text{ m}}")+CAS("deSolve(v'=9.8-0.2v and v(0)=0,t,v) then ∫(v,t,0,10)")),
])

# ---------------- Lesson 42: Vector functions and motion along a curve ----------------
W[42] = dict(
summary=r"""
<ul>
<li><b>Vector functions</b> (13A, 13B): \(\boldsymbol r(t)=x(t)\boldsymbol i+y(t)\boldsymbol j\,(+z(t)\boldsymbol k)\). Eliminate \(t\) for the Cartesian equation, and state the domain and range from the values \(t\) can take.</li>
<li><b>Vector calculus</b> (13C): differentiate and integrate each component. A constant of integration is a vector.</li>
<li><b>Motion</b> (13D): \(\boldsymbol v=\dot{\boldsymbol r}\), \(\boldsymbol a=\ddot{\boldsymbol r}\), speed \(=|\boldsymbol v|\). Two particles collide if they're at the same point at the same time; paths cross if they meet at possibly different times.</li>
<li>Distance along a curve: \(\int_{t_1}^{t_2}|\boldsymbol v|\,dt\).</li>
</ul>""",
examples=[
 dict(q=r"For \(\boldsymbol r(t)=2\cos t\,\boldsymbol i+3\sin t\,\boldsymbol j\), find the Cartesian equation, \(\boldsymbol v\), and the speed at \(t=\frac\pi2\).",
      s=A(r"\frac{x^2}4+\frac{y^2}9&=1\ \text{(ellipse)}",r"\boldsymbol v&=-2\sin t\,\boldsymbol i+3\cos t\,\boldsymbol j",r"t=\tfrac\pi2:&\ \boldsymbol v=-2\boldsymbol i,\ \text{speed }\boxed{2}")),
 dict(q=r"Given \(\boldsymbol a=-10\boldsymbol j\), \(\boldsymbol v(0)=3\boldsymbol i+4\boldsymbol j\), \(\boldsymbol r(0)=\boldsymbol 0\), find \(\boldsymbol r(t)\).",
      s=A(r"\boldsymbol v&=3\boldsymbol i+(4-10t)\boldsymbol j",r"\boldsymbol r&=\boxed{3t\,\boldsymbol i+(4t-5t^2)\boldsymbol j}")),
],
qs=[
 dict(id="d42q1",sec="13A",kind="worded",tech="TF",q=r"Find the Cartesian equation of the path \(\boldsymbol r(t)=(t+1)\boldsymbol i+t^2\boldsymbol j\), \(t\ge0\), and state its domain and range.",
  chk=[("expand((x-1)**2)","x**2-2*x+1")],
  s=A(r"x&=t+1\Rightarrow t=x-1",r"y&=(x-1)^2,\quad\boxed{x\ge1,\ y\ge0}")),
 dict(id="d42q2",sec="13A",kind="worded",tech="TF",q=r"Find the Cartesian equation of \(\boldsymbol r(t)=\sec t\,\boldsymbol i+\tan t\,\boldsymbol j\), \(0\le t\lt\frac\pi2\), and describe the path.",
  chk=[("simplify(1/cos(t)**2-tan(t)**2)","1")],
  s=A(r"\sec^2t-\tan^2t&=1\Rightarrow\boxed{x^2-y^2=1},\ x\ge1,\ y\ge0")+P(r"The part of the right branch of the hyperbola in the first quadrant, starting at \((1,0)\).")),
 dict(id="d42q3",sec="13B",kind="worded",tech="TF",q=r"Two particles have \(\boldsymbol r_1=(2t-1)\boldsymbol i+(t+1)\boldsymbol j\) and \(\boldsymbol r_2=(t+1)\boldsymbol i+(4-t)\boldsymbol j\), \(t\ge0\). Do they collide? Do their paths cross?",
  chk=[("solve(2*m-1-(m+1),m)","[2]"),("[ (m+1)-(4-m) for m in [Integer(2)]]","[1]"),("solve([2*p-1-(q+1),p+1-(4-q)],[p,q],dict=True)","[{p: Rational(5,3), q: Rational(4,3)}]")],
  s=A(r"\boldsymbol i:\ 2t-1&=t+1\Rightarrow t=2;\quad\boldsymbol j:\ 3\ne2",r"&\text{No collision.}",r"2p-1=q+1,\ p+1&=4-q\Rightarrow p=\tfrac53,\ q=\tfrac43")+P(r"\(\boxed{\text{Paths cross at }\left(\tfrac73,\tfrac83\right)\text{ at different times; no collision.}}\)")),
 dict(id="d42q4",sec="13C",kind="drill",tech="TF",q=r"Differentiate or integrate as shown.",
  parts=[r"\(\dfrac{d}{dt}\left(e^{2t}\boldsymbol i-\cos t\,\boldsymbol j+t^3\boldsymbol k\right)\)", r"\(\displaystyle\int\left(6t\,\boldsymbol i+\frac{1}{t+1}\boldsymbol j\right)dt\), \(t\gt-1\)", r"\(\dfrac{d}{dt}\left(\tan^{-1}t\,\boldsymbol i+\sqrt t\,\boldsymbol j\right)\)"],
  chk=[("diff(Matrix([exp(2*t),-cos(t),t**3]),t)","Matrix([2*exp(2*t),sin(t),3*t**2])"),("diff(Matrix([3*t**2,log(t+1)]),t)","Matrix([6*t,1/(t+1)])"),("diff(Matrix([atan(t),sqrt(t)]),t)","Matrix([1/(1+t**2),1/(2*sqrt(t))])")],
  s=P("a")+A(r"&\boxed{2e^{2t}\boldsymbol i+\sin t\,\boldsymbol j+3t^2\boldsymbol k}")+
    P("b")+A(r"&\boxed{3t^2\boldsymbol i+\ln(t+1)\boldsymbol j+\boldsymbol c}")+
    P("c")+A(r"&\boxed{\frac{1}{1+t^2}\boldsymbol i+\frac{1}{2\sqrt t}\boldsymbol j}")),
 dict(id="d42q5",sec="13D",kind="worded",tech="TF",q=r"A particle has \(\boldsymbol r(t)=t^2\boldsymbol i+(t^3-3t)\boldsymbol j\). Find its velocity and acceleration, its speed at \(t=1\), and the times when it's moving parallel to \(\boldsymbol i\).",
  chk=[("diff(Matrix([t**2,t**3-3*t]),t).subs(t,1)","Matrix([2,0])"),("solve(3*m**2-3,m)","[-1,1]")],
  s=A(r"\boldsymbol v&=2t\,\boldsymbol i+(3t^2-3)\boldsymbol j,\quad\boldsymbol a=2\boldsymbol i+6t\,\boldsymbol j",r"t=1:&\ \boldsymbol v=2\boldsymbol i,\ \text{speed }2",r"\text{parallel to }\boldsymbol i&:\ 3t^2-3=0,\ 2t\ne0\Rightarrow\boxed{t=\pm1}")),
 dict(id="d42q6",sec="13D",kind="worded",tech="TF",q=r"A particle moves with \(\boldsymbol r(t)=3\cos2t\,\boldsymbol i+3\sin2t\,\boldsymbol j\). Show the speed is constant, and that the acceleration always points towards the origin.",
  chk=[("simplify(diff(Matrix([3*cos(2*t),3*sin(2*t)]),t).norm())","6"),("simplify(diff(Matrix([3*cos(2*t),3*sin(2*t)]),t,2)+4*Matrix([3*cos(2*t),3*sin(2*t)]))","Matrix([0,0])")],
  s=A(r"\boldsymbol v&=-6\sin2t\,\boldsymbol i+6\cos2t\,\boldsymbol j,\ |\boldsymbol v|=6",r"\boldsymbol a&=-12\cos2t\,\boldsymbol i-12\sin2t\,\boldsymbol j=-4\boldsymbol r")+P(r"\(\boldsymbol a=-4\boldsymbol r\) points from the particle back to \(O\).")),
 dict(id="d42q7",sec="13D",kind="worded",tech="TF",q=r"A projectile has \(\boldsymbol a=-9.8\boldsymbol j\) and is fired from the origin with \(\boldsymbol v(0)=20\boldsymbol i+19.6\boldsymbol j\) m/s. Find \(\boldsymbol r(t)\), the time of flight, and the range.",
  chk=[("solve(Rational(196,10)*m-Rational(49,10)*m**2,m)","[0,4]"),("20*4","80")],
  s=A(r"\boldsymbol v&=20\boldsymbol i+(19.6-9.8t)\boldsymbol j",r"\boldsymbol r&=20t\,\boldsymbol i+(19.6t-4.9t^2)\boldsymbol j",r"y=0&\Rightarrow\boxed{t=4\text{ s},\ \text{range }80\text{ m}}")),
 dict(id="d42q8",sec="13D",kind="worded",tech="CAS",q=r"Find the distance travelled along the path \(\boldsymbol r(t)=t\,\boldsymbol i+t^2\boldsymbol j\) from \(t=0\) to \(t=1\), correct to three decimal places.",
  chk=[("Integral(sqrt(1+4*t**2),(t,0,1)).evalf()","1.479")],
  s=A(r"|\boldsymbol v|&=\sqrt{1+4t^2},\quad\int_0^1\sqrt{1+4t^2}\,dt\approx\boxed{1.479}")+CAS("∫(√(1+4t^2),t,0,1)")),
])

# ---------------- Lesson 43: Redo flagged + mixed set, DEs, kinematics, vector calculus ----------------
W[43] = dict(
summary=r"""<p>Start with the flagged questions listed above: re-attempt each before you look at the solution. Then do the new mixed set below.</p>""",
examples=[],
qs=[
 dict(id="d43q1",sec="11F",kind="worded",tech="TF",q=r"Solve \(\dfrac{dy}{dx}=\dfrac{y}{x}\), \(x\gt0\), given \(y(1)=3\).",
  chk=[("simplify(diff(3*x,x)-3*x/x)","0")],
  s=A(r"\int\frac{dy}{y}&=\int\frac{dx}{x}\Rightarrow y=Ax",r"&\boxed{y=3x}")),
 dict(id="d43q2",sec="12A",kind="worded",tech="TF",q=r"A particle has \(a=6t\) m/s², \(v(0)=-3\) and \(x(0)=0\). Find when it returns to the origin.",
  chk=[("solve(m**3-3*m,m)","[-sqrt(3),0,sqrt(3)]")],
  s=A(r"v&=3t^2-3,\quad x=t^3-3t",r"t(t^2-3)&=0\Rightarrow\boxed{t=\sqrt3\text{ s}}")),
 dict(id="d43q3",sec="12E",kind="worded",tech="TF",q=r"A particle has \(a=\dfrac{1}{x^2}\), \(x\gt0\), and is at rest at \(x=1\). Find \(v\) in terms of \(x\) (take \(v\ge0\)) and its limiting speed as \(x\to\infty\).",
  chk=[("simplify(diff((2-2/x)/2,x)-1/x**2)","0"),("limit(sqrt(2-2/x),x,oo)","sqrt(2)")],
  s=A(r"\tfrac12v^2&=-\frac1x+c,\ c=1",r"v&=\sqrt{2-\tfrac2x},\quad\boxed{v\to\sqrt2}")),
 dict(id="d43q4",sec="13D",kind="worded",tech="TF",q=r"A particle has \(\boldsymbol v(t)=\cos t\,\boldsymbol i-2\sin t\,\boldsymbol j\) and \(\boldsymbol r(0)=\boldsymbol j\). Find \(\boldsymbol r(t)\) and the Cartesian equation of its path.",
  chk=[("diff(Matrix([sin(t),2*cos(t)-1]),t)","Matrix([cos(t),-2*sin(t)])"),("simplify(sin(t)**2+((2*cos(t)-1)+1)**2/4)","1")],
  s=A(r"\boldsymbol r&=\sin t\,\boldsymbol i+(2\cos t+c)\boldsymbol j,\ \boldsymbol r(0)=\boldsymbol j\Rightarrow c=-1",r"&\boxed{\boldsymbol r=\sin t\,\boldsymbol i+(2\cos t-1)\boldsymbol j},\quad\boxed{x^2+\frac{(y+1)^2}4=1}")),
 dict(id="d43q5",sec="10D",kind="worded",tech="TF",q=r"The region under \(y=\sin x\), \(0\le x\le\pi\), is rotated about the \(x\)-axis. Find the volume.",
  chk=[("pi*integrate(sin(x)**2,(x,0,pi))","pi**2/2")],
  s=A(r"V&=\pi\int_0^\pi\sin^2x\,dx=\pi\int_0^\pi\tfrac12(1-\cos2x)\,dx=\boxed{\tfrac{\pi^2}2}")),
])

# ---------------- Lesson 44: Chapter 13 review ----------------
W[44] = dict(
summary=r"""<p>Checklist: Cartesian equations from vector functions (with domain and range); differentiating and integrating vectors; velocity, acceleration and speed; collisions versus crossing paths; projectiles; distance along a path. Questions marked CAS expect a calculator.</p>""",
examples=[],
qs=[
 dict(id="d44q1",sec="13A",kind="mc",tech="TF",q=r"The path of \(\boldsymbol r(t)=2\sin t\,\boldsymbol i+2\cos t\,\boldsymbol j\) is",
  opts=[r"a circle of radius 2",r"a circle of radius 4",r"an ellipse",r"a straight line",r"a parabola"],chk=[("simplify((2*sin(t))**2+(2*cos(t))**2)","4")],
  s=P(r"\(x^2+y^2=4\). \(\boxed{\text{A}}\)")),
 dict(id="d44q2",sec="13A",kind="mc",tech="TF",q=r"The Cartesian equation of \(\boldsymbol r(t)=e^t\boldsymbol i+e^{2t}\boldsymbol j\) is",
  opts=[r"\(y=x^2,\ x\gt0\)",r"\(y=x^2,\ x\in\mathbb R\)",r"\(y=2x\)",r"\(y=\sqrt x\)",r"\(y=e^{x^2}\)"],chk=[("exp(t)**2","exp(2*t)")],
  s=P(r"\(y=(e^t)^2=x^2\) and \(x=e^t\gt0\). \(\boxed{\text{A}}\)")),
 dict(id="d44q3",sec="13D",kind="mc",tech="TF",q=r"If \(\boldsymbol r(t)=t^2\boldsymbol i+4t\,\boldsymbol j\), the speed at \(t=2\) is",
  opts=[r"\(4\)",r"\(4\sqrt2\)",r"\(8\)",r"\(2\sqrt5\)",r"\(\sqrt{80}\)"],chk=[("Matrix([4,4]).norm()","4*sqrt(2)")],
  s=P(r"\(\boldsymbol v=2t\boldsymbol i+4\boldsymbol j=4\boldsymbol i+4\boldsymbol j\), speed \(4\sqrt2\). \(\boxed{\text{B}}\)")),
 dict(id="d44q4",sec="13D",kind="mc",tech="TF",q=r"For \(\boldsymbol r(t)=\cos t\,\boldsymbol i+\sin t\,\boldsymbol j+t\boldsymbol k\), the acceleration is",
  opts=[r"\(-\cos t\,\boldsymbol i-\sin t\,\boldsymbol j\)",r"\(-\sin t\,\boldsymbol i+\cos t\,\boldsymbol j+\boldsymbol k\)",r"\(\cos t\,\boldsymbol i+\sin t\,\boldsymbol j\)",r"\(\boldsymbol k\)",r"\(\boldsymbol 0\)"],chk=[("diff(Matrix([cos(t),sin(t),t]),t,2)","Matrix([-cos(t),-sin(t),0])")],
  s=P(r"\(\boxed{\text{A}}\)")),
 dict(id="d44q5",sec="13C",kind="mc",tech="TF",q=r"If \(\dot{\boldsymbol r}=2t\,\boldsymbol i+\boldsymbol j\) and \(\boldsymbol r(0)=\boldsymbol i\), then \(\boldsymbol r(1)\) is",
  opts=[r"\(\boldsymbol i+\boldsymbol j\)",r"\(2\boldsymbol i+\boldsymbol j\)",r"\(2\boldsymbol i\)",r"\(3\boldsymbol i+\boldsymbol j\)",r"\(2\boldsymbol i+2\boldsymbol j\)"],chk=[("Matrix([1+1,1])","Matrix([2,1])")],
  s=P(r"\(\boldsymbol r=(t^2+1)\boldsymbol i+t\boldsymbol j\). \(\boxed{\text{B}}\)")),
 dict(id="d44q6",sec="13B",kind="mc",tech="TF",q=r"Particles at \(\boldsymbol r_1=t\boldsymbol i+(2t-1)\boldsymbol j\) and \(\boldsymbol r_2=(3-t)\boldsymbol i+(t+1)\boldsymbol j\). They",
  opts=[r"collide at \(t=1\)",r"collide at \(t=1.5\)",r"collide at \(t=2\)",r"have crossing paths but don't collide",r"have paths that don't cross"],chk=[("solve(m-(3-m),m)","[Rational(3,2)]"),("2*Rational(3,2)-1-(Rational(3,2)+1)","-0.5")],
  s=P(r"\(\boldsymbol i\): \(t=1.5\); \(\boldsymbol j\): \(2\ne2.5\), so no collision. The paths are \(y=2x-1\) and \(y=4-x\), which meet at \(\left(\tfrac53,\tfrac73\right)\). \(\boxed{\text{D}}\)")),
 dict(id="d44q7",sec="13D",kind="ext",tech="TF",min=20,q=r"A golf ball is hit from the origin with \(\boldsymbol v(0)=30\boldsymbol i+24.5\boldsymbol j\) m/s, and \(\boldsymbol a=-9.8\boldsymbol j\).",
  parts=[r"Find \(\boldsymbol v(t)\) and \(\boldsymbol r(t)\).", r"Find the time of flight and the horizontal range.", r"Find the maximum height.", r"Find the speed at impact, and the angle the path makes with the ground then."],
  chk=[("solve(Rational(245,10)*m-Rational(49,10)*m**2,m)","[0,5]"),("30*5","150"),("Rational(245,10)**2/(2*Rational(98,10))","30.625"),("sqrt(30**2+Rational(245,10)**2)","sqrt(900+Rational(245,10)**2)"),("(atan(Rational(245,10)/30)*180/pi).evalf()","39.2")],
  s=P("a")+A(r"\boldsymbol v&=30\boldsymbol i+(24.5-9.8t)\boldsymbol j,\quad\boxed{\boldsymbol r=30t\,\boldsymbol i+(24.5t-4.9t^2)\boldsymbol j}")+
    P("b")+A(r"24.5t-4.9t^2&=0\Rightarrow\boxed{t=5\text{ s},\ \text{range }150\text{ m}}")+
    P("c")+A(r"24.5-9.8t&=0\Rightarrow t=2.5,\quad y=\boxed{30.625\text{ m}}")+
    P("d")+A(r"\boldsymbol v(5)&=30\boldsymbol i-24.5\boldsymbol j,\ \text{speed}=\sqrt{900+600.25}\approx\boxed{38.7\text{ m/s}}",r"\theta&=\tan^{-1}\tfrac{24.5}{30}\approx\boxed{39.2^\circ}\ \text{below the horizontal}")),
 dict(id="d44q8",sec="13D",kind="ext",tech="CAS",min=15,q=r"A particle moves with \(\boldsymbol r(t)=(t-\sin t)\boldsymbol i+(1-\cos t)\boldsymbol j\), \(0\le t\le2\pi\).",
  parts=[r"Find \(\boldsymbol v(t)\) and show the speed is \(\sqrt{2-2\cos t}\).", r"Find when the particle is momentarily at rest.", r"Find when the speed is greatest, and that speed.", r"Find the distance travelled for \(0\le t\le2\pi\)."],
  chk=[("simplify((1-cos(t))**2+sin(t)**2-(2-2*cos(t)))","0"),("sqrt(2-2*cos(pi))","2"),("integrate(2*sin(t/2),(t,0,2*pi))","8")],
  s=P("a")+A(r"\boldsymbol v&=(1-\cos t)\boldsymbol i+\sin t\,\boldsymbol j",r"|\boldsymbol v|^2&=1-2\cos t+\cos^2t+\sin^2t=2-2\cos t")+
    P("b")+A(r"\cos t&=1\Rightarrow\boxed{t=0,\ 2\pi}")+
    P("c")+A(r"\cos t&=-1\Rightarrow\boxed{t=\pi,\ \text{speed }2}")+
    P("d")+A(r"\sqrt{2-2\cos t}&=2\sin\tfrac t2\ \text{on }[0,2\pi]",r"\int_0^{2\pi}2\sin\tfrac t2\,dt&=\boxed{8}")+CAS("∫(√(2-2cos(t)),t,0,2π)")),
])

# ---------------- Lesson 45: Mixed calculus revision, Chapters 8-13 ----------------
W[45] = dict(
summary=r"""<p>Mixed calculus revision across Chapters 8 to 13. Do it without notes, then mark against the solutions and flag what you got wrong. The first five are technology-free.</p>""",
examples=[],
qs=[
 dict(id="d45q1",sec="8C",kind="worded",tech="TF",q=r"Find \(\dfrac{dy}{dx}\) for \(y=\sin^{-1}\left(\dfrac{x}{2}\right)+\sqrt{4-x^2}\), and simplify.",
  chk=[("simplify(diff(asin(m/2)+sqrt(4-m**2),m)-(1-m)/sqrt(4-m**2))","0")],
  s=A(r"\frac{dy}{dx}&=\frac{1}{\sqrt{4-x^2}}-\frac{x}{\sqrt{4-x^2}}=\boxed{\frac{1-x}{\sqrt{4-x^2}}}")),
 dict(id="d45q2",sec="9G",kind="worded",tech="TF",q=r"Evaluate \(\displaystyle\int_2^3\frac{5}{(x-1)(x+4)}\,dx\).",
  chk=[("integrate(5/((x-1)*(x+4)),(x,2,3))","log(Rational(12,7))"),("apart(5/((x-1)*(x+4)),x)","1/(x-1)-1/(x+4)")],
  s=A(r"\frac{5}{(x-1)(x+4)}&=\frac1{x-1}-\frac1{x+4}",r"\left[\ln\frac{x-1}{x+4}\right]_2^3&=\ln\tfrac27-\ln\tfrac16=\boxed{\ln\tfrac{12}7}")),
 dict(id="d45q3",sec="9D",kind="worded",tech="TF",q=r"Use the substitution \(u=1+\sqrt x\) to evaluate \(\displaystyle\int_0^4\frac{1}{1+\sqrt x}\,dx\).",
  chk=[("integrate(1/(1+sqrt(x)),(x,0,4))","4-2*log(3)")],
  s=A(r"x&=(u-1)^2,\ dx=2(u-1)\,du;\ 0\to1,\ 4\to3",r"\int_1^3\frac{2(u-1)}{u}du&=\left[2u-2\ln u\right]_1^3=\boxed{4-2\ln3}")),
 dict(id="d45q4",sec="11F",kind="worded",tech="TF",q=r"Solve \(\dfrac{dy}{dx}=\dfrac{1+y^2}{x}\), \(x\gt0\), given \(y(1)=0\).",
  chk=[("simplify(diff(tan(log(x)),x)-(1+tan(log(x))**2)/x)","0")],
  s=A(r"\int\frac{dy}{1+y^2}&=\int\frac{dx}{x}\Rightarrow\tan^{-1}y=\ln x+c,\ c=0",r"&\boxed{y=\tan(\ln x)},\ e^{-\pi/2}\lt x\lt e^{\pi/2}")),
 dict(id="d45q5",sec="12E",kind="worded",tech="TF",q=r"A particle has \(a=-\dfrac{v^2}{2}\) and \(v=4\) at \(x=0\). Find \(v\) in terms of \(x\).",
  chk=[("simplify(4*exp(-x/2)*diff(4*exp(-x/2),x)+(4*exp(-x/2))**2/2)","0")],
  s=A(r"v\frac{dv}{dx}&=-\frac{v^2}2\Rightarrow\frac{dv}{dx}=-\frac v2",r"&\boxed{v=4e^{-x/2}}")),
 dict(id="d45q6",sec="10D",kind="ext",tech="CAS",min=20,q=r"A drinking glass is made by rotating the region between \(y=\ln x\) and the \(y\)-axis, \(0\le y\le2\), about the \(y\)-axis (units cm).",
  parts=[r"Show that the volume of liquid to depth \(h\) cm is \(V=\tfrac\pi2\left(e^{2h}-1\right)\).", r"Find the capacity of the glass, correct to one decimal place.", r"Liquid is poured in at 3 cm³/s. Find \(\dfrac{dh}{dt}\) in terms of \(h\), and its value when \(h=1\), correct to three decimal places."],
  chk=[("pi*integrate(exp(2*y),(y,0,h))","pi*(exp(2*h)-1)/2"),("(pi*(exp(4)-1)/2).evalf()","84.2"),("(3/(pi*exp(2))).evalf()","0.129")],
  s=P("a")+A(r"x&=e^y,\quad V=\pi\int_0^he^{2y}dy=\boxed{\tfrac\pi2\left(e^{2h}-1\right)}")+
    P("b")+A(r"h=2:&\ \tfrac\pi2(e^4-1)\approx\boxed{84.2\text{ cm}^3}")+
    P("c")+A(r"\frac{dV}{dh}&=\pi e^{2h},\quad\frac{dh}{dt}=\frac{3}{\pi e^{2h}}",r"h=1:&\ \boxed{0.129\text{ cm/s}}")),
 dict(id="d45q7",sec="11I",kind="worded",tech="CAS",q=r"For \(\dfrac{dy}{dx}=x^2+y\), \(y(0)=1\), use Euler's method with \(h=0.5\) to estimate \(y(1)\). The exact solution is \(y=3e^x-x^2-2x-2\); find the percentage error, correct to one decimal place.",
  chk=[("simplify(diff(3*exp(x)-x**2-2*x-2,x)-(x**2+3*exp(x)-x**2-2*x-2))","0"),("1+Rational(1,2)*1","1.5"),("Rational(3,2)+Rational(1,2)*(Rational(1,4)+Rational(3,2))","2.375"),("((3*E-5-Rational(19,8))/(3*E-5)*100).evalf()","24.7")],
  s=A(r"y_1&=1+0.5(0+1)=1.5",r"y_2&=1.5+0.5(0.25+1.5)=2.375",r"y(1)&=3e-5\approx3.155",r"\text{error}&=\frac{3.155-2.375}{3.155}\times100\approx\boxed{24.7\%}")),
 dict(id="d45q8",sec="13D",kind="worded",tech="TF",q=r"A particle has \(\boldsymbol a=-4\boldsymbol r\), with \(\boldsymbol r(0)=2\boldsymbol i\) and \(\boldsymbol v(0)=4\boldsymbol j\). Verify that \(\boldsymbol r(t)=2\cos2t\,\boldsymbol i+2\sin2t\,\boldsymbol j\) fits, and find the period of the motion.",
  chk=[("simplify(diff(Matrix([2*cos(2*t),2*sin(2*t)]),t,2)+4*Matrix([2*cos(2*t),2*sin(2*t)]))","Matrix([0,0])"),("diff(Matrix([2*cos(2*t),2*sin(2*t)]),t).subs(t,0)","Matrix([0,4])")],
  s=A(r"\ddot{\boldsymbol r}&=-8\cos2t\,\boldsymbol i-8\sin2t\,\boldsymbol j=-4\boldsymbol r",r"\boldsymbol r(0)&=2\boldsymbol i,\ \dot{\boldsymbol r}(0)=4\boldsymbol j\ \checkmark",r"\text{period}&=\tfrac{2\pi}2=\boxed{\pi}")),
])
