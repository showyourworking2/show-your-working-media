"""Solving cubic and quartic equations (FUN10)."""
from lib import graph, TICK, CROSS, hl, strike, frac, num

ID = "FUN10"
TITLE = "Solving cubic and quartic equations"
FOOTER = "Functions & algebra"

SCENES = []
SCENES.append(dict(padtop=150, beats=["Here's an equation that stops a lot of students. Solve x cubed, minus four x squared, plus x, plus six equals zero.", "There's no cubic formula you're expected to know. The quadratic formula won't help.", "The trick is to find just one factor. Then the rest is just a quadratic."],
  label="The hook", layout="center", els=[
  (0, "up",  '<div class="mono">Polynomials · solving</div>', None, ""),
  (0, "up",  '<div class="mid">Solve</div>', "stops a lot", ""),
  (0, "pen", '<div class="pen huge">x³ − 4x² + x + 6 = 0</div>', "Solve x cubed", ""),
  (1, "stamp", '<div class="tag">No formula for this.</div>', "no cubic formula", ""),
  (2, "up",  '<div class="mid gap">' + hl('Find one factor.') + '</div>', "find just one factor", ""),]))
SCENES.append(dict(padtop=140, beats=["It all rests on one rule, the null factor law. If two things multiply to give zero, at least one of them must be zero.", "It works for any number of factors. So if x minus four, times x plus one, times two x minus three, equals zero, then one of those brackets is zero.", "Set each one to zero. x equals four, x equals negative one, or x equals three over two.", "So the whole job is getting the polynomial into factors. A cubic has at most three real solutions, and a quartic at most four. They're exactly where the graph meets the x axis."],
  label="The null factor law", layout="center", els=[
  (0, "up",  '<div class="mono">The null factor law</div>', None, ""),
  (0, "pen", '<div class="pen huge">A × B = 0 ⇒ A = 0 or B = 0</div>', "If two things", ""),
  (1, "pen", '<div class="pen">(x − 4)(x + 1)(2x − 3) = 0</div>', "It works for any", ""),
  (2, "up",  '<div class="big">x = 4, &nbsp;x = −1, &nbsp;x = ' + frac('3', '2') + '</div>', "Set each one", ""),
  (3, "up",  '<div class="sm gap">Cubic: at most 3 real solutions · quartic: at most 4</div>', "at most three", ""),]))
SCENES.append(dict(padtop=130, beats=["Example one. x cubed, minus five x squared, plus six x, equals zero.", "Every term has an x in it, so take x out as a common factor. x, times x squared minus five x plus six, equals zero.", "The quadratic factorises. We need two numbers that multiply to six and add to negative five: negative two and negative three.", "So x, times x minus two, times x minus three, equals zero.", "Null factor law: x equals zero, two or three. Don't forget the zero. It's a real solution."],
  label="Example 1: common factor", els=[
  (0, "up",  '<div class="mono">Example 1 · common factor</div>', None, ""),
  (0, "pen", '<div class="pen huge">x³ − 5x² + 6x = 0</div>', "x cubed", ""),
  (1, "pen", '<div class="wl">' + num(1) + '<span class="pen">x(x² − 5x + 6) = 0</span></div>', "take x out", ""),
  (2, "pen", '<div class="wl">' + num(2) + '<span class="pen">(−2)(−3) = 6, &nbsp;(−2) + (−3) = −5</span></div>', "two numbers", ""),
  (3, "pen", '<div class="wl">' + num(3) + '<span class="pen">x(x − 2)(x − 3) = 0</span></div>', None, ""),
  (4, "stamp", '<div class="answer">' + hl('x = 0, 2, 3') + '</div>', "Null factor law", ""),]))
SCENES.append(dict(padtop=110, beats=["Example two. x cubed, plus two x squared, minus nine x, minus eighteen, equals zero.", "No common factor this time. But look at it in pairs. The first two terms share x squared. The last two share negative nine.", "So it's x squared, times x plus two, minus nine, times x plus two.", "Now x plus two is a common factor. Take it out: x plus two, times x squared minus nine.", "And x squared minus nine is a difference of two squares: x minus three, times x plus three.", "So x equals negative three, negative two or three."],
  label="Example 2: grouping", els=[
  (0, "up",  '<div class="mono">Example 2 · grouping</div>', None, ""),
  (0, "pen", '<div class="pen huge">x³ + 2x² − 9x − 18 = 0</div>', "x cubed", ""),
  (2, "pen", '<div class="wl">' + num(1) + '<span class="pen">x²(x + 2) − 9(x + 2) = 0</span></div>', None, ""),
  (3, "pen", '<div class="wl">' + num(2) + '<span class="pen">(x + 2)(x² − 9) = 0</span></div>', "Take it out", ""),
  (4, "pen", '<div class="wl">' + num(3) + '<span class="pen">(x + 2)(x − 3)(x + 3) = 0</span></div>', "difference of two squares", ""),
  (5, "stamp", '<div class="answer">' + hl('x = −3, −2, 3') + '</div>', None, ""),]))
