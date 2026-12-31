"""Integrating trig powers using identities (SCA04)."""
from math import sin, cos, pi
from lib import graph, TICK, CROSS, hl, strike, frac, num

ID = "SCA04"
TITLE = "Integrating trig powers"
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
  "Integrate sine squared x. Quick, what's your first instinct?",
  "If you said sine cubed over three, you're in good company. And it's wrong.",
  "Differentiate it and you get sine squared x, times cos x. There's an extra cos. You can't integrate this one directly. You have to rewrite it first."], els=[
  (0, "up", mono("Specialist · calculus"), None, ""),
  (0, "pen", P("∫ sin²x dx"), "sine squared", ""),
  (1, "pen", '<div class="pen big2 gap">' + strike("sin³x/3 + c") + '</div>', "sine cubed", ""),
  (2, "stamp", '<div class="tag gap">Rewrite it first.</div>', "You have to rewrite", ""),]))
SCENES.append(dict(padtop=60, label="The two key identities", beats=[
  "The problem is the square. So we use an identity that gets rid of it. The double angle formula for cos.",
  "Cos two x equals one minus two sine squared x. Rearrange that for sine squared.",
  "Sine squared x is one half, times one minus cos two x.",
  "Cos two x also equals two cos squared x, minus one. So cos squared x is one half, times one plus cos two x.",
  "No squares on the right hand side, so we can integrate both. The graph shows why it works. Sine squared is just a cos wave, flipped, squashed, and sitting around one half."],
  right=graph("g1", 560, 460, (-0.5, 6.8), (-1.25, 1.5), [(lambda x: sin(x) ** 2, "blue"), (lambda x: 0.5, "maroon")], labels=[(pi, "π"), (2 * pi - 0.45, "2π")]), right_beat=4, right_at="The graph shows", els=[
  (0, "up", mono("Double angle formulas for cos"), None, ""),
  (1, "pen", L(1, "cos 2x = 1 − 2 sin²x", "wl s"), "Cos two x equals", ""),
  (2, "pen", '<div class="pen big2">' + hl("sin²x = (1/2)(1 − cos 2x)") + '</div>', "Sine squared x is", ""),
  (3, "pen", L(2, "cos 2x = 2 cos²x − 1", "wl s"), "Cos two x also", ""),
  (3, "pen", '<div class="pen big2">' + hl("cos²x = (1/2)(1 + cos 2x)") + '</div>', "So cos squared", ""),]))
SCENES.append(dict(padtop=60, label="Which tool?", beats=[
  "Before any working, look at the powers. They tell you which tool to use.",
  "If every power is even, use the double angle identities.",
  "If there's an odd power, peel one factor off, and turn the rest into the other function using sine squared plus cos squared equals one. Then substitute.",
  "And for tan squared, use tan squared equals sec squared minus one. That integrates to tan x minus x, plus c."], els=[
  (0, "up", '<div class="mid">Look at the powers</div>', None, ""),
  (1, "pen", L(1, "all even → " + hl("double angle")), "every power is even", ""),
  (2, "pen", L(2, "one odd → " + hl("peel one off")), "peel one factor", ""),
  (2, "up", '<div class="sm">then use sin²x + cos²x = 1, and substitute</div>', "sine squared plus", ""),
  (3, "pen", L(3, "tan²x = sec²x − 1"), "tan squared equals", ""),
  (3, "up", '<div class="sm">∫ tan²x dx = tan x − x + c</div>', "That integrates", ""),]))
SCENES.append(dict(padtop=90, label="Example 1 · an even power", beats=[
  "Example one. The integral of cos squared of three x.",
  "The power is even, so use the double angle identity. Here's the catch. The angle doubles. Double three x is six x.",
  "So cos squared three x is one half, times one plus cos six x.",
  "Now integrate. One gives x. Cos six x gives sine six x, over six.",
  "Multiply through by the half. x over two, plus sine six x over twelve, plus c."], els=[
  (0, "up", mono("Example 1 · even power"), None, ""),
  (0, "pen", P("∫ cos²(3x) dx", "pen big2"), "cos squared", ""),
  (1, "pen", L(1, "double the angle: 3x → " + hl("6x")), "The angle doubles", ""),
  (2, "pen", L(2, "= " + frac("1", "2") + " ∫ (1 + cos 6x) dx"), "one half, times", ""),
  (3, "pen", L(3, "= " + frac("1", "2") + " (x + " + frac("sin 6x", "6") + ") + c"), "One gives x", ""),
  (4, "up", res("= x/2 + (sin 6x)/12 + c"), "x over two", ""),]))
