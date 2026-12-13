D({d:33,type:"learn",ch:1,secs:["1A","1B"],focus:"Build the idea of a derivative from scratch: average rate of change as the gradient of a chord, instantaneous rate as the gradient of a tangent, and the limit that turns one into the other.",
summary:String.raw`<ul>
<li><b>Average rate of change</b> (1A) of \(f\) over \([a,b]\) is \(\dfrac{f(b)-f(a)}{b-a}\): the gradient of the chord (secant) joining the two points. Units are "output units per input unit", for example L/min.</li>
<li><b>Instantaneous rate of change</b> at \(x=a\) is the gradient of the tangent at that point. Estimate it with chords over shrinking intervals \([a,a+h]\).</li>
<li><b>Limits</b> (1B): \(\lim_{h\to0}g(h)\) is the value \(g(h)\) approaches as \(h\) gets close to \(0\), without ever equalling \(0\). If substituting gives \(\frac00\), simplify first (factorise and cancel), then substitute.</li>
<li><b>The derivative from first principles</b>: \[f'(x)=\lim_{h\to0}\frac{f(x+h)-f(x)}{h}.\] Also written \(\dfrac{dy}{dx}\) when \(y=f(x)\). \(f'(a)\) is the gradient of the curve at \(x=a\).</li>
</ul>
<p><b>Method: differentiating from first principles</b></p>
<ol><li>Write out \(f(x+h)\) by replacing every \(x\) with \((x+h)\). Use brackets.</li><li>Form \(f(x+h)-f(x)\), expand fully and simplify. Every surviving term must contain \(h\).</li><li>Divide by \(h\) (cancel one factor of \(h\) from every term).</li><li>Only now let \(h\to0\): any term still containing \(h\) vanishes.</li></ol>
<p class="warn"><b>Common mistakes.</b> Writing \(f(x+h)\) as \(f(x)+h\). Expanding \((x+h)^2\) as \(x^2+h^2\). Substituting \(h=0\) before cancelling, which gives \(\frac00\). Dropping the "\(\lim_{h\to0}\)" before the last line.</p>`,
examples:[{q:String.raw`Find the average rate of change of \(f(x)=x^2-3x\) over \([1,4]\).`,s:String.raw`\[\begin{aligned}f(4)&=16-12=4,\quad f(1)=1-3=-2\\\frac{f(4)-f(1)}{4-1}&=\frac{4-(-2)}{3}=\boxed{2}\end{aligned}\]`},
{q:String.raw`Evaluate \(\displaystyle\lim_{h\to0}\frac{(3+h)^2-9}{h}\) and say what it represents.`,s:String.raw`\[\begin{aligned}\frac{9+6h+h^2-9}{h}&=\frac{h(6+h)}{h}=6+h&&h\ne0\\\lim_{h\to0}(6+h)&=\boxed{6}\end{aligned}\]<p>It is the gradient of \(y=x^2\) at \(x=3\).</p>`},
{q:String.raw`Use first principles to find \(f'(x)\) for \(f(x)=2x^2-x\).`,s:String.raw`\[\begin{aligned}f(x+h)&=2(x+h)^2-(x+h)=2x^2+4xh+2h^2-x-h\\f(x+h)-f(x)&=4xh+2h^2-h\\\frac{f(x+h)-f(x)}{h}&=4x+2h-1\\f'(x)&=\lim_{h\to0}(4x+2h-1)=\boxed{4x-1}\end{aligned}\]`+MM(String.raw`f[x_] := 2 x^2 - x;
Limit[(f[x + h] - f[x])/h, h -> 0]`)}],
qs:[{id:"d33q1",sec:"1A",kind:"drill",tech:"TF",q:"Find the average rate of change of each function over the given interval.",parts:[String.raw`\(f(x)=x^3\) over \([1,3]\)`,String.raw`\(g(x)=\dfrac1x\) over \([1,4]\)`,String.raw`\(h(t)=2^t\) over \([0,3]\)`],chk:[["(3^3-1^3)/2","13"],["(1/4-1)/3","-1/4"],["(2^3-1)/3","7/3"]],
s:String.raw`\[\begin{aligned}\text{a}\quad\frac{27-1}{3-1}&=\boxed{13}\\\text{b}\quad\frac{\frac14-1}{4-1}&=\frac{-\frac34}{3}=\boxed{-\tfrac14}\\\text{c}\quad\frac{8-1}{3-0}&=\boxed{\tfrac73}\end{aligned}\]`},
{id:"d33q2",sec:"1A",kind:"worded",tech:"TF",q:String.raw`The volume of water in a tank is \(V(t)=200+30t-t^2\) litres, \(t\) minutes after a tap is opened, for \(0\le t\le15\).`,parts:[String.raw`Find the average rate of change of volume over the first \(5\) minutes.`,String.raw`Find the average rate of change over \([5,15]\).`,String.raw`Estimate the instantaneous rate at \(t=5\) using the interval \([5,5.1]\).`],chk:[["((200+150-25)-200)/5","25"],["((200+450-225)-325)/10","10"],["((200+30*5.1-5.1^2)-325)/0.1","19.9"]],
s:String.raw`\[\begin{aligned}\text{a}\quad V(5)&=200+150-25=325,\ V(0)=200\\\frac{325-200}{5}&=\boxed{25\text{ L/min}}\\\text{b}\quad V(15)&=200+450-225=425\\\frac{425-325}{10}&=\boxed{10\text{ L/min}}\\\text{c}\quad V(5.1)&=200+153-26.01=326.99\\\frac{326.99-325}{0.1}&=\boxed{19.9\text{ L/min}}\end{aligned}\]<p>The exact rate at \(t=5\) turns out to be \(20\) L/min. A shorter interval gives a closer estimate.</p>`},
{id:"d33q3",sec:"1A",kind:"worded",tech:"TF",q:String.raw`Let \(P(2,4)\) and \(Q(2+h,(2+h)^2)\) lie on \(y=x^2\).`,parts:[String.raw`Show that the gradient of the chord \(PQ\) is \(4+h\).`,String.raw`Find the chord gradient when \(h=0.1\), \(h=0.01\) and \(h=-0.01\).`,"Hence state the gradient of the tangent at P."],
s:String.raw`<p>a</p>\[\begin{aligned}m_{PQ}&=\frac{(2+h)^2-4}{(2+h)-2}=\frac{4h+h^2}{h}=4+h\end{aligned}\]<p>b. \(4.1\), \(4.01\), \(3.99\).</p><p>c. As \(h\to0\), \(m_{PQ}\to\boxed{4}\).</p>`},
{id:"d33q4",sec:"1B",kind:"drill",tech:"TF",q:"Evaluate each limit.",parts:[String.raw`\(\displaystyle\lim_{x\to3}\frac{x^2-9}{x-3}\)`,String.raw`\(\displaystyle\lim_{h\to0}\frac{2h^2+5h}{h}\)`,String.raw`\(\displaystyle\lim_{x\to2}\frac{x^3-8}{x-2}\)`,String.raw`\(\displaystyle\lim_{x\to1}\frac{x^2+x-2}{x^2-1}\)`],chk:[["Limit[(x^2-9)/(x-3),x->3]","6"],["Limit[(x^3-8)/(x-2),x->2]","12"],["Limit[(x^2+x-2)/(x^2-1),x->1]","3/2"]],
s:String.raw`\[\begin{aligned}\text{a}\quad\frac{(x-3)(x+3)}{x-3}&=x+3\to\boxed{6}\\\text{b}\quad 2h+5&\to\boxed{5}\\\text{c}\quad\frac{(x-2)(x^2+2x+4)}{x-2}&=x^2+2x+4\to\boxed{12}\\\text{d}\quad\frac{(x+2)(x-1)}{(x+1)(x-1)}&=\frac{x+2}{x+1}\to\boxed{\tfrac32}\end{aligned}\]`},
{id:"d33q5",sec:"1B",kind:"drill",tech:"TF",q:String.raw`Use first principles to find \(f'(x)\) for \(f(x)=x^2+5x\).`,chk:["Limit[((x+h)^2+5(x+h)-x^2-5x)/h,h->0]","2x+5"],
s:String.raw`\[\begin{aligned}f(x+h)-f(x)&=(x^2+2xh+h^2+5x+5h)-(x^2+5x)\\&=2xh+h^2+5h\\\frac{f(x+h)-f(x)}{h}&=2x+h+5\\f'(x)&=\lim_{h\to0}(2x+h+5)=\boxed{2x+5}\end{aligned}\]`},
{id:"d33q6",sec:"1B",kind:"drill",tech:"TF",q:String.raw`Use first principles to find \(f'(x)\) for \(f(x)=x^3-2x\). Use \((x+h)^3=x^3+3x^2h+3xh^2+h^3\).`,chk:["Limit[((x+h)^3-2(x+h)-x^3+2x)/h,h->0]","3x^2-2"],
s:String.raw`\[\begin{aligned}f(x+h)-f(x)&=3x^2h+3xh^2+h^3-2h\\\frac{f(x+h)-f(x)}{h}&=3x^2+3xh+h^2-2\\f'(x)&=\boxed{3x^2-2}\end{aligned}\]`},
{id:"d33q7",sec:"1B",kind:"worded",tech:"TF",q:String.raw`Use first principles to show that if \(f(x)=\dfrac1x\), then \(f'(x)=-\dfrac{1}{x^2}\).`,
s:String.raw`\[\begin{aligned}f(x+h)-f(x)&=\frac{1}{x+h}-\frac1x=\frac{x-(x+h)}{x(x+h)}=\frac{-h}{x(x+h)}\\\frac{f(x+h)-f(x)}{h}&=\frac{-1}{x(x+h)}\\f'(x)&=\lim_{h\to0}\frac{-1}{x(x+h)}=\boxed{-\frac{1}{x^2}}\end{aligned}\]`},
{id:"d33q8",sec:"1B",kind:"worded",tech:"TF",q:String.raw`Use first principles to find the derivative of \(f(x)=\sqrt x\), \(x\gt 0\). (Hint: multiply the numerator and denominator by \(\sqrt{x+h}+\sqrt x\).)`,
s:String.raw`\[\begin{aligned}\frac{\sqrt{x+h}-\sqrt x}{h}\cdot\frac{\sqrt{x+h}+\sqrt x}{\sqrt{x+h}+\sqrt x}&=\frac{(x+h)-x}{h(\sqrt{x+h}+\sqrt x)}\\&=\frac{1}{\sqrt{x+h}+\sqrt x}\\f'(x)&=\lim_{h\to0}\frac{1}{\sqrt{x+h}+\sqrt x}=\boxed{\frac{1}{2\sqrt x}}\end{aligned}\]`},
{id:"d33q9",sec:"1B",kind:"worded",tech:"TF",q:String.raw`A ball's height is \(s(t)=20t-5t^2\) metres after \(t\) seconds.`,parts:[String.raw`Find the average velocity over \([1,3]\) and interpret it.`,String.raw`Use first principles to find the instantaneous velocity at \(t=1\).`],
s:String.raw`<p>a</p>\[\begin{aligned}s(3)&=60-45=15,\ s(1)=20-5=15\\\frac{15-15}{2}&=\boxed{0\text{ m/s}}\end{aligned}\]<p>The ball is at the same height at \(t=1\) and \(t=3\): it rose and fell back.</p><p>b</p>\[\begin{aligned}s(1+h)&=20+20h-5(1+2h+h^2)=15+10h-5h^2\\\frac{s(1+h)-s(1)}{h}&=10-5h\\v(1)&=\lim_{h\to0}(10-5h)=\boxed{10\text{ m/s}}\end{aligned}\]`},
{id:"d33q10",sec:"1A",kind:"mc",tech:"TF",q:String.raw`The average rate of change of \(f(x)=x^2-4x\) over \([0,2]\) is`,opts:[String.raw`\(-2\)`,String.raw`\(0\)`,String.raw`\(2\)`,String.raw`\(-4\)`,String.raw`\(4\)`],
s:String.raw`\[\begin{aligned}\frac{f(2)-f(0)}{2}&=\frac{-4-0}{2}=-2\end{aligned}\]<p>\(\boxed{\text{A}}\)</p>`},
{id:"d33q11",sec:"1B",kind:"mc",tech:"TF",q:String.raw`\(\displaystyle\lim_{h\to0}\frac{(x+h)^4-x^4}{h}\) is equal to`,opts:[String.raw`\(0\)`,String.raw`\(4x^3\)`,String.raw`\(x^4\)`,String.raw`\(4x^4\)`,"undefined"],
s:String.raw`<p>This is the first-principles derivative of \(x^4\). \((x+h)^4-x^4=4x^3h+6x^2h^2+4xh^3+h^4\), so dividing by \(h\) and letting \(h\to0\) leaves \(4x^3\). \(\boxed{\text{B}}\)</p>`},
{id:"d33q12",sec:"1B",kind:"worded",tech:"CAS",q:String.raw`Let \(f(x)=x^3-6x^2+9x\).`,parts:[String.raw`Find the average rate of change of \(f\) over \([0,4]\).`,String.raw`Use CAS to find \(f'(x)\) from the first-principles limit.`,String.raw`Find the exact values of \(c\) in \((0,4)\) where the instantaneous rate of change equals the average rate in part a.`],chk:[["Sort[x/.Solve[3x^2-12x+9==1,x]]","{2-2Sqrt[3]/3,2+2Sqrt[3]/3}"]],
s:String.raw`\[\begin{aligned}\text{a}\quad f(4)&=64-96+36=4,\ f(0)=0\\\frac{4-0}{4}&=\boxed{1}\\\text{b}\quad f'(x)&=\boxed{3x^2-12x+9}\\\text{c}\quad 3x^2-12x+9&=1\\3x^2-12x+8&=0\\x&=\frac{12\pm\sqrt{48}}{6}=\boxed{2\pm\tfrac{2\sqrt3}{3}}\end{aligned}\]<p>Both values (about \(0.85\) and \(3.15\)) lie in \((0,4)\).</p>`+MM(String.raw`f[x_] := x^3 - 6 x^2 + 9 x;
(f[4] - f[0])/4
Limit[(f[x + h] - f[x])/h, h -> 0]
Solve[3 x^2 - 12 x + 9 == 1, x]`)}]});

