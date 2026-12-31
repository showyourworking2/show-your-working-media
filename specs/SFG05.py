"""Sums and products of roots, and multiplicity (SFG05)."""
from lib import graph, TICK, CROSS, hl, strike, frac, num

ID = "SFG05"
TITLE = "Roots and coefficients"
FOOTER = "Functions & graphs"
def L(n, t, c="wl"): return '<div class="%s">' % c + num(n) + '<span class="pen">' + t + '</span></div>'
def P(t, c="pen huge"): return '<div class="%s">%s</div>' % (c, t)
def mono(t, c="mono"): return '<div class="%s">%s</div>' % (c, t)
def res(t, c="res"): return '<div class="%s">' % c + TICK + '<span class="sm">' + t + '</span></div>'
def bad(t): return '<div class="mrow"><div class="wrong">' + CROSS + '<span class="pen">' + strike(t) + '</span></div></div>'
def good(t): return '<div class="mrow"><div class="right">' + TICK + '<span class="pen">' + t + '</span></div></div>'
def srow(a, b, c=""): return '<div class="srow"><span class="eq %s">%s</span><span class="sm">%s</span></div>' % (c, a, b)
def exam(t): return '<div class="qbox"><span class="tag small">Exam-style</span><span class="qtext">%s</span></div>' % t
def card(eq, g, cap, c=""): return '<div class="card"><div class="eq %s">%s</div>%s<div class="pen sm2">%s</div></div>' % (c, eq, g, cap)
SIGN = "And if you want more practice questions like these, the Show Your Working study guide for your course is linked below. See you in the next one."


XY = ("x", "y")
def par(fx, fy, a, b, n=120):
    """Points of a parametric curve."""
    return [(fx(a + (b - a) * i / n), fy(a + (b - a) * i / n)) for i in range(n + 1)]

SCENES = []
SCENES.append(dict(padtop=110, label="The hook", layout="center", beats=[
  "The roots of x squared minus six x plus four equals zero are alpha and beta. Find alpha squared plus beta squared.",
  "You could use the quadratic formula, get two ugly surds, square them both and add them up.",
  "Or you could never find the roots at all, and get the answer in one line. It's twenty eight. Here's how."], els=[
  (0, "up", mono("Functions · polynomials"), None, ""),
  (0, "pen", P("x² − 6x + 4 = 0"), "x squared minus", ""),
  (0, "up", '<div class="mid">Roots α, β. Find α² + β².</div>', "Find alpha", ""),
  (1, "pen", '<div class="pen big2 gap">' + strike("x = 3 ± √5") + '</div>', "two ugly surds", ""),
  (2, "stamp", '<div class="tag gap">28, without solving</div>', "It's twenty eight", ""),]))
SCENES.append(dict(padtop=60, label="Roots and coefficients", beats=[
  "If the roots are alpha and beta, the quadratic is a times x minus alpha, times x minus beta.",
  "Expand the brackets. x squared, minus alpha plus beta, times x, plus alpha beta.",
  "Compare that with a x squared plus b x plus c. The sum of the roots is negative b over a. The product is c over a.",
  "Cubics work the same way. The sum of the roots is negative b over a. The products in pairs add to c over a. And the product of all three is negative d over a.",
  "Notice the signs. Negative, positive, negative. They alternate, and that keeps going for quartics."], els=[
  (0, "pen", L(1, "a(x − α)(x − β)", "wl s"), "a times x", ""),
  (1, "pen", L(2, "= a[x² − (α + β)x + αβ]", "wl s"), "x squared, minus", ""),
  (2, "up", '<div class="sm">ax² + bx + c: &nbsp;' + hl("α + β = −b/a") + ' &nbsp;' + hl("αβ = c/a") + '</div>', "The sum of the roots", ""),
  (3, "up", '<div class="sm gap">ax³ + bx² + cx + d:</div>', "Cubics work", ""),
  (3, "pen", L(3, "α + β + γ = −b/a", "wl s"), "The sum of the roots", ""),
  (3, "pen", L(4, "αβ + βγ + γα = c/a", "wl s"), "The products in pairs", ""),
  (3, "pen", L(5, "αβγ = −d/a", "wl s"), "the product of all", ""),
  (4, "up", '<div class="sm">Signs alternate: −, +, −, +</div>', "Negative, positive", ""),]))
