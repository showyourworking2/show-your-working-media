"""Stationary points and sketching polynomials (CAL05)."""
from math import sin, cos, pi, log, log2, exp, sqrt
from lib import graph, argand, circ, table, TICK, CROSS, hl, strike, frac, num

ID = "CAL05"
TITLE = "Stationary points"
FOOTER = "Differential calculus"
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


def pw(b, p): return b + "<sup>" + p + "</sup>"
def ln(p, q, m, a, b):
    """Two end points of the line through (p, q) with gradient m, from x = a to x = b."""
    return [(a, q + m * (a - p)), (b, q + m * (b - p))]
def cv(f, a, b, n=120): return [(a + (b - a) * i / n, f(a + (b - a) * i / n)) for i in range(n + 1)]
SCENES = []
Q4 = lambda x: x ** 4 - 4 * x ** 3
G4 = lambda i, lab: graph(i, 600, 560, (-1.6, 4.6), (-32, 24), [(Q4, "blue")], points=[(0, 0), (3, -27)], labels=lab)
SCENES.append(dict(padtop=40, label="The hook", beats=[
  "This curve goes flat in two places. The derivative is zero at both of them.",
  "One is the bottom of a valley. But the other one isn't a top or a bottom at all.",
  "So if the derivative is zero at both, how do you tell them apart without a graph? You check one thing. The sign of the gradient, on each side."],
  right=G4("g0", [(0, 1.3, "flat"), (1.6, -30, "flat")]), right_beat=0, right_at="This curve goes", els=[
  (0, "up", mono("Calculus · stationary points"), None, ""),
  (0, "pen", '<div class="pen big2">y = x⁴ − 4x³</div>', "This curve goes", ""),
  (0, "up", '<div class="mid gap">y′ = 0, twice</div>', "The derivative is zero", ""),
  (2, "stamp", '<div class="tag gap">Same or different?</div>', "how do you tell", ""),]))
SCENES.append(dict(padtop=0, label="The idea", layout="cards", beats=[
  "A stationary point is where the derivative is zero. The curve's flat for an instant. If the derivative is positive, the curve's increasing. If it's negative, it's decreasing.",
  "So look at the sign just before and just after. Up, flat, down. That's a local maximum.",
  "Down, flat, up. That's a local minimum.",
  "And if the sign is the same on both sides, it's a stationary point of inflection. It flattens out, then keeps going the same way.",
  "That's the first derivative test. Three outcomes, and the sign tells you which one."], els=[
  (0, "up", '<div class="mid">Stationary point: ' + hl("f′(x) = 0") + '</div>', "A stationary point", ""),
  (1, "card", card("+ 0 −", graph("c1", 380, 260, (-2, 2), (-3, 1.5), [(lambda x: 1 - x * x, "blue")], points=[(0, 1)]).replace('class="axis"', 'class="axis" style="display:none"').replace(">x</text>", "></text>"), "local maximum"), "Up, flat, down", ""),
  (2, "card", card("− 0 +", graph("c2", 380, 260, (-2, 2), (-1.5, 3), [(lambda x: x * x - 1, "blue")], points=[(0, -1)]).replace('class="axis"', 'class="axis" style="display:none"').replace(">x</text>", "></text>"), "local minimum", "pn"), "Down, flat, up", ""),
  (3, "card", card("+ 0 +", graph("c3", 380, 260, (-1.5, 1.5), (-3, 3), [(lambda x: x ** 3, "blue")], points=[(0, 0)]).replace('class="axis"', 'class="axis" style="display:none"').replace(">x</text>", "></text>"), "inflection (or − 0 −)", "mr"), "it's a stationary point", ""),
  (4, "up", '<div class="sm">Check the sign of f′(x) on each side.</div>', "the sign tells", ""),]))
