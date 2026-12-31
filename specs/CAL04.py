"""Tangents and normals (CAL04)."""
from math import sin, cos, pi, log, log2, exp, sqrt
from lib import graph, argand, circ, TICK, CROSS, hl, strike, frac, num

ID = "CAL04"
TITLE = "Tangents and normals"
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
SQ = lambda x: x * x
SCENES.append(dict(padtop=0, label="The hook", beats=[
  "A car is driving around a bend shaped like y equals x squared. At the point one, one, it hits ice.",
  "With no grip, it can't turn. It slides off in a dead straight line. And there's a tree at three, five.",
  "Does it hit the tree? You can answer that exactly, with one derivative."],
  right=argand("g0", 660, 660, (-1.6, 4), (-0.6, 5.8), curves=[(cv(SQ, -1.5, 2.35), "blue")], points=[(1, 1), (3, 5)], labels=[(1.2, 0.8, "ice (1, 1)", "start"), (3.25, 4.5, "tree (3, 5)", "middle")], axes=("x", "y")), right_beat=0, right_at="A car is", els=[
  (0, "up", mono("Calculus · tangents"), None, ""),
  (0, "pen", P("y = x²", "pen big2"), "y equals x squared", ""),
  (1, "up", '<div class="mid gap">It slides straight.</div>', "It slides off", ""),
  (2, "stamp", '<div class="tag gap">Does it hit the tree?</div>', "Does it hit", ""),]))
SCENES.append(dict(padtop=60, label="The idea", beats=[
  "The line it slides along is the tangent. It touches the curve at that point, and it has the same gradient as the curve there.",
  "So the gradient of the tangent at x equals a is f dash of a.",
  "The normal is the line through the same point, at right angles to the tangent.",
  "Perpendicular gradients multiply to negative one. So the gradient of the normal is negative one over f dash of a. Flip it, and change the sign.",
  "One special case. If the tangent is horizontal, the normal is vertical, so it's just x equals a."],
  right=argand("g1", 560, 520, (-1.4, 4), (-0.8, 4.2), curves=[(cv(lambda x: 0.5 * x * x, -1.4, 2.85), "blue"), (ln(1.5, 1.125, 1.5, 0.25, 3.4), "maroon"), (ln(1.5, 1.125, -2 / 3, -1.2, 3.8), "ink")], points=[(1.5, 1.125)],
      labels=[(2.6, 1.9, "tangent", "start"), (-1.3, 3.2, "normal", "start")], axes=("x", "y")), right_beat=0, right_at="It touches the", els=[
  (1, "pen", L(1, "tangent: " + hl("m = f′(a)")), "So the gradient of the tangent", ""),
  (3, "pen", L(2, "normal: " + hl("m = −1/f′(a)")), "So the gradient of the normal", ""),
  (3, "up", '<div class="sm gap">Flip it, change the sign.</div>', "Flip it", ""),
  (4, "up", res("f′(a) = 0: &nbsp;normal is x = a"), "If the tangent", ""),]))
SCENES.append(dict(padtop=60, label="Example 1 · a tangent", beats=[
  "Example one. Find the tangent to y equals x cubed, minus four x, plus one, at x equals two.",
  "You need a point and a gradient. For the point, put x equals two into the curve. Eight, minus eight, plus one, is one.",
  "For the gradient, differentiate. Three x squared minus four. Then put in x equals two. Twelve minus four is eight.",
  "Now use y minus y one, equals m times x minus x one. y minus one equals eight, times x minus two.",
  "Expand, and add one. y equals eight x minus fifteen."], els=[
  (0, "pen", '<div class="pen big2">y = x³ − 4x + 1, &nbsp;x = 2</div>', "y equals x cubed", ""),
  (1, "pen", L(1, "point: y = 8 − 8 + 1 = 1"), "Eight, minus eight", ""),
  (2, "pen", L(2, "y′ = 3x² − 4 ⇒ m = 8"), "Three x squared minus", ""),
  (3, "pen", L(3, "y − 1 = 8(x − 2)"), "y minus one equals", ""),
  (4, "up", res("<b>y = 8x − 15</b>"), "y equals eight x", ""),]))
SCENES.append(dict(padtop=60, label="Example 2 · a normal", beats=[
  "Example two. Find the normal to y equals root x, at x equals four.",
  "The point first. Root four is two, so it's four, two.",
  "Root x is x to the half. Its derivative is one half, x to the negative half. That's one over two root x. At x equals four, it's one quarter.",
  "That's the tangent. The normal is negative one over a quarter, which is negative four.",
  "y minus two equals negative four, times x minus four. So y equals negative four x, plus eighteen."], els=[
  (0, "pen", '<div class="pen big2">y = √x, &nbsp;x = 4</div>', "y equals root x", ""),
  (1, "pen", L(1, "point (4, 2)"), "so it's four", ""),
  (2, "pen", L(2, "y′ = 1/(2√x) ⇒ tangent m = 1/4"), "That's one over", ""),
  (3, "pen", L(3, "normal m = " + hl("−4")), "The normal is negative", ""),
  (4, "up", res("y − 2 = −4(x − 4) ⇒ <b>y = −4x + 18</b>"), "y minus two", ""),]))
