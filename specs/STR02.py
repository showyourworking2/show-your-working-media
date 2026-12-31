"""Auxiliary angle form: a sin x + b cos x (STR02)."""
from math import sin, cos, tan, pi, radians, sqrt
from lib import graph, argand, circ, TICK, CROSS, hl, strike, frac, num

ID = "STR02"
TITLE = "Auxiliary angle form"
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
  "What's the biggest value of three sine x plus four cos x?",
  "Sine goes up to one. Cos goes up to one. So three plus four is seven? No. Sine and cos are never both one at the same time.",
  "The real maximum is five. And you can see it straight away, once you squash the two waves into one."], els=[
  (0, "up", mono("Trigonometry · auxiliary angle"), None, ""),
  (0, "pen", P("3 sin x + 4 cos x"), "three sine x", ""),
  (0, "up", '<div class="mid">Maximum?</div>', "three sine x", ""),
  (1, "pen", '<div class="pen big2 gap">' + strike("3 + 4 = 7") + '</div>', "So three plus four", ""),
  (2, "stamp", '<div class="tag gap">It\'s 5.</div>', "maximum is five", ""),]))
SCENES.append(dict(padtop=50, label="The idea", beats=[
  "Add a sine wave and a cos wave with the same period, and you get one single wave. It has a new height, R, and it's shifted sideways by an angle, alpha.",
  "To find R and alpha, expand R sine of x plus alpha, using the compound angle formula. R sine x cos alpha, plus R cos x sine alpha.",
  "Now match it with a sine x plus b cos x. The number in front of sine x is R cos alpha, so that's a. The number in front of cos x is R sine alpha, so that's b.",
  "Square and add. Sine squared plus cos squared is one, so R squared is a squared plus b squared.",
  "Divide. Tan alpha is b over a. For positive a and b, alpha is acute."],
  right=argand("g0", 480, 400, (-0.5, 5), (-0.9, 3.7), curves=[([(0.2, 0.2), (4.2, 0.2), (4.2, 3.2), (0.2, 0.2)], "blue"), (circ(0.2, 0.2, 0.9, 0, 36.87), "maroon")], labels=[(2.2, -0.45, "a", "middle"), (4.4, 1.6, "b", "start"), (2, 2, "R", "end"), (1.3, 0.38, "α", "start")], axes=("", "")).replace('class="axis"', 'class="axis" style="display:none"'), right_beat=3, right_at="Square and add", els=[
  (0, "pen", '<div class="pen">a sin x + b cos x = ' + hl("R sin(x + α)") + '</div>', "one single wave", ""),
  (1, "pen", L(1, "= R sin x cos α + R cos x sin α", "wl s"), "R sine x cos alpha", ""),
  (2, "pen", L(2, "R cos α = a", "wl s"), "is R cos alpha", ""),
  (2, "pen", L(3, "R sin α = b", "wl s"), "is R sine alpha", ""),
  (3, "up", res("R = √(a² + b²)", "res s"), "R squared is", ""),
  (4, "up", res("tan α = b/a", "res s"), "Tan alpha is", ""),]))
SCENES.append(dict(padtop=80, label="Example 1 · sine form", beats=[
  "Example one. Write root three sine x plus cos x in the form R sine of x plus alpha.",
  "a is root three, and b is one.",
  "R is the square root of three plus one. That's two.",
  "Tan alpha is one over root three, so alpha is pi on six.",
  "So it's two sine of x plus pi on six. Check it at x equals zero. The original gives zero plus one, which is one. Ours gives two sine of pi on six, which is also one."], els=[
  (0, "pen", P("√3 sin x + cos x", "pen big2"), "root three sine", ""),
  (1, "pen", L(1, "R cos α = √3, &nbsp;R sin α = 1"), "a is root three", ""),
  (2, "pen", L(2, "R = √(3 + 1) = " + hl("2")), "R is the square", ""),
  (3, "pen", L(3, "tan α = 1/√3 ⇒ α = " + hl("π/6")), "Tan alpha is", ""),
  (4, "up", res("<b>2 sin(x + π/6)</b>"), "So it's two sine", ""),
  (4, "up", '<div class="sm gap">Check x = 0: &nbsp;0 + 1 = 1, and 2 sin(π/6) = 1.</div>', "Check it at", ""),]))
SCENES.append(dict(padtop=80, label="Example 2 · cos form", beats=[
  "Example two. Write cos x minus sine x in the form R cos of x plus alpha.",
  "Different form, so expand again. Don't just reuse the last formula. R cos of x plus alpha is R cos x cos alpha, minus R sine x sine alpha.",
  "Match the cos x terms. R cos alpha is one. Match the sine x terms. There's a minus on both sides, so R sine alpha is one.",
  "R is root two. Tan alpha is one, and both sine alpha and cos alpha are positive, so alpha is pi on four.",
  "So it's root two, cos of x plus pi on four."], els=[
  (0, "pen", P("cos x − sin x", "pen big2"), "cos x minus", ""),
  (1, "pen", L(1, "R cos x cos α − R sin x sin α"), "is R cos x", ""),
  (2, "pen", L(2, "R cos α = 1, &nbsp;R sin α = 1"), "R cos alpha is one", ""),
  (3, "pen", L(3, "R = √2, &nbsp;tan α = 1 ⇒ α = π/4"), "R is root two", ""),
  (4, "up", res("<b>√2 cos(x + π/4)</b>"), "So it's root two", ""),]))