D({d:34,type:"learn",ch:1,secs:["1C","1D"],focus:"Differentiate any power of x quickly with the power rule, rewrite roots and fractions as powers first, and use the derivative to find gradients and the points where a curve has a given gradient.",
summary:String.raw`<ul>
<li><b>Power rule</b> (1C): \(\dfrac{d}{dx}\left(x^n\right)=nx^{n-1}\) for every real \(n\), including negative and fractional powers.</li>
<li><b>Linearity</b>: \(\dfrac{d}{dx}\big(af(x)+bg(x)\big)=af'(x)+bg'(x)\), and the derivative of a constant is \(0\).</li>
<li><b>Rewrite first</b>: \(\sqrt x=x^{\frac12}\), \(\sqrt[3]{x^2}=x^{\frac23}\), \(\dfrac{4}{x^3}=4x^{-3}\), \(\dfrac{1}{2\sqrt x}=\tfrac12x^{-\frac12}\). Expand brackets and split fractions with a single-term denominator before differentiating.</li>
<li><b>Notation</b> (1D): \(f'(x)\), \(\dfrac{dy}{dx}\) and \(\dfrac{d}{dx}(\ldots)\) all mean the derivative. The gradient of the curve at \(x=a\) is \(f'(a)\).</li>
<li><b>Points with a given gradient</b>: solve \(f'(x)=m\) for \(x\), then find \(y\) from the <i>original</i> function.</li>
</ul>
<p><b>Method</b></p>
<ol><li>Rewrite every term as \(ax^n\) (expand, split, convert roots and reciprocals).</li><li>Apply \(nx^{n-1}\) term by term.</li><li>Rewrite the answer with positive indices and surds if asked.</li><li>Substitute \(x\)-values into \(f'\) for gradients, or solve \(f'(x)=m\).</li></ol>
<p class="warn"><b>Common mistakes.</b> \(\frac{d}{dx}\frac{1}{x^3}\ne\frac{1}{3x^2}\): rewrite as \(x^{-3}\) first. Differentiating a fraction's top and bottom separately. Subtracting \(1\) from a negative power wrongly: \(-\tfrac12-1=-\tfrac32\). Using \(f'(a)\) as the \(y\)-coordinate.</p>`,
examples:[{q:String.raw`Differentiate \(y=3x^4-\dfrac2x+5\sqrt x\).`,s:String.raw`\[\begin{aligned}y&=3x^4-2x^{-1}+5x^{\frac12}\\\frac{dy}{dx}&=12x^3+2x^{-2}+\tfrac52x^{-\frac12}\\&=\boxed{12x^3+\frac{2}{x^2}+\frac{5}{2\sqrt x}}\end{aligned}\]`},
{q:String.raw`Differentiate \(f(x)=\dfrac{x^3-4x}{x^2}\).`,s:String.raw`\[\begin{aligned}f(x)&=x-4x^{-1}&&\text{split the fraction}\\f'(x)&=1+4x^{-2}=\boxed{1+\frac{4}{x^2}}\end{aligned}\]`},
{q:String.raw`Find the points on \(y=x^3-3x^2\) where the gradient is \(9\).`,s:String.raw`\[\begin{aligned}3x^2-6x&=9\\x^2-2x-3&=0\\(x-3)(x+1)&=0\\x=3:\ y&=27-27=0\\x=-1:\ y&=-1-3=-4\\&\boxed{(3,0)\text{ and }(-1,-4)}\end{aligned}\]`+MM(String.raw`y[x_] := x^3 - 3 x^2;
Solve[y'[x] == 9, x]
{y[3], y[-1]}`)}],
qs:[{id:"d34q1",sec:"1C",kind:"drill",tech:"TF",q:"Differentiate.",parts:[String.raw`\(5x^3-4x^2+7x-2\)`,String.raw`\(x^{-2}+2x^{\frac12}\)`,String.raw`\(6\sqrt[3]{x}\)`,String.raw`\(\dfrac{4}{x^3}\)`],chk:[["D[5x^3-4x^2+7x-2,x]","15x^2-8x+7"],["D[x^-2+2x^(1/2),x]","-2x^-3+x^(-1/2)"],["D[6x^(1/3),x]","2x^(-2/3)"],["D[4/x^3,x]","-12/x^4"]],
s:String.raw`\[\begin{aligned}\text{a}\quad&\boxed{15x^2-8x+7}\\\text{b}\quad&\boxed{-2x^{-3}+x^{-\frac12}}=-\frac{2}{x^3}+\frac{1}{\sqrt x}\\\text{c}\quad 6x^{\frac13}&\to6\cdot\tfrac13x^{-\frac23}=\boxed{\frac{2}{\sqrt[3]{x^2}}}\\\text{d}\quad 4x^{-3}&\to\boxed{-\frac{12}{x^4}}\end{aligned}\]`},
{id:"d34q2",sec:"1C",kind:"drill",tech:"TF",q:"Rewrite, then differentiate.",parts:[String.raw`\((2x-3)(x+4)\)`,String.raw`\(\dfrac{3x^2+2x}{x}\), \(x\ne0\)`,String.raw`\(\dfrac{x+1}{\sqrt x}\)`],chk:[["D[(2x-3)(x+4),x]","4x+5"],["D[(x+1)/Sqrt[x],x]","(x-1)/(2x^(3/2))"]],
s:String.raw`\[\begin{aligned}\text{a}\quad 2x^2+5x-12&\to\boxed{4x+5}\\\text{b}\quad 3x+2&\to\boxed{3}\\\text{c}\quad x^{\frac12}+x^{-\frac12}&\to\tfrac12x^{-\frac12}-\tfrac12x^{-\frac32}\\&=\frac{x-1}{2x^{\frac32}}=\boxed{\frac{x-1}{2x\sqrt x}}\end{aligned}\]`},
{id:"d34q3",sec:"1D",kind:"drill",tech:"TF",q:String.raw`Let \(f(x)=x^3-2x^2+x\). Find \(f'(2)\), \(f'(-1)\) and \(f'(0)\).`,chk:[["{12-8+1,3+4+1,1}","{5,8,1}"]],
s:String.raw`\[\begin{aligned}f'(x)&=3x^2-4x+1\\f'(2)&=12-8+1=\boxed{5}\\f'(-1)&=3+4+1=\boxed{8}\\f'(0)&=\boxed{1}\end{aligned}\]`},
{id:"d34q4",sec:"1D",kind:"worded",tech:"TF",q:String.raw`Find the coordinates of the points on \(y=x^3-6x\) where the gradient is \(6\).`,
s:String.raw`\[\begin{aligned}3x^2-6&=6\\x^2&=4\Rightarrow x=\pm2\\x=2:\ y&=8-12=-4\\x=-2:\ y&=-8+12=4\\&\boxed{(2,-4)\text{ and }(-2,4)}\end{aligned}\]`},
{id:"d34q5",sec:"1D",kind:"worded",tech:"TF",q:String.raw`The curve \(y=ax^2+bx\) passes through \((2,2)\) and has gradient \(7\) there. Find \(a\) and \(b\).`,chk:["Solve[{4a+2b==2,4a+b==7},{a,b}]","{{a->3,b->-5}}"],
s:String.raw`\[\begin{aligned}4a+2b&=2&&\text{point on curve}\\\frac{dy}{dx}&=2ax+b\Rightarrow 4a+b=7&&\text{gradient at }x=2\\b&=-5&&\text{subtract}\\a&=3\\&\boxed{a=3,\ b=-5}\end{aligned}\]`},
{id:"d34q6",sec:"1D",kind:"worded",tech:"TF",q:String.raw`Let \(f(x)=\sqrt x\).`,parts:[String.raw`Find the gradient of the curve at \(x=4\).`,String.raw`Find the point where the gradient is \(\frac16\).`],
s:String.raw`\[\begin{aligned}f'(x)&=\frac{1}{2\sqrt x}\\\text{a}\quad f'(4)&=\frac{1}{4}\\\text{b}\quad\frac{1}{2\sqrt x}&=\frac16\Rightarrow\sqrt x=3\Rightarrow x=9\\&\boxed{\text{a }\tfrac14;\ \text{b }(9,3)}\end{aligned}\]`},
{id:"d34q7",sec:"1D",kind:"worded",tech:"TF",q:String.raw`Let \(f(x)=x^3+kx^2+3x\). Find \(k\) if the gradient at \(x=1\) is \(0\). For this \(k\), find any other \(x\)-value where the gradient is \(0\).`,
s:String.raw`\[\begin{aligned}f'(x)&=3x^2+2kx+3\\f'(1)&=6+2k=0\Rightarrow k=-3\\3x^2-6x+3&=3(x-1)^2=0\\&\boxed{k=-3;\ \text{no other }x}\end{aligned}\]<p>The gradient is \(0\) only at \(x=1\).</p>`},
{id:"d34q8",sec:"1D",kind:"worded",tech:"TF",q:String.raw`The volume of a sphere is \(V=\frac43\pi r^3\). Find \(\dfrac{dV}{dr}\), evaluate it at \(r=3\), and explain what this number measures.`,
s:String.raw`\[\begin{aligned}\frac{dV}{dr}&=4\pi r^2\\r=3:\ \frac{dV}{dr}&=\boxed{36\pi}\end{aligned}\]<p>When \(r=3\), the volume is increasing at \(36\pi\) cubic units per unit increase in radius. (It equals the surface area.)</p>`},
{id:"d34q9",sec:"1D",kind:"proof",tech:"TF",q:String.raw`Show that the gradient of \(y=x^3+x\) is never less than \(1\), and find where it equals \(1\).`,
s:String.raw`\[\begin{aligned}\frac{dy}{dx}&=3x^2+1\ge1&&x^2\ge0\end{aligned}\]<p>Equality needs \(x^2=0\), so \(\boxed{\text{gradient }\ge1,\ \text{equal to }1\text{ only at }(0,0)}\).</p>`},
{id:"d34q10",sec:"1D",kind:"worded",tech:"TF",q:String.raw`Let \(f(x)=x^4-4x^3+2\). Find the coordinates of the points where the gradient is \(-16\).`,chk:["Sort[x/.Solve[4x^3-12x^2==-16,x]]","{-1,2,2}"],
s:String.raw`\[\begin{aligned}4x^3-12x^2&=-16\\x^3-3x^2+4&=0\\(x+1)(x-2)^2&=0&&x=-1\text{ is a root: }-1-3+4=0\\f(-1)&=1+4+2=7,\quad f(2)=16-32+2=-14\\&\boxed{(-1,7)\text{ and }(2,-14)}\end{aligned}\]`},
{id:"d34q11",sec:"1C",kind:"mc",tech:"TF",q:String.raw`The derivative of \(\dfrac{2}{\sqrt x}\) is`,opts:[String.raw`\(\dfrac{1}{\sqrt x}\)`,String.raw`\(-\dfrac{1}{x\sqrt x}\)`,String.raw`\(-\dfrac{1}{\sqrt x}\)`,String.raw`\(4\sqrt x\)`,String.raw`\(-\dfrac{2}{x\sqrt x}\)`],
s:String.raw`\[\begin{aligned}2x^{-\frac12}&\to-x^{-\frac32}=-\frac{1}{x\sqrt x}\end{aligned}\]<p>\(\boxed{\text{B}}\)</p>`},
{id:"d34q12",sec:"1D",kind:"mc",tech:"TF",q:String.raw`If \(f(x)=(x-2)^2\), then \(f'(3)\) is`,opts:[String.raw`\(1\)`,String.raw`\(2\)`,String.raw`\(4\)`,String.raw`\(6\)`,String.raw`\(0\)`],
s:String.raw`\[\begin{aligned}f(x)&=x^2-4x+4,\quad f'(x)=2x-4,\quad f'(3)=2\end{aligned}\]<p>\(\boxed{\text{B}}\)</p>`},
{id:"d34q13",sec:"1C",kind:"worded",tech:"CAS",q:String.raw`Let \(f(x)=x^{\frac23}(x-5)\) for \(x\gt 0\).`,parts:[String.raw`Expand and find \(f'(x)\).`,String.raw`Show that \(f'(x)=\dfrac{5(x-2)}{3x^{\frac13}}\).`,String.raw`Find the exact coordinates of the point where the gradient is zero.`],chk:["Simplify[D[x^(2/3)(x-5),x]-5(x-2)/(3x^(1/3)),x>0]","0"],
s:String.raw`\[\begin{aligned}\text{a}\quad f(x)&=x^{\frac53}-5x^{\frac23}\\f'(x)&=\tfrac53x^{\frac23}-\tfrac{10}{3}x^{-\frac13}\\\text{b}\quad&=\tfrac53x^{-\frac13}(x-2)=\frac{5(x-2)}{3x^{\frac13}}\\\text{c}\quad x&=2,\ f(2)=2^{\frac23}(-3)\\&\boxed{\left(2,\,-3\sqrt[3]{4}\right)}\end{aligned}\]`+MM(String.raw`f[x_] := x^(2/3) (x - 5);
Simplify[f'[x], x > 0]
Solve[f'[x] == 0, x]
f[2]`)}]});