SCENES.append(dict(padtop=40, label="Example 1 · find and classify", beats=[
  "Example one. Find the stationary points of y equals x cubed, minus three x squared, minus nine x, plus five, and say what type each one is.",
  "Differentiate. Three x squared, minus six x, minus nine. Factorise. Three, times x minus three, times x plus one.",
  "Put it equal to zero. x is negative one, or x is three.",
  "Now test a number either side. At negative two, the derivative is fifteen. At zero, it's negative nine. At four, it's fifteen.",
  "So it goes up, down, up. Negative one is a maximum, and three is a minimum.",
  "Last, the y values, from the original rule. At negative one, y is ten. At three, y is negative twenty two."], els=[
  (0, "pen", '<div class="pen">y = x³ − 3x² − 9x + 5</div>', "y equals x cubed", ""),
  (1, "pen", L(1, "y′ = 3x² − 6x − 9 = 3(x − 3)(x + 1)", "wl s"), "Three x squared", ""),
  (2, "pen", L(2, "y′ = 0: &nbsp;x = −1 or x = 3", "wl s"), "x is negative one", ""),
  (3, "up", table([["x", "−2", "−1", "0", "3", "4"], ["y′", "15", "0", "−9", "0", "15"]]), "At negative two", ""),
  (5, "up", res("local max <b>(−1, 10)</b>, &nbsp;local min <b>(3, −22)</b>"), "At negative one, y", ""),]))
SCENES.append(dict(padtop=40, label="Example 2 · sketch it", beats=[
  "Example two. Sketch y equals x cubed, minus three x, plus two.",
  "Stationary points. Three x squared minus three is zero, so x is one or negative one. The points are one, zero, and negative one, four.",
  "Test the signs. At negative two, the derivative is nine. At zero, it's negative three. At two, it's nine. Positive, negative, positive. So negative one, four is a maximum, and one, zero is a minimum.",
  "Intercepts. When x is zero, y is two. When y is zero, the minimum is already on the x axis, so x minus one is a squared factor. The last factor has to be x plus two, because one times two gives the constant, two.",
  "So it touches at one, and crosses at negative two.",
  "Now join them up. Start from the bottom left, because the x cubed is positive, and finish at the top right."],
  right=graph("g3", 580, 600, (-2.8, 2.8), (-5, 7.5), [(lambda x: x ** 3 - 3 * x + 2, "blue")], points=[(-1, 4), (1, 0), (0, 2), (-2, 0)], labels=[(-1.75, 4.6, "(−1, 4)"), (0, 2.1, "2"), (-2.0, "−2"), (1, "1")]), right_beat=5, right_at="Now join them", els=[
  (0, "pen", '<div class="pen">y = x³ − 3x + 2</div>', "y equals x cubed", ""),
  (1, "pen", L(1, "y′ = 3x² − 3 = 0 ⇒ x = ±1", "wl s"), "Three x squared minus", ""),
  (2, "pen", L(2, "y′: 9, −3, 9 ⇒ max (−1, 4), min (1, 0)", "wl s"), "So negative one, four", ""),
  (3, "pen", L(3, "x = 0: &nbsp;y = 2", "wl s"), "When x is zero", ""),
  (3, "pen", L(4, "y = (x − 1)²(x + 2)", "wl s"), "The last factor", ""),
  (4, "up", res("touches at 1, crosses at −2", "res s"), "So it touches", ""),]))
SCENES.append(dict(padtop=50, label="Example 3 · find the constants", beats=[
  "Example three. The curve y equals x cubed, plus a x squared, plus b x, has a stationary point at two, negative twenty. Find a and b.",
  "That sentence gives you two facts. The point is on the curve, and the derivative is zero there.",
  "On the curve. Eight plus four a plus two b is negative twenty.",
  "Derivative zero. Three x squared, plus two a x, plus b. At x equals two, that's twelve plus four a plus b, and it's zero.",
  "Subtract the second one from the first. Negative four plus b is negative twenty. So b is negative sixteen.",
  "Put that back in. Twelve plus four a minus sixteen is zero, so a is one."], els=[
  (0, "pen", '<div class="pen">y = x³ + ax² + bx, &nbsp;stationary at (2, −20)</div>', "y equals x cubed", ""),
  (2, "pen", L(1, "8 + 4a + 2b = −20", "wl s"), "Eight plus four", ""),
  (3, "pen", L(2, "y′ = 3x² + 2ax + b: &nbsp;12 + 4a + b = 0", "wl s"), "Three x squared, plus two", ""),
  (4, "pen", L(3, "subtract: &nbsp;−4 + b = −20 ⇒ b = −16", "wl s"), "Negative four plus", ""),
  (5, "up", res("<b>a = 1, &nbsp;b = −16</b>"), "so a is one", ""),]))
