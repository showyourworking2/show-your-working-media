# Specialist / Extension additions for the Show Your Working playlist map
S = "Specialist"
SPEC_VIDEOS = [
# ---------- Proof, number & logic ----------
("SPR01","Proof & logic",S,"Proof techniques: direct proof, counterexamples, contradiction and contrapositive","How to write a proof, converse and contrapositive, proof by contradiction (√2 is irrational, infinitely many primes), disproof by counterexample."),
("SPR02","Proof & logic",S,"Proof by mathematical induction","The three steps written properly, sums of series, divisibility results and the common mistakes in the inductive step."),
("SPR03","Proof & logic",S,"Proving inequalities (and induction with inequalities)","AM–GM and squares-are-non-negative proofs, proving inequalities by induction (NSW Extension 2)."),
("SPR04","Proof & logic",S,"Number systems, sets, rational and irrational numbers","N, Z, Q, R and C, set notation, recurring decimals to fractions, proving a number is irrational."),
("SPR05","Proof & logic",S,"Logic: truth tables, Boolean algebra and logic gates","Propositions and connectives, truth tables, tautologies, Boolean algebra laws, Karnaugh maps, simplifying logic circuits (VCE)."),
("SPR06","Proof & logic",S,"Algorithms and pseudocode","What an algorithm is, sequence/selection/repetition, writing and tracing pseudocode (VCE Specialist)."),
("SPR07","Proof & logic",S,"Circle geometry theorems and their proofs","Angle at centre, angles in a semicircle and same segment, cyclic quadrilaterals, tangent theorems, chords, writing geometric proofs."),
("SPR08","Proof & logic",S,"Graph theory proofs","Isomorphism, complements, regular and Platonic graphs, handshaking lemma, proofs about trees and planar graphs (VCE Specialist)."),
("SPR09","Proof & logic",S,"Pigeonhole principle and inclusion–exclusion","The pigeonhole principle in counting arguments, inclusion–exclusion for two and three sets, combinatorial identities."),
# ---------- Vectors ----------
("SVE01","Vectors",S,"Introduction to vectors in 2D","Vectors vs scalars, notation, magnitude and direction, adding and subtracting vectors, scalar multiples."),
("SVE02","Vectors",S,"Vector components, unit vectors and position vectors","i–j component form, column vectors, magnitude, unit vectors, position vectors and the vector between two points."),
("SVE03","Vectors",S,"The scalar (dot) product","Dot product in both forms, angle between vectors, perpendicular and parallel vectors."),
("SVE04","Vectors",S,"Vector projections (scalar and vector resolutes)","Projection of one vector onto another, resolving into parallel and perpendicular parts, shortest distance problems."),
("SVE05","Vectors",S,"Geometric proofs using vectors","Proving geometric results (diagonals of a parallelogram, midpoint theorems, perpendicularity) with vectors."),
("SVE06","Vectors",S,"Vectors in context: forces, relative velocity and navigation","Resultant forces and statics, relative velocity, boats crossing rivers and planes in wind."),
("SVE07","Vectors",S,"Vectors in 3D","i–j–k notation, magnitude, unit vectors, dot product and angles in three dimensions, collinear points."),
("SVE08","Vectors",S,"The cross (vector) product","Calculating a × b, perpendicular vectors, area of parallelograms and triangles, its properties."),
("SVE09","Vectors",S,"Vector and Cartesian equations of lines","Lines in 2D and 3D, parametric form, intersecting, parallel and skew lines, angle between lines."),
("SVE10","Vectors",S,"Equations of planes","Vector, Cartesian and normal forms of a plane, line–plane and plane–plane intersections, distances."),
("SVE11","Vectors",S,"Systems of linear equations in three variables","Gaussian elimination, unique/no/infinite solutions, geometric meaning (planes meeting)."),
("SVE12","Vectors",S,"Vector calculus: position, velocity and acceleration vectors","r(t), differentiating and integrating vector functions, paths of particles, speed and Cartesian equations of paths."),
("SVE13","Vectors",S,"Projectile motion","Horizontal and vertical components, time of flight, range, maximum height, Cartesian equation of the path."),
# ---------- Matrices & transformations ----------
("SMA02","Matrices",S,"Transformation matrices","Rotations, reflections, dilations and shears as matrices, composite and inverse transformations, determinant as area scale factor."),
# ---------- Further trig ----------
("STR01","Further trig",S,"Compound and double angle formulas","sin(2x), cos(2x), tan(2x) and compound angle results, exact values and proving identities."),
("STR02","Further trig",S,"Auxiliary angle form: a sin x + b cos x","Writing a sin x + b cos x as R sin(x ± α) or R cos(x ± α), maxima and minima, solving equations."),
("STR03","Further trig",S,"Reciprocal trig functions: sec, cosec and cot","Definitions, graphs and asymptotes, identities like 1 + tan²x = sec²x, solving equations."),
("STR04","Further trig",S,"Inverse trig functions","sin⁻¹, cos⁻¹, tan⁻¹ definitions and principal domains, graphs and transformations, exact values, simplifying expressions."),
("STR05","Further trig",S,"Proving trig identities and solving harder trig equations","Strategies for identity proofs, t-formulas, equations needing double-angle or auxiliary-angle forms, general solutions."),
("STR06","Further trig",S,"Trigonometry in three dimensions","Angles between lines and planes, angle of elevation problems in 3D, using the sine and cosine rules in 3D."),
# ---------- Complex numbers ----------
("SCX01","Complex numbers",S,"Introduction to complex numbers","i, Cartesian form, arithmetic, conjugates, dividing, solving quadratics with complex roots."),
("SCX02","Complex numbers",S,"The Argand plane: modulus and argument","Plotting complex numbers, modulus, argument (principal value), geometric meaning of addition and conjugation."),
("SCX03","Complex numbers",S,"Polar (modulus–argument) form","Converting to and from polar form, multiplying and dividing in polar form, geometric meaning as rotation and scaling."),
("SCX04","Complex numbers",S,"De Moivre's theorem","Powers of complex numbers, proving it by induction, using it for trig identities."),
("SCX05","Complex numbers",S,"Roots of complex numbers","Finding nth roots, roots of unity, plotting roots on the Argand plane."),
("SCX06","Complex numbers",S,"Regions and loci in the complex plane","Lines, circles, rays and ellipses from |z − a| and arg(z) conditions, shading regions."),
("SCX07","Complex numbers",S,"Factorising polynomials over C","Conjugate root theorem, factor theorem with complex roots, solving cubics and quartics over C."),
("SCX08","Complex numbers",S,"Exponential form of complex numbers","Euler's formula e^(iθ), exponential form calculations, links to polar form (NSW Extension 2)."),
# ---------- Functions & graphs (Specialist) ----------
("SFG01","Functions & graphs (Spec)",S,"Partial fractions","Decomposing rational functions with linear and repeated linear (and quadratic) factors, equating coefficients."),
("SFG02","Functions & graphs (Spec)",S,"Rational functions and reciprocal graphs","Sketching y = 1/f(x) and rational functions, vertical, horizontal and oblique asymptotes."),
("SFG03","Functions & graphs (Spec)",S,"Graphs of |f(x)|, f(|x|) and sums of functions","Sketching y = |f(x)|, y = f(|x|), y = f(x) ± g(x) from a given graph, domains and ranges."),
("SFG04","Functions & graphs (Spec)",S,"Parametric equations","Lines, parabolas and circles in parametric form, converting to Cartesian form, sketching."),
("SFG05","Functions & graphs (Spec)",S,"Sums and products of roots, and multiplicity","Relationships between roots and coefficients, multiple roots and what they look like on the graph."),
("SFG06","Functions & graphs (Spec)",S,"Inequalities: cubic, rational and absolute value","Solving cubic and rational inequalities, |ax + b| inequalities, graphical methods."),
("SFG07","Functions & graphs (Spec)",S,"Conic sections and loci","Locus definitions of circles, parabolas, ellipses and hyperbolas in Cartesian and parametric form (VCE)."),
("SFG08","Functions & graphs (Spec)",S,"Polar coordinates and polar graphs","Converting between polar and Cartesian coordinates, sketching polar graphs (VCE)."),
# ---------- Further calculus ----------
("SCA01","Further calculus",S,"Implicit differentiation","Differentiating relations like circles and ellipses, finding gradients and tangents to implicit curves."),
("SCA02","Further calculus",S,"Derivatives of inverse trig functions","d/dx sin⁻¹, cos⁻¹, tan⁻¹ including with the chain rule, derivative of an inverse function."),
("SCA03","Further calculus",S,"Integration by substitution","Choosing u, changing the limits, recognising f′(g(x))g′(x) patterns."),
("SCA04","Further calculus",S,"Integrating trig powers using identities","∫sin²x, ∫cos²x, odd powers and products using double-angle and Pythagorean identities."),
("SCA05","Further calculus",S,"Integration with partial fractions","Integrating rational functions after decomposition, including log and inverse tan results."),
("SCA06","Further calculus",S,"Integration by parts","The formula, choosing u and dv (LIATE), repeated parts and definite integrals."),
("SCA07","Further calculus",S,"Integrals giving inverse trig functions","∫1/√(a² − x²), ∫a/(a² + x²), completing the square first."),
("SCA08","Further calculus",S,"Volumes of solids of revolution","Rotating around the x- and y-axes, volumes between two curves (washer method)."),
("SCA09","Further calculus",S,"Arc length and surface area","Length of a curve and surface area of revolution by integration (VCE Specialist)."),
("SCA10","Further calculus",S,"Related rates of change","Chain rule set-ups for filling tanks, expanding circles, sliding ladders and shadows."),
("SCA11","Further calculus",S,"Differential equations: solving and separable","dy/dx = f(x), dy/dx = g(y), separation of variables, general and particular solutions, verifying solutions."),
("SCA12","Further calculus",S,"Slope fields and Euler's method","Reading and drawing slope fields, solution curves through a point, Euler's method approximations."),
("SCA13","Further calculus",S,"Differential equation models: growth, decay, logistic and mixing","Setting up and solving dQ/dt = kQ, Newton's law of cooling, logistic growth, mixing tank problems."),
("SCA14","Further calculus",S,"Kinematics: acceleration as a function of x or v","a = v dv/dx = d/dx(½v²), finding v and x when acceleration depends on position or velocity."),
("SCA15","Further calculus",S,"Simple harmonic motion","ẍ = −n²x, amplitude, period, centre of motion, solving SHM problems."),
("SCA16","Further calculus",S,"Resisted motion and projectiles with resistance","Newton's second law with resistance proportional to v or v², terminal velocity, resisted projectiles."),
("SCA18","Further calculus",S,"Parametric differentiation and tangents","dy/dx for parametric curves, tangents and normals to parametric and trig-parameterised curves."),
# ---------- Statistics (Specialist) ----------
("SST01","Statistics (Spec)",S,"Linear combinations of random variables","E(aX + bY), Var(aX + bY) for independent variables, sums of normal variables."),
("SST02","Statistics (Spec)",S,"Sample means and the central limit theorem","Distribution of the sample mean, standard error, central limit theorem, simulation."),
("SST04","Statistics (Spec)",S,"Hypothesis testing for a mean","Null and alternative hypotheses, p-values, significance level, type I and II errors (VCE Specialist)."),
]

