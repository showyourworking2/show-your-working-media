# Show Your Working — master video library and playlist map (all states, General + Methods)

# (id, group, stream, title, what it covers)
VIDEOS = [
# ---------- Algebra & linear relationships (General / shared) ----------
("ALG01","Algebra & linear","General","Substituting into and rearranging formulas","Plug values into linear and non-linear formulas, change the subject of a formula, build a table of values. Common mistake: rearranging in the wrong order of operations."),
("ALG02","Algebra & linear","General","Solving linear equations (and turning words into equations)","Solve equations with brackets, fractions and unknowns on both sides; write an equation from a word problem and interpret the answer."),
("ALG03","Algebra & linear","Both","Straight-line graphs: gradient, intercepts and y = mx + c","Gradient from two points or a graph, x- and y-intercepts, sketching a line with and without technology."),
("ALG04","Algebra & linear","General","Linear models in context","What the gradient and intercept mean in a real situation (cost per km, fixed fee), predictions, interpolation vs extrapolation, limits of a linear model."),
("ALG05","Algebra & linear","Methods","Finding the equation of a line","Point-gradient form, line through two points, parallel and perpendicular lines, midpoint and distance."),
("ALG06","Algebra & linear","Both","Simultaneous linear equations","Solve two equations graphically, by substitution and by elimination; set up a pair of equations from a word problem."),
("ALG07","Algebra & linear","General","Break-even analysis: cost, revenue and profit","Model cost and revenue as lines, find and interpret the break-even point, profit/loss regions, spreadsheet version."),
("ALG08","Algebra & linear","Both","Piecewise (hybrid) and step graphs","Sketch and read piecewise linear and step graphs (taxi fares, parking, phone plans), open and closed endpoints."),
("ALG09","Algebra & linear","General","Linear programming","Constraints as inequalities, graphing the feasible region, objective function, finding the optimal corner point."),
("ALG10","Algebra & linear","Both","Direct and inverse variation","y = kx and y = k/x, finding k, recognising proportion from tables and graphs, practical problems."),
("ALG11","Algebra & linear","General","Exponential models (General maths)","Graphs of y = a·b^x for growth and decay, reading values, interpreting the starting value and growth factor, limits of the model."),
("ALG12","Algebra & linear","General","Quadratic models (General maths)","Parabolas in context: vertex, axis of symmetry, intercepts from a graph, maximum height/profit problems."),
("ALG13","Algebra & linear","General","Ratios, rates and the unitary method","Simplify ratios, divide a quantity in a ratio, rates and unit conversions, best-buy comparisons, capture–recapture."),
("ALG14","Algebra & linear","General","Practical formulas: speed, stopping distance, BAC and dosages","Distance–speed–time with unit changes, stopping distance, blood alcohol content, medication dosage formulas (NSW Standard)."),
# ---------- Consumer & financial maths ----------
("FIN01","Financial maths","General","Wages, salaries, overtime, commission and piecework","Weekly/fortnightly/monthly pay from a salary, hourly rates, time-and-a-half, double time, commission, piecework, leave loading."),
("FIN02","Financial maths","General","Income tax, PAYG, Medicare levy and government payments","Taxable income and deductions, using the tax table, Medicare levy, refunds vs amounts owing, allowances and pensions."),
("FIN03","Financial maths","General","Budgets and unit pricing","Fixed vs discretionary spending, building a personal budget, unit cost and best-value comparisons."),
("FIN04","Financial maths","General","Percentage change: mark-ups, discounts, GST, profit and loss","Percentage increase/decrease, successive discounts, GST in and out of a price, inflation, profit and loss."),
("FIN05","Financial maths","General","Buying on terms, buy now pay later and credit cards","Deposits and repayments, total cost and interest of terms, BNPL fees, credit card interest, comparing payment methods."),
("FIN06","Financial maths","General","Currency exchange","Converting between AUD and foreign currencies with exchange rates, buy/sell rates and fees."),
("FIN07","Financial maths","General","Shares: dividends, dividend yield and P/E ratio","Dividends on a share portfolio, dividend yield, price-to-earnings ratio, comparing shares, brokerage."),
("FIN08","Financial maths","General","Simple interest and straight-line depreciation","I = Prn, flat-rate depreciation, both as linear (arithmetic) growth/decay with graphs."),
("FIN09","Financial maths","General","Compound interest and the effective annual rate","A = P(1 + r/n)^nt, compounding frequency, finding P, r or n, effective annual rate to compare loans/investments, inflation."),
("FIN10","Financial maths","General","Reducing-balance depreciation","Declining-balance depreciation formula as geometric decay, book value, comparison with flat-rate and unit-cost depreciation."),
("FIN11","Financial maths","General","Recurrence relations for interest and depreciation","Write and use V(n+1) = R·V(n) and V(n+1) = V(n) ± d for compound interest, simple interest and depreciation."),
("FIN12","Financial maths","General","Reducing-balance loans and amortisation tables","Loan repayments with a recurrence relation, amortisation tables, interest vs principal, effect of rate and repayment changes."),
("FIN13","Financial maths","General","Annuities: future value (saving with regular deposits)","Future value of regular contributions, superannuation style savings, finding the deposit needed to hit a target."),
("FIN14","Financial maths","General","Annuities: present value (loans and retirement income)","Present value formula, how much you can borrow, regular withdrawals from a lump sum, when the money runs out."),
("FIN15","Financial maths","General","Perpetuities","A balance that pays forever: perpetuity formula, finding the payment or the lump sum needed."),
("FIN16","Financial maths","General","Interest-only loans and comparing loans","Interest-only vs principal-and-interest, extra repayments, refinancing and changing rates mid-loan (VCE focus)."),
("FIN17","Financial maths","General","Annuity interest-factor tables","Reading future value and present value interest-factor tables to find annuity values and contributions (NSW Standard)."),
("FIN18","Financial maths","General","Buying and running a car","Purchase costs, on-road costs, insurance, fuel consumption (L/100 km), running cost spreadsheets."),
# ---------- Measurement & geometry ----------
("MEA01","Measurement & geometry","General","Units, scientific notation and significant figures","Converting length/area/volume/capacity/mass units, prefixes, scientific notation, significant figures, measurement error."),
("MEA02","Measurement & geometry","General","Pythagoras' theorem in 2D and 3D","Finding a side, checking for right angles, 3D diagonals in boxes and pyramids, practical problems."),
("MEA03","Measurement & geometry","General","Perimeter and area (circles, sectors and composite shapes)","Triangles, trapeziums, parallelograms, circles, sectors, annuli and composite shapes."),
("MEA04","Measurement & geometry","General","Surface area of solids","Prisms, cylinders, pyramids, cones, spheres and composite solids; open vs closed shapes."),
("MEA05","Measurement & geometry","General","Volume and capacity","Volume of prisms, cylinders, pyramids, cones, spheres and composites; converting volume to capacity."),
("MEA06","Measurement & geometry","General","Similar figures and scale factors","Similar triangles, finding the scale factor, length k, area k² and volume k³ relationships."),
("MEA07","Measurement & geometry","General","Scale drawings, maps and building plans","Using a scale to find real lengths and areas, reading plans and their symbols, estimating materials and costs."),
("MEA08","Measurement & geometry","General","Area of land: traverse and offset surveys","Areas of irregular blocks from survey diagrams, trapezoidal rule for land area (NSW Standard)."),
("TRI01","Measurement & geometry","Both","Right-angled trig and angles of elevation and depression","SOH CAH TOA for sides and angles, degrees and minutes, elevation and depression problems."),
("TRI02","Measurement & geometry","Both","Bearings (true and compass)","Three-figure and compass bearings, drawing the diagram, back bearings, navigation problems."),
("TRI03","Measurement & geometry","Both","Area of a triangle: ½ab sin C and Heron's rule","Area with two sides and the included angle, Heron's rule with three sides."),
("TRI04","Measurement & geometry","Both","The sine rule","Finding sides and angles in non-right triangles, when to use the sine rule vs the cosine rule."),
("TRI05","Measurement & geometry","Both","The ambiguous case of the sine rule","Why two triangles can fit, finding both angles, deciding which answers are valid."),
("TRI06","Measurement & geometry","Both","The cosine rule","Finding a side (two sides + included angle) or an angle (three sides), mixed sine/cosine rule problems."),
("EAR01","Measurement & geometry","General","Latitude, longitude and distances on Earth","Great circles, locating places, angular and linear distance along meridians and the equator/parallels."),
("EAR02","Measurement & geometry","General","Time zones, UTC and daylight saving","Longitude and time (15° = 1 hour), UTC, the International Date Line, Australian time zones, flight problems."),
# ---------- Matrices ----------
("MAT01","Matrices","General","Matrix basics: types, order and storing information","Rows and columns, order, row/column/square/zero/identity matrices, storing data in a matrix."),
("MAT02","Matrices","General","Matrix arithmetic and multiplication","Adding, subtracting, scalar multiplication, when you can multiply, multiplying by hand up to 3×3."),
("MAT03","Matrices","General","Matrix applications: costing and powers","Using matrix products for costs and totals, powers of matrices with technology, interpreting the answer."),
("MAT04","Matrices","General","Determinants, inverses and matrix equations","2×2 determinant and inverse, singular matrices, solving AX = B and simultaneous equations with matrices."),
("MAT05","Matrices","General","Communication, dominance, binary and permutation matrices","One- and two-step communication, dominance (tournament) matrices, binary and permutation matrices."),
("MAT06","Matrices","General","Transition matrices and steady state","Setting up a transition matrix, predicting future states, long-run steady state, transition diagrams."),
("MAT07","Matrices","General","Leslie matrices and population models","Leslie matrix set-up (birth and survival rates), projecting a population by age group, long-term growth (VCE)."),
# ---------- Networks & decision maths ----------
("NET01","Networks","General","Graphs and networks: the key terms","Vertices, edges, degree, loops, simple/complete/bipartite/directed/weighted graphs, drawing a network from a map or table."),
("NET02","Networks","General","Adjacency matrices","Converting between a graph or digraph and its adjacency matrix, counting walks."),
("NET03","Networks","General","Planar graphs and Euler's formula","Redrawing a graph as planar, faces, v − e + f = 2."),
("NET04","Networks","General","Walks, trails, paths, circuits and cycles","The definitions side by side with examples, connected graphs and bridges."),
("NET05","Networks","General","Eulerian and Hamiltonian trails and circuits","Degree conditions for Euler trails/circuits, Hamiltonian paths and cycles, practical route problems."),
("NET06","Networks","General","Shortest path (inspection and Dijkstra's algorithm)","Finding the shortest path by inspection and step-by-step with Dijkstra's algorithm."),
("NET07","Networks","General","Trees and minimum spanning trees","Trees and spanning trees, Prim's (and Kruskal's) algorithm, minimum connector problems."),
("NET08","Networks","General","Critical path analysis","Activity networks from a precedence table, forward and backward scanning, EST/LST, float, critical path, minimum completion time."),
("NET09","Networks","General","Critical path extras: dummy activities, crashing and Gantt charts","When you need a dummy, crashing activities to reduce time and cost, Gantt charts."),
("NET10","Networks","General","Network flow: maximum flow and minimum cut","Sources and sinks, cut capacities, max-flow min-cut theorem, effect of changing an edge's capacity."),
("NET11","Networks","General","Assignment problems and the Hungarian algorithm","Bipartite graphs, allocation by inspection, Hungarian algorithm for min and max assignments."),
# ---------- Statistics (General) ----------
("STA01","Statistics","General","Types of data and the statistical investigation process","Categorical (nominal/ordinal) vs numerical (discrete/continuous), the investigation cycle: question, collect, analyse, interpret."),
("STA02","Statistics","General","Sampling methods, surveys and bias","Random, systematic, stratified and self-selected samples, questionnaire design, sources of bias."),
("STA03","Statistics","General","Displaying data: bar charts, histograms, stem plots and dot plots","Choosing the right display, frequency tables, histograms with grouped data, describing shape (skew, modes)."),
("STA04","Statistics","General","Summary statistics: mean, median, mode, range, IQR and standard deviation","Calculating by hand and with a calculator, choosing mean vs median, effect of outliers."),
("STA05","Statistics","General","Box plots, the five-number summary and outliers","Quartiles, drawing box plots, the 1.5 × IQR outlier fences."),
("STA06","Statistics","General","Comparing groups: parallel box plots and back-to-back stem plots","Comparing centre, spread and shape between groups and writing the comparison properly."),
("STA07","Statistics","General","The normal distribution: z-scores and the 68–95–99.7 rule","Bell curve, z-scores to compare results, empirical rule percentages, normal probabilities and quantiles (General level)."),
("STA08","Statistics","General","Two-way tables and association between categorical variables","Row/column percentages, deciding if there's an association, writing the conclusion."),
("STA09","Statistics","General","Scatterplots and describing association","Explanatory vs response variable, direction, form, strength and outliers."),
("STA10","Statistics","General","Correlation coefficient r and coefficient of determination r²","Calculating r with technology, interpreting r and r², converting between them."),
("STA11","Statistics","General","Least-squares regression line","Line of best fit (by eye and least squares), equation from summary stats, interpreting slope and intercept in context."),
("STA12","Statistics","General","Residuals and residual plots","Calculating residuals, reading a residual plot to decide if a linear model fits."),
("STA13","Statistics","General","Predictions, extrapolation and correlation vs causation","Interpolation vs extrapolation, why association isn't causation, lurking/confounding variables, coincidence."),
("STA14","Statistics","General","Data transformations to linearity","Log, squared and reciprocal transformations, choosing one with the circle of transformations, using the new model (VCE)."),
("STA15","Statistics","General","Time series: trend, seasonality and irregular fluctuations","Time series plots and describing their features, outliers and structural change."),
("STA16","Statistics","General","Smoothing time series: moving averages","Odd and even (centred) moving averages, median smoothing from a graph, using spreadsheets."),
("STA17","Statistics","General","Seasonal indices and deseasonalising","Seasonal indices (average percentage method), deseasonalising and reseasonalising, forecasting with a trend line."),
("STA18","Statistics","General","Relative frequency and probability (General)","Relative frequency, expected frequency, tables and tree diagrams, two-step experiments (NSW Standard)."),
# ---------- Sequences ----------
("SEQ01","Sequences","Both","Arithmetic sequences","Recursive and explicit (nth term) rules, tables and graphs, linear growth/decay applications."),
("SEQ02","Sequences","Both","Arithmetic series","Sum of the first n terms, finding n, practical sum problems."),
("SEQ03","Sequences","Both","Geometric sequences","Recursive and explicit rules, common ratio, graphs, exponential growth/decay applications."),
("SEQ04","Sequences","Both","Geometric series and limiting sums","Sum of n terms, when an infinite sum exists, limiting sum formula, recurring decimals and applications."),
("SEQ05","Sequences","General","First-order linear recurrence relations","u(n+1) = r·u(n) + d, generating terms, long-term behaviour and steady state, modelling."),
# ---------- Functions & algebra (Methods) ----------
("FUN01","Functions & algebra","Methods","Index laws, negative and fractional indices","All index laws, negative and fractional powers, converting surds/radicals to index form, scientific notation."),
("FUN02","Functions & algebra","Methods","Surds: simplifying and rationalising","Simplifying surds, four operations, rationalising denominators including binomial denominators."),
("FUN03","Functions & algebra","Methods","Quadratic equations: factorising, completing the square and the formula","All three methods and when to use each, solving by technology."),
("FUN04","Functions & algebra","Methods","The discriminant","Number and type of roots, finding values of k for two/one/no solutions, tangent problems."),
("FUN05","Functions & algebra","Methods","Graphing parabolas","Turning point, factored and general form, intercepts, axis of symmetry, finding the equation from a graph."),
("FUN06","Functions & algebra","Methods","Functions and relations: notation, domain and range","Mappings, vertical line test, f(x) notation, maximal/natural domain, range from a graph."),
("FUN07","Functions & algebra","Methods","Piecewise and absolute value functions","Sketching hybrid functions, |x| and |f(x)| graphs, solving absolute value equations."),
("FUN08","Functions & algebra","Methods","Polynomials and cubic/quartic graphs","Degree, coefficients, expanding, shapes of cubics and quartics, intercepts, end behaviour, repeated roots."),
("FUN09","Functions & algebra","Methods","Polynomial division, remainder and factor theorems","Long division, remainder theorem, factor theorem to find factors of cubics."),
("FUN10","Functions & algebra","Methods","Solving cubic and quartic equations","Factorising cubics, null factor law, using technology, sketching from the solutions."),
("FUN11","Functions & algebra","Methods","Combinations, Pascal's triangle and the binomial theorem","nCr notation and formula, Pascal's triangle, expanding (a + b)^n, finding a specific term."),
("FUN12","Functions & algebra","Methods","Counting: multiplication principle, permutations and combinations","Multiplication and addition principles, arrangements, selections, counting to find probabilities."),
("FUN13","Functions & algebra","Methods","Power functions and hyperbolas","y = 1/x, 1/x², √x, x^n and their transformations, asymptotes, inverse proportion."),
("FUN14","Functions & algebra","Methods","Circles and semicircles","(x − h)² + (y − k)² = r², completing the square to find centre and radius, semicircles as functions."),
("FUN15","Functions & algebra","Methods","Transformations of graphs","Translations, dilations and reflections in the right order, mapping notation, finding the rule after transformations."),
("FUN16","Functions & algebra","Methods","Inverse functions","One-to-one functions, finding f⁻¹(x), restricting the domain, reflecting in y = x, domain/range swap."),
("FUN17","Functions & algebra","Methods","Composite, sum and product functions","f(g(x)), when a composite exists, its domain; sums and products of functions and their graphs."),
# ---------- Trig functions (Methods) ----------
("TRG01","Trig functions","Methods","Radians, arc length and sector area","Converting degrees and radians, arc length rθ, sector and segment area."),
("TRG02","Trig functions","Methods","The unit circle and exact values","sin, cos and tan on the unit circle, ASTC quadrants, exact values for π/6, π/4, π/3 and multiples."),
("TRG03","Trig functions","Methods","Graphing sin, cos and tan","Amplitude, period, phase and vertical shifts, sketching over a given domain, finding the rule from a graph."),
("TRG04","Trig functions","Methods","Solving trig equations","Finding all solutions in a domain, equations like 2sin(2x) = 1, using the identity tan = sin/cos."),
("TRG05","Trig functions","Methods","Trig identities and symmetry properties","Pythagorean identity, symmetry and complementary relationships, simplifying and proving."),
("TRG06","Trig functions","Methods","Angle sum and difference identities","sin(A ± B), cos(A ± B), tan(A ± B) and using them for exact values and proofs."),
("TRG07","Trig functions","Methods","Modelling with trig functions","Tides, daylight hours, Ferris wheels: building and using a sine/cosine model."),
# ---------- Exponentials & logs (Methods) ----------
("EXP01","Exponentials & logs","Methods","Exponential functions and their graphs","y = a·b^(x−h) + k, asymptotes, intercepts, transformations."),
("EXP02","Exponentials & logs","Methods","Solving exponential equations (same base)","Writing both sides with the same base, quadratic-type exponential equations."),
("EXP03","Exponentials & logs","Methods","Logarithms and the log laws","Logs as indices, converting forms, product/quotient/power laws, change of base."),
("EXP04","Exponentials & logs","Methods","Solving equations with logarithms","Solving exponential equations with logs, solving log equations, checking for invalid solutions."),
("EXP05","Exponentials & logs","Methods","Logarithmic graphs and the inverse of the exponential","Graph of y = log(x) with transformations, asymptote, log and exponential as inverses."),
("EXP06","Exponentials & logs","Methods","Euler's number e and the natural log","Where e comes from (the limit definition), e^x and ln x, solving equations with base e."),
("EXP07","Exponentials & logs","Both","Exponential and log models","Growth/decay A = A₀e^(kt), half-life, decibels, Richter and pH, log scales."),
# ---------- Differential calculus ----------
("CAL01","Differential calculus","Methods","Average vs instantaneous rate of change","Gradient of a secant vs a tangent, rates from graphs and tables, units of a rate."),
("CAL02","Differential calculus","Methods","The derivative from first principles","The limit definition f′(x) = lim (f(x+h) − f(x))/h, worked examples, central difference approximation."),
("CAL03","Differential calculus","Methods","Differentiating polynomials (power rule)","Power rule, negative and fractional powers, Leibniz and f′ notation, derivative as a function."),
("CAL04","Differential calculus","Methods","Tangents and normals","Gradient at a point, equations of tangents and normals, finding where the gradient is a given value."),
("CAL05","Differential calculus","Methods","Stationary points and sketching polynomials","Finding stationary points, nature by the first derivative test, increasing/decreasing, sketching."),
("CAL06","Differential calculus","Methods","Optimisation problems","Setting up the function, domain restrictions, finding and justifying the max/min, endpoint checks."),
("CAL07","Differential calculus","Methods","Motion: displacement, velocity and acceleration","x, v and a as derivatives, at rest, direction, distance vs displacement, motion graphs."),
("CAL08","Differential calculus","Methods","The chain rule","Composite functions, chain rule for powers, exponentials, logs and trig."),
("CAL09","Differential calculus","Methods","The product rule","Product rule with all function types, simplifying and factorising the answer."),
("CAL10","Differential calculus","Methods","The quotient rule","Quotient rule, when to use it vs a product with a negative power, simplifying."),
("CAL11","Differential calculus","Methods","Differentiating exponentials","d/dx e^x, e^(kx), e^f(x), and applications to growth models."),
("CAL12","Differential calculus","Methods","Differentiating logarithms","d/dx ln x, ln(f(x)), using log laws first to simplify."),
("CAL13","Differential calculus","Methods","Differentiating sin, cos and tan","Derivatives of trig functions, with chain/product/quotient rules, rates in trig models."),
("CAL14","Differential calculus","Methods","The second derivative: concavity and points of inflection","f″(x), acceleration, concavity, finding inflection points, second derivative test."),
("CAL15","Differential calculus","Methods","Curve sketching with calculus","Using f′ and f″ together to sketch any function, gradient graphs and sketching f′ from f."),
("CAL16","Differential calculus","Methods","Small changes: the increments formula","δy ≈ (dy/dx)·δx to estimate changes and percentage changes."),
("CAL17","Differential calculus","Methods","Antidifferentiation and finding f(x) from f′(x)","Reverse of the power rule, families of curves, using a boundary condition to find the constant."),
("CAL18","Differential calculus","Methods","Numerical methods: bisection and Newton's method","Finding roots numerically, Newton's method formula, when it fails, pseudocode (VCE)."),
# ---------- Integral calculus ----------
("INT01","Integral calculus","Methods","Antiderivatives of exponentials, trig and f(ax + b)","∫e^(kx), ∫sin, ∫cos, linear-inside functions, linearity of integrals."),
("INT02","Integral calculus","Methods","Integrals that give logs","∫1/x dx = ln|x|, ∫f′(x)/f(x) dx, using log laws in answers."),
("INT03","Integral calculus","Methods","Estimating area with rectangles","Left and right endpoint sums, over/underestimates, the limit of sums idea."),
("INT04","Integral calculus","Methods","Definite integrals and the fundamental theorem","Evaluating definite integrals, properties, the FTC and what it means."),
("INT05","Integral calculus","Methods","Area under a curve and signed area","Areas above and below the x-axis, splitting at the intercepts, signed area."),
("INT06","Integral calculus","Methods","Area between two curves","Finding intersections, top minus bottom, areas with several regions."),
("INT07","Integral calculus","Methods","The trapezium (trapezoidal) rule","Approximating definite integrals with trapeziums, over/underestimates."),
("INT08","Integral calculus","Methods","Applications of integration: total change and motion","Total change from a rate, displacement and distance from velocity, position from acceleration."),
("INT09","Integral calculus","Methods","Average value and integration by recognition","Average value of a function, antidifferentiation by recognition (differentiate first, then integrate)."),
# ---------- Probability & statistics (Methods) ----------
("PRB01","Probability","Methods","Sets, Venn diagrams and probability notation","Sample spaces, events as sets, complement/union/intersection, Venn diagrams and probability tables."),
("PRB02","Probability","Methods","The addition rule and mutually exclusive events","P(A ∪ B) = P(A) + P(B) − P(A ∩ B), mutually exclusive events, Karnaugh maps."),
("PRB03","Probability","Methods","Conditional probability","P(A | B), reduced sample space, reading 'given that' wording, multiplication rule."),
("PRB04","Probability","Methods","Independent events","Testing for independence, P(A ∩ B) = P(A)P(B), independent vs mutually exclusive."),
("PRB05","Probability","Methods","Tree diagrams and the law of total probability","With and without replacement, multi-stage experiments, law of total probability, working backwards."),
("PRB06","Probability","Methods","Discrete random variables and expected value","Probability distributions, valid distributions, E(X), using relative frequencies."),
("PRB07","Probability","Methods","Variance, standard deviation and linear changes","Var(X), SD, E(aX + b) and Var(aX + b), interpreting spread."),
("PRB08","Probability","Methods","The Bernoulli distribution","Two-outcome trials, mean p and variance p(1 − p), suitable contexts."),
("PRB09","Probability","Methods","The binomial distribution","Conditions for a binomial, P(X = x) formula, 'at least/at most/between' wording, using technology."),
("PRB10","Probability","Methods","Binomial mean, variance and 'how many trials' problems","E(X) = np, Var(X) = np(1 − p), finding n or p, at-least-one problems."),
("PRB11","Probability","Methods","Continuous random variables and PDFs","Valid probability density functions, probabilities by integration, CDF."),
("PRB12","Probability","Methods","Mean, variance and median of a continuous random variable","E(X), Var(X), median and percentiles by integration."),
("PRB13","Probability","Methods","The normal distribution (Methods)","N(μ, σ²), standard normal, z-scores, finding probabilities with technology, symmetry tricks."),
("PRB14","Probability","Methods","Inverse normal: quantiles and finding μ or σ","Finding x for a given probability, finding an unknown mean or standard deviation."),
("PRB15","Probability","Methods","Random sampling and bias","Populations vs samples, sources of bias, random sampling procedures, simulation of samples."),
("PRB16","Probability","Methods","The sample proportion and its distribution","p̂ as a random variable, its mean and standard deviation, approximate normality, simulation."),
("PRB17","Probability","Methods","Confidence intervals for proportions","Approximate CI for p, margin of error, how confidence level and sample size change the width, interpreting intervals."),
("PRB18","Probability","Methods","Confidence intervals for a population mean","Sample mean distribution, CI for μ, sample size needed for a given margin (SACE)."),
# ---------- Calculator & technology skills ----------
("TEC01","Calculator & tech","Both","Scientific calculator: stats and regression mode","Entering data, mean/SD/quartiles, r and the regression line on an approved scientific calculator (QCE General, NSW)."),
("TEC02","Calculator & tech","Methods","Graphics calculator: graphs, solving and calculus","fx-CG50 / TI-84: graphing, intersections, solving, derivatives and definite integrals (QCE, SACE, TASC)."),
("TEC03","Calculator & tech","Both","Graphics calculator: binomial and normal","Binomial pdf/cdf, normal cdf and inverse normal on a graphics calculator."),
("TEC04","Calculator & tech","Methods","CAS calculator: functions, solving and calculus","TI-Nspire CAS / ClassPad: define, solve, graph, differentiate and integrate (VCE, WACE, ACT)."),
("TEC05","Calculator & tech","Methods","CAS calculator: binomial, normal and confidence intervals","Distributions and confidence intervals on CAS, setting out working when the calculator does the maths."),
("TEC06","Calculator & tech","General","Calculator statistics and regression for General","Summary stats, box plots, regression, residuals and time series on CAS/graphics calculators."),
("TEC07","Calculator & tech","General","Finance solver (TVM)","Using the finance/TVM solver for loans, annuities and investments; sign conventions (+/−)."),
("TEC08","Calculator & tech","General","Spreadsheets for maths","Formulas and fill-down for wages, budgets, loan schedules, recurrence relations and moving averages."),
]

