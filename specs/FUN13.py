"""Power functions and hyperbolas (FUN13)."""
import math
from lib import graph, TICK, CROSS, hl, strike, frac, num

ID = "FUN13"
TITLE = "Power functions and hyperbolas"
FOOTER = "Functions & algebra"

SCENES = []
SCENES.append(dict(padtop=150, beats=["Here's a sketch that trips up loads of students. y equals two over x minus one, plus three.", "Most people put the asymptote at x equals negative one. That's wrong, and it wrecks the whole sketch.", "By the end of this video, you'll read the asymptotes straight off, and sketch it in four steps."],
  label="The hook", layout="center", els=[
  (0, "up",  '<div class="mono">Hyperbolas · sketching</div>', None, ""),
  (0, "up",  '<div class="mid">Sketch</div>', "Here's a sketch", ""),
  (0, "pen", '<div class="pen huge">y = ' + frac('2', 'x − 1') + ' + 3</div>', "two over x minus one", ""),
  (1, "pen", '<div class="pen mr">' + strike('asymptote x = −1') + '</div>', "Most people", ""),
  (1, "stamp", '<div class="tag">Wrong.</div>', "That's wrong", ""),
  (2, "up",  '<div class="big gap">' + hl('4 steps') + '</div>', "four steps", ""),]))
SCENES.append(dict(padtop=70, beats=["First, power functions. These are graphs of x to the power of n.", "Even powers, like x squared or x to the four, make a U shape. They pass through negative one, one, and one, one, and they're never negative.", "Odd powers, like x cubed, go from bottom left to top right, through negative one, negative one.", "And the square root of x is x to the power of a half. It starts at the origin and only exists for x greater than or equal to zero."],
  label="Power functions", layout="cards", els=[
  (0, "up",  '<div class="mid">Power functions: y = xⁿ</div>', None, ""),
  (1, "card", '<div class="card"><div class="eq">y = x²</div>' + graph("g1", 470, 330, (-2, 2), (-1, 4), [(lambda x: x*x, "ink")], points=[(-1, 1), (1, 1)]) + '<div class="pen sm2">even power · U shape</div></div>', None, ""),
  (2, "card", '<div class="card"><div class="eq pn">y = x³</div>' + graph("g2", 470, 330, (-2, 2), (-3, 3), [(lambda x: x**3, "blue")], points=[(-1, -1), (1, 1)]) + '<div class="pen sm2">odd power</div></div>', None, ""),
  (3, "card", '<div class="card"><div class="eq mr">y = √x = x<sup>½</sup></div>' + graph("g3", 470, 330, (-1, 5), (-1, 3), [(lambda x: math.sqrt(x), "maroon")], points=[(0, 0), (1, 1), (4, 2)]) + '<div class="pen sm2 mr">x ≥ 0 only</div></div>', None, ""),
  (3, "up",  '<div class="sm">even powers: U shape · odd powers: bottom left to top right</div>', "And the square root", ""),]))
SCENES.append(dict(padtop=60, beats=["Now negative powers. y equals one over x is the hyperbola. You can't divide by zero, so x can't be zero, and y never reaches zero either. Those lines, x equals zero and y equals zero, are the asymptotes.", "y equals one over x squared is sometimes called a truncus. x squared is always positive, so both branches sit above the x axis.", "Here's the big idea. In y equals a over x minus h, plus k, the vertical asymptote is x equals h, and the horizontal asymptote is y equals k.", "So y equals one over x minus two, plus one, has asymptotes x equals two and y equals one. The whole picture just shifts."],
  label="Hyperbolas and asymptotes", layout="cards", els=[
  (0, "up",  '<div class="mid">Negative powers</div>', None, ""),
  (0, "card", '<div class="card"><div class="eq">y = 1/x</div>' + graph("g4", 470, 330, (-4, 4), (-4, 4), [(lambda x: 1/x, "ink")]) + '<div class="pen sm2">asymptotes x = 0, y = 0</div></div>', None, ""),
  (1, "card", '<div class="card"><div class="eq pn">y = 1/x²</div>' + graph("g5", 470, 330, (-4, 4), (-1, 5), [(lambda x: 1/(x*x), "blue")]) + '<div class="pen sm2">truncus · always above</div></div>', None, ""),
  (3, "card", '<div class="card"><div class="eq mr">y = 1/(x − 2) + 1</div>' + graph("g6", 470, 330, (-2, 6), (-3, 5), [(lambda x: 1/(x - 2) + 1, "maroon")]) + '<div class="pen sm2 mr">asymptotes x = 2, y = 1</div></div>', None, ""),
  (2, "up",  '<div class="sm">y = ' + frac('a', 'x − h') + ' + k → asymptotes ' + hl('x = h, y = k') + '</div>', "Here's the big idea", ""),]))
