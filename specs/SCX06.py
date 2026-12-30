"""Regions and loci in the complex plane (SCX06)."""
from lib import TICK, CROSS, hl, strike, frac, num, argand, circ, ray

ID = "SCX06"
TITLE = "Regions and loci"
FOOTER = "Complex numbers"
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
SCENES.append(dict(padtop=130, label="The hook", layout="center", beats=[
  "A complex number z satisfies this equation. The modulus of z, minus three, minus four i, equals two. What's the biggest that the modulus of z can be?",
  "Most students let z equal x plus i y, and disappear into a page of algebra.",
  "You don't need any of it. One sketch, one line of working, and the answer is seven. Let me show you how to read these."], els=[
  (0, "up", mono("Specialist · complex numbers"), None, ""),
  (0, "pen", P("|z − 3 − 4i| = 2"), "The modulus of z, minus three", ""),
  (0, "up", '<div class="mid">Greatest value of <span class="mr">|z|</span>?</div>', "biggest", ""),
  (1, "pen", '<div class="pen big2 gap">' + strike("let z = x + iy …") + '</div>', "let z equal", ""),
  (2, "stamp", '<div class="tag gap">Sketch it: 7</div>', "the answer is seven", ""),]))
SCENES.append(dict(padtop=110, label="The idea", beats=[
  "Here's the one idea behind this whole topic. The modulus of z minus a is the distance from z to a.",
  "So z minus three minus four i, is really z minus, in brackets, three plus four i. It's the distance from z to the point three plus four i.",
  "And watch the plus signs. z plus two is z minus negative two, so that's the distance from z to negative two.",
  "A locus is just the set of all the points z that obey the rule. So turn the equation into a sentence about distance, then draw it."],
  right=argand("a1", 600, 560, (-3, 5), (-1.5, 6), curves=[([(3, 4), (-1, 2)], "blue")], points=[(3, 4), (-1, 2)],
    labels=[(3.2, 4.4, "a = 3 + 4i", "middle"), (-1.2, 1.35, "z", "middle"), (1.25, 2.4, "|z − a|", "start")]), right_beat=0, right_at="is the distance", els=[
  (0, "pen", P(hl("|z − a|") + " = distance", "pen big2"), "The modulus of z minus a", ""),
  (0, "up", '<div class="sm">from z to the point a</div>', "from z to a", ""),
  (1, "pen", L(1, "|z − 3 − 4i| = |z − (3 + 4i)|"), "in brackets", ""),
  (2, "pen", L(2, "|z + 2| = |z − (−2)|"), "z minus negative two", ""),
  (3, "up", '<div class="sm gap">Locus: every point z that obeys the rule.</div>', "A locus", ""),]))
SCENES.append(dict(padtop=40, label="Three shapes to know", layout="cards", beats=[
  "Three shapes cover most questions.",
  "One. The distance from z to a is fixed at r. That's a circle, with centre a and radius r.",
  "Two. z is the same distance from a as it is from b. That's the perpendicular bisector of the line segment joining a and b.",
  "Three. The argument of z minus a equals theta. That's a ray. It starts at a, and heads off at angle theta from the positive real direction. The point a itself is not included, because the argument of zero isn't defined.",
  "Now change the equals sign to an inequality, and you get a region. Less than r means inside the circle. Draw a solid boundary if it's included, and a dashed one if it's not."], els=[
  (0, "up", '<div class="mid">Three shapes</div>', None, ""),
  (1, "card", card("|z − a| = r", argand("c1", 470, 330, (-3.2, 3.2), (-2, 2.2), curves=[(circ(0.6, 0.2, 1.5), "ink")], points=[(0.6, 0.2)], labels=[(0.8, 0.35, "a", "start")]), "circle, centre a"), None, ""),
  (2, "card", card("|z − a| = |z − b|", argand("c2", 470, 330, (-3.2, 3.2), (-2, 2.2), curves=[([(-1.3, -0.6), (1.5, 0.8)], "ink"), ([(0.1 - 0.9, 0.1 + 1.8), (0.1 + 0.95, 0.1 - 1.9)], "blue")], points=[(-1.3, -0.6), (1.5, 0.8)], labels=[(-1.5, -0.95, "a", "end"), (1.75, 0.95, "b", "start")]), "perpendicular bisector", "pn"), None, ""),
  (3, "card", card("arg(z − a) = θ", argand("c3", 470, 330, (-3.2, 3.2), (-2, 2.2), curves=[(ray(-2.2, -1, 40, 4), "maroon"), (circ(-2.2, -1, 0.8, 0, 40), "ink")], dashed=[([(-2.2, -1), (0.8, -1)], "ink")], opens=[(-2.2, -1)], labels=[(-2.4, -1.35, "a", "end"), (-1.2, -0.75, "θ", "start")]), "ray, open at a", "mr"), None, ""),
  (4, "up", '<div class="sm">Region: ' + hl("≤ or ≥") + ' solid boundary, &nbsp;' + hl("&lt; or &gt;") + ' dashed boundary.</div>', "Draw a solid", ""),]))