SCENES.append(dict(padtop=100, beats=["Example three is a quartic. x to the four, minus five x squared, plus four, equals zero.", "Notice there are only even powers. x to the four is x squared, all squared. So treat it as a quadratic in x squared.", "Let u equal x squared. Then it's u squared, minus five u, plus four, equals zero.", "That factorises to u minus one, times u minus four, equals zero. So u equals one or u equals four.", "But u was x squared. So x squared equals one, or x squared equals four.", "Take square roots and keep both signs. x equals plus or minus one, or plus or minus two. Four solutions, the most a quartic can have."],
  label="Example 3: a quartic", right=graph("g1", 600, 520, (-2.6, 2.6), (-3, 8), [(lambda x: x**4 - 5*x*x + 4, "blue")], points=[(-2, 0), (-1, 0), (1, 0), (2, 0)]), right_beat=5, right_at="Four solutions", els=[
  (0, "up",  '<div class="mono">Example 3 · a quartic</div>', None, ""),
  (0, "pen", '<div class="pen huge">x⁴ − 5x² + 4 = 0</div>', "x to the four", ""),
  (2, "pen", '<div class="wl">' + num(1) + '<span class="pen">let u = x²: &nbsp;u² − 5u + 4 = 0</span></div>', "Let u equal", ""),
  (3, "pen", '<div class="wl">' + num(2) + '<span class="pen">(u − 1)(u − 4) = 0 ⇒ u = 1 or 4</span></div>', "That factorises", ""),
  (4, "pen", '<div class="wl">' + num(3) + '<span class="pen">x² = 1 or x² = 4</span></div>', "But u was", ""),
  (5, "stamp", '<div class="answer">' + hl('x = ±1, ±2') + '</div>', "Take square roots", ""),]))
SCENES.append(dict(padtop=60, beats=["Now back to the one from the start. x cubed, minus four x squared, plus x, plus six, equals zero.", "So hunt for one factor. If putting a number in gives zero, then x minus that number is a factor. That's the factor theorem.", "A whole number solution must divide the constant term, six. So try one, then negative one.", "Try one: one, minus four, plus one, plus six. That's four.", "Try negative one: negative one, minus four, minus one, plus six. That's zero. So x plus one is a factor.", "The other factor is a quadratic. It must start with x squared to make x cubed, and end with six to make six. So call it x squared, plus b x, plus six.", "The x squared terms add to b plus one, which must equal negative four. So b is negative five.", "So the quadratic is x squared, minus five x, plus six, which factorises to x minus two, times x minus three. x equals negative one, two or three."],
  label="Back to the hook", els=[
  (0, "up",  '<div class="mono">Back to the hook · test factors of 6</div>', None, ""),
  (0, "pen", '<div class="pen huge">x³ − 4x² + x + 6 = 0</div>', "Now back", ""),
  (3, "pen", '<div class="wl s">' + num(1) + '<span class="pen">x = 1: &nbsp;1 − 4 + 1 + 6 = 4</span></div>', "Try one:", ""),
  (4, "pen", '<div class="wl s">' + num(2) + '<span class="pen">x = −1: &nbsp;−1 − 4 − 1 + 6 = 0 ⇒ ' + hl('(x + 1)') + ' is a factor</span></div>', "That's zero", ""),
  (6, "pen", '<div class="wl s">' + num(3) + '<span class="pen">(x + 1)(x² + bx + 6): &nbsp;b + 1 = −4 ⇒ b = −5</span></div>', "which must equal", ""),
  (7, "pen", '<div class="wl s">' + num(4) + '<span class="pen">(x + 1)(x² − 5x + 6) = (x + 1)(x − 2)(x − 3) = 0</span></div>', None, ""),
  (7, "stamp", '<div class="answer">' + hl('x = −1, 2, 3') + '</div>', "x equals negative one", ""),]))
