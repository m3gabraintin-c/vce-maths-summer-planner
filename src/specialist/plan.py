# 63-day plan skeleton. Week content lives in week*.py and is merged by build.py.
CH = {
 1:"Reviewing algebra",2:"Number systems and sets",3:"Sequences and series",4:"Additional algebra",
 6:"Proof",7:"Logic",8:"Algorithms",9:"Combinatorics",11:"Matrices",12:"Graph theory",
 14:"Simulation, sampling and sampling distributions",15:"Trigonometric ratios and applications",
 16:"Trigonometric identities",17:"Graphing functions and relations",18:"Complex numbers",
 20:"Transformations of the plane",21:"Vectors in the plane",23:"Kinematics (online chapter)"}

SEC = {
"1A":"Indices","1B":"Standard form","1C":"Solving linear equations and simultaneous linear equations","1D":"Solving problems with linear equations","1E":"Solving problems with simultaneous linear equations","1F":"Substitution and transposition of formulas","1G":"Algebraic fractions","1H":"Literal equations","1I":"Using a CAS calculator for algebra",
"2A":"Set notation","2B":"Sets of numbers","2C":"Surds","2D":"Natural numbers","2E":"Problems involving sets",
"3A":"Introduction to sequences","3B":"Arithmetic sequences","3C":"Arithmetic series","3D":"Geometric sequences","3E":"Geometric series","3F":"Applications of geometric sequences","3G":"Recurrence relations of the form t_n = rt_{n-1} + d","3H":"Zeno's paradox and infinite geometric series",
"4A":"Polynomial identities","4B":"Quadratic equations","4C":"Applying quadratic equations to rate problems","4D":"Partial fractions","4E":"Simultaneous equations",
"6A":"Direct proof","6B":"Proof by contrapositive","6C":"Proof by contradiction","6D":"Equivalent statements","6E":"Disproving statements","6F":"Mathematical induction",
"7A":"The algebra of sets","7B":"Switching circuits","7C":"Boolean algebra","7D":"Logical connectives and truth tables","7E":"Valid arguments","7F":"Logic circuits","7G":"Karnaugh maps",
"8A":"Introduction to algorithms","8B":"Iteration and selection","8C":"Introduction to pseudocode","8D":"Further pseudocode",
"9A":"Basic counting methods","9B":"Factorial notation and permutations","9C":"Permutations with restrictions","9D":"Permutations of like objects","9E":"Combinations","9F":"Combinations with restrictions","9G":"Pascal's triangle","9H":"The pigeonhole principle","9I":"The inclusion-exclusion principle",
"11A":"Matrix notation","11B":"Addition, subtraction and multiplication by a real number","11C":"Multiplication of matrices","11D":"Identities, inverses and determinants for 2x2 matrices","11E":"Solution of simultaneous equations using matrices","11F":"Inverses and determinants for n x n matrices","11G":"Simultaneous linear equations with more than two variables",
"12A":"Graphs and adjacency matrices","12B":"Euler circuits","12C":"Hamiltonian cycles","12D":"Using matrix powers to count walks in graphs","12E":"Regular, cycle, complete and bipartite graphs","12F":"Trees","12G":"Euler's formula and the Platonic solids","12H":"Appendix: When every vertex has even degree",
"14A":"Expected value and variance for discrete random variables","14B":"Distribution of sums of random variables","14C":"Populations and samples","14D":"Investigating the distribution of the sample mean using simulation",
"15A":"Reviewing trigonometry","15B":"The sine rule","15C":"The cosine rule","15D":"The area of a triangle","15E":"Circle mensuration","15F":"Angles of elevation, angles of depression and bearings","15G":"Problems in three dimensions","15H":"Angles between planes and more difficult 3D problems",
"16A":"Reciprocal circular functions and the Pythagorean identity","16B":"Compound and double angle formulas","16C":"Simplifying a cos x + b sin x","16D":"Sums and products of sines and cosines",
"17A":"The inverse circular functions","17B":"Reciprocal functions","17C":"Graphing the reciprocal circular functions","17D":"The modulus function","17E":"Locus of points","17F":"Parabolas","17G":"Ellipses","17H":"Hyperbolas","17I":"Parametric equations","17J":"Polar coordinates","17K":"Graphing using polar coordinates",
"18A":"Starting to build the complex numbers","18B":"Multiplication and division of complex numbers","18C":"Argand diagrams","18D":"Solving quadratic equations over the complex numbers","18E":"Solving polynomial equations over the complex numbers","18F":"Polar form of a complex number","18G":"Sketching subsets of the complex plane",
"20A":"Linear transformations","20B":"Geometric transformations","20C":"Rotations and general reflections","20D":"Composition of transformations","20E":"Inverse transformations","20F":"Transformations of straight lines and other graphs","20G":"Area and determinant","20H":"General transformations",
"21A":"Introduction to vectors","21B":"Components of vectors","21C":"Scalar product of vectors","21D":"Vector projections","21E":"Geometric proofs","21F":"Applications of vectors: displacement and velocity","21G":"Applications of vectors: relative velocity","21H":"Applications of vectors: forces and equilibrium","21I":"Vectors in three dimensions",
"23A":"Position, velocity and acceleration","23B":"Applications of antidifferentiation to kinematics","23C":"Constant acceleration","23D":"Velocity-time graphs"}

