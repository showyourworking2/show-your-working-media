"""Polynomials and cubic/quartic graphs (FUN08)."""
from lib import graph, TICK, CROSS, hl, strike, frac, num

ID = "FUN08"
TITLE = "Polynomials and cubic & quartic graphs"
FOOTER = "Functions & algebra"

SCENES = []
SCENES.append(dict(padtop=150, beats=["Here's a sketch question that turns up in every polynomials test. Sketch y equals, x plus one, times the bracket x minus two, squared.", "Most students expand it first. Don't. That's the slow way, and it's where the mistakes creep in.", "Everything you need is already sitting in those brackets. By the end of this video you'll read the whole shape straight off them."],
  label="The hook", layout="center", els=[
  (0, "up",  '<div class="mono">Polynomials · sketching</div>', None, ""),
  (0, "up",  '<div class="mid">Sketch</div>', "sketch question", ""),
  (0, "pen", '<div class="pen huge">y = (x + 1)(x − 2)²</div>', "Sketch y equals", ""),
  (1, "stamp", '<div class="tag">Don\'t expand it.</div>', "Don't", ""),
  (2, "up",  '<div class="mid gap">' + hl('Read the shape from the factors.') + '</div>', "read the whole shape", ""),]))
SCENES.append(dict(padtop=110, beats=["First, some words. A polynomial is a sum of terms like this, where every power of x is a whole number: zero, one, two and so on.", "The highest power is the degree. Here it's three, so this is a cubic. Degree four is called a quartic.", "The number in front of the highest power is the leading coefficient. Here it's two. And the number on its own at the end is the constant term, negative three.", "Often a polynomial comes in factors instead, like two x minus one, times x squared plus three. Expand it and you get exactly this cubic.", "But here's the shortcut. Multiply just the leading terms, two x times x squared, and you get two x cubed straight away. Multiply just the constants, negative one times three, and you get the constant term, negative three."],
  label="The idea", layout="center", els=[
  (0, "up",  '<div class="mono">Polynomial words</div>', None, ""),
  (0, "pen", '<div class="pen huge">P(x) = 2x³ − x² + 6x − 3</div>', "sum of terms", ""),
  (1, "up",  '<div class="srow"><span class="eq" style="width:620px">degree 3</span><span class="sm">cubic (degree 4: quartic)</span></div>', "The highest power", ""),
  (2, "up",  '<div class="srow"><span class="eq pn" style="width:620px">leading coefficient</span><span class="sm">the number in front: 2</span></div>', "leading coefficient", ""),
  (2, "up",  '<div class="srow"><span class="eq" style="width:620px">constant term</span><span class="sm">the number on its own: −3</span></div>', "constant term, negative three", ""),
  (3, "pen", '<div class="pen">(2x − 1)(x² + 3) = 2x³ − x² + 6x − 3</div>', "Expand it", ""),
  (4, "up",  '<div class="sm gap">' + hl('2x · x² = 2x³') + ' &nbsp;·&nbsp; (−1)(3) = −3</div>', "Multiply just the leading", ""),]))
SCENES.append(dict(padtop=70, beats=["Now the shape. For a sketch, the first thing to decide is what happens at the two ends. That's called end behaviour.", "A cubic with a positive leading coefficient starts low on the left and finishes high on the right.", "Make the leading coefficient negative and it flips. It starts high and finishes low.", "A quartic with a positive leading coefficient points up at both ends. If its leading coefficient is negative, both ends point down.", "So the leading term decides the ends. The factors decide what happens in the middle."],
  label="End behaviour", layout="cards", els=[
  (0, "up",  '<div class="mid">End behaviour</div>', None, ""),
  (1, "card", '<div class="card"><div class="eq">y = x³ − 3x</div>' + graph("g1", 470, 330, (-2.5, 2.5), (-6, 6), [(lambda x: x**3 - 3*x, "ink")]) + '<div class="pen sm2">starts low, ends high</div></div>', None, ""),
  (2, "card", '<div class="card"><div class="eq mr">y = −x³ + 3x</div>' + graph("g2", 470, 330, (-2.5, 2.5), (-6, 6), [(lambda x: -x**3 + 3*x, "maroon")]) + '<div class="pen sm2 mr">starts high, ends low</div></div>', None, ""),
  (3, "card", '<div class="card"><div class="eq pn">y = x⁴ − 4x²</div>' + graph("g3", 470, 330, (-2.6, 2.6), (-5, 6), [(lambda x: x**4 - 4*x*x, "blue")]) + '<div class="pen sm2">both ends up</div></div>', None, ""),
  (3, "up",  '<div class="sm">Negative leading coefficient on a quartic → ' + hl('both ends down') + '</div>', "both ends point down", ""),]))
