# Quick self-check: three short questions at the end of each learn lesson, answers behind a button.
# Not ticked or counted. chk works as in ch*.py.
def Q(q, a, chk=()): return dict(q=q, a=a, chk=list(chk))

SC = {
 1: [Q(r"Find the exact value of \(\cos\dfrac{2\pi}{3}\).", r"\(-\tfrac12\)", [("cos(2*pi/3)","-Rational(1,2)")]),
     Q(r"Find the radius of the circle \(x^2+y^2-4x=5\).", r"\((x-2)^2+y^2=9\), radius \(3\)", [("sqrt(5+4)","3")]),
     Q(r"Eliminate \(t\): \(x=\cos t,\ y=2\sin t\).", r"\(x^2+\dfrac{y^2}{4}=1\)", [("simplify(cos(x)**2+(2*sin(x))**2/4)","1")])],
 2: [Q(r"Negate: \(\forall n\in\mathbb N,\ n^2\ge n\).", r"\(\exists n\in\mathbb N,\ n^2\lt n\) (false: the original is true)", [("all(j**2>=j for j in range(1,100))","True")]),
     Q(r"What is the first line of a proof by contradiction that \(\sqrt5\) is irrational?", r"Suppose \(\sqrt5=\dfrac pq\) with \(p,q\) integers with no common factor."),
     Q(r"Find the minimum of \(4x+\dfrac1x\) for \(x\gt0\).", r"\(4\), at \(x=\tfrac12\) (AM-GM)", [("minimum(4*x+1/x,x,Interval.open(0,oo))","4")])],
 3: [Q(r"Find \(\displaystyle\sum_{k=1}^{9}\left(\frac1k-\frac1{k+1}\right)\).", r"\(1-\tfrac1{10}=\tfrac{9}{10}\)", [("summation(1/k-1/(k+1),(k,1,9))","Rational(9,10)")]),
     Q(r"In proving \(3^n-1\) is even by induction, write \(3^{k+1}-1\) using \(3^k-1\).", r"\(3(3^k-1)+2\)", [("expand(3*(3**k-1)+2)","3**(k+1)-1")]),
     Q(r"What are the three parts of an induction proof?", r"Base case; inductive step (assume for \(k\), prove for \(k+1\)); conclusion.")],
 5: [Q(r"Find the exact value of \(\operatorname{cosec}\dfrac\pi6\).", r"\(2\)", [("1/sin(pi/6)","2")]),
     Q(r"Simplify \(\cos^2x-\sin^2x\).", r"\(\cos2x\)", [("simplify(cos(x)**2-sin(x)**2-cos(2*x))","0")]),
     Q(r"Find \(\tan^{-1}(-1)\).", r"\(-\tfrac\pi4\)", [("atan(-1)","-pi/4")])],
 6: [Q(r"Solve \(\cos x=-\tfrac12\) for \(x\in[0,2\pi]\).", r"\(x=\tfrac{2\pi}3,\ \tfrac{4\pi}3\)", [("list(solveset(cos(m)+Rational(1,2),m,Interval(0,2*pi)))","[2*pi/3,4*pi/3]")]),
     Q(r"Write \(\sin3x-\sin x\) as a product.", r"\(2\cos2x\sin x\)", [("expand(expand_trig(sin(3*x)-sin(x)-2*cos(2*x)*sin(x)))","0")]),
     Q(r"State the general solution of \(\tan x=1\).", r"\(x=\tfrac\pi4+n\pi,\ n\in\mathbb Z\)", [("tan(pi/4+3*pi)","1")])],
 9: [Q(r"Find \(|\boldsymbol i-2\boldsymbol j+2\boldsymbol k|\).", r"\(3\)", [("Matrix([1,-2,2]).norm()","3")]),
     Q(r"Find \((2,1,-1)\cdot(1,3,4)\).", r"\(2+3-4=1\)", [("Matrix([2,1,-1]).dot(Matrix([1,3,4]))","1")]),
     Q(r"Are \(\boldsymbol i+\boldsymbol j\) and \(\boldsymbol i-\boldsymbol j+\boldsymbol k\) perpendicular?", r"Yes: \(1-1+0=0\).", [("Matrix([1,1,0]).dot(Matrix([1,-1,1]))","0")])],
 10: [Q(r"Find the vector resolute of \(2\boldsymbol i+3\boldsymbol j\) in the direction of \(\boldsymbol i\).", r"\(2\boldsymbol i\)", [("Matrix([2,3]).dot(Matrix([1,0]))","2")]),
      Q(r"Are \(A(0,0,0)\), \(B(1,2,3)\), \(C(3,6,9)\) collinear?", r"Yes: \(\overrightarrow{AC}=3\overrightarrow{AB}\).", [("Matrix([3,6,9])-3*Matrix([1,2,3])","Matrix([0,0,0])")]),
      Q(r"Find the work done by \(\boldsymbol F=2\boldsymbol i+\boldsymbol j\) N moving a body along \(3\boldsymbol i+4\boldsymbol j\) m.", r"\(6+4=10\) J", [("Matrix([2,1]).dot(Matrix([3,4]))","10")])],
 12: [Q(r"Write a vector equation of the line through \((1,0,2)\) parallel to \(\boldsymbol j\).", r"\(\boldsymbol r=\boldsymbol i+2\boldsymbol k+t\boldsymbol j\)"),
      Q(r"Find \(\boldsymbol i\times\boldsymbol j\) and \(\boldsymbol j\times\boldsymbol i\).", r"\(\boldsymbol k\) and \(-\boldsymbol k\)", [("Matrix([1,0,0]).cross(Matrix([0,1,0]))","Matrix([0,0,1])")]),
      Q(r"Find \((1,2,0)\times(0,0,1)\).", r"\((2,-1,0)\)", [("Matrix([1,2,0]).cross(Matrix([0,0,1]))","Matrix([2,-1,0])")])],
 13: [Q(r"Write the plane through the origin with normal \((1,-1,3)\).", r"\(x-y+3z=0\)"),
      Q(r"Find the distance from \((0,0,0)\) to \(x+2y+2z=9\).", r"\(\tfrac93=3\)", [("9/Matrix([1,2,2]).norm()","3")]),
      Q(r"Where does \(\boldsymbol r=t(1,1,1)\) meet \(x+y+z=6\)?", r"\(t=2\): \((2,2,2)\)", [("solve(3*m-6,m)","[2]")])],
}