SCENES.append(dict(padtop=60, label="Example 3 · solving an equation", beats=[
  "Example three. Solve root three sine x plus cos x equals one, for x from zero to two pi.",
  "Two different trig functions is hard. One is easy. From example one, the left side is two sine of x plus pi on six.",
  "So sine of x plus pi on six is one half.",
  "Shift the domain as well. x goes from zero to two pi, so x plus pi on six goes from pi on six to thirteen pi on six.",
  "Sine is a half at pi on six, at five pi on six, and again at thirteen pi on six, which is one full turn later.",
  "Take off pi on six from each. x is zero, two pi on three, or two pi."], els=[
  (0, "pen", '<div class="pen">√3 sin x + cos x = 1, &nbsp;0 ≤ x ≤ 2π</div>', "root three sine", ""),
  (1, "pen", L(1, "2 sin(x + π/6) = 1"), "the left side is", ""),
  (2, "pen", L(2, "sin(x + π/6) = 1/2"), "So sine of", ""),
  (3, "pen", L(3, hl("π/6 ≤ x + π/6 ≤ 13π/6")), "so x plus pi", ""),
  (4, "pen", L(4, "x + π/6 = π/6, &nbsp;5π/6, &nbsp;13π/6"), "Sine is a half", ""),
  (5, "up", res("<b>x = 0, &nbsp;2π/3, &nbsp;2π</b>"), "x is zero, two", ""),]))
SCENES.append(dict(padtop=70, label="Back to the hook", beats=[
  "Back to three sine x plus four cos x. Turn it into one wave, R sine of x plus alpha. R is the square root of three squared plus four squared. That's five.",
  "Tan alpha is four thirds, so alpha is about zero point nine three radians.",
  "So it's five sine of x plus zero point nine three. A sine is at most one, so the maximum is five. And the minimum is negative five.",
  "It peaks when x plus alpha is pi on two. So x is about zero point six four. You can see it on the graph. One wave, height five."],
  right=graph("g1", 600, 520, (-0.6, 6.9), (-6.6, 6.6), [(lambda x: 3 * sin(x), "ink"), (lambda x: 4 * cos(x), "ink"), (lambda x: 3 * sin(x) + 4 * cos(x), "blue"), (lambda x: 5, "maroon")], points=[(0.6435, 5)], labels=[(0.75, 5.3, "max 5")]), right_beat=2, right_at="So it's five sine", els=[
  (0, "pen", '<div class="pen">3 sin x + 4 cos x</div>', "three sine x", ""),
  (0, "pen", L(1, "R = √(3² + 4²) = " + hl("5")), "R is the square", ""),
  (1, "pen", L(2, "tan α = 4/3 ⇒ α ≈ 0.93"), "Tan alpha is", ""),
  (2, "pen", L(3, "= 5 sin(x + 0.93)"), "So it's five sine", ""),
  (2, "up", res("max 5, &nbsp;min −5"), "so the maximum", ""),
  (3, "up", '<div class="sm">max at x = π/2 − α ≈ 0.64</div>', "So x is about", ""),]))
SCENES.append(dict(padtop=80, label="Mistakes that cost marks", layout="mistakes", beats=[
  "Now, the mistakes that cost marks.",
  "Mistake one. Tan alpha upside down. For three sine x plus four cos x as R sine of x plus alpha, students write tan alpha equals three over four.",
  "Expand it every time. R cos alpha is three, and R sine alpha is four. Tan is sine over cos. Four over three.",
  "Mistake two. Not shifting the domain. For sine of x plus pi on six equals a half, students take pi on six and five pi on six, and stop.",
  "The angle runs all the way up to thirteen pi on six, so there's a third one. Write the new domain first, then list the angles."], els=[
  (0, "up", '<div class="mid mr">Mistakes that cost marks</div>', None, ""),
  (1, "up", '<div class="mono gap" style="text-transform:none">MISTAKE 1 · 3 sin x + 4 cos x = R sin(x + α)</div>', None, ""),
  (1, "pen", bad("tan α = 3/4"), "students write", ""),
  (2, "pen", good("tan α = 4/3"), "Four over three", ""),
  (3, "up", '<div class="mono gap" style="text-transform:none">MISTAKE 2 · sin(x + π/6) = 1/2, 0 ≤ x ≤ 2π</div>', None, ""),
  (3, "pen", bad("x + π/6 = π/6, 5π/6"), "and stop", ""),
  (4, "pen", good("x + π/6 = π/6, 5π/6, 13π/6"), "so there's a third", ""),]))
