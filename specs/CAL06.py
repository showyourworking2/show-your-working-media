"""Optimisation problems (CAL06)."""
import math, re
from lib import graph, TICK, CROSS, hl, strike, frac, num

ID = "CAL06"
TITLE = "Optimisation problems"
FOOTER = "Differential calculus"

def ifr(a, b):
    a = a.strip(); b = b.strip()
    if re.search(r'[ +−\-]', a): a = '(' + a + ')'
    if re.search(r'[ +−\-]', b): b = '(' + b + ')'
    return a + '/' + b

D = 'dV/dx'
SCENES = []
SCENES.append(dict(padtop=150, beats=[
    "Quick one. You cut a square of side x from each corner of a twelve by twelve sheet, and fold up an open box. The volume is x times twelve minus two x, all squared.",
    "Differentiate, set it to zero, and you get two answers. x equals two, and x equals six. Lots of students pick the bigger one, or give both. One of them is impossible.",
    "Optimisation always follows the same five steps. Get them right and you'll never lose a mark. Then we'll use them on a fence, a can, and a maximum at an endpoint."],
  label="The hook", layout="center", els=[
  (0, "up",  '<div class="mono">Exam favourite · the open box</div>', None, ""),
  (0, "pen", '<div class="pen huge">V = x(12 − 2x)²</div>', "x times twelve minus two x", ""),
  (1, "pen", '<div class="pen mr big2">' + strike('x = 2 or x = 6') + '</div>', "x equals two, and x equals six", ""),
  (1, "stamp", '<div class="tag">One is impossible.</div>', "One of them is impossible.", ""),
  (2, "up",  '<div class="big gap">The ' + hl('five steps') + '</div>', "five steps", ""),
  (2, "up",  '<div class="mono">A fence · a can · an endpoint</div>', "a fence", ""),]))

SCENES.append(dict(padtop=100, beats=[
    "Every optimisation problem asks for the biggest or smallest value of something. The method never changes.",
    "Step one. Draw a diagram and name the variables. Step two. Write the quantity you want to optimise as a formula.",
    "Step three. That formula has two variables, so use the constraint to get it down to one, and state the domain. What values of x make sense?",
    "Step four. Differentiate, set it to zero, and solve. Step five. Prove it's a maximum or minimum, check the domain, and answer the question that was asked."],
  label="The idea", els=[
  (0, "up",  '<div class="mono">Same method every time</div>', None, ""),
  (1, "pen", '<div class="wl">' + num(1) + '<span class="pen">diagram · name the variables · formula to optimise</span></div>', "Draw a diagram", ""),
  (2, "pen", '<div class="wl">' + num(2) + '<span class="pen">constraint ⇒ one variable · state the ' + hl('domain') + '</span></div>', "use the constraint", ""),
  (3, "pen", '<div class="wl">' + num(3) + '<span class="pen">differentiate · set to zero · solve</span></div>', "Differentiate", ""),
  (3, "pen", '<div class="wl">' + num(4) + '<span class="pen">' + hl('justify') + ' max/min · check domain · answer</span></div>', "Prove it's a maximum or minimum", ""),]))

SCENES.append(dict(padtop=100, beats=[
    "Here are the two ways to justify a maximum or minimum.",
    "The second derivative test. If the second derivative is negative at the stationary point, it's a maximum. If it's positive, it's a minimum.",
    "Or the sign test. Check the sign of the first derivative either side. Positive then negative is a maximum. Negative then positive is a minimum.",
    "And if the domain is a closed interval, also evaluate the function at both endpoints. The biggest or smallest value overall might be there instead."],
  label="The rules", layout="center", els=[
  (0, "up",  '<div class="mono">Justify it. Two ways</div>', None, ""),
  (1, "pen", '<div class="wl">' + num(1) + '<span class="pen">f″ &lt; 0 ⇒ max · f″ &gt; 0 ⇒ min</span></div>', "The second derivative test", ""),
  (2, "pen", '<div class="wl">' + num(2) + '<span class="pen">f′: + then − ⇒ max · − then + ⇒ min</span></div>', "the sign test", ""),
  (3, "up",  '<div class="sm">closed domain? ' + hl('check both endpoints') + '</div>', "both endpoints", ""),]))

