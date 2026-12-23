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
  s=A(r"v&=\frac{dx}{dt}",
      r"&=2t-4",
      r"v(0)&=-4\text{ m/s}&&\text{initial velocity}",
      r"2t-4&=0&&\text{at rest}",
      r"t&=2\text{ s}",
      r"a&=\frac{dv}{dt}",
      r"&=2\text{ m/s}^2")+
    P(r"The particle turns around at \(t=2\), so split the distance there.")+
    A(r"x(0)&=3",
      r"x(2)&=-1",
      r"x(5)&=8",
      r"\text{distance}&=|{-1}-3|+|8-(-1)|",
      r"&=4+9",
      r"&=\boxed{13\text{ m}}")),
 dict(id="d39q2",sec="12A",kind="worded",tech="TF",q=r"A particle has velocity \(v=6t-3t^2\) m/s and starts at \(x=2\). Find \(x\) in terms of \(t\), its displacement over \(0\le t\le3\), and its average velocity over that time.",
  chk=[("2+integrate(6*u-3*u**2,(u,0,t))","2+3*t**2-t**3"),("integrate(6*t-3*t**2,(t,0,3))","0")],
  s=A(r"x&=\int(6t-3t^2)\,dt",
      r"&=3t^2-t^3+c",
      r"c&=2&&\text{$x(0)=2$}",
      r"x&=3t^2-t^3+2",
      r"\text{displacement}&=x(3)-x(0)",
      r"&=(27-27+2)-2",
      r"&=0\text{ m}",
      r"\text{average velocity}&=\frac{\text{displacement}}{\text{time}}",
      r"&=\frac03",
      r"&=\boxed{0\text{ m/s}}")+
    P(r"It travels out and back: \(v=0\) at \(t=2\), where \(x=6\), so the distance is \(4+4=8\) m even though the displacement is zero.")),
 dict(id="d39q3",sec="12A",kind="worded",tech="TF",q=r"A particle moves with \(v=\cos\left(\frac{\pi t}{2}\right)\) m/s. Find the distance travelled for \(0\le t\le2\).",
  chk=[("integrate(cos(pi*t/2),(t,0,1))-integrate(cos(pi*t/2),(t,1,2))","4/pi")],
  s=P(r"Find when the particle changes direction.")+
    A(r"\cos\tfrac{\pi t}2&=0",
      r"\tfrac{\pi t}2&=\tfrac\pi2",
      r"t&=1")+
    P(r"\(v\gt0\) for \(0\le t\lt1\) and \(v\lt0\) for \(1\lt t\lt2\).")+
    A(r"\int_0^1\cos\tfrac{\pi t}2\,dt&=\left[\tfrac2\pi\sin\tfrac{\pi t}2\right]_0^1",
      r"&=\tfrac2\pi",
      r"\int_1^2\cos\tfrac{\pi t}2\,dt&=\left[\tfrac2\pi\sin\tfrac{\pi t}2\right]_1^2",
      r"&=-\tfrac2\pi",
      r"\text{distance}&=\tfrac2\pi+\left|-\tfrac2\pi\right|",
      r"&=\boxed{\tfrac4\pi\text{ m}}")),
 dict(id="d39q4",sec="12B",kind="drill",tech="TF",q=r"Use the constant acceleration formulas.",
  parts=[r"A car accelerates from 10 m/s to 30 m/s in 5 s. Find its acceleration and the distance covered.", r"A train at 20 m/s brakes at 2 m/s². Find its stopping distance.", r"A stone is dropped from a 44.1 m cliff. How long until it hits the water?"],
  chk=[("(30-10)/Integer(5)","4"),("(10+30)*Integer(5)/2","100"),("20**2/(2*Integer(2))","100"),("sqrt(2*Rational(441,10)/Rational(98,10))","3")],
  s=P(r"<b>a.</b>")+
    P(r"Here \(u=10\), \(v=30\) and \(t=5\).")+
    A(r"a&=\frac{v-u}t&&\text{from $v=u+at$}",
      r"&=\frac{30-10}5",
      r"&=\boxed{4\text{ m/s}^2}",
      r"s&=\tfrac12(u+v)t",
      r"&=\tfrac12(10+30)(5)",
      r"&=\boxed{100\text{ m}}")+
    P(r"<b>b.</b>")+
    P(r"Here \(u=20\), \(v=0\) and \(a=-2\).")+
    A(r"v^2&=u^2+2as",
      r"0&=400-4s")+
    P(r"\(\boxed{s=100\text{ m}}\)")+
    P(r"<b>c.</b>")+
    P(r"Here \(u=0\), \(a=9.8\) and \(s=44.1\), taking down as positive.")+
    A(r"s&=ut+\tfrac12at^2",
      r"44.1&=4.9t^2",
      r"t^2&=9",
      r"&\boxed{t=3\text{ s}}&&\text{$t\gt0$}")),
 dict(id="d39q5",sec="12B",kind="worded",tech="TF",q=r"A ball is thrown vertically up at 19.6 m/s from the top of a 24.5 m tower. Find when it hits the ground and its speed then.",
  chk=[("solve(Rational(49,10)*m**2-Rational(196,10)*m-Rational(245,10),m)","[-1,5]"),("Abs(Rational(196,10)-Rational(98,10)*5)","29.4")],
  s=P(r"Take up as positive, with the top of the tower as the origin: \(u=19.6\), \(a=-9.8\), and \(s=-24.5\) at the ground.")+
    A(r"s&=ut+\tfrac12at^2",
      r"-24.5&=19.6t-4.9t^2",
      r"t^2-4t-5&=0&&\text{divide by $4.9$}",
      r"(t-5)(t+1)&=0",
      r"t&=5&&\text{$t\gt0$}",
      r"v&=u+at",
      r"&=19.6-9.8(5)",
      r"&=-29.4\text{ m/s}")+
    P(r"\(\boxed{t=5\text{ s, speed }29.4\text{ m/s}}\)")),
 dict(id="d39q6",sec="12B",kind="worded",tech="TF",q=r"Car A passes a point at a constant 20 m/s. At that moment car B starts from rest there, accelerating at 2 m/s². When and where does B catch A?",
  chk=[("solve(m**2-20*m,m)","[0,20]"),("20*20","400")],
  s=A(r"x_A&=20t&&\text{constant velocity}",
      r"x_B&=\tfrac12(2)t^2&&\text{from rest, $a=2$}",
      r"&=t^2")+
    P(r"B catches A when the positions are equal.")+
    A(r"t^2&=20t",
      r"t(t-20)&=0",
      r"t&=20&&\text{$t\gt0$}",
      r"x_A&=20\times20",
      r"&=400")+
    P(r"\(\boxed{t=20\text{ s, }400\text{ m away}}\)")),
 dict(id="d39q7",sec="12C",kind="worded",tech="TF",q=r"A cyclist accelerates uniformly from rest to 8 m/s in 4 s, holds 8 m/s for 10 s, then slows uniformly to rest in 6 s. Sketch the velocity-time graph and find the total distance and the average speed.",
  chk=[("Rational(1,2)*4*8+10*8+Rational(1,2)*6*8","120"),("120/Integer(20)","6")],
  s=P(r"The velocity-time graph is a trapezium: up from \((0,0)\) to \((4,8)\), flat to \((14,8)\), then down to \((20,0)\). The distance is the area under it.")+
    A(r"\text{distance}&=\tfrac12(4)(8)+(10)(8)+\tfrac12(6)(8)",
      r"&=16+80+24",
      r"&=\boxed{120\text{ m}}",
      r"\text{average speed}&=\frac{\text{distance}}{\text{time}}",
      r"&=\frac{120}{20}",
      r"&=\boxed{6\text{ m/s}}")),
 dict(id="d39q8",sec="12C",kind="worded",tech="TF",q=r"A particle's velocity-time graph is a straight line from \((0,6)\) to \((5,-4)\). Find its acceleration, when it's at rest, and the distance travelled in the 5 s.",
  chk=[("(-4-6)/Integer(5)","-2"),("solve(6-2*m,m)","[3]"),("integrate(Abs(6-2*t),(t,0,5))","13")],
  s=A(r"a&=\frac{-4-6}{5-0}&&\text{gradient of the graph}",
      r"&=-2\text{ m/s}^2",
      r"v&=6-2t",
      r"6-2t&=0&&\text{at rest}",
      r"t&=3\text{ s}")+
    P(r"The distance is the total area between the graph and the \(t\)-axis: two triangles.")+
    A(r"\text{distance}&=\tfrac12(3)(6)+\tfrac12(2)(4)",
      r"&=9+4",
      r"&=\boxed{13\text{ m}}")),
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
  s=P(r"The acceleration is given in terms of \(x\), so use \(a=\dfrac{d}{dx}\left(\frac12v^2\right)\).")+
    A(r"\frac{d}{dx}\left(\tfrac12v^2\right)&=2x",
      r"\tfrac12v^2&=x^2+c",
      r"\tfrac12&=0+c&&\text{$v=1$ when $x=0$}",
      r"c&=\tfrac12",
      r"v^2&=2x^2+1",
      r"\text{At }x=2:\ v^2&=9",
      r"&\boxed{v=3\text{ m/s}}&&\text{$v\gt0$}")),
 dict(id="d40q2",sec="12E",kind="worded",tech="TF",q=r"A particle has \(v=x^2+1\). Find \(a\) when \(x=1\).",
  chk=[("((x**2+1)*diff(x**2+1,x)).subs(x,1)","4")],
  s=P(r"The velocity is given in terms of \(x\), so use \(a=v\dfrac{dv}{dx}\).")+
    A(r"\frac{dv}{dx}&=2x",
      r"a&=(x^2+1)(2x)",
      r"\text{At }x=1:\ a&=2\times2",
      r"&\boxed{a=4}")),
 dict(id="d40q3",sec="12D",kind="worded",tech="TF",q=r"A particle starts at \(x=1\) with \(v=\dfrac1x\), \(x\gt0\). Find \(x\) in terms of \(t\).",
  chk=[("simplify(diff(sqrt(2*t+1),t)-1/sqrt(2*t+1))","0")],
  s=A(r"\frac{dx}{dt}&=\frac1x",
      r"\frac{dt}{dx}&=x&&\text{reciprocal}",
      r"t&=\int x\,dx",
      r"&=\tfrac12x^2+c",
      r"0&=\tfrac12+c&&\text{$x=1$ when $t=0$}",
      r"c&=-\tfrac12",
      r"x^2&=2t+1",
      r"&\boxed{x=\sqrt{2t+1}}&&\text{$x\gt0$}")),
 dict(id="d40q4",sec="12D",kind="worded",tech="TF",q=r"A particle moves with \(v=e^{-x}\), starting at the origin. Find \(x\) in terms of \(t\), and \(a\) in terms of \(x\).",
  chk=[("simplify(diff(log(t+1),t)-exp(-log(t+1)))","0"),("simplify(exp(-x)*diff(exp(-x),x))","-exp(-2*x)")],
  s=A(r"\frac{dx}{dt}&=e^{-x}",
      r"\frac{dt}{dx}&=e^x&&\text{reciprocal}",
      r"t&=e^x+c",
      r"0&=1+c&&\text{$x=0$ when $t=0$}",
      r"c&=-1",
      r"e^x&=t+1",
      r"&\boxed{x=\ln(t+1)}")+
    P(r"For the acceleration in terms of \(x\):")+
    A(r"a&=v\frac{dv}{dx}",
      r"&=e^{-x}\times(-e^{-x})",
      r"&=\boxed{-e^{-2x}}")),
 dict(id="d40q5",sec="12D",kind="worded",tech="TF",q=r"A boat cuts its engine at 10 m/s and then slows with \(a=-0.5v\). Find \(v\) in terms of \(t\), and how far it drifts before stopping.",
  chk=[("simplify(diff(10*exp(-t/2),t)+Rational(1,2)*10*exp(-t/2))","0"),("integrate(10*exp(-t/2),(t,0,oo))","20")],
  s=P(r"For \(v\) in terms of \(t\), use \(a=\dfrac{dv}{dt}\).")+
    A(r"\frac{dv}{dt}&=-0.5v",
      r"\frac{dt}{dv}&=-\frac2v",
      r"t&=-2\ln v+c",
      r"c&=2\ln10&&\text{$v=10$ when $t=0$}",
      r"t&=-2\ln\frac v{10}",
      r"&\boxed{v=10e^{-t/2}}")+
    P(r"For the distance, use \(a=v\dfrac{dv}{dx}\).")+
    A(r"v\frac{dv}{dx}&=-0.5v",
      r"\frac{dv}{dx}&=-0.5",
      r"v&=-0.5x+10&&\text{$v=10$ when $x=0$}")+
    P(r"The boat stops as \(v\to0\).")+
    A(r"0&=-0.5x+10",
      r"x&=\boxed{20\text{ m}}")),
 dict(id="d40q6",sec="12D",kind="worded",tech="TF",q=r"A particle has \(a=-(1+v^2)\) and initial velocity \(1\). Find the time it takes to stop.",
  chk=[("integrate(1/(1+v**2),(v,0,1))","pi/4")],
  s=A(r"\frac{dv}{dt}&=-(1+v^2)&&\text{$a=\frac{dv}{dt}$}",
      r"\frac{dt}{dv}&=-\frac1{1+v^2}",
      r"t&=-\int_1^0\frac1{1+v^2}\,dv&&\text{$v$ goes from $1$ to $0$}",
      r"&=\int_0^1\frac1{1+v^2}\,dv",
      r"&=\left[\tan^{-1}v\right]_0^1",
      r"&=\boxed{\tfrac\pi4\text{ s}}")),
 dict(id="d40q7",sec="12D",kind="worded",tech="TF",q=r"For the particle in the previous question, find the distance travelled before it stops.",
  chk=[("integrate(v/(1+v**2),(v,0,1))","log(2)/2")],
  s=A(r"v\frac{dv}{dx}&=-(1+v^2)&&\text{$a=v\frac{dv}{dx}$}",
      r"\frac{dx}{dv}&=-\frac v{1+v^2}",
      r"x&=-\int_1^0\frac v{1+v^2}\,dv&&\text{$v$ goes from $1$ to $0$}",
      r"&=\int_0^1\frac v{1+v^2}\,dv",
      r"&=\left[\tfrac12\ln(1+v^2)\right]_0^1",
      r"&=\boxed{\tfrac12\ln2\text{ m}}")),
 dict(id="d40q8",sec="12E",kind="worded",tech="TF",q=r"A particle oscillates with \(a=-9x\), passing the origin at 6 m/s. Find the amplitude and the speed when \(x=1\).",
  chk=[("solve(36-9*m**2,m)","[-2,2]"),("sqrt(36-9*Integer(1))","3*sqrt(3)")],
  s=A(r"\frac{d}{dx}\left(\tfrac12v^2\right)&=-9x&&\text{$a$ in terms of $x$}",
      r"\tfrac12v^2&=-\tfrac92x^2+c",
      r"18&=0+c&&\text{$v=6$ when $x=0$}",
      r"c&=18",
      r"v^2&=36-9x^2")+
    P(r"The amplitude is the distance from the centre to where \(v=0\).")+
    A(r"36-9x^2&=0",
      r"x&=\pm2")+
    P(r"\(\boxed{\text{amplitude }2\text{ m}}\)")+
    A(r"\text{At }x=1:\ v^2&=27",
      r"&\boxed{v=3\sqrt3\text{ m/s}}&&\text{speed}")),
])

