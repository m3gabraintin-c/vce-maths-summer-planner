D({d:50,type:"revise",ch:0,secs:[1,2],focus:"Revise differentiation rules and applications: chain, product and quotient rules, tangents, stationary points and optimisation.",est:100,
summary:String.raw`<p><b>Key facts</b></p>
<ul>
<li>\(\frac{d}{dx}x^n=nx^{n-1}\); \(\frac{d}{dx}e^{kx}=ke^{kx}\); \(\frac{d}{dx}\log_e(kx)=\frac1x\); \(\frac{d}{dx}\sin(kx)=k\cos(kx)\); \(\frac{d}{dx}\cos(kx)=-k\sin(kx)\); \(\frac{d}{dx}\tan(kx)=\frac{k}{\cos^2(kx)}\).</li>
<li>Chain: \(\frac{d}{dx}f(g(x))=f'(g(x))g'(x)\). Product: \((uv)'=u'v+uv'\). Quotient: \(\left(\frac uv\right)'=\frac{u'v-uv'}{v^2}\).</li>
<li>Tangent at \(x=a\): \(y-f(a)=f'(a)(x-a)\); normal gradient \(-\frac1{f'(a)}\).</li>
<li>Stationary points: \(f'(x)=0\); classify with a sign table or \(f''\). Inflection: \(f''\) changes sign.</li>
<li>Optimisation: write one-variable function, state the domain, solve \(f'=0\), check endpoints, answer the question.</li>
</ul>
<p>Work the questions below without notes first; then check the summary of any part you got stuck on.</p>`,examples:[],
qs:[{id:"d50q1",sec:"1E",kind:"drill",tech:"TF",q:"Differentiate.",parts:[String.raw`\((3x^2-1)^5\)`,String.raw`\(e^{\sin x}\)`,String.raw`\(\log_e(x^2+4)\)`,String.raw`\(\sqrt{1-2x}\)`],chk:[["D[(3x^2-1)^5,x]","30x(3x^2-1)^4"],["D[Log[x^2+4],x]","2x/(x^2+4)"],["D[Sqrt[1-2x],x]","-1/Sqrt[1-2x]"]],s:String.raw`<p>a. \(30x(3x^2-1)^4\) b. \(\cos x\,e^{\sin x}\) c. \(\dfrac{2x}{x^2+4}\) d. \(-\dfrac1{\sqrt{1-2x}}\)</p>`},
{id:"d50q2",sec:"1F",kind:"drill",tech:"TF",q:"Differentiate.",parts:[String.raw`\(x^2e^{3x}\)`,String.raw`\(x\sin(2x)\)`,String.raw`\(\dfrac{\log_e x}{x}\)`,String.raw`\(\dfrac{x}{x^2+1}\)`],chk:[["D[x^2 E^(3x),x]","E^(3x)(2x+3x^2)"],["D[Log[x]/x,x]","(1-Log[x])/x^2"],["D[x/(x^2+1),x]","(1-x^2)/(x^2+1)^2"]],s:String.raw`<p>a. \(xe^{3x}(2+3x)\) b. \(\sin(2x)+2x\cos(2x)\) c. \(\dfrac{1-\log_e x}{x^2}\) d. \(\dfrac{1-x^2}{(x^2+1)^2}\)</p>`},
{id:"d50q3",sec:"1I",kind:"drill",tech:"TF",q:String.raw`If \(f(x)=\tan(2x)\), find \(f'\left(\frac\pi8\right)\).`,s:String.raw`<p>\(f'(x)=\frac2{\cos^2(2x)}\); \(\cos^2\frac\pi4=\frac12\): \(\boxed{4}\)</p>`},
{id:"d50q4",sec:"2A",kind:"worded",tech:"TF",q:String.raw`Find the equation of the tangent to \(y=xe^{x}\) at \(x=0\), and of the normal at \(x=0\).`,s:String.raw`<p>\(y'=e^x(1+x)\), \(y'(0)=1\). Tangent \(\boxed{y=x}\); normal \(\boxed{y=-x}\).</p>`},
{id:"d50q5",sec:"2C",kind:"worded",tech:"TF",q:String.raw`Find and classify the stationary points of \(f(x)=x^3-6x^2+9x+1\).`,s:String.raw`<p>\(f'=3(x-1)(x-3)\). \(\boxed{(1,5)\text{ local max},\ (3,1)\text{ local min}}\)</p>`},
{id:"d50q6",sec:"2C",kind:"worded",tech:"TF",q:String.raw`Find the stationary point of \(y=xe^{-x}\) and its nature.`,s:String.raw`<p>\(y'=e^{-x}(1-x)=0\Rightarrow x=1\); sign \(+\to-\): \(\boxed{\left(1,\tfrac1e\right)\text{ local max}}\)</p>`},
{id:"d50q7",sec:"2D",kind:"worded",tech:"TF",q:String.raw`Find the point of inflection of \(y=x^3-3x^2+2\).`,s:String.raw`<p>\(y''=6x-6=0\Rightarrow x=1\), and \(y''\) changes sign: \(\boxed{(1,0)}\).</p>`},
{id:"d50q8",sec:"2F",kind:"worded",tech:"TF",q:String.raw`A rectangle has perimeter \(40\) cm. Find the dimensions giving the maximum area.`,s:String.raw`<p>\(A=x(20-x)\), \(A'=20-2x=0\Rightarrow x=10\). A \(\boxed{10\times10}\) square, area 100 cm².</p>`},
{id:"d50q9",sec:"2G",kind:"worded",tech:"TF",q:String.raw`Find the absolute maximum and minimum of \(f(x)=x^3-3x\) on \([0,2]\).`,s:String.raw`<p>\(f'=0\) at \(x=1\): \(f(1)=-2\). Ends: \(f(0)=0\), \(f(2)=2\). Max \(\boxed{2}\) at \(x=2\); min \(\boxed{-2}\) at \(x=1\).</p>`},
{id:"d50q10",sec:"2H",kind:"worded",tech:"TF",q:String.raw`The radius of a circle increases at \(2\) cm/s. Find the rate of increase of the area when \(r=5\).`,s:String.raw`<p>\(\frac{dA}{dt}=2\pi r\frac{dr}{dt}=\boxed{20\pi\text{ cm}^2/\text{s}}\)</p>`},
{id:"d50q11",sec:"1E",kind:"mc",tech:"TF",q:String.raw`The derivative of \(e^{-x^2}\) is`,opts:[String.raw`\(e^{-2x}\)`,String.raw`\(-2xe^{-x^2}\)`,String.raw`\(-x^2e^{-x^2-1}\)`,String.raw`\(2xe^{-x^2}\)`,String.raw`\(-e^{-x^2}\)`],s:String.raw`<p>\(\boxed{\text{B}}\)</p>`},
{id:"d50q12",sec:"2F",kind:"ext",tech:"CAS",min:20,q:String.raw`<b>Extended response (CAS allowed).</b> An open box is made from a \(30\times20\) cm sheet by cutting squares of side \(x\) cm from each corner.`,parts:["Write the volume V(x) and its domain.","Find the value of x giving maximum volume, to two decimal places, and the maximum volume.","Find the values of x for which V is at least 1000 cm³."],chk:[["x/.NMaximize[{x(30-2x)(20-2x),0<x<10},x][[2]]","3.92"],["First[NMaximize[{x(30-2x)(20-2x),0<x<10},x]]","1056.3"]],s:String.raw`\[\begin{aligned}\text{a}\quad&V=x(30-2x)(20-2x),\ 0\lt x\lt10\\\text{b}\quad&V'=0\Rightarrow x=\tfrac{25-5\sqrt7}{3}\approx\boxed{3.92},\ V\approx\boxed{1056.3\text{ cm}^3}\\\text{c}\quad&\boxed{2.93\le x\le5}\ \text{(CAS)}\end{aligned}\]`+MM(String.raw`v[x_] := x (30 - 2 x) (20 - 2 x);
Solve[v'[x] == 0 && 0 < x < 10, x]
NMaximize[{v[x], 0 < x < 10}, x]
NSolve[v[x] == 1000 && 0 < x < 10, x]`)}]});

