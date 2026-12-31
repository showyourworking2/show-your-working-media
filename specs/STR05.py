"""Proving trig identities and solving harder trig equations (STR05)."""
from math import sin, cos, tan, pi, radians, sqrt
from lib import graph, argand, circ, TICK, CROSS, hl, strike, frac, num

ID = "STR05"
TITLE = "Harder trig identities and equations"
FOOTER = "Further trig"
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
SCENES.append(dict(padtop=110, label="The hook", layout="center", beats=[
  "Solve sine two x equals sine x, for x from zero to two pi.",
  "Expand the left side. Two sine x cos x equals sine x. Divide both sides by sine x, and cos x is a half. That gives two answers.",
  "But there are five. One line of that working threw away three correct solutions. Did you spot which one?"], els=[
  (0, "up", mono("Trigonometry · harder equations"), None, ""),
  (0, "pen", P("sin 2x = sin x"), "sine two x equals", ""),
  (0, "up", '<div class="sm">0 ≤ x ≤ 2π</div>', "from zero to", ""),
  (1, "pen", '<div class="pen">2 sin x cos x = sin x</div>', "Two sine x cos x", ""),
  (1, "pen", '<div class="pen gap">' + strike("cos x = 1/2, 2 answers") + '</div>', "That gives two", ""),
  (2, "stamp", '<div class="tag gap">There are 5.</div>', "there are five", ""),]))
SCENES.append(dict(padtop=70, label="Proving identities", beats=[
  "We'll do identities first, then equations. To prove an identity, you start with one side, and turn it into the other.",
  "Pick the messier side. It's easier to simplify than to complicate.",
  "Write everything in sine and cos. Put fractions over a common denominator. And look for sine squared plus cos squared, or a double angle.",
  "Example one. Prove that cot theta minus tan theta equals two cot two theta.",
  "Start on the left. Cos over sine, minus sine over cos. Common denominator. Cos squared minus sine squared, over sine cos.",
  "The top is cos two theta. The bottom is half of sine two theta. Dividing by a half doubles it.",
  "So it's two cos two theta over sine two theta. Two cot two theta."], els=[
  (1, "up", '<div class="sm">Messier side. sin and cos. One fraction. Double angles.</div>', "Pick the messier", ""),
  (3, "pen", '<div class="pen gap">Prove cot θ − tan θ = 2 cot 2θ</div>', "cot theta minus", ""),
  (4, "pen", L(1, "LHS = " + frac("cos θ", "sin θ") + " − " + frac("sin θ", "cos θ") + " = " + frac("cos²θ − sin²θ", "sin θ cos θ"), "wl s"), "Cos over sine", ""),
  (5, "pen", L(2, "= " + frac("cos 2θ", "(1/2) sin 2θ"), "wl s"), "The top is", ""),
  (6, "up", res("= 2 cot 2θ = RHS"), "Two cot two", ""),]))
SCENES.append(dict(padtop=0, label="The t formulas", beats=[
  "Next tool. The t formulas. Let t equal tan of half theta. Then sine, cos and tan of theta can all be written using t.",
  "Draw a right angled triangle with angle half theta. Opposite t, adjacent one. The hypotenuse is root one plus t squared. So sine of half theta is t over that root, and cos of half theta is one over that root.",
  "Sine theta is two sine half theta cos half theta. That's two t over one plus t squared.",
  "Cos theta is cos squared minus sine squared of the half angle. One minus t squared, over one plus t squared.",
  "Example two. Prove that one minus cos theta, over sine theta, equals tan of half theta.",
  "One minus cos theta is two t squared over one plus t squared. Sine theta is two t over one plus t squared. Divide them, and you get t."],
  right=argand("g0", 460, 440, (-0.6, 4.6), (-0.9, 3.9), curves=[([(0.2, 0.2), (3.8, 0.2), (3.8, 3.2), (0.2, 0.2)], "blue"), (circ(0.2, 0.2, 0.9, 0, 39.8), "maroon")], labels=[(2, -0.45, "1", "middle"), (4, 1.6, "t", "start"), (1.75, 2.1, "√(1 + t²)", "end"), (1.3, 0.4, "θ/2", "start")], axes=("", "")).replace('class="axis"', 'class="axis" style="display:none"'), right_beat=1, right_at="Draw a right", els=[
  (0, "pen", '<div class="pen">' + hl("t = tan(θ/2)") + '</div>', "Let t equal", ""),
  (1, "up", '<div class="sm">sin(θ/2) = t/√(1 + t²), &nbsp;cos(θ/2) = 1/√(1 + t²)</div>', "So sine of half", ""),
  (2, "pen", L(1, "sin θ = " + frac("2t", "1 + t²"), "wl s"), "That's two t", ""),
  (3, "pen", L(2, "cos θ = " + frac("1 − t²", "1 + t²"), "wl s"), "One minus t squared", ""),
  (4, "pen", '<div class="pen gap">Prove ' + frac("1 − cos θ", "sin θ") + ' = tan(θ/2)</div>', "one minus cos theta, over", ""),
  (5, "pen", L(3, "1 − cos θ = 2t²/(1 + t²)", "wl s"), "One minus cos theta is", ""),
  (5, "up", res("2t² ÷ 2t = t = tan(θ/2)", "res s"), "Divide them", ""),]))
