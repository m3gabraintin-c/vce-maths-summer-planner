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
  s=P(r"<b>a.</b>")+
    A(r"2\boldsymbol a-\boldsymbol b&=(4-1)\boldsymbol i+(-2-3)\boldsymbol j+(4+1)\boldsymbol k",
      r"&=\boxed{3\boldsymbol i-5\boldsymbol j+5\boldsymbol k}")+
    P(r"<b>b.</b>")+
    A(r"|\boldsymbol a|&=\sqrt{4+1+4}=\boxed{3}")+
    P(r"<b>c.</b>")+
    A(r"|\boldsymbol b|&=\sqrt{1+9+1}=\sqrt{11}",
      r"\hat{\boldsymbol b}&=\boxed{\tfrac{1}{\sqrt{11}}(\boldsymbol i+3\boldsymbol j-\boldsymbol k)}")),
 dict(id="d9q2",sec="4A",kind="worded",tech="TF",q=r"The points \(A(1,2,-1)\) and \(B(3,-1,4)\) are given. Find \(\overrightarrow{AB}\), the distance \(AB\) and the midpoint of \(AB\).",
  chk=[("Matrix([3,-1,4])-Matrix([1,2,-1])","Matrix([2,-3,5])"),("Matrix([2,-3,5]).norm()","sqrt(38)"),("(Matrix([3,-1,4])+Matrix([1,2,-1]))/2","Matrix([2,Rational(1,2),Rational(3,2)])")],
  s=A(r"\overrightarrow{AB}&=\boldsymbol b-\boldsymbol a",
      r"&=2\boldsymbol i-3\boldsymbol j+5\boldsymbol k",
      r"AB&=\sqrt{4+9+25}=\sqrt{38}",
      r"M&=\tfrac12(\boldsymbol a+\boldsymbol b)",
      r"&=\left(2,\tfrac12,\tfrac32\right)")+
    P(r"\(\boxed{2\boldsymbol i-3\boldsymbol j+5\boldsymbol k;\ \sqrt{38};\ \left(2,\tfrac12,\tfrac32\right)}\)")),
 dict(id="d9q3",sec="4A",kind="worded",tech="TF",q=r"Find \(m\) so that \(\boldsymbol a=2\boldsymbol i+m\boldsymbol j-3\boldsymbol k\) is parallel to \(\boldsymbol b=-4\boldsymbol i+6\boldsymbol j+6\boldsymbol k\).",
  chk=[("-2*Matrix([2,-3,-3])","Matrix([-4,6,6])")],
  s=P(r"Parallel vectors are multiples of each other, so let \(\boldsymbol b=\lambda\boldsymbol a\).")+
    A(r"-4&=2\lambda&&\text{$\boldsymbol i$ components}",
      r"\lambda&=-2",
      r"6&=-3\lambda&&\text{$\boldsymbol k$ components}",
      r"-3(-2)&=6&&\text{consistent}",
      r"6&=\lambda m&&\text{$\boldsymbol j$ components}",
      r"6&=-2m",
      r"&\boxed{m=-3}")),
 dict(id="d9q4",sec="4B",kind="worded",tech="TF",q=r"Resolving vectors in the plane.",
  parts=[r"A force of \(20\) N acts at \(30^\circ\) above the positive \(x\)-direction. Write it in \(\boldsymbol i,\boldsymbol j\) form.", r"Find the magnitude and direction of \(5\boldsymbol i-5\sqrt3\boldsymbol j\)."],
  chk=[("20*cos(pi/6)","10*sqrt(3)"),("20*sin(pi/6)","10"),("Matrix([5,-5*sqrt(3)]).norm()","10"),("atan(-5*sqrt(3)/5)","-pi/3")],
  s=P(r"<b>a.</b>")+
    A(r"\boldsymbol F&=20\cos30^\circ\,\boldsymbol i+20\sin30^\circ\,\boldsymbol j&&\text{resolve into components}",
      r"&=20\times\tfrac{\sqrt3}2\,\boldsymbol i+20\times\tfrac12\,\boldsymbol j",
      r"&=\boxed{10\sqrt3\,\boldsymbol i+10\boldsymbol j}")+
    P(r"<b>b.</b>")+
    A(r"|\boldsymbol v|&=\sqrt{5^2+(5\sqrt3)^2}",
      r"&=\sqrt{25+75}",
      r"&=10",
      r"\tan\theta&=\frac{-5\sqrt3}5",
      r"&=-\sqrt3")+
    P(r"The \(\boldsymbol i\) component is positive and the \(\boldsymbol j\) component is negative, so the vector is in the fourth quadrant.")+
    P(r"\(\boxed{10,\ \text{at }60^\circ\text{ below the positive }x\text{-direction}}\)")),
 dict(id="d9q5",sec="4B",kind="worded",tech="CAS",q=r"Find the angles that \(\boldsymbol a=2\boldsymbol i-\boldsymbol j+2\boldsymbol k\) makes with the \(x\)-, \(y\)- and \(z\)-axes, correct to two decimal places.",
  chk=[("acos(Rational(2,3))*180/pi","48.19"),("acos(-Rational(1,3))*180/pi","109.47")],
  s=A(r"|\boldsymbol a|&=\sqrt{4+1+4}",
      r"&=3")+
    P(r"Each direction cosine is a component divided by \(|\boldsymbol a|\).")+
    A(r"\cos\alpha&=\tfrac23",
      r"\cos\beta&=-\tfrac13",
      r"\cos\gamma&=\tfrac23")+
    P(r"\(\boxed{\alpha=\gamma\approx48.19^\circ,\ \beta\approx109.47^\circ}\)")+
    CAS("cos⁻¹(2/3), cos⁻¹(−1/3) (Degree mode)")),
 dict(id="d9q6",sec="4C",kind="drill",tech="TF",q=r"Let \(\boldsymbol a=\boldsymbol i+2\boldsymbol j-2\boldsymbol k\) and \(\boldsymbol b=3\boldsymbol i-\boldsymbol j+\boldsymbol k\).",
  parts=[r"Find \(\boldsymbol a\cdot\boldsymbol b\).", r"Find the exact value of the cosine of the angle between them, and say whether the angle is acute or obtuse."],
  chk=[("Matrix([1,2,-2]).dot(Matrix([3,-1,1]))","-1"),("-1/(Matrix([1,2,-2]).norm()*Matrix([3,-1,1]).norm())","-1/(3*sqrt(11))")],
  s=P(r"<b>a.</b>")+
    A(r"\boldsymbol a\cdot\boldsymbol b&=(1)(3)+(2)(-1)+(-2)(1)",
      r"&=3-2-2",
      r"&=\boxed{-1}")+
    P(r"<b>b.</b>")+
    A(r"|\boldsymbol a|&=\sqrt{1+4+4}",
      r"&=3",
      r"|\boldsymbol b|&=\sqrt{9+1+1}",
      r"&=\sqrt{11}",
      r"\cos\theta&=\frac{\boldsymbol a\cdot\boldsymbol b}{|\boldsymbol a||\boldsymbol b|}",
      r"&=\frac{-1}{3\sqrt{11}}",
      r"&=\boxed{-\tfrac{\sqrt{11}}{33}}")+
    P(r"\(\cos\theta\) is negative, so the angle is obtuse.")),
 dict(id="d9q7",sec="4C",kind="worded",tech="TF",q=r"Find \(m\) such that \(2\boldsymbol i+m\boldsymbol j+\boldsymbol k\) is perpendicular to \(m\boldsymbol i-3\boldsymbol j+4\boldsymbol k\).",
  chk=[("solve(2*m-3*m+4,m)","[4]")],
  s=A(r"(2)(m)+(m)(-3)+(1)(4)&=0&&\text{perpendicular: dot product is zero}",
      r"2m-3m+4&=0",
      r"-m+4&=0",
      r"m&=\boxed{4}")),
 dict(id="d9q8",sec="4C",kind="proof",tech="TF",q=r"Prove that \(|\boldsymbol a+\boldsymbol b|^2-|\boldsymbol a-\boldsymbol b|^2=4\,\boldsymbol a\cdot\boldsymbol b\). Hence show that if \(|\boldsymbol a+\boldsymbol b|=|\boldsymbol a-\boldsymbol b|\) for non-zero \(\boldsymbol a,\boldsymbol b\), then \(\boldsymbol a\perp\boldsymbol b\).",
  chk=[("expand((Matrix([a,b,c])+Matrix([h,k,n])).dot(Matrix([a,b,c])+Matrix([h,k,n]))-(Matrix([a,b,c])-Matrix([h,k,n])).dot(Matrix([a,b,c])-Matrix([h,k,n])))","4*(a*h+b*k+c*n)")],
  s=A(r"|\boldsymbol a+\boldsymbol b|^2&=(\boldsymbol a+\boldsymbol b)\cdot(\boldsymbol a+\boldsymbol b)",
      r"&=|\boldsymbol a|^2+2\boldsymbol a\cdot\boldsymbol b+|\boldsymbol b|^2",
      r"|\boldsymbol a-\boldsymbol b|^2&=(\boldsymbol a-\boldsymbol b)\cdot(\boldsymbol a-\boldsymbol b)",
      r"&=|\boldsymbol a|^2-2\boldsymbol a\cdot\boldsymbol b+|\boldsymbol b|^2",
      r"|\boldsymbol a+\boldsymbol b|^2-|\boldsymbol a-\boldsymbol b|^2&=4\,\boldsymbol a\cdot\boldsymbol b&&\text{subtract}")+
    P(r"as required.")+
    P(r"If \(|\boldsymbol a+\boldsymbol b|=|\boldsymbol a-\boldsymbol b|\), the left side is \(0\).")+
    A(r"4\,\boldsymbol a\cdot\boldsymbol b&=0",
      r"\boldsymbol a\cdot\boldsymbol b&=0")+
    P(r"Neither vector is zero, so \(\boldsymbol a\perp\boldsymbol b\). (Geometrically: a parallelogram with equal diagonals is a rectangle.) \(\blacksquare\)")),
 dict(id="d9q9",sec="4C",kind="worded",tech="CAS",q=r"Find \(\angle ABC\) for \(A(1,0,2)\), \(B(2,1,0)\) and \(C(0,3,1)\), correct to two decimal places.",
  chk=[("acos(Matrix([-1,-1,2]).dot(Matrix([-2,2,1]))/(Matrix([-1,-1,2]).norm()*Matrix([-2,2,1]).norm()))*180/pi","74.21")],
  s=A(r"\overrightarrow{BA}&=-\boldsymbol i-\boldsymbol j+2\boldsymbol k",
      r"\overrightarrow{BC}&=-2\boldsymbol i+2\boldsymbol j+\boldsymbol k&&\text{both from }B",
      r"\overrightarrow{BA}\cdot\overrightarrow{BC}&=2-2+2=2",
      r"\cos\angle ABC&=\frac{2}{\sqrt6\times3}",
      r"&\boxed{\angle ABC\approx74.21^\circ}")+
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
  s=P(r"<b>a.</b>")+
    A(r"\boldsymbol a\cdot\boldsymbol b&=(2)(1)+(1)(-1)+(-2)(1)",
      r"&=-1",
      r"|\boldsymbol b|&=\sqrt{1+1+1}",
      r"&=\sqrt3",
      r"\boldsymbol a\cdot\hat{\boldsymbol b}&=\frac{\boldsymbol a\cdot\boldsymbol b}{|\boldsymbol b|}&&\text{scalar resolute}",
      r"&=\boxed{-\tfrac{1}{\sqrt3}}")+
    P(r"<b>b.</b>")+
    A(r"\frac{\boldsymbol a\cdot\boldsymbol b}{\boldsymbol b\cdot\boldsymbol b}\,\boldsymbol b&=\frac{-1}{3}(\boldsymbol i-\boldsymbol j+\boldsymbol k)&&\text{vector resolute}",
      r"&=\boxed{-\tfrac13\boldsymbol i+\tfrac13\boldsymbol j-\tfrac13\boldsymbol k}")+
    P(r"<b>c.</b>")+
    P(r"Subtract the parallel part from \(\boldsymbol a\).")+
    A(r"\boldsymbol a-\left(-\tfrac13\boldsymbol i+\tfrac13\boldsymbol j-\tfrac13\boldsymbol k\right)&=\left(2+\tfrac13\right)\boldsymbol i+\left(1-\tfrac13\right)\boldsymbol j+\left(-2+\tfrac13\right)\boldsymbol k",
      r"&=\boxed{\tfrac73\boldsymbol i+\tfrac23\boldsymbol j-\tfrac53\boldsymbol k}")+
    P(r"Check: \(\left(\tfrac73,\tfrac23,-\tfrac53\right)\cdot(1,-1,1)=\tfrac{7-2-5}{3}=0\).")),
 dict(id="d10q2",sec="4D",kind="worded",tech="TF",q=r"Find the distance from \(P(3,1,2)\) to the line through the origin in the direction of \(\boldsymbol d=\boldsymbol i+2\boldsymbol j+2\boldsymbol k\).",
  chk=[("sqrt(Matrix([3,1,2]).norm()**2-(Matrix([3,1,2]).dot(Matrix([1,2,2]))/3)**2)","sqrt(5)")],
  s=A(r"\overrightarrow{OP}\cdot\hat{\boldsymbol d}&=\frac{3+2+4}{3}=3&&\text{length along the line}",
      r"|\overrightarrow{OP}|^2&=9+1+4",
      r"&=14",
      r"\text{distance}&=\sqrt{14-3^2}&&\text{Pythagoras}",
      r"&=\boxed{\sqrt5}")),
 dict(id="d10q3",sec="4D",kind="worded",tech="TF",q=r"A force \(\boldsymbol F=3\boldsymbol i+4\boldsymbol j-\boldsymbol k\) newtons moves an object from \(A(1,0,2)\) to \(B(4,2,0)\) (in metres). Find the work done, and the component of the force in the direction of motion.",
  chk=[("Matrix([3,4,-1]).dot(Matrix([3,2,-2]))","19"),("Matrix([3,4,-1]).dot(Matrix([3,2,-2]))/Matrix([3,2,-2]).norm()","19/sqrt(17)")],
  s=A(r"\boldsymbol d&=\overrightarrow{AB}=3\boldsymbol i+2\boldsymbol j-2\boldsymbol k",
      r"W&=\boldsymbol F\cdot\boldsymbol d",
      r"&=9+8+2",
      r"&=19\text{ J}",
      r"\boldsymbol F\cdot\hat{\boldsymbol d}&=\frac{19}{\sqrt{17}}\text{ N}")+
    P(r"\(\boxed{19\text{ J};\ \tfrac{19}{\sqrt{17}}\approx4.61\text{ N}}\)")),
 dict(id="d10q4",sec="4E",kind="worded",tech="TF",q=r"Show that \(A(1,2,3)\), \(B(3,6,1)\) and \(C(4,8,0)\) are collinear, and find the ratio \(AB:BC\).",
  chk=[("Matrix([3,6,-3])-Rational(3,2)*Matrix([2,4,-2])","Matrix([0,0,0])"),("Matrix([2,4,-2]).norm()/Matrix([1,2,-1]).norm()","2")],
  s=A(r"\overrightarrow{AB}&=2\boldsymbol i+4\boldsymbol j-2\boldsymbol k",
      r"\overrightarrow{AC}&=3\boldsymbol i+6\boldsymbol j-3\boldsymbol k",
      r"&=\tfrac32\overrightarrow{AB}")+
    P(r"\(\overrightarrow{AC}\) is a multiple of \(\overrightarrow{AB}\) and they share the point \(A\), so \(A\), \(B\) and \(C\) are collinear, as required.")+
    A(r"\overrightarrow{BC}&=\overrightarrow{AC}-\overrightarrow{AB}",
      r"&=\boldsymbol i+2\boldsymbol j-\boldsymbol k",
      r"&=\tfrac12\overrightarrow{AB}")+
    P(r"So \(BC\) is half of \(AB\).")+
    A(r"&\boxed{AB:BC=2:1}")),
 dict(id="d10q5",sec="4E",kind="worded",tech="TF",q=r"Show that \(\boldsymbol a=\boldsymbol i+2\boldsymbol j-\boldsymbol k\), \(\boldsymbol b=2\boldsymbol i-\boldsymbol j+3\boldsymbol k\) and \(\boldsymbol c=4\boldsymbol i+3\boldsymbol j+\boldsymbol k\) are linearly dependent by writing \(\boldsymbol c\) in terms of \(\boldsymbol a\) and \(\boldsymbol b\).",
  chk=[("2*Matrix([1,2,-1])+Matrix([2,-1,3])","Matrix([4,3,1])")],
  s=P(r"Let \(\boldsymbol c=\alpha\boldsymbol a+\beta\boldsymbol b\) and match components.")+
    A(r"\alpha+2\beta&=4&&\text{$\boldsymbol i$}",
      r"2\alpha-\beta&=3&&\text{$\boldsymbol j$}",
      r"-\alpha+3\beta&=1&&\text{$\boldsymbol k$}")+
    P(r"From the first equation, \(\alpha=4-2\beta\). Substitute into the second.")+
    A(r"2(4-2\beta)-\beta&=3",
      r"8-5\beta&=3",
      r"\beta&=1",
      r"\alpha&=2",
      r"-2+3(1)&=1&&\text{third equation holds}",
      r"&\boxed{\boldsymbol c=2\boldsymbol a+\boldsymbol b}")+
    P(r"\(\boldsymbol c\) is a linear combination of \(\boldsymbol a\) and \(\boldsymbol b\), so the three vectors are linearly dependent, as required.")),
 dict(id="d10q6",sec="4E",kind="worded",tech="TF",q=r"Find \(m\) so that \(A(1,1,1)\), \(B(2,3,m)\) and \(C(4,7,7)\) are collinear.",
  chk=[("solve(Eq(3*(m-1),6),m)","[3]")],
  s=A(r"\overrightarrow{AB}&=\boldsymbol i+2\boldsymbol j+(m-1)\boldsymbol k",
      r"\overrightarrow{AC}&=3\boldsymbol i+6\boldsymbol j+6\boldsymbol k")+
    P(r"The points are collinear when \(\overrightarrow{AC}=\lambda\overrightarrow{AB}\). The \(\boldsymbol i\) and \(\boldsymbol j\) components give \(\lambda=3\).")+
    A(r"6&=3(m-1)&&\text{$\boldsymbol k$ components}",
      r"2&=m-1",
      r"&\boxed{m=3}")),
 dict(id="d10q7",sec="4F",kind="proof",tech="TF",q=r"\(OABC\) is a parallelogram with \(\overrightarrow{OA}=\boldsymbol a\) and \(\overrightarrow{OC}=\boldsymbol c\). Prove that if its diagonals are equal in length then it is a rectangle.",
  chk=[("expand((Matrix([a,b,0])+Matrix([h,k,0])).dot(Matrix([a,b,0])+Matrix([h,k,0]))-(Matrix([a,b,0])-Matrix([h,k,0])).dot(Matrix([a,b,0])-Matrix([h,k,0])))","4*(a*h+b*k)")],
  s=A(r"\overrightarrow{OB}&=\boldsymbol a+\boldsymbol c",
      r"\overrightarrow{CA}&=\boldsymbol a-\boldsymbol c",
      r"|\boldsymbol a+\boldsymbol c|^2&=|\boldsymbol a-\boldsymbol c|^2",
      r"|\boldsymbol a|^2+2\boldsymbol a\cdot\boldsymbol c+|\boldsymbol c|^2&=|\boldsymbol a|^2-2\boldsymbol a\cdot\boldsymbol c+|\boldsymbol c|^2",
      r"\boldsymbol a\cdot\boldsymbol c&=0")+
    P(r"So \(OA\perp OC\): a parallelogram with a right angle is a rectangle. \(\blacksquare\)")),
 dict(id="d10q8",sec="4F",kind="proof",tech="TF",q=r"Prove that the line joining the midpoints of two sides of a triangle is parallel to the third side and half its length.",
  s=P(r"Let the triangle be \(OAB\) with \(\overrightarrow{OA}=\boldsymbol a\), \(\overrightarrow{OB}=\boldsymbol b\), and let \(M\), \(N\) be the midpoints of \(OA\) and \(OB\).")+
    A(r"\overrightarrow{MN}&=\overrightarrow{ON}-\overrightarrow{OM}",
      r"&=\tfrac12\boldsymbol b-\tfrac12\boldsymbol a",
      r"&=\tfrac12(\boldsymbol b-\boldsymbol a)",
      r"&=\tfrac12\overrightarrow{AB}")+
    P(r"\(\overrightarrow{MN}\) is a positive multiple of \(\overrightarrow{AB}\), so \(MN\parallel AB\), and \(MN=\tfrac12AB\). \(\blacksquare\)")),
 dict(id="d10q9",sec="4F",kind="proof",tech="TF",q=r"Use vectors to prove that an angle inscribed in a semicircle is a right angle.",
  chk=[("expand((Matrix([h,k,0])-Matrix([a,b,0])).dot(Matrix([h,k,0])+Matrix([a,b,0])))","h**2+k**2-a**2-b**2")],
  s=P(r"Let \(O\) be the centre, \(AB\) a diameter with \(\overrightarrow{OA}=\boldsymbol a\), \(\overrightarrow{OB}=-\boldsymbol a\), and \(C\) on the circle with \(\overrightarrow{OC}=\boldsymbol c\), \(|\boldsymbol c|=|\boldsymbol a|\).")+
    A(r"\overrightarrow{AC}\cdot\overrightarrow{BC}&=(\boldsymbol c-\boldsymbol a)\cdot(\boldsymbol c+\boldsymbol a)",
      r"&=|\boldsymbol c|^2-|\boldsymbol a|^2",
      r"&=0")+
    P(r"So \(AC\perp BC\) and \(\angle ACB=90^\circ\). \(\blacksquare\)")),
])

