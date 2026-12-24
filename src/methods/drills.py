#!/usr/bin/env python3
"""Tech-free drill sets: one lesson of 10 short Exam 1 style questions for each of Parts 1-10.
Writes src/methods/drills.js, which src/build.py appends after testprep.js (lessons 69-78).

Every answer is exact (surds, pi, e, log_e, fractions) and every question has a SymPy check in chk:
(expression, expected), both SymPy source. x and t are real symbols; k, n and p are plain symbols.
A failed check stops the build.

These lessons go after Part 11, so no existing lesson number or question id moves. Append new lessons at
the END of L, and give every new question a never-used id (d{lesson}q{n} at the time it was written).

Usage: python3 src/methods/drills.py   (needs: pip install sympy), then python3 src/build.py
"""
import json, os, re
import sympy

here = os.path.dirname(os.path.abspath(__file__))
FIRST = 69  # lessons 1-63 (original), 64-68 (Part 11), then these


def A(*lines):
    return r"\[\begin{aligned}" + r"\\".join(lines) + r"\end{aligned}\]"


def Q(sec, q, s, chk, mins=4, parts=None):
    d = dict(sec=sec, kind="drill", tech="TF", min=mins, q=q, s=s, chk=chk)
    if parts:
        d['parts'] = parts
    return d


L = []

# ---------------- Part 1: differentiation rules ----------------
L.append(dict(ch=1, focus="Tech-free drill for Part 1: ten quick derivatives, from the power rule to the chain, product and quotient rules, with exact answers. Aim for about 4 minutes each, no calculator.", qs=[
 Q("1C", r"Differentiate \(4x^3-5x^2+7x-2\).", (r"\[\begin{aligned}\frac{d}{dx}(4x^3-5x^2+7x-2)&=4(3x^2)-5(2x)+7-0&&\text{power rule on each term}\\&=\boxed{12x^2-10x+7}\end{aligned}\]"),
   [("diff(4*x**3-5*x**2+7*x-2,x)", "12*x**2-10*x+7")], 2),
 Q("1C", r"Find \(f'(x)\) for \(f(x)=\dfrac{3}{x^2}+2\sqrt{x}\), \(x\gt0\).",
   (r"\[\begin{aligned}f(x)&=3x^{-2}+2x^{\frac12}&&\text{write as powers}\\f'(x)&=3(-2)x^{-3}+2\cdot\tfrac12x^{-\frac12}\\&=-6x^{-3}+x^{-\frac12}\\&=\boxed{-\frac{6}{x^3}+\frac{1}{\sqrt x}}\end{aligned}\]"),
   [("diff(3/x**2+2*sqrt(x),x)", "-6/x**3+1/sqrt(x)")], 3),
 Q("1E", r"Differentiate \((2x-5)^4\).", (r"\[\begin{aligned}\frac{d}{dx}(2x-5)^4&=4(2x-5)^3\times2&&\text{chain rule}\\&=\boxed{8(2x-5)^3}\end{aligned}\]"),
   [("diff((2*x-5)**4,x)", "8*(2*x-5)**3")], 3),
 Q("1E", r"Differentiate \(\sqrt{x^2+9}\).", (r"\[\begin{aligned}\sqrt{x^2+9}&=(x^2+9)^{\frac12}&&\text{write as a power}\\\frac{d}{dx}(x^2+9)^{\frac12}&=\tfrac12(x^2+9)^{-\frac12}\times2x&&\text{chain rule}\\&=x(x^2+9)^{-\frac12}\\&=\boxed{\frac{x}{\sqrt{x^2+9}}}\end{aligned}\]"),
   [("diff(sqrt(x**2+9),x)", "x/sqrt(x**2+9)")], 4),
 Q("1F", r"Differentiate \(x^2e^{3x}\).", (r"\[\begin{aligned}u&=x^2,\ u'=2x;\quad v=e^{3x},\ v'=3e^{3x}\\\frac{dy}{dx}&=2xe^{3x}+x^2\cdot3e^{3x}&&\text{product rule}\\&=\boxed{xe^{3x}(3x+2)}&&\text{factorise}\end{aligned}\]"),
   [("diff(x**2*exp(3*x),x)", "x*exp(3*x)*(3*x+2)")], 4),
 Q("1G", r"Differentiate \(\dfrac{x+1}{x-2}\).", (r"\[\begin{aligned}u&=x+1,\ u'=1;\quad v=x-2,\ v'=1\\\frac{dy}{dx}&=\frac{1(x-2)-(x+1)(1)}{(x-2)^2}&&\text{quotient rule}\\&=\boxed{\frac{-3}{(x-2)^2}}\end{aligned}\]"),
   [("diff((x+1)/(x-2),x)", "-3/(x-2)**2")], 4),
 Q("1H", r"Differentiate \(\log_e(5x-1)\), \(x\gt\frac15\).", (r"\[\begin{aligned}\frac{d}{dx}\log_e(f(x))&=\frac{f'(x)}{f(x)}\\f(x)&=5x-1,\quad f'(x)=5\\\frac{d}{dx}\log_e(5x-1)&=\boxed{\frac{5}{5x-1}}\end{aligned}\]"),
   [("diff(log(5*x-1),x)", "5/(5*x-1)")], 2),
 Q("1I", r"Differentiate \(\tan(2x)\).", (r"\[\begin{aligned}\frac{d}{dx}\tan(2x)&=\frac{1}{\cos^2(2x)}\cdot2&&\text{chain rule}\\&=\boxed{\frac{2}{\cos^2(2x)}}\end{aligned}\]<p>This can also be written as \(2\sec^2(2x)\).</p>"),
   [("diff(tan(2*x),x)", "2/cos(2*x)**2")], 3),
 Q("1H", r"Let \(f(x)=e^{x^2}\). Find \(f'(1)\).", (r"\[\begin{aligned}f'(x)&=2xe^{x^2}&&\text{chain rule, inside derivative $2x$}\\f'(1)&=2(1)e^{1}\\&=\boxed{2e}\end{aligned}\]"),
   [("diff(exp(x**2),x).subs(x,1)", "2*E")], 3),
 Q("1I", r"Differentiate \(x\sin x\) and evaluate the derivative at \(x=\pi\).", (r"\[\begin{aligned}u&=x,\ u'=1;\quad v=\sin x,\ v'=\cos x\\\frac{dy}{dx}&=\sin x+x\cos x&&\text{product rule}\\x=\pi:\quad\frac{dy}{dx}&=\sin\pi+\pi\cos\pi\\&=0+\pi(-1)\\&=\boxed{-\pi}\end{aligned}\]"),
   [("diff(x*sin(x),x).subs(x,pi)", "-pi")], 4),
]))

