"""Integration with partial fractions (SCA05)."""
from lib import graph, TICK, CROSS, hl, strike, frac, num

ID = "SCA05"
TITLE = "Integration with partial fractions"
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
  "Integrate two, over x squared minus one.",
  "The tempting answer is two log of x squared minus one. But log only works like that when the derivative of the bottom is sitting on the top. It isn't.",
  "So don't integrate it. Split it. One fraction you can't integrate becomes two that you can do in your head."], els=[
  (0, "up", mono("Specialist · calculus"), None, ""),
  (0, "pen", P("∫ " + frac("2", "x² − 1") + " dx"), "two, over", ""),
  (1, "pen", '<div class="pen big2 gap">' + strike("2 ln|x² − 1| + c") + '</div>', "two log of", ""),
  (2, "stamp", '<div class="tag gap">Split it first.</div>', "Split it", ""),]))
SCENES.append(dict(padtop=70, label="The idea", beats=[
  "Here's the integral you already know. One over a x plus b integrates to one over a, times the natural log of the absolute value of a x plus b.",
  "So if the bottom is a single linear factor, it's easy. If it's a product of factors, it's not.",
  "Partial fractions turns the product back into a sum of single factors.",
  "For example, two over, x minus one times x plus one, is the same as one over x minus one, minus one over x plus one. Put those back over a common denominator, and you'll see it works.",
  "Each piece integrates to a log. That's the plan. Factorise, split, then integrate each piece."], els=[
  (0, "up", mono("The integral you know"), None, ""),
  (0, "pen", L(1, "∫ " + frac("1", "ax + b") + " dx = " + frac("1", "a") + " ln|ax + b| + c"), "One over a x plus b", ""),
  (3, "pen", L(2, frac("2", "(x − 1)(x + 1)") + " = " + frac("1", "x − 1") + " − " + frac("1", "x + 1")), "two over, x minus", ""),
  (4, "up", '<div class="mid gap">' + hl("Factorise. Split. Integrate.") + '</div>', "Factorise, split", ""),]))
SCENES.append(dict(padtop=70, label="Which split?", beats=[
  "The bottom of the fraction tells you what to write. There are three cases.",
  "Different linear factors. One letter over each.",
  "A repeated factor. You need one fraction for the single power, and one for the square.",
  "And a quadratic that won't factorise, like x squared plus four. That one gets B x plus C on the top.",
  "Not every course has the last two, so check yours. And one warning. The top must have a lower degree than the bottom. If it doesn't, divide first."], els=[
  (0, "up", '<div class="mid">Three cases</div>', None, ""),
  (1, "pen", L(1, frac("…", "(x − 1)(x + 2)") + " = " + frac("A", "x − 1") + " + " + frac("B", "x + 2"), "wl s"), "One letter", ""),
  (2, "pen", L(2, frac("…", "(x − 1)²") + " = " + frac("A", "x − 1") + " + " + frac("B", "(x − 1)²"), "wl s"), "You need one", ""),
  (3, "pen", L(3, frac("…", "(x − 1)(x² + 4)") + " = " + frac("A", "x − 1") + " + " + frac("Bx + C", "x² + 4"), "wl s"), "like x squared", ""),
  (4, "up", '<div class="sm">Degree of top ≥ degree of bottom? ' + hl("Divide first.") + '</div>', "If it doesn't", ""),]))
SCENES.append(dict(padtop=30, label="Example 1 · linear factors", beats=[
  "Example one. Five x plus one, over x minus one times x plus two.",
  "Two different factors, so A over x minus one, plus B over x plus two.",
  "Multiply through by the bottom. Five x plus one equals A times x plus two, plus B times x minus one.",
  "Now pick x values that kill a letter. x equals one gives six equals three A, so A is two.",
  "x equals negative two gives negative nine equals negative three B, so B is three.",
  "Integrate each piece. Two log x minus one, plus three log x plus two, plus c. Absolute values inside both logs."], els=[
  (0, "pen", P("∫ " + frac("5x + 1", "(x − 1)(x + 2)") + " dx", "pen big2"), "Five x plus", ""),
  (1, "pen", L(1, "= " + frac("A", "x − 1") + " + " + frac("B", "x + 2"), "wl s"), "A over x", ""),
  (2, "pen", L(2, "5x + 1 = A(x + 2) + B(x − 1)", "wl s"), "Five x plus one equals", ""),
  (3, "pen", L(3, "x = 1: &nbsp;6 = 3A ⇒ " + hl("A = 2"), "wl s"), "x equals one gives", ""),
  (4, "pen", L(4, "x = −2: &nbsp;−9 = −3B ⇒ " + hl("B = 3"), "wl s"), "x equals negative two", ""),
  (5, "up", res("2 ln|x − 1| + 3 ln|x + 2| + c", "res s"), "Two log x", ""),]))