# ---------------- Lesson 41: Chapter 12 review ----------------
W[41] = dict(
summary=r"""<p>Checklist: \(x,v,a\) by differentiating and integrating; distance versus displacement; constant acceleration formulas; velocity-time graphs; \(a=v\frac{dv}{dx}=\frac{d}{dx}(\frac12v^2)\); motion with \(v=f(x)\) and \(a=f(v)\).</p>""",
examples=[],
qs=[
 dict(id="d41q1",sec="12A",kind="mc",tech="TF",q=r"A particle has \(x=t^3-3t\). Its acceleration when it's at rest (\(t\gt0\)) is",
  opts=[r"\(0\)",r"\(3\)",r"\(6\)",r"\(-6\)",r"\(-2\)"],chk=[("diff(t**3-3*t,t,2).subs(t,1)","6")],
  s=A(r"v&=3t^2-3",
      r"3t^2-3&=0&&\text{at rest}",
      r"t&=1&&\text{$t\gt0$}",
      r"a&=6t",
      r"a(1)&=6")+
    P(r"\(\boxed{\text{C}}\)")),
 dict(id="d41q2",sec="12B",kind="mc",tech="TF",q=r"A car slows uniformly from 25 m/s to rest over 50 m. Its acceleration is",
  opts=[r"\(-12.5\) m/s²",r"\(-6.25\) m/s²",r"\(-2.5\) m/s²",r"\(-0.5\) m/s²",r"\(-25\) m/s²"],chk=[("-25**2/(2*Integer(50))","-6.25")],
  s=P(r"Here \(u=25\), \(v=0\) and \(s=50\).")+
    A(r"v^2&=u^2+2as",
      r"0&=625+100a",
      r"a&=-6.25")+
    P(r"\(\boxed{\text{B}}\)")),
 dict(id="d41q3",sec="12C",kind="mc",tech="TF",q=r"A velocity-time graph is a triangle with base 0 to 6 s and peak 4 m/s at \(t=2\). The distance travelled is",
  opts=[r"\(8\) m",r"\(12\) m",r"\(16\) m",r"\(24\) m",r"\(6\) m"],chk=[("Rational(1,2)*6*4","12")],
  s=P(r"The distance is the area under the velocity-time graph.")+
    A(r"\text{distance}&=\tfrac12\times6\times4",
      r"&=12\text{ m}")+
    P(r"\(\boxed{\text{B}}\)")),
 dict(id="d41q4",sec="12E",kind="mc",tech="TF",q=r"If \(v^2=16-x^2\), the acceleration is",
  opts=[r"\(-x\)",r"\(-2x\)",r"\(x\)",r"\(-\frac x2\)",r"\(16-2x\)"],chk=[("diff((16-x**2)/2,x)","-x")],
  s=A(r"a&=\frac{d}{dx}\left(\tfrac12v^2\right)",
      r"&=\frac{d}{dx}\left(8-\tfrac12x^2\right)",
      r"&=-x")+
    P(r"\(\boxed{\text{A}}\)")),
 dict(id="d41q5",sec="12D",kind="mc",tech="TF",q=r"A particle has \(v=2x\) and starts at \(x=3\). At time \(t\), \(x\) is",
  opts=[r"\(3e^{2t}\)",r"\(3+2t\)",r"\(e^{2t}+2\)",r"\(3e^{t/2}\)",r"\(2e^{3t}\)"],chk=[("simplify(diff(3*exp(2*t),t)-2*3*exp(2*t))","0")],
  s=A(r"\frac{dx}{dt}&=2x",
      r"\frac{dt}{dx}&=\frac1{2x}",
      r"t&=\tfrac12\ln x+c&&\text{$x\gt0$}",
      r"x&=Ae^{2t}",
      r"A&=3&&\text{$x=3$ when $t=0$}",
      r"x&=3e^{2t}")+
    P(r"\(\boxed{\text{A}}\)")),
 dict(id="d41q6",sec="12A",kind="mc",tech="TF",q=r"A particle has \(v=t^2-4\) for \(0\le t\le3\). The distance it travels is",
  opts=[r"\(3\)",r"\(\frac{16}3\)",r"\(\frac{23}3\)",r"\(7\)",r"\(\frac{25}{3}\)"],chk=[("integrate(4-t**2,(t,0,2))+integrate(t**2-4,(t,2,3))","Rational(23,3)")],
  s=A(r"t^2-4&=0&&\text{change of direction}",
      r"t&=2")+
    P(r"\(v\lt0\) for \(0\le t\lt2\) and \(v\gt0\) for \(2\lt t\le3\).")+
    A(r"\int_0^2(4-t^2)\,dt&=\left[4t-\tfrac{t^3}3\right]_0^2",
      r"&=\tfrac{16}3",
      r"\int_2^3(t^2-4)\,dt&=\left[\tfrac{t^3}3-4t\right]_2^3",
      r"&=\tfrac73",
      r"\text{distance}&=\tfrac{16}3+\tfrac73",
      r"&=\tfrac{23}3")+
    P(r"\(\boxed{\text{C}}\)")),
 dict(id="d41q7",sec="12B",kind="ext",tech="TF",min=15,q=r"A ball is thrown vertically upwards from ground level at 24.5 m/s. Take \(g=9.8\) m/s².",
  parts=[r"Find its maximum height.", r"Find when it lands.", r"A second ball is dropped from rest from a height of 49 m at the same moment. When are the two balls at the same height, and what is that height?"],
  chk=[("Rational(245,10)**2/(2*Rational(98,10))","30.625"),("solve(Rational(245,10)*m-Rational(49,10)*m**2,m)","[0,5]"),("Integer(49)/Rational(245,10)","2"),("Rational(245,10)*2-Rational(49,10)*4","29.4")],
  s=P(r"Take up as positive, with the ground as the origin.")+
    P(r"<b>a.</b>")+
    P(r"At the maximum height, \(v=0\).")+
    A(r"v^2&=u^2+2as",
      r"0&=24.5^2-2(9.8)h",
      r"19.6h&=600.25")+
    P(r"\(\boxed{h=30.625\text{ m}}\)")+
    P(r"<b>b.</b>")+
    A(r"24.5t-4.9t^2&=0&&\text{back at ground level}",
      r"4.9t(5-t)&=0",
      r"&\boxed{t=5\text{ s}}&&\text{$t\gt0$}")+
    P(r"<b>c.</b>")+
    A(r"x_1&=24.5t-4.9t^2&&\text{first ball}",
      r"x_2&=49-4.9t^2&&\text{second ball}",
      r"24.5t-4.9t^2&=49-4.9t^2&&\text{equal heights}",
      r"24.5t&=49",
      r"t&=2\text{ s}",
      r"\text{height}&=49-4.9(2)^2",
      r"&=\boxed{29.4\text{ m}}")),
 dict(id="d41q8",sec="12D",kind="ext",tech="CAS",min=20,q=r"A sky-diver's velocity \(v\) m/s (down positive) after leaving a plane at rest satisfies \(\dfrac{dv}{dt}=9.8-0.2v\).",
  parts=[r"Find the terminal velocity.", r"Find \(v\) in terms of \(t\).", r"Find the time to reach 40 m/s, correct to two decimal places.", r"Find the distance fallen in the first 10 s, correct to one decimal place."],
  chk=[("solve(Rational(98,10)-Rational(2,10)*m,m)","[49]"),("simplify(diff(49*(1-exp(-t/5)),t)-(Rational(98,10)-Rational(2,10)*49*(1-exp(-t/5))))","0"),("(5*log(Rational(49,9))).evalf()","8.47"),("integrate(49*(1-exp(-t/5)),(t,0,10)).evalf()","278.2")],
  s=P(r"<b>a.</b>")+
    P(r"At terminal velocity the acceleration is zero.")+
    A(r"9.8-0.2v&=0")+
    P(r"\(\boxed{v=49\text{ m/s}}\)")+
    P(r"<b>b.</b>")+
    A(r"\frac{dt}{dv}&=\frac1{9.8-0.2v}",
      r"t&=-5\ln(9.8-0.2v)+c&&\text{$v\lt49$}",
      r"c&=5\ln9.8&&\text{$v=0$ when $t=0$}",
      r"t&=-5\ln\frac{9.8-0.2v}{9.8}",
      r"e^{-t/5}&=1-\frac v{49}",
      r"&\boxed{v=49\left(1-e^{-t/5}\right)}")+
    P(r"<b>c.</b>")+
    A(r"49\left(1-e^{-t/5}\right)&=40",
      r"e^{-t/5}&=\tfrac9{49}",
      r"t&=5\ln\tfrac{49}9",
      r"&\approx\boxed{8.47\text{ s}}")+
    P(r"<b>d.</b>")+
    A(r"x&=\int_0^{10}49\left(1-e^{-t/5}\right)dt",
      r"&=49\left[t+5e^{-t/5}\right]_0^{10}",
      r"&=490-245(1-e^{-2})",
      r"&\approx\boxed{278.2\text{ m}}")+
    CAS("deSolve(v'=9.8-0.2v and v(0)=0,t,v) then ∫(v,t,0,10)")),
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
  s=A(r"x&=t+1",
      r"t&=x-1&&\text{make $t$ the subject}",
      r"y&=t^2",
      r"&=(x-1)^2")+
    P(r"Since \(t\ge0\), \(x\ge1\) and \(y\ge0\).")+
    P(r"So \(y=(x-1)^2\) with \(\boxed{x\ge1,\ y\ge0}\): the domain is \([1,\infty)\) and the range is \([0,\infty)\).")),
 dict(id="d42q2",sec="13A",kind="worded",tech="TF",q=r"Find the Cartesian equation of \(\boldsymbol r(t)=\sec t\,\boldsymbol i+\tan t\,\boldsymbol j\), \(0\le t\lt\frac\pi2\), and describe the path.",
  chk=[("simplify(1/cos(t)**2-tan(t)**2)","1")],
  s=A(r"x&=\sec t",
      r"y&=\tan t",
      r"\sec^2t-\tan^2t&=1&&\text{identity}",
      r"&\boxed{x^2-y^2=1},\ x\ge1,\ y\ge0")+
    P(r"For \(0\le t\lt\frac\pi2\), \(\sec t\ge1\) and \(\tan t\ge0\). The path is the part of the right branch of the hyperbola in the first quadrant, starting at \((1,0)\).")),
 dict(id="d42q3",sec="13B",kind="worded",tech="TF",q=r"Two particles have \(\boldsymbol r_1=(2t-1)\boldsymbol i+(t+1)\boldsymbol j\) and \(\boldsymbol r_2=(t+1)\boldsymbol i+(4-t)\boldsymbol j\), \(t\ge0\). Do they collide? Do their paths cross?",
  chk=[("solve(2*m-1-(m+1),m)","[2]"),("[ (m+1)-(4-m) for m in [Integer(2)]]","[1]"),("solve([2*p-1-(q+1),p+1-(4-q)],[p,q],dict=True)","[{p: Rational(5,3), q: Rational(4,3)}]")],
  s=P(r"For a collision, both components must be equal at the same time.")+
    A(r"2t-1&=t+1&&\text{$\boldsymbol i$}",
      r"t&=2",
      r"t+1&=3&&\text{$\boldsymbol j$ for the first particle}",
      r"4-t&=2&&\text{$\boldsymbol j$ for the second particle}")+
    P(r"\(3\ne2\), so they don't collide.")+
    P(r"For the paths, use different times \(p\) and \(q\).")+
    A(r"2p-1&=q+1&&\text{$\boldsymbol i$}",
      r"p+1&=4-q&&\text{$\boldsymbol j$}",
      r"q&=2p-2&&\text{from the first equation}",
      r"p+1&=6-2p",
      r"p&=\tfrac53",
      r"q&=\tfrac43")+
    P(r"Both times are allowed, and the point is \(\left(2\times\frac53-1,\ \frac53+1\right)=\left(\frac73,\frac83\right)\).")+
    P(r"\(\boxed{\text{Paths cross at }\left(\tfrac73,\tfrac83\right)\text{ at different times; no collision.}}\)")),
 dict(id="d42q4",sec="13C",kind="drill",tech="TF",q=r"Differentiate or integrate as shown.",
  parts=[r"\(\dfrac{d}{dt}\left(e^{2t}\boldsymbol i-\cos t\,\boldsymbol j+t^3\boldsymbol k\right)\)", r"\(\displaystyle\int\left(6t\,\boldsymbol i+\frac{1}{t+1}\boldsymbol j\right)dt\), \(t\gt-1\)", r"\(\dfrac{d}{dt}\left(\tan^{-1}t\,\boldsymbol i+\sqrt t\,\boldsymbol j\right)\)"],
  chk=[("diff(Matrix([exp(2*t),-cos(t),t**3]),t)","Matrix([2*exp(2*t),sin(t),3*t**2])"),("diff(Matrix([3*t**2,log(t+1)]),t)","Matrix([6*t,1/(t+1)])"),("diff(Matrix([atan(t),sqrt(t)]),t)","Matrix([1/(1+t**2),1/(2*sqrt(t))])")],
  s=P(r"Differentiate or integrate each component separately.")+
    P(r"<b>a.</b>")+
    A(r"\frac d{dt}e^{2t}&=2e^{2t}",
      r"\frac d{dt}(-\cos t)&=\sin t",
      r"\frac d{dt}t^3&=3t^2")+
    P(r"\(\boxed{2e^{2t}\boldsymbol i+\sin t\,\boldsymbol j+3t^2\boldsymbol k}\)")+
    P(r"<b>b.</b>")+
    A(r"\int6t\,dt&=3t^2+c_1",
      r"\int\frac1{t+1}\,dt&=\ln(t+1)+c_2&&\text{$t\gt-1$}")+
    P(r"\(\boxed{3t^2\boldsymbol i+\ln(t+1)\boldsymbol j+\boldsymbol c}\)")+
    P(r"The constant \(\boldsymbol c\) is a vector.")+
    P(r"<b>c.</b>")+
    A(r"\frac d{dt}\tan^{-1}t&=\frac1{1+t^2}",
      r"\frac d{dt}t^{\frac12}&=\frac1{2\sqrt t}")+
    P(r"\(\boxed{\frac{1}{1+t^2}\boldsymbol i+\frac{1}{2\sqrt t}\boldsymbol j}\)")),
 dict(id="d42q5",sec="13D",kind="worded",tech="TF",q=r"A particle has \(\boldsymbol r(t)=t^2\boldsymbol i+(t^3-3t)\boldsymbol j\). Find its velocity and acceleration, its speed at \(t=1\), and the times when it's moving parallel to \(\boldsymbol i\).",
  chk=[("diff(Matrix([t**2,t**3-3*t]),t).subs(t,1)","Matrix([2,0])"),("solve(3*m**2-3,m)","[-1,1]")],
  s=A(r"\boldsymbol v&=\dot{\boldsymbol r}",
      r"&=2t\,\boldsymbol i+(3t^2-3)\boldsymbol j",
      r"\boldsymbol a&=\dot{\boldsymbol v}",
      r"&=2\boldsymbol i+6t\,\boldsymbol j",
      r"\boldsymbol v(1)&=2\boldsymbol i",
      r"|\boldsymbol v(1)|&=2&&\text{speed at $t=1$}")+
    P(r"The particle moves parallel to \(\boldsymbol i\) when the \(\boldsymbol j\) component of \(\boldsymbol v\) is zero and the \(\boldsymbol i\) component isn't.")+
    A(r"3t^2-3&=0",
      r"&\boxed{t=\pm1}")+
    P(r"At both times \(2t\ne0\), so both count.")),
 dict(id="d42q6",sec="13D",kind="worded",tech="TF",q=r"A particle moves with \(\boldsymbol r(t)=3\cos2t\,\boldsymbol i+3\sin2t\,\boldsymbol j\). Show the speed is constant, and that the acceleration always points towards the origin.",
  chk=[("simplify(diff(Matrix([3*cos(2*t),3*sin(2*t)]),t).norm())","6"),("simplify(diff(Matrix([3*cos(2*t),3*sin(2*t)]),t,2)+4*Matrix([3*cos(2*t),3*sin(2*t)]))","Matrix([0,0])")],
  s=A(r"\boldsymbol v&=-6\sin2t\,\boldsymbol i+6\cos2t\,\boldsymbol j&&\text{differentiate}",
      r"|\boldsymbol v|&=\sqrt{36\sin^22t+36\cos^22t}",
      r"&=\sqrt{36}",
      r"&=6")+
    P(r"The speed doesn't depend on \(t\), so it's constant, as required.")+
    A(r"\boldsymbol a&=-12\cos2t\,\boldsymbol i-12\sin2t\,\boldsymbol j&&\text{differentiate again}",
      r"&=-4(3\cos2t\,\boldsymbol i+3\sin2t\,\boldsymbol j)",
      r"&=-4\boldsymbol r")+
    P(r"\(\boldsymbol a\) is a negative multiple of \(\boldsymbol r\), so it points from the particle back to \(O\), as required.")),
 dict(id="d42q7",sec="13D",kind="worded",tech="TF",q=r"A projectile has \(\boldsymbol a=-9.8\boldsymbol j\) and is fired from the origin with \(\boldsymbol v(0)=20\boldsymbol i+19.6\boldsymbol j\) m/s. Find \(\boldsymbol r(t)\), the time of flight, and the range.",
  chk=[("solve(Rational(196,10)*m-Rational(49,10)*m**2,m)","[0,4]"),("20*4","80")],
  s=A(r"\boldsymbol v&=\int-9.8\boldsymbol j\,dt",
      r"&=-9.8t\,\boldsymbol j+\boldsymbol c",
      r"\boldsymbol c&=20\boldsymbol i+19.6\boldsymbol j&&\text{$\boldsymbol v(0)$}",
      r"\boldsymbol v&=20\boldsymbol i+(19.6-9.8t)\boldsymbol j",
      r"\boldsymbol r&=20t\,\boldsymbol i+(19.6t-4.9t^2)\boldsymbol j&&\text{$\boldsymbol r(0)=\boldsymbol 0$}")+
    P(r"It lands when the \(\boldsymbol j\) component of \(\boldsymbol r\) is zero.")+
    A(r"19.6t-4.9t^2&=0",
      r"4.9t(4-t)&=0",
      r"t&=4&&\text{$t\gt0$}",
      r"\text{range}&=20\times4",
      r"&=80")+
    P(r"\(\boxed{t=4\text{ s},\ \text{range }80\text{ m}}\)")),
 dict(id="d42q8",sec="13D",kind="worded",tech="CAS",q=r"Find the distance travelled along the path \(\boldsymbol r(t)=t\,\boldsymbol i+t^2\boldsymbol j\) from \(t=0\) to \(t=1\), correct to three decimal places.",
  chk=[("Integral(sqrt(1+4*t**2),(t,0,1)).evalf()","1.479")],
  s=A(r"\boldsymbol v&=\boldsymbol i+2t\,\boldsymbol j",
      r"|\boldsymbol v|&=\sqrt{1+4t^2}",
      r"\text{distance}&=\int_0^1|\boldsymbol v|\,dt",
      r"&=\int_0^1\sqrt{1+4t^2}\,dt",
      r"&\approx\boxed{1.479}&&\text{CAS}")+
    CAS("∫(√(1+4t^2),t,0,1)")),
])

