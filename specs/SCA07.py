"""Integrals giving inverse trig functions (SCA07)."""
from math import atan
from lib import graph, TICK, CROSS, hl, strike, frac, num

ID = "SCA07"
TITLE = "Inverse trig integrals"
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

def I(a, b):
    """Integral sign with limits a (bottom) and b (top)."""
    return ('<span style="display:inline-flex;align-items:center;vertical-align:middle">∫<span style="display:inline-flex;flex-direction:column;'
            'justify-content:space-between;font-size:.6em;line-height:1;height:2.2em;margin:0 .35em 0 .1em"><span>%s</span><span>%s</span></span></span>' % (b, a))
def B(t, a, b):
    """Square brackets with limits."""
    return '[' + t + ']<span style="display:inline-flex;flex-direction:column;justify-content:space-between;vertical-align:middle;font-size:.6em;line-height:1;height:2.2em;margin-left:.1em"><span>%s</span><span>%s</span></span>' % (b, a)

SCENES = []
SCENES.append(dict(padtop=110, label="The hook", layout="center", beats=[
  "Integrate one, over x squared plus four x plus thirteen.",
  "Can you factorise the bottom? No, the discriminant is negative. So partial fractions is out. And it's not a log either, because the top isn't the derivative of the bottom.",
  "The answer is an inverse tan. There's no trig in the question, so you have to spot it. Here's how."], els=[
  (0, "up", mono("Specialist · calculus"), None, ""),
  (0, "pen", P("∫ " + frac("1", "x² + 4x + 13") + " dx"), "one, over", ""),
  (1, "pen", '<div class="pen big2 gap">' + strike("ln|x² + 4x + 13| + c") + '</div>', "it's not a log", ""),
  (2, "stamp", '<div class="tag gap">It\'s an inverse tan.</div>', "an inverse tan", ""),]))
SCENES.append(dict(padtop=60, label="The two standard integrals", beats=[
  "Take the derivatives of the inverse trig functions, and read them backwards.",
  "The derivative of inverse sine of x over a is one over the square root of a squared minus x squared. So that integrates to inverse sine of x over a.",
  "The derivative of inverse tan of x over a is a over a squared plus x squared. So that integrates to inverse tan of x over a.",
  "Here, a is a positive number. Notice the inverse tan one needs an a on the top.",
  "If the top is just one, multiply and divide by a. That puts a one over a out the front."], els=[
  (0, "up", mono("Derivatives, read backwards (a is positive)"), None, ""),
  (1, "pen", L(1, "∫ " + frac("1", "√(a² − x²)") + " dx = " + hl("sin⁻¹(x/a) + c")), "that integrates to inverse sine", ""),
  (2, "pen", L(2, "∫ " + frac("a", "a² + x²") + " dx = " + hl("tan⁻¹(x/a) + c")), "that integrates to inverse tan", ""),
  (4, "pen", L(3, "∫ " + frac("1", "a² + x²") + " dx = " + frac("1", "a") + " tan⁻¹(x/a) + c"), "a one over a", ""),]))
SCENES.append(dict(padtop=110, label="Spot the type", beats=[
  "So how do you spot them? Three questions.",
  "Is there a constant on top? If there's an x up there, it's probably a log or a substitution instead.",
  "Is there a square root on the bottom, with a number minus x squared? That's inverse sine.",
  "No square root, and a number plus x squared? That's inverse tan.",
  "And if the bottom has an x term as well, complete the square first, and it'll turn into one of these."], els=[
  (0, "up", '<div class="mid">Spot the type</div>', None, ""),
  (1, "pen", L(1, "constant on top?"), "a constant on top", ""),
  (2, "pen", L(2, "√(a² − x²) → " + hl("sin⁻¹")), "a number minus", ""),
  (3, "pen", L(3, "a² + x² → " + hl("tan⁻¹")), "a number plus", ""),
  (4, "up", '<div class="sm gap">x term too? ' + hl("Complete the square first.") + '</div>', "complete the square", ""),]))
SCENES.append(dict(padtop=20, label="Example 1 · straight from the rule", beats=[
  "Example one, two quick ones. First, one over the square root of twenty five minus x squared.",
  "Square root, number minus x squared. That's inverse sine, with a equal to five. So it's inverse sine of x over five, plus c.",
  "Second, six over four plus x squared.",
  "No root, and a plus. Inverse tan, with a equal to two. We need a two on top, so write six as three times two.",
  "The two goes with the inverse tan, and the three stays out the front. Three inverse tan of x over two, plus c."], els=[
  (0, "pen", '<div class="pen">∫ ' + frac("1", "√(25 − x²)") + ' dx</div>', "one over the", ""),
  (1, "up", res("a = 5: &nbsp;sin⁻¹(x/5) + c", "res s"), "inverse sine of", ""),
  (2, "pen", '<div class="pen gap">∫ ' + frac("6", "4 + x²") + ' dx</div>', "six over", ""),
  (3, "pen", L(1, "= 3 ∫ " + frac("2", "4 + x²") + " dx, &nbsp;a = 2", "wl s"), "three times two", ""),
  (4, "up", res("= 3 tan⁻¹(x/2) + c", "res s"), "Three inverse", ""),]))
