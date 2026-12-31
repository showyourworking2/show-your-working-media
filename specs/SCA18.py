"""Parametric differentiation and tangents (SCA18)."""
from math import sin, cos, pi, sqrt
from lib import argand, circ, graph, TICK, CROSS, hl, strike, frac, num

ID = "SCA18"
TITLE = "Parametric differentiation"
FOOTER = "Further calculus"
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
DY, DT, DX = frac("dy", "dx"), frac("dy", "dt"), frac("dx", "dt")
CX, CY = (lambda t: t * t + 1), (lambda t: t ** 3 - 3 * t)

SCENES.append(dict(padtop=110, label="The hook", layout="center", beats=[
  "A curve is given by x equals two t, y equals t squared. What's its gradient when t equals three?",
  "Differentiate y, and you get two t. Put in three, and it's six. Done? No. That's how fast y changes with t. The gradient is how fast y changes with x.",
  "The real answer is three. And the fix takes one extra line. This is parametric differentiation."], els=[
  (0, "up", mono("Specialist · calculus"), None, ""),
  (0, "pen", P("x = 2t, &nbsp;y = t²"), "x equals two", ""),
  (0, "up", '<div class="mid">Gradient at t = 3?</div>', "What's its gradient", ""),
  (1, "pen", '<div class="pen big2 gap">' + strike("2t = 6") + '</div>', "it's six", ""),
  (2, "stamp", '<div class="tag gap">It\'s 3.</div>', "The real answer", ""),]))
SCENES.append(dict(padtop=80, label="The idea", beats=[
  "We've got x and y, both in terms of t. We want d y d x.",
  "The chain rule says d y d t equals d y d x, times d x d t.",
  "Rearrange. d y d x is d y d t, divided by d x d t.",
  "So differentiate both equations with respect to t, and put y over x. Same order as the gradient. Rise over run.",
  "One condition. d x d t can't be zero, because you'd be dividing by it. We'll see what that means on a graph soon."], els=[
  (1, "pen", L(1, DT + " = " + DY + " × " + DX), "d y d t equals", ""),
  (2, "pen", '<div class="pen big2 gap">' + hl(DY + " = " + DT + " ÷ " + DX) + '</div>', "d y d x is d y", ""),
  (3, "up", '<div class="sm gap">y on top, x on the bottom: rise over run.</div>', "put y over x", ""),
  (4, "up", '<div class="sm">Needs dx/dt ≠ 0.</div>', "d x d t can't", ""),]))
SCENES.append(dict(padtop=10, label="Example 1 · a tangent", beats=[
  "Example one. x equals t squared plus one, y equals t cubed minus three t. Find the tangent at t equals two.",
  "Differentiate both. d x d t is two t. d y d t is three t squared minus three.",
  "So d y d x is three t squared minus three, over two t.",
  "At t equals two, that's twelve minus three, over four. The gradient is nine over four.",
  "We also need the point. x is four plus one, which is five. y is eight minus six, which is two.",
  "So y minus two equals nine quarters, times x minus five. Multiply by four and tidy up. Four y equals nine x minus thirty seven."], els=[
  (0, "pen", '<div class="pen">x = t² + 1, &nbsp;y = t³ − 3t, &nbsp;t = 2</div>', "x equals t", ""),
  (1, "pen", L(1, DX + " = 2t, &nbsp;" + DT + " = 3t² − 3", "wl s"), "d x d t is", ""),
  (2, "pen", L(2, DY + " = " + frac("3t² − 3", "2t"), "wl s"), "So d y d x", ""),
  (3, "pen", L(3, "t = 2: &nbsp;" + frac("12 − 3", "4") + " = " + hl("9/4"), "wl s"), "that's twelve", ""),
  (4, "pen", L(4, "point: (5, 2)", "wl s"), "x is four plus", ""),
  (5, "pen", L(5, "y − 2 = (9/4)(x − 5)", "wl s"), "So y minus two", ""),
  (5, "up", res("<b>4y = 9x − 37</b>", "res s"), "Four y equals", ""),]))