# ---------------- Lesson 43: Redo flagged + mixed set, DEs, kinematics, vector calculus ----------------
W[43] = dict(
summary=r"""<p>Start with the flagged questions listed above: re-attempt each before you look at the solution. Then do the new mixed set below.</p>""",
examples=[],
qs=[
 dict(id="d43q1",sec="11F",kind="worded",tech="TF",q=r"Solve \(\dfrac{dy}{dx}=\dfrac{y}{x}\), \(x\gt0\), given \(y(1)=3\).",
  chk=[("simplify(diff(3*x,x)-3*x/x)","0")],
  s=A(r"\int\frac1y\,dy&=\int\frac1x\,dx&&\text{separate the variables}",
      r"\ln|y|&=\ln x+c",
      r"y&=Ax",
      r"3&=A&&\text{$y(1)=3$}",
      r"&\boxed{y=3x}")),
 dict(id="d43q2",sec="12A",kind="worded",tech="TF",q=r"A particle has \(a=6t\) m/s², \(v(0)=-3\) and \(x(0)=0\). Find when it returns to the origin.",
  chk=[("solve(m**3-3*m,m)","[-sqrt(3),0,sqrt(3)]")],
  s=A(r"v&=\int6t\,dt",
      r"&=3t^2+c",
      r"c&=-3&&\text{$v(0)=-3$}",
      r"x&=\int(3t^2-3)\,dt",
      r"&=t^3-3t&&\text{$x(0)=0$}",
      r"t^3-3t&=0&&\text{at the origin}",
      r"t(t^2-3)&=0",
      r"&\boxed{t=\sqrt3\text{ s}}&&\text{$t\gt0$}")),
 dict(id="d43q3",sec="12E",kind="worded",tech="TF",q=r"A particle has \(a=\dfrac{1}{x^2}\), \(x\gt0\), and is at rest at \(x=1\). Find \(v\) in terms of \(x\) (take \(v\ge0\)) and its limiting speed as \(x\to\infty\).",
  chk=[("simplify(diff((2-2/x)/2,x)-1/x**2)","0"),("limit(sqrt(2-2/x),x,oo)","sqrt(2)")],
  s=A(r"\frac{d}{dx}\left(\tfrac12v^2\right)&=x^{-2}&&\text{$a$ in terms of $x$}",
      r"\tfrac12v^2&=-\frac1x+c",
      r"0&=-1+c&&\text{$v=0$ when $x=1$}",
      r"c&=1",
      r"v^2&=2-\frac2x",
      r"v&=\sqrt{2-\tfrac2x}&&\text{$v\ge0$}")+
    P(r"As \(x\to\infty\), \(\frac2x\to0\).")+
    A(r"&\boxed{v\to\sqrt2}")),
 dict(id="d43q4",sec="13D",kind="worded",tech="TF",q=r"A particle has \(\boldsymbol v(t)=\cos t\,\boldsymbol i-2\sin t\,\boldsymbol j\) and \(\boldsymbol r(0)=\boldsymbol j\). Find \(\boldsymbol r(t)\) and the Cartesian equation of its path.",
  chk=[("diff(Matrix([sin(t),2*cos(t)-1]),t)","Matrix([cos(t),-2*sin(t)])"),("simplify(sin(t)**2+((2*cos(t)-1)+1)**2/4)","1")],
  s=A(r"\boldsymbol r&=\int(\cos t\,\boldsymbol i-2\sin t\,\boldsymbol j)\,dt",
      r"&=\sin t\,\boldsymbol i+2\cos t\,\boldsymbol j+\boldsymbol c",
      r"\boldsymbol j&=2\boldsymbol j+\boldsymbol c&&\text{$\boldsymbol r(0)=\boldsymbol j$}",
      r"\boldsymbol c&=-\boldsymbol j")+
    P(r"\(\boxed{\boldsymbol r=\sin t\,\boldsymbol i+(2\cos t-1)\boldsymbol j}\)")+
    P(r"For the path:")+
    A(r"\sin t&=x",
      r"\cos t&=\frac{y+1}2",
      r"\sin^2t+\cos^2t&=1&&\text{identity}",
      r"&\boxed{x^2+\frac{(y+1)^2}4=1}")),
 dict(id="d43q5",sec="10D",kind="worded",tech="TF",q=r"The region under \(y=\sin x\), \(0\le x\le\pi\), is rotated about the \(x\)-axis. Find the volume.",
  chk=[("pi*integrate(sin(x)**2,(x,0,pi))","pi**2/2")],
  s=A(r"V&=\pi\int_0^\pi\sin^2x\,dx&&\text{$V=\pi\int y^2\,dx$}",
      r"&=\frac\pi2\int_0^\pi(1-\cos2x)\,dx&&\text{double angle}",
      r"&=\frac\pi2\left[x-\tfrac12\sin2x\right]_0^\pi",
      r"&=\frac\pi2\times\pi",
      r"&=\boxed{\tfrac{\pi^2}2}")),
])

