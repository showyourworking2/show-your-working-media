"""The derivative from first principles (CAL02)."""
from math import sin, cos, pi, log, log2, exp, sqrt
from lib import graph, argand, circ, TICK, CROSS, hl, strike, frac, num

ID = "CAL02"
TITLE = "First principles"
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
LIM = 'lim<sub>h→0</sub> '
SQ = lambda x: x * x
SCENES.append(dict(padtop=100, label="The hook", layout="center", beats=[
  "To find a gradient, you need two points. Rise over run. So how do you find the gradient of a curve at one single point?",
  "Try it. With one point, the rise is zero and the run is zero. You get zero over zero, which means nothing.",
  "Calculus gets around that with one clever trick. You use two points, then slide them together. That's called first principles."], els=[
  (0, "up", mono("Calculus · first principles"), None, ""),
  (0, "up", '<div class="mid">Gradient at one point?</div>', "how do you find", ""),
  (1, "pen", P(frac("rise", "run") + " = " + frac("0", "0")), "You get zero over", ""),
  (2, "stamp", '<div class="tag gap">Slide two points together</div>', "then slide them", ""),]))
SCENES.append(dict(padtop=50, label="The idea", beats=[
  "Take a point P on the curve, at x. Its height is f of x. Now take a second point, Q, a little further along, at x plus h. Its height is f of x plus h.",
  "The line through P and Q is a secant. Its rise is f of x plus h, minus f of x. Its run is h.",
  "Now shrink h. Q slides down the curve towards P, and the secant turns into the tangent.",
  "So the gradient of the curve is the limit of that fraction, as h goes to zero. That's the derivative, f dash of x.",
  "And here's why it works. h gets as close to zero as you like, but it never equals zero. So you're allowed to divide by it, and cancel it."],
  right=argand("g1", 560, 560, (-0.6, 3), (-0.6, 5), curves=[(cv(SQ, -0.6, 2.2), "blue"), (ln(1, 1, 3, 0.6, 2.25), "maroon")], dashed=[(ln(1, 1, 2, 0.35, 2.6), "ink")], points=[(1, 1), (2, 4)],
      labels=[(1.12, 0.65, "P", "start"), (2.12, 3.8, "Q", "start"), (2.0, 2.35, "tangent", "start"), (1.75, 3.9, "secant", "end")], axes=("x", "y")), right_beat=0, right_at="Take a point", els=[
  (0, "pen", L(1, "P(x, f(x)), &nbsp;Q(x + h, f(x + h))", "wl s"), "Now take a second", ""),
  (1, "pen", L(2, "secant: " + frac("f(x + h) − f(x)", "h"), "wl s"), "Its rise is", ""),
  (3, "up", res("f′(x) = " + LIM + frac("f(x + h) − f(x)", "h")), "So the gradient", ""),
  (4, "up", '<div class="sm gap">h → 0, but h ≠ 0, so you can cancel it.</div>', "it never equals", ""),]))
SCENES.append(dict(padtop=50, label="Example 1 · a quadratic", beats=[
  "Example one. Differentiate f of x equals x squared plus five x, from first principles.",
  "Step one. Find f of x plus h. Put x plus h everywhere there's an x. So it's x plus h, all squared, plus five lots of x plus h.",
  "Expand. x squared, plus two x h, plus h squared, plus five x, plus five h.",
  "Step two. Take away f of x. The x squared goes, and the five x goes. Every term that's left has an h in it. If yours doesn't, check your expanding.",
  "Step three. Divide by h. You get two x, plus h, plus five.",
  "Now let h go to zero. f dash of x is two x plus five."], els=[
  (0, "pen", '<div class="pen big2">f(x) = x² + 5x</div>', "f of x equals", ""),
  (1, "pen", L(1, "f(x + h) = (x + h)² + 5(x + h)", "wl s"), "So it's x plus", ""),
  (2, "pen", '<div class="wl s"><span class="pen">= x² + 2xh + h² + 5x + 5h</span></div>', "x squared, plus two", ""),
  (3, "pen", L(2, "f(x + h) − f(x) = 2xh + h² + 5h", "wl s"), "Every term that", ""),
  (4, "pen", L(3, "÷ h: &nbsp;2x + h + 5", "wl s"), "You get two x", ""),
  (5, "up", res("f′(x) = " + LIM + "(2x + h + 5) = <b>2x + 5</b>"), "f dash of x is", ""),]))