SCENES.append(dict(padtop=15, label="Example 2 · a repeated factor", beats=[
  "Example two has a repeated factor. Three x plus one, over x minus one, all squared.",
  "So it's A over x minus one, plus B over x minus one squared.",
  "Multiply through. Three x plus one equals A times x minus one, plus B.",
  "Put x equal to one, and B is four. Then match the x terms. A is three.",
  "Now be careful. The first piece is a log. The second one isn't. It's four times x minus one, to the power of negative two, so it integrates to negative four over x minus one.",
  "Three log x minus one, minus four over x minus one, plus c."], els=[
  (0, "pen", P("∫ " + frac("3x + 1", "(x − 1)²") + " dx", "pen big2"), "Three x plus", ""),
  (1, "pen", L(1, "= " + frac("A", "x − 1") + " + " + frac("B", "(x − 1)²"), "wl s"), "A over x", ""),
  (2, "pen", L(2, "3x + 1 = A(x − 1) + B", "wl s"), "Three x plus one equals", ""),
  (3, "pen", L(3, hl("B = 4") + ", &nbsp;" + hl("A = 3"), "wl s"), "B is four", ""),
  (4, "pen", L(4, "∫ 4(x − 1)⁻² dx = −" + frac("4", "x − 1"), "wl s"), "to the power of", ""),
  (5, "up", res("3 ln|x − 1| − 4/(x − 1) + c", "res s"), "Three log x", ""),]))
SCENES.append(dict(padtop=10, label="Example 3 · logs and inverse tan", beats=[
  "Example three mixes everything. Three x squared plus three x plus four, over x minus one times x squared plus four.",
  "x squared plus four doesn't factorise, so it gets B x plus C.",
  "Multiply through. The top equals A times x squared plus four, plus B x plus C, times x minus one.",
  "x equals one gives ten equals five A, so A is two. Match x squared. A plus B is three, so B is one. Match constants. Four A minus C is four, so C is four.",
  "Now split the second fraction again. x over x squared plus four, and four over x squared plus four.",
  "x over x squared plus four is one half log of x squared plus four, because the top is half the derivative of the bottom.",
  "For the last one, a over a squared plus x squared integrates to inverse tan of x over a. Here a is two, and four is two times two. So we get two inverse tan of x over two. So one question gives two logs and an inverse tan."], els=[
  (0, "pen", '<div class="pen">∫ ' + frac("3x² + 3x + 4", "(x − 1)(x² + 4)") + ' dx</div>', "Three x squared", ""),
  (1, "pen", L(1, "= " + frac("A", "x − 1") + " + " + frac("Bx + C", "x² + 4"), "wl s"), "it gets B x", ""),
  (2, "pen", L(2, "top = A(x² + 4) + (Bx + C)(x − 1)", "wl s"), "The top equals", ""),
  (3, "pen", L(3, hl("A = 2") + ", &nbsp;" + hl("B = 1") + ", &nbsp;" + hl("C = 4"), "wl s"), "so A is two", ""),
  (4, "pen", L(4, "∫ [" + frac("2", "x − 1") + " + " + frac("x", "x² + 4") + " + " + frac("4", "x² + 4") + "] dx", "wl s"), "x over x squared", ""),
  (6, "up", res("2 ln|x − 1| + ½ ln(x² + 4) + 2 tan⁻¹(x/2) + c", "res s"), "two inverse tan", ""),]))
SCENES.append(dict(padtop=50, label="Back to the hook", beats=[
  "Back to two over x squared minus one. First, factorise. x minus one, times x plus one.",
  "So two equals A times x plus one, plus B times x minus one.",
  "x equals one gives A equals one. x equals negative one gives B equals negative one.",
  "Integrate. Log of x minus one, minus log of x plus one.",
  "And a difference of logs is the log of a quotient. So it's the log of x minus one over x plus one, plus c. No two out the front, and no x squared in sight."], els=[
  (0, "pen", P("∫ " + frac("2", "(x − 1)(x + 1)") + " dx", "pen big2"), "First, factorise", ""),
  (1, "pen", L(1, "2 = A(x + 1) + B(x − 1)"), "two equals", ""),
  (2, "pen", L(2, hl("A = 1") + ", &nbsp;" + hl("B = −1")), "A equals one", ""),
  (3, "pen", L(3, "ln|x − 1| − ln|x + 1| + c"), "Log of x", ""),
  (4, "pen", L(4, "= ln|" + frac("x − 1", "x + 1") + "| + c"), "the log of x minus one", ""),]))
SCENES.append(dict(padtop=60, label="Mistakes that cost marks", layout="mistakes", beats=[
  "Now, the mistakes that cost marks.",
  "Mistake one. Forgetting to divide by the coefficient of x. For one over two x plus one, students write log of two x plus one.",
  "Differentiate that and you get an extra two. So you need a half out the front.",
  "Mistake two. Splitting when the top is too big. For x squared over x squared minus one, students go straight to A and B.",
  "The degrees are the same, so divide first. It's one, plus one over x squared minus one. Then split the fraction that's left."], els=[
  (0, "up", '<div class="mid mr">Mistakes that cost marks</div>', None, ""),
  (1, "up", '<div class="mono gap">Mistake 1 · <span style="text-transform:none">∫ 1/(2x + 1) dx</span></div>', None, ""),
  (1, "pen", bad("ln|2x + 1| + c"), "students write", ""),
  (2, "pen", good("(1/2) ln|2x + 1| + c"), "you need a half", ""),
  (3, "up", '<div class="mono gap">Mistake 2 · <span style="text-transform:none">x²/(x² − 1)</span></div>', None, ""),
  (3, "pen", bad("= A/(x − 1) + B/(x + 1)"), "straight to A", ""),
  (4, "pen", good("= 1 + 1/(x² − 1), then split"), "It's one, plus", ""),]))