SCENES.append(dict(padtop=70, label="Example 2 · flat and vertical tangents", beats=[
  "Example two. Same curve. Where is the tangent horizontal, and where is it vertical?",
  "Horizontal means the top is zero, and the bottom isn't. Three t squared minus three is zero when t is one or negative one.",
  "At t equals one, the point is two, negative two. At t equals negative one, it's two, two.",
  "Vertical means the bottom is zero, and the top isn't. Two t is zero when t is zero, and the top is negative three there, so that's fine. That's the point one, zero.",
  "And here's the curve. It loops back and crosses itself. You can see the flat spots at the top and bottom of the loop, and the vertical tangent at the left end. That's what d x d t equals zero looks like."],
  right=argand("g1", 600, 600, (-1.2, 7), (-4.1, 4.1), axes=XY, curves=[(par(CX, CY, -2.2, 2.2), "blue"), ([(1.1, -2), (2.9, -2)], "maroon"), ([(1.1, 2), (2.9, 2)], "maroon"), ([(1, -0.9), (1, 0.9)], "maroon")], points=[(2, -2), (2, 2), (1, 0)],
    labels=[(2, -2.6, "(2, −2)", "middle"), (2, 2.35, "(2, 2)", "middle"), (1.25, 0.2, "(1, 0)", "start")]), right_beat=4, right_at="And here's the curve", els=[
  (0, "pen", P(DY + " = " + frac("3t² − 3", "2t"), "pen"), "Same curve", ""),
  (1, "pen", L(1, "horizontal: 3t² − 3 = 0 ⇒ t = ±1", "wl s"), "Three t squared", ""),
  (2, "up", res("(2, −2) and (2, 2)", "res s"), "the point is two", ""),
  (3, "pen", L(2, "vertical: 2t = 0 ⇒ t = 0", "wl s"), "Two t is zero", ""),
  (3, "up", res("(1, 0)", "res s"), "That's the point", ""),]))
SCENES.append(dict(padtop=20, label="Example 3 · a normal with trig", beats=[
  "Example three has trig in it. x equals four cos theta, y equals three sine theta. Find the normal at theta equals pi on four.",
  "d x d theta is negative four sine theta. d y d theta is three cos theta.",
  "So d y d x is three cos theta, over negative four sine theta.",
  "At pi on four, sine and cos are equal, so they cancel. The gradient of the tangent is negative three quarters.",
  "The normal is perpendicular, so flip it and change the sign. Four thirds.",
  "The point is four over root two, which is two root two, and three over root two, which is three root two on two.",
  "So y minus three root two on two equals four thirds, times x minus two root two. Multiply by six and rearrange. Eight x minus six y equals seven root two."],
  right=argand("g2", 560, 480, (-5, 5.4), (-4, 4.6), axes=XY, curves=[(circ(0, 0, 4, 0, 360, 3), "blue"), ([(2 * sqrt(2) - 2.2, 1.5 * sqrt(2) - 2.2 * 4 / 3), (2 * sqrt(2) + 1.6, 1.5 * sqrt(2) + 1.6 * 4 / 3)], "maroon")], points=[(2 * sqrt(2), 1.5 * sqrt(2))], labels=[(1.2, -1.2, "normal", "middle")]), right_beat=5, right_at="The point is", els=[
  (0, "pen", '<div class="pen">x = 4 cos θ, &nbsp;y = 3 sin θ, &nbsp;θ = π/4</div>', "x equals four", ""),
  (1, "pen", L(1, "dx/dθ = −4 sin θ, &nbsp;dy/dθ = 3 cos θ", "wl s"), "d x d theta is", ""),
  (2, "pen", L(2, DY + " = " + frac("3 cos θ", "−4 sin θ"), "wl s"), "So d y d x", ""),
  (3, "pen", L(3, "tangent: −3/4", "wl s"), "The gradient of the tangent", ""),
  (4, "pen", L(4, "normal: " + hl("4/3"), "wl s"), "Four thirds", ""),
  (5, "pen", L(5, "point (2√2, 3√2/2)", "wl s"), "The point is", ""),
  (6, "pen", L(6, "y − 3√2/2 = (4/3)(x − 2√2)", "wl s"), "So y minus three", ""),
  (6, "up", res("<b>8x − 6y = 7√2</b>", "res s"), "Eight x minus", ""),]))