# ---------------- Part 2: applications of differentiation ----------------
L.append(dict(ch=2, focus="Tech-free drill for Part 2: tangents, normals, stationary points, optimisation and rates, each a short exact calculation. About 5 minutes each, no calculator.", qs=[
 Q("2A", r"Find the equation of the tangent to \(y=x^2-3x\) at \(x=1\).", (r"\[\begin{aligned}x=1:\quad y&=1-3=-2&&\text{point $(1,-2)$}\\\frac{dy}{dx}&=2x-3\\m&=2(1)-3=-1\\y-(-2)&=-1(x-1)\\&\boxed{y=-x-1}\end{aligned}\]"),
   [("(x**2-3*x).subs(x,1)+diff(x**2-3*x,x).subs(x,1)*(x-1)", "-x-1")], 4),
 Q("2A", r"Find the equation of the normal to \(y=\sqrt x\) at \(x=4\).", (r"\[\begin{aligned}x=4:\quad y&=\sqrt4=2&&\text{point $(4,2)$}\\\frac{dy}{dx}&=\frac{1}{2\sqrt x}\\m_T&=\frac{1}{2\sqrt4}=\tfrac14\\m_N&=-4&&\text{negative reciprocal}\\y-2&=-4(x-4)\\&\boxed{y=-4x+18}\end{aligned}\]"),
   [("2-1/diff(sqrt(x),x).subs(x,4)*(x-4)", "-4*x+18")], 4),
 Q("2C", r"Find the coordinates and nature of the stationary points of \(y=x^3-12x\).", (r"\[\begin{aligned}\frac{dy}{dx}&=3x^2-12\\3x^2-12&=0\\x&=\pm2\\x=-2:\quad y&=-8+24=16\\x=2:\quad y&=8-24=-16\end{aligned}\]<p>Second derivative test:</p>\[\begin{aligned}\frac{d^2y}{dx^2}&=6x\\x=-2:\quad-12&\lt0&&\text{maximum}\\x=2:\quad12&\gt0&&\text{minimum}\end{aligned}\]<p>\(\boxed{(-2,16)\text{ local max},\ (2,-16)\text{ local min}}\)</p>"),
   [("solve(diff(x**3-12*x,x),x)", "[-2,2]"), ("[(x**3-12*x).subs(x,v) for v in (-2,2)]", "[16,-16]")], 5),
 Q("2B", r"State the interval on which \(f(x)=x^3-3x^2\) is strictly decreasing.", (r"\[\begin{aligned}f'(x)&=3x^2-6x\\&=3x(x-2)\\f'(x)=0:\quad x&=0\ \text{or}\ x=2\end{aligned}\]<p>\(f'(x)\) is an upright parabola, so it is negative for \(0\lt x\lt2\). Include the endpoints.</p>\[\begin{aligned}&\boxed{[0,2]}\end{aligned}\]"),
   [("solve_univariate_inequality(diff(x**3-3*x**2,x)<=0,x,relational=False)", "Interval(0,2)")], 4),
 Q("2D", r"Find the coordinates of the point of inflection of \(f(x)=x^3-6x^2+5\).", (r"\[\begin{aligned}f'(x)&=3x^2-12x\\f''(x)&=6x-12\\6x-12&=0\\x&=2&&\text{$f''(x)$ changes sign here}\\f(2)&=8-24+5=-11\\&\boxed{(2,-11)}\end{aligned}\]"),
   [("solve(diff(x**3-6*x**2+5,x,2),x)", "[2]"), ("(x**3-6*x**2+5).subs(x,2)", "-11")], 4),
 Q("2C", r"Find the exact coordinates of the stationary point of \(y=xe^{-x}\) and state its nature.", (r"\[\begin{aligned}u&=x,\ u'=1;\quad v=e^{-x},\ v'=-e^{-x}\\\frac{dy}{dx}&=e^{-x}-xe^{-x}&&\text{product rule}\\&=e^{-x}(1-x)\\1-x&=0&&\text{$e^{-x}\gt0$}\\x&=1\\y&=1\cdot e^{-1}=\tfrac1e\end{aligned}\]<p>\(\frac{dy}{dx}\gt0\) for \(x\lt1\) and \(\frac{dy}{dx}\lt0\) for \(x\gt1\), so it is a maximum.</p><p>\(\boxed{\left(1,\tfrac1e\right)\text{ local max}}\)</p>"),
   [("solve(diff(x*exp(-x),x),x)", "[1]"), ("(x*exp(-x)).subs(x,1)", "exp(-1)")], 5),
 Q("2F", r"A rectangle has perimeter \(20\) cm. Find the largest possible area.", (r"<p>Let one side be \(x\) cm. Two adjacent sides add to \(10\) cm, so the other is \(10-x\).</p>\[\begin{aligned}A&=x(10-x)\\&=10x-x^2\\\frac{dA}{dx}&=10-2x\\10-2x&=0\\x&=5&&\text{maximum, since $\frac{d^2A}{dx^2}=-2\lt0$}\\A&=5\times5\\&=\boxed{25\text{ cm}^2}\end{aligned}\]"),
   [("maximum(x*(10-x),x,Interval(0,10))", "25")], 5),
 Q("2G", r"Find the absolute maximum and minimum of \(f(x)=x^2-4x+1\) on \([0,5]\).", (r"\[\begin{aligned}f'(x)&=2x-4\\2x-4&=0\\x&=2\end{aligned}\]<p>Compare the values at the stationary point and the endpoints:</p>\[\begin{aligned}f(0)&=1\\f(2)&=4-8+1=-3\\f(5)&=25-20+1=6\end{aligned}\]<p>\(\boxed{\text{max }6,\ \text{min }-3}\)</p>"),
   [("maximum(x**2-4*x+1,x,Interval(0,5))", "6"), ("minimum(x**2-4*x+1,x,Interval(0,5))", "-3")], 4),
 Q("2H", r"The radius of a circle grows at \(2\) cm/s. How fast is the area growing when \(r=5\) cm?", (r"\[\begin{aligned}A&=\pi r^2\\\frac{dA}{dr}&=2\pi r\\\frac{dA}{dt}&=\frac{dA}{dr}\cdot\frac{dr}{dt}&&\text{chain rule for rates}\\&=2\pi r\times2\\r=5:\quad\frac{dA}{dt}&=2\pi(5)(2)\\&=\boxed{20\pi\text{ cm}^2\text{/s}}\end{aligned}\]"),
   [("diff(pi*x**2,x).subs(x,5)*2", "20*pi")], 4),
 Q("2I", r"Use a linear approximation of \(f(x)=\sqrt x\) at \(x=16\) to estimate \(\sqrt{16.1}\).", (r"\[\begin{aligned}f'(x)&=\frac{1}{2\sqrt x}\\f'(16)&=\tfrac18\\f(16+h)&\approx f(16)+hf'(16)&&\text{linear approximation, $h=0.1$}\\\sqrt{16.1}&\approx4+0.1\times\tfrac18\\&=\boxed{4.0125}\end{aligned}\]"),
   [("sqrt(16)+Rational(1,10)*diff(sqrt(x),x).subs(x,16)", "Rational(321,80)")], 4),
]))