SCENES.append(dict(padtop=30, label="Example 2 · a coefficient on x²", beats=[
  "Example two. One over the square root of nine minus four x squared.",
  "It's inverse sine, but that four is in the way. Four x squared is two x, all squared.",
  "So let u be two x. Then d u is two d x, so d x is one half d u.",
  "Now it's one half, times the integral of one over the square root of nine minus u squared. That's one half inverse sine of u over three.",
  "Put x back. One half inverse sine of two x over three, plus c."], els=[
  (0, "pen", P("∫ " + frac("1", "√(9 − 4x²)") + " dx", "pen big2"), "One over", ""),
  (1, "pen", L(1, "4x² = (2x)²"), "is two x, all", ""),
  (2, "pen", L(2, "u = 2x, &nbsp;dx = " + frac("1", "2") + " du"), "let u be", ""),
  (3, "pen", L(3, "= " + frac("1", "2") + " ∫ " + frac("1", "√(9 − u²)") + " du = " + frac("1", "2") + " sin⁻¹(u/3) + c"), "one half, times", ""),
  (4, "up", res("= ½ sin⁻¹(2x/3) + c"), "One half inverse sine of two", ""),]))
SCENES.append(dict(padtop=70, label="Example 3 · complete the square", beats=[
  "Example three. One over the square root of five plus four x minus x squared.",
  "There's an x term, so complete the square. Take the negative out of the x terms first. Five, minus, x squared minus four x.",
  "x squared minus four x is x minus two squared, minus four. So we get five, minus x minus two squared, plus four.",
  "That's nine minus, x minus two, squared. Number minus something squared, under a root. Inverse sine, with a equal to three.",
  "The something is x minus two, and its derivative is one, so nothing else changes. Inverse sine of x minus two, over three, plus c."], els=[
  (0, "pen", P("∫ " + frac("1", "√(5 + 4x − x²)") + " dx", "pen big2"), "One over", ""),
  (1, "pen", L(1, "5 + 4x − x² = 5 − (x² − 4x)"), "Five, minus", ""),
  (2, "pen", L(2, "= 5 − [(x − 2)² − 4]"), "x minus two squared, minus four", ""),
  (3, "pen", L(3, "= " + hl("9 − (x − 2)²")), "That's nine", ""),
  (4, "up", res("= sin⁻¹((x − 2)/3) + c"), "Inverse sine of", ""),]))
SCENES.append(dict(padtop=70, label="Back to the hook", beats=[
  "Back to one over x squared plus four x plus thirteen. Complete the square.",
  "x squared plus four x is x plus two squared, minus four. Add the thirteen, and you get x plus two squared, plus nine.",
  "No root, and a plus. So it's inverse tan, with a equal to three.",
  "The top is one, not three, so we need a one third out the front.",
  "One third, inverse tan of x plus two, over three, plus c."], els=[
  (0, "pen", P("∫ " + frac("1", "x² + 4x + 13") + " dx", "pen big2"), "one over", ""),
  (1, "pen", L(1, "x² + 4x + 13 = " + hl("(x + 2)² + 9")), "you get x plus", ""),
  (2, "pen", L(2, "tan⁻¹, &nbsp;a = 3"), "inverse tan", ""),
  (3, "pen", L(3, "top is 1, so × " + frac("1", "3")), "one third", ""),
  (4, "up", res("= ⅓ tan⁻¹((x + 2)/3) + c"), "One third, inverse", ""),]))
SCENES.append(dict(padtop=70, label="Mistakes that cost marks", layout="mistakes", beats=[
  "Now, the mistakes that cost marks.",
  "Mistake one. Forgetting the one over a. For one over nine plus x squared, students write inverse tan of x over three.",
  "It needs one third out the front. Inverse sine doesn't need it, but inverse tan does.",
  "Mistake two. Not looking at the top. For x over nine plus x squared, students still write an inverse tan.",
  "But with an x on top, it's a log. The derivative of the bottom is two x, so it's one half log of nine plus x squared."], els=[
  (0, "up", '<div class="mid mr">Mistakes that cost marks</div>', None, ""),
  (1, "up", '<div class="mono gap">Mistake 1 · <span style="text-transform:none">∫ 1/(9 + x²) dx</span></div>', None, ""),
  (1, "pen", bad("tan⁻¹(x/3) + c"), "students write", ""),
  (2, "pen", good("(1/3) tan⁻¹(x/3) + c"), "It needs one third", ""),
  (3, "up", '<div class="mono gap">Mistake 2 · <span style="text-transform:none">∫ x/(9 + x²) dx</span></div>', None, ""),
  (3, "pen", bad("x tan⁻¹(x/3) + c"), "students still", ""),
  (4, "pen", good("(1/2) ln(9 + x²) + c"), "one half log", ""),]))