SCENES.append(dict(padtop=70, beats=["Next, the x intercepts. They come straight from the factors. If x minus a is a factor, then x equals a is an x intercept.", "If the factor appears once, the graph cuts straight through the x axis there.", "If the factor is squared, that's a repeated root. The graph touches the axis and turns back, just like a parabola.", "And if the factor is cubed, the graph flattens out as it goes through. It still crosses, but with a flat step called a stationary point of inflection."],
  label="Repeated roots", layout="cards", els=[
  (0, "up",  '<div class="mid">Factor (x − a) ⇒ x intercept at x = a</div>', "If x minus a", ""),
  (1, "card", '<div class="card"><div class="eq">(x − 1)</div>' + graph("g4", 470, 330, (-1, 3), (-3, 3), [(lambda x: x - 1, "ink")], points=[(1, 0)]) + '<div class="pen sm2">once: cuts</div></div>', None, ""),
  (2, "card", '<div class="card"><div class="eq pn">(x − 1)²</div>' + graph("g5", 470, 330, (-1, 3), (-3, 3), [(lambda x: (x - 1)**2, "blue")], points=[(1, 0)]) + '<div class="pen sm2">squared: touches</div></div>', None, ""),
  (3, "card", '<div class="card"><div class="eq mr">(x − 1)³</div>' + graph("g6", 470, 330, (-1, 3), (-3, 3), [(lambda x: (x - 1)**3, "maroon")], points=[(1, 0)]) + '<div class="pen sm2">cubed: flat, then crosses</div></div>', None, ""),
  (3, "up",  '<div class="sm">Cubed ⇒ ' + hl('a flat step called a stationary point of inflection') + '</div>', "stationary point of inflection", ""),]))
SCENES.append(dict(padtop=110, beats=["Let's sketch one. y equals, x plus two, times x minus one, times x minus three.", "Ends first. Multiply the x's: x times x times x is x cubed. A positive cubic, so it starts low and finishes high.", "x intercepts. Set each bracket to zero: x equals negative two, one and three. Each factor appears once, so the graph cuts through at all three.", "y intercept. Put x equals zero: two, times negative one, times negative three, which is six.", "Now join the dots. Come up from the bottom left, cut at negative two, over a hump, down through six and through one, dip below the axis, then back up through three."],
  label="Example 1", right=graph("g7", 620, 540, (-3, 4), (-7, 11), [(lambda x: (x + 2)*(x - 1)*(x - 3), "ink")], points=[(-2, 0), (1, 0), (3, 0), (0, 6)]), right_beat=4, right_at="join the dots", els=[
  (0, "up",  '<div class="mono">Example 1 · sketch</div>', None, ""),
  (0, "pen", '<div class="pen huge">y = (x + 2)(x − 1)(x − 3)</div>', "y equals", ""),
  (1, "pen", '<div class="wl">' + num(1) + '<span class="pen">x · x · x = x³ → starts low, ends high</span></div>', "Multiply the x's", ""),
  (2, "pen", '<div class="wl">' + num(2) + '<span class="pen">x intercepts −2, 1, 3 (each cuts)</span></div>', "Set each bracket", ""),
  (3, "pen", '<div class="wl">' + num(3) + '<span class="pen">x = 0: (2)(−1)(−3) = ' + hl('6') + '</span></div>', "Put x equals zero", ""),]))
SCENES.append(dict(padtop=100, beats=["A harder one. y equals negative, the bracket x minus one, squared, times x plus two, times x minus three.", "Ends first. The x's multiply to x squared, times x, times x, which is x to the four. With the negative in front, it's negative x to the four. A negative quartic, so both ends point down.", "x intercepts. x equals one comes from a squared factor, so the graph touches there. x equals negative two and three appear once, so the graph cuts through.", "y intercept. Put x equals zero. Zero minus one, squared, is one. So we get negative, times one, times two, times negative three, which is positive six.", "Join it up. Up from the bottom left, cut at negative two, rise to a hump, come down through six, touch the axis at one and bounce back up, then come down and cut through three."],
  label="Example 2", right=graph("g8", 620, 540, (-2.6, 3.5), (-8, 18), [(lambda x: -(x - 1)**2*(x + 2)*(x - 3), "blue")], points=[(-2, 0), (1, 0), (3, 0), (0, 6)]), right_beat=4, right_at="Join it up", els=[
  (0, "up",  '<div class="mono">Example 2 · a quartic</div>', None, ""),
  (0, "pen", '<div class="pen big2">y = −(x − 1)²(x + 2)(x − 3)</div>', "y equals negative", ""),
  (1, "pen", '<div class="wl">' + num(1) + '<span class="pen">−x² · x · x = −x⁴ → both ends down</span></div>', "Ends first", ""),
  (2, "pen", '<div class="wl">' + num(2) + '<span class="pen">x = 1 (squared): touches</span></div>', "x equals one", ""),
  (2, "pen", '<div class="wl">' + num(3) + '<span class="pen">x = −2, x = 3: cuts</span></div>', "x equals negative two and three", ""),
  (3, "pen", '<div class="wl">' + num(4) + '<span class="pen">x = 0: −(1)(2)(−3) = ' + hl('6') + '</span></div>', "Put x equals zero", ""),]))