SCENES.append(dict(padtop=60, beats=[
    "Example one. A farmer has one hundred and twenty metres of fencing, to enclose a rectangle against a straight wall. No fence is needed along the wall. Find the maximum area.",
    "Let the two sides be x metres, and the side parallel to the wall be one hundred and twenty minus two x. The area is x times, one hundred and twenty minus two x. The domain is x between zero and sixty.",
    "So A equals one hundred and twenty x, minus two x squared. d A by d x is one hundred and twenty, minus four x. That's zero at x equals thirty.",
    "The second derivative is negative four. It's negative, so this is a maximum.",
    "The sides are thirty and sixty, so the maximum area is one thousand eight hundred square metres."],
  label="Example 1", right=graph("g2", 600, 540, (-3, 63), (-150, 2000),
      [(lambda x: 120 * x - 2 * x ** 2, "ink")], points=[(30, 1800)]),
  right_beat=4, right_at="The sides are thirty and sixty", els=[
  (0, "up",  '<div class="mono">Example 1 · fencing against a wall</div>', None, ""),
  (1, "pen", '<div class="wl">' + num(1) + '<span class="pen">A = x(120 − 2x) · 0 &lt; x &lt; 60</span></div>', "The area is x times", ""),
  (2, "pen", '<div class="wl">' + num(2) + '<span class="pen">dA/dx = 120 − 4x = 0 ⇒ x = 30</span></div>', "That's zero at x equals thirty", ""),
  (3, "pen", '<div class="wl">' + num(3) + '<span class="pen">d²A/dx² = −4 &lt; 0 ⇒ ' + hl('maximum') + '</span></div>', "negative four", ""),
  (4, "up",  '<div class="res">' + TICK + '<span class="sm">30 m by 60 m · max area <b>1800 m²</b></span></div>', "one thousand eight hundred square metres", ""),]))

SCENES.append(dict(padtop=60, beats=[
    "Example two. A closed cylindrical can holds five hundred cubic centimetres. Find the radius that uses the least metal, and the surface area then.",
    "The volume is pi r squared h, equals five hundred. So h is five hundred over pi r squared. The surface area is two pi r squared, plus two pi r h.",
    "Substitute h. The second term becomes one thousand over r. So A equals two pi r squared, plus one thousand over r, with r bigger than zero.",
    "d A by d r is four pi r, minus one thousand over r squared. Set it to zero. r cubed is two hundred and fifty over pi, so r is about four point three zero centimetres.",
    "The second derivative is four pi, plus two thousand over r cubed. It's positive, so a minimum. The surface area is about three hundred and forty nine square centimetres."],
  label="Example 2", els=[
  (0, "up",  '<div class="mono">Example 2 · least metal for a can</div>', None, ""),
  (1, "pen", '<div class="wl">' + num(1) + '<span class="pen">πr²h = 500 ⇒ h = 500/(πr²)</span></div>', "five hundred over pi r squared", ""),
  (2, "pen", '<div class="wl">' + num(2) + '<span class="pen">A = 2πr² + 1000/r · r &gt; 0</span></div>', "Substitute h", ""),
  (3, "pen", '<div class="wl">' + num(3) + '<span class="pen">A′ = 4πr − 1000/r² = 0 ⇒ r³ = 250/π ⇒ r ≈ 4.30</span></div>', "Set it to zero", ""),
  (4, "pen", '<div class="wl">' + num(4) + '<span class="pen">A″ = 4π + 2000/r³ &gt; 0 ⇒ ' + hl('minimum') + '</span></div>', "so a minimum", ""),
  (4, "up",  '<div class="res">' + TICK + '<span class="sm">r ≈ 4.30 cm · min <b>A ≈ 349 cm²</b></span></div>', "three hundred and forty nine", ""),]))

SCENES.append(dict(padtop=60, beats=[
    "Example three. A company's profit, in thousands of dollars, is P equals two x cubed, minus nine x squared, plus twelve x, for x between zero and three. Find the maximum profit.",
    "P dash is six x squared, minus eighteen x, plus twelve. That's six, times x minus one, times x minus two. So x equals one or two.",
    "At x equals one, P is five. At x equals two, P is four. These are stationary points.",
    "But the domain is closed, so check the endpoints. At x equals zero, P is zero. At x equals three, P is fifty four, minus eighty one, plus thirty six, which is nine.",
    "The biggest value is nine, at the endpoint x equals three. Not at the stationary point."],
  label="Example 3", right=graph("g3", 600, 540, (-0.3, 3.3), (-1, 10),
      [(lambda x: 2 * x ** 3 - 9 * x ** 2 + 12 * x, "ink")], points=[(1, 5), (2, 4), (0, 0), (3, 9)]),
  right_beat=4, right_at="The biggest value", els=[
  (0, "up",  '<div class="mono">Example 3 · check the endpoints · 0 ≤ x ≤ 3</div>', None, ""),
  (0, "pen", '<div class="pen huge">P = 2x³ − 9x² + 12x</div>', "two x cubed, minus nine x squared", ""),
  (1, "pen", '<div class="wl">' + num(1) + '<span class="pen">P′ = 6(x − 1)(x − 2) ⇒ x = 1, 2</span></div>', "x equals one or two", ""),
  (2, "pen", '<div class="wl">' + num(2) + '<span class="pen">P(1) = 5 · P(2) = 4</span></div>', "P is five", ""),
  (3, "pen", '<div class="wl">' + num(3) + '<span class="pen">' + hl('endpoints: P(0) = 0 · P(3) = 9') + '</span></div>', "check the endpoints", ""),
  (4, "up",  '<div class="res">' + TICK + '<span class="sm">max profit <b>9</b> at <b>x = 3</b> (endpoint)</span></div>', "the endpoint", ""),]))