SCENES.append(dict(padtop=0, label="Exam-style question", pause=1, beats=[
  "Here's an exam style question. Find the exact value of the integral from zero to three, of x plus three, over x squared plus nine.",
  "Pause the video and have a go first.",
  "Welcome back. There's an x and a constant on top, so split it into two fractions. x over x squared plus nine, plus three over x squared plus nine.",
  "The first one is a log. One half log of x squared plus nine.",
  "The second has a equal to three, and there's already a three on top. So it's just inverse tan of x over three.",
  "Now the limits. At three, one half log eighteen, plus inverse tan of one, which is pi on four.",
  "At zero, one half log nine, plus zero.",
  "Subtract. Log eighteen minus log nine is log two. So the exact value is one half log two, plus pi on four."],
  right=graph("g1", 500, 420, (-0.6, 4), (-0.08, 0.5), [(lambda x: (x + 3) / (x * x + 9), "blue")], shade=[(0, 3)], labels=[(2.88, "3")]), right_beat=7, right_at="the exact value", els=[
  (0, "up", exam("Find the exact value of " + I("0", "3") + "(x + 3)/(x² + 9) dx."), None, ""),
  (2, "pen", L(1, I("0", "3") + frac("x", "x² + 9") + " + " + frac("3", "x² + 9") + " dx", "wl s"), "x over x squared", ""),
  (4, "pen", L(2, "= " + B("(1/2) ln(x² + 9) + tan⁻¹(x/3)", "0", "3"), "wl s"), "just inverse tan", ""),
  (5, "pen", L(3, "at 3: &nbsp;(1/2) ln 18 + π/4", "wl s"), "one half log eighteen", ""),
  (6, "pen", L(4, "at 0: &nbsp;(1/2) ln 9 + 0", "wl s"), "one half log nine", ""),
  (7, "up", res("= ½ ln(18/9) + π/4 = <b>½ ln 2 + π/4</b>", "res s"), "one half log two", ""),]))
SCENES.append(dict(padtop=120, label="Summary", layout="center", beats=[
  "So, constant on top, then look at the bottom. A square root and a minus gives inverse sine. No root and a plus gives inverse tan, with a one over a. And if there's an x term, complete the square first.",
  "Next up is parametric differentiation and tangents.",
  SIGN], els=[
  (0, "up", '<div class="mid">Constant on top? Check the bottom.</div>', None, ""),
  (0, "up", srow("√(a² − x²)", "sin⁻¹(x/a)"), "A square root", ""),
  (0, "up", srow("a² + x²", "(1/a) tan⁻¹(x/a)", "pn"), "No root", ""),
  (0, "up", srow("x term?", "complete the square", "mr"), "if there's an x term", ""),
  (1, "stamp", '<div class="tag gap">Next up: Parametric differentiation →</div>', None, ""),]))

YT = dict(title="Integrals That Give Inverse Trig: Spot Them in 3 Checks",
    hook="How to integrate 1/√(a² − x²) and 1/(a² + x²) to get inverse sine and inverse tan, including coefficients on x² and completing the square first.",
    chapters=["The integral that isn't a log", "The two standard integrals", "How to spot the type", "Example 1: straight from the rule", "Example 2: a coefficient on x²",
              "Example 3: completing the square", "Back to the opening integral", "Common mistakes that cost marks", "Exam-style question: a log and an inverse tan", "Summary"],
    covered=["Integrals that give inverse sine and inverse tan", "When you need the 1/a factor", "Handling a coefficient on x²", "Completing the square before integrating", "Splitting a fraction into a log and an inverse tan"],
    assumes="the derivatives of inverse trig functions and completing the square",
    problems=[(3, "Find the integral of 1/√(25 − x²), and of 6/(4 + x²)."), (4, "Find the integral of 1/√(9 − 4x²)."), (5, "Find the integral of 1/√(5 + 4x − x²)."),
              (6, "Find the integral of 1/(x² + 4x + 13)."), (8, "Find the exact value of the integral of (x + 3)/(x² + 9) from 0 to 3.")],
    tags=["inverse trig integrals", "integral of 1/(a^2+x^2)", "integral of 1/sqrt(a^2-x^2)", "arctan integral", "arcsin integral", "completing the square integration",
          "specialist maths", "extension 1", "calculus"],
    hashtags=["maths", "calculus", "integration"])
THUMB = dict(title_a="INVERSE TRIG", title_b="INTEGRALS", pen="1/(x² + 4x + 13)",
    head='NOT <span class="strike">LOG<b></b></span><br><span class="hlwrap">SPOT IT<b></b></span>', stamp_big="tan⁻¹", stamp_small="a = 3")
SHORTS = [dict(title="It looks like a log. It isn't", scenes=[0, 6], caption_hook="This is not a log.")]