D({d:51,type:"revise",ch:0,secs:[2,3],focus:"Revise applications of differentiation and further differentiation: graphs of derivatives, hybrid functions, families of functions, and Newton's method.",est:100,
summary:String.raw`<p><b>Key facts</b></p>
<ul>
<li>Graph of \(f'\) from \(f\): stationary points of \(f\) give \(x\)-intercepts of \(f'\); where \(f\) increases, \(f'\gt0\).</li>
<li>A hybrid function is differentiable at a join only if it is continuous there <b>and</b> the left and right gradients agree.</li>
<li>Families: treat the parameter as a constant; find conditions (e.g. number of stationary points) from the discriminant of \(f'(x)=0\).</li>
<li>Linear approximation: \(f(a+h)\approx f(a)+hf'(a)\). Newton's method: \(x_{n+1}=x_n-\dfrac{f(x_n)}{f'(x_n)}\).</li>
</ul>`,examples:[],
qs:[{id:"d51q1",sec:"3A",kind:"worded",tech:"TF",q:String.raw`\(f\) has stationary points at \(x=-1\) (local max) and \(x=2\) (local min) only, and is a cubic. Describe the graph of \(f'\).`,s:String.raw`<p>A positive (upward) parabola with \(x\)-intercepts \(-1\) and \(2\): \(f'\gt0\) for \(x\lt-1\) or \(x\gt2\), \(f'\lt0\) between.</p>`},
{id:"d51q2",sec:"3B",kind:"worded",tech:"TF",q:String.raw`\(f(x)=x^2\) for \(x\le1\) and \(f(x)=ax+b\) for \(x\gt1\). Find \(a,b\) so that \(f\) is differentiable at \(x=1\).`,s:String.raw`<p>Gradient: \(a=2\). Continuity: \(a+b=1\Rightarrow b=-1\). \(\boxed{a=2,\ b=-1}\)</p>`},
{id:"d51q3",sec:"3B",kind:"worded",tech:"TF",q:String.raw`Is \(f(x)=|x-2|\) differentiable at \(x=2\)? Explain.`,s:String.raw`<p>No: continuous, but the left gradient is \(-1\) and the right gradient is \(1\) (a sharp corner).</p>`},
{id:"d51q4",sec:"3C",kind:"worded",tech:"TF",q:String.raw`For what values of \(k\) does \(y=x^3+kx^2+3x\) have two stationary points?`,s:String.raw`<p>\(3x^2+2kx+3=0\) needs \(\Delta=4k^2-36\gt0\): \(\boxed{k\lt-3\text{ or }k\gt3}\)</p>`},
{id:"d51q5",sec:"3C",kind:"worded",tech:"TF",q:String.raw`Show that every curve \(y=e^{x}-ax\) with \(a\gt0\) has exactly one stationary point, and find it.`,s:String.raw`<p>\(e^x=a\Rightarrow x=\log_ea\) (one solution). Point \(\boxed{(\log_ea,\ a-a\log_ea)}\).</p>`},
{id:"d51q6",sec:"2I",kind:"worded",tech:"TF",q:String.raw`Use a linear approximation to estimate \(\sqrt{9.06}\).`,s:String.raw`<p>\(f(x)=\sqrt x\), \(f'(9)=\frac16\): \(3+0.06\cdot\frac16=\boxed{3.01}\)</p>`},
{id:"d51q7",sec:"2I",kind:"worded",tech:"TF",q:String.raw`Apply one step of Newton's method to \(f(x)=x^2-5\) from \(x_0=2\).`,s:String.raw`<p>\(x_1=2-\frac{-1}{4}=\boxed{2.25}\)</p>`},
{id:"d51q8",sec:"3D",kind:"worded",tech:"TF",q:String.raw`Let \(f(x)=x\log_e x\), \(x\gt0\). Find the minimum value of \(f\).`,s:String.raw`<p>\(f'=\log_ex+1=0\Rightarrow x=e^{-1}\); \(f=\boxed{-\tfrac1e}\)</p>`},
{id:"d51q9",sec:"3D",kind:"worded",tech:"TF",q:String.raw`\(f(x)=\sin(2x)+2\cos x\), \(0\le x\le2\pi\). Find the \(x\)-values of the stationary points.`,s:String.raw`<p>\(f'=2\cos2x-2\sin x=2(1-2\sin^2x-\sin x)=-2(2\sin x-1)(\sin x+1)\). \(\sin x=\frac12\) or \(-1\): \(\boxed{x=\frac\pi6,\ \frac{5\pi}6,\ \frac{3\pi}2}\)</p>`},
{id:"d51q10",sec:"3A",kind:"mc",tech:"TF",q:String.raw`If \(f'(x)\lt0\) for \(x\lt3\) and \(f'(x)\gt0\) for \(x\gt3\), then at \(x=3\), \(f\) has`,opts:["a local maximum","a local minimum","a stationary point of inflection","no stationary point","an asymptote"],s:String.raw`<p>\(\boxed{\text{B}}\)</p>`},
{id:"d51q11",sec:"3C",kind:"ext",tech:"CAS",min:20,q:String.raw`<b>Extended response (CAS allowed).</b> Let \(f(x)=x^2e^{-kx}\), \(k\gt0\).`,parts:["Find the coordinates of the stationary points in terms of k.",String.raw`Find \(k\) so that the local maximum lies on the line \(y=x\).`,String.raw`For \(k=1\), find the equation of the tangent at \(x=1\) and where it meets the \(x\)-axis.`],chk:[["D[x^2 E^(-k x),x]","x E^(-k x)(2-k x)"]],s:String.raw`\[\begin{aligned}\text{a}\quad f'&=xe^{-kx}(2-kx):\ (0,0),\ \left(\tfrac2k,\tfrac4{k^2}e^{-2}\right)\\\text{b}\quad\tfrac4{k^2e^2}&=\tfrac2k\Rightarrow\boxed{k=\tfrac2{e^2}}\\\text{c}\quad f(1)&=e^{-1},\ f'(1)=e^{-1}:\ y=\tfrac1ex\Rightarrow\text{meets at }\boxed{(0,0)}\end{aligned}\]`+MM(String.raw`f[x_] := x^2 E^(-k x);
Solve[f'[x] == 0, x]
Solve[f[2/k] == 2/k && k > 0, k]`)}]});

