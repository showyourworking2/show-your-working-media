"""Differentiating sin, cos and tan (CAL13)."""
import math, re
from lib import graph, TICK, CROSS, hl, strike, frac, num

ID = "CAL13"
TITLE = "Differentiating sin, cos and tan"
FOOTER = "Differential calculus"

PI = math.pi
def ifr(a, b):
    a = a.strip(); b = b.strip()
    if re.search(r'[ +−\-]', a): a = '(' + a + ')'
    if re.search(r'[ +−\-]', b): b = '(' + b + ')'
    return a + '/' + b

D = 'dy/dx'
DD = 'dh/dt'
sin, cos, tan = math.sin, math.cos, math.tan

SCENES = []
SCENES.append(dict(padtop=150, beats=[
    "Quick one. Differentiate y equals cos of two x.",
    "Lots of students write sin of two x. That's two mistakes in one line. Wrong.",
    "There's a sign to watch and a number to bring down. Get the three trig derivatives right, and this is one line. Then we'll use them on a real tide model."],
  label="The hook", layout="center", els=[
  (0, "up",  '<div class="mono">Exam favourite · differentiate</div>', None, ""),
  (0, "pen", '<div class="pen huge">y = cos(2x)</div>', "Differentiate", ""),
  (1, "pen", '<div class="pen mr big2">' + strike(D + ' = sin(2x)') + '</div>', "write sin of two x", ""),
  (1, "stamp", '<div class="tag">Wrong.</div>', "Wrong.", ""),
  (2, "up",  '<div class="big gap">A ' + hl('sign') + ' and a ' + hl('number') + '</div>', "a sign to watch", ""),
  (2, "up",  '<div class="mono">One line · plus a tide model</div>', "one line", ""),]))

SCENES.append(dict(padtop=110, beats=[
    "Start with the graph of y equals sin x, with x in radians.",
    "At x equals zero, the curve climbs at its steepest. The gradient there is exactly one.",
    "At pi on two it's at the top, so the gradient is zero. At pi it's falling at its steepest, gradient negative one. At three pi on two, the bottom, the gradient is zero again.",
    "The second curve plots those gradients. One, zero, negative one, zero. That's the cos curve. So the derivative of sin x is cos x.",
    "This only works in radians. In degrees, the gradient at zero isn't one, and every derivative picks up an extra factor. So in calculus, always use radians."],
  label="The idea", right=graph("g1", 620, 560, (-0.4, 6.6), (-1.6, 1.6),
      [(sin, "ink"), (cos, "maroon")], points=[(0, 1), (PI / 2, 0), (PI, -1), (3 * PI / 2, 0)]),
  right_beat=0, right_at="the graph of y equals sin x", els=[
  (0, "up",  '<div class="mono">The gradient of sin x (radians)</div>', None, ""),
  (0, "pen", '<div class="pen huge">y = sin x</div>', "sin x", ""),
  (1, "pen", '<div class="wl">' + num(1) + '<span class="pen">x = 0: gradient 1</span></div>', "The gradient there is exactly one", ""),
  (2, "pen", '<div class="wl">' + num(2) + '<span class="pen">' + ifr('π', '2') + ': 0 &nbsp;·&nbsp; π: −1 &nbsp;·&nbsp; ' + ifr('3π', '2') + ': 0</span></div>', "the gradient is zero", ""),
  (3, "up",  '<div class="big gap">' + hl('gradient of sin x = cos x') + '</div>', "That's the cos curve", ""),
  (4, "up",  '<div class="mono">Radians only</div>', "This only works in radians", ""),]))