SCENES.append(dict(padtop=100, padtop_v=0, beats=[
    "Now back to the opening question. Which of x equals two and x equals six is the box?",
    "The domain first. The sheet is twelve wide, and two x comes off it, so x must be between zero and six. At x equals six, the base has width zero. There's no box.",
    "So x equals two. The second derivative is twenty four x, minus ninety six, which is negative forty eight. A maximum.",
    "The volume is two, times eight squared, which is one hundred and twenty eight cubic centimetres."],
  label="Back to the hook", right=graph("g4", 600, 540, (-0.5, 7), (-100, 200),
      [(lambda x: x * (12 - 2 * x) ** 2, "ink")], points=[(2, 128), (6, 0)]),
  right_beat=3, right_at="The volume is two", els=[
  (0, "pen", '<div class="pen huge">V = 4x³ − 48x² + 144x</div>', "Which of x equals two", ""),
  (1, "pen", '<div class="wl">' + num(1) + '<span class="pen">' + hl('0 &lt; x &lt; 6') + ' · x = 6 ⇒ no base</span></div>', "The domain first", ""),
  (2, "pen", '<div class="wl">' + num(2) + '<span class="pen">V″ = 24x − 96 = −48 at x = 2 ⇒ max</span></div>', "negative forty eight", ""),
  (3, "up",  '<div class="res">' + TICK + '<span class="sm">x = 2 · max <b>V = 128 cm³</b></span></div>', "one hundred and twenty eight cubic centimetres", ""),]))

SCENES.append(dict(padtop=120, beats=[
    "Now, the mistakes that cost marks.",
    "Mistake one. Stopping at the stationary point. Students find d A by d x equals zero, solve it, and write maximum, without checking.",
    "You must justify it. Use the second derivative, or the sign of the first derivative either side, and say what it shows.",
    "Mistake two. Answering with x. The question asked for the area, but students give x equals thirty.",
    "Read the question again at the end. x is thirty, but the maximum area is one thousand eight hundred square metres."],
  label="Mistakes that cost marks", layout="mistakes", els=[
  (0, "up",  '<div class="mid mr">Mistakes that cost marks</div>', None, ""),
  (1, "up",  '<div class="mono gap">Mistake 1 · no justification</div>', None, ""),
  (1, "pen", '<div class="mrow"><div class="wrong">' + CROSS + '<span class="pen">' + strike('A′ = 0 ⇒ x = 30 ⇒ maximum') + '</span></div></div>', "write maximum, without checking", ""),
  (2, "pen", '<div class="mrow"><div class="right">' + TICK + '<span class="pen">A″ = −4 &lt; 0 ⇒ maximum</span></div></div>', "You must justify it", ""),
  (3, "up",  '<div class="mono gap">Mistake 2 · answering with x</div>', None, ""),
  (3, "pen", '<div class="mrow"><div class="wrong">' + CROSS + '<span class="pen">' + strike('max area is x = 30') + '</span></div></div>', "give x equals thirty", ""),
  (4, "pen", '<div class="mrow"><div class="right">' + TICK + '<span class="pen">max area = 1800 m²</span></div></div>', "Read the question again", ""),]))

