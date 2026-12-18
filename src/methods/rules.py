#!/usr/bin/env python3
"""Formula and rules reference (MM12) and the Past exams page (MM13) for Methods: the rules the lessons use, by topic, written fresh.
Each rule names the section it's taught in; the page links it to the first learn lesson with that section.
Writes src/methods/rules.js, which src/build.py appends after drills.js (it adds DATA.rules, no lessons).

Usage: python3 src/methods/rules.py, then python3 src/build.py
"""
import json, os, subprocess

here = os.path.dirname(os.path.abspath(__file__))
SHEET = "https://vcaa.vic.edu.au/assessment/vce/examination-specifications-past-examinations-and-examination-reports/mathematical-methods"

# (topic, [(section, rule name, KaTeX)])
R = [
 ("Derivatives", [
  ("1B", "First principles", r"\(f'(x)=\displaystyle\lim_{h\to0}\frac{f(x+h)-f(x)}{h}\)"),
  ("1C", "Power rule", r"\(\dfrac{d}{dx}\,x^n=nx^{n-1}\)"),
  ("1H", "Exponential", r"\(\dfrac{d}{dx}\,e^{kx}=ke^{kx}\)"),
  ("1H", "Logarithm", r"\(\dfrac{d}{dx}\log_e(kx)=\dfrac1x,\quad\dfrac{d}{dx}\log_e f(x)=\dfrac{f'(x)}{f(x)}\)"),
  ("1I", "Sine and cosine", r"\(\dfrac{d}{dx}\sin(kx)=k\cos(kx),\quad\dfrac{d}{dx}\cos(kx)=-k\sin(kx)\)"),
  ("1I", "Tangent", r"\(\dfrac{d}{dx}\tan(kx)=\dfrac{k}{\cos^2(kx)}\)"),
 ]),
 ("Chain, product and quotient rules", [
  ("1E", "Chain rule", r"\(\dfrac{dy}{dx}=\dfrac{dy}{du}\cdot\dfrac{du}{dx},\quad\big(f(g(x))\big)'=f'(g(x))\,g'(x)\)"),
  ("1F", "Product rule", r"\((uv)'=u'v+uv'\)"),
  ("1G", "Quotient rule", r"\(\left(\dfrac uv\right)'=\dfrac{u'v-uv'}{v^2}\)"),
 ]),
 ("Applications of derivatives", [
  ("2A", "Tangent and normal at x = a", r"\(y-f(a)=f'(a)(x-a),\qquad y-f(a)=-\dfrac{1}{f'(a)}(x-a)\)"),
  ("2B", "Increasing and decreasing", r"\(f'(x)\gt0\Rightarrow f\text{ strictly increasing},\quad f'(x)\lt0\Rightarrow f\text{ strictly decreasing}\)"),
  ("2C", "Stationary points", r"\(f'(a)=0;\ \text{sign of }f'\ {+}\,{-}\text{: max},\ {-}\,{+}\text{: min},\ \text{no change: inflection}\)"),
  ("2D", "Second derivative test", r"\(f'(a)=0,\ f''(a)\lt0\Rightarrow\text{max};\ f''(a)\gt0\Rightarrow\text{min}\)"),
  ("2G", "Absolute extrema on [a, b]", r"\(\text{compare }f\text{ at stationary points in }(a,b)\text{ and at the endpoints }a,\ b\)"),
  ("2H", "Related rates", r"\(\dfrac{dA}{dt}=\dfrac{dA}{dr}\cdot\dfrac{dr}{dt}\)"),
  ("2I", "Linear approximation", r"\(f(a+h)\approx f(a)+hf'(a)\)"),
  ("2I", "Newton's method", r"\(x_{n+1}=x_n-\dfrac{f(x_n)}{f'(x_n)}\)"),
 ]),
 ("Antiderivatives", [
  ("4A", "Powers", r"\(\displaystyle\int x^n\,dx=\frac{x^{n+1}}{n+1}+c,\ n\ne-1\)"),
  ("4B", "Linear inside", r"\(\displaystyle\int(ax+b)^n\,dx=\frac{(ax+b)^{n+1}}{a(n+1)}+c,\ n\ne-1\)"),
  ("4C", "Exponential", r"\(\displaystyle\int e^{kx}\,dx=\frac1ke^{kx}+c\)"),
  ("4C", "Reciprocal", r"\(\displaystyle\int\frac{1}{ax+b}\,dx=\frac1a\log_e(ax+b)+c,\ ax+b\gt0\)"),
  ("4C", "Sine and cosine", r"\(\displaystyle\int\sin(kx)\,dx=-\frac1k\cos(kx)+c,\quad\int\cos(kx)\,dx=\frac1k\sin(kx)+c\)"),
  ("4E", "Integration by recognition", r"\(\text{if }\dfrac{d}{dx}F(x)=f(x)\text{, then }\displaystyle\int f(x)\,dx=F(x)+c\)"),
 ]),
 ("Definite integrals and area", [
  ("5A", "Fundamental theorem", r"\(\displaystyle\int_a^bf(x)\,dx=F(b)-F(a),\ \text{where }F'=f\)"),
  ("5B", "Properties", r"\(\displaystyle\int_a^b kf=k\int_a^bf,\quad\int_a^bf=-\int_b^af,\quad\int_a^bf+\int_b^cf=\int_a^cf\)"),
  ("5C", "Area below the axis", r"\(\text{area}=-\displaystyle\int_a^bf(x)\,dx\ \text{ when }f(x)\le0\text{ on }[a,b]\)"),
  ("5D", "Area between curves", r"\(\displaystyle\int_a^b\big(f(x)-g(x)\big)\,dx,\ \text{ where }f(x)\ge g(x)\)"),
  ("5E", "Trapezium rule", r"\(\displaystyle\int_a^bf\approx\frac h2\big(f(x_0)+2f(x_1)+\dots+2f(x_{n-1})+f(x_n)\big),\ h=\frac{b-a}{n}\)"),
  ("5F", "Average value", r"\(\dfrac{1}{b-a}\displaystyle\int_a^bf(x)\,dx\)"),
  ("5H", "Kinematics", r"\(v=\dfrac{dx}{dt},\quad a=\dfrac{dv}{dt},\quad\text{displacement}=\displaystyle\int_{t_1}^{t_2}v\,dt\)"),
 ]),
 ("Probability", [
  ("6B", "Addition rule", r"\(\Pr(A\cup B)=\Pr(A)+\Pr(B)-\Pr(A\cap B)\)"),
  ("6C", "Conditional probability", r"\(\Pr(A\mid B)=\dfrac{\Pr(A\cap B)}{\Pr(B)}\)"),
  ("6D", "Independence", r"\(A,B\text{ independent}\iff\Pr(A\cap B)=\Pr(A)\Pr(B)\)"),
  ("6F", "Law of total probability", r"\(\Pr(A)=\Pr(A\mid B)\Pr(B)+\Pr(A\mid B')\Pr(B')\)"),
  ("6G", "Selections", r"\(\dbinom nr=\dfrac{n!}{r!\,(n-r)!}\)"),
 ]),
 ("Discrete random variables", [
  ("7B", "Total probability is 1", r"\(\sum\Pr(X=x)=1,\quad0\le\Pr(X=x)\le1\)"),
  ("7C", "Mean", r"\(\mu=\operatorname{E}(X)=\sum x\Pr(X=x)\)"),
  ("7D", "Variance", r"\(\operatorname{Var}(X)=\operatorname{E}\big((X-\mu)^2\big)=\operatorname{E}(X^2)-\mu^2\)"),
  ("7E", "Linear change", r"\(\operatorname{E}(aX+b)=a\operatorname{E}(X)+b,\quad\operatorname{Var}(aX+b)=a^2\operatorname{Var}(X)\)"),
  ("7F", "Binomial", r"\(\Pr(X=x)=\dbinom nx p^x(1-p)^{n-x},\ x=0,1,\dots,n\)"),
  ("7G", "Binomial mean and variance", r"\(\operatorname{E}(X)=np,\quad\operatorname{Var}(X)=np(1-p)\)"),
 ]),
 ("Continuous random variables and the normal", [
  ("8A", "Density function", r"\(f(x)\ge0,\quad\displaystyle\int_{-\infty}^{\infty}f(x)\,dx=1\)"),
  ("8B", "Probability", r"\(\Pr(a\lt X\lt b)=\displaystyle\int_a^bf(x)\,dx\)"),
  ("8C", "Mean and variance", r"\(\operatorname{E}(X)=\displaystyle\int xf(x)\,dx,\quad\operatorname{Var}(X)=\int x^2f(x)\,dx-\mu^2\)"),
  ("8D", "Median", r"\(\displaystyle\int_{-\infty}^{m}f(x)\,dx=\frac12\)"),
  ("9A", "68-95-99.7 rule", r"\(\Pr(\mu-k\sigma\lt X\lt\mu+k\sigma)\approx0.68,\ 0.95,\ 0.997\ \text{ for }k=1,2,3\)"),
  ("9B", "Standardising", r"\(Z=\dfrac{X-\mu}{\sigma}\sim\mathrm N(0,1)\)"),
 ]),
 ("Sampling and confidence intervals", [
  ("10A", "Sample proportion", r"\(\hat P=\dfrac Xn\)"),
  ("10C", "Mean and spread of the sample proportion", r"\(\operatorname{E}(\hat P)=p,\quad\operatorname{sd}(\hat P)=\sqrt{\dfrac{p(1-p)}{n}}\)"),
  ("10D", "Approximate 95% confidence interval", r"\(\left(\hat p-1.96\sqrt{\dfrac{\hat p(1-\hat p)}{n}},\ \hat p+1.96\sqrt{\dfrac{\hat p(1-\hat p)}{n}}\right)\)"),
  ("10E", "Margin of error", r"\(M=z\sqrt{\dfrac{\hat p(1-\hat p)}{n}}\)"),
 ]),
 ("Lines, domain and range", [
  ("11A", "Perpendicular gradients", r"\(m_1m_2=-1\)"),
  ("11A", "Midpoint and distance", r"\(\left(\tfrac{x_1+x_2}{2},\tfrac{y_1+y_2}{2}\right),\quad\sqrt{(x_2-x_1)^2+(y_2-y_1)^2}\)"),
  ("11B", "Maximal domain", r"\(\text{denominator}\ne0,\quad\sqrt{u}:\ u\ge0,\quad\log_e u:\ u\gt0\)"),
 ]),
]

