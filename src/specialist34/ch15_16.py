# Specialist 3&4 lessons 46-53: linear combinations of random variables, the sample mean, statistical inference.
# Same conventions as ch01_03.py. Normal probabilities are checked with erf: Pr(Z < z) = (1 + erf(z/sqrt 2))/2.
from ch01_03 import A, P, CAS

W = {}
def Phi(z):
    """chk source for Pr(Z < z), Z standard normal."""
    return f"((1+erf(({z})/sqrt(2)))/2)"
def zq(p):
    """chk source for the z with Pr(Z < z) = p."""
    return f"(sqrt(2)*erfinv(2*({p})-1))"

# ---------------- Lesson 46: Linear functions and combinations of random variables ----------------
W[46] = dict(
summary=r"""
<ul>
<li><b>Linear function</b> (15A): \(\mathrm E(aX+b)=a\mathrm E(X)+b\), \(\mathrm{Var}(aX+b)=a^2\mathrm{Var}(X)\), \(\mathrm{sd}(aX+b)=|a|\,\mathrm{sd}(X)\).</li>
<li><b>Linear combination</b> (15B): \(\mathrm E(aX\pm bY)=a\mathrm E(X)\pm b\mathrm E(Y)\) always. For <i>independent</i> \(X,Y\): \(\mathrm{Var}(aX\pm bY)=a^2\mathrm{Var}(X)+b^2\mathrm{Var}(Y)\) (variances add, even for a difference).</li>
<li><b>Sum of copies versus multiple</b>: \(X_1+X_2+\dots+X_n\) (independent copies) has variance \(n\sigma^2\); \(nX\) has variance \(n^2\sigma^2\).</li>
<li><b>Normal</b> (15C): a linear combination of independent normal variables is normal, so find its mean and variance and standardise.</li>
</ul>""",
examples=[
 dict(q=r"\(X\sim N(50,4^2)\) and \(Y\sim N(30,3^2)\) are independent. Find the distribution of \(X-Y\) and \(\Pr(X\gt Y)\).",
      s=A(r"X-Y&\sim N(20,\ 16+9)=N(20,5^2)",r"\Pr(X-Y\gt0)&=\Pr(Z\gt-4)\approx\boxed{1.0000}")),
 dict(q=r"\(X\) has mean 10 and variance 4. Find \(\mathrm E(3X-5)\) and \(\mathrm{sd}(3X-5)\).",
      s=A(r"\mathrm E&=30-5=\boxed{25},\quad\mathrm{sd}=3\times2=\boxed{6}")),
],
qs=[
 dict(id="d46q1",sec="15A",kind="drill",tech="TF",q=r"\(X\) has mean \(8\) and variance \(9\). Find the mean and standard deviation of each.",
  parts=[r"\(2X+1\)", r"\(5-X\)", r"\(\dfrac{X-8}{3}\)"],
  chk=[("2*8+1","17"),("sqrt(4*9)","6"),("5-8","-3"),("sqrt(9)","3"),("(8-8)/Integer(3)","0"),("sqrt(Rational(9,9))","1")],
  s=P("a")+A(r"&\boxed{17,\ 6}")+P("b")+A(r"&\boxed{-3,\ 3}")+P("c")+A(r"&\boxed{0,\ 1}\ \text{(standardised)}")),
 dict(id="d46q2",sec="15A",kind="worded",tech="TF",q=r"Temperatures in a city have mean \(20^\circ\)C and standard deviation \(5^\circ\)C. Find the mean and standard deviation in Fahrenheit, where \(F=\tfrac95C+32\).",
  chk=[("Rational(9,5)*20+32","68"),("Rational(9,5)*5","9")],
  s=A(r"\mathrm E(F)&=\tfrac95(20)+32=\boxed{68^\circ\text{F}}",r"\mathrm{sd}(F)&=\tfrac95(5)=\boxed{9^\circ\text{F}}")),
 dict(id="d46q3",sec="15B",kind="worded",tech="TF",q=r"\(X\) and \(Y\) are independent with \(\mathrm E(X)=4\), \(\mathrm{Var}(X)=2\), \(\mathrm E(Y)=7\), \(\mathrm{Var}(Y)=3\). Find the mean and variance of \(3X-2Y\).",
  chk=[("3*4-2*7","-2"),("9*2+4*3","30")],
  s=A(r"\mathrm E&=12-14=\boxed{-2}",r"\mathrm{Var}&=9(2)+4(3)=\boxed{30}")),
 dict(id="d46q4",sec="15B",kind="worded",tech="TF",q=r"A die is rolled. Compare the variance of the sum of two independent rolls with the variance of twice one roll. (One roll has variance \(\tfrac{35}{12}\).)",
  chk=[("2*Rational(35,12)","Rational(35,6)"),("4*Rational(35,12)","Rational(35,3)")],
  s=A(r"\mathrm{Var}(X_1+X_2)&=\tfrac{35}{12}+\tfrac{35}{12}=\boxed{\tfrac{35}6}",r"\mathrm{Var}(2X)&=4\times\tfrac{35}{12}=\boxed{\tfrac{35}3}")+P(r"Both have mean 7, but doubling one roll spreads the results twice as much (in variance) as adding two.")),
 dict(id="d46q5",sec="15B",kind="worded",tech="TF",q=r"An apple's mass has mean 150 g and sd 10 g. A bag holds 6 independent apples and weighs 20 g empty (no variation). Find the mean and sd of the total mass.",
  chk=[("6*150+20","920"),("sqrt(6*100)","10*sqrt(6)")],
  s=A(r"\mathrm E&=6(150)+20=\boxed{920\text{ g}}",r"\mathrm{sd}&=\sqrt{6\times10^2}=\boxed{10\sqrt6\approx24.5\text{ g}}")),
 dict(id="d46q6",sec="15C",kind="worded",tech="CAS",q=r"Men's heights are \(N(178,7^2)\) cm and women's \(N(165,6^2)\) cm. A man and a woman are chosen independently. Find the probability the man is taller, correct to four decimal places.",
  chk=[(Phi("13/sqrt(85)")+".evalf()","0.9207")],
  s=A(r"M-W&\sim N(13,\ 49+36)=N(13,85)",r"\Pr(M-W\gt0)&=\Pr\left(Z\gt\tfrac{-13}{\sqrt{85}}\right)\approx\boxed{0.9207}")+CAS("normCdf(0,∞,13,√85)", "normCDf(0,∞,√85,13)")),
 dict(id="d46q7",sec="15C",kind="worded",tech="CAS",q=r"Bolts have length \(N(50,0.2^2)\) mm and fit into nuts of depth \(N(50.5,0.3^2)\) mm. Find the probability a randomly chosen bolt is longer than the nut is deep, correct to four decimal places.",
  chk=[(Phi("-0.5/sqrt(0.13)")+".evalf()","0.0828")],
  s=A(r"B-D&\sim N(-0.5,\ 0.04+0.09)=N(-0.5,0.13)",r"\Pr(B-D\gt0)&=\Pr\left(Z\gt\tfrac{0.5}{\sqrt{0.13}}\right)\approx\boxed{0.0828}")),
 dict(id="d46q8",sec="15C",kind="worded",tech="CAS",q=r"A lift's maximum load is 1000 kg. Adults' masses are \(N(80,12^2)\) kg. Find the probability that 12 randomly chosen adults overload it, correct to four decimal places.",
  chk=[("sqrt(12*144)","24*sqrt(3)"),("1-"+Phi("(1000-960)/(24*sqrt(3))")+".evalf()","0.1680")],
  s=A(r"T&\sim N(12\times80,\ 12\times144)=N(960,1728)",r"\Pr(T\gt1000)&=\Pr\left(Z\gt\tfrac{40}{41.57}\right)\approx\boxed{0.1680}")+CAS("normCdf(1000,∞,960,√1728)")),
])

