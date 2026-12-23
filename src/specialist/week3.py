# Week 3 content (Days 15-21). Same conventions as week1.py.
import html
from itertools import product
from week1 import A
W = {}

def P(t): return "<p>" + t + "</p>"
TS = 'style="border-collapse:collapse;margin:8px 0;font-size:15px;text-align:center"'
CS = 'style="border:1px solid currentColor;padding:4px 10px"'

def TT(heads, fns, n):
    """Truth table: heads are TeX labels, fns take a tuple of n booleans and return a bool."""
    h = "".join(f"<th {CS}>\\({x}\\)</th>" for x in heads)
    rows = ""
    for v in product([True, False], repeat=n):
        rows += "<tr>" + "".join(f"<td {CS}>{'T' if f(*v) else 'F'}</td>" for f in fns) + "</tr>"
    return f'<div style="overflow-x:auto"><table {TS}><tr>{h}</tr>{rows}</table></div>'

def V(i): return lambda *v: v[i]
imp = lambda a, b: (not a) or b

def KM(ones):
    """3-variable Karnaugh map, rows x, columns yz in Gray order. ones: set of 'xyz' strings."""
    cols = ["00", "01", "11", "10"]
    h = f"<th {CS}>\\(x\\backslash yz\\)</th>" + "".join(f"<th {CS}>{c}</th>" for c in cols)
    rows = "".join("<tr>" + f"<th {CS}>{x}</th>" + "".join(f"<td {CS}>{1 if x + c in ones else 0}</td>" for c in cols) + "</tr>" for x in "01")
    return f'<div style="overflow-x:auto"><table {TS}><tr>{h}</tr>{rows}</table></div>'

def PRE(code):
    return '<pre style="background:var(--chip);padding:10px 12px;border-radius:8px;overflow-x:auto;font-size:15px;line-height:1.45">' + html.escape(code.strip("\n")) + "</pre>"

# ---------------- DAY 15: 7A-7C ----------------
W[15] = dict(
summary=r"""
<ul>
<li><b>Algebra of sets</b> (7A). The laws: commutative, associative, distributive \(A\cap(B\cup C)=(A\cap B)\cup(A\cap C)\), identity \(A\cup\varnothing=A\) and \(A\cap U=A\), complement \(A\cup A'=U\) and \(A\cap A'=\varnothing\), absorption \(A\cup(A\cap B)=A\), and De Morgan \((A\cup B)'=A'\cap B'\), \((A\cap B)'=A'\cup B'\). Also \(A\setminus B=A\cap B'\).</li>
<li><b>Switching circuits</b> (7B): a closed switch is \(1\) and an open one \(0\). Switches in <i>series</i> give \(a\cdot b\) (both must be closed). Switches in <i>parallel</i> give \(a+b\) (either may be closed). Switch \(a'\) is always in the opposite state to \(a\).</li>
<li><b>Boolean algebra</b> (7C): the same laws with \(+,\cdot,'\), and with \(0,1\) in place of \(\varnothing,U\). Useful facts: \(x+x=x\), \(x+1=1\), \(x\cdot x'=0\), \(x+x'=1\), \(x+xy=x\), \(x+x'y=x+y\), and \((x+y)'=x'y'\).</li>
</ul>""",
examples=[
 dict(q=r"Simplify \((A\cap B)\cup(A\cap B')\).",
      s=A(r"&=A\cap(B\cup B')&&\text{distributive law}",r"&=A\cap U&&\text{complement law}",r"&=\boxed{A}")),
 dict(q=r"Simplify the Boolean expression \(xy+xy'+x'y\).",
      s=A(r"&=x(y+y')+x'y&&\text{distributive}",r"&=x+x'y&&y+y'=1",r"&=(x+x')(x+y)&&\text{distributive for }+",r"&=\boxed{x+y}")),
],
qs=[
 dict(id="d15q1",sec="7A",kind="drill",tech="TF",q=r"Simplify using the laws of set algebra.",
  parts=[r"\(A\cap(A\cup B)\)",r"\((A\cup B)'\cup(A'\cap B)\)",r"\((A\cap B')\cup(A\cap B)\cup(A'\cap B)\)"],
  s=P(r"<b>a.</b>")+
    A(r"A\cap(A\cup B)&=\boxed{A}&&\text{absorption}")+
    P(r"<b>b.</b>")+
    A(r"(A\cup B)'\cup(A'\cap B)&=(A'\cap B')\cup(A'\cap B)&&\text{De Morgan}",
      r"&=A'\cap(B'\cup B)",
      r"&=\boxed{A'}")+
    P(r"<b>c.</b>")+
    A(r"(A\cap B')\cup(A\cap B)\cup(A'\cap B)&=A\cup(A'\cap B)&&\text{first two terms give }A",
      r"&=(A\cup A')\cap(A\cup B)",
      r"&=\boxed{A\cup B}")),
 dict(id="d15q2",sec="7A",kind="proof",tech="TF",q=r"Prove, using the laws of set algebra, that \(A\setminus(B\cup C)=(A\setminus B)\cap(A\setminus C)\).",
  s=A(r"A\setminus(B\cup C)&=A\cap(B\cup C)'",
      r"&=A\cap(B'\cap C')&&\text{De Morgan}",
      r"&=(A\cap B')\cap(A\cap C')&&A\cap A=A,\ \text{associative}",
      r"&=(A\setminus B)\cap(A\setminus C)")+
    P(r"\(\boxed{\text{Proved}}\)")),
 dict(id="d15q3",sec="7B",kind="drill",tech="TF",q=r"Write a Boolean expression for each switching circuit.",
  parts=[r"Switches \(a\) and \(b\) in series, with that pair in parallel with switch \(c\).",r"Switch \(a\) in series with a parallel pair of switches \(b\) and \(c\)."],
  s=P(r"Switches in series multiply (both must be closed). Switches in parallel add (either can be closed).")+
    P(r"<b>a.</b>")+
    P(r"\(a\) and \(b\) in series give \(ab\). That pair is in parallel with \(c\).")+
    A(r"&\boxed{ab+c}")+
    P(r"<b>b.</b>")+
    P(r"\(b\) and \(c\) in parallel give \(b+c\). That pair is in series with \(a\).")+
    A(r"&\boxed{a(b+c)}")),
 dict(id="d15q4",sec="7B",kind="worded",tech="TF",q=r"A circuit has two parallel branches. One has switches \(a\) and \(b\) in series, and the other has \(a\) and \(b'\) in series. Write its Boolean expression and show that the whole circuit can be replaced by a single switch.",
  s=P(r"The branches are \(ab\) and \(ab'\), and they're in parallel, so add them.")+
    A(r"f&=ab+ab'",
      r"&=a(b+b')&&\text{distributive law}",
      r"&=a\cdot1&&\text{$b+b'=1$}",
      r"&=\boxed{a}")+
    P(r"The whole circuit can be replaced by the single switch \(a\). The current flows exactly when \(a\) is closed, whatever \(b\) does.")),
 dict(id="d15q5",sec="7B",kind="worded",tech="TF",q=r"A stair light is controlled by switch \(a\) at the bottom and switch \(b\) at the top. Flipping either switch must change the light's state, so the light is on exactly when the switches are in different positions. Write a Boolean expression for the light and describe a switching circuit for it, using \(a,a',b,b'\).",
  s=P(r"List the four switch positions. The light is on when the switches differ.")+
    A(r"a=0,\ b=0:&\ \text{light}=0",
      r"a=0,\ b=1:&\ \text{light}=1&&\text{term $a'b$}",
      r"a=1,\ b=0:&\ \text{light}=1&&\text{term $ab'$}",
      r"a=1,\ b=1:&\ \text{light}=0")+
    P(r"Add the terms for the rows where the light is on.")+
    A(r"&\boxed{ab'+a'b}")+
    P(r"Circuit: two branches in parallel, with \(a\) in series with \(b'\) in one, and \(a'\) in series with \(b\) in the other.")),
 dict(id="d15q6",sec="7C",kind="drill",tech="TF",q=r"Simplify.",
  parts=[r"\(x+x'y\)",r"\((x+y)(x+y')\)",r"\(x'y'+x'y+xy'\)"],
  s=P(r"<b>a.</b>")+
    A(r"x+x'y&=(x+x')(x+y)",
      r"&=\boxed{x+y}")+
    P(r"<b>b.</b>")+
    A(r"(x+y)(x+y')&=x+yy'&&\text{distributive for }+",
      r"&=x+0",
      r"&=\boxed{x}")+
    P(r"<b>c.</b>")+
    A(r"x'y'+x'y+xy'&=x'(y'+y)+xy'",
      r"&=x'+xy'",
      r"&=(x'+x)(x'+y')",
      r"&=\boxed{x'+y'}")),
 dict(id="d15q7",sec="7C",kind="proof",tech="TF",q=r"Prove the absorption law \(x+xy=x\) from the basic laws.",
  s=A(r"x+xy&=x\cdot1+x\cdot y&&\text{identity}",
      r"&=x(1+y)&&\text{distributive}",
      r"&=x\cdot1&&1+y=1",
      r"&=\boxed{x}")),
 dict(id="d15q8",sec="7C",kind="worded",tech="TF",q=r"Show that \((x+y)'+(x'+y)'=y'\).",
  s=A(r"(x+y)'+(x'+y)'&=x'y'+(x')'y'&&\text{De Morgan's law}",
      r"&=x'y'+xy'&&\text{$(x')'=x$}",
      r"&=y'(x'+x)&&\text{distributive law}",
      r"&=y'\cdot1",
      r"&=\boxed{y'}")+
    P(r"as required.")),
])

