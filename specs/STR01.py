"""Compound and double angle formulas (STR01)."""
from math import sin, cos, tan, pi, radians, sqrt
from lib import graph, argand, circ, TICK, CROSS, hl, strike, frac, num

ID = "STR01"
TITLE = "Compound and double angles"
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
  "Theta is an acute angle, and sine theta is three fifths. What's sine of two theta?",
  "Double it? Six fifths? That's bigger than one, and sine can never be bigger than one. So that's impossible.",
  "The answer is twenty four over twenty five. Doubling the angle doesn't double the sine. Here's what it does do."], els=[
  (0, "up", mono("Trigonometry · double angles"), None, ""),
  (0, "pen", P("sin θ = " + frac("3", "5") + ", &nbsp;sin 2θ = ?"), "sine theta is three", ""),
  (1, "pen", '<div class="pen big2 gap">' + strike("6/5") + '</div>', "Six fifths", ""),
  (2, "stamp", '<div class="tag gap">24/25</div>', "twenty four over", ""),]))
SCENES.append(dict(padtop=60, label="Compound angles", beats=[
  "Start with the compound angle formulas. These are for the sine, cos or tan of a sum or a difference.",
  "Sine of A plus B is sine A cos B, plus cos A sine B. Sine mixes them, and keeps the sign. For A minus B, the plus becomes a minus.",
  "Cos of A plus B is cos A cos B, minus sine A sine B. Cos keeps them together, and flips the sign. For A minus B, you get a plus.",
  "Tan of A plus B is tan A plus tan B, over one minus tan A tan B. That's just sine over cos, with everything divided by cos A cos B. For A minus B, swap both signs.",
  "Say it like this. Sine, mixed, same sign. Cos, matched, opposite sign."], els=[
  (1, "pen", L(1, "sin(A + B) = sin A cos B + cos A sin B"), "Sine of A plus B is", ""),
  (2, "pen", L(2, "cos(A + B) = cos A cos B − sin A sin B"), "Cos of A plus B is", ""),
  (3, "pen", L(3, "tan(A + B) = " + frac("tan A + tan B", "1 − tan A tan B")), "Tan of A plus B is", ""),
  (4, "up", '<div class="sm gap">sin: ' + hl("mixed, same sign") + ' &nbsp;&nbsp; cos: ' + hl("matched, opposite sign") + '</div>', "Sine, mixed", ""),]))
SCENES.append(dict(padtop=60, label="Double angles", beats=[
  "Now the double angles. You don't need to learn them separately. Just put B equal to A.",
  "Sine of A plus A is sine A cos A, plus cos A sine A. So sine two A is two sine A cos A.",
  "Cos of A plus A is cos squared A, minus sine squared A.",
  "And because sine squared plus cos squared is one, there are two more versions. Two cos squared A minus one. Or one minus two sine squared A.",
  "Pick whichever one suits the question. And tan two A is two tan A, over one minus tan squared A."], els=[
  (0, "up", '<div class="mid">Put ' + hl("B = A") + '</div>', "put B equal", ""),
  (1, "pen", L(1, "sin 2A = 2 sin A cos A"), "So sine two A", ""),
  (2, "pen", L(2, "cos 2A = cos²A − sin²A"), "Cos of A plus A", ""),
  (3, "pen", '<div class="pen" style="margin-left:3.1em">= 2cos²A − 1</div>', "Two cos squared", ""),
  (3, "pen", '<div class="pen" style="margin-left:3.1em">= 1 − 2sin²A</div>', "Or one minus", ""),
  (4, "pen", L(3, "tan 2A = " + frac("2 tan A", "1 − tan²A")), "And tan two A", ""),]))
