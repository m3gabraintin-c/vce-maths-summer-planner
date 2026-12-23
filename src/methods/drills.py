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
 Q("4A", r"Find \(\displaystyle\int(6x^2-4x+3)\,dx\).", A(r"&\boxed{2x^3-2x^2+3x+c}"),
   [("diff(2*x**3-2*x**2+3*x,x)", "6*x**2-4*x+3")], 2),
 Q("4A", r"Find \(\displaystyle\int\left(\frac{1}{x^3}+\sqrt x\right)dx\), \(x\gt0\).", A(r"&\int(x^{-3}+x^{\frac12})\,dx=\boxed{-\frac{1}{2x^2}+\frac23x^{\frac32}+c}"),
   [("diff(-1/(2*x**2)+Rational(2,3)*x**Rational(3,2),x)", "1/x**3+sqrt(x)")], 4),
 Q("4B", r"Find \(\displaystyle\int(3x-1)^5\,dx\).", A(r"&\frac{(3x-1)^6}{6\times3}=\boxed{\frac{(3x-1)^6}{18}+c}"),
   [("diff((3*x-1)**6/18,x)", "(3*x-1)**5")], 3),
 Q("4C", r"Find an antiderivative of \(e^{2x}+\dfrac{4}{2x+1}\), \(x\gt-\frac12\).", A(r"&\boxed{\tfrac12e^{2x}+2\log_e(2x+1)}"),
   [("diff(exp(2*x)/2+2*log(2*x+1),x)", "exp(2*x)+4/(2*x+1)")], 4),
 Q("4C", r"Find \(\displaystyle\int\sin(3x)\,dx\).", A(r"&\boxed{-\tfrac13\cos(3x)+c}"),
   [("diff(-cos(3*x)/3,x)", "sin(3*x)")], 2),
 Q("4C", r"Find \(\displaystyle\int\left(\cos\tfrac{x}{2}-e^{-x}\right)dx\).", A(r"&\boxed{2\sin\tfrac x2+e^{-x}+c}"),
   [("diff(2*sin(x/2)+exp(-x),x)", "cos(x/2)-exp(-x)")], 3),
 Q("4D", r"\(f'(x)=4x-3\) and \(f(1)=5\). Find \(f(x)\).", A(r"f(x)&=2x^2-3x+c,\quad 2-3+c=5\Rightarrow c=6", r"f(x)&=\boxed{2x^2-3x+6}"),
   [("diff(2*x**2-3*x+6,x)", "4*x-3"), ("(2*x**2-3*x+6).subs(x,1)", "5")], 4),
 Q("4D", r"\(f'(x)=e^{x}-2\) and \(f(0)=4\). Find \(f(x)\).", A(r"f(x)&=e^x-2x+c,\quad 1+c=4\Rightarrow c=3", r"f(x)&=\boxed{e^x-2x+3}"),
   [("diff(exp(x)-2*x+3,x)", "exp(x)-2"), ("(exp(x)-2*x+3).subs(x,0)", "4")], 4),
 Q("4E", r"Differentiate \(x\log_e x\). Hence find \(\displaystyle\int\log_e x\,dx\).", A(r"\frac{d}{dx}(x\log_ex)&=\log_ex+1", r"\int\log_ex\,dx&=\boxed{x\log_ex-x+c}"),
   [("diff(x*log(x),x)", "log(x)+1"), ("diff(x*log(x)-x,x)", "log(x)")], 5),
 Q("4E", r"Differentiate \((x^2+1)^4\). Hence find \(\displaystyle\int x(x^2+1)^3\,dx\).", A(r"\frac{d}{dx}(x^2+1)^4&=8x(x^2+1)^3", r"\int x(x^2+1)^3\,dx&=\boxed{\tfrac18(x^2+1)^4+c}"),
   [("diff((x**2+1)**4,x)", "8*x*(x**2+1)**3"), ("diff((x**2+1)**4/8,x)", "x*(x**2+1)**3")], 5),
]))