SPEC_P = []
def sp(pid, state, course, unit, title, src, sections):
    SPEC_P.append((pid, state, course, unit, title, src, sections))

QS = "QLD_QCE_Specialist_Mathematics_2025_syllabus.pdf"
sp("QLD-S1","QLD","QCE Specialist Mathematics","Unit 1","QCE Specialist Maths Unit 1 — Combinatorics, proof, vectors & matrices",QS,[
 ("T1 Combinatorics",["FUN12","SPR09"]),
 ("T2 Introduction to proof",["SPR01","SPR04"]),
 ("T3 Vectors in the plane",["SVE01"]),
 ("T4 Algebra of vectors in two dimensions",["SVE02","SVE03","SVE04","SVE06"]),
 ("T5 Matrices",["MAT01","MAT02","MAT04"]),
 ("Calculator skills",["TEC02"])])
sp("QLD-S2","QLD","QCE Specialist Mathematics","Unit 2","QCE Specialist Maths Unit 2 — Complex numbers, further proof, trigonometry, functions & transformations",QS,[
 ("T1 Complex numbers",["SCX01","SCX02"]),
 ("T2 Complex arithmetic and algebra",["SCX03","SCX06"]),
 ("T3 Circle and geometric proofs",["SPR07","SVE05"]),
 ("T4 Trigonometry and functions",["SFG02","FUN07","STR03","STR01","STR02","STR05"]),
 ("T5 Matrices and transformations",["SMA02"])])
