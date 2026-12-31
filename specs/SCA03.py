"""Integration by substitution (SCA03)."""
from math import tan, pi
from lib import graph, TICK, CROSS, hl, strike, frac, num

ID = "SCA03"
TITLE = "Integration by substitution"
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

DY = frac("du", "dx")
def I(a, b):
    """Integral sign with limits a (bottom) and b (top)."""
    return ('<span style="display:inline-flex;align-items:center;vertical-align:middle">∫<span style="display:inline-flex;flex-direction:column;'
            'justify-content:space-between;font-size:.6em;line-height:1;height:2.2em;margin:0 .35em 0 .1em"><span>%s</span><span>%s</span></span></span>' % (b, a))
def B(t, a, b):
    """Square brackets with limits."""
    return '[' + t + ']<span style="display:inline-flex;flex-direction:column;justify-content:space-between;vertical-align:middle;font-size:.6em;line-height:1;height:2.2em;margin-left:.1em"><span>%s</span><span>%s</span></span>' % (b, a)

SCENES = []
SCENES.append(dict(padtop=110, label="The hook", layout="center", beats=[
  "Integrate two x, times x squared plus one, to the power of five.",
  "You could expand that bracket. Six terms, then multiply them all by two x, then integrate each one. Please don't.",
  "Look at the two x sitting out the front. It's not in the way. It's the reason this takes three lines. This is integration by substitution."], els=[
  (0, "up", mono("Specialist · calculus"), None, ""),
  (0, "pen", P("∫ 2x(x² + 1)⁵ dx"), "two x, times", ""),
  (1, "pen", '<div class="pen big2 gap">' + strike("expand the bracket") + '</div>', "expand that bracket", ""),
  (2, "stamp", '<div class="tag gap">The 2x is a gift.</div>', "It's the reason", ""),]))
SCENES.append(dict(padtop=70, label="The idea", beats=[
  "Think about the chain rule. If you differentiate x squared plus one, all to the six, you get six times the bracket to the five, times two x.",
  "The derivative of the inside always gets left behind as a factor.",
  "So go backwards. If you see a function of something, multiplied by the derivative of that something, it came from a chain rule.",
  "Call the inside u. Then d u d x is the derivative of the inside, so we replace g dash of x, d x, with d u.",
  "And the whole thing collapses into a simple integral in u."], els=[
  (0, "up", mono("The chain rule, backwards"), None, ""),
  (0, "pen", L(1, frac("d", "dx") + " (x² + 1)⁶ = 6(x² + 1)⁵ × " + hl("2x")), "you get six times", ""),
  (2, "pen", L(2, "∫ f(g(x)) × " + hl("g′(x)") + " dx"), "a function of something", ""),
  (3, "pen", L(3, "u = g(x), &nbsp;du = g′(x) dx"), "Call the inside", ""),
  (4, "up", res("= ∫ f(u) du"), "simple integral", ""),]))
SCENES.append(dict(padtop=60, label="Choosing u", beats=[
  "So how do you choose u? Look for the inside of something. Inside a bracket, a root, a power of e, or a denominator.",
  "Then check that its derivative is also there. A constant multiple is fine, because you can fix constants.",
  "Then it's always the same four steps. Choose u, and find d u.",
  "Swap everything. Every x, and the d x, has to go.",
  "Integrate in u. Then for an indefinite integral, put x back."], els=[
  (0, "up", '<div class="mid">Choosing u</div>', None, ""),
  (0, "up", '<div class="sm">Look inside a bracket, a root, a power of e, a denominator.</div>', "Inside a bracket", ""),
  (1, "up", '<div class="sm">Is its derivative there too? ' + hl("(up to a constant)") + '</div>', "its derivative", ""),
  (2, "pen", L(1, "choose u, find du"), "Choose u", ""),
  (3, "pen", L(2, "swap everything: no x left"), "Swap everything", ""),
  (4, "pen", L(3, "integrate in u"), "Integrate in u", ""),
  (4, "pen", L(4, "put x back"), "put x back", ""),]))