D({d:35,type:"learn",ch:1,secs:["1E"],focus:"Differentiate composite functions with the chain rule: spot the inside and outside functions, differentiate the outside, then multiply by the derivative of the inside.",
summary:String.raw`<ul>
<li>A <b>composite</b> function has one function inside another: \(y=f(g(x))\). In \((3x^2-1)^4\) the inside is \(g(x)=3x^2-1\) and the outside is "raise to the power 4".</li>
<li><b>Chain rule</b>: \(\dfrac{d}{dx}f(g(x))=f'(g(x))\cdot g'(x)\). In Leibniz form, with \(u=g(x)\): \(\dfrac{dy}{dx}=\dfrac{dy}{du}\cdot\dfrac{du}{dx}\).</li>
<li><b>Power of a function</b>: \(\dfrac{d}{dx}\big[g(x)\big]^n=n\big[g(x)\big]^{n-1}g'(x)\). Roots and reciprocals become powers first: \(\sqrt{1-4x}=(1-4x)^{\frac12}\), \(\dfrac{1}{(2x+1)^3}=(2x+1)^{-3}\).</li>
<li>Shortcut for a linear inside: \(\dfrac{d}{dx}(ax+b)^n=an(ax+b)^{n-1}\).</li>
<li>The chain rule also gives \(\dfrac{d}{dx}f(kx)=kf'(kx)\) and \(\dfrac{d}{dx}\big[f(x)\big]^2=2f(x)f'(x)\) for functions given only by values.</li>
</ul>
<p><b>Method</b></p>
<ol><li>Name the inside: \(u=g(x)\). Write \(y\) in terms of \(u\).</li><li>Find \(\dfrac{dy}{du}\) (outside derivative, inside left alone) and \(\dfrac{du}{dx}\).</li><li>Multiply, then replace \(u\) by \(g(x)\).</li><li>Tidy: bring constants to the front, write negative powers as fractions.</li></ol>
<p class="warn"><b>Common mistakes.</b> Forgetting to multiply by \(g'(x)\): \(\frac{d}{dx}(2x+1)^3\) is \(6(2x+1)^2\), not \(3(2x+1)^2\). Differentiating the inside inside the bracket as well. Dropping the minus sign from a negative power. Leaving \(u\) in the final answer.</p>`,
examples:[{q:String.raw`Differentiate \(y=(3x^2-1)^4\).`,s:String.raw`\[\begin{aligned}u&=3x^2-1,\ y=u^4\\\frac{dy}{du}&=4u^3,\ \frac{du}{dx}=6x\\\frac{dy}{dx}&=4(3x^2-1)^3\cdot6x=\boxed{24x(3x^2-1)^3}\end{aligned}\]`},
{q:String.raw`Differentiate \(y=\sqrt{1-4x}\).`,s:String.raw`\[\begin{aligned}y&=(1-4x)^{\frac12}\\\frac{dy}{dx}&=\tfrac12(1-4x)^{-\frac12}\cdot(-4)=\boxed{-\frac{2}{\sqrt{1-4x}}}\end{aligned}\]`},
{q:String.raw`Find the gradient of \(f(x)=\dfrac{1}{(2x+1)^3}\) at \(x=0\).`,s:String.raw`\[\begin{aligned}f(x)&=(2x+1)^{-3}\\f'(x)&=-3(2x+1)^{-4}\cdot2=-\frac{6}{(2x+1)^4}\\f'(0)&=\boxed{-6}\end{aligned}\]`+MM(String.raw`f[x_] := 1/(2 x + 1)^3;
f'[x]
f'[0]`)}],
qs:[{id:"d35q1",sec:"1E",kind:"drill",tech:"TF",q:"Differentiate.",parts:[String.raw`\((2x+5)^3\)`,String.raw`\((1-x^2)^5\)`,String.raw`\((x^3+2x)^4\)`],chk:[["D[(2x+5)^3,x]","6(2x+5)^2"],["D[(1-x^2)^5,x]","-10x(1-x^2)^4"],["D[(x^3+2x)^4,x]","4(x^3+2x)^3(3x^2+2)"]],
s:String.raw`\[\begin{aligned}\text{a}\quad&3(2x+5)^2\cdot2=\boxed{6(2x+5)^2}\\\text{b}\quad&5(1-x^2)^4\cdot(-2x)=\boxed{-10x(1-x^2)^4}\\\text{c}\quad&\boxed{4(x^3+2x)^3(3x^2+2)}\end{aligned}\]`},
{id:"d35q2",sec:"1E",kind:"drill",tech:"TF",q:"Differentiate.",parts:[String.raw`\(\sqrt{x^2+9}\)`,String.raw`\(\dfrac{1}{4x-3}\)`,String.raw`\(\dfrac{3}{(x^2+1)^2}\)`,String.raw`\(\sqrt[3]{6x+1}\)`],chk:[["D[Sqrt[x^2+9],x]","x/Sqrt[x^2+9]"],["D[1/(4x-3),x]","-4/(4x-3)^2"],["D[3/(x^2+1)^2,x]","-12x/(x^2+1)^3"],["D[(6x+1)^(1/3),x]","2(6x+1)^(-2/3)"]],
s:String.raw`\[\begin{aligned}\text{a}\quad&\tfrac12(x^2+9)^{-\frac12}\cdot2x=\boxed{\frac{x}{\sqrt{x^2+9}}}\\\text{b}\quad&-(4x-3)^{-2}\cdot4=\boxed{-\frac{4}{(4x-3)^2}}\\\text{c}\quad&3\cdot(-2)(x^2+1)^{-3}\cdot2x=\boxed{-\frac{12x}{(x^2+1)^3}}\\\text{d}\quad&\tfrac13(6x+1)^{-\frac23}\cdot6=\boxed{\frac{2}{\sqrt[3]{(6x+1)^2}}}\end{aligned}\]`},
{id:"d35q3",sec:"1E",kind:"drill",tech:"TF",q:String.raw`Let \(f(x)=(x^2-3)^3\). Find \(f'(2)\) and \(f'(0)\).`,
s:String.raw`\[\begin{aligned}f'(x)&=3(x^2-3)^2\cdot2x=6x(x^2-3)^2\\f'(2)&=12(1)^2=\boxed{12}\\f'(0)&=\boxed{0}\end{aligned}\]`},
{id:"d35q4",sec:"1E",kind:"worded",tech:"TF",q:String.raw`Let \(y=\sqrt{2x+1}\).`,parts:[String.raw`Find the gradient at \(x=4\).`,String.raw`Find the point where the gradient is \(1\).`],
s:String.raw`\[\begin{aligned}\frac{dy}{dx}&=\tfrac12(2x+1)^{-\frac12}\cdot2=\frac{1}{\sqrt{2x+1}}\\\text{a}\quad x=4:&\ \frac{1}{\sqrt9}=\boxed{\tfrac13}\\\text{b}\quad\frac{1}{\sqrt{2x+1}}&=1\Rightarrow 2x+1=1\Rightarrow x=0\\&\boxed{(0,1)}\end{aligned}\]`},
{id:"d35q5",sec:"1E",kind:"worded",tech:"TF",q:String.raw`Find the coordinates of all points on \(y=(x^2-4)^3\) where the gradient is zero.`,
s:String.raw`\[\begin{aligned}\frac{dy}{dx}&=3(x^2-4)^2\cdot2x=6x(x^2-4)^2=0\\x&=0\ \text{or}\ x=\pm2\\&\boxed{(0,-64),\ (2,0),\ (-2,0)}\end{aligned}\]`},
{id:"d35q6",sec:"1E",kind:"worded",tech:"TF",q:String.raw`Let \(y=u^3\) where \(u=2x^2-1\). Use \(\dfrac{dy}{dx}=\dfrac{dy}{du}\cdot\dfrac{du}{dx}\) to find \(\dfrac{dy}{dx}\), and evaluate it at \(x=1\).`,
s:String.raw`\[\begin{aligned}\frac{dy}{du}&=3u^2,\quad\frac{du}{dx}=4x\\\frac{dy}{dx}&=3(2x^2-1)^2\cdot4x=12x(2x^2-1)^2\\x=1:&\ 12(1)^2=\boxed{12}\end{aligned}\]`},
{id:"d35q7",sec:"1E",kind:"worded",tech:"TF",q:String.raw`Let \(f(x)=(ax+1)^4\), where \(a\) is a constant. If \(f'(0)=12\), find \(a\) and then \(f'(1)\).`,
s:String.raw`\[\begin{aligned}f'(x)&=4a(ax+1)^3\\f'(0)&=4a=12\Rightarrow a=3\\f'(1)&=12(4)^3=768\\&\boxed{a=3,\ f'(1)=768}\end{aligned}\]`},
{id:"d35q8",sec:"1E",kind:"worded",tech:"TF",q:String.raw`A function \(f\) has \(f(2)=5\), \(f'(2)=-1\) and \(f'(6)=4\). Let \(g(x)=f(3x)\) and \(h(x)=\big[f(x)\big]^2\). Find \(g'(2)\) and \(h'(2)\).`,
s:String.raw`\[\begin{aligned}g'(x)&=3f'(3x)\Rightarrow g'(2)=3f'(6)=\boxed{12}\\h'(x)&=2f(x)f'(x)\Rightarrow h'(2)=2(5)(-1)=\boxed{-10}\end{aligned}\]`},
{id:"d35q9",sec:"1E",kind:"worded",tech:"TF",q:String.raw`Let \(f(x)=x^2+1\) and \(g(x)=\sqrt x\), \(x\gt 0\).`,parts:[String.raw`Find \(\dfrac{d}{dx}f(g(x))\) by simplifying \(f(g(x))\) first, then check it with the chain rule.`,String.raw`Find \(\dfrac{d}{dx}g(f(x))\).`],
s:String.raw`<p>a. \(f(g(x))=(\sqrt x)^2+1=x+1\), so the derivative is \(1\). Chain rule: \(f'(g(x))\,g'(x)=2\sqrt x\cdot\dfrac{1}{2\sqrt x}=1\). \(\boxed{1}\)</p><p>b</p>\[\begin{aligned}g(f(x))&=\sqrt{x^2+1}\\\frac{d}{dx}&=\boxed{\frac{x}{\sqrt{x^2+1}}}\end{aligned}\]`},
{id:"d35q10",sec:"1E",kind:"mc",tech:"TF",q:String.raw`\(\dfrac{d}{dx}\left(\dfrac{1}{5-2x}\right)\) is`,opts:[String.raw`\(-\dfrac{1}{(5-2x)^2}\)`,String.raw`\(\dfrac{2}{(5-2x)^2}\)`,String.raw`\(-\dfrac{2}{(5-2x)^2}\)`,String.raw`\(\dfrac{1}{(5-2x)^2}\)`,String.raw`\(\dfrac{1}{2(5-2x)^2}\)`],
s:String.raw`\[\begin{aligned}(5-2x)^{-1}&\to-(5-2x)^{-2}\cdot(-2)=\frac{2}{(5-2x)^2}\end{aligned}\]<p>\(\boxed{\text{B}}\)</p>`},
{id:"d35q11",sec:"1E",kind:"mc",tech:"TF",q:String.raw`If \(y=(x^2+1)^n\) and \(\dfrac{dy}{dx}=24\) when \(x=1\), then \(n\) is`,opts:[String.raw`\(2\)`,String.raw`\(3\)`,String.raw`\(4\)`,String.raw`\(6\)`,String.raw`\(12\)`],
s:String.raw`\[\begin{aligned}\frac{dy}{dx}&=n(x^2+1)^{n-1}\cdot2x\\x=1:\ n\cdot2^{n-1}\cdot2&=n\cdot2^n=24\Rightarrow n=3\end{aligned}\]<p>\(\boxed{\text{B}}\)</p>`},
{id:"d35q12",sec:"1E",kind:"worded",tech:"CAS",q:String.raw`Find the exact coordinates of the points on \(y=(x^2-4x+1)^3\) where the tangent is horizontal.`,chk:["Union[x/.Solve[D[(x^2-4x+1)^3,x]==0,x]]","Union[{2,2-Sqrt[3],2+Sqrt[3]}]"],
s:String.raw`\[\begin{aligned}\frac{dy}{dx}&=3(x^2-4x+1)^2(2x-4)=0\\x&=2\quad\text{or}\quad x^2-4x+1=0\Rightarrow x=2\pm\sqrt3\\x=2:\ y&=(4-8+1)^3=-27\\x=2\pm\sqrt3:\ y&=0\\&\boxed{(2,-27),\ (2-\sqrt3,0),\ (2+\sqrt3,0)}\end{aligned}\]`+MM(String.raw`y[x_] := (x^2 - 4 x + 1)^3;
Factor[y'[x]]
sols = Solve[y'[x] == 0, x]
{x, y[x]} /. sols`)}]});