# ---------------- Part 3: further differentiation ----------------
L.append(dict(ch=3, focus="Tech-free drill for Part 3: hybrid functions, derivative graphs and families of curves with a parameter. About 5 minutes each, no calculator.", qs=[
 Q("3B", r"\(f(x)=\begin{cases}x^2,&x\lt1\\ax+b,&x\ge1\end{cases}\) is differentiable at \(x=1\). Find \(a\) and \(b\).", (r"<p>Smooth at \(x=1\), so the gradients are equal:</p>\[\begin{aligned}2x&=a\ \text{at }x=1\\a&=2\end{aligned}\]<p>Continuous at \(x=1\), so the values are equal:</p>\[\begin{aligned}1^2&=a(1)+b\\1&=2+b\\b&=-1\\&\boxed{a=2,\ b=-1}\end{aligned}\]"),
   [("solve([k+n-1, k-diff(x**2,x).subs(x,1)],[k,n])", "{k:2,n:-1}")], 5),
 Q("3B", r"\(g(x)=\begin{cases}e^{x},&x\le0\\1+kx,&x\gt0\end{cases}\). Find \(k\) so that \(g\) is differentiable at \(x=0\).", (r"<p>Both rules equal \(1\) at \(x=0\), so \(g\) is continuous for every \(k\). Now make the gradients equal at \(x=0\):</p>\[\begin{aligned}\frac{d}{dx}(e^x)&=e^x=e^0=1\\\frac{d}{dx}(1+kx)&=k\\&\boxed{k=1}\end{aligned}\]"),
   [("diff(exp(x),x).subs(x,0)", "1")], 4),
 Q("3A", r"Let \(f(x)=x^3-3x\). Where does the graph of \(y=f'(x)\) cut the \(x\)-axis, and what happens on the graph of \(f\) there?", (r"\[\begin{aligned}f'(x)&=3x^2-3\\3x^2-3&=0&&\text{cuts the $x$-axis}\\x^2&=1\\&\boxed{x=\pm1}\end{aligned}\]<p>\(f'(x)=0\) means the gradient of \(f\) is zero, so these are the stationary points of \(f\): a local maximum at \(x=-1\) and a local minimum at \(x=1\).</p>"),
   [("solve(diff(x**3-3*x,x),x)", "[-1,1]")], 4),
 Q("3A", r"\(f'(x)=(x-1)(x+2)^2\). State the nature of each stationary point of \(f\).", (r"\[\begin{aligned}f'(x)=0:\quad x&=1\ \text{or}\ x=-2\end{aligned}\]<p>\((x+2)^2\ge0\), so the sign of \(f'(x)\) is the sign of \(x-1\).</p><p>At \(x=1\), \(f'(x)\) goes from negative to positive:</p><p>\(\boxed{\text{local min}}\)</p><p>At \(x=-2\), \(f'(x)\) is negative on both sides:</p><p>\(\boxed{\text{stationary point of inflection}}\)</p>"),
   [("solve((x-1)*(x+2)**2,x)", "[-2,1]"), ("[((x-1)*(x+2)**2).subs(x,v) for v in (-3,-1,0,2)]", "[-4,-2,-4,16]")], 5),
 Q("3C", r"Find the coordinates of the turning point of \(y=x^2-2kx+3\) in terms of \(k\).", (r"\[\begin{aligned}\frac{dy}{dx}&=2x-2k\\2x-2k&=0\\x&=k\\y&=k^2-2k(k)+3\\&=3-k^2\\&\boxed{(k,\,3-k^2)}\end{aligned}\]"),
   [("solve(diff(x**2-2*k*x+3,x),x)", "[k]"), ("(x**2-2*k*x+3).subs(x,k)", "3-k**2")], 4),
 Q("3C", r"For which values of \(k\) does \(y=x^3-kx\) have no stationary points?", (r"\[\begin{aligned}\frac{dy}{dx}&=3x^2-k\\3x^2-k&=0\\x^2&=\tfrac k3\end{aligned}\]<p>\(x^2\) cannot be negative, so there is no solution when \(\frac k3\lt0\).</p>\[\begin{aligned}&\boxed{k\lt0}\end{aligned}\]"),
   [("diff(x**3-k*x,x)", "3*x**2-k")], 4),
 Q("3C", r"The tangent to \(y=e^{kx}\) at \(x=0\) passes through \((2,0)\). Find \(k\).", (r"\[\begin{aligned}x=0:\quad y&=e^0=1&&\text{point $(0,1)$}\\\frac{dy}{dx}&=ke^{kx}\\m&=ke^0=k\\y&=kx+1&&\text{equation of the tangent}\end{aligned}\]<p>The tangent passes through \((2,0)\):</p>\[\begin{aligned}0&=2k+1\\&\boxed{k=-\tfrac12}\end{aligned}\]"),
   [("solve(1+diff(exp(k*x),x).subs(x,0)*2,k)", "[-Rational(1,2)]")], 4),
 Q("3D", r"Find the stationary points of \(f(x)=x^4-4x^3\) and state their nature.", (r"\[\begin{aligned}f'(x)&=4x^3-12x^2\\&=4x^2(x-3)\\f'(x)=0:\quad x&=0\ \text{or}\ x=3\\f(0)&=0\\f(3)&=81-108=-27\end{aligned}\]<p>\(4x^2\ge0\), so the sign of \(f'(x)\) is the sign of \(x-3\). It is negative on both sides of \(x=0\), and changes from negative to positive at \(x=3\).</p><p>\(\boxed{(0,0)\text{ stationary inflection},\ (3,-27)\text{ local min}}\)</p>"),
   [("solve(diff(x**4-4*x**3,x),x)", "[0,3]"), ("(x**4-4*x**3).subs(x,3)", "-27")], 5),
 Q("3D", r"Find the stationary points of \(f(x)=x^2e^{-x}\) and state their nature.", (r"\[\begin{aligned}u&=x^2,\ u'=2x;\quad v=e^{-x},\ v'=-e^{-x}\\f'(x)&=2xe^{-x}-x^2e^{-x}&&\text{product rule}\\&=xe^{-x}(2-x)\\f'(x)=0:\quad x&=0\ \text{or}\ x=2&&\text{$e^{-x}\gt0$}\\f(0)&=0\\f(2)&=4e^{-2}=\frac{4}{e^2}\end{aligned}\]<p>\(f'(x)\) is negative for \(x\lt0\), positive for \(0\lt x\lt2\) and negative for \(x\gt2\).</p><p>\(\boxed{(0,0)\text{ local min},\ \left(2,\tfrac{4}{e^2}\right)\text{ local max}}\)</p>"),
   [("solve(diff(x**2*exp(-x),x),x)", "[0,2]"), ("(x**2*exp(-x)).subs(x,2)", "4*exp(-2)")], 5),
 Q("3B", r"State where \(f(x)=|x-3|+1\) is not differentiable, and give \(f'(x)\) elsewhere.", (r"<p>Write \(f\) without the modulus:</p>\[\begin{aligned}x\lt3:\quad f(x)&=-(x-3)+1=-x+4\\x\ge3:\quad f(x)&=(x-3)+1=x-2\end{aligned}\]<p>The gradients are \(-1\) and \(1\), which are different, so there is a corner at</p>\[\begin{aligned}&\boxed{x=3}\\f'(x)&=\boxed{\begin{cases}-1,&x\lt3\\1,&x\gt3\end{cases}}\end{aligned}\]"),
   [("solve(x-3,x)", "[3]")], 4),
]))

# ---------------- Part 4: antidifferentiation ----------------
L.append(dict(ch=4, focus="Tech-free drill for Part 4: ten antiderivatives, including finding the constant and integration by recognition. About 4 minutes each, no calculator.", qs=[
 Q("4A", r"Find \(\displaystyle\int(6x^2-4x+3)\,dx\).", (r"\[\begin{aligned}\int(6x^2-4x+3)\,dx&=\frac{6x^3}3-\frac{4x^2}2+3x+c\\&=\boxed{2x^3-2x^2+3x+c}\end{aligned}\]"),
   [("diff(2*x**3-2*x**2+3*x,x)", "6*x**2-4*x+3")], 2),
 Q("4A", r"Find \(\displaystyle\int\left(\frac{1}{x^3}+\sqrt x\right)dx\), \(x\gt0\).", (r"\[\begin{aligned}\int\left(\frac1{x^3}+\sqrt x\right)dx&=\int\left(x^{-3}+x^{\frac12}\right)dx&&\text{write as powers}\\&=\frac{x^{-2}}{-2}+\frac{x^{\frac32}}{\frac32}+c\\&=\boxed{-\frac{1}{2x^2}+\frac23x^{\frac32}+c}\end{aligned}\]"),
   [("diff(-1/(2*x**2)+Rational(2,3)*x**Rational(3,2),x)", "1/x**3+sqrt(x)")], 4),
 Q("4B", r"Find \(\displaystyle\int(3x-1)^5\,dx\).", (r"\[\begin{aligned}\int(3x-1)^5\,dx&=\frac{(3x-1)^6}{3\times6}+c&&\text{$a=3$, $n=5$}\\&=\boxed{\frac{(3x-1)^6}{18}+c}\end{aligned}\]"),
   [("diff((3*x-1)**6/18,x)", "(3*x-1)**5")], 3),
 Q("4C", r"Find an antiderivative of \(e^{2x}+\dfrac{4}{2x+1}\), \(x\gt-\frac12\).", (r"\[\begin{aligned}\int\left(e^{2x}+\frac4{2x+1}\right)dx&=\tfrac12e^{2x}+4\times\tfrac12\log_e(2x+1)+c\end{aligned}\]<p>'An antiderivative' means any one of them, so take \(c=0\):</p>\[\begin{aligned}&\boxed{\tfrac12e^{2x}+2\log_e(2x+1)}\end{aligned}\]"),
   [("diff(exp(2*x)/2+2*log(2*x+1),x)", "exp(2*x)+4/(2*x+1)")], 4),
 Q("4C", r"Find \(\displaystyle\int\sin(3x)\,dx\).", (r"\[\begin{aligned}\int\sin(kx)\,dx&=-\frac1k\cos(kx)+c\\\int\sin(3x)\,dx&=\boxed{-\tfrac13\cos(3x)+c}&&\text{$k=3$}\end{aligned}\]"),
   [("diff(-cos(3*x)/3,x)", "sin(3*x)")], 2),
 Q("4C", r"Find \(\displaystyle\int\left(\cos\tfrac{x}{2}-e^{-x}\right)dx\).", (r"\[\begin{aligned}\int\left(\cos\tfrac x2-e^{-x}\right)dx&=\frac1{1/2}\sin\tfrac x2-\frac1{-1}e^{-x}+c\\&=\boxed{2\sin\tfrac x2+e^{-x}+c}\end{aligned}\]"),
   [("diff(2*sin(x/2)+exp(-x),x)", "cos(x/2)-exp(-x)")], 3),
 Q("4D", r"\(f'(x)=4x-3\) and \(f(1)=5\). Find \(f(x)\).", (r"\[\begin{aligned}f(x)&=\int(4x-3)\,dx\\&=2x^2-3x+c\end{aligned}\]<p>Substitute \(f(1)=5\):</p>\[\begin{aligned}2-3+c&=5\\c&=6\\f(x)&=\boxed{2x^2-3x+6}\end{aligned}\]"),
   [("diff(2*x**2-3*x+6,x)", "4*x-3"), ("(2*x**2-3*x+6).subs(x,1)", "5")], 4),
 Q("4D", r"\(f'(x)=e^{x}-2\) and \(f(0)=4\). Find \(f(x)\).", (r"\[\begin{aligned}f(x)&=\int(e^x-2)\,dx\\&=e^x-2x+c\end{aligned}\]<p>Substitute \(f(0)=4\):</p>\[\begin{aligned}1-0+c&=4\\c&=3\\f(x)&=\boxed{e^x-2x+3}\end{aligned}\]"),
   [("diff(exp(x)-2*x+3,x)", "exp(x)-2"), ("(exp(x)-2*x+3).subs(x,0)", "4")], 4),
 Q("4E", r"Differentiate \(x\log_e x\). Hence find \(\displaystyle\int\log_e x\,dx\).", (r"\[\begin{aligned}\frac{d}{dx}(x\log_ex)&=1\times\log_ex+x\times\frac1x&&\text{product rule}\\&=\log_ex+1\end{aligned}\]<p>Antidifferentiate both sides:</p>\[\begin{aligned}x\log_ex&=\int\log_ex\,dx+\int1\,dx\\\int\log_ex\,dx&=\boxed{x\log_ex-x+c}\end{aligned}\]"),
   [("diff(x*log(x),x)", "log(x)+1"), ("diff(x*log(x)-x,x)", "log(x)")], 5),
 Q("4E", r"Differentiate \((x^2+1)^4\). Hence find \(\displaystyle\int x(x^2+1)^3\,dx\).", (r"\[\begin{aligned}\frac{d}{dx}(x^2+1)^4&=4(x^2+1)^3\times2x&&\text{chain rule}\\&=8x(x^2+1)^3\end{aligned}\]<p>Antidifferentiate both sides:</p>\[\begin{aligned}\int8x(x^2+1)^3\,dx&=(x^2+1)^4+c\end{aligned}\]<p>Divide both sides by \(8\):</p>\[\begin{aligned}\int x(x^2+1)^3\,dx&=\boxed{\tfrac18(x^2+1)^4+c}\end{aligned}\]"),
   [("diff((x**2+1)**4,x)", "8*x*(x**2+1)**3"), ("diff((x**2+1)**4/8,x)", "x*(x**2+1)**3")], 5),
]))