SCENES.append(dict(padtop=60, label="Example 3 · given the gradient", beats=[
  "Example three goes backwards. Where on the curve y equals x cubed, minus three x squared, plus two, is the tangent parallel to y equals nine x?",
  "Parallel means the same gradient. So the derivative has to be nine.",
  "Differentiate. Three x squared minus six x. Put that equal to nine. Take away nine, and divide by three. x squared, minus two x, minus three, is zero.",
  "Factorise. x minus three, times x plus one. So x is three, or x is negative one.",
  "Put those into the curve, not the derivative. At three, y is two. At negative one, y is negative two."], els=[
  (0, "pen", '<div class="pen">y = x³ − 3x² + 2, &nbsp;tangent ∥ y = 9x</div>', "y equals x cubed", ""),
  (2, "pen", L(1, "3x² − 6x = 9"), "Three x squared minus", ""),
  (2, "pen", L(2, "x² − 2x − 3 = 0"), "x squared, minus", ""),
  (3, "pen", L(3, "(x − 3)(x + 1) = 0"), "x minus three", ""),
  (4, "up", res("<b>(3, 2)</b> and <b>(−1, −2)</b>"), "At three, y is", ""),]))
SCENES.append(dict(padtop=40, label="Back to the hook", beats=[
  "Back to the ice. The bend is y equals x squared, and the car lets go at one, one.",
  "It slides along the tangent. The derivative is two x, so at x equals one, the gradient is two.",
  "y minus one equals two, times x minus one. So the car slides along y equals two x minus one.",
  "Now test the tree. It's at three, five. Put in x equals three. Two times three, minus one, is five.",
  "Five. It hits the tree, dead centre."],
  right=argand("g5", 520, 540, (-1.6, 4), (-0.6, 5.8), curves=[(cv(SQ, -1.5, 2.35), "blue"), (ln(1, 1, 2, 0.4, 3.0), "maroon")], points=[(1, 1), (3, 5)], labels=[(1.2, 0.7, "(1, 1)", "start"), (3.15, 4.7, "(3, 5)", "start")], axes=("x", "y")), right_beat=2, right_at="So the car", els=[
  (0, "pen", '<div class="pen big2">y = x² at (1, 1)</div>', "y equals x squared", ""),
  (1, "pen", L(1, "y′ = 2x ⇒ m = 2"), "The derivative is two", ""),
  (2, "pen", L(2, "y = 2x − 1"), "So the car slides", ""),
  (3, "pen", L(3, "x = 3: &nbsp;y = 2 × 3 − 1 = 5"), "Two times three", ""),
  (4, "stamp", '<div class="tag gap">It hits the tree.</div>', "It hits the", ""),]))
SCENES.append(dict(padtop=80, label="Mistakes that cost marks", layout="mistakes", beats=[
  "Now, the mistakes that cost marks.",
  "Mistake one. Leaving x in the gradient. In example one, students write y minus one equals three x squared minus four, times x minus two.",
  "That isn't even a line. The gradient has to be a number. Put x equals two in first. It's eight.",
  "Mistake two. Only changing the sign for the normal. The tangent's gradient is one quarter, and students write negative one quarter.",
  "You have to flip it as well. Negative four. Check it. One quarter times negative four is negative one."], els=[
  (0, "up", '<div class="mid mr">Mistakes that cost marks</div>', None, ""),
  (1, "up", mono("Mistake 1 · x left in the gradient", "mono gap"), None, ""),
  (1, "pen", bad("y − 1 = (3x² − 4)(x − 2)"), "students write", ""),
  (2, "pen", good("y − 1 = 8(x − 2)"), "Put x equals two", ""),
  (3, "up", mono("Mistake 2 · tangent m = 1/4", "mono gap"), None, ""),
  (3, "pen", bad("normal m = −1/4"), "students write", ""),
  (4, "pen", good("normal m = −4"), "Negative four. Check", ""),]))
