"""Implicit differentiation (SCA01)."""
from math import sqrt, cos, pi
from lib import TICK, CROSS, hl, strike, frac, num, argand, circ

ID = "SCA01"
TITLE = "Implicit differentiation"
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

SCENES = []
XY = ("x", "y")
DY = frac("dy", "dx")
def oval(k):
    """x² + xy + y² = k, as a closed list of points."""
    m = sqrt(4 * k / 3); xs = [-m * cos(pi * i / 80) for i in range(81)]
    f = lambda x, s: (x, (-x + s * sqrt(max(0, 4 * k - 3 * x * x))) / 2)
    return [f(x, 1) for x in xs] + [f(x, -1) for x in reversed(xs)]
def folium():
    ts = [i / 100 for i in range(0, 101)]
    a = [(6 * t / (1 + t ** 3), 6 * t * t / (1 + t ** 3)) for t in ts]
    return a + [(y, x) for x, y in reversed(a)]
def tail():
    ts = [-0.49 * i / 60 for i in range(61)]
    a = [(6 * t / (1 + t ** 3), 6 * t * t / (1 + t ** 3)) for t in ts]
    return list(reversed(a)) + [(y, x) for x, y in a]

SCENES.append(dict(padtop=110, label="The hook", layout="center", beats=[
  "Here's a circle. x squared plus y squared equals twenty five. What's the gradient at the point three, negative four?",
  "Most students make y the subject. Now there's a square root, a plus or minus, and a messy chain rule.",
  "You can skip all of that. Differentiate it exactly as it is, and the answer drops out in two lines. It's called implicit differentiation."], els=[
  (0, "up", mono("Specialist · calculus"), None, ""),
  (0, "pen", P("x² + y² = 25"), "x squared plus", ""),
  (0, "up", '<div class="mid">Gradient at (3, −4)?</div>', "What's the gradient", ""),
  (1, "pen", '<div class="pen big2 gap">' + strike("y = ±√(25 − x²)") + '</div>', "a square root", ""),
  (2, "stamp", '<div class="tag gap">Don\'t rearrange.</div>', "exactly as it is", ""),]))
SCENES.append(dict(padtop=90, label="The idea", beats=[
  "It all comes from the chain rule, which you already know.",
  "To differentiate something squared, you get two times the something, times the derivative of the something. So for x squared plus one, all squared, it's two times the bracket, times two x.",
  "Now swap the bracket for y. y depends on x, we just don't have its formula. So the derivative of y squared is two y, times d y d x.",
  "That's the whole trick. Differentiate the y part as normal, then multiply by d y d x.",
  "And you don't do it for x terms, because the derivative of x with respect to x is just one."], els=[
  (0, "up", mono("Start from the chain rule"), None, ""),
  (1, "pen", L(1, frac("d", "dx") + " (x² + 1)² = 2(x² + 1) × 2x"), "for x squared plus one", ""),
  (2, "pen", L(2, frac("d", "dx") + " y² = 2y × " + DY), "the derivative of y squared", ""),
  (3, "up", '<div class="sm gap">y term: differentiate, then × dy/dx.</div>', "Differentiate the y part", ""),
  (4, "up", '<div class="sm">x term: differentiate as usual.</div>', "for x terms", ""),]))
SCENES.append(dict(padtop=70, label="The rules", beats=[
  "Here are the four pieces you'll meet, over and over.",
  "x terms. The derivative of x cubed is three x squared. Nothing new.",
  "y terms. The derivative of y cubed is three y squared, d y d x.",
  "Products. x times y needs the product rule. The derivative of x is one, times y. Plus x, times the derivative of y. So you get y plus x d y d x.",
  "And constants. The derivative of a number is zero. That includes the number on the right hand side."], els=[
  (0, "up", '<div class="mid">Four pieces</div>', None, ""),
  (1, "pen", L(1, "x³ &nbsp;→&nbsp; 3x²"), "three x squared", ""),
  (2, "pen", L(2, "y³ &nbsp;→&nbsp; 3y² " + DY), "three y squared", ""),
  (3, "pen", L(3, "xy &nbsp;→&nbsp; y + x " + DY), "So you get", ""),
  (4, "pen", L(4, "25 &nbsp;→&nbsp; 0"), "is zero", ""),]))
