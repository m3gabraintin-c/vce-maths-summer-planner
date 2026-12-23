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
  s=P(r"<b>a.</b>")+
    A(r"&\boxed{\begin{bmatrix}0&-1\\-1&0\end{bmatrix}}")+
    P(r"<b>b.</b>")+
    A(r"\begin{bmatrix}-1&0\\0&-1\end{bmatrix}\begin{bmatrix}1\\2\end{bmatrix}&=\boxed{\begin{bmatrix}-1\\-2\end{bmatrix}}")),
 dict(id="d50q2",sec="Review",kind="worded",tech="TF",q=r"Find the image of \(y=x^2\) under the transformation with matrix \("+M([[1,0],[0,-2]])+r"\), and describe the transformation.",
  s=A(r"x'&=x,\ y'=-2y",
      r"y&=-\tfrac{y'}2",
      r"-\tfrac{y'}2&=x'^2")+
    P(r"\(\boxed{y=-2x^2}\): dilation of factor \(2\) from the \(x\)-axis and reflection in the \(x\)-axis.")),
 dict(id="d50q3",sec="Review",kind="worded",tech="TF",q=r"Find the image of the line \(x+y=1\) under \("+M([[2,0],[1,1]])+r"\).",
  s=A(r"A^{-1}&=\tfrac12\begin{bmatrix}1&0\\-1&2\end{bmatrix}",
      r"x&=\tfrac{x'}2",
      r"y&=\tfrac{-x'+2y'}2",
      r"x+y&=\tfrac{x'-x'+2y'}2",
      r"&=y'")+
    P(r"\(\boxed{y=1}\)")),
 dict(id="d50q4",sec="Review",kind="mc",tech="TF",q=r"The matrix of a dilation of factor \(3\) from the \(x\)-axis is",opts=[r"\("+M([[3,0],[0,1]])+r"\)",r"\("+M([[1,0],[0,3]])+r"\)",r"\("+M([[3,0],[0,3]])+r"\)",r"\("+M([[1,3],[0,1]])+r"\)",r"\("+M([[0,3],[1,0]])+r"\)"],s=P(r"Distances from the \(x\)-axis are the \(y\)-values, so \(y\) is multiplied by \(3\) and \(x\) stays the same.")+
    A(r"(1,0)&\to(1,0)&&\text{first column}",
      r"(0,1)&\to(0,3)&&\text{second column}")+
    P(r"\(\boxed{\text{B}}\)")),
 dict(id="d50q5",sec="Review",kind="mc",tech="TF",q=r"The determinant of any reflection matrix is",opts=[r"\(1\)",r"\(0\)",r"\(-1\)",r"\(2\)",r"it depends on the line"],s=A(r"\det\begin{bmatrix}\cos2\theta&\sin2\theta\\\sin2\theta&-\cos2\theta\end{bmatrix}&=-\cos^22\theta-\sin^22\theta",
      r"&=-(\cos^22\theta+\sin^22\theta)",
      r"&=-1")+
    P(r"This is true for every line, whatever \(\theta\) is.")+
    P(r"\(\boxed{\text{C}}\)")),
 dict(id="d50q6",sec="Review",kind="mc",tech="TF",q=r"The unit square is mapped by \("+M([[2,3],[1,4]])+r"\). The area of its image is",opts=[r"\(11\)",r"\(5\)",r"\(10\)",r"\(8\)",r"\(1\)"],s=A(r"\det&=2\times4-3\times1",
      r"&=5",
      r"\text{image area}&=|\det|\times1&&\text{the unit square has area $1$}",
      r"&=5")+
    P(r"\(\boxed{\text{B}}\)")),
 dict(id="d50q7",sec="Review",kind="mc",tech="TF",q=r"\((1,0)\) is rotated \(90^\circ\) anticlockwise and then reflected in the \(x\)-axis. Its image is",opts=[r"\((0,1)\)",r"\((0,-1)\)",r"\((-1,0)\)",r"\((1,0)\)",r"\((1,1)\)"],s=A(r"(1,0)&\to(0,1)&&\text{rotate $90^\circ$ anticlockwise}",
      r"(0,1)&\to(0,-1)&&\text{reflect in the $x$-axis}")+
    P(r"\(\boxed{\text{B}}\)")),
 dict(id="d50q8",sec="Review",kind="mc",tech="TF",q=r"The inverse of rotation by \(\frac\pi3\) anticlockwise is rotation by",opts=[r"\(\frac\pi3\)",r"\(-\frac\pi3\)",r"\(\frac{2\pi}3\)",r"\(\frac\pi6\)",r"\(\pi\)"],s=P(r"The inverse must undo the rotation, so it turns by the same angle in the opposite direction. That's \(\frac\pi3\) clockwise, or an angle of \(-\frac\pi3\).")+
    P(r"\(\boxed{\text{B}}\)")),
 dict(id="d50q9",sec="Review",kind="mc",tech="TF",q=r"Which matrix maps every point of the plane onto the line \(y=x\)?",opts=[r"\("+M([[1,0],[1,0]])+r"\)",r"\("+M([[0,1],[1,0]])+r"\)",r"\("+M([[1,0],[0,1]])+r"\)",r"\("+M([[1,1],[0,0]])+r"\)",r"\("+M([[1,-1],[1,1]])+r"\)"],s=P(r"A point on \(y=x\) has equal coordinates, so both rows of the matrix must give the same value.")+
    A(r"\begin{bmatrix}1&0\\1&0\end{bmatrix}\begin{bmatrix}x\\y\end{bmatrix}&=\begin{bmatrix}x\\x\end{bmatrix}")+
    P(r"Only A has two equal rows. (B reflects in \(y=x\), which doesn't put every point on the line.)")+
    P(r"\(\boxed{\text{A}}\)")),
 dict(id="d50q10",sec="Review",kind="ext",tech="TF",min=20,q=r"<b>Extended response.</b> Let \(T\) have matrix \(A="+M([[1,1],[-1,1]])+r"\).",
  parts=[r"Show that \(T\) is a rotation followed by a dilation, and describe them.",r"Find the image of the unit square and its area.",r"Find the image of the line \(y=x\).",r"Find \(A^8\)."],
  s=P(r"<b>a.</b>")+
    A(r" A&=\sqrt2\begin{bmatrix}\frac1{\sqrt2}&\frac1{\sqrt2}\\-\frac1{\sqrt2}&\frac1{\sqrt2}\end{bmatrix}",
      r"&=\sqrt2\begin{bmatrix}\cos(-45^\circ)&-\sin(-45^\circ)\\\sin(-45^\circ)&\cos(-45^\circ)\end{bmatrix}")+
    P(r"Rotation by \(45^\circ\) clockwise, then dilation of factor \(\sqrt2\) from the origin.")+
    P(r"<b>b.</b>")+
    A(r"&(0,0),(1,-1),(2,0),(1,1),\quad\text{area}=\det A=\boxed{2}")+
    P(r"<b>c.</b>")+
    A(r" x&=\tfrac{x'-y'}2,\ y=\tfrac{x'+y'}2",
      r"y&=x",
      r"x'+y'&=x'-y'",
      r"&\boxed{y=0}")+
    P(r"<b>d.</b>")+
    A(r" A^8&=(\sqrt2)^8R_{-360^\circ}",
      r"&=\boxed{16I}")),
 dict(id="d50q11",sec="Review",kind="ext",tech="TF",min=20,q=r"<b>Extended response.</b> The line \(y=mx\) makes angle \(\theta\) with the \(x\)-axis, so \(m=\tan\theta\).",
  parts=[r"Show that reflection in \(y=mx\) has matrix \(\dfrac1{1+m^2}"+M([["1-m^2","2m"],["2m","m^2-1"]])+r"\).",r"Write the matrix for reflection in \(y=2x\).",r"Find the image of \((5,0)\).",r"Find the image of \((1,7)\) and check that the midpoint of the point and its image lies on \(y=2x\)."],
  s=P(r"<b>a.</b>")+
    A(r"m&=\tan\theta",
      r"\cos2\theta&=\frac{1-\tan^2\theta}{1+\tan^2\theta}",
      r"&=\frac{1-m^2}{1+m^2}",
      r"\sin2\theta&=\frac{2\tan\theta}{1+\tan^2\theta}",
      r"&=\frac{2m}{1+m^2}")+
    P(r"Substitute into the reflection matrix.")+
    A(r"\begin{bmatrix}\cos2\theta&\sin2\theta\\\sin2\theta&-\cos2\theta\end{bmatrix}&=\frac1{1+m^2}\begin{bmatrix}1-m^2&2m\\2m&m^2-1\end{bmatrix}")+
    P(r"as required.")+
    P(r"<b>b.</b>")+
    P(r"Substitute \(m=2\).")+
    A(r"\frac1{1+4}\begin{bmatrix}1-4&4\\4&4-1\end{bmatrix}&=\boxed{\tfrac15\begin{bmatrix}-3&4\\4&3\end{bmatrix}}")+
    P(r"<b>c.</b>")+
    A(r"\tfrac15\begin{bmatrix}-3&4\\4&3\end{bmatrix}\begin{bmatrix}5\\0\end{bmatrix}&=\tfrac15\begin{bmatrix}-15\\20\end{bmatrix}")+
    P(r"The image is \(\boxed{(-3,4)}\).")+
    P(r"<b>d.</b>")+
    A(r"\tfrac15\begin{bmatrix}-3&4\\4&3\end{bmatrix}\begin{bmatrix}1\\7\end{bmatrix}&=\tfrac15\begin{bmatrix}-3+28\\4+21\end{bmatrix}",
      r"&=\begin{bmatrix}5\\5\end{bmatrix}")+
    P(r"The image is \(\boxed{(5,5)}\).")+
    A(r"\text{midpoint}&=\left(\tfrac{1+5}2,\tfrac{7+5}2\right)",
      r"&=(3,6)",
      r"6&=2\times3&&\text{so it's on $y=2x$}")),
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
  s=P(r"<b>a.</b>")+
    A(r"2a+b&=2(2i-j)+(-i+3j)",
      r"&=4i-2j-i+3j",
      r"&=\boxed{3i+j}")+
    P(r"<b>b.</b>")+
    A(r"a-b&=(2i-j)-(-i+3j)",
      r"&=3i-4j",
      r"|a-b|&=\sqrt{3^2+(-4)^2}",
      r"&=\boxed{5}")+
    P(r"<b>c.</b>")+
    A(r"|b|&=\sqrt{(-1)^2+3^2}",
      r"&=\sqrt{10}",
      r"\hat{b}&=\frac{b}{|b|}",
      r"&=\boxed{\tfrac1{\sqrt{10}}(-i+3j)}")),
 dict(id="d51q2",sec="21A",kind="worded",tech="TF",q=r"\(A=(1,2)\), \(B=(4,6)\). Find \(\vec{AB}\), \(|\vec{AB}|\), and the coordinates of the point \(P\) on \(AB\) with \(AP:PB=2:1\).",
  s=A(r"\vec{AB}&=3i+4j",
      r"|\vec{AB}|&=5",
      r"\vec{OP}&=\vec{OA}+\tfrac23\vec{AB}",
      r"&=(1+2)i+\left(2+\tfrac83\right)j")+
    P(r"\(\boxed{P=\left(3,\tfrac{14}3\right)}\)")),
 dict(id="d51q3",sec="21A",kind="worded",tech="TF",q=r"Find \(m\) so that \(a=mi+2j\) and \(b=3i-6j\) are parallel.",
  s=P(r"Parallel vectors are multiples of each other, so let \(a=kb\).")+
    A(r"mi+2j&=k(3i-6j)")+
    P(r"Equate the \(j\) components.")+
    A(r"2&=-6k",
      r"k&=-\tfrac13")+
    P(r"Equate the \(i\) components.")+
    A(r"m&=3k",
      r"&\boxed{m=-1}")),
 dict(id="d51q4",sec="21C",kind="drill",tech="TF",q=r"Let \(a=2i+j\) and \(b=i-3j\).",
  parts=[r"Find \(a\cdot b\).",r"Find the angle between \(a\) and \(b\), to one decimal place."],
  s=P(r"<b>a.</b>")+
    A(r"2-3&=\boxed{-1}")+
    P(r"<b>b.</b>")+
    A(r"\cos\theta&=\frac{-1}{\sqrt5\sqrt{10}}",
      r"&=-\frac1{5\sqrt2}",
      r"&\boxed{\theta\approx98.1^\circ}")),
 dict(id="d51q5",sec="21C",kind="worded",tech="TF",q=r"Find \(t\) so that \(ti+2j\) is perpendicular to \(3i-j\).",
  s=P(r"Perpendicular vectors have a dot product of \(0\).")+
    A(r"(ti+2j)\cdot(3i-j)&=0",
      r"3t-2&=0",
      r"3t&=2",
      r"&\boxed{t=\tfrac23}")),
 dict(id="d51q6",sec="21D",kind="worded",tech="TF",q=r"Let \(a=3i+4j\) and \(b=i+j\). Find the vector resolute of \(a\) in the direction of \(b\), and the component of \(a\) perpendicular to \(b\).",
  s=P(r"Vector resolute of \(a\) in the direction of \(b\):")+
    A(r"\frac{a\cdot b}{|b|^2}b&=\frac{3(1)+4(1)}{1^2+1^2}(i+j)",
      r"&=\tfrac72(i+j)")+
    P(r"Subtract it from \(a\) to get the perpendicular component.")+
    A(r"a-\tfrac72(i+j)&=3i+4j-\tfrac72i-\tfrac72j",
      r"&=-\tfrac12i+\tfrac12j")+
    P(r"\(\boxed{\tfrac72(i+j);\ -\tfrac12i+\tfrac12j}\)")+
    P(r"Check that the second one is perpendicular to \(b\).")+
    A(r"\left(-\tfrac12i+\tfrac12j\right)\cdot(i+j)&=-\tfrac12+\tfrac12",
      r"&=0")),
 dict(id="d51q7",sec="21D",kind="worded",tech="TF",q=r"Find the scalar resolute of \(4i+3j\) in the direction of \(5i+12j\), and explain what it measures.",
  s=P(r"Let \(a=4i+3j\) and \(b=5i+12j\).")+
    A(r"a\cdot b&=4(5)+3(12)",
      r"&=56",
      r"|b|&=\sqrt{5^2+12^2}",
      r"&=13",
      r"a\cdot\hat{b}&=\frac{a\cdot b}{|b|}",
      r"&=\boxed{\tfrac{56}{13}}")+
    P(r"It's the signed length of the shadow of \(4i+3j\) on the line of \(5i+12j\).")),
 dict(id="d51q8",sec="21E",kind="proof",tech="TF",q=r"Use vectors to prove that an angle in a semicircle is a right angle.",
  s=P(r"Let the centre be \(O\), the diameter \(AB\) with \(\vec{OA}=a\), \(\vec{OB}=-a\), and \(P\) on the circle with \(\vec{OP}=p\), \(|p|=|a|\).")+
    A(r"\vec{AP}\cdot\vec{BP}&=(p-a)\cdot(p+a)",
      r"&=|p|^2-|a|^2",
      r"&=0")+
    P(r"\(\boxed{\angle APB=90^\circ}\)")),
 dict(id="d51q9",sec="21E",kind="proof",tech="TF",q=r"Use vectors to prove that the diagonals of a rhombus are perpendicular.",
  s=P(r"Let the sides from one vertex be \(a\) and \(b\). All sides of a rhombus are equal, so \(|a|=|b|\). The diagonals are \(a+b\) and \(b-a\).")+
    A(r"(a+b)\cdot(b-a)&=a\cdot b-a\cdot a+b\cdot b-b\cdot a",
      r"&=|b|^2-|a|^2&&\text{$a\cdot b=b\cdot a$}",
      r"&=0&&\text{$|a|=|b|$}")+
    P(r"Neither diagonal is the zero vector, so a dot product of \(0\) means they're perpendicular.")+
    P(r"\(\boxed{\text{The diagonals are perpendicular}}\)")),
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
  s=A(r"d_1&=6(\sin30^\circ i+\cos30^\circ j)",
      r"&=3i+3\sqrt3j",
      r"d_2&=4(\sin120^\circ i+\cos120^\circ j)",
      r"&=2\sqrt3i-2j",
      r"r&=(3+2\sqrt3)i+(3\sqrt3-2)j",
      r"|r|&=\sqrt{36+16}&&\text{legs are perpendicular}",
      r"&=2\sqrt{13}",
      r"&\approx7.21",
      r"\theta&=30^\circ+\tan^{-1}\tfrac46",
      r"&\approx63.7^\circ")+
    P(r"\(\boxed{7.21\text{ km on }063.7^\circ\mathrm T}\)")),
 dict(id="d52q2",sec="21F",kind="worded",tech="TF",q=r"A particle's position at time \(t\ge0\) is \(r(t)=(-4+3t)i+(2-t)j\). Find its velocity and speed, and the time at which it is closest to the origin.",
  s=A(r"v&=3i-j",
      r"|v|&=\sqrt{10}",
      r"r\cdot v&=0&&\text{closest when }r\perp v",
      r"3(-4+3t)-(2-t)&=10t-14",
      r"&=0",
      r"t&=1.4",
      r"r(1.4)&=0.2i+0.6j",
      r"|r|&=\tfrac{\sqrt{10}}5")+
    P(r"\(\boxed{t=1.4,\ \text{distance }\tfrac{\sqrt{10}}5\approx0.63}\)")),
 dict(id="d52q3",sec="21G",kind="worded",tech="CAS",q=r"A river \(100\) m wide flows east at \(3\) m/s. A swimmer can swim at \(4\) m/s relative to the water.",
  parts=[r"If they aim straight across, find their resultant speed, the crossing time, and how far downstream they land.",r"In which direction must they aim to land directly opposite, and how long does that take?"],
  s=P(r"Let \(i\) be east (along the river) and \(j\) be straight across.")+
    P(r"<b>a.</b>")+
    A(r"v&=3i+4j&&\text{water velocity plus swimming velocity}",
      r"|v|&=\sqrt{3^2+4^2}",
      r"&=5",
      r"t&=\frac{100}4&&\text{only the $j$ component crosses the river}",
      r"&=25",
      r"\text{drift}&=3\times25",
      r"&=75")+
    P(r"<b>b.</b>")+
    P(r"To land directly opposite, the \(i\) component of the resultant must be \(0\). Let the swimmer aim at angle \(\alpha\) upstream of straight across.")+
    A(r"4\sin\alpha&=3",
      r"\sin\alpha&=\tfrac34",
      r"\alpha&\approx48.6^\circ",
      r"\text{speed across}&=\sqrt{4^2-3^2}",
      r"&=\sqrt7",
      r"t&=\frac{100}{\sqrt7}",
      r"&\approx37.8")+
    P(r"\(\boxed{5\text{ m/s},\ 25\text{ s},\ 75\text{ m};\ 48.6^\circ,\ 37.8\text{ s}}\)")),
 dict(id="d52q4",sec="21G",kind="worded",tech="TF",q=r"Ship \(A\) sails north at \(12\) km/h and ship \(B\) sails east at \(5\) km/h. Find the velocity of \(A\) relative to \(B\) and its magnitude.",
  s=A(r"v_A-v_B&=12j-5i",
      r"&=-5i+12j",
      r"|v_A-v_B|&=13")+
    P(r"\(\boxed{-5i+12j,\ 13\text{ km/h}}\). To someone on \(B\), \(A\) seems to move north-west-ish at \(13\) km/h.")),
 dict(id="d52q5",sec="21H",kind="worded",tech="TF",q=r"A \(10\) kg mass hangs from two strings making angles \(30^\circ\) and \(60^\circ\) with the horizontal. Find the tensions (\(g=9.8\) m/s²).",
  s=A(r"\text{horizontal}&:T_1\cos30^\circ=T_2\cos60^\circ",
      r"T_1&=\tfrac{T_2}{\sqrt3}",
      r"\text{vertical}&:T_1\sin30^\circ+T_2\sin60^\circ=98",
      r"\tfrac{T_2}{2\sqrt3}+\tfrac{\sqrt3T_2}2&=\tfrac{2T_2}{\sqrt3}",
      r"&=98",
      r"T_2&=49\sqrt3\approx84.9",
      r"T_1&=49")+
    P(r"\(\boxed{49\text{ N at }30^\circ,\ 84.9\text{ N at }60^\circ}\)")),
 dict(id="d52q6",sec="21H",kind="worded",tech="TF",q=r"Forces \(F_1=3i+2j\), \(F_2=-i+4j\) and \(F_3\) are in equilibrium. Find \(F_3\) and its magnitude.",
  s=A(r"F_3&=-(F_1+F_2)",
      r"&=-(2i+6j)",
      r"|F_3|&=\sqrt{4+36}",
      r"&=2\sqrt{10}")+
    P(r"\(\boxed{-2i-6j;\ 2\sqrt{10}\text{ N}}\)")),
 dict(id="d52q7",sec="21I",kind="drill",tech="TF",q=r"Let \(a=i+2j-2k\) and \(b=3i-j+k\). Find",
  parts=[r"\(|a|\)",r"\(a\cdot b\)",r"\(a+2b\)"],
  s=P(r"<b>a.</b>")+
    A(r"|a|&=\sqrt{1^2+2^2+(-2)^2}",
      r"&=\sqrt9",
      r"&=\boxed{3}")+
    P(r"<b>b.</b>")+
    A(r"a\cdot b&=1(3)+2(-1)+(-2)(1)",
      r"&=3-2-2",
      r"&=\boxed{-1}")+
    P(r"<b>c.</b>")+
    A(r"a+2b&=(i+2j-2k)+2(3i-j+k)",
      r"&=i+2j-2k+6i-2j+2k",
      r"&=\boxed{7i}")),
 dict(id="d52q8",sec="21I",kind="worded",tech="CAS",q=r"\(A=(1,0,2)\), \(B=(3,-1,4)\), \(C=(2,2,1)\). Find \(\angle BAC\).",
  s=A(r"\vec{AB}&=2i-j+2k",
      r"\vec{AC}&=i+2j-k",
      r"\vec{AB}\cdot\vec{AC}&=2-2-2",
      r"&=-2",
      r"\cos\theta&=\frac{-2}{3\sqrt6}",
      r"&\boxed{\theta\approx105.8^\circ}")),
 dict(id="d52q9",sec="21I",kind="worded",tech="CAS",q=r"Find the unit vector in the direction of \(2i-3j+6k\) and the angle it makes with the \(z\)-axis.",
  s=P(r"Let \(v=2i-3j+6k\).")+
    A(r"|v|&=\sqrt{2^2+(-3)^2+6^2}",
      r"&=\sqrt{49}",
      r"&=7",
      r"\hat v&=\tfrac17(2i-3j+6k)")+
    P(r"Let \(\gamma\) be the angle with the \(z\)-axis, which has direction \(k\).")+
    A(r"\cos\gamma&=\hat v\cdot k",
      r"&=\tfrac67",
      r"\gamma&\approx31.0^\circ")+
    P(r"\(\boxed{\tfrac17(2i-3j+6k);\ 31.0^\circ}\)")),
])