# ---------------- Part 5: definite integrals and area ----------------
L.append(dict(ch=5, focus="Tech-free drill for Part 5: definite integrals, areas, average value, kinematics and the trapezium rule, all exact. About 5 minutes each, no calculator.", qs=[
 Q("5A", r"Evaluate \(\displaystyle\int_1^3(2x+1)\,dx\).", (r"\[\begin{aligned}\int_1^3(2x+1)\,dx&=\left[x^2+x\right]_1^3\\&=(9+3)-(1+1)\\&=\boxed{10}\end{aligned}\]"),
   [("integrate(2*x+1,(x,1,3))", "10")], 3),
 Q("5A", r"Evaluate \(\displaystyle\int_0^{\frac\pi2}\cos x\,dx\).", (r"\[\begin{aligned}\int_0^{\frac\pi2}\cos x\,dx&=\left[\sin x\right]_0^{\frac\pi2}\\&=1-0\\&=\boxed{1}\end{aligned}\]"),
   [("integrate(cos(x),(x,0,pi/2))", "1")], 2),
 Q("5A", r"Evaluate \(\displaystyle\int_0^{\log_e3}e^{2x}\,dx\).", (r"\[\begin{aligned}\int_0^{\log_e3}e^{2x}\,dx&=\left[\tfrac12e^{2x}\right]_0^{\log_e3}\\&=\tfrac12\left(e^{2\log_e3}-e^0\right)\\&=\tfrac12(9-1)&&\text{$e^{2\log_e3}=3^2$}\\&=\boxed{4}\end{aligned}\]"),
   [("integrate(exp(2*x),(x,0,log(3)))", "4")], 4),
 Q("5A", r"Evaluate \(\displaystyle\int_1^4\frac{1}{\sqrt x}\,dx\).", (r"\[\begin{aligned}\int_1^4x^{-\frac12}\,dx&=\left[2\sqrt x\right]_1^4\\&=4-2\\&=\boxed{2}\end{aligned}\]"),
   [("integrate(1/sqrt(x),(x,1,4))", "2")], 3),
 Q("5B", r"Given \(\displaystyle\int_0^3f(x)\,dx=5\), evaluate \(\displaystyle\int_0^3\big(2f(x)+1\big)\,dx\).", (r"\[\begin{aligned}\int_0^3\big(2f(x)+1\big)\,dx&=2\int_0^3f(x)\,dx+\int_0^31\,dx\\&=2\times5+\left[x\right]_0^3\\&=10+3\\&=\boxed{13}\end{aligned}\]"),
   [("2*5+integrate(1,(x,0,3))", "13")], 3),
 Q("5C", r"Find the area enclosed by \(y=x^2-4\) and the \(x\)-axis.", (r"\[\begin{aligned}x^2-4&=0&&\text{find the intercepts}\\x&=\pm2\end{aligned}\]<p>The curve is below the \(x\)-axis between them, so the area is the negative of the integral.</p>\[\begin{aligned}A&=-\int_{-2}^2(x^2-4)\,dx\\&=-\left[\frac{x^3}3-4x\right]_{-2}^2\\&=-\left(\left(\tfrac83-8\right)-\left(-\tfrac83+8\right)\right)\\&=16-\tfrac{16}3\\&=\boxed{\tfrac{32}{3}}\end{aligned}\]"),
   [("-integrate(x**2-4,(x,-2,2))", "Rational(32,3)")], 5),
 Q("5D", r"Find the area enclosed by \(y=x\) and \(y=x^2\).", (r"\[\begin{aligned}x^2&=x&&\text{find the intersections}\\x(x-1)&=0\\x&=0\text{ or }x=1\end{aligned}\]<p>Between them the line is on top.</p>\[\begin{aligned}A&=\int_0^1(x-x^2)\,dx&&\text{top $-$ bottom}\\&=\left[\frac{x^2}2-\frac{x^3}3\right]_0^1\\&=\tfrac12-\tfrac13\\&=\boxed{\tfrac16}\end{aligned}\]"),
   [("integrate(x-x**2,(x,0,1))", "Rational(1,6)")], 5),
 Q("5F", r"Find the average value of \(f(x)=x^2\) over \([0,3]\).", (r"\[\begin{aligned}\text{Average}&=\frac1{3-0}\int_0^3x^2\,dx\\&=\tfrac13\left[\frac{x^3}3\right]_0^3\\&=\tfrac13\times9\\&=\boxed{3}\end{aligned}\]"),
   [("integrate(x**2,(x,0,3))/3", "3")], 3),
 Q("5H", r"A particle has velocity \(v(t)=6t-3t^2\) m/s. Find its displacement over the first \(2\) seconds, and the distance travelled.", (r"\[\begin{aligned}\text{displacement}&=\int_0^2(6t-3t^2)\,dt\\&=\left[3t^2-t^3\right]_0^2\\&=12-8\\&=\boxed{4\text{ m}}\end{aligned}\]<p>Check whether the particle turns around:</p>\[\begin{aligned}v&=3t(2-t)\end{aligned}\]<p>\(v\ge0\) for \(0\le t\le2\), so it never moves backwards. The distance is the same as the displacement.</p>\[\begin{aligned}\text{distance}&=\boxed{4\text{ m}}\end{aligned}\]"),
   [("integrate(6*t-3*t**2,(t,0,2))", "4")], 5),
 Q("5E", r"Use the trapezium rule with strips of width \(1\) to estimate \(\displaystyle\int_0^2x^2\,dx\). Is it an over- or under-estimate?", (r"<p>The \(x\)-values are \(0,1,2\) and the \(y\)-values are \(0,1,4\).</p>\[\begin{aligned}\int_0^2x^2\,dx&\approx\tfrac12\times1\times\big(0+2(1)+4\big)&&\text{trapezium rule}\\&=\boxed{3}\\\int_0^2x^2\,dx&=\left[\frac{x^3}3\right]_0^2=\tfrac83&&\text{exact value}\end{aligned}\]<p>\(3\gt\frac83\), so it is an \(\boxed{\text{overestimate}}\). The curve is concave up, so the trapeziums lie above it.</p>"),
   [("Rational(1,2)*(0+2*1+4)", "3"), ("integrate(x**2,(x,0,2))", "Rational(8,3)")], 5),
]))