SCENES.append(dict(padtop=70, label="Back to the hook", beats=[
  "Back to x equals two t, y equals t squared, at t equals three.",
  "d x d t is two. d y d t is two t.",
  "So d y d x is two t over two, which is just t. At t equals three, the gradient is three.",
  "Let's prove it. Get rid of t. t is x over two, so y is x squared over four, and its derivative is x over two.",
  "When t is three, x is six. Half of six is three. Same answer."],
  right=argand("g3", 500, 450, (-2.5, 9), (-2, 12), axes=XY, curves=[(par(lambda t: 2 * t, lambda t: t * t, -1.2, 3.4), "blue"), ([(2.7, -0.9), (6.9, 11.7)], "maroon")], points=[(6, 9)], labels=[(6.4, 8.6, "t = 3", "start")]), right_beat=2, right_at="the gradient is three", els=[
  (0, "pen", P("x = 2t, &nbsp;y = t²", "pen big2"), "x equals two", ""),
  (1, "pen", L(1, DX + " = 2, &nbsp;" + DT + " = 2t", "wl s"), "d x d t is", ""),
  (2, "pen", L(2, DY + " = " + frac("2t", "2") + " = t = " + hl("3"), "wl s"), "So d y d x", ""),
  (3, "pen", L(3, "check: y = x²/4, &nbsp;dy/dx = x/2", "wl s"), "so y is x squared", ""),
  (4, "up", res("x = 6: &nbsp;6/2 = 3"), "Half of six", ""),]))
SCENES.append(dict(padtop=80, label="Mistakes that cost marks", layout="mistakes", beats=[
  "Now, the mistakes that cost marks.",
  "Mistake one. Dividing the wrong way up. For x equals two t, y equals t squared, students write two over two t.",
  "That's d x d y. It's always y on top. Two t over two.",
  "Mistake two. Treating t as if it were x. At t equals three, students say the point is three, nine.",
  "t isn't a coordinate. Put it into both equations. x is six, y is nine. So the point is six, nine."], els=[
  (0, "up", '<div class="mid mr">Mistakes that cost marks</div>', None, ""),
  (1, "up", '<div class="mono gap">Mistake 1 · <span style="text-transform:none">x = 2t, y = t²</span></div>', None, ""),
  (1, "pen", bad("dy/dx = 2/(2t)"), "students write", ""),
  (2, "pen", good("dy/dx = (2t)/2 = t"), "Two t over two", ""),
  (3, "up", '<div class="mono gap">Mistake 2 · <span style="text-transform:none">the point at t = 3</span></div>', None, ""),
  (3, "pen", bad("(3, 9)"), "the point is three", ""),
  (4, "pen", good("(6, 9)"), "the point is six", ""),]))
SCENES.append(dict(padtop=0, label="Exam-style question", pause=1, beats=[
  "Here's an exam style question. A parabola has equations x equals four t, y equals two t squared. Part a. Show that the tangent at t equals p is y equals p x, minus two p squared. Part b. Find where the tangents at t equals one and t equals three meet.",
  "Pause the video and have a go first.",
  "Welcome back. d x d t is four, and d y d t is four t. So d y d x is t. At t equals p, the gradient is p.",
  "The point is four p, two p squared. So y minus two p squared equals p, times x minus four p.",
  "Expand. y equals p x, minus four p squared, plus two p squared. That's p x minus two p squared, as required.",
  "For part b, use it twice. When p is one, y equals x minus two. When p is three, y equals three x minus eighteen.",
  "Set them equal. x minus two equals three x minus eighteen. So two x is sixteen, and x is eight.",
  "Then y is six. The tangents meet at eight, six."],
  right=argand("g4", 440, 500, (-4, 14), (-3, 20), axes=XY, curves=[(par(lambda t: 4 * t, lambda t: 2 * t * t, -0.9, 3.1), "blue"), ([(0, -2), (13, 11)], "maroon"), ([(5.4, -1.8), (12.6, 19.8)], "maroon")], points=[(4, 2), (12, 18), (8, 6)], labels=[(8.6, 5.2, "(8, 6)", "start")]), right_beat=7, right_at="The tangents meet", els=[
  (0, "up", exam("x = 4t, y = 2t². (a) Show the tangent at t = p is y = px − 2p². (b) Where do the tangents at t = 1 and t = 3 meet?"), None, ""),
  (2, "pen", L(1, "dy/dx = 4t/4 = t, &nbsp;gradient p", "wl s"), "So d y d x", ""),
  (3, "pen", L(2, "y − 2p² = p(x − 4p)", "wl s"), "So y minus two", ""),
  (4, "pen", L(3, "y = px − 4p² + 2p²", "wl s"), "y equals p x", ""),
  (4, "up", res("(a) y = px − 2p²", "res s"), "That's p x", ""),
  (5, "pen", L(4, "y = x − 2, &nbsp;y = 3x − 18", "wl s"), "y equals x minus", ""),
  (6, "pen", L(5, "2x = 16 ⇒ x = 8", "wl s"), "So two x", ""),
  (7, "up", res("(b) <b>(8, 6)</b>", "res s"), "The tangents meet", ""),]))