# Past exams page (MM13): links only, no copied content. Every link was opened and checked on 18 Dec 2026.
EXAMS = dict(
 links=[
  (SHEET, "VCAA Mathematical Methods: past examinations and examination reports",
   "Every Exam 1 (tech-free) and Exam 2 (CAS) since 2006, with the assessment report for each year: read the report after you mark a paper, it says where most students lost marks."),
  ("https://vcaa.vic.edu.au/sites/default/files/Documents/exams/mathematics/mathmethods1-formula-w.pdf", "Exam 1 formula sheet (PDF)", "What you get in the tech-free exam."),
  ("https://vcaa.vic.edu.au/sites/default/files/Documents/exams/mathematics/mathmethods2-formula-w.pdf", "Exam 2 formula sheet (PDF)", "What you get in the CAS exam."),
 ],
 tips=r"""Use papers from 2023 on first: they match the current study design. Older papers are still good practice, but skip
questions on topics that left the course. Do a paper under exam conditions, mark it with the report open, and tick off the
question types below as you meet them.""",
 parts={
  1: "Exam 1 short-answer questions that ask you to differentiate with the chain, product or quotient rule, often then evaluate at a point. Exam 2 multiple choice on derivatives of composite functions.",
  2: "Tangent and normal equations, stationary points and their nature, and an extended Exam 2 question that ends in optimisation (maximise an area, volume or profit). Reports often note missing domain restrictions on the answer.",
  3: "Hybrid functions asked to be continuous or smooth at a join, sketching f' from the graph of f, and families of functions with a parameter (for which values of k ...).",
  4: "Exam 1 antiderivatives with a condition to find c, and 'differentiate ..., hence find the antiderivative of ...' questions.",
  5: "Area between curves (find the intersections first), average value, the trapezium rule, and exact definite integrals in Exam 1.",
  6: "Conditional probability from tables or tree diagrams, and independence checks. Usually short Exam 1 questions with fractions.",
  7: "Discrete distribution tables (find k, then mean and variance) and binomial questions: 'at least one', finding n, and conditional binomial probabilities.",
  8: "Probability density functions: find k so the area is 1, then probabilities, mean, median and percentiles by integration. A common Exam 1 extended question.",
  9: "Normal distribution in Exam 2: probabilities with CAS, inverse normal to find μ or σ, and the 68-95-99.7 rule in multiple choice.",
  10: "Sample proportions and approximate confidence intervals, interpreting a confidence interval, and how the margin of error changes with n.",
  11: "Exam 1 differentiation questions: the Orientation Test draws on the same skills, so Exam 1 papers are the best extra practice.",
 })

