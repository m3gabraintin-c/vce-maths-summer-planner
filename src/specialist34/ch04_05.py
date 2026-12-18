# Specialist 3&4 lessons 9-15: vectors, vector equations of lines and planes.
# Same conventions as ch01_03.py. In chk, Matrix([x, y, z]) is a column vector; .dot, .cross and .norm work on it.
from ch01_03 import A, P, CAS

def V(*c):
    """Column vector in TeX."""
    return r"\begin{pmatrix}" + r"\\".join(str(x) for x in c) + r"\end{pmatrix}"

W = {}

# ---------------- Lesson 9: Vectors, components, scalar product ----------------
W[9] = dict(
summary=r"""
<ul>
<li><b>Vectors</b> (4A): \(\boldsymbol a=a_1\boldsymbol i+a_2\boldsymbol j+a_3\boldsymbol k\), \(|\boldsymbol a|=\sqrt{a_1^2+a_2^2+a_3^2}\). \(\overrightarrow{AB}=\boldsymbol b-\boldsymbol a\). The unit vector in the direction of \(\boldsymbol a\) is \(\hat{\boldsymbol a}=\dfrac{\boldsymbol a}{|\boldsymbol a|}\). Two non-zero vectors are parallel when one is a scalar multiple of the other.</li>
<li><b>Resolving</b> (4B): a vector of magnitude \(r\) at angle \(\theta\) to the positive \(x\)-axis is \(r\cos\theta\,\boldsymbol i+r\sin\theta\,\boldsymbol j\). In 3D, the angles \(\alpha,\beta,\gamma\) with the axes satisfy \(\cos\alpha=\frac{a_1}{|\boldsymbol a|}\), and so on.</li>
<li><b>Scalar product</b> (4C): \(\boldsymbol a\cdot\boldsymbol b=a_1b_1+a_2b_2+a_3b_3=|\boldsymbol a||\boldsymbol b|\cos\theta\). So \(\cos\theta=\dfrac{\boldsymbol a\cdot\boldsymbol b}{|\boldsymbol a||\boldsymbol b|}\), \(\boldsymbol a\cdot\boldsymbol a=|\boldsymbol a|^2\), and non-zero vectors are perpendicular exactly when \(\boldsymbol a\cdot\boldsymbol b=0\).</li>
</ul>""",
examples=[
 dict(q=r"Find the angle between \(\boldsymbol a=\boldsymbol i+\boldsymbol j\) and \(\boldsymbol b=\boldsymbol j+\boldsymbol k\).",
      s=A(r"\boldsymbol a\cdot\boldsymbol b&=0+1+0=1",r"|\boldsymbol a|&=|\boldsymbol b|=\sqrt2",r"\cos\theta&=\frac{1}{2}\Rightarrow\boxed{\theta=60^\circ}")),
 dict(q=r"Find \(m\) so that \(m\boldsymbol i+2\boldsymbol j-\boldsymbol k\) is perpendicular to \(3\boldsymbol i-\boldsymbol j+4\boldsymbol k\).",
      s=A(r"3m-2-4&=0",r"m&=\boxed{2}")),
],
qs=[
 dict(id="d9q1",sec="4A",kind="drill",tech="TF",q=r"Let \(\boldsymbol a=2\boldsymbol i-\boldsymbol j+2\boldsymbol k\) and \(\boldsymbol b=\boldsymbol i+3\boldsymbol j-\boldsymbol k\).",
  parts=[r"Find \(2\boldsymbol a-\boldsymbol b\).", r"Find \(|\boldsymbol a|\).", r"Find the unit vector in the direction of \(\boldsymbol b\)."],
  chk=[("2*Matrix([2,-1,2])-Matrix([1,3,-1])","Matrix([3,-5,5])"),("Matrix([2,-1,2]).norm()","3"),("Matrix([1,3,-1]).norm()","sqrt(11)")],
  s=P("a")+A(r"2\boldsymbol a-\boldsymbol b&=(4-1)\boldsymbol i+(-2-3)\boldsymbol j+(4+1)\boldsymbol k=\boxed{3\boldsymbol i-5\boldsymbol j+5\boldsymbol k}")+
    P("b")+A(r"|\boldsymbol a|&=\sqrt{4+1+4}=\boxed{3}")+
    P("c")+A(r"|\boldsymbol b|&=\sqrt{1+9+1}=\sqrt{11}",r"\hat{\boldsymbol b}&=\boxed{\tfrac{1}{\sqrt{11}}(\boldsymbol i+3\boldsymbol j-\boldsymbol k)}")),
 dict(id="d9q2",sec="4A",kind="worded",tech="TF",q=r"The points \(A(1,2,-1)\) and \(B(3,-1,4)\) are given. Find \(\overrightarrow{AB}\), the distance \(AB\) and the midpoint of \(AB\).",
  chk=[("Matrix([3,-1,4])-Matrix([1,2,-1])","Matrix([2,-3,5])"),("Matrix([2,-3,5]).norm()","sqrt(38)"),("(Matrix([3,-1,4])+Matrix([1,2,-1]))/2","Matrix([2,Rational(1,2),Rational(3,2)])")],
  s=A(r"\overrightarrow{AB}&=\boldsymbol b-\boldsymbol a=2\boldsymbol i-3\boldsymbol j+5\boldsymbol k",r"AB&=\sqrt{4+9+25}=\sqrt{38}",r"M&=\tfrac12(\boldsymbol a+\boldsymbol b)=\left(2,\tfrac12,\tfrac32\right)",
      r"&\boxed{2\boldsymbol i-3\boldsymbol j+5\boldsymbol k;\ \sqrt{38};\ \left(2,\tfrac12,\tfrac32\right)}")),
 dict(id="d9q3",sec="4A",kind="worded",tech="TF",q=r"Find \(m\) so that \(\boldsymbol a=2\boldsymbol i+m\boldsymbol j-3\boldsymbol k\) is parallel to \(\boldsymbol b=-4\boldsymbol i+6\boldsymbol j+6\boldsymbol k\).",
  chk=[("-2*Matrix([2,-3,-3])","Matrix([-4,6,6])")],
  s=A(r"\boldsymbol b&=\lambda\boldsymbol a:\quad-4=2\lambda\Rightarrow\lambda=-2",r"6&=-3\lambda\ \checkmark",r"6&=\lambda m=-2m\Rightarrow\boxed{m=-3}")),
 dict(id="d9q4",sec="4B",kind="worded",tech="TF",q=r"Resolving vectors in the plane.",
  parts=[r"A force of \(20\) N acts at \(30^\circ\) above the positive \(x\)-direction. Write it in \(\boldsymbol i,\boldsymbol j\) form.", r"Find the magnitude and direction of \(5\boldsymbol i-5\sqrt3\boldsymbol j\)."],
  chk=[("20*cos(pi/6)","10*sqrt(3)"),("20*sin(pi/6)","10"),("Matrix([5,-5*sqrt(3)]).norm()","10"),("atan(-5*sqrt(3)/5)","-pi/3")],
  s=P("a")+A(r"\boldsymbol F&=20\cos30^\circ\,\boldsymbol i+20\sin30^\circ\,\boldsymbol j=\boxed{10\sqrt3\,\boldsymbol i+10\boldsymbol j}")+
    P("b")+A(r"|\boldsymbol v|&=\sqrt{25+75}=10",r"\tan\theta&=-\sqrt3,\ \text{fourth quadrant}",r"&\boxed{10,\ \text{at }60^\circ\text{ below the positive }x\text{-direction}}")),
 dict(id="d9q5",sec="4B",kind="worded",tech="CAS",q=r"Find the angles that \(\boldsymbol a=2\boldsymbol i-\boldsymbol j+2\boldsymbol k\) makes with the \(x\)-, \(y\)- and \(z\)-axes, correct to two decimal places.",
  chk=[("acos(Rational(2,3))*180/pi","48.19"),("acos(-Rational(1,3))*180/pi","109.47")],
  s=A(r"|\boldsymbol a|&=3",r"\cos\alpha&=\tfrac23,\quad\cos\beta=-\tfrac13,\quad\cos\gamma=\tfrac23",r"&\boxed{\alpha=\gamma\approx48.19^\circ,\ \beta\approx109.47^\circ}")+CAS("cos⁻¹(2/3), cos⁻¹(−1/3) (Degree mode)")),
 dict(id="d9q6",sec="4C",kind="drill",tech="TF",q=r"Let \(\boldsymbol a=\boldsymbol i+2\boldsymbol j-2\boldsymbol k\) and \(\boldsymbol b=3\boldsymbol i-\boldsymbol j+\boldsymbol k\).",
  parts=[r"Find \(\boldsymbol a\cdot\boldsymbol b\).", r"Find the exact value of the cosine of the angle between them, and say whether the angle is acute or obtuse."],
  chk=[("Matrix([1,2,-2]).dot(Matrix([3,-1,1]))","-1"),("-1/(Matrix([1,2,-2]).norm()*Matrix([3,-1,1]).norm())","-1/(3*sqrt(11))")],
  s=P("a")+A(r"\boldsymbol a\cdot\boldsymbol b&=3-2-2=\boxed{-1}")+
    P("b")+A(r"\cos\theta&=\frac{-1}{3\sqrt{11}}=\boxed{-\tfrac{\sqrt{11}}{33}}",r"&\text{negative, so the angle is obtuse}")),
 dict(id="d9q7",sec="4C",kind="worded",tech="TF",q=r"Find \(m\) such that \(2\boldsymbol i+m\boldsymbol j+\boldsymbol k\) is perpendicular to \(m\boldsymbol i-3\boldsymbol j+4\boldsymbol k\).",
  chk=[("solve(2*m-3*m+4,m)","[4]")],
  s=A(r"2m-3m+4&=0",r"m&=\boxed{4}")),
 dict(id="d9q8",sec="4C",kind="proof",tech="TF",q=r"Prove that \(|\boldsymbol a+\boldsymbol b|^2-|\boldsymbol a-\boldsymbol b|^2=4\,\boldsymbol a\cdot\boldsymbol b\). Hence show that if \(|\boldsymbol a+\boldsymbol b|=|\boldsymbol a-\boldsymbol b|\) for non-zero \(\boldsymbol a,\boldsymbol b\), then \(\boldsymbol a\perp\boldsymbol b\).",
  chk=[("expand((Matrix([a,b,c])+Matrix([h,k,n])).dot(Matrix([a,b,c])+Matrix([h,k,n]))-(Matrix([a,b,c])-Matrix([h,k,n])).dot(Matrix([a,b,c])-Matrix([h,k,n])))","4*(a*h+b*k+c*n)")],
  s=A(r"|\boldsymbol a+\boldsymbol b|^2&=(\boldsymbol a+\boldsymbol b)\cdot(\boldsymbol a+\boldsymbol b)=|\boldsymbol a|^2+2\boldsymbol a\cdot\boldsymbol b+|\boldsymbol b|^2",
      r"|\boldsymbol a-\boldsymbol b|^2&=|\boldsymbol a|^2-2\boldsymbol a\cdot\boldsymbol b+|\boldsymbol b|^2",r"\text{difference}&=4\,\boldsymbol a\cdot\boldsymbol b")+
    P(r"If the magnitudes are equal the difference is \(0\), so \(\boldsymbol a\cdot\boldsymbol b=0\): the vectors are perpendicular. (Geometrically: a parallelogram with equal diagonals is a rectangle.) \(\blacksquare\)")),
 dict(id="d9q9",sec="4C",kind="worded",tech="CAS",q=r"Find \(\angle ABC\) for \(A(1,0,2)\), \(B(2,1,0)\) and \(C(0,3,1)\), correct to two decimal places.",
  chk=[("acos(Matrix([-1,-1,2]).dot(Matrix([-2,2,1]))/(Matrix([-1,-1,2]).norm()*Matrix([-2,2,1]).norm()))*180/pi","74.21")],
  s=A(r"\overrightarrow{BA}&=-\boldsymbol i-\boldsymbol j+2\boldsymbol k,\quad\overrightarrow{BC}=-2\boldsymbol i+2\boldsymbol j+\boldsymbol k&&\text{both from }B",
      r"\overrightarrow{BA}\cdot\overrightarrow{BC}&=2-2+2=2",r"\cos\angle ABC&=\frac{2}{\sqrt6\times3}",r"&\boxed{\angle ABC\approx74.21^\circ}")+
    CAS("cos⁻¹(dotP([-1,-1,2],[-2,2,1])/(norm([-1,-1,2])·norm([-2,2,1])))", "cos⁻¹(dotP([-1,-1,2],[-2,2,1])/(norm([-1,-1,2])×norm([-2,2,1])))")),
])