SCENES.append(dict(padtop=10, beats=["Let's sketch a truncus. y equals one over x plus two, all squared, minus one.", "Asymptotes first. x plus two can't be zero, so x equals negative two. And the minus one moves the horizontal asymptote to y equals negative one.", "The y intercept. Put x equals zero. One over four, minus one, is negative three quarters.", "The x intercepts. Set y equal to zero. One over x plus two, all squared, equals one. So x plus two, all squared, is one, which means x plus two is one or negative one.", "So x equals negative one, or x equals negative three. Both branches sit above the asymptote, so the range is y greater than negative one."],
  label="Example 1: a truncus", right=graph("g7", 560, 520, (-6, 2), (-2, 5), [(lambda x: 1/(x + 2)**2 - 1, "blue")], points=[(0, -0.75), (-1, 0), (-3, 0)]), right_beat=2, right_at="y intercept", els=[
  (0, "up",  '<div class="mono">Example 1 · a truncus</div>', None, ""),
  (0, "pen", '<div class="pen huge">y = ' + frac('1', '(x + 2)²') + ' − 1</div>', "sketch a truncus", ""),
  (1, "pen", '<div class="wl">' + num(1) + '<span class="pen">asymptotes: x = −2, &nbsp;y = −1</span></div>', "Asymptotes first", ""),
  (2, "pen", '<div class="wl">' + num(2) + '<span class="pen">x = 0: 1/4 − 1 = ' + hl('−¾') + '</span></div>', "Put x equals zero", ""),
  (3, "pen", '<div class="wl">' + num(3) + '<span class="pen">1/(x + 2)² = 1 ⇒ x + 2 = ±1</span></div>', "Set y equal to zero", ""),
  (4, "pen", '<div class="wl">' + num(4) + '<span class="pen">x = −1 or x = −3 &nbsp;·&nbsp; x ≠ −2, &nbsp;y &gt; −1</span></div>', "So x equals negative one", ""),]))
SCENES.append(dict(padtop=60, beats=["Now a square root graph. y equals two times the square root of x minus one, minus four.", "The inside can't be negative, so x minus one is at least zero. The graph starts at x equals one. Put that in, and y is two times zero, minus four, which is negative four. So the starting point is one, negative four.", "The x intercept. Two root x minus one, minus four, equals zero. So root x minus one equals two. Square both sides. x minus one equals four, so x equals five.", "It starts at one, negative four and rises forever, so the domain is x greater than or equal to one, and the range is y greater than or equal to negative four."],
  label="Example 2: a square root graph", right=graph("g8", 560, 500, (-1, 9), (-5, 3), [(lambda x: 2*math.sqrt(x - 1) - 4, "ink")], points=[(1, -4), (5, 0)]), right_beat=1, right_at="starting point", els=[
  (0, "up",  '<div class="mono">Example 2 · a square root graph</div>', None, ""),
  (0, "pen", '<div class="pen huge">y = 2√(x − 1) − 4</div>', "two times the square root", ""),
  (1, "pen", '<div class="wl">' + num(1) + '<span class="pen">starts at x = 1: y = 2(0) − 4 ⇒ (1, −4)</span></div>', "The graph starts", ""),
  (2, "pen", '<div class="wl">' + num(2) + '<span class="pen">2√(x − 1) = 4 ⇒ √(x − 1) = 2</span></div>', "The x intercept", ""),
  (2, "pen", '<div class="wl">' + num(3) + '<span class="pen">x − 1 = 4 ⇒ x = 5</span></div>', "Square both sides", ""),
  (3, "up",  '<div class="res">' + TICK + '<span class="sm">domain x ≥ 1 &nbsp;·&nbsp; range y ≥ −4</span></div>', "the domain is", ""),]))