D({d:36,type:"learn",ch:1,secs:["1F","1G"],focus:"Differentiate products and quotients, combine them with the chain rule, and factorise the result so that solving f'(x) = 0 is easy.",
summary:String.raw`<ul>
<li><b>Product rule</b> (1F): if \(y=uv\), then \(\dfrac{dy}{dx}=u'v+uv'\).</li>
<li><b>Quotient rule</b> (1G): if \(y=\dfrac uv\), then \(\dfrac{dy}{dx}=\dfrac{u'v-uv'}{v^2}\). The order matters: "derivative of top times bottom, minus top times derivative of bottom".</li>
<li>Either rule can include a chain rule step, for example \(v=(3x-1)^4\Rightarrow v'=12(3x-1)^3\).</li>
<li><b>Factorise</b> the result: take out each common factor to its lowest power. \(2x(3x-1)^4+12x^2(3x-1)^3=2x(3x-1)^3\big[(3x-1)+6x\big]\).</li>
<li>A quotient with a constant numerator is quicker as a negative power with the chain rule. A quotient with a single-term denominator is quicker split into separate terms.</li>
</ul>
<p><b>Method</b></p>
<ol><li>Write \(u=\ldots\) and \(v=\ldots\) on separate lines.</li><li>Find \(u'\) and \(v'\), using the chain rule where needed.</li><li>Substitute into the rule. Leave \(v^2\) unexpanded.</li><li>Factorise the numerator (or the whole product) before simplifying or solving.</li></ol>
<p class="warn"><b>Common mistakes.</b> \((uv)'\ne u'v'\). Reversing the quotient numerator, which flips the sign. Forgetting the chain rule on \(v\). Expanding everything instead of factorising, which makes \(f'(x)=0\) hard to solve.</p>`,
examples:[{q:String.raw`Differentiate \(y=x^2(3x-1)^4\) and factorise.`,s:String.raw`\[\begin{aligned}u&=x^2,\ u'=2x;\quad v=(3x-1)^4,\ v'=12(3x-1)^3\\\frac{dy}{dx}&=2x(3x-1)^4+12x^2(3x-1)^3\\&=2x(3x-1)^3\big[(3x-1)+6x\big]\\&=\boxed{2x(3x-1)^3(9x-1)}\end{aligned}\]`},
{q:String.raw`Differentiate \(y=\dfrac{2x+1}{x-3}\).`,s:String.raw`\[\begin{aligned}u&=2x+1,\ u'=2;\quad v=x-3,\ v'=1\\\frac{dy}{dx}&=\frac{2(x-3)-(2x+1)(1)}{(x-3)^2}=\boxed{-\frac{7}{(x-3)^2}}\end{aligned}\]`},
{q:String.raw`Find where the gradient of \(y=x\sqrt{4-x}\) is zero.`,s:String.raw`\[\begin{aligned}\frac{dy}{dx}&=\sqrt{4-x}+x\cdot\frac{-1}{2\sqrt{4-x}}\\&=\frac{2(4-x)-x}{2\sqrt{4-x}}=\frac{8-3x}{2\sqrt{4-x}}\\8-3x&=0\Rightarrow\boxed{x=\tfrac83}\end{aligned}\]`+MM(String.raw`y[x_] := x Sqrt[4 - x];
Together[y'[x]]
Solve[y'[x] == 0, x]`)}],
qs:[{id:"d36q1",sec:"1F",kind:"drill",tech:"TF",q:"Differentiate using the product rule and factorise.",parts:[String.raw`\(x^3(x+2)^2\)`,String.raw`\((x+1)(x-2)^3\)`,String.raw`\(x^2\sqrt{x+1}\)`],chk:[["Factor[D[x^3(x+2)^2,x]]","x^2(x+2)(5x+6)"],["Factor[D[(x+1)(x-2)^3,x]]","(x-2)^2(4x+1)"],["D[x^2 Sqrt[x+1],x]","x(5x+4)/(2Sqrt[x+1])"]],
s:String.raw`\[\begin{aligned}\text{a}\quad&3x^2(x+2)^2+2x^3(x+2)=x^2(x+2)\big[3(x+2)+2x\big]=\boxed{x^2(x+2)(5x+6)}\\\text{b}\quad&(x-2)^3+3(x+1)(x-2)^2=(x-2)^2\big[(x-2)+3(x+1)\big]=\boxed{(x-2)^2(4x+1)}\\\text{c}\quad&2x\sqrt{x+1}+\frac{x^2}{2\sqrt{x+1}}=\frac{4x(x+1)+x^2}{2\sqrt{x+1}}=\boxed{\frac{x(5x+4)}{2\sqrt{x+1}}}\end{aligned}\]`},
{id:"d36q2",sec:"1G",kind:"drill",tech:"TF",q:"Differentiate using the quotient rule.",parts:[String.raw`\(\dfrac{x}{x+1}\)`,String.raw`\(\dfrac{x^2}{2x-1}\)`,String.raw`\(\dfrac{3-x}{x^2+1}\)`],chk:[["D[x/(x+1),x]","1/(x+1)^2"],["D[x^2/(2x-1),x]","2x(x-1)/(2x-1)^2"],["D[(3-x)/(x^2+1),x]","(x^2-6x-1)/(x^2+1)^2"]],
s:String.raw`\[\begin{aligned}\text{a}\quad&\frac{(x+1)-x}{(x+1)^2}=\boxed{\frac{1}{(x+1)^2}}\\\text{b}\quad&\frac{2x(2x-1)-2x^2}{(2x-1)^2}=\boxed{\frac{2x(x-1)}{(2x-1)^2}}\\\text{c}\quad&\frac{-(x^2+1)-(3-x)(2x)}{(x^2+1)^2}=\boxed{\frac{x^2-6x-1}{(x^2+1)^2}}\end{aligned}\]`},
{id:"d36q3",sec:"1F",kind:"worded",tech:"TF",q:String.raw`Let \(f(x)=x(x-3)^2\). Find \(f'(x)\) in factorised form and the coordinates of the points where the gradient is zero.`,
s:String.raw`\[\begin{aligned}f'(x)&=(x-3)^2+2x(x-3)=(x-3)(3x-3)=3(x-1)(x-3)\\f(1)&=1\cdot4=4,\quad f(3)=0\\&\boxed{(1,4)\text{ and }(3,0)}\end{aligned}\]`},
{id:"d36q4",sec:"1G",kind:"worded",tech:"TF",q:String.raw`Let \(y=\dfrac{x}{x^2+4}\). Find \(\dfrac{dy}{dx}\) and the points where the gradient is zero.`,
s:String.raw`\[\begin{aligned}\frac{dy}{dx}&=\frac{(x^2+4)-x(2x)}{(x^2+4)^2}=\frac{4-x^2}{(x^2+4)^2}\\4-x^2&=0\Rightarrow x=\pm2\\&\boxed{\left(2,\tfrac14\right)\text{ and }\left(-2,-\tfrac14\right)}\end{aligned}\]`},
{id:"d36q5",sec:"1G",kind:"worded",tech:"TF",q:String.raw`Let \(y=\dfrac{x+1}{x-1}\), \(x\ne1\). Find the gradient at \((2,3)\) and show that the gradient is negative everywhere it is defined.`,
s:String.raw`\[\begin{aligned}\frac{dy}{dx}&=\frac{(x-1)-(x+1)}{(x-1)^2}=-\frac{2}{(x-1)^2}\\x=2:&\ \boxed{-2}\end{aligned}\]<p>\((x-1)^2\gt 0\) for \(x\ne1\), so \(-\dfrac{2}{(x-1)^2}\lt 0\) everywhere.</p>`},
{id:"d36q6",sec:"1F",kind:"worded",tech:"TF",q:String.raw`Let \(f(x)=(2x-1)^3(x+2)^2\). Show that \(f'(x)=10(2x-1)^2(x+2)(x+1)\) and state where \(f'(x)=0\).`,chk:["Factor[D[(2x-1)^3(x+2)^2,x]]","10(2x-1)^2(x+2)(x+1)"],
s:String.raw`\[\begin{aligned}f'(x)&=6(2x-1)^2(x+2)^2+2(2x-1)^3(x+2)\\&=2(2x-1)^2(x+2)\big[3(x+2)+(2x-1)\big]\\&=2(2x-1)^2(x+2)(5x+5)=10(2x-1)^2(x+2)(x+1)\\&\boxed{x=\tfrac12,\ -2,\ -1}\end{aligned}\]`},
{id:"d36q7",sec:"1F",kind:"worded",tech:"TF",q:String.raw`Functions \(f\) and \(g\) satisfy \(f(1)=2\), \(f'(1)=3\), \(g(1)=-1\) and \(g'(1)=4\). Find the derivative at \(x=1\) of`,parts:[String.raw`\(f(x)g(x)\)`,String.raw`\(\dfrac{f(x)}{g(x)}\)`,String.raw`\(\dfrac{g(x)}{f(x)}\)`],
s:String.raw`\[\begin{aligned}\text{a}\quad&f'g+fg'=3(-1)+2(4)=\boxed{5}\\\text{b}\quad&\frac{f'g-fg'}{g^2}=\frac{3(-1)-2(4)}{1}=\boxed{-11}\\\text{c}\quad&\frac{g'f-gf'}{f^2}=\frac{4(2)-(-1)(3)}{4}=\boxed{\tfrac{11}{4}}\end{aligned}\]`},
{id:"d36q8",sec:"1G",kind:"worded",tech:"TF",q:String.raw`Differentiate \(y=\dfrac{4}{x^2+1}\) twice over: once with the quotient rule and once as \(4(x^2+1)^{-1}\) with the chain rule. Which is quicker?`,
s:String.raw`\[\begin{aligned}\text{Quotient}:\ &\frac{0\cdot(x^2+1)-4(2x)}{(x^2+1)^2}=-\frac{8x}{(x^2+1)^2}\\\text{Chain}:\ &-4(x^2+1)^{-2}\cdot2x=-\frac{8x}{(x^2+1)^2}\\&\boxed{-\frac{8x}{(x^2+1)^2}}\end{aligned}\]<p>The chain rule is quicker when the numerator is a constant.</p>`},
{id:"d36q9",sec:"1G",kind:"proof",tech:"TF",q:String.raw`Let \(y=\dfrac{1-x}{1+x}\). Show that \((1+x)^2\dfrac{dy}{dx}+2=0\).`,
s:String.raw`\[\begin{aligned}\frac{dy}{dx}&=\frac{-1(1+x)-(1-x)(1)}{(1+x)^2}=\frac{-2}{(1+x)^2}\\(1+x)^2\frac{dy}{dx}+2&=-2+2=0\end{aligned}\]<p>\(\boxed{\text{Shown}}\)</p>`},
{id:"d36q10",sec:"1G",kind:"mc",tech:"TF",q:String.raw`The gradient of \(y=\dfrac{x}{x-2}\) at \(x=3\) is`,opts:[String.raw`\(-2\)`,String.raw`\(2\)`,String.raw`\(-\frac12\)`,String.raw`\(3\)`,String.raw`\(-3\)`],
s:String.raw`\[\begin{aligned}\frac{dy}{dx}&=\frac{(x-2)-x}{(x-2)^2}=\frac{-2}{(x-2)^2}\to-2\end{aligned}\]<p>\(\boxed{\text{A}}\)</p>`},
{id:"d36q11",sec:"1F",kind:"mc",tech:"TF",q:String.raw`If \(y=uv\) with \(u(2)=3\), \(u'(2)=1\), \(v(2)=-2\) and \(v'(2)=5\), then \(\dfrac{dy}{dx}\) at \(x=2\) is`,opts:[String.raw`\(5\)`,String.raw`\(13\)`,String.raw`\(-17\)`,String.raw`\(17\)`,String.raw`\(3\)`],
s:String.raw`\[\begin{aligned}u'v+uv'&=1(-2)+3(5)=13\end{aligned}\]<p>\(\boxed{\text{B}}\)</p>`},
{id:"d36q12",sec:"1G",kind:"worded",tech:"CAS",q:String.raw`Let \(f(x)=\dfrac{x^2-1}{x^2+x+1}\).`,parts:[String.raw`Show that \(f'(x)=\dfrac{x^2+4x+1}{(x^2+x+1)^2}\).`,String.raw`Find the exact \(x\)-values where the gradient is zero.`,String.raw`Use CAS to give the corresponding \(y\)-values correct to three decimal places.`],chk:["Together[D[(x^2-1)/(x^2+x+1),x]]","(x^2+4x+1)/(x^2+x+1)^2"],
s:String.raw`\[\begin{aligned}\text{a}\quad f'(x)&=\frac{2x(x^2+x+1)-(x^2-1)(2x+1)}{(x^2+x+1)^2}\\&=\frac{(2x^3+2x^2+2x)-(2x^3+x^2-2x-1)}{(x^2+x+1)^2}=\frac{x^2+4x+1}{(x^2+x+1)^2}\\\text{b}\quad x^2+4x+1&=0\Rightarrow\boxed{x=-2\pm\sqrt3}\\\text{c}\quad f(-2+\sqrt3)&\approx\boxed{-1.155},\quad f(-2-\sqrt3)\approx\boxed{1.155}\end{aligned}\]`+MM(String.raw`f[x_] := (x^2 - 1)/(x^2 + x + 1);
Together[f'[x]]
Solve[f'[x] == 0, x]
N[{f[-2 + Sqrt[3]], f[-2 - Sqrt[3]]}]`)}]});