# ---------------- Lesson 47: The sample mean ----------------
W[47] = dict(
summary=r"""
<ul>
<li><b>Sample mean</b> (15D, 15F): for a random sample of size \(n\) from a population with mean \(\mu\) and sd \(\sigma\), \(\bar X=\frac1n(X_1+\dots+X_n)\) has \(\mathrm E(\bar X)=\mu\) and \(\mathrm{sd}(\bar X)=\dfrac{\sigma}{\sqrt n}\).</li>
<li>If the population is normal, \(\bar X\) is exactly normal. Otherwise, for large \(n\) (say \(n\ge30\)), \(\bar X\) is approximately normal (central limit theorem).</li>
<li><b>Simulation</b> (15E): repeated samples give a spread of \(\bar x\) values; the larger \(n\), the narrower it is. Quadrupling \(n\) halves \(\mathrm{sd}(\bar X)\).</li>
<li>Don't confuse \(\sigma\) (spread of single values) with \(\sigma/\sqrt n\) (spread of sample means).</li>
</ul>""",
examples=[
 dict(q=r"\(X\sim N(100,15^2)\). For samples of 25, find \(\Pr(\bar X\gt106)\).",
      s=A(r"\bar X&\sim N\left(100,\ 3^2\right)",r"\Pr(\bar X\gt106)&=\Pr(Z\gt2)\approx\boxed{0.0228}")),
 dict(q=r"How large a sample makes \(\mathrm{sd}(\bar X)=1\) when \(\sigma=6\)?",
      s=A(r"\frac{6}{\sqrt n}&=1\Rightarrow\boxed{n=36}")),
],
qs=[
 dict(id="d47q1",sec="15D",kind="drill",tech="TF",q=r"A population has mean \(\mu\) and sd \(\sigma\). State the mean and sd of \(\bar X\).",
  parts=[r"\(\mu=40,\ \sigma=10,\ n=25\)", r"\(\mu=3.2,\ \sigma=0.6,\ n=36\)", r"\(\mu=0,\ \sigma=1,\ n=100\)"],
  chk=[("10/sqrt(25)","2"),("Rational(6,10)/sqrt(36)","0.1"),("1/sqrt(100)","0.1")],
  s=P("a")+A(r"&\boxed{40,\ 2}")+P("b")+A(r"&\boxed{3.2,\ 0.1}")+P("c")+A(r"&\boxed{0,\ 0.1}")),
 dict(id="d47q2",sec="15D",kind="worded",tech="CAS",q=r"Packets of rice have mass \(N(1000,20^2)\) g. Find the probability that the mean mass of 16 packets is below 990 g, correct to four decimal places.",
  chk=[(Phi("-2")+".evalf()","0.0228")],
  s=A(r"\bar X&\sim N(1000,5^2)",r"\Pr(\bar X\lt990)&=\Pr(Z\lt-2)\approx\boxed{0.0228}")),
 dict(id="d47q3",sec="15D",kind="worded",tech="CAS",q=r"For the rice packets in the previous question, compare \(\Pr(X\lt990)\) for one packet with your answer there. Explain the difference.",
  chk=[(Phi("-0.5")+".evalf()","0.3085")],
  s=A(r"\Pr(X\lt990)&=\Pr(Z\lt-0.5)\approx\boxed{0.3085}")+P(r"Single packets often fall 10 g short; the mean of 16 rarely does, since \(\mathrm{sd}(\bar X)=5\) is a quarter of \(\sigma\).")),
 dict(id="d47q4",sec="15F",kind="worded",tech="CAS",q=r"Waiting times at a clinic have mean 12 minutes and sd 8 minutes (not normal: skewed right). For a random sample of 64 patients, find approximately the probability the mean wait exceeds 13.5 minutes, correct to four decimal places.",
  chk=[("8/sqrt(64)","1"),("1-"+Phi("1.5")+".evalf()","0.0668")],
  s=A(r"\bar X&\approx N(12,1^2)\ \text{(central limit theorem, }n=64)",r"\Pr(\bar X\gt13.5)&=\Pr(Z\gt1.5)\approx\boxed{0.0668}")),
 dict(id="d47q5",sec="15F",kind="worded",tech="TF",q=r"The sd of a sample mean is 4 when \(n=25\). What is it when \(n=100\)? What sample size would give sd 1?",
  chk=[("20/sqrt(100)","2"),("solve(20/sqrt(n)-1,n)","[400]")],
  s=A(r"\sigma&=4\sqrt{25}=20",r"n=100:&\ \tfrac{20}{10}=\boxed{2};\quad\tfrac{20}{\sqrt n}=1\Rightarrow\boxed{n=400}")),
 dict(id="d47q6",sec="15F",kind="worded",tech="CAS",q=r"\(X\sim N(70,9^2)\). Find \(c\) so that \(\Pr(\bar X\lt c)=0.95\) for samples of size 36, correct to two decimal places.",
  chk=[("70+1.5*"+zq("0.95")+".evalf()","72.47")],
  s=A(r"\bar X&\sim N(70,1.5^2)",r"c&=70+1.5\times1.6449\approx\boxed{72.47}")+CAS("invNorm(0.95,70,1.5)", "invNormCDf(\"L\",0.95,1.5,70)")),
 dict(id="d47q7",sec="15E",kind="worded",tech="TF",q=r"A class simulates 500 samples of size 9 from \(N(60,12^2)\) and draws a histogram of the sample means. Describe its expected centre, spread and shape, and say what changes with samples of size 36.",
  chk=[("12/sqrt(9)","4"),("12/sqrt(36)","2")],
  s=P(r"Centred at about \(60\), sd about \(\frac{12}{3}=\boxed{4}\), bell-shaped (normal, since the population is). With \(n=36\): same centre, sd about \(\boxed{2}\), so the histogram is half as wide.")),
 dict(id="d47q8",sec="15F",kind="worded",tech="CAS",q=r"Light bulbs last a mean of 800 hours with sd 60 hours. How large must a sample be so that the probability the sample mean is within 10 hours of 800 is at least 0.95?",
  chk=[("ceiling((Rational(196,100)*60/10)**2)","139")],
  s=A(r"\Pr\left(|Z|\lt\tfrac{10\sqrt n}{60}\right)&\ge0.95\Rightarrow\frac{10\sqrt n}{60}\ge1.96",r"\sqrt n&\ge11.76\Rightarrow n\ge138.3",r"&\boxed{n=139}")),
])