# ---------------- DAY 16: 7D-7G ----------------
T, F_ = True, False
W[16] = dict(
summary=r"""
<ul>
<li><b>Connectives</b> (7D): \(\neg p\) (not), \(p\wedge q\) (and), \(p\vee q\) (or), \(p\to q\) (if…then, false <i>only</i> when \(p\) is true and \(q\) false), \(p\leftrightarrow q\). A tautology is always true. Two statements are equivalent when their truth tables match, for example \(p\to q\equiv\neg p\vee q\equiv\neg q\to\neg p\).</li>
<li><b>Valid arguments</b> (7E): an argument is valid if the conclusion is true in every row where all premises are true. Valid forms include modus ponens (\(p\to q,\ p\ \therefore q\)), modus tollens (\(p\to q,\ \neg q\ \therefore\neg p\)) and the chain rule. Affirming the consequent (\(p\to q,\ q\ \therefore p\)) is a fallacy.</li>
<li><b>Logic circuits</b> (7F): AND is \(xy\), OR is \(x+y\), NOT is \(x'\). Write the output by working through the gates from the inputs.</li>
<li><b>Karnaugh maps</b> (7G): order the columns \(00,01,11,10\) so neighbours differ in one variable, including the wrap-around. Circle blocks of 1s of size 1, 2, 4 or 8, as large as possible, using as few blocks as possible. Each block gives one product term.</li>
</ul>""",
examples=[
 dict(q=r"Show that \(p\to q\) is equivalent to \(\neg p\vee q\).",
      s=TT(["p","q","p\\to q","\\neg p\\vee q"],[V(0),V(1),lambda p,q:imp(p,q),lambda p,q:(not p) or q],2)+P(r"The last two columns are identical. \(\boxed{p\to q\equiv\neg p\vee q}\)")),
 dict(q=r"Simplify \(f=x'y'z'+x'y'z+xy'z+xyz\) using a Karnaugh map.",
      s=KM({"000","001","101","111"})+P(r"Pair the two 1s in row \(x=0\), columns \(00,01\): this gives \(x'y'\). Pair the two 1s in row \(x=1\), columns \(01,11\): this gives \(xz\).")+A(r"f&=\boxed{x'y'+xz}")),
],
qs=[
 dict(id="d16q1",sec="7D",kind="drill",tech="TF",q=r"Use truth tables.",
  parts=[r"Show that \(\neg(p\wedge q)\equiv\neg p\vee\neg q\).",r"Is \((p\to q)\vee(q\to p)\) a tautology?"],
  s=P(r"<b>a.</b>")+
    TT(["p","q","\\neg(p\\wedge q)","\\neg p\\vee\\neg q"],[V(0),V(1),lambda p,q:not(p and q),lambda p,q:(not p) or (not q)],2)+
    P(r"The columns match. \(\boxed{\text{Equivalent}}\)")+
    P(r"<b>b.</b>")+
    TT(["p","q","p\\to q","q\\to p","(p\\to q)\\vee(q\\to p)"],[V(0),V(1),lambda p,q:imp(p,q),lambda p,q:imp(q,p),lambda p,q:imp(p,q) or imp(q,p)],2)+
    P(r"\(\boxed{\text{Yes, it is a tautology}}\)")),
 dict(id="d16q2",sec="7D",kind="worded",tech="TF",q=r"Let \(p\): “it is raining” and \(q\): “I take an umbrella”.",
  parts=[r"Write “If it is raining, then I take an umbrella” in symbols.",r"Write its converse and its contrapositive, in symbols and in words.",r"Which of the three statements are logically equivalent?"],
  s=P(r"<b>a.</b>")+
    A(r"&p\to q")+
    P(r"<b>b.</b>")+
    P(r'''The converse swaps the two parts: \(q\to p\). "If I take an umbrella, then it is raining."''')+
    P(r'''The contrapositive swaps and negates them: \(\neg q\to\neg p\). "If I don't take an umbrella, then it is not raining."''')+
    P(r"<b>c.</b>")+
    P(r"\(p\to q\) is false only when \(p\) is true and \(q\) is false. \(\neg q\to\neg p\) is false only when \(\neg q\) is true and \(\neg p\) is false, which is the same case. \(q\to p\) is false in a different case: \(q\) true and \(p\) false.")+
    P(r"\(\boxed{p\to q\text{ and }\neg q\to\neg p\text{ are equivalent; the converse is not}}\)")),
 dict(id="d16q3",sec="7D",kind="worded",tech="TF",q=r"Using \(p\to q\equiv\neg p\vee q\), find a statement equivalent to \(\neg(p\to q)\). Hence write the negation of “If \(n\) is prime, then \(n\) is odd”, and decide which of the two statements is true.",
  s=A(r"\neg(p\to q)&\equiv\neg(\neg p\vee q)",
      r"&\equiv p\wedge\neg q&&\text{De Morgan}")+
    P(r"Negation: “\(n\) is prime and \(n\) is even”. With \(n\) not fixed, read the original as “for all \(n\)”. It is false, since \(n=2\) is prime and even, so its negation “some prime is even” is true. \(\boxed{p\wedge\neg q;\ \text{the negation is true}}\)")),
 dict(id="d16q4",sec="7E",kind="worded",tech="TF",q=r"Use truth tables to decide whether each argument is valid.",
  parts=[r"\(p\to q,\ \neg q\ \therefore\ \neg p\)",r"\(p\to q,\ q\ \therefore\ p\)"],
  s=TT(["p","q","p\\to q","\\neg q","\\neg p"],[V(0),V(1),lambda p,q:imp(p,q),lambda p,q:not q,lambda p,q:not p],2)+
    P(r"<b>a.</b>")+
    P(r"The premises are both true only in row 4, where \(\neg p\) is true. \(\boxed{\text{Valid (modus tollens)}}\)")+
    P(r"<b>b.</b>")+
    P(r"In row 3 (\(p\) false, \(q\) true) both premises are true but the conclusion \(p\) is false. \(\boxed{\text{Invalid (affirming the consequent)}}\)")),
 dict(id="d16q5",sec="7E",kind="worded",tech="TF",q=r"“If Sam studies, Sam passes. If Sam passes, Sam is happy. Sam is not happy. Therefore Sam did not study.” Write this argument in symbols and decide whether it is valid.",
  s=P(r"Let \(s\): Sam studies, \(p\): Sam passes, \(h\): Sam is happy. Premises: \(s\to p,\ p\to h,\ \neg h\). Conclusion: \(\neg s\).")+
    A(r"s\to p,\ p\to h&\ &&\text{chain rule}",
      r"&\ s\to h",
      r"s\to h,\ \neg h&\ &&\text{modus tollens}",
      r"&\ \neg s")+
    P(r"\(\boxed{\text{Valid}}\)")),
 dict(id="d16q6",sec="7F",kind="drill",tech="TF",q=r"Write the output of each logic circuit as a Boolean expression and simplify.",
  parts=[r"Input \(y\) goes through a NOT gate; \(x\) and the result enter an AND gate; that output and \(z\) enter an OR gate.",r"\(x\) and \(y\) enter an OR gate, which feeds a NOT gate; that output and \(x\) enter an AND gate."],
  s=P(r"<b>a.</b>")+
    A(r"&\boxed{xy'+z}")+
    P(r"<b>b.</b>")+
    A(r"(x+y)'\cdot x&=x'y'x&&\text{De Morgan}",
      r"&=(xx')y'",
      r"&=\boxed{0}")+
    P(r"Circuit b always outputs 0.")),
 dict(id="d16q7",sec="7F",kind="worded",tech="TF",q=r"Three judges each press a button (\(x,y,z\)). A light shows a pass (output \(1\)) when at least two judges press. Find a Boolean expression for the output and describe a logic circuit for it.",
  s=KM({"011","101","110","111"})+
    P(r"Three overlapping pairs cover the 1s: \(yz\) (column 11), \(xz\) (row 1, columns 01 and 11) and \(xy\) (row 1, columns 11 and 10).")+
    A(r"f&=\boxed{xy+yz+xz}")+
    P(r"Circuit: three AND gates (\(xy\), \(yz\), \(xz\)) feeding one OR gate.")),
 dict(id="d16q8",sec="7G",kind="drill",tech="TF",q=r"Use a Karnaugh map to simplify.",
  parts=[r"\(f=x'y+xy+xy'\)",r"\(f=x'y'z'+x'yz'+xy'z'+xyz'+xyz\)"],
  s=P(r"<b>a.</b>")+
    P(r"Two-variable map: the 1s fill every cell except \(x'y'\). Column \(y\) gives \(y\) and row \(x\) gives \(x\).")+
    A(r"f&=\boxed{x+y}")+
    P(r"<b>b.</b>")+
    KM({"000","010","100","110","111"})+
    P(r"The four 1s in columns \(00\) and \(10\) (which are adjacent by wrap-around) give \(z'\). Pair \(xyz\) with \(xyz'\) to get \(xy\).")+
    A(r"f&=\boxed{z'+xy}")),
 dict(id="d16q9",sec="7G",kind="worded",tech="TF",q=r"A three-input circuit must output \(1\) exactly for the inputs \((x,y,z)=(0,0,1),(0,1,1),(1,1,0),(1,1,1)\). Use a Karnaugh map to find a minimal expression, and count the gates needed if \(x'\) must be made with a NOT gate.",
  s=KM({"001","011","110","111"})+
    P(r"Row \(x=0\), columns 01 and 11 give \(x'z\). Row \(x=1\), columns 11 and 10 give \(xy\).")+
    A(r"f&=x'z+xy",
      r"\text{gates}&=1\ \text{NOT}+2\ \text{AND}+1\ \text{OR}")+
    P(r"\(\boxed{f=x'z+xy,\ 4\text{ gates}}\)")),
])