SCENES.append(dict(padtop=10, beats=["Back to the hook. y equals two over x minus one, plus three. Here are the four steps.", "Step one, asymptotes. x minus one can't be zero, so the vertical asymptote is x equals one. Not negative one. The plus three gives the horizontal asymptote, y equals three.", "Step two, the y intercept. Put x equals zero. Two over negative one is negative two, plus three, is one.", "Step three, the x intercept. Set y to zero. Two over x minus one equals negative three. So x minus one equals negative two thirds, and x equals one third.", "Step four, the shape. a is two, which is positive, so the branches sit top right and bottom left of where the asymptotes cross, just like one over x."],
  label="Back to the hook", right=graph("g9", 560, 520, (-4, 6), (-4, 9), [(lambda x: 2/(x - 1) + 3, "blue")], points=[(0, 1), (1/3, 0)]), right_beat=4, right_at="the shape", els=[
  (0, "up",  '<div class="mono">Back to the hook · 4 steps</div>', None, ""),
  (0, "pen", '<div class="pen huge">y = ' + frac('2', 'x − 1') + ' + 3</div>', "Back to the hook", ""),
  (1, "pen", '<div class="wl">' + num(1) + '<span class="pen">asymptotes: ' + hl('x = 1') + ', &nbsp;' + hl('y = 3') + ' &nbsp;(x ≠ 1, y ≠ 3)</span></div>', "Step one", ""),
  (2, "pen", '<div class="wl">' + num(2) + '<span class="pen">x = 0: 2/(−1) + 3 = 1 ⇒ (0, 1)</span></div>', "Step two", ""),
  (3, "pen", '<div class="wl">' + num(3) + '<span class="pen">2/(x − 1) = −3 ⇒ x − 1 = −⅔ ⇒ x = ⅓</span></div>', "Step three", ""),
  (4, "pen", '<div class="wl">' + num(4) + '<span class="pen">a = 2 &gt; 0 ⇒ top right and bottom left</span></div>', "Step four", ""),]))
SCENES.append(dict(padtop=80, beats=["Where do hyperbolas turn up in real life? Inverse proportion. If y is inversely proportional to x, then y equals k over x, for some constant k.", "Say you drive a hundred and twenty kilometres. The time is a hundred and twenty divided by your speed. So t equals one hundred and twenty over v.", "At sixty kilometres an hour, that's two hours. At eighty, it's one and a half hours.", "Double the speed and you halve the time. And the graph is one branch of a hyperbola, because speed and time can't be negative."],
  label="Inverse proportion", right=graph("g10", 560, 480, (0, 160), (0, 6), [(lambda v: 120/v, "maroon")], points=[(60, 2), (80, 1.5)], axis="v"), right_beat=3, right_at="the graph", els=[
  (0, "up",  '<div class="mono">Inverse proportion</div>', None, ""),
  (0, "pen", '<div class="pen huge">y = ' + frac('k', 'x') + '</div>', "inversely proportional", ""),
  (1, "pen", '<div class="wl">' + num(1) + '<span class="pen">t = ' + frac('120', 'v') + '</span></div>', "So t equals", ""),
  (2, "pen", '<div class="wl">' + num(2) + '<span class="pen">v = 60: t = 2 h &nbsp;·&nbsp; v = 80: t = 1.5 h</span></div>', "At sixty", ""),
  (3, "up",  '<div class="res">' + TICK + '<span class="sm">double the speed → ' + hl('half the time') + '</span></div>', "Double the speed", ""),]))