D({d:37,type:"learn",ch:1,secs:["1H","1I"],focus:"Add the exponential, logarithmic and circular functions to your toolkit, and combine them with the chain, product and quotient rules.",
summary:String.raw`<ul>
<li><b>Exponential</b> (1H): \(\dfrac{d}{dx}e^x=e^x\), \(\dfrac{d}{dx}e^{kx}=ke^{kx}\), \(\dfrac{d}{dx}e^{g(x)}=g'(x)e^{g(x)}\).</li>
<li><b>Logarithm</b>: \(\dfrac{d}{dx}\log_e x=\dfrac1x\) for \(x\gt 0\), and \(\dfrac{d}{dx}\log_e\big(g(x)\big)=\dfrac{g'(x)}{g(x)}\). Note \(\dfrac{d}{dx}\log_e(kx)=\dfrac1x\), because \(\log_e(kx)=\log_e k+\log_e x\).</li>
<li>Use log laws <i>before</i> differentiating: \(\log_e(x^3)=3\log_e x\), \(\log_e\dfrac{a}{b}=\log_e a-\log_e b\), \(\log_e\sqrt{u}=\tfrac12\log_e u\).</li>
<li><b>Circular</b> (1I), \(x\) in radians: \(\dfrac{d}{dx}\sin x=\cos x\), \(\dfrac{d}{dx}\cos x=-\sin x\), \(\dfrac{d}{dx}\tan x=\dfrac{1}{\cos^2x}\). With a constant inside: \(\dfrac{d}{dx}\sin(kx)=k\cos(kx)\), \(\dfrac{d}{dx}\cos(kx)=-k\sin(kx)\), \(\dfrac{d}{dx}\tan(kx)=\dfrac{k}{\cos^2(kx)}\).</li>
<li>Powers of trig functions use the chain rule: \(\sin^3x=(\sin x)^3\to3\sin^2x\cos x\).</li>
</ul>
<p><b>Method</b></p>
<ol><li>Simplify with index or log laws where possible.</li><li>Decide the outermost structure: product, quotient, or one function of another.</li><li>Apply the standard derivative, multiplying by the inside's derivative.</li><li>Factor out common exponentials, such as \(e^{2x}\), before solving \(f'(x)=0\). Remember \(e^{u}\gt 0\) for all \(u\).</li></ol>
<p class="warn"><b>Common mistakes.</b> \(\frac{d}{dx}e^{2x}=e^{2x}\) (forgot the \(2\)). \(\frac{d}{dx}\log_e(2x)=\frac2x\) (it is \(\frac1x\)). Sign error on \(\frac{d}{dx}\cos x\). Using degrees. Dividing by \(e^x\) is fine, but never "cancel" a sum.</p>`,
examples:[{q:String.raw`Differentiate \(y=e^{3x}\sin(2x)\).`,s:String.raw`\[\begin{aligned}\frac{dy}{dx}&=3e^{3x}\sin(2x)+2e^{3x}\cos(2x)\\&=\boxed{e^{3x}\big(3\sin(2x)+2\cos(2x)\big)}\end{aligned}\]`},
{q:String.raw`Differentiate \(y=\log_e(x^2+1)\).`,s:String.raw`\[\begin{aligned}\frac{dy}{dx}&=\frac{2x}{x^2+1}\end{aligned}\]<p>\(\boxed{\dfrac{2x}{x^2+1}}\)</p>`},
{q:String.raw`Let \(f(x)=\tan(2x)\). Find \(f'\!\left(\frac\pi8\right)\).`,s:String.raw`\[\begin{aligned}f'(x)&=\frac{2}{\cos^2(2x)}\\f'\left(\tfrac\pi8\right)&=\frac{2}{\cos^2\frac\pi4}=\frac{2}{\frac12}=\boxed{4}\end{aligned}\]`+MM(String.raw`f[x_] := Tan[2 x];
f'[Pi/8]`)}],
qs:[{id:"d37q1",sec:"1H",kind:"drill",tech:"TF",q:"Differentiate.",parts:[String.raw`\(e^{5x}\)`,String.raw`\(3e^{-x/2}\)`,String.raw`\(e^{x^2-1}\)`,String.raw`\(xe^{2x}\)`],chk:[["D[3E^(-x/2),x]","-3/2 E^(-x/2)"],["D[x E^(2x),x]","E^(2x)(1+2x)"]],
s:String.raw`\[\begin{aligned}\text{a}\quad&\boxed{5e^{5x}}\\\text{b}\quad&\boxed{-\tfrac32e^{-x/2}}\\\text{c}\quad&\boxed{2xe^{x^2-1}}\\\text{d}\quad&e^{2x}+2xe^{2x}=\boxed{e^{2x}(1+2x)}\end{aligned}\]`},
{id:"d37q2",sec:"1H",kind:"drill",tech:"TF",q:"Differentiate.",parts:[String.raw`\(\log_e(3x)\)`,String.raw`\(\log_e(2x-5)\)`,String.raw`\(\log_e(x^3)\)`,String.raw`\(\log_e\sqrt{x+1}\)`],chk:[["D[Log[2x-5],x]","2/(2x-5)"],["D[Log[Sqrt[x+1]],x]","1/(2(x+1))"]],
s:String.raw`\[\begin{aligned}\text{a}\quad&\boxed{\tfrac1x}\\\text{b}\quad&\boxed{\frac{2}{2x-5}}\\\text{c}\quad 3\log_e x&\to\boxed{\tfrac3x}\\\text{d}\quad\tfrac12\log_e(x+1)&\to\boxed{\frac{1}{2(x+1)}}\end{aligned}\]`},
{id:"d37q3",sec:"1I",kind:"drill",tech:"TF",q:"Differentiate.",parts:[String.raw`\(\sin(3x)\)`,String.raw`\(2\cos\left(\frac x2\right)\)`,String.raw`\(\tan(4x)\)`,String.raw`\(\sin^2x\)`],chk:[["D[2Cos[x/2],x]","-Sin[x/2]"],["D[Sin[x]^2,x]","Sin[2x]"]],
s:String.raw`\[\begin{aligned}\text{a}\quad&\boxed{3\cos(3x)}\\\text{b}\quad&2\cdot\left(-\tfrac12\right)\sin\left(\tfrac x2\right)=\boxed{-\sin\left(\tfrac x2\right)}\\\text{c}\quad&\boxed{\frac{4}{\cos^2(4x)}}\\\text{d}\quad&\boxed{2\sin x\cos x}=\sin(2x)\end{aligned}\]`},
{id:"d37q4",sec:"1H",kind:"drill",tech:"TF",q:"Differentiate.",parts:[String.raw`\(e^x\cos x\)`,String.raw`\(\dfrac{\log_e x}{x}\)`,String.raw`\(x^2\log_e x\)`],chk:[["D[E^x Cos[x],x]","E^x(Cos[x]-Sin[x])"],["D[Log[x]/x,x]","(1-Log[x])/x^2"],["D[x^2 Log[x],x]","x(2Log[x]+1)"]],
s:String.raw`\[\begin{aligned}\text{a}\quad&e^x\cos x-e^x\sin x=\boxed{e^x(\cos x-\sin x)}\\\text{b}\quad&\frac{\frac1x\cdot x-\log_e x}{x^2}=\boxed{\frac{1-\log_e x}{x^2}}\\\text{c}\quad&2x\log_e x+x^2\cdot\tfrac1x=\boxed{x(2\log_e x+1)}\end{aligned}\]`},
{id:"d37q5",sec:"1H",kind:"worded",tech:"TF",q:String.raw`Let \(f(x)=e^{2x}-4e^x\). Find \(f'(x)\), and find the exact coordinates of the point where \(f'(x)=0\).`,
s:String.raw`\[\begin{aligned}f'(x)&=2e^{2x}-4e^x=2e^x(e^x-2)\\e^x&\gt 0,\ \text{so }e^x=2\Rightarrow x=\log_e2\\f(\log_e2)&=4-8=-4\\&\boxed{(\log_e2,\,-4)}\end{aligned}\]`},
{id:"d37q6",sec:"1H",kind:"worded",tech:"TF",q:String.raw`Find the coordinates of the point on \(y=x\log_e x\), \(x\gt 0\), where the gradient is zero.`,
s:String.raw`\[\begin{aligned}\frac{dy}{dx}&=\log_e x+1=0\Rightarrow x=e^{-1}\\y&=e^{-1}\cdot(-1)\\&\boxed{\left(\tfrac1e,-\tfrac1e\right)}\end{aligned}\]`},
{id:"d37q7",sec:"1I",kind:"worded",tech:"TF",q:String.raw`Let \(y=\sin x+\cos x\). Find all \(x\in[0,2\pi]\) where the gradient is zero.`,
s:String.raw`\[\begin{aligned}\frac{dy}{dx}&=\cos x-\sin x=0\\\tan x&=1\\x&=\boxed{\tfrac\pi4,\ \tfrac{5\pi}4}\end{aligned}\]`},
{id:"d37q8",sec:"1I",kind:"worded",tech:"TF",q:String.raw`Let \(f(x)=e^{-x}\sin x\). Show that \(f'(x)=e^{-x}(\cos x-\sin x)\) and find \(x\in[0,\pi]\) with \(f'(x)=0\).`,
s:String.raw`\[\begin{aligned}f'(x)&=-e^{-x}\sin x+e^{-x}\cos x=e^{-x}(\cos x-\sin x)\\e^{-x}&\gt 0\Rightarrow\cos x=\sin x\Rightarrow\boxed{x=\tfrac\pi4}\end{aligned}\]`},
{id:"d37q9",sec:"1H",kind:"worded",tech:"TF",q:String.raw`For \(x\gt 1\), let \(f(x)=\log_e\left(\dfrac{x+1}{x-1}\right)\). Use log laws to find \(f'(x)\) in simplest form.`,chk:["Simplify[D[Log[(x+1)/(x-1)],x]]","-2/(x^2-1)"],
s:String.raw`\[\begin{aligned}f(x)&=\log_e(x+1)-\log_e(x-1)\\f'(x)&=\frac{1}{x+1}-\frac{1}{x-1}=\frac{(x-1)-(x+1)}{x^2-1}=\boxed{-\frac{2}{x^2-1}}\end{aligned}\]`},
{id:"d37q10",sec:"1H",kind:"mc",tech:"TF",q:String.raw`\(\dfrac{d}{dx}e^{\sin x}\) is`,opts:[String.raw`\(e^{\cos x}\)`,String.raw`\(\cos x\,e^{\sin x}\)`,String.raw`\(\sin x\,e^{\sin x-1}\)`,String.raw`\(e^{\sin x}\)`,String.raw`\(-\cos x\,e^{\sin x}\)`],
s:String.raw`<p>Outside \(e^u\), inside \(\sin x\). \(\boxed{\text{B}}\)</p>`},
{id:"d37q11",sec:"1H",kind:"mc",tech:"TF",q:String.raw`If \(f(x)=\log_e(4x^2)\), then \(f'(1)\) is`,opts:[String.raw`\(\frac14\)`,String.raw`\(\frac12\)`,String.raw`\(2\)`,String.raw`\(8\)`,String.raw`\(4\)`],
s:String.raw`\[\begin{aligned}f(x)&=\log_e4+2\log_e x,\quad f'(x)=\frac2x,\quad f'(1)=2\end{aligned}\]<p>\(\boxed{\text{C}}\)</p>`},
{id:"d37q12",sec:"1I",kind:"mc",tech:"TF",q:String.raw`\(\dfrac{d}{dx}\cos^3x\) is`,opts:[String.raw`\(3\cos^2x\)`,String.raw`\(-3\sin^2x\)`,String.raw`\(-3\cos^2x\sin x\)`,String.raw`\(3\cos^2x\sin x\)`,String.raw`\(-\sin^3x\)`],
s:String.raw`\[\begin{aligned}3(\cos x)^2\cdot(-\sin x)\end{aligned}\]<p>\(\boxed{\text{C}}\)</p>`},
{id:"d37q13",sec:"1I",kind:"worded",tech:"CAS",q:String.raw`Let \(f(x)=e^x\sin(2x)\) for \(x\in[0,\pi]\).`,parts:[String.raw`Show that \(f'(x)=e^x\big(\sin(2x)+2\cos(2x)\big)\).`,String.raw`Use CAS to solve \(f'(x)=0\) on \([0,\pi]\), giving answers to three decimal places.`],
s:String.raw`<p>a. Product rule: \(e^x\sin(2x)+e^x\cdot2\cos(2x)\).</p><p>b. \(e^x\gt 0\), so \(\sin(2x)+2\cos(2x)=0\), that is \(\tan(2x)=-2\).</p>\[\begin{aligned}2x&=\pi-\tan^{-1}2\ \text{or}\ 2\pi-\tan^{-1}2\\&\boxed{x\approx1.017\ \text{or}\ x\approx2.588}\end{aligned}\]`+MM(String.raw`f[x_] := E^x Sin[2 x];
Simplify[f'[x]]
NSolve[f'[x] == 0 && 0 <= x <= Pi, x]`)}]});