# ---------------- DAY 53: Review Ch 21 ----------------
W[53] = dict(
summary=r"""<p>Checklist: components, magnitude and unit vectors, parallel and perpendicular tests, scalar and vector resolutes, vector proofs, bearings as vectors, relative velocity, equilibrium of forces and 3D vectors.</p>""",
examples=[],
qs=[
 dict(id="d53q1",sec="Review",kind="drill",tech="TF",q=r"<b>Section A.</b>",
  parts=[r"Find \(|2i-3j+6k|\).",r"Find \(a\cdot b\) for \(a=i+j\) and \(b=2i-j\)."],
  s=P(r"<b>a.</b>")+
    A(r"|2i-3j+6k|&=\sqrt{2^2+(-3)^2+6^2}",
      r"&=\sqrt{49}",
      r"&=\boxed{7}")+
    P(r"<b>b.</b>")+
    A(r"a\cdot b&=1(2)+1(-1)",
      r"&=\boxed{1}")),
 dict(id="d53q2",sec="Review",kind="worded",tech="TF",q=r"Resolve \(a=i+3j\) into a vector parallel to \(b=2i+j\) and a vector perpendicular to \(b\).",
  s=P(r"The part parallel to \(b\) is the vector resolute of \(a\) in the direction of \(b\).")+
    A(r"\frac{a\cdot b}{|b|^2}b&=\frac{1(2)+3(1)}{2^2+1^2}(2i+j)",
      r"&=\tfrac55(2i+j)",
      r"&=2i+j")+
    P(r"Subtract to get the perpendicular part.")+
    A(r"a-(2i+j)&=i+3j-2i-j",
      r"&=-i+2j")+
    P(r"\(\boxed{a=(2i+j)+(-i+2j)}\)")+
    P(r"Check that the second vector is perpendicular to \(b\).")+
    A(r"(-i+2j)\cdot(2i+j)&=-2+2",
      r"&=0")),
 dict(id="d53q3",sec="Review",kind="proof",tech="TF",q=r"Prove that the segment joining the midpoints of two sides of a triangle is parallel to the third side and half as long.",
  s=P(r"Let \(\vec{OA}=a\) and \(\vec{OB}=b\), with \(M\) and \(N\) the midpoints of \(OA\) and \(OB\).")+
    A(r"\vec{MN}&=\tfrac12b-\tfrac12a",
      r"&=\tfrac12(b-a)",
      r"&=\tfrac12\vec{AB}")+
    P(r"\(\boxed{MN\parallel AB,\ MN=\tfrac12AB}\)")),
 dict(id="d53q4",sec="Review",kind="mc",tech="TF",q=r"\(|3i-4j|\) equals",opts=[r"\(1\)",r"\(5\)",r"\(7\)",r"\(25\)",r"\(\sqrt7\)"],s=A(r"|3i-4j|&=\sqrt{3^2+(-4)^2}",
      r"&=\sqrt{25}",
      r"&=5")+
    P(r"\(\boxed{\text{B}}\)")),
 dict(id="d53q5",sec="Review",kind="mc",tech="TF",q=r"\(|a|=2\), \(|b|=3\) and the angle between them is \(60^\circ\). \(a\cdot b\) is",opts=[r"\(6\)",r"\(3\)",r"\(3\sqrt3\)",r"\(1\)",r"\(0\)"],s=A(r"a\cdot b&=|a||b|\cos\theta",
      r"&=2\times3\times\cos60^\circ",
      r"&=6\times\tfrac12",
      r"&=3")+
    P(r"\(\boxed{\text{B}}\)")),
 dict(id="d53q6",sec="Review",kind="mc",tech="TF",q=r"Which vector is perpendicular to \(2i+3j\)?",opts=[r"\(2i-3j\)",r"\(3i+2j\)",r"\(3i-2j\)",r"\(-2i-3j\)",r"\(i+j\)"],s=P(r"Perpendicular vectors have a dot product of \(0\). Test each option with \(2i+3j\).")+
    A(r"\text{A: }2(2)+3(-3)&=-5",
      r"\text{B: }2(3)+3(2)&=12",
      r"\text{C: }2(3)+3(-2)&=0",
      r"\text{D: }2(-2)+3(-3)&=-13",
      r"\text{E: }2(1)+3(1)&=5")+
    P(r"\(\boxed{\text{C}}\)")),
 dict(id="d53q7",sec="Review",kind="mc",tech="TF",q=r"The unit vector in the direction of \(6i-8j\) is",opts=[r"\(\frac1{10}(3i-4j)\)",r"\(\frac15(3i-4j)\)",r"\(6i-8j\)",r"\(\frac1{14}(6i-8j)\)",r"\(\frac15(4i-3j)\)"],s=A(r"|6i-8j|&=\sqrt{6^2+(-8)^2}",
      r"&=10",
      r"\text{unit vector}&=\tfrac1{10}(6i-8j)&&\text{divide by the magnitude}",
      r"&=\tfrac15(3i-4j)")+
    P(r"\(\boxed{\text{B}}\)")),
 dict(id="d53q8",sec="Review",kind="mc",tech="TF",q=r"The scalar resolute of \(3i+4j\) in the direction of \(j\) is",opts=[r"\(3\)",r"\(4\)",r"\(5\)",r"\(4j\)",r"\(\frac45\)"],s=A(r"\text{scalar resolute}&=(3i+4j)\cdot j&&\text{$j$ is already a unit vector}",
      r"&=4")+
    P(r"\(\boxed{\text{B}}\)")),
 dict(id="d53q9",sec="Review",kind="mc",tech="TF",q=r"If \(\vec{AB}=2i+j\) and \(\vec{BC}=i-3j\), then \(\vec{AC}\) is",opts=[r"\(i+4j\)",r"\(3i-2j\)",r"\(-3i+2j\)",r"\(i-4j\)",r"\(3i+4j\)"],s=A(r"\vec{AC}&=\vec{AB}+\vec{BC}",
      r"&=(2i+j)+(i-3j)",
      r"&=3i-2j")+
    P(r"\(\boxed{\text{B}}\)")),
 dict(id="d53q10",sec="Review",kind="ext",tech="CAS",min=20,q=r"<b>Extended response (CAS allowed).</b> A pilot must fly to a town \(500\) km away on bearing \(060^\circ\mathrm T\). The plane's airspeed is \(300\) km/h, and a wind blows from the south at \(50\) km/h.",
  parts=[r"Write the wind velocity and the direction of the required ground track as vectors.",r"If the ground speed is \(s\) km/h, show that \(s^2-50s-87\,500=0\).",r"Find the ground speed and the heading the pilot must steer.",r"Find the flight time, to the nearest minute."],
  s=P(r"Let \(i\) be east and \(j\) be north.")+
    P(r"<b>a.</b>")+
    P(r"The wind blows from the south, so towards the north.")+
    A(r"w&=50j")+
    P(r"Bearing \(060^\circ\) is \(30^\circ\) above east.")+
    A(r"\hat d&=\cos30^\circ i+\sin30^\circ j",
      r"&=\tfrac{\sqrt3}2i+\tfrac12j")+
    P(r"<b>b.</b>")+
    A(r"\text{ground velocity}&=\text{air velocity}+w",
      r"\text{air velocity}&=s\hat d-w",
      r"&=\tfrac{\sqrt3s}2i+\left(\tfrac s2-50\right)j")+
    P(r"Its magnitude is the airspeed, \(300\).")+
    A(r"\tfrac{3s^2}4+\left(\tfrac s2-50\right)^2&=300^2",
      r"\tfrac{3s^2}4+\tfrac{s^2}4-50s+2500&=90\,000",
      r"s^2-50s-87\,500&=0")+
    P(r"as required.")+
    P(r"<b>c.</b>")+
    A(r"s&=\frac{50\pm\sqrt{50^2+4(87\,500)}}2",
      r"&=\frac{50+\sqrt{352\,500}}2&&\text{$s\gt0$}",
      r"&\approx321.9\text{ km/h}",
      r"\text{air velocity}&\approx278.7i+110.9j",
      r"\tan\phi&=\frac{278.7}{110.9}&&\text{$\phi$ measured from north}",
      r"\phi&\approx68.3^\circ")+
    P(r"The ground speed is about \(321.9\) km/h and the heading is about \(068.3^\circ\mathrm T\).")+
    P(r"<b>d.</b>")+
    A(r"t&=\frac{500}{321.9}",
      r"&\approx1.553\text{ h}",
      r"&\approx\boxed{1\text{ h }33\text{ min}}")),
 dict(id="d53q11",sec="Review",kind="ext",tech="TF",min=20,q=r"<b>Extended response.</b> \(OABC\) is a parallelogram with \(\vec{OA}=a\) and \(\vec{OC}=c\). \(M\) is the midpoint of \(AB\), and \(OM\) meets \(AC\) at \(P\).",
  parts=[r"Express \(\vec{OM}\) and \(\vec{AC}\) in terms of \(a\) and \(c\).",r"Let \(\vec{OP}=\lambda\vec{OM}\) and \(\vec{AP}=\mu\vec{AC}\). Find \(\lambda\) and \(\mu\).",r"State the ratio \(AP:PC\).",r"If \(a=4i\) and \(c=i+3j\), find \(|\vec{OP}|\)."],
  s=P(r"<b>a.</b>")+
    A(r"\vec{OM}&=\vec{OA}+\vec{AM}",
      r"&=a+\tfrac12\vec{AB}",
      r"&=a+\tfrac12c&&\text{$\vec{AB}=\vec{OC}$ in a parallelogram}",
      r"\vec{AC}&=\vec{AO}+\vec{OC}",
      r"&=c-a")+
    P(r"<b>b.</b>")+
    P(r"Write \(\vec{OP}\) in two ways.")+
    A(r"\vec{OP}&=\lambda\vec{OM}",
      r"&=\lambda a+\tfrac\lambda2c",
      r"\vec{OP}&=\vec{OA}+\mu\vec{AC}",
      r"&=a+\mu(c-a)",
      r"&=(1-\mu)a+\mu c")+
    P(r"\(a\) and \(c\) aren't parallel, so the coefficients can be equated.")+
    A(r"\lambda&=1-\mu&&\text{coefficients of $a$}",
      r"\tfrac\lambda2&=\mu&&\text{coefficients of $c$}",
      r"\lambda&=1-\tfrac\lambda2",
      r"\tfrac{3\lambda}2&=1",
      r"\lambda&=\tfrac23",
      r"\mu&=\tfrac13",
      r"&\boxed{\lambda=\tfrac23,\ \mu=\tfrac13}")+
    P(r"<b>c.</b>")+
    P(r"\(AP\) is \(\frac13\) of \(AC\), so \(PC\) is \(\frac23\) of \(AC\).")+
    A(r"&\boxed{1:2}")+
    P(r"<b>d.</b>")+
    A(r"\vec{OP}&=\tfrac23\left(a+\tfrac12c\right)",
      r"&=\tfrac23\left(4i+\tfrac12i+\tfrac32j\right)",
      r"&=\tfrac23\left(\tfrac92i+\tfrac32j\right)",
      r"&=3i+j",
      r"|\vec{OP}|&=\sqrt{3^2+1^2}",
      r"&=\boxed{\sqrt{10}}")),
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
  s=P(r"<b>a.</b>")+
    A(r"v&=\frac{dx}{dt}",
      r"&\boxed{v=2t-4}")+
    P(r"<b>b.</b>")+
    P(r"Substitute \(t=0\).")+
    A(r"x&=0-0+3",
      r"&=3",
      r"v&=2(0)-4",
      r"&=-4")+
    P(r"\(\boxed{x=3\text{ m},\ v=-4\text{ m/s}}\)")+
    P(r"<b>c.</b>")+
    P(r"At rest means \(v=0\).")+
    A(r"2t-4&=0",
      r"t&=2",
      r"x&=2^2-4(2)+3",
      r"&=\boxed{-1\text{ m}}")+
    P(r"It's at rest after \(2\) s.")),
 dict(id="d54q2",sec="23A",kind="worded",tech="TF",q=r"For \(x=t^3-6t^2+9t\) on \(t\in[0,4]\), find the displacement, the distance travelled, the average velocity and the average speed.",
  s=A(r"x(0)&=0,\ x(1)=4,\ x(3)=0,\ x(4)=4",
      r"\text{displacement}&=4-0",
      r"&=4\text{ m}",
      r"\text{distance}&=4+4+4&&\text{turns at }t=1,3",
      r"&=12\text{ m}",
      r"\text{avg velocity}&=\tfrac44=1,\quad\text{avg speed}=\tfrac{12}4=3")+
    P(r"\(\boxed{4\text{ m},\ 12\text{ m},\ 1\text{ m/s},\ 3\text{ m/s}}\)")),
 dict(id="d54q3",sec="23B",kind="worded",tech="TF",q=r"A particle has \(a=6t-2\), with \(v(0)=4\) and \(x(0)=1\). Find \(v(t)\), \(x(t)\) and \(x(2)\).",
  s=A(r"v&=3t^2-2t+c,\ v(0)=4",
      r"v&=3t^2-2t+4",
      r"x&=t^3-t^2+4t+d,\ x(0)=1",
      r"x&=t^3-t^2+4t+1",
      r"x(2)&=8-4+8+1",
      r"&=13")+
    P(r"\(\boxed{x(2)=13}\)")),
 dict(id="d54q4",sec="23B",kind="worded",tech="TF",q=r"A particle starts at the origin with \(v=6-2t\). When does it change direction, and how far does it travel in the first \(5\) seconds?",
  s=A(r"x&=6t-t^2",
      r"v&=0",
      r"t&=3,\ x(3)=9",
      r"x(5)&=30-25=5",
      r"\text{distance}&=9+(9-5)",
      r"&=13")+
    P(r"\(\boxed{t=3;\ 13\text{ m}}\)")),
 dict(id="d54q5",sec="23C",kind="drill",tech="TF",q=r"A body has \(u=5\) m/s and \(a=2\) m/s². After \(4\) s, find",
  parts=[r"its velocity",r"its displacement"],
  s=P(r"The acceleration is constant, with \(u=5\), \(a=2\) and \(t=4\).")+
    P(r"<b>a.</b>")+
    A(r"v&=u+at",
      r"&=5+2(4)",
      r"&=\boxed{13\text{ m/s}}")+
    P(r"<b>b.</b>")+
    A(r"s&=ut+\tfrac12at^2",
      r"&=5(4)+\tfrac12(2)(4)^2",
      r"&=20+16",
      r"&=\boxed{36\text{ m}}")),
 dict(id="d54q6",sec="23C",kind="worded",tech="TF",q=r"A car accelerates uniformly from rest at \(2.5\) m/s² to \(25\) m/s. How long does this take and how far does it travel?",
  s=P(r"The acceleration is constant, with \(u=0\), \(a=2.5\) and \(v=25\).")+
    A(r"v&=u+at",
      r"25&=0+2.5t",
      r"t&=10",
      r"v^2&=u^2+2as",
      r"25^2&=0+2(2.5)s",
      r"625&=5s",
      r"s&=125")+
    P(r"\(\boxed{10\text{ s},\ 125\text{ m}}\)")),
 dict(id="d54q7",sec="23C",kind="worded",tech="TF",q=r"A ball is thrown vertically upward at \(19.6\) m/s (\(g=9.8\) m/s²). Find its maximum height, the time until it returns, and its speed at a height of \(14.7\) m.",
  s=A(r"0&=19.6^2-2(9.8)h",
      r"h&=19.6\text{ m}",
      r"0&=19.6t-4.9t^2",
      r"t&=4\text{ s}",
      r"v^2&=19.6^2-2(9.8)(14.7)",
      r"&=96.04",
      r"|v|&=9.8")+
    P(r"\(\boxed{19.6\text{ m},\ 4\text{ s},\ 9.8\text{ m/s}}\)")),
 dict(id="d54q8",sec="23D",kind="worded",tech="TF",q=r"A train accelerates uniformly from rest to \(20\) m/s in \(40\) s, travels at \(20\) m/s for \(120\) s, then slows uniformly to rest in \(20\) s. Draw the velocity–time graph and find the total distance, both accelerations and the average speed."+VT,
  s=A(r"\text{distance}&=\tfrac12(40)(20)+120(20)+\tfrac12(20)(20)",
      r"&=400+2400+200",
      r"&=3000\text{ m}",
      r"a_1&=\tfrac{20}{40}=0.5",
      r"a_3&=-\tfrac{20}{20}=-1",
      r"\text{avg speed}&=\tfrac{3000}{180}",
      r"&\approx16.7")+
    P(r"\(\boxed{3000\text{ m};\ 0.5,\ -1\text{ m/s}^2;\ 16.7\text{ m/s}}\)")),
 dict(id="d54q9",sec="23C",kind="worded",tech="TF",q=r"Car \(A\) passes point \(P\) at a constant \(20\) m/s. At that instant car \(B\) starts from rest at \(P\) and accelerates at \(2\) m/s² in the same direction. When and where does \(B\) catch \(A\), and how fast is \(B\) going?",
  s=P(r"Let \(t\) be the time in seconds after \(A\) passes \(P\).")+
    A(r"s_A&=20t&&\text{constant velocity}",
      r"s_B&=\tfrac12(2)t^2&&\text{$u=0$, $a=2$}",
      r"&=t^2")+
    P(r"\(B\) catches \(A\) when they've gone the same distance.")+
    A(r"t^2&=20t",
      r"t(t-20)&=0",
      r"t&=20&&\text{$t=0$ is the start}",
      r"s_A&=20(20)",
      r"&=400",
      r"v_B&=0+2(20)",
      r"&=40")+
    P(r"\(\boxed{20\text{ s},\ 400\text{ m from }P,\ 40\text{ m/s}}\)")),
])

