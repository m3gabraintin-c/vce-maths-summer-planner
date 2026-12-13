# Extra practice lessons, added after the original 63 days (lesson 64 onward, in list order).
# Each is a mixed exam-style set for one chapter. Append new lessons at the END of X so lesson numbers
# never shift, and give every new question a never-used id (d{lesson}q{n} at the time it was written).
#
# chk: answer checks run by build.py with SymPy. Each item is (expression, expected), both Python/SymPy
# source; x, y, a, b, c, h, k, n, r, t, u, v are positive symbols. Equal if the difference simplifies to 0;
# if `expected` is a decimal, equal when it matches to the number of decimal places shown.
from week1 import A
from week3 import TT, V, imp, KM

X = []

# ---------------- Chapter 1: Reviewing algebra ----------------
X.append(dict(ch=1, focus="Extra exam-style practice on all of Chapter 1: index laws, standard form, linear and simultaneous equations, transposition, algebraic fractions and literal equations.", qs=[
 dict(id="d64q1",sec="1A",kind="drill",tech="TF",q=r"Simplify, giving answers with positive indices where needed.",
  parts=[r"\(\dfrac{(8x^6y^{-3})^{\frac23}}{4x^2y^{-4}}\)",r"\(\dfrac{3^{n+1}-3^{n-1}}{8\times3^{n-1}}\)",r"Solve \(4^{x}=8^{x-1}\)."],
  chk=[("(8*x**6*y**-3)**Rational(2,3)/(4*x**2*y**-4)","x**2*y**2"),("(3**(n+1)-3**(n-1))/(8*3**(n-1))","1"),("4**3-8**2","0")],
  s=r"<p>a</p>"+A(r"(8x^6y^{-3})^{\frac23}&=8^{\frac23}x^{4}y^{-2}=4x^4y^{-2}",r"\frac{4x^4y^{-2}}{4x^2y^{-4}}&=x^{2}y^{2}=\boxed{x^2y^2}")+
   r"<p>b</p>"+A(r"3^{n+1}-3^{n-1}&=3^{n-1}(3^2-1)=8\times3^{n-1}",r"\frac{8\times3^{n-1}}{8\times3^{n-1}}&=\boxed{1}")+
   r"<p>c</p>"+A(r"2^{2x}&=2^{3(x-1)}&&\text{same base}",r"2x&=3x-3",r"x&=\boxed{3}")),
 dict(id="d64q2",sec="1B",kind="drill",tech="TF",q=r"Standard form and significant figures.",
  parts=[r"Evaluate \((3.2\times10^{-4})(5\times10^{7})\) in standard form.",r"Write \(0.000\,302\,6\) in standard form, correct to two significant figures.",r"Evaluate \(\dfrac{6.3\times10^{5}}{9\times10^{-3}}\) in standard form."],
  chk=[("Rational(32,10)*10**-4*5*10**7","16000"),("Rational(63,10)*10**5/(9*10**-3)","70000000")],
  s=r"<p>a</p>"+A(r"3.2\times5&=16,\quad 10^{-4}\times10^{7}=10^{3}",r"16\times10^{3}&=\boxed{1.6\times10^{4}}")+
   r"<p>b</p>"+A(r"0.000\,302\,6&=3.026\times10^{-4}",r"&\approx\boxed{3.0\times10^{-4}}&&\text{the zero is significant}")+
   r"<p>c</p>"+A(r"\frac{6.3}{9}&=0.7,\quad\frac{10^{5}}{10^{-3}}=10^{8}",r"0.7\times10^{8}&=\boxed{7\times10^{7}}")),
 dict(id="d64q3",sec="1C",kind="drill",tech="TF",q=r"Solve.",
  parts=[r"\(\dfrac{2x-1}{3}-\dfrac{x+2}{4}=1\)",r"\(3x+2y=7\) and \(5x-3y=37\)"],
  chk=[("(2*Rational(22,5)-1)/3-(Rational(22,5)+2)/4","1"),("3*5+2*(-4)","7"),("5*5-3*(-4)","37")],
  s=r"<p>a</p>"+A(r"4(2x-1)-3(x+2)&=12&&\times12",r"8x-4-3x-6&=12",r"5x&=22",r"x&=\boxed{\tfrac{22}{5}}")+
   r"<p>b</p>"+A(r"9x+6y&=21&&\times3",r"10x-6y&=74&&\times2",r"19x&=95\Rightarrow x=5",r"15+2y&=7\Rightarrow y=-4",r"&\boxed{x=5,\ y=-4}")),
 dict(id="d64q4",sec="1D",kind="worded",tech="TF",q=r"A plumber charges a fixed call-out fee plus an hourly rate. A 3-hour job costs $255 and a 5-hour job costs $385.",
  parts=[r"Find the hourly rate and the call-out fee.",r"Find the cost of a job lasting 6 hours 30 minutes.",r"A customer has $600. What is the longest job, in whole hours, they can afford?"],
  chk=[("60+65*Rational(13,2)","Rational(965,2)"),("floor((600-60)/65)","8")],
  s=A(r"\text{Let }C&=F+rh",r"F+3r&=255,\quad F+5r=385",r"2r&=130\Rightarrow r=65,\ F=255-195=60")+r"<p>a \(\boxed{\$65\text{ per hour, }\$60\text{ call-out}}\)</p>"+
   r"<p>b</p>"+A(r"C&=60+65\times6.5=60+422.5=\boxed{\$482.50}")+
   r"<p>c</p>"+A(r"60+65h&\le600",r"h&\le\frac{540}{65}\approx8.3",r"&\boxed{8\text{ hours}}")),
 dict(id="d64q5",sec="1E",kind="worded",tech="TF",q=r"A chemist has 40 L of a 15% salt solution. How many litres of a 40% salt solution must be added to make a 25% solution?",
  chk=[("Rational(15,100)*40+Rational(40,100)*Rational(80,3)","Rational(25,100)*(40+Rational(80,3))")],
  s=A(r"\text{salt: }0.15(40)+0.40v&=0.25(40+v)",r"6+0.4v&=10+0.25v",r"0.15v&=4",r"v&=\frac{80}{3}\approx\boxed{26.7\text{ L}}")),
 dict(id="d64q6",sec="1G",kind="drill",tech="TF",q=r"Transposition.",
  parts=[r"Make \(r\) the subject of \(V=\tfrac13\pi r^2h\), where \(r>0\).",r"Make \(x\) the subject of \(y=\dfrac{2x+3}{x-1}\).",r"Make \(a\) the subject of \(\dfrac1a+\dfrac1b=\dfrac1c\)."],
  chk=[("sqrt(3*(pi*x**2*y/3)/(pi*y))","x"),("(((2*x+3)/(x-1))+3)/(((2*x+3)/(x-1))-2)","x"),("1/((b*c)/(b-c))+1/b","1/c")],
  s=r"<p>a</p>"+A(r"r^2&=\frac{3V}{\pi h}",r"r&=\boxed{\sqrt{\frac{3V}{\pi h}}}")+
   r"<p>b</p>"+A(r"y(x-1)&=2x+3",r"xy-2x&=y+3",r"x(y-2)&=y+3",r"x&=\boxed{\frac{y+3}{y-2}}")+
   r"<p>c</p>"+A(r"\frac1a&=\frac1c-\frac1b=\frac{b-c}{bc}",r"a&=\boxed{\frac{bc}{b-c}}")),
 dict(id="d64q7",sec="1H",kind="drill",tech="TF",q=r"Simplify.",
  parts=[r"\(\dfrac{3}{x-2}-\dfrac{2}{x+1}\)",r"\(\dfrac{x^2-9}{x^2+x-6}\div\dfrac{2x-6}{x^2-4}\)"],
  chk=[("3/(x-2)-2/(x+1)","(x+7)/((x-2)*(x+1))"),("((x**2-9)/(x**2+x-6))/((2*x-6)/(x**2-4))","(x+2)/2")],
  s=r"<p>a</p>"+A(r"\frac{3(x+1)-2(x-2)}{(x-2)(x+1)}&=\boxed{\frac{x+7}{(x-2)(x+1)}}")+
   r"<p>b</p>"+A(r"&\frac{(x-3)(x+3)}{(x+3)(x-2)}\times\frac{(x-2)(x+2)}{2(x-3)}",r"&=\boxed{\frac{x+2}{2}}")),
 dict(id="d64q8",sec="1I",kind="drill",tech="TF",q=r"Literal equations. Assume denominators are not zero.",
  parts=[r"Solve \(ax+b=cx+d\) for \(x\).",r"Solve the simultaneous equations \(ax+by=1\) and \(bx+ay=1\) for \(x\) and \(y\), where \(a\ne\pm b\)."],
  chk=[("a*(1/(a+b))+b*(1/(a+b))","1")],
  s=r"<p>a</p>"+A(r"ax-cx&=d-b",r"x&=\boxed{\frac{d-b}{a-c}}")+
   r"<p>b</p>"+A(r"\text{subtract: }(a-b)x-(a-b)y&=0\Rightarrow x=y",r"(a+b)x&=1",r"&\boxed{x=y=\frac{1}{a+b}}")),
 dict(id="d64q9",sec="Mixed",kind="mc",tech="TF",q=r"If \(2^{x}\times4^{x+1}=32\), then \(x\) equals",
  opts=[r"\(\tfrac13\)",r"\(1\)",r"\(\tfrac32\)",r"\(\tfrac73\)",r"\(3\)"],chk=[("2**1*4**2","32")],
  s=A(r"2^{x}\times2^{2x+2}&=2^{5}",r"3x+2&=5\Rightarrow x=1")+r"<p>\(\boxed{\text{B}}\)</p>"),
 dict(id="d64q10",sec="Mixed",kind="mc",tech="TF",q=r"Given \(s=\tfrac12at^2\) with \(a>0\) and \(t>0\), \(t\) equals",
  opts=[r"\(\dfrac{2s}{a}\)",r"\(\sqrt{\dfrac{s}{2a}}\)",r"\(\sqrt{\dfrac{2s}{a}}\)",r"\(\dfrac{\sqrt{2s}}{a}\)",r"\(2\sqrt{\dfrac{s}{a}}\)"],
  s=A(r"t^2&=\frac{2s}{a}\Rightarrow t=\sqrt{\frac{2s}{a}}")+r"<p>\(\boxed{\text{C}}\)</p>"),
 dict(id="d64q11",sec="Mixed",kind="mc",tech="TF",q=r"\(\dfrac{(2\times10^{3})^{3}}{4\times10^{-2}}\) equals",
  opts=[r"\(2\times10^{7}\)",r"\(2\times10^{11}\)",r"\(1.5\times10^{11}\)",r"\(2\times10^{9}\)",r"\(5\times10^{10}\)"],chk=[("(2*10**3)**3/(4*Rational(1,100))","2*10**11")],
  s=A(r"\frac{8\times10^{9}}{4\times10^{-2}}&=2\times10^{11}")+r"<p>\(\boxed{\text{B}}\)</p>"),
 dict(id="d64q12",sec="Mixed",kind="ext",tech="TF",min=16,q=r"Towns A and B are 240 km apart on a straight road. Car 1 leaves A at 8:00 am travelling towards B at 80 km/h. Car 2 leaves B at 9:00 am travelling towards A at 100 km/h. Let \(t\) be the number of hours after 8:00 am, with \(t\ge1\).",
  parts=[r"Write the distance of each car from A in terms of \(t\).",r"At what time do the cars meet?",r"How far from A do they meet? Give your answer to one decimal place.",r"At what constant speed would Car 2 need to travel to meet Car 1 exactly halfway between the towns?"],
  chk=[("80*Rational(17,9)-(340-100*Rational(17,9))","0"),("80*17/9.0","151.1"),("120/Rational(1,2)","240")],
  s=r"<p>a</p>"+A(r"d_1&=80t",r"d_2&=240-100(t-1)=340-100t")+
   r"<p>b</p>"+A(r"80t&=340-100t",r"t&=\frac{17}{9}\text{ h}=1\text{ h }53\tfrac13\text{ min}",r"&\boxed{\text{about 9:53 am}}")+
   r"<p>c</p>"+A(r"d_1&=80\times\frac{17}{9}=\frac{1360}{9}\approx\boxed{151.1\text{ km}}")+
   r"<p>d</p>"+A(r"\text{Car 1 reaches }120\text{ km at }t&=1.5",r"\text{Car 2 covers }120\text{ km in }0.5\text{ h}&\Rightarrow\boxed{240\text{ km/h}}")),
]))