SCENES.append(dict(padtop=40, label="Back to the hook", beats=[
  "Back to y equals x to the four, minus four x cubed.",
  "The derivative is four x cubed, minus twelve x squared. Factorise. Four x squared, times x minus three. So it's zero at x equals zero, and at x equals three.",
  "Now check the signs. Four x squared is never negative, so the sign comes from x minus three.",
  "Either side of zero, the derivative is negative both times. The curve goes down, flattens out, and keeps going down. So zero is a stationary point of inflection.",
  "Either side of three, it changes from negative to positive. Down, then up. That's the minimum, at three, negative twenty seven.",
  "So a zero derivative only tells you it's flat. The signs tell you what it is."],
  right=G4("g5", [(0, 1.3, "inflection"), (1.6, -30, "min")]), right_beat=3, right_at="The curve goes", els=[
  (0, "pen", '<div class="pen">y = x⁴ − 4x³</div>', "y equals x to", ""),
  (1, "pen", L(1, "y′ = 4x²(x − 3)", "wl s"), "Four x squared, times", ""),
  (3, "pen", L(2, "x = 0: &nbsp;− 0 − &nbsp;inflection", "wl s"), "So zero is", ""),
  (4, "pen", L(3, "x = 3: &nbsp;− 0 + &nbsp;minimum", "wl s"), "Down, then up", ""),
  (5, "up", res("Check the signs."), "The signs tell", ""),]))
SCENES.append(dict(padtop=80, label="Mistakes that cost marks", layout="mistakes", beats=[
  "Now, the mistakes that cost marks.",
  "Mistake one. Dividing by x. If three x squared equals six x, students cancel an x, and get x equals two.",
  "They've lost an answer. Bring everything to one side and factorise. Three x, times x minus two, is zero. So x is zero or two.",
  "Mistake two. Using the derivative for the y value. In example one, f dash of three is zero, so students write the point as three, zero.",
  "The derivative gives you the gradient, not the height. Put x equals three into the original. It's three, negative twenty two."], els=[
  (0, "up", '<div class="mid mr">Mistakes that cost marks</div>', None, ""),
  (1, "up", '<div class="mono gap" style="text-transform:none">MISTAKE 1 · 3x² = 6x</div>', None, ""),
  (1, "pen", bad("x = 2"), "and get x equals", ""),
  (2, "pen", good("3x(x − 2) = 0 ⇒ x = 0 or 2"), "Three x, times", ""),
  (3, "up", mono("Mistake 2 · the y value at x = 3", "mono gap"), None, ""),
  (3, "pen", bad("f′(3) = 0 ⇒ (3, 0)"), "so students write", ""),
  (4, "pen", good("f(3) = −22 ⇒ (3, −22)"), "Put x equals three", ""),]))