SCENES.append(dict(padtop=70, label="Example 1 · an exact value", beats=[
  "Example one. Find the exact value of tan seventy five degrees.",
  "Split seventy five into angles you know. Forty five plus thirty.",
  "Tan forty five is one. Tan thirty is one over root three. So it's one plus one over root three, over one minus one over root three.",
  "Multiply the top and bottom by root three. Root three plus one, over root three minus one.",
  "Now rationalise. Multiply the top and bottom by root three plus one. The top is four plus two root three. The bottom is three minus one, which is two.",
  "So tan seventy five is two plus root three. About three point seven, which makes sense for a steep angle."], els=[
  (0, "pen", '<div class="pen">tan 75° = tan(45° + 30°)</div>', "tan seventy five", ""),
  (2, "pen", L(1, "= " + frac("1 + 1/√3", "1 − 1/√3"), "wl s"), "So it's one plus", ""),
  (3, "pen", L(2, "= " + frac("√3 + 1", "√3 − 1"), "wl s"), "Root three plus one, over", ""),
  (4, "pen", L(3, "= " + frac("(√3 + 1)²", "3 − 1") + " = " + frac("4 + 2√3", "2"), "wl s"), "Now rationalise", ""),
  (5, "up", res("tan 75° = <b>2 + √3</b> ≈ 3.73"), "So tan seventy", ""),]))
SCENES.append(dict(padtop=60, label="Example 2 · watch the quadrant", beats=[
  "Example two. A is acute with sine A equal to four fifths. B is obtuse with sine B equal to twelve thirteenths. Find sine of A plus B.",
  "We need both cosines. A is in a three, four, five triangle, so cos A is three fifths.",
  "B is in a five, twelve, thirteen triangle, so the size is five thirteenths. But B is obtuse, in the second quadrant, so cos B is negative.",
  "Now the formula. Sine A cos B is four fifths times negative five thirteenths. That's negative twenty over sixty five.",
  "Cos A sine B is three fifths times twelve thirteenths. Thirty six over sixty five.",
  "Add them. Sixteen over sixty five."], els=[
  (0, "pen", '<div class="pen">sin A = 4/5 (acute), &nbsp;sin B = 12/13 (obtuse)</div>', "sine A equal", ""),
  (1, "pen", L(1, "cos A = 3/5"), "so cos A is", ""),
  (2, "pen", L(2, "cos B = " + hl("−5/13") + " &nbsp;(2nd quadrant)"), "so cos B is", ""),
  (3, "pen", L(3, "sin A cos B = −20/65"), "Sine A cos B is", ""),
  (4, "pen", L(4, "cos A sin B = 36/65"), "Cos A sine B is", ""),
  (5, "up", res("sin(A + B) = <b>16/65</b>"), "Sixteen over", ""),]))
SCENES.append(dict(padtop=80, label="Example 3 · an identity", beats=[
  "Example three. Prove that sine two theta, over one plus cos two theta, equals tan theta.",
  "Start with the left side. The top is two sine theta cos theta.",
  "For the bottom, choose the version of cos two theta that kills the one. That's two cos squared theta minus one. Add the one, and you're left with two cos squared theta.",
  "Cancel a two and a cos theta. You get sine theta over cos theta.",
  "And that's tan theta. The other versions of cos two theta work too, but they need an extra step. So look for the one that cancels straight away."], els=[
  (0, "pen", '<div class="pen">Prove ' + frac("sin 2θ", "1 + cos 2θ") + ' = tan θ</div>', "sine two theta, over", ""),
  (1, "pen", L(1, "top: 2 sin θ cos θ"), "The top is", ""),
  (2, "pen", L(2, "bottom: 1 + (2cos²θ − 1) = 2cos²θ"), "you're left with", ""),
  (3, "pen", L(3, "LHS = " + frac("2 sin θ cos θ", "2cos²θ") + " = " + frac("sin θ", "cos θ")), "Cancel a two", ""),
  (4, "up", res("= tan θ = RHS"), "And that's tan", ""),]))