# ---------------- DAY 17: Review Ch 7 ----------------
W[17] = dict(
summary=r"""<p>Checklist: set and Boolean laws (especially De Morgan and absorption), series means AND and parallel means OR, the truth table of \(\to\), equivalence versus validity, and Karnaugh-map grouping with wrap-around.</p>""",
examples=[],
qs=[
 dict(id="d17q1",sec="Review",kind="drill",tech="TF",q=r"<b>Section A, technology-free.</b> Simplify.",
  parts=[r"\((A\cup B)\cap(A\cup B')\)",r"\(xy+x'y+xy'\)"],
  s=P(r"<b>a.</b>")+
    A(r"(A\cup B)\cap(A\cup B')&=A\cup(B\cap B')&&\text{distributive}",
      r"&=A\cup\varnothing",
      r"&=\boxed{A}")+
    P(r"<b>b.</b>")+
    A(r"xy+x'y+xy'&=y(x+x')+xy'",
      r"&=y+xy'",
      r"&=(y+x)(y+y')",
      r"&=\boxed{x+y}")),
 dict(id="d17q2",sec="Review",kind="proof",tech="TF",q=r"Use a truth table to show that \([(p\to q)\wedge(q\to r)]\to(p\to r)\) is a tautology.",
  s=TT(["p","q","r","(p\\to q)\\wedge(q\\to r)","p\\to r","\\text{whole}"],[V(0),V(1),V(2),lambda p,q,r:imp(p,q) and imp(q,r),lambda p,q,r:imp(p,r),lambda p,q,r:imp(imp(p,q) and imp(q,r),imp(p,r))],3)+
    P(r"Every entry in the last column is T. \(\boxed{\text{Tautology}}\)")),
 dict(id="d17q3",sec="Review",kind="worded",tech="TF",q=r"Use a Karnaugh map to simplify \(f=x'y'z+x'yz+xy'z+xyz'\).",
  s=KM({"001","011","101","110"})+
    P(r"Groups: \(x'z\) (row 0, columns 01 and 11), \(y'z\) (column 01, both rows), and \(xyz'\) on its own.")+
    A(r"f&=\boxed{x'z+y'z+xyz'}")),
 dict(id="d17q4",sec="Review",kind="mc",tech="TF",q=r"\(A\cap(A'\cup B)\) equals",
  opts=[r"\(A\)",r"\(B\)",r"\(A\cap B\)",r"\(A\cup B\)",r"\(\varnothing\)"],
  s=A(r"A\cap(A'\cup B)&=(A\cap A')\cup(A\cap B)&&\text{distributive law}",
      r"&=\varnothing\cup(A\cap B)&&\text{$A\cap A'=\varnothing$}",
      r"&=A\cap B")+
    P(r"\(\boxed{\text{C}}\)")),
 dict(id="d17q5",sec="Review",kind="mc",tech="TF",q=r"Switches \(a\) and \(b\) are in series, and that pair is in parallel with \(c\). The circuit is described by",
  opts=[r"\(a(b+c)\)",r"\(ab+c\)",r"\(a+bc\)",r"\((a+b)c\)",r"\(abc\)"],
  s=P(r"Switches in series multiply, so \(a\) and \(b\) in series give \(ab\). Switches in parallel add, so putting \(c\) in parallel gives \(ab+c\).")+
    P(r"\(\boxed{\text{B}}\)")),
 dict(id="d17q6",sec="Review",kind="mc",tech="TF",q=r"\(\neg(p\wedge q)\) is equivalent to",
  opts=[r"\(\neg p\wedge\neg q\)",r"\(\neg p\vee\neg q\)",r"\(p\vee q\)",r"\(\neg p\wedge q\)",r"\(p\to q\)"],
  s=P(r""""Not both" means at least one is false.""")+
    A(r"\neg(p\wedge q)&\equiv\neg p\vee\neg q&&\text{De Morgan's law}")+
    P(r"\(\boxed{\text{B}}\)")),
 dict(id="d17q7",sec="Review",kind="mc",tech="TF",q=r"\(p\to q\) is false exactly when",
  opts=[r"\(p\) is false and \(q\) is true",r"\(p\) and \(q\) are both false",r"\(p\) is true and \(q\) is false",r"\(p\) and \(q\) are both true",r"\(q\) is false"],
  s=P(r"Check the truth table for \(p\to q\).")+
    A(r"p=1,\ q=1:&\ \text{true}",
      r"p=1,\ q=0:&\ \text{false}",
      r"p=0,\ q=1:&\ \text{true}",
      r"p=0,\ q=0:&\ \text{true}")+
    P(r"It's false only when \(p\) is true and \(q\) is false.")+
    P(r"\(\boxed{\text{C}}\)")),
 dict(id="d17q8",sec="Review",kind="mc",tech="TF",q=r"Which argument form is <i>invalid</i>?",
  opts=[r"\(p\to q,\ p\ \therefore q\)",r"\(p\to q,\ \neg q\ \therefore\neg p\)",r"\(p\to q,\ q\ \therefore p\)",r"\(p\vee q,\ \neg p\ \therefore q\)",r"\(p\to q,\ q\to r\ \therefore p\to r\)"],
  s=P(r"An argument is invalid if the premises can all be true while the conclusion is false. For C, take \(p\) false and \(q\) true.")+
    A(r"p\to q&:\ \text{true}",
      r"q&:\ \text{true}",
      r"p&:\ \text{false}&&\text{the conclusion}")+
    P(r"So C is invalid (it's called affirming the consequent). A is modus ponens, B is modus tollens, and D and E are also valid.")+
    P(r"\(\boxed{\text{C}}\)")),
 dict(id="d17q9",sec="Review",kind="mc",tech="TF",q=r"A truth table for a statement with \(4\) variables has how many rows?",
  opts=[r"\(4\)",r"\(8\)",r"\(12\)",r"\(16\)",r"\(32\)"],
  s=P(r"Each variable can be true or false, giving \(2\) choices for each of \(4\) variables.")+
    A(r"2\times2\times2\times2&=2^4",
      r"&=16")+
    P(r"\(\boxed{\text{D}}\)")),
 dict(id="d17q10",sec="Review",kind="ext",tech="TF",min=20,q=r"<b>Extended response.</b> A three-person committee votes on a motion: \(x\) is the chair, and \(y,z\) are members (\(1\) = yes). The motion passes when at least one member votes yes <i>and</i> the chair votes yes.",
  parts=[r"Complete a truth table for the output \(f\).",r"Write \(f\) as a sum of products, one term for each row where \(f=1\).",r"Simplify \(f\) using Boolean algebra.",r"Describe a logic circuit with the fewest gates, and a switching circuit, for \(f\)."],
  s=P(r"<b>a.</b>")+
    TT(["x","y","z","f"],[V(0),V(1),V(2),lambda x,y,z:x and (y or z)],3)+
    P(r"<b>b.</b>")+
    P(r"Write one product for each row where \(f=1\).")+
    A(r"f&=\boxed{xyz+xyz'+xy'z}")+
    P(r"<b>c.</b>")+
    A(r"f&=xy(z+z')+xy'z&&\text{distributive law}",
      r"&=xy+xy'z&&\text{$z+z'=1$}",
      r"&=x(y+y'z)",
      r"&=x(y+z)&&\text{$y+y'z=y+z$}",
      r"&=\boxed{x(y+z)}")+
    P(r"<b>d.</b>")+
    P(r"Logic circuit: \(y\) and \(z\) go into an OR gate, and its output goes into an AND gate with \(x\). That's one OR and one AND.")+
    P(r"Switching circuit: \(x\) in series with the parallel pair \(y\), \(z\).")+
    P(r"\(\boxed{2\text{ gates}}\)")),
 dict(id="d17q11",sec="Review",kind="ext",tech="TF",min=20,q=r"<b>Extended response.</b> Premises: (1) every Specialist student studies Methods; (2) some Methods students play chess; (3) Ana does not study Methods.",
  parts=[r"Can we conclude that Ana is not a Specialist student? Explain using sets.",r"Can we conclude that some Specialist students play chess? Explain with a Venn diagram.",r"Let \(s\): Ana studies Specialist and \(m\): Ana studies Methods. Show with a truth table that \(s\to m,\ \neg m\ \therefore\neg s\) is valid.",r"Show that \(s\to m,\ m\ \therefore s\) is invalid."],
  s=P(r"<b>a.</b>")+
    P(r"\(S\subseteq M\) and Ana \(\in M'\subseteq S'\), so Ana \(\notin S\). \(\boxed{\text{Yes}}\)")+
    P(r"<b>b.</b>")+
    P(r"The chess players inside \(M\) may all lie outside \(S\): draw \(S\) inside \(M\), with \(C\) meeting \(M\) only outside \(S\). \(\boxed{\text{No}}\)")+
    P(r"<b>c.</b>")+
    TT(["s","m","s\\to m","\\neg m","\\neg s"],[V(0),V(1),lambda s,m:imp(s,m),lambda s,m:not m,lambda s,m:not s],2)+
    P(r"The premises are both true only in row 4, where \(\neg s\) is true. \(\boxed{\text{Valid}}\)")+
    P(r"<b>d.</b>")+
    P(r"Row 3 (\(s\) false, \(m\) true): both premises are true but \(s\) is false. \(\boxed{\text{Invalid}}\)")),
])