SCENES.append(dict(padtop=90, label="Example 1 · a line", beats=[
  "Example one. Find the Cartesian equation of the locus where the modulus of z minus four, equals the modulus of z minus two i.",
  "In words, z is the same distance from four as it is from two i. So we want a perpendicular bisector.",
  "The midpoint of four and two i is two plus i. That's the point two, one.",
  "The segment goes down two and across four, so its gradient is negative one half. The perpendicular gradient is two.",
  "So y minus one equals two, times x minus two. Which gives y equals two x minus three."],
  right=argand("a2", 600, 560, (-2.2, 5.2), (-3.6, 3.6), curves=[([(4, 0), (0, 2)], "ink"), ([(-0.25, -3.5), (3.25, 3.5)], "blue")], points=[(4, 0), (0, 2), (2, 1)],
    labels=[(4.0, -0.6, "4", "middle"), (-0.25, 2.0, "2i", "end"), (3.45, 2.9, "locus", "start")]), right_beat=1, right_at="perpendicular bisector", els=[
  (0, "up", mono("Example 1 · Cartesian equation"), None, ""),
  (0, "pen", P("|z − 4| = |z − 2i|", "pen big2"), "the modulus of z minus four", ""),
  (1, "pen", L(1, "equal distances from 4 and 2i"), "same distance", ""),
  (2, "pen", L(2, "midpoint (2, 1)"), "the point two", ""),
  (3, "pen", L(3, "gradient −1/2, so perpendicular 2"), "negative one half", ""),
  (4, "pen", L(4, "y − 1 = 2(x − 2)"), None, ""),
  (4, "up", res("<b>y = 2x − 3</b>"), "y equals two x", ""),]))
SCENES.append(dict(padtop=90, label="Example 2 · a ray", beats=[
  "Example two. Sketch the argument of z plus two minus i, equals pi on four, and give its Cartesian equation.",
  "Find the starting point first. z plus two minus i is z minus, in brackets, negative two plus i. So the ray starts at negative two plus i, with an open circle.",
  "The angle is pi on four, so it goes up to the right with gradient one.",
  "So y minus one equals x plus two, which gives y equals x plus three.",
  "But it's a ray, not a whole line. So you must add the restriction. x is greater than negative two. Leave that off, and you've described the wrong set of points."],
  right=argand("a3", 600, 560, (-4.2, 3), (-1.2, 5.6), curves=[(ray(-2, 1, 45, 5.9), "maroon"), (circ(-2, 1, 0.95, 0, 45), "ink")], dashed=[([(-2, 1), (0.9, 1)], "ink")], opens=[(-2, 1)],
    labels=[(-2.2, 0.4, "−2 + i", "middle"), (-0.9, 1.35, "π/4", "start")]), right_beat=2, right_at="up to the right", els=[
  (0, "up", mono("Example 2 · an argument"), None, ""),
  (0, "pen", P("arg(z + 2 − i) = π/4", "pen big2"), "the argument of z", ""),
  (1, "pen", L(1, "z − (−2 + i): start at −2 + i"), "in brackets", ""),
  (2, "pen", L(2, "angle π/4 ⇒ gradient 1"), "gradient one", ""),
  (3, "pen", L(3, "y − 1 = x + 2 ⇒ y = x + 3"), None, ""),
  (4, "up", res("y = x + 3, &nbsp;" + hl("x &gt; −2")), "x is greater than", ""),]))
SCENES.append(dict(padtop=80, label="Example 3 · an ellipse", beats=[
  "Example three is less common, and some courses skip it. The modulus of z minus three, plus the modulus of z plus three, equals ten.",
  "In words, the distance from z to three, plus the distance from z to negative three, is always ten. Picture a loop of string around two pins. That's an ellipse, and the pins are called the foci.",
  "At the right hand end, at x equals a, the two distances are a minus three and a plus three. They add to two a. So two a is ten, and a is five.",
  "At the very top, both distances are equal, so each one is five. The top point, the origin and a pin make a right angled triangle. Hypotenuse five, base three, so the height b is four.",
  "So the ellipse is x squared over twenty five, plus y squared over sixteen, equals one."],
  right=argand("a4", 640, 540, (-6.2, 6.2), (-5.2, 5.2), curves=[(circ(0, 0, 5, 0, 360, 4), "blue"), ([(-3, 0), (0, 4), (3, 0)], "maroon")], points=[(-3, 0), (3, 0), (0, 4)],
    labels=[(-3, -0.85, "−3", "middle"), (3, -0.85, "3", "middle"), (1.75, 2.2, "5", "start"), (-1.75, 2.2, "5", "end")]), right_beat=1, right_at="That's an ellipse", els=[
  (0, "up", mono("Example 3 · sum of distances"), None, ""),
  (0, "pen", P("|z − 3| + |z + 3| = 10", "pen big2"), "The modulus of z minus three", ""),
  (1, "pen", L(1, "foci at 3 and −3"), "the pins are", ""),
  (2, "pen", L(2, "(a − 3) + (a + 3) = 10 ⇒ a = 5"), "They add", ""),
  (3, "pen", L(3, "b = √(5² − 3²) = 4"), "Hypotenuse five", ""),
  (4, "up", res("x²/25 + y²/16 = 1"), "x squared over", ""),]))