D({d:52,type:"revise",ch:0,secs:[4,5],focus:"Revise integration: antiderivatives, finding constants, recognition, definite integrals, areas, averages and kinematics.",est:100,
summary:String.raw`<p><b>Key facts</b></p>
<ul>
<li>\(\int x^ndx=\frac{x^{n+1}}{n+1}+c\ (n\ne-1)\); \(\int\frac1xdx=\log_e|x|+c\); \(\int e^{kx}dx=\frac1ke^{kx}+c\); \(\int\sin(kx)dx=-\frac1k\cos(kx)+c\); \(\int\cos(kx)dx=\frac1k\sin(kx)+c\); \(\int(ax+b)^ndx=\frac{(ax+b)^{n+1}}{a(n+1)}+c\).</li>
<li>Recognition: if \(\frac{d}{dx}F=f\), then \(\int f=F+c\).</li>
<li>\(\int_a^bf=F(b)-F(a)\). Area: split at \(x\)-intercepts. Between curves: \(\int(\text{top}-\text{bottom})\).</li>
<li>Average value \(\frac1{b-a}\int_a^bf\). Trapezium rule \(\frac h2(f_0+2f_1+\cdots+2f_{n-1}+f_n)\).</li>
<li>Kinematics: displacement \(\int v\,dt\); distance \(\int|v|\,dt\).</li>
</ul>`,examples:[],
qs:[{id:"d52q1",sec:"4C",kind:"drill",tech:"TF",q:"Find.",parts:[String.raw`\(\int\left(e^{2x}+\frac3x\right)dx\)`,String.raw`\(\int\cos\left(\frac x2\right)dx\)`,String.raw`\(\int(2x+1)^{-2}dx\)`,String.raw`\(\int\frac{1}{3x-1}dx\)`],s:String.raw`<p>a. \(\frac12e^{2x}+3\log_e|x|+c\) b. \(2\sin\frac x2+c\) c. \(-\frac1{2(2x+1)}+c\) d. \(\frac13\log_e|3x-1|+c\)</p>`},
{id:"d52q2",sec:"4D",kind:"worded",tech:"TF",q:String.raw`\(f'(x)=\sin x+1\) and \(f(0)=3\). Find \(f(x)\).`,s:String.raw`<p>\(f=-\cos x+x+c\); \(-1+c=3\Rightarrow\boxed{f(x)=-\cos x+x+4}\)</p>`},
{id:"d52q3",sec:"4E",kind:"worded",tech:"TF",q:String.raw`Differentiate \(x\log_e x\) and hence find \(\int\log_ex\,dx\).`,s:String.raw`<p>\(\frac{d}{dx}=\log_ex+1\Rightarrow\int\log_ex\,dx=\boxed{x\log_ex-x+c}\)</p>`},
{id:"d52q4",sec:"5A",kind:"drill",tech:"TF",q:String.raw`Evaluate \(\int_0^{\pi/4}\sec^2x\) written as \(\int_0^{\pi/4}\frac{1}{\cos^2x}dx\), and \(\int_1^4\frac{1}{\sqrt x}dx\).`,s:String.raw`<p>\(\boxed{1}\); \(\big[2\sqrt x\big]_1^4=\boxed{2}\)</p>`},
{id:"d52q5",sec:"5C",kind:"worded",tech:"TF",q:String.raw`Find the area between \(y=x^2-1\) and the \(x\)-axis from \(x=0\) to \(x=3\).`,chk:["Integrate[Abs[x^2-1],{x,0,3}]","22/3"],s:String.raw`<p>\(\int_0^1=-\frac23\), \(\int_1^3=\frac{26}3-2=\frac{20}3\). Area \(\boxed{\frac{22}3}\)</p>`},
{id:"d52q6",sec:"5D",kind:"worded",tech:"TF",q:String.raw`Find the area enclosed by \(y=x^2\) and \(y=6-x\).`,chk:["Integrate[6-x-x^2,{x,-3,2}]","125/6"],s:String.raw`<p>\(x^2+x-6=0\Rightarrow x=-3,2\). \(\int_{-3}^2(6-x-x^2)dx=\boxed{\frac{125}6}\)</p>`},
{id:"d52q7",sec:"5F",kind:"drill",tech:"TF",q:String.raw`Find the average value of \(f(x)=\cos x\) on \(\left[0,\frac\pi2\right]\).`,s:String.raw`<p>\(\frac2\pi\times1=\boxed{\frac2\pi}\)</p>`},
{id:"d52q8",sec:"5E",kind:"drill",tech:"TF",q:String.raw`Use the trapezium rule with \(3\) strips to estimate \(\int_0^3x^2dx\).`,s:String.raw`<p>\(\frac12(0+2(1+4)+9)=\boxed{9.5}\); exact \(9\).</p>`},
{id:"d52q9",sec:"5H",kind:"worded",tech:"TF",q:String.raw`\(v(t)=t^2-3t+2\) m/s, \(0\le t\le3\). Find the displacement and distance travelled.`,chk:[["Integrate[t^2-3t+2,{t,0,3}]","3/2"],["Integrate[Abs[t^2-3t+2],{t,0,3}]","11/6"]],s:String.raw`<p>Displacement \(\boxed{\frac32}\) m. \(v=0\) at \(t=1,2\): \(\frac56+\frac16+\frac56=\boxed{\frac{11}6}\) m.</p>`},
{id:"d52q10",sec:"5B",kind:"mc",tech:"TF",q:String.raw`If \(\int_0^4f(x)dx=10\), then \(\int_0^2f(2x)dx\) is`,opts:[String.raw`\(5\)`,String.raw`\(10\)`,String.raw`\(20\)`,String.raw`\(2.5\)`,String.raw`\(40\)`],s:String.raw`<p>Let \(u=2x\): \(\frac12\int_0^4f(u)du\). \(\boxed{\text{A}}\)</p>`},
{id:"d52q11",sec:"4F",kind:"mc",tech:"TF",q:String.raw`\(F\) is an antiderivative of \(f\). If \(f(x)\gt0\) for \(1\lt x\lt3\), then on that interval \(F\) is`,opts:["decreasing","increasing","constant","concave up","negative"],s:String.raw`<p>\(\boxed{\text{B}}\)</p>`},
{id:"d52q12",sec:"5D",kind:"ext",tech:"CAS",min:20,q:String.raw`<b>Extended response (CAS allowed).</b> Let \(f(x)=4\sin(x)\) and \(g(x)=x\), \(x\ge0\).`,parts:["Find the positive x-value where the graphs meet, to four decimal places.","Find the area enclosed between them from x = 0 to that point.","Find the average value of f − g on that interval."],chk:[["x/.FindRoot[4Sin[x]==x,{x,2.5}]","2.4746"],["NIntegrate[4Sin[x]-x,{x,0,2.474576787}]","4.0809"]],s:String.raw`<p>a. \(x\approx\boxed{2.4746}\) b. \(\int_0^{2.4746}(4\sin x-x)\,dx\approx\boxed{4.0809}\) c. \(\frac{4.0809}{2.4746}\approx\boxed{1.6491}\)</p>`+MM(String.raw`a = x /. FindRoot[4 Sin[x] == x, {x, 2.5}]
area = NIntegrate[4 Sin[x] - x, {x, 0, a}]
area/a`)}]});