SCENES.append(dict(padtop=100, beats=["Now back to the question from the start. Sketch y equals, x plus one, times the bracket x minus two, squared.", "Ends: x times x squared is x cubed, positive. So it starts low and finishes high.", "x intercepts: x equals negative one, where it cuts. And x equals two, which is squared, so it touches and turns.", "y intercept: one, times negative two, all squared. That's one times four, which is four.", "Up from the bottom left, cut at negative one, over a hump through four on the y axis, down to touch the axis at two, and back up. No expanding needed.", "And if you did expand it, you'd get x cubed, minus three x squared, plus four. Same x cubed, same constant four. It all agrees."],
  label="Back to the hook", right=graph("g9", 620, 540, (-2, 3.5), (-6, 8), [(lambda x: (x + 1)*(x - 2)**2, "ink")], points=[(-1, 0), (2, 0), (0, 4)]), right_beat=4, right_at="Up from the bottom left", els=[
  (0, "up",  '<div class="mono">Back to the hook</div>', None, ""),
  (0, "pen", '<div class="pen huge">y = (x + 1)(x − 2)²</div>', "Sketch y equals", ""),
  (1, "pen", '<div class="wl">' + num(1) + '<span class="pen">x · x² = x³ → starts low, ends high</span></div>', None, ""),
  (2, "pen", '<div class="wl">' + num(2) + '<span class="pen">x = −1 cuts · x = 2 (squared) touches</span></div>', None, ""),
  (3, "pen", '<div class="wl">' + num(3) + '<span class="pen">x = 0: (1)(−2)² = ' + hl('4') + '</span></div>', None, ""),
  (5, "up",  '<div class="res">' + TICK + '<span class="sm">Expanded: y = x³ − 3x² + 4</span></div>', "if you did expand", ""),]))
SCENES.append(dict(padtop=120, beats=["Now, the mistakes that cost marks.", "Mistake one. Seeing x plus two as a factor and writing an x intercept at two.", "Set the bracket to zero. x plus two equals zero gives x equals negative two. The sign always flips.", "Mistake two. For y equals three, plus x squared, minus x cubed, saying the leading coefficient is three because it's written first.", "The leading coefficient belongs to the highest power, not the first term. Here that's negative x cubed, so the leading coefficient is negative one, and the graph starts high and finishes low."],
  label="Mistakes that cost marks", layout="mistakes", els=[
  (0, "up",  '<div class="mid mr">Mistakes that cost marks</div>', None, ""),
  (1, "up",  '<div class="mono gap">Mistake 1 · intercept signs</div>', None, ""),
  (1, "pen", '<div class="mrow"><div class="wrong">' + CROSS + '<span class="pen">' + strike('(x + 2) ⇒ x = 2') + '</span></div></div>', "writing an x intercept", ""),
  (2, "pen", '<div class="mrow"><div class="right">' + TICK + '<span class="pen">x + 2 = 0 ⇒ x = −2</span></div></div>', "Set the bracket", ""),
  (3, "up",  '<div class="mono gap">Mistake 2 · the leading coefficient</div>', None, ""),
  (3, "pen", '<div class="mrow"><div class="wrong">' + CROSS + '<span class="pen">' + strike('y = 3 + x² − x³: leading coefficient 3') + '</span></div></div>', "saying the leading", ""),
  (4, "pen", '<div class="mrow"><div class="right">' + TICK + '<span class="pen">highest power −x³: leading coefficient −1</span></div></div>', "belongs to the highest", ""),]))