SCENES.append(dict(padtop=0, label="Exam-style question", pause=1, beats=[
  "Here's an exam style question. P is the point on y equals x squared, minus four x, plus five, where x equals three. Part a. Find the tangent at P. Part b. Find the normal at P. Part c. The tangent and the normal meet the x axis at A and B. Find the area of triangle P A B.",
  "Pause the video and have a go first.",
  "Welcome back. At x equals three, y is nine, minus twelve, plus five. Two. The derivative is two x minus four, so the gradient is two.",
  "y minus two equals two, times x minus three. The tangent is y equals two x minus four.",
  "The normal has gradient negative one half. y minus two equals negative one half, times x minus three. That's negative one half x, plus seven over two.",
  "Part c. Put y equals zero in each one. The tangent gives x equals two. The normal gives x equals seven.",
  "So the base is five, and the height is two, the y value of P. Half of five times two is five square units."],
  right=argand("g7", 520, 420, (-0.6, 7.8), (-1, 5.2), curves=[(cv(lambda x: x * x - 4 * x + 5, 0, 4), "blue"), (ln(3, 2, 2, 1.6, 4.4), "maroon"), (ln(3, 2, -0.5, -0.4, 7.6), "ink")], polys=[[(3, 2), (2, 0), (7, 0)]], points=[(3, 2), (2, 0), (7, 0)],
      labels=[(2.85, 2.5, "P", "end"), (2, -0.75, "A", "middle"), (7, -0.75, "B", "middle")], axes=("x", "y")), right_beat=5, right_at="Put y equals", els=[
  (0, "up", exam("P is on y = x² − 4x + 5, where x = 3. (a) Find the tangent at P. (b) Find the normal at P. (c) They meet the x-axis at A and B. Find the area of triangle PAB."), None, ""),
  (2, "pen", L(1, "P(3, 2), &nbsp;y′ = 2x − 4 ⇒ m = 2", "wl s"), "The derivative is", ""),
  (3, "up", res("(a) y = 2x − 4", "res s"), "The tangent is y", ""),
  (4, "up", res("(b) y = −(1/2)x + 7/2", "res s"), "That's negative one half", ""),
  (5, "pen", L(2, "A(2, 0), &nbsp;B(7, 0)", "wl s"), "The tangent gives", ""),
  (6, "up", res("(c) (1/2) × 5 × 2 = 5 units²", "res s"), "Half of five", ""),]))
SCENES.append(dict(padtop=130, label="Summary", layout="center", beats=[
  "So, get the point from the curve. Get the gradient from the derivative, as a number. For the normal, flip it and change the sign. Then use y minus y one, equals m times x minus x one.",
  "Next up is stationary points.",
  SIGN], els=[
  (0, "up", '<div class="mid">' + hl("y − y₁ = m(x − x₁)") + '</div>', None, ""),
  (0, "up", srow("point", "from the curve"), "get the point", ""),
  (0, "up", srow("tangent", "m = f′(a)", "pn"), "Get the gradient", ""),
  (0, "up", srow("normal", "m = −1/f′(a)", "mr"), "For the normal", ""),
  (1, "stamp", '<div class="tag gap">Next up: Stationary points →</div>', None, ""),]))

YT = dict(title="Tangents and Normals: Find Both in 3 Steps",
    hook="How to find the equations of tangents and normals with calculus, how to find where a curve has a given gradient, and an exam question with a triangle area.",
    chapters=["A car, some ice and a tree", "Tangents and normals", "Example 1: equation of a tangent", "Example 2: equation of a normal", "Example 3: given the gradient", "Back to the car",
              "Common mistakes that cost marks", "Exam-style question", "Summary"],
    covered=["The equation of a tangent", "The equation of a normal", "Finding points with a given gradient", "Horizontal tangents and vertical normals", "The triangle made by a tangent and a normal"],
    assumes="the power rule and the equation of a line",
    problems=[(0, "A car on the curve y = x² slides off at (1, 1). Does it hit a tree at (3, 5)?"), (2, "Find the tangent to y = x³ − 4x + 1 at x = 2."), (3, "Find the normal to y = √x at x = 4."),
              (4, "Where is the tangent to y = x³ − 3x² + 2 parallel to y = 9x?"), (7, "Find the tangent and normal to y = x² − 4x + 5 at x = 3, and the area of the triangle they make with the x-axis.")],
    tags=["tangents and normals", "equation of a tangent", "equation of a normal", "tangent to a curve", "calculus", "differentiation", "gradient of a curve", "maths methods", "maths advanced"],
    hashtags=["maths", "calculus", "mathsmethods"])
THUMB = dict(title_a="TANGENTS", title_b="& NORMALS", pen="y = x² at (1, 1)",
    head='DOES IT HIT<br><span class="hlwrap">THE TREE?<b></b></span>', stamp_big="(3, 5)", stamp_small="tree")
SHORTS = [dict(title="Will the car hit the tree? Calculus knows", scenes=[0, 5], caption_hook="It hits ice at (1, 1). The tree's at (3, 5).")]