D({d:53,type:"revise",ch:0,secs:[6,7],focus:"Revise probability foundations and discrete random variables: rules, conditional probability, trees, counting, expectation and the binomial.",est:100,
summary:String.raw`<p><b>Key facts</b></p>
<ul>
<li>\(\Pr(A\cup B)=\Pr(A)+\Pr(B)-\Pr(A\cap B)\); \(\Pr(A\mid B)=\frac{\Pr(A\cap B)}{\Pr(B)}\); independent iff \(\Pr(A\cap B)=\Pr(A)\Pr(B)\).</li>
<li>Trees: multiply along, add across. Law of total probability.</li>
<li>\(\binom nr=\frac{n!}{r!(n-r)!}\).</li>
<li>\(E(X)=\sum x p\); \(\operatorname{Var}(X)=E(X^2)-\mu^2\); \(E(aX+b)=aE(X)+b\); \(\operatorname{Var}(aX+b)=a^2\operatorname{Var}(X)\).</li>
<li>\(\text{Bi}(n,p)\): \(\binom nxp^x(1-p)^{n-x}\), mean \(np\), variance \(np(1-p)\).</li>
</ul>`,examples:[],
qs:[{id:"d53q1",sec:"6B",kind:"drill",tech:"TF",q:String.raw`\(\Pr(A)=0.4\), \(\Pr(B')=0.7\), \(\Pr(A\cup B)=0.58\). Find \(\Pr(A\cap B)\) and decide if \(A,B\) are independent.`,s:String.raw`<p>\(\Pr(B)=0.3\); \(\Pr(A\cap B)=0.12=0.4\times0.3\). \(\boxed{\text{independent}}\)</p>`},
{id:"d53q2",sec:"6C",kind:"worded",tech:"TF",q:String.raw`Two dice are rolled. Given at least one shows a 6, find the probability both do.`,s:String.raw`<p>\(\frac{1/36}{11/36}=\boxed{\frac1{11}}\)</p>`},
{id:"d53q3",sec:"6F",kind:"worded",tech:"TF",q:String.raw`Urn A: 2 red, 3 blue. Urn B: 4 red, 1 blue. A die is rolled; on a 1 or 2 urn A is used, otherwise urn B. One ball is drawn. Find \(\Pr(\text{red})\) and \(\Pr(\text{urn A}\mid\text{red})\).`,s:String.raw`\[\begin{aligned}\Pr(R)&=\tfrac13\cdot\tfrac25+\tfrac23\cdot\tfrac45=\tfrac{2}{15}+\tfrac8{15}=\boxed{\tfrac23}\\\Pr(A\mid R)&=\tfrac{2/15}{2/3}=\boxed{\tfrac15}\end{aligned}\]`},
{id:"d53q4",sec:"6G",kind:"worded",tech:"TF",q:String.raw`A team of \(4\) is chosen from \(5\) seniors and \(4\) juniors. Find the probability it has at least \(3\) seniors.`,chk:["(Binomial[5,3]Binomial[4,1]+Binomial[5,4])/Binomial[9,4]","45/126"],s:String.raw`<p>\(\frac{40+5}{126}=\boxed{\frac5{14}}\)</p>`},
{id:"d53q5",sec:"7B",kind:"worded",tech:"TF",q:String.raw`\(\Pr(X=x)=\frac{x+1}{10}\) for \(x=0,1,2,3\). Find \(E(X)\) and \(\operatorname{Var}(X)\).`,s:String.raw`<p>Probabilities \(0.1,0.2,0.3,0.4\). \(E=2\); \(E(X^2)=0.2+1.2+3.6=5\); \(\operatorname{Var}=\boxed{1}\)</p>`},
{id:"d53q6",sec:"7E",kind:"worded",tech:"TF",q:String.raw`\(E(X)=2\), \(\operatorname{Var}(X)=1\). Find \(E(5-2X)\), \(\operatorname{Var}(5-2X)\) and \(E\big((X-1)^2\big)\).`,s:String.raw`<p>\(1\); \(4\); \(E(X^2)-2E(X)+1=5-4+1=\boxed{2}\)</p>`},
{id:"d53q7",sec:"7F",kind:"worded",tech:"TF",q:String.raw`\(X\sim\text{Bi}(6,\frac12)\). Find \(\Pr(X=3)\) and \(\Pr(X\le1)\).`,s:String.raw`<p>\(\frac{20}{64}=\boxed{\frac5{16}}\); \(\frac{1+6}{64}=\boxed{\frac7{64}}\)</p>`},
{id:"d53q8",sec:"7G",kind:"worded",tech:"TF",q:String.raw`\(X\sim\text{Bi}(n,p)\), \(E(X)=3\), \(\operatorname{Var}(X)=2.1\). Find \(\Pr(X=0)\) in index form.`,s:String.raw`<p>\(1-p=0.7\), \(p=0.3\), \(n=10\): \(\boxed{0.7^{10}}\)</p>`},
{id:"d53q9",sec:"7H",kind:"worded",tech:"TF",q:String.raw`How many times must a die be rolled so the probability of at least one 1 exceeds \(0.9\)? Leave your answer as an expression, then evaluate it with \(\log_e\frac56\approx-0.1823\), \(\log_e0.1\approx-2.3026\).`,s:String.raw`<p>\(n\gt\frac{\log_e0.1}{\log_e(5/6)}\approx12.6\Rightarrow\boxed{13}\)</p>`},
{id:"d53q10",sec:"6D",kind:"mc",tech:"TF",q:String.raw`\(A,B\) independent, \(\Pr(A)=0.5\), \(\Pr(B)=0.2\). \(\Pr(A\mid B')\) is`,opts:[String.raw`\(0.5\)`,String.raw`\(0.4\)`,String.raw`\(0.1\)`,String.raw`\(0.8\)`,String.raw`\(0.625\)`],s:String.raw`<p>\(\boxed{\text{A}}\)</p>`},
{id:"d53q11",sec:"7C",kind:"mc",tech:"TF",q:String.raw`A game pays \(\$10\) with probability \(0.1\) and \(\$1\) with probability \(0.4\), else nothing. To be fair it should cost`,opts:[String.raw`\(\$1\)`,String.raw`\(\$1.40\)`,String.raw`\(\$1.10\)`,String.raw`\(\$5.50\)`,String.raw`\(\$0.50\)`],s:String.raw`<p>\(1+0.4\). \(\boxed{\text{B}}\)</p>`},
{id:"d53q12",sec:"7H",kind:"ext",tech:"CAS",min:20,q:String.raw`<b>Extended response (CAS allowed).</b> A café finds \(35\%\) of customers order a pastry, independently.`,parts:["Of the next 20 customers, find the probability that exactly 7 order a pastry.","Find the probability that at least 10 do.","Given at least 5 do, find the probability at most 8 do.","Find the least number of customers for which the probability that at least one orders a pastry exceeds 0.999."],chk:[["PDF[BinomialDistribution[20,0.35],7]","0.1844"],["1-CDF[BinomialDistribution[20,0.35],9]","0.1218"],["(CDF[BinomialDistribution[20,0.35],8]-CDF[BinomialDistribution[20,0.35],4])/(1-CDF[BinomialDistribution[20,0.35],4])","0.7305"]],s:String.raw`<p>a. \(\approx\boxed{0.1844}\) b. \(\approx\boxed{0.1218}\) c. \(\frac{\Pr(5\le X\le8)}{\Pr(X\ge5)}\approx\boxed{0.7305}\) d. \(0.65^n\lt0.001\Rightarrow n\gt16.04\Rightarrow\boxed{17}\)</p>`+MM(String.raw`d = BinomialDistribution[20, 0.35];
{PDF[d, 7], 1 - CDF[d, 9]}
(CDF[d, 8] - CDF[d, 4])/(1 - CDF[d, 4])
Log[0.001]/Log[0.65]`)}]});