# ---------------- Chapter 2: Number systems and sets ----------------
X.append(dict(ch=2, focus="Extra exam-style practice on Chapter 2: set notation, number sets and recurring decimals, surds, prime factorisation, and Venn diagram counting.", qs=[
 dict(id="d65q1",sec="2A",kind="drill",tech="TF",q=r"Let \(\xi=\{1,2,3,\dots,16\}\), \(A=\{\text{factors of }12\}\) and \(B=\{\text{powers of }2\text{ in }\xi\}\), where \(1=2^0\) counts as a power of 2.",
  parts=[r"List \(A\cap B\).",r"List \(A\cup B\).",r"Find \(|A'\cap B|\)."],
  chk=[("len({1,2,3,4,6,12}&{1,2,4,8,16})","3"),("len({1,2,4,8,16}-{1,2,3,4,6,12})","2")],
  s=A(r"A&=\{1,2,3,4,6,12\},\quad B=\{1,2,4,8,16\}")+r"<p>a \(\boxed{A\cap B=\{1,2,4\}}\)</p><p>b \(\boxed{A\cup B=\{1,2,3,4,6,8,12,16\}}\)</p><p>c \(A'\cap B\) is the elements of \(B\) not in \(A\): \(\{8,16\}\), so \(\boxed{|A'\cap B|=2}\).</p>"),
 dict(id="d65q2",sec="2C",kind="drill",tech="TF",q=r"Simplify.",
  parts=[r"\(\sqrt{72}-2\sqrt{18}+\sqrt{50}\)",r"\(\dfrac{6}{3-\sqrt3}\) (rationalise the denominator)",r"\((2\sqrt3-\sqrt2)^2\)"],
  chk=[("sqrt(72)-2*sqrt(18)+sqrt(50)","5*sqrt(2)"),("6/(3-sqrt(3))","3+sqrt(3)"),("(2*sqrt(3)-sqrt(2))**2","14-4*sqrt(6)")],
  s=r"<p>a</p>"+A(r"6\sqrt2-2(3\sqrt2)+5\sqrt2&=\boxed{5\sqrt2}")+
   r"<p>b</p>"+A(r"\frac{6(3+\sqrt3)}{(3-\sqrt3)(3+\sqrt3)}&=\frac{6(3+\sqrt3)}{6}=\boxed{3+\sqrt3}")+
   r"<p>c</p>"+A(r"(2\sqrt3)^2-2(2\sqrt3)(\sqrt2)+(\sqrt2)^2&=12-4\sqrt6+2=\boxed{14-4\sqrt6}")),
 dict(id="d65q3",sec="2C",kind="drill",tech="TF",q=r"Surds.",
  parts=[r"Express \(\dfrac{\sqrt5+1}{\sqrt5-1}\) in the form \(\dfrac{a+\sqrt b}{c}\).",r"Find integers \(a\) and \(b\) with \(\sqrt{7+4\sqrt3}=a+b\sqrt3\)."],
  chk=[("(sqrt(5)+1)/(sqrt(5)-1)","(3+sqrt(5))/2"),("(2+sqrt(3))**2","7+4*sqrt(3)")],
  s=r"<p>a</p>"+A(r"\frac{(\sqrt5+1)^2}{5-1}&=\frac{6+2\sqrt5}{4}=\boxed{\frac{3+\sqrt5}{2}}")+
   r"<p>b</p>"+A(r"(a+b\sqrt3)^2&=a^2+3b^2+2ab\sqrt3",r"a^2+3b^2&=7,\quad 2ab=4",r"a=2,\ b=1&\text{ works: }\boxed{\sqrt{7+4\sqrt3}=2+\sqrt3}")),
 dict(id="d65q4",sec="2D",kind="drill",tech="TF",q=r"Prime factorisation.",
  parts=[r"Write \(1764\) as a product of primes and hence find \(\sqrt{1764}\).",r"Find the highest common factor and lowest common multiple of 84 and 90."],
  chk=[("2**2*3**2*7**2","1764"),("gcd(84,90)","6"),("lcm(84,90)","1260")],
  s=r"<p>a</p>"+A(r"1764&=2^2\times3^2\times7^2",r"\sqrt{1764}&=2\times3\times7=\boxed{42}")+
   r"<p>b</p>"+A(r"84&=2^2\times3\times7,\quad 90=2\times3^2\times5",r"\text{HCF}&=2\times3=\boxed{6}",r"\text{LCM}&=2^2\times3^2\times5\times7=\boxed{1260}")),
 dict(id="d65q5",sec="2E",kind="worded",tech="TF",q=r"In a class of 50 students, 28 study Specialist Maths, 31 study Physics and 9 study neither.",
  parts=[r"How many study both?",r"How many study Physics but not Specialist Maths?"],chk=[("28+31-18+9","50")],
  s=A(r"|S\cup P|&=50-9=41",r"28+31-|S\cap P|&=41\Rightarrow|S\cap P|=\boxed{18}",r"\text{Physics only}&=31-18=\boxed{13}")),
 dict(id="d65q6",sec="2B",kind="worded",tech="TF",q=r"Write \(0.1\overline{36}=0.136\,363\,6\dots\) as a fraction in simplest form.",chk=[("Rational(3,22)-Rational(136,1000)-Rational(36,99000)","0")],
  s=A(r"x&=0.136\,36\dots",r"100x&=13.636\,36\dots",r"99x&=13.5",r"x&=\frac{13.5}{99}=\frac{27}{198}=\boxed{\frac{3}{22}}")),
 dict(id="d65q7",sec="2D",kind="proof",tech="TF",q=r"Prove that \(n^3-n\) is divisible by 6 for every integer \(n\).",
  s=r"<p>Factorise: \(n^3-n=(n-1)n(n+1)\), a product of three consecutive integers.</p><p>Among any two consecutive integers one is even, so the product is divisible by 2. Among any three consecutive integers one is a multiple of 3, so the product is divisible by 3.</p><p>Since 2 and 3 are coprime, the product is divisible by \(2\times3=6\). \(\blacksquare\)</p>"),
 dict(id="d65q8",sec="Mixed",kind="mc",tech="TF",q=r"Which one of the following numbers is irrational?",
  opts=[r"\(\sqrt{\tfrac{49}{4}}\)",r"\(0.\overline{3}\)",r"\(\dfrac{\sqrt{12}}{\sqrt3}\)",r"\(\pi^0\)",r"\(\dfrac{\sqrt8}{2}\)"],chk=[("sqrt(8)/2","sqrt(2)"),("sqrt(12)/sqrt(3)","2")],
  s=r"<p>A is \(\tfrac72\), B is \(\tfrac13\), C is \(2\), D is \(1\); E is \(\tfrac{2\sqrt2}{2}=\sqrt2\), which is irrational. \(\boxed{\text{E}}\)</p>"),
 dict(id="d65q9",sec="Mixed",kind="mc",tech="TF",q=r"\(\dfrac{1}{\sqrt3+\sqrt2}\) is equal to",
  opts=[r"\(\sqrt3+\sqrt2\)",r"\(\sqrt3-\sqrt2\)",r"\(\dfrac{\sqrt3-\sqrt2}{5}\)",r"\(\sqrt2-\sqrt3\)",r"\(\dfrac{\sqrt3+\sqrt2}{5}\)"],chk=[("1/(sqrt(3)+sqrt(2))","sqrt(3)-sqrt(2)")],
  s=A(r"\frac{\sqrt3-\sqrt2}{(\sqrt3)^2-(\sqrt2)^2}&=\frac{\sqrt3-\sqrt2}{1}")+r"<p>\(\boxed{\text{B}}\)</p>"),
 dict(id="d65q10",sec="Mixed",kind="mc",tech="TF",q=r"The number of positive divisors of 72 is",
  opts=[r"\(6\)",r"\(8\)",r"\(10\)",r"\(12\)",r"\(14\)"],chk=[("divisor_count(72)","12")],
  s=A(r"72&=2^3\times3^2",r"(3+1)(2+1)&=12")+r"<p>\(\boxed{\text{D}}\)</p>"),
 dict(id="d65q11",sec="Mixed",kind="mc",tech="TF",q=r"In a group of 40 people, 18 drink tea, 20 drink coffee and 8 drink both. The number who drink neither is",
  opts=[r"\(2\)",r"\(8\)",r"\(10\)",r"\(12\)",r"\(18\)"],chk=[("40-(18+20-8)","10")],
  s=A(r"|T\cup C|&=18+20-8=30",r"40-30&=10")+r"<p>\(\boxed{\text{C}}\)</p>"),
 dict(id="d65q12",sec="Mixed",kind="ext",tech="TF",min=16,q=r"A survey of 100 students found that 45 play sport (S), 38 play music (M) and 30 do drama (D). Also 15 do sport and music, 10 do sport and drama, 12 do music and drama, and 5 do all three.",
  parts=[r"Draw a Venn diagram and find how many students do none of the three.",r"How many do exactly one activity?",r"How many do exactly two activities?",r"A student who plays music is chosen at random. Find the probability they also play sport."],
  chk=[("100-(45+38+30-15-10-12+5)","19"),("(45-15-10+5)+(38-15-12+5)+(30-10-12+5)","54"),("(15-5)+(10-5)+(12-5)","22")],
  s=A(r"|S\cup M\cup D|&=45+38+30-15-10-12+5=81")+r"<p>a \(100-81=\boxed{19}\)</p>"+
   r"<p>b</p>"+A(r"S\text{ only}&=45-15-10+5=25",r"M\text{ only}&=38-15-12+5=16",r"D\text{ only}&=30-10-12+5=13",r"\text{total}&=\boxed{54}")+
   r"<p>c</p>"+A(r"(15-5)+(10-5)+(12-5)&=\boxed{22}")+r"<p>Check: \(54+22+5=81\).</p>"+
   r"<p>d</p>"+A(r"\Pr(S\mid M)&=\frac{|S\cap M|}{|M|}=\boxed{\frac{15}{38}}")),
]))