SCENES.append(dict(padtop=30, label="Example 1 · a tangent", beats=[
  "Example one. Find the tangent to the ellipse x squared plus four y squared equals eight, at the point two, one.",
  "Differentiate both sides, term by term. Two x, plus eight y d y d x, equals zero.",
  "Now make d y d x the subject. Take the two x across, and divide by eight y. d y d x is negative x, over four y.",
  "Notice the answer has both x and y in it. That's normal, so you need both coordinates.",
  "At two, one, that's negative two over four, which is negative one half.",
  "So the tangent is y minus one equals negative one half, times x minus two. That tidies up to y equals negative one half x, plus two."],
  right=argand("a1", 600, 500, (-3.6, 4.6), (-2.4, 3.4), axes=XY, curves=[(circ(0, 0, 2 * sqrt(2), 0, 360, sqrt(2)), "blue"), ([(-2, 3), (4.4, -0.2)], "maroon")], points=[(2, 1)], labels=[(2.2, 1.25, "(2, 1)", "start")]), right_beat=0, right_at="the ellipse", els=[
  (0, "up", mono("Example 1 · tangent at (2, 1)"), None, ""),
  (0, "pen", P("x² + 4y² = 8", "pen big2"), "x squared plus", ""),
  (1, "pen", L(1, "2x + 8y " + DY + " = 0", "wl s"), "Two x, plus", ""),
  (2, "pen", L(2, DY + " = " + frac("−x", "4y"), "wl s"), "d y d x is", ""),
  (4, "pen", L(3, "at (2, 1): −2/4 = −1/2", "wl s"), "negative two over", ""),
  (5, "pen", L(4, "y − 1 = −1/2 (x − 2)", "wl s"), "y minus one", ""),
  (5, "up", res("<b>y = −x/2 + 2</b>"), "That tidies up", ""),]))
SCENES.append(dict(padtop=30, label="Example 2 · with a product", beats=[
  "Example two has a product in it. x squared, plus x y, plus y squared, equals twelve. Find the gradient at two, two.",
  "x squared gives two x. The x y gives y plus x d y d x. And y squared gives two y d y d x. All of that equals zero.",
  "Now collect the d y d x terms on one side, and move everything else to the other.",
  "Factorise. d y d x, times x plus two y, equals negative, all of two x plus y.",
  "Then divide. d y d x is negative, all of two x plus y, over x plus two y.",
  "At two, two, that's negative six over six. The gradient is negative one."],
  right=argand("a2", 500, 500, (-5, 5), (-5, 5), axes=XY, curves=[(oval(12), "blue"), ([(-0.2, 4.2), (4.2, -0.2)], "maroon")], points=[(2, 2)], labels=[(2.3, 2.4, "(2, 2)", "start")]), right_beat=5, right_at="The gradient is", els=[
  (0, "up", mono("Example 2 · gradient at (2, 2)"), None, ""),
  (0, "pen", P("x² + xy + y² = 12", "pen big2"), "x squared, plus", ""),
  (1, "pen", L(1, "2x + (y + x " + DY + ") + 2y " + DY + " = 0", "wl s"), "x squared gives", ""),
  (2, "pen", L(2, "x dy/dx + 2y dy/dx = −2x − y", "wl s"), "collect the", ""),
  (3, "pen", L(3, "dy/dx (x + 2y) = −(2x + y)", "wl s"), "d y d x, times", ""),
  (4, "pen", L(4, DY + " = −" + frac("2x + y", "x + 2y"), "wl s"), "d y d x is", ""),
  (5, "up", res("at (2, 2): −6/6 = <b>−1</b>"), "negative six over", ""),]))