sp("QLD-S3","QLD","QCE Specialist Mathematics","Unit 3","QCE Specialist Maths Unit 3 — Further complex numbers, proof, vectors & matrices",QS,[
 ("T1 Further complex numbers",["SCX05","SCX07"]),
 ("T2 Mathematical induction and trigonometric proofs",["SPR02","SCX04"]),
 ("T3 Vectors in two and three dimensions",["SVE07","SVE08","SVE09","SVE10"]),
 ("T4 Vector calculus",["SVE12","SVE13"]),
 ("T5 Further matrices",["MAT04","SVE11"])])
sp("QLD-S4","QLD","QCE Specialist Mathematics","Unit 4","QCE Specialist Maths Unit 4 — Further calculus & statistical inference",QS,[
 ("T1 Integration techniques",["SCA03","SCA06","SFG01","SCA05","SCA02","SCA07","SCA04"]),
 ("T2 Applications of integral calculus",["SCA08"]),
 ("T3 Rates of change and differential equations",["SCA10","SCA11","SCA12","SCA13"]),
 ("T4 Modelling motion",["SCA14","SCA15","SCA16"]),
 ("T5 Statistical inference",["SST01","SST02","PRB18","TEC03"])])

V = "VIC_VCE_Mathematics_Study_Design_2023-2027.docx"
sp("VIC-S1","VIC","VCE Specialist Mathematics","Unit 1","VCE Specialist Maths Unit 1",V,[
 ("AoS1 Algebra, number and structure: proof and number",["SPR04","SPR01","SPR02"]),
 ("AoS1 Graph theory",["NET03","NET04","NET05","SPR08"]),
 ("AoS1 Logic and algorithms",["SPR05","SPR06"]),
 ("AoS2 Sequences, series and recurrence",["SEQ01","SEQ02","SEQ03","SEQ04","SEQ05"]),
 ("AoS2 Combinatorics",["FUN12","SPR09"]),
 ("AoS2 Matrices",["MAT01","MAT02","MAT04"]),
 ("Calculator skills",["TEC04"])])