SCENES.append(dict(padtop=100, beats=[
    "Here are the three derivatives. The derivative of sin x is cos x.",
    "The derivative of cos x is negative sin x. Watch that negative. Right after x equals zero, cos is going downhill.",
    "And the derivative of tan x is sec squared x, which is one over cos squared x.",
    "With a k x inside, bring the k down the front. So sin k x gives k cos k x.",
    "And with any function inside, multiply by its derivative. sin of f of x gives f dash of x, times cos of f of x. That's the chain rule again, and it gets its own video next."],
  label="The rules", els=[
  (0, "up",  '<div class="mono">Three derivatives · x in radians</div>', None, ""),
  (0, "pen", '<div class="wl">' + num(1) + '<span class="pen">d/dx (sin x) = cos x</span></div>', "The derivative of sin x", ""),
  (1, "pen", '<div class="wl">' + num(2) + '<span class="pen">d/dx (cos x) = ' + hl('−') + 'sin x</span></div>', "negative sin x", ""),
  (2, "pen", '<div class="wl">' + num(3) + '<span class="pen">d/dx (tan x) = sec²x = ' + ifr('1', 'cos²x') + '</span></div>', "sec squared x", ""),
  (3, "up",  '<div class="sm">sin kx → k cos kx · cos kx → −k sin kx · tan kx → k sec² kx</div>', "bring the k down", ""),
  (4, "up",  '<div class="sm">sin f(x) → f′(x) cos f(x) (chain rule · next video)</div>', "multiply by its derivative", ""),]))

SCENES.append(dict(padtop=60, beats=[
    "Example one. Differentiate y equals three sin two x, minus cos four x. Then find the gradient at x equals pi on six.",
    "First term. Bring the two down. Three times two is six, so six cos two x.",
    "Second term. cos four x gives negative four sin four x. Minus a negative is a plus, so plus four sin four x.",
    "So d y by d x equals six cos two x, plus four sin four x.",
    "At pi on six, two x is pi on three and four x is two pi on three. cos of pi on three is a half, and sin of two pi on three is root three on two.",
    "So it's six times a half, plus four times root three on two. That's three plus two root three, about six point four six."],
  label="Example 1", els=[
  (0, "up",  '<div class="mono">Example 1 · sin kx and cos kx</div>', None, ""),
  (0, "pen", '<div class="pen huge">y = 3 sin 2x − cos 4x</div>', "three sin two x", ""),
  (1, "pen", '<div class="wl">' + num(1) + '<span class="pen">3 sin 2x → 6 cos 2x</span></div>', "so six cos two x", ""),
  (2, "pen", '<div class="wl">' + num(2) + '<span class="pen">−cos 4x → +4 sin 4x</span></div>', "plus four sin four x", ""),
  (3, "pen", '<div class="wl">' + num(3) + '<span class="pen">' + D + ' = ' + hl('6 cos 2x + 4 sin 4x') + '</span></div>', "So d y by d x", ""),
  (4, "pen", '<div class="wl">' + num(4) + '<span class="pen">2x = ' + ifr('π', '3') + ', 4x = ' + ifr('2π', '3') + ': 6 × ½ + 4 × ' + ifr('√3', '2') + '</span></div>', "cos of pi on three is a half", ""),
  (5, "up",  '<div class="res">' + TICK + '<span class="sm">3 + 2√3 ≈ <b>6.46</b></span></div>', "three plus two root three", ""),]))

SCENES.append(dict(padtop=60, beats=[
    "Example two. Find the equation of the tangent to y equals tan two x at x equals pi on eight.",
    "First the point. Two x is pi on four, and tan of pi on four is one. So the point is pi on eight, one.",
    "Now the gradient. d y by d x equals two sec squared two x, which is two over cos squared two x.",
    "cos of pi on four is one over root two, so cos squared is a half. Two divided by a half is four. The gradient is four.",
    "So y minus one equals four, times x minus pi on eight. That gives y equals four x, minus pi on two, plus one."],
  label="Example 2", right=graph("g2", 600, 540, (-0.6, 0.7), (-2.5, 3.5),
      [(lambda x: tan(2 * x), "blue"), (lambda x: 4 * x - PI / 2 + 1, "maroon")], points=[(PI / 8, 1)]),
  right_beat=4, right_at="So y minus one", els=[
  (0, "up",  '<div class="mono">Example 2 · tangent to tan kx</div>', None, ""),
  (0, "pen", '<div class="pen huge">y = tan 2x</div>', "tan two x", ""),
  (1, "pen", '<div class="wl">' + num(1) + '<span class="pen">x = ' + ifr('π', '8') + ': y = tan ' + ifr('π', '4') + ' = 1</span></div>', "First the point", ""),
  (2, "pen", '<div class="wl">' + num(2) + '<span class="pen">' + D + ' = 2 sec² 2x = ' + ifr('2', 'cos² 2x') + '</span></div>', "Now the gradient", ""),
  (3, "pen", '<div class="wl">' + num(3) + '<span class="pen">cos²' + ifr('π', '4') + ' = ½ ⇒ m = ' + ifr('2', '½') + ' = 4</span></div>', "The gradient is four", ""),
  (4, "pen", '<div class="wl">' + num(4) + '<span class="pen">y − 1 = 4(x − ' + ifr('π', '8') + ')</span></div>', "So y minus one", ""),
  (4, "up",  '<div class="res">' + TICK + '<span class="sm">' + hl('y = 4x − ' + ifr('π', '2') + ' + 1') + '</span></div>', "That gives y equals four x", ""),]))