# ---------------- Lesson 11: Chapter 4 review ----------------
W[11] = dict(
summary=r"""<p>Checklist: magnitude and unit vectors; parallel means a scalar multiple; angle from the scalar product; scalar and vector resolutes; collinearity and linear dependence; a vector proof set up from position vectors. Technology-free except where marked.</p>""",
examples=[],
qs=[
 dict(id="d11q1",sec="4A",kind="mc",tech="TF",q=r"\(|2\boldsymbol i-3\boldsymbol j+6\boldsymbol k|\) is equal to",
  opts=[r"\(5\)",r"\(7\)",r"\(11\)",r"\(\sqrt{11}\)",r"\(49\)"],chk=[("Matrix([2,-3,6]).norm()","7")],
  s=A(r"|2\boldsymbol i-3\boldsymbol j+6\boldsymbol k|&=\sqrt{2^2+(-3)^2+6^2}",
      r"&=\sqrt{49}",
      r"&=7")+
    P(r"\(\boxed{\text{B}}\)")),
 dict(id="d11q2",sec="4A",kind="mc",tech="TF",q=r"A unit vector parallel to \(4\boldsymbol i-3\boldsymbol j\) is",
  opts=[r"\(4\boldsymbol i-3\boldsymbol j\)",r"\(\frac17(4\boldsymbol i-3\boldsymbol j)\)",r"\(\frac15(4\boldsymbol i-3\boldsymbol j)\)",r"\(\frac15(3\boldsymbol i+4\boldsymbol j)\)",r"\(\frac{1}{25}(4\boldsymbol i-3\boldsymbol j)\)"],
  chk=[("Matrix([4,-3]).norm()","5")],s=P(r"Divide the vector by its magnitude.")+
    A(r"|4\boldsymbol i-3\boldsymbol j|&=\sqrt{16+9}",
      r"&=5",
      r"\text{unit vector}&=\tfrac15(4\boldsymbol i-3\boldsymbol j)")+
    P(r"(D is a unit vector too, but it's perpendicular to \(4\boldsymbol i-3\boldsymbol j\).)")+
    P(r"\(\boxed{\text{C}}\)")),
 dict(id="d11q3",sec="4C",kind="mc",tech="TF",q=r"If \(\boldsymbol a=\boldsymbol i-2\boldsymbol j+3\boldsymbol k\) and \(\boldsymbol b=2\boldsymbol i+\boldsymbol j-\boldsymbol k\), then \(\boldsymbol a\cdot\boldsymbol b\) is",
  opts=[r"\(-3\)",r"\(3\)",r"\(-1\)",r"\(7\)",r"\(2\boldsymbol i-2\boldsymbol j-3\boldsymbol k\)"],chk=[("Matrix([1,-2,3]).dot(Matrix([2,1,-1]))","-3")],
  s=A(r"\boldsymbol a\cdot\boldsymbol b&=(1)(2)+(-2)(1)+(3)(-1)",
      r"&=2-2-3",
      r"&=-3")+
    P(r"\(\boxed{\text{A}}\)")),
 dict(id="d11q4",sec="4D",kind="mc",tech="TF",q=r"The scalar resolute of \(\boldsymbol a=2\boldsymbol i-\boldsymbol j+2\boldsymbol k\) in the direction of \(\boldsymbol b=\boldsymbol i+2\boldsymbol j+2\boldsymbol k\) is",
  opts=[r"\(4\)",r"\(\frac49\)",r"\(\frac43\)",r"\(\frac{4}{9}(\boldsymbol i+2\boldsymbol j+2\boldsymbol k)\)",r"\(\frac34\)"],chk=[("Matrix([2,-1,2]).dot(Matrix([1,2,2]))/Matrix([1,2,2]).norm()","Rational(4,3)")],
  s=A(r"\boldsymbol a\cdot\boldsymbol b&=2-2+4",
      r"&=4",
      r"|\boldsymbol b|&=\sqrt{1+4+4}",
      r"&=3",
      r"\frac{\boldsymbol a\cdot\boldsymbol b}{|\boldsymbol b|}&=\frac43")+
    P(r"\(\boxed{\text{C}}\)")),
 dict(id="d11q5",sec="4C",kind="mc",tech="TF",q=r"The vectors \(m\boldsymbol i+2\boldsymbol j-\boldsymbol k\) and \(m\boldsymbol i+m\boldsymbol j+3\boldsymbol k\) are perpendicular when \(m\) equals",
  opts=[r"\(1\) only",r"\(-3\) only",r"\(1\) or \(-3\)",r"\(-1\) or \(3\)",r"\(3\) only"],chk=[("solve(m**2+2*m-3,m)","[-3,1]")],
  s=A(r"(m)(m)+(2)(m)+(-1)(3)&=0&&\text{dot product is zero}",
      r"m^2+2m-3&=0",
      r"(m+3)(m-1)&=0",
      r"m&=-3\ \text{or}\ m=1")+
    P(r"\(\boxed{\text{C}}\)")),
 dict(id="d11q6",sec="4E",kind="mc",tech="TF",q=r"The points \((1,t)\), \((2,5)\) and \((4,11)\) are collinear when \(t\) equals",
  opts=[r"\(1\)",r"\(2\)",r"\(3\)",r"\(-1\)",r"\(8\)"],chk=[("solve(Eq(5-m,Rational(11-5,4-2)),m)","[2]")],
  s=P(r"Collinear points give equal gradients.")+
    A(r"\frac{11-5}{4-2}&=3&&\text{from $(2,5)$ to $(4,11)$}",
      r"\frac{5-t}{2-1}&=3&&\text{from $(1,t)$ to $(2,5)$}",
      r"t&=2")+
    P(r"\(\boxed{\text{B}}\)")),
 dict(id="d11q7",sec="4C",kind="worded",tech="TF",q=r"Find the angle between \(\boldsymbol i+\boldsymbol j\) and \(\boldsymbol i+\boldsymbol j+\sqrt2\boldsymbol k\).",
  chk=[("Matrix([1,1,0]).dot(Matrix([1,1,sqrt(2)]))/(Matrix([1,1,0]).norm()*Matrix([1,1,sqrt(2)]).norm())","1/sqrt(2)")],
  s=A(r"\boldsymbol a\cdot\boldsymbol b&=1+1+0",
      r"&=2",
      r"|\boldsymbol a|&=\sqrt{1+1}",
      r"&=\sqrt2",
      r"|\boldsymbol b|&=\sqrt{1+1+2}",
      r"&=2",
      r"\cos\theta&=\frac{\boldsymbol a\cdot\boldsymbol b}{|\boldsymbol a||\boldsymbol b|}",
      r"&=\frac{2}{2\sqrt2}",
      r"&=\frac1{\sqrt2}",
      r"&\boxed{\theta=45^\circ}")),
 dict(id="d11q8",sec="4F",kind="ext",tech="TF",min=15,q=r"\(OABC\) is a parallelogram with \(\overrightarrow{OA}=\boldsymbol a\) and \(\overrightarrow{OC}=\boldsymbol c\). \(M\) is the midpoint of \(AB\). The line \(OM\) meets the diagonal \(AC\) at \(P\).",
  parts=[r"Write \(\overrightarrow{OM}\) and \(\overrightarrow{AC}\) in terms of \(\boldsymbol a\) and \(\boldsymbol c\).", r"Let \(\overrightarrow{OP}=\lambda\overrightarrow{OM}\) and \(\overrightarrow{AP}=\mu\overrightarrow{AC}\). Find \(\lambda\) and \(\mu\).", r"Find the ratio \(OP:PM\)."],
  chk=[("solve([m-(1-k),m/2-k],[m,k],dict=True)","[{m:Rational(2,3),k:Rational(1,3)}]")],
  s=P(r"<b>a.</b>")+
    A(r"\overrightarrow{AB}&=\overrightarrow{OC}&&\text{opposite sides of a parallelogram}",
      r"&=\boldsymbol c",
      r"\overrightarrow{OM}&=\overrightarrow{OA}+\tfrac12\overrightarrow{AB}",
      r"&=\boldsymbol a+\tfrac12\boldsymbol c",
      r"\overrightarrow{AC}&=\overrightarrow{OC}-\overrightarrow{OA}",
      r"&=\boldsymbol c-\boldsymbol a")+
    P(r"<b>b.</b>")+
    P(r"Write \(\overrightarrow{OP}\) in two ways.")+
    A(r"\overrightarrow{OP}&=\lambda\boldsymbol a+\tfrac\lambda2\boldsymbol c&&\text{along $OM$}",
      r"\overrightarrow{OP}&=\overrightarrow{OA}+\mu\overrightarrow{AC}",
      r"&=\boldsymbol a+\mu(\boldsymbol c-\boldsymbol a)",
      r"&=(1-\mu)\boldsymbol a+\mu\boldsymbol c&&\text{along $AC$}")+
    P(r"\(\boldsymbol a\) and \(\boldsymbol c\) aren't parallel, so the coefficients must match.")+
    A(r"\lambda&=1-\mu&&\text{coefficients of $\boldsymbol a$}",
      r"\tfrac\lambda2&=\mu&&\text{coefficients of $\boldsymbol c$}",
      r"\lambda&=1-\tfrac\lambda2&&\text{substitute}",
      r"\tfrac32\lambda&=1",
      r"&\boxed{\lambda=\tfrac23,\ \mu=\tfrac13}")+
    P(r"<b>c.</b>")+
    A(r"OP&=\tfrac23OM&&\text{part b}",
      r"PM&=\tfrac13OM",
      r"&\boxed{OP:PM=2:1}")),
 dict(id="d11q9",sec="4D",kind="ext",tech="CAS",min=15,q=r"Triangle \(ABC\) has vertices \(A(2,1,-1)\), \(B(3,3,1)\) and \(C(4,0,1)\).",
  parts=[r"Find \(\overrightarrow{AB}\) and \(\overrightarrow{AC}\).", r"Find \(\angle BAC\) correct to two decimal places.", r"Find the exact area of the triangle.", r"Find the coordinates of the foot of the perpendicular from \(C\) to the line \(AB\)."],
  chk=[("acos(Rational(4,9))*180/pi","63.61"),("Rational(1,2)*3*3*sqrt(1-Rational(16,81))","sqrt(65)/2"),("Matrix([2,1,-1])+Rational(4,9)*Matrix([1,2,2])","Matrix([Rational(22,9),Rational(17,9),-Rational(1,9)])")],
  s=P(r"<b>a.</b>")+
    A(r"\overrightarrow{AB}&=(3-2)\boldsymbol i+(3-1)\boldsymbol j+(1+1)\boldsymbol k",
      r"&=\boldsymbol i+2\boldsymbol j+2\boldsymbol k",
      r"\overrightarrow{AC}&=(4-2)\boldsymbol i+(0-1)\boldsymbol j+(1+1)\boldsymbol k",
      r"&=2\boldsymbol i-\boldsymbol j+2\boldsymbol k")+
    P(r"<b>b.</b>")+
    A(r"\cos\angle BAC&=\frac{\overrightarrow{AB}\cdot\overrightarrow{AC}}{|\overrightarrow{AB}||\overrightarrow{AC}|}",
      r"&=\frac{2-2+4}{3\times3}",
      r"&=\frac49",
      r"&\boxed{\angle BAC\approx63.61^\circ}")+
    P(r"<b>c.</b>")+
    A(r"\sin\angle BAC&=\sqrt{1-\left(\tfrac49\right)^2}",
      r"&=\frac{\sqrt{65}}{9}",
      r"\text{Area}&=\tfrac12\,|\overrightarrow{AB}||\overrightarrow{AC}|\sin\angle BAC",
      r"&=\tfrac12\times3\times3\times\frac{\sqrt{65}}{9}",
      r"&=\boxed{\tfrac{\sqrt{65}}{2}}")+
    P(r"<b>d.</b>")+
    P(r"Let \(F\) be the foot. \(\overrightarrow{AF}\) is the vector resolute of \(\overrightarrow{AC}\) in the direction of \(\overrightarrow{AB}\).")+
    A(r"\overrightarrow{AF}&=\frac{\overrightarrow{AC}\cdot\overrightarrow{AB}}{\overrightarrow{AB}\cdot\overrightarrow{AB}}\,\overrightarrow{AB}",
      r"&=\tfrac49(\boldsymbol i+2\boldsymbol j+2\boldsymbol k)",
      r"\overrightarrow{OF}&=\overrightarrow{OA}+\overrightarrow{AF}",
      r"&=\left(2+\tfrac49\right)\boldsymbol i+\left(1+\tfrac89\right)\boldsymbol j+\left(-1+\tfrac89\right)\boldsymbol k",
      r"F&=\boxed{\left(\tfrac{22}9,\tfrac{17}9,-\tfrac19\right)}")+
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
  s=P(r"<b>a.</b>")+
    A(r"\boldsymbol r&=\boldsymbol a+t\boldsymbol d&&\text{point plus a multiple of the direction}",
      r"&=\boxed{\boldsymbol i-2\boldsymbol j+3\boldsymbol k+t(2\boldsymbol i-\boldsymbol j+4\boldsymbol k)}")+
    P(r"<b>b.</b>")+
    A(r"x&=1+2t",
      r"y&=-2-t",
      r"z&=3+4t")+
    P(r"Make \(t\) the subject of each and equate.")+
    A(r"&\boxed{\frac{x-1}{2}=\frac{y+2}{-1}=\frac{z-3}{4}}")+
    P(r"<b>c.</b>")+
    P(r"Substitute \((5,-4,11)\) into part b.")+
    A(r"\frac{5-1}2&=2",
      r"\frac{-4+2}{-1}&=2",
      r"\frac{11-3}4&=2")+
    P(r"All three equal \(t=2\), so the point is on \(\ell\), as required.")),
 dict(id="d12q2",sec="5A",kind="worded",tech="TF",q=r"Find a vector equation of the line through \(A(2,0,-1)\) and \(B(4,3,1)\), and decide whether \(C(8,9,5)\) lies on it.",
  chk=[("Matrix([2,0,-1])+3*Matrix([2,3,2])","Matrix([8,9,5])")],
  s=A(r"\overrightarrow{AB}&=2\boldsymbol i+3\boldsymbol j+2\boldsymbol k&&\text{direction of the line}",
      r"\boldsymbol r&=2\boldsymbol i-\boldsymbol k+t(2\boldsymbol i+3\boldsymbol j+2\boldsymbol k)")+
    P(r"Test \(C(8,9,5)\).")+
    A(r"2+2t&=8&&\text{$x$}",
      r"t&=3",
      r"3t&=9&&\text{$y$ agrees}",
      r"-1+2t&=5&&\text{$z$ agrees}")+
    P(r"\(\boxed{C\text{ is on the line }(t=3)}\)")),
 dict(id="d12q3",sec="5A",kind="worded",tech="TF",q=r"The line \(\dfrac{x-1}{2}=\dfrac{y+3}{-1}=\dfrac z3\) crosses the \(xy\)-plane at \(P\) and passes through \(Q\), where \(x=7\). Find \(P\) and \(Q\).",
  chk=[("Matrix([1,-3,0])+3*Matrix([2,-1,3])","Matrix([7,-6,9])")],
  s=P(r"Set each fraction equal to \(t\).")+
    A(r"x&=1+2t",
      r"y&=-3-t",
      r"z&=3t")+
    P(r"On the \(xy\)-plane, \(z=0\).")+
    A(r"3t&=0",
      r"t&=0",
      r"P&=(1,-3,0)")+
    P(r"At \(Q\), \(x=7\).")+
    A(r"1+2t&=7",
      r"t&=3",
      r"Q&=(7,-6,9)",
      r"&\boxed{P(1,-3,0),\ Q(7,-6,9)}")),
 dict(id="d12q4",sec="5B",kind="worded",tech="TF",q=r"Show that the lines \(\boldsymbol r=\boldsymbol i+2\boldsymbol j+3\boldsymbol k+s(\boldsymbol i-\boldsymbol j+2\boldsymbol k)\) and \(\boldsymbol r=-3\boldsymbol j+7\boldsymbol k+t(\boldsymbol i+2\boldsymbol j-\boldsymbol k)\) intersect. Find the point of intersection and the acute angle between the lines.",
  chk=[("solve([1+m-k,2-m-(-3+2*k)],[m,k],dict=True)","[{m:1,k:2}]"),("3+2*1-(7-2)","0"),("abs(Matrix([1,-1,2]).dot(Matrix([1,2,-1])))/(Matrix([1,-1,2]).norm()*Matrix([1,2,-1]).norm())","Rational(1,2)")],
  s=P(r"Equate the components.")+
    A(r"1+s&=t&&\text{$\boldsymbol i$}",
      r"2-s&=-3+2t&&\text{$\boldsymbol j$}",
      r"3+2s&=7-t&&\text{$\boldsymbol k$}")+
    P(r"Substitute \(t=1+s\) into the second equation.")+
    A(r"2-s&=-3+2(1+s)",
      r"3&=3s",
      r"s&=1",
      r"t&=2")+
    P(r"Check the third equation: \(3+2(1)=5\) and \(7-2=5\). It holds, so the lines intersect, as required.")+
    A(r"\text{point}&=(1+1,\ 2-1,\ 3+2)",
      r"&=(2,1,5)")+
    P(r"The angle between the lines is the angle between their directions.")+
    A(r"\cos\theta&=\frac{|(1)(1)+(-1)(2)+(2)(-1)|}{\sqrt6\sqrt6}",
      r"&=\frac36",
      r"&=\frac12",
      r"&\boxed{(2,1,5),\ 60^\circ}")),
 dict(id="d12q5",sec="5B",kind="worded",tech="TF",q=r"Show that the lines \(\boldsymbol r=\boldsymbol i+s(\boldsymbol i+\boldsymbol j)\) and \(\boldsymbol r=\boldsymbol j+\boldsymbol k+t(\boldsymbol j+\boldsymbol k)\) are skew.",
  chk=[("solve([1+m,m-(1+k),0-(1+k)],[m,k])","[]")],
  s=P(r"The directions \(\boldsymbol i+\boldsymbol j\) and \(\boldsymbol j+\boldsymbol k\) aren't multiples of each other, so the lines aren't parallel.")+
    P(r"Equate the components.")+
    A(r"1+s&=0&&\text{$\boldsymbol i$}",
      r"s&=-1",
      r"s&=1+t&&\text{$\boldsymbol j$}",
      r"t&=-2",
      r"0&=1+t&&\text{$\boldsymbol k$}")+
    P(r"But \(1+t=-1\ne0\), so the third equation fails and there's no common point.")+
    P(r"The lines aren't parallel and don't meet, so they are \(\boxed{\text{skew}}\).")),
 dict(id="d12q6",sec="5C",kind="drill",tech="TF",q=r"Let \(\boldsymbol a=\boldsymbol i+2\boldsymbol j-\boldsymbol k\) and \(\boldsymbol b=3\boldsymbol i+2\boldsymbol k\).",
  parts=[r"Find \(\boldsymbol a\times\boldsymbol b\).", r"Find the area of the parallelogram spanned by \(\boldsymbol a\) and \(\boldsymbol b\).", r"Find a unit vector perpendicular to both."],
  chk=[("Matrix([1,2,-1]).cross(Matrix([3,0,2]))","Matrix([4,-5,-6])"),("Matrix([4,-5,-6]).norm()","sqrt(77)"),("Matrix([4,-5,-6]).dot(Matrix([1,2,-1]))","0")],
  s=P(r"<b>a.</b>")+
    A(r"\boldsymbol a\times\boldsymbol b&=(a_2b_3-a_3b_2)\boldsymbol i-(a_1b_3-a_3b_1)\boldsymbol j+(a_1b_2-a_2b_1)\boldsymbol k",
      r"&=(2\cdot2-(-1)\cdot0)\boldsymbol i-(1\cdot2-(-1)\cdot3)\boldsymbol j+(1\cdot0-2\cdot3)\boldsymbol k",
      r"&=\boxed{4\boldsymbol i-5\boldsymbol j-6\boldsymbol k}")+
    P(r"<b>b.</b>")+
    A(r"\text{Area}&=|\boldsymbol a\times\boldsymbol b|",
      r"&=\sqrt{16+25+36}",
      r"&=\boxed{\sqrt{77}}")+
    P(r"<b>c.</b>")+
    P(r"\(\boldsymbol a\times\boldsymbol b\) is perpendicular to both vectors, so divide it by its magnitude.")+
    A(r"&\boxed{\tfrac{1}{\sqrt{77}}(4\boldsymbol i-5\boldsymbol j-6\boldsymbol k)}\ \text{(or its negative)}")),
 dict(id="d12q7",sec="5C",kind="worded",tech="TF",q=r"Find the area of the triangle with vertices \(P(1,0,1)\), \(Q(2,2,0)\) and \(R(0,1,3)\).",
  chk=[("Matrix([1,2,-1]).cross(Matrix([-1,1,2])).norm()/2","sqrt(35)/2")],
  s=A(r"\overrightarrow{PQ}&=(1,2,-1)",
      r"\overrightarrow{PR}&=(-1,1,2)",
      r"\overrightarrow{PQ}\times\overrightarrow{PR}&=(4+1)\boldsymbol i-(2-1)\boldsymbol j+(1+2)\boldsymbol k",
      r"&=5\boldsymbol i-\boldsymbol j+3\boldsymbol k",
      r"\text{Area}&=\tfrac12\sqrt{25+1+9}",
      r"&=\boxed{\tfrac{\sqrt{35}}{2}}")),
 dict(id="d12q8",sec="5C",kind="proof",tech="TF",q=r"Using the component definition, prove that \(\boldsymbol a\cdot(\boldsymbol a\times\boldsymbol b)=0\) and \(\boldsymbol b\times\boldsymbol a=-(\boldsymbol a\times\boldsymbol b)\).",
  chk=[("Matrix([a,b,c]).dot(Matrix([a,b,c]).cross(Matrix([h,k,n])))","0"),("Matrix([h,k,n]).cross(Matrix([a,b,c]))+Matrix([a,b,c]).cross(Matrix([h,k,n]))","Matrix([0,0,0])")],
  s=A(r"\boldsymbol a\times\boldsymbol b&=(a_2b_3-a_3b_2,\ a_3b_1-a_1b_3,\ a_1b_2-a_2b_1)",
      r"\boldsymbol a\cdot(\boldsymbol a\times\boldsymbol b)&=a_1a_2b_3-a_1a_3b_2+a_2a_3b_1-a_2a_1b_3+a_3a_1b_2-a_3a_2b_1&&\text{terms cancel in pairs}",
      r"&=0")+
    P(r"Swapping \(\boldsymbol a\) and \(\boldsymbol b\) swaps the two products in every component, so each component changes sign: \(\boldsymbol b\times\boldsymbol a=-(\boldsymbol a\times\boldsymbol b)\). \(\blacksquare\)")),
 dict(id="d12q9",sec="5C",kind="worded",tech="TF",q=r"The vectors \(\boldsymbol a=\boldsymbol i+2\boldsymbol j\), \(\boldsymbol b=\boldsymbol j+3\boldsymbol k\) and \(\boldsymbol c=2\boldsymbol i+\boldsymbol k\) are edges of a parallelepiped. Its volume is \(|\boldsymbol a\cdot(\boldsymbol b\times\boldsymbol c)|\). Find the volume.",
  chk=[("abs(Matrix([1,2,0]).dot(Matrix([0,1,3]).cross(Matrix([2,0,1]))))","13")],
  s=A(r"\boldsymbol b\times\boldsymbol c&=(1-0)\boldsymbol i-(0-6)\boldsymbol j+(0-2)\boldsymbol k",
      r"&=\boldsymbol i+6\boldsymbol j-2\boldsymbol k",
      r"\boldsymbol a\cdot(\boldsymbol b\times\boldsymbol c)&=1+12+0",
      r"&=13")+
    P(r"\(\boxed{13\text{ cubic units}}\)")),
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
  s=P(r"<b>a.</b>")+
    A(r"\boldsymbol n\cdot\boldsymbol r&=\boldsymbol n\cdot\boldsymbol a&&\text{normal form of a plane}",
      r"2x-y+3z&=2(1)-1(2)+3(-1)",
      r"&\boxed{2x-y+3z=-3}")+
    P(r"<b>b.</b>")+
    P(r"Substitute each point into \(2x-y+3z\).")+
    A(r"(0,0,-1):\quad0-0-3&=-3&&\text{equal, so on the plane}",
      r"(3,1,0):\quad6-1+0&=5&&\text{not $-3$}")+
    P(r"\(\boxed{(0,0,-1)\text{ is on }\Pi;\ (3,1,0)\text{ is not}}\)")),
 dict(id="d13q2",sec="5D",kind="worded",tech="TF",q=r"Find the Cartesian equation of the plane through \(A(1,0,2)\), \(B(2,1,0)\) and \(C(0,3,1)\).",
  chk=[("Matrix([1,1,-2]).cross(Matrix([-1,3,-1]))","Matrix([5,3,4])"),("[Matrix(p).dot(Matrix([5,3,4])) for p in ([1,0,2],[2,1,0],[0,3,1])]","[13,13,13]")],
  s=A(r"\overrightarrow{AB}&=(1,1,-2)",
      r"\overrightarrow{AC}&=(-1,3,-1)",
      r"\boldsymbol n&=\overrightarrow{AB}\times\overrightarrow{AC}",
      r"&=(-1+6)\boldsymbol i-(-1-2)\boldsymbol j+(3+1)\boldsymbol k",
      r"&=(5,3,4)",
      r"5x+3y+4z&=5+0+8",
      r"&\boxed{5x+3y+4z=13}")+
    P(r"Check with \(B\): \(10+3+0=13\); with \(C\): \(0+9+4=13\).")),
 dict(id="d13q3",sec="5E",kind="worded",tech="TF",q=r"Find the distance from \(P(2,-1,3)\) to the plane \(2x-y+2z=4\), and the distance between the parallel planes \(2x+y-2z=3\) and \(2x+y-2z=12\).",
  chk=[("abs(4+1+6-4)/Matrix([2,-1,2]).norm()","Rational(7,3)"),("abs(12-3)/Matrix([2,1,-2]).norm()","3")],
  s=P(r"The distance from \((x_1,y_1,z_1)\) to \(ax+by+cz=d\) is \(\dfrac{|ax_1+by_1+cz_1-d|}{\sqrt{a^2+b^2+c^2}}\).")+
    A(r"d_1&=\frac{|2(2)-(-1)+2(3)-4|}{\sqrt{4+1+4}}",
      r"&=\frac73")+
    P(r"For the parallel planes, use the difference of the constants.")+
    A(r"d_2&=\frac{|12-3|}{\sqrt{4+1+4}}",
      r"&=\frac93",
      r"&=3",
      r"&\boxed{\tfrac73;\ \ 3}")),
 dict(id="d13q4",sec="5E",kind="worded",tech="CAS",q=r"The line \(\boldsymbol r=\boldsymbol i+\boldsymbol j+t(\boldsymbol i+2\boldsymbol j+2\boldsymbol k)\) meets the plane \(2x-y+2z=7\). Find the point of intersection and the angle between the line and the plane, correct to two decimal places.",
  chk=[("solve(2*(1+m)-(1+2*m)+2*(2*m)-7,m)","[Rational(3,2)]"),("asin(Rational(4,9))*180/pi","26.39")],
  s=P(r"On the line, \(x=1+t\), \(y=1+2t\), \(z=2t\). Substitute into the plane.")+
    A(r"2(1+t)-(1+2t)+2(2t)&=7",
      r"1+4t&=7",
      r"t&=\tfrac32",
      r"\text{point}&=\left(\tfrac52,4,3\right)")+
    P(r"The angle \(\phi\) between a line and a plane uses the direction \(\boldsymbol d\) and the normal \(\boldsymbol n\).")+
    A(r"\sin\phi&=\frac{|\boldsymbol d\cdot\boldsymbol n|}{|\boldsymbol d||\boldsymbol n|}",
      r"&=\frac{|(1)(2)+(2)(-1)+(2)(2)|}{3\times3}",
      r"&=\frac49")+
    P(r"\(\boxed{\left(\tfrac52,4,3\right),\ \phi\approx26.39^\circ}\)")+
    CAS("sin⁻¹(4/9) (Degree mode)")),
 dict(id="d13q5",sec="5E",kind="worded",tech="TF",q=r"Find a vector equation of the line of intersection of the planes \(x+y+z=3\) and \(x-y+2z=1\).",
  chk=[("Matrix([1,1,1]).cross(Matrix([1,-1,2]))","Matrix([3,-1,-2])"),("solve([x+y-3,x-y-1],[x,y],dict=True)","[{x:2,y:1}]")],
  s=P(r"The line is perpendicular to both normals, so its direction is their cross product.")+
    A(r"\boldsymbol d&=(\boldsymbol i+\boldsymbol j+\boldsymbol k)\times(\boldsymbol i-\boldsymbol j+2\boldsymbol k)",
      r"&=(2+1)\boldsymbol i-(2-1)\boldsymbol j+(-1-1)\boldsymbol k",
      r"&=3\boldsymbol i-\boldsymbol j-2\boldsymbol k")+
    P(r"Find one point on both planes by letting \(z=0\).")+
    A(r"x+y&=3",
      r"x-y&=1",
      r"2x&=4&&\text{add}",
      r"x&=2",
      r"y&=1")+
    P(r"So \((2,1,0)\) is on the line.")+
    A(r"\boldsymbol r&=\boxed{2\boldsymbol i+\boldsymbol j+t(3\boldsymbol i-\boldsymbol j-2\boldsymbol k)}")+
    P(r"Check in the second plane: \((2+3t)-(1-t)+2(-2t)=1\).")),
 dict(id="d13q6",sec="5E",kind="worded",tech="CAS",q=r"Find the acute angle between the planes \(x+y+z=3\) and \(x-y+2z=1\), correct to two decimal places.",
  chk=[("acos(Matrix([1,1,1]).dot(Matrix([1,-1,2]))/(Matrix([1,1,1]).norm()*Matrix([1,-1,2]).norm()))*180/pi","61.87")],
  s=A(r"\cos\theta&=\frac{|1-1+2|}{\sqrt3\sqrt6}",
      r"&=\frac{2}{3\sqrt2}",
      r"&=\frac{\sqrt2}{3}",
      r"&\boxed{\theta\approx61.87^\circ}")+
    CAS("cos⁻¹(√2/3) (Degree mode)")),
 dict(id="d13q7",sec="5E",kind="worded",tech="TF",q=r"Find the foot of the perpendicular from \(P(3,3,3)\) to the plane \(x+2y+2z=6\), and hence the distance from \(P\) to the plane.",
  chk=[("solve((3+m)+2*(3+2*m)+2*(3+2*m)-6,m)","[-1]"),("Matrix([3,3,3])-Matrix([1,2,2])","Matrix([2,1,1])")],
  s=P(r"The line through \(P\) along the normal is \(\boldsymbol r=3\boldsymbol i+3\boldsymbol j+3\boldsymbol k+t(\boldsymbol i+2\boldsymbol j+2\boldsymbol k)\). Substitute into the plane.")+
    A(r"(3+t)+2(3+2t)+2(3+2t)&=6",
      r"15+9t&=6",
      r"t&=-1",
      r"\text{foot}&=(3-1,\ 3-2,\ 3-2)",
      r"&=(2,1,1)")+
    P(r"The distance is the length of \(t\boldsymbol n\).")+
    A(r"\text{distance}&=|{-1}|\sqrt{1+4+4}",
      r"&=3",
      r"&\boxed{(2,1,1);\ 3}")),
 dict(id="d13q8",sec="5F",kind="worded",tech="TF",q=r"A particle moves so that \(x=2t\), \(y=4t-t^2\), \(t\ge0\). Find the Cartesian equation of its path and where it returns to the \(x\)-axis.",
  chk=[("expand(2*x-x**2/4-(4*(x/2)-(x/2)**2))","0"),("solve(2*m-m**2/4,m)","[0,8]")],
  s=A(r"t&=\tfrac x2&&\text{from $x=2t$}",
      r"y&=4\left(\tfrac x2\right)-\left(\tfrac x2\right)^2",
      r"&=2x-\tfrac{x^2}4")+
    P(r"Since \(t\ge0\), \(x\ge0\). On the \(x\)-axis, \(y=0\).")+
    A(r"2x-\tfrac{x^2}4&=0",
      r"x\left(2-\tfrac x4\right)&=0",
      r"x&=0\ \text{or}\ x=8",
      r"t&=4&&\text{when $x=8$}")+
    P(r"\(\boxed{y=2x-\tfrac{x^2}{4},\ x\ge0;\ \text{returns at }(8,0),\ t=4}\)")),
 dict(id="d13q9",sec="5F",kind="worded",tech="TF",q=r"A helix is given by \(x=3\cos t\), \(y=3\sin t\), \(z=4t\). Show that it lies on the cylinder \(x^2+y^2=9\), and find the point where \(z=2\pi\) for the first time with \(t\ge0\).",
  chk=[("simplify((3*cos(x))**2+(3*sin(x))**2)","9"),("Matrix([3*cos(pi/2),3*sin(pi/2),4*pi/2])","Matrix([0,3,2*pi])")],
  s=A(r"x^2+y^2&=9\cos^2t+9\sin^2t",
      r"&=9(\cos^2t+\sin^2t)",
      r"&=9")+
    P(r"So every point of the helix is on the cylinder, as required.")+
    A(r"4t&=2\pi&&\text{$z=2\pi$}",
      r"t&=\tfrac\pi2",
      r"x&=3\cos\tfrac\pi2",
      r"&=0",
      r"y&=3\sin\tfrac\pi2",
      r"&=3",
      r"&\boxed{(0,3,2\pi)}")),
])