# ---------------- Lesson 10: Projections, collinearity, vector proofs ----------------
W[10] = dict(
summary=r"""
<ul>
<li><b>Projections</b> (4D): the scalar resolute of \(\boldsymbol a\) in the direction of \(\boldsymbol b\) is \(\boldsymbol a\cdot\hat{\boldsymbol b}\). The vector resolute (projection) is \((\boldsymbol a\cdot\hat{\boldsymbol b})\hat{\boldsymbol b}=\dfrac{\boldsymbol a\cdot\boldsymbol b}{\boldsymbol b\cdot\boldsymbol b}\boldsymbol b\). The part of \(\boldsymbol a\) perpendicular to \(\boldsymbol b\) is \(\boldsymbol a\) minus that. Work done by a force is \(\boldsymbol F\cdot\boldsymbol d\).</li>
<li><b>Collinearity</b> (4E): \(A\), \(B\), \(C\) are collinear when \(\overrightarrow{AC}=\lambda\overrightarrow{AB}\). Vectors are linearly dependent when one is a combination of the others; three vectors in 3D are dependent exactly when they lie in a plane.</li>
<li><b>Vector proofs</b> (4F): set up position vectors from one vertex, express every side or diagonal in terms of two or three vectors, and use: parallel means a scalar multiple; perpendicular means dot product \(0\); equal length means equal \(\boldsymbol v\cdot\boldsymbol v\).</li>
</ul>""",
examples=[
 dict(q=r"Find the vector resolute of \(\boldsymbol a=3\boldsymbol i+\boldsymbol j\) in the direction of \(\boldsymbol b=\boldsymbol i+\boldsymbol j\), and the vector resolute of \(\boldsymbol a\) perpendicular to \(\boldsymbol b\).",
      s=A(r"\frac{\boldsymbol a\cdot\boldsymbol b}{\boldsymbol b\cdot\boldsymbol b}\boldsymbol b&=\frac42(\boldsymbol i+\boldsymbol j)=2\boldsymbol i+2\boldsymbol j",r"\boldsymbol a-(2\boldsymbol i+2\boldsymbol j)&=\boldsymbol i-\boldsymbol j",
          r"&\boxed{2\boldsymbol i+2\boldsymbol j\ \text{and}\ \boldsymbol i-\boldsymbol j}")),
 dict(q=r"Prove that the diagonals of a rhombus are perpendicular.",
      s=P(r"Let the rhombus be \(OABC\) with \(\overrightarrow{OA}=\boldsymbol a\), \(\overrightarrow{OC}=\boldsymbol c\) and \(|\boldsymbol a|=|\boldsymbol c|\). The diagonals are \(\overrightarrow{OB}=\boldsymbol a+\boldsymbol c\) and \(\overrightarrow{CA}=\boldsymbol a-\boldsymbol c\).")+
        A(r"(\boldsymbol a+\boldsymbol c)\cdot(\boldsymbol a-\boldsymbol c)&=|\boldsymbol a|^2-|\boldsymbol c|^2=0")+P(r"So the diagonals are perpendicular. \(\blacksquare\)")),
],
qs=[
 dict(id="d10q1",sec="4D",kind="drill",tech="TF",q=r"Let \(\boldsymbol a=2\boldsymbol i+\boldsymbol j-2\boldsymbol k\) and \(\boldsymbol b=\boldsymbol i-\boldsymbol j+\boldsymbol k\).",
  parts=[r"Find the scalar resolute of \(\boldsymbol a\) in the direction of \(\boldsymbol b\).", r"Find the vector resolute of \(\boldsymbol a\) in the direction of \(\boldsymbol b\).", r"Find the vector resolute of \(\boldsymbol a\) perpendicular to \(\boldsymbol b\)."],
  chk=[("Matrix([2,1,-2]).dot(Matrix([1,-1,1]))/Matrix([1,-1,1]).norm()","-1/sqrt(3)"),
       ("Matrix([2,1,-2]).dot(Matrix([1,-1,1]))/3*Matrix([1,-1,1])","Matrix([-Rational(1,3),Rational(1,3),-Rational(1,3)])"),
       ("Matrix([2,1,-2])-Matrix([2,1,-2]).dot(Matrix([1,-1,1]))/3*Matrix([1,-1,1])","Matrix([Rational(7,3),Rational(2,3),-Rational(5,3)])")],
  s=P("a")+A(r"\boldsymbol a\cdot\boldsymbol b&=2-1-2=-1,\quad|\boldsymbol b|=\sqrt3",r"\boldsymbol a\cdot\hat{\boldsymbol b}&=\boxed{-\tfrac{1}{\sqrt3}}")+
    P("b")+A(r"\frac{-1}{3}(\boldsymbol i-\boldsymbol j+\boldsymbol k)&=\boxed{-\tfrac13\boldsymbol i+\tfrac13\boldsymbol j-\tfrac13\boldsymbol k}")+
    P("c")+A(r"\boldsymbol a-\left(-\tfrac13\boldsymbol i+\tfrac13\boldsymbol j-\tfrac13\boldsymbol k\right)&=\boxed{\tfrac73\boldsymbol i+\tfrac23\boldsymbol j-\tfrac53\boldsymbol k}")+
    P(r"Check: \(\left(\tfrac73,\tfrac23,-\tfrac53\right)\cdot(1,-1,1)=\tfrac{7-2-5}{3}=0\).")),
 dict(id="d10q2",sec="4D",kind="worded",tech="TF",q=r"Find the distance from \(P(3,1,2)\) to the line through the origin in the direction of \(\boldsymbol d=\boldsymbol i+2\boldsymbol j+2\boldsymbol k\).",
  chk=[("sqrt(Matrix([3,1,2]).norm()**2-(Matrix([3,1,2]).dot(Matrix([1,2,2]))/3)**2)","sqrt(5)")],
  s=A(r"\overrightarrow{OP}\cdot\hat{\boldsymbol d}&=\frac{3+2+4}{3}=3&&\text{length along the line}",r"|\overrightarrow{OP}|^2&=9+1+4=14",r"\text{distance}&=\sqrt{14-3^2}=\boxed{\sqrt5}&&\text{Pythagoras}")),
 dict(id="d10q3",sec="4D",kind="worded",tech="TF",q=r"A force \(\boldsymbol F=3\boldsymbol i+4\boldsymbol j-\boldsymbol k\) newtons moves an object from \(A(1,0,2)\) to \(B(4,2,0)\) (in metres). Find the work done, and the component of the force in the direction of motion.",
  chk=[("Matrix([3,4,-1]).dot(Matrix([3,2,-2]))","19"),("Matrix([3,4,-1]).dot(Matrix([3,2,-2]))/Matrix([3,2,-2]).norm()","19/sqrt(17)")],
  s=A(r"\boldsymbol d&=\overrightarrow{AB}=3\boldsymbol i+2\boldsymbol j-2\boldsymbol k",r"W&=\boldsymbol F\cdot\boldsymbol d=9+8+2=19\text{ J}",r"\boldsymbol F\cdot\hat{\boldsymbol d}&=\frac{19}{\sqrt{17}}\text{ N}",r"&\boxed{19\text{ J};\ \tfrac{19}{\sqrt{17}}\approx4.61\text{ N}}")),
 dict(id="d10q4",sec="4E",kind="worded",tech="TF",q=r"Show that \(A(1,2,3)\), \(B(3,6,1)\) and \(C(4,8,0)\) are collinear, and find the ratio \(AB:BC\).",
  chk=[("Matrix([3,6,-3])-Rational(3,2)*Matrix([2,4,-2])","Matrix([0,0,0])"),("Matrix([2,4,-2]).norm()/Matrix([1,2,-1]).norm()","2")],
  s=A(r"\overrightarrow{AB}&=2\boldsymbol i+4\boldsymbol j-2\boldsymbol k,\quad\overrightarrow{AC}=3\boldsymbol i+6\boldsymbol j-3\boldsymbol k=\tfrac32\overrightarrow{AB}")+
    P(r"\(\overrightarrow{AC}\) is a multiple of \(\overrightarrow{AB}\) and they share \(A\), so the points are collinear.")+
    A(r"\overrightarrow{BC}&=\boldsymbol i+2\boldsymbol j-\boldsymbol k=\tfrac12\overrightarrow{AB}",r"&\boxed{AB:BC=2:1}")),
 dict(id="d10q5",sec="4E",kind="worded",tech="TF",q=r"Show that \(\boldsymbol a=\boldsymbol i+2\boldsymbol j-\boldsymbol k\), \(\boldsymbol b=2\boldsymbol i-\boldsymbol j+3\boldsymbol k\) and \(\boldsymbol c=4\boldsymbol i+3\boldsymbol j+\boldsymbol k\) are linearly dependent by writing \(\boldsymbol c\) in terms of \(\boldsymbol a\) and \(\boldsymbol b\).",
  chk=[("2*Matrix([1,2,-1])+Matrix([2,-1,3])","Matrix([4,3,1])")],
  s=A(r"\boldsymbol c&=\alpha\boldsymbol a+\beta\boldsymbol b",r"\alpha+2\beta&=4,\quad2\alpha-\beta=3,\quad-\alpha+3\beta=1",r"\alpha&=2,\ \beta=1&&\text{from the first two}",r"-2+3&=1\ \checkmark&&\text{third equation}",r"&\boxed{\boldsymbol c=2\boldsymbol a+\boldsymbol b}")),
 dict(id="d10q6",sec="4E",kind="worded",tech="TF",q=r"Find \(m\) so that \(A(1,1,1)\), \(B(2,3,m)\) and \(C(4,7,7)\) are collinear.",
  chk=[("solve(Eq(3*(m-1),6),m)","[3]")],
  s=A(r"\overrightarrow{AB}&=(1,2,m-1),\quad\overrightarrow{AC}=(3,6,6)",r"\overrightarrow{AC}&=3\overrightarrow{AB}\Rightarrow3(m-1)=6",r"&\boxed{m=3}")),
 dict(id="d10q7",sec="4F",kind="proof",tech="TF",q=r"\(OABC\) is a parallelogram with \(\overrightarrow{OA}=\boldsymbol a\) and \(\overrightarrow{OC}=\boldsymbol c\). Prove that if its diagonals are equal in length then it is a rectangle.",
  chk=[("expand((Matrix([a,b,0])+Matrix([h,k,0])).dot(Matrix([a,b,0])+Matrix([h,k,0]))-(Matrix([a,b,0])-Matrix([h,k,0])).dot(Matrix([a,b,0])-Matrix([h,k,0])))","4*(a*h+b*k)")],
  s=A(r"\overrightarrow{OB}&=\boldsymbol a+\boldsymbol c,\quad\overrightarrow{CA}=\boldsymbol a-\boldsymbol c",r"|\boldsymbol a+\boldsymbol c|^2&=|\boldsymbol a-\boldsymbol c|^2",
      r"|\boldsymbol a|^2+2\boldsymbol a\cdot\boldsymbol c+|\boldsymbol c|^2&=|\boldsymbol a|^2-2\boldsymbol a\cdot\boldsymbol c+|\boldsymbol c|^2",r"\boldsymbol a\cdot\boldsymbol c&=0")+
    P(r"So \(OA\perp OC\): a parallelogram with a right angle is a rectangle. \(\blacksquare\)")),
 dict(id="d10q8",sec="4F",kind="proof",tech="TF",q=r"Prove that the line joining the midpoints of two sides of a triangle is parallel to the third side and half its length.",
  s=P(r"Let the triangle be \(OAB\) with \(\overrightarrow{OA}=\boldsymbol a\), \(\overrightarrow{OB}=\boldsymbol b\), and let \(M\), \(N\) be the midpoints of \(OA\) and \(OB\).")+
    A(r"\overrightarrow{MN}&=\overrightarrow{ON}-\overrightarrow{OM}=\tfrac12\boldsymbol b-\tfrac12\boldsymbol a=\tfrac12(\boldsymbol b-\boldsymbol a)=\tfrac12\overrightarrow{AB}")+
    P(r"\(\overrightarrow{MN}\) is a positive multiple of \(\overrightarrow{AB}\), so \(MN\parallel AB\), and \(MN=\tfrac12AB\). \(\blacksquare\)")),
 dict(id="d10q9",sec="4F",kind="proof",tech="TF",q=r"Use vectors to prove that an angle inscribed in a semicircle is a right angle.",
  chk=[("expand((Matrix([h,k,0])-Matrix([a,b,0])).dot(Matrix([h,k,0])+Matrix([a,b,0])))","h**2+k**2-a**2-b**2")],
  s=P(r"Let \(O\) be the centre, \(AB\) a diameter with \(\overrightarrow{OA}=\boldsymbol a\), \(\overrightarrow{OB}=-\boldsymbol a\), and \(C\) on the circle with \(\overrightarrow{OC}=\boldsymbol c\), \(|\boldsymbol c|=|\boldsymbol a|\).")+
    A(r"\overrightarrow{AC}\cdot\overrightarrow{BC}&=(\boldsymbol c-\boldsymbol a)\cdot(\boldsymbol c+\boldsymbol a)",r"&=|\boldsymbol c|^2-|\boldsymbol a|^2=0")+P(r"So \(AC\perp BC\) and \(\angle ACB=90^\circ\). \(\blacksquare\)")),
])