SCENES.append(dict(padtop=0, label="Exam-style question", pause=1, beats=[
  "Here's an exam style question. Find the integral from two to four, of x plus five over x squared plus x minus two. Give your answer as a single log.",
  "Pause the video and have a go first.",
  "Welcome back. Factorise the bottom. x squared plus x minus two is x minus one, times x plus two.",
  "So x plus five equals A times x plus two, plus B times x minus one.",
  "x equals one gives six equals three A, so A is two. x equals negative two gives three equals negative three B, so B is negative one.",
  "Integrate. Two log of x minus one, minus log of x plus two. Between two and four both brackets are positive, so we can drop the absolute values.",
  "At four, that's two log three, minus log six. At two, it's two log one, minus log four, which is just negative log four.",
  "Subtract. Two log three, minus log six, plus log four. That's the log of nine times four, over six. So the answer is log six."], els=[
  (0, "up", exam("Find " + I("2", "4") + "(x + 5)/(x² + x − 2) dx as a single logarithm."), None, ""),
  (2, "pen", L(1, "x² + x − 2 = (x − 1)(x + 2)", "wl s"), "x squared plus x minus two is", ""),
  (3, "pen", L(2, "x + 5 = A(x + 2) + B(x − 1)", "wl s"), "x plus five equals", ""),
  (4, "pen", L(3, "A = 2, &nbsp;B = −1", "wl s"), "so A is two", ""),
  (5, "pen", L(4, B("2 ln(x − 1) − ln(x + 2)", "2", "4"), "wl s"), "Two log of", ""),
  (6, "pen", L(5, "= (2 ln 3 − ln 6) − (0 − ln 4)", "wl s"), "two log three", ""),
  (7, "up", res("= ln(9 × 4 ÷ 6) = <b>ln 6</b>", "res s"), "the log of nine", ""),]))
SCENES.append(dict(padtop=120, label="Summary", layout="center", beats=[
  "So, three steps. Factorise the bottom. Split it into partial fractions. Then integrate each piece. Linear pieces give logs, squared pieces give powers, and x squared plus a number gives inverse tan.",
  "Next up is integration by parts, for products that won't split.",
  SIGN], els=[
  (0, "up", '<div class="mid">' + hl("Factorise. Split. Integrate.") + '</div>', None, ""),
  (0, "up", srow("1/(x − a)", "log"), "give logs", ""),
  (0, "up", srow("1/(x − a)²", "power rule, not a log", "pn"), "give powers", ""),
  (0, "up", srow("1/(x² + a²)", "inverse tan", "mr"), "gives inverse tan", ""),
  (1, "stamp", '<div class="tag gap">Next up: Integration by parts →</div>', None, ""),]))

YT = dict(title="Integration by Partial Fractions: 3 Cases Explained",
    hook="How to integrate using partial fractions: split a rational function into linear, repeated and quadratic factors, then integrate each piece to get logs, powers and inverse tan.",
    chapters=["Why 2 ln|x² − 1| is wrong", "Factorise, split, integrate", "The three cases", "Example 1: two linear factors", "Example 2: a repeated factor",
              "Example 3: logs and inverse tan", "Back to the opening integral", "Common mistakes that cost marks", "Exam-style question: a single log", "Summary"],
    covered=["Integrating 1/(ax + b)", "Partial fractions with different linear factors", "Repeated linear factors", "Quadratic factors that give inverse tan", "Definite integrals written as a single logarithm"],
    assumes="partial fractions, log laws and the inverse tan integral",
    problems=[(3, "Find the integral of (5x + 1)/((x − 1)(x + 2))."), (4, "Find the integral of (3x + 1)/(x − 1)²."),
              (5, "Find the integral of (3x² + 3x + 4)/((x − 1)(x² + 4))."), (6, "Find the integral of 2/(x² − 1)."),
              (8, "Find the integral of (x + 5)/(x² + x − 2) from 2 to 4 as a single logarithm.")],
    tags=["integration by partial fractions", "partial fractions", "integrating rational functions", "repeated linear factor", "integral of 1/(x^2-1)", "inverse tan integral",
          "specialist maths", "extension 2", "calculus"],
    hashtags=["maths", "calculus", "integration"])
THUMB = dict(title_a="PARTIAL FRACTION", title_b="∫", pen="∫ 2/(x² − 1) dx",
    head='<span class="strike">2 ln<b></b></span><br><span class="hlwrap">SPLIT IT<b></b></span>', stamp_big="A + B", stamp_small="2 pieces")
SHORTS = [dict(title="Don't log it yet. Split it first", scenes=[0, 6], caption_hook="Split it before you integrate.")]