sp("VIC-S2","VIC","VCE Specialist Mathematics","Unit 2","VCE Specialist Maths Unit 2",V,[
 ("AoS1 Data analysis, probability and statistics",["SST01","SST02"]),
 ("AoS2 Space and measurement: trigonometry and transformations",["TRG01","STR01","STR02","TRI04","TRI06","STR06","SMA02"]),
 ("AoS2 Space and measurement: vectors in the plane",["SVE01","SVE02","SVE03","SVE04","SVE05","SVE06"]),
 ("AoS3 Algebra, number and structure: complex numbers",["SCX01","SCX02","SCX03","SCX06"]),
 ("AoS4 Functions, relations and graphs",["SFG01","SFG02","STR03","STR04","SFG07","SFG08","SFG04"])])
sp("VIC-S34","VIC","VCE Specialist Mathematics","Units 3 & 4","VCE Specialist Maths Units 3 & 4",V,[
 ("AoS1 Discrete mathematics: proof",["SPR01","SPR02"]),
 ("AoS2 Functions, relations and graphs",["SFG01","SFG02","STR03","STR04"]),
 ("AoS3 Algebra, number and structure: complex numbers",["SCX03","SCX04","SCX05","SCX07","SCX06"]),
 ("AoS4 Calculus",["SCA01","SCA02","SCA03","SCA04","SCA05","SCA06","SCA07","SCA08","SCA09","SCA10","SCA11","SCA12","SCA13","SCA14"]),
 ("AoS5 Space and measurement: vectors, lines and planes",["SVE07","SVE08","SVE09","SVE10","SVE12"]),
 ("AoS6 Data analysis, probability and statistics",["SST01","SST02","PRB18","SST04"]),
 ("Calculator skills",["TEC04","TEC05"])])