SCENES.append(dict(padtop=60, beats=[
    "Example three. The depth of water in a harbour is h equals five plus two sin of pi t on six metres, where t is hours after midnight. How fast is the tide rising at two a m?",
    "Inside the sin is pi on six times t, so bring pi on six down. Two times pi on six is pi on three. So d h by d t equals pi on three, times cos of pi t on six.",
    "At t equals two, the angle is pi on three, and cos of pi on three is a half. So the rate is pi on six, about zero point five two metres per hour, to two decimal places.",
    "When is it rising fastest? When cos equals one, at t equals zero and again at t equals twelve, midnight and noon. Then the rate is pi on three, about one point zero five metres per hour.",
    "At those times the depth is five metres, right in the middle of the tide. The water moves fastest halfway between low and high tide."],
  label="Example 3", right=graph("g3", 600, 540, (0, 13), (-0.5, 8),
      [(lambda t: 5 + 2 * sin(PI * t / 6), "ink"), (lambda t: 5 + 2 * sin(PI / 3) + PI / 6 * (t - 2), "maroon")],
      points=[(2, 5 + 2 * sin(PI / 3))], axis="t"),
  right_beat=2, right_at="At t equals two", els=[
  (0, "up",  '<div class="mono">Example 3 · tide model (t in hours)</div>', None, ""),
  (0, "pen", '<div class="pen huge">h = 5 + 2 sin' + '(πt/6)' + '</div>', "h equals five plus two sin", ""),
  (1, "pen", '<div class="wl">' + num(1) + '<span class="pen">' + DD + ' = 2 × ' + ifr('π', '6') + ' cos' + '(πt/6)' + ' = ' + ifr('π', '3') + ' cos' + '(πt/6)' + '</span></div>', "bring pi on six down", ""),
  (2, "pen", '<div class="wl">' + num(2) + '<span class="pen">t = 2: ' + ifr('π', '3') + ' × ½ = ' + ifr('π', '6') + ' ≈ ' + hl('0.52 m/h') + '</span></div>', "So the rate is pi on six", ""),
  (3, "pen", '<div class="wl">' + num(3) + '<span class="pen">fastest: cos = 1 at t = 0, 12 → ' + ifr('π', '3') + ' ≈ 1.05 m/h</span></div>', "When cos equals one", ""),
  (4, "up",  '<div class="res">' + TICK + '<span class="sm">Fastest halfway between low and high tide</span></div>', "halfway between low and high tide", ""),]))

SCENES.append(dict(padtop=100, padtop_v=0, beats=[
    "Now back to the opening question. Differentiate y equals cos of two x.",
    "cos gives negative sin, and the two comes down the front. So d y by d x equals negative two sin two x. One line.",
    "Here's proof the wrong answer fails. At x equals pi on four, sin of two x is sin of pi on two, which is one. That says the curve is going up.",
    "But at pi on four, cos two x is falling through zero. The right answer gives negative two times one, which is negative two. Downhill, not uphill, with a slope of negative two, not one."],
  label="Back to the hook", right=graph("g4", 600, 540, (-0.3, 3.4), (-1.6, 1.6),
      [(lambda x: cos(2 * x), "ink"), (lambda x: -2 * (x - PI / 4), "blue")], points=[(PI / 4, 0)]),
  right_beat=3, right_at="is falling through zero", els=[
  (0, "pen", '<div class="pen huge">y = cos(2x)</div>', "cos of two x", ""),
  (1, "pen", '<div class="wl">' + num(1) + '<span class="pen">cos → −sin, &nbsp;bring down the 2</span></div>', "cos gives negative sin", ""),
  (1, "pen", '<div class="wl">' + num(2) + '<span class="pen">' + D + ' = ' + hl('−2 sin 2x') + '</span></div>', "negative two sin two x", ""),
  (2, "up",  '<div class="res">' + CROSS + '<span class="sm mr">Wrong at x = π/4: sin(π/2) = 1 → going up?</span></div>', "going up", ""),
  (3, "up",  '<div class="res">' + TICK + '<span class="sm">Correct at x = π/4: −2 × 1 = <b>−2</b></span></div>', "which is negative two", ""),]))