# ---------------- Chapter 3: Sequences and series ----------------
X.append(dict(ch=3, focus="Extra exam-style practice on Chapter 3: arithmetic and geometric sequences and series, infinite sums, growth and decay, and recurrence relations.", qs=[
 dict(id="d66q1",sec="3B",kind="drill",tech="TF",q=r"An arithmetic sequence has \(t_3=11\) and \(t_{10}=39\).",
  parts=[r"Find the first term and common difference.",r"Find a rule for \(t_n\).",r"Which term equals 99?"],chk=[("4*25-1","99"),("3+2*4","11"),("3+9*4","39")],
  s=A(r"t_{10}-t_3&=7d=28\Rightarrow d=4",r"a+2(4)&=11\Rightarrow a=3")+r"<p>a \(\boxed{a=3,\ d=4}\)</p><p>b \(t_n=3+4(n-1)=\boxed{4n-1}\)</p><p>c \(4n-1=99\Rightarrow n=\boxed{25}\)</p>"),
 dict(id="d66q2",sec="3C",kind="drill",tech="TF",q=r"Arithmetic series.",
  parts=[r"Find \(7+11+15+\dots+203\).",r"The sum of the first \(n\) terms of a sequence is \(S_n=3n^2+2n\). Find \(t_n\)."],
  chk=[("summation(4*n+3,(n,1,50))","5250"),("(3*n**2+2*n)-(3*(n-1)**2+2*(n-1))","6*n-1")],
  s=r"<p>a</p>"+A(r"n&=\frac{203-7}{4}+1=50",r"S_{50}&=\frac{50}{2}(7+203)=\boxed{5250}")+
   r"<p>b</p>"+A(r"t_n&=S_n-S_{n-1}",r"&=3n^2+2n-\left(3(n-1)^2+2(n-1)\right)",r"&=\boxed{6n-1}")+r"<p>(Check: \(t_1=S_1=5\).)</p>"),
 dict(id="d66q3",sec="3D",kind="drill",tech="TF",q=r"A geometric sequence has \(t_2=12\) and \(t_5=-96\).",
  parts=[r"Find the common ratio and first term.",r"Find \(t_8\)."],chk=[("-6*(-2)**7","768"),("-6*(-2)","12"),("-6*(-2)**4","-96")],
  s=A(r"r^3&=\frac{-96}{12}=-8\Rightarrow r=-2",r"a&=\frac{12}{-2}=-6")+r"<p>a \(\boxed{r=-2,\ a=-6}\)</p>"+A(r"t_8&=-6(-2)^7=-6(-128)=\boxed{768}")),
 dict(id="d66q4",sec="3E",kind="drill",tech="TF",q=r"Geometric series.",
  parts=[r"Find the sum of the first 8 terms of \(3+6+12+\dots\)",r"Find the sum to infinity of \(18-12+8-\dots\)"],
  chk=[("3*(2**8-1)","765"),("18/(1+Rational(2,3))","Rational(54,5)")],
  s=r"<p>a</p>"+A(r"S_8&=\frac{3(2^8-1)}{2-1}=\boxed{765}")+r"<p>b</p>"+A(r"r&=-\tfrac23,\ |r|<1",r"S_\infty&=\frac{18}{1-(-\frac23)}=\frac{18}{\frac53}=\boxed{\frac{54}{5}}")),
 dict(id="d66q5",sec="3H",kind="worded",tech="TF",q=r"Use an infinite geometric series to write \(0.\overline{27}\) as a fraction.",chk=[("Rational(27,100)/(1-Rational(1,100))","Rational(3,11)")],
  s=A(r"0.\overline{27}&=\frac{27}{100}+\frac{27}{100^2}+\dots",r"&=\frac{\frac{27}{100}}{1-\frac1{100}}=\frac{27}{99}=\boxed{\frac{3}{11}}")),
 dict(id="d66q6",sec="3F",kind="worded",tech="CAS",q=r"A car bought for $32 000 loses 15% of its value each year.",
  parts=[r"Find its value after 5 years, to the nearest cent.",r"After how many whole years is its value first below $10 000?"],
  chk=[("32000*0.85**5","14198.57"),("32000*0.85**8<10000<32000*0.85**7","True")],
  s=r"<p>a</p>"+A(r"V_n&=32000(0.85)^n",r"V_5&=32000(0.85)^5\approx\boxed{\$14\,198.57}")+
   r"<p>b</p>"+A(r"32000(0.85)^n&<10000",r"n&>\frac{\ln0.3125}{\ln0.85}\approx7.16",r"&\boxed{\text{after 8 years}}")),
 dict(id="d66q7",sec="3G",kind="worded",tech="TF",q=r"An account earns 5% interest per year, and $200 is withdrawn at the end of each year after interest. The balance after \(n\) years satisfies \(B_n=1.05B_{n-1}-200\) with \(B_0=5000\).",
  parts=[r"Find \(B_1\), \(B_2\) and \(B_3\).",r"Find the starting balance that would stay the same every year.",r"Describe what happens to the balance in the long run when \(B_0=5000\)."],
  chk=[("1.05*(1.05*(1.05*5000-200)-200)-200","5157.625"),("solve(Eq(x,Rational(105,100)*x-200),x)[0]","4000")],
  s=r"<p>a</p>"+A(r"B_1&=1.05(5000)-200=\boxed{5050}",r"B_2&=1.05(5050)-200=\boxed{5102.50}",r"B_3&=1.05(5102.5)-200=\boxed{5157.63}")+
   r"<p>b</p>"+A(r"B&=1.05B-200\Rightarrow 0.05B=200\Rightarrow\boxed{B=4000}")+
   r"<p>c Since \(5000>4000\), interest (\(0.05\times5000=250\)) beats the withdrawal, and the gap above 4000 grows by 5% a year. \(\boxed{\text{The balance grows without bound.}}\)</p>"),
 dict(id="d66q8",sec="Mixed",kind="mc",tech="TF",q=r"An arithmetic sequence has \(t_1=5\) and common difference \(-3\). The value of \(t_{20}\) is",
  opts=[r"\(-55\)",r"\(-52\)",r"\(-49\)",r"\(62\)",r"\(65\)"],chk=[("5+19*(-3)","-52")],
  s=A(r"t_{20}&=5+19(-3)=-52")+r"<p>\(\boxed{\text{B}}\)</p>"),
 dict(id="d66q9",sec="Mixed",kind="mc",tech="TF",q=r"The infinite geometric series \(2+2x+2x^2+\dots\) has sum 10. The value of \(x\) is",
  opts=[r"\(\tfrac15\)",r"\(\tfrac12\)",r"\(\tfrac45\)",r"\(\tfrac54\)",r"\(5\)"],chk=[("2/(1-Rational(4,5))","10")],
  s=A(r"\frac{2}{1-x}&=10\Rightarrow1-x=\tfrac15\Rightarrow x=\tfrac45")+r"<p>\(|x|<1\), so the series converges. \(\boxed{\text{C}}\)</p>"),
 dict(id="d66q10",sec="Mixed",kind="mc",tech="TF",q=r"The sum of the first \(n\) odd numbers, \(1+3+5+\dots+(2n-1)\), equals",
  opts=[r"\(2n\)",r"\(n^2\)",r"\(n^2-1\)",r"\(\tfrac{n(n+1)}{2}\)",r"\(2n^2-n\)"],chk=[("summation(2*k-1,(k,1,n))","n**2")],
  s=A(r"S_n&=\frac n2\left(1+(2n-1)\right)=n^2")+r"<p>\(\boxed{\text{B}}\)</p>"),
 dict(id="d66q11",sec="Mixed",kind="mc",tech="TF",q=r"The sequence defined by \(t_{n+1}=3t_n-4\), \(t_1=1\), has \(t_4\) equal to",
  opts=[r"\(-25\)",r"\(-21\)",r"\(-7\)",r"\(-1\)",r"\(25\)"],chk=[("3*(3*(3*1-4)-4)-4","-25")],
  s=A(r"t_2&=3(1)-4=-1",r"t_3&=3(-1)-4=-7",r"t_4&=3(-7)-4=-25")+r"<p>\(\boxed{\text{A}}\)</p>"),
 dict(id="d66q12",sec="Mixed",kind="ext",tech="CAS",min=18,q=r"Two monthly savings plans start in the same month. Plan A deposits $100 in month 1 and $10 more each month after that. Plan B deposits $50 in month 1 and 5% more each month after that.",
  parts=[r"Find the total deposited by each plan after 12 months.",r"Write the Plan B deposit in month \(n\), and find the first month in which Plan B's deposit is larger than Plan A's.",r"Find the first month after which Plan B's total is larger than Plan A's total."],
  chk=[("6*(200+110)","1860"),("50*(1.05**12-1)/0.05","795.86"),("(50*1.05**52>100+10*52) and not (50*1.05**51>100+10*51)","True"),("(1000*(1.05**73-1)>73*(200+720)/2) and not (1000*(1.05**72-1)>72*(200+710)/2)","True")],
  s=r"<p>a</p>"+A(r"A_{12}&=\frac{12}{2}\left(2(100)+11(10)\right)=\boxed{\$1860}",r"B_{12}&=\frac{50(1.05^{12}-1)}{0.05}\approx\boxed{\$795.86}")+
   r"<p>b</p>"+A(r"b_n&=50(1.05)^{n-1},\quad a_n=100+10(n-1)",r"\text{CAS: solve }50(1.05)^{n-1}&>90+10n",r"n&>52.4\ldots\Rightarrow\boxed{\text{month 53}}")+
   r"<p>c</p>"+A(r"1000(1.05^n-1)&>\frac n2\left(200+10(n-1)\right)",r"\text{CAS gives }n&>72.\ldots\Rightarrow\boxed{\text{after month 73}}")+
   r"<p>Exponential growth always overtakes linear growth, but it can take a long time from a small start.</p>"),
]))