E1 = "NSW_Mathematics_Extension_1_11-12_Syllabus_2024.pdf"
E2 = "NSW_Mathematics_Extension_2_11-12_Syllabus_2024.pdf"
sp("NSW-E11","NSW","NSW Mathematics Extension 1 (2024)","Year 11","NSW Maths Extension 1 Year 11",E1,[
 ("Further work with functions",["SFG03","SFG02","STR03","FUN16","SFG04","SFG06"]),
 ("Polynomials",["FUN08","FUN09","SFG05"]),
 ("Further trigonometry",["STR06","TRG06","STR01","STR02","STR05"]),
 ("Permutations and combinations",["FUN12","SPR09"]),
 ("The binomial theorem",["FUN11"])])
sp("NSW-E12","NSW","NSW Mathematics Extension 1 (2024)","Year 12","NSW Maths Extension 1 Year 12",E1,[
 ("Proof by mathematical induction",["SPR02"]),
 ("Introduction to vectors",["SVE01","SVE02","SVE03","SVE04","SVE12","SVE13"]),
 ("Inverse trigonometric functions",["STR04"]),
 ("Further calculus skills",["SCA18","SCA02","SCA03","SCA04","SCA07"]),
 ("Further applications of calculus",["SFG05","SCA10","SCA08","SCA11","SCA12","SCA13"]),
 ("The binomial distribution and sampling distribution of the mean",["PRB08","PRB09","PRB10","SST02"])])
sp("NSW-X12","NSW","NSW Mathematics Extension 2 (2024)","Year 12","NSW Maths Extension 2 Year 12",E2,[
 ("The nature of proof",["SPR01","SPR03","SPR02"]),
 ("Further work with vectors",["SVE07","SVE09","SVE05"]),
 ("Introduction to complex numbers",["SCX01","SCX02","SCX03","SCX08","SCX04","SCX05","SCX07","SCX06"]),
 ("Further integration",["SCA03","SFG01","SCA05","SCA06"]),
 ("Applications of calculus to mechanics",["SCA14","SCA15","SCA16","SVE13"])])