# ---------------- Part 5: definite integrals and area ----------------
L.append(dict(ch=5, focus="Tech-free drill for Part 5: definite integrals, areas, average value, kinematics and the trapezium rule, all exact. About 5 minutes each, no calculator.", qs=[
 Q("5A", r"Evaluate \(\displaystyle\int_1^3(2x+1)\,dx\).", A(r"&\left[x^2+x\right]_1^3=12-2=\boxed{10}"),
   [("integrate(2*x+1,(x,1,3))", "10")], 3),
 Q("5A", r"Evaluate \(\displaystyle\int_0^{\frac\pi2}\cos x\,dx\).", A(r"&\left[\sin x\right]_0^{\frac\pi2}=\boxed{1}"),
   [("integrate(cos(x),(x,0,pi/2))", "1")], 2),
 Q("5A", r"Evaluate \(\displaystyle\int_0^{\log_e3}e^{2x}\,dx\).", A(r"&\left[\tfrac12e^{2x}\right]_0^{\log_e3}=\tfrac12(9-1)=\boxed{4}"),
   [("integrate(exp(2*x),(x,0,log(3)))", "4")], 4),
 Q("5A", r"Evaluate \(\displaystyle\int_1^4\frac{1}{\sqrt x}\,dx\).", A(r"&\left[2\sqrt x\right]_1^4=4-2=\boxed{2}"),
   [("integrate(1/sqrt(x),(x,1,4))", "2")], 3),
 Q("5B", r"Given \(\displaystyle\int_0^3f(x)\,dx=5\), evaluate \(\displaystyle\int_0^3\big(2f(x)+1\big)\,dx\).", A(r"&2\times5+\left[x\right]_0^3=\boxed{13}"),
   [("2*5+integrate(1,(x,0,3))", "13")], 3),
 Q("5C", r"Find the area enclosed by \(y=x^2-4\) and the \(x\)-axis.", A(r"&\text{intercepts }x=\pm2,\ \text{curve below the axis}", r"A&=-\int_{-2}^{2}(x^2-4)\,dx=\boxed{\tfrac{32}{3}}"),
   [("-integrate(x**2-4,(x,-2,2))", "Rational(32,3)")], 5),
 Q("5D", r"Find the area enclosed by \(y=x\) and \(y=x^2\).", A(r"&\text{meet at }x=0,1;\ x\ge x^2\text{ between}", r"A&=\int_0^1(x-x^2)\,dx=\tfrac12-\tfrac13=\boxed{\tfrac16}"),
   [("integrate(x-x**2,(x,0,1))", "Rational(1,6)")], 5),
 Q("5F", r"Find the average value of \(f(x)=x^2\) over \([0,3]\).", A(r"&\frac{1}{3}\int_0^3x^2\,dx=\frac13\times9=\boxed{3}"),
   [("integrate(x**2,(x,0,3))/3", "3")], 3),
 Q("5H", r"A particle has velocity \(v(t)=6t-3t^2\) m/s. Find its displacement over the first \(2\) seconds, and the distance travelled.", A(r"x&=\int_0^2(6t-3t^2)\,dt=\left[3t^2-t^3\right]_0^2=\boxed{4\text{ m}}", r"&v\ge0\text{ on }[0,2]\text{, so distance}=\boxed{4\text{ m}}"),
   [("integrate(6*t-3*t**2,(t,0,2))", "4")], 5),
 Q("5E", r"Use the trapezium rule with strips of width \(1\) to estimate \(\displaystyle\int_0^2x^2\,dx\). Is it an over- or under-estimate?", A(r"&\tfrac12\times1\times\big(0+2(1)+4\big)=\boxed{3}", r"&\text{exact value }\tfrac83\text{, so an }\boxed{\text{overestimate}}\ (\text{the curve is concave up})"),
   [("Rational(1,2)*(0+2*1+4)", "3"), ("integrate(x**2,(x,0,2))", "Rational(8,3)")], 5),
]))