# ---------------- Lesson 11: Chapter 4 review ----------------
W[11] = dict(
summary=r"""<p>Checklist: magnitude and unit vectors; parallel means a scalar multiple; angle from the scalar product; scalar and vector resolutes; collinearity and linear dependence; a vector proof set up from position vectors. Technology-free except where marked.</p>""",
examples=[],
qs=[
 dict(id="d11q1",sec="4A",kind="mc",tech="TF",q=r"\(|2\boldsymbol i-3\boldsymbol j+6\boldsymbol k|\) is equal to",
  opts=[r"\(5\)",r"\(7\)",r"\(11\)",r"\(\sqrt{11}\)",r"\(49\)"],chk=[("Matrix([2,-3,6]).norm()","7")],
  s=A(r"\sqrt{4+9+36}&=\sqrt{49}=7")+P(r"\(\boxed{\text{B}}\)")),
 dict(id="d11q2",sec="4A",kind="mc",tech="TF",q=r"A unit vector parallel to \(4\boldsymbol i-3\boldsymbol j\) is",
  opts=[r"\(4\boldsymbol i-3\boldsymbol j\)",r"\(\frac17(4\boldsymbol i-3\boldsymbol j)\)",r"\(\frac15(4\boldsymbol i-3\boldsymbol j)\)",r"\(\frac15(3\boldsymbol i+4\boldsymbol j)\)",r"\(\frac{1}{25}(4\boldsymbol i-3\boldsymbol j)\)"],
  chk=[("Matrix([4,-3]).norm()","5")],s=P(r"\(|4\boldsymbol i-3\boldsymbol j|=5\). (D is a unit vector, but perpendicular.) \(\boxed{\text{C}}\)")),
 dict(id="d11q3",sec="4C",kind="mc",tech="TF",q=r"If \(\boldsymbol a=\boldsymbol i-2\boldsymbol j+3\boldsymbol k\) and \(\boldsymbol b=2\boldsymbol i+\boldsymbol j-\boldsymbol k\), then \(\boldsymbol a\cdot\boldsymbol b\) is",
  opts=[r"\(-3\)",r"\(3\)",r"\(-1\)",r"\(7\)",r"\(2\boldsymbol i-2\boldsymbol j-3\boldsymbol k\)"],chk=[("Matrix([1,-2,3]).dot(Matrix([2,1,-1]))","-3")],
  s=A(r"2-2-3&=-3")+P(r"\(\boxed{\text{A}}\)")),
 dict(id="d11q4",sec="4D",kind="mc",tech="TF",q=r"The scalar resolute of \(\boldsymbol a=2\boldsymbol i-\boldsymbol j+2\boldsymbol k\) in the direction of \(\boldsymbol b=\boldsymbol i+2\boldsymbol j+2\boldsymbol k\) is",
  opts=[r"\(4\)",r"\(\frac49\)",r"\(\frac43\)",r"\(\frac{4}{9}(\boldsymbol i+2\boldsymbol j+2\boldsymbol k)\)",r"\(\frac34\)"],chk=[("Matrix([2,-1,2]).dot(Matrix([1,2,2]))/Matrix([1,2,2]).norm()","Rational(4,3)")],
  s=A(r"\frac{\boldsymbol a\cdot\boldsymbol b}{|\boldsymbol b|}&=\frac{2-2+4}{3}=\frac43")+P(r"\(\boxed{\text{C}}\)")),
 dict(id="d11q5",sec="4C",kind="mc",tech="TF",q=r"The vectors \(m\boldsymbol i+2\boldsymbol j-\boldsymbol k\) and \(m\boldsymbol i+m\boldsymbol j+3\boldsymbol k\) are perpendicular when \(m\) equals",
  opts=[r"\(1\) only",r"\(-3\) only",r"\(1\) or \(-3\)",r"\(-1\) or \(3\)",r"\(3\) only"],chk=[("solve(m**2+2*m-3,m)","[-3,1]")],
  s=A(r"m^2+2m-3&=0",r"(m+3)(m-1)&=0")+P(r"\(\boxed{\text{C}}\)")),
 dict(id="d11q6",sec="4E",kind="mc",tech="TF",q=r"The points \((1,t)\), \((2,5)\) and \((4,11)\) are collinear when \(t\) equals",
  opts=[r"\(1\)",r"\(2\)",r"\(3\)",r"\(-1\)",r"\(8\)"],chk=[("solve(Eq(5-m,Rational(11-5,4-2)),m)","[2]")],
  s=P(r"From \((2,5)\) to \((4,11)\) the gradient is \(3\), so \(5-t=3\times1\). \(\boxed{\text{B}}\)")),
 dict(id="d11q7",sec="4C",kind="worded",tech="TF",q=r"Find the angle between \(\boldsymbol i+\boldsymbol j\) and \(\boldsymbol i+\boldsymbol j+\sqrt2\boldsymbol k\).",
  chk=[("Matrix([1,1,0]).dot(Matrix([1,1,sqrt(2)]))/(Matrix([1,1,0]).norm()*Matrix([1,1,sqrt(2)]).norm())","1/sqrt(2)")],
  s=A(r"\boldsymbol a\cdot\boldsymbol b&=2,\quad|\boldsymbol a|=\sqrt2,\quad|\boldsymbol b|=2",r"\cos\theta&=\frac{2}{2\sqrt2}=\frac{1}{\sqrt2}",r"&\boxed{\theta=45^\circ}")),
 dict(id="d11q8",sec="4F",kind="ext",tech="TF",min=15,q=r"\(OABC\) is a parallelogram with \(\overrightarrow{OA}=\boldsymbol a\) and \(\overrightarrow{OC}=\boldsymbol c\). \(M\) is the midpoint of \(AB\). The line \(OM\) meets the diagonal \(AC\) at \(P\).",
  parts=[r"Write \(\overrightarrow{OM}\) and \(\overrightarrow{AC}\) in terms of \(\boldsymbol a\) and \(\boldsymbol c\).", r"Let \(\overrightarrow{OP}=\lambda\overrightarrow{OM}\) and \(\overrightarrow{AP}=\mu\overrightarrow{AC}\). Find \(\lambda\) and \(\mu\).", r"Find the ratio \(OP:PM\)."],
  chk=[("solve([m-(1-k),m/2-k],[m,k],dict=True)","[{m:Rational(2,3),k:Rational(1,3)}]")],
  s=P("a")+A(r"\overrightarrow{AB}&=\overrightarrow{OC}=\boldsymbol c",r"\overrightarrow{OM}&=\boldsymbol a+\tfrac12\boldsymbol c,\quad\overrightarrow{AC}=\boldsymbol c-\boldsymbol a")+
    P("b")+A(r"\overrightarrow{OP}&=\boldsymbol a+\mu(\boldsymbol c-\boldsymbol a)=(1-\mu)\boldsymbol a+\mu\boldsymbol c",r"\lambda\boldsymbol a+\tfrac\lambda2\boldsymbol c&=(1-\mu)\boldsymbol a+\mu\boldsymbol c",
       r"\lambda=1-\mu,\ \tfrac\lambda2&=\mu&&\boldsymbol a,\boldsymbol c\text{ not parallel: equate coefficients}",r"&\boxed{\lambda=\tfrac23,\ \mu=\tfrac13}")+
    P("c")+A(r"OP&=\tfrac23OM\Rightarrow\boxed{OP:PM=2:1}")),
 dict(id="d11q9",sec="4D",kind="ext",tech="CAS",min=15,q=r"Triangle \(ABC\) has vertices \(A(2,1,-1)\), \(B(3,3,1)\) and \(C(4,0,1)\).",
  parts=[r"Find \(\overrightarrow{AB}\) and \(\overrightarrow{AC}\).", r"Find \(\angle BAC\) correct to two decimal places.", r"Find the exact area of the triangle.", r"Find the coordinates of the foot of the perpendicular from \(C\) to the line \(AB\)."],
  chk=[("acos(Rational(4,9))*180/pi","63.61"),("Rational(1,2)*3*3*sqrt(1-Rational(16,81))","sqrt(65)/2"),("Matrix([2,1,-1])+Rational(4,9)*Matrix([1,2,2])","Matrix([Rational(22,9),Rational(17,9),-Rational(1,9)])")],
  s=P("a")+A(r"\overrightarrow{AB}&=\boldsymbol i+2\boldsymbol j+2\boldsymbol k,\quad\overrightarrow{AC}=2\boldsymbol i-\boldsymbol j+2\boldsymbol k")+
    P("b")+A(r"\cos\angle BAC&=\frac{2-2+4}{3\times3}=\frac49",r"&\boxed{\angle BAC\approx63.61^\circ}")+
    P("c")+A(r"\sin\angle BAC&=\sqrt{1-\tfrac{16}{81}}=\frac{\sqrt{65}}{9}",r"\text{Area}&=\tfrac12\times3\times3\times\frac{\sqrt{65}}{9}=\boxed{\tfrac{\sqrt{65}}{2}}")+
    P("d")+A(r"\text{projection of }\overrightarrow{AC}\text{ on }\overrightarrow{AB}&=\frac{4}{9}(\boldsymbol i+2\boldsymbol j+2\boldsymbol k)",r"F&=A+\tfrac49(1,2,2)=\boxed{\left(\tfrac{22}9,\tfrac{17}9,-\tfrac19\right)}")+
    CAS("cos⁻¹(4/9) (Degree mode)")),
])