# Playlists: (playlist_id, state, course, unit label, playlist title, source file, [(syllabus topic, [video ids]), ...])
P = []
def pl(pid, state, course, unit, title, src, sections):
    P.append((pid, state, course, unit, title, src, sections))

QG = "QLD_QCE_General_Mathematics_2025_syllabus.pdf"
QM = "QLD_QCE_Mathematical_Methods_2025_syllabus.pdf"
pl("QLD-G1","QLD","QCE General Mathematics","Unit 1","QCE General Maths Unit 1 — Money, measurement, algebra & linear equations",QG,[
 ("T1 Consumer arithmetic",["FIN01","FIN02","FIN03","FIN04","FIN06","FIN07","FIN08","FIN09","FIN18","TEC08"]),
 ("T2 Shape and measurement",["MEA02","MEA03","MEA04","MEA05"]),
 ("T3 Similarity and scale",["MEA06","MEA07"]),
 ("T4 Algebra",["ALG01"]),
 ("T5 Linear equations and their graphs",["ALG02","ALG03","ALG04"])])
pl("QLD-G2","QLD","QCE General Mathematics","Unit 2","QCE General Maths Unit 2 — Linear equations, trigonometry, matrices & univariate data",QG,[
 ("T1 Applications of linear equations and their graphs",["ALG06","ALG07","ALG08"]),
 ("T2 Applications of trigonometry",["TRI01","TRI03","TRI04","TRI06","TRI02"]),
 ("T3 Matrices",["MAT01","MAT02","MAT03"]),
 ("T4 Univariate data analysis 1",["STA01","STA03","STA04","TEC01"]),
 ("T5 Univariate data analysis 2",["STA05","STA06"])])
