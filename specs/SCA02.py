"""Derivatives of inverse trig functions (SCA02)."""
from math import asin, acos, atan, pi
from lib import graph, TICK, CROSS, hl, strike, frac, num

ID = "SCA02"
TITLE = "Derivatives of inverse trig"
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
DY = frac("dy", "dx")
def cbrt_inv(x):
    """y with y³ + y = x (bisection)."""
    lo, hi = -5.0, 5.0
    for _ in range(60):
        m = (lo + hi) / 2
        lo, hi = (m, hi) if m ** 3 + m < x else (lo, m)
    return lo

SCENES.append(dict(padtop=110, label="The hook", layout="center", beats=[
  "Differentiate inverse sine of three x.",
  "The answer I'd bet on seeing is one, over the square root of one minus three x squared. It looks right, but there are two mistakes in it.",
  "By the end of this video you'll spot both of them straight away, and you'll know where these derivatives come from. No blind memorising."], els=[
  (0, "up", mono("Specialist · calculus"), None, ""),
  (0, "pen", P("y = sin⁻¹(3x)"), "inverse sine", ""),
  (1, "pen", '<div class="pen big2 gap">' + strike("dy/dx = 1/√(1 − 3x²)") + '</div>', "one, over the square root", ""),
  (2, "stamp", '<div class="tag gap">Two mistakes. See them?</div>', "spot both", ""),]))
SCENES.append(dict(padtop=30, label="Where it comes from", beats=[
  "Start with y equals inverse sine of x. We don't know how to differentiate that yet.",
  "But flip it around. x equals sine y. That one we can do.",
  "Differentiate x with respect to y, and you get cos y. Then d y d x is one over that. One over cos y.",
  "We want the answer in terms of x. Sine squared plus cos squared is one, so cos y is the square root of one minus sine squared y. And sine y is just x.",
  "Why the positive root? Because inverse sine only gives angles from negative pi on two to pi on two, and cos is never negative there.",
  "So the derivative of inverse sine of x is one over the square root of one minus x squared. The trig has vanished. It works for x strictly between negative one and one."],
  right=graph("g1", 560, 560, (-1.4, 1.4), (-1.9, 1.9), [(asin, "blue")], points=[(-1, -pi / 2), (1, pi / 2)], labels=[(-1, "−1"), (1, "1")]), right_beat=4, right_at="inverse sine only gives", els=[
  (0, "pen", P("y = sin⁻¹x", "pen big2"), "inverse sine", ""),
  (1, "pen", L(1, "x = sin y", "wl s"), "x equals", ""),
  (2, "pen", L(2, frac("dx", "dy") + " = cos y &nbsp;⇒&nbsp; " + DY + " = " + frac("1", "cos y"), "wl s"), "you get cos", ""),
  (3, "pen", L(3, "cos y = √(1 − sin²y) = √(1 − x²)", "wl s"), "so cos y", ""),
  (4, "up", '<div class="sm">y in [−π/2, π/2], so cos y ≥ 0</div>', "Because", ""),
  (5, "pen", L(4, DY + " = " + hl("1/√(1 − x²)"), "wl s"), "one over the square root", ""),]))
SCENES.append(dict(padtop=50, label="The three results", layout="cards", beats=[
  "The same flip works for all three.",
  "Inverse sine gives one over the square root of one minus x squared. The graph always goes up, so the derivative is positive.",
  "Inverse cos gives exactly the same thing, with a minus sign. Its graph always goes down.",
  "For inverse tan, x equals tan y, and that differentiates to sec squared y, which is one plus tan squared y. So you get one over, one plus x squared. No square root this time, and it works for every real x.",
  "So one picture helps with the sign. Going up is positive, going down is negative."], els=[
  (0, "up", '<div class="mid">Three derivatives</div>', None, ""),
  (1, "card", card("sin⁻¹x", graph("g2", 470, 300, (-1.8, 1.8), (-1.9, 1.9), [(asin, "ink")]), '1/√(1 − x²)'), None, ""),
  (2, "card", card("cos⁻¹x", graph("g3", 470, 300, (-1.8, 1.8), (-0.5, 3.4), [(acos, "maroon")]), '−1/√(1 − x²)', "mr"), None, ""),
  (3, "card", card("tan⁻¹x", graph("g4", 470, 300, (-5, 5), (-1.9, 1.9), [(atan, "blue")]), '1/(1 + x²)', "pn"), None, ""),
  (4, "up", '<div class="sm">Rising graph: ' + hl("positive") + '. &nbsp;Falling graph: ' + hl("negative") + '.</div>', "Going up", ""),]))
