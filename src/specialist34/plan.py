# Specialist Mathematics Units 3&4: 58-lesson skeleton, following the chapters of the Cambridge
# Specialist Mathematics VCE Units 3&4 (2nd edition). Lesson content lives in ch*.py and is merged by build.py.
# Section 1C isn't listed: its title wasn't in the course outline the section list came from.
# Lesson numbers are permanent (saved ticks are keyed d{lesson}q{n}): never reorder or insert, only append.
CH = {
 1:"Preliminary topics",2:"Logic and proof",3:"Circular functions",4:"Vectors",5:"Vector equations of lines and planes",
 6:"Complex numbers",8:"Differentiation and rational functions",9:"Techniques of integration",10:"Applications of integration",
 11:"Differential equations",12:"Kinematics",13:"Vector functions and vector calculus",
 15:"Linear combinations of random variables and the sample mean",16:"Confidence intervals and hypothesis testing for the mean"}

SEC = {
"1A":"Circular functions","1B":"The sine and cosine rules","1D":"The modulus function","1E":"Circles",
"1F":"Ellipses and hyperbolas","1G":"Parametric equations","1H":"Algorithms and pseudocode",
"2A":"Revision of proof techniques","2B":"Quantifiers and counterexamples","2C":"Proving inequalities","2D":"Telescoping series","2E":"Mathematical induction",
"3A":"The reciprocal circular functions","3B":"Compound and double angle formulas","3C":"The inverses of circular functions","3D":"Solution of equations","3E":"Sums and products of sines and cosines",
"4A":"Introduction to vectors","4B":"Resolution of a vector into rectangular components","4C":"Scalar product of vectors","4D":"Vector projections","4E":"Collinearity","4F":"Geometric proofs",
"5A":"Vector equations of lines","5B":"Intersection of lines and skew lines","5C":"Vector product","5D":"Vector equations of planes","5E":"Distances, angles and intersections","5F":"Parametric equations",
"6A":"Starting to build the complex numbers","6B":"Modulus, conjugate and division","6C":"Polar form of a complex number","6D":"Basic operations on complex numbers in polar form","6E":"Solving quadratic equations over the complex numbers","6F":"Solving polynomial equations over the complex numbers","6G":"Using De Moivre's theorem to solve equations","6H":"Sketching subsets of the complex plane",
"8A":"Differentiation","8B":"Derivatives of x = f(y)","8C":"Derivatives of inverse circular functions","8D":"Second derivatives","8E":"Points of inflection","8F":"Related rates","8G":"Rational functions","8H":"A summary of differentiation","8I":"Implicit differentiation",
"9A":"Antidifferentiation","9B":"Antiderivatives involving inverse circular functions","9C":"Integration by substitution","9D":"Definite integrals by substitution","9E":"Use of trigonometric identities for integration","9F":"Further substitution","9G":"Partial fractions","9H":"Integration by parts","9I":"Further techniques and miscellaneous exercises",
"10A":"The fundamental theorem of calculus","10B":"Area of a region between two curves","10C":"Integration using a CAS calculator","10D":"Volumes of solids of revolution","10E":"Lengths of curves in the plane","10F":"Areas of surfaces of revolution",
"11A":"An introduction to differential equations","11B":"Differential equations involving a function of the independent variable","11C":"Differential equations involving a function of the dependent variable","11D":"Applications of differential equations","11E":"The logistic differential equation","11F":"Separation of variables","11G":"Differential equations with related rates","11H":"Using a definite integral to solve a differential equation","11I":"Using Euler's method to solve a differential equation","11J":"Slope field for a differential equation",
"12A":"Position, velocity and acceleration","12B":"Constant acceleration","12C":"Velocity-time graphs","12D":"Differential equations of the form v = f(x) and a = f(v)","12E":"Other expressions for acceleration",
"13A":"Vector functions","13B":"Position vectors as a function of time","13C":"Vector calculus","13D":"Velocity and acceleration for motion along a curve",
"15A":"Linear functions of a random variable","15B":"Linear combinations of random variables","15C":"Linear combinations of normal random variables","15D":"The sample mean of a normal random variable","15E":"Investigating the distribution of the sample mean using simulation","15F":"The distribution of the sample mean",
"16A":"Confidence intervals for the population mean","16B":"Hypothesis testing for the mean","16C":"One-tail and two-tail tests","16D":"Two-tail tests revisited","16E":"Errors in hypothesis testing"}