pl("QLD-G3","QLD","QCE General Mathematics","Unit 3","QCE General Maths Unit 3 — Bivariate data, time series, sequences & Earth geometry",QG,[
 ("T1 Bivariate data analysis 1",["STA08","STA09","STA10"]),
 ("T2 Bivariate data analysis 2",["STA11","STA12","STA13"]),
 ("T3 Time series analysis",["STA15","STA16","STA17"]),
 ("T4 Growth and decay in sequences",["SEQ01","FIN08","SEQ03","FIN10"]),
 ("T5 Earth geometry and time zones",["EAR01","EAR02"])])
pl("QLD-G4","QLD","QCE General Mathematics","Unit 4","QCE General Maths Unit 4 — Investing & networking",QG,[
 ("T1 Loans, investments and annuities 1",["FIN11","FIN09","FIN14","FIN12"]),
 ("T2 Loans, investments and annuities 2",["FIN13","FIN15"]),
 ("T3 Graphs and networks",["NET01","NET02","NET03","NET04","NET06","NET05"]),
 ("T4 Networks and decision mathematics 1",["NET07","NET08"]),
 ("T5 Networks and decision mathematics 2",["NET10","NET11"])])
pl("QLD-M1","QLD","QCE Mathematical Methods","Unit 1","QCE Maths Methods Unit 1 — Surds, algebra, functions & probability",QM,[
 ("T1 Surds and quadratic functions",["FUN02","FUN03","FUN05","FUN04"]),
 ("T2 Binomial expansion and cubic functions",["FUN11","FUN08","FUN10"]),
 ("T3 Functions and relations",["FUN06","FUN07","FUN14","FUN13"]),
 ("T4 Trigonometric functions",["TRG01","TRG02","TRG03","TRG05","TRG04","TRG07"]),
 ("T5 Probability",["PRB01","PRB02","PRB03","PRB04","PRB05"]),
 ("Calculator skills",["TEC02"])])