# first learn lesson for each section, from the built Methods data (generated lessons + Part 11)
js = ''.join(open(os.path.join(here, f)).read() + '\n' for f in ('data.js', 'testprep.js'))
js += 'const f={};for(const d of DATA.days)if(d.type==="learn")for(const s of d.secs)if(!(s in f))f[s]=d.d;console.log(JSON.stringify(f));'
first = json.loads(subprocess.run(['node', '-'], input=js, capture_output=True, text=True, check=True).stdout)

rules = []
for topic, rs in R:
    for sec, name, tex in rs:
        assert sec in first, f'rule {name}: no learn lesson teaches {sec}'
        assert '<' not in tex and '>' not in tex, f'rule {name}: use \\lt and \\gt'
    rules.append(dict(t=topic, r=[dict(n=name, f=tex, sec=sec, d=first[sec]) for sec, name, tex in rs]))

out = ('// Generated by src/methods/rules.py: do not edit by hand.\n'
       f'DATA.rules={json.dumps(rules, ensure_ascii=False)};\nDATA.rulesLink={json.dumps(SHEET)};\n'
       f'DATA.exams={json.dumps(EXAMS, ensure_ascii=False)};\n')
open(os.path.join(here, 'rules.js'), 'w', encoding='utf-8').write(out)
print(f'rules.js: {sum(len(g["r"]) for g in rules)} rules in {len(rules)} topics')