SCENES.append(dict(padtop=70, label="Back to the hook", beats=[
  "Back to sine theta equals three fifths, with theta acute. We want sine two theta.",
  "The formula is two sine theta cos theta. So we need cos theta too.",
  "Draw the triangle. Opposite is three, hypotenuse is five, so the adjacent side is four. Cos theta is four fifths.",
  "Two times three fifths times four fifths. That's twenty four over twenty five. Just under one, so it's allowed.",
  "And cos two theta is one minus two times nine over twenty five. Seven over twenty five."],
  right=argand("g1", 560, 460, (-0.6, 5), (-0.9, 3.7), curves=[([(0.2, 0.2), (4.2, 0.2), (4.2, 3.2), (0.2, 0.2)], "blue"), (circ(0.2, 0.2, 0.9, 0, 36.87), "maroon")], labels=[(2.2, -0.35, "4", "middle"), (4.4, 1.6, "3", "start"), (2, 2, "5", "end"), (1.3, 0.4, "θ", "start")], axes=("", "")).replace('class="axis"', 'class="axis" style="display:none"'), right_beat=2, right_at="Draw the triangle", els=[
  (0, "pen", P("sin θ = 3/5", "pen big2"), "sine theta equals", ""),
  (1, "pen", L(1, "sin 2θ = 2 sin θ cos θ"), "two sine theta", ""),
  (2, "pen", L(2, "cos θ = 4/5"), "Cos theta is", ""),
  (3, "up", res("sin 2θ = 2 × 3/5 × 4/5 = <b>24/25</b>"), "twenty four over", ""),
  (4, "pen", L(3, "cos 2θ = 1 − 2(9/25) = 7/25"), "And cos two theta", ""),]))
SCENES.append(dict(padtop=80, label="Mistakes that cost marks", layout="mistakes", beats=[
  "Now, the mistakes that cost marks.",
  "Mistake one. The sign in the cos formula. Students write cos of A plus B with a plus in the middle.",
  "Cos flips the sign. A plus B gives a minus. Quick test. Put A and B both equal to ninety degrees. With a plus, you'd get one. But cos of one eighty is negative one, so you need the minus.",
  "Mistake two. Pulling the two out the front. Students write sine of two A, plus sine two B, and turn it into two times sine A plus B.",
  "You can't pull a number out of a sine. Each double angle has to be expanded with the formula."], els=[
  (0, "up", '<div class="mid mr">Mistakes that cost marks</div>', None, ""),
  (1, "up", '<div class="mono gap" style="text-transform:none">MISTAKE 1 · cos(A + B)</div>', None, ""),
  (1, "pen", bad("cos A cos B + sin A sin B"), "Students write", ""),
  (2, "pen", good("cos A cos B − sin A sin B"), "A plus B gives", ""),
  (3, "up", '<div class="mono gap" style="text-transform:none">MISTAKE 2 · sin 2A + sin 2B</div>', None, ""),
  (3, "pen", bad("2 sin(A + B)"), "and turn it", ""),
  (4, "pen", good("2 sin A cos A + 2 sin B cos B"), "Each double angle", ""),]))