SCENES.append(dict(padtop=70, label="Example 3 · an equation with t", beats=[
  "Example three. Solve sine theta plus cos theta equals negative one, for theta from zero to two pi.",
  "Use the t formulas, and multiply through by one plus t squared. Two t, plus one minus t squared, equals negative one minus t squared.",
  "The t squared terms cancel. Two t is negative two, so t is negative one.",
  "Tan of half theta is negative one. Half theta runs from zero to pi, so it's three pi on four. Theta is three pi on two.",
  "But there's a trap. Tan of half theta doesn't exist when theta is pi, so this method can't see it. Always test pi by hand.",
  "Sine pi plus cos pi is zero minus one. Negative one. It works. So the answers are pi and three pi on two."], els=[
  (0, "pen", '<div class="pen">sin θ + cos θ = −1, &nbsp;0 ≤ θ ≤ 2π</div>', "sine theta plus", ""),
  (1, "pen", L(1, "2t + 1 − t² = −(1 + t²)"), "Two t, plus", ""),
  (2, "pen", L(2, "2t = −2 ⇒ t = −1"), "Two t is negative", ""),
  (3, "pen", L(3, "θ/2 = 3π/4 ⇒ θ = 3π/2"), "so it's three pi", ""),
  (4, "pen", L(4, hl("test θ = π:") + " &nbsp;0 + (−1) = −1, works"), "Always test pi", ""),
  (5, "up", res("<b>θ = π, &nbsp;3π/2</b>"), "So the answers", ""),]))
SCENES.append(dict(padtop=60, label="General solutions", beats=[
  "Sometimes there's no domain, and they want every solution. That's a general solution. n stands for any integer.",
  "For cos x equals cos alpha, x is plus or minus alpha, plus two n pi.",
  "For sine x equals sine alpha, x is alpha plus two n pi, or pi minus alpha plus two n pi.",
  "Tan repeats every pi. So for tan x equals tan alpha, it's alpha plus n pi.",
  "Example four. Solve cos two x equals one half. The angle is two x, so two x is plus or minus pi on three, plus two n pi.",
  "Now halve everything, including the two n pi. x is plus or minus pi on six, plus n pi."], els=[
  (1, "pen", L(1, "cos x = cos α: &nbsp;x = ±α + 2nπ", "wl s"), "x is plus or minus alpha", ""),
  (2, "pen", L(2, "sin x = sin α: &nbsp;x = α + 2nπ &nbsp;or&nbsp; π − α + 2nπ", "wl s"), "x is alpha plus", ""),
  (3, "pen", L(3, "tan x = tan α: &nbsp;x = α + nπ", "wl s"), "it's alpha plus", ""),
  (4, "pen", '<div class="pen gap">cos 2x = 1/2</div>', "cos two x equals", ""),
  (4, "pen", L(4, "2x = ±π/3 + 2nπ"), "so two x is", ""),
  (5, "up", res("<b>x = ±π/6 + nπ</b>, &nbsp;n any integer"), "x is plus or minus pi", ""),]))