D({d:54,type:"revise",ch:0,secs:[8,9],focus:"Revise continuous random variables and the normal distribution.",est:100,
summary:String.raw`<p><b>Key facts</b></p>
<ul>
<li>pdf: \(f\ge0\), \(\int f=1\); \(\Pr(a\lt X\lt b)=\int_a^bf\); \(E(X)=\int xf\); \(\operatorname{Var}=\int x^2f-\mu^2\); median: \(\int_{\text{left}}^mf=\frac12\).</li>
<li>\(N(\mu,\sigma^2)\): 68–95–99.7%; \(Z=\frac{X-\mu}\sigma\); CAS uses \(\sigma\).</li>
<li>Inverse normal uses left-tail areas. Unknown \(\mu,\sigma\): \(x=\mu+z\sigma\).</li>
</ul>`,examples:[],
qs:[{id:"d54q1",sec:"8A",kind:"drill",tech:"TF",q:String.raw`\(f(x)=k\sqrt x\) on \([0,4]\). Find \(k\) and \(\Pr(X\gt1)\).`,s:String.raw`<p>\(k\cdot\frac{16}3=1\Rightarrow k=\frac3{16}\). \(\Pr(X\gt1)=\frac3{16}\cdot\frac23(8-1)=\boxed{\frac78}\)</p>`},
{id:"d54q2",sec:"8C",kind:"drill",tech:"TF",q:String.raw`For \(f(x)=\frac3{16}\sqrt x\) on \([0,4]\), find \(E(X)\).`,s:String.raw`<p>\(\frac3{16}\int_0^4x^{3/2}dx=\frac3{16}\cdot\frac25\cdot32=\boxed{\frac{12}5}\)</p>`},
{id:"d54q3",sec:"8D",kind:"drill",tech:"TF",q:String.raw`For \(f(x)=\frac3{16}\sqrt x\) on \([0,4]\), find the median.`,s:String.raw`<p>\(\frac18m^{3/2}=\frac12\Rightarrow m^{3/2}=4\Rightarrow\boxed{m=4^{2/3}=2\sqrt[3]2}\approx2.52\)</p>`},
{id:"d54q4",sec:"8B",kind:"worded",tech:"TF",q:String.raw`\(f(x)=\frac{1}{2}\cos\left(\frac{x}{2}\right)\) on \([0,\pi]\). Find \(\Pr\left(X\lt\frac\pi3\right)\).`,s:String.raw`<p>\(\big[\sin\frac x2\big]_0^{\pi/3}=\boxed{\frac12}\)</p>`},
{id:"d54q5",sec:"9A",kind:"worded",tech:"TF",q:String.raw`\(X\sim N(60,25)\). Estimate \(\Pr(55\lt X\lt70)\) and \(\Pr(X\lt45)\).`,s:String.raw`<p>\(0.34+0.475=\boxed{0.815}\); \(\boxed{0.0015}\)</p>`},
{id:"d54q6",sec:"9B",kind:"worded",tech:"TF",q:String.raw`\(\Pr(Z\lt0.8)=0.79\). \(X\sim N(20,25)\). Find \(\Pr(16\lt X\lt24)\).`,s:String.raw`<p>\(z=\pm0.8\): \(1-2(0.21)=\boxed{0.58}\)</p>`},
{id:"d54q7",sec:"9D",kind:"worded",tech:"TF",q:String.raw`\(X\sim N(\mu,\sigma^2)\), \(\Pr(X\lt30)=0.16\), \(\Pr(X\lt50)=0.975\). Use the 68–95–99.7% rule to estimate \(\mu,\sigma\).`,s:String.raw`<p>\(30=\mu-\sigma\), \(50=\mu+2\sigma\Rightarrow\sigma=\frac{20}3,\ \mu=\frac{110}3\approx36.7\)</p>`},
{id:"d54q8",sec:"9C",kind:"worded",tech:"CAS",q:String.raw`\(X\sim N(500,40^2)\). Find \(\Pr(X\gt550)\) and \(\Pr(450\lt X\lt550\mid X\gt450)\).`,chk:[["1-CDF[NormalDistribution[500,40],550]","0.1056"],["N[(CDF[NormalDistribution[500,40],550]-CDF[NormalDistribution[500,40],450])/(1-CDF[NormalDistribution[500,40],450])]","0.8819"]],s:String.raw`<p>\(\approx\boxed{0.1056}\); \(\frac{0.7887}{0.8944}\approx\boxed{0.8819}\)</p>`},
{id:"d54q9",sec:"9D",kind:"worded",tech:"CAS",q:String.raw`\(X\sim N(500,40^2)\). Find the interquartile range.`,chk:["2*40*InverseCDF[NormalDistribution[0,1],0.75]","53.96"],s:String.raw`<p>\(2\times40\times0.6745\approx\boxed{53.96}\)</p>`},
{id:"d54q10",sec:"8B",kind:"mc",tech:"TF",q:String.raw`\(f(x)=\frac14\) on \([0,4]\). \(\Pr(X\gt3\mid X\gt1)\) is`,opts:[String.raw`\(\frac14\)`,String.raw`\(\frac13\)`,String.raw`\(\frac12\)`,String.raw`\(\frac34\)`,String.raw`\(\frac23\)`],s:String.raw`<p>\(\frac{1/4}{3/4}\). \(\boxed{\text{B}}\)</p>`},
{id:"d54q11",sec:"9B",kind:"mc",tech:"TF",q:String.raw`\(X\sim N(10,4)\). \(\Pr(X\lt8)\) equals`,opts:[String.raw`\(\Pr(Z\lt-0.5)\)`,String.raw`\(\Pr(Z\lt-1)\)`,String.raw`\(\Pr(Z\lt-2)\)`,String.raw`\(\Pr(Z\gt1)\) and \(\Pr(Z\lt1)\)`,String.raw`\(\Pr(Z\lt1)\)`],s:String.raw`<p>\(\sigma=2\): \(z=-1\). \(\boxed{\text{B}}\)</p>`},
{id:"d54q12",sec:"8C",kind:"ext",tech:"CAS",min:20,q:String.raw`<b>Extended response (CAS allowed).</b> The time \(T\) hours a customer waits on hold has pdf \(f(t)=6t(1-t)\), \(0\le t\le1\).`,parts:["Find E(T) and sd(T).","Find the probability a wait exceeds 0.75 hours.","Find the 90th percentile.","For 8 independent calls, find the probability at most one waits more than 0.75 hours."],chk:[["Integrate[t 6t(1-t),{t,0,1}]","1/2"],["Integrate[6t(1-t),{t,3/4,1}]","5/32"],["t/.FindRoot[Integrate[6u(1-u),{u,0,t}]==0.9,{t,0.8}]","0.8042"],["N[CDF[BinomialDistribution[8,5/32],1]]","0.6374"]],s:String.raw`<p>a. \(E=\frac12\); \(E(T^2)=\frac3{10}\); \(\operatorname{sd}=\sqrt{\frac1{20}}\approx0.224\). b. \(\boxed{\frac5{32}}\). c. \(3t^2-2t^3=0.9\Rightarrow t\approx\boxed{0.8042}\). d. \(\text{Bi}(8,\frac5{32})\): \(\approx\boxed{0.6374}\)</p>`+MM(String.raw`f[t_] := 6 t (1 - t);
{Integrate[t f[t], {t, 0, 1}], Sqrt[Integrate[t^2 f[t], {t, 0, 1}] - 1/4]}
Integrate[f[t], {t, 3/4, 1}]
NSolve[3 t^2 - 2 t^3 == 0.9 && 0 < t < 1, t]
N[CDF[BinomialDistribution[8, 5/32], 1]]`)}]});

