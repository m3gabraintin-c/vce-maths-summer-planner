# Week 8 content (Days 50-56).
from common import A, P, M, PLOT
W = {}

VT = PLOT([lambda t: t / 2 if t <= 40 else 20 if t <= 160 else 20 - (t - 160)], (0, 190), (-2, 24))

# ---------------- DAY 50: Review Ch 20 ----------------
W[50] = dict(
summary=r"""<p>Checklist: matrices of standard transformations, columns as images of \((1,0)\) and \((0,1)\), composition order, inverse transformations, images of curves, and area scaling by \(|\det|\).</p>""",
examples=[],
qs=[
 dict(id="d50q1",sec="Review",kind="drill",tech="TF",q=r"<b>Section A.</b>",
  parts=[r"Write the matrix of reflection in the line \(y=-x\).",r"Find the image of \((1,2)\) under rotation by \(180^\circ\) about the origin."],
  s=A(r"\text{a}\quad&\boxed{"+M([[0,-1],[-1,0]])+"}",r"\text{b}\quad"+M([[-1,0],[0,-1]])+M([[1],[2]])+"&=\\boxed{"+M([[-1],[-2]])+"}")),
 dict(id="d50q2",sec="Review",kind="worded",tech="TF",q=r"Find the image of \(y=x^2\) under the transformation with matrix \("+M([[1,0],[0,-2]])+r"\), and describe the transformation.",
  s=A(r"x'&=x,\ y'=-2y\Rightarrow y=-\tfrac{y'}2",r"-\tfrac{y'}2&=x'^2")+P(r"\(\boxed{y=-2x^2}\): dilation of factor \(2\) from the \(x\)-axis and reflection in the \(x\)-axis.")),
 dict(id="d50q3",sec="Review",kind="worded",tech="TF",q=r"Find the image of the line \(x+y=1\) under \("+M([[2,0],[1,1]])+r"\).",
  s=A(r"A^{-1}&=\tfrac12"+M([[1,0],[-1,2]]),r"x&=\tfrac{x'}2,\quad y=\tfrac{-x'+2y'}2",r"x+y&=\tfrac{x'-x'+2y'}2=y'")+P(r"\(\boxed{y=1}\)")),
 dict(id="d50q4",sec="Review",kind="mc",tech="TF",q=r"The matrix of a dilation of factor \(3\) from the \(x\)-axis is",opts=[r"\("+M([[3,0],[0,1]])+r"\)",r"\("+M([[1,0],[0,3]])+r"\)",r"\("+M([[3,0],[0,3]])+r"\)",r"\("+M([[1,3],[0,1]])+r"\)",r"\("+M([[0,3],[1,0]])+r"\)"],s=P(r"Distances from the \(x\)-axis are the \(y\)-values. \(\boxed{\text{B}}\)")),
 dict(id="d50q5",sec="Review",kind="mc",tech="TF",q=r"The determinant of any reflection matrix is",opts=[r"\(1\)",r"\(0\)",r"\(-1\)",r"\(2\)",r"it depends on the line"],s=A(r"-\cos^22\theta-\sin^22\theta&=-1")+P(r"\(\boxed{\text{C}}\)")),
 dict(id="d50q6",sec="Review",kind="mc",tech="TF",q=r"The unit square is mapped by \("+M([[2,3],[1,4]])+r"\). The area of its image is",opts=[r"\(11\)",r"\(5\)",r"\(10\)",r"\(8\)",r"\(1\)"],s=P(r"\(8-3=5\). \(\boxed{\text{B}}\)")),
 dict(id="d50q7",sec="Review",kind="mc",tech="TF",q=r"\((1,0)\) is rotated \(90^\circ\) anticlockwise and then reflected in the \(x\)-axis. Its image is",opts=[r"\((0,1)\)",r"\((0,-1)\)",r"\((-1,0)\)",r"\((1,0)\)",r"\((1,1)\)"],s=P(r"\((1,0)\to(0,1)\to(0,-1)\). \(\boxed{\text{B}}\)")),
 dict(id="d50q8",sec="Review",kind="mc",tech="TF",q=r"The inverse of rotation by \(\frac\pi3\) anticlockwise is rotation by",opts=[r"\(\frac\pi3\)",r"\(-\frac\pi3\)",r"\(\frac{2\pi}3\)",r"\(\frac\pi6\)",r"\(\pi\)"],s=P(r"\(\boxed{\text{B}}\)")),
 dict(id="d50q9",sec="Review",kind="mc",tech="TF",q=r"Which matrix maps every point of the plane onto the line \(y=x\)?",opts=[r"\("+M([[1,0],[1,0]])+r"\)",r"\("+M([[0,1],[1,0]])+r"\)",r"\("+M([[1,0],[0,1]])+r"\)",r"\("+M([[1,1],[0,0]])+r"\)",r"\("+M([[1,-1],[1,1]])+r"\)"],s=P(r"\((x,y)\mapsto(x,x)\). \(\boxed{\text{A}}\)")),
 dict(id="d50q10",sec="Review",kind="ext",tech="TF",min=20,q=r"<b>Extended response.</b> Let \(T\) have matrix \(A="+M([[1,1],[-1,1]])+r"\).",
  parts=[r"Show that \(T\) is a rotation followed by a dilation, and describe them.",r"Find the image of the unit square and its area.",r"Find the image of the line \(y=x\).",r"Find \(A^8\)."],
  s=A(r"\text{a}\quad A&=\sqrt2"+M([[r"\frac1{\sqrt2}",r"\frac1{\sqrt2}"],[r"-\frac1{\sqrt2}",r"\frac1{\sqrt2}"]])+r"=\sqrt2"+M([[r"\cos(-45^\circ)",r"-\sin(-45^\circ)"],[r"\sin(-45^\circ)",r"\cos(-45^\circ)"]]))+P(r"Rotation by \(45^\circ\) clockwise, then dilation of factor \(\sqrt2\) from the origin.")+
    A(r"\text{b}\quad&(0,0),(1,-1),(2,0),(1,1),\quad\text{area}=\det A=\boxed{2}",r"\text{c}\quad x&=\tfrac{x'-y'}2,\ y=\tfrac{x'+y'}2",r"y=x&\Rightarrow x'+y'=x'-y'\Rightarrow\boxed{y=0}",r"\text{d}\quad A^8&=(\sqrt2)^8R_{-360^\circ}=\boxed{16I}")),
 dict(id="d50q11",sec="Review",kind="ext",tech="TF",min=20,q=r"<b>Extended response.</b> The line \(y=mx\) makes angle \(\theta\) with the \(x\)-axis, so \(m=\tan\theta\).",
  parts=[r"Show that reflection in \(y=mx\) has matrix \(\dfrac1{1+m^2}"+M([["1-m^2","2m"],["2m","m^2-1"]])+r"\).",r"Write the matrix for reflection in \(y=2x\).",r"Find the image of \((5,0)\).",r"Find the image of \((1,7)\) and check that the midpoint of the point and its image lies on \(y=2x\)."],
  s=A(r"\text{a}\quad\cos2\theta&=\frac{1-\tan^2\theta}{1+\tan^2\theta}=\frac{1-m^2}{1+m^2}",r"\sin2\theta&=\frac{2\tan\theta}{1+\tan^2\theta}=\frac{2m}{1+m^2}")+P(r"Substitute into \("+M([[r"\cos2\theta",r"\sin2\theta"],[r"\sin2\theta",r"-\cos2\theta"]])+r"\).")+
    A(r"\text{b}\quad&\boxed{\tfrac15"+M([[-3,4],[4,3]])+"}",r"\text{c}\quad\tfrac15"+M([[-15],[20]])+"&=\\boxed{(-3,4)}",r"\text{d}\quad\tfrac15"+M([["-3+28"],["4+21"]])+"&=\\boxed{(5,5)}",r"\text{midpoint}&=(3,6),\quad6=2\times3\ \checkmark")),
])