SCENES.append(dict(padtop=0, beats=["Here's an exam style question to finish. A cubic touches the x axis at x equals three, cuts it at x equals negative one, and has a y intercept of eighteen. Find its equation.", "Pause the video and have a go first.", "Welcome back. Touches at three means x minus three is a repeated factor, so it's squared. Cuts at negative one means x plus one appears once.", "But there could also be a number in front that stretches the graph. So write y equals a, times x plus one, times the bracket x minus three, squared.", "Now use the y intercept. When x equals zero, y equals eighteen. So eighteen equals a, times one, times negative three, all squared, which is nine a.", "So a equals two, and the cubic is y equals two, times x plus one, times the bracket x minus three, squared.", "Quick check. At x equals zero, two times one times nine is eighteen. And the leading coefficient is two, so it's a positive cubic that starts low and finishes high."],
  label="Exam-style question", right=graph("g10", 520, 450, (-2, 4.5), (-8, 24), [(lambda x: 2*(x + 1)*(x - 3)**2, "blue")], points=[(-1, 0), (3, 0), (0, 18)]), right_beat=6, right_at="Quick check", pause=1, els=[
  (0, "up",  '<div class="qbox"><span class="tag small">Exam-style</span><span class="qtext">A cubic touches the x axis at x = 3, cuts it at x = −1, and has y intercept 18. Find its equation.</span></div>', None, ""),
  (2, "pen", '<div class="wl s">' + num(1) + '<span class="pen">touches at 3 ⇒ (x − 3)² · cuts at −1 ⇒ (x + 1)</span></div>', "Touches at three", ""),
  (3, "pen", '<div class="wl s">' + num(2) + '<span class="pen">y = a(x + 1)(x − 3)²</span></div>', "So write", ""),
  (4, "pen", '<div class="wl s">' + num(3) + '<span class="pen">18 = a(1)(−3)² = 9a</span></div>', "So eighteen", ""),
  (5, "pen", '<div class="wl s">' + num(4) + '<span class="pen">a = 2 ⇒</span><span class="pen ans">' + hl('y = 2(x + 1)(x − 3)²') + '</span></div>', None, ""),
  (6, "up",  '<div class="res s">' + TICK + '<span class="sm">x = 0: 2(1)(9) = 18 · positive cubic</span></div>', None, ""),]))
SCENES.append(dict(padtop=150, beats=["So, sketching a polynomial in four steps. The leading term gives the ends. The factors give the x intercepts. Once means cut, squared means touch, cubed means flatten and cross. And x equals zero gives the y intercept.", "Next up is solving cubic and quartic equations, where you'll learn how to get a polynomial into factors in the first place.", "And if you want more practice questions like these, the Show Your Working study guide for your course is linked below. See you in the next one."],
  label="Summary", layout="center", els=[
  (0, "up",  '<div class="srow"><span class="eq">ends</span><span class="sm">from the leading term</span></div>', "The leading term gives", ""),
  (0, "up",  '<div class="srow"><span class="eq pn">x intercepts</span><span class="sm">from the factors</span></div>', "The factors give", ""),
  (0, "up",  '<div class="srow"><span class="eq">(x − a)</span><span class="sm">cut · touch · flatten</span></div>', "Once means cut", ""),
  (0, "up",  '<div class="srow"><span class="eq mr">y intercept</span><span class="sm">put x = 0</span></div>', "x equals zero gives", ""),
  (1, "stamp", '<div class="tag gap">Next up: Solving cubic and quartic equations →</div>', None, ""),]))

# --- packaging -------------------------------------------------------------
YT = dict(
    title="Cubic and Quartic Graphs: Sketch Them in 4 Steps",
    hook="How to sketch cubic and quartic graphs (polynomials) straight from factored form: end behaviour from the leading coefficient, x intercepts and repeated roots from the factors, and the y intercept. Then find a cubic's equation from its graph.",
    chapters=["The sketch question", "Degree, coefficients and expanding", "End behaviour of cubics and quartics",
              "Repeated roots: cut, touch or flatten", "Example 1: sketching a cubic", "Example 2: sketching a quartic",
              "Back to the opening question", "Common mistakes that cost marks", "Exam-style: find the cubic", "Summary"],
    covered=["Degree, leading coefficient and constant term of a polynomial",
             "Reading the leading term and constant term without expanding",
             "End behaviour of cubics and quartics from the leading coefficient",
             "x intercepts from factors: single roots cut, repeated (squared) roots touch, cubed factors flatten",
             "Sketching cubics and quartics from factored form",
             "Finding a cubic's equation from its intercepts"],
    assumes="expanding brackets and sketching parabolas",
    problems=[(4, "Sketch y = (x + 2)(x − 1)(x − 3)."), (5, "Sketch y = −(x − 1)²(x + 2)(x − 3)."),
              (6, "Sketch y = (x + 1)(x − 2)²."),
              (8, "A cubic touches the x axis at x = 3, cuts it at x = −1 and has y intercept 18. Find its equation.")],
    tags=["cubic graphs", "sketching cubics", "quartic graphs", "polynomial graphs", "end behaviour", "repeated roots",
          "sketching polynomials", "leading coefficient", "cubic functions", "polynomials"],
    hashtags=["maths", "polynomials", "cubicgraphs"],
)
THUMB = dict(title_a="CUBIC", title_b="GRAPHS", pen="y = (x + 1)(x − 2)²",
             head="DON'T<br><span class=\"strike\">EXPAND<b></b></span> <span class=\"hlwrap\">IT.<b></b></span>",
             stamp_big="x³", stamp_small="cut·touch")
SHORTS = [dict(title="Sketch a cubic without expanding it", scenes=[0, 6], caption_hook="Don't expand it. Read the brackets.")]