# ---------------- Part 6: probability foundations ----------------
L.append(dict(ch=6, focus="Tech-free drill for Part 6: probability rules, conditional probability, independence and counting, with exact fractions or decimals. About 4 minutes each.", qs=[
 Q("6B", r"\(\Pr(A)=0.5\), \(\Pr(B)=0.4\), \(\Pr(A\cap B)=0.2\). Find \(\Pr(A\cup B)\).", (r"\[\begin{aligned}\Pr(A\cup B)&=\Pr(A)+\Pr(B)-\Pr(A\cap B)&&\text{addition rule}\\&=0.5+0.4-0.2\\&=\boxed{0.7}\end{aligned}\]"),
   [("Rational(5,10)+Rational(4,10)-Rational(2,10)", "Rational(7,10)")], 2),
 Q("6C", r"With the probabilities of the previous question, find \(\Pr(A\mid B)\).", (r"\[\begin{aligned}\Pr(A\mid B)&=\frac{\Pr(A\cap B)}{\Pr(B)}&&\text{conditional probability}\\&=\frac{0.2}{0.4}\\&=\boxed{0.5}\end{aligned}\]"),
   [("Rational(2,10)/Rational(4,10)", "Rational(1,2)")], 2),
 Q("6D", r"Are \(A\) and \(B\) in the previous two questions independent? Give a reason.", (r"<p>Compare \(\Pr(A)\times\Pr(B)\) with \(\Pr(A\cap B)\).</p>\[\begin{aligned}\Pr(A)\times\Pr(B)&=0.5\times0.4=0.2\\\Pr(A\cap B)&=0.2\end{aligned}\]<p>They are equal, so the answer is \(\boxed{\text{yes, independent}}\).</p>"),
   [("Rational(5,10)*Rational(4,10)", "Rational(2,10)")], 3),
 Q("6B", r"\(\Pr(A')=0.35\) and \(\Pr(A\cap B')=0.4\). Find \(\Pr(A\cap B)\).", (r"\[\begin{aligned}\Pr(A)&=1-\Pr(A')&&\text{complement}\\&=1-0.35=0.65\\\Pr(A)&=\Pr(A\cap B)+\Pr(A\cap B')\\0.65&=\Pr(A\cap B)+0.4\\\Pr(A\cap B)&=\boxed{0.25}\end{aligned}\]"),
   [("1-Rational(35,100)-Rational(4,10)", "Rational(1,4)")], 3),
 Q("6A", r"Two fair dice are rolled. Find the probability the sum is \(8\).", (r"<p>There are \(36\) equally likely outcomes. Those with a sum of \(8\) are \((2,6)\), \((3,5)\), \((4,4)\), \((5,3)\) and \((6,2)\).</p>\[\begin{aligned}\Pr(\text{sum is }8)&=\boxed{\tfrac{5}{36}}\end{aligned}\]"),
   [("Rational(len([1 for a in range(1,7) for b in range(1,7) if a+b==8]),36)", "Rational(5,36)")], 3),
 Q("6E", r"A bag has \(3\) red and \(2\) blue balls. Two are drawn without replacement. Find the probability both are red.", (r"\[\begin{aligned}\Pr(RR)&=\Pr(R_1)\times\Pr(R_2\mid R_1)&&\text{multiplication rule}\\&=\tfrac35\times\tfrac24&&\text{one fewer red, one fewer ball}\\&=\boxed{\tfrac{3}{10}}\end{aligned}\]"),
   [("Rational(3,5)*Rational(2,4)", "Rational(3,10)")], 3),
 Q("6F", r"\(\Pr(B)=0.3\), \(\Pr(A\mid B)=0.6\), \(\Pr(A\mid B')=0.2\). Find \(\Pr(A)\).", (r"\[\begin{aligned}\Pr(A)&=\Pr(B)\Pr(A\mid B)+\Pr(B')\Pr(A\mid B')&&\text{total probability}\\&=0.3\times0.6+0.7\times0.2\\&=0.18+0.14\\&=\boxed{0.32}\end{aligned}\]"),
   [("Rational(3,10)*Rational(6,10)+Rational(7,10)*Rational(2,10)", "Rational(32,100)")], 4),
 Q("6F", r"With the probabilities of the previous question, find \(\Pr(B\mid A)\).", (r"<p>From the previous question, \(\Pr(A\cap B)=0.18\) and \(\Pr(A)=0.32\).</p>\[\begin{aligned}\Pr(B\mid A)&=\frac{\Pr(A\cap B)}{\Pr(A)}&&\text{conditional probability}\\&=\frac{0.18}{0.32}\\&=\boxed{\tfrac{9}{16}}\end{aligned}\]"),
   [("Rational(18,100)/Rational(32,100)", "Rational(9,16)")], 3),
 Q("6G", r"How many different arrangements are there of the letters of LEVEL?", (r"<p>There are \(5\) letters, with \(2\) Ls and \(2\) Es. Swapping identical letters gives nothing new, so divide by \(2!\) for each pair.</p>\[\begin{aligned}\frac{5!}{2!\,2!}&=\frac{120}4\\&=\boxed{30}\end{aligned}\]"),
   [("factorial(5)/(factorial(2)*factorial(2))", "30")], 3),
 Q("6G", r"A committee of \(3\) is chosen from \(4\) women and \(3\) men. Find the probability it has exactly \(2\) women.", (r"<p>Choose \(2\) of the \(4\) women and \(1\) of the \(3\) men:</p>\[\begin{aligned}\Pr(\text{2 women})&=\frac{\binom42\binom31}{\binom73}\\&=\frac{6\times3}{35}\\&=\boxed{\tfrac{18}{35}}\end{aligned}\]"),
   [("binomial(4,2)*binomial(3,1)/binomial(7,3)", "Rational(18,35)")], 4),
]))

# ---------------- Part 7: discrete random variables and the binomial ----------------
L.append(dict(ch=7, focus="Tech-free drill for Part 7: discrete distributions, mean and variance, and binomial probabilities by hand. About 4 minutes each.", qs=[
 Q("7B", r"\(\Pr(X=x)=kx\) for \(x=1,2,3,4\). Find \(k\).", (r"\[\begin{aligned}k+2k+3k+4k&=1&&\text{probabilities add to 1}\\10k&=1\\&\boxed{k=\tfrac{1}{10}}\end{aligned}\]"),
   [("solve(k*(1+2+3+4)-1,k)", "[Rational(1,10)]")], 2),
 Q("7C", r"For \(X\) in the previous question, find \(\operatorname{E}(X)\).", (r"\[\begin{aligned}\operatorname{E}(X)&=\sum x\Pr(X=x)\\&=1\times\tfrac1{10}+2\times\tfrac2{10}+3\times\tfrac3{10}+4\times\tfrac4{10}\\&=\tfrac{1+4+9+16}{10}\\&=\boxed{3}\end{aligned}\]"),
   [("sum(Rational(v,10)*v for v in range(1,5))", "3")], 3),
 Q("7D", r"For the same \(X\), find \(\operatorname{Var}(X)\).", (r"\[\begin{aligned}\operatorname{E}(X^2)&=1\times\tfrac1{10}+4\times\tfrac2{10}+9\times\tfrac3{10}+16\times\tfrac4{10}\\&=\tfrac{1+8+27+64}{10}=10\\\operatorname{Var}(X)&=\operatorname{E}(X^2)-[\operatorname{E}(X)]^2\\&=10-3^2\\&=\boxed{1}\end{aligned}\]"),
   [("sum(Rational(v,10)*v**2 for v in range(1,5))-3**2", "1")], 4),
 Q("7E", r"\(\operatorname{E}(X)=3\) and \(\operatorname{Var}(X)=1\). Find \(\operatorname{E}(2X+3)\) and \(\operatorname{Var}(2X+3)\).", (r"\[\begin{aligned}\operatorname{E}(2X+3)&=2\operatorname{E}(X)+3\\&=2(3)+3\\&=\boxed{9}\\\operatorname{Var}(2X+3)&=2^2\operatorname{Var}(X)&&\text{adding 3 does not change the spread}\\&=4\times1\\&=\boxed{4}\end{aligned}\]"),
   [("2*3+3", "9"), ("2**2*1", "4")], 3),
 Q("7F", r"\(X\sim\operatorname{Bi}(4,\tfrac12)\). Find \(\Pr(X=2)\).", (r"\[\begin{aligned}\Pr(X=2)&=\binom42\left(\tfrac12\right)^2\left(\tfrac12\right)^2\\&=\tfrac{6}{16}\\&=\boxed{\tfrac38}\end{aligned}\]"),
   [("binomial(4,2)*Rational(1,2)**4", "Rational(3,8)")], 3),
 Q("7F", r"\(X\sim\operatorname{Bi}(3,\tfrac13)\). Find \(\Pr(X\ge1)\).", (r"\[\begin{aligned}\Pr(X\ge1)&=1-\Pr(X=0)&&\text{complement}\\&=1-\left(\tfrac23\right)^3\\&=1-\tfrac8{27}\\&=\boxed{\tfrac{19}{27}}\end{aligned}\]"),
   [("1-Rational(2,3)**3", "Rational(19,27)")], 3),
 Q("7G", r"\(X\sim\operatorname{Bi}(n,p)\) has mean \(6\) and variance \(4\). Find \(n\) and \(p\).", (r"\[\begin{aligned}np&=6&&\text{mean}\\np(1-p)&=4&&\text{variance}\\1-p&=\tfrac46=\tfrac23&&\text{divide}\\p&=\tfrac13\\n&=\frac6{1/3}=18\end{aligned}\]<p>\(\boxed{p=\tfrac13,\ n=18}\)</p>"),
   [("solve([n*p-6,n*p*(1-p)-4],[n,p])", "[(18,Rational(1,3))]")], 4),
 Q("7G", r"\(X\sim\operatorname{Bi}(20,0.25)\). Find the mean and the standard deviation of \(X\).", (r"\[\begin{aligned}\operatorname{E}(X)&=np\\&=20\times0.25\\&=\boxed{5}\\\operatorname{sd}(X)&=\sqrt{np(1-p)}\\&=\sqrt{20\times\tfrac14\times\tfrac34}\\&=\sqrt{\tfrac{15}4}\\&=\boxed{\tfrac{\sqrt{15}}{2}}\end{aligned}\]"),
   [("20*Rational(1,4)", "5"), ("sqrt(20*Rational(1,4)*Rational(3,4))", "sqrt(15)/2")], 4),
 Q("7H", r"\(X\sim\operatorname{Bi}(5,\tfrac12)\). Find \(\Pr(X=5\mid X\ge4)\).", (r"\[\begin{aligned}\Pr(X=5)&=\left(\tfrac12\right)^5=\tfrac1{32}\\\Pr(X\ge4)&=\binom54\left(\tfrac12\right)^5+\left(\tfrac12\right)^5=\tfrac{6}{32}\end{aligned}\]<p>\(X=5\) is included in \(X\ge4\), so</p>\[\begin{aligned}\Pr(X=5\mid X\ge4)&=\frac{\Pr(X=5)}{\Pr(X\ge4)}&&\text{conditional probability}\\&=\frac{1/32}{6/32}\\&=\boxed{\tfrac16}\end{aligned}\]"),
   [("Rational(1,32)/(binomial(5,4)*Rational(1,32)+Rational(1,32))", "Rational(1,6)")], 4),
 Q("7H", r"A fair die is rolled \(n\) times. Find the smallest \(n\) with \(\Pr(\text{at least one six})\gt\frac12\). (Use \(5^3=125\), \(6^3=216\), \(5^4=625\), \(6^4=1296\).)", (r"\[\begin{aligned}\Pr(\text{at least one six})&=1-\left(\tfrac56\right)^n&&\text{complement}\\1-\left(\tfrac56\right)^n&\gt\tfrac12\\\left(\tfrac56\right)^n&\lt\tfrac12\end{aligned}\]<p>Test values:</p>\[\begin{aligned}\left(\tfrac56\right)^3&=\tfrac{125}{216}\approx0.58&&\text{not less than $\frac12$}\\\left(\tfrac56\right)^4&=\tfrac{625}{1296}\approx0.48&&\text{less than $\frac12$}\end{aligned}\]<p>The smallest value is \(\boxed{n=4}\).</p>"),
   [("[Rational(5,6)**v < Rational(1,2) for v in (3,4)]", "[False, True]")], 5),
]))