SCENES.append(dict(padtop=0, label="Exam-style question", pause=1, beats=[
  "Here's an exam style question. Part a. Write sine x minus root three cos x in the form R sine of x minus alpha, with R positive and alpha acute. Part b. Find the maximum value of six over, four plus sine x minus root three cos x, and the first x from zero up where it happens.",
  "Pause the video and have a go first.",
  "Welcome back. Part a. Expand. R sine x cos alpha, minus R cos x sine alpha. So R cos alpha is one, and R sine alpha is root three.",
  "R is the square root of one plus three. Two. Tan alpha is root three, so alpha is pi on three.",
  "So it's two sine of x minus pi on three.",
  "Part b. The fraction is biggest when the bottom is smallest. The wave goes down to negative two, so the bottom is at least two. Six over two is three.",
  "That happens when sine of x minus pi on three is negative one. x starts at zero, so x minus pi on three starts at negative pi on three. The first place is three pi on two.",
  "Add pi on three. Nine pi on six plus two pi on six. x is eleven pi on six."], els=[
  (0, "up", exam("(a) Write sin x − √3 cos x as R sin(x − α), R &gt; 0, α acute. (b) Find the maximum of 6/(4 + sin x − √3 cos x), and the first x ≥ 0 where it occurs."), None, ""),
  (2, "pen", L(1, "R cos α = 1, &nbsp;R sin α = √3", "wl s"), "So R cos alpha", ""),
  (3, "pen", L(2, "R = 2, &nbsp;tan α = √3 ⇒ α = π/3", "wl s"), "R is the square", ""),
  (4, "up", res("(a) 2 sin(x − π/3)", "res s"), "So it's two sine", ""),
  (5, "pen", L(3, "smallest bottom: 4 − 2 = 2, &nbsp;max = 6/2 = " + hl("3"), "wl s"), "so the bottom", ""),
  (6, "pen", L(4, "sin(x − π/3) = −1 ⇒ x − π/3 = 3π/2", "wl s"), "The first place", ""),
  (7, "up", res("(b) max 3, at x = 11π/6", "res s"), "x is eleven", ""),]))
SCENES.append(dict(padtop=130, label="Summary", layout="center", beats=[
  "So, two waves become one. Expand the form they give you, and match the sine and cos terms. R is Pythagoras, and it's the maximum. Tan alpha comes from dividing. And if you're solving, shift the domain first.",
  "Next up is proving trig identities and solving harder trig equations.",
  SIGN], els=[
  (0, "up", '<div class="mid">' + hl("a sin x + b cos x = R sin(x + α)") + '</div>', None, ""),
  (0, "up", srow("R", "√(a² + b²), the maximum"), "R is Pythagoras", ""),
  (0, "up", srow("α", "expand, match, divide", "pn"), "Tan alpha comes", ""),
  (0, "up", srow("solving", "shift the domain first", "mr"), "if you're solving", ""),
  (1, "stamp", '<div class="tag gap">Next up: Harder trig equations →</div>', None, ""),]))

YT = dict(title="Auxiliary Angle: Why the Max of 3 sin x + 4 cos x Is 5",
    hook="How to write a sin x + b cos x as a single sine or cosine using the auxiliary angle method, then use it to find maximum and minimum values and solve trig equations.",
    chapters=["Why the maximum isn't 7", "Two waves become one", "Example 1: R sin(x + α)", "Example 2: R cos(x + α)", "Example 3: solving an equation", "Back to 3 sin x + 4 cos x",
              "Common mistakes that cost marks", "Exam-style question", "Summary"],
    covered=["Writing a sin x + b cos x as R sin(x + α)", "Using the cos form R cos(x + α)", "Finding maximum and minimum values", "Solving equations with sin and cos together", "Shifting the domain so you don't lose solutions"],
    assumes="compound angle formulas and solving basic trig equations",
    problems=[(2, "Write √3 sin x + cos x in the form R sin(x + α)."), (3, "Write cos x − sin x in the form R cos(x + α)."), (4, "Solve √3 sin x + cos x = 1 for x from 0 to 2π."),
              (5, "Find the maximum value of 3 sin x + 4 cos x."), (7, "Write sin x − √3 cos x as R sin(x − α), with R positive and α acute, and find the maximum of 6/(4 + sin x − √3 cos x).")],
    tags=["auxiliary angle", "auxiliary angle method", "R sin(x + a)", "harmonic form", "a sin x + b cos x", "R formula", "trig equations", "maximum of a sin x + b cos x",
          "specialist maths", "extension 1"],
    hashtags=["maths", "trigonometry", "auxiliaryangle"])
THUMB = dict(title_a="AUXILIARY", title_b="ANGLE", pen="3 sin x + 4 cos x",
    head='2 WAVES<br><span class="hlwrap">BECOME 1<b></b></span>', stamp_big="5", stamp_small="not 7")
SHORTS = [dict(title="The maximum isn't 7. It's 5", scenes=[0, 5], caption_hook="Two waves. One height. It isn't 7.")]