pl("QLD-M2","QLD","QCE Mathematical Methods","Unit 2","QCE Maths Methods Unit 2 — Calculus & further functions",QM,[
 ("T1 Exponential functions",["FUN01","EXP01","EXP02"]),
 ("T2 Logarithms and logarithmic functions",["EXP03","EXP04","EXP05","EXP07"]),
 ("T3 Introduction to differential calculus",["CAL01","CAL02","CAL03"]),
 ("T4 Applications of differential calculus",["CAL04","CAL07","CAL05"]),
 ("T5 Further differentiation",["CAL08","CAL09","CAL10"])])
pl("QLD-M3","QLD","QCE Mathematical Methods","Unit 3","QCE Maths Methods Unit 3 — Further calculus & intro to statistics",QM,[
 ("T1 Differentiation of exponential and logarithmic functions",["EXP06","CAL11","CAL12"]),
 ("T2 Differentiation of trig functions and differentiation rules",["CAL13","CAL08","CAL09","CAL10"]),
 ("T3 Further applications of differentiation",["CAL14","CAL15","CAL06"]),
 ("T4 Introduction to integration",["CAL17","INT01","INT08"]),
 ("T5 Discrete random variables",["PRB06","PRB07","PRB08","PRB09","PRB10","TEC03"])])