# Question counts per exercise, read from the PDF (conservative where detection was unsure).
QN = dict(x.split(':') for x in """1A:8 1B:6 1C:3 1D:18 1E:10 1F:6 1G:5 1H:5 1I:3 2A:9 2B:6 2C:13 2D:11 2E:12 3A:15 3B:21 3C:29 3D:22 3E:15 3F:14 3G:19 3H:14 4A:16 4B:16 4C:18 4D:6 4E:14 6A:18 6B:8 6C:18 6D:10 6E:11 6F:14 7A:9 7B:8 7C:7 7D:19 7E:9 7F:7 7G:6 8A:8 8B:8 8C:14 8D:17 9A:12 9B:19 9C:11 9D:11 9E:16 9F:10 9G:12 9H:16 9I:14 11A:8 11B:7 11C:14 11D:15 11E:6 11F:5 11G:2 12A:20 12B:12 12C:9 12D:6 12E:16 12F:5 12G:12 12H:2 14A:7 14B:10 14C:5 14D:11 15A:19 15B:10 15C:10 15D:4 15E:11 15F:13 15G:11 15H:14 16A:9 16B:13 16C:5 16D:17 17A:8 17B:7 17C:6 17D:13 17E:17 17F:7 17G:7 17H:6 17I:13 17J:5 17K:10 18A:5 18B:15 18C:6 18D:6 18E:13 18F:6 18G:14 20A:8 20B:2 20C:7 20D:13 20E:9 20F:9 20G:10 20H:6 21A:17 21B:19 21C:12 21D:9 21E:15 21F:11 21G:15 21H:17 21I:6 23A:6 23B:6 23C:12 23D:11""".split())
QN = {k:int(v) for k,v in QN.items()}

def secs(a, b):
    ch = a[:-1]; return [ch + chr(c) for c in range(ord(a[-1]), ord(b[-1]) + 1)]