SCENES.append(dict(padtop=60, label="Example 2 · an odd power", beats=[
  "Example two. The integral of sine cubed x. Odd power, so peel one off.",
  "Write it as sine squared x, times sine x. Then swap sine squared for one minus cos squared.",
  "Now everything is in cos, except for one sine x, which is ready to be the d u. Let u be cos x. Then d u is negative sine x d x, so sine x d x is negative d u.",
  "So we have negative the integral of one minus u squared. That's negative u, plus u cubed over three.",
  "Put cos back. Negative cos x, plus cos cubed x over three, plus c."], els=[
  (0, "up", mono("Example 2 · odd power"), None, ""),
  (0, "pen", P("∫ sin³x dx", "pen big2"), "sine cubed", ""),
  (1, "pen", L(1, "= ∫ (1 − cos²x) " + hl("sin x dx")), "one minus cos", ""),
  (2, "pen", L(2, "u = cos x, &nbsp;du = −sin x dx"), "Let u be", ""),
  (3, "pen", L(3, "= −∫ (1 − u²) du = −u + " + frac("u³", "3") + " + c"), "negative the integral", ""),
  (4, "up", res("= −cos x + (cos³x)/3 + c"), "Negative cos x", ""),]))
SCENES.append(dict(padtop=60, label="Example 3 · a product", beats=[
  "Example three. Sine squared x, times cos cubed x. One even, one odd. The odd one tells you what to do.",
  "Peel off one cos. That leaves cos squared, which is one minus sine squared.",
  "Everything else is in sine now, so let u be sine x. Then d u is cos x d x. No minus sign this time.",
  "We get the integral of u squared, times one minus u squared. Expand it. u squared, minus u to the four.",
  "So the answer is sine cubed x over three, minus sine to the five x over five, plus c."], els=[
  (0, "up", mono("Example 3 · one odd power"), None, ""),
  (0, "pen", P("∫ sin²x cos³x dx", "pen big2"), "Sine squared x", ""),
  (1, "pen", L(1, "= ∫ sin²x (1 − sin²x) " + hl("cos x dx")), "one minus sine", ""),
  (2, "pen", L(2, "u = sin x, &nbsp;du = cos x dx"), "let u be", ""),
  (3, "pen", L(3, "= ∫ u²(1 − u²) du = ∫ (u² − u⁴) du"), "the integral of u", ""),
  (4, "up", res("= (sin³x)/3 − (sin⁵x)/5 + c"), "sine cubed x over", ""),]))
SCENES.append(dict(padtop=80, label="Back to the hook", beats=[
  "Back to the integral of sine squared x. Even power, so use the double angle identity.",
  "Sine squared x is one half, times one minus cos two x.",
  "Integrate inside the bracket. One gives x. Cos two x gives sine two x, over two.",
  "Then multiply by the half. x over two, minus sine two x over four, plus c.",
  "Check it. The derivative is one half, minus one half cos two x. And that is sine squared x."], els=[
  (0, "pen", P("∫ sin²x dx", "pen big2"), "the integral of", ""),
  (1, "pen", L(1, "= " + frac("1", "2") + " ∫ (1 − cos 2x) dx"), "one half, times", ""),
  (2, "pen", L(2, "= " + frac("1", "2") + " (x − " + frac("sin 2x", "2") + ") + c"), "One gives x", ""),
  (3, "pen", L(3, "= " + hl("x/2 − (sin 2x)/4 + c")), "x over two", ""),
  (4, "up", res("derivative: ½ − ½ cos 2x = sin²x"), "The derivative is", ""),]))
SCENES.append(dict(padtop=80, label="Mistakes that cost marks", layout="mistakes", beats=[
  "Now, the mistakes that cost marks.",
  "Mistake one. Forgetting to double the angle. For sine squared of three x, students write one half, times one minus cos three x.",
  "The identity doubles whatever angle you've got. So it's cos six x.",
  "Mistake two. Mixing up the signs. Students write sine squared x with a plus.",
  "Test it at x equals zero. Sine of zero is zero, so the right hand side has to be zero. One minus one works. One plus one doesn't. So sine squared has the minus."], els=[
  (0, "up", '<div class="mid mr">Mistakes that cost marks</div>', None, ""),
  (1, "up", mono("Mistake 1 · the angle", "mono gap"), None, ""),
  (1, "pen", bad("sin²(3x) = (1/2)(1 − cos 3x)"), "students write", ""),
  (2, "pen", good("sin²(3x) = (1/2)(1 − cos 6x)"), "So it's cos six", ""),
  (3, "up", mono("Mistake 2 · the sign", "mono gap"), None, ""),
  (3, "pen", bad("sin²x = (1/2)(1 + cos 2x)"), "Students write", ""),
  (4, "pen", good("sin²x = (1/2)(1 − cos 2x)"), "So sine squared has", ""),]))