# ---------------- Chapter 4: Additional algebra ----------------
X.append(dict(ch=4, focus="Extra exam-style practice on Chapter 4: polynomial identities, the quadratic formula and discriminant, rate problems, partial fractions and line–curve intersections.", qs=[
 dict(id="d67q1",sec="4A",kind="drill",tech="TF",q=r"Polynomial identities.",
  parts=[r"Find \(a\), \(b\) and \(c\) such that \(x^2+6x+1\equiv a(x+b)^2+c\).",r"Find \(a\), \(b\) and \(c\) such that \(2x^3-5x^2+x+2\equiv(x-2)(ax^2+bx+c)\)."],
  chk=[("(x+3)**2-8","x**2+6*x+1"),("(x-2)*(2*x**2-x-1)","2*x**3-5*x**2+x+2")],
  s=r"<p>a</p>"+A(r"a(x+b)^2+c&=ax^2+2abx+ab^2+c",r"a=1,\ 2b=6\Rightarrow b=3,\ 9+c=1\Rightarrow c=-8",r"&\boxed{a=1,\ b=3,\ c=-8}")+
   r"<p>b</p>"+A(r"(x-2)(ax^2+bx+c)&=ax^3+(b-2a)x^2+(c-2b)x-2c",r"a&=2,\quad b-4=-5\Rightarrow b=-1",r"-2c&=2\Rightarrow c=-1\quad(\text{check }x\text{: }c-2b=-1+2=1\ \checkmark)",r"&\boxed{a=2,\ b=-1,\ c=-1}")),
 dict(id="d67q2",sec="4B",kind="drill",tech="TF",q=r"Quadratics and the discriminant.",
  parts=[r"Solve \(3x^2-5x-1=0\), giving exact answers.",r"Find the values of \(k\) for which \(kx^2+4x+k=0\) has exactly one solution, where \(k\ne0\).",r"Find the values of \(m\) for which \(x^2-mx+m+3=0\) has no real solutions."],
  chk=[("3*((5+sqrt(37))/6)**2-5*(5+sqrt(37))/6-1","0"),("4**2-4*2*2","0"),("solve_univariate_inequality(m**2-4*(m+3)<0,m)","(-2<m)&(m<6)")],
  s=r"<p>a</p>"+A(r"x&=\frac{5\pm\sqrt{25+12}}{6}=\boxed{\frac{5\pm\sqrt{37}}{6}}")+
   r"<p>b</p>"+A(r"\Delta&=16-4k^2=0",r"k^2&=4\Rightarrow\boxed{k=\pm2}")+
   r"<p>c</p>"+A(r"\Delta&=m^2-4(m+3)<0",r"m^2-4m-12&<0",r"(m-6)(m+2)&<0\Rightarrow\boxed{-2<m<6}")),
 dict(id="d67q3",sec="4C",kind="worded",tech="TF",q=r"A cyclist rides 60 km. If she rode 5 km/h faster, the trip would take 1 hour less. Find her speed.",
  chk=[("60/15-60/20","1")],
  s=A(r"\frac{60}{v}-\frac{60}{v+5}&=1",r"60(v+5)-60v&=v(v+5)",r"v^2+5v-300&=0",r"(v+20)(v-15)&=0",r"v>0\Rightarrow v&=\boxed{15\text{ km/h}}")),
 dict(id="d67q4",sec="4C",kind="worded",tech="TF",q=r"Two pipes together fill a tank in 6 hours. On its own, the faster pipe takes 5 hours less than the slower pipe. How long does each pipe take on its own?",
  chk=[("Rational(1,15)+Rational(1,10)","Rational(1,6)")],
  s=A(r"\frac1t+\frac1{t-5}&=\frac16",r"6(t-5)+6t&=t(t-5)",r"t^2-17t+30&=0",r"(t-15)(t-2)&=0")+
   r"<p>\(t=2\) gives a negative time for the faster pipe, so \(t=15\). \(\boxed{\text{15 hours and 10 hours}}\)</p>"),
 dict(id="d67q5",sec="4D",kind="drill",tech="TF",q=r"Express as partial fractions.",
  parts=[r"\(\dfrac{5x+1}{(x-1)(x+2)}\)",r"\(\dfrac{3x^2+x+4}{(x+1)(x^2+1)}\)",r"\(\dfrac{2x+3}{(x-1)^2}\)"],
  chk=[("2/(x-1)+3/(x+2)","(5*x+1)/((x-1)*(x+2))"),("3/(x+1)+1/(x**2+1)","(3*x**2+x+4)/((x+1)*(x**2+1))"),("2/(x-1)+5/(x-1)**2","(2*x+3)/(x-1)**2")],
  s=r"<p>a</p>"+A(r"5x+1&=A(x+2)+B(x-1)",r"x=1:\ 6&=3A\Rightarrow A=2",r"x=-2:\ -9&=-3B\Rightarrow B=3",r"&\boxed{\frac{2}{x-1}+\frac{3}{x+2}}")+
   r"<p>b</p>"+A(r"3x^2+x+4&=A(x^2+1)+(Bx+C)(x+1)",r"x=-1:\ 6&=2A\Rightarrow A=3",r"x^2:\ 3&=A+B\Rightarrow B=0",r"\text{const}:\ 4&=A+C\Rightarrow C=1",r"&\boxed{\frac{3}{x+1}+\frac{1}{x^2+1}}")+
   r"<p>c</p>"+A(r"2x+3&=A(x-1)+B",r"A&=2,\quad x=1:\ B=5",r"&\boxed{\frac{2}{x-1}+\frac{5}{(x-1)^2}}")),
 dict(id="d67q6",sec="4E",kind="drill",tech="TF",q=r"Find the coordinates of the points where \(y=x^2-2x-3\) meets \(y=x+1\).",
  chk=[("4**2-2*4-3","5"),("(-1)**2-2*(-1)-3","0")],
  s=A(r"x^2-2x-3&=x+1",r"x^2-3x-4&=0",r"(x-4)(x+1)&=0")+r"<p>\(\boxed{(4,5)\text{ and }(-1,0)}\)</p>"),
 dict(id="d67q7",sec="4E",kind="drill",tech="TF",q=r"Find the value of \(c\) for which the line \(y=2x+c\) is a tangent to \(y=x^2+1\), and find the point of contact.",
  chk=[("discriminant(x**2-2*x+1,x)","0")],
  s=A(r"x^2+1&=2x+c\Rightarrow x^2-2x+(1-c)=0",r"\Delta&=4-4(1-c)=0\Rightarrow\boxed{c=0}",r"x^2-2x+1&=0\Rightarrow x=1,\ y=2")+r"<p>Point of contact \(\boxed{(1,2)}\).</p>"),
 dict(id="d67q8",sec="Mixed",kind="mc",tech="TF",q=r"If \(\alpha\) and \(\beta\) are the solutions of \(2x^2-6x+1=0\), then \(\alpha^2+\beta^2\) equals",
  opts=[r"\(5\)",r"\(8\)",r"\(9\)",r"\(10\)",r"\(\tfrac{17}{2}\)"],chk=[("3**2-2*Rational(1,2)","8")],
  s=A(r"\alpha+\beta&=3,\quad\alpha\beta=\tfrac12",r"\alpha^2+\beta^2&=(\alpha+\beta)^2-2\alpha\beta=9-1=8")+r"<p>\(\boxed{\text{B}}\)</p>"),
 dict(id="d67q9",sec="Mixed",kind="mc",tech="TF",q=r"For all real \(k\), the equation \(x^2+(k+1)x+k=0\) has",
  opts=[r"no real solutions",r"exactly one real solution",r"at least one real solution",r"two distinct real solutions",r"two negative solutions"],chk=[("expand((k+1)**2-4*k)","(k-1)**2")],
  s=A(r"\Delta&=(k+1)^2-4k=(k-1)^2\ge0")+r"<p>Always at least one real solution (exactly one when \(k=1\)). \(\boxed{\text{C}}\)</p>"),
 dict(id="d67q10",sec="Mixed",kind="mc",tech="TF",q=r"\(\dfrac{1}{x(x+1)}\) is equal to",
  opts=[r"\(\dfrac1x+\dfrac1{x+1}\)",r"\(\dfrac1x-\dfrac1{x+1}\)",r"\(\dfrac1{x+1}-\dfrac1x\)",r"\(\dfrac2x-\dfrac1{x+1}\)",r"\(\dfrac{1}{2x}+\dfrac{1}{2(x+1)}\)"],chk=[("1/x-1/(x+1)","1/(x*(x+1))")],
  s=A(r"\frac1x-\frac1{x+1}&=\frac{(x+1)-x}{x(x+1)}=\frac1{x(x+1)}")+r"<p>\(\boxed{\text{B}}\)</p>"),
 dict(id="d67q11",sec="Mixed",kind="mc",tech="TF",q=r"The number of points where the circle \(x^2+y^2=25\) meets the line \(y=x+7\) is",
  opts=[r"\(0\)",r"\(1\)",r"\(2\)",r"\(3\)",r"\(4\)"],chk=[("discriminant(x**2+(x+7)**2-25,x)>0","True")],
  s=A(r"x^2+(x+7)^2&=25",r"2x^2+14x+24&=0",r"x^2+7x+12&=0\Rightarrow x=-3,\ -4")+r"<p>Two points, \((-3,4)\) and \((-4,3)\). \(\boxed{\text{C}}\)</p>"),
 dict(id="d67q12",sec="Mixed",kind="ext",tech="TF",min=16,q=r"A rectangular garden is built against a wall, and 40 m of fencing is used for the other three sides. The two sides at right angles to the wall are each \(x\) m long.",
  parts=[r"Show that the area is \(A=x(40-2x)\) m\(^2\).",r"Find the dimensions that give an area of 192 m\(^2\).",r"Find the largest possible area and the dimensions that give it.",r"For which areas \(A\) are there exactly two possible gardens?"],
  chk=[("8*(40-16)","192"),("12*(40-24)","192"),("10*(40-20)","200")],
  s=r"<p>a The side parallel to the wall uses the rest of the fence: \(40-2x\). So \(A=x(40-2x)\).</p>"+
   r"<p>b</p>"+A(r"x(40-2x)&=192",r"x^2-20x+96&=0",r"(x-8)(x-12)&=0")+r"<p>\(\boxed{8\text{ m}\times24\text{ m or }12\text{ m}\times16\text{ m}}\)</p>"+
   r"<p>c</p>"+A(r"A&=-2x^2+40x=-2(x-10)^2+200")+r"<p>Maximum \(\boxed{200\text{ m}^2}\) when \(x=10\): \(10\text{ m}\times20\text{ m}\).</p>"+
   r"<p>d \(2x^2-40x+A=0\) has two solutions in \(0<x<20\) when \(\Delta=1600-8A>0\) and \(A>0\): \(\boxed{0<A<200}\).</p>"),
]))