SCENES.append(dict(padtop=0, label="Exam-style question", pause=1, beats=[
  "Here's an exam style question. Part a. Find the exact value of sine of pi on eight. Part b. Solve sine two x equals cos x, for x from zero to two pi.",
  "Pause the video and have a go first.",
  "Welcome back. Part a. Pi on eight is half of pi on four, so use a double angle formula with sine squared in it. Cos of pi on four equals one minus two sine squared of pi on eight.",
  "Cos of pi on four is root two on two. Rearrange. Sine squared is one minus root two on two, all over two. That's two minus root two, over four.",
  "Pi on eight is in the first quadrant, so take the positive root. The square root of two minus root two, all over two.",
  "Part b. Replace sine two x with two sine x cos x. Bring cos x across and factorise. Cos x, times two sine x minus one, is zero.",
  "Don't divide by cos x, or you'd lose these two. Cos x is zero at pi on two, and three pi on two.",
  "Sine x is a half at pi on six, and five pi on six. So there are four solutions."], els=[
  (0, "up", exam("(a) Find the exact value of sin(π/8). (b) Solve sin 2x = cos x for 0 ≤ x ≤ 2π."), None, ""),
  (2, "pen", L(1, "cos(π/4) = 1 − 2 sin²(π/8)", "wl s"), "Cos of pi on four", ""),
  (3, "pen", L(2, "sin²(π/8) = " + frac("1 − √2/2", "2") + " = " + frac("2 − √2", "4"), "wl s"), "Sine squared is one", ""),
  (4, "up", res("(a) sin(π/8) = √(2 − √2) ÷ 2", "res s"), "The square root", ""),
  (5, "pen", L(3, "2 sin x cos x − cos x = 0", "wl s"), "Replace sine two x", ""),
  (5, "pen", L(4, "cos x (2 sin x − 1) = 0", "wl s"), "Cos x, times", ""),
  (6, "pen", L(5, "cos x = 0 &nbsp;or&nbsp; sin x = 1/2", "wl s"), "Cos x is zero", ""),
  (7, "up", res("(b) x = π/6, π/2, 5π/6, 3π/2", "res s"), "So there are", ""),]))
SCENES.append(dict(padtop=130, label="Summary", layout="center", beats=[
  "So, sine mixes and keeps the sign. Cos matches and flips it. Put B equal to A for the double angles. Choose the version of cos two A that cancels something. And check the quadrant before you pick a sign.",
  "Next up is the auxiliary angle form.",
  SIGN], els=[
  (0, "up", '<div class="mid">' + hl("sin 2A = 2 sin A cos A") + '</div>', None, ""),
  (0, "up", srow("sin(A ± B)", "mixed, same sign"), "sine mixes", ""),
  (0, "up", srow("cos(A ± B)", "matched, opposite sign", "pn"), "Cos matches", ""),
  (0, "up", srow("cos 2A", "3 versions: pick what cancels", "mr"), "Choose the version", ""),
  (1, "stamp", '<div class="tag gap">Next up: Auxiliary angle form →</div>', None, ""),]))

YT = dict(title="Double Angle Formulas: Why sin 2θ Isn't 2 sin θ",
    hook="Compound and double angle formulas for sin, cos and tan: exact values, choosing the right version of cos 2A, proving identities and solving equations.",
    chapters=["Why the obvious answer is impossible", "Compound angle formulas", "Double angle formulas", "Example 1: exact value of tan 75°", "Example 2: sin(A + B) with an obtuse angle", "Example 3: proving an identity",
              "Back to sin 2θ", "Common mistakes that cost marks", "Exam-style question", "Summary"],
    covered=["Compound angle formulas for sin, cos and tan", "Where the double angle formulas come from", "The three versions of cos 2A", "Exact values like tan 75° and sin(π/8)", "Proving identities and solving equations with double angles"],
    assumes="exact trig values, radians and sin²θ + cos²θ = 1",
    problems=[(3, "Find the exact value of tan 75°."), (4, "A is acute with sin A = 4/5, B is obtuse with sin B = 12/13. Find sin(A + B)."), (5, "Prove sin 2θ/(1 + cos 2θ) = tan θ."),
              (6, "θ is acute and sin θ = 3/5. Find sin 2θ."), (8, "Find the exact value of sin(π/8), and solve sin 2x = cos x for x from 0 to 2π.")],
    tags=["double angle formulas", "compound angle formulas", "sin 2x", "cos 2x", "exact values trig", "trig identities", "addition formulas", "tan 75 exact value",
          "specialist maths", "extension 1"],
    hashtags=["maths", "trigonometry", "doubleangle"])
THUMB = dict(title_a="DOUBLE", title_b="ANGLES", pen="sin θ = 3/5",
    head='NOT<br><span class="strike">6/5<b></b></span>', stamp_big="24/25", stamp_small="below 1")
SHORTS = [dict(title="sin θ = 3/5. So what is sin 2θ?", scenes=[0, 6], caption_hook="Double the angle. Don't double the sine.")]