SCENES.append(dict(padtop=70, label="Back to the hook", beats=[
  "Back to sine two x equals sine x. The bad step was dividing by sine x. You can't divide by zero, and sine x might be zero.",
  "So don't divide. Expand, and bring everything to one side. Two sine x cos x, minus sine x, equals zero.",
  "Factorise. Sine x, times two cos x minus one, is zero.",
  "Sine x is zero at zero, pi and two pi. Those are the three that went missing.",
  "Cos x is a half at pi on three, and five pi on three. Five solutions, and on the graph, five crossing points."],
  right=graph("g1", 600, 480, (-0.4, 6.8), (-1.5, 1.6), [(lambda x: sin(2 * x), "blue"), (lambda x: sin(x), "maroon")], points=[(0, 0), (pi / 3, sin(pi / 3)), (pi, 0), (5 * pi / 3, sin(5 * pi / 3)), (2 * pi, 0)], labels=[(pi - 0.35, -0.55, "π"), (2 * pi - 0.1, -0.35, "2π")]), right_beat=4, right_at="on the graph", els=[
  (0, "pen", P("sin 2x = sin x", "pen big2"), "sine two x equals", ""),
  (1, "pen", L(1, "2 sin x cos x − sin x = 0"), "Two sine x cos x", ""),
  (2, "pen", L(2, hl("sin x (2 cos x − 1) = 0")), "Sine x, times", ""),
  (3, "pen", L(3, "sin x = 0: &nbsp;x = 0, π, 2π"), "Sine x is zero at", ""),
  (4, "pen", L(4, "cos x = 1/2: &nbsp;x = π/3, 5π/3"), "Cos x is a half", ""),
  (4, "up", res("5 solutions"), "Five solutions", ""),]))
SCENES.append(dict(padtop=80, label="Mistakes that cost marks", layout="mistakes", beats=[
  "Now, the mistakes that cost marks.",
  "Mistake one. Treating an identity like an equation. Students write the whole statement down, then move things across both sides until it says zero equals zero.",
  "That assumes the answer. Start with one side only, and finish with the other. Left side, equals, equals, equals, right side.",
  "Mistake two. Halving only part of a general solution. From two x equals plus or minus pi on three plus two n pi, students write x equals plus or minus pi on six, plus two n pi.",
  "The two n pi gets halved too. It's plus n pi. Otherwise you've lost half of the solutions."], els=[
  (0, "up", '<div class="mid mr">Mistakes that cost marks</div>', None, ""),
  (1, "up", mono("Mistake 1 · proving an identity", "mono gap"), None, ""),
  (1, "pen", bad("LHS = RHS ⇒ … ⇒ 0 = 0"), "then move things", ""),
  (2, "pen", good("LHS = … = … = RHS"), "Left side, equals", ""),
  (3, "up", '<div class="mono gap" style="text-transform:none">MISTAKE 2 · 2x = ±π/3 + 2nπ</div>', None, ""),
  (3, "pen", bad("x = ±π/6 + 2nπ"), "students write", ""),
  (4, "pen", good("x = ±π/6 + nπ"), "It's plus n pi", ""),]))