# ---------------- Part 8: continuous random variables ----------------
L.append(dict(ch=8, focus="Tech-free drill for Part 8: density functions, probabilities, means, variances and medians by integration. About 5 minutes each, no calculator.", qs=[
 Q("8A", r"\(f(x)=kx^2\) for \(0\le x\le3\) (and \(0\) elsewhere) is a probability density function. Find \(k\).", (r"\[\begin{aligned}\int_0^3kx^2\,dx&=1&&\text{total area is 1}\\k\left[\frac{x^3}3\right]_0^3&=1\\9k&=1\\&\boxed{k=\tfrac19}\end{aligned}\]"),
   [("solve(integrate(k*x**2,(x,0,3))-1,k)", "[Rational(1,9)]")], 3),
 Q("8B", r"For the density in the previous question, find \(\Pr(X\lt1)\).", (r"\[\begin{aligned}\Pr(X\lt1)&=\int_0^1\frac{x^2}9\,dx\\&=\left[\frac{x^3}{27}\right]_0^1\\&=\boxed{\tfrac{1}{27}}\end{aligned}\]"),
   [("integrate(x**2/9,(x,0,1))", "Rational(1,27)")], 3),
 Q("8C", r"For the same density, find \(\operatorname{E}(X)\) and \(\operatorname{E}(3X+1)\).", (r"\[\begin{aligned}\operatorname{E}(X)&=\int_0^3x\cdot\frac{x^2}9\,dx&&\text{$\int xf(x)\,dx$}\\&=\left[\frac{x^4}{36}\right]_0^3\\&=\tfrac{81}{36}\\&=\boxed{\tfrac94}\\\operatorname{E}(3X+1)&=3\operatorname{E}(X)+1\\&=\tfrac{27}{4}+1\\&=\boxed{\tfrac{31}{4}}\end{aligned}\]"),
   [("integrate(x**3/9,(x,0,3))", "Rational(9,4)"), ("3*Rational(9,4)+1", "Rational(31,4)")], 5),
 Q("8A", r"\(f(x)=ke^{-x}\) for \(0\le x\le\log_e2\) (and \(0\) elsewhere) is a density function. Find \(k\).", (r"\[\begin{aligned}\int_0^{\log_e2}ke^{-x}\,dx&=1&&\text{total area is 1}\\k\left[-e^{-x}\right]_0^{\log_e2}&=1\\k\left(-\tfrac12+1\right)&=1\\\tfrac12k&=1\\&\boxed{k=2}\end{aligned}\]"),
   [("solve(integrate(k*exp(-x),(x,0,log(2)))-1,k)", "[2]")], 4),
 Q("8B", r"\(f(x)=\tfrac12\sin x\) for \(0\le x\le\pi\). Find \(\Pr\left(X\lt\frac\pi3\right)\).", (r"\[\begin{aligned}\Pr\left(X\lt\tfrac\pi3\right)&=\int_0^{\frac\pi3}\tfrac12\sin x\,dx\\&=\tfrac12\left[-\cos x\right]_0^{\frac\pi3}\\&=\tfrac12\left(-\tfrac12+1\right)\\&=\boxed{\tfrac14}\end{aligned}\]"),
   [("integrate(sin(x)/2,(x,0,pi/3))", "Rational(1,4)")], 4),
 Q("8D", r"\(f(x)=2x\) for \(0\le x\le1\). Find the median of \(X\).", (r"\[\begin{aligned}\int_0^m2x\,dx&=\tfrac12&&\text{half the area}\\\left[x^2\right]_0^m&=\tfrac12\\m^2&=\tfrac12\\&\boxed{m=\tfrac{\sqrt2}{2}}&&\text{$m\ge0$}\end{aligned}\]"),
   [("[v for v in solve(integrate(2*x,(x,0,t))-Rational(1,2),t) if v>0]", "[sqrt(2)/2]")], 4),
 Q("8C", r"\(f(x)=2x\) for \(0\le x\le1\). Find \(\operatorname{Var}(X)\).", (r"\[\begin{aligned}\operatorname{E}(X)&=\int_0^1x\cdot2x\,dx\\&=\left[\frac{2x^3}3\right]_0^1=\tfrac23\\\operatorname{E}(X^2)&=\int_0^1x^2\cdot2x\,dx\\&=\left[\frac{x^4}2\right]_0^1=\tfrac12\\\operatorname{Var}(X)&=\operatorname{E}(X^2)-[\operatorname{E}(X)]^2\\&=\tfrac12-\tfrac49\\&=\boxed{\tfrac{1}{18}}\end{aligned}\]"),
   [("integrate(2*x**3,(x,0,1))-integrate(2*x**2,(x,0,1))**2", "Rational(1,18)")], 5),
 Q("8D", r"\(f(x)=2x\) for \(0\le x\le1\). Find the \(90\)th percentile of \(X\).", (r"<p>Let \(a\) be the 90th percentile, so \(90\%\) of the area is to its left.</p>\[\begin{aligned}\int_0^a2x\,dx&=0.9\\a^2&=\tfrac9{10}\\&\boxed{a=\tfrac{3}{\sqrt{10}}=\tfrac{3\sqrt{10}}{10}}&&\text{$a\ge0$}\end{aligned}\]"),
   [("[v for v in solve(integrate(2*x,(x,0,t))-Rational(9,10),t) if v>0]", "[3*sqrt(10)/10]")], 4),
 Q("8B", r"\(f(x)=3x^2\) for \(0\le x\le1\). Find \(\Pr\left(X\gt\frac12\ \middle|\ X\gt\frac14\right)\).", (r"\[\begin{aligned}\Pr(X\gt a)&=\int_a^13x^2\,dx\\&=\left[x^3\right]_a^1\\&=1-a^3\end{aligned}\]<p>\(X\gt\frac12\) is included in \(X\gt\frac14\), so</p>\[\begin{aligned}\Pr\left(X\gt\tfrac12\ \middle|\ X\gt\tfrac14\right)&=\frac{\Pr\left(X\gt\frac12\right)}{\Pr\left(X\gt\frac14\right)}&&\text{conditional probability}\\&=\frac{1-\frac18}{1-\frac1{64}}\\&=\frac{7/8}{63/64}\\&=\boxed{\tfrac89}\end{aligned}\]"),
   [("integrate(3*x**2,(x,Rational(1,2),1))/integrate(3*x**2,(x,Rational(1,4),1))", "Rational(8,9)")], 5),
 Q("8A", r"Is \(f(x)=x-1\) for \(0\le x\le2\) (and \(0\) elsewhere) a probability density function? Explain.", (r"<p>A density function needs \(f(x)\ge0\) everywhere and a total area of \(1\).</p><p>For \(0\le x\lt1\), \(f(x)=x-1\lt0\), so the first condition fails. The second fails too:</p>\[\begin{aligned}\int_0^2(x-1)\,dx&=\left[\frac{x^2}2-x\right]_0^2\\&=2-2=0\ne1\end{aligned}\]<p>So the answer is \(\boxed{\text{no}}\).</p>"),
   [("integrate(x-1,(x,0,2))", "0")], 3),
]))

