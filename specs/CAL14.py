"""The second derivative: concavity and points of inflection (CAL14)."""
import math, re
from lib import graph, TICK, CROSS, hl, strike, frac, num

ID = "CAL14"
TITLE = "The second derivative: concavity and points of inflection"
FOOTER = "Differential calculus"

def ifr(a, b):
    a = a.strip(); b = b.strip()
    if re.search(r'[ +−\-]', a): a = '(' + a + ')'
    if re.search(r'[ +−\-]', b): b = '(' + b + ')'
    return a + '/' + b

D = 'dy/dx'
D2 = 'd²y/dx²'
exp, sqrt = math.exp, math.sqrt

SCENES = []
SCENES.append(dict(padtop=150, beats=[
    "Quick one. Find the point of inflection on y equals x to the fourth.",
    "Lots of students differentiate twice, get twelve x squared, set it to zero, and write inflection at x equals zero. It looks right. It isn't.",
    "Setting the second derivative to zero is only the first step. Get the full test right and you'll never lose this mark. Then we'll use the second derivative on concavity, stationary points and motion."],
  label="The hook", layout="center", els=[
  (0, "up",  '<div class="mono">Exam trap · inflection</div>', None, ""),
  (0, "pen", '<div class="pen huge">y = x⁴ &nbsp;·&nbsp; inflection?</div>', "x to the fourth", ""),
  (1, "pen", '<div class="pen mr big2">' + strike(D2 + ' = 12x² = 0 ⇒ inflection at x = 0') + '</div>', "twelve x squared", ""),
  (1, "stamp", '<div class="tag">Not so fast.</div>', "It isn't.", ""),
  (2, "up",  '<div class="big gap">The ' + hl('sign change') + ' matters</div>', "the full test", ""),
  (2, "up",  '<div class="mono">Concavity · stationary points · motion</div>', "concavity", ""),]))

SCENES.append(dict(padtop=100, beats=[
    "The first derivative is the gradient. The second derivative is how fast the gradient is changing.",
    "If the second derivative is positive, the gradient is increasing. The curve bends upwards, like a smile. That's concave up.",
    "If the second derivative is negative, the gradient is decreasing. The curve bends downwards, like a frown. That's concave down.",
    "A point of inflection is where the concavity changes. The second derivative changes sign. On y equals x cubed minus three x squared, that happens at x equals one.",
    "Careful. At an inflection point the second derivative is zero, but zero alone isn't enough. It must change sign."],
  label="The idea", right=graph("g1", 620, 560, (-1.2, 3.4), (-5, 5),
      [(lambda x: x ** 3 - 3 * x ** 2, "ink")], points=[(1, -2)]),
  right_beat=3, right_at="A point of inflection", els=[
  (0, "up",  '<div class="mono">Gradient of the gradient</div>', None, ""),
  (1, "pen", '<div class="wl">' + num(1) + '<span class="pen">' + D2 + ' &gt; 0 ⇒ concave up (smile)</span></div>', "like a smile", ""),
  (2, "pen", '<div class="wl">' + num(2) + '<span class="pen">' + D2 + ' &lt; 0 ⇒ concave down (frown)</span></div>', "like a frown", ""),
  (3, "pen", '<div class="wl">' + num(3) + '<span class="pen">' + hl('inflection: ' + D2 + ' changes sign') + '</span></div>', "The second derivative changes sign", ""),
  (4, "up",  '<div class="mono">Zero alone isn\'t enough</div>', "zero alone isn't enough", ""),]))