SCENES.append(dict(padtop=60, label="Example 1 · fixing a constant", beats=[
  "Example one. The integral of x, times e to the x squared.",
  "The inside is x squared, up in the power. So let u be x squared. Then d u d x is two x.",
  "That means d u is two x d x. We only have x d x, so halve both sides. x d x is one half d u.",
  "Now swap. We get one half, times the integral of e to the u, d u.",
  "Which is one half e to the u, plus c. Put x back. One half e to the x squared, plus c.",
  "And you can always check. Differentiate it, and the two x from the chain rule cancels the half."], els=[
  (0, "up", mono("Example 1"), None, ""),
  (0, "pen", P("∫ x e<sup>x²</sup> dx", "pen big2"), "x, times e", ""),
  (1, "pen", L(1, "u = x², &nbsp;du/dx = 2x"), "let u be", ""),
  (2, "pen", L(2, "x dx = " + frac("1", "2") + " du"), "x d x is one half", ""),
  (3, "pen", L(3, frac("1", "2") + " ∫ e<sup>u</sup> du = " + frac("1", "2") + " e<sup>u</sup> + c"), "one half, times the integral", ""),
  (4, "up", res("= ½ e<sup>x²</sup> + c"), "One half e to the x squared", ""),]))
SCENES.append(dict(padtop=40, label="Example 2 · changing the limits", beats=[
  "Example two has limits. The integral from zero to two, of three x squared, times the square root of x cubed plus one.",
  "Let u be x cubed plus one. Then d u is three x squared d x, which is exactly what we've got.",
  "Now the limits. Zero and two are x values. When x is zero, u is one. When x is two, u is eight plus one, which is nine.",
  "So it's the integral from one to nine, of u to the power of one half.",
  "That integrates to two thirds, u to the three on two. At nine, that power gives twenty seven. At one, it gives one.",
  "Two thirds of twenty six is fifty two over three. And because we changed the limits, we never had to go back to x."], els=[
  (0, "up", mono("Example 2 · a definite integral"), None, ""),
  (0, "pen", '<div class="pen big2">' + I("0", "2") + '3x² √(x³ + 1) dx</div>', "The integral from zero", ""),
  (1, "pen", L(1, "u = x³ + 1, &nbsp;du = 3x² dx", "wl s"), "Let u be", ""),
  (2, "pen", L(2, "x = 0 ⇒ " + hl("u = 1") + ", &nbsp;x = 2 ⇒ " + hl("u = 9"), "wl s"), "When x is zero", ""),
  (3, "pen", L(3, I("1", "9") + "u<sup>1/2</sup> du", "wl s"), "the integral from one", ""),
  (4, "pen", L(4, "= " + frac("2", "3") + " " + B("u<sup>3/2</sup>", "1", "9") + " = " + frac("2", "3") + " (27 − 1)", "wl s"), "two thirds, u", ""),
  (5, "up", res("= <b>52/3</b>", "res s"), "fifty two over", ""),]))
SCENES.append(dict(padtop=50, label="Example 3 · a leftover x", beats=[
  "Example three. The integral of x, times the square root of x plus one. This time the derivative of the inside is just one, so the x is left over.",
  "Try it anyway. Let u be x plus one, so d u equals d x.",
  "For the leftover x, rearrange. x is u minus one.",
  "So we have u minus one, times u to the one half. Expand that. u to the three on two, minus u to the one half.",
  "Integrate each term. Two fifths, u to the five on two, minus two thirds, u to the three on two, plus c.",
  "Then put x plus one back in for u."], els=[
  (0, "up", mono("Example 3 · a leftover x"), None, ""),
  (0, "pen", P("∫ x √(x + 1) dx", "pen big2"), "x, times the square root", ""),
  (1, "pen", L(1, "u = x + 1, &nbsp;du = dx", "wl s"), "Let u be", ""),
  (2, "pen", L(2, "so " + hl("x = u − 1"), "wl s"), "x is u minus", ""),
  (3, "pen", L(3, "∫ (u − 1)u<sup>1/2</sup> du = ∫ (u<sup>3/2</sup> − u<sup>1/2</sup>) du", "wl s"), "u minus one, times", ""),
  (4, "pen", L(4, "= " + frac("2", "5") + " u<sup>5/2</sup> − " + frac("2", "3") + " u<sup>3/2</sup> + c", "wl s"), "Two fifths", ""),
  (5, "up", res("= (2/5)(x + 1)<sup>5/2</sup> − (2/3)(x + 1)<sup>3/2</sup> + c", "res s"), "put x plus one", ""),]))
