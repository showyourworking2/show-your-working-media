"""Integration by parts (SCA06)."""
from lib import graph, TICK, CROSS, hl, strike, frac, num

ID = "SCA06"
TITLE = "Integration by parts"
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
  "Integrate x times cos x.",
  "A lot of people integrate each part and multiply. x squared over two, times sine x. It feels right, and it's completely wrong. You can't integrate a product piece by piece.",
  "There's a proper way, and it comes straight from the product rule. It's called integration by parts."], els=[
  (0, "up", mono("Specialist · calculus"), None, ""),
  (0, "pen", P("∫ x cos x dx"), "x times cos", ""),
  (1, "pen", '<div class="pen big2 gap">' + strike("(x²/2) sin x + c") + '</div>', "x squared over", ""),
  (2, "stamp", '<div class="tag gap">Use parts.</div>', "integration by parts", ""),]))
SCENES.append(dict(padtop=60, label="Where it comes from", beats=[
  "Start with the product rule. The derivative of u times v is u d v d x, plus v d u d x.",
  "Integrate both sides. The left side just gives back u v. And we write d v as shorthand for d v d x, times d x.",
  "Now rearrange. The integral of u d v equals u v, minus the integral of v d u.",
  "So we swap one integral for another. It's only useful if the new one is easier.",
  "You choose one part to be u, which you differentiate. The other part is d v, which you integrate."], els=[
  (0, "pen", L(1, frac("d", "dx") + " (uv) = u " + frac("dv", "dx") + " + v " + frac("du", "dx")), "The derivative of u", ""),
  (1, "pen", L(2, "uv = ∫ u dv + ∫ v du"), "gives back", ""),
  (2, "up", '<div class="big gap" style="font-size:84px">' + hl("∫ u dv = uv − ∫ v du") + '</div>', "The integral of u", ""),
  (4, "up", '<div class="sm gap">u: differentiate it. &nbsp;dv: integrate it.</div>', "You choose one", ""),]))
SCENES.append(dict(padtop=40, label="Choosing u", beats=[
  "So which part is u? There's a handy order to remember. L I A T E.",
  "Logs. Inverse trig. Algebra, meaning powers of x. Trig. Then exponentials.",
  "Whichever type comes first in that list is your u. The other part, with the d x, is d v.",
  "It works because logs and inverse trig are hard to integrate, so you want to differentiate them. And powers of x get simpler when you differentiate.",
  "It's a guide, not a law, but it works for nearly every question you'll see at school."], els=[
  (0, "up", '<div class="mid">Which part is u? ' + hl("LIATE") + '</div>', None, ""),
  (1, "up", srow("L", "logs: ln x"), "Logs", ""),
  (1, "up", srow("I", "inverse trig: tan⁻¹x"), "Inverse trig", ""),
  (1, "up", srow("A", "algebra: x, x²", "pn"), "Algebra", ""),
  (1, "up", srow("T", "trig: sin x, cos x"), "Trig. Then", ""),
  (1, "up", srow("E", "exponentials: e<sup>x</sup>", "mr"), "exponentials", ""),
  (2, "up", '<div class="sm gap">First on the list = u</div>', "Whichever type", ""),]))
SCENES.append(dict(padtop=60, label="Example 1 · x and e", beats=[
  "Example one. The integral of x, e to the two x.",
  "x is algebra, e is exponential. Algebra comes first, so u is x. d v is e to the two x, d x.",
  "Then d u is d x. And v is one half e to the two x. Don't forget that half.",
  "Now the formula. u v is one half x e to the two x. Minus the integral of one half e to the two x.",
  "And that last integral is easy. One quarter e to the two x.",
  "So the answer is one half x e to the two x, minus one quarter e to the two x, plus c."], els=[
  (0, "pen", P("∫ x e<sup>2x</sup> dx", "pen big2"), "x, e to the", ""),
  (1, "pen", L(1, "u = x, &nbsp;dv = e<sup>2x</sup> dx", "wl s"), "so u is x", ""),
  (2, "pen", L(2, "du = dx, &nbsp;v = " + frac("1", "2") + " e<sup>2x</sup>", "wl s"), "Then d u", ""),
  (3, "pen", L(3, "= " + frac("1", "2") + " x e<sup>2x</sup> − ∫ " + frac("1", "2") + " e<sup>2x</sup> dx", "wl s"), "u v is one half", ""),
  (5, "up", res("= ½ x e<sup>2x</sup> − ¼ e<sup>2x</sup> + c", "res s"), "one half x e", ""),]))