# ---------------- DAY 51: 21A-21E ----------------
W[51] = dict(
summary=r"""
<ul>
<li><b>Vectors</b> (21A): magnitude and direction. \(\vec{AB}=\vec{OB}-\vec{OA}\). Vectors are parallel when one is a scalar multiple of the other.</li>
<li><b>Components</b> (21B): \(a=xi+yj\), \(|a|=\sqrt{x^2+y^2}\), unit vector \(\hat a=\frac a{|a|}\).</li>
<li><b>Scalar product</b> (21C): \(a\cdot b=a_1b_1+a_2b_2=|a||b|\cos\theta\). \(a\cdot b=0\iff a\perp b\) (for non-zero vectors), and \(a\cdot a=|a|^2\).</li>
<li><b>Projections</b> (21D): scalar resolute of \(a\) on \(b\) is \(a\cdot\hat b\); vector resolute \((a\cdot\hat b)\hat b\); the perpendicular part is \(a-(a\cdot\hat b)\hat b\).</li>
<li><b>Geometric proofs</b> (21E): write sides as vectors, then use dot products for perpendicularity and scalar multiples for parallel lines.</li>
</ul>""",
examples=[
 dict(q=r"Find \(|a|\) and the unit vector in the direction of \(a=3i-4j\).",s=A(r"|a|&=\sqrt{9+16}=5",r"\hat a&=\boxed{\tfrac15(3i-4j)}")),
 dict(q=r"Find the angle between \(i+j\) and \(i\).",s=A(r"\cos\theta&=\frac{1}{\sqrt2\cdot1}\Rightarrow\boxed{\theta=45^\circ}")),
],
qs=[
 dict(id="d51q1",sec="21B",kind="drill",tech="TF",q=r"Let \(a=2i-j\) and \(b=-i+3j\). Find",
  parts=[r"\(2a+b\)",r"\(|a-b|\)",r"the unit vector in the direction of \(b\)"],
  s=A(r"\text{a}\quad4i-2j-i+3j&=\boxed{3i+j}",r"\text{b}\quad|3i-4j|&=\boxed{5}",r"\text{c}\quad&\boxed{\tfrac1{\sqrt{10}}(-i+3j)}")),
 dict(id="d51q2",sec="21A",kind="worded",tech="TF",q=r"\(A=(1,2)\), \(B=(4,6)\). Find \(\vec{AB}\), \(|\vec{AB}|\), and the coordinates of the point \(P\) on \(AB\) with \(AP:PB=2:1\).",
  s=A(r"\vec{AB}&=3i+4j,\quad|\vec{AB}|=5",r"\vec{OP}&=\vec{OA}+\tfrac23\vec{AB}=(1+2)i+\left(2+\tfrac83\right)j")+P(r"\(\boxed{P=\left(3,\tfrac{14}3\right)}\)")),
 dict(id="d51q3",sec="21A",kind="worded",tech="TF",q=r"Find \(m\) so that \(a=mi+2j\) and \(b=3i-6j\) are parallel.",
  s=A(r"a&=kb\Rightarrow m=3k,\ 2=-6k",r"k&=-\tfrac13\Rightarrow\boxed{m=-1}")),
 dict(id="d51q4",sec="21C",kind="drill",tech="TF",q=r"Let \(a=2i+j\) and \(b=i-3j\).",
  parts=[r"Find \(a\cdot b\).",r"Find the angle between \(a\) and \(b\), to one decimal place."],
  s=A(r"\text{a}\quad2-3&=\boxed{-1}",r"\text{b}\quad\cos\theta&=\frac{-1}{\sqrt5\sqrt{10}}=-\frac1{5\sqrt2}\Rightarrow\boxed{\theta\approx98.1^\circ}")),
 dict(id="d51q5",sec="21C",kind="worded",tech="TF",q=r"Find \(t\) so that \(ti+2j\) is perpendicular to \(3i-j\).",
  s=A(r"3t-2&=0\Rightarrow\boxed{t=\tfrac23}")),
 dict(id="d51q6",sec="21D",kind="worded",tech="TF",q=r"Let \(a=3i+4j\) and \(b=i+j\). Find the vector resolute of \(a\) in the direction of \(b\), and the component of \(a\) perpendicular to \(b\).",
  s=A(r"a\cdot\hat b&=\frac7{\sqrt2}",r"(a\cdot\hat b)\hat b&=\frac72(i+j)",r"a-\tfrac72(i+j)&=-\tfrac12i+\tfrac12j")+P(r"\(\boxed{\tfrac72(i+j);\ -\tfrac12i+\tfrac12j}\). Check: \(\left(-\frac12i+\frac12j\right)\cdot(i+j)=0\).")),
 dict(id="d51q7",sec="21D",kind="worded",tech="TF",q=r"Find the scalar resolute of \(4i+3j\) in the direction of \(5i+12j\), and explain what it measures.",
  s=A(r"\frac{20+36}{13}&=\boxed{\tfrac{56}{13}}")+P(r"It is the signed length of the shadow of \(4i+3j\) on the line of \(5i+12j\).")),
 dict(id="d51q8",sec="21E",kind="proof",tech="TF",q=r"Use vectors to prove that an angle in a semicircle is a right angle.",
  s=P(r"Let the centre be \(O\), the diameter \(AB\) with \(\vec{OA}=a\), \(\vec{OB}=-a\), and \(P\) on the circle with \(\vec{OP}=p\), \(|p|=|a|\).")+A(r"\vec{AP}\cdot\vec{BP}&=(p-a)\cdot(p+a)",r"&=|p|^2-|a|^2=0")+P(r"\(\boxed{\angle APB=90^\circ}\)")),
 dict(id="d51q9",sec="21E",kind="proof",tech="TF",q=r"Use vectors to prove that the diagonals of a rhombus are perpendicular.",
  s=P(r"Let the sides from one vertex be \(a\) and \(b\) with \(|a|=|b|\). The diagonals are \(a+b\) and \(b-a\).")+A(r"(a+b)\cdot(b-a)&=|b|^2-|a|^2=0")+P(r"\(\boxed{\text{The diagonals are perpendicular}}\)")),
])