# ---------------- Lesson 14: Chapter 5 review ----------------
W[14] = dict(
summary=r"""<p>Checklist: vector, parametric and Cartesian forms of a line; intersecting, parallel or skew; the cross product and areas; plane equations from a point and normal or from three points; distances from points to planes; angles between lines and planes and between planes; intersections. Technology-free except where marked.</p>""",
examples=[],
qs=[
 dict(id="d14q1",sec="5A",kind="mc",tech="TF",q=r"The line through \((1,2,3)\) parallel to \(2\boldsymbol i-\boldsymbol j+\boldsymbol k\) passes through",
  opts=[r"\((3,3,4)\)",r"\((5,0,5)\)",r"\((2,-1,1)\)",r"\((-1,3,1)\)",r"\((5,4,5)\)"],chk=[("Matrix([1,2,3])+2*Matrix([2,-1,1])","Matrix([5,0,5])"),("Matrix([1,2,3])-Matrix([2,-1,1])","Matrix([-1,3,2])")],
  s=P(r"The line is \(x=1+2t\), \(y=2-t\), \(z=3+t\). Test each option by finding \(t\) from \(x\).")+
    A(r"\text{B: }1+2t&=5",
      r"t&=2",
      r"(1+4,\ 2-2,\ 3+2)&=(5,0,5)&&\text{on the line}")+
    P(r"(D fails: \(t=-1\) gives \((-1,3,2)\), not \((-1,3,1)\).)")+
    P(r"\(\boxed{\text{B}}\)")),
 dict(id="d14q2",sec="5C",kind="mc",tech="TF",q=r"\((\boldsymbol i+\boldsymbol j)\times(\boldsymbol j+\boldsymbol k)\) is",
  opts=[r"\(\boldsymbol i+\boldsymbol j+\boldsymbol k\)",r"\(\boldsymbol i-\boldsymbol j+\boldsymbol k\)",r"\(-\boldsymbol i+\boldsymbol j-\boldsymbol k\)",r"\(1\)",r"\(\boldsymbol 0\)"],
  chk=[("Matrix([1,1,0]).cross(Matrix([0,1,1]))","Matrix([1,-1,1])")],s=A(r"(\boldsymbol i+\boldsymbol j)\times(\boldsymbol j+\boldsymbol k)&=(1\cdot1-0\cdot1)\boldsymbol i-(1\cdot1-0\cdot0)\boldsymbol j+(1\cdot1-1\cdot0)\boldsymbol k",
      r"&=\boldsymbol i-\boldsymbol j+\boldsymbol k")+
    P(r"\(\boxed{\text{B}}\)")),
 dict(id="d14q3",sec="5D",kind="mc",tech="TF",q=r"The plane through \((1,1,1)\) perpendicular to the line \(\boldsymbol r=t(\boldsymbol i+2\boldsymbol j-2\boldsymbol k)\) is",
  opts=[r"\(x+2y-2z=1\)",r"\(x+y+z=3\)",r"\(x+2y-2z=0\)",r"\(x+2y-2z=5\)",r"\(2x+y-2z=1\)"],chk=[("Matrix([1,1,1]).dot(Matrix([1,2,-2]))","1")],
  s=P(r"The plane is perpendicular to the line, so its normal is the line's direction, \(\boldsymbol i+2\boldsymbol j-2\boldsymbol k\).")+
    A(r"x+2y-2z&=1+2(1)-2(1)&&\text{through $(1,1,1)$}",
      r"x+2y-2z&=1")+
    P(r"\(\boxed{\text{A}}\)")),
 dict(id="d14q4",sec="5E",kind="mc",tech="TF",q=r"The distance from the origin to the plane \(2x-3y+6z=14\) is",
  opts=[r"\(14\)",r"\(\frac{14}{5}\)",r"\(7\)",r"\(2\)",r"\(\frac{14}{\sqrt{11}}\)"],chk=[("14/Matrix([2,-3,6]).norm()","2")],
  s=A(r"d&=\frac{|2(0)-3(0)+6(0)-14|}{\sqrt{4+9+36}}&&\text{distance from a point to a plane}",
      r"&=\frac{14}{7}",
      r"&=2")+
    P(r"\(\boxed{\text{D}}\)")),
 dict(id="d14q5",sec="5B",kind="mc",tech="TF",q=r"The lines \(\boldsymbol r=\boldsymbol i+2\boldsymbol k+s(2\boldsymbol i-\boldsymbol j+\boldsymbol k)\) and \(\boldsymbol r=3\boldsymbol i+\boldsymbol j+t(-4\boldsymbol i+2\boldsymbol j-2\boldsymbol k)\) are",
  opts=[r"the same line",r"parallel and distinct",r"intersecting at one point",r"skew",r"perpendicular"],
  chk=[("Matrix([-4,2,-2])+2*Matrix([2,-1,1])","Matrix([0,0,0])"),("Matrix([2,1,-2]).cross(Matrix([2,-1,1]))","Matrix([-1,-6,-4])")],
  s=P(r"Compare the directions first.")+
    A(r"-4\boldsymbol i+2\boldsymbol j-2\boldsymbol k&=-2(2\boldsymbol i-\boldsymbol j+\boldsymbol k)")+
    P(r"The directions are multiples, so the lines are parallel. Now check whether they're the same line, using the vector joining the two base points.")+
    A(r"(3\boldsymbol i+\boldsymbol j)-(\boldsymbol i+2\boldsymbol k)&=2\boldsymbol i+\boldsymbol j-2\boldsymbol k")+
    P(r"This isn't a multiple of \(2\boldsymbol i-\boldsymbol j+\boldsymbol k\), so the lines are different.")+
    P(r"\(\boxed{\text{B}}\)")),
 dict(id="d14q6",sec="5C",kind="mc",tech="TF",q=r"The area of the triangle with vertices \(O\), \((1,0,1)\) and \((0,2,0)\) is",
  opts=[r"\(\sqrt2\)",r"\(2\sqrt2\)",r"\(1\)",r"\(2\)",r"\(\frac{\sqrt2}{2}\)"],chk=[("Matrix([1,0,1]).cross(Matrix([0,2,0])).norm()/2","sqrt(2)")],
  s=A(r"(\boldsymbol i+\boldsymbol k)\times(2\boldsymbol j)&=(0-2)\boldsymbol i-(0-0)\boldsymbol j+(2-0)\boldsymbol k",
      r"&=-2\boldsymbol i+2\boldsymbol k",
      r"\text{Area}&=\tfrac12\sqrt{4+4}&&\text{half the parallelogram}",
      r"&=\sqrt2")+
    P(r"\(\boxed{\text{A}}\)")),
 dict(id="d14q7",sec="5D",kind="worded",tech="TF",q=r"Find the Cartesian equation of the plane containing the line \(\boldsymbol r=\boldsymbol i+\boldsymbol j+\boldsymbol k+t(\boldsymbol i+2\boldsymbol k)\) and the point \((2,3,1)\).",
  chk=[("Matrix([1,0,2]).cross(Matrix([1,2,0]))","Matrix([-4,2,2])"),("[Matrix(p).dot(Matrix([2,-1,-1])) for p in ([1,1,1],[2,3,1],[2,1,3])]","[0,0,0]")],
  s=P(r"Find two vectors in the plane: the line's direction, and the vector from \((1,1,1)\) on the line to \((2,3,1)\).")+
    A(r"\boldsymbol u&=\boldsymbol i+2\boldsymbol k",
      r"\boldsymbol v&=(2-1)\boldsymbol i+(3-1)\boldsymbol j+(1-1)\boldsymbol k",
      r"&=\boldsymbol i+2\boldsymbol j",
      r"\boldsymbol u\times\boldsymbol v&=(0-4)\boldsymbol i-(0-2)\boldsymbol j+(2-0)\boldsymbol k",
      r"&=-4\boldsymbol i+2\boldsymbol j+2\boldsymbol k",
      r"&=-2(2\boldsymbol i-\boldsymbol j-\boldsymbol k)")+
    P(r"So \(2\boldsymbol i-\boldsymbol j-\boldsymbol k\) is a normal.")+
    A(r"2x-y-z&=2(1)-1-1&&\text{through $(1,1,1)$}",
      r"&\boxed{2x-y-z=0}")),
 dict(id="d14q8",sec="5E",kind="ext",tech="CAS",min=15,q=r"The line \(\ell:\ \boldsymbol r=\boldsymbol i-\boldsymbol j+2\boldsymbol k+s(\boldsymbol i+2\boldsymbol j-\boldsymbol k)\) and the plane \(\Pi:\ x+y+z=6\) are given.",
  parts=[r"Find where \(\ell\) meets \(\Pi\).", r"Find the angle between \(\ell\) and \(\Pi\), correct to two decimal places.", r"Find the Cartesian equation of the plane that contains \(\ell\) and is perpendicular to \(\Pi\).", r"Find the exact distance from \(A(1,-1,2)\) to \(\Pi\)."],
  chk=[("solve((1+m)+(-1+2*m)+(2-m)-6,m)","[2]"),("asin(Rational(2,1)/(sqrt(6)*sqrt(3)))*180/pi","28.13"),("Matrix([1,2,-1]).cross(Matrix([1,1,1]))","Matrix([3,-2,-1])"),("Matrix([1,-1,2]).dot(Matrix([3,-2,-1]))","3"),("abs(1-1+2-6)/sqrt(3)","4/sqrt(3)")],
  s=P(r"<b>a.</b>")+
    P(r"On \(\ell\), \(x=1+s\), \(y=-1+2s\), \(z=2-s\). Substitute into \(\Pi\).")+
    A(r"(1+s)+(-1+2s)+(2-s)&=6",
      r"2+2s&=6",
      r"s&=2",
      r"&\boxed{(3,3,0)}")+
    P(r"<b>b.</b>")+
    A(r"\sin\phi&=\frac{|\boldsymbol d\cdot\boldsymbol n|}{|\boldsymbol d||\boldsymbol n|}&&\text{line and plane}",
      r"&=\frac{|1+2-1|}{\sqrt6\sqrt3}",
      r"&=\frac{2}{3\sqrt2}",
      r"&\boxed{\phi\approx28.13^\circ}")+
    P(r"<b>c.</b>")+
    P(r"The new plane contains \(\boldsymbol d\) and is perpendicular to \(\Pi\), so its normal is perpendicular to both \(\boldsymbol d\) and \(\boldsymbol n_\Pi\).")+
    A(r"\boldsymbol n&=(\boldsymbol i+2\boldsymbol j-\boldsymbol k)\times(\boldsymbol i+\boldsymbol j+\boldsymbol k)",
      r"&=(2+1)\boldsymbol i-(1+1)\boldsymbol j+(1-2)\boldsymbol k",
      r"&=3\boldsymbol i-2\boldsymbol j-\boldsymbol k",
      r"3x-2y-z&=3(1)-2(-1)-2&&\text{through $(1,-1,2)$}",
      r"&\boxed{3x-2y-z=3}")+
    P(r"<b>d.</b>")+
    A(r"\text{distance}&=\frac{|1-1+2-6|}{\sqrt{1+1+1}}",
      r"&=\boxed{\tfrac{4}{\sqrt3}=\tfrac{4\sqrt3}{3}}")+
    CAS("sin⁻¹(2/(√6·√3)) (Degree mode)")),
 dict(id="d14q9",sec="5E",kind="ext",tech="TF",min=15,q=r"A tetrahedron has vertices \(O(0,0,0)\), \(A(2,0,0)\), \(B(0,3,0)\) and \(C(0,0,6)\).",
  parts=[r"Find the Cartesian equation of the plane \(ABC\).", r"Find the distance from \(O\) to the plane \(ABC\).", r"Find the area of triangle \(ABC\).", r"The volume of a tetrahedron is \(\frac13\times\) base area \(\times\) height. Use parts b and c to find the volume, and check it using base \(OAB\)."],
  chk=[("Matrix([-2,3,0]).cross(Matrix([-2,0,6]))","Matrix([18,12,6])"),("6/sqrt(14)","6/sqrt(14)"),("Matrix([18,12,6]).norm()/2","3*sqrt(14)"),("Rational(1,3)*3*sqrt(14)*6/sqrt(14)","6"),("Rational(1,3)*Rational(1,2)*2*3*6","6")],
  s=P(r"<b>a.</b>")+
    A(r"\overrightarrow{AB}&=-2\boldsymbol i+3\boldsymbol j",
      r"\overrightarrow{AC}&=-2\boldsymbol i+6\boldsymbol k",
      r"\overrightarrow{AB}\times\overrightarrow{AC}&=(18-0)\boldsymbol i-(-12-0)\boldsymbol j+(0+6)\boldsymbol k",
      r"&=18\boldsymbol i+12\boldsymbol j+6\boldsymbol k",
      r"&=6(3\boldsymbol i+2\boldsymbol j+\boldsymbol k)",
      r"3x+2y+z&=3(2)+0+0&&\text{through $A(2,0,0)$}",
      r"&\boxed{3x+2y+z=6}")+
    P(r"<b>b.</b>")+
    A(r"\text{distance}&=\frac{|0-6|}{\sqrt{9+4+1}}",
      r"&=\boxed{\tfrac{6}{\sqrt{14}}}")+
    P(r"<b>c.</b>")+
    A(r"\text{Area}&=\tfrac12|\overrightarrow{AB}\times\overrightarrow{AC}|",
      r"&=\tfrac12\times6\sqrt{9+4+1}",
      r"&=\boxed{3\sqrt{14}}")+
    P(r"<b>d.</b>")+
    A(r"V&=\tfrac13\times\text{base}\times\text{height}",
      r"&=\tfrac13\times3\sqrt{14}\times\tfrac{6}{\sqrt{14}}",
      r"&=\boxed{6}")+
    P(r"Check with base \(OAB\) and height \(OC=6\):")+
    A(r"V&=\tfrac13\times\tfrac12(2)(3)\times6",
      r"&=6")),
])