SCENES.append(dict(padtop=100, beats=[
    "Here are the three jobs for the second derivative. First, concavity. Positive means concave up, negative means concave down.",
    "Second, the stationary point test. Where the first derivative is zero, a positive second derivative is a minimum. A negative one is a maximum.",
    "If the second derivative is zero there, the test fails. Check the sign of the first derivative either side instead.",
    "Third, motion. If x of t is position, the first derivative is velocity, and the second derivative is acceleration."],
  label="The rules", els=[
  (0, "up",  '<div class="mono">Three jobs for the second derivative</div>', None, ""),
  (0, "pen", '<div class="wl">' + num(1) + '<span class="pen">concavity: f″ &gt; 0 up · f″ &lt; 0 down</span></div>', "concavity", ""),
  (1, "pen", '<div class="wl">' + num(2) + '<span class="pen">f′ = 0: f″ &gt; 0 min · f″ &lt; 0 max</span></div>', "stationary point test", ""),
  (2, "up",  '<div class="sm">f″ = 0 there? test fails · check f′ either side</div>', "the test fails", ""),
  (3, "pen", '<div class="wl">' + num(3) + '<span class="pen">x(t) → v = x′(t) → a = x″(t)</span></div>', "velocity", ""),]))

SCENES.append(dict(padtop=60, beats=[
    "Example one. For y equals x cubed, minus six x squared, plus nine x, plus one, find the stationary points, their nature, and the point of inflection.",
    "d y by d x is three x squared, minus twelve x, plus nine. That factorises as three, times x minus one, times x minus three. So x equals one or three.",
    "The second derivative is six x minus twelve. At x equals one, that's negative six. Concave down, so a maximum. y is five.",
    "At x equals three, the second derivative is positive six. Concave up, so a minimum. y is one.",
    "The inflection is where six x minus twelve equals zero. x equals two. It changes from negative to positive, so it's a true inflection, at two, three."],
  label="Example 1", right=graph("g2", 600, 540, (-0.2, 4.2), (-1.5, 7.5),
      [(lambda x: x ** 3 - 6 * x ** 2 + 9 * x + 1, "ink")], points=[(1, 5), (3, 1), (2, 3)]),
  right_beat=4, right_at="The inflection is where", els=[
  (0, "up",  '<div class="mono">Example 1 · a cubic</div>', None, ""),
  (0, "pen", '<div class="pen huge">y = x³ − 6x² + 9x + 1</div>', "x cubed, minus six x squared", ""),
  (1, "pen", '<div class="wl">' + num(1) + '<span class="pen">' + D + ' = 3(x − 1)(x − 3) ⇒ x = 1, 3</span></div>', "That factorises", ""),
  (2, "pen", '<div class="wl">' + num(2) + '<span class="pen">' + D2 + ' = 6x − 12: x = 1 → −6 ⇒ ' + hl('max (1, 5)') + '</span></div>', "At x equals one", ""),
  (3, "pen", '<div class="wl">' + num(3) + '<span class="pen">x = 3 → +6 ⇒ ' + hl('min (3, 1)') + '</span></div>', "At x equals three", ""),
  (4, "up",  '<div class="res">' + TICK + '<span class="sm">inflection at <b>(2, 3)</b></span></div>', "two, three", ""),]))

