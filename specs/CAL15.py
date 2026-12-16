"""Curve sketching with calculus (CAL15)."""
import math, re
from lib import graph, TICK, CROSS, hl, strike, frac, num

ID = "CAL15"
TITLE = "Curve sketching with calculus"
FOOTER = "Differential calculus"

def ifr(a, b):
    a = a.strip(); b = b.strip()
    if re.search(r'[ +−\-]', a): a = '(' + a + ')'
    if re.search(r'[ +−\-]', b): b = '(' + b + ')'
    return a + '/' + b

D = 'dy/dx'
D2 = 'd²y/dx²'
exp = math.exp

SCENES = []
SCENES.append(dict(padtop=150, beats=[
    "Quick one. Sketch y equals x cubed, minus three x squared, plus four.",
    "Lots of students plot a few points and join them up. The curve crosses the x axis at two, right? It doesn't. It only touches it.",
    "Get a four step checklist right and you can sketch any curve in a couple of minutes. Then we'll use it on a cubic, an exponential, and on sketching a gradient graph."],
  label="The hook", layout="center", els=[
  (0, "up",  '<div class="mono">Exam favourite · sketch the curve</div>', None, ""),
  (0, "pen", '<div class="pen huge">y = x³ − 3x² + 4</div>', "x cubed, minus three x squared, plus four", ""),
  (1, "pen", '<div class="pen mr big2">' + strike('crosses the x axis at x = 2') + '</div>', "crosses the x axis at two", ""),
  (1, "stamp", '<div class="tag">It only touches.</div>', "It only touches it.", ""),
  (2, "up",  '<div class="big gap">A ' + hl('four step') + ' checklist</div>', "four step checklist", ""),
  (2, "up",  '<div class="mono">Cubic · exponential · gradient graph</div>', "a cubic", ""),]))

SCENES.append(dict(padtop=100, beats=[
    "A good sketch isn't a plot of points. It's a list of features, put together in the right order.",
    "Step one. Intercepts. Put x equal to zero for the y intercept, and y equal to zero for the x intercepts. A squared factor means the curve touches the axis.",
    "Step two. Stationary points. Solve the first derivative equals zero, find the y values, and use the second derivative to see which is a maximum and which is a minimum.",
    "Step three. Inflection points. Solve the second derivative equals zero, and check the sign changes.",
    "Step four. End behaviour. What happens to y as x gets very large, or very negative. Then join the features with a smooth curve."],
  label="The idea", els=[
  (0, "up",  '<div class="mono">A sketch is a list of features</div>', None, ""),
  (1, "pen", '<div class="wl">' + num(1) + '<span class="pen">intercepts: x = 0, y = 0 · squared factor ⇒ touch</span></div>', "Intercepts", ""),
  (2, "pen", '<div class="wl">' + num(2) + '<span class="pen">stationary points: f′ = 0, test with f″</span></div>', "Stationary points", ""),
  (3, "pen", '<div class="wl">' + num(3) + '<span class="pen">inflection: f″ = 0 and changes sign</span></div>', "Inflection points", ""),
  (4, "pen", '<div class="wl">' + num(4) + '<span class="pen">' + hl('end behaviour: x → ±∞') + '</span></div>', "End behaviour", ""),]))

SCENES.append(dict(padtop=100, beats=[
    "Here's what each derivative tells you about the shape.",
    "Where the first derivative is positive, the curve is rising. Where it's negative, the curve is falling.",
    "Where the second derivative is positive, the curve bends up, concave up. Where it's negative, it bends down.",
    "And the gradient graph is a mirror. The first derivative is zero at every stationary point of the curve. Its own turning points sit at the curve's inflection points."],
  label="The rules", layout="center", els=[
  (0, "up",  '<div class="mono">What the derivatives tell you</div>', None, ""),
  (1, "pen", '<div class="wl">' + num(1) + '<span class="pen">f′ &gt; 0 rising · f′ &lt; 0 falling</span></div>', "the curve is rising", ""),
  (2, "pen", '<div class="wl">' + num(2) + '<span class="pen">f″ &gt; 0 concave up · f″ &lt; 0 concave down</span></div>', "the second derivative is positive", ""),
  (3, "pen", '<div class="wl">' + num(3) + '<span class="pen">f′ = 0 at stationary points of f</span></div>', "is zero at every stationary point", ""),
  (3, "up",  '<div class="sm">turning points of f′ = inflection points of f</div>', "inflection points", ""),]))

