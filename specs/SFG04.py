"""Parametric equations (SFG04)."""
from math import sin, cos, pi
from lib import argand, circ, graph, TICK, CROSS, hl, strike, frac, num

ID = "SFG04"
TITLE = "Parametric equations"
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
  "x equals one plus three cos t. y equals two plus three sine t. What shape is that?",
  "Most students start a table. t is zero, find x, find y, plot a point, repeat. Ten points later, they've got a wobbly blob.",
  "You can name the shape, the centre and the size in two lines of working. Let me show you how to get rid of t."], els=[
  (0, "up", mono("Functions · parametric equations"), None, ""),
  (0, "pen", P("x = 1 + 3 cos t"), "x equals one", ""),
  (0, "pen", P("y = 2 + 3 sin t"), "y equals two", ""),
  (1, "pen", '<div class="pen big2 gap">' + strike("table of values") + '</div>', "start a table", ""),
  (2, "stamp", '<div class="tag gap">Get rid of t.</div>', "get rid of t", ""),]))
SCENES.append(dict(padtop=80, label="The idea", beats=[
  "Normally, y depends on x. In parametric form, x and y both depend on a third variable, called the parameter. Usually it's t.",
  "Think of t as time. At each time, x says how far across you are, and y says how far up. As t changes, the point moves and draws a curve.",
  "The Cartesian equation is the one with just x and y in it. To find it, you eliminate t.",
  "There are two ways to do that. If you can, make t the subject of one equation, and substitute it into the other.",
  "If there's sine and cos, use an identity instead. Sine squared plus cos squared equals one."], els=[
  (0, "pen", L(1, "x = f(t), &nbsp;y = g(t)"), "x and y both", ""),
  (1, "up", '<div class="sm">t moves, and the point (x, y) draws the curve.</div>', "the point moves", ""),
  (2, "up", '<div class="mid gap">' + hl("Eliminate t") + '</div>', "you eliminate", ""),
  (3, "pen", L(2, "t = …, then substitute"), "make t the subject", ""),
  (4, "pen", L(3, "sin²t + cos²t = 1"), "Sine squared plus", ""),]))
SCENES.append(dict(padtop=60, label="Example 1 · a line", beats=[
  "Example one. x equals two t plus one, y equals four t minus three, for t from zero to three.",
  "Make t the subject of the x equation. t is x minus one, over two.",
  "Substitute into y. Four times x minus one over two, minus three.",
  "That's two x minus two, minus three. So y equals two x minus five. It's a straight line.",
  "But t is limited, so it isn't the whole line. At t equals zero, you're at one, negative three. At t equals three, you're at seven, nine. So it's a segment, with x from one to seven."],
  right=graph("g1", 560, 600, (-1, 9), (-6, 11), [(lambda x: 2 * x - 5 if 1 <= x <= 7 else None, "blue")], points=[(1, -3), (7, 9)], labels=[(1, "1"), (7, "7")]), right_beat=4, right_at="So it's a segment", els=[
  (0, "pen", '<div class="pen">x = 2t + 1, &nbsp;y = 4t − 3, &nbsp;0 ≤ t ≤ 3</div>', "x equals two", ""),
  (1, "pen", L(1, "t = " + frac("x − 1", "2")), "t is x minus", ""),
  (2, "pen", L(2, "y = 4 × " + frac("x − 1", "2") + " − 3"), "Four times", ""),
  (3, "pen", L(3, "y = 2x − 5"), "So y equals", ""),
  (4, "pen", L(4, "t = 0: (1, −3), &nbsp;t = 3: (7, 9)", "wl s"), "At t equals zero", ""),
  (4, "up", res("y = 2x − 5, &nbsp;" + hl("1 ≤ x ≤ 7")), "with x from", ""),]))
SCENES.append(dict(padtop=80, label="Example 2 · a parabola", beats=[
  "Example two. x equals four t, y equals two t squared.",
  "Same method. t is x over four.",
  "So y is two times x over four, all squared. That's two x squared over sixteen, which is x squared over eight.",
  "It's a parabola with its vertex at the origin.",
  "There's a standard pattern here. x equals two a t, y equals a t squared, always gives x squared equals four a y. Here a is two, so x squared equals eight y. Same answer."],
  right=argand("g2", 600, 480, (-7, 7), (-1.2, 8.5), axes=XY, curves=[(par(lambda t: 4 * t, lambda t: 2 * t * t, -1.7, 1.7), "blue")], points=[(0, 0), (4, 2)], labels=[(4.4, 1.6, "t = 1", "start")]), right_beat=3, right_at="It's a parabola", els=[
  (0, "pen", P("x = 4t, &nbsp;y = 2t²", "pen big2"), "x equals four", ""),
  (1, "pen", L(1, "t = " + frac("x", "4")), "t is x over", ""),
  (2, "pen", L(2, "y = 2(x/4)² = " + frac("x²", "8")), "So y is two", ""),
  (4, "up", '<div class="sm gap">x = 2at, y = at² &nbsp;⇒&nbsp; ' + hl("x² = 4ay") + '</div>', "x equals two a t", ""),
  (4, "up", res("a = 2: &nbsp;x² = 8y"), "Here a is", ""),]))