SCENES.append(dict(padtop=100, label="Back to the hook", beats=[
  "Back to the opening question. The modulus of z, minus three, minus four i, equals two. So z is always two units from three plus four i. That's a circle, with radius two.",
  "Now, what is the modulus of z? It's the distance from z to the origin. So we want the point on the circle that's furthest from the origin.",
  "The centre is five from the origin, because three squared plus four squared is twenty five.",
  "The furthest point is on the line from the origin through the centre. Five to reach the centre, then two more. The greatest value is seven.",
  "And the closest point is five minus two. So the least value is three."],
  right=argand("a5", 600, 600, (-1.4, 6.4), (-1.2, 6.8), curves=[(circ(3, 4, 2), "blue"), ([(0, 0), (4.2, 5.6)], "maroon")], points=[(3, 4), (4.2, 5.6), (1.8, 2.4)],
    labels=[(3.3, 3.75, "3 + 4i", "start"), (4.4, 5.85, "max", "start"), (1.2, 2.6, "min", "end")]), right_beat=0, right_at="That's a circle", els=[
  (0, "pen", P("|z − 3 − 4i| = 2", "pen big2"), "The modulus of z", ""),
  (0, "pen", L(1, "circle: centre 3 + 4i, radius 2"), "That's a circle", ""),
  (1, "pen", L(2, "|z| = distance from the origin"), "It's the distance", ""),
  (2, "pen", L(3, "|3 + 4i| = √(9 + 16) = 5"), "because three squared", ""),
  (3, "pen", L(4, "greatest |z| = 5 + 2 = " + hl("7")), "Five to reach", ""),
  (4, "pen", L(5, "least |z| = 5 − 2 = " + hl("3")), "five minus two", ""),]))
SCENES.append(dict(padtop=110, label="Mistakes that cost marks", layout="mistakes", beats=[
  "Now, the mistakes that cost marks.",
  "Mistake one. Reading the centre straight off the page. For the modulus of z plus one minus two i, students write centre one minus two i.",
  "Rewrite it as z minus something first. The centre is negative one plus two i. Both signs flip.",
  "Mistake two. Writing an argument as a full line. If the argument of z is pi on four, students write y equals x.",
  "But y equals x also runs through the third quadrant, where the argument is negative three pi on four. You need x greater than zero as well."], els=[
  (0, "up", '<div class="mid mr">Mistakes that cost marks</div>', None, ""),
  (1, "up", '<div class="mono gap">Mistake 1 · the centre of <span style="text-transform:none">|z + 1 − 2i| = 3</span></div>', None, ""),
  (1, "pen", bad("centre 1 − 2i"), "students write", ""),
  (2, "pen", good("centre −1 + 2i"), "The centre is", ""),
  (3, "up", mono("Mistake 2 · a ray is not a line", "mono gap"), None, ""),
  (3, "pen", bad("arg z = π/4 ⇒ y = x"), "students write", ""),
  (4, "pen", good("arg z = π/4 ⇒ y = x, x &gt; 0"), "You need x", ""),]))
