"""Graphing parabolas (FUN05)."""
from lib import graph, TICK, CROSS, hl, strike, frac, num

ID = "FUN05"
TITLE = "Graphing parabolas"
FOOTER = "Functions & algebra"

HOOKG = lambda gid: graph(gid, 620, 560, (-2.5, 4.5), (-9, 7), [(lambda x: 2*(x + 1)*(x - 3), "ink")], points=[(-1, 0), (3, 0), (0, -6)], labels=[(-1, "−1"), (3, "3")])

SCENES = []
SCENES.append(dict(padtop=120, beats=["Here's a parabola. It crosses the x axis at negative one and three, and the y axis at negative six.", "What's its equation? It's tempting to write x plus one, times x minus three, and stop. That's wrong. It's missing one number.", "Every parabola has three forms, and each one hands you something for free. By the end of this video you'll read the equation straight off the graph."],
  label="The hook", right=HOOKG("g0"), right_beat=0, right_at="Here's a parabola", els=[
  (0, "up",  '<div class="mono">Graphing parabolas</div>', None, ""),
  (0, "up",  '<div class="sm">x intercepts −1 and 3 · y intercept −6</div>', "crosses the x axis", ""),
  (1, "up",  '<div class="mid gap">Find the equation.</div>', "What's its equation", ""),
  (1, "stamp", '<div class="tag">Not just (x + 1)(x − 3).</div>', "That's wrong", ""),
  (2, "up",  '<div class="big gap">' + hl('3 forms') + '</div>', "three forms", ""),
  (2, "up",  '<div class="mono">Read it straight off the graph</div>', "straight off the graph", ""),]))
SCENES.append(dict(padtop=40, beats=["Every parabola can be written three ways. The number a in front is the same in all three. If a is positive the parabola opens up, and if a is negative it opens down.", "Turning point form: y equals a, times x minus h, all squared, plus k. The turning point is h, k. Watch the sign: x minus h means h.", "Factored form: y equals a, times x minus p, times x minus q. The x intercepts are p and q, and the axis of symmetry is halfway between them.", "General form: y equals a x squared, plus b x, plus c. The y intercept is c, and the axis of symmetry is x equals negative b over two a."],
  label="Three forms", layout="cards", els=[
  (0, "up",  '<div class="mid">Three forms · same a in all three</div>', None, ""),
  (0, "up",  '<div class="sm">a &gt; 0 opens up · a &lt; 0 opens down</div>', "If a is positive", ""),
  (1, "card", '<div class="card"><div class="eq">a(x − h)² + k</div>' + graph("g1", 470, 300, (-3, 5), (-5, 6), [(lambda x: (x - 1)**2 - 4, "ink")], points=[(1, -4)]) + '<div class="pen sm2">turning point (h, k)</div></div>', None, ""),
  (2, "card", '<div class="card"><div class="eq pn">a(x − p)(x − q)</div>' + graph("g2", 470, 300, (-3, 5), (-5, 6), [(lambda x: (x + 1)*(x - 3), "blue")], points=[(-1, 0), (3, 0)]) + '<div class="pen sm2">x intercepts p and q</div></div>', None, ""),
  (3, "card", '<div class="card"><div class="eq mr">ax² + bx + c</div>' + graph("g3", 470, 300, (-3, 5), (-5, 6), [(lambda x: x*x - 2*x - 3, "maroon")], points=[(0, -3)]) + '<div class="pen sm2">y intercept c · axis x = −b ÷ (2a)</div></div>', None, ""),
]))
SCENES.append(dict(padtop=100, beats=["Example one. Sketch y equals x minus two, all squared, minus nine.", "It's in turning point form, so read the turning point straight off. h is two and k is negative nine, so the turning point is two, negative nine. a is one, which is positive, so it opens up.", "For the y intercept, put x equals zero. Zero minus two, squared, is four, and four minus nine is negative five.", "For the x intercepts, put y equals zero. x minus two, all squared, equals nine, so x minus two is plus or minus three. That gives x equals five, or x equals negative one.", "Plot those four points, draw a smooth curve through them, and label the key points."],
  label="Example 1", right=graph("g4", 620, 560, (-2.5, 6.5), (-10, 8), [(lambda x: (x - 2)**2 - 9, "ink")], points=[(2, -9), (0, -5), (5, 0), (-1, 0)], labels=[(-1, "−1"), (5, "5")]), right_beat=4, right_at="Plot those", els=[
  (0, "up",  '<div class="mono">Example 1 · turning point form</div>', None, ""),
  (0, "pen", '<div class="pen huge">y = (x − 2)² − 9</div>', "Sketch y equals", ""),
  (1, "pen", '<div class="wl">' + num(1) + '<span class="pen">Turning point (2, −9) · opens up</span></div>', "so the turning point is", ""),
  (2, "pen", '<div class="wl">' + num(2) + '<span class="pen">x = 0: y = (−2)² − 9 = −5</span></div>', "For the y intercept", ""),
  (3, "pen", '<div class="wl">' + num(3) + '<span class="pen">y = 0: (x − 2)² = 9 ⇒ x − 2 = ±3</span></div>', "For the x intercepts", ""),
  (3, "pen", '<div class="wl">' + num(4) + '<span class="pen">' + hl('x = 5 &nbsp;or&nbsp; x = −1') + '</span></div>', "That gives", ""),]))
