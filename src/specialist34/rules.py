# Formulas page and Past exams page for Specialist 3&4, written fresh. build.py reads R, SHEET and EXAMS.
# R: (topic, [(section, rule name, KaTeX)]); each rule links to the first learn lesson that teaches its section.
SHEET = "https://vcaa.vic.edu.au/assessment/vce/examination-specifications-past-examinations-and-examination-reports/specialist-mathematics"

R = [
 ("Logic and proof", [
  ("2A", "Contrapositive", r"\(P\Rightarrow Q\ \text{ is equivalent to }\ \neg Q\Rightarrow\neg P\)"),
  ("2B", "Contradiction", r"\(\text{assume }\neg P,\ \text{derive something false, conclude }P\)"),
  ("2E", "Induction", r"\(P(1)\text{ true, and }P(k)\Rightarrow P(k+1)\ \Rightarrow\ P(n)\text{ true for all }n\in\mathbb N\)"),
 ]),
 ("Circular functions", [
  ("3A", "Reciprocal functions", r"\(\sec x=\dfrac1{\cos x},\quad\operatorname{cosec}x=\dfrac1{\sin x},\quad\cot x=\dfrac{\cos x}{\sin x}\)"),
  ("3A", "Pythagorean identities", r"\(1+\tan^2x=\sec^2x,\quad1+\cot^2x=\operatorname{cosec}^2x\)"),
  ("3B", "Compound angles", r"\(\sin(x\pm y)=\sin x\cos y\pm\cos x\sin y,\quad\cos(x\pm y)=\cos x\cos y\mp\sin x\sin y\)"),
  ("3B", "Double angles", r"\(\sin2x=2\sin x\cos x,\quad\cos2x=2\cos^2x-1=1-2\sin^2x,\quad\tan2x=\dfrac{2\tan x}{1-\tan^2x}\)"),
  ("3D", "Inverse circular ranges", r"\(\sin^{-1}:[-\tfrac\pi2,\tfrac\pi2],\quad\cos^{-1}:[0,\pi],\quad\tan^{-1}:(-\tfrac\pi2,\tfrac\pi2)\)"),
 ]),
 ("Vectors, lines and planes", [
  ("4B", "Scalar product", r"\(\boldsymbol a\cdot\boldsymbol b=a_1b_1+a_2b_2+a_3b_3=|\boldsymbol a||\boldsymbol b|\cos\theta\)"),
  ("4C", "Vector resolute", r"\((\boldsymbol a\cdot\hat{\boldsymbol b})\hat{\boldsymbol b}\ \text{ parallel},\quad\boldsymbol a-(\boldsymbol a\cdot\hat{\boldsymbol b})\hat{\boldsymbol b}\ \text{ perpendicular}\)"),
  ("5B", "Vector product", r"\(|\boldsymbol a\times\boldsymbol b|=|\boldsymbol a||\boldsymbol b|\sin\theta,\ \text{perpendicular to both}\)"),
  ("5A", "Line", r"\(\boldsymbol r=\boldsymbol a+t\boldsymbol d\)"),
  ("5C", "Plane", r"\(\boldsymbol n\cdot\boldsymbol r=\boldsymbol n\cdot\boldsymbol a,\quad ax+by+cz=d\)"),
  ("5D", "Distance from a point to a plane", r"\(\dfrac{|ax_0+by_0+cz_0-d|}{\sqrt{a^2+b^2+c^2}}\)"),
 ]),
 ("Complex numbers", [
  ("6C", "Polar form", r"\(z=r\operatorname{cis}\theta,\quad r=|z|,\ \theta=\operatorname{Arg}z\in(-\pi,\pi]\)"),
  ("6D", "Products and quotients", r"\(z_1z_2=r_1r_2\operatorname{cis}(\theta_1+\theta_2),\quad\dfrac{z_1}{z_2}=\dfrac{r_1}{r_2}\operatorname{cis}(\theta_1-\theta_2)\)"),
  ("6D", "De Moivre", r"\((r\operatorname{cis}\theta)^n=r^n\operatorname{cis}(n\theta)\)"),
  ("6E", "Conjugate root theorem", r"\(\text{real coefficients: }P(z)=0\Rightarrow P(\overline z)=0\)"),
  ("6F", "nth roots", r"\(z^n=r\operatorname{cis}\theta\Rightarrow z=r^{1/n}\operatorname{cis}\dfrac{\theta+2k\pi}{n},\ k=0,\dots,n-1\)"),
 ]),
 ("Differentiation", [
  ("8B", "Inverse function rule", r"\(\dfrac{dy}{dx}=\dfrac{1}{dx/dy}\)"),
  ("8C", "Inverse circular derivatives", r"\(\dfrac{d}{dx}\sin^{-1}\dfrac xa=\dfrac1{\sqrt{a^2-x^2}},\quad\dfrac{d}{dx}\cos^{-1}\dfrac xa=\dfrac{-1}{\sqrt{a^2-x^2}},\quad\dfrac{d}{dx}\tan^{-1}\dfrac xa=\dfrac{a}{a^2+x^2}\)"),
  ("8E", "Point of inflection", r"\(f''\text{ changes sign at the point (usually }f''=0)\)"),
  ("8F", "Related rates", r"\(\dfrac{dy}{dt}=\dfrac{dy}{dx}\cdot\dfrac{dx}{dt}\)"),
 ]),
 ("Integration", [
  ("9B", "Inverse circular forms", r"\(\displaystyle\int\frac{dx}{\sqrt{a^2-x^2}}=\sin^{-1}\frac xa+c,\quad\int\frac{a\,dx}{a^2+x^2}=\tan^{-1}\frac xa+c\)"),
  ("9C", "Substitution", r"\(\displaystyle\int f(g(x))g'(x)\,dx=\int f(u)\,du,\ u=g(x)\)"),
  ("9E", "Powers of sine and cosine", r"\(\sin^2x=\tfrac12(1-\cos2x),\quad\cos^2x=\tfrac12(1+\cos2x)\)"),
  ("9H", "By parts", r"\(\displaystyle\int u\,dv=uv-\int v\,du\)"),
  ("10B", "Area between curves", r"\(\displaystyle\int_a^b(\text{top}-\text{bottom})\,dx\)"),
  ("10D", "Volume of revolution", r"\(\displaystyle V=\pi\int_a^by^2\,dx,\quad V=\pi\int_c^dx^2\,dy\)"),
  ("10E", "Arc length", r"\(\displaystyle s=\int_a^b\sqrt{1+\left(\frac{dy}{dx}\right)^2}dx=\int\sqrt{\dot x^2+\dot y^2}\,dt\)"),
  ("10F", "Surface area", r"\(\displaystyle S=2\pi\int_a^by\sqrt{1+\left(\frac{dy}{dx}\right)^2}dx\)"),
 ]),
 ("Differential equations", [
  ("11C", "Growth and decay", r"\(\dfrac{dy}{dt}=ky\Rightarrow y=y_0e^{kt}\)"),
  ("11E", "Logistic", r"\(\dfrac{dP}{dt}=rP\left(1-\dfrac PK\right)\Rightarrow P=\dfrac{K}{1+Ae^{-rt}}\)"),
  ("11F", "Separation of variables", r"\(\displaystyle\frac{dy}{dx}=f(x)g(y)\Rightarrow\int\frac{dy}{g(y)}=\int f(x)\,dx\)"),
  ("11I", "Euler's method", r"\(x_{n+1}=x_n+h,\quad y_{n+1}=y_n+hf(x_n,y_n)\)"),
 ]),
 ("Kinematics and vector calculus", [
  ("12A", "Rates of change", r"\(v=\dfrac{dx}{dt},\quad a=\dfrac{dv}{dt}=v\dfrac{dv}{dx}=\dfrac{d}{dx}\left(\tfrac12v^2\right)\)"),
  ("12B", "Constant acceleration", r"\(v=u+at,\quad s=ut+\tfrac12at^2,\quad v^2=u^2+2as,\quad s=\tfrac12(u+v)t\)"),
  ("13D", "Motion along a curve", r"\(\boldsymbol v=\dot{\boldsymbol r},\quad\boldsymbol a=\ddot{\boldsymbol r},\quad\text{speed}=|\dot{\boldsymbol r}|\)"),
 ]),
 ("Statistics", [
  ("15A", "Linear function", r"\(\mathrm E(aX+b)=a\mathrm E(X)+b,\quad\mathrm{Var}(aX+b)=a^2\mathrm{Var}(X)\)"),
  ("15B", "Linear combination (independent)", r"\(\mathrm E(aX+bY)=a\mathrm E(X)+b\mathrm E(Y),\quad\mathrm{Var}(aX+bY)=a^2\mathrm{Var}(X)+b^2\mathrm{Var}(Y)\)"),
  ("15D", "Sample mean", r"\(\mathrm E(\bar X)=\mu,\quad\mathrm{sd}(\bar X)=\dfrac{\sigma}{\sqrt n}\)"),
  ("16A", "Confidence interval", r"\(\left(\bar x-z\dfrac{\sigma}{\sqrt n},\ \bar x+z\dfrac{\sigma}{\sqrt n}\right),\quad z=1.96\text{ for }95\%\)"),
  ("16B", "Test statistic", r"\(z=\dfrac{\bar x-\mu_0}{\sigma/\sqrt n}\)"),
 ]),
]