pl("QLD-M4","QLD","QCE Mathematical Methods","Unit 4","QCE Maths Methods Unit 4 — Further calculus, trigonometry & statistics",QM,[
 ("T1 Further integration",["INT03","INT04","INT05","INT06","INT07","INT08"]),
 ("T2 Trigonometry (sine and cosine rules)",["TRI04","TRI05","TRI06","TRI03","TRI02"]),
 ("T3 Continuous random variables and the normal distribution",["PRB11","PRB12","PRB13","PRB14"]),
 ("T4 Sampling and proportions",["PRB15","PRB16"]),
 ("T5 Interval estimates for proportions",["PRB17","TEC03"])])

V = "VIC_VCE_Mathematics_Study_Design_2023-2027.docx"
pl("VIC-G1","VIC","VCE General Mathematics","Unit 1","VCE General Maths Unit 1",V,[
 ("AoS1 Data analysis",["STA01","STA03","STA04","STA05","STA06"]),
 ("AoS2 Arithmetic and geometric sequences, first-order recurrence and financial mathematics",["SEQ01","SEQ03","SEQ05","FIN11","FIN08","FIN09","FIN10","ALG13","FIN04"]),
 ("AoS3 Linear functions, graphs, equations and models",["ALG03","ALG04","ALG06","ALG07","ALG08"]),
 ("AoS4 Matrices",["MAT01","MAT02","MAT04","MAT05","MAT06"]),
 ("Calculator skills",["TEC06","TEC07"])])
pl("VIC-G2","VIC","VCE General Mathematics","Unit 2","VCE General Maths Unit 2",V,[
 ("AoS1 Investigating relationships between two numerical variables",["STA09","STA11","STA13"]),
 ("AoS2 Graphs and networks",["NET01","NET02","NET03","NET04","NET06","NET07"]),
 ("AoS3 Variation",["ALG10","STA14","ALG11","EXP07"]),
 ("AoS4 Space, measurement and applications of trigonometry",["MEA01","MEA06","MEA03","MEA04","MEA05","MEA02","TRI01","TRI03","TRI04","TRI05","TRI06","TRI02"])])
pl("VIC-G34","VIC","VCE General Mathematics","Units 3 & 4","VCE General Maths Units 3 & 4",V,[
 ("U3 AoS1 Data analysis",["STA01","STA04","STA05","STA07","STA08","STA09","STA10","STA11","STA12","STA13","STA14","STA15","STA16","STA17","TEC06"]),
 ("U3 AoS2 Recursion and financial modelling",["SEQ05","FIN11","FIN08","FIN10","FIN09","FIN12","FIN16","FIN13","FIN14","FIN15","TEC07"]),
 ("U4 AoS1 Matrices",["MAT01","MAT02","MAT04","MAT05","MAT06","MAT07"]),
 ("U4 AoS2 Networks and decision mathematics",["NET01","NET02","NET03","NET04","NET05","NET06","NET07","NET10","NET11","NET08","NET09"])])
pl("VIC-M1","VIC","VCE Mathematical Methods","Unit 1","VCE Maths Methods Unit 1",V,[
 ("AoS1 Functions, relations and graphs",["FUN06","FUN13","FUN08","FUN15","FUN16"]),
 ("AoS2 Algebra, number and structure",["FUN01","FUN03","FUN04","FUN05","FUN09","FUN10","ALG06","CAL18"]),
 ("AoS3 Calculus",["CAL01"]),
 ("AoS4 Data analysis, probability and statistics",["PRB01","FUN12"]),
 ("Calculator skills",["TEC04"])])