# ---------------- Part 6: probability foundations ----------------
L.append(dict(ch=6, focus="Tech-free drill for Part 6: probability rules, conditional probability, independence and counting, with exact fractions or decimals. About 4 minutes each.", qs=[
 Q("6B", r"\(\Pr(A)=0.5\), \(\Pr(B)=0.4\), \(\Pr(A\cap B)=0.2\). Find \(\Pr(A\cup B)\).", A(r"&0.5+0.4-0.2=\boxed{0.7}"),
   [("Rational(5,10)+Rational(4,10)-Rational(2,10)", "Rational(7,10)")], 2),
 Q("6C", r"With the probabilities of the previous question, find \(\Pr(A\mid B)\).", A(r"&\frac{\Pr(A\cap B)}{\Pr(B)}=\frac{0.2}{0.4}=\boxed{0.5}"),
   [("Rational(2,10)/Rational(4,10)", "Rational(1,2)")], 2),
 Q("6D", r"Are \(A\) and \(B\) in the previous two questions independent? Give a reason.", A(r"&\Pr(A)\Pr(B)=0.5\times0.4=0.2=\Pr(A\cap B)", r"&\boxed{\text{yes, independent}}"),
   [("Rational(5,10)*Rational(4,10)", "Rational(2,10)")], 3),
 Q("6B", r"\(\Pr(A')=0.35\) and \(\Pr(A\cap B')=0.4\). Find \(\Pr(A\cap B)\).", A(r"\Pr(A)&=0.65", r"\Pr(A\cap B)&=0.65-0.4=\boxed{0.25}"),
   [("1-Rational(35,100)-Rational(4,10)", "Rational(1,4)")], 3),
 Q("6A", r"Two fair dice are rolled. Find the probability the sum is \(8\).", A(r"&(2,6),(3,5),(4,4),(5,3),(6,2)", r"&\boxed{\tfrac{5}{36}}"),
   [("Rational(len([1 for a in range(1,7) for b in range(1,7) if a+b==8]),36)", "Rational(5,36)")], 3),
 Q("6E", r"A bag has \(3\) red and \(2\) blue balls. Two are drawn without replacement. Find the probability both are red.", A(r"&\tfrac35\times\tfrac24=\boxed{\tfrac{3}{10}}"),
   [("Rational(3,5)*Rational(2,4)", "Rational(3,10)")], 3),
 Q("6F", r"\(\Pr(B)=0.3\), \(\Pr(A\mid B)=0.6\), \(\Pr(A\mid B')=0.2\). Find \(\Pr(A)\).", A(r"&0.3\times0.6+0.7\times0.2=0.18+0.14=\boxed{0.32}"),
   [("Rational(3,10)*Rational(6,10)+Rational(7,10)*Rational(2,10)", "Rational(32,100)")], 4),
 Q("6F", r"With the probabilities of the previous question, find \(\Pr(B\mid A)\).", A(r"&\frac{0.18}{0.32}=\boxed{\tfrac{9}{16}}"),
   [("Rational(18,100)/Rational(32,100)", "Rational(9,16)")], 3),
 Q("6G", r"How many different arrangements are there of the letters of LEVEL?", A(r"&\frac{5!}{2!\,2!}=\boxed{30}"),
   [("factorial(5)/(factorial(2)*factorial(2))", "30")], 3),
 Q("6G", r"A committee of \(3\) is chosen from \(4\) women and \(3\) men. Find the probability it has exactly \(2\) women.", A(r"&\frac{\binom42\binom31}{\binom73}=\frac{6\times3}{35}=\boxed{\tfrac{18}{35}}"),
   [("binomial(4,2)*binomial(3,1)/binomial(7,3)", "Rational(18,35)")], 4),
]))