# ---------------- DAY 18: 8A-8D ----------------
W[18] = dict(
summary=r"""
<ul>
<li>An <b>algorithm</b> (8A) is a finite list of unambiguous steps. <b>Trace</b> it with a table that has one column per variable and one row per step.</li>
<li><b>Iteration</b> (8B): <code>for i from 1 to n</code> repeats a fixed number of times. <code>while condition</code> repeats until the condition fails, so check that it eventually does. <b>Selection</b>: <code>if … then … else … end if</code>.</li>
<li><b>Pseudocode</b> (8C) uses assignment <code>x ← x + 1</code>, <code>input</code>, <code>print</code>, indentation, and an <code>end</code> to close each block.</li>
<li><b>Further pseudocode</b> (8D): functions (<code>define f(x): … return …</code>), nested loops, and numerical methods such as bisection.</li>
</ul>""",
examples=[
 dict(q=r"Trace this algorithm and state the output."+PRE("""
a ← 1
b ← 1
for i from 1 to 5
    c ← a + b
    a ← b
    b ← c
end for
print b"""),
      s=A(r"i=1:&\ c=2,\ a=1,\ b=2",r"i=2:&\ c=3,\ a=2,\ b=3",r"i=3:&\ c=5,\ a=3,\ b=5",r"i=4:&\ c=8,\ a=5,\ b=8",r"i=5:&\ c=13,\ a=8,\ b=13",r"\text{output}&=\boxed{13}")+P(r"This generates the Fibonacci numbers.")),
 dict(q=r"Write pseudocode that inputs \(n\) and prints \(1^2+2^2+\cdots+n^2\).",
      s=PRE("""
input n
s ← 0
for k from 1 to n
    s ← s + k^2
end for
print s""")+P(r"\(\boxed{\text{see pseudocode}}\). For \(n=3\) it prints \(14\).")),
],
qs=[
 dict(id="d18q1",sec="8A",kind="worded",tech="TF",q=r"Algorithm: start with \(x=50\). While \(x\ne1\): if \(x\) is even, halve it; otherwise replace \(x\) by \(3x+1\). Count the steps. How many steps are needed, and what is the largest value reached?",
  s=P(r"Apply the rule repeatedly: halve even numbers, and replace odd numbers by \(3x+1\).")+
    A(r"&50,25,76,38,19,58,29,88,44,22,11,34,17,",
      r"&52,26,13,40,20,10,5,16,8,4,2,1")+
    P(r"Count the values.")+
    A(r"\text{values}&=25",
      r"\text{steps}&=25-1&&\text{the first value is the start}",
      r"&=24")+
    P(r"The largest value in the list is \(88\).")+
    P(r"\(\boxed{24\text{ steps, maximum }88}\)")),
 dict(id="d18q2",sec="8B",kind="drill",tech="TF",q=r"Trace each algorithm and give its output.",
  parts=[PRE("""
s ← 0
for k from 1 to 4
    s ← s + k^2
end for
print s"""),PRE("""
n ← 1
count ← 0
while n < 1000
    n ← 2 × n
    count ← count + 1
end while
print n, count""")],
  s=P(r"<b>a.</b>")+
    A(r"k=1:\ s&=0+1",
      r"&=1",
      r"k=2:\ s&=1+4",
      r"&=5",
      r"k=3:\ s&=5+9",
      r"&=14",
      r"k=4:\ s&=14+16",
      r"&=\boxed{30}")+
    P(r"<b>b.</b>")+
    P(r"\(n\) doubles on each pass, so after \(k\) passes \(n=2^k\) and count is \(k\).")+
    A(r"2^9&=512&&\text{less than $1000$, so the loop runs again}",
      r"2^{10}&=1024&&\text{not less than $1000$, so the loop stops}",
      r"&\boxed{1024,\ 10}")),
 dict(id="d18q3",sec="8B",kind="worded",tech="TF",q=r"For side lengths \(a\le b\le c\), this algorithm classifies a triangle."+PRE("""
if a + b ≤ c then print "not a triangle"
else if a^2 + b^2 = c^2 then print "right"
else if a^2 + b^2 > c^2 then print "acute"
else print "obtuse"
end if""")+r"Give the output for \((2,3,4)\), \((5,12,13)\), \((1,2,3)\) and \((4,5,6)\).",
  s=A(r"(2,3,4):&\ 4+9=13\lt 16",
      r"&\text{obtuse}",
      r"(5,12,13):&\ 25+144=169",
      r"&\text{right}",
      r"(1,2,3):&\ 1+2\le3",
      r"&\text{not a triangle}",
      r"(4,5,6):&\ 16+25=41\gt 36",
      r"&\text{acute}")+
    P(r"\(\boxed{\text{obtuse, right, not a triangle, acute}}\)")),
 dict(id="d18q4",sec="8C",kind="worded",tech="TF",q=r"Write pseudocode that inputs \(n\) and prints the sum of the first \(n\) odd numbers. Trace it for \(n=4\), and state the general result.",
  s=PRE("""
input n
s ← 0
for k from 1 to n
    s ← s + (2k − 1)
end for
print s""")+
    A(r"n=4:\ s&=1+3+5+7",
      r"&=16")+
    P(r"\(\boxed{16;\ \text{in general }n^2}\)")),
 dict(id="d18q5",sec="8C",kind="worded",tech="TF",q=r"The Euclidean algorithm:"+PRE("""
input a, b
while b ≠ 0
    r ← a mod b
    a ← b
    b ← r
end while
print a""")+r"Trace it for \(a=252,\ b=198\). What does it compute?",
  s=A(r"252&=1\times198+54",
      r"198&=3\times54+36",
      r"54&=1\times36+18",
      r"36&=2\times18+0")+
    P(r"\(\boxed{18=\text{HCF}(252,198)}\)")),
 dict(id="d18q6",sec="8D",kind="worded",tech="TF",q=r"This function tests whether \(n\ge2\) is prime."+PRE("""
define isPrime(n):
    d ← 2
    while d × d ≤ n
        if n mod d = 0 then return false
        d ← d + 1
    end while
    return true""")+r"Trace <code>isPrime(91)</code>. Why is it enough to test \(d\le\sqrt n\)?",
  s=A(r"d=2,\ldots,6:&\ 91\text{ not divisible}",
      r"d=7:&\ 91=7\times13",
      r"&\text{return false}")+
    P(r"If \(n=ab\) with \(a\le b\), then \(a^2\le ab=n\), so any factorisation has a factor at most \(\sqrt n\). \(\boxed{\text{false};\ 91=7\times13}\)")),
 dict(id="d18q7",sec="8D",kind="worded",tech="TF",q=r"Trace this nested loop, then find a formula for the output when the 4s are replaced by \(n\)."+PRE("""
count ← 0
for i from 1 to 4
    for j from i to 4
        count ← count + 1
    end for
end for
print count"""),
  s=P(r"Count how many times the inner loop runs for each value of \(i\).")+
    A(r"i=1:&\ 4\text{ times}",
      r"i=2:&\ 3\text{ times}",
      r"i=3:&\ 2\text{ times}",
      r"i=4:&\ 1\text{ time}",
      r"\text{count}&=4+3+2+1",
      r"&=10")+
    P(r"In general the inner loop runs \(n\), \(n-1\), \(\ldots\), \(1\) times.")+
    A(r"\text{count}&=n+(n-1)+\cdots+1",
      r"&=\frac{n(n+1)}{2}&&\text{arithmetic series}")+
    P(r"\(\boxed{10;\ \tfrac{n(n+1)}{2}}\)")),
 dict(id="d18q8",sec="8D",kind="worded",tech="CAS",q=r"Bisection for \(x^2-2=0\) on \([1,2]\):"+PRE("""
a ← 1, b ← 2
repeat 3 times
    m ← (a + b) / 2
    if m^2 − 2 > 0 then b ← m else a ← m
end repeat
print a, b""")+r"Trace three iterations and state the final interval.",
  s=A(r"m=1.5:&\ 0.25\gt 0",
      r"b&=1.5",
      r"m=1.25:&\ -0.4375\lt 0",
      r"a&=1.25",
      r"m=1.375:&\ -0.109375\lt 0",
      r"a&=1.375")+
    P(r"\(\boxed{[1.375,\ 1.5]}\), which contains \(\sqrt2\approx1.414\).")),
])