# ---------------- Lesson 12: Lines, intersections, the vector product ----------------
W[12] = dict(
summary=r"""
<ul>
<li><b>Lines</b> (5A): through point \(A\) with direction \(\boldsymbol d\): \(\boldsymbol r=\boldsymbol a+t\boldsymbol d\). Parametric: \(x=a_1+td_1\), \(y=a_2+td_2\), \(z=a_3+td_3\). Cartesian: \(\dfrac{x-a_1}{d_1}=\dfrac{y-a_2}{d_2}=\dfrac{z-a_3}{d_3}\).</li>
<li><b>Two lines</b> (5B): use different parameters (\(s\), \(t\)). Parallel if the directions are multiples. Otherwise equate coordinates: solve two equations, check the third. If the third fails, the lines are skew. The angle between lines is the acute angle between their directions.</li>
<li><b>Vector product</b> (5C): \(\boldsymbol a\times\boldsymbol b=\begin{vmatrix}\boldsymbol i&\boldsymbol j&\boldsymbol k\\a_1&a_2&a_3\\b_1&b_2&b_3\end{vmatrix}\) is perpendicular to both, with magnitude \(|\boldsymbol a||\boldsymbol b|\sin\theta\): the area of the parallelogram they span. \(\boldsymbol b\times\boldsymbol a=-\boldsymbol a\times\boldsymbol b\) and \(\boldsymbol a\times\boldsymbol a=\boldsymbol 0\).</li>
</ul>""",
examples=[
 dict(q=r"Find \((\boldsymbol i+\boldsymbol j)\times(\boldsymbol j+\boldsymbol k)\).",
      s=A(r"&=\begin{vmatrix}\boldsymbol i&\boldsymbol j&\boldsymbol k\\1&1&0\\0&1&1\end{vmatrix}",r"&=(1-0)\boldsymbol i-(1-0)\boldsymbol j+(1-0)\boldsymbol k=\boxed{\boldsymbol i-\boldsymbol j+\boldsymbol k}")),
 dict(q=r"Find a vector equation of the line through \(A(2,-1,0)\) and \(B(5,1,4)\).",
      s=A(r"\boldsymbol d&=\overrightarrow{AB}=3\boldsymbol i+2\boldsymbol j+4\boldsymbol k",r"\boldsymbol r&=\boxed{2\boldsymbol i-\boldsymbol j+t(3\boldsymbol i+2\boldsymbol j+4\boldsymbol k),\ t\in\mathbb R}")),
],
qs=[
 dict(id="d12q1",sec="5A",kind="drill",tech="TF",q=r"The line \(\ell\) passes through \(A(1,-2,3)\) and is parallel to \(2\boldsymbol i-\boldsymbol j+4\boldsymbol k\).",
  parts=[r"Write a vector equation of \(\ell\).", r"Write its Cartesian equations.", r"Show that \((5,-4,11)\) lies on \(\ell\)."],
  chk=[("Matrix([1,-2,3])+2*Matrix([2,-1,4])","Matrix([5,-4,11])")],
  s=P("a")+A(r"\boldsymbol r&=\boxed{\boldsymbol i-2\boldsymbol j+3\boldsymbol k+t(2\boldsymbol i-\boldsymbol j+4\boldsymbol k)}")+
    P("b")+A(r"&\boxed{\frac{x-1}{2}=\frac{y+2}{-1}=\frac{z-3}{4}}")+
    P("c")+A(r"\frac{5-1}{2}=\frac{-4+2}{-1}&=\frac{11-3}{4}=2")+P(r"All three equal \(t=2\), so the point is on \(\ell\).")),
 dict(id="d12q2",sec="5A",kind="worded",tech="TF",q=r"Find a vector equation of the line through \(A(2,0,-1)\) and \(B(4,3,1)\), and decide whether \(C(8,9,5)\) lies on it.",
  chk=[("Matrix([2,0,-1])+3*Matrix([2,3,2])","Matrix([8,9,5])")],
  s=A(r"\boldsymbol r&=2\boldsymbol i-\boldsymbol k+t(2\boldsymbol i+3\boldsymbol j+2\boldsymbol k)",r"x:\ 2+2t&=8\Rightarrow t=3",r"y:\ 3t&=9\ \checkmark,\quad z:\ -1+2t=5\ \checkmark",r"&\boxed{C\text{ is on the line }(t=3)}")),
 dict(id="d12q3",sec="5A",kind="worded",tech="TF",q=r"The line \(\dfrac{x-1}{2}=\dfrac{y+3}{-1}=\dfrac z3\) crosses the \(xy\)-plane at \(P\) and passes through \(Q\), where \(x=7\). Find \(P\) and \(Q\).",
  chk=[("Matrix([1,-3,0])+3*Matrix([2,-1,3])","Matrix([7,-6,9])")],
  s=A(r"x&=1+2t,\ y=-3-t,\ z=3t",r"z=0:\ t&=0\Rightarrow P(1,-3,0)",r"x=7:\ t&=3\Rightarrow Q(7,-6,9)",r"&\boxed{P(1,-3,0),\ Q(7,-6,9)}")),
 dict(id="d12q4",sec="5B",kind="worded",tech="TF",q=r"Show that the lines \(\boldsymbol r=\boldsymbol i+2\boldsymbol j+3\boldsymbol k+s(\boldsymbol i-\boldsymbol j+2\boldsymbol k)\) and \(\boldsymbol r=-3\boldsymbol j+7\boldsymbol k+t(\boldsymbol i+2\boldsymbol j-\boldsymbol k)\) intersect. Find the point of intersection and the acute angle between the lines.",
  chk=[("solve([1+m-k,2-m-(-3+2*k)],[m,k],dict=True)","[{m:1,k:2}]"),("3+2*1-(7-2)","0"),("abs(Matrix([1,-1,2]).dot(Matrix([1,2,-1])))/(Matrix([1,-1,2]).norm()*Matrix([1,2,-1]).norm())","Rational(1,2)")],
  s=A(r"1+s&=t,\quad2-s=-3+2t,\quad3+2s=7-t",r"2-s&=-3+2(1+s)\Rightarrow s=1,\ t=2&&\text{first two}",r"z:\ 3+2&=7-2\ \checkmark&&\text{third holds}",
      r"\text{point}&=(2,1,5)",r"\cos\theta&=\frac{|1-2-2|}{\sqrt6\sqrt6}=\frac12",r"&\boxed{(2,1,5),\ 60^\circ}")),
 dict(id="d12q5",sec="5B",kind="worded",tech="TF",q=r"Show that the lines \(\boldsymbol r=\boldsymbol i+s(\boldsymbol i+\boldsymbol j)\) and \(\boldsymbol r=\boldsymbol j+\boldsymbol k+t(\boldsymbol j+\boldsymbol k)\) are skew.",
  chk=[("solve([1+m,m-(1+k),0-(1+k)],[m,k])","[]")],
  s=P(r"The directions \((1,1,0)\) and \((0,1,1)\) aren't multiples, so the lines aren't parallel.")+
    A(r"x:\ 1+s&=0\Rightarrow s=-1",r"y:\ s&=1+t\Rightarrow t=-2",r"z:\ 0&=1+t=-1\ \text{✗}")+P(r"No common point and not parallel, so the lines are \(\boxed{\text{skew}}\).")),
 dict(id="d12q6",sec="5C",kind="drill",tech="TF",q=r"Let \(\boldsymbol a=\boldsymbol i+2\boldsymbol j-\boldsymbol k\) and \(\boldsymbol b=3\boldsymbol i+2\boldsymbol k\).",
  parts=[r"Find \(\boldsymbol a\times\boldsymbol b\).", r"Find the area of the parallelogram spanned by \(\boldsymbol a\) and \(\boldsymbol b\).", r"Find a unit vector perpendicular to both."],
  chk=[("Matrix([1,2,-1]).cross(Matrix([3,0,2]))","Matrix([4,-5,-6])"),("Matrix([4,-5,-6]).norm()","sqrt(77)"),("Matrix([4,-5,-6]).dot(Matrix([1,2,-1]))","0")],
  s=P("a")+A(r"&=(2\cdot2-(-1)\cdot0)\boldsymbol i-(1\cdot2-(-1)\cdot3)\boldsymbol j+(1\cdot0-2\cdot3)\boldsymbol k",r"&=\boxed{4\boldsymbol i-5\boldsymbol j-6\boldsymbol k}")+
    P("b")+A(r"|\boldsymbol a\times\boldsymbol b|&=\sqrt{16+25+36}=\boxed{\sqrt{77}}")+
    P("c")+A(r"&\boxed{\tfrac{1}{\sqrt{77}}(4\boldsymbol i-5\boldsymbol j-6\boldsymbol k)}\ \text{(or its negative)}")),
 dict(id="d12q7",sec="5C",kind="worded",tech="TF",q=r"Find the area of the triangle with vertices \(P(1,0,1)\), \(Q(2,2,0)\) and \(R(0,1,3)\).",
  chk=[("Matrix([1,2,-1]).cross(Matrix([-1,1,2])).norm()/2","sqrt(35)/2")],
  s=A(r"\overrightarrow{PQ}&=(1,2,-1),\quad\overrightarrow{PR}=(-1,1,2)",r"\overrightarrow{PQ}\times\overrightarrow{PR}&=(4+1)\boldsymbol i-(2-1)\boldsymbol j+(1+2)\boldsymbol k=5\boldsymbol i-\boldsymbol j+3\boldsymbol k",
      r"\text{Area}&=\tfrac12\sqrt{25+1+9}=\boxed{\tfrac{\sqrt{35}}{2}}")),
 dict(id="d12q8",sec="5C",kind="proof",tech="TF",q=r"Using the component definition, prove that \(\boldsymbol a\cdot(\boldsymbol a\times\boldsymbol b)=0\) and \(\boldsymbol b\times\boldsymbol a=-(\boldsymbol a\times\boldsymbol b)\).",
  chk=[("Matrix([a,b,c]).dot(Matrix([a,b,c]).cross(Matrix([h,k,n])))","0"),("Matrix([h,k,n]).cross(Matrix([a,b,c]))+Matrix([a,b,c]).cross(Matrix([h,k,n]))","Matrix([0,0,0])")],
  s=A(r"\boldsymbol a\times\boldsymbol b&=(a_2b_3-a_3b_2,\ a_3b_1-a_1b_3,\ a_1b_2-a_2b_1)",
      r"\boldsymbol a\cdot(\boldsymbol a\times\boldsymbol b)&=a_1a_2b_3-a_1a_3b_2+a_2a_3b_1-a_2a_1b_3+a_3a_1b_2-a_3a_2b_1=0&&\text{terms cancel in pairs}")+
    P(r"Swapping \(\boldsymbol a\) and \(\boldsymbol b\) swaps the two products in every component, so each component changes sign: \(\boldsymbol b\times\boldsymbol a=-(\boldsymbol a\times\boldsymbol b)\). \(\blacksquare\)")),
 dict(id="d12q9",sec="5C",kind="worded",tech="TF",q=r"The vectors \(\boldsymbol a=\boldsymbol i+2\boldsymbol j\), \(\boldsymbol b=\boldsymbol j+3\boldsymbol k\) and \(\boldsymbol c=2\boldsymbol i+\boldsymbol k\) are edges of a parallelepiped. Its volume is \(|\boldsymbol a\cdot(\boldsymbol b\times\boldsymbol c)|\). Find the volume.",
  chk=[("abs(Matrix([1,2,0]).dot(Matrix([0,1,3]).cross(Matrix([2,0,1]))))","13")],
  s=A(r"\boldsymbol b\times\boldsymbol c&=(1-0)\boldsymbol i-(0-6)\boldsymbol j+(0-2)\boldsymbol k=\boldsymbol i+6\boldsymbol j-2\boldsymbol k",r"\boldsymbol a\cdot(\boldsymbol b\times\boldsymbol c)&=1+12+0=13",r"&\boxed{13\text{ cubic units}}")),
])