# ---------------- Lesson 15: Redo flagged + mixed set, vectors, lines and planes ----------------
W[15] = dict(
summary=r"""<p>Start with the flagged questions listed above: re-attempt each before you look at the solution. Then do the new mixed set below.</p>""",
examples=[],
qs=[
 dict(id="d15q1",sec="4C",kind="worded",tech="TF",q=r"Find the angle between \(\boldsymbol a=2\boldsymbol i-\boldsymbol j+\boldsymbol k\) and \(\boldsymbol b=\boldsymbol i+\boldsymbol j+2\boldsymbol k\).",
  chk=[("Matrix([2,-1,1]).dot(Matrix([1,1,2]))/(Matrix([2,-1,1]).norm()*Matrix([1,1,2]).norm())","Rational(1,2)")],
  s=A(r"\boldsymbol a\cdot\boldsymbol b&=(2)(1)+(-1)(1)+(1)(2)",
      r"&=3",
      r"|\boldsymbol a|&=\sqrt{4+1+1}",
      r"&=\sqrt6",
      r"|\boldsymbol b|&=\sqrt{1+1+4}",
      r"&=\sqrt6",
      r"\cos\theta&=\frac{\boldsymbol a\cdot\boldsymbol b}{|\boldsymbol a||\boldsymbol b|}",
      r"&=\frac36",
      r"&=\frac12",
      r"&\boxed{\theta=60^\circ}")),
 dict(id="d15q2",sec="4D",kind="worded",tech="TF",q=r"Write \(\boldsymbol a=3\boldsymbol i+4\boldsymbol j\) as the sum of a vector parallel to \(\boldsymbol b=\boldsymbol i+\boldsymbol j\) and a vector perpendicular to \(\boldsymbol b\).",
  chk=[("Rational(7,2)*Matrix([1,1])+Matrix([-Rational(1,2),Rational(1,2)])","Matrix([3,4])"),("Matrix([-Rational(1,2),Rational(1,2)]).dot(Matrix([1,1]))","0")],
  s=A(r"\frac{\boldsymbol a\cdot\boldsymbol b}{\boldsymbol b\cdot\boldsymbol b}\boldsymbol b&=\frac72(\boldsymbol i+\boldsymbol j)",
      r"\boldsymbol a-\tfrac72(\boldsymbol i+\boldsymbol j)&=-\tfrac12\boldsymbol i+\tfrac12\boldsymbol j")+
    P(r"\(\boxed{\boldsymbol a=\tfrac72(\boldsymbol i+\boldsymbol j)+\left(-\tfrac12\boldsymbol i+\tfrac12\boldsymbol j\right)}\)")),
 dict(id="d15q3",sec="5B",kind="worded",tech="TF",q=r"Find \(m\) so that the lines \(\boldsymbol r=\boldsymbol i+2\boldsymbol j+s(\boldsymbol i+m\boldsymbol j+\boldsymbol k)\) and \(\boldsymbol r=\boldsymbol k+t(\boldsymbol i+\boldsymbol j)\) intersect, and find the point of intersection.",
  chk=[("solve([1+k-t, 2+m*k-t, k-1],[k,t,m],dict=True)","[{k:1,t:2,m:0}]")],
  s=P(r"Equate the components.")+
    A(r"1+s&=t&&\text{$\boldsymbol i$}",
      r"2+ms&=t&&\text{$\boldsymbol j$}",
      r"s&=1&&\text{$\boldsymbol k$}",
      r"t&=2",
      r"2+m&=2&&\text{substitute into the second equation}",
      r"m&=0")+
    P(r"The point is where \(t=2\) on the second line.")+
    P(r"\(\boxed{m=0,\ \text{meeting at }(2,2,1)}\)")),
 dict(id="d15q4",sec="5D",kind="worded",tech="TF",q=r"Find the equation of the plane through \((1,2,3)\) parallel to \(2x-y+z=7\), and the distance between the two planes.",
  chk=[("Matrix([1,2,3]).dot(Matrix([2,-1,1]))","3"),("abs(7-3)/Matrix([2,-1,1]).norm()","4/sqrt(6)")],
  s=A(r"2x-y+z&=2-2+3=3",
      r"d&=\frac{|7-3|}{\sqrt6}",
      r"&=\frac{4}{\sqrt6}",
      r"&=\frac{2\sqrt6}{3}",
      r"&\boxed{2x-y+z=3;\ \tfrac{2\sqrt6}{3}}")),
 dict(id="d15q5",sec="5C",kind="worded",tech="TF",q=r"Show that \(A(1,2,3)\), \(B(2,4,1)\), \(C(3,1,2)\) and \(D(2,-1,4)\) are the vertices of a parallelogram \(ABCD\), and find its area.",
  chk=[("Matrix([2,4,1])-Matrix([1,2,3])-(Matrix([3,1,2])-Matrix([2,-1,4]))","Matrix([0,0,0])"),("Matrix([1,2,-2]).cross(Matrix([1,-3,1])).norm()","5*sqrt(2)")],
  s=A(r"\overrightarrow{AB}&=(1,2,-2)",
      r"\overrightarrow{DC}&=(1,2,-2)=\overrightarrow{AB}")+
    P(r"One pair of opposite sides is equal and parallel, so \(ABCD\) is a parallelogram.")+
    A(r"\overrightarrow{AD}&=(1,-3,1)",
      r"\overrightarrow{AB}\times\overrightarrow{AD}&=(2-6)\boldsymbol i-(1+2)\boldsymbol j+(-3-2)\boldsymbol k",
      r"&=(-4,-3,-5)",
      r"\text{Area}&=\sqrt{16+9+25}",
      r"&=\boxed{5\sqrt2}")),
])