D({d:55,type:"revise",ch:0,secs:[10,"mixed"],focus:"Revise sampling and confidence intervals, then a mixed set across the whole course.",est:100,
summary:String.raw`<p><b>Key facts</b></p>
<ul>
<li>\(\hat P\): mean \(p\), sd \(\sqrt{p(1-p)/n}\); exact via \(X=n\hat P\sim\text{Bi}(n,p)\); approximately \(N\big(p,\frac{p(1-p)}n\big)\) for large \(n\).</li>
<li>95% CI: \(\hat p\pm1.96\sqrt{\hat p(1-\hat p)/n}\); 90%: 1.645; 99%: 2.576. Interpret as a property of the method.</li>
<li>Sample size: \(n=\left(\frac zM\right)^2\hat p(1-\hat p)\), round up.</li>
</ul>`,examples:[],
qs:[{id:"d55q1",sec:"10B",kind:"worded",tech:"TF",q:String.raw`\(p=0.5\), \(n=5\). Find \(\Pr(\hat P\ge0.8)\).`,s:String.raw`<p>\(X\ge4\): \(\frac{5+1}{32}=\boxed{\frac3{16}}\)</p>`},
{id:"d55q2",sec:"10C",kind:"worded",tech:"TF",q:String.raw`\(p=0.36\), \(n=100\). Find \(\operatorname{sd}(\hat P)\) and an interval containing about 95% of \(\hat p\) values.`,s:String.raw`<p>\(0.048\); \(0.36\pm0.096=(0.264,\ 0.456)\)</p>`},
{id:"d55q3",sec:"10D",kind:"worded",tech:"CAS",q:String.raw`\(130\) of \(325\) sampled households compost. Find a 95% CI for \(p\).`,chk:["0.4-1.96Sqrt[0.4*0.6/325]","0.347"],s:String.raw`<p>\(0.4\pm0.0533\): \(\boxed{(0.347,\ 0.453)}\)</p>`},
{id:"d55q4",sec:"10E",kind:"worded",tech:"TF",q:String.raw`A 95% CI for \(p\) is \((0.12,0.18)\) from \(n=600\). Without recalculating, state the CI for \(n=2400\) with the same \(\hat p\).`,s:String.raw`<p>\(M\) halves to \(0.015\): \(\boxed{(0.135,\ 0.165)}\)</p>`},
{id:"d55q5",sec:"1H",kind:"drill",tech:"TF",q:String.raw`Differentiate \(\log_e(\cos x)\).`,s:String.raw`<p>\(-\tan x\)</p>`},
{id:"d55q6",sec:"2B",kind:"worded",tech:"TF",q:String.raw`Find where \(f(x)=x^4-4x^3\) is strictly decreasing.`,s:String.raw`<p>\(f'=4x^2(x-3)\lt0\) for \(x\lt3\) (and \(f'=0\) only at the isolated point \(x=0\)): strictly decreasing on \(\boxed{(-\infty,3]}\).</p>`},
{id:"d55q7",sec:"5D",kind:"worded",tech:"TF",q:String.raw`Find the area enclosed by \(y=\sqrt x\) and \(y=x^2\).`,s:String.raw`<p>\(\int_0^1(\sqrt x-x^2)dx=\frac23-\frac13=\boxed{\frac13}\)</p>`},
{id:"d55q8",sec:"6C",kind:"worded",tech:"TF",q:String.raw`\(\Pr(A)=0.6\), \(\Pr(B\mid A)=0.5\), \(\Pr(B\mid A')=0.25\). Find \(\Pr(A\mid B)\).`,s:String.raw`<p>\(\Pr(B)=0.3+0.1=0.4\); \(\frac{0.3}{0.4}=\boxed{0.75}\)</p>`},
{id:"d55q9",sec:"8B",kind:"worded",tech:"TF",q:String.raw`\(f(x)=ke^{-x}\) on \([0,\log_e4]\). Find \(k\).`,s:String.raw`<p>\(k\left(1-\frac14\right)=1\Rightarrow\boxed{k=\frac43}\)</p>`},
{id:"d55q10",sec:"10D",kind:"mc",tech:"TF",q:String.raw`With no prior estimate, the sample size for a 95% CI with \(M=0.05\) is about`,opts:[String.raw`\(100\)`,String.raw`\(196\)`,String.raw`\(385\)`,String.raw`\(400\)`,String.raw`\(1537\)`],s:String.raw`<p>\(\left(\frac{1.96}{0.05}\right)^2(0.25)=384.2\). \(\boxed{\text{C}}\)</p>`},
{id:"d55q11",sec:"9A",kind:"mc",tech:"TF",q:String.raw`For \(X\sim N(\mu,\sigma^2)\), the points of inflection of the pdf are at`,opts:[String.raw`\(\mu\)`,String.raw`\(\mu\pm\sigma\)`,String.raw`\(\mu\pm2\sigma\)`,String.raw`\(\mu\pm\sigma^2\)`,String.raw`\(\pm\sigma\)`],s:String.raw`<p>\(\boxed{\text{B}}\)</p>`},
{id:"d55q12",sec:"10C",kind:"ext",tech:"CAS",min:20,q:String.raw`<b>Extended response (CAS allowed).</b> A council claims \(60\%\) of residents support a new park. A random sample of \(150\) residents is surveyed.`,parts:["Assuming the claim, find the exact probability that fewer than 80 of the sample support it.","Use the normal approximation for the same probability.","The survey finds 81 supporters. Find a 95% CI for p.","Does the survey support the council's claim? Explain."],chk:[["CDF[BinomialDistribution[150,0.6],79]","0.0409"],["CDF[NormalDistribution[0.6,Sqrt[0.24/150]],80/150]","0.0478"],["0.54+1.96Sqrt[0.54*0.46/150]","0.620"]],s:String.raw`<p>a. \(\Pr(X\le79)\approx\boxed{0.0409}\) b. \(\Pr(\hat P\lt0.5333)\approx\boxed{0.0478}\) c. \(\hat p=0.54\), \(M\approx0.0798\): \(\boxed{(0.460,\ 0.620)}\) d. \(0.6\) lies inside the interval, so the survey does not contradict the claim.</p>`+MM(String.raw`CDF[BinomialDistribution[150, 0.6], 79]
CDF[NormalDistribution[0.6, Sqrt[0.24/150]], 80/150]
ph = 81/150.; ph + {-1, 1} 1.96 Sqrt[ph (1 - ph)/150]`)}]});