# ---------------- Lesson 44: Chapter 13 review ----------------
W[44] = dict(
summary=r"""<p>Checklist: Cartesian equations from vector functions (with domain and range); differentiating and integrating vectors; velocity, acceleration and speed; collisions versus crossing paths; projectiles; distance along a path. Questions marked CAS expect a calculator.</p>""",
examples=[],
qs=[
 dict(id="d44q1",sec="13A",kind="mc",tech="TF",q=r"The path of \(\boldsymbol r(t)=2\sin t\,\boldsymbol i+2\cos t\,\boldsymbol j\) is",
  opts=[r"a circle of radius 2",r"a circle of radius 4",r"an ellipse",r"a straight line",r"a parabola"],chk=[("simplify((2*sin(t))**2+(2*cos(t))**2)","4")],
  s=A(r"x^2+y^2&=4\sin^2t+4\cos^2t",
      r"&=4")+
    P(r"This is a circle with centre \(O\) and radius \(2\).")+
    P(r"\(\boxed{\text{A}}\)")),
 dict(id="d44q2",sec="13A",kind="mc",tech="TF",q=r"The Cartesian equation of \(\boldsymbol r(t)=e^t\boldsymbol i+e^{2t}\boldsymbol j\) is",
  opts=[r"\(y=x^2,\ x\gt0\)",r"\(y=x^2,\ x\in\mathbb R\)",r"\(y=2x\)",r"\(y=\sqrt x\)",r"\(y=e^{x^2}\)"],chk=[("exp(t)**2","exp(2*t)")],
  s=A(r"y&=e^{2t}",
      r"&=(e^t)^2",
      r"&=x^2")+
    P(r"Since \(x=e^t\), \(x\gt0\).")+
    P(r"\(\boxed{\text{A}}\)")),
 dict(id="d44q3",sec="13D",kind="mc",tech="TF",q=r"If \(\boldsymbol r(t)=t^2\boldsymbol i+4t\,\boldsymbol j\), the speed at \(t=2\) is",
  opts=[r"\(4\)",r"\(4\sqrt2\)",r"\(8\)",r"\(2\sqrt5\)",r"\(\sqrt{80}\)"],chk=[("Matrix([4,4]).norm()","4*sqrt(2)")],
  s=A(r"\boldsymbol v&=2t\,\boldsymbol i+4\boldsymbol j",
      r"\boldsymbol v(2)&=4\boldsymbol i+4\boldsymbol j",
      r"|\boldsymbol v(2)|&=\sqrt{16+16}",
      r"&=4\sqrt2")+
    P(r"\(\boxed{\text{B}}\)")),
 dict(id="d44q4",sec="13D",kind="mc",tech="TF",q=r"For \(\boldsymbol r(t)=\cos t\,\boldsymbol i+\sin t\,\boldsymbol j+t\boldsymbol k\), the acceleration is",
  opts=[r"\(-\cos t\,\boldsymbol i-\sin t\,\boldsymbol j\)",r"\(-\sin t\,\boldsymbol i+\cos t\,\boldsymbol j+\boldsymbol k\)",r"\(\cos t\,\boldsymbol i+\sin t\,\boldsymbol j\)",r"\(\boldsymbol k\)",r"\(\boldsymbol 0\)"],chk=[("diff(Matrix([cos(t),sin(t),t]),t,2)","Matrix([-cos(t),-sin(t),0])")],
  s=A(r"\boldsymbol v&=-\sin t\,\boldsymbol i+\cos t\,\boldsymbol j+\boldsymbol k",
      r"\boldsymbol a&=-\cos t\,\boldsymbol i-\sin t\,\boldsymbol j")+
    P(r"\(\boxed{\text{A}}\)")),
 dict(id="d44q5",sec="13C",kind="mc",tech="TF",q=r"If \(\dot{\boldsymbol r}=2t\,\boldsymbol i+\boldsymbol j\) and \(\boldsymbol r(0)=\boldsymbol i\), then \(\boldsymbol r(1)\) is",
  opts=[r"\(\boldsymbol i+\boldsymbol j\)",r"\(2\boldsymbol i+\boldsymbol j\)",r"\(2\boldsymbol i\)",r"\(3\boldsymbol i+\boldsymbol j\)",r"\(2\boldsymbol i+2\boldsymbol j\)"],chk=[("Matrix([1+1,1])","Matrix([2,1])")],
  s=A(r"\boldsymbol r&=t^2\,\boldsymbol i+t\,\boldsymbol j+\boldsymbol c&&\text{integrate}",
      r"\boldsymbol c&=\boldsymbol i&&\text{$\boldsymbol r(0)=\boldsymbol i$}",
      r"\boldsymbol r&=(t^2+1)\boldsymbol i+t\,\boldsymbol j",
      r"\boldsymbol r(1)&=2\boldsymbol i+\boldsymbol j")+
    P(r"\(\boxed{\text{B}}\)")),
 dict(id="d44q6",sec="13B",kind="mc",tech="TF",q=r"Particles at \(\boldsymbol r_1=t\boldsymbol i+(2t-1)\boldsymbol j\) and \(\boldsymbol r_2=(3-t)\boldsymbol i+(t+1)\boldsymbol j\). They",
  opts=[r"collide at \(t=1\)",r"collide at \(t=1.5\)",r"collide at \(t=2\)",r"have crossing paths but don't collide",r"have paths that don't cross"],chk=[("solve(m-(3-m),m)","[Rational(3,2)]"),("2*Rational(3,2)-1-(Rational(3,2)+1)","-0.5")],
  s=P(r"Check for a collision first.")+
    A(r"t&=3-t&&\text{$\boldsymbol i$}",
      r"t&=1.5",
      r"2t-1&=2&&\text{$\boldsymbol j$ for the first particle}",
      r"t+1&=2.5&&\text{$\boldsymbol j$ for the second particle}")+
    P(r"\(2\ne2.5\), so they don't collide. Now find the paths.")+
    A(r"y&=2x-1&&\text{first: $x=t$}",
      r"y&=(3-x)+1&&\text{second: $t=3-x$}",
      r"2x-1&=4-x",
      r"x&=\tfrac53",
      r"y&=\tfrac73")+
    P(r"The first particle is there at \(t=\frac53\) and the second at \(t=\frac43\), so the paths cross.")+
    P(r"\(\boxed{\text{D}}\)")),
 dict(id="d44q7",sec="13D",kind="ext",tech="TF",min=20,q=r"A golf ball is hit from the origin with \(\boldsymbol v(0)=30\boldsymbol i+24.5\boldsymbol j\) m/s, and \(\boldsymbol a=-9.8\boldsymbol j\).",
  parts=[r"Find \(\boldsymbol v(t)\) and \(\boldsymbol r(t)\).", r"Find the time of flight and the horizontal range.", r"Find the maximum height.", r"Find the speed at impact, and the angle the path makes with the ground then."],
  chk=[("solve(Rational(245,10)*m-Rational(49,10)*m**2,m)","[0,5]"),("30*5","150"),("Rational(245,10)**2/(2*Rational(98,10))","30.625"),("sqrt(30**2+Rational(245,10)**2)","sqrt(900+Rational(245,10)**2)"),("(atan(Rational(245,10)/30)*180/pi).evalf()","39.2")],
  s=P(r"<b>a.</b>")+
    A(r"\boldsymbol v&=\int-9.8\boldsymbol j\,dt",
      r"&=-9.8t\,\boldsymbol j+30\boldsymbol i+24.5\boldsymbol j&&\text{$\boldsymbol v(0)$ is the constant}",
      r"&=30\boldsymbol i+(24.5-9.8t)\boldsymbol j")+
    P(r"\(\boxed{\boldsymbol r=30t\,\boldsymbol i+(24.5t-4.9t^2)\boldsymbol j}\)")+
    P(r"<b>b.</b>")+
    P(r"The ball lands when its height is zero.")+
    A(r"24.5t-4.9t^2&=0",
      r"4.9t(5-t)&=0",
      r"t&=5&&\text{$t\gt0$}",
      r"\text{range}&=30\times5",
      r"&=150")+
    P(r"\(\boxed{t=5\text{ s},\ \text{range }150\text{ m}}\)")+
    P(r"<b>c.</b>")+
    P(r"At the maximum height the vertical velocity is zero.")+
    A(r"24.5-9.8t&=0",
      r"t&=2.5",
      r"y&=24.5(2.5)-4.9(2.5)^2",
      r"&=\boxed{30.625\text{ m}}")+
    P(r"<b>d.</b>")+
    A(r"\boldsymbol v(5)&=30\boldsymbol i-24.5\boldsymbol j",
      r"|\boldsymbol v(5)|&=\sqrt{900+600.25}",
      r"&\approx\boxed{38.7\text{ m/s}}",
      r"\tan\theta&=\frac{24.5}{30}",
      r"\theta&\approx\boxed{39.2^\circ}")+
    P(r"The angle is below the horizontal, because the ball is falling.")),
 dict(id="d44q8",sec="13D",kind="ext",tech="CAS",min=15,q=r"A particle moves with \(\boldsymbol r(t)=(t-\sin t)\boldsymbol i+(1-\cos t)\boldsymbol j\), \(0\le t\le2\pi\).",
  parts=[r"Find \(\boldsymbol v(t)\) and show the speed is \(\sqrt{2-2\cos t}\).", r"Find when the particle is momentarily at rest.", r"Find when the speed is greatest, and that speed.", r"Find the distance travelled for \(0\le t\le2\pi\)."],
  chk=[("simplify((1-cos(t))**2+sin(t)**2-(2-2*cos(t)))","0"),("sqrt(2-2*cos(pi))","2"),("integrate(2*sin(t/2),(t,0,2*pi))","8")],
  s=P(r"<b>a.</b>")+
    A(r"\boldsymbol v&=(1-\cos t)\boldsymbol i+\sin t\,\boldsymbol j&&\text{differentiate}",
      r"|\boldsymbol v|^2&=(1-\cos t)^2+\sin^2t",
      r"&=1-2\cos t+\cos^2t+\sin^2t",
      r"&=2-2\cos t",
      r"|\boldsymbol v|&=\sqrt{2-2\cos t}")+
    P(r"as required.")+
    P(r"<b>b.</b>")+
    A(r"2-2\cos t&=0&&\text{speed is zero}",
      r"\cos t&=1",
      r"&\boxed{t=0,\ 2\pi}")+
    P(r"<b>c.</b>")+
    P(r"The speed is greatest when \(\cos t\) is least.")+
    A(r"\cos t&=-1",
      r"t&=\pi",
      r"|\boldsymbol v|&=\sqrt{2+2}",
      r"&=2")+
    P(r"\(\boxed{t=\pi,\ \text{speed }2}\)")+
    P(r"<b>d.</b>")+
    A(r"1-\cos t&=2\sin^2\tfrac t2&&\text{double angle}",
      r"|\boldsymbol v|&=\sqrt{4\sin^2\tfrac t2}",
      r"&=2\sin\tfrac t2&&\text{$\sin\frac t2\ge0$ on $[0,2\pi]$}",
      r"\text{distance}&=\int_0^{2\pi}2\sin\tfrac t2\,dt",
      r"&=\left[-4\cos\tfrac t2\right]_0^{2\pi}",
      r"&=4+4",
      r"&=\boxed{8}")+
    CAS("∫(√(2-2cos(t)),t,0,2π)")),
])