# ---------------- Lesson 13: Planes, distances, angles, parametric curves ----------------
W[13] = dict(
summary=r"""
<ul>
<li><b>Planes</b> (5D): through \(A\) with normal \(\boldsymbol n=(a,b,c)\): \(\boldsymbol r\cdot\boldsymbol n=\boldsymbol a\cdot\boldsymbol n\), or \(ax+by+cz=d\). Through three points: take \(\boldsymbol n=\overrightarrow{AB}\times\overrightarrow{AC}\).</li>
<li><b>Distances</b> (5E): from \(P(x_0,y_0,z_0)\) to \(ax+by+cz=d\): \(\dfrac{|ax_0+by_0+cz_0-d|}{\sqrt{a^2+b^2+c^2}}\). Parallel planes: the same formula with any point of one plane.</li>
<li><b>Angles</b> (5E): between two planes, the acute angle between normals. Between a line (direction \(\boldsymbol d\)) and a plane: \(\sin\phi=\dfrac{|\boldsymbol d\cdot\boldsymbol n|}{|\boldsymbol d||\boldsymbol n|}\).</li>
<li><b>Intersections</b> (5E): line and plane, substitute the parametric line into the plane. Two planes meet in a line with direction \(\boldsymbol n_1\times\boldsymbol n_2\); find one point by setting a variable to \(0\).</li>
<li><b>Parametric curves</b> (5F): \(\boldsymbol r(t)=x(t)\boldsymbol i+y(t)\boldsymbol j+z(t)\boldsymbol k\); eliminate \(t\) for the Cartesian form.</li>
</ul>""",
examples=[
 dict(q=r"Find the distance from \(P(1,2,3)\) to the plane \(2x-y+2z=1\).",
      s=A(r"d&=\frac{|2-2+6-1|}{\sqrt{4+1+4}}=\boxed{\tfrac53}")),
 dict(q=r"Find the Cartesian equation of the plane through \((1,0,0)\), \((0,2,0)\) and \((0,0,3)\).",
      s=A(r"\overrightarrow{AB}&=(-1,2,0),\ \overrightarrow{AC}=(-1,0,3)",r"\boldsymbol n&=(6,3,2)",r"6x+3y+2z&=6&&\text{using }(1,0,0)",r"&\boxed{6x+3y+2z=6}")),
],
qs=[
 dict(id="d13q1",sec="5D",kind="drill",tech="TF",q=r"The plane \(\Pi\) passes through \(A(1,2,-1)\) and has normal \(2\boldsymbol i-\boldsymbol j+3\boldsymbol k\).",
  parts=[r"Find the Cartesian equation of \(\Pi\).", r"Decide whether \((0,0,-1)\) and \((3,1,0)\) lie on \(\Pi\)."],
  chk=[("Matrix([1,2,-1]).dot(Matrix([2,-1,3]))","-3"),("Matrix([0,0,-1]).dot(Matrix([2,-1,3]))","-3"),("Matrix([3,1,0]).dot(Matrix([2,-1,3]))","5")],
  s=P("a")+A(r"2x-y+3z&=2-2-3",r"&\boxed{2x-y+3z=-3}")+
    P("b")+A(r"(0,0,-1):&\ 0-0-3=-3\ \checkmark",r"(3,1,0):&\ 6-1+0=5\ne-3")+P(r"\(\boxed{(0,0,-1)\text{ is on }\Pi;\ (3,1,0)\text{ is not}}\)")),
 dict(id="d13q2",sec="5D",kind="worded",tech="TF",q=r"Find the Cartesian equation of the plane through \(A(1,0,2)\), \(B(2,1,0)\) and \(C(0,3,1)\).",
  chk=[("Matrix([1,1,-2]).cross(Matrix([-1,3,-1]))","Matrix([5,3,4])"),("[Matrix(p).dot(Matrix([5,3,4])) for p in ([1,0,2],[2,1,0],[0,3,1])]","[13,13,13]")],
  s=A(r"\overrightarrow{AB}&=(1,1,-2),\quad\overrightarrow{AC}=(-1,3,-1)",r"\boldsymbol n&=\overrightarrow{AB}\times\overrightarrow{AC}=(-1+6)\boldsymbol i-(-1-2)\boldsymbol j+(3+1)\boldsymbol k=(5,3,4)",
      r"5x+3y+4z&=5+0+8",r"&\boxed{5x+3y+4z=13}")+P(r"Check with \(B\): \(10+3+0=13\); with \(C\): \(0+9+4=13\).")),
 dict(id="d13q3",sec="5E",kind="worded",tech="TF",q=r"Find the distance from \(P(2,-1,3)\) to the plane \(2x-y+2z=4\), and the distance between the parallel planes \(2x+y-2z=3\) and \(2x+y-2z=12\).",
  chk=[("abs(4+1+6-4)/Matrix([2,-1,2]).norm()","Rational(7,3)"),("abs(12-3)/Matrix([2,1,-2]).norm()","3")],
  s=A(r"d&=\frac{|4+1+6-4|}{3}=\frac73",r"\text{planes: }d&=\frac{|12-3|}{\sqrt{4+1+4}}=3",r"&\boxed{\tfrac73;\ \ 3}")),
 dict(id="d13q4",sec="5E",kind="worded",tech="CAS",q=r"The line \(\boldsymbol r=\boldsymbol i+\boldsymbol j+t(\boldsymbol i+2\boldsymbol j+2\boldsymbol k)\) meets the plane \(2x-y+2z=7\). Find the point of intersection and the angle between the line and the plane, correct to two decimal places.",
  chk=[("solve(2*(1+m)-(1+2*m)+2*(2*m)-7,m)","[Rational(3,2)]"),("asin(Rational(4,9))*180/pi","26.39")],
  s=A(r"2(1+t)-(1+2t)+2(2t)&=7",r"1+4t&=7\Rightarrow t=\tfrac32",r"\text{point}&=\left(\tfrac52,4,3\right)",
      r"\sin\phi&=\frac{|(1,2,2)\cdot(2,-1,2)|}{3\times3}=\frac49",r"&\boxed{\left(\tfrac52,4,3\right),\ \phi\approx26.39^\circ}")+CAS("sin⁻¹(4/9) (Degree mode)")),
 dict(id="d13q5",sec="5E",kind="worded",tech="TF",q=r"Find a vector equation of the line of intersection of the planes \(x+y+z=3\) and \(x-y+2z=1\).",
  chk=[("Matrix([1,1,1]).cross(Matrix([1,-1,2]))","Matrix([3,-1,-2])"),("solve([x+y-3,x-y-1],[x,y],dict=True)","[{x:2,y:1}]")],
  s=A(r"\boldsymbol d&=\boldsymbol n_1\times\boldsymbol n_2=(2+1)\boldsymbol i-(2-1)\boldsymbol j+(-1-1)\boldsymbol k=(3,-1,-2)",
      r"z=0:\ x+y&=3,\ x-y=1\Rightarrow(2,1,0)",r"\boldsymbol r&=\boxed{2\boldsymbol i+\boldsymbol j+t(3\boldsymbol i-\boldsymbol j-2\boldsymbol k)}")+
    P(r"Check in the second plane: \((2+3t)-(1-t)+2(-2t)=1\).")),
 dict(id="d13q6",sec="5E",kind="worded",tech="CAS",q=r"Find the acute angle between the planes \(x+y+z=3\) and \(x-y+2z=1\), correct to two decimal places.",
  chk=[("acos(Matrix([1,1,1]).dot(Matrix([1,-1,2]))/(Matrix([1,1,1]).norm()*Matrix([1,-1,2]).norm()))*180/pi","61.87")],
  s=A(r"\cos\theta&=\frac{|1-1+2|}{\sqrt3\sqrt6}=\frac{2}{3\sqrt2}=\frac{\sqrt2}{3}",r"&\boxed{\theta\approx61.87^\circ}")+CAS("cos⁻¹(√2/3) (Degree mode)")),
 dict(id="d13q7",sec="5E",kind="worded",tech="TF",q=r"Find the foot of the perpendicular from \(P(3,3,3)\) to the plane \(x+2y+2z=6\), and hence the distance from \(P\) to the plane.",
  chk=[("solve((3+m)+2*(3+2*m)+2*(3+2*m)-6,m)","[-1]"),("Matrix([3,3,3])-Matrix([1,2,2])","Matrix([2,1,1])")],
  s=A(r"\boldsymbol r&=(3,3,3)+t(1,2,2)&&\text{line through }P\text{ along the normal}",r"(3+t)+2(3+2t)+2(3+2t)&=6\Rightarrow15+9t=6\Rightarrow t=-1",r"\text{foot}&=(2,1,1)",
      r"\text{distance}&=|t||\boldsymbol n|=3",r"&\boxed{(2,1,1);\ 3}")),
 dict(id="d13q8",sec="5F",kind="worded",tech="TF",q=r"A particle moves so that \(x=2t\), \(y=4t-t^2\), \(t\ge0\). Find the Cartesian equation of its path and where it returns to the \(x\)-axis.",
  chk=[("expand(2*x-x**2/4-(4*(x/2)-(x/2)**2))","0"),("solve(2*m-m**2/4,m)","[0,8]")],
  s=A(r"t&=\tfrac x2",r"y&=4\cdot\tfrac x2-\tfrac{x^2}{4}=2x-\tfrac{x^2}4",r"y=0:\ x&=0\text{ or }8",r"&\boxed{y=2x-\tfrac{x^2}{4},\ x\ge0;\ \text{returns at }(8,0),\ t=4}")),
 dict(id="d13q9",sec="5F",kind="worded",tech="TF",q=r"A helix is given by \(x=3\cos t\), \(y=3\sin t\), \(z=4t\). Show that it lies on the cylinder \(x^2+y^2=9\), and find the point where \(z=2\pi\) for the first time with \(t\ge0\).",
  chk=[("simplify((3*cos(x))**2+(3*sin(x))**2)","9"),("Matrix([3*cos(pi/2),3*sin(pi/2),4*pi/2])","Matrix([0,3,2*pi])")],
  s=A(r"x^2+y^2&=9\cos^2t+9\sin^2t=9",r"4t&=2\pi\Rightarrow t=\tfrac\pi2",r"&\boxed{(0,3,2\pi)}")),
])