SCENES.append(dict(padtop=80, label="Example 3 · part of a circle", beats=[
  "Example three. x equals four cos t, y equals four sine t, for t from zero to pi.",
  "There's sine and cos, so square and add. x squared plus y squared equals sixteen cos squared t, plus sixteen sine squared t.",
  "Take out the sixteen, and the bracket is one. So x squared plus y squared equals sixteen. A circle, centre the origin, radius four.",
  "Now check the t values. From zero to pi, sine is never negative, so y is never negative. It's only the top half.",
  "And it has a direction. It starts at four, zero, and goes anticlockwise, over the top, to negative four, zero."],
  right=argand("g3", 600, 460, (-5.4, 5.4), (-1.6, 5.6), axes=XY, curves=[(circ(0, 0, 4, 0, 180), "blue")], points=[(4, 0), (-4, 0), (0, 4)], labels=[(0.3, 4.4, "t = π/2", "start"), (4, -0.9, "t = 0", "middle"), (-4, -0.9, "t = π", "middle")]), right_beat=3, right_at="It's only the top", els=[
  (0, "pen", '<div class="pen">x = 4 cos t, &nbsp;y = 4 sin t, &nbsp;0 ≤ t ≤ π</div>', "x equals four cos", ""),
  (1, "pen", L(1, "x² + y² = 16cos²t + 16sin²t"), "x squared plus y squared equals sixteen cos", ""),
  (2, "pen", L(2, "x² + y² = 16"), "So x squared", ""),
  (3, "pen", L(3, "0 ≤ t ≤ π ⇒ " + hl("y ≥ 0")), "y is never", ""),
  (4, "up", res("top half, anticlockwise from (4, 0)"), "goes anticlockwise", ""),]))
SCENES.append(dict(padtop=70, label="Back to the hook", beats=[
  "Back to x equals one plus three cos t, y equals two plus three sine t.",
  "Get the cos and sine on their own first. Three cos t is x minus one. Three sine t is y minus two.",
  "Square them and add. Nine cos squared plus nine sine squared is just nine. So x minus one squared, plus y minus two squared, equals nine.",
  "That's a circle. Centre one, two. Radius three. Two lines of working, and no table.",
  "And it works in reverse. To write a circle in parametric form, it's the centre, plus the radius times cos t for x, and sine t for y."],
  right=argand("g4", 560, 580, (-3.2, 5.4), (-2.2, 6.4), axes=XY, curves=[(circ(1, 2, 3), "blue")], points=[(1, 2)], labels=[(1.3, 2.25, "(1, 2)", "start")]), right_beat=3, right_at="That's a circle", els=[
  (0, "pen", '<div class="pen">x = 1 + 3 cos t, &nbsp;y = 2 + 3 sin t</div>', "x equals one", ""),
  (1, "pen", L(1, "3 cos t = x − 1, &nbsp;3 sin t = y − 2"), "Three cos t is", ""),
  (2, "pen", L(2, hl("(x − 1)² + (y − 2)² = 9")), "x minus one squared", ""),
  (3, "up", res("circle, centre (1, 2), radius 3"), "Centre one", ""),
  (4, "up", '<div class="sm gap">Circle, centre (h, k), radius r:<br>x = h + r cos t, &nbsp;y = k + r sin t</div>', "it's the centre", ""),]))
SCENES.append(dict(padtop=80, label="Mistakes that cost marks", layout="mistakes", beats=[
  "Now, the mistakes that cost marks.",
  "Mistake one. Squaring too early. Here, students ignore the one and the two, and get x squared plus y squared equals nine.",
  "Move them across first. It's x minus one and y minus two that get squared.",
  "Mistake two. Missing a hidden restriction. For x equals t squared, y equals t squared plus one, students write y equals x plus one, and stop.",
  "But t squared is never negative, so x is never negative. It's only half the line. Always ask which x values are possible."], els=[
  (0, "up", '<div class="mid mr">Mistakes that cost marks</div>', None, ""),
  (1, "up", '<div class="mono gap" style="text-transform:none">MISTAKE 1 · x = 1 + 3 cos t, y = 2 + 3 sin t</div>', None, ""),
  (1, "pen", bad("x² + y² = 9"), "get x squared", ""),
  (2, "pen", good("(x − 1)² + (y − 2)² = 9"), "It's x minus", ""),
  (3, "up", '<div class="mono gap" style="text-transform:none">MISTAKE 2 · x = t², y = t² + 1</div>', None, ""),
  (3, "pen", bad("y = x + 1"), "students write", ""),
  (4, "pen", good("y = x + 1, x ≥ 0"), "so x is never", ""),]))