# ---------------- Part 7: discrete random variables and the binomial ----------------
L.append(dict(ch=7, focus="Tech-free drill for Part 7: discrete distributions, mean and variance, and binomial probabilities by hand. About 4 minutes each.", qs=[
 Q("7B", r"\(\Pr(X=x)=kx\) for \(x=1,2,3,4\). Find \(k\).", A(r"&k(1+2+3+4)=1\Rightarrow\boxed{k=\tfrac{1}{10}}"),
   [("solve(k*(1+2+3+4)-1,k)", "[Rational(1,10)]")], 2),
 Q("7C", r"For \(X\) in the previous question, find \(\operatorname{E}(X)\).", A(r"&\tfrac{1}{10}(1+4+9+16)=\boxed{3}"),
   [("sum(Rational(v,10)*v for v in range(1,5))", "3")], 3),
 Q("7D", r"For the same \(X\), find \(\operatorname{Var}(X)\).", A(r"\operatorname{E}(X^2)&=\tfrac1{10}(1+8+27+64)=10", r"\operatorname{Var}(X)&=10-3^2=\boxed{1}"),
   [("sum(Rational(v,10)*v**2 for v in range(1,5))-3**2", "1")], 4),
 Q("7E", r"\(\operatorname{E}(X)=3\) and \(\operatorname{Var}(X)=1\). Find \(\operatorname{E}(2X+3)\) and \(\operatorname{Var}(2X+3)\).", A(r"&\operatorname{E}=2(3)+3=\boxed{9},\quad\operatorname{Var}=2^2(1)=\boxed{4}"),
   [("2*3+3", "9"), ("2**2*1", "4")], 3),
 Q("7F", r"\(X\sim\operatorname{Bi}(4,\tfrac12)\). Find \(\Pr(X=2)\).", A(r"&\binom42\left(\tfrac12\right)^4=\tfrac{6}{16}=\boxed{\tfrac38}"),
   [("binomial(4,2)*Rational(1,2)**4", "Rational(3,8)")], 3),
 Q("7F", r"\(X\sim\operatorname{Bi}(3,\tfrac13)\). Find \(\Pr(X\ge1)\).", A(r"&1-\left(\tfrac23\right)^3=\boxed{\tfrac{19}{27}}"),
   [("1-Rational(2,3)**3", "Rational(19,27)")], 3),
 Q("7G", r"\(X\sim\operatorname{Bi}(n,p)\) has mean \(6\) and variance \(4\). Find \(n\) and \(p\).", A(r"np&=6,\ np(1-p)=4\Rightarrow1-p=\tfrac23", r"&\boxed{p=\tfrac13,\ n=18}"),
   [("solve([n*p-6,n*p*(1-p)-4],[n,p])", "[(18,Rational(1,3))]")], 4),
 Q("7G", r"\(X\sim\operatorname{Bi}(20,0.25)\). Find the mean and the standard deviation of \(X\).", A(r"&\operatorname{E}(X)=\boxed{5},\quad\operatorname{sd}(X)=\sqrt{20\times0.25\times0.75}=\boxed{\tfrac{\sqrt{15}}{2}}"),
   [("20*Rational(1,4)", "5"), ("sqrt(20*Rational(1,4)*Rational(3,4))", "sqrt(15)/2")], 4),
 Q("7H", r"\(X\sim\operatorname{Bi}(5,\tfrac12)\). Find \(\Pr(X=5\mid X\ge4)\).", A(r"&\Pr(X\ge4)=\tfrac{5+1}{32}=\tfrac{6}{32}", r"&\frac{1/32}{6/32}=\boxed{\tfrac16}"),
   [("Rational(1,32)/(binomial(5,4)*Rational(1,32)+Rational(1,32))", "Rational(1,6)")], 4),
 Q("7H", r"A fair die is rolled \(n\) times. Find the smallest \(n\) with \(\Pr(\text{at least one six})\gt\frac12\). (Use \(5^3=125\), \(6^3=216\), \(5^4=625\), \(6^4=1296\).)", A(r"&1-\left(\tfrac56\right)^n\gt\tfrac12\iff\left(\tfrac56\right)^n\lt\tfrac12", r"&\tfrac{125}{216}\approx0.58,\ \tfrac{625}{1296}\approx0.48\Rightarrow\boxed{n=4}"),
   [("[Rational(5,6)**v < Rational(1,2) for v in (3,4)]", "[False, True]")], 5),
]))