# ---------------- Lesson 14: Chapter 5 review ----------------
W[14] = dict(
summary=r"""<p>Checklist: vector, parametric and Cartesian forms of a line; intersecting, parallel or skew; the cross product and areas; plane equations from a point and normal or from three points; distances from points to planes; angles between lines and planes and between planes; intersections. Technology-free except where marked.</p>""",
examples=[],
qs=[
 dict(id="d14q1",sec="5A",kind="mc",tech="TF",q=r"The line through \((1,2,3)\) parallel to \(2\boldsymbol i-\boldsymbol j+\boldsymbol k\) passes through",
  opts=[r"\((3,3,4)\)",r"\((5,0,5)\)",r"\((2,-1,1)\)",r"\((-1,3,1)\)",r"\((5,4,5)\)"],chk=[("Matrix([1,2,3])+2*Matrix([2,-1,1])","Matrix([5,0,5])"),("Matrix([1,2,3])-Matrix([2,-1,1])","Matrix([-1,3,2])")],
  s=P(r"\(t=2\): \((1+4,2-2,3+2)=(5,0,5)\). (D fails: \(t=-1\) gives \((-1,3,2)\).) \(\boxed{\text{B}}\)")),
 dict(id="d14q2",sec="5C",kind="mc",tech="TF",q=r"\((\boldsymbol i+\boldsymbol j)\times(\boldsymbol j+\boldsymbol k)\) is",
  opts=[r"\(\boldsymbol i+\boldsymbol j+\boldsymbol k\)",r"\(\boldsymbol i-\boldsymbol j+\boldsymbol k\)",r"\(-\boldsymbol i+\boldsymbol j-\boldsymbol k\)",r"\(1\)",r"\(\boldsymbol 0\)"],
  chk=[("Matrix([1,1,0]).cross(Matrix([0,1,1]))","Matrix([1,-1,1])")],s=P(r"\((1\cdot1-0\cdot1,\ 0\cdot0-1\cdot1,\ 1\cdot1-1\cdot0)=(1,-1,1)\). \(\boxed{\text{B}}\)")),
 dict(id="d14q3",sec="5D",kind="mc",tech="TF",q=r"The plane through \((1,1,1)\) perpendicular to the line \(\boldsymbol r=t(\boldsymbol i+2\boldsymbol j-2\boldsymbol k)\) is",
  opts=[r"\(x+2y-2z=1\)",r"\(x+y+z=3\)",r"\(x+2y-2z=0\)",r"\(x+2y-2z=5\)",r"\(2x+y-2z=1\)"],chk=[("Matrix([1,1,1]).dot(Matrix([1,2,-2]))","1")],
  s=P(r"Normal \((1,2,-2)\); \(1+2-2=1\). \(\boxed{\text{A}}\)")),
 dict(id="d14q4",sec="5E",kind="mc",tech="TF",q=r"The distance from the origin to the plane \(2x-3y+6z=14\) is",
  opts=[r"\(14\)",r"\(\frac{14}{5}\)",r"\(7\)",r"\(2\)",r"\(\frac{14}{\sqrt{11}}\)"],chk=[("14/Matrix([2,-3,6]).norm()","2")],
  s=A(r"\frac{|0-14|}{\sqrt{4+9+36}}&=\frac{14}{7}=2")+P(r"\(\boxed{\text{D}}\)")),
 dict(id="d14q5",sec="5B",kind="mc",tech="TF",q=r"The lines \(\boldsymbol r=\boldsymbol i+2\boldsymbol k+s(2\boldsymbol i-\boldsymbol j+\boldsymbol k)\) and \(\boldsymbol r=3\boldsymbol i+\boldsymbol j+t(-4\boldsymbol i+2\boldsymbol j-2\boldsymbol k)\) are",
  opts=[r"the same line",r"parallel and distinct",r"intersecting at one point",r"skew",r"perpendicular"],
  chk=[("Matrix([-4,2,-2])+2*Matrix([2,-1,1])","Matrix([0,0,0])"),("Matrix([2,1,-2]).cross(Matrix([2,-1,1]))","Matrix([-1,-6,-4])")],
  s=P(r"\((-4,2,-2)=-2(2,-1,1)\), so they're parallel. The join of the two base points, \((2,1,-2)\), isn't a multiple of \((2,-1,1)\), so they're different lines. \(\boxed{\text{B}}\)")),
 dict(id="d14q6",sec="5C",kind="mc",tech="TF",q=r"The area of the triangle with vertices \(O\), \((1,0,1)\) and \((0,2,0)\) is",
  opts=[r"\(\sqrt2\)",r"\(2\sqrt2\)",r"\(1\)",r"\(2\)",r"\(\frac{\sqrt2}{2}\)"],chk=[("Matrix([1,0,1]).cross(Matrix([0,2,0])).norm()/2","sqrt(2)")],
  s=A(r"(1,0,1)\times(0,2,0)&=(-2,0,2),\quad|\cdot|=2\sqrt2",r"\text{Area}&=\sqrt2")+P(r"\(\boxed{\text{A}}\)")),
 dict(id="d14q7",sec="5D",kind="worded",tech="TF",q=r"Find the Cartesian equation of the plane containing the line \(\boldsymbol r=\boldsymbol i+\boldsymbol j+\boldsymbol k+t(\boldsymbol i+2\boldsymbol k)\) and the point \((2,3,1)\).",
  chk=[("Matrix([1,0,2]).cross(Matrix([1,2,0]))","Matrix([-4,2,2])"),("[Matrix(p).dot(Matrix([2,-1,-1])) for p in ([1,1,1],[2,3,1],[2,1,3])]","[0,0,0]")],
  s=A(r"\text{in-plane vectors: }&(1,0,2)\text{ and }(2,3,1)-(1,1,1)=(1,2,0)",r"\boldsymbol n&=(1,0,2)\times(1,2,0)=(-4,2,2)\parallel(2,-1,-1)",r"2x-y-z&=2-1-1=0",r"&\boxed{2x-y-z=0}")),
 dict(id="d14q8",sec="5E",kind="ext",tech="CAS",min=15,q=r"The line \(\ell:\ \boldsymbol r=\boldsymbol i-\boldsymbol j+2\boldsymbol k+s(\boldsymbol i+2\boldsymbol j-\boldsymbol k)\) and the plane \(\Pi:\ x+y+z=6\) are given.",
  parts=[r"Find where \(\ell\) meets \(\Pi\).", r"Find the angle between \(\ell\) and \(\Pi\), correct to two decimal places.", r"Find the Cartesian equation of the plane that contains \(\ell\) and is perpendicular to \(\Pi\).", r"Find the exact distance from \(A(1,-1,2)\) to \(\Pi\)."],
  chk=[("solve((1+m)+(-1+2*m)+(2-m)-6,m)","[2]"),("asin(Rational(2,1)/(sqrt(6)*sqrt(3)))*180/pi","28.13"),("Matrix([1,2,-1]).cross(Matrix([1,1,1]))","Matrix([3,-2,-1])"),("Matrix([1,-1,2]).dot(Matrix([3,-2,-1]))","3"),("abs(1-1+2-6)/sqrt(3)","4/sqrt(3)")],
  s=P("a")+A(r"(1+s)+(-1+2s)+(2-s)&=6\Rightarrow2+2s=6\Rightarrow s=2",r"&\boxed{(3,3,0)}")+
    P("b")+A(r"\sin\phi&=\frac{|1+2-1|}{\sqrt6\sqrt3}=\frac{2}{3\sqrt2}",r"&\boxed{\phi\approx28.13^\circ}")+
    P("c")+A(r"\boldsymbol n&=\boldsymbol d\times\boldsymbol n_\Pi=(1,2,-1)\times(1,1,1)=(3,-2,-1)",r"3x-2y-z&=3+2-2=3&&\text{through }(1,-1,2)",r"&\boxed{3x-2y-z=3}")+
    P("d")+A(r"\frac{|1-1+2-6|}{\sqrt3}&=\boxed{\tfrac{4}{\sqrt3}=\tfrac{4\sqrt3}{3}}")+CAS("sin⁻¹(2/(√6·√3)) (Degree mode)")),
 dict(id="d14q9",sec="5E",kind="ext",tech="TF",min=15,q=r"A tetrahedron has vertices \(O(0,0,0)\), \(A(2,0,0)\), \(B(0,3,0)\) and \(C(0,0,6)\).",
  parts=[r"Find the Cartesian equation of the plane \(ABC\).", r"Find the distance from \(O\) to the plane \(ABC\).", r"Find the area of triangle \(ABC\).", r"The volume of a tetrahedron is \(\frac13\times\) base area \(\times\) height. Use parts b and c to find the volume, and check it using base \(OAB\)."],
  chk=[("Matrix([-2,3,0]).cross(Matrix([-2,0,6]))","Matrix([18,12,6])"),("6/sqrt(14)","6/sqrt(14)"),("Matrix([18,12,6]).norm()/2","3*sqrt(14)"),("Rational(1,3)*3*sqrt(14)*6/sqrt(14)","6"),("Rational(1,3)*Rational(1,2)*2*3*6","6")],
  s=P("a")+A(r"\overrightarrow{AB}\times\overrightarrow{AC}&=(-2,3,0)\times(-2,0,6)=(18,12,6)\parallel(3,2,1)",r"3x+2y+z&=6&&\text{through }A",r"&\boxed{3x+2y+z=6}")+
    P("b")+A(r"\frac{|0-6|}{\sqrt{9+4+1}}&=\boxed{\tfrac{6}{\sqrt{14}}}")+
    P("c")+A(r"\tfrac12|(18,12,6)|&=\tfrac12\sqrt{504}=\tfrac12\cdot6\sqrt{14}=\boxed{3\sqrt{14}}")+
    P("d")+A(r"V&=\tfrac13\times3\sqrt{14}\times\tfrac{6}{\sqrt{14}}=\boxed{6}",r"\text{check: }&\tfrac13\times\tfrac12(2)(3)\times6=6\ \checkmark")),
])