pl("VIC-M2","VIC","VCE Mathematical Methods","Unit 2","VCE Maths Methods Unit 2",V,[
 ("AoS1 Functions, relations and graphs (circular, exponential, log)",["TRG01","TRG02","TRG05","TRG03","TRG07","EXP01","EXP03","EXP05","EXP07"]),
 ("AoS2 Algebra, number and structure",["TRG04","EXP02","EXP04","CAL18"]),
 ("AoS3 Calculus",["CAL02","CAL03","CAL04","CAL05","CAL06","CAL17"]),
 ("AoS4 Data analysis, probability and statistics",["PRB02","PRB03","PRB05","PRB04"])])
pl("VIC-M34","VIC","VCE Mathematical Methods","Units 3 & 4","VCE Maths Methods Units 3 & 4",V,[
 ("AoS1 Functions, relations and graphs",["FUN15","FUN13","EXP06","FUN17","FUN16"]),
 ("AoS2 Algebra, number and structure",["TRG04","EXP04","CAL18"]),
 ("AoS3 Calculus",["CAL08","CAL09","CAL10","CAL11","CAL12","CAL13","CAL14","CAL15","CAL06","INT01","INT02","INT09","INT04","INT05","INT06","INT07","INT08"]),
 ("AoS4 Data analysis, probability and statistics",["PRB06","PRB07","PRB09","PRB10","PRB11","PRB12","PRB13","PRB14","PRB15","PRB16","PRB17"]),
 ("Calculator skills",["TEC04","TEC05"])])

NS = "NSW_Mathematics_Standard_11-12_Syllabus_2024_content.txt"
NA = "NSW_Mathematics_Advanced_11-12_Syllabus_2024.pdf"
pl("NSW-S11","NSW","NSW Mathematics Standard (2024)","Year 11","NSW Maths Standard Year 11",NS,[
 ("Formulas and equations",["ALG01","ALG02","ALG14"]),
 ("Linear relationships",["ALG03","ALG04"]),
 ("Earning money",["FIN01","FIN02","TEC08"]),
 ("Managing money",["FIN04","FIN05","FIN03","FIN18"]),
 ("Applications of measurement",["MEA01","MEA02","MEA03","MEA04","MEA05"]),
 ("Time and location",["EAR01","EAR02"]),
 ("Networks, paths and trees",["NET01","NET06","NET07"]),
 ("Data analysis",["STA01","STA02","STA03","STA04","STA05","STA06","TEC01"])])
pl("NSW-S12","NSW","NSW Mathematics Standard (2024)","Year 12 (Standard 2)","NSW Maths Standard 2 Year 12",NS,[
 ("Algebraic relationships",["ALG06","ALG07","ALG11","ALG12"]),
 ("Investment and loans",["FIN08","FIN09","FIN10","FIN12"]),
 ("Annuities",["FIN13","FIN14","FIN17"]),
 ("Trigonometry",["TRI01","TRI02","TRI03","TRI04","TRI06"]),
 ("Ratios and rates",["ALG13","MEA07","MEA08"]),
 ("Network flow",["NET10"]),
 ("Critical path analysis",["NET08","NET09"]),
 ("Bivariate data analysis",["STA09","STA10","STA11","STA13"]),
 ("Relative frequency and probability",["STA18"]),
 ("The normal distribution",["STA07"])])
pl("NSW-A11","NSW","NSW Mathematics Advanced (2024)","Year 11","NSW Maths Advanced Year 11",NA,[
 ("Working with functions",["FUN01","FUN02","FUN03","FUN04","FUN06","ALG05","FUN05","FUN08","FUN13","ALG10","FUN14","FUN07"]),
 ("Trigonometry and measure of angles",["TRI01","TRI04","TRI05","TRI06","TRI03","TRG02","TRG01"]),
 ("Trigonometric identities and equations",["TRG05","TRG04"]),
 ("Introduction to differentiation",["CAL01","CAL02","CAL03","CAL08","CAL09","CAL10","CAL04","CAL07"]),
 ("Exponential and logarithmic functions",["EXP01","EXP03","EXP04","EXP05","EXP06","EXP07"]),
 ("Graph transformations",["FUN15"]),
 ("Probability and data",["PRB01","PRB02","PRB03","PRB04","PRB05"]),
 ("Calculator skills",["TEC01"])])
pl("NSW-A12","NSW","NSW Mathematics Advanced (2024)","Year 12","NSW Maths Advanced Year 12",NA,[
 ("Further graph transformations and modelling",["FUN15","TRG03","TRG07"]),
 ("Sequences and series",["SEQ01","SEQ02","SEQ03","SEQ04"]),
 ("Differential calculus",["CAL11","CAL12","CAL13","CAL08"]),
 ("Integral calculus",["CAL17","INT01","INT02","INT03","INT04","INT05","INT06","INT07"]),
 ("Applications of calculus",["CAL05","CAL14","CAL15","CAL06","CAL07","INT08"]),
 ("Random variables",["PRB06","PRB07","PRB11","PRB12","PRB13","PRB14"]),
 ("Financial mathematics",["FIN12","FIN13","FIN14"])])

def wa_act_apps(prefix, state, course, y11, y12, normal_in_u2):
    u2stats = ["STA01","STA03","STA04"] + (["STA07"] if normal_in_u2 else []) + ["STA05","STA06","TEC06"]
    pl(f"{prefix}-G1",state,course,"Unit 1",f"{course} Unit 1",y11,[
     ("1.1 Consumer arithmetic",["FIN01","FIN02","FIN03","FIN04","FIN06","FIN07","TEC08"]),
     ("1.2 Algebra and matrices",["ALG01","MAT01","MAT02","MAT03"]),
     ("1.3 Shape and measurement",["MEA02","MEA03","MEA05","MEA04","MEA06","MEA07"])])
    pl(f"{prefix}-G2",state,course,"Unit 2",f"{course} Unit 2",y11,[
     ("2.1 Univariate data analysis and the statistical investigation process",u2stats),
     ("2.2 Applications of trigonometry",["TRI01","TRI03","TRI04","TRI06","TRI02"]),
     ("2.3 Linear equations and their graphs",["ALG02","ALG03","ALG04","ALG06","ALG07","ALG08"])])
    pl(f"{prefix}-G3",state,course,"Unit 3",f"{course} Unit 3",y12,[
     ("3.1 Bivariate data analysis",["STA08","STA09","STA10","STA11","STA12","STA13"]),
     ("3.2 Growth and decay in sequences",["SEQ01","FIN08","SEQ03","FIN10","SEQ05"]),
     ("3.3 Graphs and networks",["NET01","NET02","NET03","NET04","NET06","NET05"])])
    pl(f"{prefix}-G4",state,course,"Unit 4",f"{course} Unit 4",y12,[
     ("4.1 Time series analysis",["STA15","STA16","STA17"]),
     ("4.2 Loans, investments and annuities",["FIN11","FIN09","FIN12","FIN13","FIN14","FIN15","TEC07"]),
     ("4.3 Networks and decision mathematics",["NET07","NET08","NET10","NET11"])])