SCENES.append(dict(padtop=80, label="Back to the hook", beats=[
  "Back to two x, times x squared plus one, to the five.",
  "Let u be x squared plus one. Then d u is two x d x. There's that two x.",
  "So the whole integral is just u to the five, d u.",
  "Add one to the power, and divide by the new power. u to the six, over six, plus c.",
  "Put x back. x squared plus one, all to the six, over six, plus c. Three lines, and no expanding."], els=[
  (0, "pen", P("∫ 2x(x² + 1)⁵ dx", "pen big2"), "two x, times", ""),
  (1, "pen", L(1, "u = x² + 1, &nbsp;du = " + hl("2x dx")), "Let u be", ""),
  (2, "pen", L(2, "∫ u⁵ du"), "u to the five", ""),
  (3, "pen", L(3, "= " + frac("u⁶", "6") + " + c"), "u to the six", ""),
  (4, "up", res("= (x² + 1)⁶/6 + c"), "all to the six", ""),]))
SCENES.append(dict(padtop=60, label="Mistakes that cost marks", layout="mistakes", beats=[
  "Now, the mistakes that cost marks.",
  "Mistake one. Keeping the old limits. Take the integral from zero to two, of two x, times the bracket x squared plus one, all cubed. Students write u cubed, from zero to two.",
  "But those are x values. With u equal to x squared plus one, the limits become one and five.",
  "Mistake two. Swapping d x for d u for free. For x times cos of x squared, students write the integral of cos u, d u.",
  "But d u is two x d x, and we only have x d x. So you need a half out the front."], els=[
  (0, "up", '<div class="mid mr">Mistakes that cost marks</div>', None, ""),
  (1, "up", '<div class="mono gap">Mistake 1 · old limits, <span style="text-transform:none">2x(x² + 1)³ from x = 0 to 2</span></div>', None, ""),
  (1, "pen", bad(I("0", "2") + "u³ du"), "Students write", ""),
  (2, "pen", good(I("1", "5") + "u³ du"), "become one and five", ""),
  (3, "up", '<div class="mono gap">Mistake 2 · a missing constant, <span style="text-transform:none">∫ x cos(x²) dx</span></div>', None, ""),
  (3, "pen", bad("∫ cos u du"), "students write", ""),
  (4, "pen", good("(1/2) ∫ cos u du"), "you need a half", ""),]))