# ---------------- DAY 55: Review Ch 23 ----------------
W[55] = dict(
summary=r"""<p>Checklist: differentiate \(x\to v\to a\), antidifferentiate back with initial conditions, split distance where \(v=0\), the four constant-acceleration formulas, and areas and gradients of velocity–time graphs.</p>""",
examples=[],
qs=[
 dict(id="d55q1",sec="Review",kind="drill",tech="TF",q=r"<b>Section A.</b>",
  parts=[r"\(x=2t^3-3t^2\). Find \(v\) and \(a\) at \(t=1\).",r"From rest with \(a=3\) m/s², how long does it take to travel \(24\) m?"],
  s=P(r"<b>a.</b>")+
    A(r"v&=\frac{dx}{dt}",
      r"&=6t^2-6t",
      r"v(1)&=6-6",
      r"&=\boxed{0}",
      r"a&=\frac{dv}{dt}",
      r"&=12t-6",
      r"a(1)&=12-6",
      r"&=\boxed{6}")+
    P(r"<b>b.</b>")+
    P(r"The acceleration is constant, with \(u=0\), \(a=3\) and \(s=24\).")+
    A(r"s&=ut+\tfrac12at^2",
      r"24&=0+\tfrac12(3)t^2",
      r"t^2&=16",
      r"t&=4&&\text{$t\gt0$}")+
    P(r"\(\boxed{t=4\text{ s}}\)")),
 dict(id="d55q2",sec="Review",kind="worded",tech="TF",q=r"A particle starts at the origin with \(v=t^2-4t+3\). Find its displacement and the distance travelled in the first \(3\) seconds.",
  s=A(r"x&=\int(t^2-4t+3)\,dt",
      r"&=\tfrac{t^3}3-2t^2+3t&&\text{$x=0$ when $t=0$}",
      r"x(3)&=9-18+9",
      r"&=0&&\text{displacement}")+
    P(r"For the distance, check where the particle turns around.")+
    A(r"t^2-4t+3&=0",
      r"(t-1)(t-3)&=0",
      r"t&=1\ \text{or}\ t=3",
      r"x(1)&=\tfrac13-2+3",
      r"&=\tfrac43")+
    P(r"It goes from \(0\) to \(\frac43\), then back to \(0\).")+
    A(r"\text{distance}&=\tfrac43+\tfrac43",
      r"&=\tfrac83")+
    P(r"\(\boxed{0;\ \tfrac83\text{ m}}\)")),
 dict(id="d55q3",sec="Review",kind="worded",tech="TF",q=r"A driver travelling at \(30\) m/s sees a hazard. After a reaction time of \(0.8\) s they brake at \(7.5\) m/s². Find the total stopping distance.",
  s=P(r"During the reaction time the speed is constant.")+
    A(r"\text{reaction distance}&=30\times0.8",
      r"&=24")+
    P(r"While braking, \(u=30\), \(v=0\) and \(a=-7.5\).")+
    A(r"v^2&=u^2+2as",
      r"0&=30^2-2(7.5)s",
      r"15s&=900",
      r"s&=60")+
    P(r"Add the two distances.")+
    A(r"\text{total}&=24+60",
      r"&=\boxed{84\text{ m}}")),
 dict(id="d55q4",sec="Review",kind="mc",tech="TF",q=r"If \(x=5t-t^2\), the velocity at \(t=1\) is",opts=[r"\(4\)",r"\(3\)",r"\(5\)",r"\(-2\)",r"\(7\)"],s=A(r"v&=\frac{dx}{dt}",
      r"&=5-2t",
      r"v(1)&=5-2",
      r"&=3")+
    P(r"\(\boxed{\text{B}}\)")),
 dict(id="d55q5",sec="Review",kind="mc",tech="TF",q=r"If \(v=4t^2\), the acceleration is",opts=[r"\(8t\)",r"\(\frac43t^3\)",r"\(4t\)",r"\(8\)",r"\(4t^2\)"],s=A(r"a&=\frac{dv}{dt}",
      r"&=\frac{d}{dt}(4t^2)",
      r"&=8t")+
    P(r"\(\boxed{\text{A}}\)")),
 dict(id="d55q6",sec="Review",kind="mc",tech="TF",q=r"The signed area under a velocity–time graph gives",opts=[r"acceleration",r"displacement",r"distance only",r"speed",r"time"],s=P(r"Velocity is the rate of change of position, so integrating it gives the change in position.")+
    A(r"\int_{t_1}^{t_2}v\,dt&=x(t_2)-x(t_1)")+
    P(r"That's the displacement. (Distance would need the area below the axis counted as positive.)")+
    P(r"\(\boxed{\text{B}}\)")),
 dict(id="d55q7",sec="Review",kind="mc",tech="TF",q=r"With \(u=10\), \(v=0\) and \(a=-2\), the displacement is",opts=[r"\(5\)",r"\(20\)",r"\(25\)",r"\(50\)",r"\(100\)"],s=P(r"\(t\) isn't given, so use the formula without \(t\).")+
    A(r"v^2&=u^2+2as",
      r"0^2&=10^2+2(-2)s",
      r"4s&=100",
      r"s&=25")+
    P(r"\(\boxed{\text{C}}\)")),
 dict(id="d55q8",sec="Review",kind="mc",tech="TF",q=r"A stone dropped from rest falls for \(2\) s (\(g=9.8\)). Its speed is",opts=[r"\(9.8\)",r"\(4.9\)",r"\(19.6\)",r"\(39.2\)",r"\(2\)"],s=P(r"Take down as positive, with \(u=0\).")+
    A(r"v&=u+at",
      r"&=0+9.8\times2",
      r"&=19.6")+
    P(r"\(\boxed{\text{C}}\)")),
 dict(id="d55q9",sec="Review",kind="mc",tech="TF",q=r"The gradient of a position–time graph is",opts=[r"acceleration",r"velocity",r"distance",r"displacement",r"jerk"],s=P(r"The gradient is the rate of change of position with time.")+
    A(r"\frac{dx}{dt}&=v")+
    P(r"\(\boxed{\text{B}}\)")),
 dict(id="d55q10",sec="Review",kind="ext",tech="CAS",min=20,q=r"<b>Extended response (CAS allowed).</b> A particle moves in a line with \(a=12-6t\) m/s², \(v(0)=-9\) m/s and \(x(0)=0\).",
  parts=[r"Find \(v(t)\) and \(x(t)\).",r"Find when and where it is at rest.",r"Find the distance travelled in the first \(4\) seconds.",r"Find its greatest speed for \(t\in[0,4]\)."],
  s=P(r"<b>a.</b>")+
    A(r" v&=12t-3t^2-9",
      r"&=-3(t-1)(t-3)",
      r"x&=6t^2-t^3-9t")+
    P(r"<b>b.</b>")+
    A(r" t=1&:x=-4",
      r"t=3:x&=0")+
    P(r"<b>c.</b>")+
    A(r" x(4)&=96-64-36",
      r"&=-4",
      r"\text{distance}&=4+4+4&&0\to-4\to0\to-4",
      r"&=\boxed{12\text{ m}}")+
    P(r"<b>d.</b>")+
    A(r"|v(0)|&=9,\ v(2)=3,\ |v(4)|=9")+
    P(r"\(\boxed{9\text{ m/s at }t=0\text{ and }t=4}\)")),
 dict(id="d55q11",sec="Review",kind="ext",tech="TF",min=20,q=r"<b>Extended response.</b> A cyclist accelerates uniformly from \(4\) m/s to \(10\) m/s in \(12\) s, rides at \(10\) m/s for \(T\) s, then slows uniformly to rest in \(8\) s. The total distance is \(500\) m.",
  parts=[r"Find the initial acceleration.",r"Find the distances covered in the first and last stages.",r"Find \(T\).",r"Find the average speed for the whole trip, to two decimal places."],
  s=P(r"<b>a.</b>")+
    A(r"a&=\frac{v-u}t",
      r"&=\frac{10-4}{12}",
      r"&=\boxed{0.5\text{ m/s}^2}")+
    P(r"<b>b.</b>")+
    P(r"Use \(s=\frac12(u+v)t\) for each stage.")+
    A(r"\text{first}&=\tfrac12(4+10)(12)",
      r"&=84\text{ m}",
      r"\text{last}&=\tfrac12(10+0)(8)",
      r"&=40\text{ m}")+
    P(r"<b>c.</b>")+
    P(r"The middle stage covers \(10T\) metres.")+
    A(r"84+10T+40&=500",
      r"10T&=376")+
    P(r"\(\boxed{T=37.6\text{ s}}\)")+
    P(r"<b>d.</b>")+
    A(r"\text{average speed}&=\frac{\text{total distance}}{\text{total time}}",
      r"&=\frac{500}{12+37.6+8}",
      r"&=\frac{500}{57.6}",
      r"&\approx\boxed{8.68\text{ m/s}}")),
])