def wa_act_methods(prefix, state, course, y11, y12):
    pl(f"{prefix}-M1",state,course,"Unit 1",f"{course} Unit 1",y11,[
     ("1.1 Counting and probability",["FUN11","PRB01","PRB02","PRB03","PRB04","PRB05"]),
     ("1.2 Functions and graphs",["ALG05","FUN03","FUN04","FUN05","ALG10","FUN13","FUN08","FUN10","FUN14","FUN06","FUN15"]),
     ("1.3 Trigonometric functions",["TRI01","TRI04","TRI05","TRI06","TRG01","TRG02","TRG03","TRG06","TRG07","TRG04"]),
     ("Calculator skills",["TEC04"])])
    pl(f"{prefix}-M2",state,course,"Unit 2",f"{course} Unit 2",y11,[
     ("2.1 Exponential functions",["FUN01","EXP01","EXP02","EXP07"]),
     ("2.2 Arithmetic and geometric sequences and series",["SEQ01","SEQ02","SEQ03","SEQ04"]),
     ("2.3 Introduction to differential calculus",["CAL01","CAL02","CAL03","CAL04","CAL07","CAL05","CAL06","CAL17"])])
    pl(f"{prefix}-M3",state,course,"Unit 3",f"{course} Unit 3",y12,[
     ("3.1 Further differentiation and applications",["EXP06","CAL11","CAL13","CAL09","CAL10","CAL08","CAL16","CAL14","CAL15","CAL06"]),
     ("3.2 Integrals",["CAL17","INT01","INT03","INT04","INT05","INT06","INT08"]),
     ("3.3 Discrete random variables",["PRB06","PRB07","PRB08","PRB09","PRB10","TEC05"])])
    pl(f"{prefix}-M4",state,course,"Unit 4",f"{course} Unit 4",y12,[
     ("4.1 The logarithmic function",["EXP03","EXP04","EXP05","EXP07","CAL12","INT02"]),
     ("4.2 Continuous random variables and the normal distribution",["PRB11","PRB12","PRB13","PRB14"]),
     ("4.3 Interval estimates for proportions",["PRB15","PRB16","PRB17","TEC05"])])

wa_act_apps("WA","WA","WACE Mathematics Applications ATAR","WA_Mathematics_Applications_ATAR_Year11_2026.pdf","WA_Mathematics_Applications_ATAR_Year12_2027.pdf",True)
wa_act_methods("WA","WA","WACE Mathematics Methods ATAR","WA_Mathematics_Methods_ATAR_Year11_2026.pdf","WA_Mathematics_Methods_ATAR_Year12_2027.pdf")

SG1="SA_SACE_Stage1_General_Mathematics.docx"; SG2="SA_SACE_Stage2_General_Mathematics.docx"
SM1="SA_SACE_Stage1_Mathematics_(Methods_pathway).docx"; SM2="SA_SACE_Stage2_Mathematical_Methods.docx"
pl("SA-G1","SA & NT","SACE General Mathematics","Stage 1","SACE General Maths Stage 1 (SA & NT)",SG1,[
 ("T1 Investing and borrowing",["FIN04","FIN08","FIN09","FIN07","FIN05"]),
 ("T2 Measurement",["MEA01","MEA03","MEA04","MEA05","ALG13","MEA07"]),
 ("T3 Statistical investigation",["STA01","STA02","STA03","STA04","STA05","STA06"]),
 ("T4 Applications of trigonometry",["MEA06","MEA02","TRI01","TRI03","TRI04","TRI06","TRI02"]),
 ("T5 Linear and exponential functions and their graphs",["ALG03","ALG04","ALG06","ALG11"]),
 ("T6 Matrices and networks",["MAT01","MAT02","MAT03","NET01","NET05","NET06","NET07"]),
 ("Calculator and spreadsheet skills",["TEC06","TEC07","TEC08"])])
pl("SA-G2","SA & NT","SACE General Mathematics","Stage 2","SACE General Maths Stage 2 (SA & NT)",SG2,[
 ("T1 Modelling with linear relationships",["ALG06","ALG07","ALG09"]),
 ("T2 Modelling with matrices",["MAT02","NET02","MAT05","MAT06"]),
 ("T3 Statistical models",["STA09","STA10","STA11","STA12","STA13","STA07","TEC03"]),
 ("T4 Financial models",["FIN09","FIN13","FIN12","FIN14","TEC07"]),
 ("T5 Discrete models",["NET08","NET09","NET11"]),
 ("Calculator skills",["TEC06"])])
pl("SA-M1","SA & NT","SACE Mathematics (Methods pathway)","Stage 1","SACE Stage 1 Mathematics — Methods topics 1–6 (SA & NT)",SM1,[
 ("T1 Functions and graphs",["ALG05","ALG10","FUN13","FUN14","FUN06","FUN15"]),
 ("T2 Polynomials",["FUN03","FUN04","FUN05","FUN08","FUN09","FUN10"]),
 ("T3 Trigonometry",["TRI04","TRI05","TRI06","TRG01","TRG02","TRG03","TRG04"]),
 ("T4 Counting and statistics",["FUN12","FUN11","STA01","STA04","STA07"]),
 ("T5 Growth and decay",["FUN01","EXP01","EXP02","EXP03","EXP04","EXP05"]),
 ("T6 Introduction to differential calculus",["CAL01","CAL02","CAL03","CAL04","CAL05","CAL06","CAL07"]),
 ("Calculator skills",["TEC02"])])
pl("SA-M2","SA & NT","SACE Mathematical Methods","Stage 2","SACE Maths Methods Stage 2 (SA & NT)",SM2,[
 ("T1 Further differentiation and applications",["CAL03","CAL08","CAL09","CAL10","CAL11","CAL13","CAL14","CAL15","CAL06","CAL07"]),
 ("T2 Discrete random variables",["PRB06","PRB07","PRB08","PRB09","PRB10"]),
 ("T3 Integral calculus",["CAL17","INT01","INT03","INT04","INT05","INT06","INT08"]),
 ("T4 Logarithmic functions",["EXP04","EXP05","CAL12","INT02","EXP07"]),
 ("T5 Continuous random variables",["PRB11","PRB12","PRB13","PRB14","PRB15"]),
 ("T6 Sampling and confidence intervals",["PRB18","PRB16","PRB17"]),
 ("Calculator skills",["TEC02","TEC03"])])

pl("TAS-G3","TAS","TASC General Mathematics","Level 3 (MTG315123)","TASC General Maths Level 3",
 "TAS_TASC_General_Mathematics_Level3_MTG315123.pdf",[
 ("Module 1 Modelling, problem solving and the statistical investigation process",["STA01"]),
 ("Module 2 T1 Statistical analysis (bivariate and time series)",["STA08","STA09","STA10","STA11","STA12","STA13","STA15","STA16","STA17","TEC06"]),
 ("Module 2 T2 Growth and decay in sequences",["SEQ01","SEQ02","SEQ03","SEQ04","SEQ05"]),
 ("Module 3 T1 Investment, loans and annuities",["FIN09","FIN11","FIN10","FIN12","FIN13","FIN14","FIN15","TEC07"]),
 ("Module 3 Elective 2a Trigonometry and Earth geometry",["TRI01","TRI03","TRI04","TRI06","TRI02","EAR01","EAR02"]),
 ("Module 3 Elective 2b Networks and decision mathematics",["NET01","NET06","NET07","NET08","NET10"])])