# ---------------- DAY 52: 21F-21I ----------------
W[52] = dict(
summary=r"""
<ul>
<li><b>Displacement and velocity</b> (21F): add displacement vectors head to tail. Use \(i\) east and \(j\) north; a bearing \(\theta\) gives the unit vector \(\sin\theta\,i+\cos\theta\,j\). Position \(r(t)=r_0+tv\) for constant velocity.</li>
<li><b>Relative velocity</b> (21G): \(v_{A\text{ rel }B}=v_A-v_B\). For a boat in a current or a plane in wind, ground velocity = velocity through the water or air + current or wind.</li>
<li><b>Forces</b> (21H): a particle is in equilibrium when the resultant force is zero. Resolve into perpendicular components, or use a triangle of forces with the sine rule.</li>
<li><b>3D</b> (21I): \(a=xi+yj+zk\), \(|a|=\sqrt{x^2+y^2+z^2}\), and the scalar product extends the same way.</li>
</ul>""",
examples=[
 dict(q=r"A plane flies north at \(200\) km/h through a wind blowing east at \(50\) km/h. Find its ground speed and true bearing.",
      s=A(r"v&=50i+200j",r"|v|&=\sqrt{2500+40\,000}\approx206.2",r"\theta&=\tan^{-1}\tfrac{50}{200}\approx14.0^\circ")+P(r"\(\boxed{206.2\text{ km/h on }014.0^\circ\mathrm T}\)")),
 dict(q=r"Forces \(3i+2j\) and \(-i+4j\) act on a particle. Find the force needed for equilibrium.",s=A(r"F&=-(2i+6j)=\boxed{-2i-6j}")),
],
qs=[
 dict(id="d52q1",sec="21F",kind="worded",tech="CAS",q=r"A hiker walks \(6\) km on bearing \(030^\circ\mathrm T\), then \(4\) km on \(120^\circ\mathrm T\). Find the final distance and bearing from the start.",
  s=A(r"d_1&=6(\sin30^\circ i+\cos30^\circ j)=3i+3\sqrt3j",r"d_2&=4(\sin120^\circ i+\cos120^\circ j)=2\sqrt3i-2j",r"r&=(3+2\sqrt3)i+(3\sqrt3-2)j",r"|r|&=\sqrt{36+16}=2\sqrt{13}\approx7.21&&\text{legs are perpendicular}",r"\theta&=30^\circ+\tan^{-1}\tfrac46\approx63.7^\circ")+P(r"\(\boxed{7.21\text{ km on }063.7^\circ\mathrm T}\)")),
 dict(id="d52q2",sec="21F",kind="worded",tech="TF",q=r"A particle's position at time \(t\ge0\) is \(r(t)=(-4+3t)i+(2-t)j\). Find its velocity and speed, and the time at which it is closest to the origin.",
  s=A(r"v&=3i-j,\quad|v|=\sqrt{10}",r"r\cdot v&=0&&\text{closest when }r\perp v",r"3(-4+3t)-(2-t)&=10t-14=0\Rightarrow t=1.4",r"r(1.4)&=0.2i+0.6j,\quad|r|=\tfrac{\sqrt{10}}5")+P(r"\(\boxed{t=1.4,\ \text{distance }\tfrac{\sqrt{10}}5\approx0.63}\)")),
 dict(id="d52q3",sec="21G",kind="worded",tech="CAS",q=r"A river \(100\) m wide flows east at \(3\) m/s. A swimmer can swim at \(4\) m/s relative to the water.",
  parts=[r"If they aim straight across, find their resultant speed, the crossing time, and how far downstream they land.",r"In which direction must they aim to land directly opposite, and how long does that take?"],
  s=A(r"\text{a}\quad v&=3i+4j,\ |v|=5,\ t=\tfrac{100}4=25\text{ s},\ \text{drift }=75\text{ m}",r"\text{b}\quad4\sin\alpha&=3\Rightarrow\alpha\approx48.6^\circ\text{ upstream of straight across}",r"\text{cross-speed}&=\sqrt{16-9}=\sqrt7,\quad t=\tfrac{100}{\sqrt7}\approx37.8\text{ s}")+P(r"\(\boxed{5\text{ m/s},\ 25\text{ s},\ 75\text{ m};\ 48.6^\circ,\ 37.8\text{ s}}\)")),
 dict(id="d52q4",sec="21G",kind="worded",tech="TF",q=r"Ship \(A\) sails north at \(12\) km/h and ship \(B\) sails east at \(5\) km/h. Find the velocity of \(A\) relative to \(B\) and its magnitude.",
  s=A(r"v_A-v_B&=12j-5i=-5i+12j",r"|v_A-v_B|&=13")+P(r"\(\boxed{-5i+12j,\ 13\text{ km/h}}\). To someone on \(B\), \(A\) seems to move north-west-ish at \(13\) km/h.")),
 dict(id="d52q5",sec="21H",kind="worded",tech="TF",q=r"A \(10\) kg mass hangs from two strings making angles \(30^\circ\) and \(60^\circ\) with the horizontal. Find the tensions (\(g=9.8\) m/s²).",
  s=A(r"\text{horizontal}&:T_1\cos30^\circ=T_2\cos60^\circ\Rightarrow T_1=\tfrac{T_2}{\sqrt3}",r"\text{vertical}&:T_1\sin30^\circ+T_2\sin60^\circ=98",r"\tfrac{T_2}{2\sqrt3}+\tfrac{\sqrt3T_2}2&=\tfrac{2T_2}{\sqrt3}=98",r"T_2&=49\sqrt3\approx84.9,\quad T_1=49")+P(r"\(\boxed{49\text{ N at }30^\circ,\ 84.9\text{ N at }60^\circ}\)")),
 dict(id="d52q6",sec="21H",kind="worded",tech="TF",q=r"Forces \(F_1=3i+2j\), \(F_2=-i+4j\) and \(F_3\) are in equilibrium. Find \(F_3\) and its magnitude.",
  s=A(r"F_3&=-(F_1+F_2)=-(2i+6j)",r"|F_3|&=\sqrt{4+36}=2\sqrt{10}")+P(r"\(\boxed{-2i-6j;\ 2\sqrt{10}\text{ N}}\)")),
 dict(id="d52q7",sec="21I",kind="drill",tech="TF",q=r"Let \(a=i+2j-2k\) and \(b=3i-j+k\). Find",
  parts=[r"\(|a|\)",r"\(a\cdot b\)",r"\(a+2b\)"],
  s=A(r"\text{a}\quad\sqrt{1+4+4}&=\boxed{3}",r"\text{b}\quad3-2-2&=\boxed{-1}",r"\text{c}\quad&\boxed{7i}")),
 dict(id="d52q8",sec="21I",kind="worded",tech="CAS",q=r"\(A=(1,0,2)\), \(B=(3,-1,4)\), \(C=(2,2,1)\). Find \(\angle BAC\).",
  s=A(r"\vec{AB}&=2i-j+2k,\quad\vec{AC}=i+2j-k",r"\vec{AB}\cdot\vec{AC}&=2-2-2=-2",r"\cos\theta&=\frac{-2}{3\sqrt6}\Rightarrow\boxed{\theta\approx105.8^\circ}")),
 dict(id="d52q9",sec="21I",kind="worded",tech="CAS",q=r"Find the unit vector in the direction of \(2i-3j+6k\) and the angle it makes with the \(z\)-axis.",
  s=A(r"|v|&=\sqrt{4+9+36}=7",r"\hat v&=\tfrac17(2i-3j+6k)",r"\cos\gamma&=\hat v\cdot k=\tfrac67\Rightarrow\gamma\approx31.0^\circ")+P(r"\(\boxed{\tfrac17(2i-3j+6k);\ 31.0^\circ}\)")),
])