# ---------------- Lesson 45: Mixed calculus revision, Chapters 8-13 ----------------
W[45] = dict(
summary=r"""<p>Mixed calculus revision across Chapters 8 to 13. Do it without notes, then mark against the solutions and flag what you got wrong. The first five are technology-free.</p>""",
examples=[],
qs=[
 dict(id="d45q1",sec="8C",kind="worded",tech="TF",q=r"Find \(\dfrac{dy}{dx}\) for \(y=\sin^{-1}\left(\dfrac{x}{2}\right)+\sqrt{4-x^2}\), and simplify.",
  chk=[("simplify(diff(asin(m/2)+sqrt(4-m**2),m)-(1-m)/sqrt(4-m**2))","0")],
  s=A(r"\frac{d}{dx}\sin^{-1}\frac x2&=\frac1{\sqrt{4-x^2}}&&\text{standard form, $a=2$}",
      r"\frac{d}{dx}(4-x^2)^{\frac12}&=\tfrac12(4-x^2)^{-\frac12}\times(-2x)&&\text{chain rule}",
      r"&=\frac{-x}{\sqrt{4-x^2}}",
      r"\frac{dy}{dx}&=\frac1{\sqrt{4-x^2}}-\frac x{\sqrt{4-x^2}}",
      r"&=\boxed{\frac{1-x}{\sqrt{4-x^2}}}")),
 dict(id="d45q2",sec="9G",kind="worded",tech="TF",q=r"Evaluate \(\displaystyle\int_2^3\frac{5}{(x-1)(x+4)}\,dx\).",
  chk=[("integrate(5/((x-1)*(x+4)),(x,2,3))","log(Rational(12,7))"),("apart(5/((x-1)*(x+4)),x)","1/(x-1)-1/(x+4)")],
  s=A(r"\frac{5}{(x-1)(x+4)}&=\frac A{x-1}+\frac B{x+4}",
      r"5&=A(x+4)+B(x-1)",
      r"x=1:\ 5&=5A",
      r"A&=1",
      r"x=-4:\ 5&=-5B",
      r"B&=-1",
      r"\int_2^3\frac5{(x-1)(x+4)}\,dx&=\left[\ln(x-1)-\ln(x+4)\right]_2^3",
      r"&=(\ln2-\ln7)-(\ln1-\ln6)",
      r"&=\ln\tfrac27+\ln6",
      r"&=\boxed{\ln\tfrac{12}7}")),
 dict(id="d45q3",sec="9D",kind="worded",tech="TF",q=r"Use the substitution \(u=1+\sqrt x\) to evaluate \(\displaystyle\int_0^4\frac{1}{1+\sqrt x}\,dx\).",
  chk=[("integrate(1/(1+sqrt(x)),(x,0,4))","4-2*log(3)")],
  s=P(r"Let \(u=1+\sqrt x\), so \(x=(u-1)^2\) and \(dx=2(u-1)\,du\). When \(x=0\), \(u=1\); when \(x=4\), \(u=3\).")+
    A(r"\int_0^4\frac1{1+\sqrt x}\,dx&=\int_1^3\frac{2(u-1)}u\,du",
      r"&=\int_1^3\left(2-\frac2u\right)du",
      r"&=\left[2u-2\ln u\right]_1^3",
      r"&=(6-2\ln3)-(2-0)",
      r"&=\boxed{4-2\ln3}")),
 dict(id="d45q4",sec="11F",kind="worded",tech="TF",q=r"Solve \(\dfrac{dy}{dx}=\dfrac{1+y^2}{x}\), \(x\gt0\), given \(y(1)=0\).",
  chk=[("simplify(diff(tan(log(x)),x)-(1+tan(log(x))**2)/x)","0")],
  s=A(r"\int\frac1{1+y^2}\,dy&=\int\frac1x\,dx&&\text{separate the variables}",
      r"\tan^{-1}y&=\ln x+c&&\text{$x\gt0$}",
      r"0&=0+c&&\text{$y(1)=0$}",
      r"c&=0",
      r"&\boxed{y=\tan(\ln x)}")+
    P(r"\(\tan^{-1}y\) is between \(-\frac\pi2\) and \(\frac\pi2\), so the solution holds for \(e^{-\pi/2}\lt x\lt e^{\pi/2}\).")),
 dict(id="d45q5",sec="12E",kind="worded",tech="TF",q=r"A particle has \(a=-\dfrac{v^2}{2}\) and \(v=4\) at \(x=0\). Find \(v\) in terms of \(x\).",
  chk=[("simplify(4*exp(-x/2)*diff(4*exp(-x/2),x)+(4*exp(-x/2))**2/2)","0")],
  s=A(r"v\frac{dv}{dx}&=-\frac{v^2}2&&\text{$a=v\frac{dv}{dx}$}",
      r"\frac{dv}{dx}&=-\frac v2",
      r"\frac{dx}{dv}&=-\frac2v",
      r"x&=-2\ln v+c&&\text{$v\gt0$}",
      r"c&=2\ln4&&\text{$v=4$ when $x=0$}",
      r"x&=-2\ln\frac v4",
      r"&\boxed{v=4e^{-x/2}}")),
 dict(id="d45q6",sec="10D",kind="ext",tech="CAS",min=20,q=r"A drinking glass is made by rotating the region between \(y=\ln x\) and the \(y\)-axis, \(0\le y\le2\), about the \(y\)-axis (units cm).",
  parts=[r"Show that the volume of liquid to depth \(h\) cm is \(V=\tfrac\pi2\left(e^{2h}-1\right)\).", r"Find the capacity of the glass, correct to one decimal place.", r"Liquid is poured in at 3 cm³/s. Find \(\dfrac{dh}{dt}\) in terms of \(h\), and its value when \(h=1\), correct to three decimal places."],
  chk=[("pi*integrate(exp(2*y),(y,0,h))","pi*(exp(2*h)-1)/2"),("(pi*(exp(4)-1)/2).evalf()","84.2"),("(3/(pi*exp(2))).evalf()","0.129")],
  s=P(r"<b>a.</b>")+
    A(r"x&=e^y&&\text{from $y=\ln x$}",
      r"V&=\pi\int_0^hx^2\,dy&&\text{rotation about the $y$-axis}",
      r"&=\pi\int_0^he^{2y}\,dy",
      r"&=\pi\left[\tfrac12e^{2y}\right]_0^h",
      r"&=\boxed{\tfrac\pi2\left(e^{2h}-1\right)}")+
    P(r"as required.")+
    P(r"<b>b.</b>")+
    A(r"h=2:\ V&=\tfrac\pi2\left(e^4-1\right)",
      r"&\approx\boxed{84.2\text{ cm}^3}")+
    P(r"<b>c.</b>")+
    A(r"\frac{dV}{dh}&=\pi e^{2h}",
      r"\frac{dh}{dt}&=\frac{dh}{dV}\times\frac{dV}{dt}&&\text{chain rule}",
      r"&=\frac3{\pi e^{2h}}",
      r"h=1:\ \frac{dh}{dt}&=\frac3{\pi e^2}",
      r"&\approx\boxed{0.129\text{ cm/s}}")),
 dict(id="d45q7",sec="11I",kind="worded",tech="CAS",q=r"For \(\dfrac{dy}{dx}=x^2+y\), \(y(0)=1\), use Euler's method with \(h=0.5\) to estimate \(y(1)\). The exact solution is \(y=3e^x-x^2-2x-2\); find the percentage error, correct to one decimal place.",
  chk=[("simplify(diff(3*exp(x)-x**2-2*x-2,x)-(x**2+3*exp(x)-x**2-2*x-2))","0"),("1+Rational(1,2)*1","1.5"),("Rational(3,2)+Rational(1,2)*(Rational(1,4)+Rational(3,2))","2.375"),("((3*E-5-Rational(19,8))/(3*E-5)*100).evalf()","24.7")],
  s=A(r"y_{n+1}&=y_n+0.5(x_n^2+y_n)&&\text{Euler's method}",
      r"x_0=0:\ y_1&=1+0.5(0+1)",
      r"&=1.5",
      r"x_1=0.5:\ y_2&=1.5+0.5(0.25+1.5)",
      r"&=2.375",
      r"y(1)&=3e-1-2-2&&\text{exact value}",
      r"&=3e-5",
      r"&\approx3.155",
      r"\text{error}&=\frac{3.155-2.375}{3.155}\times100",
      r"&\approx\boxed{24.7\%}")),
 dict(id="d45q8",sec="13D",kind="worded",tech="TF",q=r"A particle has \(\boldsymbol a=-4\boldsymbol r\), with \(\boldsymbol r(0)=2\boldsymbol i\) and \(\boldsymbol v(0)=4\boldsymbol j\). Verify that \(\boldsymbol r(t)=2\cos2t\,\boldsymbol i+2\sin2t\,\boldsymbol j\) fits, and find the period of the motion.",
  chk=[("simplify(diff(Matrix([2*cos(2*t),2*sin(2*t)]),t,2)+4*Matrix([2*cos(2*t),2*sin(2*t)]))","Matrix([0,0])"),("diff(Matrix([2*cos(2*t),2*sin(2*t)]),t).subs(t,0)","Matrix([0,4])")],
  s=A(r"\dot{\boldsymbol r}&=-4\sin2t\,\boldsymbol i+4\cos2t\,\boldsymbol j",
      r"\ddot{\boldsymbol r}&=-8\cos2t\,\boldsymbol i-8\sin2t\,\boldsymbol j",
      r"&=-4(2\cos2t\,\boldsymbol i+2\sin2t\,\boldsymbol j)",
      r"&=-4\boldsymbol r&&\text{matches $\boldsymbol a=-4\boldsymbol r$}",
      r"\boldsymbol r(0)&=2\boldsymbol i&&\text{matches}",
      r"\dot{\boldsymbol r}(0)&=4\boldsymbol j&&\text{matches}")+
    P(r"So \(\boldsymbol r(t)\) fits all three conditions.")+
    A(r"\text{period}&=\frac{2\pi}2",
      r"&=\boxed{\pi}")),
])