SCENES.append(dict(padtop=40, label="Example 2 · one over x", beats=[
  "Example two. f of x equals one over x, where x isn't zero.",
  "f of x plus h is one over x plus h. So we need one over x plus h, minus one over x.",
  "Use a common denominator, x times x plus h. The top is x, minus x plus h in brackets. That's just negative h.",
  "Now divide by h. The h on the top cancels. That leaves negative one, over x times x plus h.",
  "Let h go to zero. The bottom becomes x times x. So f dash of x is negative one over x squared."], els=[
  (0, "pen", '<div class="pen big2">f(x) = 1/x, &nbsp;x ≠ 0</div>', "one over x, where", ""),
  (1, "pen", L(1, frac("1", "x + h") + " − " + frac("1", "x"), "wl s"), "So we need one", ""),
  (2, "pen", L(2, "= " + frac("x − (x + h)", "x(x + h)") + " = " + frac("−h", "x(x + h)"), "wl s"), "The top is x", ""),
  (3, "pen", L(3, "÷ h: &nbsp;" + frac("−1", "x(x + h)"), "wl s"), "That leaves negative", ""),
  (4, "up", res("f′(x) = " + LIM + frac("−1", "x(x + h)") + " = −1/x²"), "So f dash of x", ""),]))
SCENES.append(dict(padtop=60, label="Example 3 · when you can't do the algebra", beats=[
  "Sometimes you can't do the algebra. Example three. Estimate the gradient of two to the x, at x equals zero.",
  "You could take h as zero point zero one, and just work out the fraction. Two to the zero point zero one, minus two to the zero, which is one, all over zero point zero one. You get about zero point six nine five six.",
  "There's a better way. Go h to the right, and h to the left. Take the difference of the heights, and divide by two h. That's called the central difference.",
  "Two to the zero point zero one, minus two to the negative zero point zero one, over zero point zero two. That's zero point six nine three two.",
  "The true answer is the natural log of two, which is zero point six nine three one. So with the same h, the central difference is much closer."], els=[
  (0, "pen", '<div class="pen">f(x) = ' + pw("2", "x") + ', &nbsp;gradient at x = 0</div>', "Estimate the gradient", ""),
  (1, "pen", L(1, frac(pw("2", "0.01") + " − 1", "0.01") + " ≈ 0.6956", "wl s"), "You get about", ""),
  (2, "pen", L(2, "f′(a) ≈ " + frac("f(a + h) − f(a − h)", "2h"), "wl s"), "Take the difference", ""),
  (3, "up", res(frac(pw("2", "0.01") + " − " + pw("2", "−0.01"), "0.02") + " ≈ 0.6932"), "That's zero point", ""),
  (4, "up", '<div class="sm gap">Exact: ln 2 ≈ 0.6931</div>', "The true answer", ""),]))
SCENES.append(dict(padtop=50, label="Back to the hook", beats=[
  "Back to one single point. Find the gradient of y equals x squared, at x equals three.",
  "Take a second point, h further along. The rise is three plus h, all squared, minus nine. The run is h.",
  "Expand the top. Nine, plus six h, plus h squared, minus nine. That's six h plus h squared.",
  "Divide by h. The gradient of the line between the points is six plus h.",
  "So when h is zero point one, it's six point one. When h is zero point zero one, it's six point zero one. Closer and closer to six.",
  "Let h go to zero, and the gradient at that one point is exactly six."], els=[
  (0, "pen", '<div class="pen">y = x² at x = 3</div>', "y equals x squared", ""),
  (1, "pen", L(1, frac("(3 + h)² − 9", "h"), "wl s"), "The rise is", ""),
  (2, "pen", L(2, "= " + frac("6h + h²", "h") + " = 6 + h", "wl s"), "That's six h", ""),
  (4, "pen", L(3, "h = 0.1: 6.1 &nbsp;&nbsp; h = 0.01: 6.01", "wl s"), "So when h is", ""),
  (5, "up", res("gradient = " + LIM + "(6 + h) = <b>6</b>"), "the gradient at that", ""),]))
SCENES.append(dict(padtop=80, label="Mistakes that cost marks", layout="mistakes", beats=[
  "Now, the mistakes that cost marks.",
  "Mistake one. Getting f of x plus h wrong. For f of x equals x squared, students write x squared plus h.",
  "The whole x plus h goes in, and the whole thing gets squared. x squared, plus two x h, plus h squared.",
  "Mistake two. Leaving out the limit. Students write six plus h equals six.",
  "That isn't true, because h isn't zero. Once you write f dash equals, write lim in front, and keep it there until the step where you let h go to zero. In a show that question, the notation is worth marks."], els=[
  (0, "up", '<div class="mid mr">Mistakes that cost marks</div>', None, ""),
  (1, "up", '<div class="mono gap" style="text-transform:none">MISTAKE 1 · f(x) = x², find f(x + h)</div>', None, ""),
  (1, "pen", bad("x² + h"), "students write", ""),
  (2, "pen", good("(x + h)² = x² + 2xh + h²"), "x squared, plus two", ""),
  (3, "up", mono("Mistake 2 · no limit", "mono gap"), None, ""),
  (3, "pen", bad("6 + h = 6"), "Students write", ""),
  (4, "pen", good(LIM + "(6 + h) = 6"), "write lim in front", ""),]))