SCENES.append(dict(padtop=110, beats=["Now, the mistakes that cost marks.", "Mistake one. Reading y equals two over x minus one, plus three, and putting the vertical asymptote at x equals negative one.", "The asymptote is where the denominator is zero. x minus one equals zero when x equals one. So it's x equals one.", "Mistake two. Drawing one over x squared like one over x, with a branch below the x axis on the left.", "x squared is positive for every x except zero, so one over x squared is always positive. Both branches sit above the x axis."],
  label="Mistakes that cost marks", layout="mistakes", els=[
  (0, "up",  '<div class="mid mr">Mistakes that cost marks</div>', None, ""),
  (1, "up",  '<div class="mono gap">Mistake 1 · asymptote sign</div>', None, ""),
  (1, "pen", '<div class="mrow"><div class="wrong">' + CROSS + '<span class="pen">' + strike('y = 2/(x − 1) + 3: x = −1') + '</span></div></div>', "putting the vertical asymptote", ""),
  (2, "pen", '<div class="mrow"><div class="right">' + TICK + '<span class="pen">x − 1 = 0 ⇒ x = 1</span></div></div>', "the denominator is zero", ""),
  (3, "up",  '<div class="mono gap">Mistake 2 · the truncus</div>', None, ""),
  (3, "pen", '<div class="mrow"><div class="wrong">' + CROSS + '<span class="pen">' + strike('1/x² negative for x &lt; 0') + '</span></div></div>', "with a branch below", ""),
  (4, "pen", '<div class="mrow"><div class="right">' + TICK + '<span class="pen">x² &gt; 0 ⇒ 1/x² &gt; 0 always</span></div></div>', "always positive", ""),]))
SCENES.append(dict(padtop=0, beats=["Here's an exam style question to finish. The graph of y equals a over x plus b, plus c, has asymptotes x equals negative two and y equals one, and it passes through zero, three. Find a, b and c, and the x intercept.", "Pause the video and have a go first.", "Welcome back. The vertical asymptote is where x plus b is zero. That's x equals negative b. So negative b equals negative two, and b equals two.", "The horizontal asymptote is y equals c, so c equals one.", "Now use the point zero, three. Three equals a over zero plus two, plus one. So a over two equals two, and a equals four.", "So the graph is y equals four over x plus two, plus one. For the x intercept, set y to zero. Four over x plus two equals negative one, so x plus two equals negative four, and x equals negative six."],
  label="Exam-style question", right=graph("g11", 520, 450, (-8, 4), (-4, 7), [(lambda x: 4/(x + 2) + 1, "blue")], points=[(0, 3), (-6, 0)]), right_beat=5, right_at="For the x intercept", pause=1, els=[
  (0, "up",  '<div class="qbox"><span class="tag small">Exam-style</span><span class="qtext">y = a/(x + b) + c has asymptotes x = −2 and y = 1, and passes through (0, 3). Find a, b, c and the x-intercept.</span></div>', None, ""),
  (2, "pen", '<div class="wl s">' + num(1) + '<span class="pen">x + b = 0 at x = −2 ⇒ ' + hl('b = 2') + '</span></div>', "The vertical asymptote", ""),
  (3, "pen", '<div class="wl s">' + num(2) + '<span class="pen">horizontal asymptote y = c ⇒ ' + hl('c = 1') + '</span></div>', "The horizontal asymptote", ""),
  (4, "pen", '<div class="wl s">' + num(3) + '<span class="pen">3 = ' + frac('a', '0 + 2') + ' + 1 ⇒ ' + frac('a', '2') + ' = 2 ⇒ ' + hl('a = 4') + '</span></div>', "use the point", ""),
  (5, "pen", '<div class="wl s">' + num(4) + '<span class="pen">' + frac('4', 'x + 2') + ' = −1 ⇒ x + 2 = −4 ⇒ ' + hl('x = −6') + '</span></div>', "set y to zero", ""),]))