# ---------------- Lesson 48: Chapter 15 review ----------------
W[48] = dict(
summary=r"""<p>Checklist: \(\mathrm E\) and \(\mathrm{Var}\) of \(aX+b\); sums and differences of independent variables (variances add); sums of copies versus multiples; linear combinations of normals; the distribution of \(\bar X\) and the central limit theorem. Questions marked CAS expect a calculator.</p>""",
examples=[],
qs=[
 dict(id="d48q1",sec="15A",kind="mc",tech="TF",q=r"If \(\mathrm{Var}(X)=5\), then \(\mathrm{Var}(3-2X)\) is",
  opts=[r"\(-7\)",r"\(7\)",r"\(10\)",r"\(20\)",r"\(23\)"],chk=[("4*5","20")],
  s=P(r"\((-2)^2\times5=20\). \(\boxed{\text{D}}\)")),
 dict(id="d48q2",sec="15B",kind="mc",tech="TF",q=r"\(X\) and \(Y\) are independent, each with sd 3. The sd of \(X-Y\) is",
  opts=[r"\(0\)",r"\(3\)",r"\(3\sqrt2\)",r"\(6\)",r"\(18\)"],chk=[("sqrt(9+9)","3*sqrt(2)")],
  s=P(r"\(\sqrt{9+9}\). \(\boxed{\text{C}}\)")),
 dict(id="d48q3",sec="15B",kind="mc",tech="TF",q=r"\(X_1,\dots,X_4\) are independent with variance 2. \(\mathrm{Var}(X_1+X_2+X_3+X_4)\) and \(\mathrm{Var}(4X_1)\) are respectively",
  opts=[r"\(8,\ 8\)",r"\(8,\ 32\)",r"\(32,\ 8\)",r"\(32,\ 32\)",r"\(4,\ 16\)"],chk=[("4*2","8"),("16*2","32")],
  s=P(r"\(\boxed{\text{B}}\)")),
 dict(id="d48q4",sec="15D",kind="mc",tech="TF",q=r"Samples of size 49 are taken from a population with \(\sigma=14\). The sd of \(\bar X\) is",
  opts=[r"\(\frac27\)",r"\(2\)",r"\(\sqrt{14}\)",r"\(7\)",r"\(14\)"],chk=[("14/sqrt(49)","2")],
  s=P(r"\(\boxed{\text{B}}\)")),
 dict(id="d48q5",sec="15F",kind="mc",tech="TF",q=r"To halve the standard deviation of a sample mean, the sample size must be multiplied by",
  opts=[r"\(\frac12\)",r"\(\sqrt2\)",r"\(2\)",r"\(4\)",r"\(8\)"],chk=[("1/sqrt(4)","Rational(1,2)")],
  s=P(r"\(\boxed{\text{D}}\)")),
 dict(id="d48q6",sec="15C",kind="mc",tech="CAS",q=r"\(X\sim N(10,3^2)\), \(Y\sim N(8,4^2)\) independent. \(\Pr(X+Y\gt25)\) is closest to",
  opts=[r"\(0.0808\)",r"\(0.1151\)",r"\(0.1587\)",r"\(0.2743\)",r"\(0.5\)"],chk=[("1-"+Phi("1.4")+".evalf()","0.0808")],
  s=P(r"\(X+Y\sim N(18,5^2)\); \(\Pr(Z\gt1.4)\approx0.0808\). \(\boxed{\text{A}}\)")),
 dict(id="d48q7",sec="15C",kind="ext",tech="CAS",min=20,q=r"A cafe's coffee shots are \(N(30,2^2)\) mL and the milk added is \(N(170,8^2)\) mL, independently. Cups hold 210 mL.",
  parts=[r"Find the distribution of the volume \(V\) of a latte (one shot plus milk).", r"Find the probability a latte overflows, correct to four decimal places.", r"A double-shot latte has two independent shots plus milk. Find the probability it overflows, correct to four decimal places.", r"Explain why using \(2S\) instead of \(S_1+S_2\) for the double shot would give the wrong variance."],
  chk=[("4+64","68"),("1-"+Phi("10/sqrt(68)")+".evalf()","0.1126"),("1-"+Phi("(210-230)/sqrt(72)")+".evalf()","0.9908")],
  s=P("a")+A(r"&\boxed{V\sim N(200,68)}")+
    P("b")+A(r"\Pr(V\gt210)&=\Pr\left(Z\gt\tfrac{10}{\sqrt{68}}\right)\approx\boxed{0.1126}")+
    P("c")+A(r"D&\sim N(230,\ 4+4+64)=N(230,72)",r"\Pr(D\gt210)&=\Pr\left(Z\gt\tfrac{-20}{\sqrt{72}}\right)\approx\boxed{0.9908}")+
    P("d")+P(r"\(\mathrm{Var}(2S)=4\times4=16\) assumes both shots are identical; independent shots give \(4+4=8\).")),
 dict(id="d48q8",sec="15F",kind="ext",tech="CAS",min=20,q=r"Battery lifetimes have mean 40 hours and sd 5 hours.",
  parts=[r"Find the mean and sd of the mean lifetime \(\bar X\) of 25 batteries.", r"Assuming lifetimes are normal, find \(\Pr(\bar X\lt38)\), correct to four decimal places.", r"Find the probability that the total lifetime of 25 batteries exceeds 1050 hours, correct to four decimal places.", r"Find the smallest sample size for which \(\Pr(\bar X\lt39)\lt0.01\)."],
  chk=[("5/sqrt(25)","1"),(Phi("-2")+".evalf()","0.0228"),("1-"+Phi("(1050-1000)/25")+".evalf()","0.0228"),("ceiling((5*"+zq("0.99")+")**2)","136")],
  s=P("a")+A(r"&\boxed{40,\ 1}")+
    P("b")+A(r"\Pr(Z\lt-2)&\approx\boxed{0.0228}")+
    P("c")+A(r"T&\sim N(1000,\ 25\times25)=N(1000,25^2),\quad\Pr(Z\gt2)\approx\boxed{0.0228}")+P(r"Same event as \(\bar X\gt42\).")+
    P("d")+A(r"\frac{-1}{5/\sqrt n}&\lt-2.3263\Rightarrow\sqrt n\gt11.63\Rightarrow n\gt135.3",r"&\boxed{n=136}")),
])

