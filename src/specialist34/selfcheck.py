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
}