SCENES.append(dict(padtop=60, label="Example 3 · flat tangents", beats=[
  "Example three. Same curve. Where is the tangent horizontal?",
  "Horizontal means d y d x is zero. A fraction is zero when its top is zero. So two x plus y equals zero, and y is negative two x.",
  "Those points also have to be on the curve. So substitute into the original equation. x squared, minus two x squared, plus four x squared, equals twelve.",
  "That's three x squared equals twelve, so x is two or negative two.",
  "With y equal to negative two x, the points are two, negative four, and negative two, four. The bottom of the fraction isn't zero at either one, so they both work."],
  right=argand("a3", 560, 560, (-5.2, 5.2), (-5.2, 5.2), axes=XY, curves=[(oval(12), "blue"), ([(-4.4, 4), (0.6, 4)], "maroon"), ([(-0.6, -4), (4.4, -4)], "maroon")], points=[(2, -4), (-2, 4)], labels=[(-2, 4.45, "(−2, 4)", "middle"), (2, -4.75, "(2, −4)", "middle")]), right_beat=4, right_at="the points are", els=[
  (0, "up", mono("Example 3 · where is the tangent horizontal?"), None, ""),
  (0, "pen", P("x² + xy + y² = 12", "pen big2"), "Same curve", ""),
  (1, "pen", L(1, "2x + y = 0 ⇒ y = −2x"), "So two x plus y", ""),
  (2, "pen", L(2, "x² − 2x² + 4x² = 12"), "x squared, minus", ""),
  (3, "pen", L(3, "3x² = 12 ⇒ x = ±2"), None, ""),
  (4, "up", res("<b>(2, −4)</b> and <b>(−2, 4)</b>"), "the points are", ""),]))
SCENES.append(dict(padtop=70, label="Back to the hook", beats=[
  "Back to the circle. x squared plus y squared equals twenty five, at the point three, negative four.",
  "Differentiate each term. Two x, plus two y d y d x, equals zero.",
  "So d y d x equals negative x over y.",
  "Put in three and negative four. Negative three over negative four is three quarters. Positive, just like the picture.",
  "And here's a free check. The radius to that point has gradient negative four thirds. Three quarters times negative four thirds is negative one. So the tangent is perpendicular to the radius, exactly as it should be."],
  right=argand("a4", 600, 600, (-6.2, 8.2), (-7.6, 6.8), axes=XY, curves=[(circ(0, 0, 5), "blue"), ([(0, 0), (3, -4)], "ink"), ([(-1, -7), (8, -0.25)], "maroon")], points=[(3, -4)], labels=[(3.4, -4.9, "(3, −4)", "start")]), right_beat=3, right_at="just like the picture", els=[
  (0, "pen", P("x² + y² = 25", "pen big2"), "x squared plus", ""),
  (1, "pen", L(1, "2x + 2y " + DY + " = 0"), "Two x, plus", ""),
  (2, "pen", L(2, DY + " = −" + frac("x", "y")), "negative x over", ""),
  (3, "pen", L(3, "at (3, −4): −3/(−4) = " + hl("3/4")), "Negative three over", ""),
  (4, "up", res("3/4 × (−4/3) = −1, perpendicular", "res novert"), "Three quarters times", ""),]))
SCENES.append(dict(padtop=60, label="Mistakes that cost marks", layout="mistakes", beats=[
  "Now, the mistakes that cost marks.",
  "Mistake one. Forgetting the d y d x. Students write that the derivative of y squared is two y.",
  "That would be right if you were differentiating with respect to y. You're not. Every time you differentiate a y term, d y d x comes along with it.",
  "Mistake two. Leaving the constant alone. Students write two x plus two y d y d x equals twenty five.",
  "You have to differentiate both sides. The derivative of twenty five is zero."], els=[
  (0, "up", '<div class="mid mr">Mistakes that cost marks</div>', None, ""),
  (1, "up", mono("Mistake 1 · missing dy/dx", "mono gap"), None, ""),
  (1, "pen", bad("y² → 2y"), "Students write", ""),
  (2, "pen", good("y² → 2y dy/dx"), "comes along with it", ""),
  (3, "up", mono("Mistake 2 · the right hand side", "mono gap"), None, ""),
  (3, "pen", bad("2x + 2y dy/dx = 25"), "Students write", ""),
  (4, "pen", good("2x + 2y dy/dx = 0"), "is zero", ""),]))