# ---------------- Chapter 6: Proof ----------------
X.append(dict(ch=6, focus="Extra exam-style practice on Chapter 6: direct proof, contrapositive, contradiction, equivalence, counterexamples and induction.", qs=[
 dict(id="d68q1",sec="6A",kind="proof",tech="TF",min=6,q=r"Prove that the sum of any two odd integers is even.",
  chk=[("(2*a+1)+(2*b+1)","2*(a+b+1)")],
  s=r"<p>Let the odd integers be \(2a+1\) and \(2b+1\), where \(a,b\in\mathbb Z\).</p>"+A(r"(2a+1)+(2b+1)&=2a+2b+2=2(a+b+1)")+r"<p>Since \(a+b+1\) is an integer, the sum is even. \(\blacksquare\)</p>"),
 dict(id="d68q2",sec="6A",kind="proof",tech="TF",min=6,q=r"Prove that \(a^2+b^2\ge2ab\) for all real numbers \(a\) and \(b\), and state when equality holds.",
  chk=[("expand((a-b)**2)","a**2-2*a*b+b**2")],
  s=A(r"(a-b)^2&\ge0&&\text{a square is never negative}",r"a^2-2ab+b^2&\ge0",r"a^2+b^2&\ge2ab")+r"<p>Equality holds exactly when \(a-b=0\), that is, \(a=b\). \(\blacksquare\)</p>"),
 dict(id="d68q3",sec="6B",kind="proof",tech="TF",min=6,q=r"Let \(n\) be an integer. Prove, by proving the contrapositive, that if \(n^2\) is odd then \(n\) is odd.",
  chk=[("(2*k)**2","2*(2*k**2)")],
  s=r"<p>Contrapositive: if \(n\) is even then \(n^2\) is even.</p><p>Let \(n=2k\), \(k\in\mathbb Z\). Then \(n^2=4k^2=2(2k^2)\), which is even.</p><p>The contrapositive is true, so the original statement is true. \(\blacksquare\)</p>"),
 dict(id="d68q4",sec="6B",kind="proof",tech="TF",min=6,q=r"Let \(x\) be an integer. Prove that if \(x^2-6x+5\) is even, then \(x\) is odd.",
  chk=[("(2*k)**2-6*(2*k)+5","2*(2*k**2-6*k+2)+1")],
  s=r"<p>Prove the contrapositive: if \(x\) is even then \(x^2-6x+5\) is odd.</p>"+A(r"x&=2k",r"x^2-6x+5&=4k^2-12k+5=2(2k^2-6k+2)+1")+r"<p>This is odd, so the contrapositive holds and so does the statement. \(\blacksquare\)</p>"),
 dict(id="d68q5",sec="6C",kind="proof",tech="TF",q=r"Prove by contradiction that \(\sqrt3\) is irrational.",
  s=r"<p>Suppose \(\sqrt3=\dfrac ab\) with \(a,b\in\mathbb Z\), \(b\ne0\), and the fraction in lowest terms.</p>"+A(r"3b^2&=a^2")+
   r"<p>So \(3\mid a^2\), and since 3 is prime, \(3\mid a\). Write \(a=3c\):</p>"+A(r"3b^2&=9c^2\Rightarrow b^2=3c^2")+
   r"<p>So \(3\mid b\) as well. Then 3 divides both \(a\) and \(b\), contradicting lowest terms. Hence \(\sqrt3\) is irrational. \(\blacksquare\)</p>"),
 dict(id="d68q6",sec="6C",kind="proof",tech="TF",min=6,q=r"Prove that there are no integers \(a\) and \(b\) with \(14a+21b=1\).",
  s=r"<p>Suppose such integers exist. Then \(7(2a+3b)=1\), so 7 divides 1, since \(2a+3b\) is an integer. That is false, so no such integers exist. \(\blacksquare\)</p>"),
 dict(id="d68q7",sec="6D",kind="proof",tech="TF",q=r"Let \(n\) be an integer. Prove that \(n^2\) is even if and only if \(n\) is even.",
  s=r"<p>(\(\Leftarrow\)) If \(n=2k\) then \(n^2=2(2k^2)\), which is even.</p><p>(\(\Rightarrow\)) Contrapositive: if \(n\) is odd, \(n=2k+1\), then \(n^2=4k^2+4k+1=2(2k^2+2k)+1\), which is odd. So if \(n^2\) is even, \(n\) is even.</p><p>Both directions hold. \(\blacksquare\)</p>"),
 dict(id="d68q8",sec="6E",kind="worded",tech="TF",min=6,q=r"Disprove each statement with a counterexample.",
  parts=[r"For every prime \(p\), \(p+2\) is prime.",r"For every natural number \(n\), \(n^2+n+41\) is prime."],
  chk=[("isprime(7+2)","False"),("40**2+40+41","41**2")],
  s=r"<p>a \(p=7\) is prime but \(p+2=9=3\times3\) is not.</p><p>b \(n=40\): \(40^2+40+41=40(40+1)+41=41\times41\), which is not prime.</p>"),
 dict(id="d68q9",sec="6F",kind="proof",tech="TF",q=r"Prove by induction that \(\displaystyle\sum_{k=1}^{n}k(k+1)=\frac{n(n+1)(n+2)}{3}\) for all \(n\in\mathbb N\).",
  chk=[("summation(k*(k+1),(k,1,n))","n*(n+1)*(n+2)/3")],
  s=r"<p>Base case \(n=1\): LHS \(=1\times2=2\), RHS \(=\dfrac{1\times2\times3}{3}=2\). True.</p><p>Assume true for \(n=m\). Then</p>"+
   A(r"\sum_{k=1}^{m+1}k(k+1)&=\frac{m(m+1)(m+2)}{3}+(m+1)(m+2)",r"&=\frac{(m+1)(m+2)(m+3)}{3}")+
   r"<p>which is the statement for \(n=m+1\). By induction it holds for all \(n\in\mathbb N\). \(\blacksquare\)</p>"),
 dict(id="d68q10",sec="6F",kind="proof",tech="TF",q=r"Prove by induction that \(5^n-1\) is divisible by 4 for all \(n\in\mathbb N\).",
  chk=[("5*(4*k+1)-1","4*(5*k+1)")],
  s=r"<p>Base case: \(5^1-1=4\). True.</p><p>Assume \(5^m-1=4k\) for some integer \(k\), so \(5^m=4k+1\).</p>"+
   A(r"5^{m+1}-1&=5(4k+1)-1=20k+4=4(5k+1)")+r"<p>So \(4\mid5^{m+1}-1\). By induction the result holds for all \(n\in\mathbb N\). \(\blacksquare\)</p>"),
 dict(id="d68q11",sec="Mixed",kind="mc",tech="TF",q=r"The contrapositive of “If it rains, then the ground is wet” is",
  opts=[r"If the ground is wet, then it rains.",r"If it does not rain, then the ground is not wet.",r"If the ground is not wet, then it does not rain.",r"It rains and the ground is not wet.",r"It rains if and only if the ground is wet."],
  s=r"<p>The contrapositive of \(P\Rightarrow Q\) is \(\neg Q\Rightarrow\neg P\). A is the converse and B the inverse. \(\boxed{\text{C}}\)</p>"),
 dict(id="d68q12",sec="Mixed",kind="mc",tech="TF",q=r"Which value of \(x\) is a counterexample to “for all real \(x\), \(x^2>x\)”?",
  opts=[r"\(2\)",r"\(-1\)",r"\(-3\)",r"\(\tfrac12\)",r"\(\tfrac32\)"],chk=[("Rational(1,2)**2>Rational(1,2)","False"),("Rational(3,2)**2>Rational(3,2)","True")],
  s=r"<p>\(\left(\tfrac12\right)^2=\tfrac14<\tfrac12\). The other values all satisfy \(x^2>x\). \(\boxed{\text{D}}\)</p>"),
 dict(id="d68q13",sec="Mixed",kind="ext",tech="TF",min=16,q=r"Consider the statement \(2^n>n^2\).",
  parts=[r"Show that the statement is false for \(n=2,3,4\) and true for \(n=5\).",r"Show that \(2m^2>(m+1)^2\) for every integer \(m\ge5\).",r"Hence prove by induction that \(2^n>n^2\) for every integer \(n\ge5\)."],
  chk=[("2**5>5**2","True"),("2**4>4**2","False"),("expand(2*m**2-(m+1)**2)","m**2-2*m-1")],
  s=r"<p>a \(4\not>4\), \(8\not>9\), \(16\not>16\), but \(32>25\).</p>"+
   r"<p>b</p>"+A(r"2m^2-(m+1)^2&=m^2-2m-1=(m-1)^2-2",r"m\ge5\Rightarrow(m-1)^2-2&\ge14>0")+
   r"<p>c Base case \(n=5\) is part a. Assume \(2^m>m^2\) for some \(m\ge5\). Then</p>"+A(r"2^{m+1}&=2\times2^m>2m^2>(m+1)^2&&\text{by part b}")+
   r"<p>so the statement holds for \(m+1\). By induction \(2^n>n^2\) for all \(n\ge5\). \(\blacksquare\)</p>"),
]))