SCENES.append(dict(padtop=80, label="Example 1 · rewriting", beats=[
  "Example one. Two x squared minus eight x plus three equals zero has roots alpha and beta. Find one over alpha, plus one over beta.",
  "Write down the sum and the product first. The sum is negative b over a. b is negative eight, so that's eight over two, which is four. The product is three over two.",
  "Now rewrite the question using only those two. Put the fractions over a common denominator. It's alpha plus beta, over alpha beta.",
  "So that's four divided by three halves, which is eight thirds.",
  "That's the whole game. Whatever they ask for, rewrite it in terms of the sum and the product."], els=[
  (0, "pen", P("2x² − 8x + 3 = 0", "pen big2"), "Two x squared", ""),
  (1, "pen", L(1, "α + β = 4, &nbsp;αβ = " + frac("3", "2")), "so that's eight", ""),
  (2, "pen", L(2, frac("1", "α") + " + " + frac("1", "β") + " = " + frac("α + β", "αβ")), "It's alpha plus", ""),
  (3, "up", res("= 4 ÷ (3/2) = <b>8/3</b>"), "eight thirds", ""),
  (4, "up", '<div class="sm gap">' + hl("Rewrite it using the sum and the product.") + '</div>', "rewrite it in terms", ""),]))
SCENES.append(dict(padtop=60, label="Example 2 · a cubic", beats=[
  "Example two. x cubed, minus ten x squared, plus thirty one x, minus thirty, equals zero. One root is the sum of the other two. Solve it.",
  "Call the roots alpha, beta and gamma, with alpha equal to beta plus gamma.",
  "The sum of all three is ten. But beta plus gamma is alpha, so two alpha is ten, and alpha is five.",
  "The product of all three is thirty. Alpha is five, so beta times gamma is thirty over five, which is six. And beta plus gamma is five.",
  "Two numbers that add to five and multiply to six. Two and three.",
  "So the roots are two, three and five. Quick check with the pairs. Six, plus fifteen, plus ten is thirty one. It works."], els=[
  (0, "pen", '<div class="pen">x³ − 10x² + 31x − 30 = 0</div>', "x cubed", ""),
  (1, "pen", L(1, "α = β + γ"), "alpha equal to", ""),
  (2, "pen", L(2, "α + β + γ = 10 ⇒ 2α = 10 ⇒ " + hl("α = 5"), "wl s"), "The sum of all", ""),
  (3, "pen", L(3, "αβγ = 30 ⇒ βγ = 6, &nbsp;β + γ = 5", "wl s"), "The product of all", ""),
  (4, "up", res("roots: <b>2, 3, 5</b>"), "Two and three", ""),
  (5, "up", '<div class="sm gap">Check: 2×3 + 3×5 + 5×2 = 31 ✓</div>'.replace(" ✓", ""), "Six, plus fifteen", ""),]))
SCENES.append(dict(padtop=40, label="Multiplicity", layout="cards", beats=[
  "Now, multiplicity. That's how many times a root is repeated, and you can see it on the graph.",
  "A single root. The curve cuts straight through the axis.",
  "A double root. The factor is squared, so it can't change sign. The curve touches the axis and turns around.",
  "A triple root. The curve flattens out, then crosses. It looks like the middle of x cubed.",
  "In general, an even multiplicity touches, and an odd multiplicity crosses. And there's a neat fact. A double root of P is also a root of the derivative, because the gradient there is zero."], els=[
  (0, "up", '<div class="mid">Multiplicity</div>', None, ""),
  (1, "card", card("(x − 1)", graph("c1", 470, 320, (-2, 4), (-3, 3), [(lambda x: x - 1, "ink")], points=[(1, 0)]), "single: crosses"), None, ""),
  (2, "card", card("(x − 1)²", graph("c2", 470, 320, (-2, 4), (-3, 3), [(lambda x: (x - 1) ** 2, "blue")], points=[(1, 0)]), "double: touches", "pn"), None, ""),
  (3, "card", card("(x − 1)³", graph("c3", 470, 320, (-2, 4), (-3, 3), [(lambda x: (x - 1) ** 3, "maroon")], points=[(1, 0)]), "triple: flattens, crosses", "mr"), None, ""),
  (4, "up", '<div class="sm">Double root at α: ' + hl("P(α) = 0 and P′(α) = 0") + '</div>', "A double root of P", ""),]))