SCENES.append(dict(padtop=40, beats=["Example two. Sketch y equals negative, x minus one, times x minus five.", "It's in factored form, so the x intercepts are one and five. Careful with the signs: x minus one gives one, not negative one.", "a is negative one, so this one opens down.", "The axis of symmetry is halfway between the intercepts. One plus five, over two, is three. So the axis is x equals three.", "Substitute x equals three to get the turning point. Negative, times two, times negative two, is four. So the turning point is three, four.", "And the y intercept: put x equals zero. Negative, times negative one, times negative five, is negative five."],
  label="Example 2", right=graph("g5", 620, 560, (-0.8, 6.5), (-6, 5.5), [(lambda x: -(x - 1)*(x - 5), "maroon")], points=[(1, 0), (5, 0), (3, 4), (0, -5)], labels=[(1, "1"), (5, "5")]), right_beat=5, right_at="And the y intercept", els=[
  (0, "up",  '<div class="mono">Example 2 · factored form</div>', None, ""),
  (0, "pen", '<div class="pen huge">y = −(x − 1)(x − 5)</div>', "Sketch y equals", ""),
  (1, "pen", '<div class="wl">' + num(1) + '<span class="pen">x intercepts: x = 1, x = 5</span></div>', "so the x intercepts", ""),
  (2, "pen", '<div class="wl">' + num(2) + '<span class="pen">a = −1 ⇒ opens down</span></div>', None, ""),
  (3, "pen", '<div class="wl">' + num(3) + '<span class="pen">Axis: x = (1 + 5) ÷ 2 = 3</span></div>', "One plus five", ""),
  (4, "pen", '<div class="wl">' + num(4) + '<span class="pen">y = −(2)(−2) = 4 ⇒ ' + hl('TP (3, 4)') + '</span></div>', "Negative, times two", ""),
  (5, "pen", '<div class="wl">' + num(5) + '<span class="pen">y intercept: −(−1)(−5) = −5</span></div>', "put x equals zero", ""),]))
SCENES.append(dict(padtop=80, beats=["Example three. Sketch y equals two x squared, minus eight x, plus six.", "General form gives you the y intercept for free. It's c, which is six.", "The axis of symmetry is x equals negative b over two a. That's negative negative eight, over four, which is two.", "Substitute x equals two for the turning point. Two times four, minus sixteen, plus six, is negative two. So the turning point is two, negative two.", "For the x intercepts, take out the two and factorise. Two, times x minus one, times x minus three. So the x intercepts are one and three."],
  label="Example 3", right=graph("g6", 620, 560, (-0.8, 4.8), (-3, 8), [(lambda x: 2*x*x - 8*x + 6, "blue")], points=[(0, 6), (2, -2), (1, 0), (3, 0)], labels=[(1, "1"), (3, "3")]), right_beat=4, right_at="So the x intercepts", els=[
  (0, "up",  '<div class="mono">Example 3 · general form</div>', None, ""),
  (0, "pen", '<div class="pen huge">y = 2x² − 8x + 6</div>', "Sketch y equals", ""),
  (1, "pen", '<div class="wl">' + num(1) + '<span class="pen">y intercept: c = 6</span></div>', "It's c", ""),
  (2, "pen", '<div class="wl">' + num(2) + '<span class="pen">Axis: x = ' + frac('−(−8)', '2(2)') + ' = 2</span></div>', "That's negative negative eight", ""),
  (3, "pen", '<div class="wl">' + num(3) + '<span class="pen">y = 2(2)² − 8(2) + 6 = −2 ⇒ ' + hl('TP (2, −2)') + '</span></div>', "Two times four", ""),
  (4, "pen", '<div class="wl">' + num(4) + '<span class="pen">y = 2(x − 1)(x − 3) ⇒ x = 1, x = 3</span></div>', "take out the two", ""),]))