# ---------------- DAY 19: Review Ch 8 ----------------
W[19] = dict(
summary=r"""<p>Checklist: trace carefully with a table, count loop iterations exactly (<code>for i from a to b</code> runs \(b-a+1\) times), check when a <code>while</code> loop stops, and know what common algorithms compute.</p>""",
examples=[],
qs=[
 dict(id="d19q1",sec="Review",kind="drill",tech="TF",q=r"<b>Section A.</b> Trace each algorithm.",
  parts=[PRE("""
x ← 3
for i from 1 to 3
    x ← 2x − 1
end for
print x"""),PRE("""
n ← 37
s ← 0
while n > 0
    s ← s + (n mod 10)
    n ← floor(n / 10)
end while
print s""")],
  s=P(r"<b>a.</b>")+
    A(r"x&:3\to5\to9\to17",
      r"&\boxed{17}")+
    P(r"<b>b.</b>")+
    A(r"s&=7,\ n=3",
      r"s&=10,\ n=0",
      r"&\boxed{10}\ \text{(the digit sum)}")),
 dict(id="d19q2",sec="Review",kind="worded",tech="TF",q=r"Write pseudocode that inputs \(n\) and prints \(n!\). Trace it for \(n=5\).",
  s=PRE("""
input n
p ← 1
for k from 1 to n
    p ← p × k
end for
print p""")+
    A(r"p&:1,2,6,24,120",
      r"&\boxed{120}")),
 dict(id="d19q3",sec="Review",kind="worded",tech="TF",q=r"Trace the algorithm below for the list \(L=[4,9,2,9,7]\). What does it output, and how many comparisons <code>L[i] > m</code> does it make?"+PRE("""
m ← L[1]
for i from 2 to 5
    if L[i] > m then m ← L[i]
end for
print m"""),
  s=A(r"\text{start: }m&=4",
      r"i=2:\ 9\gt4,\ \text{so }m&=9",
      r"i=3:\ 2\gt9\text{ is false, so }m&=9",
      r"i=4:\ 9\gt9\text{ is false, so }m&=9",
      r"i=5:\ 7\gt9\text{ is false, so }m&=9")+
    P(r"There's one comparison for each of \(i=2,3,4,5\).")+
    P(r"\(\boxed{9;\ 4\text{ comparisons}}\)")+
    P(r"The algorithm finds the maximum of the list.")),
 dict(id="d19q4",sec="Review",kind="mc",tech="TF",q=r"After <code>a ← 4; b ← 7; a ← a + b; b ← a − b; a ← a − b</code>, the values of \((a,b)\) are",
  opts=[r"\((4,7)\)",r"\((7,4)\)",r"\((11,4)\)",r"\((11,7)\)",r"\((7,11)\)"],
  s=P(r"Follow each assignment in order.")+
    A(r"a&=4+7",
      r"&=11",
      r"b&=11-7&&\text{$b\leftarrow a-b$}",
      r"&=4",
      r"a&=11-4&&\text{$a\leftarrow a-b$}",
      r"&=7")+
    P(r"So \((a,b)=(7,4)\): the values have been swapped.")+
    P(r"\(\boxed{\text{B}}\)")),
 dict(id="d19q5",sec="Review",kind="mc",tech="TF",q=r"How many times does the body of <code>for i from 3 to 12</code> run?",
  opts=[r"\(9\)",r"\(10\)",r"\(11\)",r"\(12\)",r"\(15\)"],
  s=P(r"The loop runs once for each integer from \(3\) to \(12\), including both ends.")+
    A(r"12-3+1&=10")+
    P(r"\(\boxed{\text{B}}\)")),
 dict(id="d19q6",sec="Review",kind="mc",tech="TF",q=r"The output of <code>s ← 0; for i from 1 to 5: if i mod 2 = 0 then s ← s + i; print s</code> is",
  opts=[r"\(6\)",r"\(9\)",r"\(15\)",r"\(4\)",r"\(2\)"],
  s=P(r"\(s\) only changes when \(i\) is even, so only \(i=2\) and \(i=4\) are added.")+
    A(r"s&=0+2+4",
      r"&=6")+
    P(r"\(\boxed{\text{A}}\)")),
 dict(id="d19q7",sec="Review",kind="mc",tech="TF",q=r"The output of <code>x ← 1; while x &lt; 50: x ← 3x; print x</code> is",
  opts=[r"\(27\)",r"\(50\)",r"\(81\)",r"\(243\)",r"\(49\)"],
  s=A(r"x&=1",
      r"x&=3&&\text{$1\lt50$}",
      r"x&=9&&\text{$3\lt50$}",
      r"x&=27&&\text{$9\lt50$}",
      r"x&=81&&\text{$27\lt50$}")+
    P(r"\(81\lt50\) is false, so the loop stops and prints \(81\).")+
    P(r"\(\boxed{\text{C}}\)")),
 dict(id="d19q8",sec="Review",kind="mc",tech="TF",q=r"The construct <code>if … then … else … end if</code> is an example of",
  opts=[r"iteration",r"selection",r"assignment",r"recursion",r"input"],
  s=P(r"An if-then-else block chooses between two sets of steps depending on a condition. Choosing between steps is called selection. (Iteration is repeating steps, as in a for or while loop.)")+
    P(r"\(\boxed{\text{B}}\)")),
 dict(id="d19q9",sec="Review",kind="mc",tech="TF",q=r"<code>define g(x): if x > 0 then return x else return −x</code>. The function \(g\) computes",
  opts=[r"\(x^2\)",r"\(-x\)",r"\(|x|\)",r"\(\max(x,0)\)",r"\(\sqrt x\)"],
  s=P(r"Test a positive and a negative input.")+
    A(r"g(3)&=3",
      r"g(-3)&=-(-3)",
      r"&=3")+
    P(r"\(g\) keeps positive numbers and changes the sign of negative ones, so \(g(x)=|x|\).")+
    P(r"\(\boxed{\text{C}}\)")),
 dict(id="d19q10",sec="Review",kind="ext",tech="TF",min=20,q=r"<b>Extended response.</b> The \(3n+1\) process: if \(n\) is even, halve it; if \(n\) is odd, replace it by \(3n+1\); stop when \(n=1\).",
  parts=[r"Write pseudocode that inputs \(n\) and prints the number of steps to reach \(1\).",r"Trace your algorithm for \(n=6\).",r"How many steps are needed for \(n=7\)?",r"Show that \(n=2^k\) takes exactly \(k\) steps."],
  s=P(r"<b>a.</b>")+
    PRE("""
input n
steps ← 0
while n ≠ 1
    if n mod 2 = 0 then n ← n / 2
    else n ← 3n + 1
    end if
    steps ← steps + 1
end while
print steps""")+
    P(r"<b>b.</b>")+
    A(r"&6,3,10,5,16,8,4,2,1")+
    P(r"\(\boxed{8\text{ steps}}\)")+
    P(r"<b>c.</b>")+
    A(r"&7,22,11,34,17,52,26,13,40,20,10,5,16,8,4,2,1")+
    P(r"\(\boxed{16\text{ steps}}\)")+
    P(r"<b>d.</b>")+
    P(r"\(2^k\) is even for \(k\ge1\), so each step halves it: \(2^k\to2^{k-1}\to\cdots\to2^0=1\). \(\boxed{k\text{ steps}}\). Whether every \(n\) reaches 1 is an unsolved problem, the Collatz conjecture.")),
 dict(id="d19q11",sec="Review",kind="ext",tech="CAS",min=20,q=r"<b>Extended response (CAS or code allowed).</b> A loan of \$10 000 has interest of \(0.5\%\) per month. Each month interest is added, then a \$300 repayment is made.",
  parts=[r"Write pseudocode that counts the months until the loan is repaid.",r"Find the balance after each of the first \(3\) months, to the nearest cent.",r"Use CAS or code to find how many repayments are needed, and the size of the smaller final repayment."],
  s=P(r"<b>a.</b>")+
    PRE("""
B ← 10000
months ← 0
while B > 0
    B ← 1.005 × B − 300
    months ← months + 1
end while
print months""")+
    P(r"<b>b.</b>")+
    A(r"B_1&=10\,050-300",
      r"&=9750",
      r"B_2&=9798.75-300",
      r"&=9498.75",
      r"B_3&=9546.24-300",
      r"&=9246.24",
      r"&\boxed{\$9750,\ \$9498.75,\ \$9246.24}")+
    P(r"<b>c.</b>")+
    A(r"B_{36}&\approx165.97",
      r"\text{final}&=1.005\times165.97",
      r"&\approx166.80")+
    P(r"\(\boxed{37\text{ repayments; the last is about }\$166.80}\)")),
])
W[19]["qs"][-1]["q"] = W[19]["qs"][-1]["q"].replace(r"\$10 000", "$10 000").replace(r"\$300", "$300")