SCENES.append(dict(padtop=50, label="Example 1 · chain rule", beats=[
  "Example one. Differentiate inverse tan of x over two.",
  "It's a function inside a function, so use the chain rule. Let u be x over two. The derivative of u is one half.",
  "The derivative of inverse tan of u is one over, one plus u squared. Then multiply by one half.",
  "Put u back, and square the whole of it. x over two, squared, is x squared over four.",
  "Now tidy up. Two times, one plus x squared over four, is two plus x squared over two. Double the top and bottom, and you get two over, four plus x squared.",
  "In general, the derivative of inverse tan of x over a is a over, a squared plus x squared. And for inverse sine of x over a, with a positive, it's one over the square root of a squared minus x squared. Check your formula sheet, because it may give you these."], els=[
  (0, "pen", P("y = tan⁻¹(x/2)", "pen big2"), "inverse tan", ""),
  (1, "pen", L(1, "u = x/2, &nbsp;du/dx = 1/2", "wl s"), "Let u be", ""),
  (2, "pen", L(2, DY + " = " + frac("1", "1 + u²") + " × " + frac("1", "2"), "wl s"), "one over, one plus", ""),
  (3, "pen", L(3, "= " + frac("1", "2(1 + x²/4)") + " = " + frac("1", "2 + x²/2"), "wl s"), "x over two, squared", ""),
  (4, "up", res("= 2/(4 + x²)", "res s"), "two over, four", ""),
  (5, "up", '<div class="sm">tan⁻¹(x/a) → ' + hl("a/(a² + x²)") + '</div>', "a over, a squared", ""),
  (5, "up", '<div class="sm">sin⁻¹(x/a) → ' + hl("1/√(a² − x²)") + ', &nbsp;a &gt; 0</div>', "one over the square root", ""),]))
SCENES.append(dict(padtop=70, label="Example 2 · product rule", beats=[
  "Example two. y equals x times inverse cos of x. Find the exact gradient at x equals one half.",
  "It's a product. The derivative of x is one, times inverse cos of x. Plus x, times the derivative of inverse cos, which is negative.",
  "So d y d x is inverse cos of x, minus x over the square root of one minus x squared.",
  "Now put in one half. Inverse cos of one half is pi on three.",
  "The square root of one minus a quarter is root three over two. One half divided by that is one over root three.",
  "So the exact gradient is pi on three, minus one over root three. That's about zero point four seven."], els=[
  (0, "up", mono("Example 2 · exact gradient at x = 1/2"), None, ""),
  (0, "pen", P("y = x cos⁻¹x", "pen big2"), "y equals", ""),
  (1, "pen", L(1, DY + " = 1 × cos⁻¹x + x × " + frac("−1", "√(1 − x²)"), "wl s"), "The derivative of x", ""),
  (2, "pen", L(2, "= cos⁻¹x − " + frac("x", "√(1 − x²)"), "wl s"), "inverse cos of x, minus", ""),
  (3, "pen", L(3, "cos⁻¹(1/2) = π/3", "wl s"), "Inverse cos of one half", ""),
  (4, "pen", L(4, "(1/2) ÷ (√3/2) = 1/√3", "wl s"), "One half divided", ""),
  (5, "up", res("π/3 − 1/√3 ≈ 0.47", "res s"), "pi on three, minus", ""),]))