SCENES.append(dict(padtop=60, beats=[
    "Example one. Sketch y equals x cubed minus twelve x, labelling the intercepts, stationary points and the point of inflection.",
    "Factorise. x times x squared minus twelve. So the curve meets the x axis at zero, and at plus or minus two root three, about plus or minus three point four six.",
    "d y by d x is three x squared minus twelve, which is zero at x equals two and negative two. The second derivative is six x. At x equals negative two it's negative, so a maximum at negative two, sixteen.",
    "At x equals two the second derivative is positive, a minimum at two, negative sixteen.",
    "The second derivative six x is zero at x equals zero and changes sign, so the origin is an inflection point. As x gets large, y goes to infinity, and the other way, to negative infinity."],
  label="Example 1", right=graph("g2", 600, 540, (-4.6, 4.6), (-22, 22),
      [(lambda x: x ** 3 - 12 * x, "ink")], points=[(-2, 16), (2, -16), (0, 0)]),
  right_beat=4, right_at="The second derivative six x", els=[
  (0, "up",  '<div class="mono">Example 1 · a cubic</div>', None, ""),
  (0, "pen", '<div class="pen huge">y = x³ − 12x</div>', "x cubed minus twelve x", ""),
  (1, "pen", '<div class="wl">' + num(1) + '<span class="pen">x(x² − 12) = 0 ⇒ x = 0, ±2√3 ≈ ±3.46</span></div>', "Factorise", ""),
  (2, "pen", '<div class="wl">' + num(2) + '<span class="pen">' + D + ' = 3x² − 12 ⇒ x = ±2 · ' + hl('max (−2, 16)') + '</span></div>', "maximum at negative two, sixteen", ""),
  (3, "pen", '<div class="wl">' + num(3) + '<span class="pen">' + hl('min (2, −16)') + '</span></div>', "a minimum at two", ""),
  (4, "up",  '<div class="res">' + TICK + '<span class="sm">inflection at <b>(0, 0)</b> · y → ±∞</span></div>', "the origin is an inflection point", ""),]))

SCENES.append(dict(padtop=60, beats=[
    "Example two. Sketch y equals x e to the negative x. Find the intercepts, the stationary point, the inflection, and describe what happens for large x.",
    "Put y equal to zero. x e to the negative x is zero only when x is zero, because the exponential is never zero. So the curve goes through the origin.",
    "d y by d x is e to the negative x, times one minus x. That's zero at x equals one, and y is one over e, about zero point three seven. The sign goes from positive to negative, so it's a maximum.",
    "The second derivative is e to the negative x, times x minus two. It's zero at x equals two and changes sign, so the point of inflection is two, two over e squared, about zero point two seven.",
    "As x gets large, e to the negative x shrinks faster than x grows, so y approaches zero from above. The x axis is a horizontal asymptote."],
  label="Example 2", right=graph("g3", 600, 540, (-1.2, 6), (-1.2, 0.7),
      [(lambda x: x * exp(-x), "ink")], points=[(0, 0), (1, exp(-1)), (2, 2 * exp(-2))]),
  right_beat=4, right_at="As x gets large", els=[
  (0, "up",  '<div class="mono">Example 2 · an exponential</div>', None, ""),
  (0, "pen", '<div class="pen huge">y = x e<sup>−x</sup></div>', "x e to the negative x", ""),
  (1, "pen", '<div class="wl">' + num(1) + '<span class="pen">y = 0 ⇒ x = 0 · passes through the origin</span></div>', "the origin", ""),
  (2, "pen", '<div class="wl">' + num(2) + '<span class="pen">' + D + ' = e<sup>−x</sup>(1 − x) ⇒ ' + hl('max (1, 1/e)') + '</span></div>', "That's zero at x equals one", ""),
  (3, "pen", '<div class="wl">' + num(3) + '<span class="pen">' + D2 + ' = e<sup>−x</sup>(x − 2) ⇒ inflection (2, 2/e²)</span></div>', "x minus two", ""),
  (4, "up",  '<div class="res">' + TICK + '<span class="sm">y → 0 as x → ∞ · asymptote <b>y = 0</b></span></div>', "horizontal asymptote", ""),]))

SCENES.append(dict(padtop=60, beats=[
    "Example three. A function f has a graph with a maximum at x equals negative one, a minimum at x equals three, and an inflection at x equals one. Sketch the gradient graph, f dash.",
    "At the maximum and the minimum, the gradient is zero. So f dash crosses the x axis at x equals negative one and at x equals three.",
    "To the left of negative one the curve rises, so f dash is positive. Between negative one and three it falls, so f dash is negative. Beyond three it rises again, so f dash is positive.",
    "At the inflection, the curve is steepest downwards. That's the lowest point on the gradient graph, a minimum of f dash at x equals one.",
    "Here f of x is x cubed over three, minus x squared, minus three x. Its gradient graph is the parabola x squared minus two x minus three, with minimum value negative four."],
  label="Example 3", right=graph("g4", 600, 540, (-3, 5), (-6, 6),
      [(lambda x: x ** 2 - 2 * x - 3, "blue")], points=[(-1, 0), (3, 0), (1, -4)]),
  right_beat=4, right_at="Here f of x", els=[
  (0, "up",  '<div class="mono">Example 3 · sketch f′ from f</div>', None, ""),
  (0, "pen", '<div class="wl">' + num(1) + '<span class="pen">f: max x = −1 · min x = 3 · inflection x = 1</span></div>', "a maximum at x equals negative one", ""),
  (1, "pen", '<div class="wl">' + num(2) + '<span class="pen">f′ = 0 at x = −1 and x = 3</span></div>', "crosses the x axis", ""),
  (2, "pen", '<div class="wl">' + num(3) + '<span class="pen">f′: + , − , +</span></div>', "positive", ""),
  (3, "pen", '<div class="wl">' + num(4) + '<span class="pen">' + hl('minimum of f′ at x = 1') + '</span></div>', "lowest point on the gradient graph", ""),
  (4, "up",  '<div class="res">' + TICK + '<span class="sm">f′ = x² − 2x − 3 · min value <b>−4</b></span></div>', "negative four", ""),]))