SCENES.append(dict(padtop=60, beats=[
    "Example two. Find where y equals x to the fourth, minus four x cubed, is concave up and concave down, and find any points of inflection.",
    "d y by d x is four x cubed, minus twelve x squared. The second derivative is twelve x squared, minus twenty four x. That's twelve x, times x minus two.",
    "It's zero at x equals zero and x equals two. These are the candidates.",
    "For x below zero, both factors are negative, so the product is positive. Concave up. Between zero and two, the signs differ, so negative. Concave down. Beyond two, positive again. Concave up.",
    "The sign changes at both, so both are inflection points. At zero, y is zero. At two, y is sixteen minus thirty two, which is negative sixteen."],
  label="Example 2", right=graph("g3", 600, 540, (-1.2, 4.2), (-20, 30),
      [(lambda x: x ** 4 - 4 * x ** 3, "ink")], points=[(0, 0), (2, -16)]),
  right_beat=4, right_at="The sign changes", els=[
  (0, "up",  '<div class="mono">Example 2 · concavity of a quartic</div>', None, ""),
  (0, "pen", '<div class="pen huge">y = x⁴ − 4x³</div>', "x to the fourth, minus four x cubed", ""),
  (1, "pen", '<div class="wl">' + num(1) + '<span class="pen">' + D2 + ' = 12x² − 24x = 12x(x − 2)</span></div>', "twelve x, times x minus two", ""),
  (2, "pen", '<div class="wl">' + num(2) + '<span class="pen">' + D2 + ' = 0 at x = 0 and x = 2</span></div>', "the candidates", ""),
  (3, "pen", '<div class="wl">' + num(3) + '<span class="pen">x &lt; 0: up · 0 &lt; x &lt; 2: down · x &gt; 2: up</span></div>', "For x below zero", ""),
  (4, "up",  '<div class="res">' + TICK + '<span class="sm">inflections: <b>(0, 0)</b> and <b>(2, −16)</b></span></div>', "negative sixteen", ""),]))

SCENES.append(dict(padtop=60, beats=[
    "Example three. A particle moves so that its position is x equals t cubed, minus six t squared, plus nine t metres, after t seconds. Find when it is at rest, and the acceleration then.",
    "Velocity is the derivative. v equals three t squared, minus twelve t, plus nine. That's three, times t minus one, times t minus three.",
    "At rest means v equals zero, so t equals one second and t equals three seconds.",
    "Acceleration is the second derivative. a equals six t minus twelve. At t equals one, a is negative six. At t equals three, a is positive six.",
    "At t equals one the particle is at four metres, about to turn back. At t equals three it's at zero metres, about to move forward again."],
  label="Example 3", els=[
  (0, "up",  '<div class="mono">Example 3 · position, velocity, acceleration</div>', None, ""),
  (0, "pen", '<div class="pen huge">x = t³ − 6t² + 9t</div>', "t cubed, minus six t squared", ""),
  (1, "pen", '<div class="wl">' + num(1) + '<span class="pen">v = 3t² − 12t + 9 = 3(t − 1)(t − 3)</span></div>', "Velocity is the derivative", ""),
  (2, "pen", '<div class="wl">' + num(2) + '<span class="pen">v = 0 ⇒ t = 1 s, 3 s</span></div>', "At rest means", ""),
  (3, "pen", '<div class="wl">' + num(3) + '<span class="pen">a = 6t − 12: t = 1 → <b>−6</b> · t = 3 → <b>+6</b> m/s²</span></div>', "Acceleration is the second derivative", ""),
  (4, "up",  '<div class="res">' + TICK + '<span class="sm">x(1) = 4 m · x(3) = 0 m</span></div>', "four metres", ""),]))

SCENES.append(dict(padtop=100, padtop_v=0, beats=[
    "Now back to the opening question. Is there a point of inflection on y equals x to the fourth?",
    "The second derivative is twelve x squared. It's zero at x equals zero, so zero is a candidate.",
    "But check either side. At x equals negative one, twelve x squared is twelve. At x equals one, it's twelve too. Positive on both sides.",
    "No sign change, so no inflection. The curve is concave up everywhere, and x equals zero is just the minimum."],
  label="Back to the hook", right=graph("g4", 600, 540, (-1.6, 1.6), (-0.5, 5.5),
      [(lambda x: x ** 4, "ink")], points=[(0, 0)]),
  right_beat=3, right_at="No sign change", els=[
  (0, "pen", '<div class="pen huge">y = x⁴</div>', "y equals x to the fourth", ""),
  (1, "pen", '<div class="wl">' + num(1) + '<span class="pen">' + D2 + ' = 12x² = 0 at x = 0</span></div>', "twelve x squared", ""),
  (2, "pen", '<div class="wl">' + num(2) + '<span class="pen">x = −1: 12 &nbsp;·&nbsp; x = 1: 12</span></div>', "At x equals negative one", ""),
  (3, "up",  '<div class="res">' + CROSS + '<span class="sm mr">No sign change ⇒ no inflection (it\'s a minimum)</span></div>', "No sign change", ""),]))