SCENES.append(dict(padtop=130, label="Summary", layout="center", beats=[
  "So, differentiate both with respect to t, then put y over x. Top equals zero means a horizontal tangent. Bottom equals zero means a vertical one. That's as long as they're not both zero. And always turn t into a point before you write a line.",
  "Next up is volumes of solids of revolution.",
  SIGN], els=[
  (0, "up", '<div class="mid">' + hl("dy/dx = dy/dt ÷ dx/dt") + '</div>', None, ""),
  (0, "up", srow("dy/dt = 0", "horizontal tangent"), "Top equals zero", ""),
  (0, "up", srow("dx/dt = 0", "vertical tangent", "pn"), "Bottom equals zero", ""),
  (0, "up", srow("t → (x, y)", "find the point first", "mr"), "always turn t", ""),
  (1, "stamp", '<div class="tag gap">Next up: Volumes of revolution →</div>', None, ""),]))

YT = dict(title="Parametric Differentiation: The Gradient Is 3, Not 6",
    hook="How to differentiate parametric equations: find dy/dx from dy/dt and dx/dt, then use it for tangents, normals, and horizontal and vertical tangents, including curves with trig.",
    chapters=["The gradient trap", "dy/dx from dy/dt and dx/dt", "Example 1: equation of a tangent", "Example 2: horizontal and vertical tangents", "Example 3: a normal with trig",
              "Back to the opening question", "Common mistakes that cost marks", "Exam-style question: tangents to a parabola", "Summary"],
    covered=["Finding dy/dx for a parametric curve", "Equations of tangents and normals", "Horizontal and vertical tangents", "Curves given with sin and cos", "The tangent to a parabola at a general point"],
    assumes="the chain rule and parametric equations",
    problems=[(2, "Find the tangent to x = t² + 1, y = t³ − 3t at t = 2."), (3, "Where does that curve have horizontal and vertical tangents?"),
              (4, "Find the normal to x = 4 cos θ, y = 3 sin θ at θ = π/4."), (5, "Find the gradient of x = 2t, y = t² at t = 3."),
              (7, "Show the tangent to x = 4t, y = 2t² at t = p is y = px − 2p², and find where the tangents at t = 1 and t = 3 meet.")],
    tags=["parametric differentiation", "dy/dx parametric", "parametric equations tangent", "parametric normal", "vertical tangent", "horizontal tangent", "tangent to a parabola",
          "extension 1", "specialist maths", "calculus"],
    hashtags=["maths", "calculus", "parametricequations"])
THUMB = dict(title_a="PARAMETRIC", title_b="dy/dx", pen="x = 2t, y = t²",
    head='DIVIDE<br><span class="hlwrap">BY dx/dt<b></b></span>', stamp_big="3", stamp_small="at t = 3")
SHORTS = [dict(title="The gradient is 3, not 6", scenes=[0, 5], caption_hook="It's not six. Divide by dx/dt.")]