SCENES.append(dict(padtop=120, beats=[
    "Now, the mistakes that cost marks.",
    "Mistake one. Losing the negative. Students write the derivative of five cos x as five sin x.",
    "The derivative of cos is negative sin. So it's negative five sin x.",
    "Mistake two. Forgetting the inside. Students differentiate sin of x squared and write cos of x squared.",
    "The inside is x squared, with derivative two x. So the answer is two x cos of x squared. The angle inside stays as it is."],
  label="Mistakes that cost marks", layout="mistakes", els=[
  (0, "up",  '<div class="mid mr">Mistakes that cost marks</div>', None, ""),
  (1, "up",  '<div class="mono gap">Mistake 1 · losing the negative</div>', None, ""),
  (1, "pen", '<div class="mrow"><div class="wrong">' + CROSS + '<span class="pen">' + strike('d/dx (5 cos x) = 5 sin x') + '</span></div></div>', "write the derivative of five cos x", ""),
  (2, "pen", '<div class="mrow"><div class="right">' + TICK + '<span class="pen">d/dx (5 cos x) = −5 sin x</span></div></div>', "So it's negative five sin x", ""),
  (3, "up",  '<div class="mono gap">Mistake 2 · forgetting the inside</div>', None, ""),
  (3, "pen", '<div class="mrow"><div class="wrong">' + CROSS + '<span class="pen">' + strike('d/dx sin(x²) = cos(x²)') + '</span></div></div>', "write cos of x squared", ""),
  (4, "pen", '<div class="mrow"><div class="right">' + TICK + '<span class="pen">d/dx sin(x²) = 2x cos(x²)</span></div></div>', "So the answer is", ""),]))

SCENES.append(dict(padtop=0, beats=[
    "To finish, an exam style question. Find the stationary points of y equals x plus two cos x, for x from zero to two pi, and decide their nature.",
    "Pause the video and have a go first.",
    "Welcome back. d y by d x equals one minus two sin x.",
    "Set it to zero. sin x equals one half, so x equals pi on six or five pi on six.",
    "Check the signs. At zero, d y by d x is one. At pi on two, it's negative one. At pi, it's one again.",
    "Positive to negative at pi on six, so that's a local maximum. Negative to positive at five pi on six, so that's a local minimum.",
    "The y values. At pi on six, y equals pi on six plus root three, about two point two six. At five pi on six, y equals five pi on six minus root three, about zero point eight nine.",
    "Quick check. Two cos of pi on six is two times root three on two, which is root three. It matches."],
  label="Exam-style question", pause=1, els=[
  (0, "up",  '<div class="qbox"><span class="tag small">Exam-style</span><span class="qtext">y = x + 2 cos x, 0 ≤ x ≤ 2π. Find the stationary points and their nature.</span></div>', None, ""),
  (2, "pen", '<div class="wl s">' + num(1) + '<span class="pen">' + D + ' = 1 − 2 sin x</span></div>', "one minus two sin x", ""),
  (3, "pen", '<div class="wl s">' + num(2) + '<span class="pen">sin x = ½ ⇒ x = ' + ifr('π', '6') + ', ' + ifr('5π', '6') + '</span></div>', "sin x equals one half", ""),
  (4, "pen", '<div class="wl s">' + num(3) + '<span class="pen">' + D + ': 0 → 1, &nbsp;' + ifr('π', '2') + ' → −1, &nbsp;π → 1</span></div>', "Check the signs", ""),
  (5, "pen", '<div class="wl s">' + num(4) + '<span class="pen">' + ifr('π', '6') + ': + → − local max &nbsp;·&nbsp; ' + ifr('5π', '6') + ': − → + local min</span></div>', "so that's a local maximum", ""),
  (6, "pen", '<div class="wl s">' + num(5) + '<span class="pen ans">' + hl('local max (' + ifr('π', '6') + ', ' + ifr('π', '6') + ' + √3) ≈ 2.26 · local min (' + ifr('5π', '6') + ', ' + ifr('5π', '6') + ' − √3) ≈ 0.89') + '</span></div>', "The y values", ""),
  (7, "up",  '<div class="res s">' + TICK + '<span class="sm">2 cos ' + ifr('π', '6') + ' = 2 × ' + ifr('√3', '2') + ' = √3</span></div>', "Quick check", ""),]))