SCENES.append(dict(padtop=30, label="Example 3 · any inverse", beats=[
  "Example three. That flip isn't only for trig. It works for any inverse function.",
  "Say f of x equals x cubed plus x. Find the derivative of its inverse at ten.",
  "You can't easily find a formula for the inverse. You don't need one.",
  "Let y be the inverse of f, at x. Then x equals y cubed plus y. So d x d y is three y squared plus one, and d y d x is one over that.",
  "Now find y when x is ten. y cubed plus y equals ten. Two works, because eight plus two is ten. And f is always increasing, so it's the only one.",
  "Put in y equals two. Three times four, plus one, is thirteen. So the derivative is one over thirteen.",
  "The classic slip is to put ten into f dash. Use the y value, two, not ten."],
  right=graph("g5", 560, 460, (-1, 14), (-0.6, 3), [(cbrt_inv, "blue"), (lambda x: 2 + (x - 10) / 13, "maroon")], points=[(10, 2)], labels=[(10, "10")]), right_beat=5, right_at="one over thirteen", els=[
  (0, "up", mono("Example 3 · derivative of an inverse"), None, ""),
  (1, "pen", P("f(x) = x³ + x", "pen big2"), "f of x", ""),
  (1, "up", '<div class="sm">Find the derivative of f⁻¹ at x = 10.</div>', "Find the derivative", ""),
  (3, "pen", L(1, "y = f⁻¹(x) &nbsp;⇒&nbsp; x = y³ + y", "wl s"), "Then x equals", ""),
  (3, "pen", L(2, frac("dx", "dy") + " = 3y² + 1 &nbsp;⇒&nbsp; " + DY + " = " + frac("1", "3y² + 1"), "wl s"), "So d x d y", ""),
  (4, "pen", L(3, "y³ + y = 10 ⇒ y = 2", "wl s"), "y cubed plus y equals ten", ""),
  (5, "pen", L(4, "3(2)² + 1 = 13", "wl s"), "Three times four", ""),
  (5, "up", res("derivative = <b>1/13</b>", "res s"), "one over thirteen", ""),]))
SCENES.append(dict(padtop=90, label="Back to the hook", beats=[
  "Back to inverse sine of three x. Let u be three x.",
  "First mistake. The chain rule. The derivative of three x is three, and that has to go on top.",
  "Second mistake. The square. It's u squared, so you square all of three x. That gives nine x squared, not three x squared.",
  "So the derivative is three, over the square root of one minus nine x squared.",
  "And it needs three x between negative one and one, so x is strictly between negative one third and one third."], els=[
  (0, "pen", P("y = sin⁻¹(3x)", "pen big2"), "inverse sine", ""),
  (1, "pen", L(1, "u = 3x, &nbsp;du/dx = " + hl("3")), "The derivative of", ""),
  (2, "pen", L(2, "u² = (3x)² = " + hl("9x²")), "nine x squared", ""),
  (3, "pen", L(3, DY + " = " + frac("3", "√(1 − 9x²)")), "three, over", ""),
  (4, "up", res("valid for −1/3 &lt; x &lt; 1/3"), "strictly between", ""),]))
SCENES.append(dict(padtop=80, label="Mistakes that cost marks", layout="mistakes", beats=[
  "Now, two more mistakes that cost marks.",
  "Mistake one. Losing the minus sign on inverse cos. For inverse cos of five x, students write five over the square root of one minus twenty five x squared.",
  "Inverse cos always goes down, so for five x the derivative has to be negative. Negative five, over the square root of one minus twenty five x squared.",
  "Mistake two. Treating the negative one as a power, and differentiating one over sine x instead.",
  "Inverse sine is not one over sine. Its derivative has no trig in it at all. If you've got cos and sine in your answer here, go back and check."], els=[
  (0, "up", '<div class="mid mr">Mistakes that cost marks</div>', None, ""),
  (1, "up", mono("Mistake 1 · the minus on inverse cos", "mono gap"), None, ""),
  (1, "pen", bad("cos⁻¹(5x) → 5/√(1 − 25x²)"), "students write", ""),
  (2, "pen", good("cos⁻¹(5x) → −5/√(1 − 25x²)"), "Negative five", ""),
  (3, "up", mono("Mistake 2 · inverse is not a power", "mono gap"), None, ""),
  (3, "pen", bad("sin⁻¹x → −cos x/sin²x"), "differentiating one", ""),
  (4, "pen", good("sin⁻¹x → 1/√(1 − x²)"), "Its derivative has", ""),]))