# ---------------- Lesson 49: Confidence intervals and hypothesis tests for a mean ----------------
W[49] = dict(
summary=r"""
<ul>
<li><b>Approximate confidence interval</b> (16A) for \(\mu\): \(\left(\bar x-z\frac{\sigma}{\sqrt n},\ \bar x+z\frac{\sigma}{\sqrt n}\right)\), with \(z=1.96\) for 95% (\(1.6449\) for 90%, \(2.5758\) for 99%). If \(\sigma\) is unknown and \(n\) is large, use the sample sd \(s\).</li>
<li>Meaning: in repeated sampling, about 95% of such intervals contain \(\mu\). A particular interval either does or doesn't.</li>
<li>Width \(=2z\frac{\sigma}{\sqrt n}\): wider for more confidence, narrower for larger \(n\).</li>
<li><b>Hypothesis test</b> (16B): \(H_0:\mu=\mu_0\) versus \(H_1:\mu\gt\mu_0\) (or \(\lt\), or \(\ne\)). Assuming \(H_0\), \(\bar X\sim N\left(\mu_0,\frac{\sigma^2}{n}\right)\). The <b>p-value</b> is the probability of a sample mean at least as extreme as the one observed. Reject \(H_0\) if \(p\lt\alpha\) (usually \(0.05\)).</li>
</ul>""",
examples=[
 dict(q=r"A sample of 64 has \(\bar x=52\); \(\sigma=8\). Find a 95% confidence interval for \(\mu\).",
      s=A(r"52\pm1.96\times\tfrac88&=52\pm1.96",r"&\boxed{(50.04,\ 53.96)}")),
 dict(q=r"\(H_0:\mu=50\), \(H_1:\mu\gt50\), \(\sigma=8\), \(n=64\), \(\bar x=52\). Find the p-value and conclude at the 5% level.",
      s=A(r"p&=\Pr(\bar X\ge52\mid\mu=50)=\Pr(Z\ge2)\approx0.0228",r"p&\lt0.05:\ \boxed{\text{reject }H_0}")),
],
qs=[
 dict(id="d49q1",sec="16A",kind="drill",tech="CAS",q=r"Find the confidence interval for \(\mu\), correct to two decimal places.",
  parts=[r"95%: \(\bar x=120\), \(\sigma=15\), \(n=36\)", r"90%: \(\bar x=4.8\), \(\sigma=1.2\), \(n=50\)", r"99%: \(\bar x=75\), \(s=10\), \(n=100\)"],
  chk=[("120-Rational(196,100)*15/6","115.1"),("120+Rational(196,100)*15/6","124.9"),("(Rational(48,10)-"+zq("0.95")+"*Rational(12,10)/sqrt(50)).evalf()","4.52"),("(Rational(48,10)+"+zq("0.95")+"*Rational(12,10)/sqrt(50)).evalf()","5.08"),("(75-"+zq("0.995")+").evalf()","72.42"),("(75+"+zq("0.995")+").evalf()","77.58")],
  s=P("a")+A(r"120\pm1.96(2.5)&=\boxed{(115.10,\ 124.90)}")+
    P("b")+A(r"4.8\pm1.6449\times\tfrac{1.2}{\sqrt{50}}&=\boxed{(4.52,\ 5.08)}")+
    P("c")+A(r"75\pm2.5758(1)&=\boxed{(72.42,\ 77.58)}")),
 dict(id="d49q2",sec="16A",kind="worded",tech="TF",q=r"A 95% confidence interval for a mean is \((47.2,\ 52.8)\). Find \(\bar x\), the margin of error, and \(\sigma\) if \(n=49\).",
  chk=[("(Rational(472,10)+Rational(528,10))/2","50"),("(Rational(528,10)-Rational(472,10))/2","2.8"),("Rational(28,10)*7/Rational(196,100)","10")],
  s=A(r"\bar x&=\tfrac{47.2+52.8}2=\boxed{50},\quad E=\boxed{2.8}",r"1.96\frac{\sigma}{7}&=2.8\Rightarrow\boxed{\sigma=10}")),
 dict(id="d49q3",sec="16A",kind="worded",tech="TF",q=r"How large a sample is needed for a 95% confidence interval of width at most 2, if \(\sigma=12\)?",
  chk=[("ceiling((Rational(196,100)*12)**2)","554")],
  s=A(r"1.96\frac{12}{\sqrt n}&\le1\Rightarrow\sqrt n\ge23.52\Rightarrow n\ge553.2",r"&\boxed{n=554}")),
 dict(id="d49q4",sec="16A",kind="worded",tech="TF",q=r"A student says: 'There's a 95% chance that \(\mu\) lies in \((115.1,\ 124.9)\).' Explain what's wrong and give a correct statement.",
  nochk=True,
  s=P(r"\(\mu\) is fixed, so this interval either contains it or doesn't. Correct: if we took many samples and built an interval from each, about \(\boxed{95\%}\) of those intervals would contain \(\mu\).")),
 dict(id="d49q5",sec="16B",kind="worded",tech="CAS",q=r"A machine fills bottles with mean 500 mL and sd 4 mL. After a service, 25 bottles have mean 501.8 mL. Test \(H_0:\mu=500\) against \(H_1:\mu\gt500\) at the 5% level.",
  chk=[("1-"+Phi("1.8/(4/5)")+".evalf()","0.0122")],
  s=A(r"\bar X&\sim N\left(500,\ 0.8^2\right)\text{ under }H_0",r"p&=\Pr(\bar X\ge501.8)=\Pr(Z\ge2.25)\approx0.0122",r"p&\lt0.05:\ \boxed{\text{reject }H_0}")+P(r"There's evidence the mean fill has increased.")+CAS("normCdf(501.8,∞,500,0.8)")),
 dict(id="d49q6",sec="16B",kind="worded",tech="CAS",q=r"A brand claims its batteries last 20 hours on average, with sd 3 hours. A consumer group tests 36 and finds a mean of 19.3 hours. State hypotheses for testing whether the mean is lower than claimed, find the p-value, and conclude at the 5% level.",
  chk=[(Phi("-0.7/0.5")+".evalf()","0.0808")],
  s=A(r"H_0:\mu&=20,\quad H_1:\mu\lt20",r"p&=\Pr(\bar X\le19.3\mid\mu=20)=\Pr(Z\le-1.4)\approx0.0808",r"p&\gt0.05:\ \boxed{\text{don't reject }H_0}")+P(r"Not enough evidence that the mean is lower. That isn't proof the claim is true.")),
 dict(id="d49q7",sec="16B",kind="worded",tech="CAS",q=r"For a test of \(H_0:\mu=60\) against \(H_1:\mu\gt60\) with \(\sigma=10\), \(n=40\), find the smallest sample mean (correct to two decimal places) that leads to rejecting \(H_0\) at the 5% level.",
  chk=[("(60+"+zq("0.95")+"*10/sqrt(40)).evalf()","62.60")],
  s=A(r"\bar x&\ge60+1.6449\times\tfrac{10}{\sqrt{40}}\approx\boxed{62.60}")+CAS("invNorm(0.95,60,10/√40)")),
 dict(id="d49q8",sec="16B",kind="mc",tech="TF",q=r"A test gives p-value \(0.03\). Which statement is correct?",
  opts=[r"\(H_0\) is true with probability \(0.03\)",r"Reject \(H_0\) at the 5% level but not at the 1% level",r"Reject \(H_0\) at the 1% level",r"\(H_1\) is true with probability \(0.97\)",r"Don't reject \(H_0\) at the 5% level"],chk=[("Rational(3,100) < Rational(5,100)","True"),("Rational(3,100) > Rational(1,100)","True")],
  s=P(r"\(0.01\lt0.03\lt0.05\). A p-value is not the probability that a hypothesis is true. \(\boxed{\text{B}}\)")),
])

