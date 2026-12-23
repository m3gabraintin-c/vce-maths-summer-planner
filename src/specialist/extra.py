# Extra practice lessons, added after the original 63 days (lesson 64 onward, in list order).
# Each is a mixed exam-style set for one chapter. Append new lessons at the END of X so lesson numbers
# never shift, and give every new question a never-used id (d{lesson}q{n} at the time it was written).
#
# chk: answer checks run by build.py with SymPy. Each item is (expression, expected), both Python/SymPy
# source; x, y, a, b, c, h, k, n, r, t, u, v are positive symbols. Equal if the difference simplifies to 0;
# if `expected` is a decimal, equal when it matches to the number of decimal places shown.
from week1 import A
from week3 import TT, V, imp, KM, PRE
from common import M, G, PLOT
import math

X = []

# ---------------- Chapter 1: Reviewing algebra ----------------
X.append(dict(ch=1, focus="Extra exam-style practice on all of Chapter 1: index laws, standard form, linear and simultaneous equations, transposition, algebraic fractions and literal equations.", qs=[
 dict(id="d64q1",sec="1A",kind="drill",tech="TF",q=r"Simplify, giving answers with positive indices where needed.",
  parts=[r"\(\dfrac{(8x^6y^{-3})^{\frac23}}{4x^2y^{-4}}\)",r"\(\dfrac{3^{n+1}-3^{n-1}}{8\times3^{n-1}}\)",r"Solve \(4^{x}=8^{x-1}\)."],
  chk=[("(8*x**6*y**-3)**Rational(2,3)/(4*x**2*y**-4)","x**2*y**2"),("(3**(n+1)-3**(n-1))/(8*3**(n-1))","1"),("4**3-8**2","0")],
  s=r"<p><b>a.</b></p>"+
    A(r"(8x^6y^{-3})^{\frac23}&=8^{\frac23}x^{4}y^{-2}",
      r"&=4x^4y^{-2}",
      r"\frac{4x^4y^{-2}}{4x^2y^{-4}}&=x^{2}y^{2}",
      r"&=\boxed{x^2y^2}")+
    r"<p><b>b.</b></p>"+
    A(r"3^{n+1}-3^{n-1}&=3^{n-1}(3^2-1)",
      r"&=8\times3^{n-1}",
      r"\frac{8\times3^{n-1}}{8\times3^{n-1}}&=\boxed{1}")+
    r"<p><b>c.</b></p>"+
    A(r"2^{2x}&=2^{3(x-1)}&&\text{same base}",
      r"2x&=3x-3",
      r"x&=\boxed{3}")),
 dict(id="d64q2",sec="1B",kind="drill",tech="TF",q=r"Standard form and significant figures.",
  parts=[r"Evaluate \((3.2\times10^{-4})(5\times10^{7})\) in standard form.",r"Write \(0.000\,302\,6\) in standard form, correct to two significant figures.",r"Evaluate \(\dfrac{6.3\times10^{5}}{9\times10^{-3}}\) in standard form."],
  chk=[("Rational(32,10)*10**-4*5*10**7","16000"),("Rational(63,10)*10**5/(9*10**-3)","70000000")],
  s=r"<p><b>a.</b></p>"+
    A(r"3.2\times5&=16",
      r"10^{-4}\times10^{7}&=10^{3}",
      r"16\times10^{3}&=\boxed{1.6\times10^{4}}")+
    r"<p><b>b.</b></p>"+
    A(r"0.000\,302\,6&=3.026\times10^{-4}",
      r"&\approx\boxed{3.0\times10^{-4}}&&\text{the zero is significant}")+
    r"<p><b>c.</b></p>"+
    A(r"\frac{6.3}{9}&=0.7",
      r"\frac{10^{5}}{10^{-3}}&=10^{8}",
      r"0.7\times10^{8}&=\boxed{7\times10^{7}}")),
 dict(id="d64q3",sec="1C",kind="drill",tech="TF",q=r"Solve.",
  parts=[r"\(\dfrac{2x-1}{3}-\dfrac{x+2}{4}=1\)",r"\(3x+2y=7\) and \(5x-3y=37\)"],
  chk=[("(2*Rational(22,5)-1)/3-(Rational(22,5)+2)/4","1"),("3*5+2*(-4)","7"),("5*5-3*(-4)","37")],
  s=r"<p><b>a.</b></p>"+
    A(r"4(2x-1)-3(x+2)&=12&&\times12",
      r"8x-4-3x-6&=12",
      r"5x&=22",
      r"x&=\boxed{\tfrac{22}{5}}")+
    r"<p><b>b.</b></p>"+
    A(r"9x+6y&=21&&\times3",
      r"10x-6y&=74&&\times2",
      r"19x&=95",
      r"x&=5",
      r"15+2y&=7",
      r"y&=-4",
      r"&\boxed{x=5,\ y=-4}")),
 dict(id="d64q4",sec="1D",kind="worded",tech="TF",q=r"A plumber charges a fixed call-out fee plus an hourly rate. A 3-hour job costs $255 and a 5-hour job costs $385.",
  parts=[r"Find the hourly rate and the call-out fee.",r"Find the cost of a job lasting 6 hours 30 minutes.",r"A customer has $600. What is the longest job, in whole hours, they can afford?"],
  chk=[("60+65*Rational(13,2)","Rational(965,2)"),("floor((600-60)/65)","8")],
  s=A(r"\text{Let }C&=F+rh",
      r"F+3r&=255",
      r"F+5r&=385",
      r"2r&=130",
      r"r&=65,\ F=255-195=60")+
    r"<p><b>a.</b></p>"+
    r"<p>\(\boxed{\$65\text{ per hour, }\$60\text{ call-out}}\)</p>"+
    r"<p><b>b.</b></p>"+
    A(r"C&=60+65\times6.5",
      r"&=60+422.5",
      r"&=\boxed{\$482.50}")+
    r"<p><b>c.</b></p>"+
    A(r"60+65h&\le600",
      r"h&\le\frac{540}{65}\approx8.3")+
    r"<p>\(\boxed{8\text{ hours}}\)</p>"),
 dict(id="d64q5",sec="1E",kind="worded",tech="TF",q=r"A chemist has 40 L of a 15% salt solution. How many litres of a 40% salt solution must be added to make a 25% solution?",
  chk=[("Rational(15,100)*40+Rational(40,100)*Rational(80,3)","Rational(25,100)*(40+Rational(80,3))")],
  s=A(r"\text{salt: }0.15(40)+0.40v&=0.25(40+v)",
      r"6+0.4v&=10+0.25v",
      r"0.15v&=4",
      r"v&=\frac{80}{3}\approx\boxed{26.7\text{ L}}")),
 dict(id="d64q6",sec="1G",kind="drill",tech="TF",q=r"Transposition.",
  parts=[r"Make \(r\) the subject of \(V=\tfrac13\pi r^2h\), where \(r>0\).",r"Make \(x\) the subject of \(y=\dfrac{2x+3}{x-1}\).",r"Make \(a\) the subject of \(\dfrac1a+\dfrac1b=\dfrac1c\)."],
  chk=[("sqrt(3*(pi*x**2*y/3)/(pi*y))","x"),("(((2*x+3)/(x-1))+3)/(((2*x+3)/(x-1))-2)","x"),("1/((b*c)/(b-c))+1/b","1/c")],
  s=r"<p><b>a.</b></p>"+
    A(r"r^2&=\frac{3V}{\pi h}",
      r"r&=\boxed{\sqrt{\frac{3V}{\pi h}}}")+
    r"<p><b>b.</b></p>"+
    A(r"y(x-1)&=2x+3",
      r"xy-2x&=y+3",
      r"x(y-2)&=y+3",
      r"x&=\boxed{\frac{y+3}{y-2}}")+
    r"<p><b>c.</b></p>"+
    A(r"\frac1a&=\frac1c-\frac1b=\frac{b-c}{bc}",
      r"a&=\boxed{\frac{bc}{b-c}}")),
 dict(id="d64q7",sec="1H",kind="drill",tech="TF",q=r"Simplify.",
  parts=[r"\(\dfrac{3}{x-2}-\dfrac{2}{x+1}\)",r"\(\dfrac{x^2-9}{x^2+x-6}\div\dfrac{2x-6}{x^2-4}\)"],
  chk=[("3/(x-2)-2/(x+1)","(x+7)/((x-2)*(x+1))"),("((x**2-9)/(x**2+x-6))/((2*x-6)/(x**2-4))","(x+2)/2")],
  s=r"<p><b>a.</b></p>"+
    A(r"\dfrac3{x-2}-\dfrac2{x+1}&=\frac{3(x+1)-2(x-2)}{(x-2)(x+1)}&&\text{common denominator}",
      r"&=\frac{3x+3-2x+4}{(x-2)(x+1)}",
      r"&=\boxed{\frac{x+7}{(x-2)(x+1)}}")+
    r"<p><b>b.</b></p>"+
    r"<p>Factorise everything, and multiply by the reciprocal of the second fraction.</p>"+
    A(r"\dfrac{x^2-9}{x^2+x-6}\div\dfrac{2x-6}{x^2-4}&=\frac{(x-3)(x+3)}{(x+3)(x-2)}\times\frac{(x-2)(x+2)}{2(x-3)}",
      r"&=\boxed{\frac{x+2}{2}}&&\text{cancel common factors}")),
 dict(id="d64q8",sec="1I",kind="drill",tech="TF",q=r"Literal equations. Assume denominators are not zero.",
  parts=[r"Solve \(ax+b=cx+d\) for \(x\).",r"Solve the simultaneous equations \(ax+by=1\) and \(bx+ay=1\) for \(x\) and \(y\), where \(a\ne\pm b\)."],
  chk=[("a*(1/(a+b))+b*(1/(a+b))","1")],
  s=r"<p><b>a.</b></p>"+
    A(r"ax-cx&=d-b",
      r"x&=\boxed{\frac{d-b}{a-c}}")+
    r"<p><b>b.</b></p>"+
    A(r"\text{subtract: }(a-b)x-(a-b)y&=0",
      r"x&=y",
      r"(a+b)x&=1",
      r"&\boxed{x=y=\frac{1}{a+b}}")),
 dict(id="d64q9",sec="Mixed",kind="mc",tech="TF",q=r"If \(2^{x}\times4^{x+1}=32\), then \(x\) equals",
  opts=[r"\(\tfrac13\)",r"\(1\)",r"\(\tfrac32\)",r"\(\tfrac73\)",r"\(3\)"],chk=[("2**1*4**2","32")],
  s=A(r"2^{x}\times2^{2x+2}&=2^{5}",
      r"3x+2&=5",
      r"x&=1")+
    r"<p>\(\boxed{\text{B}}\)</p>"),
 dict(id="d64q10",chk=[("Rational(1,2)*a*sqrt(2*u/a)**2","u")],sec="Mixed",kind="mc",tech="TF",q=r"Given \(s=\tfrac12at^2\) with \(a>0\) and \(t>0\), \(t\) equals",
  opts=[r"\(\dfrac{2s}{a}\)",r"\(\sqrt{\dfrac{s}{2a}}\)",r"\(\sqrt{\dfrac{2s}{a}}\)",r"\(\dfrac{\sqrt{2s}}{a}\)",r"\(2\sqrt{\dfrac{s}{a}}\)"],
  s=A(r"s&=\tfrac12at^2",
      r"2s&=at^2",
      r"t^2&=\frac{2s}{a}",
      r"t&=\sqrt{\frac{2s}{a}}&&\text{positive root, as $t\gt0$}")+
    r"<p>\(\boxed{\text{C}}\)</p>"),
 dict(id="d64q11",sec="Mixed",kind="mc",tech="TF",q=r"\(\dfrac{(2\times10^{3})^{3}}{4\times10^{-2}}\) equals",
  opts=[r"\(2\times10^{7}\)",r"\(2\times10^{11}\)",r"\(1.5\times10^{11}\)",r"\(2\times10^{9}\)",r"\(5\times10^{10}\)"],chk=[("(2*10**3)**3/(4*Rational(1,100))","2*10**11")],
  s=A(r"\frac{(2\times10^{3})^{3}}{4\times10^{-2}}&=\frac{8\times10^{9}}{4\times10^{-2}}",
      r"&=2\times10^{9-(-2)}",
      r"&=2\times10^{11}")+
    r"<p>\(\boxed{\text{B}}\)</p>"),
 dict(id="d64q12",sec="Mixed",kind="ext",tech="TF",min=16,q=r"Towns A and B are 240 km apart on a straight road. Car 1 leaves A at 8:00 am travelling towards B at 80 km/h. Car 2 leaves B at 9:00 am travelling towards A at 100 km/h. Let \(t\) be the number of hours after 8:00 am, with \(t\ge1\).",
  parts=[r"Write the distance of each car from A in terms of \(t\).",r"At what time do the cars meet?",r"How far from A do they meet? Give your answer to one decimal place.",r"At what constant speed would Car 2 need to travel to meet Car 1 exactly halfway between the towns?"],
  chk=[("80*Rational(17,9)-(340-100*Rational(17,9))","0"),("80*17/9.0","151.1"),("120/Rational(1,2)","240")],
  s=r"<p><b>a.</b></p>"+
    A(r"d_1&=80t",
      r"d_2&=240-100(t-1)",
      r"&=340-100t")+
    r"<p><b>b.</b></p>"+
    A(r"80t&=340-100t",
      r"t&=\frac{17}{9}\text{ h}",
      r"&=1\text{ h }53\tfrac13\text{ min}")+
    r"<p>\(\boxed{\text{about 9:53 am}}\)</p>"+
    r"<p><b>c.</b></p>"+
    A(r"d_1&=80\times\frac{17}{9}",
      r"&=\frac{1360}{9}",
      r"&\approx\boxed{151.1\text{ km}}")+
    r"<p><b>d.</b></p>"+
    A(r"\text{Car 1 reaches }120\text{ km at }t&=1.5",
      r"&\text{Car 2 covers }120\text{ km in }0.5\text{ h}")+
    r"<p>\(\boxed{240\text{ km/h}}\)</p>"),
]))

# ---------------- Chapter 2: Number systems and sets ----------------
X.append(dict(ch=2, focus="Extra exam-style practice on Chapter 2: set notation, number sets and recurring decimals, surds, prime factorisation, and Venn diagram counting.", qs=[
 dict(id="d65q1",sec="2A",kind="drill",tech="TF",q=r"Let \(\xi=\{1,2,3,\dots,16\}\), \(A=\{\text{factors of }12\}\) and \(B=\{\text{powers of }2\text{ in }\xi\}\), where \(1=2^0\) counts as a power of 2.",
  parts=[r"List \(A\cap B\).",r"List \(A\cup B\).",r"Find \(|A'\cap B|\)."],
  chk=[("len({1,2,3,4,6,12}&{1,2,4,8,16})","3"),("len({1,2,4,8,16}-{1,2,3,4,6,12})","2")],
  s=r"<p>List both sets first.</p>"+
    A(r"A&=\{1,2,3,4,6,12\}",
      r"B&=\{1,2,4,8,16\}")+
    r"<p><b>a.</b></p>"+
    r"<p>The intersection holds the elements in both sets.</p>"+
    r"<p>\(\boxed{A\cap B=\{1,2,4\}}\)</p>"+
    r"<p><b>b.</b></p>"+
    r"<p>The union holds the elements in either set.</p>"+
    r"<p>\(\boxed{A\cup B=\{1,2,3,4,6,8,12,16\}}\)</p>"+
    r"<p><b>c.</b></p>"+
    r"<p>\(A'\cap B\) holds the elements of \(B\) that aren't in \(A\).</p>"+
    A(r"A'\cap B&=\{8,16\}")+
    r"<p>\(\boxed{|A'\cap B|=2}\)</p>"),
 dict(id="d65q2",sec="2C",kind="drill",tech="TF",q=r"Simplify.",
  parts=[r"\(\sqrt{72}-2\sqrt{18}+\sqrt{50}\)",r"\(\dfrac{6}{3-\sqrt3}\) (rationalise the denominator)",r"\((2\sqrt3-\sqrt2)^2\)"],
  chk=[("sqrt(72)-2*sqrt(18)+sqrt(50)","5*sqrt(2)"),("6/(3-sqrt(3))","3+sqrt(3)"),("(2*sqrt(3)-sqrt(2))**2","14-4*sqrt(6)")],
  s=r"<p><b>a.</b></p>"+
    A(r"6\sqrt2-2(3\sqrt2)+5\sqrt2&=\boxed{5\sqrt2}")+
    r"<p><b>b.</b></p>"+
    A(r"\frac{6(3+\sqrt3)}{(3-\sqrt3)(3+\sqrt3)}&=\frac{6(3+\sqrt3)}{6}",
      r"&=\boxed{3+\sqrt3}")+
    r"<p><b>c.</b></p>"+
    A(r"(2\sqrt3)^2-2(2\sqrt3)(\sqrt2)+(\sqrt2)^2&=12-4\sqrt6+2",
      r"&=\boxed{14-4\sqrt6}")),
 dict(id="d65q3",sec="2C",kind="drill",tech="TF",q=r"Surds.",
  parts=[r"Express \(\dfrac{\sqrt5+1}{\sqrt5-1}\) in the form \(\dfrac{a+\sqrt b}{c}\).",r"Find integers \(a\) and \(b\) with \(\sqrt{7+4\sqrt3}=a+b\sqrt3\)."],
  chk=[("(sqrt(5)+1)/(sqrt(5)-1)","(3+sqrt(5))/2"),("(2+sqrt(3))**2","7+4*sqrt(3)")],
  s=r"<p><b>a.</b></p>"+
    A(r"\frac{(\sqrt5+1)^2}{5-1}&=\frac{6+2\sqrt5}{4}",
      r"&=\boxed{\frac{3+\sqrt5}{2}}")+
    r"<p><b>b.</b></p>"+
    A(r"(a+b\sqrt3)^2&=a^2+3b^2+2ab\sqrt3",
      r"a^2+3b^2&=7",
      r"2ab&=4",
      r"a=2,\ b=1&\text{ works: }\boxed{\sqrt{7+4\sqrt3}=2+\sqrt3}")),
 dict(id="d65q4",sec="2D",kind="drill",tech="TF",q=r"Prime factorisation.",
  parts=[r"Write \(1764\) as a product of primes and hence find \(\sqrt{1764}\).",r"Find the highest common factor and lowest common multiple of 84 and 90."],
  chk=[("2**2*3**2*7**2","1764"),("gcd(84,90)","6"),("lcm(84,90)","1260")],
  s=r"<p><b>a.</b></p>"+
    A(r"1764&=2^2\times3^2\times7^2",
      r"\sqrt{1764}&=2\times3\times7=\boxed{42}")+
    r"<p><b>b.</b></p>"+
    A(r"84&=2^2\times3\times7",
      r"90&=2\times3^2\times5",
      r"\text{HCF}&=2\times3=\boxed{6}",
      r"\text{LCM}&=2^2\times3^2\times5\times7",
      r"&=\boxed{1260}")),
 dict(id="d65q5",sec="2E",kind="worded",tech="TF",q=r"In a class of 50 students, 28 study Specialist Maths, 31 study Physics and 9 study neither.",
  parts=[r"How many study both?",r"How many study Physics but not Specialist Maths?"],chk=[("28+31-18+9","50")],
  s=r"<p><b>a.</b></p>"+
    A(r"|S\cup P|&=50-9&&\text{$9$ study neither}",
      r"&=41",
      r"|S\cup P|&=|S|+|P|-|S\cap P|&&\text{addition rule}",
      r"41&=28+31-|S\cap P|",
      r"|S\cap P|&=\boxed{18}")+
    r"<p><b>b.</b></p>"+
    A(r"\text{Physics only}&=|P|-|S\cap P|",
      r"&=31-18",
      r"&=\boxed{13}")),
 dict(id="d65q6",sec="2B",kind="worded",tech="TF",q=r"Write \(0.1\overline{36}=0.136\,363\,6\dots\) as a fraction in simplest form.",chk=[("Rational(3,22)-Rational(136,1000)-Rational(36,99000)","0")],
  s=A(r"x&=0.136\,36\dots",
      r"100x&=13.636\,36\dots",
      r"99x&=13.5",
      r"x&=\frac{13.5}{99}",
      r"&=\frac{27}{198}",
      r"&=\boxed{\frac{3}{22}}")),
 dict(id="d65q7",sec="2D",kind="proof",tech="TF",q=r"Prove that \(n^3-n\) is divisible by 6 for every integer \(n\).",
  s=r"<p>Factorise: \(n^3-n=(n-1)n(n+1)\), a product of three consecutive integers.</p>"+
    r"<p>Among any two consecutive integers one is even, so the product is divisible by 2. Among any three consecutive integers one is a multiple of 3, so the product is divisible by 3.</p>"+
    r"<p>Since 2 and 3 are coprime, the product is divisible by \(2\times3=6\). \(\blacksquare\)</p>"),
 dict(id="d65q8",sec="Mixed",kind="mc",tech="TF",q=r"Which one of the following numbers is irrational?",
  opts=[r"\(\sqrt{\tfrac{49}{4}}\)",r"\(0.\overline{3}\)",r"\(\dfrac{\sqrt{12}}{\sqrt3}\)",r"\(\pi^0\)",r"\(\dfrac{\sqrt8}{2}\)"],chk=[("sqrt(8)/2","sqrt(2)"),("sqrt(12)/sqrt(3)","2")],
  s=r"<p>Simplify each option.</p>"+
    A(r"\text{A: }\sqrt{\tfrac{49}4}&=\tfrac72&&\text{rational}",
      r"\text{B: }0.\overline{3}&=\tfrac13&&\text{rational}",
      r"\text{C: }\frac{\sqrt{12}}{\sqrt3}&=\sqrt4",
      r"&=2&&\text{rational}",
      r"\text{D: }\pi^0&=1&&\text{rational}",
      r"\text{E: }\frac{\sqrt8}2&=\frac{2\sqrt2}2",
      r"&=\sqrt2&&\text{irrational}")+
    r"<p>\(\boxed{\text{E}}\)</p>"),
 dict(id="d65q9",sec="Mixed",kind="mc",tech="TF",q=r"\(\dfrac{1}{\sqrt3+\sqrt2}\) is equal to",
  opts=[r"\(\sqrt3+\sqrt2\)",r"\(\sqrt3-\sqrt2\)",r"\(\dfrac{\sqrt3-\sqrt2}{5}\)",r"\(\sqrt2-\sqrt3\)",r"\(\dfrac{\sqrt3+\sqrt2}{5}\)"],chk=[("1/(sqrt(3)+sqrt(2))","sqrt(3)-sqrt(2)")],
  s=A(r"\frac1{\sqrt3+\sqrt2}&=\frac1{\sqrt3+\sqrt2}\times\frac{\sqrt3-\sqrt2}{\sqrt3-\sqrt2}&&\text{multiply by the conjugate}",
      r"&=\frac{\sqrt3-\sqrt2}{(\sqrt3)^2-(\sqrt2)^2}",
      r"&=\frac{\sqrt3-\sqrt2}{1}",
      r"&=\sqrt3-\sqrt2")+
    r"<p>\(\boxed{\text{B}}\)</p>"),
 dict(id="d65q10",sec="Mixed",kind="mc",tech="TF",q=r"The number of positive divisors of 72 is",
  opts=[r"\(6\)",r"\(8\)",r"\(10\)",r"\(12\)",r"\(14\)"],chk=[("divisor_count(72)","12")],
  s=A(r"72&=2^3\times3^2&&\text{prime factorisation}")+
    r"<p>A divisor is \(2^a\times3^b\) with \(a\in\{0,1,2,3\}\) and \(b\in\{0,1,2\}\).</p>"+
    A(r"(3+1)(2+1)&=12")+
    r"<p>\(\boxed{\text{D}}\)</p>"),
 dict(id="d65q11",sec="Mixed",kind="mc",tech="TF",q=r"In a group of 40 people, 18 drink tea, 20 drink coffee and 8 drink both. The number who drink neither is",
  opts=[r"\(2\)",r"\(8\)",r"\(10\)",r"\(12\)",r"\(18\)"],chk=[("40-(18+20-8)","10")],
  s=A(r"|T\cup C|&=18+20-8",
      r"&=30",
      r"40-30&=10")+
    r"<p>\(\boxed{\text{C}}\)</p>"),
 dict(id="d65q12",sec="Mixed",kind="ext",tech="TF",min=16,q=r"A survey of 100 students found that 45 play sport (S), 38 play music (M) and 30 do drama (D). Also 15 do sport and music, 10 do sport and drama, 12 do music and drama, and 5 do all three.",
  parts=[r"Draw a Venn diagram and find how many students do none of the three.",r"How many do exactly one activity?",r"How many do exactly two activities?",r"A student who plays music is chosen at random. Find the probability they also play sport."],
  chk=[("100-(45+38+30-15-10-12+5)","19"),("(45-15-10+5)+(38-15-12+5)+(30-10-12+5)","54"),("(15-5)+(10-5)+(12-5)","22")],
  s=r"<p><b>a.</b></p>"+
    r"<p>Fill in the Venn diagram from the middle out. \(5\) do all three.</p>"+
    A(r"S\text{ and }M\text{ only}&=15-5",
      r"&=10",
      r"S\text{ and }D\text{ only}&=10-5",
      r"&=5",
      r"M\text{ and }D\text{ only}&=12-5",
      r"&=7",
      r"S\text{ only}&=45-10-5-5",
      r"&=25",
      r"M\text{ only}&=38-10-7-5",
      r"&=16",
      r"D\text{ only}&=30-5-7-5",
      r"&=13")+
    r"<p>Add the seven regions.</p>"+
    A(r"25+16+13+10+5+7+5&=81",
      r"100-81&=\boxed{19}&&\text{none of the three}")+
    r"<p><b>b.</b></p>"+
    A(r"25+16+13&=\boxed{54}")+
    r"<p><b>c.</b></p>"+
    A(r"10+5+7&=\boxed{22}")+
    r"<p>Check: \(54+22+5=81\).</p>"+
    r"<p><b>d.</b></p>"+
    r"<p>The student is known to play music, so the sample space is the \(38\) music students.</p>"+
    A(r"\Pr(S\mid M)&=\frac{|S\cap M|}{|M|}",
      r"&=\boxed{\frac{15}{38}}")),
]))

# ---------------- Chapter 3: Sequences and series ----------------
X.append(dict(ch=3, focus="Extra exam-style practice on Chapter 3: arithmetic and geometric sequences and series, infinite sums, growth and decay, and recurrence relations.", qs=[
 dict(id="d66q1",sec="3B",kind="drill",tech="TF",q=r"An arithmetic sequence has \(t_3=11\) and \(t_{10}=39\).",
  parts=[r"Find the first term and common difference.",r"Find a rule for \(t_n\).",r"Which term equals 99?"],chk=[("4*25-1","99"),("3+2*4","11"),("3+9*4","39")],
  s=r"<p><b>a.</b></p>"+
    A(r"t_{10}-t_3&=(a+9d)-(a+2d)",
      r"39-11&=7d",
      r"d&=4",
      r"a+2(4)&=11&&\text{from $t_3=11$}",
      r"a&=3")+
    r"<p>\(\boxed{a=3,\ d=4}\)</p>"+
    r"<p><b>b.</b></p>"+
    A(r"t_n&=a+(n-1)d",
      r"&=3+4(n-1)",
      r"&=\boxed{4n-1}")+
    r"<p><b>c.</b></p>"+
    A(r"4n-1&=99",
      r"4n&=100",
      r"n&=\boxed{25}")),
 dict(id="d66q2",sec="3C",kind="drill",tech="TF",q=r"Arithmetic series.",
  parts=[r"Find \(7+11+15+\dots+203\).",r"The sum of the first \(n\) terms of a sequence is \(S_n=3n^2+2n\). Find \(t_n\)."],
  chk=[("summation(4*n+3,(n,1,50))","5250"),("(3*n**2+2*n)-(3*(n-1)**2+2*(n-1))","6*n-1")],
  s=r"<p><b>a.</b></p>"+
    A(r"n&=\frac{203-7}{4}+1=50",
      r"S_{50}&=\frac{50}{2}(7+203)",
      r"&=\boxed{5250}")+
    r"<p><b>b.</b></p>"+
    A(r"t_n&=S_n-S_{n-1}",
      r"&=3n^2+2n-\left(3(n-1)^2+2(n-1)\right)",
      r"&=\boxed{6n-1}")+
    r"<p>(Check: \(t_1=S_1=5\).)</p>"),
 dict(id="d66q3",sec="3D",kind="drill",tech="TF",q=r"A geometric sequence has \(t_2=12\) and \(t_5=-96\).",
  parts=[r"Find the common ratio and first term.",r"Find \(t_8\)."],chk=[("-6*(-2)**7","768"),("-6*(-2)","12"),("-6*(-2)**4","-96")],
  s=r"<p><b>a.</b></p>"+
    A(r"\frac{t_5}{t_2}&=\frac{ar^4}{ar}",
      r"r^3&=\frac{-96}{12}",
      r"&=-8",
      r"r&=-2",
      r"ar&=12&&\text{$t_2=12$}",
      r"a&=\frac{12}{-2}",
      r"&=-6")+
    r"<p>\(\boxed{r=-2,\ a=-6}\)</p>"+
    r"<p><b>b.</b></p>"+
    A(r"t_8&=ar^7",
      r"&=-6(-2)^7",
      r"&=-6(-128)",
      r"&=\boxed{768}")),
 dict(id="d66q4",sec="3E",kind="drill",tech="TF",q=r"Geometric series.",
  parts=[r"Find the sum of the first 8 terms of \(3+6+12+\dots\)",r"Find the sum to infinity of \(18-12+8-\dots\)"],
  chk=[("3*(2**8-1)","765"),("18/(1+Rational(2,3))","Rational(54,5)")],
  s=r"<p><b>a.</b></p>"+
    A(r"S_8&=\frac{3(2^8-1)}{2-1}",
      r"&=\boxed{765}")+
    r"<p><b>b.</b></p>"+
    A(r"r&=-\tfrac23,\ |r|<1",
      r"S_\infty&=\frac{18}{1-(-\frac23)}",
      r"&=\frac{18}{\frac53}",
      r"&=\boxed{\frac{54}{5}}")),
 dict(id="d66q5",sec="3H",kind="worded",tech="TF",q=r"Use an infinite geometric series to write \(0.\overline{27}\) as a fraction.",chk=[("Rational(27,100)/(1-Rational(1,100))","Rational(3,11)")],
  s=A(r"0.\overline{27}&=\frac{27}{100}+\frac{27}{100^2}+\dots",
      r"&=\frac{\frac{27}{100}}{1-\frac1{100}}",
      r"&=\frac{27}{99}",
      r"&=\boxed{\frac{3}{11}}")),
 dict(id="d66q6",sec="3F",kind="worded",tech="CAS",q=r"A car bought for $32 000 loses 15% of its value each year.",
  parts=[r"Find its value after 5 years, to the nearest cent.",r"After how many whole years is its value first below $10 000?"],
  chk=[("32000*0.85**5","14198.57"),("32000*0.85**8<10000<32000*0.85**7","True")],
  s=r"<p><b>a.</b></p>"+
    A(r"V_n&=32000(0.85)^n",
      r"V_5&=32000(0.85)^5",
      r"&\approx\boxed{\$14\,198.57}")+
    r"<p><b>b.</b></p>"+
    A(r"32000(0.85)^n&<10000",
      r"n&>\frac{\ln0.3125}{\ln0.85}\approx7.16")+
    r"<p>\(\boxed{\text{after 8 years}}\)</p>"),
 dict(id="d66q7",sec="3G",kind="worded",tech="TF",q=r"An account earns 5% interest per year, and $200 is withdrawn at the end of each year after interest. The balance after \(n\) years satisfies \(B_n=1.05B_{n-1}-200\) with \(B_0=5000\).",
  parts=[r"Find \(B_1\), \(B_2\) and \(B_3\).",r"Find the starting balance that would stay the same every year.",r"Describe what happens to the balance in the long run when \(B_0=5000\)."],
  chk=[("1.05*(1.05*(1.05*5000-200)-200)-200","5157.625"),("solve(Eq(x,Rational(105,100)*x-200),x)[0]","4000")],
  s=r"<p><b>a.</b></p>"+
    A(r"B_1&=1.05(5000)-200",
      r"&=\boxed{5050}",
      r"B_2&=1.05(5050)-200",
      r"&=\boxed{5102.50}",
      r"B_3&=1.05(5102.5)-200",
      r"&=\boxed{5157.63}")+
    r"<p><b>b.</b></p>"+
    A(r"B&=1.05B-200",
      r"0.05B&=200",
      r"&\boxed{B=4000}")+
    r"<p><b>c.</b></p>"+
    r"<p>Since \(5000>4000\), interest (\(0.05\times5000=250\)) beats the withdrawal, and the gap above 4000 grows by 5% a year. \(\boxed{\text{The balance grows without bound.}}\)</p>"),
 dict(id="d66q8",sec="Mixed",kind="mc",tech="TF",q=r"An arithmetic sequence has \(t_1=5\) and common difference \(-3\). The value of \(t_{20}\) is",
  opts=[r"\(-55\)",r"\(-52\)",r"\(-49\)",r"\(62\)",r"\(65\)"],chk=[("5+19*(-3)","-52")],
  s=A(r"t_n&=a+(n-1)d",
      r"t_{20}&=5+19(-3)",
      r"&=5-57",
      r"&=-52")+
    r"<p>\(\boxed{\text{B}}\)</p>"),
 dict(id="d66q9",sec="Mixed",kind="mc",tech="TF",q=r"The infinite geometric series \(2+2x+2x^2+\dots\) has sum 10. The value of \(x\) is",
  opts=[r"\(\tfrac15\)",r"\(\tfrac12\)",r"\(\tfrac45\)",r"\(\tfrac54\)",r"\(5\)"],chk=[("2/(1-Rational(4,5))","10")],
  s=A(r"\frac{2}{1-x}&=10",
      r"1-x&=\tfrac15",
      r"x&=\tfrac45")+
    r"<p>\(|x|<1\), so the series converges.</p>"+
    r"<p>\(\boxed{\text{C}}\)</p>"),
 dict(id="d66q10",sec="Mixed",kind="mc",tech="TF",q=r"The sum of the first \(n\) odd numbers, \(1+3+5+\dots+(2n-1)\), equals",
  opts=[r"\(2n\)",r"\(n^2\)",r"\(n^2-1\)",r"\(\tfrac{n(n+1)}{2}\)",r"\(2n^2-n\)"],chk=[("summation(2*k-1,(k,1,n))","n**2")],
  s=r"<p>It's an arithmetic series with first term \(1\), last term \(2n-1\) and \(n\) terms.</p>"+
    A(r"S_n&=\frac n2(a+l)",
      r"&=\frac n2\left(1+(2n-1)\right)",
      r"&=\frac n2(2n)",
      r"&=n^2")+
    r"<p>\(\boxed{\text{B}}\)</p>"),
 dict(id="d66q11",sec="Mixed",kind="mc",tech="TF",q=r"The sequence defined by \(t_{n+1}=3t_n-4\), \(t_1=1\), has \(t_4\) equal to",
  opts=[r"\(-25\)",r"\(-21\)",r"\(-7\)",r"\(-1\)",r"\(25\)"],chk=[("3*(3*(3*1-4)-4)-4","-25")],
  s=A(r"t_2&=3(1)-4=-1",
      r"t_3&=3(-1)-4=-7",
      r"t_4&=3(-7)-4",
      r"&=-25")+
    r"<p>\(\boxed{\text{A}}\)</p>"),
 dict(id="d66q12",sec="Mixed",kind="ext",tech="CAS",min=18,q=r"Two monthly savings plans start in the same month. Plan A deposits $100 in month 1 and $10 more each month after that. Plan B deposits $50 in month 1 and 5% more each month after that.",
  parts=[r"Find the total deposited by each plan after 12 months.",r"Write the Plan B deposit in month \(n\), and find the first month in which Plan B's deposit is larger than Plan A's.",r"Find the first month after which Plan B's total is larger than Plan A's total."],
  chk=[("6*(200+110)","1860"),("50*(1.05**12-1)/0.05","795.86"),("(50*1.05**52>100+10*52) and not (50*1.05**51>100+10*51)","True"),("(1000*(1.05**73-1)>73*(200+720)/2) and not (1000*(1.05**72-1)>72*(200+710)/2)","True")],
  s=r"<p><b>a.</b></p>"+
    A(r"A_{12}&=\frac{12}{2}\left(2(100)+11(10)\right)",
      r"&=\boxed{\$1860}",
      r"B_{12}&=\frac{50(1.05^{12}-1)}{0.05}",
      r"&\approx\boxed{\$795.86}")+
    r"<p><b>b.</b></p>"+
    A(r"b_n&=50(1.05)^{n-1}",
      r"a_n&=100+10(n-1)",
      r"\text{CAS: solve }50(1.05)^{n-1}&>90+10n",
      r"n&>52.4\ldots")+
    r"<p>\(\boxed{\text{month 53}}\)</p>"+
    r"<p><b>c.</b></p>"+
    A(r"1000(1.05^n-1)&>\frac n2\left(200+10(n-1)\right)",
      r"\text{CAS gives }n&>72.\ldots")+
    r"<p>\(\boxed{\text{after month 73}}\)</p>"+
    r"<p>Exponential growth always overtakes linear growth, but it can take a long time from a small start.</p>"),
]))

# ---------------- Chapter 4: Additional algebra ----------------
X.append(dict(ch=4, focus="Extra exam-style practice on Chapter 4: polynomial identities, the quadratic formula and discriminant, rate problems, partial fractions and line–curve intersections.", qs=[
 dict(id="d67q1",sec="4A",kind="drill",tech="TF",q=r"Polynomial identities.",
  parts=[r"Find \(a\), \(b\) and \(c\) such that \(x^2+6x+1\equiv a(x+b)^2+c\).",r"Find \(a\), \(b\) and \(c\) such that \(2x^3-5x^2+x+2\equiv(x-2)(ax^2+bx+c)\)."],
  chk=[("(x+3)**2-8","x**2+6*x+1"),("(x-2)*(2*x**2-x-1)","2*x**3-5*x**2+x+2")],
  s=r"<p><b>a.</b></p>"+
    A(r"a(x+b)^2+c&=ax^2+2abx+ab^2+c&&\text{expand}")+
    r"<p>Equate coefficients with \(x^2+6x+1\).</p>"+
    A(r"a&=1&&\text{$x^2$}",
      r"2ab&=6&&\text{$x$}",
      r"b&=3",
      r"ab^2+c&=1&&\text{constant}",
      r"9+c&=1",
      r"c&=-8",
      r"&\boxed{a=1,\ b=3,\ c=-8}")+
    r"<p><b>b.</b></p>"+
    A(r"(x-2)(ax^2+bx+c)&=ax^3+(b-2a)x^2+(c-2b)x-2c&&\text{expand}")+
    r"<p>Equate coefficients with \(2x^3-5x^2+x+2\).</p>"+
    A(r"a&=2&&\text{$x^3$}",
      r"b-2a&=-5&&\text{$x^2$}",
      r"b-4&=-5",
      r"b&=-1",
      r"-2c&=2&&\text{constant}",
      r"c&=-1")+
    r"<p>Check with the \(x\) coefficient.</p>"+
    A(r"c-2b&=-1+2",
      r"&=1&&\text{correct}",
      r"&\boxed{a=2,\ b=-1,\ c=-1}")),
 dict(id="d67q2",sec="4B",kind="drill",tech="TF",q=r"Quadratics and the discriminant.",
  parts=[r"Solve \(3x^2-5x-1=0\), giving exact answers.",r"Find the values of \(k\) for which \(kx^2+4x+k=0\) has exactly one solution, where \(k\ne0\).",r"Find the values of \(m\) for which \(x^2-mx+m+3=0\) has no real solutions."],
  chk=[("3*((5+sqrt(37))/6)**2-5*(5+sqrt(37))/6-1","0"),("4**2-4*2*2","0"),("solve_univariate_inequality(m**2-4*(m+3)<0,m)","(-2<m)&(m<6)")],
  s=r"<p><b>a.</b></p>"+
    A(r"x&=\frac{5\pm\sqrt{25+12}}{6}",
      r"&=\boxed{\frac{5\pm\sqrt{37}}{6}}")+
    r"<p><b>b.</b></p>"+
    A(r"\Delta&=16-4k^2=0",
      r"k^2&=4",
      r"&\boxed{k=\pm2}")+
    r"<p><b>c.</b></p>"+
    A(r"\Delta&=m^2-4(m+3)<0",
      r"m^2-4m-12&<0",
      r"(m-6)(m+2)&<0",
      r"&\boxed{-2<m<6}")),
 dict(id="d67q3",sec="4C",kind="worded",tech="TF",q=r"A cyclist rides 60 km. If she rode 5 km/h faster, the trip would take 1 hour less. Find her speed.",
  chk=[("60/15-60/20","1")],
  s=r"<p>Let her speed be \(v\) km/h. Use time \(=\dfrac{\text{distance}}{\text{speed}}\).</p>"+
    A(r"\frac{60}{v}-\frac{60}{v+5}&=1&&\text{$1$ hour less}",
      r"60(v+5)-60v&=v(v+5)&&\text{multiply by $v(v+5)$}",
      r"300&=v^2+5v",
      r"v^2+5v-300&=0",
      r"(v+20)(v-15)&=0",
      r"v&=-20\ \text{or}\ v=15")+
    r"<p>Speed is positive, so reject \(v=-20\).</p>"+
    A(r"v&=\boxed{15\text{ km/h}}")),
 dict(id="d67q4",sec="4C",kind="worded",tech="TF",q=r"Two pipes together fill a tank in 6 hours. On its own, the faster pipe takes 5 hours less than the slower pipe. How long does each pipe take on its own?",
  chk=[("Rational(1,15)+Rational(1,10)","Rational(1,6)")],
  s=A(r"\frac1t+\frac1{t-5}&=\frac16",
      r"6(t-5)+6t&=t(t-5)",
      r"t^2-17t+30&=0",
      r"(t-15)(t-2)&=0")+
    r"<p>\(t=2\) gives a negative time for the faster pipe, so \(t=15\). \(\boxed{\text{15 hours and 10 hours}}\)</p>"),
 dict(id="d67q5",sec="4D",kind="drill",tech="TF",q=r"Express as partial fractions.",
  parts=[r"\(\dfrac{5x+1}{(x-1)(x+2)}\)",r"\(\dfrac{3x^2+x+4}{(x+1)(x^2+1)}\)",r"\(\dfrac{2x+3}{(x-1)^2}\)"],
  chk=[("2/(x-1)+3/(x+2)","(5*x+1)/((x-1)*(x+2))"),("3/(x+1)+1/(x**2+1)","(3*x**2+x+4)/((x+1)*(x**2+1))"),("2/(x-1)+5/(x-1)**2","(2*x+3)/(x-1)**2")],
  s=r"<p><b>a.</b></p>"+
    A(r"5x+1&=A(x+2)+B(x-1)",
      r"x=1:\ 6&=3A",
      r"A&=2",
      r"x=-2:\ -9&=-3B",
      r"B&=3",
      r"&\boxed{\frac{2}{x-1}+\frac{3}{x+2}}")+
    r"<p><b>b.</b></p>"+
    A(r"3x^2+x+4&=A(x^2+1)+(Bx+C)(x+1)",
      r"x=-1:\ 6&=2A",
      r"A&=3",
      r"x^2:\ 3&=A+B",
      r"B&=0",
      r"\text{const}:\ 4&=A+C",
      r"C&=1",
      r"&\boxed{\frac{3}{x+1}+\frac{1}{x^2+1}}")+
    r"<p><b>c.</b></p>"+
    A(r"2x+3&=A(x-1)+B",
      r"A&=2",
      r"x=1:\ B&=5",
      r"&\boxed{\frac{2}{x-1}+\frac{5}{(x-1)^2}}")),
 dict(id="d67q6",sec="4E",kind="drill",tech="TF",q=r"Find the coordinates of the points where \(y=x^2-2x-3\) meets \(y=x+1\).",
  chk=[("4**2-2*4-3","5"),("(-1)**2-2*(-1)-3","0")],
  s=r"<p>At the points of intersection the \(y\)-values are equal.</p>"+
    A(r"x^2-2x-3&=x+1",
      r"x^2-3x-4&=0",
      r"(x-4)(x+1)&=0",
      r"x&=4\ \text{or}\ x=-1")+
    r"<p>Substitute into \(y=x+1\).</p>"+
    A(r"y&=5\ \text{when}\ x=4",
      r"y&=0\ \text{when}\ x=-1")+
    r"<p>\(\boxed{(4,5)\text{ and }(-1,0)}\)</p>"),
 dict(id="d67q7",sec="4E",kind="drill",tech="TF",q=r"Find the value of \(c\) for which the line \(y=2x+c\) is a tangent to \(y=x^2+1\), and find the point of contact.",
  chk=[("discriminant(x**2-2*x+1,x)","0")],
  s=A(r"x^2+1&=2x+c",
      r"x^2-2x+(1-c)&=0",
      r"\Delta&=4-4(1-c)=0",
      r"&\boxed{c=0}",
      r"x^2-2x+1&=0",
      r"x&=1,\ y=2")+
    r"<p>Point of contact \(\boxed{(1,2)}\).</p>"),
 dict(id="d67q8",sec="Mixed",kind="mc",tech="TF",q=r"If \(\alpha\) and \(\beta\) are the solutions of \(2x^2-6x+1=0\), then \(\alpha^2+\beta^2\) equals",
  opts=[r"\(5\)",r"\(8\)",r"\(9\)",r"\(10\)",r"\(\tfrac{17}{2}\)"],chk=[("3**2-2*Rational(1,2)","8")],
  s=A(r"\alpha+\beta&=3",
      r"\alpha\beta&=\tfrac12",
      r"\alpha^2+\beta^2&=(\alpha+\beta)^2-2\alpha\beta",
      r"&=9-1",
      r"&=8")+
    r"<p>\(\boxed{\text{B}}\)</p>"),
 dict(id="d67q9",sec="Mixed",kind="mc",tech="TF",q=r"For all real \(k\), the equation \(x^2+(k+1)x+k=0\) has",
  opts=[r"no real solutions",r"exactly one real solution",r"at least one real solution",r"two distinct real solutions",r"two negative solutions"],chk=[("expand((k+1)**2-4*k)","(k-1)**2")],
  s=A(r"\Delta&=b^2-4ac",
      r"&=(k+1)^2-4k",
      r"&=k^2-2k+1",
      r"&=(k-1)^2",
      r"&\ge0")+
    r"<p>So there's always at least one real solution. (There's exactly one when \(k=1\) and two otherwise, so B and D aren't true for all \(k\).)</p>"+
    r"<p>\(\boxed{\text{C}}\)</p>"),
 dict(id="d67q10",sec="Mixed",kind="mc",tech="TF",q=r"\(\dfrac{1}{x(x+1)}\) is equal to",
  opts=[r"\(\dfrac1x+\dfrac1{x+1}\)",r"\(\dfrac1x-\dfrac1{x+1}\)",r"\(\dfrac1{x+1}-\dfrac1x\)",r"\(\dfrac2x-\dfrac1{x+1}\)",r"\(\dfrac{1}{2x}+\dfrac{1}{2(x+1)}\)"],chk=[("1/x-1/(x+1)","1/(x*(x+1))")],
  s=A(r"\frac1{x(x+1)}&=\frac Ax+\frac B{x+1}",
      r"1&=A(x+1)+Bx",
      r"x=0:\ A&=1",
      r"x=-1:\ 1&=-B",
      r"B&=-1")+
    r"<p>So \(\dfrac1{x(x+1)}=\dfrac1x-\dfrac1{x+1}\).</p>"+
    r"<p>\(\boxed{\text{B}}\)</p>"),
 dict(id="d67q11",sec="Mixed",kind="mc",tech="TF",q=r"The number of points where the circle \(x^2+y^2=25\) meets the line \(y=x+7\) is",
  opts=[r"\(0\)",r"\(1\)",r"\(2\)",r"\(3\)",r"\(4\)"],chk=[("discriminant(x**2+(x+7)**2-25,x)>0","True")],
  s=A(r"x^2+(x+7)^2&=25",
      r"2x^2+14x+24&=0",
      r"x^2+7x+12&=0",
      r"x&=-3,\ -4")+
    r"<p>Two points, \((-3,4)\) and \((-4,3)\).</p>"+
    r"<p>\(\boxed{\text{C}}\)</p>"),
 dict(id="d67q12",sec="Mixed",kind="ext",tech="TF",min=16,q=r"A rectangular garden is built against a wall, and 40 m of fencing is used for the other three sides. The two sides at right angles to the wall are each \(x\) m long.",
  parts=[r"Show that the area is \(A=x(40-2x)\) m\(^2\).",r"Find the dimensions that give an area of 192 m\(^2\).",r"Find the largest possible area and the dimensions that give it.",r"For which areas \(A\) are there exactly two possible gardens?"],
  chk=[("8*(40-16)","192"),("12*(40-24)","192"),("10*(40-20)","200")],
  s=r"<p><b>a.</b></p>"+
    r"<p>The side parallel to the wall uses the rest of the fence: \(40-2x\). So \(A=x(40-2x)\).</p>"+
    r"<p><b>b.</b></p>"+
    A(r"x(40-2x)&=192",
      r"x^2-20x+96&=0",
      r"(x-8)(x-12)&=0")+
    r"<p>\(\boxed{8\text{ m}\times24\text{ m or }12\text{ m}\times16\text{ m}}\)</p>"+
    r"<p><b>c.</b></p>"+
    A(r"A&=-2x^2+40x",
      r"&=-2(x-10)^2+200")+
    r"<p>Maximum \(\boxed{200\text{ m}^2}\) when \(x=10\): \(10\text{ m}\times20\text{ m}\).</p>"+
    r"<p><b>d.</b></p>"+
    r"<p>\(2x^2-40x+A=0\) has two solutions in \(0<x<20\) when \(\Delta=1600-8A>0\) and \(A>0\): \(\boxed{0<A<200}\).</p>"),
]))

# ---------------- Chapter 6: Proof ----------------
X.append(dict(ch=6, focus="Extra exam-style practice on Chapter 6: direct proof, contrapositive, contradiction, equivalence, counterexamples and induction.", qs=[
 dict(id="d68q1",sec="6A",kind="proof",tech="TF",min=6,q=r"Prove that the sum of any two odd integers is even.",
  chk=[("(2*a+1)+(2*b+1)","2*(a+b+1)")],
  s=r"<p>Let the odd integers be \(2a+1\) and \(2b+1\), where \(a,b\in\mathbb Z\).</p>"+
    A(r"(2a+1)+(2b+1)&=2a+2b+2",
      r"&=2(a+b+1)")+
    r"<p>Since \(a+b+1\) is an integer, the sum is even. \(\blacksquare\)</p>"),
 dict(id="d68q2",sec="6A",kind="proof",tech="TF",min=6,q=r"Prove that \(a^2+b^2\ge2ab\) for all real numbers \(a\) and \(b\), and state when equality holds.",
  chk=[("expand((a-b)**2)","a**2-2*a*b+b**2")],
  s=A(r"(a-b)^2&\ge0&&\text{a square is never negative}",
      r"a^2-2ab+b^2&\ge0",
      r"a^2+b^2&\ge2ab")+
    r"<p>Equality holds exactly when \(a-b=0\), that is, \(a=b\). \(\blacksquare\)</p>"),
 dict(id="d68q3",sec="6B",kind="proof",tech="TF",min=6,q=r"Let \(n\) be an integer. Prove, by proving the contrapositive, that if \(n^2\) is odd then \(n\) is odd.",
  chk=[("(2*k)**2","2*(2*k**2)")],
  s=r"<p>The contrapositive is: if \(n\) is even, then \(n^2\) is even.</p>"+
    r"<p>Let \(n\) be even, so \(n=2k\) for some \(k\in\mathbb Z\).</p>"+
    A(r"n^2&=(2k)^2",
      r"&=4k^2",
      r"&=2(2k^2)")+
    r"<p>\(2k^2\) is an integer, so \(n^2\) is even.</p>"+
    r"<p>The contrapositive is true, so the original statement is true. \(\blacksquare\)</p>"),
 dict(id="d68q4",sec="6B",kind="proof",tech="TF",min=6,q=r"Let \(x\) be an integer. Prove that if \(x^2-6x+5\) is even, then \(x\) is odd.",
  chk=[("(2*k)**2-6*(2*k)+5","2*(2*k**2-6*k+2)+1")],
  s=r"<p>Prove the contrapositive: if \(x\) is even then \(x^2-6x+5\) is odd.</p>"+
    A(r"x&=2k",
      r"x^2-6x+5&=4k^2-12k+5",
      r"&=2(2k^2-6k+2)+1")+
    r"<p>This is odd, so the contrapositive holds and so does the statement. \(\blacksquare\)</p>"),
 dict(id="d68q5",sec="6C",kind="proof",tech="TF",q=r"Prove by contradiction that \(\sqrt3\) is irrational.",
  s=r"<p>Suppose \(\sqrt3=\dfrac ab\) with \(a,b\in\mathbb Z\), \(b\ne0\), and the fraction in lowest terms.</p>"+
    A(r"3b^2&=a^2")+
    r"<p>So \(3\mid a^2\), and since 3 is prime, \(3\mid a\). Write \(a=3c\):</p>"+
    A(r"3b^2&=9c^2",
      r"b^2&=3c^2")+
    r"<p>So \(3\mid b\) as well. Then 3 divides both \(a\) and \(b\), contradicting lowest terms. Hence \(\sqrt3\) is irrational. \(\blacksquare\)</p>"),
 dict(id="d68q6",sec="6C",kind="proof",tech="TF",min=6,q=r"Prove that there are no integers \(a\) and \(b\) with \(14a+21b=1\).",
  s=r"<p>Assume, for a contradiction, that such integers \(a\) and \(b\) exist.</p>"+
    A(r"14a+21b&=1",
      r"7(2a+3b)&=1")+
    r"<p>\(2a+3b\) is an integer, so \(7\) divides \(1\). That's false, which is a contradiction.</p>"+
    r"<p>So there are no integers \(a\) and \(b\) with \(14a+21b=1\). \(\blacksquare\)</p>"),
 dict(id="d68q7",sec="6D",kind="proof",tech="TF",q=r"Let \(n\) be an integer. Prove that \(n^2\) is even if and only if \(n\) is even.",
  s=r"<p>Prove both directions.</p>"+
    r"<p>First direction: if \(n\) is even, then \(n^2\) is even. Let \(n=2k\), \(k\in\mathbb Z\).</p>"+
    A(r"n^2&=4k^2",
      r"&=2(2k^2)&&\text{even}")+
    r"<p>Second direction: if \(n^2\) is even, then \(n\) is even. Prove the contrapositive: if \(n\) is odd, then \(n^2\) is odd. Let \(n=2k+1\).</p>"+
    A(r"n^2&=4k^2+4k+1",
      r"&=2(2k^2+2k)+1&&\text{odd}")+
    r"<p>Both directions are true, so \(n^2\) is even if and only if \(n\) is even. \(\blacksquare\)</p>"),
 dict(id="d68q8",sec="6E",kind="worded",tech="TF",min=6,q=r"Disprove each statement with a counterexample.",
  parts=[r"For every prime \(p\), \(p+2\) is prime.",r"For every natural number \(n\), \(n^2+n+41\) is prime."],
  chk=[("isprime(7+2)","False"),("40**2+40+41","41**2")],
  s=r"<p><b>a.</b></p>"+
    r"<p>Let \(p=7\), which is prime.</p>"+
    A(r"p+2&=9",
      r"&=3\times3&&\text{not prime}")+
    r"<p>So the statement is false.</p>"+
    r"<p><b>b.</b></p>"+
    r"<p>Let \(n=40\).</p>"+
    A(r"n^2+n+41&=40^2+40+41",
      r"&=40(40+1)+41",
      r"&=40\times41+41",
      r"&=41\times41&&\text{not prime}")+
    r"<p>So the statement is false.</p>"),
 dict(id="d68q9",sec="6F",kind="proof",tech="TF",q=r"Prove by induction that \(\displaystyle\sum_{k=1}^{n}k(k+1)=\frac{n(n+1)(n+2)}{3}\) for all \(n\in\mathbb N\).",
  chk=[("summation(k*(k+1),(k,1,n))","n*(n+1)*(n+2)/3")],
  s=r"<p>Base case \(n=1\): LHS \(=1\times2=2\), RHS \(=\dfrac{1\times2\times3}{3}=2\). True.</p>"+
    r"<p>Assume true for \(n=m\). Then</p>"+
    A(r"\sum_{k=1}^{m+1}k(k+1)&=\frac{m(m+1)(m+2)}{3}+(m+1)(m+2)",
      r"&=\frac{(m+1)(m+2)(m+3)}{3}")+
    r"<p>which is the statement for \(n=m+1\). By induction it holds for all \(n\in\mathbb N\). \(\blacksquare\)</p>"),
 dict(id="d68q10",sec="6F",kind="proof",tech="TF",q=r"Prove by induction that \(5^n-1\) is divisible by 4 for all \(n\in\mathbb N\).",
  chk=[("5*(4*k+1)-1","4*(5*k+1)")],
  s=r"<p>Base case: \(5^1-1=4\). True.</p>"+
    r"<p>Assume \(5^m-1=4k\) for some integer \(k\), so \(5^m=4k+1\).</p>"+
    A(r"5^{m+1}-1&=5(4k+1)-1",
      r"&=20k+4",
      r"&=4(5k+1)")+
    r"<p>So \(4\mid5^{m+1}-1\). By induction the result holds for all \(n\in\mathbb N\). \(\blacksquare\)</p>"),
 dict(id="d68q11",sec="Mixed",kind="mc",tech="TF",q=r"The contrapositive of “If it rains, then the ground is wet” is",
  opts=[r"If the ground is wet, then it rains.",r"If it does not rain, then the ground is not wet.",r"If the ground is not wet, then it does not rain.",r"It rains and the ground is not wet.",r"It rains if and only if the ground is wet."],
  s=r"""<p>The contrapositive of "if \(P\) then \(Q\)" is "if not \(Q\) then not \(P\)".</p>"""+
    r"""<p>Here \(P\) is "it rains" and \(Q\) is "the ground is wet", so it's "if the ground is not wet, then it does not rain". (A is the converse and B is the inverse.)</p>"""+
    r"<p>\(\boxed{\text{C}}\)</p>"),
 dict(id="d68q12",sec="Mixed",kind="mc",tech="TF",q=r"Which value of \(x\) is a counterexample to “for all real \(x\), \(x^2>x\)”?",
  opts=[r"\(2\)",r"\(-1\)",r"\(-3\)",r"\(\tfrac12\)",r"\(\tfrac32\)"],chk=[("Rational(1,2)**2>Rational(1,2)","False"),("Rational(3,2)**2>Rational(3,2)","True")],
  s=r"<p>A counterexample needs \(x^2\le x\). Test each value.</p>"+
    A(r"2^2&=4\gt2",
      r"(-1)^2&=1\gt-1",
      r"(-3)^2&=9\gt-3",
      r"\left(\tfrac12\right)^2&=\tfrac14\lt\tfrac12",
      r"\left(\tfrac32\right)^2&=\tfrac94\gt\tfrac32")+
    r"<p>Only \(x=\frac12\) makes the statement false.</p>"+
    r"<p>\(\boxed{\text{D}}\)</p>"),
 dict(id="d68q13",sec="Mixed",kind="ext",tech="TF",min=16,q=r"Consider the statement \(2^n>n^2\).",
  parts=[r"Show that the statement is false for \(n=2,3,4\) and true for \(n=5\).",r"Show that \(2m^2>(m+1)^2\) for every integer \(m\ge5\).",r"Hence prove by induction that \(2^n>n^2\) for every integer \(n\ge5\)."],
  chk=[("2**5>5**2","True"),("2**4>4**2","False"),("expand(2*m**2-(m+1)**2)","m**2-2*m-1")],
  s=r"<p><b>a.</b></p>"+
    A(r"n=2:&\ 2^2=4,\ n^2=4&&\text{not greater}",
      r"n=3:&\ 2^3=8,\ n^2=9&&\text{not greater}",
      r"n=4:&\ 2^4=16,\ n^2=16&&\text{not greater}",
      r"n=5:&\ 2^5=32,\ n^2=25&&\text{$32\gt25$, true}")+
    r"<p><b>b.</b></p>"+
    A(r"2m^2-(m+1)^2&=2m^2-m^2-2m-1",
      r"&=m^2-2m-1",
      r"&=(m-1)^2-2&&\text{complete the square}")+
    r"<p>When \(m\ge5\), \((m-1)^2\ge16\).</p>"+
    A(r"(m-1)^2-2&\ge14",
      r"&\gt0")+
    r"<p>So \(2m^2\gt(m+1)^2\) for every integer \(m\ge5\), as required.</p>"+
    r"<p><b>c.</b></p>"+
    r"<p>Base case: \(n=5\) is true from part a.</p>"+
    r"<p>Assume the statement is true for \(n=m\), where \(m\ge5\): \(2^m\gt m^2\).</p>"+
    r"<p>Show it's true for \(n=m+1\).</p>"+
    A(r"2^{m+1}&=2\times2^m",
      r"&\gt2m^2&&\text{by the assumption}",
      r"&\gt(m+1)^2&&\text{by part b}")+
    r"<p>So if it's true for \(m\), it's true for \(m+1\). It's true for \(5\), so by induction \(2^n\gt n^2\) for all integers \(n\ge5\). \(\blacksquare\)</p>"),
]))

# ---------------- Chapter 7: Logic ----------------
X.append(dict(ch=7, focus="Extra exam-style practice on Chapter 7: set algebra, switching circuits, Boolean algebra, truth tables, valid arguments, logic circuits and Karnaugh maps.", qs=[
 dict(id="d69q1",sec="7A",kind="drill",tech="TF",q=r"Use the laws of set algebra to simplify.",
  parts=[r"\(A\cup(A'\cap B)\)",r"\((A\cup B)\cap(A\cup B')\)",r"\((A'\cup B')'\cup(A\cap B')\)"],
  chk=[("simplify_logic(p|(~p&q))","p|q"),("simplify_logic((p|q)&(p|~q))","p"),("simplify_logic(~(~p|~q)|(p&~q))","p")],
  s=r"<p><b>a.</b></p>"+
    A(r"A\cup(A'\cap B)&=(A\cup A')\cap(A\cup B)&&\text{distributive}",
      r"&=\xi\cap(A\cup B)",
      r"&=\boxed{A\cup B}")+
    r"<p><b>b.</b></p>"+
    A(r"(A\cup B)\cap(A\cup B')&=A\cup(B\cap B')",
      r"&=A\cup\varnothing",
      r"&=\boxed{A}")+
    r"<p><b>c.</b></p>"+
    A(r"(A'\cup B')'&=A\cap B&&\text{De Morgan}",
      r"(A\cap B)\cup(A\cap B')&=A\cap(B\cup B')",
      r"&=\boxed{A}")),
 dict(id="d69q2",sec="7B",kind="drill",tech="TF",q=r"A circuit has switch \(x\) in series with a parallel pair of switches \(x\) and \(y\).",
  parts=[r"Write a Boolean expression for the circuit.",r"Simplify it and draw the simplest equivalent circuit."],chk=[("simplify_logic(p&(p|q))","p")],
  s=r"<p><b>a.</b></p>"+
    r"<p>Parallel switches add: \(x+y\). Switches in series multiply.</p>"+
    r"<p>\(\boxed{x(x+y)}\)</p>"+
    r"<p><b>b.</b></p>"+
    A(r"x(x+y)&=xx+xy&&\text{distributive law}",
      r"&=x+xy&&\text{$xx=x$}",
      r"&=x(1+y)",
      r"&=\boxed{x}&&\text{$1+y=1$}")+
    r"<p>The simplest equivalent circuit is the single switch \(x\).</p>"),
 dict(id="d69q3",sec="7C",kind="drill",tech="TF",q=r"Simplify.",
  parts=[r"\(xy+xy'+x'y\)",r"\((x+y)(x'+y)\)",r"\(x'y'z+x'yz+xz\)"],
  chk=[("simplify_logic((p&q)|(p&~q)|(~p&q))","p|q"),("simplify_logic((p|q)&(~p|q))","q"),("simplify_logic((~p&~q&s)|(~p&q&s)|(p&s))","s")],
  s=r"<p><b>a.</b></p>"+
    A(r"xy+xy'+x'y&=x(y+y')+x'y",
      r"&=x+x'y",
      r"&=\boxed{x+y}")+
    r"<p><b>b.</b></p>"+
    A(r"(x+y)(x'+y)&=y+xx'&&\text{distributive for }+",
      r"&=y+0",
      r"&=\boxed{y}")+
    r"<p><b>c.</b></p>"+
    A(r"x'y'z+x'yz+xz&=x'z(y'+y)+xz",
      r"&=x'z+xz",
      r"&=(x'+x)z",
      r"&=\boxed{z}")),
 dict(id="d69q4",sec="7D",kind="drill",tech="TF",q=r"Use a truth table to show that \((p\Rightarrow q)\wedge(q\Rightarrow p)\) is equivalent to \(p\Leftrightarrow q\).",
  chk=[("simplify_logic(Equivalent((p>>q)&(q>>p),Equivalent(p,q)))","True")],
  s=r"""<p>Build the columns \(p\Rightarrow q\) and \(q\Rightarrow p\), then combine them with "and".</p>"""+
    TT(["p","q","p\\Rightarrow q","q\\Rightarrow p","(p\\Rightarrow q)\\wedge(q\\Rightarrow p)","p\\Leftrightarrow q"],
   [V(0),V(1),lambda a,b:imp(a,b),lambda a,b:imp(b,a),lambda a,b:imp(a,b) and imp(b,a),lambda a,b:a==b],2)+
    r"<p>The last two columns match in every row, so the statements are equivalent.</p>"),
 dict(id="d69q5",sec="7D",kind="drill",tech="TF",q=r"Use a truth table to prove De Morgan's law \(\neg(p\vee q)\equiv\neg p\wedge\neg q\).",
  chk=[("simplify_logic(Equivalent(~(p|q),~p&~q))","True")],
  s=TT(["p","q","p\\vee q","\\neg(p\\vee q)","\\neg p","\\neg q","\\neg p\\wedge\\neg q"],
   [V(0),V(1),lambda a,b:a or b,lambda a,b:not(a or b),lambda a,b:not a,lambda a,b:not b,lambda a,b:(not a) and (not b)],2)+
    r"<p>Columns 4 and 7 are identical.</p>"),
 dict(id="d69q6",sec="7E",kind="worded",tech="TF",q=r"Decide whether each argument is valid. Justify your answer.",
  parts=[r"If I study, then I pass. I did not pass. Therefore I did not study.",r"If I study, then I pass. I passed. Therefore I studied."],
  chk=[("simplify_logic(((p>>q)&~q)>>~p)","True"),("simplify_logic(((p>>q)&q)>>p)","p|~q")],
  s=r"""<p>Let \(p\) be "I study" and \(q\) be "I pass". An argument is valid if the conclusion is true whenever all the premises are true.</p>"""+
    r"<p><b>a.</b></p>"+
    A(r"\text{premises}&:\ p\Rightarrow q,\ \neg q",
      r"\text{conclusion}&:\ \neg p")+
    r"<p>\(\neg q\) is true, so \(q\) is false. If \(p\) were true, \(p\Rightarrow q\) would be false. So \(p\) is false and the conclusion is true. (This is modus tollens.)</p>"+
    r"<p>\(\boxed{\text{Valid}}\)</p>"+
    r"<p><b>b.</b></p>"+
    A(r"\text{premises}&:\ p\Rightarrow q,\ q",
      r"\text{conclusion}&:\ p")+
    r"<p>Take \(p\) false and \(q\) true. Both premises are true, but the conclusion is false. (This is the converse error.)</p>"+
    r"<p>\(\boxed{\text{Invalid}}\)</p>"),
 dict(id="d69q7",chk=[("[(X,Y,Z) for X in (1,0) for Y in (1,0) for Z in (1,0) if (X and Y) or ((1-X) and Z)]","[(1,1,1),(1,1,0),(0,1,1),(0,0,1)]")],sec="7F",kind="drill",tech="TF",q=r"A logic circuit outputs \(f=xy+x'z\).",
  parts=[r"Complete a truth table for \(f\).",r"Which gates are needed to build it?",r"For which inputs is \(f=1\)?"],
  s=r"<p><b>a.</b></p>"+
    TT(["x","y","z","f"],[V(0),V(1),V(2),lambda a,b,c:(a and b) or ((not a) and c)],3)+
    r"<p><b>b.</b></p>"+
    r"<p>The expression is \(f=xy+x'z\).</p>"+
    A(r"x'&:\ \text{one NOT gate}",
      r"xy\text{ and }x'z&:\ \text{two AND gates}",
      r"xy+x'z&:\ \text{one OR gate}")+
    r"<p><b>c.</b></p>"+
    r"<p>\(f=1\) when \(xy=1\) or \(x'z=1\).</p>"+
    r"<p>When \(x=1\) and \(y=1\), \(z\) can be either value: \((1,1,1)\) and \((1,1,0)\).</p>"+
    r"<p>When \(x=0\) and \(z=1\), \(y\) can be either value: \((0,1,1)\) and \((0,0,1)\).</p>"),
 dict(id="d69q8",sec="7G",kind="drill",tech="TF",q=r"Use a Karnaugh map to simplify \(f=x'y'z'+x'y'z+xy'z'+xy'z+xyz\).",
  chk=[("simplify_logic((~p&~q&~s)|(~p&~q&s)|(p&~q&~s)|(p&~q&s)|(p&q&s))","~q|(p&s)")],
  s=KM({"000","001","100","101","111"})+
    r"<p>Columns \(00\) and \(01\) are full in both rows: a block of four giving \(y'\). Pair \(xyz\) with \(xy'z\) to give \(xz\).</p>"+
    A(r"f&=\boxed{y'+xz}")),
 dict(id="d69q9",sec="Mixed",kind="mc",tech="TF",q=r"The negation of “All students passed the test” is",
  opts=[r"All students failed the test.",r"No student passed the test.",r"At least one student did not pass the test.",r"At least one student passed the test.",r"Most students did not pass the test."],
  s=r"""<p>The negation of "for all, \(P\)" is "there exists one with not \(P\)". Here that's "at least one student did not pass the test".</p>"""+
    r"<p>A and B say much more than is needed: one student not passing makes the original false.</p>"+
    r"<p>\(\boxed{\text{C}}\)</p>"),
 dict(id="d69q10",sec="Mixed",kind="mc",tech="TF",q=r"\(p\Rightarrow q\) is logically equivalent to",
  opts=[r"\(q\Rightarrow p\)",r"\(\neg p\vee q\)",r"\(p\wedge\neg q\)",r"\(\neg p\Rightarrow\neg q\)",r"\(p\vee\neg q\)"],chk=[("simplify_logic(Equivalent(p>>q,~p|q))","True")],
  s=r"<p>\(p\Rightarrow q\) is false only when \(p\) is true and \(q\) is false.</p>"+
    A(r"\neg(p\Rightarrow q)&\equiv p\wedge\neg q",
      r"p\Rightarrow q&\equiv\neg(p\wedge\neg q)",
      r"&\equiv\neg p\vee q&&\text{De Morgan's law}")+
    r"<p>\(\boxed{\text{B}}\)</p>"),
 dict(id="d69q11",sec="Mixed",kind="mc",tech="TF",q=r"A truth table for a statement with four variables has how many rows (not counting the heading)?",
  opts=[r"\(4\)",r"\(8\)",r"\(12\)",r"\(16\)",r"\(32\)"],chk=[("2**4","16")],
  s=r"<p>Each of the four variables is T or F.</p>"+
    A(r"2\times2\times2\times2&=2^4",
      r"&=16")+
    r"<p>\(\boxed{\text{D}}\)</p>"),
 dict(id="d69q12",sec="Mixed",kind="ext",tech="TF",min=16,q=r"An alarm \(A\) sounds when the system is armed (\(s=1\)) and either the door is open (\(d=1\)) or the window is open (\(w=1\)).",
  parts=[r"Write a Boolean expression for \(A\).",r"For how many of the 8 input combinations does the alarm sound?",r"An engineer builds the circuit as \(sd+sw\). Show this is equivalent, and explain which version uses fewer gates.",r"The owner wants the alarm to also sound whenever the door is open, armed or not. Write and simplify the new expression."],
  chk=[("simplify_logic((s&p)|(s&w))","s&(p|w)"),("simplify_logic(p|(s&w))","p|(s&w)")],
  s=r"<p><b>a.</b></p>"+
    r"""<p>"Door or window" is \(d+w\). "Armed and" multiplies it by \(s\).</p>"""+
    r"<p>\(\boxed{A=s(d+w)}\)</p>"+
    r"<p><b>b.</b></p>"+
    r"<p>The alarm needs \(s=1\), which leaves \(4\) combinations of \(d\) and \(w\). It's silent when \(d=w=0\).</p>"+
    A(r"4-1&=\boxed{3}")+
    r"<p><b>c.</b></p>"+
    A(r"sd+sw&=s(d+w)&&\text{distributive law}")+
    r"<p>So the two are equivalent.</p>"+
    r"<p>\(s(d+w)\) uses one OR gate and one AND gate, which is \(2\) gates. \(sd+sw\) uses two AND gates and one OR gate, which is \(3\). The factorised form uses fewer.</p>"+
    r"<p><b>d.</b></p>"+
    r"<p>The alarm sounds if the door is open, or if the old condition holds.</p>"+
    A(r"A&=d+s(d+w)",
      r"&=d+sd+sw&&\text{expand}",
      r"&=d(1+s)+sw",
      r"&=\boxed{d+sw}&&\text{$1+s=1$}")),
]))

# ---------------- Chapter 8: Algorithms ----------------
X.append(dict(ch=8, focus="Extra exam-style practice on Chapter 8: tracing algorithms, selection and iteration, writing pseudocode, and functions such as the Euclidean algorithm and bisection.", qs=[
 dict(id="d70q1",chk=[("(lambda f: f(f,6,0))(lambda f,N,C: C if N<=1 else f(f, N//2 if N%2==0 else 3*N+1, C+1))","8")],sec="8A",kind="drill",tech="TF",q=r"Trace this algorithm for the input \(n=6\) and state the output."+PRE("""
input n
c ← 0
while n > 1
    if n is even then
        n ← n / 2
    else
        n ← 3n + 1
    end if
    c ← c + 1
end while
print c"""),
  s=r"<p>Halve \(n\) when it's even, and use \(3n+1\) when it's odd. \(c\) goes up by \(1\) each time.</p>"+
    A(r"c=1:\ n&=3",
      r"c=2:\ n&=10",
      r"c=3:\ n&=5",
      r"c=4:\ n&=16",
      r"c=5:\ n&=8",
      r"c=6:\ n&=4",
      r"c=7:\ n&=2",
      r"c=8:\ n&=1&&\text{loop stops}")+
    r"<p>Output: \(\boxed{8}\)</p>"),
 dict(id="d70q2",sec="8B",kind="drill",tech="TF",q=r"A (made-up) tax rule is written as pseudocode."+PRE("""
input income
if income ≤ 18200 then
    tax ← 0
else if income ≤ 45000 then
    tax ← 0.19 × (income − 18200)
else
    tax ← 5092 + 0.325 × (income − 45000)
end if
print tax"""),parts=[r"Find the output for an income of 30 000.",r"Find the output for an income of 60 000.",r"Show that the two formulas agree at an income of 45 000."],
  chk=[("Rational(19,100)*(30000-18200)","2242"),("5092+Rational(325,1000)*(60000-45000)","9967"),("Rational(19,100)*(45000-18200)","5092")],
  s=r"<p><b>a.</b></p>"+
    A(r"0.19(30000-18200)&=0.19\times11800",
      r"&=\boxed{2242}")+
    r"<p><b>b.</b></p>"+
    A(r"5092+0.325(15000)&=5092+4875",
      r"&=\boxed{9967}")+
    r"<p><b>c.</b></p>"+
    A(r"0.19(45000-18200)&=0.19\times26800",
      r"&=5092")+
    r"<p>which matches the 5092 in the last branch, so there is no jump at 45 000.</p>"),
 dict(id="d70q3",sec="8C",kind="worded",tech="TF",q=r"Write pseudocode that inputs a natural number \(n\) and prints \(n!\). Trace it for \(n=5\).",
  chk=[("factorial(5)","120")],
  s=r"<p>Start with \(f=1\) and multiply by each whole number from \(1\) to \(n\).</p>"+
    PRE("""
input n
f ← 1
for k from 1 to n
    f ← f × k
end for
print f""")+
    r"<p>Trace for \(n=5\).</p>"+
    A(r"k=1:\ f&=1\times1",
      r"&=1",
      r"k=2:\ f&=1\times2",
      r"&=2",
      r"k=3:\ f&=2\times3",
      r"&=6",
      r"k=4:\ f&=6\times4",
      r"&=24",
      r"k=5:\ f&=24\times5",
      r"&=120")+
    r"<p>Output: \(\boxed{120}\)</p>"),
 dict(id="d70q4",sec="8C",kind="drill",tech="TF",q=r"Trace this algorithm for \(n=4728\). What does it compute?"+PRE("""
input n
s ← 0
while n > 0
    s ← s + (n mod 10)
    n ← (n − (n mod 10)) / 10
end while
print s"""),chk=[("sum(int(d) for d in '4728')","21")],
  s=r"<p>Each pass adds the last digit of \(n\) to \(s\), then removes that digit from \(n\).</p>"+
    A(r"\text{pass 1: }s&=0+8,\ n=472",
      r"\text{pass 2: }s&=8+2,\ n=47",
      r"\text{pass 3: }s&=10+7,\ n=4",
      r"\text{pass 4: }s&=17+4,\ n=0&&\text{loop stops}")+
    r"<p>Output: \(\boxed{21}\)</p>"+
    r"<p>It adds the digits of \(n\).</p>"),
 dict(id="d70q5",sec="8D",kind="drill",tech="TF",q=r"Trace the function below for \(f(252,198)\)."+PRE("""
define f(a, b)
    while b ≠ 0
        r ← a mod b
        a ← b
        b ← r
    end while
    return a"""),parts=[r"Give each value of \((a,b)\) and the value returned.",r"What does \(f\) compute?"],chk=[("gcd(252,198)","18")],
  s=r"<p><b>a.</b></p>"+
    r"<p>Each pass replaces \((a,b)\) with \((b,\ a\bmod b)\).</p>"+
    A(r"252&=1\times198+54",
      r"(a,b)&=(198,54)",
      r"198&=3\times54+36",
      r"(a,b)&=(54,36)",
      r"54&=1\times36+18",
      r"(a,b)&=(36,18)",
      r"36&=2\times18+0",
      r"(a,b)&=(18,0)&&\text{$b=0$, so stop}")+
    r"<p>It returns \(\boxed{18}\).</p>"+
    r"<p><b>b.</b></p>"+
    r"<p>The highest common factor of \(a\) and \(b\). This is the Euclidean algorithm.</p>"),
 dict(id="d70q6",sec="8D",kind="worded",tech="TF",q=r"The bisection method is used to estimate the positive root of \(x^2-2=0\), starting with the interval \([1,2]\). At each step the midpoint \(m\) is found, and the half-interval where \(x^2-2\) changes sign is kept.",
  parts=[r"Carry out three steps, giving the interval after each.",r"Give the midpoint of the final interval as the estimate, and state the largest possible error."],
  chk=[("1.375**2-2<0<1.5**2-2","True"),("(1.375+1.5)/2","1.4375")],
  s=r"<p>Let \(f(x)=x^2-2\). \(f(1)=-1\lt0\) and \(f(2)=2\gt0\), so the root is in \([1,2]\).</p>"+
    r"<p><b>a.</b></p>"+
    r"<p>Step 1:</p>"+
    A(r"m&=1.5",
      r"f(1.5)&=0.25\gt0")+
    r"<p>\(f\) changes sign between \(1\) and \(1.5\), so keep \([1,1.5]\).</p>"+
    r"<p>Step 2:</p>"+
    A(r"m&=1.25",
      r"f(1.25)&=-0.4375\lt0")+
    r"<p>Keep \([1.25,1.5]\).</p>"+
    r"<p>Step 3:</p>"+
    A(r"m&=1.375",
      r"f(1.375)&\approx-0.109\lt0")+
    r"<p>Keep \([1.375,1.5]\).</p>"+
    r"<p><b>b.</b></p>"+
    A(r"\frac{1.375+1.5}2&=\boxed{1.4375}")+
    r"<p>The root is somewhere in the interval, so the largest possible error is half its width.</p>"+
    A(r"\frac{1.5-1.375}2&=0.0625")+
    r"<p>In fact \(\sqrt2\approx1.4142\).</p>"),
 dict(id="d70q7",sec="8B",kind="drill",tech="TF",q=r"Find the output."+PRE("""
x ← 1
for i from 1 to 5
    x ← 2x + i
end for
print x"""),chk=[("2*(2*(2*(2*(2*1+1)+2)+3)+4)+5","89")],
  s=A(r"i=1:\ x&=2(1)+1",
      r"&=3",
      r"i=2:\ x&=2(3)+2",
      r"&=8",
      r"i=3:\ x&=2(8)+3",
      r"&=19",
      r"i=4:\ x&=2(19)+4",
      r"&=42",
      r"i=5:\ x&=2(42)+5",
      r"&=89")+
    r"<p>Output: \(\boxed{89}\)</p>"),
 dict(id="d70q8",sec="Mixed",kind="mc",tech="TF",q=r"How many times does the body of the loop “for i from 2 to 20 step 3” run?",
  opts=[r"\(6\)",r"\(7\)",r"\(8\)",r"\(18\)",r"\(19\)"],chk=[("len(range(2,21,3))","7")],
  s=r"<p>List the values of \(i\), starting at \(2\) and going up by \(3\) without passing \(20\).</p>"+
    A(r"i&=2,\ 5,\ 8,\ 11,\ 14,\ 17,\ 20")+
    r"<p>There are \(7\) values, so the body runs \(7\) times.</p>"+
    r"<p>\(\boxed{\text{B}}\)</p>"),
 dict(id="d70q9",chk=[("(lambda A,B: (lambda A: (lambda B: Matrix([A-B, B]))(A-B))(A+B))(5,3)","Matrix([3,5])")],sec="Mixed",kind="mc",tech="TF",q=r"After running the code below, what is printed?"+PRE("""
a ← 5
b ← 3
a ← a + b
b ← a − b
a ← a − b
print a, b"""),opts=[r"\(5,\ 3\)",r"\(3,\ 5\)",r"\(8,\ 5\)",r"\(8,\ 3\)",r"\(3,\ 3\)"],
  s=A(r"a&=5+3",
      r"&=8",
      r"b&=8-3&&\text{$b\leftarrow a-b$}",
      r"&=5",
      r"a&=8-5&&\text{$a\leftarrow a-b$}",
      r"&=3")+
    r"<p>It prints \(3,\ 5\): the values have been swapped.</p>"+
    r"<p>\(\boxed{\text{B}}\)</p>"),
 dict(id="d70q10",sec="Mixed",kind="mc",tech="TF",q=r"An algorithm adds \(1+2+3+\dots\) and stops as soon as the total is more than 100. How many numbers has it added?",
  opts=[r"\(10\)",r"\(13\)",r"\(14\)",r"\(15\)",r"\(100\)"],chk=[("14*15/2>100 and not 13*14/2>100","True")],
  s=A(r"1+2+\cdots+n&=\frac{n(n+1)}2",
      r"n=13:\ \frac{13\times14}2&=91&&\text{not more than $100$}",
      r"n=14:\ \frac{14\times15}2&=105&&\text{more than $100$, so stop}")+
    r"<p>\(\boxed{\text{C}}\)</p>"),
 dict(id="d70q11",sec="Mixed",kind="ext",tech="TF",min=18,q=r"A natural number \(n\ge2\) is prime if no whole number from 2 up to \(\sqrt n\) divides it.",
  parts=[r"Explain why it is enough to test divisors up to \(\sqrt n\).",r"Write pseudocode that inputs \(n\ge2\) and prints “prime” or “not prime”, using a while loop that stops early when a divisor is found.",r"Trace your algorithm for \(n=91\).",r"How many divisions does it do for \(n=97\)?"],
  chk=[("91 % 7","0"),("isprime(97)","True"),("floor(sqrt(97))-1","8")],
  s=r"<p><b>a.</b></p>"+
    r"<p>Suppose \(n\) isn't prime, so \(n=ab\) with \(1\lt a\le b\).</p>"+
    A(r"a^2&\le ab",
      r"a^2&\le n",
      r"a&\le\sqrt n")+
    r"<p>So any \(n\) that isn't prime has a divisor from \(2\) up to \(\sqrt n\). If no such divisor exists, \(n\) is prime.</p>"+
    r"<p><b>b.</b></p>"+
    PRE("""
input n
d ← 2
isPrime ← true
while d × d ≤ n and isPrime
    if n mod d = 0 then
        isPrime ← false
    end if
    d ← d + 1
end while
if isPrime then print "prime" else print "not prime\"""")+
    r"<p><b>c.</b></p>"+
    r"<p>\(\sqrt{91}\approx9.5\), so test \(d=2,3,4,\ldots\) in turn.</p>"+
    A(r"91\bmod2&=1",
      r"91\bmod3&=1",
      r"91\bmod4&=3",
      r"91\bmod5&=1",
      r"91\bmod6&=1",
      r"91\bmod7&=0&&\text{$91=7\times13$}")+
    r"<p>At \(d=7\), isPrime becomes false and the loop stops. Output: not prime.</p>"+
    r"<p><b>d.</b></p>"+
    r"<p>\(\sqrt{97}\approx9.8\), so it tests \(d=2,3,\ldots,9\).</p>"+
    A(r"9-2+1&=\boxed{8}")+
    r"<p>None of the \(8\) divisions is exact, so \(97\) is prime.</p>"),
]))

# ---------------- Chapter 9: Combinatorics ----------------
X.append(dict(ch=9, focus="Extra exam-style practice on Chapter 9: multiplication principle, permutations with and without restrictions, like objects, combinations, Pascal's triangle, pigeonhole and inclusion–exclusion.", qs=[
 dict(id="d71q1",sec="9A",kind="drill",tech="TF",q=r"A number plate has three letters followed by three digits.",
  parts=[r"How many plates are possible?",r"How many have no repeated letter?"],chk=[("26**3*10**3","17576000"),("26*25*24*1000","15600000")],
  s=r"<p><b>a.</b></p>"+
    r"<p>There are \(26\) choices for each letter and \(10\) for each digit.</p>"+
    A(r"26^3\times10^3&=17\,576\times1000",
      r"&=\boxed{17\,576\,000}")+
    r"<p><b>b.</b></p>"+
    r"<p>Each letter used leaves one fewer for the next place.</p>"+
    A(r"26\times25\times24\times10^3&=15\,600\times1000",
      r"&=\boxed{15\,600\,000}")),
 dict(id="d71q2",sec="9B",kind="drill",tech="TF",q=r"The letters of the word NUMBERS are arranged in a row.",
  parts=[r"How many arrangements are there?",r"How many start with N and end with S?",r"How many have the vowels U and E next to each other?"],chk=[("factorial(7)","5040"),("factorial(5)","120"),("2*factorial(6)","1440")],
  s=r"<p>NUMBERS has \(7\) different letters.</p>"+
    r"<p><b>a.</b></p>"+
    A(r"7!&=\boxed{5040}")+
    r"<p><b>b.</b></p>"+
    r"<p>N and S are fixed at the ends, so arrange the other five letters in the middle.</p>"+
    A(r"5!&=\boxed{120}")+
    r"<p><b>c.</b></p>"+
    r"<p>Treat UE as one block, so there are \(6\) items to arrange. The block can be UE or EU.</p>"+
    A(r"6!\times2!&=720\times2",
      r"&=\boxed{1440}")),
 dict(id="d71q3",sec="9C",kind="drill",tech="TF",q=r"Six people sit in a row. Two of them, Ana and Ben, are friends.",
  parts=[r"In how many ways can they sit with Ana and Ben together?",r"In how many ways with Ana and Ben apart?"],chk=[("2*factorial(5)","240"),("factorial(6)-240","480")],
  s=r"<p><b>a.</b></p>"+
    r"<p>Treat Ana and Ben as one block, so there are \(5\) items. The two can swap places.</p>"+
    A(r"5!\times2!&=120\times2",
      r"&=\boxed{240}")+
    r"<p><b>b.</b></p>"+
    r"<p>Subtract the arrangements where they're together.</p>"+
    A(r"6!-240&=720-240",
      r"&=\boxed{480}")),
 dict(id="d71q4",sec="9D",kind="drill",tech="TF",q=r"How many different arrangements are there of the letters of PARALLEL?",chk=[("factorial(8)/(factorial(2)*factorial(3))","3360")],
  s=r"<p>PARALLEL has \(8\) letters: two A, three L, and one each of P, R and E.</p>"+
    A(r"\frac{8!}{2!\,3!}&=\frac{40\,320}{2\times6}&&\text{divide by the repeats}",
      r"&=\boxed{3360}")),
 dict(id="d71q5",sec="9E",kind="drill",tech="TF",q=r"A committee of 4 is chosen from 7 men and 5 women.",
  parts=[r"How many committees are possible?",r"How many contain exactly 2 women?",r"How many contain at least one woman?"],chk=[("binomial(12,4)","495"),("binomial(5,2)*binomial(7,2)","210"),("binomial(12,4)-binomial(7,4)","460")],
  s=r"<p><b>a.</b></p>"+
    A(r"\binom{12}{4}&=\boxed{495}")+
    r"<p><b>b.</b></p>"+
    A(r"\binom52\binom72&=10\times21",
      r"&=\boxed{210}")+
    r"<p><b>c.</b></p>"+
    A(r"495-\binom74&=495-35",
      r"&=\boxed{460}")),
 dict(id="d71q6",sec="9F",kind="drill",tech="TF",q=r"Five cards are dealt from a standard 52-card pack. How many hands contain exactly three hearts?",chk=[("binomial(13,3)*binomial(39,2)","211926")],
  s=r"<p>Order doesn't matter in a hand. Choose \(3\) of the \(13\) hearts and \(2\) of the other \(39\) cards.</p>"+
    A(r"\binom{13}{3}\binom{39}{2}&=286\times741",
      r"&=\boxed{211\,926}")),
 dict(id="d71q7",sec="9G",kind="drill",tech="TF",q=r"Pascal's triangle and subsets.",
  parts=[r"How many subsets does a set with 10 elements have?",r"Use Pascal's identity to find \(\binom{10}{3}+\binom{10}{4}\) as a single binomial coefficient, and evaluate it."],chk=[("2**10","1024"),("binomial(10,3)+binomial(10,4)","binomial(11,4)"),("binomial(11,4)","330")],
  s=r"<p><b>a.</b></p>"+
    r"<p>Each element is either in the subset or not in it.</p>"+
    A(r"2^{10}&=\boxed{1024}")+
    r"<p><b>b.</b></p>"+
    A(r"\binom{10}{3}+\binom{10}{4}&=\binom{11}{4}&&\text{Pascal's identity}",
      r"&=\frac{11\times10\times9\times8}{4\times3\times2\times1}",
      r"&=\boxed{330}")),
 dict(id="d71q8",sec="9H",kind="worded",tech="TF",q=r"Use the pigeonhole principle.",
  parts=[r"How many people are needed to be sure that two share a birth month?",r"How many to be sure that three share a birth month?"],chk=[("12*2+1","25")],
  s=r"<p><b>a.</b></p>"+
    r"<p>With 12 people everyone could have a different month; with \(\boxed{13}\), two must share.</p>"+
    r"<p><b>b.</b></p>"+
    r"<p>With 24 people each month could hold just 2; with \(\boxed{25}\), some month holds at least 3.</p>"),
 dict(id="d71q9",sec="9I",kind="worded",tech="TF",q=r"How many of the numbers \(1,2,\dots,1000\) are divisible by 3, 5 or 7?",
  chk=[("len([k for k in range(1,1001) if k%3==0 or k%5==0 or k%7==0])","543")],
  s=A(r"|A_3|+|A_5|+|A_7|&=333+200+142",
      r"&=675",
      r"|A_{15}|+|A_{21}|+|A_{35}|&=66+47+28",
      r"&=141",
      r"|A_{105}|&=9",
      r"675-141+9&=\boxed{543}")),
 dict(id="d71q10",sec="Mixed",kind="mc",tech="TF",q=r"If \(\binom n2=45\), then \(n\) equals",
  opts=[r"\(9\)",r"\(10\)",r"\(11\)",r"\(15\)",r"\(45\)"],chk=[("binomial(10,2)","45")],
  s=A(r"\frac{n(n-1)}{2}&=45",
      r"n^2-n-90&=0",
      r"n&=10")+
    r"<p>\(\boxed{\text{B}}\)</p>"),
 dict(id="d71q11",sec="Mixed",kind="mc",tech="TF",q=r"The number of diagonals of a decagon (10 sides) is",
  opts=[r"\(10\)",r"\(20\)",r"\(35\)",r"\(45\)",r"\(90\)"],chk=[("binomial(10,2)-10","35")],
  s=r"<p>Every pair of vertices gives either a side or a diagonal.</p>"+
    A(r"\binom{10}{2}&=\frac{10\times9}2",
      r"&=45",
      r"45-10&=35&&\text{subtract the $10$ sides}")+
    r"<p>\(\boxed{\text{C}}\)</p>"),
 dict(id="d71q12",sec="Mixed",kind="mc",tech="TF",q=r"How many even four-digit numbers can be made from the digits 1, 2, 3, 4, 5 with no digit repeated?",
  opts=[r"\(24\)",r"\(48\)",r"\(60\)",r"\(96\)",r"\(120\)"],chk=[("2*4*3*2","48")],
  s=r"<p>Fill the most restricted place first. An even number ends in \(2\) or \(4\).</p>"+
    A(r"\text{last digit}&:\ 2\text{ choices}",
      r"\text{other three digits}&:\ 4\times3\times2=24\text{ ways}",
      r"2\times24&=48")+
    r"<p>\(\boxed{\text{B}}\)</p>"),
 dict(id="d71q13",sec="Mixed",kind="ext",tech="TF",min=16,q=r"A club has 6 men and 4 women.",
  parts=[r"How many teams of 5 contain at least 2 women?",r"A team of 5 is chosen at random. Find the probability it contains at least 2 women.",r"All 10 members stand in a line for a photo. In how many ways can this be done with the 4 women standing together?"],
  chk=[("binomial(4,2)*binomial(6,3)+binomial(4,3)*binomial(6,2)+binomial(4,4)*binomial(6,1)","186"),("Rational(186,binomial(10,5))","Rational(31,42)"),("factorial(7)*factorial(4)","120960")],
  s=r"<p><b>a.</b></p>"+
    A(r"\binom42\binom63+\binom43\binom62+\binom44\binom61&=120+60+6",
      r"&=\boxed{186}")+
    r"<p><b>b.</b></p>"+
    A(r"\frac{186}{\binom{10}{5}}&=\frac{186}{252}",
      r"&=\boxed{\frac{31}{42}}")+
    r"<p><b>c.</b></p>"+
    A(r"7!\times4!&=5040\times24&&\text{women as one block}",
      r"&=\boxed{120\,960}")),
]))

# ---------------- Chapter 11: Matrices ----------------
X.append(dict(ch=11, focus="Extra exam-style practice on Chapter 11: matrix arithmetic and products, 2x2 inverses and determinants, matrix equations, and solving systems of two and three equations.", qs=[
 dict(id="d72q1",sec="11B",kind="drill",tech="TF",q=r"Let \(A="+M([[2,-1],[3,0]])+r"\) and \(B="+M([[1,4],[-2,5]])+r"\). Find \(3A-2B\).",
  chk=[("3*Matrix([[2,-1],[3,0]])-2*Matrix([[1,4],[-2,5]])","Matrix([[4,-11],[13,-10]])")],
  s=A(r"3A-2B&=\begin{bmatrix}6&-3\\9&0\end{bmatrix}-\begin{bmatrix}2&8\\-4&10\end{bmatrix}",
      r"&=\boxed{\begin{bmatrix}4&-11\\13&-10\end{bmatrix}}")),
 dict(id="d72q2",sec="11C",kind="drill",tech="TF",q=r"With \(A\) and \(B\) as in the previous question, find \(AB\) and \(BA\). What does this show?",
  chk=[("Matrix([[2,-1],[3,0]])*Matrix([[1,4],[-2,5]])","Matrix([[4,3],[3,12]])"),("Matrix([[1,4],[-2,5]])*Matrix([[2,-1],[3,0]])","Matrix([[14,-1],[11,2]])")],
  s=A(r"AB&=\begin{bmatrix}2+2&8-5\\3+0&12+0\end{bmatrix}",
      r"&=\boxed{\begin{bmatrix}4&3\\3&12\end{bmatrix}}",
      r"BA&=\begin{bmatrix}2+12&-1+0\\-4+15&2+0\end{bmatrix}",
      r"&=\boxed{\begin{bmatrix}14&-1\\11&2\end{bmatrix}}")+
    r"<p>\(AB\ne BA\): matrix multiplication is not commutative.</p>"),
 dict(id="d72q3",sec="11C",kind="drill",tech="TF",q=r"Let \(C="+M([[1,0,2],[-1,3,1]])+r"\) and \(D="+M([[2],[1],[-1]])+r"\).",
  parts=[r"State the order of \(CD\), and explain why \(DC\) is not defined.",r"Find \(CD\)."],chk=[("Matrix([[1,0,2],[-1,3,1]])*Matrix([2,1,-1])","Matrix([0,0])")],
  s=r"<p><b>a.</b></p>"+
    r"<p>\(C\) is \(2\times3\) and \(D\) is \(3\times1\), so \(CD\) is \(2\times1\). For \(DC\), \(D\) has 1 column but \(C\) has 2 rows, so it is not defined.</p>"+
    r"<p><b>b.</b></p>"+
    A(r" CD&=\begin{bmatrix}2+0-2\\-2+3-1\end{bmatrix}",
      r"&=\boxed{\begin{bmatrix}0\\0\end{bmatrix}}")),
 dict(id="d72q4",sec="11D",kind="drill",tech="TF",q=r"Inverses and determinants.",
  parts=[r"Find the inverse of "+r"\("+M([[3,5],[1,2]])+r"\)."+"",r"Find the values of \(k\) for which "+r"\("+M([["k",4],[3,"k-1"]])+r"\)"+" has no inverse."],
  chk=[("Matrix([[3,5],[1,2]]).inv()","Matrix([[2,-5],[-1,3]])"),("solve(Symbol('K')*(Symbol('K')-1)-12,Symbol('K'))","[-3,4]")],
  s=r"<p><b>a.</b></p>"+
    A(r"\det&=6-5=1",
      r"\text{inverse}&=\boxed{\begin{bmatrix}2&-5\\-1&3\end{bmatrix}}")+
    r"<p><b>b.</b></p>"+
    A(r"k(k-1)-12&=0",
      r"k^2-k-12&=0",
      r"(k-4)(k+3)&=0",
      r"k&=\boxed{4\text{ or }{-3}}")),
 dict(id="d72q5",sec="11E",kind="drill",tech="TF",q=r"Use an inverse matrix to solve \(2x+3y=8\) and \(5x-y=3\).",
  chk=[("Matrix([[2,3],[5,-1]]).inv()*Matrix([8,3])","Matrix([1,2])")],
  s=A(r"\begin{bmatrix}2&3\\5&-1\end{bmatrix}\begin{bmatrix}x\\y\end{bmatrix}&=\begin{bmatrix}8\\3\end{bmatrix}",
      r"\det&=-2-15=-17",
      r"\begin{bmatrix}x\\y\end{bmatrix}&=-\frac1{17}\begin{bmatrix}-1&-3\\-5&2\end{bmatrix}\begin{bmatrix}8\\3\end{bmatrix}",
      r"&=-\frac1{17}\begin{bmatrix}-17\\-34\end{bmatrix}")+
    r"<p>\(\boxed{x=1,\ y=2}\)</p>"),
 dict(id="d72q6",sec="11D",kind="drill",tech="TF",q=r"Let \(A="+M([[2,1],[1,1]])+r"\) and \(B="+M([[3,0],[2,1]])+r"\).",
  parts=[r"Find \(A^{-1}\).",r"Solve \(AX=B\) for \(X\).",r"Solve \(YA=B\) for \(Y\)."],
  chk=[("Matrix([[2,1],[1,1]]).inv()*Matrix([[3,0],[2,1]])","Matrix([[1,-1],[1,2]])"),("Matrix([[3,0],[2,1]])*Matrix([[2,1],[1,1]]).inv()","Matrix([[3,-3],[1,0]])")],
  s=r"<p><b>a.</b></p>"+
    A(r" A^{-1}&=\begin{bmatrix}1&-1\\-1&2\end{bmatrix}&&\det A=1")+
    r"<p><b>b.</b></p>"+
    A(r" X&=A^{-1}B",
      r"&=\boxed{\begin{bmatrix}1&-1\\1&2\end{bmatrix}}")+
    r"<p><b>c.</b></p>"+
    A(r" Y&=BA^{-1}",
      r"&=\boxed{\begin{bmatrix}3&-3\\1&0\end{bmatrix}}")+
    r"<p>The order matters: multiply by \(A^{-1}\) on the same side as \(A\).</p>"),
 dict(id="d72q7",sec="11F",kind="drill",tech="CAS",q=r"Let \(P="+M([[1,2,0],[3,-1,4],[2,0,1]])+r"\).",parts=[r"Find \(\det P\) by hand.",r"Use CAS to find \(P^{-1}\)."],
  chk=[("Matrix([[1,2,0],[3,-1,4],[2,0,1]]).det()","9"),("Matrix([[1,2,0],[3,-1,4],[2,0,1]]).inv()","Matrix([[-1,-2,8],[5,1,-4],[2,4,-7]])/9")],
  s=r"<p><b>a.</b></p>"+
    r"<p>Expand along the first row.</p>"+
    A(r"\det P&=1\begin{vmatrix}-1&4\\0&1\end{vmatrix}-2\begin{vmatrix}3&4\\2&1\end{vmatrix}+0\begin{vmatrix}3&-1\\2&0\end{vmatrix}",
      r"&=1(-1-0)-2(3-8)+0",
      r"&=-1+10",
      r"&=\boxed{9}")+
    r"<p><b>b.</b></p>"+
    r"<p>Enter \(P\) in CAS and find \(P^{-1}\).</p>"+
    A(r"P^{-1}&=\boxed{\frac19\begin{bmatrix}-1&-2&8\\5&1&-4\\2&4&-7\end{bmatrix}}")+
    r"<p>The factor \(\frac19\) matches \(\det P=9\).</p>"),
 dict(id="d72q8",sec="11G",kind="drill",tech="CAS",q=r"Solve \(x+y+z=6\), \(2x-y+z=3\), \(x+2y-z=2\).",
  chk=[("Matrix([[1,1,1],[2,-1,1],[1,2,-1]]).inv()*Matrix([6,3,2])","Matrix([1,2,3])")],
  s=A(r"\begin{bmatrix}1&1&1\\2&-1&1\\1&2&-1\end{bmatrix}\begin{bmatrix}x\\y\\z\end{bmatrix}&=\begin{bmatrix}6\\3\\2\end{bmatrix}")+
    r"<p>With CAS, \(X=A^{-1}B\) gives \(\boxed{x=1,\ y=2,\ z=3}\). Check in equation 3: \(1+4-3=2\).</p>"),
 dict(id="d72q9",chk=[("Matrix((ones(2,3)*ones(3,4)).shape)","Matrix([2,4])")],sec="Mixed",kind="mc",tech="TF",q=r"\(A\) is a \(2\times3\) matrix and \(B\) is a \(3\times4\) matrix. The order of \(AB\) is",
  opts=[r"\(2\times3\)",r"\(2\times4\)",r"\(3\times3\)",r"\(3\times4\)",r"not defined"],
  s=A(r"(2\times3)(3\times4)&\ \text{gives}\ 2\times4&&\text{inner orders match}")+
    r"<p>\(\boxed{\text{B}}\)</p>"),
 dict(id="d72q10",sec="Mixed",kind="mc",tech="TF",q=r"\(A\) is a \(2\times2\) matrix with \(\det A=5\). Then \(\det(2A)\) equals",
  opts=[r"\(5\)",r"\(7\)",r"\(10\)",r"\(20\)",r"\(25\)"],chk=[("(2*Matrix([[a,b],[c,k]])).det()","4*(a*k-b*c)")],
  s=r"<p>In \(2A\), each of the two rows is multiplied by \(2\). Each doubled row doubles the determinant.</p>"+
    A(r"\det(2A)&=2^2\det A",
      r"&=4\times5",
      r"&=20")+
    r"<p>\(\boxed{\text{D}}\)</p>"),
 dict(id="d72q11",sec="Mixed",kind="mc",tech="TF",q=r"The equations \(x+2y=3\) and \(2x+ky=5\) have no solution when \(k\) equals",
  opts=[r"\(-4\)",r"\(0\)",r"\(2\)",r"\(4\)",r"\(5\)"],chk=[("Matrix([[1,2],[2,4]]).det()","0")],
  s=r"<p>There's no unique solution when the determinant is \(0\).</p>"+
    A(r"\det\begin{bmatrix}1&2\\2&k\end{bmatrix}&=0",
      r"k-4&=0",
      r"k&=4")+
    r"<p>Check that the lines are different when \(k=4\).</p>"+
    A(r"2x+4y&=6&&\text{first equation $\times2$}",
      r"2x+4y&=5&&\text{second equation}")+
    r"<p>The lines are parallel and different, so there's no solution.</p>"+
    r"<p>\(\boxed{\text{D}}\)</p>"),
 dict(id="d72q12",sec="Mixed",kind="ext",tech="CAS",min=16,q=r"A café sells muffins ($\(x\) each), juices ($\(y\)) and wraps ($\(z\)). Order 1: 2 muffins, 1 juice, 3 wraps for $22. Order 2: 1 muffin, 2 juices, 1 wrap for $17. Order 3: 3 muffins, 1 juice, 2 wraps for $23.",
  parts=[r"Write the information as a matrix equation \(AX=B\).",r"Find \(\det A\) and explain what it tells you.",r"Find the price of each item.",r"All prices rise by 10%. Find the new cost of Order 1."],
  chk=[("Matrix([[2,1,3],[1,2,1],[3,1,2]]).det()","-8"),("Matrix([[2,1,3],[1,2,1],[3,1,2]]).inv()*Matrix([22,17,23])","Matrix([4,5,3])"),("1.1*22","24.2")],
  s=r"<p><b>a.</b></p>"+
    A(r"\begin{bmatrix}2&1&3\\1&2&1\\3&1&2\end{bmatrix}\begin{bmatrix}x\\y\\z\end{bmatrix}&=\begin{bmatrix}22\\17\\23\end{bmatrix}")+
    r"<p><b>b.</b></p>"+
    A(r"\det A&=2(4-1)-1(2-3)+3(1-6)",
      r"&=6+1-15",
      r"&=\boxed{-8}")+
    r"<p>It is not zero, so \(A^{-1}\) exists and there is exactly one solution.</p>"+
    r"<p><b>c.</b></p>"+
    r"<p>CAS: \(X=A^{-1}B\) gives \(\boxed{\text{muffin }\$4,\ \text{juice }\$5,\ \text{wrap }\$3}\).</p>"+
    r"<p><b>d.</b></p>"+
    r"<p>Every price is multiplied by 1.1, so the order cost is too: \(1.1\times22=\boxed{\$24.20}\).</p>"),
]))

# ---------------- Chapter 12: Graph theory ----------------
_g = G({"A":(10,10),"B":(90,10),"C":(10,90),"D":(90,90)},[("A","B"),("A","C"),("B","C"),("C","D"),("B","D")])
_w = G({"A":(10,50),"B":(50,8),"C":(50,92),"D":(92,8),"E":(92,92)},[("A","B",4),("A","C",2),("B","C",5),("B","D",10),("C","E",3),("D","E",7),("B","E",8)],size=200)
X.append(dict(ch=12, focus="Extra exam-style practice on Chapter 12: degrees and adjacency matrices, Euler and Hamilton, counting walks, special graphs, trees and spanning trees, and Euler's formula.", qs=[
 dict(id="d73q1",sec="12A",kind="drill",tech="TF",q=r"Use the graph \(G\) below."+_g,parts=[r"Give the degree of each vertex and check the handshaking lemma.",r"Write the adjacency matrix with the vertices in the order A, B, C, D."],
  chk=[("2+3+3+2","2*5")],
  s=r"<p><b>a.</b></p>"+
    r"<p>\(\deg A=2,\ \deg B=3,\ \deg C=3,\ \deg D=2\). Sum \(=10=2\times5\) edges.</p>"+
    r"<p><b>b.</b></p>"+
    A(r"&\begin{bmatrix}0&1&1&0\\1&0&1&1\\1&1&0&1\\0&1&1&0\end{bmatrix}")),
 dict(id="d73q2",chk=[("sorted(''.join(sorted(e)) for e in zip('BACBDC','ACBDC'))==sorted({'AB','AC','BC','BD','CD'})","True"),("[sum(v in e for e in {'AB','AC','BC','BD','CD'}) % 2 for v in 'ABCD']","[0,1,1,0]")],sec="12B",kind="drill",tech="TF",q=r"For the graph \(G\) in the previous question, does it have an Euler circuit or an Euler trail? Give one if it exists.",
  s=r"<p>B and C have odd degree, every other vertex even. So there is no Euler circuit, but there is an Euler trail from B to C, for example \(\boxed{B\,A\,C\,B\,D\,C}\) (uses AB, AC, CB, BD, DC once each).</p>"),
 dict(id="d73q3",chk=[("set(sorted(''.join(sorted(e)) for e in zip('ABDCA','BDCA')))<={'AB','AC','BC','BD','CD'} and sorted('ABDC')==list('ABCD')","True")],sec="12C",kind="drill",tech="TF",q=r"Find a Hamiltonian cycle in \(G\) from question 1.",
  s=r"<p>A Hamiltonian cycle visits every vertex exactly once and returns to the start.</p>"+
    r"<p>\(\boxed{A\,B\,D\,C\,A}\)</p>"+
    r"<p>It uses edges AB, BD, DC and CA, which are all in \(G\).</p>"),
 dict(id="d73q4",sec="12D",kind="drill",tech="CAS",q=r"Let \(M\) be the adjacency matrix of \(G\) from question 1.",parts=[r"How many walks of length 2 go from A to D? List them.",r"Use CAS to find the number of walks of length 3 from A back to A."],
  chk=[("(Matrix([[0,1,1,0],[1,0,1,1],[1,1,0,1],[0,1,1,0]])**2)[0,3]","2"),("(Matrix([[0,1,1,0],[1,0,1,1],[1,1,0,1],[0,1,1,0]])**3)[0,0]","2")],
  s=r"<p>The \((i,j)\) entry of \(M^n\) is the number of walks of length \(n\) from vertex \(i\) to vertex \(j\).</p>"+
    r"<p><b>a.</b></p>"+
    r"<p>The \((A,D)\) entry of \(M^2\) is \(\boxed{2}\).</p>"+
    r"<p>The walks are A–B–D and A–C–D.</p>"+
    r"<p><b>b.</b></p>"+
    r"<p>The \((A,A)\) entry of \(M^3\) is \(\boxed{2}\).</p>"+
    r"<p>The walks are A–B–C–A and A–C–B–A.</p>"),
 dict(id="d73q5",sec="12E",kind="drill",tech="TF",q=r"Count the edges.",parts=[r"The complete graph \(K_6\).",r"The complete bipartite graph \(K_{3,4}\).",r"A 3-regular graph with 8 vertices."],
  chk=[("binomial(6,2)","15"),("3*4","12"),("8*3/2","12")],
  s=r"<p><b>a.</b></p>"+
    r"<p>Every pair of the \(6\) vertices is joined.</p>"+
    A(r"\binom62&=\frac{6\times5}2",
      r"&=\boxed{15}")+
    r"<p><b>b.</b></p>"+
    r"<p>Each of the \(3\) vertices on one side is joined to all \(4\) on the other.</p>"+
    A(r"3\times4&=\boxed{12}")+
    r"<p><b>c.</b></p>"+
    A(r"\text{edges}&=\frac{\sum\deg}2&&\text{handshaking lemma}",
      r"&=\frac{8\times3}{2}",
      r"&=\boxed{12}")),
 dict(id="d73q6",sec="12F",kind="drill",tech="TF",q=r"Trees and forests.",parts=[r"How many edges does a tree with 12 vertices have?",r"A forest has 20 vertices and 3 components (each a tree). How many edges does it have?"],
  chk=[("12-1","11"),("20-3","17")],
  s=r"<p><b>a.</b></p>"+
    r"<p>A tree with \(n\) vertices has \(n-1\) edges.</p>"+
    A(r"12-1&=\boxed{11}")+
    r"<p><b>b.</b></p>"+
    r"<p>Each tree in the forest has one fewer edge than vertices. There are \(3\) trees.</p>"+
    A(r"20-3&=\boxed{17}")),
 dict(id="d73q7",sec="12G",kind="drill",tech="TF",q=r"Planar graphs.",parts=[r"A connected planar graph has 10 vertices and 15 edges. How many faces does any planar drawing have?",r"For a simple connected planar graph with \(v\ge3\), \(e\le3v-6\). Use this to show \(K_5\) is not planar."],
  chk=[("2-10+15","7"),("binomial(5,2)>3*5-6","True")],
  s=r"<p><b>a.</b></p>"+
    A(r"v-e+f&=2&&\text{Euler's formula}",
      r"10-15+f&=2",
      r"f&=\boxed{7}")+
    r"<p><b>b.</b></p>"+
    r"<p>For \(K_5\), \(v=5\).</p>"+
    A(r"e&=\binom52",
      r"&=10",
      r"3v-6&=3(5)-6",
      r"&=9")+
    r"<p>\(10\gt9\), so \(e\le3v-6\) is false. Every simple connected planar graph with \(v\ge3\) satisfies it, so \(K_5\) is not planar, as required.</p>"),
 dict(id="d73q8",sec="12A",kind="proof",tech="TF",q=r"Prove that every graph has an even number of vertices of odd degree.",
  s=r"<p>Each edge adds 1 to the degree of each of its two ends, so the sum of all degrees is \(2e\), which is even.</p>"+
    r"<p>The even-degree vertices contribute an even total. So the odd-degree vertices must also contribute an even total, and a sum of odd numbers is even only when there is an even number of them. \(\blacksquare\)</p>"),
 dict(id="d73q9",sec="Mixed",kind="mc",tech="TF",q=r"A graph has vertex degrees \(3,3,2,2,1,1\). The number of edges is",
  opts=[r"\(5\)",r"\(6\)",r"\(12\)",r"\(3\)",r"impossible to tell"],chk=[("(3+3+2+2+1+1)/2","6")],
  s=A(r"\sum\deg&=3+3+2+2+1+1",
      r"&=12",
      r"\text{edges}&=\frac{12}2&&\text{handshaking lemma}",
      r"&=6")+
    r"<p>\(\boxed{\text{B}}\)</p>"),
 dict(id="d73q10",chk=[("Matrix([(4-1)%2,(5-1)%2,3%2])","Matrix([1,0,1])")],sec="Mixed",kind="mc",tech="TF",q=r"Which one of these graphs has an Euler circuit?",
  opts=[r"\(K_4\)",r"\(K_5\)",r"\(K_{3,3}\)",r"\(K_{1,3}\)",r"a path with 4 vertices"],
  s=r"<p>A connected graph has an Euler circuit exactly when every degree is even.</p>"+
    A(r"K_4&:\ \text{every degree is }3",
      r"K_5&:\ \text{every degree is }4&&\text{all even}",
      r"K_{3,3}&:\ \text{every degree is }3",
      r"K_{1,3}&:\ \text{degrees }3,1,1,1",
      r"\text{path}&:\ \text{degrees }1,2,2,1")+
    r"<p>\(\boxed{\text{B}}\)</p>"),
 dict(id="d73q11",sec="12F",kind="worded",tech="TF",q=r"Find a minimum spanning tree for the weighted graph below, and its total weight."+_w,
  chk=[("2+3+4+7","16")],
  s=r"<p>Kruskal: take edges in order of weight, skipping any that make a cycle.</p>"+
    A(r"AC(2),\ CE(3),\ AB(4)&\ \text{added}",
      r"BC(5)&\ \text{skipped (cycle A–B–C)}",
      r"DE(7)&\ \text{added: all 5 vertices joined}")+
    r"<p>Total weight \(\boxed{16}\).</p>"),
 dict(id="d73q12",sec="Mixed",kind="ext",tech="TF",min=16,q=r"The cube graph \(Q_3\) has the 8 corners of a cube as vertices and its 12 edges as edges. Label the corners with the strings 000, 001, …, 111, joining two corners when their labels differ in exactly one place.",
  parts=[r"Verify Euler's formula for a planar drawing of \(Q_3\) with 6 faces.",r"Explain why \(Q_3\) is bipartite.",r"Does \(Q_3\) have an Euler circuit?",r"Find a Hamiltonian cycle in \(Q_3\)."],
  chk=[("8-12+6","2")],
  s=r"<p><b>a.</b></p>"+
    A(r"v-e+f&=8-12+6",
      r"&=2")+
    r"<p>So Euler's formula holds, as required.</p>"+
    r"<p><b>b.</b></p>"+
    r"<p>Put the labels with an even number of 1s in one set, and those with an odd number of 1s in the other.</p>"+
    r"<p>Each edge changes exactly one digit, so the number of 1s goes from even to odd or from odd to even. Every edge joins one set to the other, so \(Q_3\) is bipartite.</p>"+
    r"<p><b>c.</b></p>"+
    r"<p>Each label has \(3\) digits that can change, so every vertex has degree \(3\). An Euler circuit needs every degree to be even.</p>"+
    r"<p>\(\boxed{\text{no}}\)</p>"+
    r"<p><b>d.</b></p>"+
    r"<p>Change one digit at a time, visiting each label once.</p>"+
    r"<p>\(\boxed{000\to001\to011\to010\to110\to111\to101\to100\to000}\)</p>"),
]))

# ---------------- Chapter 14: Random variables and sampling ----------------
_t = lambda xs, ps: r"\(\begin{array}{c|"+"c"*len(xs)+r"}x&"+"&".join(xs)+r"\\\hline\Pr(X=x)&"+"&".join(ps)+r"\end{array}\)"
X.append(dict(ch=14, focus="Extra exam-style practice on Chapter 14: expected value and variance, linear changes and sums of random variables, populations and samples, and the distribution of the sample mean.", qs=[
 dict(id="d74q1",sec="14A",kind="drill",tech="TF",q=r"The random variable \(X\) has this distribution.<p>"+_t(["0","1","2","3"],["0.1","0.3","0.4","0.2"])+r"</p>",
  parts=[r"Find \(\mathrm E(X)\).",r"Find \(\mathrm{Var}(X)\) and \(\mathrm{sd}(X)\)."],
  chk=[("0*0.1+1*0.3+2*0.4+3*0.2","1.7"),("0.3+4*0.4+9*0.2-1.7**2","0.81")],
  s=r"<p><b>a.</b></p>"+
    A(r"\mathrm E(X)&=\sum x\Pr(X=x)",
      r"&=0(0.1)+1(0.3)+2(0.4)+3(0.2)",
      r"&=\boxed{1.7}")+
    r"<p><b>b.</b></p>"+
    A(r"\mathrm E(X^2)&=0^2(0.1)+1^2(0.3)+2^2(0.4)+3^2(0.2)",
      r"&=0+0.3+1.6+1.8",
      r"&=3.7",
      r"\mathrm{Var}(X)&=\mathrm E(X^2)-[\mathrm E(X)]^2",
      r"&=3.7-1.7^2",
      r"&=\boxed{0.81}",
      r"\mathrm{sd}(X)&=\sqrt{0.81}",
      r"&=\boxed{0.9}")),
 dict(id="d74q2",sec="14A",kind="drill",tech="TF",q=r"\(\Pr(X=x)=kx\) for \(x=1,2,3,4\).",parts=[r"Find \(k\).",r"Find \(\mathrm E(X)\) and \(\mathrm{Var}(X)\)."],
  chk=[("summation(k*x,(x,1,4)).subs(k,Rational(1,10))","1"),("summation(x*x/10,(x,1,4))","3"),("summation(x**3/10,(x,1,4))-9","1")],
  s=r"<p><b>a.</b></p>"+
    r"<p>The probabilities add to \(1\).</p>"+
    A(r"k(1+2+3+4)&=1",
      r"10k&=1",
      r"k&=\boxed{\tfrac1{10}}")+
    r"<p><b>b.</b></p>"+
    A(r"\mathrm E(X)&=\sum x\times kx",
      r"&=\tfrac{1^2+2^2+3^2+4^2}{10}",
      r"&=\tfrac{30}{10}",
      r"&=\boxed{3}",
      r"\mathrm E(X^2)&=\sum x^2\times kx",
      r"&=\tfrac{1^3+2^3+3^3+4^3}{10}",
      r"&=10",
      r"\mathrm{Var}(X)&=\mathrm E(X^2)-[\mathrm E(X)]^2",
      r"&=10-9",
      r"&=\boxed{1}")),
 dict(id="d74q3",sec="14A",kind="drill",tech="TF",q=r"For the \(X\) of question 1, let \(Y=3X-2\). Find \(\mathrm E(Y)\) and \(\mathrm{Var}(Y)\).",chk=[("3*1.7-2","3.1"),("9*0.81","7.29")],
  s=A(r"\mathrm E(Y)&=3(1.7)-2",
      r"&=\boxed{3.1}",
      r"\mathrm{Var}(Y)&=3^2(0.81)&&\text{adding 2 doesn't change spread}",
      r"&=\boxed{7.29}")),
 dict(id="d74q4",sec="14B",kind="drill",tech="TF",q=r"\(X_1\) and \(X_2\) are independent, each with the distribution of \(X\) in question 1.",parts=[r"Find \(\mathrm E(X_1+X_2)\) and \(\mathrm{Var}(X_1+X_2)\).",r"Find \(\Pr(X_1+X_2=5)\)."],
  chk=[("2*1.7","3.4"),("2*0.81","1.62"),("2*0.4*0.2","0.16")],
  s=r"<p>From question 1, \(\mathrm E(X)=1.7\) and \(\mathrm{Var}(X)=0.81\).</p>"+
    r"<p><b>a.</b></p>"+
    A(r"\mathrm E(X_1+X_2)&=\mathrm E(X_1)+\mathrm E(X_2)",
      r"&=1.7+1.7",
      r"&=\boxed{3.4}",
      r"\mathrm{Var}(X_1+X_2)&=\mathrm{Var}(X_1)+\mathrm{Var}(X_2)&&\text{independent}",
      r"&=0.81+0.81",
      r"&=\boxed{1.62}")+
    r"<p><b>b.</b></p>"+
    r"<p>A sum of \(5\) needs a \(2\) and a \(3\), in either order.</p>"+
    A(r"\Pr(X_1+X_2=5)&=\Pr(2,3)+\Pr(3,2)",
      r"&=(0.4)(0.2)+(0.2)(0.4)",
      r"&=\boxed{0.16}")),
 dict(id="d74q5",sec="14B",kind="worded",tech="TF",q=r"Two fair dice are rolled and \(S\) is the sum.",parts=[r"Find \(\Pr(S=7)\).",r"Given one die has \(\mathrm E=\tfrac72\) and \(\mathrm{Var}=\tfrac{35}{12}\), find \(\mathrm E(S)\) and \(\mathrm{Var}(S)\)."],
  chk=[("Rational(6,36)","Rational(1,6)"),("2*Rational(35,12)","Rational(35,6)")],
  s=r"<p><b>a.</b></p>"+
    r"<p>The pairs with sum \(7\) are \((1,6)\), \((2,5)\), \((3,4)\), \((4,3)\), \((5,2)\) and \((6,1)\).</p>"+
    A(r"\Pr(S=7)&=\frac6{36}",
      r"&=\boxed{\tfrac16}")+
    r"<p><b>b.</b></p>"+
    A(r"\mathrm E(S)&=\tfrac72+\tfrac72",
      r"&=\boxed{7}",
      r"\mathrm{Var}(S)&=\tfrac{35}{12}+\tfrac{35}{12}&&\text{the dice are independent}",
      r"&=\boxed{\tfrac{35}{6}}")),
 dict(id="d74q6",sec="14A",kind="worded",tech="TF",q=r"A game costs $10 to play. A fair die is rolled and you win \(X^2\) dollars, where \(X\) is the number shown. Find your expected profit per game, and say whether the game favours the player.",
  chk=[("Rational(1+4+9+16+25+36,6)-10","Rational(31,6)")],
  s=A(r"\mathrm E(X^2)&=\tfrac{1+4+9+16+25+36}{6}",
      r"&=\tfrac{91}{6}",
      r"\mathrm E(\text{profit})&=\tfrac{91}{6}-10",
      r"&=\tfrac{31}{6}",
      r"&\approx\boxed{\$5.17}")+
    r"<p>Positive, so the game favours the player.</p>"),
 dict(id="d74q7",sec="14C",kind="worded",tech="TF",q=r"A school of 1200 students wants to know the mean hours of sleep its students get. It surveys 80 students chosen at random from the roll, and their mean is 7.3 hours.",
  parts=[r"Identify the population, the sample, the parameter and the statistic.",r"Explain why surveying the first 80 students to arrive at school would be a poor sample."],
  s=r"<p><b>a.</b></p>"+
    r"<p>Population: all 1200 students. Sample: the 80 surveyed. Parameter: the mean sleep \(\mu\) of all 1200 (unknown). Statistic: the sample mean \(\bar x=7.3\).</p>"+
    r"<p><b>b.</b></p>"+
    r"<p>Early arrivers are not typical (they may sleep less or live closer), so the sample would be biased, not random.</p>"),
 dict(id="d74q8",sec="14D",kind="drill",tech="TF",q=r"A population has mean 50 and standard deviation 12. Random samples of size \(n\) are taken.",parts=[r"For \(n=36\), find the mean and standard deviation of the sample mean \(\bar X\).",r"Find \(n\) so that \(\mathrm{sd}(\bar X)=1.5\)."],
  chk=[("12/sqrt(36)","2"),("(12/Rational(3,2))**2","64")],
  s=r"<p><b>a.</b></p>"+
    A(r"\mathrm E(\bar X)&=\mu",
      r"&=\boxed{50}",
      r"\mathrm{sd}(\bar X)&=\frac{\sigma}{\sqrt n}",
      r"&=\frac{12}{\sqrt{36}}",
      r"&=\boxed{2}")+
    r"<p><b>b.</b></p>"+
    A(r"\frac{12}{\sqrt n}&=1.5",
      r"\sqrt n&=\frac{12}{1.5}",
      r"\sqrt n&=8",
      r"n&=\boxed{64}")),
 dict(id="d74q9",chk=[("(1/sqrt(100))/(1/sqrt(25))","Rational(1,2)")],sec="14D",kind="worded",tech="TF",q=r"A simulation of sample means is run first with samples of size 25 and then with samples of size 100. Describe how the two histograms of sample means would compare.",
  s=r"<p>Centre: \(\mathrm E(\bar X)=\mu\) for every sample size, so both histograms centre on the population mean.</p>"+
    r"<p>Spread: compare the standard deviations.</p>"+
    A(r"n=25:\ \mathrm{sd}(\bar X)&=\frac{\sigma}{5}",
      r"n=100:\ \mathrm{sd}(\bar X)&=\frac{\sigma}{10}")+
    r"<p>Making \(n\) four times as big halves the spread, so the \(n=100\) histogram is about half as wide and more peaked.</p>"+
    r"<p>Shape: both look roughly bell-shaped.</p>"),
 dict(id="d74q10",sec="Mixed",kind="mc",tech="TF",q=r"If \(\mathrm{Var}(X)=4\), then \(\mathrm{Var}(2X+3)\) equals",opts=[r"\(8\)",r"\(11\)",r"\(16\)",r"\(19\)",r"\(64\)"],chk=[("2**2*4","16")],
  s=A(r"\mathrm{Var}(2X+3)&=2^2\,\mathrm{Var}(X)&&\text{adding $3$ doesn't change the spread}",
      r"&=4\times4",
      r"&=16")+
    r"<p>\(\boxed{\text{C}}\)</p>"),
 dict(id="d74q11",sec="Mixed",kind="mc",tech="TF",q=r"\(X\) is equally likely to be any of \(1,2,\dots,10\). \(\mathrm E(X)\) equals",opts=[r"\(5\)",r"\(5.5\)",r"\(6\)",r"\(10\)",r"\(55\)"],chk=[("Rational(55,10)","5.5")],
  s=A(r"\mathrm E(X)&=\frac{1+2+\dots+10}{10}&&\text{each has probability $\frac1{10}$}",
      r"&=\frac{55}{10}",
      r"&=5.5")+
    r"<p>\(\boxed{\text{B}}\)</p>"),
 dict(id="d74q12",sec="Mixed",kind="ext",tech="CAS",min=18,q=r"An insurer charges $200 for a one-year policy. There is a 0.02 chance of a $5000 claim, a 0.05 chance of a $1000 claim, and otherwise no claim. Let \(P\) be the insurer's profit on one policy.",
  parts=[r"Give the probability distribution of \(P\).",r"Find \(\mathrm E(P)\).",r"Find \(\mathrm{sd}(P)\), to the nearest dollar.",r"The insurer sells 1000 independent policies. Find the mean and standard deviation of its total profit."],
  chk=[("0.02*(-4800)+0.05*(-800)+0.93*200","50"),("round(sqrt(0.02*4800**2+0.05*800**2+0.93*200**2-50**2))","726"),("round(sqrt(1000*527500))","22967")],
  s=r"<p><b>a.</b></p>"+
    r"<p>\(\begin{array}{c|ccc}p&-4800&-800&200\\\hline\Pr(P=p)&0.02&0.05&0.93\end{array}\)</p>"+
    r"<p><b>b.</b></p>"+
    A(r"\mathrm E(P)&=-96-40+186",
      r"&=\boxed{\$50}")+
    r"<p><b>c.</b></p>"+
    A(r"\mathrm E(P^2)&=0.02(4800^2)+0.05(800^2)+0.93(200^2)",
      r"&=530\,000",
      r"\mathrm{Var}(P)&=530\,000-50^2",
      r"&=527\,500",
      r"\mathrm{sd}&\approx\boxed{\$726}")+
    r"<p><b>d.</b></p>"+
    A(r"\mathrm E(T)&=1000\times50",
      r"&=\boxed{\$50\,000}",
      r"\mathrm{sd}(T)&=\sqrt{1000\times527\,500}",
      r"&\approx\boxed{\$22\,967}")),
]))

# ---------------- Chapter 15: Trigonometric ratios and applications ----------------
X.append(dict(ch=15, focus="Extra exam-style practice on Chapter 15: exact values, sine and cosine rules (including the ambiguous case), triangle areas, arcs and segments, bearings, elevation and 3D problems.", qs=[
 dict(id="d75q1",sec="15A",kind="drill",tech="TF",q=r"Give exact values.",parts=[r"\(\sin150^\circ\)",r"\(\cos210^\circ\)",r"\(\tan315^\circ\)"],
  chk=[("sin(rad(150))","Rational(1,2)"),("cos(rad(210))","-sqrt(3)/2"),("tan(rad(315))","-1")],
  s=r"<p><b>a.</b></p>"+
    A(r"\sin150^\circ&=\sin30^\circ&&\text{quadrant 2, sin positive}",
      r"&=\boxed{\tfrac12}")+
    r"<p><b>b.</b></p>"+
    A(r"\cos210^\circ&=-\cos30^\circ&&\text{quadrant 3, cos negative}",
      r"&=\boxed{-\tfrac{\sqrt3}{2}}")+
    r"<p><b>c.</b></p>"+
    A(r"\tan315^\circ&=-\tan45^\circ&&\text{quadrant 4, tan negative}",
      r"&=\boxed{-1}")),
 dict(id="d75q2",sec="15B",kind="drill",tech="CAS",q=r"In triangle \(ABC\), \(A=40^\circ\), \(B=65^\circ\) and \(a=12\). Find \(C\), \(b\) and \(c\), with lengths to two decimal places.",
  chk=[("12*sin(rad(65))/sin(rad(40))","16.92"),("12*sin(rad(75))/sin(rad(40))","18.03")],
  s=A(r"C&=180^\circ-40^\circ-65^\circ",
      r"&=\boxed{75^\circ}",
      r"b&=\frac{12\sin65^\circ}{\sin40^\circ}",
      r"&\approx\boxed{16.92}",
      r"c&=\frac{12\sin75^\circ}{\sin40^\circ}",
      r"&\approx\boxed{18.03}")),
 dict(id="d75q3",sec="15B",kind="drill",tech="CAS",q=r"In triangle \(ABC\), \(a=8\), \(b=10\) and \(A=35^\circ\). Find the possible values of \(B\), to one decimal place, and explain why there are two.",
  chk=[("deg(asin(10*sin(rad(35))/8))","45.8"),("180-deg(asin(10*sin(rad(35))/8))","134.2")],
  s=A(r"\sin B&=\frac{10\sin35^\circ}{8}",
      r"&\approx0.717",
      r"B&\approx\boxed{45.8^\circ\text{ or }134.2^\circ}")+
    r"<p>Both work because \(A+B<180^\circ\) in each case (\(35+134.2=169.2\)). The given angle is opposite the shorter given side, so this is the ambiguous case.</p>"),
 dict(id="d75q4",sec="15C",kind="drill",tech="TF",q=r"Cosine rule.",parts=[r"A triangle has \(a=7\), \(b=9\) and \(C=50^\circ\). Find \(c\) to one decimal place (calculator allowed for \(\cos50^\circ\)).",r"A triangle has sides 5, 7 and 8. Find the angle opposite the side of length 7 exactly."],
  chk=[("sqrt(130-126*cos(rad(50)))","7.0"),("(25+64-49)/Rational(80)","Rational(1,2)")],
  s=r"<p><b>a.</b></p>"+
    A(r" c^2&=49+81-2(7)(9)\cos50^\circ",
      r"&\approx49.0",
      r"c&\approx\boxed{7.0}")+
    r"<p><b>b.</b></p>"+
    A(r"\cos\theta&=\frac{5^2+8^2-7^2}{2(5)(8)}",
      r"&=\frac{40}{80}",
      r"&=\frac12",
      r"\theta&=\boxed{60^\circ}")),
 dict(id="d75q5",sec="15D",kind="drill",tech="TF",q=r"Areas of triangles.",parts=[r"Find the area of the triangle in question 4a, to two decimal places.",r"Find the exact area of the triangle with sides 5, 7 and 8."],
  chk=[("Rational(1,2)*7*9*sin(rad(50))","24.13"),("Rational(1,2)*5*8*sin(pi/3)","10*sqrt(3)")],
  s=r"<p>Use \(\text{Area}=\frac12ab\sin C\), where \(C\) is the angle between the two sides.</p>"+
    r"<p><b>a.</b></p>"+
    A(r"\text{Area}&=\tfrac12(7)(9)\sin50^\circ",
      r"&\approx\boxed{24.13}")+
    r"<p><b>b.</b></p>"+
    r"<p>First find the angle \(\theta\) between the sides \(5\) and \(8\), which is opposite the side \(7\).</p>"+
    A(r"\cos\theta&=\frac{5^2+8^2-7^2}{2(5)(8)}&&\text{cosine rule}",
      r"&=\frac{40}{80}",
      r"&=\tfrac12",
      r"\theta&=60^\circ",
      r"\text{Area}&=\tfrac12(5)(8)\sin60^\circ",
      r"&=20\times\tfrac{\sqrt3}{2}",
      r"&=\boxed{10\sqrt3}")),
 dict(id="d75q6",sec="15E",kind="drill",tech="TF",q=r"A circle has radius 10 cm. A sector has angle 1.2 radians.",parts=[r"Find the arc length.",r"Find the area of the sector.",r"Find the area of the minor segment, to one decimal place."],
  chk=[("10*1.2","12"),("Rational(1,2)*100*1.2","60"),("60-50*sin(1.2)","13.4")],
  s=r"<p><b>a.</b></p>"+
    A(r"\ell&=r\theta=\boxed{12\text{ cm}}")+
    r"<p><b>b.</b></p>"+
    A(r" A&=\tfrac12r^2\theta",
      r"&=\boxed{60\text{ cm}^2}")+
    r"<p><b>c.</b></p>"+
    A(r"60-\tfrac12(10^2)\sin1.2&\approx\boxed{13.4\text{ cm}^2}")),
 dict(id="d75q7",sec="15F",kind="worded",tech="TF",q=r"A ship sails 30 km on a bearing of 060°, then 40 km on a bearing of 150°.",parts=[r"Show that the turn between the two legs makes a right angle at the second point.",r"Find the distance from the start.",r"Find the bearing of the ship from its start, to the nearest degree."],
  chk=[("sqrt(30**2+40**2)","50"),("round(60+deg(atan(Rational(40,30))))","113")],
  s=r"<p><b>a.</b></p>"+
    r"<p>The second leg is \(150^\circ-60^\circ=90^\circ\) clockwise of the first, so the angle at the turning point is \(90^\circ\).</p>"+
    r"<p><b>b.</b></p>"+
    A(r" d&=\sqrt{30^2+40^2}",
      r"&=\boxed{50\text{ km}}")+
    r"<p><b>c.</b></p>"+
    A(r"\angle&=\tan^{-1}\tfrac{40}{30}",
      r"&\approx53.1^\circ",
      r"\text{bearing}&\approx60^\circ+53.1^\circ",
      r"&=\boxed{113^\circ}")),
 dict(id="d75q8",sec="15F",kind="worded",tech="CAS",q=r"From point P the angle of elevation of the top of a tower is 32°. After walking 50 m straight towards the tower, the angle of elevation is 48°. Find the height of the tower to one decimal place.",
  chk=[("50*sin(rad(32))*sin(rad(48))/sin(rad(16))","71.4")],
  s=r"<p>Let Q be the second point and T the top. In triangle PQT, \(\angle QPT=32^\circ\), \(\angle PQT=180^\circ-48^\circ=132^\circ\), so \(\angle PTQ=16^\circ\).</p>"+
    A(r"QT&=\frac{50\sin32^\circ}{\sin16^\circ}",
      r"h&=QT\sin48^\circ",
      r"&=\frac{50\sin32^\circ\sin48^\circ}{\sin16^\circ}",
      r"&\approx\boxed{71.4\text{ m}}")),
 dict(id="d75q9",sec="15G",kind="drill",tech="TF",q=r"A cuboid measures 6 cm by 4 cm by 3 cm (height).",parts=[r"Find the length of a space diagonal, exactly.",r"Find the angle the space diagonal makes with the base, to one decimal place."],
  chk=[("sqrt(36+16+9)","sqrt(61)"),("deg(atan(3/sqrt(52)))","22.6")],
  s=A(r"\text{base diagonal}&=\sqrt{36+16}",
      r"&=\sqrt{52}")+
    r"<p><b>a.</b></p>"+
    A(r"\text{space diagonal}&=\sqrt{52+9}",
      r"&=\boxed{\sqrt{61}\text{ cm}}")+
    r"<p><b>b.</b></p>"+
    A(r"\tan\theta&=\frac{3}{\sqrt{52}}",
      r"\theta&\approx\boxed{22.6^\circ}")),
 dict(id="d75q10",sec="Mixed",kind="mc",tech="TF",q=r"The area of a triangle with sides 6 and 8 and included angle 150° is",opts=[r"\(12\)",r"\(12\sqrt3\)",r"\(24\)",r"\(24\sqrt3\)",r"\(48\)"],chk=[("Rational(1,2)*6*8*sin(rad(150))","12")],
  s=A(r"\text{Area}&=\tfrac12ab\sin C",
      r"&=\tfrac12(6)(8)\sin150^\circ",
      r"&=24\times\tfrac12",
      r"&=12")+
    r"<p>\(\boxed{\text{A}}\)</p>"),
 dict(id="d75q11",sec="Mixed",kind="mc",tech="TF",q=r"In triangle \(ABC\), \(A=30^\circ\), \(a=5\) and \(b=8\). The number of possible triangles is",opts=[r"\(0\)",r"\(1\)",r"\(2\)",r"\(3\)",r"infinitely many"],chk=[("8*sin(rad(30))<5<8","True")],
  s=r"<p>This is the ambiguous case. Compare \(a\) with the height \(b\sin A\).</p>"+
    A(r"b\sin A&=8\sin30^\circ",
      r"&=4",
      r"4&\lt5\lt8&&\text{$b\sin A\lt a\lt b$}")+
    r"<p>\(a\) is longer than the height but shorter than \(b\), so there are two triangles.</p>"+
    r"<p>\(\boxed{\text{C}}\)</p>"),
 dict(id="d75q12",sec="Mixed",kind="ext",tech="CAS",min=18,q=r"A triangular paddock \(ABC\) has \(AB=120\) m, \(BC=90\) m and \(\angle ABC=110^\circ\).",
  parts=[r"Find \(AC\) to one decimal place.",r"Find the area of the paddock to the nearest square metre.",r"Find \(\angle BAC\) to one decimal place.",r"Find the shortest distance from \(B\) to the fence \(AC\), to one decimal place."],
  chk=[("sqrt(120**2+90**2-2*120*90*cos(rad(110)))","172.9"),("round(Rational(1,2)*120*90*sin(rad(110)))","5074"),("deg(asin(90*sin(rad(110))/sqrt(120**2+90**2-2*120*90*cos(rad(110)))))","29.3"),("120*90*sin(rad(110))/sqrt(120**2+90**2-2*120*90*cos(rad(110)))","58.7")],
  s=r"<p><b>a.</b></p>"+
    r"<p>Two sides and the included angle are known, so use the cosine rule.</p>"+
    A(r"AC^2&=120^2+90^2-2(120)(90)\cos110^\circ",
      r"&\approx29\,887.6",
      r"AC&\approx\boxed{172.9\text{ m}}")+
    r"<p><b>b.</b></p>"+
    A(r"\text{area}&=\tfrac12(120)(90)\sin110^\circ",
      r"&\approx\boxed{5074\text{ m}^2}")+
    r"<p><b>c.</b></p>"+
    r"<p>Use the sine rule.</p>"+
    A(r"\frac{\sin A}{BC}&=\frac{\sin B}{AC}",
      r"\sin A&=\frac{90\sin110^\circ}{172.88}",
      r"A&\approx\boxed{29.3^\circ}&&\text{$A$ is acute, as $B$ is obtuse}")+
    r"<p><b>d.</b></p>"+
    r"<p>The shortest distance \(d\) is the height of the triangle when \(AC\) is the base.</p>"+
    A(r"\text{area}&=\tfrac12\times AC\times d",
      r"d&=\frac{2\times\text{area}}{AC}",
      r"&\approx\frac{2\times5074}{172.88}",
      r"&\approx\boxed{58.7\text{ m}}")),
]))

# ---------------- Chapter 16: Trigonometric identities ----------------
X.append(dict(ch=16, focus="Extra exam-style practice on Chapter 16: reciprocal functions and Pythagorean identities, compound and double angle formulas, a cos x + b sin x, and sum–product identities.", qs=[
 dict(id="d76q1",sec="16A",kind="drill",tech="TF",q=r"Given \(\tan x=\tfrac34\) and \(\pi<x<\tfrac{3\pi}{2}\), find the exact values of \(\sin x\), \(\cos x\), \(\sec x\) and \(\operatorname{cosec}x\).",
  chk=[("Rational(-3,5)/Rational(-4,5)","Rational(3,4)"),("Rational(3,5)**2+Rational(4,5)**2","1")],
  s=r"<p>A 3–4–5 triangle gives the sizes; in quadrant 3 both sine and cosine are negative.</p>"+
    A(r"\sin x&=\boxed{-\tfrac35}",
      r"\cos x&=\boxed{-\tfrac45}",
      r"\sec x&=\boxed{-\tfrac54}",
      r"\operatorname{cosec}x&=\boxed{-\tfrac53}")),
 dict(id="d76q2",sec="16A",kind="proof",tech="TF",min=8,q=r"Prove each identity.",parts=[r"\((1+\tan^2x)\cos^2x=1\)",r"\(\sec x-\cos x=\sin x\tan x\)"],
  chk=[("simplify((1+tan(x)**2)*cos(x)**2)","1"),("simplify(1/cos(x)-cos(x)-sin(x)*tan(x))","0")],
  s=r"<p><b>a.</b></p>"+
    A(r"\text{LHS}&=\sec^2x\cos^2x",
      r"&=\frac{1}{\cos^2x}\cos^2x",
      r"&=1",
      r"&=\text{RHS}")+
    r"<p><b>b.</b></p>"+
    A(r"\text{LHS}&=\frac1{\cos x}-\cos x",
      r"&=\frac{1-\cos^2x}{\cos x}",
      r"&=\frac{\sin^2x}{\cos x}",
      r"&=\sin x\cdot\frac{\sin x}{\cos x}",
      r"&=\sin x\tan x",
      r"&=\text{RHS}")),
 dict(id="d76q3",sec="16B",kind="drill",tech="TF",q=r"Use compound angle formulas to find exact values.",parts=[r"\(\cos75^\circ\)",r"\(\tan15^\circ\)",r"\(\sin105^\circ\)"],
  chk=[("cos(rad(75))","(sqrt(6)-sqrt(2))/4"),("tan(rad(15))","2-sqrt(3)"),("sin(rad(105))","(sqrt(6)+sqrt(2))/4")],
  s=r"<p><b>a.</b></p>"+
    A(r"\cos75^\circ&=\cos(45^\circ+30^\circ)",
      r"&=\cos45^\circ\cos30^\circ-\sin45^\circ\sin30^\circ&&\text{sum formula}",
      r"&=\tfrac{\sqrt2}2\cdot\tfrac{\sqrt3}2-\tfrac{\sqrt2}2\cdot\tfrac12",
      r"&=\boxed{\tfrac{\sqrt6-\sqrt2}{4}}")+
    r"<p><b>b.</b></p>"+
    A(r"\tan15^\circ&=\tan(45^\circ-30^\circ)",
      r"&=\frac{\tan45^\circ-\tan30^\circ}{1+\tan45^\circ\tan30^\circ}&&\text{difference formula}",
      r"&=\frac{1-\frac1{\sqrt3}}{1+\frac1{\sqrt3}}",
      r"&=\frac{\sqrt3-1}{\sqrt3+1}&&\text{multiply top and bottom by $\sqrt3$}",
      r"&=\frac{(\sqrt3-1)^2}{3-1}&&\text{rationalise}",
      r"&=\frac{4-2\sqrt3}2",
      r"&=\boxed{2-\sqrt3}")+
    r"<p><b>c.</b></p>"+
    A(r"\sin105^\circ&=\sin(60^\circ+45^\circ)",
      r"&=\sin60^\circ\cos45^\circ+\cos60^\circ\sin45^\circ&&\text{sum formula}",
      r"&=\tfrac{\sqrt3}2\cdot\tfrac{\sqrt2}2+\tfrac12\cdot\tfrac{\sqrt2}2",
      r"&=\boxed{\tfrac{\sqrt6+\sqrt2}{4}}")),
 dict(id="d76q4",sec="16B",kind="drill",tech="TF",q=r"\(A\) and \(B\) are acute with \(\sin A=\tfrac35\) and \(\cos B=\tfrac5{13}\). Find exactly:",parts=[r"\(\sin(A+B)\)",r"\(\cos2A\)",r"\(\tan2A\)"],
  chk=[("Rational(3,5)*Rational(5,13)+Rational(4,5)*Rational(12,13)","Rational(63,65)"),("1-2*Rational(9,25)","Rational(7,25)"),("2*Rational(3,4)/(1-Rational(9,16))","Rational(24,7)")],
  s=r"<p>Both angles are acute, so every ratio is positive.</p>"+
    A(r"\cos A&=\sqrt{1-\tfrac9{25}}",
      r"&=\tfrac45",
      r"\sin B&=\sqrt{1-\tfrac{25}{169}}",
      r"&=\tfrac{12}{13}")+
    r"<p><b>a.</b></p>"+
    A(r"\sin(A+B)&=\sin A\cos B+\cos A\sin B&&\text{sum formula}",
      r"&=\tfrac35\cdot\tfrac5{13}+\tfrac45\cdot\tfrac{12}{13}",
      r"&=\tfrac{15+48}{65}",
      r"&=\boxed{\tfrac{63}{65}}")+
    r"<p><b>b.</b></p>"+
    A(r"\cos2A&=1-2\sin^2A&&\text{double angle formula}",
      r"&=1-\tfrac{18}{25}",
      r"&=\boxed{\tfrac7{25}}")+
    r"<p><b>c.</b></p>"+
    A(r"\tan A&=\frac{\sin A}{\cos A}",
      r"&=\tfrac34",
      r"\tan2A&=\frac{2\tan A}{1-\tan^2A}&&\text{double angle formula}",
      r"&=\frac{2\cdot\frac34}{1-\frac9{16}}",
      r"&=\frac{\frac32}{\frac7{16}}",
      r"&=\boxed{\tfrac{24}{7}}")),
 dict(id="d76q5",sec="16B",kind="drill",tech="TF",q=r"Solve \(\cos2x=\sin x\) for \(x\in[0,2\pi]\).",
  chk=[("[cos(2*v)-sin(v) for v in (pi/6,5*pi/6,3*pi/2)]","[0,0,0]")],
  s=r"<p>Write everything in terms of \(\sin x\).</p>"+
    A(r"1-2\sin^2x&=\sin x&&\text{double angle formula}",
      r"2\sin^2x+\sin x-1&=0",
      r"(2\sin x-1)(\sin x+1)&=0",
      r"\sin x&=\tfrac12",
      r"x&=\tfrac\pi6,\ \tfrac{5\pi}6&&\text{Q1 and Q2}")+
    r"<p>or</p>"+
    A(r"\sin x&=-1",
      r"x&=\tfrac{3\pi}2")+
    r"<p>\(\boxed{x=\tfrac\pi6,\ \tfrac{5\pi}6,\ \tfrac{3\pi}2}\)</p>"),
 dict(id="d76q6",sec="16C",kind="drill",tech="TF",q=r"Consider \(f(x)=\sqrt3\sin x+\cos x\).",parts=[r"Write \(f(x)\) in the form \(R\sin(x+\alpha)\) with \(R>0\), \(0<\alpha<\tfrac\pi2\).",r"State the maximum value and the first positive \(x\) where it occurs.",r"Solve \(f(x)=1\) for \(x\in[0,2\pi]\)."],
  chk=[("expand_trig(2*sin(x+pi/6))","sqrt(3)*sin(x)+cos(x)"),("[sqrt(3)*sin(v)+cos(v) for v in (0,2*pi/3,2*pi)]","[1,1,1]")],
  s=r"<p><b>a.</b></p>"+
    A(r"R\sin(x+\alpha)&=R\cos\alpha\sin x+R\sin\alpha\cos x&&\text{sum formula}")+
    r"<p>Match this with \(\sqrt3\sin x+\cos x\).</p>"+
    A(r"R\cos\alpha&=\sqrt3",
      r"R\sin\alpha&=1",
      r"R&=\sqrt{(\sqrt3)^2+1^2}",
      r"&=2",
      r"\tan\alpha&=\tfrac1{\sqrt3}",
      r"\alpha&=\tfrac\pi6",
      r"f(x)&=\boxed{2\sin\!\left(x+\tfrac\pi6\right)}")+
    r"<p><b>b.</b></p>"+
    r"<p>Sine has a maximum of \(1\), so the maximum of \(f\) is \(\boxed{2}\). It first occurs when:</p>"+
    A(r"x+\tfrac\pi6&=\tfrac\pi2",
      r"x&=\boxed{\tfrac\pi3}")+
    r"<p><b>c.</b></p>"+
    A(r"2\sin\left(x+\tfrac\pi6\right)&=1",
      r"\sin\left(x+\tfrac\pi6\right)&=\tfrac12")+
    r"<p>For \(x\in[0,2\pi]\), \(x+\tfrac\pi6\in\left[\tfrac\pi6,\tfrac{13\pi}6\right]\).</p>"+
    A(r"x+\tfrac\pi6&=\tfrac\pi6,\ \tfrac{5\pi}6,\ \tfrac{13\pi}6",
      r"x&=\boxed{0,\ \tfrac{2\pi}3,\ 2\pi}")),
 dict(id="d76q7",sec="16D",kind="drill",tech="TF",q=r"Sums and products.",parts=[r"Write \(\sin5x+\sin x\) as a product.",r"Hence solve \(\sin5x+\sin x=0\) for \(x\in[0,\pi]\)."],
  chk=[("simplify(2*sin(3*x)*cos(2*x)-sin(5*x)-sin(x))","0"),("[sin(5*v)+sin(v) for v in (0,pi/4,pi/3,2*pi/3,3*pi/4,pi)]","[0,0,0,0,0,0]")],
  s=r"<p><b>a.</b></p>"+
    A(r"\sin A+\sin B&=2\sin\tfrac{A+B}2\cos\tfrac{A-B}2&&\text{sum to product}",
      r"\sin5x+\sin x&=2\sin\tfrac{6x}2\cos\tfrac{4x}2",
      r"&=\boxed{2\sin3x\cos2x}")+
    r"<p><b>b.</b></p>"+
    A(r"2\sin3x\cos2x&=0",
      r"\sin3x&=0&&\text{$3x\in[0,3\pi]$}",
      r"3x&=0,\ \pi,\ 2\pi,\ 3\pi",
      r"x&=0,\ \tfrac\pi3,\ \tfrac{2\pi}3,\ \pi")+
    r"<p>or</p>"+
    A(r"\cos2x&=0&&\text{$2x\in[0,2\pi]$}",
      r"2x&=\tfrac\pi2,\ \tfrac{3\pi}2",
      r"x&=\tfrac\pi4,\ \tfrac{3\pi}4")+
    r"<p>\(\boxed{x=0,\ \tfrac\pi4,\ \tfrac\pi3,\ \tfrac{2\pi}3,\ \tfrac{3\pi}4,\ \pi}\)</p>"),
 dict(id="d76q8",sec="16B",kind="proof",tech="TF",q=r"Prove that \(\sin3x=3\sin x-4\sin^3x\).",chk=[("simplify(expand_trig(sin(3*x))-(3*sin(x)-4*sin(x)**3))","0")],
  s=A(r"\text{LHS}&=\sin(2x+x)",
      r"&=\sin2x\cos x+\cos2x\sin x&&\text{sum formula}",
      r"&=2\sin x\cos^2x+(1-2\sin^2x)\sin x&&\text{double angle formulas}",
      r"&=2\sin x(1-\sin^2x)+\sin x-2\sin^3x&&\text{$\cos^2x=1-\sin^2x$}",
      r"&=2\sin x-2\sin^3x+\sin x-2\sin^3x",
      r"&=3\sin x-4\sin^3x",
      r"&=\text{RHS}")+
    r"<p>as required. \(\blacksquare\)</p>"),
 dict(id="d76q9",sec="Mixed",kind="mc",tech="TF",q=r"\(\dfrac{\sin^2x}{1+\cos x}\) simplifies to",opts=[r"\(1+\cos x\)",r"\(1-\cos x\)",r"\(\sin x\)",r"\(\cos x-1\)",r"\(\tan x\)"],chk=[("simplify(sin(x)**2/(1+cos(x))-(1-cos(x)))","0")],
  s=A(r"\frac{\sin^2x}{1+\cos x}&=\frac{1-\cos^2x}{1+\cos x}&&\text{Pythagorean identity}",
      r"&=\frac{(1-\cos x)(1+\cos x)}{1+\cos x}",
      r"&=1-\cos x")+
    r"<p>\(\boxed{\text{B}}\)</p>"),
 dict(id="d76q10",sec="Mixed",kind="mc",tech="TF",q=r"The maximum value of \(3\cos x-4\sin x\) is",opts=[r"\(1\)",r"\(3\)",r"\(4\)",r"\(5\)",r"\(7\)"],chk=[("sqrt(3**2+4**2)","5")],
  s=r"<p>Write the expression as \(R\cos(x+\alpha)\). Its maximum value is \(R\).</p>"+
    A(r"R&=\sqrt{3^2+(-4)^2}",
      r"&=\sqrt{25}",
      r"&=5")+
    r"<p>\(\boxed{\text{D}}\)</p>"),
 dict(id="d76q11",sec="Mixed",kind="mc",tech="TF",q=r"\(\cos^4x-\sin^4x\) is equal to",opts=[r"\(1\)",r"\(\cos2x\)",r"\(\sin2x\)",r"\(\cos^22x\)",r"\(1-2\sin^2x\cos^2x\)"],chk=[("simplify(cos(x)**4-sin(x)**4-cos(2*x))","0")],
  s=A(r"\cos^4x-\sin^4x&=(\cos^2x-\sin^2x)(\cos^2x+\sin^2x)&&\text{difference of two squares}",
      r"&=\cos2x\times1",
      r"&=\cos2x")+
    r"<p>\(\boxed{\text{B}}\)</p>"),
 dict(id="d76q12",sec="Mixed",kind="ext",tech="CAS",min=18,q=r"Let \(g(x)=5\cos x+12\sin x\).",
  parts=[r"Write \(g(x)\) as \(R\cos(x-\alpha)\), with \(R>0\) and \(\alpha\) in radians to three decimal places.",r"State the maximum and minimum values of \(g\).",r"Solve \(g(x)=6.5\) for \(x\in[0,2\pi]\), to three decimal places.",r"Find the range of \(h(x)=\dfrac{1}{g(x)+15}\)."],
  chk=[("atan(Rational(12,5))","1.176"),("atan(Rational(12,5))+pi/3","2.223"),("atan(Rational(12,5))-pi/3","0.129")],
  s=A(r"R\cos(x-\alpha)&=R\cos\alpha\cos x+R\sin\alpha\sin x",
      r"R\cos\alpha=5,\ R\sin\alpha&=12",
      r"R&=13,\ \tan\alpha=\tfrac{12}{5}")+
    r"<p><b>a.</b></p>"+
    A(r" g(x)&=\boxed{13\cos(x-1.176)}")+
    r"<p><b>b.</b></p>"+
    r"<p>Maximum \(\boxed{13}\), minimum \(\boxed{-13}\).</p>"+
    r"<p><b>c.</b></p>"+
    A(r"\cos(x-\alpha)&=\tfrac12",
      r"x-\alpha&=\pm\tfrac\pi3",
      r"x&=\boxed{0.129\text{ or }2.223}")+
    r"<p><b>d.</b></p>"+
    r"<p>\(g(x)+15\) takes every value in \([2,28]\), so \(h\) has range \(\boxed{\left[\tfrac1{28},\tfrac12\right]}\).</p>"),
]))

# ---------------- Chapter 17: Graphing functions and relations ----------------
_card = PLOT([lambda t: 1 + math.cos(t)], (0, 2 * math.pi), (-2.2, 2.2), polar=True, w=220, h=220)
X.append(dict(ch=17, focus="Extra exam-style practice on Chapter 17: inverse circular, reciprocal and modulus functions, loci and conics, parametric equations and polar coordinates.", qs=[
 dict(id="d77q1",sec="17A",kind="drill",tech="TF",q=r"Find exact values.",parts=[r"\(\sin^{-1}\!\left(-\tfrac12\right)\)",r"\(\cos^{-1}\!\left(-\tfrac{\sqrt3}2\right)\)",r"\(\tan^{-1}\sqrt3\)",r"\(\cos\!\left(\sin^{-1}\tfrac35\right)\)"],
  chk=[("asin(-Rational(1,2))","-pi/6"),("acos(-sqrt(3)/2)","5*pi/6"),("atan(sqrt(3))","pi/3"),("cos(asin(Rational(3,5)))","Rational(4,5)")],
  s=r"<p><b>a.</b></p>"+
    A(r"&\ \boxed{-\tfrac\pi6}")+
    r"<p><b>b.</b></p>"+
    A(r"&\ \boxed{\tfrac{5\pi}6}&&\text{range of }\cos^{-1}\text{ is }[0,\pi]")+
    r"<p><b>c.</b></p>"+
    A(r"&\ \boxed{\tfrac\pi3}")+
    r"<p><b>d.</b></p>"+
    A(r"&\ \sqrt{1-\tfrac9{25}}=\boxed{\tfrac45}&&\text{angle is acute}")),
 dict(id="d77q2",chk=[("[2*acos(0-1), 2*acos(2-1)]","[2*pi,0]")],sec="17A",kind="drill",tech="TF",q=r"State the maximal domain and the range of \(y=2\cos^{-1}(x-1)\).",
  s=r"<p>For the domain, the input of \(\cos^{-1}\) must be in \([-1,1]\).</p>"+
    A(r"-1\le x-1&\le1",
      r"0\le x&\le2")+
    r"<p>\(\boxed{\text{domain }[0,2]}\)</p>"+
    r"<p>For the range, start with the range of \(\cos^{-1}\).</p>"+
    A(r"0\le\cos^{-1}(x-1)&\le\pi",
      r"0\le2\cos^{-1}(x-1)&\le2\pi")+
    r"<p>\(\boxed{\text{range }[0,2\pi]}\)</p>"),
 dict(id="d77q3",sec="17B",kind="drill",tech="TF",q=r"Let \(f(x)=x^2-4\). Describe the graph of \(y=\dfrac1{f(x)}\): give its asymptotes and its turning point.",
  chk=[("1/(0**2-4)","-Rational(1,4)")],
  s=r"<p>Vertical asymptotes where \(f(x)=0\): \(\boxed{x=\pm2}\). As \(x\to\pm\infty\), \(f\to\infty\) so \(\tfrac1f\to0\): horizontal asymptote \(\boxed{y=0}\).</p>"+
    r"<p>\(f\) has a minimum at \((0,-4)\), so \(\tfrac1f\) has a local maximum at \(\boxed{(0,-\tfrac14)}\). Between \(-2\) and \(2\) the graph is below the axis; outside it is above.</p>"),
 dict(id="d77q4",sec="17D",kind="drill",tech="TF",q=r"Solve.",parts=[r"\(|2x-3|=5\)",r"\(|x-1|<3\)",r"\(|x+2|=|x-4|\)"],
  chk=[("[abs(2*v-3) for v in (4,-1)]","[5,5]"),("abs(1+2)-abs(1-4)","0")],
  s=r"<p><b>a.</b></p>"+
    A(r"2x-3&=5",
      r"x&=4")+
    r"<p>or</p>"+
    A(r"2x-3&=-5",
      r"x&=-1")+
    r"<p>\(\boxed{x=4\text{ or }x=-1}\)</p>"+
    r"<p><b>b.</b></p>"+
    r"<p>\(|A|\lt3\) means \(-3\lt A\lt3\).</p>"+
    A(r"-3&\lt x-1\lt3",
      r"&\boxed{-2<x<4}&&\text{add $1$}")+
    r"<p><b>c.</b></p>"+
    r"<p>Either the two expressions are equal, or one is the negative of the other.</p>"+
    A(r"x+2&=x-4")+
    r"<p>The \(x\) terms cancel, leaving \(2\) on one side and \(-4\) on the other, so there's no solution here.</p>"+
    r"<p>or</p>"+
    A(r"x+2&=-(x-4)",
      r"2x&=2",
      r"&\boxed{x=1}")+
    r"<p>This fits: \(x=1\) is halfway between \(-2\) and \(4\).</p>"),
 dict(id="d77q5",sec="17F",kind="drill",tech="TF",q=r"Find the Cartesian equation of the locus of points that are equidistant from the point \((0,2)\) and the line \(y=-2\). Name the curve.",
  chk=[("expand(x**2+(y-2)**2-(y+2)**2)","x**2-8*y")],
  s=r"<p>Let \(P(x,y)\) be a point on the locus.</p>"+
    A(r"\sqrt{x^2+(y-2)^2}&=|y+2|&&\text{equal distances}",
      r"x^2+(y-2)^2&=(y+2)^2&&\text{square both sides}",
      r"x^2+y^2-4y+4&=y^2+4y+4",
      r"&\boxed{x^2=8y}")+
    r"<p>It's a parabola with focus \((0,2)\) and directrix \(y=-2\).</p>"),
 dict(id="d77q6",chk=[("[(Integer(X)-1)**2/9+(Integer(Y)+2)**2/4 for X,Y in [(-2,-2),(4,-2),(1,-4),(1,0)]]","[1,1,1,1]")],sec="17G",kind="drill",tech="TF",q=r"For the ellipse \(\dfrac{(x-1)^2}{9}+\dfrac{(y+2)^2}{4}=1\), give the centre, the lengths of the semi-axes, and the four points at the ends of the axes.",
  s=r"<p>Compare with \(\dfrac{(x-h)^2}{a^2}+\dfrac{(y-k)^2}{b^2}=1\).</p>"+
    r"<p>Centre: \(\boxed{(1,-2)}\)</p>"+
    A(r"a&=\sqrt9",
      r"&=\boxed{3}&&\text{horizontal semi-axis}",
      r"b&=\sqrt4",
      r"&=\boxed{2}&&\text{vertical semi-axis}")+
    r"<p>For the ends of the axes, move \(3\) left and right of the centre, then \(2\) up and down.</p>"+
    A(r"(1\pm3,-2)&:\ (-2,-2),\ (4,-2)",
      r"(1,-2\pm2)&:\ (1,-4),\ (1,0)")),
 dict(id="d77q7",chk=[("solve(m**2/16-1,m)","[-4,4]"),("limit(sqrt(9*(x**2/16-1))/x,x,oo)","Rational(3,4)")],sec="17H",kind="drill",tech="TF",q=r"For the hyperbola \(\dfrac{x^2}{16}-\dfrac{y^2}{9}=1\), find the \(x\)-intercepts and the equations of the asymptotes.",
  s=r"<p>For the \(x\)-intercepts, let \(y=0\).</p>"+
    A(r"\frac{x^2}{16}&=1",
      r"x^2&=16",
      r"&\boxed{x=\pm4}")+
    r"<p>Compare with \(\dfrac{x^2}{a^2}-\dfrac{y^2}{b^2}=1\): \(a=4\) and \(b=3\).</p>"+
    A(r"y&=\pm\tfrac bax&&\text{asymptotes}",
      r"&\boxed{y=\pm\tfrac34x}")),
 dict(id="d77q8",sec="17I",kind="drill",tech="TF",q=r"Find the Cartesian equation of each curve.",parts=[r"\(x=2\cos t,\ y=3\sin t\)",r"\(x=t+1,\ y=t^2\)"],
  chk=[("simplify((2*cos(t))**2/4+(3*sin(t))**2/9)","1"),("((t+1)-1)**2","t**2")],
  s=r"<p><b>a.</b></p>"+
    A(r"\cos t&=\tfrac x2",
      r"\sin t&=\tfrac y3",
      r"\cos^2t+\sin^2t&=1&&\text{Pythagorean identity}",
      r"\left(\tfrac x2\right)^2+\left(\tfrac y3\right)^2&=1",
      r"&\boxed{\frac{x^2}{4}+\frac{y^2}{9}=1}")+
    r"<p><b>b.</b></p>"+
    A(r"t&=x-1&&\text{make $t$ the subject}",
      r"y&=t^2",
      r"&\boxed{y=(x-1)^2}")),
 dict(id="d77q9",sec="17J",kind="drill",tech="TF",q=r"Polar coordinates.",parts=[r"Convert \(\left[2,\tfrac{2\pi}3\right]\) to Cartesian form.",r"Convert \((-3,3)\) to polar form with \(r>0\), \(\theta\in(-\pi,\pi]\).",r"Find the Cartesian equation of \(r=4\cos\theta\) and describe the curve."],
  chk=[("2*cos(2*pi/3)","-1"),("2*sin(2*pi/3)","sqrt(3)"),("sqrt(9+9)","3*sqrt(2)")],
  s=r"<p><b>a.</b></p>"+
    A(r"(2\cos\tfrac{2\pi}3,\ 2\sin\tfrac{2\pi}3)&=\boxed{(-1,\sqrt3)}")+
    r"<p><b>b.</b></p>"+
    A(r" r=\sqrt{18}=3\sqrt2,\ \theta&=\tfrac{3\pi}4\ (\text{quadrant 2})",
      r"&\boxed{\left[3\sqrt2,\tfrac{3\pi}4\right]}")+
    r"<p><b>c.</b></p>"+
    A(r"r^2&=4r\cos\theta",
      r"x^2+y^2&=4x",
      r"(x-2)^2+y^2&=4")+
    r"<p>A circle, centre \((2,0)\), radius 2.</p>"),
 dict(id="d77q10",chk=[("[limit(atan(x),x,oo),limit(atan(m),m,-oo)]","[pi/2,-pi/2]")],sec="Mixed",kind="mc",tech="TF",q=r"The range of \(y=\tan^{-1}x\) is",opts=[r"\(\mathbb R\)",r"\([-\tfrac\pi2,\tfrac\pi2]\)",r"\((-\tfrac\pi2,\tfrac\pi2)\)",r"\([0,\pi]\)",r"\((0,\pi)\)"],
  s=r"<p>\(\tan^{-1}\) is the inverse of \(\tan\) restricted to \(\left(-\tfrac\pi2,\tfrac\pi2\right)\), so its range is that interval. The ends aren't included, because \(y=\pm\tfrac\pi2\) are asymptotes that the graph never reaches.</p>"+
    r"<p>\(\boxed{\text{C}}\)</p>"),
 dict(id="d77q11",sec="Mixed",kind="mc",tech="TF",q=r"The curve \(x=\sec t\), \(y=\tan t\) has Cartesian equation",opts=[r"\(x^2+y^2=1\)",r"\(x^2-y^2=1\)",r"\(y^2-x^2=1\)",r"\(y=x\)",r"\(xy=1\)"],chk=[("simplify(1/cos(t)**2-tan(t)**2)","1")],
  s=A(r"\sec^2t-\tan^2t&=1&&\text{from $1+\tan^2t=\sec^2t$}",
      r"x^2-y^2&=1")+
    r"<p>\(\boxed{\text{B}}\)</p>"),
 dict(id="d77q12",sec="Mixed",kind="ext",tech="TF",min=16,q=r"Consider the polar curve \(r=1+\cos\theta\), for \(\theta\in[0,2\pi]\).",
  parts=[r"Find \(r\) when \(\theta=0,\tfrac\pi2,\pi,\tfrac{3\pi}2\), and give the Cartesian coordinates of these points.",r"Find the greatest distance of the curve from the pole.",r"Show that the curve is symmetric about the \(x\)-axis.",r"Sketch the curve."],
  chk=[("[1+cos(v) for v in (0,pi/2,pi,3*pi/2)]","[2,1,0,1]")],
  s=r"<p><b>a.</b></p>"+
    r"<p>Use \(x=r\cos\theta\) and \(y=r\sin\theta\).</p>"+
    A(r"\theta=0:\ r&=1+1",
      r"&=2&&\text{point $(2,0)$}",
      r"\theta=\tfrac\pi2:\ r&=1+0",
      r"&=1&&\text{point $(0,1)$}",
      r"\theta=\pi:\ r&=1-1",
      r"&=0&&\text{the origin}",
      r"\theta=\tfrac{3\pi}2:\ r&=1+0",
      r"&=1&&\text{point $(0,-1)$}")+
    r"<p><b>b.</b></p>"+
    A(r"\cos\theta&\le1",
      r"1+\cos\theta&\le2")+
    r"<p>\(r=2\) when \(\theta=0\), so the greatest distance is \(\boxed{2}\).</p>"+
    r"<p><b>c.</b></p>"+
    r"<p>Replace \(\theta\) by \(-\theta\).</p>"+
    A(r"1+\cos(-\theta)&=1+\cos\theta&&\text{cos is even}",
      r"&=r")+
    r"<p>So if \([r,\theta]\) is on the curve, then \([r,-\theta]\) is too. That point is the reflection of \([r,\theta]\) in the \(x\)-axis, so the curve is symmetric about the \(x\)-axis, as required.</p>"+
    r"<p><b>d.</b></p>"+
    r"<p>It's a cardioid with its cusp at the origin, through the points from part a.</p>"+
    _card),
]))

# ---------------- Chapter 18: Complex numbers ----------------
X.append(dict(ch=18, focus="Extra exam-style practice on Chapter 18: arithmetic with complex numbers, conjugates, quadratic and polynomial equations, polar form, and regions of the complex plane.", qs=[
 dict(id="d78q1",sec="18B",kind="drill",tech="TF",q=r"Let \(z=3-2i\) and \(w=1+4i\). Find, in the form \(a+bi\):",parts=[r"\(z+w\)",r"\(zw\)",r"\(\dfrac zw\)"],
  chk=[("expand((3-2*I)*(1+4*I))","11+10*I"),("simplify((3-2*I)/(1+4*I))","(-5-14*I)/17")],
  s=r"<p><b>a.</b></p>"+
    A(r" z+w&=\boxed{4+2i}")+
    r"<p><b>b.</b></p>"+
    A(r" zw&=3+12i-2i-8i^2",
      r"&=\boxed{11+10i}")+
    r"<p><b>c.</b></p>"+
    A(r"\frac zw&=\frac{(3-2i)(1-4i)}{1+16}",
      r"&=\frac{3-12i-2i-8}{17}",
      r"&=\boxed{-\tfrac5{17}-\tfrac{14}{17}i}")),
 dict(id="d78q2",sec="18A",kind="drill",tech="TF",q=r"Powers of \(i\) and conjugates.",parts=[r"Simplify \(i^{2027}\).",r"Find \(z\) such that \(z+2\bar z=6-4i\)."],
  chk=[("I**2027","-I"),("(2+4*I)+2*(2-4*I)","6-4*I")],
  s=r"<p><b>a.</b></p>"+
    r"<p>The powers of \(i\) repeat every \(4\).</p>"+
    A(r"2027&=4\times506+3",
      r"i^{2027}&=(i^4)^{506}\times i^3",
      r"&=i^3",
      r"&=\boxed{-i}")+
    r"<p><b>b.</b></p>"+
    r"<p>Let \(z=a+bi\) with \(a,b\in\mathbb R\), so \(\bar z=a-bi\).</p>"+
    A(r"(a+bi)+2(a-bi)&=6-4i",
      r"3a-bi&=6-4i",
      r"3a&=6&&\text{real parts}",
      r"a&=2",
      r"-b&=-4&&\text{imaginary parts}",
      r"b&=4",
      r"&\boxed{z=2+4i}")),
 dict(id="d78q3",sec="18C",kind="drill",tech="TF",q=r"Argand diagrams.",parts=[r"Find \(|3-4i|\) and \(|(3-4i)^2|\).",r"Plot \(z=1+2i\), \(iz\) and \(i^2z\). What does multiplying by \(i\) do?"],
  chk=[("abs(3-4*I)","5"),("abs((3-4*I)**2)","25"),("expand(I*(1+2*I))","-2+I")],
  s=r"<p><b>a.</b></p>"+
    A(r"|3-4i|&=\sqrt{9+16}=\boxed{5}",
      r"|(3-4i)^2|&=5^2",
      r"&=\boxed{25}")+
    r"<p><b>b.</b></p>"+
    r"<p>\(iz=-2+i\) and \(i^2z=-1-2i\). Each multiplication by \(i\) rotates the point \(90^\circ\) anticlockwise about the origin.</p>"),
 dict(id="d78q4",sec="18D",kind="drill",tech="TF",q=r"Solve over \(\mathbb C\).",parts=[r"\(z^2-4z+13=0\)",r"\(z^2+9=0\)"],
  chk=[("expand((2+3*I)**2-4*(2+3*I)+13)","0")],
  s=r"<p><b>a.</b></p>"+
    r"<p>Use the quadratic formula.</p>"+
    A(r"z&=\frac{4\pm\sqrt{(-4)^2-4(1)(13)}}2",
      r"&=\frac{4\pm\sqrt{-36}}2",
      r"&=\frac{4\pm6i}2",
      r"&=\boxed{2\pm3i}")+
    r"<p><b>b.</b></p>"+
    A(r"z^2-(3i)^2&=0&&\text{$9=-(3i)^2$}",
      r"(z+3i)(z-3i)&=0",
      r"&\boxed{z=\pm3i}")),
 dict(id="d78q5",sec="18E",kind="drill",tech="TF",q=r"Polynomial equations.",parts=[r"Solve \(z^3-3z^2+4z-12=0\).",r"Given that \(1+i\) is a root of \(z^3-4z^2+6z-4=0\), find the other roots."],
  chk=[("expand((z-3)*(z**2+4))".replace("z","x"),"x**3-3*x**2+4*x-12"),("expand((x**2-2*x+2)*(x-2))","x**3-4*x**2+6*x-4")],
  s=r"<p><b>a.</b></p>"+
    A(r" z^2(z-3)+4(z-3)&=(z-3)(z^2+4)",
      r"&=0",
      r"&\boxed{z=3,\ \pm2i}")+
    r"<p><b>b.</b></p>"+
    r"<p>Real coefficients, so \(1-i\) is also a root, giving the factor \((z-1)^2+1=z^2-2z+2\).</p>"+
    A(r"z^3-4z^2+6z-4&=(z^2-2z+2)(z-2)",
      r"&\boxed{z=1\pm i,\ 2}")),
 dict(id="d78q6",sec="18F",kind="drill",tech="TF",q=r"Polar form.",parts=[r"Write \(-1+\sqrt3i\) in polar form.",r"Use polar form to find \((1+i)^8\)."],
  chk=[("abs(-1+sqrt(3)*I)","2"),("arg(-1+sqrt(3)*I)","2*pi/3"),("expand((1+I)**8)","16")],
  s=r"<p><b>a.</b></p>"+
    A(r"r&=\sqrt{(-1)^2+(\sqrt3)^2}",
      r"&=2")+
    r"<p>The point is in quadrant 2, with reference angle \(\tan^{-1}\sqrt3=\tfrac\pi3\).</p>"+
    A(r"\theta&=\pi-\tfrac\pi3",
      r"&=\tfrac{2\pi}3",
      r"&\boxed{2\operatorname{cis}\tfrac{2\pi}3}")+
    r"<p><b>b.</b></p>"+
    A(r"|1+i|&=\sqrt2",
      r"\operatorname{Arg}(1+i)&=\tfrac\pi4",
      r"1+i&=\sqrt2\operatorname{cis}\tfrac\pi4",
      r"(1+i)^8&=(\sqrt2)^8\operatorname{cis}\left(8\times\tfrac\pi4\right)&&\text{de Moivre's theorem}",
      r"&=16\operatorname{cis}2\pi",
      r"&=\boxed{16}")),
 dict(id="d78q7",sec="18F",kind="drill",tech="TF",q=r"Let \(z=2\operatorname{cis}\tfrac\pi3\) and \(w=3\operatorname{cis}\tfrac\pi6\). Find \(zw\) and \(\dfrac zw\) in polar form, and write \(zw\) in Cartesian form.",
  chk=[("simplify(2*exp(I*pi/3)*3*exp(I*pi/6))","6*I")],
  s=A(r"zw&=6\operatorname{cis}\left(\tfrac\pi3+\tfrac\pi6\right)",
      r"&=\boxed{6\operatorname{cis}\tfrac\pi2}",
      r"&=\boxed{6i}",
      r"\frac zw&=\boxed{\tfrac23\operatorname{cis}\tfrac\pi6}")),
 dict(id="d78q8",sec="18G",kind="drill",tech="TF",q=r"Describe each subset of the complex plane.",parts=[r"\(\{z:|z-2i|=3\}\)",r"\(\{z:\operatorname{Re}(z)\ge1\}\)",r"\(\{z:|z-1|=|z+i|\}\)"],
  chk=[("expand((x-1)**2+y**2-(x**2+(y+1)**2))","-2*x-2*y")],
  s=r"<p><b>a.</b></p>"+
    r"<p>The circle with centre \(2i\), that is \((0,2)\), and radius 3.</p>"+
    r"<p><b>b.</b></p>"+
    r"<p>The vertical line \(x=1\) and every point to its right.</p>"+
    r"<p><b>c.</b></p>"+
    A(r"(x-1)^2+y^2&=x^2+(y+1)^2",
      r"-2x&=2y",
      r"&\boxed{y=-x}")+
    r"<p>the perpendicular bisector of the points \(1\) and \(-i\).</p>"),
 dict(id="d78q9",sec="Mixed",kind="mc",tech="TF",q=r"The conjugate of \(\dfrac{2+i}{1-i}\) is",opts=[r"\(\dfrac{1+3i}{2}\)",r"\(\dfrac{1-3i}{2}\)",r"\(\dfrac{3-i}{2}\)",r"\(\dfrac{3+i}{2}\)",r"\(1-3i\)"],chk=[("conjugate(simplify((2+I)/(1-I)))","(1-3*I)/2")],
  s=A(r"\frac{2+i}{1-i}&=\frac{(2+i)(1+i)}{(1-i)(1+i)}&&\text{multiply by the conjugate}",
      r"&=\frac{2+2i+i+i^2}{2}",
      r"&=\frac{1+3i}2")+
    r"<p>The conjugate changes the sign of the imaginary part: \(\dfrac{1-3i}2\).</p>"+
    r"<p>\(\boxed{\text{B}}\)</p>"),
 dict(id="d78q10",sec="Mixed",kind="mc",tech="TF",q=r"\(\operatorname{Arg}(-2-2i)\) equals",opts=[r"\(\tfrac\pi4\)",r"\(\tfrac{3\pi}4\)",r"\(-\tfrac\pi4\)",r"\(-\tfrac{3\pi}4\)",r"\(\tfrac{5\pi}4\)"],chk=[("arg(-2-2*I)","-3*pi/4")],
  s=r"<p>\(-2-2i\) is in quadrant 3, with reference angle \(\tan^{-1}1=\tfrac\pi4\). The principal argument is in \((-\pi,\pi]\).</p>"+
    A(r"\operatorname{Arg}(-2-2i)&=-\left(\pi-\tfrac\pi4\right)",
      r"&=-\tfrac{3\pi}4")+
    r"<p>\(\boxed{\text{D}}\)</p>"),
 dict(id="d78q11",sec="Mixed",kind="mc",tech="TF",q=r"A quadratic with real coefficients has \(2-i\) as a root. The quadratic could be",opts=[r"\(z^2-4z+3\)",r"\(z^2+4z+5\)",r"\(z^2-4z+5\)",r"\(z^2-2z+5\)",r"\(z^2+5\)"],chk=[("expand((x-(2-I))*(x-(2+I)))","x**2-4*x+5")],
  s=r"<p>The coefficients are real, so the conjugate \(2+i\) is also a root.</p>"+
    A(r"(z-(2-i))(z-(2+i))&=((z-2)+i)((z-2)-i)",
      r"&=(z-2)^2-i^2",
      r"&=(z-2)^2+1",
      r"&=z^2-4z+5")+
    r"<p>\(\boxed{\text{C}}\)</p>"),
 dict(id="d78q12",sec="Mixed",kind="ext",tech="TF",min=16,q=r"Let \(P(z)=z^4+4\).",parts=[r"Show that \(z=1+i\) is a root.",r"Find all four roots.",r"Factorise \(P(z)\) into two real quadratic factors.",r"The roots are plotted on an Argand diagram. Find the area of the shape they form."],
  chk=[("expand((1+I)**4+4)","0"),("expand((x**2-2*x+2)*(x**2+2*x+2))","x**4+4")],
  s=r"<p><b>a.</b></p>"+
    A(r"(1+i)^2&=2i",
      r"(1+i)^4&=(2i)^2",
      r"&=-4",
      r"P(1+i)&=0")+
    r"<p><b>b.</b></p>"+
    r"<p>Real coefficients give \(1-i\). Also \(P(-z)=P(z)\), so \(-1\pm i\) are roots: \(\boxed{\pm1\pm i}\).</p>"+
    r"<p><b>c.</b></p>"+
    A(r" P(z)&=\boxed{(z^2-2z+2)(z^2+2z+2)}")+
    r"<p><b>d.</b></p>"+
    r"<p>A square with vertices \((\pm1,\pm1)\), side 2: area \(\boxed{4}\).</p>"),
]))

# ---------------- Chapter 20: Transformations of the plane ----------------
X.append(dict(ch=20, focus="Extra exam-style practice on Chapter 20: matrices of linear and geometric transformations, rotations and reflections, compositions, inverses, images of graphs, and area.", qs=[
 dict(id="d79q1",sec="20A",kind="drill",tech="TF",q=r"A linear transformation maps \((1,0)\) to \((2,1)\) and \((0,1)\) to \((-1,3)\).",parts=[r"Write its matrix.",r"Find the image of \((3,2)\)."],
  chk=[("Matrix([[2,-1],[1,3]])*Matrix([3,2])","Matrix([4,9])")],
  s=r"<p><b>a.</b></p>"+
    A(r" T&=\boxed{\begin{bmatrix}2&-1\\1&3\end{bmatrix}}&&\text{images of the basis vectors are the columns}")+
    r"<p><b>b.</b></p>"+
    A(r" T\begin{bmatrix}3\\2\end{bmatrix}&=\begin{bmatrix}4\\9\end{bmatrix}",
      r"&\boxed{(4,9)}")),
 dict(id="d79q2",chk=[("Matrix([[0,1],[1,0]])*Matrix([2,5])","Matrix([5,2])"),("Matrix([[3,0],[0,1]])*Matrix([2,5])","Matrix([6,5])"),("Matrix([[1,2],[0,1]])*Matrix([2,5])","Matrix([12,5])")],sec="20B",kind="drill",tech="TF",q=r"Write the matrix of each transformation.",parts=[r"Reflection in the line \(y=x\).",r"Dilation of factor 3 from the \(y\)-axis.",r"Shear of factor 2 parallel to the \(x\)-axis."],
  s=r"<p><b>a.</b></p>"+
    A(r"&\ \boxed{\begin{bmatrix}0&1\\1&0\end{bmatrix}}")+
    r"<p><b>b.</b></p>"+
    A(r"&\ \boxed{\begin{bmatrix}3&0\\0&1\end{bmatrix}}&&x\text{ values are tripled}")+
    r"<p><b>c.</b></p>"+
    A(r"&\ \boxed{\begin{bmatrix}1&2\\0&1\end{bmatrix}}&&(x,y)\to(x+2y,y)")),
 dict(id="d79q3",sec="20C",kind="drill",tech="TF",q=r"Rotations and reflections.",parts=[r"Write the matrix of the rotation of \(60^\circ\) anticlockwise about the origin, and find the image of \((2,0)\).",r"Write the matrix of the reflection in the line \(y=\tfrac{x}{\sqrt3}\)."],
  chk=[("Matrix([[cos(pi/3),-sin(pi/3)],[sin(pi/3),cos(pi/3)]])*Matrix([2,0])","Matrix([1,sqrt(3)])")],
  s=r"<p><b>a.</b></p>"+
    A(r"R&=\begin{bmatrix}\cos60^\circ&-\sin60^\circ\\\sin60^\circ&\cos60^\circ\end{bmatrix}",
      r"&=\begin{bmatrix}\tfrac12&-\tfrac{\sqrt3}2\\\tfrac{\sqrt3}2&\tfrac12\end{bmatrix}",
      r"R\begin{bmatrix}2\\0\end{bmatrix}&=\begin{bmatrix}1\\\sqrt3\end{bmatrix}",
      r"&\boxed{(1,\sqrt3)}")+
    r"<p><b>b.</b></p>"+
    r"<p>Find the angle \(\theta\) the line makes with the \(x\)-axis.</p>"+
    A(r"\tan\theta&=\tfrac1{\sqrt3}",
      r"\theta&=30^\circ")+
    r"<p>The reflection matrix uses \(2\theta=60^\circ\).</p>"+
    A(r"\begin{bmatrix}\cos60^\circ&\sin60^\circ\\\sin60^\circ&-\cos60^\circ\end{bmatrix}&=\boxed{\begin{bmatrix}\tfrac12&\tfrac{\sqrt3}2\\\tfrac{\sqrt3}2&-\tfrac12\end{bmatrix}}")),
 dict(id="d79q4",sec="20D",kind="drill",tech="TF",q=r"A reflection in the \(x\)-axis is followed by a rotation of \(90^\circ\) anticlockwise about the origin. Find the matrix of the combined transformation and describe it as a single transformation.",
  chk=[("Matrix([[0,-1],[1,0]])*Matrix([[1,0],[0,-1]])","Matrix([[0,1],[1,0]])")],
  s=A(r"RF&=\begin{bmatrix}0&-1\\1&0\end{bmatrix}\begin{bmatrix}1&0\\0&-1\end{bmatrix}",
      r"&=\begin{bmatrix}0&1\\1&0\end{bmatrix}")+
    r"<p>The rotation acts second, so it goes on the left. The result is \(\boxed{\text{reflection in }y=x}\).</p>"),
 dict(id="d79q5",sec="20E",kind="drill",tech="TF",q=r"Let \(T="+M([[2,1],[1,1]])+r"\). Find \(T^{-1}\) and the point whose image under \(T\) is \((5,3)\).",
  chk=[("Matrix([[2,1],[1,1]]).inv()*Matrix([5,3])","Matrix([2,1])")],
  s=A(r"T^{-1}&=\begin{bmatrix}1&-1\\-1&2\end{bmatrix}",
      r"T^{-1}\begin{bmatrix}5\\3\end{bmatrix}&=\begin{bmatrix}2\\1\end{bmatrix}",
      r"&\boxed{(2,1)}")),
 dict(id="d79q6",sec="20F",kind="drill",tech="TF",q=r"Images of graphs.",parts=[r"Find the image of the line \(y=2x+1\) under a dilation of factor 2 from the \(y\)-axis.",r"Find the image of \(y=x^2\) under \((x,y)\to(x+1,3y)\)."],
  chk=[("2*(x/2)+1","x+1"),("3*(x-1)**2","3*(x-1)**2")],
  s=r"<p><b>a.</b></p>"+
    A(r"x'=2x,\ y'&=y",
      r"x&=\tfrac{x'}2",
      r"y'&=2\cdot\tfrac{x'}2+1",
      r"&\boxed{y=x+1}")+
    r"<p><b>b.</b></p>"+
    A(r"x=x'-1,\ y&=\tfrac{y'}3",
      r"\tfrac{y'}3&=(x'-1)^2",
      r"&\boxed{y=3(x-1)^2}")),
 dict(id="d79q7",sec="20G",kind="drill",tech="TF",q=r"A triangle has area 5. Find the area of its image under \(T="+M([[3,1],[2,4]])+r"\).",chk=[("abs(Matrix([[3,1],[2,4]]).det())*5","50")],
  s=A(r"\det T&=(3)(4)-(1)(2)",
      r"&=10",
      r"\text{image area}&=|\det T|\times\text{original area}",
      r"&=10\times5",
      r"&=\boxed{50}")),
 dict(id="d79q8",sec="20H",kind="drill",tech="TF",q=r"Find a transformation of the form \((x,y)\to(x+a,by+c)\) that maps the graph of \(y=x^2\) onto \(y=2(x-3)^2+1\).",
  chk=[("2*((x+3)-3)**2+1","2*x**2+1")],
  s=r"<p>Dilate by factor 2 from the \(x\)-axis, then translate 3 right and 1 up:</p>"+
    A(r"&\boxed{(x,y)\to(x+3,\ 2y+1)}",
      r"\text{check: }y'=2y+1&=2x^2+1",
      r"&=2(x'-3)^2+1")),
 dict(id="d79q9",sec="Mixed",kind="mc",tech="TF",q=r"The determinant of the matrix of any reflection in a line through the origin is",opts=[r"\(-2\)",r"\(-1\)",r"\(0\)",r"\(1\)",r"\(2\)"],chk=[("Matrix([[cos(2*t),sin(2*t)],[sin(2*t),-cos(2*t)]]).det().simplify()","-1")],
  s=r"<p>A reflection in the line \(y=x\tan\theta\) has matrix \(\begin{bmatrix}\cos2\theta&\sin2\theta\\\sin2\theta&-\cos2\theta\end{bmatrix}\).</p>"+
    A(r"\det&=-\cos^22\theta-\sin^22\theta",
      r"&=-1")+
    r"<p>This fits: a reflection keeps area (\(|\det|=1\)) but reverses orientation (negative).</p>"+
    r"<p>\(\boxed{\text{B}}\)</p>"),
 dict(id="d79q10",chk=[("Matrix([[cos(pi/2),-sin(pi/2)],[sin(pi/2),cos(pi/2)]])","Matrix([[0,-1],[1,0]])")],sec="Mixed",kind="mc",tech="TF",q=r"The matrix "+r"\("+M([[0,-1],[1,0]])+r"\)"+" represents",opts=[r"a reflection in \(y=x\)",r"a rotation of \(90^\circ\) clockwise",r"a rotation of \(90^\circ\) anticlockwise",r"a rotation of \(180^\circ\)",r"a reflection in \(y=-x\)"],
  s=r"<p>The columns are the images of \((1,0)\) and \((0,1)\).</p>"+
    A(r"(1,0)&\to(0,1)",
      r"(0,1)&\to(-1,0)")+
    r"<p>Both have turned \(90^\circ\) anticlockwise.</p>"+
    r"<p>\(\boxed{\text{C}}\)</p>"),
 dict(id="d79q11",sec="Mixed",kind="mc",tech="TF",q=r"The unit square is transformed by "+r"\("+M([[2,0],[0,3]])+r"\)"+". The area of the image is",opts=[r"\(1\)",r"\(5\)",r"\(6\)",r"\(9\)",r"\(13\)"],chk=[("Matrix([[2,0],[0,3]]).det()","6")],
  s=A(r"\det&=(2)(3)-0",
      r"&=6",
      r"\text{image area}&=|\det|\times1&&\text{the unit square has area $1$}",
      r"&=6")+
    r"<p>\(\boxed{\text{C}}\)</p>"),
 dict(id="d79q12",sec="Mixed",kind="ext",tech="TF",min=16,q=r"Let \(R(\theta)="+M([[r"\cos\theta",r"-\sin\theta"],[r"\sin\theta",r"\cos\theta"]])+r"\) be the rotation by \(\theta\) anticlockwise about the origin.",
  parts=[r"Show that \(R(\alpha)R(\beta)=R(\alpha+\beta)\).",r"Hence find \(R\!\left(\tfrac\pi3\right)^3\) and describe it.",r"Find the smallest \(n\in\mathbb N\) with \(R\!\left(\tfrac{2\pi}5\right)^n=I\).",r"Show that \(\det R(\theta)=1\) and explain what this means for areas."],
  chk=[("simplify(Matrix([[cos(a),-sin(a)],[sin(a),cos(a)]])*Matrix([[cos(b),-sin(b)],[sin(b),cos(b)]])-Matrix([[cos(a+b),-sin(a+b)],[sin(a+b),cos(a+b)]]))","zeros(2,2)"),("Matrix([[cos(pi/3),-sin(pi/3)],[sin(pi/3),cos(pi/3)]])**3","-eye(2)")],
  s=r"<p><b>a.</b></p>"+
    A(r" R(\alpha)R(\beta)&=\begin{bmatrix}\cos\alpha\cos\beta-\sin\alpha\sin\beta&-(\sin\alpha\cos\beta+\cos\alpha\sin\beta)\\\sin\alpha\cos\beta+\cos\alpha\sin\beta&\cos\alpha\cos\beta-\sin\alpha\sin\beta\end{bmatrix}",
      r"&=\begin{bmatrix}\cos(\alpha+\beta)&-\sin(\alpha+\beta)\\\sin(\alpha+\beta)&\cos(\alpha+\beta)\end{bmatrix}",
      r"&=R(\alpha+\beta)")+
    r"<p><b>b.</b></p>"+
    A(r" R\!\left(\tfrac\pi3\right)^3&=R(\pi)",
      r"&=\boxed{\begin{bmatrix}-1&0\\0&-1\end{bmatrix}}")+
    r"<p>a half-turn about the origin.</p>"+
    r"<p><b>c.</b></p>"+
    r"<p>\(R\!\left(\tfrac{2\pi}5\right)^n=R\!\left(\tfrac{2\pi n}5\right)=I\) first when \(\tfrac{2\pi n}5=2\pi\): \(\boxed{n=5}\).</p>"+
    r"<p><b>d.</b></p>"+
    r"<p>\(\det R=\cos^2\theta+\sin^2\theta=1\). Rotations keep every area the same (and keep orientation).</p>"),
]))

# ---------------- Chapter 21: Vectors in the plane ----------------
X.append(dict(ch=21, focus="Extra exam-style practice on Chapter 21: components and magnitudes, scalar product and angles, projections, vector proofs, and applications to velocity and forces.", qs=[
 dict(id="d80q1",sec="21B",kind="drill",tech="TF",q=r"Let \(\mathbf a=3\mathbf i-4\mathbf j\) and \(\mathbf b=-\mathbf i+2\mathbf j\).",parts=[r"Find \(|\mathbf a|\) and the unit vector \(\hat{\mathbf a}\).",r"Find \(2\mathbf a-3\mathbf b\)."],
  chk=[("sqrt(3**2+4**2)","5"),("2*Matrix([3,-4])-3*Matrix([-1,2])","Matrix([9,-14])")],
  s=r"<p><b>a.</b></p>"+
    A(r"|\mathbf a|&=\sqrt{9+16}=\boxed{5}",
      r"\hat{\mathbf a}&=\boxed{\tfrac15(3\mathbf i-4\mathbf j)}")+
    r"<p><b>b.</b></p>"+
    A(r"2\mathbf a-3\mathbf b&=6\mathbf i-8\mathbf j+3\mathbf i-6\mathbf j",
      r"&=\boxed{9\mathbf i-14\mathbf j}")),
 dict(id="d80q2",sec="21B",kind="drill",tech="TF",q=r"Points \(A(1,2)\) and \(B(4,-2)\) are given.",parts=[r"Find \(\overrightarrow{AB}\) and \(|\overrightarrow{AB}|\).",r"Find the position vector of the midpoint of \(AB\)."],
  chk=[("sqrt(3**2+(-4)**2)","5")],
  s=r"<p><b>a.</b></p>"+
    A(r"\overrightarrow{AB}&=(4-1)\mathbf i+(-2-2)\mathbf j",
      r"&=\boxed{3\mathbf i-4\mathbf j}",
      r"|\overrightarrow{AB}|&=\boxed{5}")+
    r"<p><b>b.</b></p>"+
    A(r"\tfrac12(\mathbf a+\mathbf b)&=\tfrac12(5\mathbf i+0\mathbf j)",
      r"&=\boxed{2.5\mathbf i}")),
 dict(id="d80q3",sec="21C",kind="drill",tech="TF",q=r"With \(\mathbf a=3\mathbf i-4\mathbf j\) and \(\mathbf b=-\mathbf i+2\mathbf j\), find \(\mathbf a\cdot\mathbf b\) and the angle between \(\mathbf a\) and \(\mathbf b\), to one decimal place.",
  chk=[("3*(-1)+(-4)*2","-11"),("deg(acos(-11/(5*sqrt(5))))","169.7")],
  s=A(r"\mathbf a\cdot\mathbf b&=3(-1)+(-4)(2)",
      r"&=\boxed{-11}",
      r"|\mathbf a|&=\sqrt{3^2+(-4)^2}",
      r"&=5",
      r"|\mathbf b|&=\sqrt{(-1)^2+2^2}",
      r"&=\sqrt5",
      r"\cos\theta&=\frac{\mathbf a\cdot\mathbf b}{|\mathbf a||\mathbf b|}",
      r"&=\frac{-11}{5\sqrt5}",
      r"\theta&\approx\boxed{169.7^\circ}")),
 dict(id="d80q4",sec="21C",kind="drill",tech="TF",q=r"Let \(\mathbf u=2\mathbf i+k\mathbf j\) and \(\mathbf v=3\mathbf i-6\mathbf j\). Find \(k\) so that:",parts=[r"\(\mathbf u\) is perpendicular to \(\mathbf v\)",r"\(\mathbf u\) is parallel to \(\mathbf v\)"],
  chk=[("2*3+1*(-6)","0"),("Rational(-4,2)","Rational(-6,3)")],
  s=r"<p><b>a.</b></p>"+
    r"<p>Perpendicular vectors have a dot product of \(0\).</p>"+
    A(r"\mathbf u\cdot\mathbf v&=0",
      r"2(3)+k(-6)&=0",
      r"6-6k&=0",
      r"&\boxed{k=1}")+
    r"<p><b>b.</b></p>"+
    r"<p>Parallel vectors are multiples of each other, so let \(\mathbf u=c\mathbf v\).</p>"+
    A(r"2&=3c&&\text{$\mathbf i$ components}",
      r"c&=\tfrac23",
      r"k&=-6c&&\text{$\mathbf j$ components}",
      r"&=\boxed{-4}")),
 dict(id="d80q5",sec="21D",kind="drill",tech="TF",q=r"Let \(\mathbf a=3\mathbf i-4\mathbf j\) and \(\mathbf b=\mathbf i+\mathbf j\).",parts=[r"Find the scalar resolute of \(\mathbf a\) in the direction of \(\mathbf b\).",r"Find the vector resolute of \(\mathbf a\) parallel to \(\mathbf b\), and the vector resolute perpendicular to \(\mathbf b\)."],
  chk=[("(3-4)/sqrt(2)","-1/sqrt(2)"),("Matrix([3,-4])-Rational(-1,2)*Matrix([1,1])","Matrix([Rational(7,2),Rational(-7,2)])")],
  s=r"<p><b>a.</b></p>"+
    A(r"|\mathbf b|&=\sqrt{1^2+1^2}",
      r"&=\sqrt2",
      r"\mathbf a\cdot\hat{\mathbf b}&=\frac{\mathbf a\cdot\mathbf b}{|\mathbf b|}",
      r"&=\frac{3-4}{\sqrt2}",
      r"&=\boxed{-\tfrac1{\sqrt2}}")+
    r"<p><b>b.</b></p>"+
    r"<p>Parallel to \(\mathbf b\):</p>"+
    A(r"\frac{\mathbf a\cdot\mathbf b}{|\mathbf b|^2}\mathbf b&=-\tfrac12(\mathbf i+\mathbf j)",
      r"&=\boxed{-\tfrac12\mathbf i-\tfrac12\mathbf j}")+
    r"<p>Subtract this from \(\mathbf a\) to get the perpendicular one.</p>"+
    A(r"(3\mathbf i-4\mathbf j)-\left(-\tfrac12\mathbf i-\tfrac12\mathbf j\right)&=\boxed{\tfrac72\mathbf i-\tfrac72\mathbf j}")+
    r"<p>Check: \(\left(\tfrac72\mathbf i-\tfrac72\mathbf j\right)\cdot(\mathbf i+\mathbf j)=\tfrac72-\tfrac72=0\).</p>"),
 dict(id="d80q6",sec="21E",kind="proof",tech="TF",q=r"Use vectors to prove that the diagonals of a rhombus are perpendicular.",
  s=r"<p>Let the rhombus be \(OABC\) with \(\overrightarrow{OA}=\mathbf a\) and \(\overrightarrow{OC}=\mathbf c\), where \(|\mathbf a|=|\mathbf c|\). The diagonals are \(\overrightarrow{OB}=\mathbf a+\mathbf c\) and \(\overrightarrow{AC}=\mathbf c-\mathbf a\).</p>"+
    A(r"(\mathbf a+\mathbf c)\cdot(\mathbf c-\mathbf a)&=|\mathbf c|^2-|\mathbf a|^2",
      r"&=0")+
    r"<p>The scalar product is zero, so the diagonals are perpendicular. \(\blacksquare\)</p>"),
 dict(id="d80q7",sec="21F",kind="worded",tech="TF",q=r"A boat heads due north at 8 km/h through still water, but a current flows due east at 3 km/h. Find the boat's actual speed and its true bearing, each to one decimal place.",
  chk=[("sqrt(73)","8.5"),("deg(atan(Rational(3,8)))","20.6")],
  s=A(r"\mathbf v&=3\mathbf i+8\mathbf j",
      r"|\mathbf v|&=\sqrt{73}",
      r"&\approx\boxed{8.5\text{ km/h}}",
      r"\tan\theta&=\tfrac38",
      r"\theta&\approx20.6^\circ\text{ east of north}")+
    r"<p>Bearing \(\boxed{020.6^\circ}\).</p>"),
 dict(id="d80q8",sec="21G",kind="worded",tech="TF",q=r"Ship A has velocity \(10\mathbf i+5\mathbf j\) km/h and ship B has velocity \(-2\mathbf i+8\mathbf j\) km/h. Find the velocity of A relative to B and its magnitude, to two decimal places.",
  chk=[("sqrt(12**2+3**2)","12.37")],
  s=A(r"{}_A\mathbf v_B&=\mathbf v_A-\mathbf v_B",
      r"&=\boxed{12\mathbf i-3\mathbf j}",
      r"|{}_A\mathbf v_B|&=\sqrt{153}",
      r"&\approx\boxed{12.37\text{ km/h}}")),
 dict(id="d80q9",sec="21H",kind="drill",tech="TF",q=r"Forces \(\mathbf F_1=3\mathbf i+4\mathbf j\) and \(\mathbf F_2=-5\mathbf i+2\mathbf j\) (newtons) act on a particle. Find the force \(\mathbf F_3\) that keeps it in equilibrium, and its magnitude.",
  chk=[("-(Matrix([3,4])+Matrix([-5,2]))","Matrix([2,-6])"),("sqrt(40)","2*sqrt(10)")],
  s=A(r"\mathbf F_3&=-(\mathbf F_1+\mathbf F_2)",
      r"&=-(-2\mathbf i+6\mathbf j)",
      r"&=\boxed{2\mathbf i-6\mathbf j}",
      r"|\mathbf F_3|&=\sqrt{40}",
      r"&=\boxed{2\sqrt{10}\text{ N}}")),
 dict(id="d80q10",sec="Mixed",kind="mc",tech="TF",q=r"The unit vector in the direction of \(5\mathbf i+12\mathbf j\) is",opts=[r"\(5\mathbf i+12\mathbf j\)",r"\(\tfrac1{17}(5\mathbf i+12\mathbf j)\)",r"\(\tfrac1{13}(5\mathbf i+12\mathbf j)\)",r"\(\tfrac1{169}(5\mathbf i+12\mathbf j)\)",r"\(\mathbf i+\mathbf j\)"],chk=[("sqrt(25+144)","13")],
  s=A(r"|5\mathbf i+12\mathbf j|&=\sqrt{5^2+12^2}",
      r"&=\sqrt{169}",
      r"&=13")+
    r"<p>Divide the vector by its magnitude: \(\tfrac1{13}(5\mathbf i+12\mathbf j)\).</p>"+
    r"<p>\(\boxed{\text{C}}\)</p>"),
 dict(id="d80q11",chk=[("sqrt(9)","3")],sec="Mixed",kind="mc",tech="TF",q=r"If \(\mathbf a\cdot\mathbf a=9\), then \(|\mathbf a|\) equals",opts=[r"\(3\)",r"\(9\)",r"\(81\)",r"\(\sqrt3\)",r"\(\pm3\)"],
  s=A(r"\mathbf a\cdot\mathbf a&=|\mathbf a|^2",
      r"|\mathbf a|^2&=9",
      r"|\mathbf a|&=3&&\text{a magnitude is never negative}")+
    r"<p>\(\boxed{\text{A}}\)</p>"),
 dict(id="d80q12",sec="Mixed",kind="ext",tech="TF",min=18,q=r"In triangle \(OAB\), \(\overrightarrow{OA}=\mathbf a\) and \(\overrightarrow{OB}=\mathbf b\). \(M\) is the midpoint of \(AB\), \(N\) is the midpoint of \(OB\), and \(P\) lies on \(OM\) with \(OP=\tfrac23OM\).",
  parts=[r"Express \(\overrightarrow{OM}\) and \(\overrightarrow{OP}\) in terms of \(\mathbf a\) and \(\mathbf b\).",r"Express \(\overrightarrow{AP}\) and \(\overrightarrow{AN}\) in terms of \(\mathbf a\) and \(\mathbf b\).",r"Hence show that \(A\), \(P\) and \(N\) are collinear.",r"If \(\mathbf a=4\mathbf i\) and \(\mathbf b=2\mathbf i+6\mathbf j\), find \(|\overrightarrow{OP}|\)."],
  chk=[("(Matrix([4,0])+Matrix([2,6]))/3","Matrix([2,2])"),("sqrt(8)","2*sqrt(2)")],
  s=r"<p><b>a.</b></p>"+
    A(r"\overrightarrow{OM}&=\tfrac12(\mathbf a+\mathbf b)",
      r"\overrightarrow{OP}&=\tfrac23\cdot\tfrac12(\mathbf a+\mathbf b)",
      r"&=\boxed{\tfrac13(\mathbf a+\mathbf b)}")+
    r"<p><b>b.</b></p>"+
    A(r"\overrightarrow{AP}&=\tfrac13(\mathbf a+\mathbf b)-\mathbf a",
      r"&=\boxed{\tfrac13(\mathbf b-2\mathbf a)}",
      r"\overrightarrow{AN}&=\boxed{\tfrac12\mathbf b-\mathbf a}")+
    r"<p><b>c.</b></p>"+
    A(r"\overrightarrow{AP}&=\tfrac23\left(\tfrac12\mathbf b-\mathbf a\right)",
      r"&=\tfrac23\overrightarrow{AN}")+
    r"<p>The vectors are parallel and share the point \(A\), so \(A\), \(P\), \(N\) are collinear. (\(P\) is the centroid, where the medians meet.)</p>"+
    r"<p><b>d.</b></p>"+
    A(r"\overrightarrow{OP}&=\tfrac13(6\mathbf i+6\mathbf j)",
      r"&=2\mathbf i+2\mathbf j",
      r"|\overrightarrow{OP}|&=\boxed{2\sqrt2}")),
]))

# ---------------- Chapter 23: Kinematics ----------------
X.append(dict(ch=23, focus="Extra exam-style practice on Chapter 23: position, velocity and acceleration by differentiation and antidifferentiation, distance versus displacement, constant acceleration, and velocity–time graphs.", qs=[
 dict(id="d81q1",sec="23A",kind="drill",tech="TF",q=r"A particle moves in a line with position \(x=t^3-6t^2+9t\) m at time \(t\ge0\) s.",parts=[r"Find the velocity and acceleration at time \(t\).",r"When is the particle at rest?",r"Find the acceleration at each of those times."],
  chk=[("diff(t**3-6*t**2+9*t,t)","3*(t-1)*(t-3)"),("diff(t**3-6*t**2+9*t,t,2).subs(t,1)","-6"),("diff(t**3-6*t**2+9*t,t,2).subs(t,3)","6")],
  s=r"<p><b>a.</b></p>"+
    A(r"v&=\frac{dx}{dt}",
      r"&=3t^2-12t+9",
      r"a&=\frac{dv}{dt}",
      r"&=6t-12")+
    r"<p><b>b.</b></p>"+
    r"<p>At rest means \(v=0\).</p>"+
    A(r"3(t^2-4t+3)&=0",
      r"3(t-1)(t-3)&=0")+
    r"<p>\(\boxed{t=1\text{ and }t=3}\)</p>"+
    r"<p><b>c.</b></p>"+
    A(r"a(1)&=6-12",
      r"&=\boxed{-6\text{ m/s}^2}",
      r"a(3)&=18-12",
      r"&=\boxed{6\text{ m/s}^2}")),
 dict(id="d81q2",sec="23A",kind="drill",tech="TF",q=r"For the particle in question 1, find the displacement and the distance travelled in the first 4 seconds.",
  chk=[("[v**3-6*v**2+9*v for v in (0,1,3,4)]","[0,4,0,4]")],
  s=A(r"x(0)=0,\ x(1)=4,\ x(3)&=0,\ x(4)=4",
      r"\text{displacement}&=x(4)-x(0)",
      r"&=\boxed{4\text{ m}}",
      r"\text{distance}&=4+4+4&&\text{it turns at }t=1\text{ and }t=3",
      r"&=\boxed{12\text{ m}}")),
 dict(id="d81q3",sec="23B",kind="drill",tech="TF",q=r"A particle has acceleration \(a=6t\) m/s\(^2\). At \(t=0\) its velocity is 2 m/s and its position is 1 m. Find \(v(t)\), \(x(t)\) and \(x(2)\).",
  chk=[("integrate(6*t,t)+2","3*t**2+2"),("integrate(3*t**2+2,t)+1","t**3+2*t+1"),("2**3+2*2+1","13")],
  s=A(r"v&=\int6t\,dt",
      r"&=3t^2+c",
      r"2&=0+c&&\text{$v(0)=2$}",
      r"c&=2",
      r"&\boxed{v=3t^2+2}",
      r"x&=\int(3t^2+2)\,dt",
      r"&=t^3+2t+d",
      r"1&=0+0+d&&\text{$x(0)=1$}",
      r"d&=1",
      r"&\boxed{x=t^3+2t+1}",
      r"x(2)&=8+4+1",
      r"&=\boxed{13\text{ m}}")),
 dict(id="d81q4",sec="23B",kind="drill",tech="TF",q=r"A particle has velocity \(v=4-2t\) m/s and starts at the origin.",parts=[r"Find \(x(t)\).",r"When does it return to the origin?",r"Find the distance travelled in the first 5 seconds."],
  chk=[("integrate(4-2*t,t)","4*t-t**2"),("abs(4*2-4)+abs((4*5-25)-(4*2-4))","13")],
  s=r"<p><b>a.</b></p>"+
    A(r"x&=\int(4-2t)\,dt",
      r"&=4t-t^2+c",
      r"c&=0&&\text{starts at the origin}",
      r"x&=\boxed{4t-t^2}")+
    r"<p><b>b.</b></p>"+
    r"<p>At the origin, \(x=0\).</p>"+
    A(r"t(4-t)&=0")+
    r"<p>\(t=0\) is the start, so it returns when \(4-t=0\).</p>"+
    r"<p>\(\boxed{t=4\text{ s}}\)</p>"+
    r"<p><b>c.</b></p>"+
    r"<p>Find where it turns around.</p>"+
    A(r"4-2t&=0",
      r"t&=2",
      r"x(2)&=8-4",
      r"&=4",
      r"x(5)&=20-25",
      r"&=-5")+
    r"<p>It goes from \(0\) to \(4\), then back to \(-5\).</p>"+
    A(r"\text{distance}&=4+9",
      r"&=\boxed{13\text{ m}}")),
 dict(id="d81q5",sec="23C",kind="drill",tech="TF",q=r"A car travelling at 20 m/s brakes with constant deceleration and stops in 50 m. Find the deceleration and the time taken to stop.",
  chk=[("-(20**2)/(2*50)","-4"),("20/4","5")],
  s=A(r"v^2&=u^2+2as",
      r"0&=400+100a",
      r"a&=\boxed{-4\text{ m/s}^2}",
      r"v&=u+at",
      r"0&=20-4t",
      r"t&=\boxed{5\text{ s}}")),
 dict(id="d81q6",sec="23C",kind="drill",tech="TF",q=r"A ball is thrown vertically upwards at 24.5 m/s. Take \(g=9.8\) m/s\(^2\) and ignore air resistance.",parts=[r"Find the maximum height.",r"Find the time to reach the top and the time to return to the thrower's hand."],
  chk=[("24.5**2/(2*9.8)","30.625"),("24.5/9.8","2.5")],
  s=r"<p>Take up as positive, so \(u=24.5\) and \(a=-9.8\).</p>"+
    r"<p><b>a.</b></p>"+
    r"<p>At the top, \(v=0\).</p>"+
    A(r"v^2&=u^2+2as",
      r"0&=24.5^2-2(9.8)h",
      r"h&=\frac{600.25}{19.6}",
      r"&=\boxed{30.625\text{ m}}")+
    r"<p><b>b.</b></p>"+
    A(r"v&=u+at",
      r"0&=24.5-9.8t",
      r"t&=\boxed{2.5\text{ s}}&&\text{time to the top}")+
    r"<p>The way down takes as long as the way up.</p>"+
    A(r"2\times2.5&=\boxed{5\text{ s}}&&\text{time to return}")),
 dict(id="d81q7",sec="23D",kind="worded",tech="TF",q=r"A train accelerates uniformly from rest to 12 m/s in 4 s, travels at 12 m/s for 10 s, then decelerates uniformly to rest in 6 s.",parts=[r"Sketch the velocity–time graph.",r"Find the total distance travelled.",r"Find the average speed for the trip."],
  chk=[("Rational(1,2)*4*12+10*12+Rational(1,2)*6*12","180"),("180/20","9")],
  s=r"<p><b>a.</b></p>"+
    r"<p>A trapezium: up from \((0,0)\) to \((4,12)\), flat to \((14,12)\), down to \((20,0)\).</p>"+
    r"<p><b>b.</b></p>"+
    A(r"\text{area}&=\tfrac12(4)(12)+10(12)+\tfrac12(6)(12)",
      r"&=24+120+36",
      r"&=\boxed{180\text{ m}}")+
    r"<p><b>c.</b></p>"+
    A(r"\frac{180}{20}&=\boxed{9\text{ m/s}}")),
 dict(id="d81q8",sec="23C",kind="worded",tech="TF",q=r"A car starts from rest at traffic lights with acceleration 2 m/s\(^2\). At that moment a truck passes it travelling at a constant 15 m/s. When and where does the car catch the truck?",
  chk=[("Rational(1,2)*2*15**2","15*15")],
  s=r"<p>Let \(x\) m be the distance from the lights after \(t\) s.</p>"+
    A(r"x_{\text{car}}&=\tfrac12(2)t^2&&\text{$u=0$, $a=2$}",
      r"&=t^2",
      r"x_{\text{truck}}&=15t&&\text{constant velocity}")+
    r"<p>The car catches the truck when the positions are equal.</p>"+
    A(r"t^2&=15t",
      r"t(t-15)&=0",
      r"t&=15&&\text{$t=0$ is the start}",
      r"x&=15\times15",
      r"&=225")+
    r"<p>\(\boxed{\text{after 15 s, 225 m from the lights}}\)</p>"),
 dict(id="d81q9",sec="Mixed",kind="mc",tech="TF",q=r"A particle has velocity \(v=3t^2-12\). Its acceleration at \(t=2\) is",opts=[r"\(0\)",r"\(6\)",r"\(12\)",r"\(-12\)",r"\(24\)"],chk=[("diff(3*t**2-12,t).subs(t,2)","12")],
  s=A(r"a&=\frac{dv}{dt}",
      r"&=6t",
      r"a(2)&=12")+
    r"<p>\(\boxed{\text{C}}\)</p>"),
 dict(id="d81q10",sec="Mixed",kind="mc",tech="TF",q=r"An object has initial velocity 5 m/s and constant acceleration 2 m/s\(^2\). Its displacement after 3 s is",opts=[r"\(11\) m",r"\(15\) m",r"\(19\) m",r"\(24\) m",r"\(33\) m"],chk=[("5*3+Rational(1,2)*2*9","24")],
  s=A(r"s&=ut+\tfrac12at^2",
      r"&=15+9",
      r"&=24")+
    r"<p>\(\boxed{\text{D}}\)</p>"),
 dict(id="d81q11",sec="Mixed",kind="mc",tech="TF",q=r"On a velocity–time graph, the signed area between the graph and the time axis gives",opts=[r"acceleration",r"distance travelled",r"displacement",r"average velocity",r"speed"],
  s=A(r"\int_{t_1}^{t_2}v\,dt&=x(t_2)-x(t_1)&&\text{signed area}")+
    r"<p>That's the change in position, which is the displacement. Distance travelled uses the total area, with parts below the axis counted as positive.</p>"+
    r"<p>\(\boxed{\text{C}}\)</p>"),
 dict(id="d81q12",sec="Mixed",kind="ext",tech="TF",min=18,q=r"A particle moves along a line with velocity \(v=t^2-4t+3\) m/s for \(0\le t\le4\), starting at the origin.",
  parts=[r"When is the particle at rest?",r"Find \(x(t)\).",r"Find the position at \(t=1\), \(t=3\) and \(t=4\).",r"Find the total distance travelled and the average velocity over \(0\le t\le4\)."],
  chk=[("integrate(t**2-4*t+3,t)","t**3/3-2*t**2+3*t"),("[Integer(v)**3/3-2*v**2+3*v for v in (1,3,4)]","[Rational(4,3),0,Rational(4,3)]"),("Rational(4,3)/4","Rational(1,3)")],
  s=r"<p><b>a.</b></p>"+
    r"<p>At rest means \(v=0\).</p>"+
    A(r"t^2-4t+3&=0",
      r"(t-1)(t-3)&=0",
      r"&\boxed{t=1,\ t=3}")+
    r"<p><b>b.</b></p>"+
    A(r"x&=\int(t^2-4t+3)\,dt",
      r"&=\tfrac{t^3}3-2t^2+3t+c",
      r"c&=0&&\text{starts at the origin}",
      r"x&=\boxed{\tfrac{t^3}3-2t^2+3t}")+
    r"<p><b>c.</b></p>"+
    A(r"x(1)&=\tfrac13-2+3",
      r"&=\tfrac43",
      r"x(3)&=9-18+9",
      r"&=0",
      r"x(4)&=\tfrac{64}3-32+12",
      r"&=\tfrac43")+
    r"<p><b>d.</b></p>"+
    r"<p>It turns around at \(t=1\) and \(t=3\): out to \(\tfrac43\), back to \(0\), then out to \(\tfrac43\) again.</p>"+
    A(r"\text{distance}&=\tfrac43+\tfrac43+\tfrac43",
      r"&=\boxed{4\text{ m}}",
      r"\text{average velocity}&=\frac{x(4)-x(0)}{4}",
      r"&=\frac{\frac43-0}4",
      r"&=\boxed{\tfrac13\text{ m/s}}")),
]))


# ================= Round 2: a second extra lesson per chapter (lesson 82 onward) =================

# ---------------- Chapter 1, set 2 ----------------
X.append(dict(ch=1, focus="Second extra set for Chapter 1: harder index equations, standard form in context, simultaneous equations, formulas and algebraic fractions.", qs=[
 dict(id="d82q1",sec="1A",kind="drill",tech="TF",q=r"Indices.",parts=[r"Simplify \((a^2b^{-1})^3\times(ab^2)^{-2}\), with positive indices.",r"Evaluate \(\dfrac{27^{\frac23}\times9^{-\frac12}}{81^{\frac14}}\).",r"Solve \(9^x-4\times3^x+3=0\)."],
  chk=[("(a**2/b)**3*(a*b**2)**-2","a**4/b**7"),("27**Rational(2,3)*9**Rational(-1,2)/81**Rational(1,4)","1"),("[9**v-4*3**v+3 for v in (0,1)]","[0,0]")],
  s=r"<p><b>a.</b></p>"+
    A(r"(a^2b^{-1})^3\times(ab^2)^{-2}&=a^6b^{-3}\times a^{-2}b^{-4}",
      r"&=a^4b^{-7}",
      r"&=\boxed{\frac{a^4}{b^7}}")+
    r"<p><b>b.</b></p>"+
    r"<p>Write everything with base \(3\).</p>"+
    A(r"27^{\frac23}&=(3^3)^{\frac23}",
      r"&=3^2",
      r"9^{-\frac12}&=3^{-1}",
      r"81^{\frac14}&=3^1",
      r"\frac{27^{\frac23}\times9^{-\frac12}}{81^{\frac14}}&=3^{2-1-1}",
      r"&=3^0",
      r"&=\boxed{1}")+
    r"<p><b>c.</b></p>"+
    r"<p>Let \(u=3^x\), so \(9^x=u^2\).</p>"+
    A(r"u^2-4u+3&=0",
      r"(u-1)(u-3)&=0",
      r"u&=1\ \text{or}\ u=3",
      r"3^x&=1\ \text{or}\ 3^x=3")+
    r"<p>\(\boxed{x=0\text{ or }x=1}\)</p>"),
 dict(id="d82q2",sec="1B",kind="worded",tech="TF",q=r"Standard form in context. Give answers in standard form to three significant figures.",parts=[r"The Sun is \(1.496\times10^{8}\) km from Earth and light travels at \(3\times10^{5}\) km/s. How long does sunlight take to reach Earth?",r"A hydrogen atom has mass \(1.67\times10^{-27}\) kg. How many atoms are in 1 gram of hydrogen?"],
  chk=[("1.496e8/3e5","498.7"),("1e-3/1.67e-27/1e23","5.99")],
  s=r"<p><b>a.</b></p>"+
    A(r"\text{time}&=\frac{\text{distance}}{\text{speed}}",
      r"&=\frac{1.496\times10^8}{3\times10^5}",
      r"&\approx0.499\times10^3",
      r"&\approx\boxed{4.99\times10^{2}\text{ s}}&&\text{about $8.3$ minutes}")+
    r"<p><b>b.</b></p>"+
    r"<p>Work in kilograms: \(1\) g \(=10^{-3}\) kg.</p>"+
    A(r"\text{number}&=\frac{10^{-3}}{1.67\times10^{-27}}",
      r"&\approx0.599\times10^{24}",
      r"&\approx\boxed{5.99\times10^{23}}")),
 dict(id="d82q3",sec="1C",kind="drill",tech="TF",q=r"Solve.",parts=[r"\(3(2x-1)-2(x+4)=5\)",r"\(\dfrac x3+\dfrac y2=4\) and \(x-y=2\)"],
  chk=[("3*(2*4-1)-2*(4+4)","5"),("Rational(6,3)+Rational(4,2)","4")],
  s=r"<p><b>a.</b></p>"+
    A(r"6x-3-2x-8&=5",
      r"4x&=16",
      r"&\boxed{x=4}")+
    r"<p><b>b.</b></p>"+
    A(r"2x+3y&=24",
      r"x&=y+2",
      r"2(y+2)+3y&=24",
      r"y&=4,\ x=6",
      r"&\boxed{x=6,\ y=4}")),
 dict(id="d82q4",sec="1D",kind="worded",tech="TF",q=r"Three consecutive even integers add to 138. Find them.",chk=[("44+46+48","138")],
  s=r"<p>Let the integers be \(n\), \(n+2\) and \(n+4\), where \(n\) is even.</p>"+
    A(r"n+(n+2)+(n+4)&=138",
      r"3n+6&=138",
      r"3n&=132",
      r"n&=44")+
    r"<p>\(\boxed{44,\ 46,\ 48}\)</p>"),
 dict(id="d82q5",sec="1E",kind="worded",tech="TF",q=r"A concert sold 420 tickets for a total of $7640. Adult tickets cost $25 and child tickets $12. How many of each were sold?",
  chk=[("200+220","420"),("25*200+12*220","7640")],
  s=A(r"a+c&=420",
      r"25a+12c&=7640",
      r"25a+12(420-a)&=7640",
      r"13a&=2600",
      r"a&=200")+
    r"<p>\(\boxed{200\text{ adult and }220\text{ child tickets}}\)</p>"),
 dict(id="d82q6",sec="1F",kind="drill",tech="TF",q=r"The energy of a moving object is \(E=\tfrac12mv^2+mgh\). Take \(g=9.8\).",parts=[r"Find \(E\) when \(m=2\), \(v=3\) and \(h=5\).",r"Find \(v>0\) when \(E=150\), \(m=2\) and \(h=5\), to two decimal places."],
  chk=[("Rational(1,2)*2*9+2*9.8*5","107"),("sqrt(150-98)","7.21")],
  s=r"<p><b>a.</b></p>"+
    A(r" E&=9+98=\boxed{107}")+
    r"<p><b>b.</b></p>"+
    A(r"150&=v^2+98",
      r"v^2&=52",
      r"v&\approx\boxed{7.21}")),
 dict(id="d82q7",sec="1G",kind="drill",tech="TF",q=r"Transposition.",parts=[r"Make \(v\) the subject of \(\dfrac1u+\dfrac1v=\dfrac1f\).",r"Make \(x\) the subject of \(a=\sqrt{\dfrac{x+b}{x-b}}\)."],
  chk=[("1/u+1/(u*c/(u-c))","1/c"),("sqrt((b*(a**2+1)/(a**2-1)+b)/(b*(a**2+1)/(a**2-1)-b))","a")],
  s=r"<p><b>a.</b></p>"+
    A(r"\frac1v&=\frac1f-\frac1u",
      r"&=\frac{u-f}{uf}&&\text{common denominator}",
      r"&\boxed{v=\frac{uf}{u-f}}&&\text{take reciprocals}")+
    r"<p><b>b.</b></p>"+
    A(r"a^2&=\frac{x+b}{x-b}&&\text{square both sides}",
      r"a^2(x-b)&=x+b",
      r"a^2x-a^2b&=x+b",
      r"a^2x-x&=a^2b+b&&\text{collect $x$ terms}",
      r"x(a^2-1)&=b(a^2+1)",
      r"&\boxed{x=\frac{b(a^2+1)}{a^2-1}}")),
 dict(id="d82q8",sec="1H",kind="drill",tech="TF",q=r"Simplify.",parts=[r"\(\dfrac{x^2-1}{x^2+2x-3}\)",r"\(\dfrac{2}{x+1}+\dfrac{3}{x-1}-\dfrac{6}{x^2-1}\)"],
  chk=[("(x**2-1)/(x**2+2*x-3)","(x+1)/(x+3)"),("2/(x+1)+3/(x-1)-6/(x**2-1)","5/(x+1)")],
  s=r"<p><b>a.</b></p>"+
    A(r"\frac{x^2-1}{x^2+2x-3}&=\frac{(x-1)(x+1)}{(x-1)(x+3)}&&\text{factorise}",
      r"&=\boxed{\frac{x+1}{x+3}}")+
    r"<p><b>b.</b></p>"+
    r"<p>\(x^2-1=(x-1)(x+1)\), so that's the common denominator.</p>"+
    A(r"\frac2{x+1}+\frac3{x-1}-\frac6{x^2-1}&=\frac{2(x-1)+3(x+1)-6}{(x-1)(x+1)}",
      r"&=\frac{2x-2+3x+3-6}{(x-1)(x+1)}",
      r"&=\frac{5(x-1)}{(x-1)(x+1)}",
      r"&=\boxed{\frac5{x+1}}")),
 dict(id="d82q9",sec="Mixed",kind="mc",tech="TF",q=r"\(\dfrac{(3x^{-2})^{-1}}{x^{-1}}\) equals",opts=[r"\(\dfrac{x^3}{3}\)",r"\(3x^3\)",r"\(\dfrac{x}{3}\)",r"\(\dfrac{3}{x^3}\)",r"\(\dfrac{x^2}{3}\)"],chk=[("(3*x**-2)**-1/x**-1","x**3/3")],
  s=A(r"\frac{(3x^{-2})^{-1}}{x^{-1}}&=\frac{3^{-1}x^2}{x^{-1}}",
      r"&=\tfrac13x^{2-(-1)}",
      r"&=\frac{x^3}{3}")+
    r"<p>\(\boxed{\text{A}}\)</p>"),
 dict(id="d82q10",sec="Mixed",kind="mc",tech="TF",q=r"The solution of \(\dfrac{2x}3-1=\dfrac x4+4\) is",opts=[r"\(x=5\)",r"\(x=10\)",r"\(x=12\)",r"\(x=15\)",r"\(x=60\)"],chk=[("2*12/Rational(3)-1-(Rational(12,4)+4)","0")],
  s=A(r"8x-12&=3x+48",
      r"5x&=60",
      r"x&=12")+
    r"<p>\(\boxed{\text{C}}\)</p>"),
 dict(id="d82q11",chk=[("solve(Matrix([[2,3],[4,k]]).det(),k)","[6]")],sec="Mixed",kind="mc",tech="TF",q=r"The equations \(2x+3y=5\) and \(4x+ky=1\) have no solution when \(k\) equals",opts=[r"\(-6\)",r"\(1\)",r"\(3\)",r"\(6\)",r"\(10\)"],
  s=r"<p>There's no solution when the lines are parallel and different.</p>"+
    A(r"4x+6y&=10&&\text{first equation $\times2$}",
      r"4x+ky&=1&&\text{second equation}")+
    r"<p>The left sides match when \(k=6\), and \(10\ne1\), so the lines never meet.</p>"+
    r"<p>\(\boxed{\text{D}}\)</p>"),
 dict(id="d82q12",sec="Mixed",kind="ext",tech="TF",min=16,q=r"Phone plan A costs $20 a month plus 15c a minute. Plan B costs $35 a month plus 5c a minute. Let \(m\) be the minutes used in a month.",
  parts=[r"Write the monthly cost of each plan in terms of \(m\).",r"For what number of minutes do the plans cost the same?",r"Which plan is cheaper for 200 minutes, and by how much?",r"Plan C costs a flat $45. For which values of \(m\) is Plan C the cheapest of the three?"],
  chk=[("(35-20)/(0.15-0.05)","150"),("(20+0.15*200)-(35+0.05*200)","5"),("(45-35)/0.05","200")],
  s=r"<p><b>a.</b></p>"+
    A(r"A&=20+0.15m",
      r"B&=35+0.05m")+
    r"<p><b>b.</b></p>"+
    A(r"20+0.15m&=35+0.05m",
      r"0.1m&=15",
      r"&\boxed{m=150}")+
    r"<p><b>c.</b></p>"+
    A(r"A(200)&=20+30",
      r"&=50",
      r"B(200)&=35+10",
      r"&=45")+
    r"<p>\(\boxed{\text{B, by }\$5}\)</p>"+
    r"<p><b>d.</b></p>"+
    r"<p>Plan C must cost less than both of the others.</p>"+
    A(r"45&\lt20+0.15m&&\text{cheaper than A}",
      r"25&\lt0.15m",
      r"m&\gt166\tfrac23",
      r"45&\lt35+0.05m&&\text{cheaper than B}",
      r"10&\lt0.05m",
      r"m&\gt200")+
    r"<p>Both must hold, so \(\boxed{m>200}\).</p>"),
]))

# ---------------- Chapter 2, set 2 ----------------
X.append(dict(ch=2, focus="Second extra set for Chapter 2: interval notation, recurring decimals, surd manipulation, the Euclidean algorithm and divisibility proofs.", qs=[
 dict(id="d83q1",chk=[("Interval.Lopen(-2,5)==Interval(-2,5,left_open=True)","True"),("Complement(S.Reals,Interval(1,oo))==Interval.open(-oo,1)","True"),("Interval.open(-3,4).intersect(Interval(2,7))==Interval.Ropen(2,4)","True")],sec="2A",kind="drill",tech="TF",q=r"Write in interval notation.",parts=[r"\(\{x:-2<x\le5\}\)",r"The complement of \([1,\infty)\) in \(\mathbb R\)",r"\((-3,4)\cap[2,7]\)"],
  s=r"<p><b>a.</b></p>"+
    r"<p>\(-2\) is not included (round bracket) and \(5\) is (square bracket).</p>"+
    r"<p>\(\boxed{(-2,5]}\)</p>"+
    r"<p><b>b.</b></p>"+
    r"<p>\([1,\infty)\) includes \(1\), so its complement doesn't.</p>"+
    r"<p>\(\boxed{(-\infty,1)}\)</p>"+
    r"<p><b>c.</b></p>"+
    r"<p>Both intervals must hold.</p>"+
    A(r"x&\gt-3\text{ and }x\ge2\ \text{gives}\ x\ge2",
      r"x&\lt4\text{ and }x\le7\ \text{gives}\ x\lt4")+
    r"<p>\(\boxed{[2,4)}\)</p>"),
 dict(id="d83q2",sec="2B",kind="drill",tech="TF",q=r"Write \(2.\overline{45}\) as a fraction in simplest form.",chk=[("2+Rational(45,99)","Rational(27,11)")],
  s=A(r"x&=2.4545\dots",
      r"100x&=245.4545\dots",
      r"99x&=243",
      r"x&=\frac{243}{99}=\boxed{\frac{27}{11}}")),
 dict(id="d83q3",sec="2C",kind="drill",tech="TF",q=r"Simplify.",parts=[r"\(\sqrt{48}+\sqrt{27}-\sqrt{75}\)",r"\(\dfrac2{\sqrt5+\sqrt3}\)",r"\((\sqrt7+\sqrt2)(\sqrt7-\sqrt2)\)"],
  chk=[("sqrt(48)+sqrt(27)-sqrt(75)","2*sqrt(3)"),("2/(sqrt(5)+sqrt(3))","sqrt(5)-sqrt(3)"),("expand((sqrt(7)+sqrt(2))*(sqrt(7)-sqrt(2)))","5")],
  s=r"<p><b>a.</b></p>"+
    A(r"\sqrt{48}+\sqrt{27}-\sqrt{75}&=\sqrt{16\times3}+\sqrt{9\times3}-\sqrt{25\times3}",
      r"&=4\sqrt3+3\sqrt3-5\sqrt3",
      r"&=\boxed{2\sqrt3}")+
    r"<p><b>b.</b></p>"+
    A(r"\frac2{\sqrt5+\sqrt3}&=\frac{2(\sqrt5-\sqrt3)}{(\sqrt5+\sqrt3)(\sqrt5-\sqrt3)}&&\text{multiply by the conjugate}",
      r"&=\frac{2(\sqrt5-\sqrt3)}{5-3}",
      r"&=\boxed{\sqrt5-\sqrt3}")+
    r"<p><b>c.</b></p>"+
    A(r"(\sqrt7+\sqrt2)(\sqrt7-\sqrt2)&=(\sqrt7)^2-(\sqrt2)^2&&\text{difference of two squares}",
      r"&=7-2",
      r"&=\boxed{5}")),
 dict(id="d83q4",sec="2C",kind="drill",tech="TF",q=r"Expand and simplify.",parts=[r"\((3-2\sqrt2)^2\)",r"\((1+\sqrt2)^3\)"],
  chk=[("expand((3-2*sqrt(2))**2)","17-12*sqrt(2)"),("expand((1+sqrt(2))**3)","7+5*sqrt(2)")],
  s=r"<p><b>a.</b></p>"+
    A(r"(3-2\sqrt2)^2&=3^2-2(3)(2\sqrt2)+(2\sqrt2)^2",
      r"&=9-12\sqrt2+8",
      r"&=\boxed{17-12\sqrt2}")+
    r"<p><b>b.</b></p>"+
    A(r"(1+\sqrt2)^3&=1+3\sqrt2+3(\sqrt2)^2+(\sqrt2)^3&&\text{$(a+b)^3$ expansion}",
      r"&=1+3\sqrt2+6+2\sqrt2",
      r"&=\boxed{7+5\sqrt2}")),
 dict(id="d83q5",sec="2D",kind="drill",tech="TF",q=r"Use the Euclidean algorithm to find the highest common factor of 1071 and 462, then find their lowest common multiple.",
  chk=[("gcd(1071,462)","21"),("lcm(1071,462)","23562")],
  s=r"<p>Divide, then keep dividing by the remainder until it's \(0\).</p>"+
    A(r"1071&=2\times462+147",
      r"462&=3\times147+21",
      r"147&=7\times21+0")+
    r"<p>The last non-zero remainder is the highest common factor: \(\boxed{21}\)</p>"+
    A(r"\text{LCM}&=\frac{1071\times462}{21}&&\text{$\text{HCF}\times\text{LCM}=$ product}",
      r"&=\boxed{23\,562}")),
 dict(id="d83q6",sec="2D",kind="proof",tech="TF",q=r"Prove that if \(n\) is odd, then \(n^2-1\) is divisible by 8.",chk=[("expand((2*k+1)**2-1)","4*k*(k+1)")],
  s=r"<p>Let \(n\) be odd, so \(n=2k+1\) for some integer \(k\).</p>"+
    A(r"n^2-1&=(2k+1)^2-1",
      r"&=4k^2+4k",
      r"&=4k(k+1)")+
    r"<p>\(k\) and \(k+1\) are consecutive integers, so one of them is even. That makes \(k(k+1)=2m\) for some integer \(m\).</p>"+
    A(r"n^2-1&=4\times2m",
      r"&=8m")+
    r"<p>So \(n^2-1\) is divisible by \(8\). \(\blacksquare\)</p>"),
 dict(id="d83q7",sec="2E",kind="worded",tech="TF",q=r"Of 60 people surveyed, 35 like apples, 30 like bananas and 10 like neither. How many like exactly one of the two fruits?",
  chk=[("35+30-(60-10)","15"),("(35-15)+(30-15)","35")],
  s=A(r"|A\cup B|&=50",
      r"|A\cap B|&=35+30-50",
      r"&=15",
      r"\text{exactly one}&=(35-15)+(30-15)",
      r"&=\boxed{35}")),
 dict(id="d83q8",sec="2D",kind="worded",tech="TF",q=r"How many zeros are at the end of \(50!\)? Explain.",chk=[("floor(50/5)+floor(50/25)","12")],
  s=r"<p>Each trailing zero needs a factor \(10=2\times5\), and factors of 2 are plentiful, so count factors of 5.</p>"+
    A(r"\left\lfloor\tfrac{50}5\right\rfloor+\left\lfloor\tfrac{50}{25}\right\rfloor&=10+2",
      r"&=\boxed{12}")),
 dict(id="d83q9",chk=[("[v for v in (Integer(3),Integer(-3),Rational(1,2),sqrt(4),pi) if v.is_integer and not v.is_positive]","[-3]")],sec="Mixed",kind="mc",tech="TF",q=r"Which number is in \(\mathbb Z\) but not in \(\mathbb N\)?",opts=[r"\(3\)",r"\(-3\)",r"\(\tfrac12\)",r"\(\sqrt4\)",r"\(\pi\)"],
  s=r"<p>\(\mathbb N\) is the positive whole numbers. \(\mathbb Z\) is all the whole numbers, including zero and the negatives.</p>"+
    r"<p>\(3\) and \(\sqrt4=2\) are in \(\mathbb N\). \(\tfrac12\) and \(\pi\) aren't integers. \(-3\) is an integer but not a natural number.</p>"+
    r"<p>\(\boxed{\text{B}}\)</p>"),
 dict(id="d83q10",sec="Mixed",kind="mc",tech="TF",q=r"\(\sqrt{12}\times\sqrt6\) equals",opts=[r"\(\sqrt{18}\)",r"\(6\sqrt2\)",r"\(2\sqrt{18}\)",r"\(3\sqrt8\)",r"\(72\)"],chk=[("sqrt(12)*sqrt(6)","6*sqrt(2)")],
  s=A(r"\sqrt{12}\times\sqrt6&=\sqrt{72}",
      r"&=\sqrt{36\times2}",
      r"&=6\sqrt2")+
    r"<p>C and D have the same value but aren't simplified, so the simplest form is B.</p>"+
    r"<p>\(\boxed{\text{B}}\)</p>"),
 dict(id="d83q11",sec="Mixed",kind="mc",tech="TF",q=r"The prime factorisation of 360 is",opts=[r"\(2^2\times3^2\times5\)",r"\(2^3\times3^2\times5\)",r"\(2^3\times3\times5\)",r"\(2^3\times45\)",r"\(2\times3^2\times5^2\)"],chk=[("2**3*3**2*5","360")],
  s=r"<p>Keep dividing by the smallest prime that goes in.</p>"+
    A(r"360&=2\times180",
      r"&=2^2\times90",
      r"&=2^3\times45",
      r"&=2^3\times3\times15",
      r"&=2^3\times3^2\times5")+
    r"<p>\(\boxed{\text{B}}\)</p>"),
 dict(id="d83q12",sec="Mixed",kind="ext",tech="TF",min=16,q=r"Nested surds.",parts=[r"Expand \((\sqrt3+1)^2\).",r"Hence simplify \(\sqrt{4+2\sqrt3}\) and \(\sqrt{4-2\sqrt3}\).",r"Show that \(\sqrt{4+2\sqrt3}-\sqrt{4-2\sqrt3}=2\).",r"Simplify \(\dfrac1{\sqrt3+1}+\dfrac1{\sqrt3-1}\)."],
  chk=[("expand((sqrt(3)+1)**2)","4+2*sqrt(3)"),("sqrt(4+2*sqrt(3))-sqrt(4-2*sqrt(3))","2"),("1/(sqrt(3)+1)+1/(sqrt(3)-1)","sqrt(3)")],
  s=r"<p><b>a.</b></p>"+
    A(r"(\sqrt3+1)^2&=3+2\sqrt3+1",
      r"&=\boxed{4+2\sqrt3}")+
    r"<p><b>b.</b></p>"+
    A(r"\sqrt{4+2\sqrt3}&=\boxed{\sqrt3+1}",
      r"\sqrt{4-2\sqrt3}&=\boxed{\sqrt3-1}&&\sqrt3-1>0")+
    r"<p><b>c.</b></p>"+
    A(r"(\sqrt3+1)-(\sqrt3-1)&=2")+
    r"<p><b>d.</b></p>"+
    A(r"\frac{(\sqrt3-1)+(\sqrt3+1)}{3-1}&=\boxed{\sqrt3}")),
]))

# ---------------- Chapter 3, set 2 ----------------
X.append(dict(ch=3, focus="Second extra set for Chapter 3: sequence rules, inserting terms, sums that pass a target, bouncing-ball series, growth models and a loan recurrence.", qs=[
 dict(id="d84q1",sec="3A",kind="drill",tech="TF",q=r"A sequence has rule \(t_n=n^2-3n\).",parts=[r"Write the first four terms.",r"Which term equals 70?"],chk=[("[n_**2-3*n_ for n_ in (1,2,3,4)]","[-2,-2,0,4]"),("10**2-3*10","70")],
  s=r"<p><b>a.</b></p>"+
    A(r"t_1&=1-3",
      r"&=-2",
      r"t_2&=4-6",
      r"&=-2",
      r"t_3&=9-9",
      r"&=0",
      r"t_4&=16-12",
      r"&=4")+
    r"<p>\(\boxed{-2,\ -2,\ 0,\ 4}\)</p>"+
    r"<p><b>b.</b></p>"+
    A(r"n^2-3n&=70",
      r"n^2-3n-70&=0",
      r"(n-10)(n+7)&=0",
      r"n&=10\ \text{or}\ n=-7")+
    r"<p>\(n\) is a positive whole number, so reject \(-7\).</p>"+
    A(r"&\boxed{n=10}")),
 dict(id="d84q2",sec="3B",kind="drill",tech="TF",q=r"Insert four numbers between 7 and 32 so that the six numbers form an arithmetic sequence.",chk=[("7+5*5","32")],
  s=r"<p>The first term is \(7\) and the sixth is \(32\).</p>"+
    A(r"t_6&=a+5d",
      r"32&=7+5d",
      r"5d&=25",
      r"d&=5")+
    r"<p>Keep adding \(5\), starting from \(7\).</p>"+
    r"<p>\(\boxed{12,\ 17,\ 22,\ 27}\)</p>"),
 dict(id="d84q3",sec="3C",kind="worded",tech="TF",q=r"Find the smallest number of terms of \(5+8+11+\dots\) whose sum is more than 1000.",chk=[("24*(3*24+7)/2","948"),("25*(3*25+7)/2","1025")],
  s=r"<p>It's arithmetic with \(a=5\) and \(d=3\).</p>"+
    A(r"S_n&=\tfrac n2\left[2a+(n-1)d\right]",
      r"&=\tfrac n2\left[10+3(n-1)\right]",
      r"&=\tfrac{n(3n+7)}2",
      r"\tfrac{n(3n+7)}2&\gt1000",
      r"3n^2+7n-2000&\gt0",
      r"n&\gt\tfrac{-7+\sqrt{24\,049}}6&&\text{quadratic formula, $n\gt0$}",
      r"n&\gt24.7")+
    r"<p>\(n\) is a whole number, so \(n=25\). Check:</p>"+
    A(r"S_{24}&=948",
      r"S_{25}&=1025")+
    r"<p>So the answer is \(\boxed{25\text{ terms}}\).</p>"),
 dict(id="d84q4",sec="3D",kind="drill",tech="TF",q=r"Find \(x\) if \(x-2\), \(x+1\), \(x+7\) are consecutive terms of a geometric sequence, and write the three terms.",chk=[("(5+1)**2-(5-2)*(5+7)","0")],
  s=A(r"(x+1)^2&=(x-2)(x+7)",
      r"x^2+2x+1&=x^2+5x-14",
      r"3x&=15",
      r"&\boxed{x=5}")+
    r"<p>Terms: \(3,\ 6,\ 12\) (ratio 2).</p>"),
 dict(id="d84q5",sec="3E",kind="worded",tech="TF",q=r"How many terms of \(2+6+18+\dots\) are needed for the sum to exceed 10 000?",chk=[("3**9-1>10000 and not 3**8-1>10000","True")],
  s=r"<p>It's geometric with \(a=2\) and \(r=3\).</p>"+
    A(r"S_n&=\frac{a(r^n-1)}{r-1}",
      r"&=\frac{2(3^n-1)}{3-1}",
      r"&=3^n-1",
      r"3^n-1&\gt10\,000",
      r"3^n&\gt10\,001")+
    r"<p>Test powers of \(3\).</p>"+
    A(r"3^8&=6561&&\text{too small}",
      r"3^9&=19\,683&&\text{big enough}")+
    r"<p>\(\boxed{9\text{ terms}}\)</p>"),
 dict(id="d84q6",sec="3H",kind="worded",tech="TF",q=r"A ball is dropped from 10 m and each bounce reaches 70% of the previous height. Find the total vertical distance it travels before coming to rest, to two decimal places.",
  chk=[("10+2*7/(1-0.7)","56.67")],
  s=A(r"D&=10+2(7+4.9+\dots)",
      r"&=10+2\times\frac{7}{1-0.7}",
      r"&=10+46.67",
      r"&\approx\boxed{56.67\text{ m}}")+
    r"<p>The factor 2 counts each rise and the fall after it.</p>"),
 dict(id="d84q7",sec="3G",kind="drill",tech="TF",q=r"A sequence satisfies \(t_{n+1}=0.8t_n+30\) with \(t_1=200\).",parts=[r"Find \(t_2\) and \(t_3\).",r"Find the long-term (steady-state) value."],chk=[("0.8*(0.8*200+30)+30","182"),("30/(1-Rational(8,10))","150")],
  s=r"<p><b>a.</b></p>"+
    A(r"t_2&=0.8(200)+30",
      r"&=190",
      r"t_3&=0.8(190)+30",
      r"&=182")+
    r"<p><b>b.</b></p>"+
    r"<p>At the steady state \(t_{n+1}=t_n=t\). It exists because \(0\lt0.8\lt1\).</p>"+
    A(r"t&=0.8t+30",
      r"0.2t&=30",
      r"&\boxed{t=150}")),
 dict(id="d84q8",sec="3F",kind="worded",tech="CAS",q=r"A town of 5000 grows by 4% each year. In which year does the population first exceed 8000?",chk=[("5000*1.04**12>8000>5000*1.04**11","True")],
  s=r"<p>Growing by \(4\%\) multiplies the population by \(1.04\) each year. After \(n\) years:</p>"+
    A(r"P&=5000(1.04)^n",
      r"5000(1.04)^n&\gt8000",
      r"1.04^n&\gt1.6",
      r"n\ln1.04&\gt\ln1.6&&\text{take logs of both sides}",
      r"n&\gt\frac{\ln1.6}{\ln1.04}",
      r"n&\gt11.98\ldots")+
    r"<p>\(n\) is a whole number of years, so \(n=12\).</p>"+
    r"<p>\(\boxed{\text{After 12 years}}\)</p>"),
 dict(id="d84q9",sec="Mixed",kind="mc",tech="TF",q=r"The sum to infinity of \(8+4+2+\dots\) is",opts=[r"\(12\)",r"\(14\)",r"\(16\)",r"\(24\)",r"infinite"],chk=[("8/(1-Rational(1,2))","16")],
  s=r"<p>It's geometric with \(a=8\) and \(r=\tfrac12\).</p>"+
    A(r"S_\infty&=\frac a{1-r}&&\text{$|r|\lt1$}",
      r"&=\frac8{1-\frac12}",
      r"&=16")+
    r"<p>\(\boxed{\text{C}}\)</p>"),
 dict(id="d84q10",sec="Mixed",kind="mc",tech="TF",q=r"If \(t_n=3\times2^{n-1}\), then \(t_6\) is",opts=[r"\(48\)",r"\(64\)",r"\(96\)",r"\(192\)",r"\(36\)"],chk=[("3*2**5","96")],
  s=A(r"t_6&=3\times2^{6-1}",
      r"&=3\times32",
      r"&=96")+
    r"<p>\(\boxed{\text{C}}\)</p>"),
 dict(id="d84q11",sec="Mixed",kind="mc",tech="TF",q=r"An arithmetic sequence has \(t_5=17\) and \(t_9=33\). The sum of its first 10 terms is",opts=[r"\(170\)",r"\(180\)",r"\(190\)",r"\(200\)",r"\(370\)"],chk=[("summation(4*k-3,(k,1,10))","190")],
  s=A(r"t_9-t_5&=(a+8d)-(a+4d)",
      r"33-17&=4d",
      r"d&=4",
      r"a+4(4)&=17&&\text{$t_5=17$}",
      r"a&=1",
      r"S_{10}&=\tfrac{10}2\left[2(1)+9(4)\right]",
      r"&=5\times38",
      r"&=190")+
    r"<p>\(\boxed{\text{C}}\)</p>"),
 dict(id="d84q12",sec="Mixed",kind="ext",tech="CAS",min=18,q=r"A $10 000 loan charges 1% interest per month, and $500 is repaid at the end of each month. The balance after \(n\) months is \(B_n\), with \(B_{n+1}=1.01B_n-500\) and \(B_0=10\,000\).",
  parts=[r"Find \(B_1\) and \(B_2\).",r"Show that \(B_n=50\,000-40\,000(1.01)^n\) satisfies the recurrence and \(B_0=10\,000\).",r"After how many months is the loan repaid?",r"Explain what would happen if the monthly repayment were only $100."],
  chk=[("1.01*10000-500","9600"),("1.01*9600-500","9196"),("simplify(Rational(101,100)*(50000-40000*Rational(101,100)**n)-500-(50000-40000*Rational(101,100)**(n+1)))","0"),("ceiling(log(1.25)/log(1.01))","23")],
  s=r"<p><b>a.</b></p>"+
    A(r" B_1&=\boxed{9600}",
      r"B_2&=1.01(9600)-500",
      r"&=\boxed{9196}")+
    r"<p><b>b.</b></p>"+
    A(r"1.01\left(50\,000-40\,000(1.01)^n\right)-500&=50\,000-40\,000(1.01)^{n+1}",
      r"B_0&=50\,000-40\,000=10\,000\ \checkmark")+
    r"<p><b>c.</b></p>"+
    A(r"40\,000(1.01)^n&\ge50\,000",
      r"n&\ge\frac{\ln1.25}{\ln1.01}\approx22.4")+
    r"<p>\(\boxed{23\text{ months}}\) (the last payment is smaller).</p>"+
    r"<p><b>d.</b></p>"+
    r"<p>Interest each month would be \(0.01\times10\,000=\$100\), exactly the repayment, so the balance would stay at $10 000 forever.</p>"),
]))

# ---------------- Chapter 4, set 2 ----------------
X.append(dict(ch=4, focus="Second extra set for Chapter 4: finding unknown coefficients, equations in quadratic form, discriminant conditions, rate problems, partial fractions and intersections.", qs=[
 dict(id="d85q1",sec="4A",kind="drill",tech="TF",q=r"\(x^3+ax^2+bx-6\) is divisible by \(x-1\) and by \(x+2\). Find \(a\) and \(b\), and factorise the cubic fully.",chk=[("expand((x-1)*(x+2)*(x+3))","x**3+4*x**2+x-6")],
  s=A(r"P(1)&=1+a+b-6=0",
      r"a+b&=5",
      r"P(-2)&=-8+4a-2b-6",
      r"&=0",
      r"2a-b&=7",
      r"3a&=12",
      r"&\boxed{a=4,\ b=1}",
      r"x^3+4x^2+x-6&=\boxed{(x-1)(x+2)(x+3)}")),
 dict(id="d85q2",sec="4B",kind="drill",tech="TF",q=r"Solve.",parts=[r"\(x^4-5x^2+4=0\)",r"\(2x-7\sqrt x+3=0\)"],chk=[("[v**4-5*v**2+4 for v in (1,-1,2,-2)]","[0,0,0,0]"),("[2*v-7*sqrt(v)+3 for v in (9,Rational(1,4))]","[0,0]")],
  s=r"<p><b>a.</b></p>"+
    r"<p>Let \(u=x^2\).</p>"+
    A(r"u^2-5u+4&=0",
      r"(u-1)(u-4)&=0",
      r"u&=1\ \text{or}\ u=4",
      r"x^2&=1\ \text{or}\ x^2=4",
      r"&\boxed{x=\pm1,\ \pm2}")+
    r"<p><b>b.</b></p>"+
    r"<p>Let \(u=\sqrt x\), where \(u\ge0\).</p>"+
    A(r"2u^2-7u+3&=0",
      r"(2u-1)(u-3)&=0",
      r"u&=\tfrac12\ \text{or}\ u=3&&\text{both are positive}",
      r"x&=u^2")+
    r"<p>\(\boxed{x=\tfrac14\text{ or }9}\)</p>"),
 dict(id="d85q3",chk=[("solve_univariate_inequality(m**2-16>0,m)","(m<-4)|(m>4)")],sec="4B",kind="drill",tech="TF",q=r"For which values of \(k\) does the line \(y=kx-1\) meet the parabola \(y=x^2+3\) at two points?",
  s=A(r"x^2+3&=kx-1&&\text{equate the $y$-values}",
      r"x^2-kx+4&=0")+
    r"<p>Two points of intersection means two solutions, so \(\Delta\gt0\).</p>"+
    A(r"(-k)^2-4(1)(4)&\gt0",
      r"k^2-16&\gt0",
      r"(k-4)(k+4)&\gt0")+
    r"<p>The graph of \(k^2-16\) is an upright parabola, so it's positive outside its zeros \(k=\pm4\).</p>"+
    r"<p>\(\boxed{k<-4\text{ or }k>4}\)</p>"),
 dict(id="d85q4",sec="4C",kind="worded",tech="TF",q=r"A plane flies 1200 km. Into a headwind its speed drops by 100 km/h and the trip takes 1 hour longer. Find the plane's speed in still air.",chk=[("1200/300-1200/400","1")],
  s=r"<p>Let the speed in still air be \(v\) km/h. Use time \(=\dfrac{\text{distance}}{\text{speed}}\).</p>"+
    A(r"\frac{1200}{v-100}-\frac{1200}{v}&=1&&\text{$1$ hour longer}",
      r"1200v-1200(v-100)&=v(v-100)&&\text{multiply by $v(v-100)$}",
      r"120\,000&=v^2-100v",
      r"v^2-100v-120\,000&=0",
      r"(v-400)(v+300)&=0",
      r"v&=400\ \text{or}\ v=-300")+
    r"<p>Speed is positive, so reject \(-300\).</p>"+
    r"<p>\(\boxed{400\text{ km/h}}\)</p>"),
 dict(id="d85q5",sec="4C",kind="worded",tech="TF",q=r"Working together, Alex and Bo finish a job in 2 hours. Alone, Alex takes 3 hours longer than Bo. How long does each take alone?",chk=[("Rational(1,3)+Rational(1,6)","Rational(1,2)")],
  s=r"<p>Let Bo take \(t\) hours alone, so Alex takes \(t+3\). In one hour they do \(\tfrac1t\) and \(\tfrac1{t+3}\) of the job.</p>"+
    A(r"\frac1t+\frac1{t+3}&=\frac12&&\text{together: half the job per hour}",
      r"2(t+3)+2t&=t(t+3)&&\text{multiply by $2t(t+3)$}",
      r"4t+6&=t^2+3t",
      r"t^2-t-6&=0",
      r"(t-3)(t+2)&=0",
      r"t&=3&&\text{$t\gt0$}")+
    r"<p>\(\boxed{\text{Bo 3 hours, Alex 6 hours}}\)</p>"),
 dict(id="d85q6",sec="4D",kind="drill",tech="TF",q=r"Express as partial fractions.",parts=[r"\(\dfrac{x+7}{x^2-x-6}\)",r"\(\dfrac{2x^2+3}{x(x^2+1)}\)"],
  chk=[("2/(x-3)-1/(x+2)","(x+7)/(x**2-x-6)"),("3/x-x/(x**2+1)","(2*x**2+3)/(x*(x**2+1))")],
  s=r"<p><b>a.</b></p>"+
    A(r"\frac{x+7}{x^2-x-6}&=\frac{x+7}{(x-3)(x+2)}",
      r"&=\frac A{x-3}+\frac B{x+2}",
      r"x+7&=A(x+2)+B(x-3)",
      r"x=3:\ 10&=5A",
      r"A&=2",
      r"x=-2:\ 5&=-5B",
      r"B&=-1",
      r"&\boxed{\frac2{x-3}-\frac1{x+2}}")+
    r"<p><b>b.</b></p>"+
    r"<p>\(x^2+1\) is irreducible, so it takes a linear numerator.</p>"+
    A(r"\frac{2x^2+3}{x(x^2+1)}&=\frac Ax+\frac{Bx+C}{x^2+1}",
      r"2x^2+3&=A(x^2+1)+(Bx+C)x",
      r"x=0:\ 3&=A",
      r"2&=A+B&&\text{coefficients of $x^2$}",
      r"B&=-1",
      r"0&=C&&\text{coefficients of $x$}",
      r"&\boxed{\frac3x-\frac{x}{x^2+1}}")),
 dict(id="d85q7",sec="4E",kind="drill",tech="TF",q=r"Solve each pair of simultaneous equations.",parts=[r"\(x+y=5\), \(xy=6\)",r"\(x^2+y^2=13\), \(y=x+1\)"],
  chk=[("[v**2+(v+1)**2 for v in (2,-3)]","[13,13]")],
  s=r"<p><b>a.</b></p>"+
    A(r"y&=5-x",
      r"x(5-x)&=6&&\text{substitute into $xy=6$}",
      r"x^2-5x+6&=0",
      r"(x-2)(x-3)&=0",
      r"x=2:\ y&=3",
      r"x=3:\ y&=2",
      r"&\boxed{(2,3),\ (3,2)}")+
    r"<p><b>b.</b></p>"+
    A(r"x^2+(x+1)^2&=13&&\text{substitute $y=x+1$}",
      r"2x^2+2x-12&=0",
      r"x^2+x-6&=0",
      r"(x-2)(x+3)&=0",
      r"x=2:\ y&=3",
      r"x=-3:\ y&=-2",
      r"&\boxed{(2,3),\ (-3,-2)}")),
 dict(id="d85q8",sec="4E",kind="drill",tech="TF",q=r"Show that the line \(x+3y=10\) is a tangent to the circle \(x^2+y^2=10\), and find the point of contact.",chk=[("discriminant(expand((10-3*y)**2+y**2-10),y)","0")],
  s=A(r"(10-3y)^2+y^2&=10",
      r"10y^2-60y+90&=0",
      r"(y-3)^2&=0")+
    r"<p>One repeated solution, so the line is a tangent, touching at \(\boxed{(1,3)}\).</p>"),
 dict(id="d85q9",chk=[("solve(m**2-4*9,m)","[-6,6]")],sec="Mixed",kind="mc",tech="TF",q=r"\(x^2+bx+9\) is a perfect square when \(b\) equals",opts=[r"\(3\)",r"\(\pm3\)",r"\(6\)",r"\(\pm6\)",r"\(\pm9\)"],
  s=A(r"(x+a)^2&=x^2+2ax+a^2",
      r"a^2&=9",
      r"a&=\pm3",
      r"b&=2a",
      r"&=\pm6")+
    r"<p>\(\boxed{\text{D}}\)</p>"),
 dict(id="d85q10",sec="Mixed",kind="mc",tech="TF",q=r"The remainder when \(x^3-2x+5\) is divided by \(x+2\) is",opts=[r"\(-7\)",r"\(1\)",r"\(5\)",r"\(9\)",r"\(17\)"],chk=[("(-2)**3-2*(-2)+5","1")],
  s=A(r"P(-2)&=(-2)^3-2(-2)+5&&\text{remainder theorem}",
      r"&=-8+4+5",
      r"&=1")+
    r"<p>\(\boxed{\text{B}}\)</p>"),
 dict(id="d85q11",sec="Mixed",kind="mc",tech="TF",q=r"\(\dfrac{x^2+3x+5}{x+1}\) equals",opts=[r"\(x+2+\dfrac3{x+1}\)",r"\(x+3+\dfrac5{x+1}\)",r"\(x+2+\dfrac5{x+1}\)",r"\(x+4+\dfrac1{x+1}\)",r"\(x+2-\dfrac3{x+1}\)"],chk=[("x+2+3/(x+1)","(x**2+3*x+5)/(x+1)")],
  s=A(r"x^2+3x+5&=x(x+1)+2x+5&&\text{divide by $x+1$}",
      r"&=x(x+1)+2(x+1)+3",
      r"&=(x+1)(x+2)+3",
      r"\frac{x^2+3x+5}{x+1}&=x+2+\frac3{x+1}")+
    r"<p>\(\boxed{\text{A}}\)</p>"),
 dict(id="d85q12",sec="Mixed",kind="ext",tech="TF",min=16,q=r"A ball's path is \(y=x-\dfrac{x^2}{40}\), where \(x\) m is the horizontal distance and \(y\) m the height.",
  parts=[r"How far away does the ball land?",r"Find the maximum height.",r"A 3 m wall stands at \(x=35\). Does the ball clear it, and by how much?",r"A straight line of sight from the origin, \(y=\tfrac x4\), meets the path again. Where?"],
  chk=[("35-Rational(35**2,40)-3","Rational(11,8)"),("20-Rational(400,40)","10"),("30-Rational(900,40)","Rational(15,2)")],
  s=r"<p><b>a.</b></p>"+
    r"<p>The ball lands when \(y=0\).</p>"+
    A(r"x-\tfrac{x^2}{40}&=0",
      r"x\left(1-\tfrac x{40}\right)&=0")+
    r"<p>\(x=0\) is the start, so it lands when \(\tfrac x{40}=1\).</p>"+
    r"<p>\(\boxed{x=40\text{ m}}\)</p>"+
    r"<p><b>b.</b></p>"+
    r"<p>The maximum is halfway between the zeros, by symmetry.</p>"+
    A(r"x&=20",
      r"y&=20-\tfrac{400}{40}",
      r"&=\boxed{10\text{ m}}")+
    r"<p><b>c.</b></p>"+
    A(r"y(35)&=35-\tfrac{35^2}{40}",
      r"&=35-30.625",
      r"&=4.375",
      r"4.375-3&=1.375&&\text{positive, so it clears the wall}")+
    r"<p>\(\boxed{\text{yes, by }1.375\text{ m}}\)</p>"+
    r"<p><b>d.</b></p>"+
    A(r"x-\tfrac{x^2}{40}&=\tfrac x4",
      r"\tfrac{3x}4-\tfrac{x^2}{40}&=0",
      r"x\left(\tfrac34-\tfrac x{40}\right)&=0",
      r"x&=30&&\text{$x=0$ is the origin}",
      r"y&=\tfrac{30}4",
      r"&=7.5",
      r"&\boxed{(30,\ 7.5)}")),
]))

# ---------------- Chapter 6, set 2 ----------------
X.append(dict(ch=6, focus="Second extra set for Chapter 6: divisibility proofs, contrapositive with remainders, classic contradiction proofs, counterexamples and induction on sums, divisibility and inequalities.", qs=[
 dict(id="d86q1",sec="6A",kind="proof",tech="TF",min=6,q=r"Prove that the product of two consecutive integers is even.",
  s=r"<p>Let the integers be \(n\) and \(n+1\). One of any two consecutive integers is even.</p>"+
    r"<p>Case 1: \(n\) is even, so \(n=2k\) for some integer \(k\).</p>"+
    A(r"n(n+1)&=2k(2k+1)&&\text{a multiple of $2$}")+
    r"<p>Case 2: \(n\) is odd, so \(n=2k+1\) for some integer \(k\).</p>"+
    A(r"n(n+1)&=(2k+1)(2k+2)",
      r"&=2(2k+1)(k+1)&&\text{a multiple of $2$}")+
    r"<p>In both cases the product is even. \(\blacksquare\)</p>"),
 dict(id="d86q2",sec="6A",kind="proof",tech="TF",min=6,q=r"Let \(a,b,c\) be integers. Prove that if \(a\mid b\) and \(b\mid c\), then \(a\mid c\).",
  s=r"<p>\(a\mid b\), so \(b=ak\) for some integer \(k\).</p>"+
    r"<p>\(b\mid c\), so \(c=bm\) for some integer \(m\).</p>"+
    A(r"c&=bm",
      r"&=(ak)m&&\text{substitute $b=ak$}",
      r"&=a(km)")+
    r"<p>\(km\) is an integer, so \(a\mid c\). \(\blacksquare\)</p>"),
 dict(id="d86q3",sec="6B",kind="proof",tech="TF",q=r"Let \(n\) be an integer. Prove that if \(n^2\) is divisible by 3, then \(n\) is divisible by 3.",
  chk=[("expand((3*k+1)**2)","3*(3*k**2+2*k)+1"),("expand((3*k+2)**2)","3*(3*k**2+4*k+1)+1")],
  s=r"<p>Contrapositive: if \(3\nmid n\) then \(3\nmid n^2\). Then \(n=3k+1\) or \(n=3k+2\).</p>"+
    A(r"(3k+1)^2&=3(3k^2+2k)+1",
      r"(3k+2)^2&=3(3k^2+4k+1)+1")+
    r"<p>Both leave remainder 1 on division by 3, so \(3\nmid n^2\). \(\blacksquare\)</p>"),
 dict(id="d86q4",sec="6C",kind="proof",tech="TF",q=r"Prove that \(\log_23\) is irrational.",
  s=r"<p>Assume, for a contradiction, that \(\log_23\) is rational. It's positive, so let \(\log_23=\tfrac pq\) with \(p,q\in\mathbb N\).</p>"+
    A(r"2^{\frac pq}&=3",
      r"2^p&=3^q&&\text{raise both sides to the power $q$}")+
    r"<p>\(2^p\) is even, because \(p\ge1\). \(3^q\) is odd. An even number can't equal an odd one, which is a contradiction.</p>"+
    r"<p>So \(\log_23\) is irrational. \(\blacksquare\)</p>"),
 dict(id="d86q5",sec="6C",kind="proof",tech="TF",q=r"Prove that there are infinitely many prime numbers.",
  s=r"<p>Suppose there are only finitely many primes \(p_1,p_2,\dots,p_k\). Let \(N=p_1p_2\cdots p_k+1\).</p>"+
    r"<p>Dividing \(N\) by any \(p_i\) leaves remainder 1, so no \(p_i\) divides \(N\). But \(N>1\) has a prime factor, which must be a prime not on the list. Contradiction, so there are infinitely many primes. \(\blacksquare\)</p>"),
 dict(id="d86q6",sec="6D",kind="proof",tech="TF",min=6,q=r"Prove that for an integer \(n\), \(n\) is odd if and only if \(3n+1\) is even.",
  s=r"<p>Prove both directions.</p>"+
    r"<p>First direction: if \(n\) is odd, then \(3n+1\) is even. Let \(n=2k+1\), \(k\in\mathbb Z\).</p>"+
    A(r"3n+1&=3(2k+1)+1",
      r"&=6k+4",
      r"&=2(3k+2)&&\text{even}")+
    r"<p>Second direction: if \(3n+1\) is even, then \(n\) is odd. Prove the contrapositive: if \(n\) is even, then \(3n+1\) is odd. Let \(n=2k\).</p>"+
    A(r"3n+1&=6k+1",
      r"&=2(3k)+1&&\text{odd}")+
    r"<p>Both directions are true, so \(n\) is odd if and only if \(3n+1\) is even. \(\blacksquare\)</p>"),
 dict(id="d86q7",sec="6E",kind="worded",tech="TF",min=6,q=r"Give a counterexample to each statement.",parts=[r"For all real \(a,b\), if \(a^2=b^2\) then \(a=b\).",r"For all \(a,b\ge0\), \(\sqrt{a+b}=\sqrt a+\sqrt b\)."],chk=[("sqrt(2)-2","sqrt(2)-2")],
  s=r"<p><b>a.</b></p>"+
    r"<p>Let \(a=1\) and \(b=-1\).</p>"+
    A(r"a^2&=1",
      r"b^2&=1")+
    r"<p>So \(a^2=b^2\), but \(a\ne b\). The statement is false.</p>"+
    r"<p><b>b.</b></p>"+
    r"<p>Let \(a=1\) and \(b=1\).</p>"+
    A(r"\sqrt{a+b}&=\sqrt2",
      r"\sqrt a+\sqrt b&=1+1",
      r"&=2")+
    r"<p>\(\sqrt2\ne2\), so the statement is false.</p>"),
 dict(id="d86q8",sec="6F",kind="proof",tech="TF",q=r"Prove by induction that \(1+3+9+\dots+3^{n-1}=\dfrac{3^n-1}{2}\) for all \(n\in\mathbb N\).",chk=[("summation(3**(k-1),(k,1,n))","(3**n-1)/2")],
  s=r"<p>Base case: \(n=1\).</p>"+
    A(r"\text{LHS}&=1",
      r"\text{RHS}&=\frac{3^1-1}2",
      r"&=1&&\text{true}")+
    r"<p>Assume it's true for \(n=m\), where \(m\in\mathbb N\).</p>"+
    A(r"1+3+9+\dots+3^{m-1}&=\frac{3^m-1}2")+
    r"<p>Show it's true for \(n=m+1\).</p>"+
    A(r"1+3+\dots+3^{m-1}+3^m&=\frac{3^m-1}2+3^m&&\text{by the assumption}",
      r"&=\frac{3^m-1+2\times3^m}{2}",
      r"&=\frac{3\times3^m-1}{2}",
      r"&=\frac{3^{m+1}-1}{2}")+
    r"<p>So if it's true for \(m\), it's true for \(m+1\). It's true for \(1\), so by induction it's true for all \(n\in\mathbb N\). \(\blacksquare\)</p>"),
 dict(id="d86q9",sec="6F",kind="proof",tech="TF",q=r"Prove by induction that \(7^n-1\) is divisible by 6 for all \(n\in\mathbb N\).",chk=[("7*(6*k+1)-1","6*(7*k+1)")],
  s=r"<p>Base: \(7-1=6\). Assume \(7^m=6k+1\).</p>"+
    A(r"7^{m+1}-1&=7(6k+1)-1",
      r"&=42k+6",
      r"&=6(7k+1)")+
    r"<p>Divisible by 6, so by induction true for all \(n\). \(\blacksquare\)</p>"),
 dict(id="d86q10",sec="6F",kind="proof",tech="TF",q=r"Prove by induction that \(n!>2^n\) for all integers \(n\ge4\).",chk=[("factorial(4)>2**4","True")],
  s=r"<p>Base case: \(n=4\).</p>"+
    A(r"4!&=24",
      r"2^4&=16")+
    r"<p>\(24\gt16\), so it's true.</p>"+
    r"<p>Assume it's true for \(n=m\), where \(m\ge4\): \(m!\gt2^m\).</p>"+
    r"<p>Show it's true for \(n=m+1\).</p>"+
    A(r"(m+1)!&=(m+1)\,m!",
      r"&\gt(m+1)2^m&&\text{by the assumption}",
      r"&\gt2\times2^m&&\text{$m+1\gt2$}",
      r"&=2^{m+1}")+
    r"<p>So if it's true for \(m\), it's true for \(m+1\). It's true for \(4\), so by induction it's true for all integers \(n\ge4\). \(\blacksquare\)</p>"),
 dict(id="d86q11",sec="Mixed",kind="mc",tech="TF",q=r"The converse of “if \(x>2\) then \(x^2>4\)” is",opts=[r"if \(x^2>4\) then \(x>2\)",r"if \(x\le2\) then \(x^2\le4\)",r"if \(x^2\le4\) then \(x\le2\)",r"\(x>2\) and \(x^2\le4\)",r"\(x>2\) if and only if \(x^2>4\)"],
  s=r"""<p>The converse of "if \(P\) then \(Q\)" is "if \(Q\) then \(P\)". Swapping gives "if \(x^2\gt4\) then \(x\gt2\)".</p>"""+
    r"<p>(The converse is false: \(x=-3\) has \(x^2=9\gt4\) but isn't greater than \(2\). B is the inverse and C is the contrapositive.)</p>"+
    r"<p>\(\boxed{\text{A}}\)</p>"),
 dict(id="d86q12",sec="Mixed",kind="mc",tech="TF",q=r"A proof by contradiction that \(\sqrt2\) is irrational starts by assuming",opts=[r"\(\sqrt2\) is irrational",r"\(\sqrt2=\tfrac pq\) for integers \(p,q\) with no common factor",r"\(\sqrt2\) is an integer",r"\(p^2=2q^2\) has no solutions",r"\(\sqrt2>1\)"],
  s=r"""<p>A proof by contradiction assumes the opposite of what you want to prove. The opposite of "irrational" is "rational", and a rational number can be written as \(\tfrac pq\) for integers \(p\) and \(q\) with no common factor.</p>"""+
    r"<p>\(\boxed{\text{B}}\)</p>"),
 dict(id="d86q13",sec="Mixed",kind="ext",tech="TF",min=16,q=r"Sums of cubes.",parts=[r"Prove by induction that \(1^3+2^3+\dots+n^3=\left(\dfrac{n(n+1)}2\right)^2\).",r"Hence find \(11^3+12^3+\dots+20^3\)."],
  chk=[("summation(k**3,(k,1,n))","(n*(n+1)/2)**2"),("summation(k**3,(k,11,20))","41075")],
  s=r"<p><b>a.</b></p>"+
    r"<p>Base: \(1=1^2\). Assume true for \(n=m\).</p>"+
    A(r"\left(\frac{m(m+1)}2\right)^2+(m+1)^3&=(m+1)^2\left(\frac{m^2}{4}+m+1\right)",
      r"&=(m+1)^2\frac{(m+2)^2}{4}",
      r"&=\left(\frac{(m+1)(m+2)}2\right)^2")+
    r"<p>True for \(m+1\), so for all \(n\). \(\blacksquare\)</p>"+
    r"<p><b>b.</b></p>"+
    A(r"210^2-55^2&=44\,100-3025",
      r"&=\boxed{41\,075}")),
]))

# ---------------- Chapter 7, set 2 ----------------
X.append(dict(ch=7, focus="Second extra set for Chapter 7: more set and Boolean simplification, distributive laws by truth table, chained arguments, a majority-vote circuit and Karnaugh maps.", qs=[
 dict(id="d87q1",sec="7A",kind="drill",tech="TF",q=r"Simplify.",parts=[r"\((A\cup B)\cap(A'\cup B)\)",r"\(A\cap(A'\cup B)\)",r"\((A\cap B)'\cap A\)"],
  chk=[("simplify_logic((p|q)&(~p|q))","q"),("simplify_logic(p&(~p|q))","p&q"),("simplify_logic(~(p&q)&p)","p&~q")],
  s=r"<p><b>a.</b></p>"+
    A(r"(A\cup B)\cap(A'\cup B)&=(A\cap A')\cup B&&\text{distributive law}",
      r"&=\varnothing\cup B",
      r"&=\boxed{B}")+
    r"<p><b>b.</b></p>"+
    A(r"A\cap(A'\cup B)&=(A\cap A')\cup(A\cap B)&&\text{distributive law}",
      r"&=\varnothing\cup(A\cap B)",
      r"&=\boxed{A\cap B}")+
    r"<p><b>c.</b></p>"+
    A(r"(A\cap B)'\cap A&=(A'\cup B')\cap A&&\text{De Morgan's law}",
      r"&=(A'\cap A)\cup(B'\cap A)&&\text{distributive law}",
      r"&=\varnothing\cup(B'\cap A)",
      r"&=\boxed{A\cap B'}")),
 dict(id="d87q2",sec="7B",kind="drill",tech="TF",q=r"Two branches are in parallel: one has switches \(x\) and \(y\) in series, the other \(x\) and \(y'\) in series. This combination is in series with switch \(z\). Write and simplify the Boolean expression.",
  chk=[("simplify_logic(((p&q)|(p&~q))&s)","p&s")],
  s=A(r"\text{first branch}&=xy",
      r"\text{second branch}&=xy'",
      r"\text{whole circuit}&=(xy+xy')z&&\text{parallel adds, series multiplies}",
      r"&=x(y+y')z&&\text{distributive law}",
      r"&=\boxed{xz}&&\text{$y+y'=1$}")+
    r"<p>The circuit works like switches \(x\) and \(z\) in series.</p>"),
 dict(id="d87q3",sec="7C",kind="drill",tech="TF",q=r"Boolean algebra.",parts=[r"Prove \(x+x'y=x+y\).",r"Simplify \(x'y'z'+x'y'z\)."],chk=[("simplify_logic(p|(~p&q))","p|q"),("simplify_logic((~p&~q&~s)|(~p&~q&s))","~p&~q")],
  s=r"<p><b>a.</b></p>"+
    A(r"\text{LHS}&=x+x'y",
      r"&=(x+x')(x+y)&&\text{distributive law}",
      r"&=1\cdot(x+y)&&\text{$x+x'=1$}",
      r"&=x+y",
      r"&=\text{RHS}")+
    r"<p>as required.</p>"+
    r"<p><b>b.</b></p>"+
    A(r"x'y'z'+x'y'z&=x'y'(z'+z)&&\text{distributive law}",
      r"&=x'y'\cdot1&&\text{$z'+z=1$}",
      r"&=\boxed{x'y'}")),
 dict(id="d87q4",sec="7D",kind="drill",tech="TF",q=r"Show with a truth table that \(p\Rightarrow(q\Rightarrow p)\) is a tautology.",chk=[("simplify_logic(p>>(q>>p))","True")],
  s=r"<p>Find \(q\Rightarrow p\) first, then \(p\Rightarrow(q\Rightarrow p)\).</p>"+
    TT(["p","q","q\\Rightarrow p","p\\Rightarrow(q\\Rightarrow p)"],[V(0),V(1),lambda a,b:imp(b,a),lambda a,b:imp(a,imp(b,a))],2)+
    r"<p>The last column is T in every row, so the statement is a tautology.</p>"),
 dict(id="d87q5",sec="7D",kind="drill",tech="TF",q=r"Use a truth table to show \(p\vee(q\wedge r)\equiv(p\vee q)\wedge(p\vee r)\).",chk=[("simplify_logic(Equivalent(p|(q&s),(p|q)&(p|s)))","True")],
  s=TT(["p","q","r","p\\vee(q\\wedge r)","(p\\vee q)\\wedge(p\\vee r)"],[V(0),V(1),V(2),lambda a,b,c:a or (b and c),lambda a,b,c:(a or b) and (a or c)],3)+
    r"<p>The last two columns agree in all 8 rows.</p>"),
 dict(id="d87q6",sec="7E",kind="worded",tech="TF",q=r"Is this argument valid? “If it is a weekday, I go to school. If I go to school, I catch the bus. Today I did not catch the bus. Therefore today is not a weekday.”",
  chk=[("simplify_logic(((p>>q)&(q>>s)&~s)>>~p)","True")],
  s=r"""<p>Let \(p\) be "it's a weekday", \(q\) be "I go to school" and \(r\) be "I catch the bus".</p>"""+
    A(r"\text{premises}&:\ p\Rightarrow q,\ q\Rightarrow r,\ \neg r",
      r"\text{conclusion}&:\ \neg p")+
    r"<p>Work through the premises.</p>"+
    A(r"p\Rightarrow q\text{ and }q\Rightarrow r&\ \text{give}\ p\Rightarrow r&&\text{chain rule}",
      r"p\Rightarrow r\text{ and }\neg r&\ \text{give}\ \neg p&&\text{modus tollens}")+
    r"<p>The conclusion follows from the premises.</p>"+
    r"<p>\(\boxed{\text{Valid}}\)</p>"),
 dict(id="d87q7",sec="7F",kind="worded",tech="TF",q=r"Design a circuit that outputs 1 when at least two of the three inputs \(x,y,z\) are 1 (a majority vote). Give a truth table and a simple expression.",
  chk=[("simplify_logic((p&q&~s)|(p&~q&s)|(~p&q&s)|(p&q&s))","(p&q)|(p&s)|(q&s)")],
  s=TT(["x","y","z","f"],[V(0),V(1),V(2),lambda a,b,c:a+b+c>=2],3)+
    A(r"f&=\boxed{xy+yz+xz}")),
 dict(id="d87q8",sec="7G",kind="drill",tech="TF",q=r"Use a Karnaugh map to simplify \(f=x'y'z+x'yz+xy'z+xyz+xyz'\).",chk=[("simplify_logic((~p&~q&s)|(~p&q&s)|(p&~q&s)|(p&q&s)|(p&q&~s))","s|(p&q)")],
  s=KM({"001","011","101","111","110"})+
    r"<p>Columns \(01\) and \(11\) are full: a block of four giving \(z\). Pair \(xyz'\) with \(xyz\) for \(xy\).</p>"+
    A(r"f&=\boxed{z+xy}")),
 dict(id="d87q9",sec="Mixed",kind="mc",tech="TF",q=r"\(\neg(p\wedge q)\) is equivalent to",opts=[r"\(\neg p\wedge\neg q\)",r"\(\neg p\vee\neg q\)",r"\(p\vee q\)",r"\(\neg p\vee q\)",r"\(p\Rightarrow q\)"],chk=[("simplify_logic(Equivalent(~(p&q),~p|~q))","True")],
  s=r"""<p>"Not both" means at least one of them is false.</p>"""+
    A(r"\neg(p\wedge q)&\equiv\neg p\vee\neg q&&\text{De Morgan's law}")+
    r"<p>\(\boxed{\text{B}}\)</p>"),
 dict(id="d87q10",sec="Mixed",kind="mc",tech="TF",q=r"Which statement is equivalent to \(p\Rightarrow q\)?",opts=[r"\(q\Rightarrow p\)",r"\(\neg p\Rightarrow\neg q\)",r"\(\neg q\Rightarrow\neg p\)",r"\(p\wedge q\)",r"\(p\Leftrightarrow q\)"],chk=[("simplify_logic(Equivalent(p>>q,~q>>~p))","True")],
  s=r"<p>An implication is equivalent to its contrapositive: swap the two parts and negate both.</p>"+
    A(r"p\Rightarrow q&\equiv\neg q\Rightarrow\neg p")+
    r"<p>(A is the converse and B is the inverse. Neither is equivalent to \(p\Rightarrow q\).)</p>"+
    r"<p>\(\boxed{\text{C}}\)</p>"),
 dict(id="d87q11",sec="Mixed",kind="mc",tech="TF",q=r"A three-input function outputs 1 exactly when one input is 1. How many 1s are in its truth table?",opts=[r"\(1\)",r"\(2\)",r"\(3\)",r"\(4\)",r"\(8\)"],chk=[("binomial(3,1)","3")],
  s=r"<p>The single \(1\) can be in any of the three positions: \(100\), \(010\) or \(001\).</p>"+
    A(r"\binom31&=3")+
    r"<p>\(\boxed{\text{C}}\)</p>"),
 dict(id="d87q12",sec="Mixed",kind="ext",tech="TF",min=16,q=r"A committee light \(L\) turns on when the chair \(x\) votes yes and at least one of the other two members \(y,z\) votes yes.",
  parts=[r"Write a Boolean expression for \(L\).",r"For how many of the 8 voting patterns is the light on?",r"Draw a circuit using one OR and one AND gate.",r"The rule changes: the light turns on if the chair votes yes, or if both other members vote yes. Write and count the new expression."],
  chk=[("simplify_logic(p|(q&s))","p|(q&s)")],
  s=r"<p><b>a.</b></p>"+
    r"""<p>"At least one of \(y\), \(z\)" is \(y+z\). "The chair and" multiplies it by \(x\).</p>"""+
    r"<p>\(\boxed{L=x(y+z)}\)</p>"+
    r"<p><b>b.</b></p>"+
    r"<p>The light needs \(x=1\), which leaves \(4\) patterns of \(y\) and \(z\). It's off when \(y=z=0\).</p>"+
    A(r"4-1&=\boxed{3}")+
    r"<p><b>c.</b></p>"+
    r"<p>Feed \(y\) and \(z\) into an OR gate. Then feed that output and \(x\) into an AND gate.</p>"+
    r"<p><b>d.</b></p>"+
    r"""<p>"Both other members" is \(yz\), and "or" adds.</p>"""+
    r"<p>\(\boxed{L=x+yz}\)</p>"+
    A(r"x=1&:\ 4\text{ patterns}",
      r"x=0,\ y=z=1&:\ 1\text{ more pattern}",
      r"4+1&=\boxed{5}")),
]))

# ---------------- Chapter 8, set 2 ----------------
X.append(dict(ch=8, focus="Second extra set for Chapter 8: tracing while loops, ordering conditions, finding a maximum, functions, iteration for square roots and converting to binary.", qs=[
 dict(id="d88q1",sec="8A",kind="drill",tech="TF",q=r"Trace the algorithm for \(a=48\), \(b=18\). What does it compute?"+PRE("""
input a, b
while a ≠ b
    if a > b then
        a ← a − b
    else
        b ← b − a
    end if
end while
print a"""),chk=[("gcd(48,18)","6")],
  s=r"<p>Each pass subtracts the smaller number from the larger.</p>"+
    A(r"(a,b)&=(48,18)",
      r"a=48-18:\ (a,b)&=(30,18)",
      r"a=30-18:\ (a,b)&=(12,18)",
      r"b=18-12:\ (a,b)&=(12,6)",
      r"a=12-6:\ (a,b)&=(6,6)&&\text{$a=b$, so stop}")+
    r"<p>Output: \(\boxed{6}\)</p>"+
    r"<p>It computes the highest common factor, by repeated subtraction.</p>"),
 dict(id="d88q2",chk=[("''.join((lambda g: 'A' if g>=80 else 'B' if g>=65 else 'C' if g>=50 else 'N')(g) for g in (79,50,49))=='BCN'","True")],sec="8B",kind="drill",tech="TF",q=r"A grading algorithm:"+PRE("""
input mark
if mark ≥ 80 then grade ← "A"
else if mark ≥ 65 then grade ← "B"
else if mark ≥ 50 then grade ← "C"
else grade ← "N"
end if
print grade"""),parts=[r"Find the output for marks 79, 50 and 49.",r"What goes wrong if the test “mark ≥ 50” is moved to the top?"],
  s=r"<p><b>a.</b></p>"+
    r"<p>Go down the tests and stop at the first one that's true.</p>"+
    A(r"79&:\ 79\lt80,\ 79\ge65,\ \text{so B}",
      r"50&:\ 50\lt65,\ 50\ge50,\ \text{so C}",
      r"49&:\ 49\lt50,\ \text{so N}")+
    r"<p><b>b.</b></p>"+
    r"""<p>Only the first true branch runs. A mark of \(90\) would pass the test "mark \(\ge50\)" first and get C, and so would every other mark of \(50\) or more. No one could get an A or a B.</p>"""),
 dict(id="d88q3",chk=[("max([4,9,2,9,7])","9")],sec="8C",kind="worded",tech="TF",q=r"Write pseudocode that inputs a list \(L\) of \(n\) numbers and prints the largest. Trace it for \(L=[4,9,2,9,7]\).",
  s=PRE("""
input L, n
max ← L[1]
for i from 2 to n
    if L[i] > max then
        max ← L[i]
    end if
end for
print max""")+
    r"<p>Trace: max \(=4\to9\) (stays 9 for 2, 9, 7). Output \(\boxed{9}\).</p>"),
 dict(id="d88q4",sec="8C",kind="drill",tech="TF",q=r"Find the output."+PRE("""
s ← 0
k ← 1
while s < 50
    s ← s + k²
    k ← k + 1
end while
print k − 1, s"""),chk=[("1+4+9+16+25","55")],
  s=A(r"s&=0+1^2",
      r"&=1&&\text{$k$ becomes $2$}",
      r"s&=1+2^2",
      r"&=5&&\text{$k$ becomes $3$}",
      r"s&=5+3^2",
      r"&=14&&\text{$k$ becomes $4$}",
      r"s&=14+4^2",
      r"&=30&&\text{$k$ becomes $5$}",
      r"s&=30+5^2",
      r"&=55&&\text{$k$ becomes $6$}")+
    r"<p>\(55\lt50\) is false, so the loop stops with \(k-1=5\) and \(s=55\).</p>"+
    r"<p>Output: \(\boxed{5,\ 55}\)</p>"),
 dict(id="d88q5",sec="8D",kind="drill",tech="TF",q=r"A function is defined below."+PRE("""
define g(n)
    c ← 0
    while n mod 2 = 0
        n ← n / 2
        c ← c + 1
    end while
    return c"""),parts=[r"Find \(g(48)\) and \(g(40)\).",r"Describe what \(g\) returns. What happens for \(n=0\)?"],chk=[("multiplicity(2,48)","4"),("multiplicity(2,40)","3")],
  s=r"<p><b>a.</b></p>"+
    r"<p>Halve until the number is odd, and count the halvings.</p>"+
    A(r"g(48)&:\ 48\to24\to12\to6\to3",
      r"g(48)&=\boxed{4}",
      r"g(40)&:\ 40\to20\to10\to5",
      r"g(40)&=\boxed{3}")+
    r"<p><b>b.</b></p>"+
    r"<p>\(g\) returns how many times \(2\) divides \(n\), which is the power of \(2\) in the prime factorisation of \(n\).</p>"+
    r"<p>When \(n=0\), \(0\bmod2=0\) and \(0\div2=0\). The test is always true, so the loop never ends.</p>"),
 dict(id="d88q6",sec="8D",kind="worded",tech="TF",q=r"The rule \(x_{n+1}=\tfrac12\left(x_n+\dfrac2{x_n}\right)\), with \(x_0=1\), is iterated.",parts=[r"Find \(x_1,x_2,x_3\), to five decimal places where needed.",r"What number do the values approach, and why?"],
  chk=[("(1+2)/Rational(2)","Rational(3,2)"),("(Rational(3,2)+2/Rational(3,2))/2","Rational(17,12)"),("N((Rational(17,12)+2/Rational(17,12))/2)","1.41422")],
  s=r"<p><b>a.</b></p>"+
    A(r"x_1&=\tfrac12\left(1+\tfrac21\right)",
      r"&=1.5",
      r"x_2&=\tfrac12\left(1.5+\tfrac2{1.5}\right)",
      r"&=\tfrac{17}{12}",
      r"&\approx1.41667",
      r"x_3&=\tfrac12\left(\tfrac{17}{12}+\tfrac{24}{17}\right)",
      r"&\approx1.41422")+
    r"<p><b>b.</b></p>"+
    r"<p>Suppose the values settle at \(L\). Then \(x_n\) and \(x_{n+1}\) are both \(L\).</p>"+
    A(r"L&=\tfrac12\left(L+\tfrac2L\right)",
      r"2L&=L+\tfrac2L",
      r"L&=\tfrac2L",
      r"L^2&=2")+
    r"<p>The terms are positive, so they approach \(\sqrt2\approx1.41421\).</p>"),
 dict(id="d88q7",sec="8B",kind="drill",tech="TF",q=r"Find the output."+PRE("""
s ← 0
for i from 1 to 10
    if i mod 3 = 0 then
        s ← s + i
    end if
end for
print s"""),chk=[("3+6+9","18")],s=r"<p>\(s\) changes only when \(i\) is a multiple of \(3\), so when \(i=3\), \(6\) and \(9\).</p>"+
    A(r"s&=3+6+9",
      r"&=\boxed{18}")),
 dict(id="d88q8",sec="Mixed",kind="mc",tech="TF",q=r"What is printed?"+PRE("""
n ← 1
while n < 100
    n ← 3n
end while
print n"""),opts=[r"\(81\)",r"\(99\)",r"\(100\)",r"\(243\)",r"\(729\)"],chk=[("3**5","243")],
  s=A(r"n&=3",
      r"n&=9",
      r"n&=27",
      r"n&=81&&\text{$81\lt100$, so the loop runs again}",
      r"n&=243&&\text{not less than $100$, so stop}")+
    r"<p>It prints \(243\).</p>"+
    r"<p>\(\boxed{\text{D}}\)</p>"),
 dict(id="d88q9",sec="Mixed",kind="mc",tech="TF",q=r"In the nested loops “for i from 1 to 10, for j from 1 to i, count ← count + 1”, with count starting at 0, the final count is",opts=[r"\(10\)",r"\(45\)",r"\(55\)",r"\(100\)",r"\(110\)"],chk=[("summation(k,(k,1,10))","55")],
  s=r"<p>For each \(i\), the inner loop adds \(1\) to count \(i\) times.</p>"+
    A(r"\text{count}&=1+2+\dots+10",
      r"&=\frac{10\times11}2",
      r"&=55")+
    r"<p>\(\boxed{\text{C}}\)</p>"),
 dict(id="d88q10",sec="Mixed",kind="mc",tech="TF",q=r"What is printed?"+PRE("""
x ← 10
y ← 4
if x mod y = 2 then x ← x + y else x ← x − y
print x"""),opts=[r"\(2\)",r"\(6\)",r"\(10\)",r"\(14\)",r"\(40\)"],chk=[("10 % 4","2")],
  s=A(r"10\bmod4&=2&&\text{the test is true}",
      r"x&=x+y",
      r"&=10+4",
      r"&=14")+
    r"<p>\(\boxed{\text{D}}\)</p>"),
 dict(id="d88q11",sec="Mixed",kind="ext",tech="TF",min=18,q=r"A natural number can be written in binary by repeatedly dividing by 2 and recording the remainders.",
  parts=[r"Carry out the process for 13 and write 13 in binary.",r"Write pseudocode that inputs \(n\ge1\) and prints its binary digits, last digit first.",r"How many binary digits does 1000 have? Explain.",r"Change one line of your algorithm so it writes numbers in base 3, and use it to write 13 in base 3."],
  chk=[("int('1101',2)","13"),("len(bin(1000))-2","10"),("int('111',3)","13")],
  s=r"<p><b>a.</b></p>"+
    A(r"13&=2\times6+1",
      r"6&=2\times3+0",
      r"3&=2\times1+1",
      r"1&=2\times0+1")+
    r"<p>Read the remainders from the bottom up: \(\boxed{1101_2}\)</p>"+
    r"<p><b>b.</b></p>"+
    PRE("""
input n
while n > 0
    print n mod 2
    n ← (n − (n mod 2)) / 2
end while""")+
    r"<p><b>c.</b></p>"+
    r"<p>A number has \(10\) binary digits when it's at least \(2^9\) and less than \(2^{10}\).</p>"+
    A(r"2^9&=512",
      r"2^{10}&=1024",
      r"512&\le1000\lt1024")+
    r"<p>So \(1000\) has \(\boxed{10}\) binary digits.</p>"+
    r"<p><b>d.</b></p>"+
    r"<p>Change each \(2\) to \(3\), so the algorithm divides by \(3\) and prints \(n\bmod3\).</p>"+
    A(r"13&=3\times4+1",
      r"4&=3\times1+1",
      r"1&=3\times0+1")+
    r"<p>Read the remainders from the bottom up: \(\boxed{111_3}\)</p>"),
]))

# ---------------- Chapter 9, set 2 ----------------
X.append(dict(ch=9, focus="Second extra set for Chapter 9: counting digits, ordered selections, restricted arrangements, repeated letters, lotto odds, committee conditions, Pascal's triangle, pigeonhole and inclusion–exclusion.", qs=[
 dict(id="d89q1",sec="9A",kind="drill",tech="TF",q=r"Three-digit numbers.",parts=[r"How many three-digit numbers have every digit odd?",r"How many have at least one even digit?"],chk=[("5**3","125"),("900-125","775")],
  s=r"<p><b>a.</b></p>"+
    r"<p>Each digit can be \(1\), \(3\), \(5\), \(7\) or \(9\).</p>"+
    A(r"5\times5\times5&=\boxed{125}")+
    r"<p><b>b.</b></p>"+
    r"<p>Use the complement. The three-digit numbers are \(100\) to \(999\).</p>"+
    A(r"999-100+1&=900",
      r"900-125&=\boxed{775}")),
 dict(id="d89q2",sec="9B",kind="drill",tech="TF",q=r"Ordered selections.",parts=[r"In how many ways can gold, silver and bronze be awarded among 8 runners?",r"In how many ways can 5 of 8 different books be arranged on a shelf?"],chk=[("8*7*6","336"),("factorial(8)/factorial(3)","6720")],
  s=r"<p>Order matters, so use permutations.</p>"+
    r"<p><b>a.</b></p>"+
    A(r"{}^8P_3&=8\times7\times6",
      r"&=\boxed{336}")+
    r"<p><b>b.</b></p>"+
    A(r"{}^8P_5&=\frac{8!}{3!}",
      r"&=8\times7\times6\times5\times4",
      r"&=\boxed{6720}")),
 dict(id="d89q3",sec="9C",kind="drill",tech="TF",q=r"The letters of TRIANGLE are arranged in a row.",parts=[r"How many arrangements have the vowels I, A, E together?",r"How many begin and end with a consonant?"],chk=[("factorial(6)*factorial(3)","4320"),("5*4*factorial(6)","14400")],
  s=r"<p>TRIANGLE has \(8\) different letters: \(3\) vowels (I, A, E) and \(5\) consonants.</p>"+
    r"<p><b>a.</b></p>"+
    r"<p>Treat the vowels as one block. That gives \(6\) items, and the vowels can be arranged inside the block.</p>"+
    A(r"6!\times3!&=720\times6",
      r"&=\boxed{4320}")+
    r"<p><b>b.</b></p>"+
    r"<p>Fill the two ends first.</p>"+
    A(r"\text{first letter}&:\ 5\text{ consonants}",
      r"\text{last letter}&:\ 4\text{ consonants left}",
      r"\text{middle}&:\ 6!\text{ ways}",
      r"5\times4\times6!&=20\times720",
      r"&=\boxed{14\,400}")),
 dict(id="d89q4",sec="9D",kind="drill",tech="TF",q=r"How many arrangements are there of the letters of MISSISSIPPI?",chk=[("factorial(11)/(factorial(4)*factorial(4)*factorial(2))","34650")],
  s=r"<p>MISSISSIPPI has \(11\) letters: four I, four S, two P and one M.</p>"+
    A(r"\frac{11!}{4!\,4!\,2!}&=\frac{39\,916\,800}{24\times24\times2}&&\text{divide by the repeats}",
      r"&=\boxed{34\,650}")),
 dict(id="d89q5",sec="9E",kind="worded",tech="TF",q=r"A lotto game draws 6 numbers from 45. How many different draws are possible, and what is the chance one ticket matches all six?",chk=[("binomial(45,6)","8145060")],
  s=r"<p>Order doesn't matter, so use a combination.</p>"+
    A(r"\binom{45}{6}&=\frac{45!}{6!\,39!}",
      r"&=\boxed{8\,145\,060}")+
    r"<p>Only one of these draws matches the ticket, and all are equally likely.</p>"+
    A(r"\Pr(\text{all six})&=\boxed{\tfrac{1}{8\,145\,060}}")),
 dict(id="d89q6",sec="9F",kind="drill",tech="TF",q=r"A committee of 5 is chosen from 6 boys and 5 girls. How many committees have more girls than boys?",chk=[("binomial(5,3)*binomial(6,2)+binomial(5,4)*6+1","181")],
  s=r"<p>More girls than boys means \(3\), \(4\) or \(5\) girls.</p>"+
    A(r"3\text{ girls, }2\text{ boys: }\binom53\binom62&=10\times15",
      r"&=150",
      r"4\text{ girls, }1\text{ boy: }\binom54\binom61&=5\times6",
      r"&=30",
      r"5\text{ girls: }\binom55&=1")+
    r"<p>Add the cases.</p>"+
    A(r"150+30+1&=\boxed{181}")),
 dict(id="d89q7",sec="9G",kind="drill",tech="TF",q=r"Pascal's triangle.",parts=[r"Write row 6 of Pascal's triangle and find its sum.",r"How many subsets of \(\{1,2,\dots,8\}\) have at least two elements?"],chk=[("sum(binomial(6,k_) for k_ in range(7))","64"),("2**8-1-8","247")],
  s=r"<p><b>a.</b></p>"+
    r"<p>Row \(6\) is \(\binom60,\binom61,\ldots,\binom66\).</p>"+
    A(r"&1\quad6\quad15\quad20\quad15\quad6\quad1",
      r"\text{sum}&=2^6",
      r"&=\boxed{64}")+
    r"<p><b>b.</b></p>"+
    r"<p>Subtract the subsets with \(0\) or \(1\) elements from all the subsets.</p>"+
    A(r"2^8-\binom80-\binom81&=256-1-8",
      r"&=\boxed{247}")),
 dict(id="d89q8",sec="9H",kind="proof",tech="TF",q=r"Prove that if six different numbers are chosen from \(1,2,\dots,10\), two of them add to 11.",
  s=r"<p>Split the numbers into the five pairs \(\{1,10\},\{2,9\},\{3,8\},\{4,7\},\{5,6\}\), each adding to 11.</p>"+
    r"<p>Six numbers go into five pairs, so by the pigeonhole principle two chosen numbers share a pair, and they add to 11. \(\blacksquare\)</p>"),
 dict(id="d89q9",sec="9I",kind="worded",tech="TF",q=r"How many of \(1,2,\dots,100\) are divisible by none of 2, 3 and 5?",chk=[("len([k_ for k_ in range(1,101) if k_%2 and k_%3 and k_%5])","26")],
  s=r"<p>Let \(A_k\) be the set of multiples of \(k\) from \(1\) to \(100\).</p>"+
    A(r"|A_2|=50,\ |A_3|&=33,\ |A_5|=20",
      r"|A_2\cap A_3|&=16&&\text{multiples of $6$}",
      r"|A_2\cap A_5|&=10&&\text{multiples of $10$}",
      r"|A_3\cap A_5|&=6&&\text{multiples of $15$}",
      r"|A_2\cap A_3\cap A_5|&=3&&\text{multiples of $30$}")+
    r"<p>Use inclusion–exclusion.</p>"+
    A(r"|A_2\cup A_3\cup A_5|&=50+33+20-16-10-6+3",
      r"&=74",
      r"100-74&=\boxed{26}")),
 dict(id="d89q10",sec="Mixed",kind="mc",tech="TF",q=r"\(\binom83\) equals",opts=[r"\(24\)",r"\(56\)",r"\(112\)",r"\(336\)",r"\(512\)"],chk=[("binomial(8,3)","56")],
  s=A(r"\binom83&=\frac{8\times7\times6}{3\times2\times1}",
      r"&=\frac{336}6",
      r"&=56")+
    r"<p>\(\boxed{\text{B}}\)</p>"),
 dict(id="d89q11",sec="Mixed",kind="mc",tech="TF",q=r"Twelve people each shake hands once with every other person. The number of handshakes is",opts=[r"\(12\)",r"\(24\)",r"\(66\)",r"\(132\)",r"\(144\)"],chk=[("binomial(12,2)","66")],
  s=r"<p>Each handshake is a pair of people, and order doesn't matter.</p>"+
    A(r"\binom{12}2&=\frac{12\times11}2",
      r"&=66")+
    r"<p>\(\boxed{\text{C}}\)</p>"),
 dict(id="d89q12",sec="Mixed",kind="mc",tech="TF",q=r"The number of different arrangements of the letters of BOOK is",opts=[r"\(6\)",r"\(12\)",r"\(18\)",r"\(24\)",r"\(48\)"],chk=[("factorial(4)/2","12")],
  s=r"<p>BOOK has \(4\) letters, with two O.</p>"+
    A(r"\frac{4!}{2!}&=\frac{24}2",
      r"&=12")+
    r"<p>\(\boxed{\text{B}}\)</p>"),
 dict(id="d89q13",sec="Mixed",kind="ext",tech="TF",min=16,q=r"A path on a grid goes from \((0,0)\) to \((5,3)\) using unit steps right (R) or up (U).",
  parts=[r"How many paths are there?",r"How many pass through \((2,1)\)?",r"How many avoid \((2,1)\)?",r"A path is chosen at random. Find the probability it passes through \((2,1)\)."],
  chk=[("binomial(8,3)","56"),("binomial(3,1)*binomial(5,2)","30"),("Rational(30,56)","Rational(15,28)")],
  s=r"<p><b>a.</b></p>"+
    A(r"\binom83&=\boxed{56}&&\text{choose where the 3 U steps go}")+
    r"<p><b>b.</b></p>"+
    A(r"\binom31\binom52&=3\times10=\boxed{30}")+
    r"<p><b>c.</b></p>"+
    A(r"56-30&=\boxed{26}")+
    r"<p><b>d.</b></p>"+
    A(r"\frac{30}{56}&=\boxed{\frac{15}{28}}")),
]))

# ---------------- Chapter 11, set 2 ----------------
X.append(dict(ch=11, focus="Second extra set for Chapter 11: matrix equations, powers and patterns, using a matrix identity to find an inverse, systems with a parameter, and a population transition matrix.", qs=[
 dict(id="d90q1",sec="11B",kind="drill",tech="TF",q=r"Find \(x\) and \(y\) if \("+M([["x",3],[2,"y"]])+"+"+M([[1,-1],["y",4]])+"="+M([[5,2],[5,7]])+r"\).",chk=[("4+1","5"),("2+3","5"),("3+4","7")],
  s=A(r"x+1&=5",
      r"x&=4",
      r"2+y&=5",
      r"y&=3\quad(\text{check: }y+4=7)")+
    r"<p>\(\boxed{x=4,\ y=3}\)</p>"),
 dict(id="d90q2",sec="11D",kind="drill",tech="TF",q=r"Let \(A="+M([[1,2],[3,4]])+r"\).",parts=[r"Find \(A^2\).",r"Show that \(A^2-5A-2I=O\).",r"Hence show that \(A^{-1}=\tfrac12(A-5I)\), and find \(A^{-1}\)."],
  chk=[("Matrix([[1,2],[3,4]])**2-5*Matrix([[1,2],[3,4]])-2*eye(2)","zeros(2,2)"),("Matrix([[1,2],[3,4]]).inv()","(Matrix([[1,2],[3,4]])-5*eye(2))/2")],
  s=r"<p><b>a.</b></p>"+
    A(r" A^2&=\boxed{\begin{bmatrix}7&10\\15&22\end{bmatrix}}")+
    r"<p><b>b.</b></p>"+
    A(r"\begin{bmatrix}7&10\\15&22\end{bmatrix}-\begin{bmatrix}5&10\\15&20\end{bmatrix}-\begin{bmatrix}2&0\\0&2\end{bmatrix}&=\begin{bmatrix}0&0\\0&0\end{bmatrix}")+
    r"<p><b>c.</b></p>"+
    A(r" A(A-5I)&=2I",
      r"A^{-1}&=\tfrac12(A-5I)",
      r"&=\boxed{\begin{bmatrix}-2&1\\\tfrac32&-\tfrac12\end{bmatrix}}")),
 dict(id="d90q3",sec="11C",kind="drill",tech="TF",q=r"Let \(P="+M([[1,1],[0,1]])+r"\). Find \(P^2\) and \(P^3\), and suggest a formula for \(P^n\).",chk=[("Matrix([[1,1],[0,1]])**3","Matrix([[1,3],[0,1]])")],
  s=A(r"P^2&=\begin{bmatrix}1&2\\0&1\end{bmatrix}",
      r"P^3&=\begin{bmatrix}1&3\\0&1\end{bmatrix}",
      r"P^n&=\boxed{\begin{bmatrix}1&n\\0&1\end{bmatrix}}")+
    r"<p>(Each multiplication by \(P\) adds 1 to the top-right entry.)</p>"),
 dict(id="d90q4",sec="11D",kind="drill",tech="TF",q=r"Find the matrix \(X\) with \("+M([[2,1],[5,3]])+"X="+M([[1,0],[2,1]])+r"\).",chk=[("Matrix([[2,1],[5,3]]).inv()*Matrix([[1,0],[2,1]])","Matrix([[1,-1],[-1,2]])")],
  s=A(r"\det&=6-5=1",
      r"A^{-1}&=\begin{bmatrix}3&-1\\-5&2\end{bmatrix}",
      r"X&=A^{-1}B",
      r"&=\begin{bmatrix}3&-1\\-5&2\end{bmatrix}\begin{bmatrix}1&0\\2&1\end{bmatrix}",
      r"&=\boxed{\begin{bmatrix}1&-1\\-1&2\end{bmatrix}}")),
 dict(id="d90q5",sec="11E",kind="drill",tech="TF",q=r"Consider \(3x-2y=4\) and \(kx+4y=1\).",parts=[r"For which \(k\) is there a unique solution?",r"Solve the system when \(k=1\)."],chk=[("Matrix([[3,-2],[1,4]]).inv()*Matrix([4,1])","Matrix([Rational(9,7),Rational(-1,14)])")],
  s=r"<p><b>a.</b></p>"+
    A(r"\det&=12+2k\ne0",
      r"&\boxed{k\ne-6}")+
    r"<p><b>b.</b></p>"+
    A(r"\begin{bmatrix}x\\y\end{bmatrix}&=\frac1{14}\begin{bmatrix}4&2\\-1&3\end{bmatrix}\begin{bmatrix}4\\1\end{bmatrix}",
      r"&=\frac1{14}\begin{bmatrix}18\\-1\end{bmatrix}")+
    r"<p>\(\boxed{x=\tfrac97,\ y=-\tfrac1{14}}\)</p>"),
 dict(id="d90q6",sec="11F",kind="drill",tech="TF",q=r"Find \(\det"+M([[2,0,1],[1,3,-1],[0,1,4]])+r"\).",chk=[("Matrix([[2,0,1],[1,3,-1],[0,1,4]]).det()","27")],
  s=A(r"&2\begin{vmatrix}3&-1\\1&4\end{vmatrix}-0+1\begin{vmatrix}1&3\\0&1\end{vmatrix}",
      r"&=2(13)+1(1)",
      r"&=\boxed{27}")),
 dict(id="d90q7",sec="11G",kind="worded",tech="CAS",q=r"A jar holds 12 coins, all $1, $2 or $5, worth $30 in total. There are twice as many $2 coins as $5 coins. How many of each are there?",
  chk=[("Matrix([[1,1,1],[1,2,5],[0,1,-2]]).inv()*Matrix([12,30,0])","Matrix([3,6,3])")],
  s=r"<p>Let \(x\), \(y\) and \(z\) be the numbers of one-, two- and five-dollar coins.</p>"+
    A(r"x+y+z&=12&&\text{number of coins}",
      r"x+2y+5z&=30&&\text{total value}",
      r"y&=2z&&\text{twice as many}")+
    r"<p>Solve with CAS, or substitute \(y=2z\) into the first two equations.</p>"+
    A(r"x+3z&=12",
      r"x+9z&=30",
      r"6z&=18&&\text{subtract}",
      r"z&=3",
      r"y&=2\times3",
      r"&=6",
      r"x&=12-9",
      r"&=3")+
    r"<p>\(\boxed{3\text{ of }\$1,\ 6\text{ of }\$2,\ 3\text{ of }\$5}\)</p>"),
 dict(id="d90q8",sec="11G",kind="worded",tech="TF",q=r"Show that the system \(x+y+z=3\), \(2x-y+z=2\), \(3x+2z=5\) does not have a unique solution, and give the general solution using \(z=t\).",
  chk=[("Matrix([[1,1,1],[2,-1,1],[3,0,2]]).det()","0"),("simplify((5-2*t)/3+(4-t)/3+t)","3")],
  s=r"<p>Equation 3 is the sum of equations 1 and 2, so there are only two independent equations (the determinant is 0) and infinitely many solutions.</p>"+
    A(r"z=t:\ 3x&=5-2t",
      r"x&=\tfrac{5-2t}3",
      r"y&=3-x-t=\tfrac{4-t}3")+
    r"<p>\(\boxed{(x,y,z)=\left(\tfrac{5-2t}3,\ \tfrac{4-t}3,\ t\right),\ t\in\mathbb R}\)</p>"),
 dict(id="d90q9",chk=[("(Matrix([[1,2],[3,5]])*Matrix([[2,1],[1,1]])).inv()-Matrix([[2,1],[1,1]]).inv()*Matrix([[1,2],[3,5]]).inv()","zeros(2)")],sec="Mixed",kind="mc",tech="TF",q=r"For invertible matrices \(A\) and \(B\) of the same order, \((AB)^{-1}\) equals",opts=[r"\(A^{-1}B^{-1}\)",r"\(B^{-1}A^{-1}\)",r"\(BA\)",r"\((BA)^{-1}\)",r"\(A^{-1}+B^{-1}\)"],
  s=r"<p>The inverse of a product reverses the order. Check by multiplying.</p>"+
    A(r"(AB)(B^{-1}A^{-1})&=A(BB^{-1})A^{-1}",
      r"&=AIA^{-1}",
      r"&=AA^{-1}",
      r"&=I")+
    r"<p>\(\boxed{\text{B}}\)</p>"),
 dict(id="d90q10",chk=[("solve(Matrix([[2,3],[1,k]]).det(),k)","[Rational(3,2)]")],sec="Mixed",kind="mc",tech="TF",q=r"\("+M([[2,3],[1,"k"]])+r"\) has no inverse when \(k\) equals",opts=[r"\(-\tfrac32\)",r"\(\tfrac23\)",r"\(\tfrac32\)",r"\(3\)",r"\(6\)"],
  s=r"<p>There's no inverse when the determinant is \(0\).</p>"+
    A(r"(2)(k)-(3)(1)&=0",
      r"2k&=3",
      r"k&=\tfrac32")+
    r"<p>\(\boxed{\text{C}}\)</p>"),
 dict(id="d90q11",chk=[("Matrix((ones(2,3)*ones(3,2)).shape)","Matrix([2,2])")],sec="Mixed",kind="mc",tech="TF",q=r"\(A\) is \(3\times2\) and \(B\) is \(2\times3\). The order of \(BA\) is",opts=[r"\(2\times2\)",r"\(3\times3\)",r"\(2\times3\)",r"\(3\times2\)",r"not defined"],
  s=A(r"(2\times3)(3\times2)&\ \text{gives}\ 2\times2&&\text{inner orders match}")+
    r"<p>\(\boxed{\text{A}}\)</p>"),
 dict(id="d90q12",sec="Mixed",kind="ext",tech="TF",min=18,q=r"Each year 10% of the people in town A move to town B and 20% of those in B move to A; nobody else moves. Now A has 5000 people and B has 4000. Let \(T="+M([[0.9,0.2],[0.1,0.8]])+r"\) and \(S_0="+M([[5000],[4000]])+r"\).",
  parts=[r"Find \(S_1=TS_0\) and explain what it represents.",r"Find \(S_2\).",r"Find the steady state, where \(TS=S\).",r"Check your answer to part c."],
  chk=[("Matrix([[Rational(9,10),Rational(2,10)],[Rational(1,10),Rational(8,10)]])*Matrix([5000,4000])","Matrix([5300,3700])"),("Matrix([[Rational(9,10),Rational(2,10)],[Rational(1,10),Rational(8,10)]])**2*Matrix([5000,4000])","Matrix([5510,3490])"),("Matrix([[Rational(9,10),Rational(2,10)],[Rational(1,10),Rational(8,10)]])*Matrix([6000,3000])","Matrix([6000,3000])")],
  s=r"<p><b>a.</b></p>"+
    A(r" S_1&=\begin{bmatrix}4500+800\\500+3200\end{bmatrix}",
      r"&=\boxed{\begin{bmatrix}5300\\3700\end{bmatrix}}")+
    r"<p>The populations of A and B after one year.</p>"+
    r"<p><b>b.</b></p>"+
    A(r" S_2&=TS_1",
      r"&=\begin{bmatrix}4770+740\\530+2960\end{bmatrix}",
      r"&=\boxed{\begin{bmatrix}5510\\3490\end{bmatrix}}")+
    r"<p><b>c.</b></p>"+
    A(r"0.9x+0.2y&=x",
      r"x&=2y",
      r"x+y&=9000",
      r"&\boxed{x=6000,\ y=3000}")+
    r"<p><b>d.</b></p>"+
    A(r" T\begin{bmatrix}6000\\3000\end{bmatrix}&=\begin{bmatrix}5400+600\\600+2400\end{bmatrix}=\begin{bmatrix}6000\\3000\end{bmatrix}\ \checkmark")),
]))

# ---------------- Chapter 12, set 2 ----------------
_g2 = G({"A":(10,10),"B":(90,10),"C":(90,90),"D":(10,90)},[("A","B"),("B","C"),("C","D"),("D","A"),("B","D")])
_w2 = G({"P":(10,50),"Q":(50,8),"R":(50,92),"S":(92,50),"T":(92,95)},[("P","Q",3),("P","R",1),("Q","R",4),("Q","S",6),("R","S",5),("R","T",7),("S","T",2)],size=200)
_w3 = G({"A":(10,10),"B":(90,10),"C":(90,90),"D":(10,90)},[("A","B",5),("B","C",4),("C","D",6),("D","A",3),("A","C",7)],size=190)
X.append(dict(ch=12, focus="Second extra set for Chapter 12: graphs from adjacency matrices, Euler and Hamilton, walks, bipartite and regular graphs, Kruskal's algorithm, Platonic solids, leaves of trees and a route-inspection problem.", qs=[
 dict(id="d91q1",sec="12A",kind="drill",tech="TF",q=r"Draw the graph with adjacency matrix "+r"\("+M([[0,1,0,1],[1,0,1,1],[0,1,0,1],[1,1,1,0]])+r"\)"+" (vertices A, B, C, D in order). Give the number of edges and each degree.",chk=[("(2+3+2+3)/2","5")],
  s=r"<p>Each \(1\) in the matrix is an edge. Read above the main diagonal so each edge is counted once: AB, AD, BC, BD, CD. Drawn as a square ABCD with diagonal BD:</p>"+
    _g2+
    r"<p>There are \(\boxed{5}\) edges.</p>"+
    r"<p>Add each row to get the degrees: \(A=2,\ B=3,\ C=2,\ D=3\).</p>"+
    r"<p>Check: \(2+3+2+3=10=2\times5\).</p>"),
 dict(id="d91q2",chk=[("sorted(''.join(sorted(e)) for e in zip('BADCBD','ADCBD'))==sorted({'AB','AD','BC','BD','CD'})","True"),("[sum(v in e for e in {'AB','AD','BC','BD','CD'}) % 2 for v in 'ABCD']","[0,1,0,1]")],sec="12B",kind="drill",tech="TF",q=r"For the graph of question 1, explain why there is no Euler circuit, and give an Euler trail.",
  s=r"<p>An Euler circuit needs every vertex to have even degree. B and D have degree \(3\), which is odd, so there's no Euler circuit.</p>"+
    r"<p>Exactly two vertices have odd degree, so there is an Euler trail, and it must start at one of them and end at the other.</p>"+
    r"<p>\(\boxed{B\,A\,D\,C\,B\,D}\)</p>"+
    r"<p>It uses BA, AD, DC, CB and BD, which is every edge once.</p>"),
 dict(id="d91q3",chk=[("set(sorted(''.join(sorted(e)) for e in zip('ABCDA','BCDA')))<={'AB','AD','BC','BD','CD'} and 'BD' not in set(sorted(''.join(sorted(e)) for e in zip('ABCDA','BCDA')))","True")],sec="12C",kind="drill",tech="TF",q=r"Find a Hamiltonian cycle in the graph of question 1. Is it also an Euler circuit?",
  s=r"<p>A Hamiltonian cycle visits every vertex once and returns to the start.</p>"+
    r"<p>\(\boxed{A\,B\,C\,D\,A}\)</p>"+
    r"<p>It uses AB, BC, CD and DA but misses BD. An Euler circuit must use every edge, so this is not an Euler circuit.</p>"),
 dict(id="d91q4",sec="12D",kind="drill",tech="CAS",q=r"Let \(M\) be the adjacency matrix from question 1.",parts=[r"Without CAS, find the number of walks of length 2 from B to D.",r"Use CAS to find the number of walks of length 3 from A to C."],
  chk=[("(Matrix([[0,1,0,1],[1,0,1,1],[0,1,0,1],[1,1,1,0]])**2)[1,3]","2"),("(Matrix([[0,1,0,1],[1,0,1,1],[0,1,0,1],[1,1,1,0]])**3)[0,2]","2")],
  s=r"<p><b>a.</b></p>"+
    r"<p>A walk of length \(2\) from B to D goes through a common neighbour of B and D.</p>"+
    A(r"\text{neighbours of B}&:\ A,\ C,\ D",
      r"\text{neighbours of D}&:\ A,\ B,\ C",
      r"\text{in both}&:\ A,\ C")+
    r"<p>There are \(\boxed{2}\) walks: B–A–D and B–C–D.</p>"+
    r"<p><b>b.</b></p>"+
    r"<p>The number of walks of length \(3\) is the \((A,C)\) entry of \(M^3\), which is \(\boxed{2}\).</p>"+
    r"<p>The walks are A–B–D–C and A–D–B–C.</p>"),
 dict(id="d91q5",chk=[("(m*n+n*m)/2","m*n"),("7*2/2","7")],sec="12E",kind="drill",tech="TF",q=r"Special graphs.",parts=[r"How many edges does \(K_{m,n}\) have, and when is it regular?",r"How many edges and what degree does the cycle \(C_7\) have?",r"Explain why a cycle with an odd number of vertices is not bipartite."],
  s=r"<p><b>a.</b></p>"+
    r"<p>\(\boxed{mn}\) edges. Vertices have degree \(n\) or \(m\), so it is regular exactly when \(m=n\).</p>"+
    r"<p><b>b.</b></p>"+
    r"<p>\(\boxed{7}\) edges, every vertex degree \(\boxed{2}\).</p>"+
    r"<p><b>c.</b></p>"+
    r"<p>Colour the vertices alternately around the cycle; with an odd number, the last vertex is next to the first and gets the same colour, so no 2-colouring exists.</p>"),
 dict(id="d91q6",sec="12F",kind="worded",tech="TF",q=r"Use Kruskal's algorithm to find a minimum spanning tree and its weight."+_w2,chk=[("1+2+3+5","11")],
  s=r"<p>Kruskal's algorithm adds the cheapest edge that doesn't make a cycle, and stops when every vertex is joined.</p>"+
    A(r"PR\ (1)&:\ \text{add}",
      r"ST\ (2)&:\ \text{add}",
      r"PQ\ (3)&:\ \text{add}",
      r"QR\ (4)&:\ \text{skip, as it makes the cycle P–Q–R}",
      r"RS\ (5)&:\ \text{add, joining }\{P,Q,R\}\text{ to }\{S,T\}")+
    r"<p>There are \(5\) vertices and \(4\) edges, so the tree is complete. Its edges are PR, ST, PQ and RS.</p>"+
    A(r"\text{weight}&=1+2+3+5",
      r"&=\boxed{11}")),
 dict(id="d91q7",sec="12G",kind="drill",tech="TF",q=r"An icosahedron has 12 vertices and 20 triangular faces.",parts=[r"Use Euler's formula to find the number of edges.",r"Check your answer by counting face edges."],chk=[("12+20-2","30"),("3*20/2","30")],
  s=r"<p><b>a.</b></p>"+
    A(r" e&=v+f-2",
      r"&=12+20-2",
      r"&=\boxed{30}")+
    r"<p><b>b.</b></p>"+
    A(r"\frac{3\times20}{2}&=30&&\text{each edge borders two faces}")),
 dict(id="d91q8",sec="12F",kind="proof",tech="TF",q=r"Prove that every tree with at least two vertices has at least two vertices of degree 1.",
  s=r"<p>Take a longest path \(v_1v_2\dots v_k\) in the tree (\(k\ge2\)). If \(v_1\) had another neighbour \(w\ne v_2\): \(w\) cannot be on the path (that would make a cycle), and if it is off the path, \(wv_1\dots v_k\) is longer. Both are impossible, so \(\deg v_1=1\). The same argument gives \(\deg v_k=1\). \(\blacksquare\)</p>"),
 dict(id="d91q9",sec="Mixed",kind="mc",tech="TF",q=r"The number of edges of \(K_{10}\) is",opts=[r"\(10\)",r"\(20\)",r"\(45\)",r"\(90\)",r"\(100\)"],chk=[("binomial(10,2)","45")],
  s=r"<p>Every pair of vertices is joined.</p>"+
    A(r"\binom{10}2&=\frac{10\times9}2",
      r"&=45")+
    r"<p>\(\boxed{\text{C}}\)</p>"),
 dict(id="d91q10",sec="Mixed",kind="mc",tech="TF",q=r"A connected planar graph has 8 vertices and 12 edges. A planar drawing of it has how many faces?",opts=[r"\(4\)",r"\(5\)",r"\(6\)",r"\(7\)",r"\(22\)"],chk=[("2-8+12","6")],
  s=A(r"v-e+f&=2&&\text{Euler's formula}",
      r"8-12+f&=2",
      r"f&=6")+
    r"<p>\(\boxed{\text{C}}\)</p>"),
 dict(id="d91q11",chk=[("2*9","18")],sec="Mixed",kind="mc",tech="TF",q=r"A graph has 9 edges. The sum of its vertex degrees is",opts=[r"\(9\)",r"\(10\)",r"\(18\)",r"\(27\)",r"it depends on the graph"],
  s=r"<p>Each edge adds \(1\) to the degree of the vertex at each end.</p>"+
    A(r"\sum\deg&=2e&&\text{handshaking lemma}",
      r"&=2\times9",
      r"&=18")+
    r"<p>\(\boxed{\text{C}}\)</p>"),
 dict(id="d91q12",sec="Mixed",kind="ext",tech="TF",min=18,q=r"A council worker must walk along every street below (lengths in km), starting and finishing at A."+_w3,
  parts=[r"Find the degree of each vertex.",r"Explain why the worker cannot walk each street exactly once and return to A.",r"Which street should be walked twice to make the shortest possible route? Find the length of that route.",r"If the worker may finish anywhere, how long is the shortest route that covers every street?"],
  chk=[("5+4+6+3+7","25"),("25+7","32")],
  s=r"<p><b>a.</b></p>"+
    r"<p>\(\deg A=3\), \(\deg B=2\), \(\deg C=3\), \(\deg D=2\).</p>"+
    r"<p><b>b.</b></p>"+
    r"<p>A and C have odd degree, so there is no Euler circuit.</p>"+
    r"<p><b>c.</b></p>"+
    r"<p>Repeat the shortest path from A to C. Options: AC \(=7\), ABC \(=9\), ADC \(=9\). Repeat \(\boxed{AC}\); route length \(25+7=\boxed{32\text{ km}}\).</p>"+
    r"<p><b>d.</b></p>"+
    r"<p>An Euler trail from A to C uses every street once: \(\boxed{25\text{ km}}\).</p>"),
]))

# ---------------- Chapter 14, set 2 ----------------
X.append(dict(ch=14, focus="Second extra set for Chapter 14: distributions with unknowns, linear changes, sums versus multiples of random variables, Bernoulli variables, sampling methods, sample-size calculations and a raffle.", qs=[
 dict(id="d92q1",sec="14A",kind="drill",tech="TF",q=r"\(\Pr(X=x)=\dfrac{5-x}{10}\) for \(x=1,2,3,4\).",parts=[r"Check that this is a probability distribution.",r"Find \(\mathrm E(X)\) and \(\mathrm{Var}(X)\)."],
  chk=[("summation((5-x)/10,(x,1,4))","1"),("summation(x*(5-x)/10,(x,1,4))","2"),("summation(x**2*(5-x)/10,(x,1,4))-4","1")],
  s=r"<p><b>a.</b></p>"+
    r"<p>Probabilities \(0.4,0.3,0.2,0.1\): all in \([0,1]\), total 1.</p>"+
    r"<p><b>b.</b></p>"+
    A(r"\mathrm E(X)&=0.4+0.6+0.6+0.4",
      r"&=\boxed{2}",
      r"\mathrm E(X^2)&=0.4+1.2+1.8+1.6",
      r"&=5",
      r"\mathrm{Var}(X)&=5-4=\boxed{1}")),
 dict(id="d92q2",sec="14A",kind="drill",tech="TF",q=r"\(X\) takes values 0, 1, 2 with probabilities \(a\), \(b\), 0.3, and \(\mathrm E(X)=1.1\). Find \(a\), \(b\) and \(\mathrm{Var}(X)\).",chk=[("0.5+2*0.3","1.1"),("0.5+4*0.3-1.1**2","0.49")],
  s=A(r"b+0.6&=1.1",
      r"b&=0.5",
      r"a&=1-0.5-0.3",
      r"&=0.2",
      r"\mathrm E(X^2)&=0.5+1.2",
      r"&=1.7",
      r"\mathrm{Var}(X)&=1.7-1.21",
      r"&=\boxed{0.49}")+
    r"<p>\(\boxed{a=0.2,\ b=0.5}\)</p>"),
 dict(id="d92q3",sec="14A",kind="drill",tech="TF",q=r"With \(X\) as in question 1, let \(Y=10-2X\). Find \(\mathrm E(Y)\) and \(\mathrm{sd}(Y)\).",chk=[("10-2*2","6"),("sqrt(4*1)","2")],
  s=A(r"\mathrm E(Y)&=10-2(2)",
      r"&=\boxed{6}",
      r"\mathrm{Var}(Y)&=(-2)^2(1)",
      r"&=4",
      r"\mathrm{sd}(Y)&=\boxed{2}")),
 dict(id="d92q4",sec="14B",kind="worded",tech="TF",q=r"\(X_1,X_2,X_3\) are independent, each with mean 2 and variance 1. Compare the mean and variance of \(S=X_1+X_2+X_3\) with those of \(T=3X_1\), and explain the difference.",chk=[("3*1","3"),("9*1","9")],
  s=A(r"\mathrm E(S)&=6,\ \mathrm{Var}(S)=3",
      r"\mathrm E(T)&=6,\ \mathrm{Var}(T)=9")+
    r"<p>Same mean, but \(T\) varies more: one result tripled swings all the way, while three independent results partly cancel each other's highs and lows.</p>"),
 dict(id="d92q5",sec="14B",kind="drill",tech="TF",q=r"\(X\) is the number of heads when two fair coins are tossed.",parts=[r"Give the distribution of \(X\) and find \(\mathrm E(X)\), \(\mathrm{Var}(X)\).",r"Two such experiments are done independently and \(S\) is the total number of heads. Find \(\mathrm E(S)\) and \(\mathrm{Var}(S)\)."],
  chk=[("Rational(1,2)+2*Rational(1,4)","1"),("Rational(1,2)+4*Rational(1,4)-1","Rational(1,2)")],
  s=r"<p><b>a.</b></p>"+
    r"<p>The outcomes are TT, TH, HT and HH, each with probability \(\tfrac14\).</p>"+
    A(r"\Pr(X=0)&=\tfrac14",
      r"\Pr(X=1)&=\tfrac12",
      r"\Pr(X=2)&=\tfrac14",
      r"\mathrm E(X)&=0\left(\tfrac14\right)+1\left(\tfrac12\right)+2\left(\tfrac14\right)",
      r"&=\boxed{1}",
      r"\mathrm E(X^2)&=0\left(\tfrac14\right)+1\left(\tfrac12\right)+4\left(\tfrac14\right)",
      r"&=\tfrac32",
      r"\mathrm{Var}(X)&=\mathrm E(X^2)-[\mathrm E(X)]^2",
      r"&=\tfrac32-1",
      r"&=\boxed{\tfrac12}")+
    r"<p><b>b.</b></p>"+
    A(r"\mathrm E(S)&=1+1",
      r"&=\boxed{2}",
      r"\mathrm{Var}(S)&=\tfrac12+\tfrac12&&\text{independent}",
      r"&=\boxed{1}")),
 dict(id="d92q6",sec="14A",kind="worded",tech="TF",q=r"A trial succeeds with probability \(p\); \(X=1\) for success and 0 for failure. Find \(\mathrm E(X)\) and \(\mathrm{Var}(X)\), and find the value of \(p\) that makes the variance largest.",chk=[("expand(p*(1-p))","p-p**2")],
  s=A(r"\mathrm E(X)&=\boxed{p}",
      r"\mathrm E(X^2)&=p",
      r"\mathrm{Var}(X)&=p-p^2",
      r"&=\boxed{p(1-p)}",
      r"&=\tfrac14-\left(p-\tfrac12\right)^2")+
    r"<p>Largest when \(\boxed{p=\tfrac12}\) (variance \(\tfrac14\)).</p>"),
 dict(id="d92q7",chk=[("Rational(900,60)","15"),("Rational(60,3)","20")],sec="14C",kind="worded",tech="TF",q=r"A school of 900 students (300 in each of Years 10, 11 and 12) wants a sample of 60. Describe how to take a simple random sample, a stratified sample, and a systematic sample.",
  s=r"<p>Simple random: number the students 1 to 900 and use a random number generator to pick 60 different numbers.</p>"+
    r"<p>Stratified: randomly pick 20 from each year level, in proportion to the 300 in each.</p>"+
    r"<p>Systematic: from the roll, pick a random start between 1 and 15, then every 15th student (\(900\div60=15\)).</p>"),
 dict(id="d92q8",sec="14D",kind="drill",tech="TF",q=r"A population has standard deviation 15. What is the smallest sample size \(n\) with \(\mathrm{sd}(\bar X)\le2\)?",chk=[("ceiling(Rational(15,2)**2)","57")],
  s=A(r"\mathrm{sd}(\bar X)&=\frac{\sigma}{\sqrt n}",
      r"\frac{15}{\sqrt n}&\le2",
      r"15&\le2\sqrt n",
      r"\sqrt n&\ge7.5",
      r"n&\ge56.25")+
    r"<p>\(n\) is a whole number, so round up.</p>"+
    r"<p>\(\boxed{n=57}\)</p>"),
 dict(id="d92q9",sec="14D",kind="drill",tech="TF",q=r"A fair die is rolled 4 times and the mean \(\bar X\) of the four results is recorded. One roll has mean 3.5 and variance \(\tfrac{35}{12}\). Find \(\mathrm E(\bar X)\) and \(\mathrm{sd}(\bar X)\), to three decimal places.",chk=[("sqrt(Rational(35,12))/2","0.854")],
  s=A(r"\mathrm E(\bar X)&=\mu",
      r"&=\boxed{3.5}",
      r"\mathrm{sd}(\bar X)&=\frac{\sigma}{\sqrt n}",
      r"&=\frac{\sqrt{35/12}}{\sqrt4}",
      r"&\approx\frac{1.7078}{2}",
      r"&\approx\boxed{0.854}")),
 dict(id="d92q10",sec="Mixed",kind="mc",tech="TF",q=r"\(\Pr(X=0)=0.7\) and \(\Pr(X=10)=0.3\). \(\mathrm E(X)\) equals",opts=[r"\(0.3\)",r"\(3\)",r"\(5\)",r"\(7\)",r"\(10\)"],chk=[("10*0.3","3")],
  s=A(r"\mathrm E(X)&=0(0.7)+10(0.3)",
      r"&=3")+
    r"<p>\(\boxed{\text{B}}\)</p>"),
 dict(id="d92q11",sec="Mixed",kind="mc",tech="TF",q=r"If \(\mathrm{Var}(X)=9\), then \(\mathrm{sd}(3X-1)\) equals",opts=[r"\(3\)",r"\(8\)",r"\(9\)",r"\(26\)",r"\(81\)"],chk=[("3*3","9")],
  s=A(r"\mathrm{sd}(X)&=\sqrt9",
      r"&=3",
      r"\mathrm{sd}(3X-1)&=|3|\,\mathrm{sd}(X)&&\text{subtracting $1$ doesn't change the spread}",
      r"&=3\times3",
      r"&=9")+
    r"<p>\(\boxed{\text{C}}\)</p>"),
 dict(id="d92q12",sec="Mixed",kind="ext",tech="CAS",min=18,q=r"A raffle sells 500 tickets at $5. There is one $1000 prize, two $200 prizes and five $50 prizes. Let \(G\) be the net gain from buying one ticket.",
  parts=[r"Give the probability distribution of \(G\).",r"Find \(\mathrm E(G)\) and interpret it.",r"Find \(\mathrm{sd}(G)\), to the nearest cent.",r"Find the organiser's expected profit if all tickets are sold."],
  chk=[("Rational(995+2*195+5*45-492*5,500)","-1.70"),("sqrt(Rational(995**2+2*195**2+5*45**2+492*25,500)-Rational(17,10)**2)","46.63"),("500*5-1000-400-250","850")],
  s=r"<p><b>a.</b></p>"+
    r"<p>\(G=995,\ 195,\ 45,\ -5\) with probabilities \(\tfrac1{500},\tfrac2{500},\tfrac5{500},\tfrac{492}{500}\).</p>"+
    r"<p><b>b.</b></p>"+
    A(r"\mathrm E(G)&=\frac{995+390+225-2460}{500}",
      r"&=\boxed{-\$1.70}")+
    r"<p>On average a ticket loses $1.70.</p>"+
    r"<p><b>c.</b></p>"+
    A(r"\mathrm E(G^2)&=\frac{995^2+2(195^2)+5(45^2)+492(25)}{500}",
      r"&=2177",
      r"\mathrm{sd}(G)&=\sqrt{2177-1.7^2}",
      r"&\approx\boxed{\$46.63}")+
    r"<p><b>d.</b></p>"+
    A(r"2500-(1000+400+250)&=\boxed{\$850}")+
    r"<p>(Equivalently \(500\times1.70\).)</p>"),
]))

# ---------------- Chapter 15, set 2 ----------------
X.append(dict(ch=15, focus="Second extra set for Chapter 15: trigonometric equations in degrees, both ambiguous-case triangles, parallelogram diagonals, chords, bearings between ships, depression and a pyramid.", qs=[
 dict(id="d93q1",sec="15A",kind="drill",tech="TF",q=r"Solve for \(\theta\in[0^\circ,360^\circ]\).",parts=[r"\(\sin\theta=-\tfrac{\sqrt3}2\)",r"\(\tan\theta=-1\)"],
  chk=[("[sin(rad(v)) for v in (240,300)]","[-sqrt(3)/2,-sqrt(3)/2]"),("[tan(rad(v)) for v in (135,315)]","[-1,-1]")],
  s=r"<p><b>a.</b></p>"+
    A(r"\sin60^\circ&=\tfrac{\sqrt3}2&&\text{reference angle $60^\circ$}")+
    r"<p>Sine is negative in quadrants 3 and 4.</p>"+
    A(r"\theta&=180^\circ+60^\circ\ \text{or}\ 360^\circ-60^\circ",
      r"&\boxed{240^\circ,\ 300^\circ}")+
    r"<p><b>b.</b></p>"+
    A(r"\tan45^\circ&=1&&\text{reference angle $45^\circ$}")+
    r"<p>Tangent is negative in quadrants 2 and 4.</p>"+
    A(r"\theta&=180^\circ-45^\circ\ \text{or}\ 360^\circ-45^\circ",
      r"&\boxed{135^\circ,\ 315^\circ}")),
 dict(id="d93q2",sec="15B",kind="drill",tech="CAS",q=r"In triangle \(ABC\), \(A=50^\circ\), \(a=10\) and \(b=12\). Find both possible triangles: give \(B\), \(C\) and \(c\) for each, to one and two decimal places.",
  chk=[("deg(asin(12*sin(rad(50))/10))","66.8"),("10*sin(rad(180-50-deg(asin(12*sin(rad(50))/10))))/sin(rad(50))","11.65"),("10*sin(rad(deg(asin(12*sin(rad(50))/10))-50))/sin(rad(50))","3.78")],
  s=r"<p>Use the sine rule. \(a\) is shorter than \(b\), so \(B\) could be acute or obtuse.</p>"+
    A(r"\frac{\sin B}{12}&=\frac{\sin50^\circ}{10}",
      r"\sin B&=\frac{12\sin50^\circ}{10}",
      r"&\approx0.919")+
    r"<p>Triangle 1, with \(B\) acute:</p>"+
    A(r"B&\approx66.8^\circ",
      r"C&\approx180^\circ-50^\circ-66.8^\circ",
      r"&\approx63.2^\circ",
      r"c&=\frac{10\sin C}{\sin50^\circ}",
      r"&\approx\boxed{11.65}")+
    r"<p>Triangle 2, with \(B\) obtuse:</p>"+
    A(r"B&\approx180^\circ-66.8^\circ",
      r"&\approx113.2^\circ",
      r"C&\approx180^\circ-50^\circ-113.2^\circ",
      r"&\approx16.8^\circ",
      r"c&=\frac{10\sin C}{\sin50^\circ}",
      r"&\approx\boxed{3.78}")),
 dict(id="d93q3",sec="15C",kind="drill",tech="TF",q=r"A parallelogram has sides 8 cm and 5 cm with an angle of \(60^\circ\) between them. Find the exact lengths of its diagonals.",
  chk=[("sqrt(64+25-80*cos(pi/3))","7"),("sqrt(64+25+80*cos(pi/3))","sqrt(129)")],
  s=A(r"d_1^2&=64+25-2(8)(5)\cos60^\circ",
      r"&=49",
      r"&\boxed{d_1=7}",
      r"d_2^2&=64+25-2(8)(5)\cos120^\circ",
      r"&=129",
      r"&\boxed{d_2=\sqrt{129}}")),
 dict(id="d93q4",sec="15C",kind="drill",tech="TF",q=r"A triangle has sides 7, 8 and 13. Find its largest angle exactly.",chk=[("(49+64-169)/Rational(112)","-Rational(1,2)")],
  s=A(r"\cos\theta&=\frac{7^2+8^2-13^2}{2(7)(8)}",
      r"&=-\frac{56}{112}",
      r"&=-\frac12",
      r"\theta&=\boxed{120^\circ}&&\text{opposite the longest side}")),
 dict(id="d93q5",sec="15D",kind="drill",tech="TF",q=r"Find the exact area of the triangle in question 4.",chk=[("Rational(1,2)*7*8*sin(2*pi/3)","14*sqrt(3)")],
  s=A(r"\text{Area}&=\tfrac12ab\sin C",
      r"&=\tfrac12(7)(8)\sin120^\circ",
      r"&=28\times\tfrac{\sqrt3}2",
      r"&=\boxed{14\sqrt3}")),
 dict(id="d93q6",sec="15E",kind="drill",tech="TF",q=r"A circle has radius 12 cm. A chord subtends an angle of \(100^\circ\) at the centre.",parts=[r"Find the length of the chord, to two decimal places.",r"Find the length of the minor arc, to two decimal places."],
  chk=[("24*sin(rad(50))","18.39"),("12*100*pi/180","20.94")],
  s=r"<p><b>a.</b></p>"+
    r"<p>The line from the centre perpendicular to the chord halves both the chord and the angle.</p>"+
    A(r"\text{half the chord}&=12\sin50^\circ",
      r"\text{chord}&=2(12)\sin50^\circ",
      r"&\approx\boxed{18.39\text{ cm}}")+
    r"<p><b>b.</b></p>"+
    A(r"100^\circ&=\frac{100\pi}{180}\text{ radians}",
      r"\text{arc}&=r\theta",
      r"&=12\times\frac{100\pi}{180}",
      r"&\approx\boxed{20.94\text{ cm}}")),
 dict(id="d93q7",sec="15F",kind="worded",tech="CAS",q=r"Two ships leave a port at the same time. Ship A sails at 15 km/h on a bearing of 040°, ship B at 20 km/h on a bearing of 130°.",parts=[r"How far apart are they after 2 hours?",r"Find the bearing of B from A, to the nearest degree."],
  chk=[("sqrt(30**2+40**2)","50"),("round(deg(atan2(40*sin(rad(130))-30*sin(rad(40)),40*cos(rad(130))-30*cos(rad(40)))))","167")],
  s=r"<p><b>a.</b></p>"+
    r"<p>The bearings differ by \(90^\circ\), so the distances 30 km and 40 km are at right angles: \(\sqrt{30^2+40^2}=\boxed{50\text{ km}}\).</p>"+
    r"<p><b>b.</b></p>"+
    A(r" A&=(30\sin40^\circ,\ 30\cos40^\circ)",
      r"&\approx(19.28,\ 22.98)",
      r"B&=(40\sin130^\circ,\ 40\cos130^\circ)",
      r"&\approx(30.64,\ -25.71)",
      r"\overrightarrow{AB}&\approx(11.36,\ -48.69)",
      r"180^\circ-\tan^{-1}\tfrac{11.36}{48.69}&\approx\boxed{167^\circ}")),
 dict(id="d93q8",sec="15F",kind="drill",tech="TF",q=r"From the top of an 80 m cliff, the angle of depression of a boat is \(25^\circ\). How far is the boat from the base of the cliff, to one decimal place?",chk=[("80/tan(rad(25))","171.6")],
  s=r"<p>Let \(d\) m be the distance from the base of the cliff. The angle of depression from the top equals the angle of elevation from the boat (alternate angles).</p>"+
    A(r"\tan25^\circ&=\frac{80}{d}&&\text{opposite over adjacent}",
      r"d&=\frac{80}{\tan25^\circ}",
      r"&\approx\boxed{171.6\text{ m}}")),
 dict(id="d93q9",sec="15G",kind="drill",tech="TF",q=r"A square-based pyramid has base edge 10 m and its apex is 12 m directly above the centre of the base.",parts=[r"Find the length of a sloping edge, to two decimal places.",r"Find the angle between a triangular face and the base, to one decimal place."],
  chk=[("sqrt(144+50)","13.93"),("deg(atan(Rational(12,5)))","67.4")],
  s=r"<p><b>a.</b></p>"+
    r"<p>Find the distance from the centre of the base to a corner, which is half the diagonal.</p>"+
    A(r"\text{centre to corner}&=\tfrac12\sqrt{10^2+10^2}",
      r"&=5\sqrt2",
      r"\text{sloping edge}&=\sqrt{12^2+(5\sqrt2)^2}&&\text{Pythagoras' theorem}",
      r"&=\sqrt{194}",
      r"&\approx\boxed{13.93\text{ m}}")+
    r"<p><b>b.</b></p>"+
    r"<p>The angle is measured at the midpoint of a base edge, which is \(5\) m from the centre.</p>"+
    A(r"\tan\theta&=\tfrac{12}5",
      r"\theta&\approx\boxed{67.4^\circ}")),
 dict(id="d93q10",chk=[("[cos(120*pi/180),cos(240*pi/180)]","[-Rational(1,2),-Rational(1,2)]")],sec="Mixed",kind="mc",tech="TF",q=r"The solutions of \(\cos\theta=-0.5\) for \(\theta\in[0^\circ,360^\circ]\) are",opts=[r"\(60^\circ,\ 300^\circ\)",r"\(120^\circ,\ 240^\circ\)",r"\(120^\circ,\ 300^\circ\)",r"\(150^\circ,\ 210^\circ\)",r"\(240^\circ,\ 300^\circ\)"],
  s=r"<p>Cosine is negative in quadrants 2 and 3.</p>"+
    A(r"\cos60^\circ&=0.5&&\text{reference angle $60^\circ$}",
      r"\theta&=180^\circ-60^\circ\ \text{or}\ 180^\circ+60^\circ",
      r"&=120^\circ\ \text{or}\ 240^\circ")+
    r"<p>\(\boxed{\text{B}}\)</p>"),
 dict(id="d93q11",sec="Mixed",kind="mc",tech="TF",q=r"A sector of a circle of radius 6 has angle \(\tfrac\pi3\). Its area is",opts=[r"\(2\pi\)",r"\(3\pi\)",r"\(6\pi\)",r"\(12\pi\)",r"\(36\pi\)"],chk=[("Rational(1,2)*36*pi/3","6*pi")],
  s=A(r"\text{Area}&=\tfrac12r^2\theta",
      r"&=\tfrac12(6)^2\left(\tfrac\pi3\right)",
      r"&=18\times\tfrac\pi3",
      r"&=6\pi")+
    r"<p>\(\boxed{\text{C}}\)</p>"),
 dict(id="d93q12",sec="Mixed",kind="ext",tech="TF",min=16,q=r"A hiker walks 8 km from P on a bearing of 030° to Q, then 5 km on a bearing of 120° to R.",
  parts=[r"Show that \(\angle PQR=90^\circ\).",r"Find the distance PR, to two decimal places.",r"Find the bearing of R from P, to the nearest degree.",r"Find the area of triangle PQR."],
  chk=[("sqrt(89)","9.43"),("round(30+deg(atan(Rational(5,8))))","62"),("Rational(1,2)*8*5","20")],
  s=r"<p><b>a.</b></p>"+
    r"<p>At Q the bearing back to P is 210°; the next leg is 120°. The angle between them is \(210^\circ-120^\circ=90^\circ\).</p>"+
    r"<p><b>b.</b></p>"+
    A(r" PR&=\sqrt{8^2+5^2}",
      r"&=\sqrt{89}",
      r"&\approx\boxed{9.43\text{ km}}")+
    r"<p><b>c.</b></p>"+
    A(r"\angle QPR&=\tan^{-1}\tfrac58",
      r"&\approx32.0^\circ",
      r"30^\circ+32^\circ&=\boxed{062^\circ}")+
    r"<p><b>d.</b></p>"+
    A(r"\tfrac12(8)(5)&=\boxed{20\text{ km}^2}")),
]))

# ---------------- Chapter 16, set 2 ----------------
X.append(dict(ch=16, focus="Second extra set for Chapter 16: reciprocal ratios from one given value, identity proofs, compound and double angles, half-angle values, a cos x + b sin x, and sum–product equations.", qs=[
 dict(id="d94q1",sec="16A",kind="drill",tech="TF",min=6,q=r"Given \(\sec x=-3\) and \(\tfrac\pi2<x<\pi\), find the exact values of \(\cos x\), \(\sin x\), \(\tan x\) and \(\cot x\).",
  chk=[("sqrt(1-Rational(1,9))","2*sqrt(2)/3"),("(2*sqrt(2)/3)/(-Rational(1,3))","-2*sqrt(2)"),("1/(-2*sqrt(2))","-sqrt(2)/4")],
  s=A(r"\cos x&=\boxed{-\tfrac13}",
      r"\sin x&=\sqrt{1-\tfrac19}=\boxed{\tfrac{2\sqrt2}3}&&\text{positive in quadrant 2}",
      r"\tan x&=\frac{2\sqrt2/3}{-1/3}",
      r"&=\boxed{-2\sqrt2}",
      r"\cot x&=\boxed{-\tfrac{\sqrt2}4}")),
 dict(id="d94q2",sec="16A",kind="proof",tech="TF",q=r"Prove that \((\operatorname{cosec}x-\sin x)(\sec x-\cos x)=\sin x\cos x\).",
  chk=[("simplify((1/sin(x)-sin(x))*(1/cos(x)-cos(x))-sin(x)*cos(x))","0")],
  s=A(r"\text{LHS}&=\left(\frac1{\sin x}-\sin x\right)\left(\frac1{\cos x}-\cos x\right)",
      r"&=\frac{1-\sin^2x}{\sin x}\times\frac{1-\cos^2x}{\cos x}&&\text{common denominators}",
      r"&=\frac{\cos^2x}{\sin x}\times\frac{\sin^2x}{\cos x}&&\text{Pythagorean identity}",
      r"&=\sin x\cos x&&\text{cancel}",
      r"&=\text{RHS}")+
    r"<p>as required. \(\blacksquare\)</p>"),
 dict(id="d94q3",sec="16B",kind="drill",tech="TF",q=r"Find exact values.",parts=[r"\(\sin\tfrac{\pi}{12}\)",r"\(\cos\tfrac{7\pi}{12}\)",r"\(\tan\tfrac{5\pi}{12}\)"],
  chk=[("sin(pi/12)","(sqrt(6)-sqrt(2))/4"),("cos(7*pi/12)","(sqrt(2)-sqrt(6))/4"),("tan(5*pi/12)","2+sqrt(3)")],
  s=r"<p><b>a.</b></p>"+
    A(r"\sin\tfrac\pi{12}&=\sin\left(\tfrac\pi3-\tfrac\pi4\right)",
      r"&=\sin\tfrac\pi3\cos\tfrac\pi4-\cos\tfrac\pi3\sin\tfrac\pi4&&\text{difference formula}",
      r"&=\tfrac{\sqrt3}2\cdot\tfrac{\sqrt2}2-\tfrac12\cdot\tfrac{\sqrt2}2",
      r"&=\boxed{\tfrac{\sqrt6-\sqrt2}4}")+
    r"<p><b>b.</b></p>"+
    A(r"\cos\tfrac{7\pi}{12}&=\cos\left(\tfrac\pi3+\tfrac\pi4\right)",
      r"&=\cos\tfrac\pi3\cos\tfrac\pi4-\sin\tfrac\pi3\sin\tfrac\pi4&&\text{sum formula}",
      r"&=\tfrac12\cdot\tfrac{\sqrt2}2-\tfrac{\sqrt3}2\cdot\tfrac{\sqrt2}2",
      r"&=\boxed{\tfrac{\sqrt2-\sqrt6}4}")+
    r"<p><b>c.</b></p>"+
    A(r"\tan\tfrac{5\pi}{12}&=\tan\left(\tfrac\pi4+\tfrac\pi6\right)",
      r"&=\frac{\tan\frac\pi4+\tan\frac\pi6}{1-\tan\frac\pi4\tan\frac\pi6}&&\text{sum formula}",
      r"&=\frac{1+\frac1{\sqrt3}}{1-\frac1{\sqrt3}}",
      r"&=\frac{\sqrt3+1}{\sqrt3-1}&&\text{multiply top and bottom by $\sqrt3$}",
      r"&=\frac{(\sqrt3+1)^2}{3-1}&&\text{rationalise}",
      r"&=\frac{4+2\sqrt3}2",
      r"&=\boxed{2+\sqrt3}")),
 dict(id="d94q4",sec="16B",kind="drill",tech="TF",q=r"\(A\) and \(B\) are acute with \(\tan A=\tfrac12\) and \(\tan B=\tfrac13\).",parts=[r"Find \(\tan(A+B)\) and hence \(A+B\).",r"Find \(\tan(A-B)\)."],
  chk=[("(Rational(1,2)+Rational(1,3))/(1-Rational(1,6))","1"),("(Rational(1,2)-Rational(1,3))/(1+Rational(1,6))","Rational(1,7)")],
  s=r"<p><b>a.</b></p>"+
    A(r"\tan(A+B)&=\frac{\tan A+\tan B}{1-\tan A\tan B}&&\text{sum formula}",
      r"&=\frac{\frac12+\frac13}{1-\frac16}",
      r"&=\frac{\frac56}{\frac56}",
      r"&=\boxed{1}")+
    r"<p>\(A\) and \(B\) are acute, so \(0\lt A+B\lt\pi\). The only angle there with tangent \(1\) is \(\tfrac\pi4\).</p>"+
    A(r"&\boxed{A+B=\tfrac\pi4}")+
    r"<p><b>b.</b></p>"+
    A(r"\tan(A-B)&=\frac{\tan A-\tan B}{1+\tan A\tan B}&&\text{difference formula}",
      r"&=\frac{\frac12-\frac13}{1+\frac16}",
      r"&=\frac{\frac16}{\frac76}",
      r"&=\boxed{\tfrac17}")),
 dict(id="d94q5",sec="16B",kind="drill",tech="TF",q=r"Given \(\cos2x=\tfrac19\) and \(0<x<\tfrac\pi2\), find the exact values of \(\cos x\) and \(\sin x\).",
  chk=[("sqrt((1+Rational(1,9))/2)","sqrt(5)/3"),("sqrt((1-Rational(1,9))/2)","Rational(2,3)")],
  s=A(r"2\cos^2x-1&=\tfrac19",
      r"\cos^2x&=\tfrac59",
      r"\cos x&=\boxed{\tfrac{\sqrt5}3}",
      r"1-2\sin^2x&=\tfrac19",
      r"\sin^2x&=\tfrac49",
      r"\sin x&=\boxed{\tfrac23}")),
 dict(id="d94q6",sec="16B",kind="drill",tech="TF",q=r"Solve \(\sin2x=\cos x\) for \(x\in[0,2\pi]\).",
  chk=[("[sin(2*v)-cos(v) for v in (pi/6,pi/2,5*pi/6,3*pi/2)]","[0,0,0,0]")],
  s=A(r"2\sin x\cos x-\cos x&=0",
      r"\cos x(2\sin x-1)&=0",
      r"\cos x=0\ \text{or}\ \sin x&=\tfrac12")+
    r"<p>\(\boxed{x=\tfrac\pi6,\ \tfrac\pi2,\ \tfrac{5\pi}6,\ \tfrac{3\pi}2}\). Don't divide by \(\cos x\): it loses two solutions.</p>"),
 dict(id="d94q7",sec="16C",kind="drill",tech="TF",q=r"Consider \(\cos x-\sin x\).",parts=[r"Write it in the form \(R\cos(x+\alpha)\), with \(R>0\) and \(0<\alpha<\tfrac\pi2\).",r"Hence solve \(\cos x-\sin x=1\) for \(x\in[0,2\pi]\)."],
  chk=[("expand_trig(sqrt(2)*cos(x+pi/4))","cos(x)-sin(x)"),("[cos(v)-sin(v) for v in (0,3*pi/2,2*pi)]","[1,1,1]")],
  s=r"<p><b>a.</b></p>"+
    A(r"R\cos(x+\alpha)&=R\cos\alpha\cos x-R\sin\alpha\sin x&&\text{sum formula}")+
    r"<p>Match this with \(\cos x-\sin x\).</p>"+
    A(r"R\cos\alpha&=1",
      r"R\sin\alpha&=1",
      r"R&=\sqrt{1^2+1^2}",
      r"&=\sqrt2",
      r"\tan\alpha&=1",
      r"\alpha&=\tfrac\pi4",
      r"\cos x-\sin x&=\boxed{\sqrt2\cos\!\left(x+\tfrac\pi4\right)}")+
    r"<p><b>b.</b></p>"+
    A(r"\sqrt2\cos\left(x+\tfrac\pi4\right)&=1",
      r"\cos\left(x+\tfrac\pi4\right)&=\tfrac1{\sqrt2}")+
    r"<p>For \(x\in[0,2\pi]\), \(x+\tfrac\pi4\in\left[\tfrac\pi4,\tfrac{9\pi}4\right]\).</p>"+
    A(r"x+\tfrac\pi4&=\tfrac\pi4,\ \tfrac{7\pi}4,\ \tfrac{9\pi}4",
      r"&\boxed{x=0,\ \tfrac{3\pi}2,\ 2\pi}")),
 dict(id="d94q8",sec="16B",kind="proof",tech="TF",q=r"Prove that \(\tan\!\left(x+\tfrac\pi4\right)=\dfrac{1+\tan x}{1-\tan x}\), and hence that \(\tan\!\left(x+\tfrac\pi4\right)\tan\!\left(x-\tfrac\pi4\right)=-1\).",
  chk=[("simplify(tan(x+pi/4)-(1+tan(x))/(1-tan(x)))","0"),("simplify(tan(x+pi/4)*tan(x-pi/4))","-1")],
  s=A(r"\tan\!\left(x+\tfrac\pi4\right)&=\frac{\tan x+\tan\frac\pi4}{1-\tan x\tan\frac\pi4}",
      r"&=\frac{1+\tan x}{1-\tan x}",
      r"\tan\!\left(x-\tfrac\pi4\right)&=\frac{\tan x-1}{1+\tan x}",
      r"\text{product}&=\frac{1+\tan x}{1-\tan x}\cdot\frac{\tan x-1}{1+\tan x}=\frac{\tan x-1}{1-\tan x}=-1\quad\blacksquare")),
 dict(id="d94q9",sec="16D",kind="drill",tech="TF",q=r"Sums and products.",parts=[r"Write \(\cos3x-\cos x\) as a product.",r"Hence solve \(\cos3x=\cos x\) for \(x\in[0,\pi]\)."],
  chk=[("simplify(-2*sin(2*x)*sin(x)-cos(3*x)+cos(x))","0"),("[cos(3*v)-cos(v) for v in (0,pi/2,pi)]","[0,0,0]")],
  s=r"<p><b>a.</b></p>"+
    A(r"\cos A-\cos B&=-2\sin\tfrac{A+B}2\sin\tfrac{A-B}2&&\text{sum to product}",
      r"\cos3x-\cos x&=-2\sin\tfrac{4x}2\sin\tfrac{2x}2",
      r"&=\boxed{-2\sin2x\sin x}")+
    r"<p><b>b.</b></p>"+
    A(r"\cos3x-\cos x&=0",
      r"-2\sin2x\sin x&=0",
      r"\sin2x&=0&&\text{$2x\in[0,2\pi]$}",
      r"2x&=0,\ \pi,\ 2\pi",
      r"x&=0,\ \tfrac\pi2,\ \pi")+
    r"<p>or</p>"+
    A(r"\sin x&=0",
      r"x&=0,\ \pi&&\text{already found}")+
    r"<p>So \(\boxed{x=0,\ \tfrac\pi2,\ \pi}\).</p>"),
 dict(id="d94q10",sec="Mixed",kind="mc",tech="TF",q=r"\(\dfrac{\sin2x}{1+\cos2x}\) simplifies to",opts=[r"\(\tan x\)",r"\(\cot x\)",r"\(\sin x\)",r"\(2\tan x\)",r"\(\sec x\)"],
  chk=[("simplify(sin(2*x)/(1+cos(2*x))-tan(x))","0")],
  s=A(r"\frac{\sin2x}{1+\cos2x}&=\frac{2\sin x\cos x}{1+(2\cos^2x-1)}&&\text{double angle formulas}",
      r"&=\frac{2\sin x\cos x}{2\cos^2x}",
      r"&=\frac{\sin x}{\cos x}",
      r"&=\tan x")+
    r"<p>\(\boxed{\text{A}}\)</p>"),
 dict(id="d94q11",sec="Mixed",kind="mc",tech="TF",q=r"If \(\cos x=\tfrac14\), then \(\cos2x\) equals",opts=[r"\(\tfrac12\)",r"\(-\tfrac78\)",r"\(\tfrac78\)",r"\(-\tfrac12\)",r"\(\tfrac18\)"],
  chk=[("2*Rational(1,16)-1","-Rational(7,8)")],
  s=A(r"\cos2x&=2\cos^2x-1&&\text{double angle formula}",
      r"&=2\left(\tfrac14\right)^2-1",
      r"&=\tfrac18-1",
      r"&=-\tfrac78")+
    r"<p>\(\boxed{\text{B}}\)</p>"),
 dict(id="d94q12",sec="Mixed",kind="ext",tech="TF",min=18,q=r"Let \(f(x)=2\cos^2x+2\sqrt3\sin x\cos x\).",
  parts=[r"Show that \(f(x)=1+\cos2x+\sqrt3\sin2x\).",r"Hence write \(f(x)\) in the form \(1+R\sin(2x+\alpha)\), with \(R>0\) and \(0<\alpha<\tfrac\pi2\).",r"State the range of \(f\).",r"Solve \(f(x)=2\) for \(x\in[0,\pi]\)."],
  chk=[("simplify(2*cos(x)**2+2*sqrt(3)*sin(x)*cos(x)-(1+2*sin(2*x+pi/6)))","0"),("[2*cos(v)**2+2*sqrt(3)*sin(v)*cos(v) for v in (0,pi/3,pi)]","[2,2,2]")],
  s=r"<p><b>a.</b></p>"+
    A(r"\cos2x&=2\cos^2x-1",
      r"2\cos^2x&=1+\cos2x",
      r"2\sin x\cos x&=\sin2x",
      r"f(x)&=2\cos^2x+\sqrt3(2\sin x\cos x)",
      r"&=1+\cos2x+\sqrt3\sin2x")+
    r"<p>as required.</p>"+
    r"<p><b>b.</b></p>"+
    A(r"R\sin(2x+\alpha)&=R\cos\alpha\sin2x+R\sin\alpha\cos2x&&\text{sum formula}")+
    r"<p>Match this with \(\sqrt3\sin2x+\cos2x\).</p>"+
    A(r"R\cos\alpha&=\sqrt3",
      r"R\sin\alpha&=1",
      r"R&=\sqrt{(\sqrt3)^2+1^2}",
      r"&=2",
      r"\tan\alpha&=\frac1{\sqrt3}",
      r"\alpha&=\tfrac\pi6",
      r"f(x)&=\boxed{1+2\sin\!\left(2x+\tfrac\pi6\right)}")+
    r"<p><b>c.</b></p>"+
    A(r"-1\le\sin\left(2x+\tfrac\pi6\right)&\le1",
      r"-2\le2\sin\left(2x+\tfrac\pi6\right)&\le2",
      r"-1\le f(x)&\le3")+
    r"<p>\(\boxed{[-1,3]}\)</p>"+
    r"<p><b>d.</b></p>"+
    A(r"1+2\sin\left(2x+\tfrac\pi6\right)&=2",
      r"\sin\left(2x+\tfrac\pi6\right)&=\tfrac12")+
    r"<p>For \(x\in[0,\pi]\), \(2x+\tfrac\pi6\in\left[\tfrac\pi6,\tfrac{13\pi}6\right]\).</p>"+
    A(r"2x+\tfrac\pi6&=\tfrac\pi6,\ \tfrac{5\pi}6,\ \tfrac{13\pi}6",
      r"2x&=0,\ \tfrac{2\pi}3,\ 2\pi",
      r"&\boxed{x=0,\ \tfrac\pi3,\ \pi}")),
]))

# ---------------- Chapter 17, set 2 ----------------
X.append(dict(ch=17, focus="Second extra set for Chapter 17: inverse circular compositions, reciprocal and modulus graphs, a circle as a locus, completing the square for conics, parametric and polar conversions.", qs=[
 dict(id="d95q1",sec="17A",kind="drill",tech="TF",q=r"Find exact values.",parts=[r"\(\sin\!\left(\cos^{-1}\!\left(-\tfrac45\right)\right)\)",r"\(\tan\!\left(\sin^{-1}\tfrac5{13}\right)\)",r"\(\cos^{-1}\!\left(\cos\tfrac{5\pi}3\right)\)",r"\(\sin^{-1}\!\left(\sin\tfrac{3\pi}4\right)\)"],
  chk=[("sin(acos(-Rational(4,5)))","Rational(3,5)"),("tan(asin(Rational(5,13)))","Rational(5,12)"),("acos(cos(5*pi/3))","pi/3"),("asin(sin(3*pi/4))","pi/4")],
  s=r"<p><b>a.</b></p>"+
    A(r"&\ \cos^{-1}\!\left(-\tfrac45\right)\in\left(\tfrac\pi2,\pi\right),\text{ so sine is positive: }\boxed{\tfrac35}")+
    r"<p><b>b.</b></p>"+
    A(r"&\ \text{opposite 5, hypotenuse 13, adjacent 12: }\boxed{\tfrac5{12}}")+
    r"<p><b>c.</b></p>"+
    A(r"&\ \cos\tfrac{5\pi}3=\tfrac12&&\text{not }\tfrac{5\pi}3\text{, which is outside }[0,\pi]",
      r"&\boxed{\tfrac\pi3}")+
    r"<p><b>d.</b></p>"+
    A(r"&\ \sin\tfrac{3\pi}4=\tfrac{\sqrt2}2",
      r"&\boxed{\tfrac\pi4}")),
 dict(id="d95q2",chk=[("[3*asin(2*X)+pi/2 for X in (-Rational(1,2),Rational(1,2))]","[-pi,2*pi]")],sec="17A",kind="drill",tech="TF",q=r"State the maximal domain and the range of \(y=3\sin^{-1}(2x)+\tfrac\pi2\).",
  s=r"<p>For the domain, the input of \(\sin^{-1}\) must be in \([-1,1]\).</p>"+
    A(r"-1\le2x&\le1",
      r"-\tfrac12\le x&\le\tfrac12")+
    r"<p>\(\boxed{\text{domain }\left[-\tfrac12,\tfrac12\right]}\)</p>"+
    r"<p>For the range, start with the range of \(\sin^{-1}\).</p>"+
    A(r"-\tfrac\pi2\le\sin^{-1}(2x)&\le\tfrac\pi2",
      r"-\tfrac{3\pi}2\le3\sin^{-1}(2x)&\le\tfrac{3\pi}2&&\text{multiply by $3$}",
      r"-\pi\le3\sin^{-1}(2x)+\tfrac\pi2&\le2\pi&&\text{add $\tfrac\pi2$}")+
    r"<p>\(\boxed{\text{range }[-\pi,2\pi]}\)</p>"),
 dict(id="d95q3",sec="17B",kind="drill",tech="TF",q=r"For \(y=\dfrac1{x^2+2x-3}\), give the equations of the asymptotes and the coordinates of the turning point.",
  chk=[("factor(x**2+2*x-3)","(x+3)*(x-1)"),("1/((-1)**2+2*(-1)-3)","-Rational(1,4)")],
  s=r"<p>Vertical asymptotes are where the denominator is \(0\).</p>"+
    A(r"x^2+2x-3&=0",
      r"(x+3)(x-1)&=0",
      r"x&=-3\ \text{or}\ x=1")+
    r"<p>As \(x\to\pm\infty\), \(y\to0\), so \(y=0\) is the horizontal asymptote.</p>"+
    A(r"&\boxed{x=-3,\ x=1,\ y=0}")+
    r"<p>For the turning point, complete the square.</p>"+
    A(r"x^2+2x-3&=(x+1)^2-4")+
    r"<p>The parabola has a minimum at \((-1,-4)\), so its reciprocal has a local maximum at \(x=-1\), where \(y=\tfrac1{-4}\).</p>"+
    r"<p>Turning point: \(\boxed{\left(-1,-\tfrac14\right)}\)</p>"),
 dict(id="d95q4",sec="17D",kind="drill",tech="TF",q=r"Solve.",parts=[r"\(|2x-3|=|x+1|\)",r"\(|x+1|\ge2\)"],
  chk=[("[abs(2*v-3)-abs(v+1) for v in (4,Rational(2,3))]","[0,0]")],
  s=r"<p><b>a.</b></p>"+
    r"<p>Either the two expressions are equal, or one is the negative of the other.</p>"+
    A(r"2x-3&=x+1",
      r"x&=4")+
    r"<p>or</p>"+
    A(r"2x-3&=-(x+1)",
      r"3x&=2",
      r"x&=\tfrac23")+
    r"<p>\(\boxed{x=\tfrac23\text{ or }x=4}\)</p>"+
    r"<p><b>b.</b></p>"+
    r"<p>\(|A|\ge2\) means \(A\le-2\) or \(A\ge2\).</p>"+
    A(r"x+1&\le-2",
      r"x&\le-3")+
    r"<p>or</p>"+
    A(r"x+1&\ge2",
      r"x&\ge1")+
    r"<p>\(\boxed{x\le-3\text{ or }x\ge1}\)</p>"),
 dict(id="d95q5",sec="17F",kind="drill",tech="TF",q=r"Point \(P(x,y)\) moves so that its distance from \(A(1,0)\) is twice its distance from \(B(4,0)\). Find the Cartesian equation of the locus and describe it.",
  chk=[("expand((x-1)**2+y**2-4*((x-4)**2+y**2))","expand(-3*((x-5)**2+y**2-4))")],
  s=A(r"(x-1)^2+y^2&=4\left[(x-4)^2+y^2\right]",
      r"x^2-2x+1+y^2&=4x^2-32x+64+4y^2",
      r"0&=3x^2-30x+3y^2+63",
      r"x^2-10x+y^2+21&=0",
      r"&\boxed{(x-5)^2+y^2=4}")+
    r"<p>A circle with centre \((5,0)\) and radius 2.</p>"),
 dict(id="d95q6",sec="17G",kind="drill",tech="TF",min=6,q=r"Show that \(4x^2+9y^2-16x+18y-11=0\) is an ellipse. Give its centre and the points where it is furthest left, right, up and down.",
  chk=[("expand(4*(x-2)**2+9*(y+1)**2-36)","4*x**2+9*y**2-16*x+18*y-11")],
  s=A(r"4(x^2-4x)+9(y^2+2y)&=11",
      r"4(x-2)^2-16+9(y+1)^2-9&=11",
      r"4(x-2)^2+9(y+1)^2&=36",
      r"&\boxed{\frac{(x-2)^2}9+\frac{(y+1)^2}4=1}")+
    r"<p>Centre \(\boxed{(2,-1)}\); extreme points \((-1,-1)\), \((5,-1)\), \((2,1)\), \((2,-3)\).</p>"),
 dict(id="d95q7",sec="17H",kind="drill",tech="TF",q=r"For the hyperbola \(\dfrac{(y-1)^2}{4}-\dfrac{(x+2)^2}{9}=1\), give the centre, the vertices and the equations of the asymptotes.",
  chk=[("Rational(2,3)*(-2)+Rational(7,3)","1"),("-Rational(2,3)*(-2)-Rational(1,3)","1")],
  s=r"<p>Compare with \(\dfrac{(y-k)^2}{a^2}-\dfrac{(x-h)^2}{b^2}=1\): \(a=2\) and \(b=3\). The \(y\) term is positive, so it opens up and down.</p>"+
    r"<p>Centre: \(\boxed{(-2,1)}\)</p>"+
    r"<p>The vertices are \(2\) units above and below the centre.</p>"+
    r"<p>Vertices: \(\boxed{(-2,3),\ (-2,-1)}\)</p>"+
    A(r"y-1&=\pm\tfrac23(x+2)&&\text{asymptotes}",
      r"&\boxed{y=\tfrac23x+\tfrac73,\quad y=-\tfrac23x-\tfrac13}")),
 dict(id="d95q8",sec="17I",kind="drill",tech="TF",q=r"Find the Cartesian equation of each curve, with any restriction on \(x\).",parts=[r"\(x=3\cos t+1,\ y=2\sin t-1\)",r"\(x=e^t,\ y=e^{2t}+1\)"],
  chk=[("simplify((3*cos(t))**2/9+(2*sin(t))**2/4)","1"),("exp(2*t)+1-exp(t)**2","1")],
  s=r"<p><b>a.</b></p>"+
    A(r"\cos t=\tfrac{x-1}3,\ \sin t&=\tfrac{y+1}2",
      r"&\boxed{\frac{(x-1)^2}9+\frac{(y+1)^2}4=1}")+
    r"<p><b>b.</b></p>"+
    A(r" y&=(e^t)^2+1",
      r"&\boxed{y=x^2+1,\ x>0}")),
 dict(id="d95q9",sec="17J",kind="drill",tech="TF",q=r"Polar coordinates.",parts=[r"Convert \((-\sqrt3,-1)\) to polar form with \(r>0\), \(\theta\in(-\pi,\pi]\).",r"Find the Cartesian equation of \(r=6\sin\theta\) and describe the curve.",r"Find the Cartesian equation of \(r=2\sec\theta\)."],
  chk=[("2*cos(-5*pi/6)","-sqrt(3)"),("2*sin(-5*pi/6)","-1"),("expand(x**2+(y-3)**2-9)","x**2+y**2-6*y")],
  s=r"<p><b>a.</b></p>"+
    A(r" r=2,\ \theta&=-\tfrac{5\pi}6\ (\text{quadrant 3})",
      r"&\boxed{\left[2,-\tfrac{5\pi}6\right]}")+
    r"<p><b>b.</b></p>"+
    A(r"r^2&=6r\sin\theta",
      r"x^2+y^2&=6y",
      r"&\boxed{x^2+(y-3)^2=9}")+
    r"<p><b>c.</b></p>"+
    A(r"r\cos\theta&=2",
      r"&\boxed{x=2}")+
    r"<p>Part b is a circle with centre \((0,3)\) and radius 3; part c is a vertical line.</p>"),
 dict(id="d95q10",chk=[("[Rational(X,2)-1 for X in (0,4)]","[-1,1]")],sec="Mixed",kind="mc",tech="TF",q=r"The maximal domain of \(y=\cos^{-1}\!\left(\tfrac x2-1\right)\) is",opts=[r"\([-1,1]\)",r"\([0,2]\)",r"\([0,4]\)",r"\([-2,2]\)",r"\([0,\pi]\)"],
  s=r"<p>The input of \(\cos^{-1}\) must be in \([-1,1]\).</p>"+
    A(r"-1\le\tfrac x2-1&\le1",
      r"0\le\tfrac x2&\le2",
      r"0\le x&\le4")+
    r"<p>\(\boxed{\text{C}}\)</p>"),
 dict(id="d95q11",sec="Mixed",kind="mc",tech="TF",q=r"The curve \(x=2+3\cos t\), \(y=3\sin t-1\) is a circle with",opts=[r"centre \((2,-1)\), radius 3",r"centre \((-2,1)\), radius 3",r"centre \((2,-1)\), radius 9",r"centre \((3,3)\), radius 2",r"centre \((2,1)\), radius 3"],
  chk=[("simplify((3*cos(t))**2+(3*sin(t))**2)","9")],
  s=A(r"x-2&=3\cos t",
      r"y+1&=3\sin t",
      r"(x-2)^2+(y+1)^2&=9\cos^2t+9\sin^2t",
      r"&=9")+
    r"<p>Compare with \((x-h)^2+(y-k)^2=r^2\): the centre is \((2,-1)\) and the radius is \(\sqrt9=3\).</p>"+
    r"<p>\(\boxed{\text{A}}\)</p>"),
 dict(id="d95q12",sec="Mixed",kind="ext",tech="TF",min=18,q=r"Let \(f(x)=x^2-2x-3\).",
  parts=[r"Sketch \(y=|f(x)|\), labelling the axis intercepts and the turning point.",r"Solve \(|f(x)|=3\).",r"Give the asymptotes and the turning point of \(y=\dfrac1{f(x)}\).",r"Find the values of \(k\) for which \(|f(x)|=k\) has exactly four solutions."],
  chk=[("[abs(expand(v**2-2*v-3)) for v in (1-sqrt(7),0,2,1+sqrt(7))]","[3,3,3,3]"),("1/(1-2-3)","-Rational(1,4)")],
  s=r"<p><b>a.</b></p>"+
    r"<p>\(f(x)=(x+1)(x-3)\), minimum \((1,-4)\). Reflect the part below the axis: intercepts \((-1,0)\), \((3,0)\), \((0,3)\) and a local maximum at \(\boxed{(1,4)}\).</p>"+
    r"<p><b>b.</b></p>"+
    A(r" f(x)=3&:\ x^2-2x-6=0",
      r"x&=1\pm\sqrt7",
      r"f(x)=-3&:\ x^2-2x=0",
      r"x&=0,\ 2",
      r"&\boxed{x=1-\sqrt7,\ 0,\ 2,\ 1+\sqrt7}")+
    r"<p><b>c.</b></p>"+
    r"<p>Asymptotes \(\boxed{x=-1,\ x=3,\ y=0}\); local maximum \(\boxed{\left(1,-\tfrac14\right)}\).</p>"+
    r"<p><b>d.</b></p>"+
    r"<p>The line \(y=k\) cuts the graph four times when it is below the local maximum and above the axis: \(\boxed{0<k<4}\).</p>"),
]))

# ---------------- Chapter 18, set 2 ----------------
X.append(dict(ch=18, focus="Second extra set for Chapter 18: complex arithmetic, equating real and imaginary parts, the Argand plane, quadratics and cubics over C, polar form, and loci.", qs=[
 dict(id="d96q1",sec="18B",kind="drill",tech="TF",q=r"Let \(z=2+i\) and \(w=1-3i\). Find, in the form \(a+bi\):",parts=[r"\(zw\)",r"\(\dfrac zw\)",r"\(\bar z^{\,2}\)"],
  chk=[("expand((2+I)*(1-3*I))","5-5*I"),("simplify((2+I)/(1-3*I))","(-1+7*I)/10"),("expand((2-I)**2)","3-4*I")],
  s=r"<p><b>a.</b></p>"+
    A(r" zw&=2-6i+i-3i^2",
      r"&=\boxed{5-5i}")+
    r"<p><b>b.</b></p>"+
    A(r"\frac{(2+i)(1+3i)}{(1-3i)(1+3i)}&=\frac{2+7i+3i^2}{10}",
      r"&=\boxed{-\tfrac1{10}+\tfrac7{10}i}")+
    r"<p><b>c.</b></p>"+
    A(r"(2-i)^2&=4-4i+i^2",
      r"&=\boxed{3-4i}")),
 dict(id="d96q2",sec="18A",kind="drill",tech="TF",q=r"Find the real numbers \(a\), \(b\), \(x\) and \(y\).",parts=[r"\((a+bi)(2-i)=8+i\)",r"\((x+2y)+(x-y)i=5-i\)"],
  chk=[("simplify((8+I)/(2-I))","3+2*I"),("[1+2*2,1-2]","[5,-1]")],
  s=r"<p><b>a.</b></p>"+
    A(r" a+bi&=\frac{(8+i)(2+i)}{5}",
      r"&=\frac{15+10i}5",
      r"&=3+2i",
      r"&\boxed{a=3,\ b=2}")+
    r"<p><b>b.</b></p>"+
    A(r" x+2y=5,\ x-y&=-1",
      r"3y&=6",
      r"&\boxed{y=2,\ x=1}")),
 dict(id="d96q3",sec="18C",kind="drill",tech="TF",q=r"Let \(z=1+\sqrt3\,i\).",parts=[r"Find \(|z|\) and write \(iz\) in the form \(a+bi\).",r"Describe the geometric effect of multiplying by \(i\).",r"Find \(|z-\bar z|\)."],
  chk=[("abs(1+sqrt(3)*I)","2"),("expand(I*(1+sqrt(3)*I))","-sqrt(3)+I"),("abs(2*sqrt(3)*I)","2*sqrt(3)")],
  s=r"<p><b>a.</b></p>"+
    A(r"|z|&=\sqrt{1+3}=\boxed{2}",
      r"iz&=i+\sqrt3i^2",
      r"&=\boxed{-\sqrt3+i}")+
    r"<p><b>b.</b></p>"+
    r"<p>A rotation of \(90^\circ\) anticlockwise about the origin.</p>"+
    r"<p><b>c.</b></p>"+
    A(r" z-\bar z&=2\sqrt3\,i",
      r"|z-\bar z|&=\boxed{2\sqrt3}")),
 dict(id="d96q4",sec="18D",kind="drill",tech="TF",q=r"Solve over \(\mathbb C\).",parts=[r"\(z^2-6z+13=0\)",r"\(2z^2+2z+5=0\)"],
  chk=[("expand((3+2*I)**2-6*(3+2*I)+13)","0"),("expand(2*(-Rational(1,2)+Rational(3,2)*I)**2+2*(-Rational(1,2)+Rational(3,2)*I)+5)","0")],
  s=r"<p><b>a.</b></p>"+
    A(r"(z-3)^2+4&=0",
      r"&\boxed{z=3\pm2i}")+
    r"<p><b>b.</b></p>"+
    A(r" z&=\frac{-2\pm\sqrt{4-40}}{4}",
      r"&=\frac{-2\pm6i}{4}",
      r"&=\boxed{-\tfrac12\pm\tfrac32i}")),
 dict(id="d96q5",sec="18E",kind="drill",tech="TF",q=r"Polynomial equations.",parts=[r"Solve \(z^3+z^2+3z-5=0\) over \(\mathbb C\).",r"Given that \(1+i\) is a root of \(z^3-4z^2+6z-4=0\), find the other roots."],
  chk=[("expand((x-1)*(x**2+2*x+5))","x**3+x**2+3*x-5"),("expand((x-2)*(x**2-2*x+2))","x**3-4*x**2+6*x-4")],
  s=r"<p><b>a.</b></p>"+
    A(r" P(1)&=0",
      r"(z-1)(z^2+2z+5)&=0",
      r"(z+1)^2+4&=0",
      r"&\boxed{z=1,\ -1\pm2i}")+
    r"<p><b>b.</b></p>"+
    A(r"&1-i\text{ is also a root}",
      r"(z-1-i)(z-1+i)&=z^2-2z+2",
      r"z^3-4z^2+6z-4&=(z^2-2z+2)(z-2)",
      r"&\boxed{1-i,\ 2}")),
 dict(id="d96q6",sec="18F",kind="drill",tech="TF",q=r"Polar form.",parts=[r"Write \(-1+\sqrt3\,i\) in the form \(r\operatorname{cis}\theta\), \(\theta\in(-\pi,\pi]\).",r"Write \(4\operatorname{cis}\!\left(-\tfrac{3\pi}4\right)\) in the form \(a+bi\)."],
  chk=[("abs(-1+sqrt(3)*I)","2"),("arg(-1+sqrt(3)*I)","2*pi/3"),("expand_complex(4*exp(-3*I*pi/4))","-2*sqrt(2)-2*sqrt(2)*I")],
  s=r"<p><b>a.</b></p>"+
    A(r"r&=\sqrt{(-1)^2+(\sqrt3)^2}",
      r"&=2")+
    r"<p>The point is in quadrant 2, with reference angle \(\tan^{-1}\sqrt3=\tfrac\pi3\).</p>"+
    A(r"\theta&=\pi-\tfrac\pi3",
      r"&=\tfrac{2\pi}3",
      r"&\boxed{2\operatorname{cis}\tfrac{2\pi}3}")+
    r"<p><b>b.</b></p>"+
    A(r"4\operatorname{cis}\left(-\tfrac{3\pi}4\right)&=4\cos\left(-\tfrac{3\pi}4\right)+4\sin\left(-\tfrac{3\pi}4\right)i",
      r"&=4\left(-\tfrac{\sqrt2}2\right)+4\left(-\tfrac{\sqrt2}2\right)i&&\text{quadrant 3}",
      r"&=\boxed{-2\sqrt2-2\sqrt2\,i}")),
 dict(id="d96q7",sec="18F",kind="drill",tech="TF",q=r"Let \(z=2\operatorname{cis}\tfrac\pi4\) and \(w=\operatorname{cis}\tfrac\pi3\). Find, in polar form with \(\theta\in(-\pi,\pi]\):",parts=[r"\(zw\)",r"\(\dfrac zw\)",r"\(z^2\), and give it in the form \(a+bi\)"],
  chk=[("pi/4+pi/3","7*pi/12"),("pi/4-pi/3","-pi/12"),("expand_complex((2*exp(I*pi/4))**2)","4*I")],
  s=r"<p><b>a.</b></p>"+
    r"<p>Multiply the moduli and add the arguments.</p>"+
    A(r"zw&=(2\times1)\operatorname{cis}\left(\tfrac\pi4+\tfrac\pi3\right)",
      r"&=\boxed{2\operatorname{cis}\tfrac{7\pi}{12}}")+
    r"<p><b>b.</b></p>"+
    r"<p>Divide the moduli and subtract the arguments.</p>"+
    A(r"\frac zw&=\frac21\operatorname{cis}\left(\tfrac\pi4-\tfrac\pi3\right)",
      r"&=\boxed{2\operatorname{cis}\!\left(-\tfrac\pi{12}\right)}")+
    r"<p><b>c.</b></p>"+
    A(r"z^2&=2^2\operatorname{cis}\left(2\times\tfrac\pi4\right)&&\text{de Moivre's theorem}",
      r"&=4\operatorname{cis}\tfrac\pi2",
      r"&=\boxed{4i}")),
 dict(id="d96q8",sec="18G",kind="drill",tech="TF",q=r"Describe each subset of the complex plane and give its Cartesian equation.",parts=[r"\(\{z:|z-2i|=3\}\)",r"\(\{z:\operatorname{Re}(z)+\operatorname{Im}(z)=4\}\)",r"\(\{z:|z-1|=|z+i|\}\)"],
  chk=[("expand((x-1)**2+y**2-(x**2+(y+1)**2))","-2*x-2*y")],
  s=r"<p><b>a.</b></p>"+
    A(r"&\ \text{circle, centre }(0,2),\text{ radius }3:\ \boxed{x^2+(y-2)^2=9}")+
    r"<p><b>b.</b></p>"+
    A(r"&\ \text{straight line}:\ \boxed{x+y=4}")+
    r"<p><b>c.</b></p>"+
    A(r"(x-1)^2+y^2&=x^2+(y+1)^2",
      r"-2x&=2y",
      r"&\boxed{y=-x}")+
    r"<p>Part c is the perpendicular bisector of the points \(1\) and \(-i\).</p>"),
 dict(id="d96q9",sec="Mixed",kind="mc",tech="TF",q=r"\((1+i)^4\) equals",opts=[r"\(4\)",r"\(-4\)",r"\(4i\)",r"\(-4i\)",r"\(0\)"],chk=[("expand((1+I)**4)","-4")],
  s=A(r"(1+i)^2&=1+2i+i^2",
      r"&=2i",
      r"(1+i)^4&=(2i)^2",
      r"&=4i^2",
      r"&=-4")+
    r"<p>\(\boxed{\text{B}}\)</p>"),
 dict(id="d96q10",sec="Mixed",kind="mc",tech="TF",q=r"\(\left|\dfrac{3+4i}{1-i}\right|\) equals",opts=[r"\(5\)",r"\(\tfrac5{\sqrt2}\)",r"\(5\sqrt2\)",r"\(\tfrac72\)",r"\(\tfrac{25}2\)"],chk=[("abs((3+4*I)/(1-I))","5*sqrt(2)/2")],
  s=A(r"\left|\frac{3+4i}{1-i}\right|&=\frac{|3+4i|}{|1-i|}&&\text{modulus of a quotient}",
      r"&=\frac{\sqrt{9+16}}{\sqrt{1+1}}",
      r"&=\frac5{\sqrt2}")+
    r"<p>\(\boxed{\text{B}}\)</p>"),
 dict(id="d96q11",sec="Mixed",kind="mc",tech="TF",q=r"The set \(\{z:\operatorname{Im}(z)>\operatorname{Re}(z)\}\) is",opts=[r"the half-plane above the line \(y=x\)",r"the half-plane below the line \(y=x\)",r"the half-plane to the right of the line \(y=x\)",r"the first quadrant",r"the line \(y=x\)"],
  s=r"<p>Let \(z=x+yi\).</p>"+
    A(r"\operatorname{Im}(z)&\gt\operatorname{Re}(z)",
      r"y&\gt x")+
    r"<p>That's every point above the line \(y=x\).</p>"+
    r"<p>\(\boxed{\text{A}}\)</p>"),
 dict(id="d96q12",sec="Mixed",kind="ext",tech="TF",min=18,q=r"Let \(P(z)=z^3+az^2+bz+10\), where \(a,b\in\mathbb R\). One root is \(1-2i\).",
  parts=[r"Write down another root and explain why it is a root.",r"Find the quadratic factor of \(P(z)\) with these two roots.",r"Find the third root and the values of \(a\) and \(b\).",r"Plot the three roots on an Argand diagram and find the area of the triangle they form."],
  chk=[("expand((x-1+2*I)*(x-1-2*I))","x**2-2*x+5"),("expand((x**2-2*x+5)*(x+2))","x**3+x+10"),("Rational(1,2)*4*3","6")],
  s=r"<p><b>a.</b></p>"+
    r"<p>\(\boxed{1+2i}\): the coefficients are real, so non-real roots come in conjugate pairs.</p>"+
    r"<p><b>b.</b></p>"+
    A(r"(z-1)^2+4&=\boxed{z^2-2z+5}")+
    r"<p><b>c.</b></p>"+
    A(r"(z^2-2z+5)(z-r)&:\ \text{constant }-5r=10",
      r"&\boxed{r=-2}",
      r"(z^2-2z+5)(z+2)&=z^3+z+10",
      r"&\boxed{a=0,\ b=1}")+
    r"<p><b>d.</b></p>"+
    r"<p>Vertices \((1,2)\), \((1,-2)\), \((-2,0)\): base 4 on the line \(x=1\), height 3, so area \(\boxed{6}\).</p>"),
]))

# ---------------- Chapter 20, set 2 ----------------
X.append(dict(ch=20, focus="Second extra set for Chapter 20: transformation matrices from images, rotations and reflections at any angle, compositions, inverses, images of curves, area and the full reflection matrix.", qs=[
 dict(id="d97q1",sec="20A",kind="drill",tech="TF",q=r"A linear transformation maps \((1,0)\) to \((3,-1)\) and \((0,1)\) to \((1,2)\).",parts=[r"Write its matrix.",r"Find the image of \((-2,4)\).",r"Find the point whose image is \((7,0)\)."],
  chk=[("Matrix([[3,1],[-1,2]])*Matrix([-2,4])","Matrix([-2,10])"),("Matrix([[3,1],[-1,2]])*Matrix([2,1])","Matrix([7,0])")],
  s=r"<p><b>a.</b></p>"+
    A(r" T&=\boxed{\begin{bmatrix}3&1\\-1&2\end{bmatrix}}")+
    r"<p><b>b.</b></p>"+
    A(r" T\begin{bmatrix}-2\\4\end{bmatrix}&=\begin{bmatrix}-2\\10\end{bmatrix}",
      r"&\boxed{(-2,10)}")+
    r"<p><b>c.</b></p>"+
    A(r"3x+y=7,\ -x+2y&=0",
      r"x&=2y,\ 7y=7",
      r"&\boxed{(2,1)}")),
 dict(id="d97q2",chk=[("Matrix([[-1,0],[0,1]])*Matrix([2,5])","Matrix([-2,5])"),("Matrix([[1,0],[0,2]])*Matrix([2,5])","Matrix([2,10])"),("Matrix([[1,0],[-3,1]])*Matrix([2,5])","Matrix([2,-1])")],sec="20B",kind="drill",tech="TF",q=r"Write the matrix of each transformation.",parts=[r"Reflection in the \(y\)-axis.",r"Dilation of factor 2 from the \(x\)-axis.",r"Shear of factor \(-3\) parallel to the \(y\)-axis."],
  s=r"<p><b>a.</b></p>"+
    A(r"&\ \boxed{\begin{bmatrix}-1&0\\0&1\end{bmatrix}}")+
    r"<p><b>b.</b></p>"+
    A(r"&\ \boxed{\begin{bmatrix}1&0\\0&2\end{bmatrix}}&&y\text{ values are doubled}")+
    r"<p><b>c.</b></p>"+
    A(r"&\ \boxed{\begin{bmatrix}1&0\\-3&1\end{bmatrix}}&&(x,y)\to(x,y-3x)")),
 dict(id="d97q3",sec="20C",kind="drill",tech="TF",q=r"Rotations and reflections.",parts=[r"Write the matrix of the rotation of \(120^\circ\) anticlockwise about the origin.",r"Write the matrix of the reflection in the line \(y=\sqrt3\,x\).",r"Find the image of \((2,0)\) under the reflection in part b."],
  chk=[("Matrix([[cos(2*pi/3),sin(2*pi/3)],[sin(2*pi/3),-cos(2*pi/3)]])*Matrix([2,0])","Matrix([-1,sqrt(3)])")],
  s=r"<p><b>a.</b></p>"+
    A(r"\begin{bmatrix}\cos120^\circ&-\sin120^\circ\\\sin120^\circ&\cos120^\circ\end{bmatrix}&=\boxed{\begin{bmatrix}-\tfrac12&-\tfrac{\sqrt3}2\\\tfrac{\sqrt3}2&-\tfrac12\end{bmatrix}}")+
    r"<p><b>b.</b></p>"+
    A(r"\text{the line makes }60^\circ\text{ with the }x\text{-axis}&:\ \begin{bmatrix}\cos120^\circ&\sin120^\circ\\\sin120^\circ&-\cos120^\circ\end{bmatrix}=\boxed{\begin{bmatrix}-\tfrac12&\tfrac{\sqrt3}2\\\tfrac{\sqrt3}2&\tfrac12\end{bmatrix}}")+
    r"<p><b>c.</b></p>"+
    A(r"(2,0)&\to\boxed{(-1,\sqrt3)}")),
 dict(id="d97q4",sec="20D",kind="drill",tech="TF",q=r"A dilation of factor 2 from the \(y\)-axis is followed by a reflection in the line \(y=x\).",parts=[r"Find the matrix of the combined transformation.",r"Find the image of \((1,3)\)."],
  chk=[("Matrix([[0,1],[1,0]])*Matrix([[2,0],[0,1]])","Matrix([[0,1],[2,0]])"),("Matrix([[0,1],[2,0]])*Matrix([1,3])","Matrix([3,2])")],
  s=r"<p><b>a.</b></p>"+
    A(r"\begin{bmatrix}0&1\\1&0\end{bmatrix}\begin{bmatrix}2&0\\0&1\end{bmatrix}&=\boxed{\begin{bmatrix}0&1\\2&0\end{bmatrix}}&&\text{the first transformation goes on the right}")+
    r"<p><b>b.</b></p>"+
    A(r"(1,3)&\to\boxed{(3,2)}")),
 dict(id="d97q5",sec="20E",kind="drill",tech="TF",q=r"Let \(T="+M([[2,1],[5,3]])+r"\).",parts=[r"Find \(T^{-1}\).",r"Find the point whose image under \(T\) is \((4,11)\)."],
  chk=[("Matrix([[2,1],[5,3]]).inv()","Matrix([[3,-1],[-5,2]])"),("Matrix([[3,-1],[-5,2]])*Matrix([4,11])","Matrix([1,2])")],
  s=r"<p><b>a.</b></p>"+
    A(r"\det T&=6-5=1",
      r"T^{-1}&=\boxed{\begin{bmatrix}3&-1\\-5&2\end{bmatrix}}")+
    r"<p><b>b.</b></p>"+
    A(r" T^{-1}\begin{bmatrix}4\\11\end{bmatrix}&=\begin{bmatrix}1\\2\end{bmatrix}",
      r"&\boxed{(1,2)}")),
 dict(id="d97q6",sec="20F",kind="drill",tech="TF",q=r"Images of graphs.",parts=[r"Find the image of \(y=x^2\) under the transformation with matrix \("+M([[2,0],[0,3]])+r"\).",r"Find the image of \(y=2x+1\) under the transformation with matrix \("+M([[1,1],[0,1]])+r"\)."],
  chk=[("3*(t/2)**2*Rational(4,3)","t**2"),("(2*(3*t+1)+1)/Rational(3)","2*t+1")],
  s=r"<p><b>a.</b></p>"+
    A(r"x'=2x,\ y'&=3y",
      r"\frac{y'}3&=\left(\frac{x'}2\right)^2",
      r"&\boxed{y=\tfrac34x^2}")+
    r"<p><b>b.</b></p>"+
    A(r"x'=x+y,\ y'&=y",
      r"x&=x'-y'",
      r"y'&=2(x'-y')+1",
      r"3y'&=2x'+1",
      r"&\boxed{y=\tfrac{2x+1}3}")),
 dict(id="d97q7",sec="20G",kind="drill",tech="TF",q=r"Let \(T="+M([[3,1],[2,4]])+r"\). Find the area of the image under \(T\) of:",parts=[r"the unit square",r"a circle of radius 1"],
  chk=[("Matrix([[3,1],[2,4]]).det()","10")],
  s=A(r"\det T&=12-2=10")+
    r"<p><b>a.</b></p>"+
    A(r"&\ \boxed{10}")+
    r"<p><b>b.</b></p>"+
    A(r"&\ 10\times\pi=\boxed{10\pi}")+
    r"<p>Areas scale by \(|\det T|\), whatever the shape.</p>"),
 dict(id="d97q8",sec="20H",kind="drill",tech="TF",q=r"Find a transformation of the form \((x,y)\to(x+a,\ by+c)\) that maps:",parts=[r"\(y=\sqrt x\) onto \(y=2\sqrt{x-3}+1\)",r"\(y=\tfrac1x\) onto \(y=\tfrac3{x+1}-2\)"],
  chk=[("2*sqrt((t+3)-3)+1-(2*sqrt(t)+1)","0"),("3/((t-1)+1)-2-(3/t-2)","0")],
  s=r"<p>Let the image of \((x,y)\) be \((x',y')=(x+a,\ by+c)\).</p>"+
    r"<p><b>a.</b></p>"+
    r"<p>Rearrange \(y'=2\sqrt{x'-3}+1\) to match \(y=\sqrt x\).</p>"+
    A(r"\frac{y'-1}2&=\sqrt{x'-3}",
      r"x&=x'-3",
      r"y&=\frac{y'-1}2",
      r"x'&=x+3",
      r"y'&=2y+1")+
    r"<p>\(\boxed{(x,y)\to(x+3,\ 2y+1)}\)</p>"+
    r"<p><b>b.</b></p>"+
    r"<p>Rearrange \(y'=\dfrac3{x'+1}-2\) to match \(y=\dfrac1x\).</p>"+
    A(r"\frac{y'+2}3&=\frac1{x'+1}",
      r"x&=x'+1",
      r"y&=\frac{y'+2}3",
      r"x'&=x-1",
      r"y'&=3y-2")+
    r"<p>\(\boxed{(x,y)\to(x-1,\ 3y-2)}\)</p>"+
    r"<p>Check with the point \(\left(t,\tfrac1t\right)\) on \(y=\tfrac1x\). Its image is \(\left(t-1,\tfrac3t-2\right)\), and \(\tfrac3{(t-1)+1}-2=\tfrac3t-2\).</p>"),
 dict(id="d97q9",sec="Mixed",kind="mc",tech="TF",q=r"The matrix \("+M([[0,-1],[1,0]])+r"\) represents",opts=[r"a rotation of \(90^\circ\) anticlockwise",r"a rotation of \(90^\circ\) clockwise",r"a reflection in \(y=x\)",r"a reflection in \(y=-x\)",r"a rotation of \(180^\circ\)"],
  chk=[("Matrix([[0,-1],[1,0]])*Matrix([1,0])","Matrix([0,1])")],
  s=r"<p>The columns are the images of \((1,0)\) and \((0,1)\).</p>"+
    A(r"(1,0)&\to(0,1)",
      r"(0,1)&\to(-1,0)")+
    r"<p>Both have turned \(90^\circ\) anticlockwise.</p>"+
    r"<p>\(\boxed{\text{A}}\)</p>"),
 dict(id="d97q10",sec="Mixed",kind="mc",tech="TF",q=r"The matrix \("+M([["k",2],[3,"k"]])+r"\) has no inverse when",opts=[r"\(k=\pm6\)",r"\(k=\pm\sqrt6\)",r"\(k=6\) only",r"\(k=0\)",r"\(k=\pm3\)"],
  chk=[("solve(m**2-6,m)","[-sqrt(6),sqrt(6)]")],
  s=r"<p>There's no inverse when the determinant is \(0\).</p>"+
    A(r"(k)(k)-(2)(3)&=0",
      r"k^2&=6",
      r"k&=\pm\sqrt6")+
    r"<p>\(\boxed{\text{B}}\)</p>"),
 dict(id="d97q11",sec="Mixed",kind="mc",tech="TF",q=r"A triangle of area 6 is dilated by factor 3 from the \(x\)-axis and then by factor 2 from the \(y\)-axis. The area of its image is",opts=[r"\(11\)",r"\(30\)",r"\(36\)",r"\(12\)",r"\(18\)"],chk=[("6*3*2","36")],
  s=r"<p>The dilation from the \(x\)-axis multiplies \(y\)-values by \(3\), and the one from the \(y\)-axis multiplies \(x\)-values by \(2\).</p>"+
    A(r"T&=\begin{bmatrix}2&0\\0&3\end{bmatrix}",
      r"\det T&=6",
      r"\text{image area}&=6\times6&&\text{$|\det T|\times$ original area}",
      r"&=36")+
    r"<p>\(\boxed{\text{C}}\)</p>"),
 dict(id="d97q12",sec="Mixed",kind="ext",tech="TF",min=18,q=r"Let \(S\) be the reflection in the line \(y=\tfrac12x\), which makes angle \(\theta\) with the positive \(x\)-axis.",
  parts=[r"Using \(\tan\theta=\tfrac12\), find \(\cos2\theta\) and \(\sin2\theta\), and hence show that \(S="+M([[r"\tfrac35",r"\tfrac45"],[r"\tfrac45",r"-\tfrac35"]])+r"\).",r"Find \(S^2\) and explain the result.",r"Find the image of \((5,0)\).",r"Show that the line \(y=-2x\) is mapped onto itself, and describe what happens to its points."],
  chk=[("[(1-Rational(1,4))/(1+Rational(1,4)),2*Rational(1,2)/(1+Rational(1,4))]","[Rational(3,5),Rational(4,5)]"),("Matrix([[Rational(3,5),Rational(4,5)],[Rational(4,5),-Rational(3,5)]])**2","eye(2)"),
       ("Matrix([[Rational(3,5),Rational(4,5)],[Rational(4,5),-Rational(3,5)]])*Matrix([-1,2])","Matrix([1,-2])")],
  s=r"<p><b>a.</b></p>"+
    A(r"\cos2\theta&=\frac{1-\tan^2\theta}{1+\tan^2\theta}",
      r"&=\frac{3/4}{5/4}",
      r"&=\tfrac35",
      r"\sin2\theta&=\frac{2\tan\theta}{1+\tan^2\theta}",
      r"&=\tfrac45",
      r"S&=\begin{bmatrix}\cos2\theta&\sin2\theta\\\sin2\theta&-\cos2\theta\end{bmatrix}",
      r"&=\begin{bmatrix}\tfrac35&\tfrac45\\\tfrac45&-\tfrac35\end{bmatrix}")+
    r"<p><b>b.</b></p>"+
    r"<p>\(S^2=\boxed{I}\): reflecting twice in the same line returns every point to where it started.</p>"+
    r"<p><b>c.</b></p>"+
    A(r"(5,0)&\to\boxed{(3,4)}")+
    r"<p><b>d.</b></p>"+
    A(r" S\begin{bmatrix}-t\\2t\end{bmatrix}&=\begin{bmatrix}-\tfrac35t+\tfrac85t\\-\tfrac45t-\tfrac65t\end{bmatrix}",
      r"&=\begin{bmatrix}t\\-2t\end{bmatrix}")+
    r"<p>Each point \((-t,2t)\) goes to \((t,-2t)\), still on \(y=-2x\). The line is perpendicular to the mirror, so every point is sent to the opposite side, the same distance from the origin.</p>"),
]))

# ---------------- Chapter 21, set 2 ----------------
X.append(dict(ch=21, focus="Second extra set for Chapter 21: vector arithmetic, unit vectors and midpoints, angles, perpendicular and parallel vectors, resolutes, a semicircle proof, river crossings, a moving particle and forces.", qs=[
 dict(id="d98q1",sec="21B",kind="drill",tech="TF",q=r"Let \(\mathbf a=2\mathbf i+5\mathbf j\) and \(\mathbf b=-3\mathbf i+\mathbf j\).",parts=[r"Find \(2\mathbf a-3\mathbf b\).",r"Find \(|\mathbf a+\mathbf b|\)."],
  chk=[("2*Matrix([2,5])-3*Matrix([-3,1])","Matrix([13,7])"),("Matrix([-1,6]).norm()","sqrt(37)")],
  s=r"<p><b>a.</b></p>"+
    A(r"2\mathbf a-3\mathbf b&=2(2\mathbf i+5\mathbf j)-3(-3\mathbf i+\mathbf j)",
      r"&=(4\mathbf i+10\mathbf j)-(-9\mathbf i+3\mathbf j)",
      r"&=\boxed{13\mathbf i+7\mathbf j}")+
    r"<p><b>b.</b></p>"+
    A(r"\mathbf a+\mathbf b&=(2-3)\mathbf i+(5+1)\mathbf j",
      r"&=-\mathbf i+6\mathbf j",
      r"|\mathbf a+\mathbf b|&=\sqrt{(-1)^2+6^2}",
      r"&=\boxed{\sqrt{37}}")),
 dict(id="d98q2",sec="21B",kind="drill",tech="TF",q=r"Points \(A(-1,3)\) and \(B(2,7)\) are given.",parts=[r"Find \(\overrightarrow{AB}\) and \(|\overrightarrow{AB}|\).",r"Find the unit vector in the direction of \(\overrightarrow{AB}\).",r"Find the position vector of the midpoint of \(AB\)."],
  chk=[("Matrix([3,4]).norm()","5")],
  s=r"<p><b>a.</b></p>"+
    A(r"\overrightarrow{AB}&=\boxed{3\mathbf i+4\mathbf j}",
      r"|\overrightarrow{AB}|&=\boxed{5}")+
    r"<p><b>b.</b></p>"+
    A(r"&\ \boxed{\tfrac35\mathbf i+\tfrac45\mathbf j}")+
    r"<p><b>c.</b></p>"+
    A(r"\tfrac12\left[(-\mathbf i+3\mathbf j)+(2\mathbf i+7\mathbf j)\right]&=\boxed{\tfrac12\mathbf i+5\mathbf j}")),
 dict(id="d98q3",sec="21C",kind="drill",tech="TF",q=r"Let \(\mathbf a=4\mathbf i-3\mathbf j\) and \(\mathbf b=2\mathbf i+\mathbf j\). Find \(\mathbf a\cdot\mathbf b\) and the angle between \(\mathbf a\) and \(\mathbf b\), to one decimal place.",
  chk=[("Matrix([4,-3]).dot(Matrix([2,1]))","5"),("deg(acos(5/(5*sqrt(5))))","63.4")],
  s=A(r"\mathbf a\cdot\mathbf b&=4(2)+(-3)(1)",
      r"&=\boxed{5}",
      r"|\mathbf a|&=\sqrt{4^2+(-3)^2}",
      r"&=5",
      r"|\mathbf b|&=\sqrt{2^2+1^2}",
      r"&=\sqrt5",
      r"\cos\theta&=\frac{\mathbf a\cdot\mathbf b}{|\mathbf a||\mathbf b|}",
      r"&=\frac5{5\sqrt5}",
      r"&=\frac1{\sqrt5}",
      r"\theta&\approx\boxed{63.4^\circ}")),
 dict(id="d98q4",sec="21C",kind="drill",tech="TF",q=r"Let \(\mathbf u=k\mathbf i+3\mathbf j\) and \(\mathbf v=2\mathbf i-4\mathbf j\). Find \(k\) if:",parts=[r"\(\mathbf u\) and \(\mathbf v\) are perpendicular",r"\(\mathbf u\) and \(\mathbf v\) are parallel"],
  chk=[("2*6-12","0"),("Rational(-3,2)*(-4)-3*2","0")],
  s=r"<p><b>a.</b></p>"+
    A(r"2k-12&=0",
      r"&\boxed{k=6}")+
    r"<p><b>b.</b></p>"+
    A(r"\mathbf u=\lambda\mathbf v&:\ 3=-4\lambda",
      r"\lambda&=-\tfrac34,\ k=2\lambda=\boxed{-\tfrac32}")),
 dict(id="d98q5",sec="21D",kind="drill",tech="TF",q=r"Let \(\mathbf a=2\mathbf i+3\mathbf j\) and \(\mathbf b=3\mathbf i+4\mathbf j\).",parts=[r"Find the scalar resolute of \(\mathbf a\) in the direction of \(\mathbf b\).",r"Find the vector resolute of \(\mathbf a\) in the direction of \(\mathbf b\).",r"Write \(\mathbf a\) as the sum of a vector parallel to \(\mathbf b\) and a vector perpendicular to \(\mathbf b\)."],
  chk=[("Matrix([2,3]).dot(Matrix([3,4]))/5","Rational(18,5)"),("Matrix([2,3])-Rational(18,25)*Matrix([3,4])","Matrix([-Rational(4,25),Rational(3,25)])"),("Matrix([-4,3]).dot(Matrix([3,4]))","0")],
  s=r"<p><b>a.</b></p>"+
    A(r"\frac{\mathbf a\cdot\mathbf b}{|\mathbf b|}&=\frac{6+12}{5}",
      r"&=\boxed{\tfrac{18}5}")+
    r"<p><b>b.</b></p>"+
    A(r"\frac{18}{25}(3\mathbf i+4\mathbf j)&=\boxed{\tfrac{54}{25}\mathbf i+\tfrac{72}{25}\mathbf j}")+
    r"<p><b>c.</b></p>"+
    A(r"\mathbf a&=\boxed{\left(\tfrac{54}{25}\mathbf i+\tfrac{72}{25}\mathbf j\right)+\left(-\tfrac4{25}\mathbf i+\tfrac3{25}\mathbf j\right)}")+
    r"<p>Check: \(\left(-\tfrac4{25}\mathbf i+\tfrac3{25}\mathbf j\right)\cdot\mathbf b=\tfrac{-12+12}{25}=0\).</p>"),
 dict(id="d98q6",sec="21E",kind="proof",tech="TF",q=r"\(AB\) is a diameter of a circle with centre \(O\), and \(P\) is any other point on the circle. Let \(\overrightarrow{OB}=\mathbf a\) and \(\overrightarrow{OP}=\mathbf p\). Use vectors to prove that \(\angle APB=90^\circ\).",
  s=A(r"\overrightarrow{OA}&=-\mathbf a,\quad|\mathbf p|=|\mathbf a|\ \text{(radii)}",
      r"\overrightarrow{PA}&=-\mathbf a-\mathbf p",
      r"\overrightarrow{PB}&=\mathbf a-\mathbf p",
      r"\overrightarrow{PA}\cdot\overrightarrow{PB}&=-(\mathbf a+\mathbf p)\cdot(\mathbf a-\mathbf p)",
      r"&=-\left(|\mathbf a|^2-|\mathbf p|^2\right)",
      r"&=0")+
    r"<p>Both vectors are non-zero, so \(PA\perp PB\) and \(\angle APB=90^\circ\). \(\blacksquare\)</p>"),
 dict(id="d98q7",sec="21F",kind="worded",tech="CAS",q=r"A river is 60 m wide and flows at 1 m/s. A swimmer can swim at 2 m/s relative to the water.",parts=[r"The swimmer heads straight across. Find the resultant speed, the time to cross and how far downstream they land.",r"In which direction should the swimmer head to land directly opposite the start, and how long does that crossing take, to one decimal place?"],
  chk=[("sqrt(5)","sqrt(4+1)"),("60/2*1","30"),("60/(2*cos(pi/6))","34.6")],
  s=r"<p><b>a.</b></p>"+
    A(r"\text{speed}&=\sqrt{2^2+1^2}=\boxed{\sqrt5\text{ m/s}},\quad\text{time}=\tfrac{60}2=\boxed{30\text{ s}},\quad\text{drift}=1\times30=\boxed{30\text{ m}}")+
    r"<p><b>b.</b></p>"+
    A(r"2\sin\theta&=1",
      r"\theta&=30^\circ\ \text{upstream of straight across}",
      r"\text{across speed}&=2\cos30^\circ",
      r"&=\sqrt3",
      r"\text{time}&=\tfrac{60}{\sqrt3}",
      r"&\approx\boxed{34.6\text{ s}}")),
 dict(id="d98q8",sec="21G",kind="drill",tech="TF",q=r"A particle has position \(\mathbf r=(1+2t)\mathbf i+(3-t)\mathbf j\) m at time \(t\) s.",parts=[r"Find the Cartesian equation of its path.",r"Find its speed.",r"Find the time at which it is closest to the origin, and that closest distance."],
  chk=[("Matrix([2,-1]).norm()","sqrt(5)"),("solve(diff((1+2*t)**2+(3-t)**2,t),t)","[Rational(1,5)]"),("sqrt((1+2*Rational(1,5))**2+(3-Rational(1,5))**2)","7*sqrt(5)/5")],
  s=r"<p><b>a.</b></p>"+
    A(r"t&=3-y",
      r"x&=1+2(3-y)",
      r"&\boxed{x+2y=7}")+
    r"<p><b>b.</b></p>"+
    A(r"|2\mathbf i-\mathbf j|&=\boxed{\sqrt5\text{ m/s}}")+
    r"<p><b>c.</b></p>"+
    A(r"|\mathbf r|^2&=(1+2t)^2+(3-t)^2",
      r"&=5t^2-2t+10",
      r"\text{minimum at }t&=\tfrac15:\ |\mathbf r|^2=\tfrac{49}5")+
    r"<p>\(\boxed{t=\tfrac15,\ \tfrac{7\sqrt5}5\text{ m}}\)</p>"),
 dict(id="d98q9",sec="21H",kind="drill",tech="TF",q=r"Three forces act on a particle that stays at rest: \(\mathbf F_1=4\mathbf i+\mathbf j\), \(\mathbf F_2=-2\mathbf i+5\mathbf j\) and \(\mathbf F_3\) (newtons). Find \(\mathbf F_3\) and its magnitude.",
  chk=[("-(Matrix([4,1])+Matrix([-2,5]))","Matrix([-2,-6])"),("Matrix([-2,-6]).norm()","2*sqrt(10)")],
  s=A(r"\mathbf F_1+\mathbf F_2+\mathbf F_3&=\mathbf 0",
      r"\mathbf F_3&=\boxed{-2\mathbf i-6\mathbf j}",
      r"|\mathbf F_3|&=\sqrt{4+36}",
      r"&=\boxed{2\sqrt{10}\text{ N}}")),
 dict(id="d98q10",sec="Mixed",kind="mc",tech="TF",q=r"\(|\mathbf a|=3\), \(|\mathbf b|=4\) and \(\mathbf a\cdot\mathbf b=6\). The angle between \(\mathbf a\) and \(\mathbf b\) is",opts=[r"\(30^\circ\)",r"\(45^\circ\)",r"\(60^\circ\)",r"\(90^\circ\)",r"\(120^\circ\)"],chk=[("acos(Rational(6,12))","pi/3")],
  s=A(r"\cos\theta&=\frac{\mathbf a\cdot\mathbf b}{|\mathbf a||\mathbf b|}",
      r"&=\frac6{3\times4}",
      r"&=\tfrac12",
      r"\theta&=60^\circ")+
    r"<p>\(\boxed{\text{C}}\)</p>"),
 dict(id="d98q11",sec="Mixed",kind="mc",tech="TF",q=r"Which vector is perpendicular to \(3\mathbf i-2\mathbf j\)?",opts=[r"\(2\mathbf i+3\mathbf j\)",r"\(3\mathbf i+2\mathbf j\)",r"\(-3\mathbf i+2\mathbf j\)",r"\(2\mathbf i-3\mathbf j\)",r"\(\mathbf i+\mathbf j\)"],chk=[("Matrix([3,-2]).dot(Matrix([2,3]))","0")],
  s=r"<p>Perpendicular vectors have a dot product of \(0\). Test each option with \(3\mathbf i-2\mathbf j\).</p>"+
    A(r"\text{A: }3(2)+(-2)(3)&=0",
      r"\text{B: }3(3)+(-2)(2)&=5",
      r"\text{C: }3(-3)+(-2)(2)&=-13",
      r"\text{D: }3(2)+(-2)(-3)&=12",
      r"\text{E: }3(1)+(-2)(1)&=1")+
    r"<p>\(\boxed{\text{A}}\)</p>"),
 dict(id="d98q12",sec="Mixed",kind="ext",tech="TF",min=18,q=r"\(OABC\) is a parallelogram with \(\overrightarrow{OA}=\mathbf a\) and \(\overrightarrow{OC}=\mathbf c\). \(M\) is the midpoint of \(AB\), and \(OM\) meets the diagonal \(AC\) at \(P\).",
  parts=[r"Express \(\overrightarrow{OB}\), \(\overrightarrow{AC}\) and \(\overrightarrow{OM}\) in terms of \(\mathbf a\) and \(\mathbf c\).",r"Let \(\overrightarrow{OP}=\lambda\overrightarrow{OM}\) and \(\overrightarrow{AP}=\mu\overrightarrow{AC}\). Find \(\lambda\) and \(\mu\).",r"Hence state the ratio \(AP:PC\).",r"If \(|\mathbf a|=|\mathbf c|\), show that \(\overrightarrow{OB}\cdot\overrightarrow{AC}=0\), and explain what this means."],
  chk=[("solve([v-(1-u),v/2-u],[u,v])[u]","Rational(1,3)"),("solve([v-(1-u),v/2-u],[u,v])[v]","Rational(2,3)")],
  s=r"<p><b>a.</b></p>"+
    A(r"\overrightarrow{OB}&=\overrightarrow{OA}+\overrightarrow{AB}",
      r"&=\boxed{\mathbf a+\mathbf c}&&\text{$\overrightarrow{AB}=\overrightarrow{OC}$ in a parallelogram}",
      r"\overrightarrow{AC}&=\overrightarrow{AO}+\overrightarrow{OC}",
      r"&=\boxed{\mathbf c-\mathbf a}",
      r"\overrightarrow{OM}&=\overrightarrow{OA}+\tfrac12\overrightarrow{AB}",
      r"&=\boxed{\mathbf a+\tfrac12\mathbf c}")+
    r"<p><b>b.</b></p>"+
    r"<p>Write \(\overrightarrow{OP}\) in two ways.</p>"+
    A(r"\overrightarrow{OP}&=\lambda\overrightarrow{OM}",
      r"&=\lambda\mathbf a+\tfrac\lambda2\mathbf c",
      r"\overrightarrow{OP}&=\overrightarrow{OA}+\mu\overrightarrow{AC}",
      r"&=\mathbf a+\mu(\mathbf c-\mathbf a)",
      r"&=(1-\mu)\mathbf a+\mu\mathbf c")+
    r"<p>\(\mathbf a\) and \(\mathbf c\) aren't parallel, so the coefficients can be equated.</p>"+
    A(r"\lambda&=1-\mu&&\text{coefficients of $\mathbf a$}",
      r"\tfrac\lambda2&=\mu&&\text{coefficients of $\mathbf c$}",
      r"\lambda&=1-\tfrac\lambda2",
      r"\tfrac{3\lambda}2&=1",
      r"&\boxed{\lambda=\tfrac23,\ \mu=\tfrac13}")+
    r"<p><b>c.</b></p>"+
    r"<p>\(\overrightarrow{AP}=\tfrac13\overrightarrow{AC}\), so \(AP\) is \(\tfrac13\) of \(AC\) and \(PC\) is the other \(\tfrac23\).</p>"+
    r"<p>\(\boxed{AP:PC=1:2}\)</p>"+
    r"<p><b>d.</b></p>"+
    A(r"\overrightarrow{OB}\cdot\overrightarrow{AC}&=(\mathbf a+\mathbf c)\cdot(\mathbf c-\mathbf a)",
      r"&=\mathbf a\cdot\mathbf c-|\mathbf a|^2+|\mathbf c|^2-\mathbf c\cdot\mathbf a",
      r"&=|\mathbf c|^2-|\mathbf a|^2",
      r"&=0&&\text{$|\mathbf a|=|\mathbf c|$}")+
    r"<p>as required.</p>"+
    r"<p>A parallelogram with equal adjacent sides is a rhombus. The dot product is \(0\), so the diagonals of a rhombus are perpendicular.</p>"),
]))

# ---------------- Chapter 23, set 2 ----------------
X.append(dict(ch=23, focus="Second extra set for Chapter 23: position, velocity and acceleration, distance versus displacement, working back from acceleration, constant acceleration formulas, falling objects, a velocity–time graph and a catch-up problem.", qs=[
 dict(id="d99q1",sec="23A",kind="drill",tech="TF",q=r"A particle moves in a line with position \(x=t^3-9t^2+24t\) m at time \(t\ge0\) s.",parts=[r"Find the times when it is at rest, and its positions then.",r"Find its acceleration at each of those times."],
  chk=[("factor(3*t**2-18*t+24)","3*(t-4)*(t-2)"),("[v**3-9*v**2+24*v for v in (2,4)]","[20,16]"),("[6*v-18 for v in (2,4)]","[-6,6]")],
  s=r"<p><b>a.</b></p>"+
    A(r"v&=\frac{dx}{dt}",
      r"&=3t^2-18t+24")+
    r"<p>At rest means \(v=0\).</p>"+
    A(r"3(t^2-6t+8)&=0",
      r"3(t-2)(t-4)&=0",
      r"&\boxed{t=2,\ t=4}",
      r"x(2)&=8-36+48",
      r"&=\boxed{20\text{ m}}",
      r"x(4)&=64-144+96",
      r"&=\boxed{16\text{ m}}")+
    r"<p><b>b.</b></p>"+
    A(r"a&=\frac{dv}{dt}",
      r"&=6t-18",
      r"a(2)&=12-18",
      r"&=\boxed{-6\text{ m/s}^2}",
      r"a(4)&=24-18",
      r"&=\boxed{6\text{ m/s}^2}")),
 dict(id="d99q2",sec="23A",kind="drill",tech="TF",q=r"For the particle in question 1, over the first 5 seconds find:",parts=[r"the displacement",r"the distance travelled",r"the average velocity and the average speed"],
  chk=[("125-225+120","20"),("20+(20-16)+(20-16)","28")],
  s=A(r"x(0)=0,\ x(2)=20,\ x(4)&=16,\ x(5)=20")+
    r"<p><b>a.</b></p>"+
    A(r"&\ \boxed{20\text{ m}}")+
    r"<p><b>b.</b></p>"+
    A(r"20+4+4&=\boxed{28\text{ m}}")+
    r"<p><b>c.</b></p>"+
    A(r"\tfrac{20}5=\boxed{4\text{ m/s}},\quad\tfrac{28}5&=\boxed{5.6\text{ m/s}}")),
 dict(id="d99q3",sec="23B",kind="drill",tech="TF",q=r"A particle has acceleration \(a=4-2t\) m/s\(^2\). At \(t=0\) it has velocity \(-3\) m/s and is at \(x=1\) m.",parts=[r"Find \(v\) in terms of \(t\), and the times it is at rest.",r"Find \(x\) in terms of \(t\), and its position at each of those times."],
  chk=[("integrate(4-2*t,t)-3","-t**2+4*t-3"),("[2*v**2-v**3/3-3*v+1 for v in (Integer(1),Integer(3))]","[-Rational(1,3),1]")],
  s=r"<p><b>a.</b></p>"+
    A(r" v&=4t-t^2-3",
      r"&=-(t-1)(t-3)",
      r"&\boxed{t=1,\ t=3}")+
    r"<p><b>b.</b></p>"+
    A(r" x&=\boxed{2t^2-\tfrac{t^3}3-3t+1}",
      r"x(1)&=\boxed{-\tfrac13\text{ m}},\quad x(3)=\boxed{1\text{ m}}")),
 dict(id="d99q4",sec="23B",kind="drill",tech="TF",q=r"A particle starts at the origin with velocity \(v=t^2-4\) m/s.",parts=[r"When is it at rest, and where is it then?",r"When does it return to the origin?"],
  chk=[("Rational(8,3)-8","-Rational(16,3)"),("solve(t**3/3-4*t,t)","[2*sqrt(3)]")],
  s=r"<p><b>a.</b></p>"+
    r"<p>At rest means \(v=0\).</p>"+
    A(r"t^2-4&=0",
      r"t&=2&&\text{$t\ge0$}",
      r"x&=\int(t^2-4)\,dt",
      r"&=\tfrac{t^3}3-4t+c",
      r"c&=0&&\text{starts at the origin}",
      r"x(2)&=\tfrac83-8",
      r"&=-\tfrac{16}3")+
    r"<p>\(\boxed{t=2,\ x=-\tfrac{16}3\text{ m}}\)</p>"+
    r"<p><b>b.</b></p>"+
    r"<p>At the origin, \(x=0\).</p>"+
    A(r"\tfrac{t^3}3-4t&=0",
      r"t\left(\tfrac{t^2}3-4\right)&=0")+
    r"<p>\(t=0\) is the start, so solve the other factor.</p>"+
    A(r"t^2&=12",
      r"t&=2\sqrt3&&\text{$t\gt0$}")+
    r"<p>\(\boxed{t=2\sqrt3\text{ s}}\)</p>"),
 dict(id="d99q5",sec="23C",kind="drill",tech="TF",q=r"A car speeds up uniformly from 10 m/s to 30 m/s over a distance of 100 m. Find its acceleration and the time taken.",
  chk=[("(30**2-10**2)/Rational(200)","4"),("(30-10)/4","5")],
  s=r"<p>The acceleration is constant, with \(u=10\), \(v=30\) and \(s=100\). Time isn't known yet, so use the formula without \(t\).</p>"+
    A(r"v^2&=u^2+2as",
      r"30^2&=10^2+2a(100)",
      r"900&=100+200a",
      r"200a&=800")+
    r"<p>\(\boxed{a=4\text{ m/s}^2}\)</p>"+
    r"<p>Now find the time.</p>"+
    A(r"v&=u+at",
      r"30&=10+4t",
      r"4t&=20")+
    r"<p>\(\boxed{t=5\text{ s}}\)</p>"),
 dict(id="d99q6",sec="23C",kind="drill",tech="TF",q=r"Take \(g=9.8\) m/s\(^2\) and ignore air resistance.",parts=[r"A stone is dropped from a cliff 78.4 m high. How long does it take to reach the ground, and how fast is it going then?",r"A ball is thrown straight up at 19.6 m/s. Find its greatest height and when it reaches it."],
  chk=[("sqrt(2*Rational(784,10)/Rational(98,10))","4"),("Rational(98,10)*4","Rational(392,10)"),("Rational(196,10)**2/(2*Rational(98,10))","Rational(196,10)")],
  s=r"<p><b>a.</b></p>"+
    A(r"78.4&=4.9t^2",
      r"t^2&=16",
      r"&\boxed{t=4\text{ s}},\quad v=9.8\times4=\boxed{39.2\text{ m/s}}")+
    r"<p><b>b.</b></p>"+
    A(r"0&=19.6-9.8t",
      r"&\boxed{t=2\text{ s}},\quad s=\frac{19.6^2}{2\times9.8}=\boxed{19.6\text{ m}}")),
 dict(id="d99q7",sec="23D",kind="worded",tech="TF",q=r"A cyclist speeds up uniformly from 4 m/s to 10 m/s in 6 s, rides at 10 m/s for 20 s, then slows uniformly to rest in 5 s.",parts=[r"Sketch the velocity–time graph.",r"Find the acceleration in the first and last stages.",r"Find the total distance travelled and the average speed for the whole trip."],
  chk=[("Rational(4+10,2)*6+10*20+Rational(1,2)*5*10","267"),("Rational(267,31)","8.61")],
  s=r"<p><b>a.</b></p>"+
    r"<p>Straight segments joining \((0,4)\), \((6,10)\), \((26,10)\) and \((31,0)\).</p>"+
    r"<p><b>b.</b></p>"+
    A(r"\tfrac{10-4}6&=\boxed{1\text{ m/s}^2},\quad\tfrac{0-10}5=\boxed{-2\text{ m/s}^2}")+
    r"<p><b>c.</b></p>"+
    A(r"\tfrac{4+10}2(6)+10(20)+\tfrac12(5)(10)&=42+200+25",
      r"&=\boxed{267\text{ m}}",
      r"\text{average speed}&=\tfrac{267}{31}",
      r"&\approx\boxed{8.61\text{ m/s}}")),
 dict(id="d99q8",sec="23C",kind="worded",tech="CAS",q=r"Car A passes point \(O\) at a constant 15 m/s. Two seconds later car B starts from rest at \(O\) with constant acceleration 3 m/s\(^2\) in the same direction. Find when B catches A, measured from when A passed \(O\), and how far from \(O\) this happens, to two decimal places.",
  chk=[("7+3*sqrt(5)","13.71"),("15*(7+3*sqrt(5))","205.62"),("expand(Rational(3,2)*((7+3*sqrt(5))-2)**2-15*(7+3*sqrt(5)))","0")],
  s=A(r"x_A&=15t,\quad x_B=\tfrac32(t-2)^2\ \text{for }t\ge2",
      r"\tfrac32(t-2)^2&=15t",
      r"t^2-14t+4&=0",
      r"t&=7\pm3\sqrt5;\ t\ge2")+
    r"<p>\(\boxed{t=7+3\sqrt5\approx13.71\text{ s}}\)</p>"+
    A(r"x&=15t\approx\boxed{205.62\text{ m}}")),
 dict(id="d99q9",sec="Mixed",kind="mc",tech="TF",q=r"A particle has position \(x=2t^3-3t^2\), \(t\ge0\). Its acceleration at the first time after \(t=0\) that it is at rest is",opts=[r"\(-6\)",r"\(0\)",r"\(6\)",r"\(12\)",r"\(3\)"],chk=[("12*1-6","6")],
  s=A(r"v&=\frac{dx}{dt}",
      r"&=6t^2-6t")+
    r"<p>At rest means \(v=0\).</p>"+
    A(r"6t(t-1)&=0",
      r"t&=0\ \text{or}\ t=1")+
    r"<p>The first time after \(t=0\) is \(t=1\).</p>"+
    A(r"a&=\frac{dv}{dt}",
      r"&=12t-6",
      r"a(1)&=6")+
    r"<p>\(\boxed{\text{C}}\)</p>"),
 dict(id="d99q10",sec="Mixed",kind="mc",tech="TF",q=r"A particle has velocity \(v=3t^2-2\). Its displacement from \(t=0\) to \(t=2\) is",opts=[r"\(2\)",r"\(4\)",r"\(6\)",r"\(8\)",r"\(10\)"],chk=[("integrate(3*t**2-2,(t,0,2))","4")],
  s=A(r"\text{displacement}&=\int_0^2(3t^2-2)\,dt",
      r"&=\left[t^3-2t\right]_0^2",
      r"&=(8-4)-0",
      r"&=4")+
    r"<p>\(\boxed{\text{B}}\)</p>"),
 dict(id="d99q11",sec="Mixed",kind="mc",tech="TF",q=r"An object starts from rest and covers 50 m in 5 s with constant acceleration. Its acceleration is",opts=[r"\(2\text{ m/s}^2\)",r"\(4\text{ m/s}^2\)",r"\(5\text{ m/s}^2\)",r"\(10\text{ m/s}^2\)",r"\(20\text{ m/s}^2\)"],chk=[("50/(Rational(1,2)*25)","4")],
  s=r"<p>The acceleration is constant, with \(u=0\), \(s=50\) and \(t=5\).</p>"+
    A(r"s&=ut+\tfrac12at^2",
      r"50&=0+\tfrac12a(5)^2",
      r"50&=12.5a",
      r"a&=4")+
    r"<p>\(\boxed{\text{B}}\)</p>"),
 dict(id="d99q12",sec="Mixed",kind="ext",tech="TF",min=18,q=r"A particle moves along a line with velocity \(v=6t-t^2-5\) m/s for \(0\le t\le6\), starting at the origin.",
  parts=[r"Find when the particle is at rest.",r"Find \(x\) in terms of \(t\), and the position at \(t=1\), \(5\) and \(6\).",r"Find the total distance travelled.",r"Find the greatest speed, and when the acceleration is zero."],
  chk=[("[3*v**2-v**3/3-5*v for v in (Integer(1),Integer(5),Integer(6))]","[-Rational(7,3),Rational(25,3),6]"),("Rational(7,3)+(Rational(25,3)+Rational(7,3))+(Rational(25,3)-6)","Rational(46,3)")],
  s=r"<p><b>a.</b></p>"+
    A(r"-(t-1)(t-5)&=0",
      r"&\boxed{t=1,\ t=5}")+
    r"<p><b>b.</b></p>"+
    A(r" x&=\boxed{3t^2-\tfrac{t^3}3-5t}",
      r"x(1)&=-\tfrac73",
      r"x(5)&=\tfrac{25}3",
      r"x(6)&=6")+
    r"<p><b>c.</b></p>"+
    A(r"\tfrac73+\left(\tfrac{25}3+\tfrac73\right)+\left(\tfrac{25}3-6\right)&=\boxed{\tfrac{46}3\text{ m}}")+
    r"<p><b>d.</b></p>"+
    r"<p>\(v(0)=v(6)=-5\) and the largest value of \(v\) is \(4\) at \(t=3\), so the greatest speed is \(\boxed{5\text{ m/s}}\), at \(t=0\) and \(t=6\). \(a=6-2t=0\) at \(\boxed{t=3}\).</p>"),
]))

# ================= Test prep: Chapter 4 test, Mon 1 Feb 2027, 5 PM, 30 min =================
# Lessons 100-103: polynomials (4A), partial fractions (4D), a timed 30-minute test, then the redo pile.
TEST = "<b>Test prep · Mon 1 Feb 2027, 5 PM</b> (Polynomials and partial fractions, 30 minutes). "

X.append(dict(ch=4, focus=TEST+"Part 1 of 4: polynomial identities and equating coefficients (4A), polynomial division, and the remainder and factor theorems.", qs=[
 dict(id="d100q1",sec="4A",kind="drill",tech="TF",q=r"Equating coefficients.",
  parts=[r"Find \(a\), \(b\) and \(c\) such that \(3x^2-12x+7\equiv a(x-b)^2+c\).",r"Find \(b\) and \(c\) such that \(x^3+6x^2+5x-12\equiv(x-1)(x^2+bx+c)\).",r"Find \(a\) and \(b\) such that \(5x-1\equiv a(x+1)+b(x-2)\)."],
  chk=[("3*(x-2)**2-5","3*x**2-12*x+7"),("(x-1)*(x**2+7*x+12)","x**3+6*x**2+5*x-12"),("3*(x+1)+2*(x-2)","5*x-1")],
  s=r"<p><b>a.</b></p>"+
    A(r"a(x-b)^2+c&=ax^2-2abx+ab^2+c",
      r"x^2:\ a&=3",
      r"x:\ -6b&=-12",
      r"b&=2",
      r"\text{const}:\ 12+c&=7",
      r"c&=-5",
      r"&\boxed{a=3,\ b=2,\ c=-5}")+
    r"<p><b>b.</b></p>"+
    A(r"(x-1)(x^2+bx+c)&=x^3+(b-1)x^2+(c-b)x-c",
      r"x^2:\ b-1&=6",
      r"b&=7",
      r"\text{const}:\ -c&=-12",
      r"c&=12",
      r"\text{check }x:\ c-b&=5\ \checkmark",
      r"&\boxed{b=7,\ c=12}")+
    r"<p><b>c.</b></p>"+
    A(r"x:\ a+b&=5",
      r"\text{const}:\ a-2b&=-1",
      r"3b&=6",
      r"&\boxed{a=3,\ b=2}")),
 dict(id="d100q2",sec="4A",kind="drill",tech="TF",q=r"Divide, giving the quotient and the remainder.",
  parts=[r"\(\left(2x^3-3x^2+4x-5\right)\div(x-2)\)",r"\(\left(6x^3+x^2+3\right)\div(2x-1)\)",r"\(\left(x^4-3x^2+x+2\right)\div\left(x^2+x-1\right)\)"],
  chk=[("(x-2)*(2*x**2+x+6)+7","2*x**3-3*x**2+4*x-5"),("(2*x-1)*(3*x**2+2*x+1)+4","6*x**3+x**2+3"),("(x**2+x-1)*(x**2-x-1)+x+1","x**4-3*x**2+x+2")],
  s=r"<p><b>a.</b></p>"+
    r"<p>Long division (or synthetic division with 2):</p>"+
    A(r"2x^3\div x&=2x^2:\ \ 2x^3-3x^2-(2x^3-4x^2)=x^2+4x",
      r"x^2\div x&=x:\ \ x^2+4x-(x^2-2x)=6x-5",
      r"6x\div x&=6:\ \ 6x-5-(6x-12)=7")+
    r"<p>\(\boxed{\text{quotient }2x^2+x+6,\ \text{remainder }7}\)</p>"+
    r"<p><b>b.</b></p>"+
    A(r"6x^3\div2x&=3x^2:\ \ 6x^3+x^2-(6x^3-3x^2)=4x^2",
      r"4x^2\div2x&=2x:\ \ 4x^2+0x-(4x^2-2x)=2x+3",
      r"2x\div2x&=1:\ \ 2x+3-(2x-1)=4")+
    r"<p>\(\boxed{\text{quotient }3x^2+2x+1,\ \text{remainder }4}\)</p>"+
    r"<p><b>c.</b></p>"+
    r"<p>Divide by a quadratic the same way; stop when the remainder's degree is less than 2.</p>"+
    A(r"x^2(x^2+x-1)&=x^4+x^3-x^2",
      r"&\text{left }-x^3-2x^2+x+2",
      r"-x(x^2+x-1)&=-x^3-x^2+x",
      r"&\text{left }-x^2+2",
      r"-1(x^2+x-1)&=-x^2-x+1",
      r"&\text{left }x+1")+
    r"<p>\(\boxed{\text{quotient }x^2-x-1,\ \text{remainder }x+1}\)</p>"),
 dict(id="d100q3",sec="4A",kind="drill",tech="TF",q=r"Let \(P(x)=x^3-4x^2+2x+7\).",
  parts=[r"Find the remainder when \(P(x)\) is divided by \(x-3\).",r"Find the remainder when \(P(x)\) is divided by \(2x+1\).",r"When \(x^3+ax^2-5x+3\) is divided by \(x-2\) the remainder is 5. Find \(a\)."],
  chk=[("27-36+6+7","4"),("Rational(-1,8)-4*Rational(1,4)+2*Rational(-1,2)+7","Rational(39,8)"),("8+4*1-10+3","5")],
  s=r"<p>Remainder theorem: dividing by \(x-\alpha\) leaves \(P(\alpha)\); dividing by \(ax+b\) leaves \(P\!\left(-\tfrac ba\right)\).</p>"+
    r"<p><b>a.</b></p>"+
    A(r"P(3)&=27-36+6+7",
      r"&=\boxed{4}")+
    r"<p><b>b.</b></p>"+
    A(r"P\left(-\tfrac12\right)&=-\tfrac18-1-1+7",
      r"&=\boxed{\tfrac{39}{8}}")+
    r"<p><b>c.</b></p>"+
    A(r"8+4a-10+3&=5",
      r"4a&=4",
      r"&\boxed{a=1}")),
 dict(id="d100q4",sec="4A",kind="drill",tech="TF",q=r"Factor theorem.",
  parts=[r"Show that \(x+2\) is a factor of \(x^3+x^2-4x-4\), and factorise it fully.",r"Factorise \(2x^3-3x^2-11x+6\).",r"Solve \(x^3-7x+6=0\)."],
  chk=[("(x+2)*(x-2)*(x+1)","x**3+x**2-4*x-4"),("(x-3)*(2*x-1)*(x+2)","2*x**3-3*x**2-11*x+6"),("[v**3-7*v+6 for v in (1,2,-3)]","[0,0,0]")],
  s=r"<p><b>a.</b></p>"+
    A(r"P(-2)&=-8+4+8-4",
      r"&=0",
      r"&x+2\text{ is a factor}",
      r"x^3+x^2-4x-4&=(x+2)(x^2-x-2)",
      r"&=\boxed{(x+2)(x-2)(x+1)}")+
    r"<p><b>b.</b></p>"+
    r"<p>Try factors of 6 over factors of 2.</p>"+
    A(r"P(3)&=54-27-33+6",
      r"&=0",
      r"2x^3-3x^2-11x+6&=(x-3)(2x^2+3x-2)",
      r"&=\boxed{(x-3)(2x-1)(x+2)}")+
    r"<p><b>c.</b></p>"+
    A(r"P(1)&=1-7+6=0",
      r"x^3-7x+6&=(x-1)(x^2+x-6)",
      r"&=(x-1)(x+3)(x-2)",
      r"&\boxed{x=1,\ 2,\ -3}")),
 dict(id="d100q5",sec="4A",kind="drill",tech="TF",min=8,q=r"\(P(x)=x^3+ax^2+bx-8\). \(x-2\) is a factor of \(P(x)\), and the remainder when \(P(x)\) is divided by \(x+1\) is \(-6\). Find \(a\) and \(b\), and show that \(P(x)=0\) has only one real solution.",
  chk=[("(x-2)*(x**2+3*x+4)","x**3+x**2-2*x-8"),("(-1)**3+(-1)**2-2*(-1)-8","-6"),("discriminant(x**2+3*x+4,x)","-7")],
  s=A(r"P(2)&=8+4a+2b-8",
      r"&=0",
      r"2a+b&=0",
      r"P(-1)&=-1+a-b-8",
      r"&=-6",
      r"a-b&=3",
      r"3a&=3",
      r"&\boxed{a=1,\ b=-2}",
      r"x^3+x^2-2x-8&=(x-2)(x^2+3x+4)",
      r"\Delta&=9-16=-7<0")+
    r"<p>The quadratic factor has no real roots, so the only real solution is \(\boxed{x=2}\).</p>"),
 dict(id="d100q6",sec="4A",kind="worded",tech="TF",q=r"When a polynomial \(P(x)\) is divided by \(x-1\) the remainder is 3, and when it is divided by \(x+2\) the remainder is \(-6\). Find the remainder when \(P(x)\) is divided by \((x-1)(x+2)\).",
  chk=[("3*1+0","3"),("3*(-2)+0","-6")],
  s=r"<p>Dividing by a quadratic leaves a remainder of degree at most 1, so write \(P(x)=(x-1)(x+2)Q(x)+ax+b\).</p>"+
    A(r"P(1)&=a+b=3",
      r"P(-2)&=-2a+b=-6",
      r"3a&=9",
      r"a&=3,\ b=0")+
    r"<p>The remainder is \(\boxed{3x}\).</p>"),
 dict(id="d100q7",sec="4A",kind="drill",tech="TF",q=r"Factorise using the sum or difference of two cubes.",
  parts=[r"\(x^3-27\)",r"\(8x^3+1\)"],
  chk=[("(x-3)*(x**2+3*x+9)","x**3-27"),("(2*x+1)*(4*x**2-2*x+1)","8*x**3+1")],
  s=r"<p>Use \(a^3-b^3=(a-b)(a^2+ab+b^2)\) and \(a^3+b^3=(a+b)(a^2-ab+b^2)\).</p>"+
    r"<p><b>a.</b></p>"+
    A(r"x^3-27&=x^3-3^3&&\text{$a=x$, $b=3$}",
      r"&=\boxed{(x-3)(x^2+3x+9)}")+
    r"<p><b>b.</b></p>"+
    A(r"8x^3+1&=(2x)^3+1^3&&\text{$a=2x$, $b=1$}",
      r"&=\boxed{(2x+1)(4x^2-2x+1)}")),
 dict(id="d100q8",sec="Mixed",kind="mc",tech="TF",q=r"The remainder when \(2x^3+kx^2-x+1\) is divided by \(x-1\) is 4. The value of \(k\) is",
  opts=[r"\(-2\)",r"\(0\)",r"\(1\)",r"\(2\)",r"\(4\)"],chk=[("2+2-1+1","4")],
  s=A(r"P(1)&=4&&\text{remainder theorem}",
      r"2+k-1+1&=4",
      r"k+2&=4",
      r"k&=2")+
    r"<p>\(\boxed{\text{D}}\)</p>"),
 dict(id="d100q9",sec="Mixed",kind="mc",tech="TF",q=r"Which of the following is a factor of \(x^3-2x^2-5x+6\)?",
  opts=[r"\(x+1\)",r"\(x-2\)",r"\(x+3\)",r"\(x-3\)",r"\(2x-1\)"],
  chk=[("[v**3-2*v**2-5*v+6 for v in (-1,2,-3,3,Rational(1,2))]","[8,-4,-24,0,Rational(25,8)]")],
  s=r"<p>\(ax-b\) is a factor when \(P\left(\tfrac ba\right)=0\) (factor theorem). Test each one.</p>"+
    A(r"P(-1)&=-1-2+5+6",
      r"&=8",
      r"P(2)&=8-8-10+6",
      r"&=-4",
      r"P(-3)&=-27-18+15+6",
      r"&=-24",
      r"P(3)&=27-18-15+6",
      r"&=0&&\text{so $x-3$ is a factor}",
      r"P\left(\tfrac12\right)&=\tfrac18-\tfrac12-\tfrac52+6",
      r"&=\tfrac{25}8")+
    r"<p>\(\boxed{\text{D}}\)</p>"),
 dict(id="d100q10",sec="Mixed",kind="mc",tech="TF",q=r"If \(x^2+px+q\equiv(x-3)^2-4\), then \(p+q\) equals",
  opts=[r"\(-10\)",r"\(-1\)",r"\(1\)",r"\(5\)",r"\(11\)"],chk=[("expand((x-3)**2-4)","x**2-6*x+5"),("-6+5","-1")],
  s=A(r"(x-3)^2-4&=x^2-6x+9-4&&\text{expand}",
      r"&=x^2-6x+5",
      r"p&=-6&&\text{equate coefficients of $x$}",
      r"q&=5&&\text{equate constants}",
      r"p+q&=-1")+
    r"<p>\(\boxed{\text{B}}\)</p>"),
 dict(id="d100q11",sec="Mixed",kind="ext",tech="TF",min=16,q=r"Let \(P(x)=2x^3+ax^2+bx-6\). \(x-1\) is a factor of \(P(x)\), and the remainder when \(P(x)\) is divided by \(x+1\) is \(-20\).",
  parts=[r"Find \(a\) and \(b\).",r"Factorise \(P(x)\) into a linear and a quadratic factor, and explain why \(P(x)=0\) has exactly one real solution.",r"Find the remainder when \(P(x)\) is divided by \(2x-1\).",r"Find the quotient and remainder when \(P(x)\) is divided by \(x^2+1\)."],
  chk=[("2*(x-1)*(x**2-x+3)","2*x**3-4*x**2+8*x-6"),("2+(-4)+8-6","0"),("-2+(-4)-8-6","-20"),("discriminant(x**2-x+3,x)","-11"),
       ("2*Rational(1,8)-4*Rational(1,4)+8*Rational(1,2)-6","Rational(-11,4)"),("(x**2+1)*(2*x-4)+6*x-2","2*x**3-4*x**2+8*x-6")],
  s=r"<p><b>a.</b></p>"+
    A(r"P(1)&=2+a+b-6=0",
      r"a+b&=4",
      r"P(-1)&=-2+a-b-6",
      r"&=-20",
      r"a-b&=-12",
      r"2a&=-8",
      r"&\boxed{a=-4,\ b=8}")+
    r"<p><b>b.</b></p>"+
    A(r"P(x)&=2x^3-4x^2+8x-6",
      r"&=2(x^3-2x^2+4x-3)",
      r"&=\boxed{2(x-1)(x^2-x+3)}",
      r"\Delta&=1-12=-11<0")+
    r"<p>The quadratic factor has no real roots, so \(x=1\) is the only real solution.</p>"+
    r"<p><b>c.</b></p>"+
    A(r"P\left(\tfrac12\right)&=\tfrac14-1+4-6",
      r"&=\boxed{-\tfrac{11}{4}}")+
    r"<p><b>d.</b></p>"+
    A(r"2x(x^2+1)&=2x^3+2x",
      r"&\text{left }-4x^2+6x-6",
      r"-4(x^2+1)&=-4x^2-4",
      r"&\text{left }6x-2")+
    r"<p>\(\boxed{\text{quotient }2x-4,\ \text{remainder }6x-2}\)</p>"),
]))

X.append(dict(ch=4, focus=TEST+"Part 2 of 4: partial fractions (4D) with distinct linear factors, repeated linear factors and irreducible quadratic factors, and improper fractions that need dividing first.", qs=[
 dict(id="d101q1",sec="4D",kind="drill",tech="TF",q=r"Distinct linear factors. Express as partial fractions.",
  parts=[r"\(\dfrac{x+11}{(x+3)(x-1)}\)",r"\(\dfrac{5x}{x^2-x-6}\)",r"\(\dfrac{2x^2+6x-2}{x(x-1)(x+2)}\)"],
  chk=[("-2/(x+3)+3/(x-1)","(x+11)/((x+3)*(x-1))"),("3/(x-3)+2/(x+2)","5*x/(x**2-x-6)"),("1/x+2/(x-1)-1/(x+2)","(2*x**2+6*x-2)/(x*(x-1)*(x+2))")],
  s=r"<p><b>a.</b></p>"+
    A(r"x+11&=A(x-1)+B(x+3)",
      r"x=1:\ 12&=4B",
      r"B&=3",
      r"x=-3:\ 8&=-4A",
      r"A&=-2",
      r"&\boxed{-\frac{2}{x+3}+\frac{3}{x-1}}")+
    r"<p><b>b.</b></p>"+
    r"<p>Factorise first: \(x^2-x-6=(x-3)(x+2)\).</p>"+
    A(r"5x&=A(x+2)+B(x-3)",
      r"x=3:\ 15&=5A",
      r"A&=3",
      r"x=-2:\ -10&=-5B",
      r"B&=2",
      r"&\boxed{\frac{3}{x-3}+\frac{2}{x+2}}")+
    r"<p><b>c.</b></p>"+
    A(r"2x^2+6x-2&=A(x-1)(x+2)+Bx(x+2)+Cx(x-1)",
      r"x=0:\ -2&=-2A",
      r"A&=1",
      r"x=1:\ 6&=3B",
      r"B&=2",
      r"x=-2:\ -6&=6C",
      r"C&=-1",
      r"&\boxed{\frac1x+\frac{2}{x-1}-\frac{1}{x+2}}")),
 dict(id="d101q2",sec="4D",kind="drill",tech="TF",q=r"Repeated linear factors. Express as partial fractions.",
  parts=[r"\(\dfrac{3x+5}{(x+1)^2}\)",r"\(\dfrac{x^2+2x+5}{(x-1)(x+1)^2}\)"],
  chk=[("3/(x+1)+2/(x+1)**2","(3*x+5)/(x+1)**2"),("2/(x-1)-1/(x+1)-2/(x+1)**2","(x**2+2*x+5)/((x-1)*(x+1)**2)")],
  s=r"<p>A repeated factor \((x+1)^2\) needs both \(\dfrac{B}{x+1}\) and \(\dfrac{C}{(x+1)^2}\).</p>"+
    r"<p><b>a.</b></p>"+
    A(r"3x+5&=A(x+1)+B",
      r"x:\ A&=3",
      r"x=-1:\ B&=2",
      r"&\boxed{\frac{3}{x+1}+\frac{2}{(x+1)^2}}")+
    r"<p><b>b.</b></p>"+
    A(r"x^2+2x+5&=A(x+1)^2+B(x-1)(x+1)+C(x-1)",
      r"x=1:\ 8&=4A",
      r"A&=2",
      r"x=-1:\ 4&=-2C",
      r"C&=-2",
      r"x^2:\ 1&=A+B",
      r"B&=-1",
      r"&\boxed{\frac{2}{x-1}-\frac{1}{x+1}-\frac{2}{(x+1)^2}}")),
 dict(id="d101q3",sec="4D",kind="drill",tech="TF",q=r"Irreducible quadratic factors. Express as partial fractions.",
  parts=[r"\(\dfrac{5x^2+x+3}{(x-1)(x^2+2)}\)",r"\(\dfrac{x^2-x+4}{x(x^2+4)}\)"],
  chk=[("3/(x-1)+(2*x+3)/(x**2+2)","(5*x**2+x+3)/((x-1)*(x**2+2))"),("1/x-1/(x**2+4)","(x**2-x+4)/(x*(x**2+4))")],
  s=r"<p>Over a quadratic that doesn't factorise, the numerator is linear: \(\dfrac{Bx+C}{x^2+k}\).</p>"+
    r"<p><b>a.</b></p>"+
    A(r"5x^2+x+3&=A(x^2+2)+(Bx+C)(x-1)",
      r"x=1:\ 9&=3A",
      r"A&=3",
      r"x^2:\ 5&=A+B",
      r"B&=2",
      r"\text{const}:\ 3&=2A-C",
      r"C&=3",
      r"&\boxed{\frac{3}{x-1}+\frac{2x+3}{x^2+2}}")+
    r"<p><b>b.</b></p>"+
    A(r"x^2-x+4&=A(x^2+4)+(Bx+C)x",
      r"x=0:\ 4&=4A",
      r"A&=1",
      r"x^2:\ 1&=A+B",
      r"B&=0",
      r"x:\ -1&=C",
      r"&\boxed{\frac1x-\frac{1}{x^2+4}}")),
 dict(id="d101q4",sec="4D",kind="drill",tech="TF",q=r"Improper fractions: divide first, then split the proper part.",
  parts=[r"\(\dfrac{x^2+x+2}{x^2-1}\)",r"\(\dfrac{2x^3+x^2-x+3}{x^2+x}\)"],
  chk=[("1+2/(x-1)-1/(x+1)","(x**2+x+2)/(x**2-1)"),("2*x-1+3/x-3/(x+1)","(2*x**3+x**2-x+3)/(x**2+x)")],
  s=r"<p><b>a.</b></p>"+
    r"<p>The degrees are equal, so divide first.</p>"+
    A(r"\frac{x^2+x+2}{x^2-1}&=1+\frac{x+3}{(x-1)(x+1)}",
      r"x+3&=A(x+1)+B(x-1)",
      r"x=1:\ A&=2",
      r"x=-1:\ B&=-1",
      r"&\boxed{1+\frac{2}{x-1}-\frac{1}{x+1}}")+
    r"<p><b>b.</b></p>"+
    A(r"2x^3+x^2-x+3&=(x^2+x)(2x-1)+3",
      r"\frac{3}{x(x+1)}&=\frac3x-\frac{3}{x+1}",
      r"&\boxed{2x-1+\frac3x-\frac{3}{x+1}}")),
 dict(id="d101q5",sec="4D",kind="drill",tech="CAS",q=r"Use CAS to express as partial fractions, then check one coefficient by hand.",
  parts=[r"\(\dfrac{x^4+2}{x^3-x}\)",r"\(\dfrac{2x^3-3x^2+x+4}{(x^2+1)(x-2)^2}\)"],
  chk=[("x-2/x+Rational(3,2)/(x-1)+Rational(3,2)/(x+1)","(x**4+2)/(x**3-x)"),("1/(x-2)+2/(x-2)**2+(x+1)/(x**2+1)","(2*x**3-3*x**2+x+4)/((x**2+1)*(x-2)**2)")],
  s=r"<p><b>Mathematica</b></p>"+
    PRE("Apart[(x^4 + 2)/(x^3 - x)]\nApart[(2x^3 - 3x^2 + x + 4)/((x^2 + 1)(x - 2)^2)]")+
    r"<p><b>a.</b></p>"+
    r"<p>The numerator has the higher degree, so there's a polynomial part.</p>"+
    A(r"&\boxed{x-\frac2x+\frac{3}{2(x-1)}+\frac{3}{2(x+1)}}")+
    r"<p>Check the coefficient of \(\dfrac1x\) by hand. Divide first.</p>"+
    A(r"x^4+2&=x(x^3-x)+x^2+2",
      r"\frac{x^2+2}{x(x-1)(x+1)}&=\frac Ax+\frac B{x-1}+\frac C{x+1}",
      r"x^2+2&=A(x-1)(x+1)+Bx(x+1)+Cx(x-1)",
      r"x=0:\ 2&=-A",
      r"A&=-2&&\text{matches}")+
    r"<p><b>b.</b></p>"+
    A(r"&\boxed{\frac{1}{x-2}+\frac{2}{(x-2)^2}+\frac{x+1}{x^2+1}}")+
    r"<p>Check the coefficient of \(\dfrac1{(x-2)^2}\) by hand. Call it \(C\), multiply through by \((x^2+1)(x-2)^2\) and put \(x=2\). Every other term becomes \(0\).</p>"+
    A(r"2(2)^3-3(2)^2+2+4&=C(2^2+1)",
      r"10&=5C",
      r"C&=2&&\text{matches}")+
    r"<p>On a TI-Nspire use <i>expand</i> (or <i>propFrac</i> for the division); on a ClassPad use <i>partial fraction</i> in the Interactive menu.</p>"),
 dict(id="d101q6",sec="4D",kind="worded",tech="TF",q=r"Given that \(\dfrac{ax+b}{(x+1)(x-3)}\equiv\dfrac{2}{x+1}+\dfrac{3}{x-3}\), find \(a\) and \(b\).",
  chk=[("2*(x-3)+3*(x+1)","5*x-3")],
  s=r"<p>Combine the right side into one fraction.</p>"+
    A(r"\frac{2}{x+1}+\frac{3}{x-3}&=\frac{2(x-3)+3(x+1)}{(x+1)(x-3)}",
      r"&=\frac{2x-6+3x+3}{(x+1)(x-3)}",
      r"&=\frac{5x-3}{(x+1)(x-3)}")+
    r"<p>Equate coefficients in \(ax+b=5x-3\).</p>"+
    A(r"&\boxed{a=5,\ b=-3}")),
 dict(id="d101q7",sec="Mixed",kind="mc",tech="TF",q=r"The partial fraction form of \(\dfrac{x+3}{(x-2)^2(x^2+1)}\) is",
  opts=[r"\(\dfrac{A}{x-2}+\dfrac{B}{x^2+1}\)",r"\(\dfrac{A}{(x-2)^2}+\dfrac{Bx+C}{x^2+1}\)",r"\(\dfrac{A}{x-2}+\dfrac{B}{(x-2)^2}+\dfrac{C}{x^2+1}\)",r"\(\dfrac{A}{x-2}+\dfrac{B}{(x-2)^2}+\dfrac{Cx+D}{x^2+1}\)",r"\(\dfrac{Ax+B}{(x-2)^2}+\dfrac{C}{x^2+1}\)"],
  chk=[("-Rational(3,5)/(x-2)+1/(x-2)**2+(3*x+1)/(5*(x**2+1))","(x+3)/((x-2)**2*(x**2+1))")],
  s=r"<p>\((x-2)^2\) is a repeated linear factor, so it needs two terms: \(\dfrac A{x-2}+\dfrac B{(x-2)^2}\).</p>"+
    r"<p>\(x^2+1\) is an irreducible quadratic, so it needs a linear numerator: \(\dfrac{Cx+D}{x^2+1}\).</p>"+
    r"<p>That's four unknowns, which matches the degree of the denominator. (Here \(A=-\tfrac35,\ B=1,\ C=\tfrac35,\ D=\tfrac15\).)</p>"+
    r"<p>\(\boxed{\text{D}}\)</p>"),
 dict(id="d101q8",sec="Mixed",kind="mc",tech="TF",q=r"\(\dfrac{1}{x^2-4}\) is equal to",
  opts=[r"\(\dfrac{1}{x-2}-\dfrac{1}{x+2}\)",r"\(\dfrac{1}{4(x-2)}-\dfrac{1}{4(x+2)}\)",r"\(\dfrac{1}{4(x+2)}-\dfrac{1}{4(x-2)}\)",r"\(\dfrac{1}{2(x-2)}-\dfrac{1}{2(x+2)}\)",r"\(\dfrac{1}{(x-2)^2}\)"],
  chk=[("1/(4*(x-2))-1/(4*(x+2))","1/(x**2-4)")],
  s=A(r"1&=A(x+2)+B(x-2)",
      r"x=2:\ A&=\tfrac14",
      r"x=-2:\ B&=-\tfrac14")+
    r"<p>\(\boxed{\text{B}}\)</p>"),
 dict(id="d101q9",sec="Mixed",kind="mc",tech="TF",q=r"\(\dfrac{x^3}{x^2-1}\) is equal to",
  opts=[r"\(x+\dfrac{1}{x^2-1}\)",r"\(x+\dfrac{1}{2(x-1)}+\dfrac{1}{2(x+1)}\)",r"\(x+\dfrac{1}{2(x-1)}-\dfrac{1}{2(x+1)}\)",r"\(\dfrac{1}{2(x-1)}+\dfrac{1}{2(x+1)}\)",r"\(x-\dfrac{1}{2(x-1)}-\dfrac{1}{2(x+1)}\)"],
  chk=[("x+1/(2*(x-1))+1/(2*(x+1))","x**3/(x**2-1)")],
  s=r"<p>The fraction is improper, so divide first.</p>"+
    A(r"x^3&=x(x^2-1)+x",
      r"\frac{x^3}{x^2-1}&=x+\frac x{(x-1)(x+1)}")+
    r"<p>Split the proper part.</p>"+
    A(r"x&=A(x+1)+B(x-1)",
      r"x=1:\ 1&=2A",
      r"A&=\tfrac12",
      r"x=-1:\ -1&=-2B",
      r"B&=\tfrac12")+
    r"<p>So the answer is \(x+\dfrac1{2(x-1)}+\dfrac1{2(x+1)}\).</p>"+
    r"<p>\(\boxed{\text{B}}\)</p>"),
 dict(id="d101q10",sec="Mixed",kind="ext",tech="TF",min=14,q=r"Partial fractions make some sums collapse.",
  parts=[r"Show that \(\dfrac{2}{k(k+2)}=\dfrac1k-\dfrac{1}{k+2}\).",r"Write out the first four and the last two terms of \(\displaystyle\sum_{k=1}^{n}\left(\frac1k-\frac{1}{k+2}\right)\) and find the sum in terms of \(n\).",r"Hence evaluate \(\dfrac{2}{1\times3}+\dfrac{2}{2\times4}+\dots+\dfrac{2}{10\times12}\).",r"What does the sum approach as \(n\to\infty\)?"],
  chk=[("1/k-1/(k+2)","2/(k*(k+2))"),("Rational(3,2)-Rational(1,11)-Rational(1,12)","Rational(175,132)"),("sum(Rational(2,j*(j+2)) for j in range(1,11))","Rational(175,132)")],
  s=r"<p><b>a.</b></p>"+
    A(r"\frac1k-\frac1{k+2}&=\frac{(k+2)-k}{k(k+2)}",
      r"&=\frac{2}{k(k+2)}")+
    r"<p><b>b.</b></p>"+
    A(r"&\left(1-\tfrac13\right)+\left(\tfrac12-\tfrac14\right)+\left(\tfrac13-\tfrac15\right)+\left(\tfrac14-\tfrac16\right)+\dots+\left(\tfrac1{n-1}-\tfrac1{n+1}\right)+\left(\tfrac1n-\tfrac1{n+2}\right)")+
    r"<p>Everything cancels except the first two positive terms and the last two negative terms:</p>"+
    A(r"S_n&=\boxed{\frac32-\frac{1}{n+1}-\frac{1}{n+2}}")+
    r"<p><b>c.</b></p>"+
    A(r"S_{10}&=\frac32-\frac1{11}-\frac1{12}",
      r"&=\frac{198-12-11}{132}",
      r"&=\boxed{\frac{175}{132}}")+
    r"<p><b>d.</b></p>"+
    r"<p>Both fractions go to 0, so the sum approaches \(\boxed{\tfrac32}\).</p>"),
]))

X.append(dict(ch=4, timed=30, focus=TEST+"Part 3 of 4: a timed 30-minute mixed test, the same length as the real one. Set a timer, do Section A (Q1 to Q4) without a calculator and Section B (Q5) with CAS, then mark it with the worked solutions. Anything you get wrong goes to the redo pile for Part 4.", qs=[
 dict(id="d102q1",sec="4A",kind="mc",tech="TF",q=r"<b>Section A.</b> The remainder when \(x^3+2x^2-3x+1\) is divided by \(x+3\) is",
  opts=[r"\(-35\)",r"\(-1\)",r"\(1\)",r"\(3\)",r"\(37\)"],chk=[("(-3)**3+2*9-3*(-3)+1","1")],
  s=A(r"P(-3)&=(-3)^3+2(-3)^2-3(-3)+1&&\text{remainder theorem}",
      r"&=-27+18+9+1",
      r"&=1")+
    r"<p>\(\boxed{\text{C}}\)</p>"),
 dict(id="d102q2",sec="4D",kind="mc",tech="TF",q=r"The partial fraction form of \(\dfrac{2x+1}{(x+1)(x^2+3)}\) is",
  opts=[r"\(\dfrac{A}{x+1}+\dfrac{B}{x^2+3}\)",r"\(\dfrac{A}{x+1}+\dfrac{B}{x+3}\)",r"\(\dfrac{Ax+B}{x+1}+\dfrac{C}{x^2+3}\)",r"\(\dfrac{A}{x+1}+\dfrac{Bx+C}{x^2+3}\)",r"\(\dfrac{A}{x+1}+\dfrac{B}{(x+1)^2}+\dfrac{C}{x^2+3}\)"],
  chk=[("-Rational(1,4)/(x+1)+(x/4+Rational(7,4))/(x**2+3)","(2*x+1)/((x+1)*(x**2+3))")],
  s=r"<p>\(x+1\) is a linear factor, so it takes a constant numerator, \(A\).</p>"+
    r"<p>\(x^2+3\) has no real roots, so it doesn't factorise. It takes a linear numerator, \(Bx+C\).</p>"+
    r"<p>(Here \(A=-\tfrac14,\ B=\tfrac14,\ C=\tfrac74\).)</p>"+
    r"<p>\(\boxed{\text{D}}\)</p>"),
 dict(id="d102q3",sec="4A",kind="drill",tech="TF",q=r"Let \(P(x)=x^3-3x^2-4x+12\).",
  parts=[r"Show that \(x-2\) is a factor of \(P(x)\), and factorise \(P(x)\) fully.",r"Solve \(P(x)=0\)."],
  chk=[("(x-3)*(x-2)*(x+2)","x**3-3*x**2-4*x+12"),("[v**3-3*v**2-4*v+12 for v in (-2,2,3)]","[0,0,0]")],
  s=r"<p><b>a.</b></p>"+
    A(r"P(2)&=8-12-8+12",
      r"&=0")+
    r"<p>So \(x-2\) is a factor of \(P(x)\) (factor theorem), as required.</p>"+
    A(r"P(x)&=x^2(x-3)-4(x-3)&&\text{group in pairs}",
      r"&=(x-3)(x^2-4)",
      r"&=\boxed{(x-3)(x-2)(x+2)}&&\text{difference of two squares}")+
    r"<p><b>b.</b></p>"+
    A(r"(x-3)(x-2)(x+2)&=0&&\text{null factor law}")+
    r"<p>\(\boxed{x=-2,\ 2,\ 3}\)</p>"),
 dict(id="d102q4",sec="4D",kind="drill",tech="TF",q=r"Express as partial fractions.",
  parts=[r"\(\dfrac{x+8}{x^2+x-6}\)",r"\(\dfrac{2x^2-x+3}{x(x-1)^2}\)"],
  chk=[("-1/(x+3)+2/(x-2)","(x+8)/(x**2+x-6)"),("3/x-1/(x-1)+4/(x-1)**2","(2*x**2-x+3)/(x*(x-1)**2)")],
  s=r"<p><b>a.</b></p>"+
    A(r"x+8&=A(x-2)+B(x+3)",
      r"x=2:\ 10&=5B",
      r"B&=2",
      r"x=-3:\ 5&=-5A",
      r"A&=-1",
      r"&\boxed{-\frac{1}{x+3}+\frac{2}{x-2}}")+
    r"<p><b>b.</b></p>"+
    A(r"2x^2-x+3&=A(x-1)^2+Bx(x-1)+Cx",
      r"x=0:\ A&=3",
      r"x=1:\ C&=4",
      r"x^2:\ 2&=A+B",
      r"B&=-1",
      r"&\boxed{\frac3x-\frac{1}{x-1}+\frac{4}{(x-1)^2}}")),
 dict(id="d102q5",sec="4A",kind="drill",tech="CAS",min=6,q=r"<b>Section B (CAS).</b> \(P(x)=x^4+ax^3+bx^2-4x+4\). The remainder when \(P(x)\) is divided by \(x-1\) is 3, and the remainder when it is divided by \(x+2\) is 48.",
  parts=[r"Find \(a\) and \(b\).",r"Find the remainder when \(P(x)\) is divided by \(x^2-1\)."],
  chk=[("[v**4-v**3+3*v**2-4*v+4 for v in (1,-2)]","[3,48]"),("(x**2-1)*(x**2-x+4)+8-5*x","x**4-x**3+3*x**2-4*x+4")],
  s=r"<p><b>Mathematica</b></p>"+
    PRE("p[x_] := x^4 + a x^3 + b x^2 - 4x + 4\nSolve[{p[1] == 3, p[-2] == 48}, {a, b}]\nPolynomialRemainder[p[x] /. {a -> -1, b -> 3}, x^2 - 1, x]")+
    r"<p><b>a.</b></p>"+
    r"<p>Use the remainder theorem twice.</p>"+
    A(r"P(1)&=3",
      r"1+a+b-4+4&=3",
      r"a+b&=2",
      r"P(-2)&=48",
      r"16-8a+4b+8+4&=48",
      r"-8a+4b&=20",
      r"-2a+b&=5")+
    r"<p>Subtract the second equation from the first.</p>"+
    A(r"3a&=-3",
      r"a&=-1",
      r"b&=3",
      r"&\boxed{a=-1,\ b=3}")+
    r"<p><b>b.</b></p>"+
    A(r"x^4-x^3+3x^2-4x+4&=(x^2-1)(x^2-x+4)+(8-5x)",
      r"\text{remainder}&=\boxed{8-5x}")+
    r"<p>Check without CAS. The remainder has the form \(cx+d\), and \(x^2-1=0\) when \(x=\pm1\).</p>"+
    A(r"P(1)&=c+d",
      r"c+d&=3",
      r"P(-1)&=-c+d",
      r"-c+d&=13",
      r"d&=8",
      r"c&=-5&&\text{matches}")),
]))

X.append(dict(ch=4, est=30, focus=TEST+"Part 4 of 4: redo what you got wrong. Open the <a href=\"#redo\">Redo pile</a> and work through every Chapter 4 question there, including the ones from Parts 1 to 3 (the pile holds wrong questions from every chapter, so skip the others for now). Cover the answer, redo it in full, and tick Redone only when you get it right. If the pile is empty, redo the Section A questions of the Part 3 test under time again.", qs=[]))

# ================= Chapter 4 practice pack: 40 questions in four sets =================
# Lessons 104-107, straight after the Chapter 4 test prep: division and the remainder theorem, the factor
# theorem and solving, partial fractions with distinct linear factors, then repeated and irreducible factors.
PACK = "<b>Chapter 4 practice pack</b> for the test on Mon 1 Feb 2027. "

X.append(dict(ch=4, focus=PACK+"Set 1 of 4: polynomial division (by linear and quadratic divisors) and the remainder theorem.", qs=[
 dict(id="d104q1",sec="4A",kind="drill",tech="TF",q=r"Divide, giving the quotient and the remainder.",
  parts=[r"\(\left(x^3+5x^2-2x+1\right)\div(x+2)\)",r"\(\left(3x^3-x^2+2\right)\div(x-1)\)",r"\(\left(4x^3+4x^2-5x+3\right)\div(2x+1)\)"],
  chk=[("(x+2)*(x**2+3*x-8)+17","x**3+5*x**2-2*x+1"),("(x-1)*(3*x**2+2*x+2)+4","3*x**3-x**2+2"),("(2*x+1)*(2*x**2+x-3)+6","4*x**3+4*x**2-5*x+3")],
  s=r"<p><b>a.</b></p>"+
    A(r"x^3\div x&=x^2:\ \ x^3+5x^2-(x^3+2x^2)=3x^2-2x",
      r"3x^2\div x&=3x:\ \ 3x^2-2x-(3x^2+6x)=-8x+1",
      r"-8x\div x&=-8:\ \ -8x+1-(-8x-16)=17")+
    r"<p>\(\boxed{\text{quotient }x^2+3x-8,\ \text{remainder }17}\)</p>"+
    r"<p><b>b.</b></p>"+
    r"<p>Put in the missing \(0x\) term: \(3x^3-x^2+0x+2\).</p>"+
    A(r"3x^3\div x&=3x^2:\ \ 3x^3-x^2-(3x^3-3x^2)=2x^2+0x",
      r"2x^2\div x&=2x:\ \ 2x^2-(2x^2-2x)=2x+2",
      r"2x\div x&=2:\ \ 2x+2-(2x-2)=4")+
    r"<p>\(\boxed{\text{quotient }3x^2+2x+2,\ \text{remainder }4}\)</p>"+
    r"<p><b>c.</b></p>"+
    A(r"4x^3\div2x&=2x^2:\ \ 4x^3+4x^2-(4x^3+2x^2)=2x^2-5x",
      r"2x^2\div2x&=x:\ \ 2x^2-5x-(2x^2+x)=-6x+3",
      r"-6x\div2x&=-3:\ \ -6x+3-(-6x-3)=6")+
    r"<p>\(\boxed{\text{quotient }2x^2+x-3,\ \text{remainder }6}\)</p>"),
 dict(id="d104q2",sec="4A",kind="drill",tech="TF",q=r"Divide by a quadratic. Stop when the remainder has degree less than 2.",
  parts=[r"\(\left(x^4+2x^3-x+5\right)\div\left(x^2+1\right)\)",r"\(\left(2x^3-x^2+4x+1\right)\div\left(x^2-x+2\right)\)"],
  chk=[("(x**2+1)*(x**2+2*x-1)-3*x+6","x**4+2*x**3-x+5"),("(x**2-x+2)*(2*x+1)+x-1","2*x**3-x**2+4*x+1")],
  s=r"<p><b>a.</b></p>"+
    A(r"x^2(x^2+1)&=x^4+x^2",
      r"&\text{left }2x^3-x^2-x+5",
      r"2x(x^2+1)&=2x^3+2x",
      r"&\text{left }-x^2-3x+5",
      r"-1(x^2+1)&=-x^2-1",
      r"&\text{left }-3x+6")+
    r"<p>\(\boxed{\text{quotient }x^2+2x-1,\ \text{remainder }-3x+6}\)</p>"+
    r"<p><b>b.</b></p>"+
    A(r"2x(x^2-x+2)&=2x^3-2x^2+4x",
      r"&\text{left }x^2+1",
      r"1(x^2-x+2)&=x^2-x+2",
      r"&\text{left }x-1")+
    r"<p>\(\boxed{\text{quotient }2x+1,\ \text{remainder }x-1}\)</p>"),
 dict(id="d104q3",sec="4A",kind="drill",tech="TF",q=r"Write each as a polynomial plus a proper fraction.",
  parts=[r"\(\dfrac{x^2+3x+5}{x+1}\)",r"\(\dfrac{2x^3-x+4}{x-2}\)"],
  chk=[("x+2+3/(x+1)","(x**2+3*x+5)/(x+1)"),("2*x**2+4*x+7+18/(x-2)","(2*x**3-x+4)/(x-2)")],
  s=r"<p><b>a.</b></p>"+
    A(r"x^2+3x+5&=(x+1)(x+2)+3",
      r"\frac{x^2+3x+5}{x+1}&=\boxed{x+2+\frac{3}{x+1}}")+
    r"<p><b>b.</b></p>"+
    r"<p>Synthetic division with 2 on the coefficients \(2,\ 0,\ -1,\ 4\): bring down 2, then \(0+4=4\), \(-1+8=7\), \(4+14=18\).</p>"+
    A(r"\frac{2x^3-x+4}{x-2}&=\boxed{2x^2+4x+7+\frac{18}{x-2}}")),
 dict(id="d104q4",sec="4A",kind="drill",tech="TF",q=r"Let \(P(x)=2x^3-5x^2+x+3\). Use the remainder theorem to find the remainder when \(P(x)\) is divided by:",
  parts=[r"\(x+1\)",r"\(x-3\)",r"\(3x-1\)"],
  chk=[("2*(-1)**3-5*(-1)**2+(-1)+3","-5"),("2*27-5*9+3+3","15"),("2*Rational(1,27)-5*Rational(1,9)+Rational(1,3)+3","Rational(77,27)")],
  s=r"<p>Dividing by \(ax+b\) leaves \(P\!\left(-\tfrac ba\right)\).</p>"+
    r"<p><b>a.</b></p>"+
    A(r" P(-1)&=-2-5-1+3",
      r"&=\boxed{-5}")+
    r"<p><b>b.</b></p>"+
    A(r" P(3)&=54-45+3+3",
      r"&=\boxed{15}")+
    r"<p><b>c.</b></p>"+
    A(r" P\left(\tfrac13\right)&=\tfrac{2}{27}-\tfrac{15}{27}+\tfrac{9}{27}+\tfrac{81}{27}",
      r"&=\boxed{\tfrac{77}{27}}")),
 dict(id="d104q5",sec="4A",kind="drill",tech="TF",q=r"Find \(k\).",
  parts=[r"The remainder when \(x^3+kx^2-2x+5\) is divided by \(x+2\) is 9.",r"The remainder when \(2x^3-x^2+kx-4\) is divided by \(2x-1\) is \(-5\)."],
  chk=[("(-2)**3+2*4-2*(-2)+5","9"),("2*Rational(1,8)-Rational(1,4)-2*Rational(1,2)-4","-5")],
  s=r"<p><b>a.</b></p>"+
    A(r"-8+4k+4+5&=9",
      r"4k&=8",
      r"&\boxed{k=2}")+
    r"<p><b>b.</b></p>"+
    A(r" P\left(\tfrac12\right)=\tfrac14-\tfrac14+\tfrac k2-4&=-5",
      r"\tfrac k2&=-1",
      r"&\boxed{k=-2}")),
 dict(id="d104q6",sec="4A",kind="worded",tech="TF",q=r"\(P(x)=x^3+ax^2+bx+2\). The remainder when \(P(x)\) is divided by \(x-1\) is 4, and the remainder when it is divided by \(x+1\) is 6. Find \(a\) and \(b\), then find the remainder when \(P(x)\) is divided by \(x-2\).",
  chk=[("1+3-2+2","4"),("-1+3+2+2","6"),("8+3*4-2*2+2","18")],
  s=A(r"P(1)&=1+a+b+2=4",
      r"a+b&=1",
      r"P(-1)&=-1+a-b+2",
      r"&=6",
      r"a-b&=5",
      r"2a&=6",
      r"&\boxed{a=3,\ b=-2}",
      r"P(2)&=8+12-4+2",
      r"&=\boxed{18}")),
 dict(id="d104q7",sec="4A",kind="worded",tech="TF",q=r"When \(P(x)\) is divided by \(x-2\) the remainder is 5, and when it is divided by \(x+3\) the remainder is \(-5\). Find the remainder when \(P(x)\) is divided by \(x^2+x-6\).",
  chk=[("factor(x**2+x-6)","(x-2)*(x+3)"),("2*2+1","5"),("2*(-3)+1","-5")],
  s=r"<p>\(x^2+x-6=(x-2)(x+3)\). The remainder has degree at most 1, so write \(P(x)=(x-2)(x+3)Q(x)+ax+b\).</p>"+
    A(r"P(2)&=2a+b=5",
      r"P(-3)&=-3a+b=-5",
      r"5a&=10",
      r"a&=2,\ b=1")+
    r"<p>The remainder is \(\boxed{2x+1}\).</p>"),
 dict(id="d104q8",sec="Mixed",kind="mc",tech="TF",q=r"The remainder when \(x^4-3x^2+2x-1\) is divided by \(x-2\) is",
  opts=[r"\(-1\)",r"\(3\)",r"\(7\)",r"\(11\)",r"\(23\)"],chk=[("16-12+4-1","7")],
  s=A(r"P(2)&=2^4-3(2)^2+2(2)-1&&\text{remainder theorem}",
      r"&=16-12+4-1",
      r"&=7")+
    r"<p>\(\boxed{\text{C}}\)</p>"),
 dict(id="d104q9",sec="Mixed",kind="mc",tech="TF",q=r"The quotient when \(x^3-8\) is divided by \(x-2\) is",
  opts=[r"\(x^2-2x+4\)",r"\(x^2+2x+4\)",r"\(x^2+4\)",r"\(x^2-4\)",r"\(x^2+2x-4\)"],chk=[("(x-2)*(x**2+2*x+4)","x**3-8")],
  s=A(r"x^3-8&=x^3-2^3",
      r"&=(x-2)(x^2+2x+4)&&\text{difference of two cubes}")+
    r"<p>So the quotient is \(x^2+2x+4\) and the remainder is \(0\).</p>"+
    r"<p>\(\boxed{\text{B}}\)</p>"),
 dict(id="d104q10",sec="Mixed",kind="ext",tech="TF",min=16,q=r"\(P(x)=2x^3+ax^2+bx+c\). The remainder when \(P(x)\) is divided by \(x\) is 2, by \(x-1\) is \(-2\), and by \(x+1\) is 0.",
  parts=[r"Find \(a\), \(b\) and \(c\).",r"Find the remainder when \(P(x)\) is divided by \(x^2-1\).",r"Find the remainder when \(P(x)\) is divided by \(2x-1\). What does this tell you?",r"Factorise \(P(x)\) fully."],
  chk=[("[2*v**3-3*v**2-3*v+2 for v in (0,1,-1)]","[2,-2,0]"),("(x**2-1)*(2*x-3)-x-1","2*x**3-3*x**2-3*x+2"),("2*Rational(1,8)-3*Rational(1,4)-3*Rational(1,2)+2","0"),("(x+1)*(2*x-1)*(x-2)","2*x**3-3*x**2-3*x+2")],
  s=r"<p><b>a.</b></p>"+
    A(r"P(0)&=c=2",
      r"P(1)&=2+a+b+2",
      r"&=-2",
      r"a+b&=-6",
      r"P(-1)&=-2+a-b+2",
      r"&=0",
      r"a&=b",
      r"&\boxed{a=-3,\ b=-3,\ c=2}")+
    r"<p><b>b.</b></p>"+
    A(r"2x(x^2-1)&=2x^3-2x",
      r"&\text{left }-3x^2-x+2",
      r"-3(x^2-1)&=-3x^2+3",
      r"&\text{left }-x-1")+
    r"<p>\(\boxed{\text{remainder }-x-1}\)</p>"+
    r"<p>Check: \(-x-1\) is \(-2\) at \(x=1\) and \(0\) at \(x=-1\), matching the given remainders.</p>"+
    r"<p><b>c.</b></p>"+
    A(r"P\left(\tfrac12\right)&=\tfrac14-\tfrac34-\tfrac32+2",
      r"&=\boxed{0}")+
    r"<p>So \(2x-1\) is a factor (and \(x+1\) is too, since \(P(-1)=0\)).</p>"+
    r"<p><b>d.</b></p>"+
    A(r"(x+1)(2x-1)&=2x^2+x-1",
      r"2x^3-3x^2-3x+2&=(2x^2+x-1)(x-2)",
      r"&=\boxed{(x+1)(2x-1)(x-2)}")),
]))

X.append(dict(ch=4, focus=PACK+"Set 2 of 4: the factor theorem, factorising cubics and quartics, and solving polynomial equations.", qs=[
 dict(id="d105q1",sec="4A",kind="drill",tech="TF",q=r"Show that the given linear expression is a factor, then factorise fully.",
  parts=[r"\(x-1\) and \(x^3-6x^2+11x-6\)",r"\(x+3\) and \(2x^3+5x^2-4x-3\)"],
  chk=[("(x-1)*(x-2)*(x-3)","x**3-6*x**2+11*x-6"),("(x+3)*(2*x+1)*(x-1)","2*x**3+5*x**2-4*x-3")],
  s=r"<p><b>a.</b></p>"+
    A(r"P(1)&=1-6+11-6",
      r"&=0",
      r"&x-1\text{ is a factor}",
      r"x^3-6x^2+11x-6&=(x-1)(x^2-5x+6)",
      r"&=\boxed{(x-1)(x-2)(x-3)}")+
    r"<p><b>b.</b></p>"+
    A(r"P(-3)&=-54+45+12-3",
      r"&=0",
      r"&x+3\text{ is a factor}",
      r"2x^3+5x^2-4x-3&=(x+3)(2x^2-x-1)",
      r"&=\boxed{(x+3)(2x+1)(x-1)}")),
 dict(id="d105q2",sec="4A",kind="drill",tech="TF",q=r"Factorise fully.",
  parts=[r"\(x^3+2x^2-5x-6\)",r"\(3x^3-4x^2-5x+2\)",r"\(x^4-5x^2+4\)"],
  chk=[("(x+1)*(x+3)*(x-2)","x**3+2*x**2-5*x-6"),("(x-2)*(3*x-1)*(x+1)","3*x**3-4*x**2-5*x+2"),("(x-1)*(x+1)*(x-2)*(x+2)","x**4-5*x**2+4")],
  s=r"<p>Test factors of the constant term (over factors of the leading coefficient).</p>"+
    r"<p><b>a.</b></p>"+
    A(r"P(-1)&=-1+2+5-6",
      r"&=0",
      r"&=(x+1)(x^2+x-6)",
      r"&=\boxed{(x+1)(x+3)(x-2)}")+
    r"<p><b>b.</b></p>"+
    A(r"P(2)&=24-16-10+2",
      r"&=0",
      r"&=(x-2)(3x^2+2x-1)",
      r"&=\boxed{(x-2)(3x-1)(x+1)}")+
    r"<p><b>c.</b></p>"+
    r"<p>A quadratic in \(x^2\).</p>"+
    A(r"x^4-5x^2+4&=(x^2-1)(x^2-4)",
      r"&=\boxed{(x-1)(x+1)(x-2)(x+2)}")),
 dict(id="d105q3",sec="4A",kind="drill",tech="TF",q=r"Solve for \(x\).",
  parts=[r"\(x^3-3x^2-x+3=0\)",r"\(2x^3-x^2-8x+4=0\)",r"\(x^3-2x^2-2x+4=0\)"],
  chk=[("[v**3-3*v**2-v+3 for v in (3,1,-1)]","[0,0,0]"),("[2*v**3-v**2-8*v+4 for v in (Rational(1,2),2,-2)]","[0,0,0]"),("[expand(v**3-2*v**2-2*v+4) for v in (2,sqrt(2),-sqrt(2))]","[0,0,0]")],
  s=r"<p>Each one factorises by grouping.</p>"+
    r"<p><b>a.</b></p>"+
    A(r" x^2(x-3)-(x-3)&=(x-3)(x-1)(x+1)",
      r"&=0",
      r"&\boxed{x=-1,\ 1,\ 3}")+
    r"<p><b>b.</b></p>"+
    A(r" x^2(2x-1)-4(2x-1)&=(2x-1)(x-2)(x+2)",
      r"&=0",
      r"&\boxed{x=-2,\ \tfrac12,\ 2}")+
    r"<p><b>c.</b></p>"+
    A(r" x^2(x-2)-2(x-2)&=(x-2)(x^2-2)",
      r"&=0",
      r"&\boxed{x=2,\ \pm\sqrt2}")),
 dict(id="d105q4",sec="4A",kind="drill",tech="TF",q=r"Find \(k\).",
  parts=[r"\(x+2\) is a factor of \(x^3+kx^2-x-2\).",r"\(2x-1\) is a factor of \(2x^3+x^2+kx+3\). Then factorise this polynomial."],
  chk=[("(-2)**3+2*4+2-2","0"),("(2*x-1)*(x**2+x-3)","2*x**3+x**2-7*x+3")],
  s=r"<p><b>a.</b></p>"+
    A(r"-8+4k+2-2&=0",
      r"&\boxed{k=2}")+
    r"<p><b>b.</b></p>"+
    A(r" P\left(\tfrac12\right)=\tfrac14+\tfrac14+\tfrac k2+3&=0",
      r"&\boxed{k=-7}",
      r"2x^3+x^2-7x+3&=\boxed{(2x-1)(x^2+x-3)}")+
    r"<p>\(x^2+x-3\) has discriminant 13, which isn't a perfect square, so it doesn't factorise over the rationals. Over the reals it gives \(\left(x-\tfrac{-1+\sqrt{13}}2\right)\left(x-\tfrac{-1-\sqrt{13}}2\right)\).</p>"),
 dict(id="d105q5",sec="4A",kind="drill",tech="TF",q=r"Sums and differences of cubes.",
  parts=[r"Factorise \(27x^3-8\).",r"Factorise \(x^3+64\).",r"Find all real solutions of \(x^3+64=0\), and explain why there are no others."],
  chk=[("(3*x-2)*(9*x**2+6*x+4)","27*x**3-8"),("(x+4)*(x**2-4*x+16)","x**3+64"),("discriminant(x**2-4*x+16,x)","-48")],
  s=r"<p><b>a.</b></p>"+
    A(r"(3x)^3-2^3&=\boxed{(3x-2)(9x^2+6x+4)}")+
    r"<p><b>b.</b></p>"+
    A(r" x^3+4^3&=\boxed{(x+4)(x^2-4x+16)}")+
    r"<p><b>c.</b></p>"+
    A(r"\Delta\text{ of }x^2-4x+16&=16-64",
      r"&=-48<0")+
    r"<p>The quadratic factor has no real roots, so the only real solution is \(\boxed{x=-4}\).</p>"),
 dict(id="d105q6",sec="4A",kind="worded",tech="TF",q=r"\(x^2-x-2\) is a factor of \(P(x)=x^4+ax^3+bx^2+x-6\). Find \(a\) and \(b\), and show that \(P(x)=0\) has exactly two real solutions.",
  chk=[("(x**2-x-2)*(x**2-2*x+3)","x**4-3*x**3+3*x**2+x-6"),("discriminant(x**2-2*x+3,x)","-8")],
  s=r"<p>\(x^2-x-2=(x-2)(x+1)\), so both \(x-2\) and \(x+1\) are factors.</p>"+
    A(r"P(2)&=16+8a+4b+2-6",
      r"&=0",
      r"2a+b&=-3",
      r"P(-1)&=1-a+b-1-6",
      r"&=0",
      r"b-a&=6",
      r"3a&=-9",
      r"&\boxed{a=-3,\ b=3}",
      r"x^4-3x^3+3x^2+x-6&=(x^2-x-2)(x^2-2x+3)",
      r"\Delta\text{ of }x^2-2x+3&=4-12",
      r"&=-8<0")+
    r"<p>The second factor has no real roots, so the only real solutions are \(\boxed{x=-1\text{ and }x=2}\).</p>"),
 dict(id="d105q7",sec="4A",kind="worded",tech="TF",q=r"A closed box has length \(x+5\) cm, width \(x+2\) cm and height \(x\) cm. Its volume is 120 cm\(^3\). Find \(x\), and show it is the only possible value.",
  chk=[("expand(x*(x+2)*(x+5))-120","x**3+7*x**2+10*x-120"),("(x-3)*(x**2+10*x+40)","x**3+7*x**2+10*x-120"),("discriminant(x**2+10*x+40,x)","-60")],
  s=A(r"x(x+2)(x+5)&=120",
      r"x^3+7x^2+10x-120&=0",
      r"P(3)&=27+63+30-120",
      r"&=0",
      r"(x-3)(x^2+10x+40)&=0",
      r"\Delta&=100-160",
      r"&=-60<0")+
    r"<p>The quadratic factor has no real roots, so \(\boxed{x=3}\) is the only solution: a box 8 cm by 5 cm by 3 cm.</p>"),
 dict(id="d105q8",sec="Mixed",kind="mc",tech="TF",q=r"\(x-a\) is a factor of \(x^3-ax^2+2x-8\). The value of \(a\) is",
  opts=[r"\(-4\)",r"\(-2\)",r"\(2\)",r"\(4\)",r"\(8\)"],chk=[("4**3-4*4**2+2*4-8","0")],
  s=A(r"P(a)&=0&&\text{factor theorem}",
      r"a^3-a(a)^2+2a-8&=0",
      r"2a-8&=0",
      r"a&=4")+
    r"<p>\(\boxed{\text{D}}\)</p>"),
 dict(id="d105q9",sec="Mixed",kind="mc",tech="TF",q=r"The solutions of \(x^3-x^2-4x+4=0\) are",
  opts=[r"\(1,\ 4\)",r"\(-1,\ -2,\ 2\)",r"\(1,\ -2,\ 2\)",r"\(1,\ -4\)",r"\(-1,\ 1,\ 4\)"],chk=[("solve(m**3-m**2-4*m+4,m)","[-2,1,2]")],
  s=A(r"x^2(x-1)-4(x-1)&=0&&\text{group in pairs}",
      r"(x-1)(x^2-4)&=0",
      r"(x-1)(x-2)(x+2)&=0",
      r"x&=1,\ 2,\ -2")+
    r"<p>\(\boxed{\text{C}}\)</p>"),
 dict(id="d105q10",sec="Mixed",kind="ext",tech="TF",min=18,q=r"Let \(P(x)=x^3-3x^2-6x+8\).",
  parts=[r"Show that \(x+2\) is a factor of \(P(x)\).",r"Factorise \(P(x)\) fully.",r"Solve \(P(x)=0\), and hence solve \(P(x-1)=0\).",r"Hence solve \(8^{y}-3\times4^{y}-6\times2^{y}+8=0\) for \(y\)."],
  chk=[("(-2)**3-3*4+12+8","0"),("(x+2)*(x-1)*(x-4)","x**3-3*x**2-6*x+8"),("[8**v-3*4**v-6*2**v+8 for v in (0,2)]","[0,0]")],
  s=r"<p><b>a.</b></p>"+
    A(r"P(-2)&=(-2)^3-3(-2)^2-6(-2)+8",
      r"&=-8-12+12+8",
      r"&=0")+
    r"<p>So \(x+2\) is a factor of \(P(x)\) (factor theorem), as required.</p>"+
    r"<p><b>b.</b></p>"+
    A(r"P(x)&=(x+2)(x^2-5x+4)&&\text{divide by $x+2$}",
      r"&=\boxed{(x+2)(x-1)(x-4)}")+
    r"<p><b>c.</b></p>"+
    A(r"P(x)&=0",
      r"(x+2)(x-1)(x-4)&=0",
      r"&\boxed{x=-2,\ 1,\ 4}")+
    r"<p>\(P(x-1)=0\) when \(x-1\) is one of these solutions.</p>"+
    A(r"x-1&=-2,\ 1,\ 4")+
    r"<p>So \(\boxed{x=-1,\ 2,\ 5}\).</p>"+
    r"<p><b>d.</b></p>"+
    r"<p>Let \(u=2^{y}\). Then \(4^{y}=u^2\) and \(8^{y}=u^3\).</p>"+
    A(r"u^3-3u^2-6u+8&=0",
      r"P(u)&=0",
      r"u&=-2,\ 1\text{ or }4&&\text{part c}")+
    r"<p>\(2^{y}\gt0\), so reject \(u=-2\).</p>"+
    A(r"2^{y}&=1",
      r"y&=0")+
    r"<p>or</p>"+
    A(r"2^{y}&=4",
      r"y&=2")+
    r"<p>\(\boxed{y=0\text{ or }y=2}\)</p>"),
]))

X.append(dict(ch=4, focus=PACK+"Set 3 of 4: partial fractions (4D) with distinct linear factors, including factorising the denominator first, improper fractions and a telescoping sum.", qs=[
 dict(id="d106q1",sec="4D",kind="drill",tech="TF",q=r"Express as partial fractions.",
  parts=[r"\(\dfrac{5x+1}{(x+1)(x-1)}\)",r"\(\dfrac{x+7}{x^2-x-2}\)",r"\(\dfrac{8x+1}{(2x-1)(x+2)}\)"],
  chk=[("2/(x+1)+3/(x-1)","(5*x+1)/((x+1)*(x-1))"),("3/(x-2)-2/(x+1)","(x+7)/(x**2-x-2)"),("2/(2*x-1)+3/(x+2)","(8*x+1)/((2*x-1)*(x+2))")],
  s=r"<p><b>a.</b></p>"+
    A(r"5x+1&=A(x-1)+B(x+1)",
      r"x=1:\ 6&=2B",
      r"B&=3",
      r"x=-1:\ -4&=-2A",
      r"A&=2",
      r"&\boxed{\frac{2}{x+1}+\frac{3}{x-1}}")+
    r"<p><b>b.</b></p>"+
    r"<p>\(x^2-x-2=(x-2)(x+1)\).</p>"+
    A(r"x+7&=A(x+1)+B(x-2)",
      r"x=2:\ 9&=3A",
      r"A&=3",
      r"x=-1:\ 6&=-3B",
      r"B&=-2",
      r"&\boxed{\frac{3}{x-2}-\frac{2}{x+1}}")+
    r"<p><b>c.</b></p>"+
    A(r"8x+1&=A(x+2)+B(2x-1)",
      r"x=\tfrac12:\ 5&=\tfrac52A",
      r"A&=2",
      r"x=-2:\ -15&=-5B",
      r"B&=3",
      r"&\boxed{\frac{2}{2x-1}+\frac{3}{x+2}}")),
 dict(id="d106q2",sec="4D",kind="drill",tech="TF",q=r"Three linear factors. Express as partial fractions.",
  parts=[r"\(\dfrac{2x^2+8x-6}{x(x-1)(x+3)}\)",r"\(\dfrac{2x^2+x+5}{(x-2)(x+1)(x+3)}\)"],
  chk=[("2/x+1/(x-1)-1/(x+3)","(2*x**2+8*x-6)/(x*(x-1)*(x+3))"),("1/(x-2)-1/(x+1)+2/(x+3)","(2*x**2+x+5)/((x-2)*(x+1)*(x+3))")],
  s=r"<p><b>a.</b></p>"+
    A(r"2x^2+8x-6&=A(x-1)(x+3)+Bx(x+3)+Cx(x-1)",
      r"x=0:\ -6&=-3A",
      r"A&=2",
      r"x=1:\ 4&=4B",
      r"B&=1",
      r"x=-3:\ -12&=12C",
      r"C&=-1",
      r"&\boxed{\frac2x+\frac{1}{x-1}-\frac{1}{x+3}}")+
    r"<p><b>b.</b></p>"+
    A(r"2x^2+x+5&=A(x+1)(x+3)+B(x-2)(x+3)+C(x-2)(x+1)",
      r"x=2:\ 15&=15A",
      r"A&=1",
      r"x=-1:\ 6&=-6B",
      r"B&=-1",
      r"x=-3:\ 20&=10C",
      r"C&=2",
      r"&\boxed{\frac{1}{x-2}-\frac{1}{x+1}+\frac{2}{x+3}}")),
 dict(id="d106q3",sec="4D",kind="drill",tech="TF",q=r"Factorise the denominator first, then express as partial fractions.",
  parts=[r"\(\dfrac{3x+3}{x^2+3x}\)",r"\(\dfrac{4}{x^2-4}\)",r"\(\dfrac{x+4}{2x^2+x-1}\)"],
  chk=[("1/x+2/(x+3)","(3*x+3)/(x**2+3*x)"),("1/(x-2)-1/(x+2)","4/(x**2-4)"),("3/(2*x-1)-1/(x+1)","(x+4)/(2*x**2+x-1)")],
  s=r"<p><b>a.</b></p>"+
    A(r"\frac{3x+3}{x^2+3x}&=\frac{3x+3}{x(x+3)}",
      r"&=\frac Ax+\frac B{x+3}",
      r"3x+3&=A(x+3)+Bx&&\text{multiply by $x(x+3)$}",
      r"x=0:\ 3&=3A",
      r"A&=1",
      r"x=-3:\ -6&=-3B",
      r"B&=2",
      r"&\boxed{\frac1x+\frac{2}{x+3}}")+
    r"<p><b>b.</b></p>"+
    A(r"\frac4{x^2-4}&=\frac4{(x-2)(x+2)}",
      r"&=\frac A{x-2}+\frac B{x+2}",
      r"4&=A(x+2)+B(x-2)&&\text{multiply by $(x-2)(x+2)$}",
      r"x=2:\ 4&=4A",
      r"A&=1",
      r"x=-2:\ 4&=-4B",
      r"B&=-1",
      r"&\boxed{\frac{1}{x-2}-\frac{1}{x+2}}")+
    r"<p><b>c.</b></p>"+
    A(r"\frac{x+4}{2x^2+x-1}&=\frac{x+4}{(2x-1)(x+1)}",
      r"&=\frac A{2x-1}+\frac B{x+1}",
      r"x+4&=A(x+1)+B(2x-1)&&\text{multiply by $(2x-1)(x+1)$}",
      r"x=\tfrac12:\ \tfrac92&=\tfrac32A",
      r"A&=3",
      r"x=-1:\ 3&=-3B",
      r"B&=-1",
      r"&\boxed{\frac{3}{2x-1}-\frac{1}{x+1}}")),
 dict(id="d106q4",sec="4D",kind="drill",tech="TF",q=r"Improper fractions: divide first, then split the proper part.",
  parts=[r"\(\dfrac{x^2+2}{(x-1)(x+2)}\)",r"\(\dfrac{x^3+x^2-4x+1}{x^2-x}\)"],
  chk=[("1+1/(x-1)-2/(x+2)","(x**2+2)/((x-1)*(x+2))"),("x+2-1/x-1/(x-1)","(x**3+x**2-4*x+1)/(x**2-x)")],
  s=r"<p><b>a.</b></p>"+
    r"<p>The degrees are equal, so divide first. \((x-1)(x+2)=x^2+x-2\).</p>"+
    A(r"x^2+2&=(x^2+x-2)+(-x+4)",
      r"\frac{x^2+2}{(x-1)(x+2)}&=1+\frac{-x+4}{(x-1)(x+2)}")+
    r"<p>Split the proper part.</p>"+
    A(r"-x+4&=A(x+2)+B(x-1)",
      r"x=1:\ 3&=3A",
      r"A&=1",
      r"x=-2:\ 6&=-3B",
      r"B&=-2",
      r"&\boxed{1+\frac{1}{x-1}-\frac{2}{x+2}}")+
    r"<p><b>b.</b></p>"+
    A(r"x^3+x^2-4x+1&=(x^2-x)(x+2)+(-2x+1)&&\text{divide}",
      r"\frac{x^3+x^2-4x+1}{x^2-x}&=x+2+\frac{-2x+1}{x(x-1)}")+
    r"<p>Split the proper part.</p>"+
    A(r"-2x+1&=A(x-1)+Bx",
      r"x=0:\ 1&=-A",
      r"A&=-1",
      r"x=1:\ -1&=B",
      r"B&=-1",
      r"&\boxed{x+2-\frac1x-\frac{1}{x-1}}")),
 dict(id="d106q5",sec="4D",kind="drill",tech="TF",q=r"Find \(A\) and \(B\) by equating coefficients instead of substituting values.",
  parts=[r"\(\dfrac{3x-1}{x^2-1}=\dfrac{A}{x-1}+\dfrac{B}{x+1}\)",r"\(\dfrac{5x+4}{x(x+2)}=\dfrac{A}{x}+\dfrac{B}{x+2}\)"],
  chk=[("1/(x-1)+2/(x+1)","(3*x-1)/(x**2-1)"),("2/x+3/(x+2)","(5*x+4)/(x*(x+2))")],
  s=r"<p><b>a.</b></p>"+
    A(r"3x-1&=A(x+1)+B(x-1)",
      r"&=(A+B)x+(A-B)",
      r"A+B&=3",
      r"A-B&=-1",
      r"&\boxed{A=1,\ B=2}")+
    r"<p><b>b.</b></p>"+
    A(r"5x+4&=A(x+2)+Bx",
      r"&=(A+B)x+2A",
      r"2A&=4",
      r"A&=2",
      r"A+B&=5",
      r"B&=3",
      r"&\boxed{A=2,\ B=3}")),
 dict(id="d106q6",sec="4D",kind="worded",tech="TF",q=r"Given that \(\dfrac{ax+b}{(x-2)(x+3)}\equiv\dfrac{4}{x-2}-\dfrac{1}{x+3}\), find \(a\) and \(b\).",
  chk=[("4*(x+3)-(x-2)","3*x+14")],
  s=r"<p>Combine the right side into one fraction.</p>"+
    A(r"\frac{4}{x-2}-\frac{1}{x+3}&=\frac{4(x+3)-(x-2)}{(x-2)(x+3)}",
      r"&=\frac{4x+12-x+2}{(x-2)(x+3)}",
      r"&=\frac{3x+14}{(x-2)(x+3)}")+
    r"<p>Equate coefficients in \(ax+b=3x+14\).</p>"+
    A(r"&\boxed{a=3,\ b=14}")),
 dict(id="d106q7",sec="4D",kind="worded",tech="TF",q=r"Show that \(\dfrac{1}{k(k+1)}=\dfrac1k-\dfrac{1}{k+1}\). Hence find \(\dfrac{1}{1\times2}+\dfrac{1}{2\times3}+\dots+\dfrac{1}{n(n+1)}\) in terms of \(n\), and evaluate the sum of the first 20 terms.",
  chk=[("1/k-1/(k+1)","1/(k*(k+1))"),("sum(Rational(1,j*(j+1)) for j in range(1,21))","Rational(20,21)")],
  s=A(r"\frac1k-\frac1{k+1}&=\frac{(k+1)-k}{k(k+1)}",
      r"&=\frac{1}{k(k+1)}")+
    r"<p>Write each term as a difference. Every fraction except the first and last cancels:</p>"+
    A(r"\left(1-\tfrac12\right)+\left(\tfrac12-\tfrac13\right)+\dots+\left(\tfrac1n-\tfrac1{n+1}\right)&=1-\frac{1}{n+1}",
      r"&=\boxed{\frac{n}{n+1}}",
      r"n=20:\ &\boxed{\tfrac{20}{21}}")),
 dict(id="d106q8",sec="Mixed",kind="mc",tech="TF",q=r"\(\dfrac{x+5}{(x+1)(x+3)}\) is equal to",
  opts=[r"\(\dfrac{1}{x+1}+\dfrac{1}{x+3}\)",r"\(\dfrac{2}{x+1}+\dfrac{1}{x+3}\)",r"\(\dfrac{2}{x+1}-\dfrac{1}{x+3}\)",r"\(\dfrac{1}{x+1}-\dfrac{2}{x+3}\)",r"\(\dfrac{3}{x+1}-\dfrac{2}{x+3}\)"],
  chk=[("2/(x+1)-1/(x+3)","(x+5)/((x+1)*(x+3))")],
  s=A(r"x+5&=A(x+3)+B(x+1)",
      r"x=-1:\ A&=2",
      r"x=-3:\ B&=-1")+
    r"<p>\(\boxed{\text{C}}\)</p>"),
 dict(id="d106q9",sec="Mixed",kind="mc",tech="TF",q=r"The correct partial fraction form of \(\dfrac{x^2+1}{(x-1)(x+2)}\) is",
  opts=[r"\(\dfrac{A}{x-1}+\dfrac{B}{x+2}\)",r"\(1+\dfrac{A}{x-1}+\dfrac{B}{x+2}\)",r"\(x+\dfrac{A}{x-1}+\dfrac{B}{x+2}\)",r"\(\dfrac{Ax+B}{x-1}+\dfrac{C}{x+2}\)",r"\(\dfrac{A}{x-1}+\dfrac{Bx+C}{x+2}\)"],
  chk=[("1+Rational(2,3)/(x-1)-Rational(5,3)/(x+2)","(x**2+1)/((x-1)*(x+2))")],
  s=r"<p>The numerator and the denominator both have degree \(2\), so the fraction is improper. Divide first.</p>"+
    A(r"x^2+1&=1(x^2+x-2)+(-x+3)",
      r"\frac{x^2+1}{(x-1)(x+2)}&=1+\frac{-x+3}{(x-1)(x+2)}")+
    r"<p>The proper part splits into \(\dfrac A{x-1}+\dfrac B{x+2}\). (Here \(A=\tfrac23,\ B=-\tfrac53\).)</p>"+
    r"<p>\(\boxed{\text{B}}\)</p>"),
 dict(id="d106q10",sec="Mixed",kind="ext",tech="TF",min=16,q=r"Let \(f(x)=\dfrac{x^2+2}{(x+1)(x-2)}\).",
  parts=[r"Express \(f(x)\) in the form \(1+\dfrac{A}{x-2}+\dfrac{B}{x+1}\).",r"State the equations of the asymptotes of the graph of \(y=f(x)\).",r"Solve \(f(x)=1\).",r"Show that \(f(x)>1\) for all \(x>2\)."],
  chk=[("1+2/(x-2)-1/(x+1)","(x**2+2)/((x+1)*(x-2))"),("(16+2)/((-4+1)*(-4-2))","1"),("2/(x-2)-1/(x+1)","(x+4)/((x-2)*(x+1))")],
  s=r"<p><b>a.</b></p>"+
    r"<p>The degrees are equal, so divide first. \((x+1)(x-2)=x^2-x-2\).</p>"+
    A(r"x^2+2&=(x^2-x-2)+(x+4)",
      r"f(x)&=1+\frac{x+4}{(x+1)(x-2)}")+
    r"<p>Split the proper part.</p>"+
    A(r"x+4&=A(x+1)+B(x-2)",
      r"x=2:\ 6&=3A",
      r"A&=2",
      r"x=-1:\ 3&=-3B",
      r"B&=-1",
      r"f(x)&=\boxed{1+\frac{2}{x-2}-\frac{1}{x+1}}")+
    r"<p><b>b.</b></p>"+
    r"<p>The denominators are zero at \(x=-1\) and \(x=2\), so the vertical asymptotes are \(\boxed{x=-1}\) and \(\boxed{x=2}\).</p>"+
    r"<p>As \(x\to\pm\infty\), both fractions go to \(0\), so the horizontal asymptote is \(\boxed{y=1}\).</p>"+
    r"<p><b>c.</b></p>"+
    A(r"1+\frac2{x-2}-\frac1{x+1}&=1",
      r"\frac{2}{x-2}&=\frac{1}{x+1}",
      r"2(x+1)&=x-2",
      r"2x+2&=x-2",
      r"&\boxed{x=-4}")+
    r"<p><b>d.</b></p>"+
    A(r"f(x)-1&=\frac{2}{x-2}-\frac{1}{x+1}",
      r"&=\frac{2(x+1)-(x-2)}{(x-2)(x+1)}",
      r"&=\frac{x+4}{(x-2)(x+1)}")+
    r"<p>When \(x\gt2\), all of \(x+4\), \(x-2\) and \(x+1\) are positive.</p>"+
    A(r"f(x)-1&\gt0",
      r"f(x)&\gt1")+
    r"<p>as required.</p>"),
]))

X.append(dict(ch=4, focus=PACK+"Set 4 of 4: partial fractions (4D) with repeated linear factors and irreducible quadratic factors, choosing the right form, and a CAS check.", qs=[
 dict(id="d107q1",sec="4D",kind="drill",tech="TF",q=r"Repeated linear factors. Express as partial fractions.",
  parts=[r"\(\dfrac{2x+3}{(x+1)^2}\)",r"\(\dfrac{x-5}{(x-2)^2}\)",r"\(\dfrac{x^2+3}{x(x-1)^2}\)"],
  chk=[("2/(x+1)+1/(x+1)**2","(2*x+3)/(x+1)**2"),("1/(x-2)-3/(x-2)**2","(x-5)/(x-2)**2"),("3/x-2/(x-1)+4/(x-1)**2","(x**2+3)/(x*(x-1)**2)")],
  s=r"<p>A factor \((x-a)^2\) needs both \(\dfrac{B}{x-a}\) and \(\dfrac{C}{(x-a)^2}\).</p>"+
    r"<p><b>a.</b></p>"+
    A(r"2x+3&=A(x+1)+B",
      r"x:\ A&=2",
      r"x=-1:\ B&=1",
      r"&\boxed{\frac{2}{x+1}+\frac{1}{(x+1)^2}}")+
    r"<p><b>b.</b></p>"+
    A(r"x-5&=A(x-2)+B",
      r"x:\ A&=1",
      r"x=2:\ B&=-3",
      r"&\boxed{\frac{1}{x-2}-\frac{3}{(x-2)^2}}")+
    r"<p><b>c.</b></p>"+
    A(r"x^2+3&=A(x-1)^2+Bx(x-1)+Cx",
      r"x=0:\ A&=3",
      r"x=1:\ C&=4",
      r"x^2:\ 1&=A+B",
      r"B&=-2",
      r"&\boxed{\frac3x-\frac{2}{x-1}+\frac{4}{(x-1)^2}}")),
 dict(id="d107q2",sec="4D",kind="drill",tech="TF",q=r"Express as partial fractions.",
  parts=[r"\(\dfrac{3x^2-3x-9}{(x+2)(x-1)^2}\)",r"\(\dfrac{1}{x^2(x+1)}\)"],
  chk=[("1/(x+2)+2/(x-1)-3/(x-1)**2","(3*x**2-3*x-9)/((x+2)*(x-1)**2)"),("-1/x+1/x**2+1/(x+1)","1/(x**2*(x+1))")],
  s=r"<p><b>a.</b></p>"+
    A(r"3x^2-3x-9&=A(x-1)^2+B(x+2)(x-1)+C(x+2)",
      r"x=-2:\ 9&=9A",
      r"A&=1",
      r"x=1:\ -9&=3C",
      r"C&=-3",
      r"x^2:\ 3&=A+B",
      r"B&=2",
      r"&\boxed{\frac{1}{x+2}+\frac{2}{x-1}-\frac{3}{(x-1)^2}}")+
    r"<p><b>b.</b></p>"+
    r"<p>\(x^2\) is the repeated factor \(x\cdot x\).</p>"+
    A(r"1&=Ax(x+1)+B(x+1)+Cx^2",
      r"x=0:\ B&=1",
      r"x=-1:\ C&=1",
      r"x^2:\ 0&=A+C",
      r"A&=-1",
      r"&\boxed{-\frac1x+\frac{1}{x^2}+\frac{1}{x+1}}")),
 dict(id="d107q3",sec="4D",kind="drill",tech="TF",q=r"Irreducible quadratic factors. Express as partial fractions.",
  parts=[r"\(\dfrac{3x^2+x+2}{(x+1)(x^2+1)}\)",r"\(\dfrac{3x^2-5x+5}{(x-2)(x^2+3)}\)"],
  chk=[("2/(x+1)+x/(x**2+1)","(3*x**2+x+2)/((x+1)*(x**2+1))"),("1/(x-2)+(2*x-1)/(x**2+3)","(3*x**2-5*x+5)/((x-2)*(x**2+3))")],
  s=r"<p>Over a quadratic with no real roots, use a linear numerator \(Bx+C\).</p>"+
    r"<p><b>a.</b></p>"+
    A(r"3x^2+x+2&=A(x^2+1)+(Bx+C)(x+1)",
      r"x=-1:\ 4&=2A",
      r"A&=2",
      r"x^2:\ 3&=A+B",
      r"B&=1",
      r"\text{const}:\ 2&=A+C",
      r"C&=0",
      r"&\boxed{\frac{2}{x+1}+\frac{x}{x^2+1}}")+
    r"<p><b>b.</b></p>"+
    A(r"3x^2-5x+5&=A(x^2+3)+(Bx+C)(x-2)",
      r"x=2:\ 7&=7A",
      r"A&=1",
      r"x^2:\ 3&=A+B",
      r"B&=2",
      r"\text{const}:\ 5&=3A-2C",
      r"C&=-1",
      r"&\boxed{\frac{1}{x-2}+\frac{2x-1}{x^2+3}}")),
 dict(id="d107q4",sec="4D",kind="drill",tech="TF",q=r"Check before you split.",
  parts=[r"Which of \(x^2+2x+5\), \(x^2+2x-3\) and \(2x^2+x+1\) can be factorised over \(R\)?",r"Hence write down (without finding the constants) the partial fraction form of \(\dfrac{x+1}{(x-1)(x^2+2x-3)}\)."],
  chk=[("[discriminant(e,x) for e in (x**2+2*x+5,x**2+2*x-3,2*x**2+x+1)]","[-16,16,-7]"),("factor(x**2+2*x-3)","(x-1)*(x+3)")],
  s=r"<p><b>a.</b></p>"+
    r"<p>Use the discriminant.</p>"+
    A(r"x^2+2x+5:\ \Delta&=4-20=-16<0\ \ \text{irreducible}",
      r"x^2+2x-3:\ \Delta&=4+12=16>0\ \ =(x+3)(x-1)",
      r"2x^2+x+1:\ \Delta&=1-8=-7<0\ \ \text{irreducible}")+
    r"<p>Only \(\boxed{x^2+2x-3}\) factorises.</p>"+
    r"<p><b>b.</b></p>"+
    r"<p>The denominator is \((x-1)(x-1)(x+3)=(x-1)^2(x+3)\), a repeated factor, not an irreducible quadratic.</p>"+
    A(r"&\boxed{\frac{A}{x-1}+\frac{B}{(x-1)^2}+\frac{C}{x+3}}")),
 dict(id="d107q5",sec="4D",kind="drill",tech="TF",q=r"Write down the partial fraction form, with unknown constants, of each expression. Don't find the constants.",
  parts=[r"\(\dfrac{x^3+1}{x^2(x^2+4)}\)",r"\(\dfrac{x^4}{(x+1)(x^2+1)}\)"],
  chk=[("Rational(1,4)/x**2+(x-Rational(1,4))/(x**2+4)","(x**3+1)/(x**2*(x**2+4))"),("x-1+Rational(1,2)/(x+1)-(x-1)/(2*(x**2+1))","x**4/((x+1)*(x**2+1))")],
  s=r"<p><b>a.</b></p>"+
    r"<p>Degree 3 over degree 4, so it is proper.</p>"+
    A(r"&\frac{A}{x}+\frac{B}{x^2}+\frac{Cx+D}{x^2+4}")+
    r"<p>For the record, \(A=0\), \(B=\tfrac14\), \(C=1\), \(D=-\tfrac14\). A constant can turn out to be zero, but the form must still allow for it.</p>"+
    r"<p><b>b.</b></p>"+
    r"<p>Degree 4 over degree 3, so it is improper: the division gives a linear quotient first.</p>"+
    A(r"&ax+b+\frac{C}{x+1}+\frac{Dx+E}{x^2+1}")+
    r"<p>(Here the quotient is \(x-1\), \(C=\tfrac12\), \(D=-\tfrac12\) and \(E=\tfrac12\).)</p>"),
 dict(id="d107q6",sec="4D",kind="worded",tech="CAS",q=r"Use CAS to express \(\dfrac{3x^3-2x^2-x-3}{(x-1)^2(x^2+2)}\) as partial fractions. Then check the coefficient of \(\dfrac{1}{(x-1)^2}\) by hand.",
  chk=[("2/(x-1)-1/(x-1)**2+(x+3)/(x**2+2)","(3*x**3-2*x**2-x-3)/((x-1)**2*(x**2+2))"),("(3-2-1-3)/Integer(3)","-1")],
  s=r"<p><b>Mathematica</b></p>"+
    PRE("Apart[(3x^3 - 2x^2 - x - 3)/((x - 1)^2 (x^2 + 2))]")+
    A(r"&\boxed{\frac{2}{x-1}-\frac{1}{(x-1)^2}+\frac{x+3}{x^2+2}}")+
    r"<p>Check the coefficient of \(\dfrac1{(x-1)^2}\) by hand. Call it \(B\), multiply through by \((x-1)^2(x^2+2)\) and put \(x=1\). Every other term becomes \(0\).</p>"+
    A(r"3(1)^3-2(1)^2-1-3&=B(1^2+2)",
      r"-3&=3B",
      r"B&=-1&&\text{matches}")+
    r"<p>On a TI-Nspire use <i>expand</i>; on a ClassPad use <i>partial fraction</i> in the Interactive menu.</p>"),
 dict(id="d107q7",sec="4D",kind="worded",tech="TF",q=r"Express \(\dfrac{x^2+x+6}{(x+2)(x^2+4)}\) as partial fractions, and explain why one of the constants is zero.",
  chk=[("1/(x+2)+1/(x**2+4)","(x**2+x+6)/((x+2)*(x**2+4))")],
  s=A(r"x^2+x+6&=A(x^2+4)+(Bx+C)(x+2)",
      r"x=-2:\ 8&=8A",
      r"A&=1",
      r"x^2:\ 1&=A+B",
      r"B&=0",
      r"\text{const}:\ 6&=4A+2C",
      r"C&=1",
      r"&\boxed{\frac{1}{x+2}+\frac{1}{x^2+4}}")+
    r"<p>\(B=0\) because the \(x^2\) coefficient on the left, 1, is used up entirely by \(A(x^2+4)\) once \(A=1\). Nothing is left for \(Bx\cdot x\).</p>"),
 dict(id="d107q8",sec="Mixed",kind="mc",tech="TF",q=r"The partial fraction form of \(\dfrac{x+1}{x^2(x-1)}\) is",
  opts=[r"\(\dfrac{A}{x}+\dfrac{B}{x-1}\)",r"\(\dfrac{A}{x^2}+\dfrac{B}{x-1}\)",r"\(\dfrac{A}{x}+\dfrac{B}{x^2}+\dfrac{C}{x-1}\)",r"\(\dfrac{A}{x^2+1}+\dfrac{B}{x-1}\)",r"\(\dfrac{A}{x}+\dfrac{B}{x^2}+\dfrac{Cx+D}{x-1}\)"],
  chk=[("-2/x-1/x**2+2/(x-1)","(x+1)/(x**2*(x-1))")],
  s=r"<p>\(x^2\) is a repeated linear factor, so it needs both \(\dfrac Ax\) and \(\dfrac B{x^2}\).</p>"+
    r"<p>\(x-1\) is a linear factor, so it takes \(\dfrac C{x-1}\).</p>"+
    r"<p>(Here \(A=-2,\ B=-1,\ C=2\).)</p>"+
    r"<p>\(\boxed{\text{C}}\)</p>"),
 dict(id="d107q9",sec="Mixed",kind="mc",tech="TF",q=r"\(\dfrac{2x^2+x+3}{(x-1)(x^2+1)}=\dfrac{A}{x-1}+\dfrac{Bx+C}{x^2+1}\). The value of \(A\) is",
  opts=[r"\(1\)",r"\(2\)",r"\(3\)",r"\(4\)",r"\(6\)"],chk=[("3/(x-1)+(-x)/(x**2+1)","(2*x**2+x+3)/((x-1)*(x**2+1))")],
  s=r"<p>Multiply through by \((x-1)(x^2+1)\).</p>"+
    A(r"2x^2+x+3&=A(x^2+1)+(Bx+C)(x-1)")+
    r"<p>Put \(x=1\) so the second term becomes \(0\).</p>"+
    A(r"2+1+3&=A(1+1)",
      r"6&=2A",
      r"A&=3")+
    r"<p>\(\boxed{\text{C}}\)</p>"),
 dict(id="d107q10",sec="Mixed",kind="ext",tech="TF",min=18,q=r"Partial fractions with a sum of cubes.",
  parts=[r"Show that \(x^3+1=(x+1)(x^2-x+1)\) and that \(x^2-x+1\) cannot be factorised over \(R\).",r"Express \(\dfrac{3}{x^3+1}\) as partial fractions.",r"Hence express \(\dfrac{x^4+x+3}{x^3+1}\) as a polynomial plus partial fractions.",r"Check your answer to part c by substituting \(x=1\)."],
  chk=[("(x+1)*(x**2-x+1)","x**3+1"),("discriminant(x**2-x+1,x)","-3"),("1/(x+1)+(2-x)/(x**2-x+1)","3/(x**3+1)"),("x+1/(x+1)+(2-x)/(x**2-x+1)","(x**4+x+3)/(x**3+1)"),("1+Rational(1,2)+1","Rational(5,2)")],
  s=r"<p><b>a.</b></p>"+
    A(r"(x+1)(x^2-x+1)&=x^3-x^2+x+x^2-x+1",
      r"&=x^3+1",
      r"\Delta&=1-4=-3<0\ \ \text{so it is irreducible}")+
    r"<p><b>b.</b></p>"+
    A(r"3&=A(x^2-x+1)+(Bx+C)(x+1)",
      r"x=-1:\ 3&=3A",
      r"A&=1",
      r"x^2:\ 0&=A+B",
      r"B&=-1",
      r"\text{const}:\ 3&=A+C",
      r"C&=2",
      r"&\boxed{\frac{1}{x+1}+\frac{2-x}{x^2-x+1}}")+
    r"<p><b>c.</b></p>"+
    A(r"x^4+x+3&=x(x^3+1)+3",
      r"\frac{x^4+x+3}{x^3+1}&=x+\frac{3}{x^3+1}",
      r"&=\boxed{x+\frac{1}{x+1}+\frac{2-x}{x^2-x+1}}")+
    r"<p><b>d.</b></p>"+
    A(r"\text{LHS}&=\frac{1+1+3}{2}=\frac52",
      r"\text{RHS}&=1+\frac12+\frac{1}{1}=\frac52\ \checkmark")),
]))

# ================= Proof practice (SP15): 15 short proofs over two lessons =================
# Lessons 108-109, Chapter 6. Each has a model proof and a full-marks checklist in its solution.
def CL(*items): return r"<p><b>Full-marks checklist</b></p><ul>"+"".join("<li>"+i+"</li>" for i in items)+"</ul>"
PROOF = "<b>Proof practice.</b> "

X.append(dict(ch=6, focus=PROOF+"Part 1 of 2: eight short proofs, direct (6A), by contrapositive (6B) and by contradiction (6C). Write each proof in full before opening the model proof, then mark yourself against its checklist.", qs=[
 dict(id="d108q1",sec="6A",kind="proof",tech="TF",min=8,q=r"Prove that the product of any two odd integers is odd.",
  chk=[("expand((2*a+1)*(2*b+1))","expand(2*(2*a*b+a+b)+1)")],
  s=r"<p>Let the integers be \(2a+1\) and \(2b+1\), where \(a,b\in\mathbb Z\).</p>"+
    A(r"(2a+1)(2b+1)&=4ab+2a+2b+1",
      r"&=2(2ab+a+b)+1")+
    r"<p>\(2ab+a+b\) is an integer, so the product has the form \(2m+1\) and is odd. \(\blacksquare\)</p>"+
    CL(r"Both odd numbers written with <i>different</i> letters (\(2a+1\), \(2b+1\)), each stated to be an integer",r"Product expanded and written as \(2(\dots)+1\)",r"Says why the bracket is an integer",r"A concluding sentence")),
 dict(id="d108q2",sec="6A",kind="proof",tech="TF",min=8,q=r"Prove that the square of every integer has the form \(3k\) or \(3k+1\) for some integer \(k\).",
  chk=[("expand((3*m)**2)","3*(3*m**2)"),("expand((3*m+1)**2)","expand(3*(3*m**2+2*m)+1)"),("expand((3*m+2)**2)","expand(3*(3*m**2+4*m+1)+1)")],
  s=r"<p>Every integer \(n\) is \(3m\), \(3m+1\) or \(3m+2\) for some integer \(m\). Check each case:</p>"+
    A(r"(3m)^2&=9m^2",
      r"&=3(3m^2)",
      r"(3m+1)^2&=9m^2+6m+1",
      r"&=3(3m^2+2m)+1",
      r"(3m+2)^2&=9m^2+12m+4",
      r"&=3(3m^2+4m+1)+1")+
    r"<p>In every case \(n^2\) is \(3k\) or \(3k+1\) with \(k\) an integer. \(\blacksquare\)</p>"+
    CL(r"States that the three cases cover every integer",r"All three cases worked, not just one",r"Each result written as \(3k\) or \(3k+1\) with \(k\) identified")),
 dict(id="d108q3",sec="6A",kind="proof",tech="TF",min=8,q=r"Prove that \(x^2-4x+5\gt0\) for every real number \(x\).",
  chk=[("expand((x-2)**2+1)","x**2-4*x+5")],
  s=A(r"x^2-4x+5&=(x-2)^2+1",
      r"(x-2)^2&\ge0\quad\text{for all real }x",
      r"(x-2)^2+1&\ge1\gt0")+
    r"<p>So \(x^2-4x+5\gt0\) for every real \(x\). \(\blacksquare\)</p>"+
    CL(r"Completes the square correctly",r"Gives the reason a square is at least 0",r"Ends with the strict inequality asked for")),
 dict(id="d108q4",sec="6B",kind="proof",tech="TF",min=8,q=r"Let \(n\) be an integer. Prove that if \(5n+3\) is even, then \(n\) is odd.",
  chk=[("5*(2*k)+3","2*(5*k+1)+1")],
  s=r"<p>Prove the contrapositive: if \(n\) is even, then \(5n+3\) is odd.</p>"+
    r"<p>Let \(n=2k\), \(k\in\mathbb Z\).</p>"+
    A(r"5n+3&=10k+3",
      r"&=2(5k+1)+1")+
    r"<p>This is odd. The contrapositive is true, so the original statement is true. \(\blacksquare\)</p>"+
    CL(r"Writes the contrapositive correctly (negate <i>and</i> swap)",r"Proves the contrapositive, not the converse",r"Says the original follows because it is equivalent to its contrapositive")),
 dict(id="d108q5",sec="6B",kind="proof",tech="TF",min=8,q=r"Prove that if \(xy\) is irrational, then \(x\) is irrational or \(y\) is irrational.",
  s=r"<p>Contrapositive: if \(x\) and \(y\) are both rational, then \(xy\) is rational.</p>"+
    r"<p>Let \(x=\dfrac ab\) and \(y=\dfrac cd\) with \(a,b,c,d\in\mathbb Z\) and \(b,d\ne0\). Then \(xy=\dfrac{ac}{bd}\), where \(ac,bd\in\mathbb Z\) and \(bd\ne0\), so \(xy\) is rational.</p>"+
    r"<p>The contrapositive holds, so the statement holds. \(\blacksquare\)</p>"+
    CL(r"Negates \"\(x\) or \(y\) irrational\" as \"both rational\" (De Morgan)",r"Writes rationals as integer over non-zero integer",r"Checks the new denominator is non-zero")),
 dict(id="d108q6",sec="6C",kind="proof",tech="TF",min=8,q=r"Prove that there is no smallest positive rational number.",
  s=r"<p>Suppose there is a smallest positive rational number, \(q\).</p>"+
    r"<p>Then \(\dfrac q2\) is rational (a rational divided by 2), and \(0\lt\dfrac q2\lt q\).</p>"+
    r"<p>So \(\dfrac q2\) is a positive rational smaller than \(q\), which contradicts \(q\) being the smallest. Hence there is no smallest positive rational. \(\blacksquare\)</p>"+
    CL(r"Opens by assuming the opposite",r"Builds a specific smaller positive rational and says why it is rational",r"Names the contradiction and concludes")),
 dict(id="d108q7",sec="6C",kind="proof",tech="TF",min=8,q=r"Prove that \(\log_2 3\) is irrational.",
  chk=[("log(3,2)","1.585")],
  s=r"<p>\(\log_23\gt0\) since \(3\gt1\). Suppose \(\log_23=\dfrac pq\) with \(p,q\) positive integers.</p>"+
    A(r"2^{p/q}&=3",
      r"2^p&=3^q")+
    r"<p>\(2^p\) is even (as \(p\ge1\)) and \(3^q\) is odd, so they can't be equal. This contradiction shows \(\log_23\) is irrational. \(\blacksquare\)</p>"+
    CL(r"Justifies taking \(p,q\) positive",r"Converts the log statement to \(2^p=3^q\)",r"Uses parity (even \(\ne\) odd) for the contradiction")),
 dict(id="d108q8",sec="6C",kind="proof",tech="TF",min=8,q=r"Prove that there are no integers \(x\) and \(y\) with \(x^2-y^2=10\).",
  chk=[("expand((x-y)*(x+y))","x**2-y**2"),("(x+y)-(x-y)","2*y")],
  s=r"<p>Suppose integers \(x,y\) satisfy \((x-y)(x+y)=10\).</p>"+
    r"<p>\((x+y)-(x-y)=2y\) is even, so \(x-y\) and \(x+y\) are both even or both odd.</p>"+
    r"<ul><li>Both odd: their product is odd, but 10 is even.</li><li>Both even: their product is a multiple of 4, but 10 isn't.</li></ul>"+
    r"<p>Either way there is a contradiction, so no such integers exist. \(\blacksquare\)</p>"+
    CL(r"Factorises as a difference of squares",r"Shows the two factors have the same parity",r"Rules out both cases")),
]))

X.append(dict(ch=6, focus=PROOF+"Part 2 of 2: seven proofs, six by induction (6F) and one if-and-only-if (6D). For induction, the checklist is the same every time: base case, assumption, step that uses it, conclusion.", qs=[
 dict(id="d109q1",sec="6F",kind="proof",tech="TF",q=r"Prove by induction that \(1+3+5+\dots+(2n-1)=n^2\) for all \(n\in\mathbb N\).",
  chk=[("k**2+(2*(k+1)-1)","(k+1)**2")],
  s=r"<p>Let \(P(n)\) be the statement \(1+3+5+\dots+(2n-1)=n^2\).</p>"+
    r"<p><b>Base case:</b> \(n=1\).</p>"+
    A(r"\text{LHS}&=1",
      r"\text{RHS}&=1^2",
      r"&=1")+
    r"<p>So \(P(1)\) is true.</p>"+
    r"<p><b>Assume</b> \(P(k)\) is true for some \(k\in\mathbb N\).</p>"+
    A(r"1+3+\dots+(2k-1)&=k^2")+
    r"<p><b>Show</b> \(P(k+1)\) is true.</p>"+
    A(r"1+3+\dots+(2k-1)+(2k+1)&=k^2+(2k+1)&&\text{by the assumption}",
      r"&=(k+1)^2")+
    r"<p>So if \(P(k)\) is true, then \(P(k+1)\) is true. \(P(1)\) is true, so by induction \(P(n)\) is true for all \(n\in\mathbb N\). \(\blacksquare\)</p>"+
    CL(r"Base case checked with both sides shown",r"Assumption stated for a general \(k\)",r"Step marks where the assumption is used",r"Conclusion mentions induction and all \(n\in\mathbb N\)")),
 dict(id="d109q2",sec="6F",kind="proof",tech="TF",q=r"Prove by induction that \(1^3+2^3+\dots+n^3=\left(\dfrac{n(n+1)}{2}\right)^2\) for all \(n\in\mathbb N\).",
  chk=[("(k*(k+1)/2)**2+(k+1)**3","((k+1)*(k+2)/2)**2")],
  s=r"<p><b>Base:</b> \(n=1\): LHS \(=1\), RHS \(=1^2=1\).</p>"+
    r"<p><b>Assume</b> \(1^3+\dots+k^3=\dfrac{k^2(k+1)^2}{4}\).</p>"+
    A(r"1^3+\dots+k^3+(k+1)^3&=\frac{k^2(k+1)^2}{4}+(k+1)^3",
      r"&=\frac{(k+1)^2\left(k^2+4k+4\right)}{4}",
      r"&=\left(\frac{(k+1)(k+2)}{2}\right)^2")+
    r"<p>This is the statement for \(n=k+1\). By induction it holds for all \(n\in\mathbb N\). \(\blacksquare\)</p>"+
    CL(r"Base case",r"Assumption",r"Factorises out \((k+1)^2\) rather than expanding everything",r"Shows the result matches the target form",r"Conclusion")),
 dict(id="d109q3",sec="6F",kind="proof",tech="TF",q=r"Prove by induction that \(7^n-1\) is divisible by 6 for all \(n\in\mathbb N\).",
  chk=[("expand(7*(7**k-1)+6)","7**(k+1)-1")],
  s=r"<p><b>Base:</b> \(7^1-1=6\), divisible by 6.</p>"+
    r"<p><b>Assume</b> \(7^k-1=6m\) for some integer \(m\).</p>"+
    A(r"7^{k+1}-1&=7\cdot7^k-1",
      r"&=7(7^k-1)+6",
      r"&=7(6m)+6",
      r"&=6(7m+1)")+
    r"<p>\(7m+1\) is an integer, so \(6\mid7^{k+1}-1\). By induction the result holds for all \(n\in\mathbb N\). \(\blacksquare\)</p>"+
    CL(r"Writes divisibility as \(=6m\) with \(m\) an integer",r"Rewrites \(7^{k+1}-1\) so \(7^k-1\) appears",r"Ends with \(6\times\)(integer)")),
 dict(id="d109q4",sec="6F",kind="proof",tech="TF",q=r"Prove by induction that \(3^{2n}-1\) is divisible by 8 for all \(n\in\mathbb N\).",
  chk=[("expand(9*(9**k-1)+8)","9**(k+1)-1")],
  s=r"<p><b>Base:</b> \(3^2-1=8\).</p>"+
    r"<p><b>Assume</b> \(3^{2k}-1=8m\), \(m\in\mathbb Z\).</p>"+
    A(r"3^{2(k+1)}-1&=9\cdot3^{2k}-1",
      r"&=9\left(3^{2k}-1\right)+8",
      r"&=72m+8",
      r"&=8(9m+1)")+
    r"<p>So the statement holds for \(k+1\), and by induction for all \(n\in\mathbb N\). \(\blacksquare\)</p>"+
    CL(r"Base case",r"Assumption with an integer \(m\)",r"Uses \(3^{2(k+1)}=9\cdot3^{2k}\)",r"Factor of 8 shown explicitly")),
 dict(id="d109q5",sec="6F",kind="proof",tech="TF",q=r"Prove by induction that \(2^n\gt n^2\) for all integers \(n\ge5\).",
  chk=[("2**5-5**2","7"),("expand(k**2-2*k-1)","(k-1)**2-2")],
  s=r"<p><b>Base:</b> \(n=5\): \(2^5=32\gt25=5^2\).</p>"+
    r"<p><b>Assume</b> \(2^k\gt k^2\) for some integer \(k\ge5\).</p>"+
    A(r"2^{k+1}&=2\cdot2^k\gt2k^2&&\text{by the assumption}",
      r"2k^2-(k+1)^2&=k^2-2k-1&&\text{as }k\ge5",
      r"&=(k-1)^2-2\ge14\gt0",
      r"\text{so }2^{k+1}&\gt2k^2\gt(k+1)^2")+
    r"<p>By induction \(2^n\gt n^2\) for every integer \(n\ge5\). \(\blacksquare\)</p>"+
    CL(r"Base case at \(n=5\), not \(n=1\)",r"Assumption keeps \(k\ge5\)",r"Proves the extra inequality \(2k^2\gt(k+1)^2\) and uses \(k\ge5\) there",r"Conclusion states the range \(n\ge5\)")),
 dict(id="d109q6",sec="6F",kind="proof",tech="TF",q=r"Prove by induction that \(\dfrac{1}{1\times2}+\dfrac{1}{2\times3}+\dots+\dfrac{1}{n(n+1)}=\dfrac{n}{n+1}\) for all \(n\in\mathbb N\).",
  chk=[("k/(k+1)+1/((k+1)*(k+2))","(k+1)/(k+2)")],
  s=r"<p><b>Base:</b> \(n=1\): LHS \(=\tfrac12\), RHS \(=\tfrac12\).</p>"+
    r"<p><b>Assume</b> the sum to \(k\) terms is \(\dfrac{k}{k+1}\).</p>"+
    A(r"\frac{k}{k+1}+\frac{1}{(k+1)(k+2)}&=\frac{k(k+2)+1}{(k+1)(k+2)}",
      r"&=\frac{(k+1)^2}{(k+1)(k+2)}",
      r"&=\frac{k+1}{k+2}")+
    r"<p>This is the formula for \(n=k+1\). By induction it holds for all \(n\in\mathbb N\). \(\blacksquare\)</p>"+
    CL(r"Base case",r"Assumption",r"Adds the correct \((k+1)\)th term, \(\frac{1}{(k+1)(k+2)}\)",r"Simplifies to the target",r"Conclusion")),
 dict(id="d109q7",sec="6D",kind="proof",tech="TF",q=r"Let \(n\) be an integer. Prove that \(3\mid n\) if and only if \(3\mid n^2\).",
  chk=[("expand((3*m+1)**2)","expand(3*(3*m**2+2*m)+1)"),("expand((3*m+2)**2)","expand(3*(3*m**2+4*m+1)+1)")],
  s=r"<p><b>First direction:</b> if \(3\mid n\), then \(3\mid n^2\). Let \(n=3m\) for some integer \(m\).</p>"+
    A(r"n^2&=9m^2",
      r"&=3(3m^2)&&\text{a multiple of $3$}")+
    r"<p><b>Second direction:</b> if \(3\mid n^2\), then \(3\mid n\). Prove the contrapositive: if \(3\nmid n\), then \(3\nmid n^2\).</p>"+
    r"<p>If \(3\nmid n\), then \(n=3m+1\) or \(n=3m+2\) for some integer \(m\).</p>"+
    r"<p>Case 1: \(n=3m+1\).</p>"+
    A(r"n^2&=9m^2+6m+1",
      r"&=3(3m^2+2m)+1")+
    r"<p>Case 2: \(n=3m+2\).</p>"+
    A(r"n^2&=9m^2+12m+4",
      r"&=3(3m^2+4m+1)+1")+
    r"<p>In both cases \(n^2\) leaves remainder \(1\) when divided by \(3\), so \(3\nmid n^2\).</p>"+
    r"<p>Both directions are true, so \(3\mid n\) if and only if \(3\mid n^2\). \(\blacksquare\)</p>"+
    CL(r"Proves <i>both</i> directions, labelled",r"Uses the contrapositive (or another valid method) for the harder direction",r"Covers both non-multiple cases")),
]))