SCENES.append(dict(padtop=100, padtop_v=0, beats=[
    "Now back to the opening question. Sketch y equals x cubed, minus three x squared, plus four.",
    "Intercepts. At x equals zero, y is four. Factorising gives x plus one, times x minus two, squared. So it crosses at negative one, and only touches at two.",
    "d y by d x is three x, times x minus two. So the stationary points are a maximum at zero, four, and a minimum at two, zero, which sits on the axis.",
    "The second derivative is six x minus six, zero at x equals one, so there's an inflection at one, two. And the curve rises to infinity on the right, falling to negative infinity on the left."],
  label="Back to the hook", right=graph("g5", 600, 540, (-1.8, 3.6), (-2, 8),
      [(lambda x: x ** 3 - 3 * x ** 2 + 4, "ink")], points=[(-1, 0), (0, 4), (2, 0), (1, 2)]),
  right_beat=3, right_at="The second derivative is six x minus six", els=[
  (0, "pen", '<div class="pen huge">y = x³ − 3x² + 4</div>', "x cubed, minus three x squared, plus four", ""),
  (1, "pen", '<div class="wl">' + num(1) + '<span class="pen">y = (x + 1)(x − 2)² · crosses −1, ' + hl('touches 2') + '</span></div>', "Factorising", ""),
  (2, "pen", '<div class="wl">' + num(2) + '<span class="pen">max (0, 4) · min (2, 0)</span></div>', "a maximum at zero, four", ""),
  (3, "up",  '<div class="res">' + TICK + '<span class="sm">inflection <b>(1, 2)</b> · y → ±∞</span></div>', "an inflection at one, two", ""),]))

SCENES.append(dict(padtop=120, beats=[
    "Now, the mistakes that cost marks.",
    "Mistake one. Crossing at a double root. Students see x minus two, squared, and draw the curve going straight through the axis.",
    "A squared factor means the curve touches the axis and turns back. Only an odd power, like x minus two to the power one, crosses.",
    "Mistake two. Giving only the x value of a stationary point. Students write maximum at x equals zero.",
    "The question asks for the point. Always put the y value in too. The maximum is at zero, four."],
  label="Mistakes that cost marks", layout="mistakes", els=[
  (0, "up",  '<div class="mid mr">Mistakes that cost marks</div>', None, ""),
  (1, "up",  '<div class="mono gap">Mistake 1 · a double root</div>', None, ""),
  (1, "pen", '<div class="mrow"><div class="wrong">' + CROSS + '<span class="pen">' + strike('(x − 2)² ⇒ crosses at 2') + '</span></div></div>', "draw the curve going straight through the axis", ""),
  (2, "pen", '<div class="mrow"><div class="right">' + TICK + '<span class="pen">(x − 2)² ⇒ touches at 2</span></div></div>', "touches the axis and turns back", ""),
  (3, "up",  '<div class="mono gap">Mistake 2 · no y value</div>', None, ""),
  (3, "pen", '<div class="mrow"><div class="wrong">' + CROSS + '<span class="pen">' + strike('maximum at x = 0') + '</span></div></div>', "maximum at x equals zero", ""),
  (4, "pen", '<div class="mrow"><div class="right">' + TICK + '<span class="pen">maximum at (0, 4)</span></div></div>', "Always put the y value in too", ""),]))