# ---------------- Part 8: continuous random variables ----------------
L.append(dict(ch=8, focus="Tech-free drill for Part 8: density functions, probabilities, means, variances and medians by integration. About 5 minutes each, no calculator.", qs=[
 Q("8A", r"\(f(x)=kx^2\) for \(0\le x\le3\) (and \(0\) elsewhere) is a probability density function. Find \(k\).", A(r"&\int_0^3kx^2\,dx=9k=1\Rightarrow\boxed{k=\tfrac19}"),
   [("solve(integrate(k*x**2,(x,0,3))-1,k)", "[Rational(1,9)]")], 3),
 Q("8B", r"For the density in the previous question, find \(\Pr(X\lt1)\).", A(r"&\int_0^1\tfrac{x^2}{9}\,dx=\boxed{\tfrac{1}{27}}"),
   [("integrate(x**2/9,(x,0,1))", "Rational(1,27)")], 3),
 Q("8C", r"For the same density, find \(\operatorname{E}(X)\) and \(\operatorname{E}(3X+1)\).", A(r"\operatorname{E}(X)&=\int_0^3\tfrac{x^3}{9}\,dx=\tfrac{81}{36}=\boxed{\tfrac94}", r"\operatorname{E}(3X+1)&=\tfrac{27}{4}+1=\boxed{\tfrac{31}{4}}"),
   [("integrate(x**3/9,(x,0,3))", "Rational(9,4)"), ("3*Rational(9,4)+1", "Rational(31,4)")], 5),
 Q("8A", r"\(f(x)=ke^{-x}\) for \(0\le x\le\log_e2\) (and \(0\) elsewhere) is a density function. Find \(k\).", A(r"&k\left[-e^{-x}\right]_0^{\log_e2}=k\left(1-\tfrac12\right)=1\Rightarrow\boxed{k=2}"),
   [("solve(integrate(k*exp(-x),(x,0,log(2)))-1,k)", "[2]")], 4),
 Q("8B", r"\(f(x)=\tfrac12\sin x\) for \(0\le x\le\pi\). Find \(\Pr\left(X\lt\frac\pi3\right)\).", A(r"&\tfrac12\left[-\cos x\right]_0^{\frac\pi3}=\tfrac12\left(1-\tfrac12\right)=\boxed{\tfrac14}"),
   [("integrate(sin(x)/2,(x,0,pi/3))", "Rational(1,4)")], 4),
 Q("8D", r"\(f(x)=2x\) for \(0\le x\le1\). Find the median of \(X\).", A(r"&\int_0^m2x\,dx=m^2=\tfrac12\Rightarrow\boxed{m=\tfrac{\sqrt2}{2}}"),
   [("[v for v in solve(integrate(2*x,(x,0,t))-Rational(1,2),t) if v>0]", "[sqrt(2)/2]")], 4),
 Q("8C", r"\(f(x)=2x\) for \(0\le x\le1\). Find \(\operatorname{Var}(X)\).", A(r"\operatorname{E}(X)&=\tfrac23,\quad\operatorname{E}(X^2)=\int_0^12x^3\,dx=\tfrac12", r"\operatorname{Var}(X)&=\tfrac12-\tfrac49=\boxed{\tfrac{1}{18}}"),
   [("integrate(2*x**3,(x,0,1))-integrate(2*x**2,(x,0,1))**2", "Rational(1,18)")], 5),
 Q("8D", r"\(f(x)=2x\) for \(0\le x\le1\). Find the \(90\)th percentile of \(X\).", A(r"&a^2=0.9\Rightarrow\boxed{a=\tfrac{3}{\sqrt{10}}=\tfrac{3\sqrt{10}}{10}}"),
   [("[v for v in solve(integrate(2*x,(x,0,t))-Rational(9,10),t) if v>0]", "[3*sqrt(10)/10]")], 4),
 Q("8B", r"\(f(x)=3x^2\) for \(0\le x\le1\). Find \(\Pr\left(X\gt\frac12\ \middle|\ X\gt\frac14\right)\).", A(r"\Pr(X\gt a)&=1-a^3", r"&\frac{1-\frac18}{1-\frac1{64}}=\frac{7/8}{63/64}=\boxed{\tfrac89}"),
   [("integrate(3*x**2,(x,Rational(1,2),1))/integrate(3*x**2,(x,Rational(1,4),1))", "Rational(8,9)")], 5),
 Q("8A", r"Is \(f(x)=x-1\) for \(0\le x\le2\) (and \(0\) elsewhere) a probability density function? Explain.", A(r"&\int_0^2(x-1)\,dx=0\ne1,\ \text{and }f(x)\lt0\text{ for }x\lt1", r"&\boxed{\text{no}}"),
   [("integrate(x-1,(x,0,2))", "0")], 3),
]))