D({d:38,type:"review",ch:1,secs:[],focus:"Test every differentiation rule from Part 1 under exam conditions: technology-free short answers, multiple choice and two extended problems.",est:110,
summary:String.raw`<p>Checklist before you start: first principles; power rule with negative and fractional powers; chain rule; product and quotient rules with factorised answers; \(e^{kx}\), \(\log_e\), \(\sin\), \(\cos\), \(\tan\) with an inner function; using log laws first. Do Section A and the multiple choice without a calculator, timing yourself.</p>`,examples:[],
qs:[{id:"d38q1",sec:"Review",kind:"drill",tech:"TF",q:String.raw`<b>Section A, technology-free.</b> Differentiate.`,parts:[String.raw`\((3x^2-1)^5\)`,String.raw`\(x^2e^{-3x}\)`,String.raw`\(\log_e(\cos x)\)`,String.raw`\(\dfrac{\sin x}{1+\cos x}\)`],chk:[["D[x^2 E^(-3x),x]","x E^(-3x)(2-3x)"],["D[Log[Cos[x]],x]","-Tan[x]"],["Simplify[D[Sin[x]/(1+Cos[x]),x]]","1/(1+Cos[x])"]],
s:String.raw`\[\begin{aligned}\text{a}\quad&\boxed{30x(3x^2-1)^4}\\\text{b}\quad&2xe^{-3x}-3x^2e^{-3x}=\boxed{xe^{-3x}(2-3x)}\\\text{c}\quad&\frac{-\sin x}{\cos x}=\boxed{-\tan x}\\\text{d}\quad&\frac{\cos x(1+\cos x)+\sin^2x}{(1+\cos x)^2}=\frac{\cos x+1}{(1+\cos x)^2}=\boxed{\frac{1}{1+\cos x}}\end{aligned}\]`},
{id:"d38q2",sec:"Review",kind:"drill",tech:"TF",q:String.raw`Let \(f(x)=x\sqrt{x+3}\). Find \(f'(1)\).`,
s:String.raw`\[\begin{aligned}f'(x)&=\sqrt{x+3}+\frac{x}{2\sqrt{x+3}}=\frac{3x+6}{2\sqrt{x+3}}\\f'(1)&=\frac{9}{2\cdot2}=\boxed{\tfrac94}\end{aligned}\]`},
{id:"d38q3",sec:"Review",kind:"drill",tech:"TF",q:String.raw`Use first principles to find the derivative of \(f(x)=x^2-6x+1\).`,
s:String.raw`\[\begin{aligned}f(x+h)-f(x)&=2xh+h^2-6h\\\frac{f(x+h)-f(x)}{h}&=2x+h-6\to\boxed{2x-6}\end{aligned}\]`},
{id:"d38q4",sec:"Review",kind:"worded",tech:"TF",q:String.raw`Let \(f(x)=e^{2x}\) and \(g(x)=\log_e x\), \(x\gt 0\). Find \(\dfrac{d}{dx}f(g(x))\) in two ways: by simplifying \(f(g(x))\) first, and by the chain rule.`,
s:String.raw`<p>Simplify first: \(f(g(x))=e^{2\log_e x}=e^{\log_e x^2}=x^2\), so the derivative is \(2x\).</p>\[\begin{aligned}\text{Chain rule}:\ f'(g(x))g'(x)&=2e^{2\log_e x}\cdot\frac1x=2x^2\cdot\frac1x=\boxed{2x}\end{aligned}\]`},
{id:"d38q5",sec:"Review",kind:"mc",tech:"TF",q:String.raw`\(\dfrac{d}{dx}\sin(x^2)\) is`,opts:[String.raw`\(\cos(x^2)\)`,String.raw`\(2x\cos(x^2)\)`,String.raw`\(2\sin x\cos x\)`,String.raw`\(-2x\cos(x^2)\)`,String.raw`\(x^2\cos(x^2)\)`],s:String.raw`<p>\(\boxed{\text{B}}\)</p>`},
{id:"d38q6",sec:"Review",kind:"mc",tech:"TF",q:String.raw`If \(y=\log_e(5x)\), then \(\dfrac{dy}{dx}\) at \(x=2\) is`,opts:[String.raw`\(\frac52\)`,String.raw`\(\frac{1}{10}\)`,String.raw`\(\frac12\)`,String.raw`\(5\)`,String.raw`\(\log_e10\)`],s:String.raw`<p>\(\frac{dy}{dx}=\frac1x\). \(\boxed{\text{C}}\)</p>`},
{id:"d38q7",sec:"Review",kind:"mc",tech:"TF",q:String.raw`The derivative of \(\dfrac{x^2+1}{x}\) is`,opts:[String.raw`\(2x\)`,String.raw`\(1+\dfrac{1}{x^2}\)`,String.raw`\(1-\dfrac{1}{x^2}\)`,String.raw`\(\dfrac{2x^2+1}{x^2}\)`,String.raw`\(2\)`],s:String.raw`<p>\(x+x^{-1}\to1-x^{-2}\). \(\boxed{\text{C}}\)</p>`},
{id:"d38q8",sec:"Review",kind:"mc",tech:"TF",q:String.raw`\(\displaystyle\lim_{h\to0}\frac{\sin\left(\frac\pi3+h\right)-\sin\frac\pi3}{h}\) is`,opts:[String.raw`\(0\)`,String.raw`\(\frac12\)`,String.raw`\(\frac{\sqrt3}2\)`,String.raw`\(-\frac12\)`,"undefined"],s:String.raw`<p>It is the derivative of \(\sin x\) at \(\frac\pi3\): \(\cos\frac\pi3=\frac12\). \(\boxed{\text{B}}\)</p>`},
{id:"d38q9",sec:"Review",kind:"mc",tech:"TF",q:String.raw`If \(y=e^{kx}\) and \(\dfrac{dy}{dx}=3y\) for all \(x\), then \(k\) is`,opts:[String.raw`\(\frac13\)`,String.raw`\(e^3\)`,String.raw`\(3\)`,String.raw`\(\log_e3\)`,String.raw`\(-3\)`],s:String.raw`<p>\(\frac{dy}{dx}=ke^{kx}=ky\). \(\boxed{\text{C}}\)</p>`},
{id:"d38q10",sec:"Review",kind:"mc",tech:"TF",q:String.raw`The gradient of \(y=xe^x\) at \(x=0\) is`,opts:[String.raw`\(0\)`,String.raw`\(1\)`,String.raw`\(e\)`,String.raw`\(2\)`,String.raw`\(-1\)`],s:String.raw`<p>\(\frac{dy}{dx}=e^x(1+x)\to1\). \(\boxed{\text{B}}\)</p>`},
{id:"d38q11",sec:"Review",kind:"ext",tech:"TF",min:20,q:String.raw`<b>Extended response.</b> Let \(f(x)=x^2e^{-x}\).`,parts:[String.raw`Show that \(f'(x)=xe^{-x}(2-x)\).`,"Find the exact coordinates of the points where the gradient is zero.",String.raw`Find the gradient of the curve at \(x=1\).`,String.raw`Show that \(f'(x)+f(x)=2xe^{-x}\).`],
s:String.raw`<p>a. \(f'(x)=2xe^{-x}-x^2e^{-x}=xe^{-x}(2-x)\).</p>\[\begin{aligned}\text{b}\quad x&=0\text{ or }2:\ \boxed{(0,0),\ \left(2,\tfrac{4}{e^2}\right)}\\\text{c}\quad f'(1)&=e^{-1}(1)=\boxed{\tfrac1e}\\\text{d}\quad f'(x)+f(x)&=2xe^{-x}-x^2e^{-x}+x^2e^{-x}=2xe^{-x}\end{aligned}\]`},
{id:"d38q12",sec:"Review",kind:"ext",tech:"CAS",min:20,q:String.raw`<b>Extended response (CAS allowed).</b> A population of bilbies is modelled by \(N(t)=\dfrac{500}{1+9e^{-0.4t}}\), \(t\) years after release.`,parts:[String.raw`Find the initial population.`,String.raw`Show that \(N'(t)=\dfrac{1800e^{-0.4t}}{(1+9e^{-0.4t})^2}\).`,String.raw`Find the rate of growth after \(5\) years, to one decimal place.`,String.raw`Find the exact time when \(N=250\), and show that the growth rate then is \(50\) bilbies per year.`],chk:[["N[1800E^(-2)/(1+9E^(-2))^2]","49.5"],["Log[9]/0.4","5.493"]],
s:String.raw`\[\begin{aligned}\text{a}\quad N(0)&=\frac{500}{10}=\boxed{50}\\\text{b}\quad N&=500(1+9e^{-0.4t})^{-1}\\N'&=-500(1+9e^{-0.4t})^{-2}\cdot(-3.6e^{-0.4t})=\frac{1800e^{-0.4t}}{(1+9e^{-0.4t})^2}\\\text{c}\quad N'(5)&\approx\boxed{49.5\text{ bilbies/year}}\\\text{d}\quad 1+9e^{-0.4t}&=2\Rightarrow e^{-0.4t}=\tfrac19\Rightarrow t=\frac{\log_e9}{0.4}=\boxed{\tfrac52\log_e9}\approx5.49\\N'&=\frac{1800\cdot\frac19}{2^2}=50\end{aligned}\]`+MM(String.raw`n[t_] := 500/(1 + 9 E^(-2 t/5));
n[0]
Simplify[n'[t]]
N[n'[5]]
Solve[n[t] == 250, t, Reals]
n'[5/2 Log[9]]`)}]});