SCENES.append(dict(padtop=80, label="Example 2 · the log trick", beats=[
  "Example two looks strange. The integral of log x. There's no product here.",
  "But there is. It's log x, times one. Logs come first, so u is log x, and d v is just d x.",
  "Then d u is one over x, d x. And v is x.",
  "So we get x log x, minus the integral of x times one over x. And x times one over x is just one.",
  "So the integral of log x is x log x, minus x, plus c. That one's worth knowing."], els=[
  (0, "pen", P("∫ ln x dx", "pen big2"), "The integral of", ""),
  (1, "pen", L(1, "u = ln x, &nbsp;dv = " + hl("1") + " dx"), "so u is log", ""),
  (2, "pen", L(2, "du = " + frac("1", "x") + " dx, &nbsp;v = x"), "Then d u", ""),
  (3, "pen", L(3, "= x ln x − ∫ x × " + frac("1", "x") + " dx"), "x log x, minus the", ""),
  (4, "up", res("= x ln x − x + c"), "x log x, minus x", ""),]))
SCENES.append(dict(padtop=40, label="Example 3 · parts twice", beats=[
  "Example three. x squared, e to the x. This one needs parts twice.",
  "First time. u is x squared, d v is e to the x d x. So d u is two x d x, and v is e to the x.",
  "That gives x squared e to the x, minus the integral of two x e to the x.",
  "The power has dropped from two to one. So go again. For two x e to the x, u is two x, and v is e to the x.",
  "That integral is two x e to the x, minus two e to the x.",
  "Now subtract the whole thing. Use a bracket. x squared e to the x, minus two x e to the x, plus two e to the x, plus c."], els=[
  (0, "pen", P("∫ x² e<sup>x</sup> dx", "pen big2"), "x squared, e", ""),
  (1, "pen", L(1, "u = x², dv = e<sup>x</sup> dx ⇒ du = 2x dx, v = e<sup>x</sup>", "wl s"), "u is x squared", ""),
  (2, "pen", L(2, "= x²e<sup>x</sup> − ∫ 2x e<sup>x</sup> dx", "wl s"), "x squared e to the x, minus", ""),
  (3, "up", '<div class="sm">Again: u = 2x, dv = e<sup>x</sup> dx ⇒ du = 2 dx, v = e<sup>x</sup></div>', "u is two x", ""),
  (4, "pen", L(3, "∫ 2x e<sup>x</sup> dx = 2x e<sup>x</sup> − 2e<sup>x</sup>", "wl s"), "two x e to the x, minus", ""),
  (5, "pen", L(4, "= x²e<sup>x</sup> − " + hl("(") + "2x e<sup>x</sup> − 2e<sup>x</sup>" + hl(")") + " + c", "wl s"), "Use a bracket", ""),
  (5, "up", res("= e<sup>x</sup>(x² − 2x + 2) + c", "res s"), "plus two e", ""),]))
SCENES.append(dict(padtop=80, label="Back to the hook", beats=[
  "Back to x cos x. The formula is u v, minus the integral of v d u. Algebra comes before trig, so u is x, and d v is cos x d x.",
  "Then d u is d x, and v is sine x.",
  "So it's x sine x, minus the integral of sine x.",
  "The integral of sine x is negative cos x. Minus a negative is a plus.",
  "x sine x, plus cos x, plus c. And if you differentiate that, the sine x terms cancel, and you're left with exactly x cos x."], els=[
  (0, "pen", P("∫ x cos x dx", "pen big2"), "x cos x", ""),
  (0, "up", '<div class="sm">' + hl("∫ u dv = uv − ∫ v du") + '</div>', "The formula is", ""),
  (0, "pen", L(1, "u = x, &nbsp;dv = cos x dx"), "so u is x", ""),
  (1, "pen", L(2, "du = dx, &nbsp;v = sin x"), "Then d u", ""),
  (2, "pen", L(3, "= x sin x − ∫ sin x dx"), "x sine x, minus", ""),
  (4, "up", res("= x sin x + cos x + c"), "x sine x, plus", ""),]))
SCENES.append(dict(padtop=70, label="Mistakes that cost marks", layout="mistakes", beats=[
  "Now, the mistakes that cost marks.",
  "Mistake one. Choosing u and d v the wrong way around. For x e to the x, students let u be e to the x, and d v be x d x.",
  "Then v is x squared over two, and the new integral has x squared in it. That's harder than what you started with, so swap them.",
  "Mistake two. Losing a sign. For x sine x, v is negative cos x. Students end up with minus sine x.",
  "Minus the integral of negative cos x is plus the integral of cos x. So it's negative x cos x, plus sine x."], els=[
  (0, "up", '<div class="mid mr">Mistakes that cost marks</div>', None, ""),
  (1, "up", '<div class="mono gap">Mistake 1 · <span style="text-transform:none">∫ x eˣ dx</span></div>', None, ""),
  (1, "pen", bad("u = e<sup>x</sup>, dv = x dx"), "students let", ""),
  (2, "pen", good("u = x, dv = e<sup>x</sup> dx"), "swap them", ""),
  (3, "up", '<div class="mono gap">Mistake 2 · <span style="text-transform:none">∫ x sin x dx</span></div>', None, ""),
  (3, "pen", bad("−x cos x − sin x + c"), "Students end up", ""),
  (4, "pen", good("−x cos x + sin x + c"), "So it's negative", ""),]))