SCENES.append(dict(padtop=80, beats=["The solutions give you the graph too. y equals x cubed, minus four x squared, plus x, plus six, is a positive cubic, so it starts low and finishes high.", "It cuts the x axis at negative one, two and three, and the y intercept is the constant term, six.", "So it comes up through negative one, up through six, over a hump, down through two, and back up through three.", "But sometimes no whole number gives zero. Take x cubed, minus three x, plus one, equals zero. The only whole numbers that divide one are one and negative one. One gives negative one. Negative one gives three. Neither is zero.", "Then the solutions aren't whole numbers, and that's when you use technology. Graph it, or use the solver on your calculator. To two decimal places, x is about negative one point eight eight, zero point three five, or one point five three."],
  label="Sketching and technology", right=graph("g2", 600, 520, (-2, 4), (-6, 10), [(lambda x: (x + 1)*(x - 2)*(x - 3), "ink")], points=[(-1, 0), (2, 0), (3, 0), (0, 6)]), right_beat=2, right_at="So it comes up", els=[
  (0, "up",  '<div class="mono">Sketch it from the solutions</div>', None, ""),
  (0, "pen", '<div class="wl">' + num(1) + '<span class="pen">positive cubic: starts low, ends high</span></div>', "positive cubic", ""),
  (1, "pen", '<div class="wl">' + num(2) + '<span class="pen">x intercepts −1, 2, 3 · y intercept 6</span></div>', None, ""),
  (3, "up",  '<div class="mono gap">When it won\'t factor</div>', None, ""),
  (3, "pen", '<div class="wl">' + num(3) + '<span class="pen">x³ − 3x + 1 = 0: &nbsp;x = 1 gives −1, x = −1 gives 3</span></div>', "Take x cubed", ""),
  (4, "up",  '<div class="res">' + TICK + '<span class="sm">Technology: x ≈ −1.88, 0.35, 1.53</span></div>', "use technology", ""),]))
SCENES.append(dict(padtop=120, beats=["Now, the mistakes that cost marks.", "Mistake one. Dividing both sides by x. x cubed, minus five x squared, plus six x, equals zero turns into a quadratic, and you get x equals two or three.", "But dividing by x throws away the solution x equals zero. Take the x out as a factor instead. Then x equals zero, two or three.", "Mistake two. In a quartic like example three, writing x squared equals four, so x equals two.", "Square roots come in pairs. x squared equals four gives x equals plus or minus two. Miss the negatives and you lose half the solutions."],
  label="Mistakes that cost marks", layout="mistakes", els=[
  (0, "up",  '<div class="mid mr">Mistakes that cost marks</div>', None, ""),
  (1, "up",  '<div class="mono gap">Mistake 1 · dividing by x</div>', None, ""),
  (1, "pen", '<div class="mrow"><div class="wrong">' + CROSS + '<span class="pen">' + strike('÷ x: &nbsp;x² − 5x + 6 = 0 ⇒ x = 2, 3') + '</span></div></div>', "turns into a quadratic", ""),
  (2, "pen", '<div class="mrow"><div class="right">' + TICK + '<span class="pen">x(x² − 5x + 6) = 0 ⇒ x = 0, 2, 3</span></div></div>', "Take the x out", ""),
  (3, "up",  '<div class="mono gap">Mistake 2 · square roots</div>', None, ""),
  (3, "pen", '<div class="mrow"><div class="wrong">' + CROSS + '<span class="pen">' + strike('x² = 4 ⇒ x = 2') + '</span></div></div>', "writing x squared", ""),
  (4, "pen", '<div class="mrow"><div class="right">' + TICK + '<span class="pen">x² = 4 ⇒ x = ±2</span></div></div>', "gives x equals plus or minus two", ""),]))
SCENES.append(dict(padtop=0, beats=["Here's an exam style question to finish. Solve two x cubed, minus three x squared, minus three x, plus two, equals zero.", "Pause the video and have a go first.", "Welcome back. The constant term is two, so test one, negative one, two and negative two.", "One gives two, minus three, minus three, plus two, which is negative two. Negative one gives negative two, minus three, plus three, plus two, which is zero. So x plus one is a factor.", "This time the quadratic must start with two x squared and end with two. So write x plus one, times two x squared, plus b x, plus two.", "The x squared terms add to b plus two, which must equal negative three. So b is negative five.", "Now factorise two x squared, minus five x, plus two. It's two x minus one, times x minus two.", "So x equals negative one, one half, or two. One half isn't a whole number, so testing alone would never find it. The quadratic did.", "Quick check with x equals two. Sixteen, minus twelve, minus six, plus two. That's zero. It works."],
  label="Exam-style question", right=graph("g3", 520, 450, (-1.6, 2.6), (-4, 4), [(lambda x: 2*x**3 - 3*x*x - 3*x + 2, "blue")], points=[(-1, 0), (0.5, 0), (2, 0)]), right_beat=8, right_at="Quick check", pause=1, els=[
  (0, "up",  '<div class="qbox"><span class="tag small">Exam-style</span><span class="qtext">Solve 2x³ − 3x² − 3x + 2 = 0.</span></div>', None, ""),
  (2, "up",  '<div class="mono">test factors of 2: ±1, ±2</div>', "test one", ""),
  (3, "pen", '<div class="wl s">' + num(1) + '<span class="pen">x = 1 gives −2 · x = −1 gives 0 ⇒ (x + 1) is a factor</span></div>', "One gives", ""),
  (5, "pen", '<div class="wl s">' + num(2) + '<span class="pen">(x + 1)(2x² + bx + 2): &nbsp;b + 2 = −3 ⇒ b = −5</span></div>', None, ""),
  (6, "pen", '<div class="wl s">' + num(3) + '<span class="pen">(x + 1)(2x − 1)(x − 2) = 0</span></div>', None, ""),
  (7, "pen", '<div class="wl s">' + num(4) + '<span class="pen ans">' + hl('x = −1, ' + frac('1', '2') + ', 2') + '</span></div>', None, ""),
  (8, "up",  '<div class="res s">' + TICK + '<span class="sm">x = 2: 16 − 12 − 6 + 2 = 0</span></div>', None, ""),]))