def ac_spec(prefix, state, course, y11, y12, units12=True, stats=True):
    sp(f"{prefix}-S1",state,course,"Unit 1",f"{course} Unit 1",y11,[
     ("1.1 Geometry",["SPR01","SPR07"]),
     ("1.2 Combinatorics",["FUN12","SPR09"]),
     ("1.3 Vectors in the plane",["SVE01","SVE02","SVE03","SVE04","SVE05","SVE06"]),
     ("Calculator skills",["TEC04"])])
    sp(f"{prefix}-S2",state,course,"Unit 2",f"{course} Unit 2",y11,[
     ("2.1 Trigonometry",["STR03","STR01","STR02","STR05"]),
     ("2.2 Matrices",["MAT01","MAT02","MAT04","SMA02"]),
     ("2.3 Real and complex numbers",["SPR04","SPR02","SCX01","SCX02"])])
    sp(f"{prefix}-S3",state,course,"Unit 3",f"{course} Unit 3",y12,[
     ("3.1 Complex numbers",["SCX03","SCX04","SCX05","SCX06","SCX07"]),
     ("3.2 Functions and sketching graphs",["FUN17","FUN16","SFG02","FUN07","SFG06"]),
     ("3.3 Vectors in three dimensions",["SVE07","SVE08","SVE09","SVE10","SVE11","SVE12"])])
    sp(f"{prefix}-S4",state,course,"Unit 4",f"{course} Unit 4",y12,[
     ("4.1 Integration and applications of integration",["SCA03","SCA02","SCA07","SCA04","SCA05","SCA08"]),
     ("4.2 Rates of change and differential equations",["SCA01","SCA10","SCA11","SCA12","SCA13","SCA14","SCA15"]),
     ("4.3 Statistical inference",["SST01","SST02","PRB18","TEC05"])])

ac_spec("WA","WA","WACE Mathematics Specialist ATAR","WA_Mathematics_Specialist_ATAR_Year11_2026.pdf","WA_Mathematics_Specialist_ATAR_Year12_2027.pdf")

SM1="SA_SACE_Stage1_Mathematics_(Methods_pathway).docx"
sp("SA-S1","SA & NT","SACE Mathematics (Specialist pathway)","Stage 1","SACE Stage 1 Mathematics — Specialist topics 7–12 (SA & NT)",SM1,[
 ("T7 Arithmetic and geometric sequences and series",["SEQ01","SEQ02","SEQ03","SEQ04"]),
 ("T8 Geometry",["SPR07","SPR01"]),
 ("T9 Vectors in the plane",["SVE01","SVE02","SVE03","SVE04","SVE05"]),
 ("T10 Further trigonometry",["STR03","STR01","STR02","STR05"]),
 ("T11 Matrices",["MAT02","MAT04","SMA02"]),
 ("T12 Real and complex numbers",["SPR04","SPR02","SCX01","SCX02"]),
 ("Calculator skills",["TEC02"])])
sp("SA-S2","SA & NT","SACE Specialist Mathematics","Stage 2","SACE Specialist Maths Stage 2 (SA & NT)","SA_SACE_Stage2_Specialist_Mathematics.docx",[
 ("T1 Mathematical induction",["SPR02"]),
 ("T2 Complex numbers",["SCX03","SCX06","SCX04","SCX05","SCX07"]),
 ("T3 Functions and sketching graphs",["FUN17","FUN16","SFG02","FUN07"]),
 ("T4 Vectors in three dimensions",["SVE07","SVE08","SVE09","SVE10","SVE11"]),
 ("T5 Integration techniques and applications",["SCA03","SCA07","SCA04","SFG01","SCA05","SCA08"]),
 ("T6 Rates of change and differential equations",["SCA01","SCA11","SCA12","SCA13","SCA18","SCA10","SCA14"]),
 ("Calculator skills",["TEC02"])])