SCENES.append(dict(padtop=0, label="Exam-style question", pause=1, beats=[
  "Here's an exam style question. Part a. Prove that cos three theta equals four cos cubed theta minus three cos theta. Part b. Hence solve eight cos cubed theta minus six cos theta equals one, for theta from zero to pi.",
  "Pause the video and have a go first.",
  "Welcome back. Part a. Split three theta into two theta plus theta. That's cos two theta cos theta, minus sine two theta sine theta.",
  "Use two cos squared minus one for cos two theta, and two sine cos for sine two theta.",
  "Swap sine squared for one minus cos squared. Now it's two cos cubed, minus cos, minus two cos, plus two cos cubed. That's four cos cubed theta minus three cos theta.",
  "Part b. Eight cos cubed minus six cos is double part a. So two cos three theta is one, and cos three theta is a half.",
  "Three theta runs from zero to three pi. So three theta is pi on three, five pi on three, or seven pi on three.",
  "Divide by three. Theta is pi on nine, five pi on nine, or seven pi on nine."], els=[
  (0, "up", exam("(a) Prove cos 3θ = 4cos³θ − 3cos θ. (b) Hence solve 8cos³θ − 6cos θ = 1, 0 ≤ θ ≤ π."), None, ""),
  (2, "pen", L(1, "cos 2θ cos θ − sin 2θ sin θ", "wl s"), "That's cos two", ""),
  (3, "pen", L(2, "= (2cos²θ − 1)cos θ − 2 sin²θ cos θ", "wl s"), "Use two cos", ""),
  (4, "pen", L(3, "= 2cos³θ − cos θ − 2(1 − cos²θ)cos θ", "wl s"), "Swap sine squared", ""),
  (4, "up", res("(a) = 4cos³θ − 3cos θ", "res s"), "That's four cos", ""),
  (5, "pen", L(4, "2 cos 3θ = 1 ⇒ cos 3θ = 1/2", "wl s"), "So two cos three", ""),
  (6, "pen", L(5, "0 ≤ 3θ ≤ 3π: &nbsp;3θ = π/3, 5π/3, 7π/3", "wl s"), "Three theta runs", ""),
  (7, "up", res("(b) θ = π/9, 5π/9, 7π/9", "res s"), "Theta is pi", ""),]))
SCENES.append(dict(padtop=130, label="Summary", layout="center", beats=[
  "So, for an identity, start with the messier side and finish with the other. For an equation, factorise, and never divide by something that could be zero. With the t formulas, test pi by hand. And halve every part of a general solution.",
  "Next up is trigonometry in three dimensions.",
  SIGN], els=[
  (0, "up", '<div class="mid">' + hl("Factorise. Don't divide.") + '</div>', None, ""),
  (0, "up", srow("identity", "LHS = … = RHS"), "start with the messier", ""),
  (0, "up", srow("t = tan(θ/2)", "test θ = π by hand", "pn"), "With the t formulas", ""),
  (0, "up", srow("+ 2nπ", "halve that part too", "mr"), "And halve every", ""),
  (1, "stamp", '<div class="tag gap">Next up: Trig in 3D →</div>', None, ""),]))

YT = dict(title="Harder Trig Equations: sin 2x = sin x Has 5 Solutions",
    hook="How to prove trig identities and solve harder trig equations: double angles, the t formulas, general solutions, and why dividing by sin x loses answers.",
    chapters=["The 3 missing solutions", "Proving identities, with an example", "The t formulas", "Example 3: solving an equation with t", "General solutions", "Back to sin 2x = sin x",
              "Common mistakes that cost marks", "Exam-style question: cos 3θ", "Summary"],
    covered=["A strategy for proving trig identities", "The t formulas and where they come from", "Checking θ = π when you use t", "General solutions for sin, cos and tan", "Proving and using the formula for cos 3θ"],
    assumes="double angle formulas and exact trig values",
    problems=[(1, "Prove cot θ − tan θ = 2 cot 2θ."), (2, "Prove (1 − cos θ)/sin θ = tan(θ/2)."), (3, "Solve sin θ + cos θ = −1 for θ from 0 to 2π."), (4, "Find the general solution of cos 2x = 1/2."),
              (5, "Solve sin 2x = sin x for x from 0 to 2π."), (7, "Prove cos 3θ = 4cos³θ − 3cos θ, and hence solve 8cos³θ − 6cos θ = 1 for θ from 0 to π.")],
    tags=["trig equations", "trig identities", "proving trig identities", "t formulas", "general solution trig", "sin 2x = sin x", "cos 3 theta", "double angle equations",
          "specialist maths", "extension 1"],
    hashtags=["maths", "trigonometry", "trigequations"])
THUMB = dict(title_a="HARDER", title_b="TRIG", pen="2 sin x cos x = sin x",
    head='DON\'T<br><span class="strike">DIVIDE<b></b></span>', stamp_big="5", stamp_small="answers")
SHORTS = [dict(title="Why dividing by sin x loses 3 answers", scenes=[0, 5], caption_hook="This one step throws away 3 answers.")]