# ---------------- DAY 56: consolidation ----------------
W[56] = dict(
summary=r"""<p>Redo your flagged questions above, then do this mixed set on vectors, transformations and kinematics.</p>""",
examples=[],
qs=[
 dict(id="d56q1",sec="21I",kind="drill",tech="TF",q=r"Find \(|i-2j+2k|\).",s=A(r"|i-2j+2k|&=\sqrt{1^2+(-2)^2+2^2}",
      r"&=\sqrt9",
      r"&=\boxed{3}")),
 dict(id="d56q2",sec="23A",kind="drill",tech="TF",q=r"\(x=4t-t^2\). Find \(v(1)\).",s=A(r"v&=\frac{dx}{dt}",
      r"&=4-2t",
      r"v(1)&=4-2(1)",
      r"&=\boxed{2}")),
 dict(id="d56q3",sec="21C",kind="worded",tech="TF",q=r"Find the angle between the vectors \(i+j\) and \(i+\sqrt3j\) in two ways: by the scalar product and by thinking of them as complex numbers.",
  s=A(r"\cos\theta&=\frac{1+\sqrt3}{\sqrt2\cdot2}",
      r"&=\frac{\sqrt6+\sqrt2}4",
      r"&=\cos15^\circ",
      r"\operatorname{Arg}(1+\sqrt3i)-\operatorname{Arg}(1+i)&=\tfrac\pi3-\tfrac\pi4",
      r"&=\tfrac\pi{12}")+
    P(r"\(\boxed{15^\circ}\)")),
 dict(id="d56q4",sec="20C",kind="worded",tech="TF",q=r"Rotate \(3i+4j\) by \(90^\circ\) anticlockwise using a matrix, and check the result is perpendicular to the original.",
  s=A(r"\begin{bmatrix}0&-1\\1&0\end{bmatrix}\begin{bmatrix}3\\4\end{bmatrix}&=\begin{bmatrix}-4\\3\end{bmatrix}",
      r"(3i+4j)\cdot(-4i+3j)&=-12+12",
      r"&=0")+
    P(r"\(\boxed{-4i+3j}\)")),
 dict(id="d56q5",sec="23C",kind="worded",tech="TF",q=r"An object moving at \(12\) m/s decelerates uniformly at \(1.5\) m/s². How long does it take to stop, and how far does it go?",
  s=A(r"0&=12-1.5t",
      r"t&=8\text{ s}",
      r"s&=\tfrac12(12)(8)",
      r"&=48\text{ m}")+
    P(r"\(\boxed{8\text{ s},\ 48\text{ m}}\)")),
 dict(id="d56q6",sec="21H",kind="worded",tech="TF",q=r"A \(20\) N weight hangs from a string. A horizontal force \(F\) holds it so the string makes angle \(\theta\) with the vertical, where \(\tan\theta=\frac34\). Find the tension and \(F\).",
  s=P(r"Three forces act on the weight: the tension \(T\), the weight \(20\) N and the force \(F\). They're in equilibrium.")+
    A(r"\tan\theta&=\tfrac34&&\text{a $3$-$4$-$5$ triangle}",
      r"\cos\theta&=\tfrac45",
      r"\sin\theta&=\tfrac35")+
    P(r"Balance the vertical components.")+
    A(r"T\cos\theta&=20",
      r"\tfrac45T&=20",
      r"T&=25")+
    P(r"Balance the horizontal components.")+
    A(r"F&=T\sin\theta",
      r"&=25\times\tfrac35",
      r"&=15")+
    P(r"\(\boxed{T=25\text{ N},\ F=15\text{ N}}\)")),
])