sp("TAS-S4","TAS","TASC Mathematics Specialised","Level 4 (MTS415118)","TASC Mathematics Specialised Level 4","TAS_TASC_Mathematics_Specialised_Level4_MTS415118.pdf",[
 ("Unit 2 T1 Trigonometry",["STR03","STR01","STR02","STR05"]),
 ("Unit 2 T2 Matrices",["MAT02","MAT04","SMA02"]),
 ("Unit 2 T3 Real and complex numbers",["SPR04","SPR02","SCX01","SCX02"]),
 ("Unit 3 T1 Complex numbers",["SCX03","SCX04","SCX05","SCX06","SCX07"]),
 ("Unit 3 T2 Functions and sketching graphs",["FUN17","FUN16","SFG02","FUN07"]),
 ("Unit 3 T3 Vectors in three dimensions",["SVE07","SVE08","SVE09","SVE10","SVE11","SVE12"]),
 ("Unit 4 T1 Integration and applications of integration",["SCA03","SCA02","SCA07","SCA04","SCA05","SCA08"]),
 ("Unit 4 T2 Rates of change and differential equations",["SCA01","SCA10","SCA11","SCA12","SCA13","SCA14","SCA15"]),
 ("Calculator skills",["TEC02"])])

ac_spec("ACT","ACT","ACT BSSS Specialist Mathematics","ACT_BSSS_Specialist_Mathematics_T.pdf","ACT_BSSS_Specialist_Mathematics_T.pdf")

SPEC_SOURCES = [
 ("QLD","QCE Specialist Mathematics 2025 syllabus (v1.4)","QLD_QCE_Specialist_Mathematics_2025_syllabus.pdf","https://www.qcaa.qld.edu.au/senior/senior-subjects/syllabuses/mathematics/specialist-mathematics","For students completing in 2026 or beyond"),
 ("VIC","VCE Mathematics Study Design 2023–2027 (Specialist)","VIC_VCE_Mathematics_Study_Design_2023-2027.docx","https://www.vcaa.vic.edu.au/curriculum/vce-curriculum/vce-study-designs/mathematical-methods/vce-mathematical-methods","Same file as General and Methods"),
 ("NSW","Mathematics Extension 1 11–12 Syllabus (2024)","NSW_Mathematics_Extension_1_11-12_Syllabus_2024.pdf","https://curriculum.nsw.edu.au/learning-areas/mathematics/mathematics-extension-1-11-12-2024/content","Year 11 from 2026, first HSC 2027"),
 ("NSW","Mathematics Extension 2 11–12 Syllabus (2024)","NSW_Mathematics_Extension_2_11-12_Syllabus_2024.pdf","https://curriculum.nsw.edu.au/learning-areas/mathematics/mathematics-extension-2-11-12-2024/content","Year 12 only; assumes Extension 1"),
 ("WA","Mathematics Specialist ATAR Year 11 (for teaching from 2026)","WA_Mathematics_Specialist_ATAR_Year11_2026.pdf","https://senior-secondary.scsa.wa.edu.au/syllabus-and-support-materials/mathematics/mathematics-specialist",""),
 ("WA","Mathematics Specialist ATAR Year 12 (for teaching from 2027)","WA_Mathematics_Specialist_ATAR_Year12_2027.pdf","https://senior-secondary.scsa.wa.edu.au/syllabus-and-support-materials/mathematics/mathematics-specialist","New Year 12 version starts 2027"),
 ("SA & NT","SACE Stage 1 Mathematics subject outline (Specialist pathway = Topics 7–12)","SA_SACE_Stage1_Mathematics_(Methods_pathway).docx","https://www.sace.sa.edu.au/web/mathematics","Same file as the Methods pathway"),
 ("SA & NT","SACE Stage 2 Specialist Mathematics subject outline","SA_SACE_Stage2_Specialist_Mathematics.docx","https://www.sace.sa.edu.au/web/specialist-mathematics",""),
 ("TAS","TASC Mathematics Specialised Level 4 (MTS415118)","TAS_TASC_Mathematics_Specialised_Level4_MTS415118.pdf","https://www.tasc.tas.gov.au/students/courses/mathematics/","Covers Units 2–4 content"),
 ("ACT","BSSS Specialist Mathematics T","ACT_BSSS_Specialist_Mathematics_T.pdf","https://www.bsss.act.edu.au/act_senior_secondary_system/curriculum/bsss_courses/mathematics/specialist_mathematics_t",""),
]