# ---------------- Chapter 7: Logic ----------------
X.append(dict(ch=7, focus="Extra exam-style practice on Chapter 7: set algebra, switching circuits, Boolean algebra, truth tables, valid arguments, logic circuits and Karnaugh maps.", qs=[
 dict(id="d69q1",sec="7A",kind="drill",tech="TF",q=r"Use the laws of set algebra to simplify.",
  parts=[r"\(A\cup(A'\cap B)\)",r"\((A\cup B)\cap(A\cup B')\)",r"\((A'\cup B')'\cup(A\cap B')\)"],
  chk=[("simplify_logic(p|(~p&q))","p|q"),("simplify_logic((p|q)&(p|~q))","p"),("simplify_logic(~(~p|~q)|(p&~q))","p")],
  s=r"<p>a</p>"+A(r"&=(A\cup A')\cap(A\cup B)&&\text{distributive}",r"&=\xi\cap(A\cup B)=\boxed{A\cup B}")+
   r"<p>b</p>"+A(r"&=A\cup(B\cap B')=A\cup\varnothing=\boxed{A}")+
   r"<p>c</p>"+A(r"(A'\cup B')'&=A\cap B&&\text{De Morgan}",r"(A\cap B)\cup(A\cap B')&=A\cap(B\cup B')=\boxed{A}")),
 dict(id="d69q2",sec="7B",kind="drill",tech="TF",q=r"A circuit has switch \(x\) in series with a parallel pair of switches \(x\) and \(y\).",
  parts=[r"Write a Boolean expression for the circuit.",r"Simplify it and draw the simplest equivalent circuit."],chk=[("simplify_logic(p&(p|q))","p")],
  s=r"<p>a \(\boxed{x(x+y)}\)</p><p>b</p>"+A(r"x(x+y)&=xx+xy=x+xy=x(1+y)=\boxed{x}")+r"<p>The whole circuit is equivalent to the single switch \(x\).</p>"),
 dict(id="d69q3",sec="7C",kind="drill",tech="TF",q=r"Simplify.",
  parts=[r"\(xy+xy'+x'y\)",r"\((x+y)(x'+y)\)",r"\(x'y'z+x'yz+xz\)"],
  chk=[("simplify_logic((p&q)|(p&~q)|(~p&q))","p|q"),("simplify_logic((p|q)&(~p|q))","q"),("simplify_logic((~p&~q&s)|(~p&q&s)|(p&s))","s")],
  s=r"<p>a</p>"+A(r"&=x(y+y')+x'y=x+x'y=\boxed{x+y}")+
   r"<p>b</p>"+A(r"&=y+xx'&&\text{distributive for }+",r"&=y+0=\boxed{y}")+
   r"<p>c</p>"+A(r"&=x'z(y'+y)+xz=x'z+xz=(x'+x)z=\boxed{z}")),
 dict(id="d69q4",sec="7D",kind="drill",tech="TF",q=r"Use a truth table to show that \((p\Rightarrow q)\wedge(q\Rightarrow p)\) is equivalent to \(p\Leftrightarrow q\).",
  chk=[("simplify_logic(Equivalent((p>>q)&(q>>p),Equivalent(p,q)))","True")],
  s=TT(["p","q","p\\Rightarrow q","q\\Rightarrow p","(p\\Rightarrow q)\\wedge(q\\Rightarrow p)","p\\Leftrightarrow q"],
   [V(0),V(1),lambda a,b:imp(a,b),lambda a,b:imp(b,a),lambda a,b:imp(a,b) and imp(b,a),lambda a,b:a==b],2)+r"<p>The last two columns match in every row, so the statements are equivalent.</p>"),
 dict(id="d69q5",sec="7D",kind="drill",tech="TF",q=r"Use a truth table to prove De Morgan's law \(\neg(p\vee q)\equiv\neg p\wedge\neg q\).",
  chk=[("simplify_logic(Equivalent(~(p|q),~p&~q))","True")],
  s=TT(["p","q","p\\vee q","\\neg(p\\vee q)","\\neg p","\\neg q","\\neg p\\wedge\\neg q"],
   [V(0),V(1),lambda a,b:a or b,lambda a,b:not(a or b),lambda a,b:not a,lambda a,b:not b,lambda a,b:(not a) and (not b)],2)+r"<p>Columns 4 and 7 are identical.</p>"),
 dict(id="d69q6",sec="7E",kind="worded",tech="TF",q=r"Decide whether each argument is valid. Justify your answer.",
  parts=[r"If I study, then I pass. I did not pass. Therefore I did not study.",r"If I study, then I pass. I passed. Therefore I studied."],
  chk=[("simplify_logic(((p>>q)&~q)>>~p)","True"),("simplify_logic(((p>>q)&q)>>p)","p|~q")],
  s=r"<p>Let \(p\): I study, \(q\): I pass.</p><p>a The form is \(p\Rightarrow q,\ \neg q\ \therefore\ \neg p\) (modus tollens). The only row with both premises true is \(p=\text F,q=\text F\), where the conclusion is true. \(\boxed{\text{Valid}}\)</p>"+
   r"<p>b The form is \(p\Rightarrow q,\ q\ \therefore\ p\). In the row \(p=\text F,q=\text T\) both premises are true but the conclusion is false. \(\boxed{\text{Invalid}}\) (this is the converse error).</p>"),
 dict(id="d69q7",sec="7F",kind="drill",tech="TF",q=r"A logic circuit outputs \(f=xy+x'z\).",
  parts=[r"Complete a truth table for \(f\).",r"Which gates are needed to build it?",r"For which inputs is \(f=1\)?"],
  s=TT(["x","y","z","f"],[V(0),V(1),V(2),lambda a,b,c:(a and b) or ((not a) and c)],3)+
   r"<p>b One NOT gate (for \(x'\)), two AND gates and one OR gate.</p><p>c \(f=1\) for \((x,y,z)=(1,1,1),(1,1,0),(0,1,1),(0,0,1)\).</p>"),
 dict(id="d69q8",sec="7G",kind="drill",tech="TF",q=r"Use a Karnaugh map to simplify \(f=x'y'z'+x'y'z+xy'z'+xy'z+xyz\).",
  chk=[("simplify_logic((~p&~q&~s)|(~p&~q&s)|(p&~q&~s)|(p&~q&s)|(p&q&s))","~q|(p&s)")],
  s=KM({"000","001","100","101","111"})+r"<p>Columns \(00\) and \(01\) are full in both rows: a block of four giving \(y'\). Pair \(xyz\) with \(xy'z\) to give \(xz\).</p>"+A(r"f&=\boxed{y'+xz}")),
 dict(id="d69q9",sec="Mixed",kind="mc",tech="TF",q=r"The negation of “All students passed the test” is",
  opts=[r"All students failed the test.",r"No student passed the test.",r"At least one student did not pass the test.",r"At least one student passed the test.",r"Most students did not pass the test."],
  s=r"<p>The negation of “for all, \(P\)” is “there exists one with not \(P\)”. \(\boxed{\text{C}}\)</p>"),
 dict(id="d69q10",sec="Mixed",kind="mc",tech="TF",q=r"\(p\Rightarrow q\) is logically equivalent to",
  opts=[r"\(q\Rightarrow p\)",r"\(\neg p\vee q\)",r"\(p\wedge\neg q\)",r"\(\neg p\Rightarrow\neg q\)",r"\(p\vee\neg q\)"],chk=[("simplify_logic(Equivalent(p>>q,~p|q))","True")],
  s=r"<p>\(p\Rightarrow q\) is false only when \(p\) is true and \(q\) is false, which is exactly when \(\neg p\vee q\) is false. \(\boxed{\text{B}}\)</p>"),
 dict(id="d69q11",sec="Mixed",kind="mc",tech="TF",q=r"A truth table for a statement with four variables has how many rows (not counting the heading)?",
  opts=[r"\(4\)",r"\(8\)",r"\(12\)",r"\(16\)",r"\(32\)"],chk=[("2**4","16")],
  s=r"<p>Each variable is T or F: \(2^4=16\). \(\boxed{\text{D}}\)</p>"),
 dict(id="d69q12",sec="Mixed",kind="ext",tech="TF",min=16,q=r"An alarm \(A\) sounds when the system is armed (\(s=1\)) and either the door is open (\(d=1\)) or the window is open (\(w=1\)).",
  parts=[r"Write a Boolean expression for \(A\).",r"For how many of the 8 input combinations does the alarm sound?",r"An engineer builds the circuit as \(sd+sw\). Show this is equivalent, and explain which version uses fewer gates.",r"The owner wants the alarm to also sound whenever the door is open, armed or not. Write and simplify the new expression."],
  chk=[("simplify_logic((s&p)|(s&w))","s&(p|w)"),("simplify_logic(p|(s&w))","p|(s&w)")],
  s=r"<p>a \(\boxed{A=s(d+w)}\)</p><p>b \(s=1\) and not both \(d,w\) are 0: \(4-1=\boxed{3}\) combinations.</p>"+
   r"<p>c</p>"+A(r"sd+sw&=s(d+w)&&\text{distributive law}")+r"<p>\(s(d+w)\) needs one OR and one AND gate; \(sd+sw\) needs two AND gates and one OR gate. The factorised form uses fewer.</p>"+
   r"<p>d</p>"+A(r"A&=d+s(d+w)=d+sd+sw",r"&=d(1+s)+sw=\boxed{d+sw}")),
]))