SCENES.append(dict(padtop=0, label="Exam-style question", pause=1, beats=[
  "Here's an exam style question. f of x equals two x cubed, minus three x squared, minus twelve x, plus five. Part a. Find the stationary points and their nature. Part b. For which values of k does f of x equal k have three solutions? Part c. Find the greatest value of f of x, for x from negative two to four.",
  "Pause the video and have a go first.",
  "Welcome back. The derivative is six x squared, minus six x, minus twelve. That's six, times x minus two, times x plus one. So x is negative one or two.",
  "At negative two, the derivative is positive. At zero, it's negative. At three, it's positive. So there's a maximum at negative one, and a minimum at two. Put those into f to get the heights, twelve and negative fifteen.",
  "Part b. Slide a horizontal line up the graph. It cuts the curve three times only between the minimum and the maximum. So k is between negative fifteen and twelve.",
  "Part c. Now x only goes from negative two to four. On a closed interval, check the ends as well. At negative two, it's one. At four, it's one hundred and twenty eight, minus forty eight, minus forty eight, plus five. Thirty seven.",
  "That beats the local maximum of twelve. So the greatest value is thirty seven."],
  right=graph("g7", 480, 500, (-2.6, 4.4), (-22, 42), [(lambda x: 2 * x ** 3 - 3 * x * x - 12 * x + 5, "blue"), (lambda x: 0 * x + 12, "maroon"), (lambda x: 0 * x - 15, "maroon")], points=[(-1, 12), (2, -15), (-2, 1), (4, 37)],
      labels=[(-1.4, 15, "12"), (1.7, -20, "−15"), (2.6, 37, "37")]), right_beat=4, right_at="Slide a horizontal", els=[
  (0, "up", exam("f(x) = 2x³ − 3x² − 12x + 5. (a) Find the stationary points and their nature. (b) For which k does f(x) = k have three solutions? (c) Find the greatest value of f(x) for −2 ≤ x ≤ 4."), None, ""),
  (2, "pen", L(1, "f′(x) = 6(x − 2)(x + 1) = 0", "wl s"), "That's six, times", ""),
  (3, "pen", L(2, "f′(−2) = 24, &nbsp;f′(0) = −12, &nbsp;f′(3) = 24", "wl s"), "At negative two, the", ""),
  (3, "up", res("(a) max (−1, 12), min (2, −15)", "res s"), "So there's a maximum", ""),
  (4, "up", res("(b) −15 &lt; k &lt; 12", "res s"), "So k is between", ""),
  (5, "pen", L(3, "f(−2) = 1, &nbsp;f(4) = 37", "wl s"), "At negative two, it's one", ""),
  (6, "up", res("(c) greatest value 37, at x = 4", "res s"), "So the greatest", ""),]))
SCENES.append(dict(padtop=130, label="Summary", layout="center", beats=[
  "So, differentiate, put it equal to zero, and factorise. Test the sign on each side to get the type. Put x into the original to get y. And on a closed interval, check the ends.",
  "Next up is optimisation problems.",
  SIGN], els=[
  (0, "up", '<div class="mid">' + hl("Solve f′(x) = 0, then test the sign") + '</div>', None, ""),
  (0, "up", srow("+ 0 −", "local maximum"), "Test the sign", ""),
  (0, "up", srow("− 0 +", "local minimum", "pn"), "Test the sign", ""),
  (0, "up", srow("same sign", "stationary point of inflection", "mr"), "Test the sign", ""),
  (1, "stamp", '<div class="tag gap">Next up: Optimisation →</div>', None, ""),]))

YT = dict(title="Stationary Points: Find and Classify Any in 3 Steps",
    hook="How to find stationary points, decide their nature with the first derivative test, sketch a cubic, and find the greatest value on a closed interval.",
    chapters=["Flat in two places", "Maximum, minimum or inflection", "Example 1: find and classify", "Example 2: sketch a cubic", "Example 3: find the constants", "Back to the mystery curve",
              "Common mistakes that cost marks", "Exam-style question", "Summary"],
    covered=["Finding stationary points", "The first derivative test", "Increasing and decreasing functions", "Sketching polynomials", "Greatest value on a closed interval"],
    assumes="the power rule and factorising quadratics",
    problems=[(2, "Find and classify the stationary points of y = x³ − 3x² − 9x + 5."), (3, "Sketch y = x³ − 3x + 2."), (4, "y = x³ + ax² + bx has a stationary point at (2, −20). Find a and b."),
              (7, "f(x) = 2x³ − 3x² − 12x + 5. Find the stationary points, when f(x) = k has three solutions, and the greatest value from x = −2 to x = 4.")],
    tags=["stationary points", "first derivative test", "local maximum and minimum", "sketching cubics", "point of inflection", "calculus", "curve sketching", "maths methods", "maths advanced"],
    hashtags=["maths", "calculus", "mathsmethods"])
THUMB = dict(title_a="STATIONARY", title_b="POINTS", pen="y′ = 0",
    head='MAX, MIN<br><span class="hlwrap">OR NEITHER?<b></b></span>', stamp_big="− 0 −", stamp_small="signs")
SHORTS = [dict(title="Derivative = 0 doesn't mean max or min", scenes=[0, 5], caption_hook="Flat twice, but only one's a minimum.")]