# ---------------- DAY 53: Review Ch 21 ----------------
W[53] = dict(
summary=r"""<p>Checklist: components, magnitude and unit vectors, parallel and perpendicular tests, scalar and vector resolutes, vector proofs, bearings as vectors, relative velocity, equilibrium of forces and 3D vectors.</p>""",
examples=[],
qs=[
 dict(id="d53q1",sec="Review",kind="drill",tech="TF",q=r"<b>Section A.</b>",
  parts=[r"Find \(|2i-3j+6k|\).",r"Find \(a\cdot b\) for \(a=i+j\) and \(b=2i-j\)."],
  s=A(r"\text{a}\quad\sqrt{4+9+36}&=\boxed{7}",r"\text{b}\quad2-1&=\boxed{1}")),
 dict(id="d53q2",sec="Review",kind="worded",tech="TF",q=r"Resolve \(a=i+3j\) into a vector parallel to \(b=2i+j\) and a vector perpendicular to \(b\).",
  s=A(r"\frac{a\cdot b}{|b|^2}b&=\tfrac55(2i+j)=2i+j",r"a-(2i+j)&=-i+2j")+P(r"\(\boxed{a=(2i+j)+(-i+2j)}\). Check: \((-i+2j)\cdot(2i+j)=0\).")),
 dict(id="d53q3",sec="Review",kind="proof",tech="TF",q=r"Prove that the segment joining the midpoints of two sides of a triangle is parallel to the third side and half as long.",
  s=P(r"Let \(\vec{OA}=a\) and \(\vec{OB}=b\), with \(M\) and \(N\) the midpoints of \(OA\) and \(OB\).")+A(r"\vec{MN}&=\tfrac12b-\tfrac12a=\tfrac12(b-a)=\tfrac12\vec{AB}")+P(r"\(\boxed{MN\parallel AB,\ MN=\tfrac12AB}\)")),
 dict(id="d53q4",sec="Review",kind="mc",tech="TF",q=r"\(|3i-4j|\) equals",opts=[r"\(1\)",r"\(5\)",r"\(7\)",r"\(25\)",r"\(\sqrt7\)"],s=P(r"\(\boxed{\text{B}}\)")),
 dict(id="d53q5",sec="Review",kind="mc",tech="TF",q=r"\(|a|=2\), \(|b|=3\) and the angle between them is \(60^\circ\). \(a\cdot b\) is",opts=[r"\(6\)",r"\(3\)",r"\(3\sqrt3\)",r"\(1\)",r"\(0\)"],s=A(r"2\times3\times\tfrac12&=3")+P(r"\(\boxed{\text{B}}\)")),
 dict(id="d53q6",sec="Review",kind="mc",tech="TF",q=r"Which vector is perpendicular to \(2i+3j\)?",opts=[r"\(2i-3j\)",r"\(3i+2j\)",r"\(3i-2j\)",r"\(-2i-3j\)",r"\(i+j\)"],s=P(r"\(6-6=0\). \(\boxed{\text{C}}\)")),
 dict(id="d53q7",sec="Review",kind="mc",tech="TF",q=r"The unit vector in the direction of \(6i-8j\) is",opts=[r"\(\frac1{10}(3i-4j)\)",r"\(\frac15(3i-4j)\)",r"\(6i-8j\)",r"\(\frac1{14}(6i-8j)\)",r"\(\frac15(4i-3j)\)"],s=P(r"\(\boxed{\text{B}}\)")),
 dict(id="d53q8",sec="Review",kind="mc",tech="TF",q=r"The scalar resolute of \(3i+4j\) in the direction of \(j\) is",opts=[r"\(3\)",r"\(4\)",r"\(5\)",r"\(4j\)",r"\(\frac45\)"],s=P(r"\(\boxed{\text{B}}\)")),
 dict(id="d53q9",sec="Review",kind="mc",tech="TF",q=r"If \(\vec{AB}=2i+j\) and \(\vec{BC}=i-3j\), then \(\vec{AC}\) is",opts=[r"\(i+4j\)",r"\(3i-2j\)",r"\(-3i+2j\)",r"\(i-4j\)",r"\(3i+4j\)"],s=P(r"\(\vec{AC}=\vec{AB}+\vec{BC}\). \(\boxed{\text{B}}\)")),
 dict(id="d53q10",sec="Review",kind="ext",tech="CAS",min=20,q=r"<b>Extended response (CAS allowed).</b> A pilot must fly to a town \(500\) km away on bearing \(060^\circ\mathrm T\). The plane's airspeed is \(300\) km/h, and a wind blows from the south at \(50\) km/h.",
  parts=[r"Write the wind velocity and the direction of the required ground track as vectors.",r"If the ground speed is \(s\) km/h, show that \(s^2-50s-87\,500=0\).",r"Find the ground speed and the heading the pilot must steer.",r"Find the flight time, to the nearest minute."],
  s=A(r"\text{a}\quad w&=50j,\quad\hat d=\tfrac{\sqrt3}2i+\tfrac12j",r"\text{b}\quad\text{air velocity}&=s\hat d-w=\tfrac{\sqrt3s}2i+\left(\tfrac s2-50\right)j",r"\tfrac{3s^2}4+\tfrac{s^2}4-50s+2500&=90\,000\Rightarrow s^2-50s-87\,500=0",r"\text{c}\quad s&=\frac{50+\sqrt{352\,500}}2\approx321.9\text{ km/h}",r"\text{air}&\approx278.7i+110.9j\Rightarrow\text{heading}\approx068.3^\circ\mathrm T",r"\text{d}\quad t&=\tfrac{500}{321.9}\approx1.553\text{ h}\approx\boxed{1\text{ h }33\text{ min}}")),
 dict(id="d53q11",sec="Review",kind="ext",tech="TF",min=20,q=r"<b>Extended response.</b> \(OABC\) is a parallelogram with \(\vec{OA}=a\) and \(\vec{OC}=c\). \(M\) is the midpoint of \(AB\), and \(OM\) meets \(AC\) at \(P\).",
  parts=[r"Express \(\vec{OM}\) and \(\vec{AC}\) in terms of \(a\) and \(c\).",r"Let \(\vec{OP}=\lambda\vec{OM}\) and \(\vec{AP}=\mu\vec{AC}\). Find \(\lambda\) and \(\mu\).",r"State the ratio \(AP:PC\).",r"If \(a=4i\) and \(c=i+3j\), find \(|\vec{OP}|\)."],
  s=A(r"\text{a}\quad\vec{OM}&=a+\tfrac12c,\quad\vec{AC}=c-a",r"\text{b}\quad\lambda\left(a+\tfrac12c\right)&=a+\mu(c-a)=(1-\mu)a+\mu c",r"\lambda=1-\mu,\ \tfrac\lambda2=\mu&\Rightarrow\boxed{\lambda=\tfrac23,\ \mu=\tfrac13}",r"\text{c}\quad&\boxed{1:2}",r"\text{d}\quad\vec{OP}&=\tfrac23\left(4i+\tfrac12i+\tfrac32j\right)=3i+j,\quad|\vec{OP}|=\boxed{\sqrt{10}}")+P(r"Part b uses that \(a\) and \(c\) are not parallel, so coefficients can be equated.")),
])