D({d:39,type:"consol",ch:0,secs:[],focus:"Redo this week's flagged questions, then keep every differentiation rule warm with a short mixed set.",est:70,
summary:String.raw`<p>Start with the flagged questions listed above, re-attempting each before you look at the solution. Then do the new mixed set below, naming the rule you are using before you start each one.</p>`,examples:[],
qs:[{id:"d39q1",sec:"1B",kind:"drill",tech:"TF",q:String.raw`Use first principles to differentiate \(f(x)=5x-x^2\).`,s:String.raw`\[\begin{aligned}f(x+h)-f(x)&=5h-2xh-h^2\\\frac{f(x+h)-f(x)}{h}&=5-2x-h\to\boxed{5-2x}\end{aligned}\]`},
{id:"d39q2",sec:"1C",kind:"drill",tech:"TF",q:String.raw`Differentiate \(\dfrac{x+2}{\sqrt x}\) and write the answer as a single fraction.`,chk:["Together[D[(x+2)/Sqrt[x],x]]","(x-2)/(2x^(3/2))"],s:String.raw`\[\begin{aligned}x^{\frac12}+2x^{-\frac12}&\to\tfrac12x^{-\frac12}-x^{-\frac32}=\boxed{\frac{x-2}{2x\sqrt x}}\end{aligned}\]`},
{id:"d39q3",sec:"1E",kind:"drill",tech:"TF",q:String.raw`Differentiate \(y=\dfrac{1}{(1-2x)^3}\).`,s:String.raw`\[\begin{aligned}(1-2x)^{-3}&\to-3(1-2x)^{-4}(-2)=\boxed{\frac{6}{(1-2x)^4}}\end{aligned}\]`},
{id:"d39q4",sec:"1G",kind:"drill",tech:"TF",q:String.raw`Differentiate \(y=\dfrac{e^x}{e^x+1}\).`,chk:["Simplify[D[E^x/(E^x+1),x]]","E^x/(E^x+1)^2"],s:String.raw`\[\begin{aligned}\frac{e^x(e^x+1)-e^x\cdot e^x}{(e^x+1)^2}&=\boxed{\frac{e^x}{(e^x+1)^2}}\end{aligned}\]`},
{id:"d39q5",sec:"1I",kind:"drill",tech:"TF",q:String.raw`Differentiate \(f(x)=\cos^2(3x)\) and write the answer in terms of \(\sin(6x)\).`,chk:["D[Cos[3x]^2,x]","-3Sin[6x]"],s:String.raw`\[\begin{aligned}f'(x)&=2\cos(3x)\cdot(-3\sin(3x))=-6\sin(3x)\cos(3x)=\boxed{-3\sin(6x)}\end{aligned}\]`},
{id:"d39q6",sec:"1H",kind:"worded",tech:"TF",q:String.raw`The curve \(y=a\log_e x+bx^2\) has gradient \(5\) at \(x=1\) and gradient \(7\) at \(x=2\). Find \(a\) and \(b\).`,chk:["Solve[{a+2b==5,a/2+4b==7},{a,b}]","{{a->2,b->3/2}}"],s:String.raw`\[\begin{aligned}\frac{dy}{dx}&=\frac ax+2bx\\a+2b&=5,\quad\tfrac a2+4b=7\\a+8b&=14&&\text{second}\times2\\6b&=9\Rightarrow b=\tfrac32,\ a=2\\&\boxed{a=2,\ b=\tfrac32}\end{aligned}\]`},
{id:"d39q7",sec:"1H",kind:"worded",tech:"TF",q:String.raw`Find the exact \(x\)-value, \(x\gt 0\), where \(y=x^2\log_e x\) has gradient zero.`,s:String.raw`\[\begin{aligned}\frac{dy}{dx}&=x(2\log_e x+1)=0\\\log_e x&=-\tfrac12\Rightarrow\boxed{x=e^{-\frac12}=\tfrac{1}{\sqrt e}}\end{aligned}\]`},
{id:"d39q8",sec:"1H",kind:"proof",tech:"TF",q:String.raw`Show that \(\dfrac{d}{dx}\log_e\left(x+\sqrt{x^2+1}\right)=\dfrac{1}{\sqrt{x^2+1}}\).`,chk:["Simplify[D[Log[x+Sqrt[x^2+1]],x]]","1/Sqrt[x^2+1]"],s:String.raw`\[\begin{aligned}\frac{d}{dx}\left(x+\sqrt{x^2+1}\right)&=1+\frac{x}{\sqrt{x^2+1}}=\frac{\sqrt{x^2+1}+x}{\sqrt{x^2+1}}\\\frac{d}{dx}\log_e(\ldots)&=\frac{\sqrt{x^2+1}+x}{\sqrt{x^2+1}}\cdot\frac{1}{x+\sqrt{x^2+1}}=\boxed{\frac{1}{\sqrt{x^2+1}}}\end{aligned}\]`}]});