def secs(a, b):
    ch = a[:-1]; return [ch + chr(c) for c in range(ord(a[-1]), ord(b[-1]) + 1)]

# (type, chapter, sections, focus)  type: learn | review | consol | revise | exam; revise lists chapter numbers
P = [
 ("learn",1,["1A","1B","1D","1E","1F","1G","1H"],"Refresh the Units 1&2 tools this course leans on: exact circular values, the sine and cosine rules, modulus, circles, ellipses and hyperbolas, parametric curves and pseudocode."),
 ("learn",2,secs("2A","2C"),"Write direct, contrapositive and contradiction proofs, negate statements with quantifiers, find counterexamples and prove inequalities such as AM-GM."),
 ("learn",2,secs("2D","2E"),"Sum telescoping series and prove results by induction: sums, divisibility, inequalities and recurrences."),
 ("review",2,[],"Exam-style proof review: quantifiers, contradiction, inequalities, telescoping sums and induction."),
 ("learn",3,secs("3A","3C"),"Use sec, cosec and cot, the compound and double angle formulas, and graph the inverse circular functions with their domains and ranges."),
 ("learn",3,secs("3D","3E"),"Solve circular equations over a given domain, including with identities, and use sum-to-product and product-to-sum formulas."),
 ("review",3,[],"Exam-style circular functions review: identities, inverse functions and equations."),
 ("consol",0,[],"Redo your flagged questions, then a short mixed set across Chapters 1 to 3."),
 ("learn",4,secs("4A","4C"),"Work with vectors in two and three dimensions: components, magnitude, unit vectors, resolving, and the scalar product."),
 ("learn",4,secs("4D","4F"),"Find vector projections and resolutes, test collinearity and linear dependence, and prove geometric results with vectors."),
 ("review",4,[],"Exam-style vectors review."),
 ("learn",5,secs("5A","5C"),"Write vector and Cartesian equations of lines, decide whether lines meet, are parallel or skew, and use the vector (cross) product."),
 ("learn",5,secs("5D","5F"),"Write equations of planes, find distances and angles between points, lines and planes, and find intersections."),
 ("review",5,[],"Exam-style lines and planes review."),
 ("consol",0,[],"Redo your flagged questions, then a short mixed set on vectors, lines and planes."),
 ("learn",6,secs("6A","6C"),"Do arithmetic with complex numbers, use modulus and conjugate, divide, and convert to polar form."),
 ("learn",6,secs("6D","6F"),"Multiply and divide in polar form, solve quadratics over C and factorise polynomials using the conjugate root theorem."),
 ("learn",6,secs("6G","6H"),"Use De Moivre's theorem to find powers and nth roots, and sketch rays, circles, lines and regions in the complex plane."),
 ("review",6,[],"Exam-style complex numbers review."),
 ("revise",0,["1","2","3","4","5","6"],"Mixed revision of Chapters 1 to 6, in place of the textbook's revision chapter 7."),
 ("consol",0,[],"Redo your flagged questions, then a short mixed set across Chapters 1 to 6."),
 ("learn",8,secs("8A","8C"),"Refresh differentiation rules, differentiate x = f(y), and differentiate the inverse circular functions."),
 ("learn",8,secs("8D","8F"),"Use second derivatives for concavity and points of inflection, and solve related rates problems."),
 ("learn",8,secs("8G","8I"),"Sketch rational functions with their asymptotes and turning points, and differentiate implicitly."),
 ("review",8,[],"Exam-style differentiation and rational functions review."),
 ("learn",9,secs("9A","9C"),"Antidifferentiate standard forms, including those giving inverse circular functions, and integrate by substitution."),
 ("learn",9,secs("9D","9F"),"Evaluate definite integrals by substitution, integrate powers of sine and cosine with identities, and handle further substitutions."),
 ("consol",0,[],"Redo your flagged questions, then a short mixed set on differentiation and integration."),
 ("learn",9,secs("9G","9I"),"Integrate with partial fractions and by parts, and choose the right technique for a mixed set."),
 ("review",9,[],"Exam-style integration techniques review."),
 ("learn",10,secs("10A","10C"),"Use the fundamental theorem, find areas between curves, and evaluate integrals on CAS."),
 ("learn",10,secs("10D","10F"),"Find volumes of solids of revolution, arc lengths and areas of surfaces of revolution."),
 ("review",10,[],"Exam-style applications of integration review."),
 ("learn",11,secs("11A","11D"),"Verify and solve differential equations of the forms dy/dx = f(x) and dy/dx = g(y), and model growth and decay."),
 ("consol",0,[],"Redo your flagged questions, then a short mixed set on integration and differential equations."),
 ("learn",11,secs("11E","11G"),"Solve the logistic equation and other separable equations, and set up mixing and related-rates differential equations."),
 ("learn",11,secs("11H","11J"),"Solve with a definite integral, apply Euler's method, and read and sketch slope fields."),
 ("review",11,[],"Exam-style differential equations review."),
 ("learn",12,secs("12A","12C"),"Relate position, velocity and acceleration, use the constant acceleration formulas and read velocity-time graphs."),
 ("learn",12,secs("12D","12E"),"Solve motion problems where v = f(x) or a = f(v), using a = v dv/dx = d/dx(v^2/2)."),
 ("review",12,[],"Exam-style kinematics review."),
 ("learn",13,secs("13A","13D"),"Describe paths with vector functions, differentiate and integrate them, and find velocity, speed and acceleration along a curve."),
 ("consol",0,[],"Redo your flagged questions, then a short mixed set on differential equations, kinematics and vector calculus."),
 ("review",13,[],"Exam-style vector calculus review."),
 ("revise",0,["8","9","10","11","12","13"],"Mixed calculus revision across Chapters 8 to 13, in place of the textbook's revision chapter 14."),
 ("learn",15,secs("15A","15C"),"Find the mean and variance of aX + b and of sums of independent random variables, and use sums of normal variables."),
 ("learn",15,secs("15D","15F"),"Find the distribution of the sample mean and use it to find probabilities, including by simulation."),
 ("review",15,[],"Exam-style linear combinations and sample mean review."),
 ("learn",16,secs("16A","16B"),"Construct approximate confidence intervals for a mean and carry out hypothesis tests with p-values."),
 ("consol",0,[],"Redo your flagged questions, then a short mixed set on statistics."),
 ("learn",16,secs("16C","16E"),"Choose one-tail or two-tail tests, find critical values, and work with type I and type II errors."),
 ("review",16,[],"Exam-style statistical inference review."),
 ("revise",0,["15","16"],"Mixed statistics revision, in place of the textbook's revision chapter 17."),
 ("revise",0,["1","2","3","6","8","9","10"],"Mixed revision of the Unit 3 chapters."),
 ("revise",0,["4","5","11","12","13","15","16"],"Mixed revision of the Unit 4 chapters."),
 ("exam",0,[],"Timed practice Exam 1: technology-free, 1 hour. Mark it with the solutions afterwards."),
 ("exam",0,[],"Timed practice Exam 2: technology-active, 2 hours, multiple choice then extended response."),
 ("consol",0,[],"Final redo: everything still flagged, then a short mixed set across the course."),
]
assert len(P) == 58
EST = {"learn":105,"review":100,"consol":65,"revise":105,"exam":120}