# ---------------- DAY 20: 9A-9D ----------------
W[20] = dict(
summary=r"""
<ul>
<li><b>Addition principle</b> (9A): for "this <i>or</i> that" with no overlap, add. <b>Multiplication principle</b>: for "this <i>and then</i> that", multiply.</li>
<li><b>Permutations</b> (9B): \(n!=n(n-1)\cdots1\) with \(0!=1\), and \({}^nP_r=\dfrac{n!}{(n-r)!}\) ordered selections of \(r\) items from \(n\).</li>
<li><b>Restrictions</b> (9C): place the restricted items first. Glue items that must be together into one block, then multiply by the arrangements inside the block. For "not together", subtract from the total. For "no two adjacent", arrange the others and choose gaps.</li>
<li><b>Like objects</b> (9D): \(\dfrac{n!}{n_1!\,n_2!\cdots}\) arrangements. Lattice paths with \(a\) rights and \(b\) ups number \(\dfrac{(a+b)!}{a!\,b!}\).</li>
</ul>""",
examples=[
 dict(q=r"Using the digits \(1\)–\(7\) without repetition, how many four-digit numbers can be made? How many are even?",
      s=A(r"\text{all}&=7\times6\times5\times4=840",r"\text{even}&=3\times(6\times5\times4)=360&&\text{last digit from }\{2,4,6\}\text{ first}",r"&\boxed{840;\ 360}")),
 dict(q=r"How many arrangements are there of the letters of MISSISSIPPI?",
      s=A(r"&\frac{11!}{4!\,4!\,2!}&&\text{4 I, 4 S, 2 P}",r"&=\boxed{34\,650}")),
],
qs=[
 dict(id="d20q1",sec="9A",kind="drill",tech="TF",q=r"A menu has \(4\) entrées, \(5\) mains and \(3\) desserts.",
  parts=[r"How many three-course meals (one of each) are possible?",r"How many two-course meals consist of a main with either an entrée or a dessert?"],
  s=P(r"<b>a.</b>")+
    P(r"Each choice is made in turn, so multiply.")+
    A(r"4\times5\times3&=\boxed{60}")+
    P(r"<b>b.</b>")+
    P(r"Choose the main, then choose one item from the entrées or desserts.")+
    A(r"""\text{entrée or dessert}&=4+3&&\text{"or": add}""",
      r"&=7",
      r"5\times7&=\boxed{35}")),
 dict(id="d20q2",sec="9A",kind="worded",tech="TF",q=r"Number plates have \(3\) letters followed by \(3\) digits. How many plates are possible? How many have no repeated letter?",
  s=P(r"There are \(26\) choices for each letter and \(10\) for each digit.")+
    A(r"\text{all plates}&=26^3\times10^3",
      r"&=17\,576\,000")+
    P(r"With no repeated letter, the choices for the letters drop by one each time.")+
    A(r"\text{no repeated letter}&=26\times25\times24\times10^3",
      r"&=15\,600\,000",
      r"&\boxed{17\,576\,000;\ 15\,600\,000}")),
 dict(id="d20q3",sec="9B",kind="drill",tech="TF",q=r"Evaluate or simplify.",
  parts=[r"\(\dfrac{8!}{5!}\)",r"\({}^7P_3\)",r"\(\dfrac{(n+1)!}{(n-1)!}\)"],
  s=P(r"<b>a.</b>")+
    A(r"\frac{8!}{5!}&=\frac{8\times7\times6\times5!}{5!}",
      r"&=8\times7\times6",
      r"&=\boxed{336}")+
    P(r"<b>b.</b>")+
    A(r"{}^7P_3&=\frac{7!}{4!}",
      r"&=7\times6\times5",
      r"&=\boxed{210}")+
    P(r"<b>c.</b>")+
    A(r"\frac{(n+1)!}{(n-1)!}&=\frac{(n+1)\,n\,(n-1)!}{(n-1)!}",
      r"&=\boxed{n(n+1)}")),
 dict(id="d20q4",sec="9B",kind="worded",tech="TF",q=r"Solve \({}^nP_2=56\). Interpret your answer as a counting problem.",
  s=A(r"n(n-1)&=56",
      r"n^2-n-56&=0",
      r"(n-8)(n+7)&=0",
      r"n&=\boxed{8}&&n\in\mathbb N")+
    P(r"With \(8\) runners, there are \(56\) ways to award first and second place.")),
 dict(id="d20q5",sec="9C",kind="worded",tech="TF",q=r"Six people, including Ali and Bo, sit in a row. In how many ways can they sit if Ali and Bo sit together? If they do not sit together?",
  s=A(r"\text{together}&=2\times5!&&\text{AB block plus 4 others, block in 2 orders}",
      r"&=240",
      r"\text{not together}&=6!-240",
      r"&=480",
      r"&\boxed{240;\ 480}")),
 dict(id="d20q6",sec="9C",kind="worded",tech="TF",q=r"How many arrangements of the letters of NUMBER begin and end with a vowel?",
  s=P(r"NUMBER has \(6\) different letters, and its vowels are U and E.")+
    A(r"\text{ways to fill the two ends}&=2!&&\text{U first or E first}",
      r"&=2",
      r"\text{ways to fill the middle}&=4!&&\text{the other four letters}",
      r"&=24",
      r"\text{total}&=2\times24",
      r"&\boxed{48}")),
 dict(id="d20q7",sec="9C",kind="worded",tech="TF",q=r"Five boys and three girls stand in a row. In how many ways can this be done if no two girls stand next to each other?",
  s=A(r"\text{boys}&=5!=120",
      r"\text{gaps}&=6&&\text{including both ends}",
      r"\text{girls}&={}^6P_3",
      r"&=120",
      r"&120\times120=\boxed{14\,400}")),
 dict(id="d20q8",sec="9D",kind="drill",tech="TF",q=r"How many arrangements are there of",
  parts=[r"the letters of BANANA?",r"the digits \(1,1,1,2,2\)?"],
  s=P(r"Divide by the arrangements of the repeated items, because swapping identical items changes nothing.")+
    P(r"<b>a.</b>")+
    P(r"BANANA has \(6\) letters: three A, two N and one B.")+
    A(r"\frac{6!}{3!\,2!}&=\frac{720}{6\times2}",
      r"&=\boxed{60}")+
    P(r"<b>b.</b>")+
    P(r"There are \(5\) digits: three \(1\)s and two \(2\)s.")+
    A(r"\frac{5!}{3!\,2!}&=\frac{120}{6\times2}",
      r"&=\boxed{10}")),
 dict(id="d20q9",sec="9D",kind="worded",tech="TF",q=r"A path on a grid goes from \((0,0)\) to \((5,3)\), using unit steps right (R) or up (U). How many paths are there? How many pass through \((2,1)\)?",
  s=A(r"\text{all}&=\frac{8!}{5!\,3!}=56&&\text{arrange RRRRRUUU}",
      r"(0,0)\to(2,1)&=\frac{3!}{2!\,1!}",
      r"&=3",
      r"(2,1)\to(5,3)&=\frac{5!}{3!\,2!}",
      r"&=10",
      r"&\boxed{56;\ 30}")),
])