pl("TAS-M3","TAS","TASC Mathematics Methods – Foundation","Level 3 (MTM315117)","TASC Maths Methods Foundation Level 3",
 "TAS_TASC_Mathematics_Methods_Foundation_Level3_MTM315117.pdf",[
 ("Unit 1 T1 Functions and graphs",["ALG05","FUN03","FUN04","FUN05","FUN13","FUN08","FUN10","FUN14","FUN06","FUN15"]),
 ("Unit 1 T2 Trigonometric functions",["TRI04","TRI05","TRI06","TRG01","TRG02","TRG03","TRG04","TRG07"]),
 ("Unit 1 T3 Counting and probability",["FUN11","PRB01","PRB02","PRB03","PRB04"]),
 ("Unit 2 T1 Exponential functions",["FUN01","EXP01","EXP02"]),
 ("Unit 2 T3 Introduction to differential calculus",["CAL01","CAL02","CAL03","CAL04","CAL05","CAL07","CAL06"]),
 ("Unit 4 T1 The logarithmic function",["EXP03","EXP04","EXP05"]),
 ("Calculator skills",["TEC02"])])
pl("TAS-M4","TAS","TASC Mathematics Methods","Level 4 (MTM415117)","TASC Maths Methods Level 4",
 "TAS_TASC_Mathematics_Methods_Level4_MTM415117.pdf",[
 ("Unit 3 T1 Further differentiation and applications",["EXP06","CAL11","CAL13","CAL08","CAL09","CAL10","CAL16","CAL14","CAL15","CAL06"]),
 ("Unit 3 T2 Integrals",["CAL17","INT01","INT03","INT04","INT05","INT06","INT08"]),
 ("Unit 3 T3 Discrete random variables",["PRB06","PRB07","PRB08","PRB09","PRB10"]),
 ("Unit 4 T1 The logarithmic function",["EXP03","EXP05","CAL12","INT02","EXP07"]),
 ("Unit 4 T2 Continuous random variables and the normal distribution",["PRB11","PRB12","PRB13","PRB14"]),
 ("Unit 4 T3 Interval estimates for proportions",["PRB15","PRB16","PRB17"]),
 ("Calculator skills",["TEC02","TEC03"])])

wa_act_apps("ACT","ACT","ACT BSSS Mathematical Applications","ACT_BSSS_Mathematical_Applications_T.docx","ACT_BSSS_Mathematical_Applications_T.docx",False)
wa_act_methods("ACT","ACT","ACT BSSS Mathematical Methods","ACT_BSSS_Mathematical_Methods_T.pdf","ACT_BSSS_Mathematical_Methods_T.pdf")

SOURCES = [
 ("QLD","QCE General Mathematics 2025 syllabus (v1.3)","QLD_QCE_General_Mathematics_2025_syllabus.pdf","https://www.qcaa.qld.edu.au/senior/senior-subjects/syllabuses/mathematics/general-mathematics","For students completing in 2026 or beyond"),
 ("QLD","QCE Mathematical Methods 2025 syllabus","QLD_QCE_Mathematical_Methods_2025_syllabus.pdf","https://www.qcaa.qld.edu.au/senior/senior-subjects/syllabuses/mathematics/mathematics-methods","For students completing in 2026 or beyond"),
 ("VIC","VCE Mathematics Study Design 2023–2027 (v1.1)","VIC_VCE_Mathematics_Study_Design_2023-2027.docx","https://www.vcaa.vic.edu.au/curriculum/vce-curriculum/vce-study-designs/mathematical-methods/vce-mathematical-methods","General and Methods Units 1–4 are both in this one file"),
 ("NSW","Mathematics Advanced 11–12 Syllabus (2024)","NSW_Mathematics_Advanced_11-12_Syllabus_2024.pdf","https://curriculum.nsw.edu.au/learning-areas/mathematics/mathematics-advanced-11-12-2024/content","Year 11 from 2026, Year 12 from Term 4 2026, first HSC 2027"),
 ("NSW","Mathematics Standard 11–12 Syllabus (2024)","NSW_Mathematics_Standard_11-12_Syllabus_2024_content.txt","https://curriculum.nsw.edu.au/learning-areas/mathematics/mathematics-standard-11-12-2024/content","Site's PDF export didn't save, so the content pages were copied to a text file. Year 12 mapped to Standard 2"),
 ("WA","Mathematics Applications ATAR Year 11 (for teaching from 2026)","WA_Mathematics_Applications_ATAR_Year11_2026.pdf","https://senior-secondary.scsa.wa.edu.au/syllabus-and-support-materials/mathematics/mathematics-applications",""),
 ("WA","Mathematics Applications ATAR Year 12 (for teaching from 2027)","WA_Mathematics_Applications_ATAR_Year12_2027.pdf","https://senior-secondary.scsa.wa.edu.au/syllabus-and-support-materials/mathematics/mathematics-applications","New Year 12 version starts 2027"),
 ("WA","Mathematics Methods ATAR Year 11 (for teaching from 2026)","WA_Mathematics_Methods_ATAR_Year11_2026.pdf","https://senior-secondary.scsa.wa.edu.au/syllabus-and-support-materials/mathematics/mathematics-methods",""),
 ("WA","Mathematics Methods ATAR Year 12 (for teaching from 2027)","WA_Mathematics_Methods_ATAR_Year12_2027.pdf","https://senior-secondary.scsa.wa.edu.au/syllabus-and-support-materials/mathematics/mathematics-methods","New Year 12 version starts 2027. SCSA is also reviewing both courses (draft syllabuses out Aug 2026)"),
 ("SA & NT","SACE Stage 1 General Mathematics subject outline","SA_SACE_Stage1_General_Mathematics.docx","https://www.sace.sa.edu.au/web/general-mathematics","NT students also do SACE"),
 ("SA & NT","SACE Stage 2 General Mathematics subject outline","SA_SACE_Stage2_General_Mathematics.docx","https://www.sace.sa.edu.au/web/general-mathematics",""),
 ("SA & NT","SACE Stage 1 Mathematics subject outline (Methods pathway = Topics 1–6)","SA_SACE_Stage1_Mathematics_(Methods_pathway).docx","https://www.sace.sa.edu.au/web/mathematics","Topics 7–12 lead to Specialist, so they're left out"),
 ("SA & NT","SACE Stage 2 Mathematical Methods subject outline","SA_SACE_Stage2_Mathematical_Methods.docx","https://www.sace.sa.edu.au/web/mathematical-methods",""),
 ("TAS","TASC General Mathematics Level 3 (MTG315123)","TAS_TASC_General_Mathematics_Level3_MTG315123.pdf","https://www.tasc.tas.gov.au/students/courses/mathematics/","Module 3 has two electives; both are in the playlist"),
 ("TAS","TASC Mathematics Methods – Foundation Level 3 (MTM315117)","TAS_TASC_Mathematics_Methods_Foundation_Level3_MTM315117.pdf","https://www.tasc.tas.gov.au/students/courses/mathematics/",""),
 ("TAS","TASC Mathematics Methods Level 4 (MTM415117)","TAS_TASC_Mathematics_Methods_Level4_MTM415117.pdf","https://www.tasc.tas.gov.au/students/courses/mathematics/","Assumes the Level 3 / Units 1–2 content"),
 ("ACT","BSSS Mathematical Applications T","ACT_BSSS_Mathematical_Applications_T.docx","https://www.bsss.act.edu.au/act_senior_secondary_system/curriculum/bsss_courses/mathematics/mathematical_applications_t",""),
 ("ACT","BSSS Mathematical Methods T","ACT_BSSS_Mathematical_Methods_T.pdf","https://www.bsss.act.edu.au/act_senior_secondary_system/curriculum/bsss_courses/mathematics/mathematical_methods_t",""),
]