SCENES.append(dict(padtop=0, beats=[
    "To finish, an exam style question. Sketch y equals x cubed, minus six x squared, plus nine x. Label the intercepts, stationary points and the point of inflection.",
    "Pause the video and have a go first.",
    "Welcome back. Factorise. x times x minus three, squared. So y is zero at x equals zero, where it crosses, and at x equals three, where it touches.",
    "d y by d x is three, times x minus one, times x minus three. So x is one or three. At x equals one, y is four. At x equals three, y is zero.",
    "The second derivative is six x minus twelve. It's negative at one, so a maximum at one, four. It's positive at three, so a minimum at three, zero.",
    "The second derivative is zero at x equals two and changes sign, so the inflection is at two, two. And y goes to infinity on the right, and negative infinity on the left."],
  label="Exam-style question", pause=1, els=[
  (0, "up",  '<div class="qbox"><span class="tag small">Exam-style</span><span class="qtext">Sketch y = x³ − 6x² + 9x. Label intercepts, stationary points and the inflection.</span></div>', None, ""),
  (2, "pen", '<div class="wl s">' + num(1) + '<span class="pen">y = x(x − 3)² · crosses 0, touches 3</span></div>', "Welcome back", ""),
  (3, "pen", '<div class="wl s">' + num(2) + '<span class="pen">' + D + ' = 3(x − 1)(x − 3) ⇒ x = 1, 3 · y = 4, 0</span></div>', "So x is one or three", ""),
  (4, "pen", '<div class="wl s">' + num(3) + '<span class="pen">' + D2 + ' = 6x − 12: ' + hl('max (1, 4)') + ' · min (3, 0)</span></div>', "negative at one", ""),
  (5, "pen", '<div class="wl s">' + num(4) + '<span class="pen ans">' + hl('inflection (2, 2) · y → ±∞') + '</span></div>', "the inflection is at two, two", ""),]))

SCENES.append(dict(padtop=150, beats=[
    "So, curve sketching. Four steps. Intercepts, stationary points, inflection points, and end behaviour.",
    "A squared factor touches the axis. Always give both coordinates. And the gradient graph crosses zero at every stationary point.",
    "Next in the playlist is optimisation problems.",
    "And if you want more practice questions like these, the Show Your Working study guide for your course is linked below. See you in the next one."],
  label="Summary", layout="center", els=[
  (0, "up",  '<div class="big">' + hl('Intercepts · f′ · f″ · ends') + '</div>', None, ""),
  (1, "up",  '<div class="srow"><span class="eq">(x − a)²</span><span class="sm">touches the axis</span></div>', "touches the axis", ""),
  (1, "up",  '<div class="srow"><span class="eq pn">Stationary point</span><span class="sm">give (x, y)</span></div>', "both coordinates", ""),
  (1, "up",  '<div class="srow"><span class="eq mr">f′ = 0</span><span class="sm">at every turning point of f</span></div>', "crosses zero at every stationary point", ""),
  (2, "stamp", '<div class="tag gap">Next up: Optimisation problems →</div>', None, ""),]))

# --- packaging -------------------------------------------------------------
YT = dict(
    title="Curve Sketching with Calculus: A 4-Step Method",
    hook="How to sketch a curve with calculus: intercepts, stationary points, points of inflection and end behaviour, plus how to sketch the gradient graph f'(x) from f(x). Worked examples with x^3 - 12x, x e^(-x) and the exam trap with y = x^3 - 3x^2 + 4 (a double root touches the axis).",
    chapters=["The exam question", "The four step checklist", "What the derivatives tell you",
              "Example 1: sketch x³ − 12x", "Example 2: sketch x e^(−x)", "Example 3: sketching f′ from f",
              "Back to the hook: x³ − 3x² + 4", "Common mistakes that cost marks", "Exam-style cubic sketch", "Summary"],
    covered=["The four step sketching checklist",
             "Intercepts and double roots that touch the axis",
             "Stationary points and the second derivative test",
             "Points of inflection",
             "End behaviour and horizontal asymptotes",
             "Sketching a gradient graph from the original curve",
             "Labelling points with both coordinates"],
    assumes="the second derivative, stationary points and the product rule",
    problems=[(0, "Sketch y = x³ − 3x² + 4."),
              (3, "Sketch y = x³ − 12x, labelling intercepts, stationary points and the inflection."),
              (4, "Sketch y = x e^(−x) and find its stationary point and inflection."),
              (5, "Given the features of f, sketch the gradient graph f′."),
              (8, "Sketch y = x³ − 6x² + 9x, labelling intercepts, stationary points and the inflection.")],
    tags=["curve sketching", "curve sketching calculus", "sketch cubic function", "sketching gradient graph", "points of inflection",
          "stationary points", "double root touches axis", "sketch f prime from f", "maths methods calculus", "calculus curve sketching steps"],
    hashtags=["maths", "calculus", "curvesketching"],
)
THUMB = dict(title_a="CURVE", title_b="SKETCHING", pen="y = x³ − 3x² + 4",
             head="CROSS OR <span class=\"hlwrap\">TOUCH?<b></b></span>",
             stamp_big="4 steps", stamp_small="checklist")
SHORTS = [dict(title="Sketch x³ − 3x² + 4: it only touches at 2", scenes=[0, 6],
               caption_hook="A squared factor touches the axis. It doesn't cross.")]