D({d:56,type:"consol",ch:0,secs:[],focus:"Redo this week's flagged questions, then a short mixed set to target your weakest part.",est:70,
summary:String.raw`<p>Open the progress panel: the part with the lowest completion or the most flags is your focus for next week. Redo every flagged question from weeks 1–8 in that part.</p>`,examples:[],
qs:[{id:"d56q1",sec:"1G",kind:"drill",tech:"TF",q:String.raw`Differentiate \(\dfrac{e^x}{x+1}\).`,s:String.raw`<p>\(\dfrac{xe^x}{(x+1)^2}\)</p>`},
{id:"d56q2",sec:"2E",kind:"worded",tech:"TF",q:String.raw`Sketch \(y=x^2(x-3)\), showing intercepts and stationary points.`,s:String.raw`<p>Intercepts \((0,0)\) (touches), \((3,0)\). \(y'=3x^2-6x=0\): \((0,0)\) local max, \((2,-4)\) local min.</p>`},
{id:"d56q3",sec:"4B",kind:"drill",tech:"TF",q:String.raw`Find \(\int(1-3x)^4dx\).`,s:String.raw`<p>\(-\frac{(1-3x)^5}{15}+c\)</p>`},
{id:"d56q4",sec:"5G",kind:"worded",tech:"TF",q:String.raw`Water leaks at \(r(t)=6e^{-t}\) L/h. Find the total leaked in the first \(\log_e3\) hours.`,s:String.raw`<p>\(6\left(1-\frac13\right)=\boxed{4\text{ L}}\)</p>`},
{id:"d56q5",sec:"6E",kind:"worded",tech:"TF",q:String.raw`Two cards are drawn without replacement from \(\{1,2,3,4\}\). Find \(\Pr(\text{sum is odd})\).`,s:String.raw`<p>One odd and one even: \(\frac{2\cdot2}{\binom42}=\boxed{\frac23}\)</p>`},
{id:"d56q6",sec:"7F",kind:"worded",tech:"TF",q:String.raw`\(X\sim\text{Bi}(3,p)\) and \(\Pr(X=3)=\frac18\). Find \(\Pr(X=1)\).`,s:String.raw`<p>\(p=\frac12\): \(\boxed{\frac38}\)</p>`},
{id:"d56q7",sec:"9D",kind:"worded",tech:"CAS",q:String.raw`\(X\sim N(\mu,3^2)\) and \(\Pr(X\gt20)=0.3\). Find \(\mu\).`,chk:["20-3 InverseCDF[NormalDistribution[0,1],0.7]","18.43"],s:String.raw`<p>\(20=\mu+0.5244(3)\Rightarrow\mu\approx\boxed{18.43}\)</p>`},
{id:"d56q8",sec:"10D",kind:"worded",tech:"TF",q:String.raw`Explain why a 99% CI is wider than a 95% CI from the same sample.`,s:String.raw`<p>To capture \(p\) more often, the method must use a larger multiplier (\(2.576\) instead of \(1.96\)), so the margin of error is larger.</p>`}]});