SCENES.append(dict(padtop=0, label="Exam-style question", pause=1, beats=[
  "Here's an exam style question. Find the exact value of the integral of sine squared x, cos squared x, from zero to pi on four.",
  "Pause the video and have a go first.",
  "Welcome back. Both powers are even, so it's double angles. But there's a neat first step. Sine two x is two sine x cos x. So sine x times cos x is one half sine two x.",
  "Square both sides. Sine squared x, cos squared x, is one quarter, times sine squared of two x.",
  "Now use the identity on sine squared of two x. The angle doubles again, to four x. One quarter times one half is one eighth, so it's one eighth, times one minus cos four x.",
  "Integrate. One eighth, times x minus sine four x over four, from zero to pi on four.",
  "At pi on four, sine four x is sine pi, which is zero. At zero, everything is zero.",
  "So all that's left is one eighth of pi on four. The exact value is pi over thirty two."],
  right=graph("g2", 460, 380, (-0.2, 1.7), (-0.06, 0.32), [(lambda x: (sin(x) * cos(x)) ** 2, "blue")], shade=[(0, pi / 4)], labels=[(pi / 4 - 0.07, "π/4")]), right_beat=7, right_at="The exact value", els=[
  (0, "up", exam("Find the exact value of " + I("0", "π/4") + "sin²x cos²x dx."), None, ""),
  (2, "pen", L(1, "sin x cos x = (1/2) sin 2x", "wl s"), "So sine x times", ""),
  (3, "pen", L(2, "sin²x cos²x = (1/4) sin²(2x)", "wl s"), "is one quarter", ""),
  (4, "pen", L(3, "= (1/8)(1 − cos 4x)", "wl s"), "it's one eighth", ""),
  (5, "pen", L(4, "∫ = " + frac("1", "8") + " " + B("x − " + frac("sin 4x", "4"), "0", "π/4"), "wl s"), "One eighth, times x", ""),
  (7, "up", res("= (1/8)(π/4) = <b>π/32</b>", "res s"), "one eighth of pi", ""),]))
SCENES.append(dict(padtop=120, label="Summary", layout="center", beats=[
  "So, look at the powers first. All even, use the double angle identities. One odd, peel a factor off and substitute. And whenever you use a double angle, double the angle you've actually got.",
  "Next up is integration with partial fractions.",
  SIGN], els=[
  (0, "up", '<div class="big">' + hl("Look at the powers") + '</div>', None, ""),
  (0, "up", srow("all even", "(1/2)(1 ± cos 2x)"), "All even", ""),
  (0, "up", srow("one odd", "peel one off, substitute", "pn"), "One odd", ""),
  (0, "up", srow("3x → 6x", "double the angle you have", "mr"), "double the angle you", ""),
  (1, "stamp", '<div class="tag gap">Next up: Partial fractions →</div>', None, ""),]))

YT = dict(title="Integrating sin²x and Trig Powers: 2 Rules",
    hook="How to integrate sin²x, cos²x and other trig powers: use double angle identities for even powers, and split off one factor for odd powers like sin³x and sin²x cos³x.",
    chapters=["Why sin³x/3 is wrong", "The two key identities", "Even or odd: which tool?", "Example 1: integral of cos²(3x)", "Example 2: integral of sin³x",
              "Example 3: integral of sin²x cos³x", "Back to the integral of sin²x", "Common mistakes that cost marks", "Exam-style question: sin²x cos²x", "Summary"],
    covered=["Rewriting sin²x and cos²x with double angle identities", "Odd powers: peel off one factor and substitute", "Products of powers of sine and cos",
             "The integral of tan²x", "Exact values of definite integrals"],
    assumes="double angle formulas and integration by substitution",
    problems=[(3, "Find the integral of cos²(3x)."), (4, "Find the integral of sin³x."), (5, "Find the integral of sin²x cos³x."), (6, "Find the integral of sin²x."),
              (8, "Find the exact value of the integral of sin²x cos²x from 0 to π/4.")],
    tags=["integral of sin^2 x", "integral of cos^2 x", "integrating trig powers", "integral of sin^3 x", "double angle identities", "trig integrals",
          "pythagorean identity", "specialist maths", "extension 1", "calculus"],
    hashtags=["maths", "calculus", "integration"])
THUMB = dict(title_a="TRIG POWER", title_b="INTEGRALS", pen="∫ sin²x dx",
    head='REWRITE<br><span class="hlwrap">IT FIRST<b></b></span>', stamp_big="2x", stamp_small="cos 2x")
SHORTS = [dict(title="The integral of sin²x isn't sin³x/3", scenes=[0, 6], caption_hook="It's not sin cubed over three.")]