# ---------------- DAY 21: consolidation ----------------
W[21] = dict(
summary=r"""<p>Redo your flagged questions above first. Then do the mixed set, which uses logic, algorithms and counting, plus two earlier chapters.</p>""",
examples=[],
qs=[
 dict(id="d21q1",sec="7C",kind="drill",tech="TF",q=r"Simplify \(x(x'+y)\).",
  s=A(r"x(x'+y)&=xx'+xy&&\text{distributive law}",
      r"&=0+xy&&\text{$xx'=0$}",
      r"&=\boxed{xy}")),
 dict(id="d21q2",sec="9B",kind="drill",tech="TF",q=r"In how many ways can gold, silver and bronze be awarded among \(5\) runners?",
  s=P(r"The medals are different, so order matters: use a permutation of \(3\) from \(5\).")+
    A(r"{}^5P_3&=5\times4\times3&&\text{gold, then silver, then bronze}",
      r"&=\boxed{60}")),
 dict(id="d21q3",sec="7D",kind="worded",tech="TF",q=r"Show that \([p\wedge(p\to q)]\to q\) is a tautology. Which rule of inference does it express?",
  s=P(r"Build the truth table one column at a time: \(p\to q\), then \(p\wedge(p\to q)\), then the whole statement.")+
    TT(["p","q","p\\wedge(p\\to q)","[p\\wedge(p\\to q)]\\to q"],[V(0),V(1),lambda p,q:p and imp(p,q),lambda p,q:imp(p and imp(p,q),q)],2)+
    P(r"The last column is true in every row, so the statement is a tautology. It says that if \(p\) is true and \(p\) implies \(q\), then \(q\) is true, which is modus ponens.")+
    P(r"\(\boxed{\text{Tautology; modus ponens}}\)")),
 dict(id="d21q4",sec="8B",kind="worded",tech="TF",q=r"Trace and give the output. Check your answer with an arithmetic series formula."+PRE("""
t ← 5
s ← 0
for i from 1 to 10
    s ← s + t
    t ← t + 3
end for
print s"""),
  s=A(r"i=1:\ s&=5",
      r"i=2:\ s&=5+8",
      r"&=13",
      r"i=3:\ s&=13+11",
      r"&=24")+
    P(r"The values of \(t\) added are \(5,8,11,\ldots\): an arithmetic sequence with \(a=5\), \(d=3\) and \(n=10\).")+
    A(r"t_{10}&=5+9\times3&&\text{last value added}",
      r"&=32",
      r"S_{10}&=\frac{n}{2}(a+l)",
      r"&=\frac{10}{2}(5+32)",
      r"&=\boxed{185}")),
 dict(id="d21q5",sec="9C",kind="worded",tech="TF",q=r"Using the digits \(0,1,2,3,4,5\) without repetition, how many three-digit numbers can be made? How many are greater than \(300\)?",
  s=P(r"Fill the most restricted place first: the first digit.")+
    A(r"\text{all}&=5\times5\times4&&\text{first digit can't be $0$}",
      r"&=100")+
    P(r"For a number greater than \(300\), the first digit is \(3\), \(4\) or \(5\).")+
    A(r"\text{over 300}&=3\times5\times4",
      r"&=60",
      r"&\boxed{100;\ 60}")),
 dict(id="d21q6",sec="6F",kind="proof",tech="TF",q=r"Prove by induction that \(n!\gt 2^n\) for all integers \(n\ge4\).",
  s=P(r"Base case: \(n=4\): \(24\gt 16\). Assume \(k!\gt 2^k\) for some \(k\ge4\).")+
    A(r"(k+1)!&=(k+1)\,k!",
      r"&\gt (k+1)2^k&&\text{assumption}",
      r"&\gt 2\times2^k=2^{k+1}&&k+1\ge5\gt 2")+
    P(r"\(\boxed{n!\gt 2^n\text{ for all }n\ge4}\)")),
])