# ---------------- Part 9: the normal distribution ----------------
L.append(dict(ch=9, focus="Tech-free drill for Part 9: the 68-95-99.7 rule, standardising and symmetry of the normal curve. About 4 minutes each, no calculator.", qs=[
 Q("9A", r"\(X\sim\mathrm N(50,5^2)\). Use the 68-95-99.7 rule to find \(\Pr(45\lt X\lt55)\) and \(\Pr(X\gt60)\).", (r"\[\begin{aligned}45&=\mu-\sigma,\quad55=\mu+\sigma\\\Pr(45\lt X\lt55)&=\boxed{0.68}\\60&=\mu+2\sigma\\\Pr(X\gt60)&=\tfrac12(1-0.95)&&\text{upper tail only}\\&=\boxed{0.025}\end{aligned}\]"),
   [("((55-50)/Integer(5), (60-50)/Integer(5))", "(1, 2)"), ("(1-Rational(95,100))/2", "Rational(1,40)")], 4),
 Q("9B", r"\(X\sim\mathrm N(170,64)\). Write \(\Pr(X\gt182)\) as a probability for \(Z\).", (r"<p>The variance is \(64\), so \(\sigma=8\).</p>\[\begin{aligned}z&=\frac{x-\mu}\sigma\\&=\frac{182-170}{8}\\&=1.5\\\Pr(X\gt182)&=\boxed{\Pr(Z\gt1.5)}\end{aligned}\]"),
   [("(182-170)/sqrt(64)", "Rational(3,2)")], 3),
 Q("9B", r"Given \(\Pr(Z\lt1)=0.84\), find \(\Pr(Z\lt-1)\) and \(\Pr(-1\lt Z\lt1)\).", (r"\[\begin{aligned}\Pr(Z\lt-1)&=\Pr(Z\gt1)&&\text{symmetry}\\&=1-0.84\\&=\boxed{0.16}\\\Pr(-1\lt Z\lt1)&=\Pr(Z\lt1)-\Pr(Z\lt-1)\\&=0.84-0.16\\&=\boxed{0.68}\end{aligned}\]"),
   [("1-Rational(84,100)", "Rational(16,100)"), ("Rational(84,100)-Rational(16,100)", "Rational(68,100)")], 3),
 Q("9B", r"Given \(\Pr(Z\lt1.5)=0.93\) and \(\Pr(Z\lt1)=0.84\), find \(\Pr(-1\lt Z\lt1.5)\).", (r"\[\begin{aligned}\Pr(Z\lt-1)&=1-0.84=0.16&&\text{symmetry}\\\Pr(-1\lt Z\lt1.5)&=\Pr(Z\lt1.5)-\Pr(Z\lt-1)\\&=0.93-0.16\\&=\boxed{0.77}\end{aligned}\]"),
   [("Rational(93,100)-(1-Rational(84,100))", "Rational(77,100)")], 3),
 Q("9D", r"\(X\sim\mathrm N(30,4)\) and \(\Pr(X\lt k)=0.5\). Find \(k\). Then find \(\Pr(X\lt k\mid X\lt34)\), given \(\Pr(X\lt34)=0.975\).", (r"<p>Half the area is to the left of the mean, so \(\boxed{k=30}\).</p><p>\(X\lt30\) is included in \(X\lt34\), so</p>\[\begin{aligned}\Pr(X\lt30\mid X\lt34)&=\frac{\Pr(X\lt30)}{\Pr(X\lt34)}&&\text{conditional probability}\\&=\frac{0.5}{0.975}\\&=\boxed{\tfrac{20}{39}}\end{aligned}\]"),
   [("Rational(1,2)/Rational(975,1000)", "Rational(20,39)")], 4),
 Q("9D", r"\(X\) is normal with \(\Pr(X\gt40)=0.16\) and \(\Pr(X\lt20)=0.025\). Use the 68-95-99.7 rule to find \(\mu\) and \(\sigma\).", (r"<p>An upper tail of \(0.16\) starts one standard deviation above the mean. A lower tail of \(0.025\) ends two below.</p>\[\begin{aligned}\mu+\sigma&=40&&\text{equation 1}\\\mu-2\sigma&=20&&\text{equation 2}\\3\sigma&=20&&\text{equation 1 $-$ equation 2}\\\sigma&=\tfrac{20}3\\\mu&=40-\tfrac{20}3=\tfrac{100}3\end{aligned}\]<p>\(\boxed{\sigma=\tfrac{20}{3},\ \mu=\tfrac{100}{3}}\)</p>"),
   [("solve([k+n-40,k-2*n-20],[k,n])", "{k:Rational(100,3),n:Rational(20,3)}")], 5),
 Q("9A", r"\(X\sim\mathrm N(\mu,\sigma^2)\). Find \(\Pr(X\lt\mu+2\sigma)\) using the 68-95-99.7 rule.", (r"<p>Split at the mean:</p>\[\begin{aligned}\Pr(X\lt\mu+2\sigma)&=\Pr(X\lt\mu)+\Pr(\mu\lt X\lt\mu+2\sigma)\\&=0.5+\tfrac12(0.95)\\&=\boxed{0.975}\end{aligned}\]"),
   [("Rational(1,2)+Rational(95,200)", "Rational(975,1000)")], 2),
 Q("9B", r"\(\Pr(Z\lt c)=0.3\). Find \(\Pr(Z\gt-c)\) and \(\Pr(c\lt Z\lt-c)\).", (r"\[\begin{aligned}\Pr(Z\gt-c)&=\Pr(Z\lt c)&&\text{symmetry}\\&=\boxed{0.3}\end{aligned}\]<p>\(c\) is negative, so \(-c\) is positive and each tail has area \(0.3\).</p>\[\begin{aligned}\Pr(c\lt Z\lt-c)&=1-0.3-0.3\\&=\boxed{0.4}\end{aligned}\]"),
   [("1-2*Rational(3,10)", "Rational(4,10)")], 4),
 Q("9D", r"\(X\sim\mathrm N(100,15^2)\). Given \(\Pr(X\lt115)=0.84\), find \(\Pr(X\lt115\mid X\gt100)\).", (r"\[\begin{aligned}\Pr(X\lt115\mid X\gt100)&=\frac{\Pr(100\lt X\lt115)}{\Pr(X\gt100)}&&\text{conditional probability}\\&=\frac{0.84-0.5}{0.5}&&\text{100 is the mean}\\&=\boxed{0.68}\end{aligned}\]"),
   [("(Rational(84,100)-Rational(1,2))/Rational(1,2)", "Rational(68,100)")], 4),
 Q("9B", r"Test marks are \(\mathrm N(60,10^2)\). Kai scores \(75\) and Mia's \(z\)-score is \(1.2\). Who did better relative to the class?", (r"<p>Compare \(z\)-scores:</p>\[\begin{aligned}z_{\text{Kai}}&=\frac{75-60}{10}=1.5\\z_{\text{Mia}}&=1.2\end{aligned}\]<p>\(1.5\gt1.2\), so \(\boxed{\text{Kai}}\) did better relative to the class.</p>"),
   [("(75-60)/Integer(10)", "Rational(3,2)")], 3),
]))