SCENES.append(dict(padtop=90, beats=["Now back to the parabola from the start. x intercepts at negative one and three, and a y intercept at negative six.", "Intercepts mean factored form. x equals negative one gives a factor of x plus one, and x equals three gives x minus three. And don't forget the a.", "So y equals a, times x plus one, times x minus three.", "To find a, use the y intercept. Put x equals zero and y equals negative six. Negative six equals a, times one, times negative three. So negative six equals negative three a, and a equals two.", "The equation is y equals two, times x plus one, times x minus three. Expanded, that's two x squared, minus four x, minus six."],
  label="Back to the hook", right=HOOKG("g7"), right_beat=0, right_at="Now back to the parabola", els=[
  (0, "up",  '<div class="mono">Back to the hook</div>', None, ""),
  (1, "pen", '<div class="wl">' + num(1) + '<span class="pen">x = −1, x = 3 ⇒ (x + 1), (x − 3)</span></div>', "Intercepts mean", ""),
  (2, "pen", '<div class="wl">' + num(2) + '<span class="pen">y = ' + hl('a') + '(x + 1)(x − 3)</span></div>', "So y equals a", ""),
  (3, "pen", '<div class="wl">' + num(3) + '<span class="pen">(0, −6): −6 = a(1)(−3) ⇒ a = 2</span></div>', "Negative six equals a", ""),
  (4, "stamp", '<div class="answer">' + hl('y = 2(x + 1)(x − 3)') + '</div>', "The equation is", ""),
  (4, "up",  '<div class="res">' + TICK + '<span class="sm">= 2x² − 4x − 6</span></div>', "Expanded", ""),]))
SCENES.append(dict(padtop=120, beats=["Now, the mistakes that cost marks.", "Mistake one. Reading the turning point of y equals x plus three, all squared, minus one, as three, negative one.", "The form is x minus h. x plus three is x minus negative three, so h is negative three. The turning point is negative three, negative one.", "Mistake two. Writing the equation from the intercepts and forgetting a. Here, y equals x plus one, times x minus three.", "Check it against the y intercept. At x equals zero, that gives negative three, not negative six. You need the a. y equals two, times x plus one, times x minus three."],
  label="Mistakes that cost marks", layout="mistakes", els=[
  (0, "up",  '<div class="mid mr">Mistakes that cost marks</div>', None, ""),
  (1, "up",  '<div class="mono gap">Mistake 1 · the sign of h</div>', None, ""),
  (1, "pen", '<div class="mrow"><div class="wrong">' + CROSS + '<span class="pen">' + strike('y = (x + 3)² − 1 → TP (3, −1)') + '</span></div></div>', "Reading the turning point", ""),
  (2, "pen", '<div class="mrow"><div class="right">' + TICK + '<span class="pen">x + 3 = x − (−3) → TP (−3, −1)</span></div></div>', "The form is", ""),
  (3, "up",  '<div class="mono gap">Mistake 2 · forgetting a</div>', None, ""),
  (3, "pen", '<div class="mrow"><div class="wrong">' + CROSS + '<span class="pen">' + strike('y = (x + 1)(x − 3)') + '</span></div></div>', "forgetting a", ""),
  (4, "pen", '<div class="mrow"><div class="right">' + TICK + '<span class="pen">y = 2(x + 1)(x − 3)</span></div></div>', "You need the a", ""),]))