SCENES.append(dict(padtop=70, label="Example 3 · finding a double root", beats=[
  "Example three. x cubed minus three x plus two has a double root. Find all its roots.",
  "At a double root, the derivative is zero too. The derivative is three x squared minus three. So x is one or negative one.",
  "Only one of those can be the double root. Test them in P. P of one is one minus three plus two, which is zero. P of negative one is four. So the double root is one.",
  "Now use the sum. There's no x squared term, so the roots add to zero. One plus one plus the third root is zero, so the third root is negative two.",
  "And the graph agrees. It crosses at negative two, and touches at one."],
  right=graph("g1", 560, 540, (-2.8, 2.6), (-3, 6), [(lambda x: x ** 3 - 3 * x + 2, "blue")], points=[(-2, 0), (1, 0)], labels=[(-2, "−2"), (1, "1")]), right_beat=4, right_at="the graph agrees", els=[
  (0, "pen", P("P(x) = x³ − 3x + 2", "pen big2"), "x cubed minus", ""),
  (1, "pen", L(1, "P′(x) = 3x² − 3 = 0 ⇒ x = ±1"), "The derivative is", ""),
  (2, "pen", L(2, "P(1) = 0, &nbsp;P(−1) = 4"), "P of one", ""),
  (3, "pen", L(3, "1 + 1 + γ = 0 ⇒ γ = −2"), "One plus one", ""),
  (4, "up", res("roots: <b>1, 1, −2</b>"), "It crosses at", ""),]))
SCENES.append(dict(padtop=80, label="Back to the hook", beats=[
  "Back to x squared minus six x plus four. The sum of the roots is negative b over a, which is six. The product is c over a, which is four.",
  "Now we want alpha squared plus beta squared. Start with alpha plus beta, all squared.",
  "That expands to alpha squared, plus two alpha beta, plus beta squared. So take off the two alpha beta.",
  "Alpha squared plus beta squared is the sum squared, minus twice the product.",
  "Thirty six minus eight. Twenty eight. And we never found alpha or beta."], els=[
  (0, "pen", P("x² − 6x + 4 = 0", "pen big2"), "x squared minus", ""),
  (0, "pen", L(1, "α + β = 6, &nbsp;αβ = 4"), "The sum of the roots", ""),
  (2, "pen", L(2, "(α + β)² = α² + 2αβ + β²"), "That expands", ""),
  (3, "pen", L(3, "α² + β² = " + hl("(α + β)² − 2αβ")), "Alpha squared plus", ""),
  (4, "up", res("= 36 − 8 = <b>28</b>"), "Thirty six", ""),]))
SCENES.append(dict(padtop=80, label="Mistakes that cost marks", layout="mistakes", beats=[
  "Now, the mistakes that cost marks.",
  "Mistake one. Losing the minus sign on the sum. For x squared plus five x plus three, students write alpha plus beta equals five.",
  "It's negative b over a. So the sum is negative five.",
  "Mistake two. Saying alpha squared plus beta squared is just the sum, squared.",
  "You've left out the middle term. You have to subtract two alpha beta."], els=[
  (0, "up", '<div class="mid mr">Mistakes that cost marks</div>', None, ""),
  (1, "up", '<div class="mono gap">Mistake 1 · <span style="text-transform:none">x² + 5x + 3 = 0</span></div>', None, ""),
  (1, "pen", bad("α + β = 5"), "students write", ""),
  (2, "pen", good("α + β = −5"), "So the sum is", ""),
  (3, "up", mono("Mistake 2 · squares", "mono gap"), None, ""),
  (3, "pen", bad("α² + β² = (α + β)²"), "is just the sum", ""),
  (4, "pen", good("α² + β² = (α + β)² − 2αβ"), "You have to subtract", ""),]))