# ---------------- Part 9: the normal distribution ----------------
L.append(dict(ch=9, focus="Tech-free drill for Part 9: the 68-95-99.7 rule, standardising and symmetry of the normal curve. About 4 minutes each, no calculator.", qs=[
 Q("9A", r"\(X\sim\mathrm N(50,5^2)\). Use the 68-95-99.7 rule to find \(\Pr(45\lt X\lt55)\) and \(\Pr(X\gt60)\).", A(r"45,55&=\mu\pm\sigma\Rightarrow\boxed{0.68}", r"60&=\mu+2\sigma\Rightarrow\tfrac12(1-0.95)=\boxed{0.025}"),
   [("((55-50)/Integer(5), (60-50)/Integer(5))", "(1, 2)"), ("(1-Rational(95,100))/2", "Rational(1,40)")], 4),
 Q("9B", r"\(X\sim\mathrm N(170,64)\). Write \(\Pr(X\gt182)\) as a probability for \(Z\).", A(r"&z=\frac{182-170}{8}=1.5\Rightarrow\boxed{\Pr(Z\gt1.5)}"),
   [("(182-170)/sqrt(64)", "Rational(3,2)")], 3),
 Q("9B", r"Given \(\Pr(Z\lt1)=0.84\), find \(\Pr(Z\lt-1)\) and \(\Pr(-1\lt Z\lt1)\).", A(r"\Pr(Z\lt-1)&=1-0.84=\boxed{0.16}", r"\Pr(-1\lt Z\lt1)&=0.84-0.16=\boxed{0.68}"),
   [("1-Rational(84,100)", "Rational(16,100)"), ("Rational(84,100)-Rational(16,100)", "Rational(68,100)")], 3),
 Q("9B", r"Given \(\Pr(Z\lt1.5)=0.93\) and \(\Pr(Z\lt1)=0.84\), find \(\Pr(-1\lt Z\lt1.5)\).", A(r"&0.93-(1-0.84)=\boxed{0.77}"),
   [("Rational(93,100)-(1-Rational(84,100))", "Rational(77,100)")], 3),
 Q("9D", r"\(X\sim\mathrm N(30,4)\) and \(\Pr(X\lt k)=0.5\). Find \(k\). Then find \(\Pr(X\lt k\mid X\lt34)\), given \(\Pr(X\lt34)=0.975\).", A(r"&\text{the mean: }\boxed{k=30}", r"&\frac{0.5}{0.975}=\boxed{\tfrac{20}{39}}"),
   [("Rational(1,2)/Rational(975,1000)", "Rational(20,39)")], 4),
 Q("9D", r"\(X\) is normal with \(\Pr(X\gt40)=0.16\) and \(\Pr(X\lt20)=0.025\). Use the 68-95-99.7 rule to find \(\mu\) and \(\sigma\).", A(r"&\mu+\sigma=40,\quad\mu-2\sigma=20", r"&3\sigma=20\Rightarrow\boxed{\sigma=\tfrac{20}{3},\ \mu=\tfrac{100}{3}}"),
   [("solve([k+n-40,k-2*n-20],[k,n])", "{k:Rational(100,3),n:Rational(20,3)}")], 5),
 Q("9A", r"\(X\sim\mathrm N(\mu,\sigma^2)\). Find \(\Pr(X\lt\mu+2\sigma)\) using the 68-95-99.7 rule.", A(r"&0.5+\tfrac12(0.95)=\boxed{0.975}"),
   [("Rational(1,2)+Rational(95,200)", "Rational(975,1000)")], 2),
 Q("9B", r"\(\Pr(Z\lt c)=0.3\). Find \(\Pr(Z\gt-c)\) and \(\Pr(c\lt Z\lt-c)\).", A(r"\Pr(Z\gt-c)&=\Pr(Z\lt c)=\boxed{0.3}", r"\Pr(c\lt Z\lt-c)&=1-0.3-0.3=\boxed{0.4}"),
   [("1-2*Rational(3,10)", "Rational(4,10)")], 4),
 Q("9D", r"\(X\sim\mathrm N(100,15^2)\). Given \(\Pr(X\lt115)=0.84\), find \(\Pr(X\lt115\mid X\gt100)\).", A(r"&\frac{\Pr(100\lt X\lt115)}{\Pr(X\gt100)}=\frac{0.84-0.5}{0.5}=\boxed{0.68}"),
   [("(Rational(84,100)-Rational(1,2))/Rational(1,2)", "Rational(68,100)")], 4),
 Q("9B", r"Test marks are \(\mathrm N(60,10^2)\). Kai scores \(75\) and Mia's \(z\)-score is \(1.2\). Who did better relative to the class?", A(r"&z_{\text{Kai}}=\frac{75-60}{10}=1.5\gt1.2", r"&\boxed{\text{Kai}}"),
   [("(75-60)/Integer(10)", "Rational(3,2)")], 3),
]))