SCENES.append(dict(padtop=0, beats=[
    "To finish, an exam style question. An open tank has a square base of side x metres and a volume of thirty two cubic metres. Find the dimensions that use the least material, and prove it's a minimum.",
    "Pause the video and have a go first.",
    "Welcome back. The volume is x squared h, equals thirty two. So h is thirty two over x squared.",
    "The surface area is the base, x squared, plus four sides, four x h. Substituting, S equals x squared, plus one hundred and twenty eight over x, for x bigger than zero.",
    "S dash is two x, minus one hundred and twenty eight over x squared. It's zero when x cubed is sixty four, so x equals four.",
    "The second derivative is two, plus two hundred and fifty six over x cubed. At x equals four, that's six, positive, so a minimum.",
    "So the base is four metres square, and h is thirty two over sixteen, which is two metres. The least surface area is forty eight square metres."],
  label="Exam-style question", pause=1, els=[
  (0, "up",  '<div class="qbox"><span class="tag small">Exam-style</span><span class="qtext">An open tank has a square base of side x m and volume 32 m³. Find the dimensions that minimise the material, and justify it.</span></div>', None, ""),
  (2, "pen", '<div class="wl s">' + num(1) + '<span class="pen">x²h = 32 ⇒ h = 32/x²</span></div>', "Welcome back", ""),
  (3, "pen", '<div class="wl s">' + num(2) + '<span class="pen">S = x² + 4xh = x² + 128/x</span></div>', "Substituting", ""),
  (4, "pen", '<div class="wl s">' + num(3) + '<span class="pen">S′ = 2x − 128/x² = 0 ⇒ x³ = 64 ⇒ x = 4</span></div>', "S dash is two x", ""),
  (5, "pen", '<div class="wl s">' + num(4) + '<span class="pen">S″ = 2 + 256/x³ = 6 &gt; 0 ⇒ ' + hl('min') + '</span></div>', "so a minimum", ""),
  (6, "pen", '<div class="wl s">' + num(5) + '<span class="pen ans">' + hl('4 m × 4 m × 2 m · S = 48 m²') + '</span></div>', "forty eight square metres", ""),]))

SCENES.append(dict(padtop=150, beats=[
    "So, optimisation. Five steps. Diagram, formula, one variable with its domain, differentiate, then justify and answer.",
    "Justify with the second derivative or the sign test. On a closed domain, check the endpoints. And answer the question that was asked.",
    "Next in the playlist is antidifferentiation.",
    "And if you want more practice questions like these, the Show Your Working study guide for your course is linked below. See you in the next one."],
  label="Summary", layout="center", els=[
  (0, "up",  '<div class="big">' + hl('Formula · domain · A′ = 0 · justify') + '</div>', None, ""),
  (1, "up",  '<div class="srow"><span class="eq">f″ &lt; 0</span><span class="sm">maximum</span></div>', "second derivative", ""),
  (1, "up",  '<div class="srow"><span class="eq pn">Endpoints</span><span class="sm">closed domain: check both</span></div>', "check the endpoints", ""),
  (1, "up",  '<div class="srow"><span class="eq mr">Last step</span><span class="sm">answer what was asked</span></div>', "answer the question that was asked", ""),
  (2, "stamp", '<div class="tag gap">Next up: Antidifferentiation →</div>', None, ""),]))

# --- packaging -------------------------------------------------------------
YT = dict(
    title="Optimisation Problems: The 5-Step Method for Exams",
    hook="How to solve optimisation problems in calculus: maximum area, minimum surface area and maximum profit. The five step method, domain restrictions, justifying a maximum or minimum with the second derivative, and checking endpoints. Worked examples with a fence against a wall, a cylindrical can and an open box V = x(12 - 2x)^2.",
    chapters=["The open box trap", "The five step method", "How to justify a max or min",
              "Example 1: fencing against a wall", "Example 2: least metal for a can", "Example 3: a maximum at an endpoint",
              "Back to the hook: which x is the box?", "Common mistakes that cost marks", "Exam-style open tank", "Summary"],
    covered=["The five step optimisation method",
             "Using a constraint to reduce to one variable",
             "Stating the domain",
             "Justifying a maximum or minimum with f double dash or the sign test",
             "Checking endpoints on a closed domain",
             "Answering the question that was asked"],
    assumes="the product rule, the second derivative and stationary points",
    problems=[(0, "Find the volume of the open box V = x(12 − 2x)² and decide which stationary point is valid."),
              (3, "A farmer has 120 m of fencing to enclose a rectangle against a wall. Find the maximum area."),
              (4, "A closed can holds 500 cm³. Find the radius that minimises the surface area."),
              (5, "Find the maximum of P = 2x³ − 9x² + 12x for 0 ≤ x ≤ 3."),
              (8, "An open tank has a square base and volume 32 m³. Find the dimensions that minimise the material.")],
    tags=["optimisation problems", "optimization calculus", "maximum area problem", "minimum surface area", "open box maximum volume",
          "calculus word problems", "max min problems", "endpoint check", "maths methods calculus", "second derivative test"],
    hashtags=["maths", "calculus", "optimisation"],
)
THUMB = dict(title_a="OPTIMISATION", title_b="PROBLEMS", pen="V = x(12 − 2x)²",
             head="WHICH <span class=\"hlwrap\">x?<b></b></span>",
             stamp_big="5 steps", stamp_small="max / min")
SHORTS = [dict(title="Open box: x = 2 or x = 6? One is impossible", scenes=[0, 6],
               caption_hook="Two answers from V′ = 0. Only one is a box.")]