# ---------------- DAY 54: 23A-23D ----------------
W[54] = dict(
summary=r"""
<ul>
<li><b>Motion in a line</b> (23A): position \(x(t)\), velocity \(v=\frac{dx}{dt}\), acceleration \(a=\frac{dv}{dt}\). At rest means \(v=0\). Displacement is the change in position; distance travelled adds the lengths of each leg, so split the interval where \(v\) changes sign.</li>
<li><b>Antidifferentiation</b> (23B): \(v=\int a\,dt\) and \(x=\int v\,dt\). Use the initial conditions to find each constant.</li>
<li><b>Constant acceleration</b> (23C): \(v=u+at\), \(s=ut+\tfrac12at^2\), \(v^2=u^2+2as\), \(s=\tfrac12(u+v)t\). Take one direction as positive and keep signs consistent.</li>
<li><b>Velocity–time graphs</b> (23D): the gradient is the acceleration and the signed area is the displacement.</li>
</ul>""",
examples=[
 dict(q=r"\(x=t^3-6t^2+9t\). When is the particle at rest, and what is its acceleration then?",
      s=A(r"v&=3t^2-12t+9=3(t-1)(t-3)",r"a&=6t-12",r"t=1&:a=-6,\quad t=3:a=6")+P(r"\(\boxed{t=1\ (a=-6),\ t=3\ (a=6)}\)")),
 dict(q=r"A car travelling at \(20\) m/s brakes at \(4\) m/s². How long and how far does it take to stop?",
      s=A(r"0&=20-4t\Rightarrow t=5\text{ s}",r"s&=\tfrac12(20+0)(5)=50\text{ m}")+P(r"\(\boxed{5\text{ s},\ 50\text{ m}}\)")),
],
qs=[
 dict(id="d54q1",sec="23A",kind="drill",tech="TF",q=r"A particle has position \(x=t^2-4t+3\) m at time \(t\ge0\) s.",
  parts=[r"Find \(v(t)\).",r"State the initial position and velocity.",r"When is it at rest, and where?"],
  s=A(r"\text{a}\quad&\boxed{v=2t-4}",r"\text{b}\quad&\boxed{x=3\text{ m},\ v=-4\text{ m/s}}",r"\text{c}\quad t&=2,\ x=4-8+3=\boxed{-1\text{ m}}")),
 dict(id="d54q2",sec="23A",kind="worded",tech="TF",q=r"For \(x=t^3-6t^2+9t\) on \(t\in[0,4]\), find the displacement, the distance travelled, the average velocity and the average speed.",
  s=A(r"x(0)&=0,\ x(1)=4,\ x(3)=0,\ x(4)=4",r"\text{displacement}&=4-0=4\text{ m}",r"\text{distance}&=4+4+4=12\text{ m}&&\text{turns at }t=1,3",r"\text{avg velocity}&=\tfrac44=1,\quad\text{avg speed}=\tfrac{12}4=3")+P(r"\(\boxed{4\text{ m},\ 12\text{ m},\ 1\text{ m/s},\ 3\text{ m/s}}\)")),
 dict(id="d54q3",sec="23B",kind="worded",tech="TF",q=r"A particle has \(a=6t-2\), with \(v(0)=4\) and \(x(0)=1\). Find \(v(t)\), \(x(t)\) and \(x(2)\).",
  s=A(r"v&=3t^2-2t+c,\ v(0)=4\Rightarrow v=3t^2-2t+4",r"x&=t^3-t^2+4t+d,\ x(0)=1\Rightarrow x=t^3-t^2+4t+1",r"x(2)&=8-4+8+1=13")+P(r"\(\boxed{x(2)=13}\)")),
 dict(id="d54q4",sec="23B",kind="worded",tech="TF",q=r"A particle starts at the origin with \(v=6-2t\). When does it change direction, and how far does it travel in the first \(5\) seconds?",
  s=A(r"x&=6t-t^2",r"v=0&\Rightarrow t=3,\ x(3)=9",r"x(5)&=30-25=5",r"\text{distance}&=9+(9-5)=13")+P(r"\(\boxed{t=3;\ 13\text{ m}}\)")),
 dict(id="d54q5",sec="23C",kind="drill",tech="TF",q=r"A body has \(u=5\) m/s and \(a=2\) m/s². After \(4\) s, find",
  parts=[r"its velocity",r"its displacement"],
  s=A(r"\text{a}\quad v&=5+8=\boxed{13\text{ m/s}}",r"\text{b}\quad s&=20+\tfrac12(2)(16)=\boxed{36\text{ m}}")),
 dict(id="d54q6",sec="23C",kind="worded",tech="TF",q=r"A car accelerates uniformly from rest at \(2.5\) m/s² to \(25\) m/s. How long does this take and how far does it travel?",
  s=A(r"25&=0+2.5t\Rightarrow t=10\text{ s}",r"25^2&=0+2(2.5)s\Rightarrow s=125\text{ m}")+P(r"\(\boxed{10\text{ s},\ 125\text{ m}}\)")),
 dict(id="d54q7",sec="23C",kind="worded",tech="TF",q=r"A ball is thrown vertically upward at \(19.6\) m/s (\(g=9.8\) m/s²). Find its maximum height, the time until it returns, and its speed at a height of \(14.7\) m.",
  s=A(r"0&=19.6^2-2(9.8)h\Rightarrow h=19.6\text{ m}",r"0&=19.6t-4.9t^2\Rightarrow t=4\text{ s}",r"v^2&=19.6^2-2(9.8)(14.7)=96.04\Rightarrow|v|=9.8")+P(r"\(\boxed{19.6\text{ m},\ 4\text{ s},\ 9.8\text{ m/s}}\)")),
 dict(id="d54q8",sec="23D",kind="worded",tech="TF",q=r"A train accelerates uniformly from rest to \(20\) m/s in \(40\) s, travels at \(20\) m/s for \(120\) s, then slows uniformly to rest in \(20\) s. Draw the velocity–time graph and find the total distance, both accelerations and the average speed."+VT,
  s=A(r"\text{distance}&=\tfrac12(40)(20)+120(20)+\tfrac12(20)(20)",r"&=400+2400+200=3000\text{ m}",r"a_1&=\tfrac{20}{40}=0.5,\quad a_3=-\tfrac{20}{20}=-1",r"\text{avg speed}&=\tfrac{3000}{180}\approx16.7")+P(r"\(\boxed{3000\text{ m};\ 0.5,\ -1\text{ m/s}^2;\ 16.7\text{ m/s}}\)")),
 dict(id="d54q9",sec="23C",kind="worded",tech="TF",q=r"Car \(A\) passes point \(P\) at a constant \(20\) m/s. At that instant car \(B\) starts from rest at \(P\) and accelerates at \(2\) m/s² in the same direction. When and where does \(B\) catch \(A\), and how fast is \(B\) going?",
  s=A(r"20t&=\tfrac12(2)t^2=t^2",r"t&=20\text{ s},\quad s=400\text{ m}",r"v_B&=2(20)=40\text{ m/s}")+P(r"\(\boxed{20\text{ s},\ 400\text{ m from }P,\ 40\text{ m/s}}\)")),
])