SCENES.append(dict(padtop=150, beats=["So, solving a cubic or quartic. First take out any common factor, or try grouping. If that fails, test the numbers that divide the constant term until one gives zero.", "That gives you one factor. The rest is a quadratic, and the null factor law finishes it. For a quartic with only even powers, let u equal x squared. And if nothing works, use technology.", "Next up is functions and relations, where we pin down exactly what makes something a function.", "And if you want more practice questions like these, the Show Your Working study guide for your course is linked below. See you in the next one."],
  label="Summary", layout="center", els=[
  (0, "up",  '<div class="srow"><span class="eq">1</span><span class="sm">common factor or grouping</span></div>', "First take out", ""),
  (0, "up",  '<div class="srow"><span class="eq pn">2</span><span class="sm">test factors of the constant → one factor</span></div>', "test the numbers", ""),
  (1, "up",  '<div class="srow"><span class="eq">3</span><span class="sm">quadratic + null factor law</span></div>', "The rest is a quadratic", ""),
  (1, "up",  '<div class="srow"><span class="eq pn">x⁴</span><span class="sm">only even powers? let u = x²</span></div>', "let u equal", ""),
  (1, "up",  '<div class="srow"><span class="eq mr">4</span><span class="sm">no luck? technology</span></div>', "use technology", ""),
  (2, "stamp", '<div class="tag gap">Next up: Functions and relations →</div>', None, ""),]))

# --- packaging -------------------------------------------------------------
YT = dict(
    title="Solving Cubic and Quartic Equations: 5 Worked Examples",
    hook="How to solve cubic and quartic equations: take out a common factor, group, or test values with the factor theorem to find one factor, then use the null factor law. Includes quartics as a quadratic in x² and when to use technology.",
    chapters=["The cubic equation", "The null factor law", "Example 1: common factor", "Example 2: grouping",
              "Example 3: a quartic", "Solving the opening cubic", "Sketching and using technology",
              "Common mistakes that cost marks", "Exam-style question", "Summary"],
    covered=["The null factor law for cubics and quartics",
             "Factorising cubics by common factor and by grouping",
             "Finding a first factor by testing values (the factor theorem)",
             "Finding the quadratic factor by comparing coefficients",
             "Solving quartics like x⁴ − 5x² + 4 = 0 as a quadratic in x²",
             "Sketching from the solutions, and using technology when it won't factor"],
    assumes="factorising quadratics",
    problems=[(2, "Solve x³ − 5x² + 6x = 0."), (3, "Solve x³ + 2x² − 9x − 18 = 0."), (4, "Solve x⁴ − 5x² + 4 = 0."),
              (5, "Solve x³ − 4x² + x + 6 = 0."), (8, "Solve 2x³ − 3x² − 3x + 2 = 0.")],
    tags=["solving cubic equations", "how to solve a cubic", "cubic equations", "quartic equations", "factorising cubics",
          "null factor law", "factor theorem", "polynomial equations", "solve x^3"],
    hashtags=["maths", "cubicequations", "polynomials"],
)
THUMB = dict(title_a="SOLVING", title_b="CUBICS", pen="x³ − 4x² + x + 6 = 0",
             head="TRY<br><span class=\"hlwrap\">x = −1<b></b></span>",
             stamp_big="= 0", stamp_small="1 factor")
SHORTS = [dict(title="Solve a cubic with no formula", scenes=[0, 5], caption_hook="No cubic formula? Find one factor.")]