SCENES.append(dict(padtop=0, beats=["Here's an exam style question to finish. A parabola has turning point two, five, and passes through the point zero, one. Find its equation, and its exact x intercepts.", "Pause the video and have a go first.", "Welcome back. We're given the turning point, so use turning point form. y equals a, times x minus two, all squared, plus five.", "Substitute the point zero, one. One equals a, times zero minus two, all squared, plus five. That's one equals four a, plus five.", "So four a equals negative four, and a equals negative one. The equation is y equals negative, x minus two, all squared, plus five.", "For the x intercepts, set y to zero. x minus two, all squared, equals five.", "So x minus two is plus or minus root five, and x equals two plus or minus root five.", "Quick check. a is negative, so it opens down from a turning point above the x axis. It has to cross the x axis twice, and it does."],
  label="Exam-style question", right=graph("g8", 520, 450, (-1, 5), (-4, 6), [(lambda x: -(x - 2)**2 + 5, "blue")], points=[(2, 5), (0, 1), (2 - 5**0.5, 0), (2 + 5**0.5, 0)]), right_beat=7, right_at="Quick check", pause=1, els=[
  (0, "up",  '<div class="qbox"><span class="tag small">Exam-style</span><span class="qtext">A parabola has turning point (2, 5) and passes through (0, 1). Find its equation and its exact x intercepts.</span></div>', None, ""),
  (2, "pen", '<div class="wl s">' + num(1) + '<span class="pen">y = a(x − 2)² + 5</span></div>', "y equals a", ""),
  (3, "pen", '<div class="wl s">' + num(2) + '<span class="pen">1 = a(0 − 2)² + 5 = 4a + 5</span></div>', "Substitute", ""),
  (4, "pen", '<div class="wl s">' + num(3) + '<span class="pen">4a = −4 ⇒ a = −1 ⇒</span><span class="pen ans">' + hl('y = −(x − 2)² + 5') + '</span></div>', "So four a", ""),
  (5, "pen", '<div class="wl s">' + num(4) + '<span class="pen">(x − 2)² = 5</span></div>', "set y to zero", ""),
  (6, "pen", '<div class="wl s">' + num(5) + '<span class="pen">x − 2 = ±√5 ⇒</span><span class="pen ans">' + hl('x = 2 ± √5') + '</span></div>', "So x minus two", ""),
  (7, "up",  '<div class="res s">' + TICK + '<span class="sm">Opens down from (2, 5) ⇒ two x intercepts</span></div>', "Quick check", ""),]))
SCENES.append(dict(padtop=150, beats=["So, parabolas in one line each. Turning point form gives the turning point. Factored form gives the x intercepts. General form gives the y intercept, and the axis is x equals negative b over two a.", "Next up is the binomial theorem, where you'll expand brackets like these to any power, fast.", "And if you want more practice questions like these, the Show Your Working study guide for your course is linked below. See you in the next one."],
  label="Summary", layout="center", els=[
  (0, "up",  '<div class="big">' + hl('Three forms') + '</div>', None, ""),
  (0, "up",  '<div class="srow"><span class="eq" style="width:420px;white-space:nowrap">a(x − h)² + k</span><span class="sm">turning point (h, k)</span></div>', "Turning point form", ""),
  (0, "up",  '<div class="srow"><span class="eq pn" style="width:420px;white-space:nowrap">a(x − p)(x − q)</span><span class="sm">x intercepts p and q</span></div>', "Factored form", ""),
  (0, "up",  '<div class="srow"><span class="eq mr" style="width:420px;white-space:nowrap">ax² + bx + c</span><span class="sm">y intercept c · axis x = −b ÷ (2a)</span></div>', "General form", ""),
  (1, "stamp", '<div class="tag gap">Next up: The binomial theorem →</div>', None, ""),]))

# --- packaging -------------------------------------------------------------
YT = dict(
    title="Graphing Parabolas: 3 Forms, Then Find the Equation",
    hook="How to graph a parabola from turning point form, factored form and general form: intercepts, axis of symmetry and turning point. Then how to find the equation of a parabola from its graph.",
    chapters=["The exam question", "Three forms of a parabola", "Example 1: turning point form",
              "Example 2: factored form", "Example 3: general form", "Back to the hook: equation from a graph",
              "Common mistakes that cost marks", "Exam-style question", "Summary"],
    covered=["Turning point form, factored form and general form, and what each one tells you",
             "Finding intercepts, the axis of symmetry and the turning point",
             "Sketching a parabola from each form",
             "Finding the equation of a parabola from its graph",
             "The sign and missing-a mistakes that lose marks"],
    assumes="factorising quadratics and solving quadratic equations",
    problems=[(2, "Sketch y = (x − 2)² − 9."), (3, "Sketch y = −(x − 1)(x − 5)."), (4, "Sketch y = 2x² − 8x + 6."),
              (5, "Find the equation of the parabola with x intercepts −1 and 3 and y intercept −6."),
              (7, "A parabola has turning point (2, 5) and passes through (0, 1). Find its equation and exact x intercepts.")],
    tags=["graphing parabolas", "sketching parabolas", "turning point form", "parabola equation from graph", "axis of symmetry",
          "x intercepts", "quadratic graphs", "how to graph a parabola", "factored form"],
    hashtags=["maths", "parabolas", "quadratics"],
)
THUMB = dict(title_a="GRAPHING", title_b="PARABOLAS", pen="y = a(x + 1)(x − 3)",
             head="DON'T<br>FORGET <span class=\"hlwrap\">a.<b></b></span>",
             stamp_big="a", stamp_small="3 forms")
SHORTS = [dict(title="Find this parabola's equation", scenes=[0, 5], caption_hook="Don't forget the a.")]