# ---------------- DAY 55: Review Ch 23 ----------------
W[55] = dict(
summary=r"""<p>Checklist: differentiate \(x\to v\to a\), antidifferentiate back with initial conditions, split distance where \(v=0\), the four constant-acceleration formulas, and areas and gradients of velocity–time graphs.</p>""",
examples=[],
qs=[
 dict(id="d55q1",sec="Review",kind="drill",tech="TF",q=r"<b>Section A.</b>",
  parts=[r"\(x=2t^3-3t^2\). Find \(v\) and \(a\) at \(t=1\).",r"From rest with \(a=3\) m/s², how long does it take to travel \(24\) m?"],
  s=A(r"\text{a}\quad v&=6t^2-6t=\boxed{0},\quad a=12t-6=\boxed{6}",r"\text{b}\quad24&=\tfrac12(3)t^2\Rightarrow t^2=16\Rightarrow\boxed{t=4\text{ s}}")),
 dict(id="d55q2",sec="Review",kind="worded",tech="TF",q=r"A particle starts at the origin with \(v=t^2-4t+3\). Find its displacement and the distance travelled in the first \(3\) seconds.",
  s=A(r"x&=\tfrac{t^3}3-2t^2+3t",r"v=0&\text{ at }t=1,3",r"x(1)&=\tfrac13-2+3=\tfrac43,\quad x(3)=9-18+9=0",r"\text{displacement}&=0,\quad\text{distance}=\tfrac43+\tfrac43=\tfrac83")+P(r"\(\boxed{0;\ \tfrac83\text{ m}}\)")),
 dict(id="d55q3",sec="Review",kind="worded",tech="TF",q=r"A driver travelling at \(30\) m/s sees a hazard. After a reaction time of \(0.8\) s they brake at \(7.5\) m/s². Find the total stopping distance.",
  s=A(r"\text{reaction}&=30\times0.8=24\text{ m}",r"\text{braking}&:0=900-2(7.5)s\Rightarrow s=60\text{ m}",r"\text{total}&=\boxed{84\text{ m}}")),
 dict(id="d55q4",sec="Review",kind="mc",tech="TF",q=r"If \(x=5t-t^2\), the velocity at \(t=1\) is",opts=[r"\(4\)",r"\(3\)",r"\(5\)",r"\(-2\)",r"\(7\)"],s=P(r"\(v=5-2t\). \(\boxed{\text{B}}\)")),
 dict(id="d55q5",sec="Review",kind="mc",tech="TF",q=r"If \(v=4t^2\), the acceleration is",opts=[r"\(8t\)",r"\(\frac43t^3\)",r"\(4t\)",r"\(8\)",r"\(4t^2\)"],s=P(r"\(\boxed{\text{A}}\)")),
 dict(id="d55q6",sec="Review",kind="mc",tech="TF",q=r"The signed area under a velocity–time graph gives",opts=[r"acceleration",r"displacement",r"distance only",r"speed",r"time"],s=P(r"\(\boxed{\text{B}}\)")),
 dict(id="d55q7",sec="Review",kind="mc",tech="TF",q=r"With \(u=10\), \(v=0\) and \(a=-2\), the displacement is",opts=[r"\(5\)",r"\(20\)",r"\(25\)",r"\(50\)",r"\(100\)"],s=A(r"0&=100-4s")+P(r"\(\boxed{\text{C}}\)")),
 dict(id="d55q8",sec="Review",kind="mc",tech="TF",q=r"A stone dropped from rest falls for \(2\) s (\(g=9.8\)). Its speed is",opts=[r"\(9.8\)",r"\(4.9\)",r"\(19.6\)",r"\(39.2\)",r"\(2\)"],s=P(r"\(\boxed{\text{C}}\)")),
 dict(id="d55q9",sec="Review",kind="mc",tech="TF",q=r"The gradient of a position–time graph is",opts=[r"acceleration",r"velocity",r"distance",r"displacement",r"jerk"],s=P(r"\(\boxed{\text{B}}\)")),
 dict(id="d55q10",sec="Review",kind="ext",tech="CAS",min=20,q=r"<b>Extended response (CAS allowed).</b> A particle moves in a line with \(a=12-6t\) m/s², \(v(0)=-9\) m/s and \(x(0)=0\).",
  parts=[r"Find \(v(t)\) and \(x(t)\).",r"Find when and where it is at rest.",r"Find the distance travelled in the first \(4\) seconds.",r"Find its greatest speed for \(t\in[0,4]\)."],
  s=A(r"\text{a}\quad v&=12t-3t^2-9=-3(t-1)(t-3)",r"x&=6t^2-t^3-9t",r"\text{b}\quad t=1&:x=-4,\quad t=3:x=0",r"\text{c}\quad x(4)&=96-64-36=-4",r"\text{distance}&=4+4+4=\boxed{12\text{ m}}&&0\to-4\to0\to-4",r"\text{d}\quad|v(0)|&=9,\ v(2)=3,\ |v(4)|=9")+P(r"\(\boxed{9\text{ m/s at }t=0\text{ and }t=4}\)")),
 dict(id="d55q11",sec="Review",kind="ext",tech="TF",min=20,q=r"<b>Extended response.</b> A cyclist accelerates uniformly from \(4\) m/s to \(10\) m/s in \(12\) s, rides at \(10\) m/s for \(T\) s, then slows uniformly to rest in \(8\) s. The total distance is \(500\) m.",
  parts=[r"Find the initial acceleration.",r"Find the distances covered in the first and last stages.",r"Find \(T\).",r"Find the average speed for the whole trip, to two decimal places."],
  s=A(r"\text{a}\quad\tfrac{10-4}{12}&=\boxed{0.5\text{ m/s}^2}",r"\text{b}\quad\tfrac12(4+10)(12)&=84,\quad\tfrac12(10)(8)=40",r"\text{c}\quad84+10T+40&=500\Rightarrow\boxed{T=37.6\text{ s}}",r"\text{d}\quad\tfrac{500}{12+37.6+8}&=\tfrac{500}{57.6}\approx\boxed{8.68\text{ m/s}}")),
])