SCENES.append(dict(padtop=150, beats=[
    "So, differentiating trig functions, with x in radians. sin goes to cos. cos goes to negative sin. tan goes to sec squared.",
    "With a k x inside, bring the k down. With any function inside, multiply by its derivative.",
    "Next in the playlist is the chain rule.",
    "And if you want more practice questions like these, the Show Your Working study guide for your course is linked below. See you in the next one."],
  label="Summary", layout="center", els=[
  (0, "up",  '<div class="big">' + hl('sin → cos → −sin') + '</div>', None, ""),
  (0, "up",  '<div class="srow"><span class="eq">tan x</span><span class="sm">→ sec²x = ' + ifr('1', 'cos²x') + '</span></div>', "tan goes to sec squared", ""),
  (1, "up",  '<div class="srow"><span class="eq pn">sin kx</span><span class="sm">→ k cos kx</span></div>', "bring the k down", ""),
  (1, "up",  '<div class="srow"><span class="eq mr">sin f(x)</span><span class="sm">→ f′(x) cos f(x)</span></div>', "multiply by its derivative", ""),
  (2, "stamp", '<div class="tag gap">Next up: The chain rule →</div>', None, ""),]))

# --- packaging -------------------------------------------------------------
YT = dict(
    title="Differentiating Sin, Cos and Tan: 3 Rules, 5 Examples",
    hook="How to differentiate sin, cos and tan: the derivative of sin x is cos x, the derivative of cos x is -sin x, and the derivative of tan x is sec^2 x. Then differentiate sin(kx), cos(kx) and tan(kx), find tangents and stationary points, and find rates in a tide model.",
    chapters=["The exam question", "Why the derivative of sin x is cos x", "The three trig derivatives",
              "Example 1: sin kx and cos kx", "Example 2: tangent to tan 2x", "Example 3: rate of change in a tide model",
              "Back to the hook: cos(2x)", "Common mistakes that cost marks", "Exam-style stationary points question", "Summary"],
    covered=["Why the derivative of sin x is cos x, and why x must be in radians",
             "The derivatives of sin x, cos x and tan x",
             "Differentiating sin(kx), cos(kx), tan(kx) and sin(f(x))",
             "Finding the equation of a tangent to a trig curve",
             "Rates of change in a trig model: how fast the tide is rising",
             "Finding and classifying stationary points of a trig function",
             "The sign and inside-function mistakes that lose marks"],
    assumes="the power rule, radians and exact trig values",
    problems=[(0, "Differentiate y = cos(2x)."),
              (3, "Differentiate y = 3 sin 2x − cos 4x and find the gradient at x = π/6."),
              (4, "Find the equation of the tangent to y = tan 2x at x = π/8."),
              (5, "The depth of water is h = 5 + 2 sin(πt/6) metres, t hours after midnight. How fast is the tide rising at 2 am?"),
              (8, "Find the stationary points of y = x + 2 cos x for 0 ≤ x ≤ 2π and their nature.")],
    tags=["differentiating trig functions", "derivative of sin x", "derivative of cos x", "derivative of tan x", "trig derivatives",
          "differentiate sin cos tan", "derivative of cos 2x", "rates of change trig", "trig calculus", "maths methods calculus"],
    hashtags=["maths", "calculus", "trigonometry"],
)
THUMB = dict(title_a="DIFFERENTIATING", title_b="TRIG", pen="y = cos(2x)",
             head="WATCH THE <span class=\"hlwrap\">SIGN<b></b></span>",
             stamp_big="−2 sin 2x", stamp_small="radians!")
SHORTS = [dict(title="Differentiate cos(2x): two mistakes in one line", scenes=[0, 6],
               caption_hook="cos(2x) differentiates to sin(2x)? Wrong twice.")]