# ---------------- Lesson 50: Redo flagged + mixed statistics set ----------------
W[50] = dict(
summary=r"""<p>Start with the flagged questions listed above: re-attempt each before you look at the solution. Then do the new mixed set below.</p>""",
examples=[],
qs=[
 dict(id="d50q1",sec="15B",kind="worded",tech="TF",q=r"\(X\) and \(Y\) are independent with sd 2 and 5. Find \(\mathrm{sd}(2X-Y)\).",
  chk=[("sqrt(4*4+25)","sqrt(41)")],
  s=A(r"\mathrm{Var}&=4(4)+25=41,\quad\boxed{\mathrm{sd}=\sqrt{41}}")),
 dict(id="d50q2",sec="15C",kind="worded",tech="CAS",q=r"Exam marks in two parts are independent, \(N(32,5^2)\) and \(N(41,7^2)\). Find the probability that a student's total exceeds 85, correct to four decimal places.",
  chk=[("1-"+Phi("12/sqrt(74)")+".evalf()","0.0815")],
  s=A(r"T&\sim N(73,74)",r"\Pr(T\gt85)&=\Pr\left(Z\gt\tfrac{12}{\sqrt{74}}\right)\approx\boxed{0.0815}")),
 dict(id="d50q3",sec="15F",kind="worded",tech="CAS",q=r"Commute times have mean 35 min and sd 12 min. Find approximately the probability that the mean of 50 commutes is less than 33 min, correct to four decimal places.",
  chk=[(Phi("-2/(12/sqrt(50))")+".evalf()","0.1193")],
  s=A(r"\bar X&\approx N\left(35,\ \left(\tfrac{12}{\sqrt{50}}\right)^2\right)",r"\Pr(\bar X\lt33)&=\Pr(Z\lt-1.1785)\approx\boxed{0.1193}")),
 dict(id="d50q4",sec="16A",kind="worded",tech="CAS",q=r"A sample of 80 students sleep a mean of 7.1 hours with sd 1.2 hours. Find an approximate 95% confidence interval for the mean, correct to two decimal places.",
  chk=[("(Rational(71,10)-Rational(196,100)*Rational(12,10)/sqrt(80)).evalf()","6.84"),("(Rational(71,10)+Rational(196,100)*Rational(12,10)/sqrt(80)).evalf()","7.36")],
  s=A(r"7.1\pm1.96\times\tfrac{1.2}{\sqrt{80}}&=\boxed{(6.84,\ 7.36)}")),
 dict(id="d50q5",sec="16B",kind="worded",tech="CAS",q=r"\(H_0:\mu=12\), \(H_1:\mu\lt12\), \(\sigma=2\), \(n=16\), \(\bar x=11.2\). Find the p-value and conclude at the 5% level.",
  chk=[(Phi("-1.6")+".evalf()","0.0548")],
  s=A(r"p&=\Pr(Z\le\tfrac{11.2-12}{0.5})=\Pr(Z\le-1.6)\approx0.0548",r"p&\gt0.05:\ \boxed{\text{don't reject }H_0}")+P(r"Close, but not significant at 5%.")),
])