SCENES.append(dict(padtop=0, label="Exam-style question", pause=1, beats=[
  "Here's an exam style question. Use the substitution u equals cos x to find the exact value of the integral of tan x, from zero to pi on three.",
  "Pause the video and have a go first.",
  "Welcome back. First, write tan x as sine x over cos x.",
  "With u equal to cos x, d u is negative sine x d x. So sine x d x is negative d u.",
  "Now the limits. Cos of zero is one. Cos of pi on three is one half.",
  "So we have negative one over u, integrated from one to one half. Keep the limits in that order, even though the bottom one is bigger.",
  "That's negative log u, using the natural log. u is positive here, so we don't need absolute value signs. At one half, it's negative log of a half. At one, it's zero.",
  "Log of a half is negative log two, so negative log of a half is log two. So the exact value is the natural log of two."],
  right=graph("g1", 500, 440, (-0.35, 1.35), (-0.5, 2.6), [(lambda x: tan(x), "blue")], points=[(pi / 3, 3 ** 0.5)], shade=[(0, pi / 3)], labels=[(pi / 3 - 0.12, "π/3")]), right_beat=7, right_at="So the exact value", els=[
  (0, "up", exam("Use u = cos x to find the exact value of " + I("0", "π/3") + "tan x dx."), None, ""),
  (2, "pen", L(1, "tan x = " + frac("sin x", "cos x"), "wl s"), "sine x over", ""),
  (3, "pen", L(2, "du = −sin x dx ⇒ sin x dx = −du", "wl s"), "d u is negative", ""),
  (4, "pen", L(3, "x = 0 ⇒ u = 1, &nbsp;x = π/3 ⇒ u = 1/2", "wl s"), "Cos of zero", ""),
  (5, "pen", L(4, I("1", "1/2") + "−" + frac("1", "u") + " du = " + B("−ln u", "1", "1/2"), "wl s"), "negative one over u", ""),
  (6, "pen", L(5, "= −ln(1/2) − 0 = −(−ln 2)", "wl s"), "negative log of a half", ""),
  (7, "up", res("= <b>ln 2</b>", "res s"), "is log two", ""),]))
SCENES.append(dict(padtop=120, label="Summary", layout="center", beats=[
  "So, substitution in one line. Choose the inside as u, and swap everything. Fix any constant. If there are limits, change them too. If there aren't, put x back at the end.",
  "Next up is integrating powers of trig functions, where substitution does half the work.",
  SIGN], els=[
  (0, "up", '<div class="big">' + hl("u = the inside") + '</div>', None, ""),
  (0, "up", srow("du", "swap everything, fix constants"), "swap everything", ""),
  (0, "up", srow("limits?", "change them to u values", "pn"), "change them too", ""),
  (0, "up", srow("no limits?", "put x back, + c", "mr"), "put x back", ""),
  (1, "stamp", '<div class="tag gap">Next up: Integrating trig powers →</div>', None, ""),]))

YT = dict(title="Integration by Substitution in 4 Easy Steps",
    hook="How to do integration by substitution (u-substitution): how to choose u, find du, fix constants, change the limits of a definite integral, and handle a leftover x.",
    chapters=["The integral you shouldn't expand", "The chain rule backwards", "How to choose u", "Example 1: fixing a constant", "Example 2: changing the limits",
              "Example 3: a leftover x", "Back to the opening integral", "Common mistakes that cost marks", "Exam-style question: integral of tan x", "Summary"],
    covered=["Recognising a function multiplied by the derivative of its inside", "Choosing u and finding du", "Changing the limits in a definite integral",
             "What to do when an x is left over", "The integral of tan x"],
    assumes="the chain rule and basic integrals",
    problems=[(3, "Find the integral of x e^(x²)."), (4, "Evaluate the integral of 3x²√(x³ + 1) from 0 to 2."), (5, "Find the integral of x√(x + 1)."),
              (6, "Find the integral of 2x(x² + 1)⁵."), (8, "Find the exact value of the integral of tan x from 0 to π/3.")],
    tags=["integration by substitution", "u substitution", "how to choose u", "change of limits", "integral of tan x", "reverse chain rule", "definite integral substitution",
          "specialist maths", "extension 1", "calculus"],
    hashtags=["maths", "calculus", "integration"])
THUMB = dict(title_a="INTEGRATE BY", title_b="u-SUB", pen="∫ 2x(x² + 1)⁵ dx",
    head='<span class="strike">EXPAND<b></b></span><br><span class="hlwrap">SWAP IT<b></b></span>', stamp_big="du", stamp_small="= 2x dx")
SHORTS = [dict(title="Never expand this integral", scenes=[0, 6], caption_hook="Don't expand it. Swap it.")]