# ---------------- DAY 56: consolidation ----------------
W[56] = dict(
summary=r"""<p>Redo your flagged questions above, then do this mixed set on vectors, transformations and kinematics.</p>""",
examples=[],
qs=[
 dict(id="d56q1",sec="21I",kind="drill",tech="TF",q=r"Find \(|i-2j+2k|\).",s=A(r"\sqrt{1+4+4}&=\boxed{3}")),
 dict(id="d56q2",sec="23A",kind="drill",tech="TF",q=r"\(x=4t-t^2\). Find \(v(1)\).",s=A(r"v&=4-2t,\ v(1)=\boxed{2}")),
 dict(id="d56q3",sec="21C",kind="worded",tech="TF",q=r"Find the angle between the vectors \(i+j\) and \(i+\sqrt3j\) in two ways: by the scalar product and by thinking of them as complex numbers.",
  s=A(r"\cos\theta&=\frac{1+\sqrt3}{\sqrt2\cdot2}=\frac{\sqrt6+\sqrt2}4=\cos15^\circ",r"\operatorname{Arg}(1+\sqrt3i)-\operatorname{Arg}(1+i)&=\tfrac\pi3-\tfrac\pi4=\tfrac\pi{12}")+P(r"\(\boxed{15^\circ}\)")),
 dict(id="d56q4",sec="20C",kind="worded",tech="TF",q=r"Rotate \(3i+4j\) by \(90^\circ\) anticlockwise using a matrix, and check the result is perpendicular to the original.",
  s=A(r""+M([[0,-1],[1,0]])+M([[3],[4]])+"&="+M([[-4],[3]]),r"(3i+4j)\cdot(-4i+3j)&=-12+12=0")+P(r"\(\boxed{-4i+3j}\)")),
 dict(id="d56q5",sec="23C",kind="worded",tech="TF",q=r"An object moving at \(12\) m/s decelerates uniformly at \(1.5\) m/s². How long does it take to stop, and how far does it go?",
  s=A(r"0&=12-1.5t\Rightarrow t=8\text{ s}",r"s&=\tfrac12(12)(8)=48\text{ m}")+P(r"\(\boxed{8\text{ s},\ 48\text{ m}}\)")),
 dict(id="d56q6",sec="21H",kind="worded",tech="TF",q=r"A \(20\) N weight hangs from a string. A horizontal force \(F\) holds it so the string makes angle \(\theta\) with the vertical, where \(\tan\theta=\frac34\). Find the tension and \(F\).",
  s=A(r"\cos\theta&=\tfrac45,\ \sin\theta=\tfrac35",r"T\cos\theta&=20\Rightarrow T=25",r"F&=T\sin\theta=15")+P(r"\(\boxed{T=25\text{ N},\ F=15\text{ N}}\)")),
])