SCENES.append(dict(padtop=120, beats=[
    "Now, the mistakes that cost marks.",
    "Mistake one. Saying second derivative zero means inflection. Students find f double dash equals zero and stop.",
    "You must show the sign changes either side. For x to the fourth, it doesn't, so there's no inflection.",
    "Mistake two. Mixing up the test. Students say a positive second derivative means a maximum.",
    "Positive means concave up, a smile, so the stationary point is a minimum. Negative means a frown, a maximum."],
  label="Mistakes that cost marks", layout="mistakes", els=[
  (0, "up",  '<div class="mid mr">Mistakes that cost marks</div>', None, ""),
  (1, "up",  '<div class="mono gap">Mistake 1 · stopping at zero</div>', None, ""),
  (1, "pen", '<div class="mrow"><div class="wrong">' + CROSS + '<span class="pen">' + strike('f″(x) = 0 ⇒ inflection') + '</span></div></div>', "second derivative zero means inflection", ""),
  (2, "pen", '<div class="mrow"><div class="right">' + TICK + '<span class="pen">f″ = 0 and f″ changes sign ⇒ inflection</span></div></div>', "show the sign changes", ""),
  (3, "up",  '<div class="mono gap">Mistake 2 · mixing up the test</div>', None, ""),
  (3, "pen", '<div class="mrow"><div class="wrong">' + CROSS + '<span class="pen">' + strike('f″ &gt; 0 ⇒ maximum') + '</span></div></div>', "positive second derivative means a maximum", ""),
  (4, "pen", '<div class="mrow"><div class="right">' + TICK + '<span class="pen">f″ &gt; 0 ⇒ minimum · f″ &lt; 0 ⇒ maximum</span></div></div>', "Positive means concave up", ""),]))

SCENES.append(dict(padtop=0, beats=[
    "To finish, an exam style question. Show that y equals e to the negative x squared has points of inflection at x equals plus or minus one over root two, and find their y values.",
    "Pause the video and have a go first.",
    "Welcome back. d y by d x equals negative two x, times e to the negative x squared. That's the chain rule.",
    "Now the product rule. The second derivative is negative two, times e to the negative x squared, plus negative two x, times negative two x, times e to the negative x squared.",
    "That simplifies to four x squared minus two, times e to the negative x squared. Or two, times two x squared minus one, times e to the negative x squared.",
    "The exponential is never zero. So two x squared minus one equals zero, and x equals plus or minus one over root two.",
    "Two x squared minus one is positive below negative one over root two, negative between, and positive above one over root two. So the sign changes at both points, and they are both inflection points. y is e to the negative one half, about zero point six one."],
  label="Exam-style question", pause=1, els=[
  (0, "up",  '<div class="qbox"><span class="tag small">Exam-style</span><span class="qtext">y = e^(−x²). Show there are points of inflection at x = ±1/√2 and find their y values.</span></div>', None, ""),
  (2, "pen", '<div class="wl s">' + num(1) + '<span class="pen">' + D + ' = −2x e^(−x²)</span></div>', "Welcome back", ""),
  (3, "pen", '<div class="wl s">' + num(2) + '<span class="pen">' + D2 + ' = −2e^(−x²) + (−2x)(−2x)e^(−x²)</span></div>', "the product rule", ""),
  (4, "pen", '<div class="wl s">' + num(3) + '<span class="pen">' + D2 + ' = 2(2x² − 1)e^(−x²)</span></div>', "That simplifies", ""),
  (5, "pen", '<div class="wl s">' + num(4) + '<span class="pen">2x² − 1 = 0 ⇒ x = ±' + ifr('1', '√2') + '</span></div>', "never zero", ""),
  (6, "pen", '<div class="wl s">' + num(5) + '<span class="pen ans">' + hl('signs + − + ✓ · y = e^(−½) ≈ 0.61') + '</span></div>', "y is e to the negative one half", ""),]))