SCENES.append(dict(padtop=0, label="Exam-style question", pause=1, beats=[
  "Here's an exam style question. Shade the region where the modulus of z minus two is at most two, and the argument of z is between zero and pi on four, inclusive. Then find its exact area.",
  "Pause the video and have a go first.",
  "Welcome back. The first condition is a disc. Centre two, radius two, boundary included. So the circle passes through the origin.",
  "The second condition is a wedge, between the positive real axis and the line y equals x. We want the part in both. The origin itself is left out, because the argument of zero isn't defined.",
  "Where does y equals x meet the circle? Put x in for y. x minus two, squared, plus x squared, equals four. That gives two x squared minus four x equals zero, so x is zero or two. They meet at the origin, and at two plus two i.",
  "That point is directly above the centre. So split the region there. On the left is a right angled triangle, with base two and height two. Its area is two.",
  "On the right is a quarter of the circle. One quarter of pi times two squared, which is pi.",
  "So the total area is pi plus two square units. Leaving out a single point doesn't change the area."],
  right=argand("a6", 560, 470, (-0.9, 4.9), (-2.3, 2.7), polys=[[(0, 0), (4, 0)] + circ(2, 0, 2, 0, 90)], curves=[(circ(2, 0, 2), "blue"), ([(0, 0), (2.65, 2.65)], "maroon"), ([(2, 0), (2, 2)], "ink")],
    points=[(2, 0), (2, 2)], opens=[(0, 0)], labels=[(2, -0.5, "2", "middle"), (1.85, 2.3, "2 + 2i", "end")]), right_beat=3, right_at="We want the part", els=[
  (0, "up", exam("Shade the region |z − 2| ≤ 2 and 0 ≤ arg z ≤ π/4, and find its exact area."), None, ""),
  (2, "pen", L(1, "disc: centre 2, radius 2", "wl s"), "Centre two", ""),
  (3, "pen", L(2, "wedge: between Re axis and y = x", "wl s"), "between the positive", ""),
  (4, "pen", L(3, "(x − 2)² + x² = 4 ⇒ x = 0 or 2", "wl s"), "x minus two, squared", ""),
  (5, "pen", L(4, "triangle: (2 × 2) ÷ 2 = 2", "wl s"), "with base two", ""),
  (6, "pen", L(5, "quarter circle: (π × 2²) ÷ 4 = π", "wl s"), "One quarter of", ""),
  (7, "up", res("Area = <b>π + 2</b> square units", "res s"), "the total area", ""),]))
SCENES.append(dict(padtop=140, label="Summary", layout="center", beats=[
  "So, loci in one line. Modulus means distance, and argument means direction. One fixed distance is a circle. Two equal distances is a perpendicular bisector. And an argument is a ray, with an open end.",
  "Next up is the Argand plane, where we make modulus and argument rock solid.",
  SIGN], els=[
  (0, "up", '<div class="big">' + hl("|z − a| = distance") + '</div>', None, ""),
  (0, "up", srow("= r", "circle, centre a"), "One fixed", ""),
  (0, "up", srow("= |z − b|", "perpendicular bisector", "pn"), "Two equal", ""),
  (0, "up", srow("arg(z − a)", "= θ: ray, open at a", "mr"), "an argument is a ray", ""),
  (1, "stamp", '<div class="tag gap">Next up: The Argand plane →</div>', None, ""),]))

YT = dict(title="Loci in the Complex Plane: 3 Shapes to Know",
    hook="How to sketch loci and regions in the complex plane: circles, lines, rays and ellipses from |z − a| and arg(z − a), and how to find the greatest and least value of |z| without expanding.",
    chapters=["The greatest value of |z|", "Modulus means distance", "Three shapes: circle, line, ray", "Example 1: perpendicular bisector",
              "Example 2: an argument ray", "Example 3: an ellipse", "Back to the greatest value of |z|", "Common mistakes that cost marks",
              "Exam-style shaded region", "Summary"],
    covered=["Reading |z − a| as the distance from z to a", "Circles, perpendicular bisectors and rays on the Argand diagram", "Ellipses from a sum of two distances",
             "Shading regions, with solid and dashed boundaries", "Greatest and least values of |z| on a circle"],
    assumes="modulus and argument",
    problems=[(3, "Find the Cartesian equation of |z − 4| = |z − 2i|."), (4, "Sketch arg(z + 2 − i) = π/4 and give its Cartesian equation."),
              (5, "Find the Cartesian equation of |z − 3| + |z + 3| = 10."), (6, "If |z − 3 − 4i| = 2, find the greatest and least values of |z|."),
              (8, "Shade |z − 2| ≤ 2 and 0 ≤ arg z ≤ π/4, and find its area.")],
    tags=["loci in the complex plane", "complex loci", "regions in the complex plane", "argand diagram", "complex numbers", "locus of z", "greatest value of |z|",
          "perpendicular bisector complex numbers", "specialist maths", "extension 2"],
    hashtags=["maths", "complexnumbers", "specialistmaths"])
THUMB = dict(title_a="COMPLEX", title_b="LOCI", pen="|z − 3 − 4i| = 2",
    head='<span class="strike">EXPAND<b></b></span><br><span class="hlwrap">DRAW IT<b></b></span>', stamp_big="7", stamp_small="max |z|")
SHORTS = [dict(title="Greatest value of |z| in one sketch", scenes=[0, 6], caption_hook="Don't expand it. Sketch it.")]