SCENES.append(dict(padtop=0, label="Exam-style question", pause=1, beats=[
  "Here's an exam style question. A curve has parametric equations x equals three sine t, y equals cos two t. Find its Cartesian equation, state the domain, and sketch it.",
  "Pause the video and have a go first.",
  "Welcome back. There's a two t in there, so sine squared plus cos squared won't work straight away. Use a double angle formula. Cos two t equals one minus two sine squared t.",
  "We pick that version because x gives us sine. Sine t is x over three.",
  "Substitute. y equals one minus two times x over three, all squared. That's one minus two x squared over nine.",
  "Now the domain. Sine is between negative one and one, so x is between negative three and three.",
  "At both ends, y is one minus two, which is negative one. And y is zero when x squared is nine over two, so it crosses the x axis at plus or minus three over root two.",
  "So it's an arch, a piece of an upside down parabola. The top is at zero, one, and it stops at three, negative one, and negative three, negative one."],
  right=argand("g5", 600, 420, (-4.2, 4.2), (-2, 2.2), axes=XY, curves=[(par(lambda t: 3 * sin(t), lambda t: cos(2 * t), -pi / 2, pi / 2), "blue")], points=[(0, 1), (3, -1), (-3, -1), (3 / 2 ** .5, 0), (-3 / 2 ** .5, 0)], labels=[(0.2, 1.4, "(0, 1)", "start"), (2.3, 0.3, "3/√2", "start"), (-2.3, 0.3, "−3/√2", "end"), (3, -1.6, "(3, −1)", "middle"), (-3, -1.6, "(−3, −1)", "middle")]), right_beat=7, right_at="So it's an arch", els=[
  (0, "up", exam("x = 3 sin t, y = cos 2t. Find the Cartesian equation, state the domain, and sketch."), None, ""),
  (2, "pen", L(1, "cos 2t = 1 − 2 sin²t", "wl s"), "Cos two t equals", ""),
  (3, "pen", L(2, "sin t = x/3", "wl s"), "Sine t is", ""),
  (4, "pen", L(3, "y = 1 − 2(x/3)² = " + hl("1 − 2x²/9"), "wl s"), "y equals one minus", ""),
  (5, "pen", L(4, "−1 ≤ sin t ≤ 1 ⇒ " + hl("−3 ≤ x ≤ 3"), "wl s"), "so x is between", ""),
  (6, "pen", L(5, "ends: (3, −1), (−3, −1)", "wl s"), "At both ends", ""),
  (6, "pen", L(6, "y = 0: x² = 9/2 ⇒ x = ±3/√2", "wl s"), "y is zero when", ""),
  (7, "up", res("arch with maximum at (0, 1)", "res s"), "The top is", ""),]))
SCENES.append(dict(padtop=130, label="Summary", layout="center", beats=[
  "So, to get rid of t, make it the subject and substitute. If there's sine and cos, get them on their own, then square and add. And always check which x values the parameter allows.",
  "Next up is solving harder inequalities.",
  SIGN], els=[
  (0, "up", '<div class="big">' + hl("Eliminate t") + '</div>', None, ""),
  (0, "up", srow("t = …", "substitute"), "make it the subject", ""),
  (0, "up", srow("sin, cos", "isolate, square, add", "pn"), "get them on their own", ""),
  (0, "up", srow("which x?", "check the domain", "mr"), "always check", ""),
  (1, "stamp", '<div class="tag gap">Next up: Inequalities →</div>', None, ""),]))

YT = dict(title="Parametric Equations: 2 Ways to Eliminate t",
    hook="How to convert parametric equations to Cartesian form and sketch them: lines, parabolas and circles, eliminating the parameter by substitution or with a trig identity, and finding the domain.",
    chapters=["What shape is this?", "What a parameter does", "Example 1: a line segment", "Example 2: a parabola", "Example 3: half a circle", "Back to the circle",
              "Common mistakes that cost marks", "Exam-style question", "Summary"],
    covered=["What parametric equations mean", "Eliminating the parameter by substitution", "Circles and the identity sin²t + cos²t = 1", "The standard parabola x = 2at, y = at²", "Finding the domain from the parameter"],
    assumes="trig identities and equations of circles",
    problems=[(2, "Find the Cartesian equation of x = 2t + 1, y = 4t − 3 for t from 0 to 3."), (3, "Find the Cartesian equation of x = 4t, y = 2t²."),
              (4, "Sketch x = 4 cos t, y = 4 sin t for t from 0 to π."), (5, "Describe the curve x = 1 + 3 cos t, y = 2 + 3 sin t."),
              (7, "Find the Cartesian equation and domain of x = 3 sin t, y = cos 2t.")],
    tags=["parametric equations", "eliminate the parameter", "parametric to cartesian", "parametric circle", "parametric parabola", "sketching parametric curves",
          "extension 1", "specialist maths", "functions"],
    hashtags=["maths", "parametricequations", "functions"])
THUMB = dict(title_a="PARAMETRIC", title_b="EQUATIONS", pen="x = 1 + 3 cos t",
    head='SKIP THE<br><span class="strike">TABLE<b></b></span>', stamp_big="t", stamp_small="gone")
SHORTS = [dict(title="Name this curve without plotting a point", scenes=[0, 5], caption_hook="Don't make a table. Get rid of t.")]