SCENES.append(dict(padtop=0, label="Exam-style question", pause=1, beats=[
  "Here's an exam style question. Find the exact value of the integral from one to e, of x log x.",
  "Pause the video and have a go first.",
  "Welcome back. Logs come first, so u is log x, and d v is x d x. So d u is one over x, d x, and v is x squared over two.",
  "Apply the formula. x squared over two, times log x, with limits one and e. Minus the integral of x squared over two, times one over x, which is just x over two.",
  "Do the bracket first. At e, log is one, so it's e squared over two. At one, log is zero, so it's zero.",
  "The integral of x over two is x squared over four. From one to e, that's e squared minus one, over four.",
  "So it's e squared over two, take away the whole of that fraction. Put everything over four. The minus flips the sign of the one, so we get two e squared, minus e squared, plus one.",
  "The exact value is e squared plus one, all over four."], els=[
  (0, "up", exam("Find the exact value of " + I("1", "e") + "x ln x dx."), None, ""),
  (2, "pen", L(1, "u = ln x, dv = x dx ⇒ du = (1/x) dx, v = x²/2", "wl s"), "so u is log", ""),
  (3, "pen", L(2, "= " + B(frac("x²", "2") + " ln x", "1", "e") + " − " + I("1", "e") + frac("x", "2") + " dx", "wl s"), "x squared over two, times log", ""),
  (5, "pen", L(3, "= " + frac("e²", "2") + " − " + B(frac("x²", "4"), "1", "e") + " = " + frac("e²", "2") + " − " + frac("e² − 1", "4"), "wl s"), "that's e squared minus", ""),
  (6, "pen", L(4, "= (2e² − e² + 1)/4", "wl s"), "two e squared", ""),
  (7, "up", res("= <b>(e² + 1)/4</b>", "res s"), "e squared plus one", ""),]))
SCENES.append(dict(padtop=120, label="Summary", layout="center", beats=[
  "So, integration by parts. The integral of u d v is u v, minus the integral of v d u. Use LIATE to choose u. If there's still a product left, go again. And bracket everything you subtract.",
  "Next up is integrals that give inverse trig functions.",
  SIGN], els=[
  (0, "up", '<div class="big" style="font-size:88px">' + hl("∫ u dv = uv − ∫ v du") + '</div>', None, ""),
  (0, "up", srow("LIATE", "first on the list is u"), "Use LIATE", ""),
  (0, "up", srow("twice?", "still a product: go again", "pn"), "still a product", ""),
  (0, "up", srow("− ( … )", "bracket what you subtract", "mr"), "bracket everything", ""),
  (1, "stamp", '<div class="tag gap">Next up: Inverse trig integrals →</div>', None, ""),]))

YT = dict(title="Integration by Parts: LIATE and 5 Worked Examples",
    hook="How to do integration by parts: the formula, how to choose u with LIATE, integrating ln x, using parts twice, and definite integrals with exact values.",
    chapters=["Why you can't integrate piece by piece", "The formula from the product rule", "Choosing u with LIATE", "Example 1: x and an exponential", "Example 2: the integral of ln x",
              "Example 3: parts twice", "Back to x cos x", "Common mistakes that cost marks", "Exam-style definite integral", "Summary"],
    covered=["Where the integration by parts formula comes from", "Choosing u and dv with LIATE", "The integral of ln x", "Using integration by parts twice", "Definite integrals by parts"],
    assumes="the product rule and basic integrals",
    problems=[(3, "Find the integral of x e^(2x)."), (4, "Find the integral of ln x."), (5, "Find the integral of x² e^x."), (6, "Find the integral of x cos x."),
              (8, "Find the exact value of the integral of x ln x from 1 to e.")],
    tags=["integration by parts", "LIATE", "integral of ln x", "integral of x cos x", "integral of x^2 e^x", "definite integral by parts", "product rule",
          "specialist maths", "extension 2", "calculus"],
    hashtags=["maths", "calculus", "integration"])
THUMB = dict(title_a="INTEGRATION", title_b="BY PARTS", pen="∫ x cos x dx",
    head='PICK u<br><span class="hlwrap">FIRST<b></b></span>', stamp_big="uv", stamp_small="− ∫ v du")
SHORTS = [dict(title="You can't integrate a product like this", scenes=[0, 6], caption_hook="Stop integrating piece by piece.")]