SCENES.append(dict(padtop=0, label="Exam-style question", pause=1, beats=[
  "Here's an exam style question. P of x equals x cubed, plus a x squared, plus b x, plus twelve, has a double root at x equals two. Find a and b, and sketch the graph.",
  "Pause the video and have a go first.",
  "Welcome back. The roots are two, two, and one more. Call it r.",
  "Start with the product, because it only has r in it. The product is minus the constant term, over one. So two times two times r is negative twelve. So r is negative three.",
  "The sum is two plus two minus three, which is one. The rule says that's minus the x squared coefficient, and here that coefficient is called a. So a is negative one.",
  "The pairs. Two times two is four. Two times negative three is negative six, and there are two of those. Four minus twelve is negative eight. The pairs add to the x coefficient, so b is negative eight.",
  "So P of x is x minus two squared, times x plus three.",
  "For the sketch, it crosses at negative three, touches at two, and cuts the y axis at twelve."],
  right=graph("g2", 500, 460, (-4.2, 4), (-10, 24), [(lambda x: (x - 2) ** 2 * (x + 3), "blue")], points=[(-3, 0), (2, 0), (0, 12)], labels=[(-3, "−3"), (2, "2"), (0, 12, "12")]), right_beat=7, right_at="For the sketch", els=[
  (0, "up", exam("P(x) = x³ + ax² + bx + 12 has a double root at x = 2. Find a and b, and sketch."), None, ""),
  (2, "pen", L(1, "roots 2, 2, r", "wl s"), "The roots are", ""),
  (3, "pen", L(2, "4r = −12 ⇒ r = −3", "wl s"), "two times two times", ""),
  (4, "pen", L(3, "2 + 2 − 3 = 1 = −a ⇒ " + hl("a = −1"), "wl s"), "The sum is two", ""),
  (5, "pen", L(4, "4 − 6 − 6 = −8 ⇒ " + hl("b = −8"), "wl s"), "Four minus twelve", ""),
  (6, "up", res("P(x) = (x − 2)²(x + 3)", "res s"), "x minus two squared", ""),]))
SCENES.append(dict(padtop=130, label="Summary", layout="center", beats=[
  "So, three things. The sum is negative b over a, and the signs alternate from there. Rewrite whatever they ask for using the sum and the products. And on a graph, even multiplicity touches, odd multiplicity crosses.",
  "Next up is conic sections and loci.",
  SIGN], els=[
  (0, "up", '<div class="big">' + hl("α + β = −b/a") + '</div>', None, ""),
  (0, "up", srow("−, +, −, +", "signs alternate"), "the signs alternate", ""),
  (0, "up", srow("α² + β²", "(α + β)² − 2αβ", "pn"), "Rewrite whatever", ""),
  (0, "up", srow("even / odd", "touches / crosses", "mr"), "even multiplicity", ""),
  (1, "stamp", '<div class="tag gap">Next up: Conic sections →</div>', None, ""),]))

YT = dict(title="Sum and Product of Roots: Get 28 Without Solving",
    hook="How to use the sum and product of roots of quadratics and cubics to find α² + β² and other expressions without solving, plus multiplicity of roots and what double and triple roots look like.",
    chapters=["α² + β² without solving", "Roots and coefficients", "Example 1: 1/α + 1/β", "Example 2: solving a cubic", "Multiplicity on a graph", "Example 3: finding a double root",
              "Back to α² + β²", "Common mistakes that cost marks", "Exam-style question", "Summary"],
    covered=["Sum and product of roots for quadratics and cubics", "Rewriting expressions like α² + β²", "Solving a cubic from a relationship between its roots", "Single, double and triple roots on a graph", "Using P(α) = 0 and P′(α) = 0 for a double root"],
    assumes="factorising polynomials and basic differentiation",
    problems=[(2, "2x² − 8x + 3 = 0 has roots α and β. Find 1/α + 1/β."), (3, "Solve x³ − 10x² + 31x − 30 = 0, if one root is the sum of the other two."),
              (5, "x³ − 3x + 2 has a double root. Find all its roots."), (6, "x² − 6x + 4 = 0 has roots α and β. Find α² + β²."),
              (8, "x³ + ax² + bx + 12 has a double root at x = 2. Find a and b.")],
    tags=["sum and product of roots", "roots and coefficients", "alpha squared plus beta squared", "multiplicity of roots", "double root", "polynomials", "cubic roots",
          "extension 1", "specialist maths"],
    hashtags=["maths", "polynomials", "algebra"])
THUMB = dict(title_a="SUM & PRODUCT", title_b="ROOTS", pen="x² − 6x + 4 = 0",
    head='DON\'T<br><span class="strike">SOLVE<b></b></span>', stamp_big="28", stamp_small="α² + β²")
SHORTS = [dict(title="Find α² + β² without finding α or β", scenes=[0, 6], caption_hook="Never solve it. Use the sum and product.")]