SCENES.append(dict(padtop=170, beats=["So, in one line. For y equals a over x minus h, plus k, the asymptotes are x equals h and y equals k. Then find the intercepts and check the sign of a. One over x squared stays above its asymptote, and a square root graph starts at an endpoint.", "Next in the playlist is transformations of graphs, where you'll see every one of these shifts and stretches in one system.", "And if you want more practice questions like these, the Show Your Working study guide for your course is linked below. See you in the next one."],
  label="Summary", layout="center", els=[
  (0, "up",  '<div class="big">y = ' + frac('a', 'x − h') + ' + k</div>', None, ""),
  (0, "up",  '<div class="srow"><span class="eq">Asymptotes</span><span class="sm">x = h and y = k</span></div>', "the asymptotes are", ""),
  (0, "up",  '<div class="srow"><span class="eq pn">Then</span><span class="sm">intercepts · sign of a</span></div>', "find the intercepts", ""),
  (0, "up",  '<div class="srow"><span class="eq mr">1/x², √x</span><span class="sm">stays above · starts at an endpoint</span></div>', "One over x squared", ""),
  (1, "stamp", '<div class="tag gap">Next up: Transformations of graphs →</div>', None, ""),]))

# --- packaging -------------------------------------------------------------
YT = dict(
    title="Hyperbolas: Find the Asymptotes and Sketch in 4 Steps",
    hook="How to sketch a hyperbola y = a/(x − h) + k: read the asymptotes, find the intercepts and get the shape right. Also power functions, the truncus y = 1/x², square root graphs and inverse proportion.",
    chapters=["The hyperbola sketch", "Power functions", "Hyperbolas and asymptotes", "Example 1: a truncus",
              "Example 2: a square root graph", "Back to the hook: 4 steps", "Inverse proportion",
              "Common mistakes that cost marks", "Exam-style hyperbola question", "Summary"],
    covered=["Power functions y = xⁿ: even and odd powers, and y = √x",
             "The hyperbola y = 1/x and the truncus y = 1/x², with their asymptotes",
             "Reading asymptotes from y = a/(x − h) + k",
             "Sketching with intercepts, and finding domain and range",
             "Inverse proportion y = k/x",
             "Finding a, b and c from asymptotes and a point"],
    assumes="solving linear equations",
    problems=[(3, "Sketch y = 1/(x + 2)² − 1."),
              (4, "Find the domain, range and x-intercept of y = 2√(x − 1) − 4."),
              (5, "Sketch y = 2/(x − 1) + 3."),
              (6, "A 120 km trip: find the time at 60 km/h and at 80 km/h."),
              (8, "y = a/(x + b) + c has asymptotes x = −2 and y = 1 and passes through (0, 3). Find a, b, c and the x-intercept.")],
    tags=["hyperbola", "sketching hyperbolas", "asymptotes", "power functions", "truncus", "1/x graph",
          "inverse proportion", "square root graph", "rectangular hyperbola"],
    hashtags=["maths", "hyperbola", "functions"],
)
THUMB = dict(title_a="SKETCHING", title_b="HYPERBOLAS", pen="y = 2/(x − 1) + 3",
             head="<span class=\"strike\">x = −1<b></b></span><br><span class=\"hlwrap\">x = 1<b></b></span>",
             stamp_big="1/x", stamp_small="4 steps")
SHORTS = [dict(title="Hyperbola asymptotes in 4 steps", scenes=[0, 5], caption_hook="Asymptote at x = −1? Wrong. Here's why.")]