SCENES.append(dict(padtop=0, label="Exam-style question", pause=1, beats=[
  "Here's an exam style question. Find the equation of the tangent to y equals inverse tan of two x, at the point where x equals one half.",
  "Pause the video and have a go first.",
  "Welcome back. First, the point. Inverse tan of two times a half is inverse tan of one, which is pi on four.",
  "Next, the derivative. By the chain rule it's two over, one plus four x squared.",
  "At x equals one half, four x squared is one. So the gradient is two over two, which is one.",
  "Now the line. y minus pi on four, equals one times, x minus one half.",
  "So y equals x, minus one half, plus pi on four. Leave it exact, because a decimal could cost you the mark."],
  right=graph("g6", 560, 460, (-1.6, 1.9), (-1.7, 1.9), [(lambda x: atan(2 * x), "blue"), (lambda x: x - 0.5 + pi / 4, "maroon")], points=[(0.5, pi / 4)], labels=[(0.5, "1/2")]), right_beat=5, right_at="Now the line", els=[
  (0, "up", exam("Find the equation of the tangent to y = tan⁻¹(2x) at x = 1/2."), None, ""),
  (2, "pen", L(1, "y = tan⁻¹(1) = π/4", "wl s"), "inverse tan of one", ""),
  (3, "pen", L(2, DY + " = " + frac("2", "1 + 4x²"), "wl s"), "two over, one", ""),
  (4, "pen", L(3, "at x = 1/2: 2/(1 + 1) = 1", "wl s"), "the gradient is", ""),
  (5, "pen", L(4, "y − π/4 = 1(x − 1/2)", "wl s"), "y minus pi", ""),
  (6, "up", res("<b>y = x − 1/2 + π/4</b>", "res s"), "So y equals", ""),]))
SCENES.append(dict(padtop=110, label="Summary", layout="center", beats=[
  "So, three derivatives. Inverse sine gives one over the square root of one minus x squared. Inverse cos is the same with a minus. Inverse tan gives one over, one plus x squared. Then square the whole inside, and multiply by its derivative.",
  "Next up is integration by substitution, which is the chain rule run backwards.",
  SIGN], els=[
  (0, "up", '<div class="mid">Three derivatives</div>', None, ""),
  (0, "up", srow("sin⁻¹x", "1/√(1 − x²)"), "Inverse sine", ""),
  (0, "up", srow("cos⁻¹x", "−1/√(1 − x²)", "mr"), "Inverse cos", ""),
  (0, "up", srow("tan⁻¹x", "1/(1 + x²)", "pn"), "Inverse tan", ""),
  (0, "up", '<div class="sm gap">' + hl("Square the whole inside, × its derivative.") + '</div>', "Then square", ""),
  (1, "stamp", '<div class="tag gap">Next up: Integration by substitution →</div>', None, ""),]))

YT = dict(title="Derivatives of Inverse Trig: 2 Mistakes to Avoid",
    hook="How to differentiate inverse trig functions: the derivatives of sin⁻¹x, cos⁻¹x and tan⁻¹x, where they come from, and how to use them with the chain rule, the product rule and tangents.",
    chapters=["Spot the two mistakes", "Where the derivative comes from", "The three derivatives", "Example 1: chain rule with tan⁻¹(x/2)",
              "Example 2: product rule, exact gradient", "Example 3: derivative of any inverse function", "Back to sin⁻¹(3x)",
              "Common mistakes that cost marks", "Exam-style tangent question", "Summary"],
    covered=["Deriving the derivative of sin⁻¹x from x = sin y", "The derivatives of sin⁻¹x, cos⁻¹x and tan⁻¹x", "Using the chain rule and the product rule with inverse trig",
             "The derivative of an inverse function using dy/dx = 1 ÷ (dx/dy)", "Tangents and exact values"],
    assumes="the chain rule and inverse trig functions",
    problems=[(3, "Differentiate tan⁻¹(x/2)."), (4, "Find the exact gradient of y = x cos⁻¹x at x = 1/2."),
              (5, "If f(x) = x³ + x, find the derivative of f⁻¹ at x = 10."), (6, "Differentiate sin⁻¹(3x)."),
              (8, "Find the tangent to y = tan⁻¹(2x) at x = 1/2.")],
    tags=["derivatives of inverse trig functions", "derivative of arcsin", "derivative of arccos", "derivative of arctan", "inverse trig differentiation",
          "derivative of an inverse function", "chain rule", "specialist maths", "extension 1", "calculus"],
    hashtags=["maths", "calculus", "specialistmaths"])
THUMB = dict(title_a="INVERSE TRIG", title_b="d/dx", pen="y = sin⁻¹(3x)",
    head='SPOT<br><span class="hlwrap">BOTH<b></b></span>', stamp_big="9x²", stamp_small="not 3x²")
SHORTS = [dict(title="Two mistakes in one derivative", scenes=[0, 6], caption_hook="There are two mistakes here.")]