# ---------------- Lesson 51: One- and two-tail tests, critical values, errors ----------------
W[51] = dict(
summary=r"""
<ul>
<li><b>One or two tails</b> (16C): use \(H_1:\mu\ne\mu_0\) when a change in either direction matters. Then the p-value is \(2\Pr(\bar X\ge\bar x)\) (or \(2\Pr(\bar X\le\bar x)\)), doubling the tail on the observed side.</li>
<li><b>Critical values</b> (16D): reject \(H_0\) when \(|z|\gt1.96\) (two-tail, 5%) or \(z\gt1.6449\) (one-tail upper, 5%). Equivalently, a two-tail 5% test rejects exactly when \(\mu_0\) lies outside the 95% confidence interval.</li>
<li><b>Errors</b> (16E): type I = rejecting a true \(H_0\) (probability \(\alpha\)); type II = not rejecting a false \(H_0\). To find \(\Pr(\text{type II})\), find the rejection region under \(H_0\), then its complement's probability under the true \(\mu\).</li>
</ul>""",
examples=[
 dict(q=r"\(H_0:\mu=100\), \(H_1:\mu\ne100\), \(\sigma=15\), \(n=36\), \(\bar x=104\). Find the p-value.",
      s=A(r"z&=\frac{4}{2.5}=1.6",r"p&=2\Pr(Z\ge1.6)\approx\boxed{0.1096}")),
 dict(q=r"For \(H_0:\mu=50\) v \(H_1:\mu\gt50\), \(\sigma=5\), \(n=25\), \(\alpha=0.05\), find \(\Pr(\text{type II})\) when in fact \(\mu=52\).",
      s=A(r"\text{reject if }\bar x&\gt50+1.6449(1)=51.645",r"\Pr(\bar X\le51.645\mid\mu=52)&=\Pr(Z\le-0.355)\approx\boxed{0.361}")),
],
qs=[
 dict(id="d51q1",sec="16C",kind="worded",tech="TF",q=r"For each situation, state whether a one-tail or two-tail test fits, and write \(H_1\).",
  parts=[r"A council checks whether a new road has changed average traffic speed from 60 km/h.", r"A teacher checks whether a new method raises mean scores above 70.", r"A factory checks whether bolts are, on average, shorter than the stated 25 mm."],
  nochk=True,
  s=P("a")+A(r"&\boxed{\text{two-tail},\ H_1:\mu\ne60}")+P("b")+A(r"&\boxed{\text{one-tail},\ H_1:\mu\gt70}")+P("c")+A(r"&\boxed{\text{one-tail},\ H_1:\mu\lt25}")),
 dict(id="d51q2",sec="16C",kind="worded",tech="CAS",q=r"Packets are meant to hold 250 g, with \(\sigma=6\) g. A sample of 30 has \(\bar x=247.6\) g. Test \(H_0:\mu=250\) against \(H_1:\mu\ne250\) at the 5% level.",
  chk=[("2*"+Phi("-2.4/(6/sqrt(30))")+".evalf()","0.0285")],
  s=A(r"z&=\frac{-2.4}{6/\sqrt{30}}\approx-2.191",r"p&=2\Pr(Z\le-2.191)\approx0.0285",r"p&\lt0.05:\ \boxed{\text{reject }H_0}")),
 dict(id="d51q3",sec="16D",kind="worded",tech="CAS",q=r"For a two-tail test of \(H_0:\mu=80\) at the 5% level with \(\sigma=12\) and \(n=36\), find the values of \(\bar x\) for which \(H_0\) is rejected.",
  chk=[("80-Rational(196,100)*2","76.08"),("80+Rational(196,100)*2","83.92")],
  s=A(r"\bar x&\lt80-1.96(2)\ \text{or}\ \bar x\gt80+1.96(2)",r"&\boxed{\bar x\lt76.08\ \text{or}\ \bar x\gt83.92}")),
 dict(id="d51q4",sec="16D",kind="worded",tech="TF",q=r"A 95% confidence interval for \(\mu\) is \((41.3,\ 46.9)\). Without further calculation, what would a two-tail 5% test conclude for \(H_0:\mu=40\)? For \(H_0:\mu=45\)?",
  chk=[("Interval(Rational(413,10),Rational(469,10)).contains(40)","False"),("Interval(Rational(413,10),Rational(469,10)).contains(45)","True")],
  s=P(r"\(40\) is outside the interval: \(\boxed{\text{reject}}\). \(45\) is inside: \(\boxed{\text{don't reject}}\).")),
 dict(id="d51q5",sec="16E",kind="worded",tech="TF",q=r"A drug trial tests \(H_0\): the drug has no effect. Describe a type I error and a type II error in context, and say which one a regulator would most want to avoid.",
  nochk=True,
  s=P(r"Type I: concluding the drug works when it doesn't. Type II: concluding it has no effect when it does. A regulator mostly fears type I (approving a useless drug), so it uses a small \(\alpha\) such as \(0.05\) or less.")),
 dict(id="d51q6",sec="16E",kind="worded",tech="CAS",q=r"\(H_0:\mu=200\), \(H_1:\mu\gt200\), \(\sigma=20\), \(n=25\), \(\alpha=0.05\). Find the rejection region, and the probability of a type II error if in fact \(\mu=210\), both correct to three decimal places.",
  chk=[("(200+4*"+zq("0.95")+").evalf()","206.579"),(Phi("(200+4*"+zq("0.95")+"-210)/4")+".evalf()","0.196")],
  s=A(r"\text{reject if }\bar x&\gt200+1.6449(4)\approx\boxed{206.579}",r"\Pr(\bar X\le206.579\mid\mu=210)&=\Pr(Z\le-0.855)\approx\boxed{0.196}")+CAS("invNorm(0.95,200,4) then normCdf(-∞,206.58,210,4)")),
 dict(id="d51q7",sec="16E",kind="worded",tech="TF",q=r"For a fixed sample size, what happens to the probability of a type II error if the significance level is reduced from 5% to 1%? Explain briefly.",
  chk=[("Rational(1,100) < Rational(5,100)","True")],
  s=P(r"It \(\boxed{\text{increases}}\). A smaller \(\alpha\) shrinks the rejection region, so a false \(H_0\) is less likely to be rejected. Only a larger \(n\) lowers both.")),
 dict(id="d51q8",sec="16C",kind="worded",tech="CAS",q=r"A two-tail test at the 1% level of \(H_0:\mu=15\) uses \(\sigma=3\) and \(n=64\), and finds \(\bar x=15.8\). Find the p-value and conclude.",
  chk=[("2*(1-"+Phi("0.8/(3/8)")+").evalf()","0.0329")],
  s=A(r"z&=\frac{0.8}{0.375}\approx2.133",r"p&=2\Pr(Z\ge2.133)\approx0.0329",r"p&\gt0.01:\ \boxed{\text{don't reject }H_0}")+P(r"It would be rejected at 5%: the conclusion depends on \(\alpha\), so fix \(\alpha\) before you look at the data.")),
])