SCENES.append(dict(padtop=150, beats=[
    "So, the second derivative. It's the gradient of the gradient. Positive is concave up, negative is concave down.",
    "A point of inflection is where concavity changes, so the second derivative must change sign. Zero alone isn't enough. At a stationary point, positive is a minimum and negative is a maximum.",
    "Next in the playlist is curve sketching with calculus.",
    "And if you want more practice questions like these, the Show Your Working study guide for your course is linked below. See you in the next one."],
  label="Summary", layout="center", els=[
  (0, "up",  '<div class="big">' + hl('f″ &gt; 0 up · f″ &lt; 0 down') + '</div>', None, ""),
  (1, "up",  '<div class="srow"><span class="eq">Inflection</span><span class="sm">f″ changes sign</span></div>', "must change sign", ""),
  (1, "up",  '<div class="srow"><span class="eq pn">f′ = 0, f″ &gt; 0</span><span class="sm">minimum</span></div>', "positive is a minimum", ""),
  (1, "up",  '<div class="srow"><span class="eq mr">f′ = 0, f″ &lt; 0</span><span class="sm">maximum</span></div>', "negative is a maximum", ""),
  (2, "stamp", '<div class="tag gap">Next up: Curve sketching with calculus →</div>', None, ""),]))

# --- packaging -------------------------------------------------------------
YT = dict(
    title="Second Derivative: Concavity and Inflection Points",
    hook="How to use the second derivative: concave up and concave down, points of inflection, the second derivative test for maxima and minima, and acceleration. Worked examples with x^3 - 6x^2 + 9x + 1, x^4 - 4x^3 and e^(-x^2), plus the exam trap with y = x^4.",
    chapters=["The exam trap", "Concavity and the sign of the second derivative", "Three jobs for the second derivative",
              "Example 1: a cubic with a max, min and inflection", "Example 2: concavity of a quartic", "Example 3: position, velocity and acceleration",
              "Back to the hook: why x⁴ has no inflection", "Common mistakes that cost marks", "Exam-style inflection of e^(−x²)", "Summary"],
    covered=["The second derivative as the gradient of the gradient",
             "Concave up and concave down",
             "Points of inflection and why the sign must change",
             "The second derivative test for maxima and minima",
             "When the second derivative test fails",
             "Position, velocity and acceleration",
             "Showing inflection points of e^(-x^2)"],
    assumes="the product rule, the chain rule and stationary points",
    problems=[(0, "Find the point of inflection on y = x⁴."),
              (3, "For y = x³ − 6x² + 9x + 1, find the stationary points, their nature and the point of inflection."),
              (4, "Find where y = x⁴ − 4x³ is concave up and concave down and any points of inflection."),
              (5, "A particle has position x = t³ − 6t² + 9t metres. Find when it is at rest and the acceleration then."),
              (8, "Show that y = e^(−x²) has points of inflection at x = ±1/√2 and find their y values.")],
    tags=["second derivative", "concavity", "points of inflection", "concave up concave down", "second derivative test",
          "second derivative calculus", "inflection point example", "acceleration second derivative", "maths methods calculus", "stationary points nature"],
    hashtags=["maths", "calculus", "inflection"],
)
THUMB = dict(title_a="INFLECTION", title_b="POINTS", pen="y = x⁴",
             head="IS <span class=\"hlwrap\">ZERO<b></b></span> ENOUGH?",
             stamp_big="f″ = 0 ≠ ✓", stamp_small="sign flip")
SHORTS = [dict(title="Is x⁴ an inflection at x = 0? Not so fast", scenes=[0, 6],
               caption_hook="f″ = 0 doesn't prove an inflection point.")]