# (type, chapter, sections, focus)  type: learn | review | consol | revise | exam
P = [
 ("learn",1,secs("1A","1I"),"Refresh every Year 10 algebra skill the course leans on (index laws, standard form, linear and simultaneous equations, transposition, algebraic fractions and literal equations) in one fast pass."),
 ("review",1,[],"Test the whole of Chapter 1 under exam conditions: technology-free short answers, multiple choice and two extended problems."),
 ("learn",2,secs("2A","2E"),"Use set notation and number sets precisely, simplify surds and rationalise denominators, use prime factorisation, and solve counting problems with Venn diagrams."),
 ("review",2,[],"Check you can move between sets, surds and natural-number facts without notes, including multi-step Venn and surd problems."),
 ("learn",3,secs("3A","3D"),"Describe sequences by rule and recurrence, and find terms and sums of arithmetic sequences plus terms of geometric sequences."),
 ("learn",3,secs("3E","3H"),"Sum geometric series (finite and infinite), model growth and decay, and solve first-order recurrences t_n = rt_{n-1} + d."),
 ("consol",0,[],"Redo this week's flagged questions and keep Chapters 1–3 warm with a short mixed set."),
 ("review",3,[],"Pull together arithmetic, geometric and recurrence ideas in exam-style short answer, multiple choice and extended problems."),
 ("learn",4,secs("4A","4E"),"Equate coefficients in identities, master the quadratic formula and discriminant, set up rate problems, split rational expressions into partial fractions, and solve line–curve systems."),
 ("review",4,[],"Exam-style review of identities, quadratics, rate problems, partial fractions and non-linear simultaneous equations."),
 ("learn",6,secs("6A","6C"),"Write direct proofs, proofs by contrapositive and proofs by contradiction with clear logical structure."),
 ("learn",6,secs("6D","6F"),"Prove 'if and only if' statements, disprove with counterexamples, and run a complete proof by mathematical induction."),
 ("review",6,[],"Write complete, examinable proofs across all six proof styles, including induction on sums and divisibility."),
 ("consol",0,[],"Redo flagged questions from Days 8–13 and revisit Chapters 3, 4 and 6 with mixed questions."),
 ("learn",7,secs("7A","7C"),"Simplify set expressions with set algebra, model switching circuits and manipulate Boolean expressions."),
 ("learn",7,secs("7D","7G"),"Build truth tables, test argument validity, design logic circuits and minimise expressions with Karnaugh maps."),
 ("review",7,[],"Exam-style review of set algebra, Boolean algebra, truth tables, valid arguments and Karnaugh maps."),
 ("learn",8,secs("8A","8D"),"Read, trace and write algorithms in pseudocode using iteration and selection."),
 ("review",8,[],"Trace and write pseudocode under exam conditions, including loops, conditions and functions."),
 ("learn",9,secs("9A","9D"),"Count with the addition and multiplication principles, factorials, restricted permutations and permutations of like objects."),
 ("consol",0,[],"Redo flagged questions from Days 15–20 and mix logic, algorithms and counting."),
 ("learn",9,secs("9E","9I"),"Count selections with combinations, use Pascal's triangle, and apply the pigeonhole and inclusion–exclusion principles."),
 ("review",9,[],"Exam-style counting review: permutations, combinations, pigeonhole and inclusion–exclusion."),
 ("learn",11,secs("11A","11D"),"Read matrix notation, add and multiply matrices, and find inverses and determinants of 2x2 matrices."),
 ("learn",11,secs("11E","11G"),"Solve simultaneous equations with matrices and handle n x n inverses and three-variable systems."),
 ("review",11,[],"Exam-style matrix review: products, inverses, determinants and systems of equations."),
 ("learn",12,secs("12A","12D"),"Represent graphs with adjacency matrices, find Euler circuits and Hamiltonian cycles, and count walks with matrix powers."),
 ("consol",0,[],"Redo flagged questions from Days 22–27 and mix counting, matrices and graphs."),
 ("learn",12,secs("12E","12H"),"Classify regular, cycle, complete and bipartite graphs, work with trees, and apply Euler's formula v - e + f = 2."),
 ("review",12,[],"Exam-style graph theory review: adjacency matrices, Euler and Hamilton, trees and Euler's formula."),
 ("learn",14,secs("14A","14D"),"Find expected value and variance, combine random variables, and use simulation to study the distribution of the sample mean."),
 ("review",14,[],"Exam-style review of discrete random variables, sums of random variables and sample means."),
 ("learn",15,secs("15A","15D"),"Revise right-angled trigonometry and the unit circle, then use the sine rule, cosine rule and triangle area formula."),
 ("learn",15,secs("15E","15H"),"Solve arc, sector and segment problems, bearings and elevation problems, and 3D problems including angles between planes."),
 ("consol",0,[],"Redo flagged questions from Days 29–34 and mix graphs, statistics and trigonometry."),
 ("review",15,[],"Exam-style trigonometry review: sine and cosine rules, areas, bearings and 3D problems."),
 ("learn",16,secs("16A","16D"),"Use reciprocal functions, Pythagorean identities, compound and double-angle formulas, a cos x + b sin x and sum–product identities."),
 ("review",16,[],"Prove identities and solve trigonometric equations under exam conditions."),
 ("learn",17,secs("17A","17D"),"Graph inverse circular functions, reciprocal functions, reciprocal circular functions and modulus functions."),
 ("learn",17,secs("17E","17H"),"Find loci and the equations of parabolas, ellipses and hyperbolas from geometric conditions."),
 ("learn",17,secs("17I","17K"),"Move between parametric, Cartesian and polar descriptions of curves and sketch polar graphs."),
 ("consol",0,[],"Redo flagged questions from Days 36–41 and mix identities with graphing."),
 ("review",17,[],"Exam-style graphing review: inverse and reciprocal functions, modulus, conics, parametric and polar curves."),
 ("learn",18,secs("18A","18D"),"Do arithmetic with complex numbers, plot them on an Argand diagram and solve quadratics over C."),
 ("learn",18,secs("18E","18G"),"Factorise polynomials over C, convert to polar form and sketch regions of the complex plane."),
 ("review",18,[],"Exam-style complex numbers review: arithmetic, polynomials, polar form and subsets of the plane."),
 ("learn",20,secs("20A","20D"),"Represent linear and geometric transformations by matrices, including rotations, reflections and compositions."),
 ("learn",20,secs("20E","20H"),"Invert transformations, transform lines and curves, link area to the determinant, and handle general transformations."),
 ("consol",0,[],"Redo flagged questions from Days 43–48 and mix complex numbers with transformations."),
 ("review",20,[],"Exam-style transformations review: matrices of transformations, images of graphs and area scaling."),
 ("learn",21,secs("21A","21E"),"Add, scale and resolve vectors, use the scalar product and projections, and write vector proofs in geometry."),
 ("learn",21,secs("21F","21I"),"Apply vectors to displacement, velocity, relative velocity and forces in equilibrium, and extend to three dimensions."),
 ("review",21,[],"Exam-style vectors review: scalar product, projections, proofs and applications."),
 ("learn",23,secs("23A","23D"),"Relate position, velocity and acceleration, use the constant-acceleration formulas and read velocity–time graphs."),
 ("review",23,[],"Exam-style kinematics review: rates of change, constant acceleration and velocity–time graphs."),
 ("consol",0,[],"Redo flagged questions from Days 50–55 and mix vectors with kinematics."),
 ("revise",0,["1","2","3","4"],"Mixed revision of Chapters 1–4: algebra, number, sequences and additional algebra."),
 ("revise",0,["6","7","8","9"],"Mixed revision of Chapters 6–9: proof, logic, algorithms and combinatorics."),
 ("revise",0,["11","12","14"],"Mixed revision of Chapters 11, 12 and 14: matrices, graphs and statistics."),
 ("revise",0,["15","16","17"],"Mixed revision of Chapters 15–17: trigonometry, identities and graphing."),
 ("revise",0,["18","20","21","23"],"Mixed revision of Chapters 18–23: complex numbers, transformations, vectors and kinematics."),
 ("exam",0,[],"Sit a timed practice exam: a technology-free section then a CAS-active section, then mark it with the solutions."),
 ("consol",0,[],"Final consolidation: redo everything still flagged and finish with a short mixed set across the course."),
]
assert len(P) == 63
CONSOL = [i+1 for i,p in enumerate(P) if p[0]=="consol"]
assert CONSOL == [7,14,21,28,35,42,49,56,63], CONSOL

EST = {"learn":105,"review":100,"consol":65,"revise":105,"exam":110}

def refs_for(day):
    t, ch, ss, _ = day
    if t == "learn":
        pick = ss
    elif t == "review":
        pick = [k for k in SEC if k[:-1] == str(ch)][-2:]
    elif t == "revise":
        pick = [[k for k in SEC if k[:-1]==c][-1] for c in ss]
    else:
        return ""
    out = []
    for s in pick:
        n = QN[s]
        qs = sorted({max(1, round(n*0.6)), max(1, int(n*0.85))})
        out.append(f"Ex {s} Q{', '.join(map(str,qs))}")
    return "; ".join(out)