# Past exams page: links only, no copied content. The VCAA Specialist page was found by web search on 18 Dec 2026.
EXAMS = dict(
 links=[
  (SHEET, "VCAA Specialist Mathematics: past examinations and examination reports",
   "Exam 1 (tech-free) and Exam 2 (CAS) papers, the formula sheet under Examination specifications, and an assessment report for each year: read the report after you mark a paper, it says where most students lost marks."),
 ],
 tips=r"""Use papers from 2023 on first: they follow the current study design, which added logic and proof and the sample
mean and hypothesis tests. Older papers are still good practice for calculus, complex numbers and vectors. Do a paper
under exam conditions, mark it with the report open, and tick off the question types below as you meet them.""",
 parts={
  1: "Exam 1 questions on graphs of rational functions and hybrid functions, often the first part of a longer question.",
  2: "Proof questions: induction (sums, divisibility, inequalities), contradiction, and counterexamples. Reports note missing 'assume true for n = k' and conclusion lines.",
  3: "Reciprocal and compound-angle identities in Exam 1, and inverse circular functions with restricted domains.",
  4: "Scalar and vector resolutes, angles between vectors, and linear dependence in multiple choice.",
  5: "Vector and Cartesian equations of lines and planes, intersections, angles and shortest distances in 3D.",
  6: "Polar form and de Moivre in Exam 1, solving polynomial equations with the conjugate root theorem, nth roots, and regions in the complex plane.",
  8: "Implicit differentiation, inverse circular derivatives, related rates and rational function sketches.",
  9: "Exam 1 integrals: substitution, partial fractions, trig powers and by parts, usually with exact answers.",
  10: "Area between curves and volumes of revolution in an extended Exam 2 question; arc length with CAS.",
  11: "Separable DEs, logistic growth, mixing tanks, Euler's method and slope fields.",
  12: "Rectilinear motion with a = v dv/dx and a = f(v); velocity-time graphs in multiple choice.",
  13: "Vector functions: Cartesian path, velocity, speed, collisions and projectile motion.",
  15: "Linear combinations of normal variables and the distribution of the sample mean.",
  16: "Confidence intervals, p-values, one- and two-tail tests, and type I and II errors in Exam 2.",
 })