# ---------------- Lesson 15: Redo flagged + mixed set, vectors, lines and planes ----------------
W[15] = dict(
summary=r"""<p>Start with the flagged questions listed above: re-attempt each before you look at the solution. Then do the new mixed set below.</p>""",
examples=[],
qs=[
 dict(id="d15q1",sec="4C",kind="worded",tech="TF",q=r"Find the angle between \(\boldsymbol a=2\boldsymbol i-\boldsymbol j+\boldsymbol k\) and \(\boldsymbol b=\boldsymbol i+\boldsymbol j+2\boldsymbol k\).",
  chk=[("Matrix([2,-1,1]).dot(Matrix([1,1,2]))/(Matrix([2,-1,1]).norm()*Matrix([1,1,2]).norm())","Rational(1,2)")],
  s=A(r"\boldsymbol a\cdot\boldsymbol b&=2-1+2=3,\quad|\boldsymbol a|=|\boldsymbol b|=\sqrt6",r"\cos\theta&=\frac36=\frac12",r"&\boxed{\theta=60^\circ}")),
 dict(id="d15q2",sec="4D",kind="worded",tech="TF",q=r"Write \(\boldsymbol a=3\boldsymbol i+4\boldsymbol j\) as the sum of a vector parallel to \(\boldsymbol b=\boldsymbol i+\boldsymbol j\) and a vector perpendicular to \(\boldsymbol b\).",
  chk=[("Rational(7,2)*Matrix([1,1])+Matrix([-Rational(1,2),Rational(1,2)])","Matrix([3,4])"),("Matrix([-Rational(1,2),Rational(1,2)]).dot(Matrix([1,1]))","0")],
  s=A(r"\frac{\boldsymbol a\cdot\boldsymbol b}{\boldsymbol b\cdot\boldsymbol b}\boldsymbol b&=\frac72(\boldsymbol i+\boldsymbol j)",r"\boldsymbol a-\tfrac72(\boldsymbol i+\boldsymbol j)&=-\tfrac12\boldsymbol i+\tfrac12\boldsymbol j",
      r"&\boxed{\boldsymbol a=\tfrac72(\boldsymbol i+\boldsymbol j)+\left(-\tfrac12\boldsymbol i+\tfrac12\boldsymbol j\right)}")),
 dict(id="d15q3",sec="5B",kind="worded",tech="TF",q=r"Find \(m\) so that the lines \(\boldsymbol r=\boldsymbol i+2\boldsymbol j+s(\boldsymbol i+m\boldsymbol j+\boldsymbol k)\) and \(\boldsymbol r=\boldsymbol k+t(\boldsymbol i+\boldsymbol j)\) intersect, and find the point of intersection.",
  chk=[("solve([1+k-t, 2+m*k-t, k-1],[k,t,m],dict=True)","[{k:1,t:2,m:0}]")],
  s=A(r"x:\ 1+s&=t,\quad y:\ 2+ms=t,\quad z:\ s=1",r"s&=1\Rightarrow t=2",r"2+m&=2\Rightarrow m=0",r"&\boxed{m=0,\ \text{meeting at }(2,2,1)}")),
 dict(id="d15q4",sec="5D",kind="worded",tech="TF",q=r"Find the equation of the plane through \((1,2,3)\) parallel to \(2x-y+z=7\), and the distance between the two planes.",
  chk=[("Matrix([1,2,3]).dot(Matrix([2,-1,1]))","3"),("abs(7-3)/Matrix([2,-1,1]).norm()","4/sqrt(6)")],
  s=A(r"2x-y+z&=2-2+3=3",r"d&=\frac{|7-3|}{\sqrt6}=\frac{4}{\sqrt6}=\frac{2\sqrt6}{3}",r"&\boxed{2x-y+z=3;\ \tfrac{2\sqrt6}{3}}")),
 dict(id="d15q5",sec="5C",kind="worded",tech="TF",q=r"Show that \(A(1,2,3)\), \(B(2,4,1)\), \(C(3,1,2)\) and \(D(2,-1,4)\) are the vertices of a parallelogram \(ABCD\), and find its area.",
  chk=[("Matrix([2,4,1])-Matrix([1,2,3])-(Matrix([3,1,2])-Matrix([2,-1,4]))","Matrix([0,0,0])"),("Matrix([1,2,-2]).cross(Matrix([1,-3,1])).norm()","5*sqrt(2)")],
  s=A(r"\overrightarrow{AB}&=(1,2,-2),\quad\overrightarrow{DC}=(1,2,-2)=\overrightarrow{AB}")+P(r"One pair of opposite sides is equal and parallel, so \(ABCD\) is a parallelogram.")+
    A(r"\overrightarrow{AD}&=(1,-3,1)",r"\overrightarrow{AB}\times\overrightarrow{AD}&=(2-6)\boldsymbol i-(1+2)\boldsymbol j+(-3-2)\boldsymbol k=(-4,-3,-5)",r"\text{Area}&=\sqrt{16+9+25}=\boxed{5\sqrt2}")),
])