SCENES.append(dict(padtop=0, label="Exam-style question", pause=1, beats=[
  "Here's an exam style question. Part a. Expand x plus h, all cubed. Part b. Hence differentiate f of x equals x cubed minus two x, from first principles. Part c. Find the gradient of the curve at x equals two.",
  "Pause the video and have a go first.",
  "Welcome back. Part a. x cubed, plus three x squared h, plus three x h squared, plus h cubed.",
  "Part b. f of x plus h, minus f of x. The x cubed cancels. Negative two lots of x plus h, plus two x, leaves negative two h.",
  "So the top is three x squared h, plus three x h squared, plus h cubed, minus two h. Divide by h. Three x squared, plus three x h, plus h squared, minus two.",
  "Let h go to zero. The two middle terms disappear. f dash of x is three x squared minus two.",
  "Part c. Put in x equals two. Three times four is twelve, minus two is ten."], els=[
  (0, "up", exam("(a) Expand (x + h)³. (b) Hence differentiate f(x) = x³ − 2x from first principles. (c) Find the gradient at x = 2."), None, ""),
  (2, "up", res("(a) x³ + 3x²h + 3xh² + h³", "res s"), "x cubed, plus three", ""),
  (3, "pen", L(1, "(x + h)³ − 2(x + h) − (x³ − 2x)", "wl s"), "f of x plus h, minus", ""),
  (4, "pen", L(2, "f(x + h) − f(x) = 3x²h + 3xh² + h³ − 2h", "wl s"), "So the top is", ""),
  (4, "pen", L(3, "÷ h: &nbsp;3x² + 3xh + h² − 2", "wl s"), "Three x squared, plus three", ""),
  (5, "up", res("(b) f′(x) = " + LIM + "(3x² + 3xh + h² − 2) = 3x² − 2", "res s"), "f dash of x is", ""),
  (6, "up", res("(c) f′(2) = 12 − 2 = 10", "res s"), "Three times four", ""),]))
SCENES.append(dict(padtop=130, label="Summary", layout="center", beats=[
  "So, find f of x plus h. Take away f of x. Divide by h, so the h cancels. Then let h go to zero. And keep writing lim until you do.",
  "Next up is tangents and normals.",
  SIGN], els=[
  (0, "up", '<div class="mid">' + hl("f(x + h), subtract, divide, h → 0") + '</div>', None, ""),
  (0, "up", srow("− f(x)", "every term left has an h"), "Take away f", ""),
  (0, "up", srow("÷ h", "cancel while h ≠ 0", "pn"), "Divide by h", ""),
  (0, "up", srow("h → 0", "last step only", "mr"), "Then let h", ""),
  (1, "stamp", '<div class="tag gap">Next up: Tangents and normals →</div>', None, ""),]))

YT = dict(title="First Principles: Differentiate in 3 Steps",
    hook="How to differentiate from first principles: where the limit formula comes from, worked examples for x² + 5x, 1/x and x³ − 2x, and the central difference approximation.",
    chapters=["The gradient at one point", "Where the formula comes from", "Example 1: a quadratic", "Example 2: one over x", "Example 3: central difference", "Back to one single point",
              "Common mistakes that cost marks", "Exam-style question", "Summary"],
    covered=["Secants turning into tangents", "The limit definition of the derivative", "First principles for quadratics, cubics and 1/x", "The central difference approximation", "Setting out limits for full marks"],
    assumes="function notation and expanding brackets",
    problems=[(2, "Differentiate f(x) = x² + 5x from first principles."), (3, "Differentiate f(x) = 1/x from first principles."), (4, "Estimate the gradient of y = 2^x at x = 0 with a central difference."),
              (7, "Expand (x + h)³, then differentiate f(x) = x³ − 2x from first principles.")],
    tags=["first principles", "differentiation from first principles", "derivative", "limits", "calculus", "limit definition of the derivative", "central difference", "maths methods", "maths advanced"],
    hashtags=["maths", "calculus", "mathsmethods"])
THUMB = dict(title_a="FIRST", title_b="PRINCIPLES", pen="h → 0",
    head='ONE POINT,<br><span class="hlwrap">A GRADIENT?<b></b></span>', stamp_big="0/0", stamp_small="now what")
SHORTS = [dict(title="How do you find the gradient at ONE point?", scenes=[0, 5], caption_hook="Rise over run with one point is 0/0.")]