# ---------------- Part 10: sampling and confidence intervals ----------------
L.append(dict(ch=10, focus="Tech-free drill for Part 10: sample proportions, their mean and spread, and confidence intervals and margins of error by hand. About 4 minutes each.", qs=[
 Q("10A", r"In a random sample of \(50\) students, \(12\) walk to school. Find the sample proportion.", A(r"&\hat p=\tfrac{12}{50}=\boxed{0.24}"),
   [("Rational(12,50)", "Rational(24,100)")], 2),
 Q("10C", r"\(p=0.4\) and \(n=96\). Find the mean and standard deviation of \(\hat P\).", A(r"&\operatorname{E}(\hat P)=\boxed{0.4},\quad\operatorname{sd}(\hat P)=\sqrt{\frac{0.4\times0.6}{96}}=\sqrt{0.0025}=\boxed{0.05}"),
   [("sqrt(Rational(4,10)*Rational(6,10)/96)", "Rational(1,20)")], 4),
 Q("10B", r"\(p=\tfrac12\) and \(n=4\). Find \(\Pr\left(\hat P=\tfrac14\right)\).", A(r"&\Pr(X=1),\ X\sim\operatorname{Bi}(4,\tfrac12):\ \binom41\tfrac1{16}=\boxed{\tfrac14}"),
   [("binomial(4,1)*Rational(1,2)**4", "Rational(1,4)")], 3),
 Q("10B", r"\(p=0.2\) and \(n=3\). Find \(\Pr\left(\hat P\ge\tfrac23\right)\).", A(r"&\Pr(X\ge2)=3(0.2)^2(0.8)+(0.2)^3=0.096+0.008=\boxed{0.104}"),
   [("3*Rational(2,10)**2*Rational(8,10)+Rational(2,10)**3", "Rational(104,1000)")], 4),
 Q("10D", r"In a sample of \(400\), \(\hat p=0.2\). Find an approximate \(95\%\) confidence interval for \(p\), using \(z=1.96\).", A(r"&\operatorname{se}=\sqrt{\frac{0.2\times0.8}{400}}=0.02", r"&0.2\pm1.96\times0.02=\boxed{(0.1608,\ 0.2392)}"),
   [("sqrt(Rational(2,10)*Rational(8,10)/400)", "Rational(2,100)"), ("Rational(2,10)-Rational(196,100)*Rational(2,100)", "Rational(1608,10000)")], 5),
 Q("10E", r"A confidence interval for \(p\) is \((0.32,\ 0.48)\). Find \(\hat p\) and the margin of error.", A(r"&\hat p=\tfrac{0.32+0.48}{2}=\boxed{0.40},\quad M=0.48-0.40=\boxed{0.08}"),
   [("(Rational(32,100)+Rational(48,100))/2", "Rational(4,10)")], 3),
 Q("10E", r"A survey of \(400\) gives a margin of error \(M\). Roughly how many people are needed to halve \(M\), keeping \(\hat p\) and the confidence level the same?", A(r"&M\propto\tfrac{1}{\sqrt n}\Rightarrow n\times4=\boxed{1600}"),
   [("solve(1/sqrt(k)-Rational(1,2)/sqrt(400),k)", "[1600]")], 3),
 Q("10E", r"Twenty independent samples each give a \(95\%\) confidence interval for \(p\). How many would you expect to contain \(p\)?", A(r"&0.95\times20=\boxed{19}"),
   [("Rational(95,100)*20", "19")], 2),
 Q("10D", r"With \(\hat p=0.5\) and \(z\approx2\), how large a sample gives a margin of error of \(0.05\)?", A(r"&2\sqrt{\frac{0.25}{n}}=0.05\Rightarrow\sqrt n=20", r"&\boxed{n=400}"),
   [("solve(2*sqrt(Rational(1,4)/k)-Rational(5,100),k)", "[400]")], 4),
 Q("10C", r"\(p=0.5\) and \(n=100\). Use the 68-95-99.7 rule to estimate \(\Pr(0.4\lt\hat P\lt0.6)\).", A(r"&\operatorname{sd}=\sqrt{\frac{0.25}{100}}=0.05;\ 0.4,0.6=p\pm2\operatorname{sd}", r"&\approx\boxed{0.95}"),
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