SCENES.append(dict(padtop=0, label="Exam-style question", pause=1, beats=[
  "Here's an exam style question. The curve x cubed plus y cubed equals six x y passes through the point three, three. Find the equation of the tangent there.",
  "Pause the video and have a go first.",
  "Welcome back. You can't make y the subject here in any sensible way, so implicit differentiation is the way in.",
  "The left side gives three x squared, plus three y squared d y d x. On the right, use the product rule. Six y, plus six x d y d x.",
  "You could rearrange now. But we only want the gradient at one point, so put the numbers in straight away. With x and y both three, it's twenty seven, plus twenty seven d y d x, equals eighteen, plus eighteen d y d x.",
  "So nine d y d x equals negative nine, and the gradient is negative one.",
  "Now the tangent. y minus three equals negative one, times x minus three. So y equals negative x plus six.",
  "Quick check. The curve is symmetrical in x and y, so at a point on the line y equals x, a gradient of negative one is exactly what we'd expect."],
  right=argand("a5", 500, 470, (-3.4, 5.4), (-3.4, 5.0), axes=XY, curves=[(folium(), "blue"), (tail(), "blue"), ([(1.1, 4.9), (5.3, 0.7)], "maroon")], points=[(3, 3)], labels=[(3.3, 3.3, "(3, 3)", "start")]), right_beat=6, right_at="So y equals", els=[
  (0, "up", exam("Find the equation of the tangent to x³ + y³ = 6xy at the point (3, 3)."), None, ""),
  (3, "pen", L(1, "3x² + 3y² " + DY + " = 6y + 6x " + DY, "wl s"), "three x squared", ""),
  (4, "pen", L(2, "27 + 27 " + DY + " = 18 + 18 " + DY, "wl s"), "it's twenty seven", ""),
  (5, "pen", L(3, "9 " + DY + " = −9 ⇒ " + DY + " = −1", "wl s"), None, ""),
  (6, "pen", L(4, "y − 3 = −1(x − 3)", "wl s"), "y minus three", ""),
  (6, "up", res("<b>y = −x + 6</b>", "res s"), "So y equals", ""),]))
SCENES.append(dict(padtop=130, label="Summary", layout="center", beats=[
  "So, implicit differentiation in three steps. Differentiate every term, and put a d y d x on each y. Collect the d y d x terms and factorise. Then divide, and substitute the point.",
  "Next up is derivatives of inverse trig functions, and this is exactly the trick that finds them.",
  SIGN], els=[
  (0, "up", '<div class="big">' + hl("y² → 2y dy/dx") + '</div>', None, ""),
  (0, "up", srow("1", "differentiate every term"), "Differentiate every", ""),
  (0, "up", srow("2", "collect dy/dx, factorise", "pn"), "Collect the", ""),
  (0, "up", srow("3", "divide, then substitute", "mr"), "Then divide", ""),
  (1, "stamp", '<div class="tag gap">Next up: Derivatives of inverse trig functions →</div>', None, ""),]))

YT = dict(title="Implicit Differentiation: 3 Steps to dy/dx",
    hook="How to do implicit differentiation: find dy/dx when y is not the subject, then use it for gradients, tangents and horizontal tangents on circles, ellipses and other implicit curves.",
    chapters=["The circle question", "Why dy/dx appears", "The four rules", "Example 1: tangent to an ellipse", "Example 2: with the product rule",
              "Example 3: horizontal tangents", "Back to the circle", "Common mistakes that cost marks", "Exam-style tangent question", "Summary"],
    covered=["Why the derivative of y² is 2y dy/dx", "Using the product rule on xy terms", "Tangents to circles, ellipses and other implicit curves",
             "Finding points where the tangent is horizontal", "The dy/dx and constant mistakes that lose marks"],
    assumes="the chain rule and the product rule",
    problems=[(3, "Find the tangent to x² + 4y² = 8 at (2, 1)."), (4, "Find the gradient of x² + xy + y² = 12 at (2, 2)."),
              (5, "Where does x² + xy + y² = 12 have a horizontal tangent?"), (6, "Find the gradient of x² + y² = 25 at (3, −4)."),
              (8, "Find the tangent to x³ + y³ = 6xy at (3, 3).")],
    tags=["implicit differentiation", "how to do implicit differentiation", "dy/dx", "tangent to a circle calculus", "tangent to an ellipse", "chain rule",
          "product rule", "horizontal tangent", "specialist maths", "calculus"],
    hashtags=["maths", "calculus", "specialistmaths"])
THUMB = dict(title_a="IMPLICIT", title_b="DIFF", pen="x² + y² = 25",
    head='DON\'T<br><span class="strike">REARRANGE<b></b></span>', stamp_big="dy/dx", stamp_small="every y")
SHORTS = [dict(title="Don't make y the subject. Do this", scenes=[0, 6], caption_hook="Don't make y the subject.")]