# ---------------- Lesson 52: Chapter 16 review ----------------
W[52] = dict(
summary=r"""<p>Checklist: confidence intervals and their meaning; sample size for a given width; null and alternative hypotheses; p-values for one- and two-tail tests; critical values and rejection regions; type I and type II errors. Questions marked CAS expect a calculator.</p>""",
examples=[],
qs=[
 dict(id="d52q1",sec="16A",kind="mc",tech="TF",q=r"A 95% confidence interval for \(\mu\) from a sample of 100 is \((18.04,\ 21.96)\). The value of \(\sigma\) used was",
  opts=[r"\(1\)",r"\(1.96\)",r"\(5\)",r"\(10\)",r"\(19.6\)"],chk=[("Rational(196,100)/Rational(196,100)*10","10")],
  s=A(r"1.96\frac{\sigma}{10}&=1.96\Rightarrow\sigma=10")+P(r"\(\boxed{\text{D}}\)")),
 dict(id="d52q2",sec="16A",kind="mc",tech="TF",q=r"If the sample size is multiplied by 9 (same \(\sigma\) and confidence), the width of a confidence interval is",
  opts=[r"divided by 9",r"divided by 3",r"unchanged",r"multiplied by 3",r"multiplied by 9"],chk=[("1/sqrt(9)","Rational(1,3)")],
  s=P(r"\(\boxed{\text{B}}\)")),
 dict(id="d52q3",sec="16B",kind="mc",tech="TF",q=r"Under \(H_0:\mu=40\) with \(\sigma=6\) and \(n=36\), the sample mean \(\bar X\) has distribution",
  opts=[r"\(N(40,36)\)",r"\(N(40,6)\)",r"\(N(40,1)\)",r"\(N(40,\tfrac16)\)",r"\(N(6,1)\)"],chk=[("(6/sqrt(36))**2","1")],
  s=P(r"Variance \(\frac{36}{36}=1\). \(\boxed{\text{C}}\)")),
 dict(id="d52q4",sec="16C",kind="mc",tech="CAS",q=r"A two-tail test gives \(z=-1.8\). The p-value is closest to",
  opts=[r"\(0.0359\)",r"\(0.0718\)",r"\(0.4641\)",r"\(0.9282\)",r"\(0.9641\)"],chk=[("2*"+Phi("-1.8")+".evalf()","0.0719")],
  s=P(r"\(2\Pr(Z\le-1.8)\approx0.072\). \(\boxed{\text{B}}\)")),
 dict(id="d52q5",sec="16E",kind="mc",tech="TF",q=r"A type I error occurs when",
  opts=[r"\(H_0\) is rejected but it's true",r"\(H_0\) is not rejected but it's false",r"\(H_1\) is rejected but it's true",r"the p-value is above \(\alpha\)",r"the sample is biased"],nochk=True,
  s=P(r"\(\boxed{\text{A}}\)")),
 dict(id="d52q6",sec="16D",kind="mc",tech="TF",q=r"For a one-tail (upper) test at the 5% level, \(H_0\) is rejected when",
  opts=[r"\(z\gt1.96\)",r"\(z\gt1.6449\)",r"\(|z|\gt1.6449\)",r"\(z\gt2.5758\)",r"\(z\lt-1.6449\)"],chk=[(zq("0.95")+".evalf()","1.6449")],
  s=P(r"\(\boxed{\text{B}}\)")),
 dict(id="d52q7",sec="16B",kind="ext",tech="CAS",min=20,q=r"A health app claims users walk a mean of 8000 steps a day, with sd 1500. A researcher suspects the mean is lower, and records a random sample of 50 users: \(\bar x=7620\).",
  parts=[r"Write suitable hypotheses.", r"Find the p-value, correct to four decimal places, and state the conclusion at the 5% level.", r"Find an approximate 95% confidence interval for the mean, correct to the nearest step.", r"Find the largest sample mean that would lead to rejecting \(H_0\) at the 1% level, correct to the nearest step."],
  chk=[(Phi("-380/(1500/sqrt(50))")+".evalf()","0.0366"),("(7620-Rational(196,100)*1500/sqrt(50)).evalf()","7204.2"),("(7620+Rational(196,100)*1500/sqrt(50)).evalf()","8035.8"),("(8000-"+zq("0.99")+"*1500/sqrt(50)).evalf()","7506.5")],
  s=P("a")+A(r"&\boxed{H_0:\mu=8000,\quad H_1:\mu\lt8000}")+
    P("b")+A(r"p&=\Pr\left(Z\le\frac{-380}{1500/\sqrt{50}}\right)=\Pr(Z\le-1.791)\approx\boxed{0.0366}",r"&\lt0.05:\ \text{reject }H_0")+
    P("c")+A(r"7620\pm1.96\times212.13&=\boxed{(7204,\ 8036)}")+
    P("d")+A(r"\bar x&\lt8000-2.3263\times212.13\approx\boxed{7507}")),
 dict(id="d52q8",sec="16E",kind="ext",tech="CAS",min=20,q=r"A test of \(H_0:\mu=30\) against \(H_1:\mu\gt30\) uses \(\sigma=4\), \(n=16\), \(\alpha=0.05\).",
  parts=[r"Find the rejection region for \(\bar x\), correct to three decimal places.", r"State \(\Pr(\text{type I error})\).", r"If in fact \(\mu=32\), find \(\Pr(\text{type II error})\), correct to three decimal places.", r"Find the smallest \(n\) for which \(\Pr(\text{type II error})\lt0.1\) when \(\mu=32\), still with \(\alpha=0.05\)."],
  chk=[("(30+"+zq("0.95")+").evalf()","31.645"),(Phi("30+"+zq("0.95")+"-32")+".evalf()","0.361"),("ceiling(((("+zq("0.95")+")+("+zq("0.9")+"))*4/2)**2)","35")],
  s=P("a")+A(r"\bar x&\gt30+1.6449(1)\approx\boxed{31.645}")+
    P("b")+A(r"&\boxed{0.05}")+
    P("c")+A(r"\Pr(\bar X\le31.645\mid\mu=32)&=\Pr(Z\le-0.355)\approx\boxed{0.361}")+
    P("d")+A(r"30+1.6449\tfrac4{\sqrt n}&\lt32-1.2816\tfrac4{\sqrt n}",r"\sqrt n&\gt\frac{4(1.6449+1.2816)}{2}=5.853\Rightarrow n\gt34.3",r"&\boxed{n=35}")),
])