# ---------------- Part 10: sampling and confidence intervals ----------------
L.append(dict(ch=10, focus="Tech-free drill for Part 10: sample proportions, their mean and spread, and confidence intervals and margins of error by hand. About 4 minutes each.", qs=[
 Q("10A", r"In a random sample of \(50\) students, \(12\) walk to school. Find the sample proportion.", (r"\[\begin{aligned}\hat p&=\frac{\text{number who walk}}{\text{sample size}}\\&=\tfrac{12}{50}\\&=\boxed{0.24}\end{aligned}\]"),
   [("Rational(12,50)", "Rational(24,100)")], 2),
 Q("10C", r"\(p=0.4\) and \(n=96\). Find the mean and standard deviation of \(\hat P\).", (r"\[\begin{aligned}\operatorname{E}(\hat P)&=p\\&=\boxed{0.4}\\\operatorname{sd}(\hat P)&=\sqrt{\frac{p(1-p)}n}\\&=\sqrt{\frac{0.4\times0.6}{96}}\\&=\sqrt{0.0025}\\&=\boxed{0.05}\end{aligned}\]"),
   [("sqrt(Rational(4,10)*Rational(6,10)/96)", "Rational(1,20)")], 4),
 Q("10B", r"\(p=\tfrac12\) and \(n=4\). Find \(\Pr\left(\hat P=\tfrac14\right)\).", (r"<p>Let \(X=4\hat P\), so \(X\sim\operatorname{Bi}\left(4,\frac12\right)\). \(\hat P=\frac14\) means \(X=1\).</p>\[\begin{aligned}\Pr(X=1)&=\binom41\left(\tfrac12\right)^4\\&=\tfrac4{16}\\&=\boxed{\tfrac14}\end{aligned}\]"),
   [("binomial(4,1)*Rational(1,2)**4", "Rational(1,4)")], 3),
 Q("10B", r"\(p=0.2\) and \(n=3\). Find \(\Pr\left(\hat P\ge\tfrac23\right)\).", (r"<p>Let \(X=3\hat P\), so \(X\sim\operatorname{Bi}(3,0.2)\). \(\hat P\ge\frac23\) means \(X\ge2\).</p>\[\begin{aligned}\Pr(X=2)&=3(0.2)^2(0.8)=0.096\\\Pr(X=3)&=(0.2)^3=0.008\\\Pr(X\ge2)&=0.096+0.008\\&=\boxed{0.104}\end{aligned}\]"),
   [("3*Rational(2,10)**2*Rational(8,10)+Rational(2,10)**3", "Rational(104,1000)")], 4),
 Q("10D", r"In a sample of \(400\), \(\hat p=0.2\). Find an approximate \(95\%\) confidence interval for \(p\), using \(z=1.96\).", (r"\[\begin{aligned}\operatorname{se}&=\sqrt{\frac{\hat p(1-\hat p)}n}\\&=\sqrt{\frac{0.2\times0.8}{400}}\\&=0.02\\M&=1.96\times0.02=0.0392\\0.2-0.0392&=0.1608\\0.2+0.0392&=0.2392\end{aligned}\]<p>\(\boxed{(0.1608,\ 0.2392)}\)</p>"),
   [("sqrt(Rational(2,10)*Rational(8,10)/400)", "Rational(2,100)"), ("Rational(2,10)-Rational(196,100)*Rational(2,100)", "Rational(1608,10000)")], 5),
 Q("10E", r"A confidence interval for \(p\) is \((0.32,\ 0.48)\). Find \(\hat p\) and the margin of error.", (r"<p>\(\hat p\) is the midpoint of the interval:</p>\[\begin{aligned}\hat p&=\frac{0.32+0.48}2\\&=\boxed{0.40}\end{aligned}\]<p>The margin of error is the distance from the midpoint to an end:</p>\[\begin{aligned}M&=0.48-0.40\\&=\boxed{0.08}\end{aligned}\]"),
   [("(Rational(32,100)+Rational(48,100))/2", "Rational(4,10)")], 3),
 Q("10E", r"A survey of \(400\) gives a margin of error \(M\). Roughly how many people are needed to halve \(M\), keeping \(\hat p\) and the confidence level the same?", (r"<p>\(M\) is proportional to \(\dfrac1{\sqrt n}\). To halve \(M\), \(\sqrt n\) must double, so \(n\) must be multiplied by \(2^2=4\).</p>\[\begin{aligned}4\times400&=\boxed{1600}\end{aligned}\]"),
   [("solve(1/sqrt(k)-Rational(1,2)/sqrt(400),k)", "[1600]")], 3),
 Q("10E", r"Twenty independent samples each give a \(95\%\) confidence interval for \(p\). How many would you expect to contain \(p\)?", (r"<p>Each interval has a \(0.95\) chance of containing \(p\).</p>\[\begin{aligned}0.95\times20&=\boxed{19}\end{aligned}\]"),
   [("Rational(95,100)*20", "19")], 2),
 Q("10D", r"With \(\hat p=0.5\) and \(z\approx2\), how large a sample gives a margin of error of \(0.05\)?", (r"\[\begin{aligned}z\sqrt{\frac{\hat p(1-\hat p)}n}&=M\\2\sqrt{\frac{0.25}{n}}&=0.05\\\frac{2\times0.5}{\sqrt n}&=0.05\\\sqrt n&=20\\&\boxed{n=400}\end{aligned}\]"),
   [("solve(2*sqrt(Rational(1,4)/k)-Rational(5,100),k)", "[400]")], 4),
 Q("10C", r"\(p=0.5\) and \(n=100\). Use the 68-95-99.7 rule to estimate \(\Pr(0.4\lt\hat P\lt0.6)\).", (r"\[\begin{aligned}\operatorname{sd}(\hat P)&=\sqrt{\frac{0.5\times0.5}{100}}\\&=0.05\\0.4&=p-2(0.05),\quad0.6=p+2(0.05)\end{aligned}\]<p>About \(95\%\) of values are within \(2\) standard deviations of the mean:</p>\[\begin{aligned}\Pr(0.4\lt\hat P\lt0.6)&\approx\boxed{0.95}\end{aligned}\]"),
   [("sqrt(Rational(1,4)/100)", "Rational(1,20)")], 4),
]))


# ---------------- checks and output ----------------
x, t = sympy.Symbol('x', real=True), sympy.Symbol('t', real=True)
k, n, p = sympy.symbols('k n p')
NS = dict(vars(sympy)); NS.update(x=x, t=t, k=k, n=n, p=p)


def check(lhs, rhs, where):
    L_, R = eval(lhs, NS), eval(rhs, NS)
    if isinstance(L_, (sympy.Set, dict, bool)) or isinstance(R, (sympy.Set, dict)):
        ok = L_ == R
    elif isinstance(L_, (list, tuple)):
        ok = len(L_) == len(R) and all(a == b if isinstance(a, (bool, tuple, sympy.logic.boolalg.BooleanAtom)) else sympy.simplify(a - b) == 0
                                       for a, b in zip(L_, R))
    else:
        ok = sympy.simplify(sympy.sympify(L_) - sympy.sympify(R)) == 0
    assert ok, f'answer check failed at {where}: {lhs} = {L_}, expected {rhs}'


days, nchk, ids = [], 0, set()
for j, les in enumerate(L):
    d = FIRST + j
    qs = []
    assert len(les['qs']) == 10, d
    for i, q in enumerate(les['qs'], 1):
        q = dict(id=f'd{d}q{i}', **q)
        assert q['id'] not in ids
        ids.add(q['id'])
        assert str(les['ch']) == q['sec'].rstrip('ABCDEFGHI'), q['id'] + ': section outside its part'
        for lhs, rhs in q.pop('chk'):
            check(lhs, rhs, q['id']); nchk += 1
        qs.append(q)
    mins = 10 + sum(q['min'] for q in qs)
    assert 30 <= mins <= 60, f'lesson {d}: {mins} minutes'
    days.append(dict(d=d, type='extra', ch=les['ch'], secs=[], focus=les['focus'], est=0, refs='', summary='', examples=[], qs=qs))

# KaTeX would read < and > inside maths as HTML here: use \lt and \gt.
for s in re.findall(r'\\\((.*?)\\\)|\\\[(.*?)\\\]', json.dumps(days), flags=re.S):
    assert not re.search(r'[<>]', ''.join(s)), s

js = ('// Generated by src/methods/drills.py: do not edit by hand.\n'
      f'if(DATA.days.length!=={FIRST - 1})throw new Error("drills.js expects {FIRST - 1} lessons before it");\n'
      f'DATA.days.push(...{json.dumps(days, ensure_ascii=False)});\n')
open(os.path.join(here, 'drills.js'), 'w', encoding='utf-8').write(js)
print(f'drills.js: lessons {FIRST}-{FIRST + len(days) - 1}, {sum(len(d["qs"]) for d in days)} questions, {nchk} answer checks passed')