# ---------------- Lesson 53: Mixed statistics revision ----------------
W[53] = dict(
summary=r"""<p>Mixed statistics revision across Chapters 15 and 16. Do it without notes, then mark against the solutions and flag what you got wrong.</p>""",
examples=[],
qs=[
 dict(id="d53q1",sec="15A",kind="worded",tech="TF",q=r"A taxi fare is \(F=3.5+2.2D\) dollars for \(D\) km. Trips have mean 8 km and sd 3 km. Find the mean and sd of the fare.",
  chk=[("Rational(35,10)+Rational(22,10)*8","21.1"),("Rational(22,10)*3","6.6")],
  s=A(r"\mathrm E(F)&=3.5+2.2(8)=\boxed{\$21.10},\quad\mathrm{sd}(F)=2.2(3)=\boxed{\$6.60}")),
 dict(id="d53q2",sec="15C",kind="worded",tech="CAS",q=r"A swimmer's 50 m split times are \(N(31.2,0.6^2)\) s, independently for each of four laps. Find the probability her 200 m time is under 2 minutes, correct to four decimal places.",
  chk=[(Phi("(120-124.8)/1.2")+".evalf()","0.0000"),("4*Rational(36,100)","1.44")],
  s=A(r"T&\sim N(124.8,\ 4\times0.36)=N(124.8,1.2^2)",r"\Pr(T\lt120)&=\Pr(Z\lt-4)\approx\boxed{0.0000}")+P(r"Under 2 minutes is essentially impossible on these splits.")),
 dict(id="d53q3",sec="15F",kind="worded",tech="CAS",q=r"Phone screen times have mean 3.4 h and sd 1.5 h. Find approximately the probability that the mean of 60 users is between 3.2 and 3.6 h, correct to four decimal places.",
  chk=[("("+Phi("0.2/(1.5/sqrt(60))")+"-"+Phi("-0.2/(1.5/sqrt(60))")+").evalf()","0.6983")],
  s=A(r"\mathrm{sd}(\bar X)&=\tfrac{1.5}{\sqrt{60}}\approx0.1936",r"\Pr(3.2\lt\bar X\lt3.6)&=\Pr(|Z|\lt1.033)\approx\boxed{0.6983}")),
 dict(id="d53q4",sec="16A",kind="worded",tech="CAS",q=r"A 90% confidence interval for a mean, from \(n=40\) with \(\sigma=5\), is \((21.4,\ c)\). Find \(\bar x\) and \(c\), correct to two decimal places.",
  chk=[("(Rational(214,10)+"+zq("0.95")+"*5/sqrt(40)).evalf()","22.70"),("(Rational(214,10)+2*"+zq("0.95")+"*5/sqrt(40)).evalf()","24.00")],
  s=A(r"E&=1.6449\times\tfrac5{\sqrt{40}}\approx1.300",r"\bar x&=21.4+1.300=\boxed{22.70},\quad c=\boxed{24.00}")),
 dict(id="d53q5",sec="16C",kind="worded",tech="CAS",q=r"Cereal boxes should average 500 g (\(\sigma=8\) g). An inspector samples 40 and finds \(\bar x=497.5\). Carry out a two-tail test at the 5% level, giving the p-value correct to four decimal places.",
  chk=[("2*"+Phi("-2.5/(8/sqrt(40))")+".evalf()","0.0481")],
  s=A(r"H_0:\mu&=500,\ H_1:\mu\ne500",r"z&=\frac{-2.5}{8/\sqrt{40}}\approx-1.976",r"p&=2\Pr(Z\le-1.976)\approx\boxed{0.0481}\lt0.05:\ \text{reject }H_0")),
 dict(id="d53q6",sec="16E",kind="ext",tech="CAS",min=25,q=r"A bakery says its loaves average 680 g with sd 15 g. A buyer will test \(H_0:\mu=680\) against \(H_1:\mu\lt680\) with 25 loaves at the 5% level.",
  parts=[r"Find the critical value of \(\bar x\), correct to two decimal places.", r"The buyer's sample has \(\bar x=675.5\). Find the p-value (four decimal places) and conclude.", r"If the true mean is 672 g, find the probability of a type II error, correct to four decimal places.", r"Explain, in context, what a type II error means here.", r"The bakery's ovens give each loaf a mass \(X\) and a bag adds \(B\sim N(5,1^2)\) g independently. Find the mean and sd of a bagged loaf."],
  chk=[("(680-3*"+zq("0.95")+").evalf()","675.07"),(Phi("-4.5/3")+".evalf()","0.0668"),("1-"+Phi("(680-3*"+zq("0.95")+"-672)/3")+".evalf()","0.1534"),("sqrt(15**2+1)","sqrt(226)")],
  s=P("a")+A(r"680-1.6449(3)&\approx\boxed{675.07}")+
    P("b")+A(r"p&=\Pr(Z\le-1.5)\approx\boxed{0.0668}\gt0.05:\ \text{don't reject }H_0")+
    P("c")+A(r"\Pr(\bar X\ge675.07\mid\mu=672)&=\Pr(Z\ge1.024)\approx\boxed{0.1534}")+
    P("d")+P(r"The loaves really are underweight on average, but the test fails to detect it.")+
    P("e")+A(r"\mathrm E&=685\text{ g},\quad\mathrm{sd}=\sqrt{225+1}=\boxed{\sqrt{226}\approx15.03\text{ g}}")),
])
