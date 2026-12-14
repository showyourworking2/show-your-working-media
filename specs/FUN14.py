"""Circles and semicircles (FUN14)."""
import math
from lib import graph, TICK, CROSS, hl, strike, frac, num

ID = "FUN14"
TITLE = "Circles and semicircles"
FOOTER = "Functions & algebra"

def _rt(v, s=1):
    """s·√v, or None (a gap) outside the domain. Tiny negatives from rounding count as 0."""
    return s * math.sqrt(max(v, 0.0)) if v > -1e-9 else None

def circ(h, k, r, col):
    return [(lambda x: k + _rt(r*r - (x - h)**2) if _rt(r*r - (x - h)**2) is not None else None, col),
            (lambda x: k - _rt(r*r - (x - h)**2) if _rt(r*r - (x - h)**2) is not None else None, col)]

SCENES = []
SCENES.append(dict(padtop=150, beats=["Here's one that looks scary. Find the centre and radius of the circle x squared, plus y squared, minus six x, plus four y, minus twelve, equals zero.", "Most students guess the radius is twelve, or get the signs of the centre backwards.", "There's a quick method that turns this into a circle you can read straight off. By the end of this video, it'll take you under a minute."],
  label="The hook", layout="center", els=[
  (0, "up",  '<div class="mono">Circles · centre and radius</div>', None, ""),
  (0, "up",  '<div class="mid">Find the centre and radius of</div>', "centre and radius", ""),
  (0, "pen", '<div class="pen huge">x² + y² − 6x + 4y − 12 = 0</div>', "x squared, plus y squared", ""),
  (1, "pen", '<div class="pen mr">' + strike('r = 12?') + '</div>', "radius is twelve", ""),
  (2, "up",  '<div class="big gap">' + hl('read it straight off') + '</div>', "read straight off", ""),]))
SCENES.append(dict(padtop=120, beats=["Start with what a circle is. Every point on it is the same distance, r, from the centre.", "Put the centre at h, k. For any point x, y on the circle, the across distance is x minus h, and the up distance is y minus k.", "Pythagoras says across squared plus up squared equals the distance squared. So x minus h, all squared, plus y minus k, all squared, equals r squared.", "That's the centre radius form of a circle. And if the centre is the origin, it's just x squared plus y squared equals r squared."],
  label="The idea", layout="center", els=[
  (0, "up",  '<div class="mono">Where the equation comes from</div>', None, ""),
  (0, "up",  '<div class="mid">every point is distance r from the centre</div>', "same distance", ""),
  (1, "up",  '<div class="sm">centre (h, k) · across = x − h · up = y − k</div>', "Put the centre", ""),
  (2, "pen", '<div class="pen huge">' + hl('(x − h)² + (y − k)² = r²') + '</div>', "Pythagoras says", ""),
  (3, "up",  '<div class="mono gap">centre radius form</div>', "centre radius form", ""),
  (3, "pen", '<div class="pen mid">centre (0, 0): x² + y² = r²</div>', "centre is the origin", ""),]))
SCENES.append(dict(padtop=80, beats=["Let's read one off. x plus one, all squared, plus y minus four, all squared, equals nine.", "The form has minus signs inside, so flip the signs you see. x plus one means h is negative one. y minus four means k is positive four. The centre is negative one, four.", "And nine is r squared, so the radius is the square root of nine, which is three.", "Now the other way. Write the equation of the circle with centre two, negative five, and radius four.", "Put the numbers in. x minus two, all squared, plus y minus negative five, which is y plus five, all squared, equals four squared, which is sixteen."],
  label="Example 1: reading the centre and radius", right=graph("g1", 540, 540, (-6, 4), (-1, 9), circ(-1, 4, 3, "blue"), points=[(-1, 4)]), right_beat=2, right_at="radius is the square root", els=[
  (0, "up",  '<div class="mono">Example 1 · read it off</div>', None, ""),
  (0, "pen", '<div class="pen huge">(x + 1)² + (y − 4)² = 9</div>', "read one off", ""),
  (1, "pen", '<div class="wl">' + num(1) + '<span class="pen">centre: ' + hl('(−1, 4)') + ' &nbsp;(flip the signs)</span></div>', "flip the signs", ""),
  (2, "pen", '<div class="wl">' + num(2) + '<span class="pen">r² = 9 ⇒ ' + hl('r = 3') + '</span></div>', "r squared", ""),
  (3, "up",  '<div class="sm gap">Centre (2, −5), radius 4:</div>', "Now the other way", ""),
  (4, "pen", '<div class="wl">' + num(3) + '<span class="pen">(x − 2)² + (y + 5)² = 16</span></div>', "Put the numbers in", ""),]))
SCENES.append(dict(padtop=40, beats=["Back to the hook. x squared, plus y squared, minus six x, plus four y, minus twelve, equals zero.", "Group the x terms together and the y terms together, and move the twelve across.", "Now complete the square on each. Half of negative six is negative three, and negative three squared is nine. Half of four is two, and two squared is four.", "Add nine and four to both sides, so the equation stays balanced. The right side is twelve plus nine plus four, which is twenty five.", "Each bracket is now a perfect square. x minus three, all squared, plus y plus two, all squared, equals twenty five.", "So the centre is three, negative two, and the radius is the square root of twenty five, which is five."],
  label="Example 2: completing the square", right=graph("g2", 540, 540, (-3, 9), (-8, 4), circ(3, -2, 5, "ink"), points=[(3, -2)]), right_beat=5, right_at="So the centre", els=[
  (0, "up",  '<div class="mono">Example 2 · back to the hook</div>', None, ""),
  (0, "pen", '<div class="pen mid">x² + y² − 6x + 4y − 12 = 0</div>', "Back to the hook", ""),
  (1, "pen", '<div class="wl">' + num(1) + '<span class="pen">(x² − 6x) + (y² + 4y) = 12</span></div>', "Group the x terms", ""),
  (2, "up",  '<div class="mono">(−6 ÷ 2)² = 9 &nbsp;·&nbsp; (4 ÷ 2)² = 4</div>', "complete the square", ""),
  (3, "pen", '<div class="wl">' + num(2) + '<span class="pen">(x² − 6x + 9) + (y² + 4y + 4) = 12 + 9 + 4</span></div>', "Add nine and four", ""),
  (4, "pen", '<div class="wl">' + num(3) + '<span class="pen">(x − 3)² + (y + 2)² = 25</span></div>', "perfect square", ""),
  (5, "stamp", '<div class="answer">' + hl('centre (3, −2), r = 5') + '</div>', "So the centre", ""),]))
SCENES.append(dict(padtop=70, beats=["Now, a full circle isn't a function. A vertical line through it cuts it twice.", "But solve x squared plus y squared equals nine for y, and you get y equals plus or minus the square root of nine minus x squared. Take just one sign, and you get half a circle.", "The plus sign gives the top half. y equals the square root of nine minus x squared. That's a function.", "The minus sign gives the bottom half. Both have domain negative three to three. The top half has range zero to three, and the bottom half has range negative three to zero."],
  label="Semicircles", layout="cards", els=[
  (0, "up",  '<div class="mid">Semicircles are functions</div>', None, ""),
  (0, "card", '<div class="card"><div class="eq mr">x² + y² = 9</div>' + graph("g3", 470, 330, (-5, 5), (-3.29, 3.29), circ(0, 0, 3, "maroon")) + '<div class="pen sm2 mr">not a function</div></div>', None, ""),
  (2, "card", '<div class="card"><div class="eq">y = √(9 − x²)</div>' + graph("g4", 470, 330, (-5, 5), (-3.29, 3.29), [circ(0, 0, 3, "ink")[0]]) + '<div class="pen sm2">domain [−3, 3] · range [0, 3]</div></div>', None, ""),
  (3, "card", '<div class="card"><div class="eq pn">y = −√(9 − x²)</div>' + graph("g5", 470, 330, (-5, 5), (-3.29, 3.29), [circ(0, 0, 3, "blue")[1]]) + '<div class="pen sm2">domain [−3, 3] · range [−3, 0]</div></div>', None, ""),
  (1, "up",  '<div class="sm">y = ± √(9 − x²)</div>', "plus or minus", ""),]))
SCENES.append(dict(padtop=60, beats=["Let's try a shifted one. y equals the square root of nine minus x minus one, all squared, plus two.", "The square root part is the top half of a circle with radius three, centred at x equals one. Then the plus two lifts it up two. So the centre is one, two.", "For the domain, the circle runs three either side of the centre. One minus three is negative two, and one plus three is four. So x goes from negative two to four.", "For the range, it's the top half, so it starts at the centre's height, two, and goes up by the radius, three. So y goes from two to five."],
  label="Example 3: a shifted semicircle", right=graph("g6", 560, 520, (-4, 6), (-1.1, 8.1), [circ(1, 2, 3, "blue")[0]], points=[(1, 2), (-2, 2), (4, 2), (1, 5)]), right_beat=1, right_at="So the centre", els=[
  (0, "up",  '<div class="mono">Example 3 · a shifted semicircle</div>', None, ""),
  (0, "pen", '<div class="pen huge">y = √(9 − (x − 1)²) + 2</div>', "shifted one", ""),
  (1, "pen", '<div class="wl">' + num(1) + '<span class="pen">top half · centre (1, 2) · r = 3</span></div>', "top half", ""),
  (2, "pen", '<div class="wl">' + num(2) + '<span class="pen">domain: 1 − 3 to 1 + 3 ⇒ ' + hl('−2 ≤ x ≤ 4') + '</span></div>', "For the domain", ""),
  (3, "pen", '<div class="wl">' + num(3) + '<span class="pen">range: 2 to 2 + 3 ⇒ ' + hl('2 ≤ y ≤ 5') + '</span></div>', "For the range", ""),]))
SCENES.append(dict(padtop=110, beats=["Now, the mistakes that cost marks.", "Mistake one. Reading x minus three, all squared, plus y plus two, all squared, equals twenty five, and saying the radius is twenty five.", "Twenty five is r squared, not r. Always take the square root. The radius is five.", "Mistake two. Reading the centre with the signs as you see them, and writing negative three, two.", "The form has minus signs built in. x minus three means h is three, and y plus two means k is negative two. The centre is three, negative two."],
  label="Mistakes that cost marks", layout="mistakes", els=[
  (0, "up",  '<div class="mid mr">Mistakes that cost marks</div>', None, ""),
  (1, "up",  '<div class="mono gap">Mistake 1 · forgetting the square root</div>', None, ""),
  (1, "pen", '<div class="mrow"><div class="wrong">' + CROSS + '<span class="pen">' + strike('r = 25') + '</span></div></div>', "the radius is twenty five", ""),
  (2, "pen", '<div class="mrow"><div class="right">' + TICK + '<span class="pen">r² = 25 ⇒ r = 5</span></div></div>', "Always take the square root", ""),
  (3, "up",  '<div class="mono gap">Mistake 2 · centre signs</div>', None, ""),
  (3, "pen", '<div class="mrow"><div class="wrong">' + CROSS + '<span class="pen">' + strike('centre (−3, 2)') + '</span></div></div>', "writing negative three, two", ""),
  (4, "pen", '<div class="mrow"><div class="right">' + TICK + '<span class="pen">centre (3, −2)</span></div></div>', "The centre is three", ""),]))
SCENES.append(dict(padtop=0, beats=["Here's an exam style question to finish. Find the centre and radius of x squared, plus y squared, plus eight x, minus two y, equals eight. Then show that the point zero, four, lies on the circle.", "Pause the video and have a go first.", "Welcome back. Group the x terms and the y terms. x squared plus eight x, plus, y squared minus two y, equals eight.", "Complete the square. Half of eight is four, and four squared is sixteen. Half of negative two is negative one, and negative one squared is one. Add sixteen and one to both sides.", "So x plus four, all squared, plus y minus one, all squared, equals eight plus sixteen plus one, which is twenty five.", "The centre is negative four, one, and the radius is five.", "Now check the point zero, four. Zero plus four, all squared, is sixteen. Four minus one, all squared, is nine. Sixteen plus nine is twenty five. It satisfies the equation, so the point is on the circle."],
  label="Exam-style question", right=graph("g7", 500, 500, (-10, 2), (-5, 7), circ(-4, 1, 5, "blue"), points=[(-4, 1), (0, 4)]), right_beat=6, right_at="check the point", pause=1, els=[
  (0, "up",  '<div class="qbox"><span class="tag small">Exam-style</span><span class="qtext">Find the centre and radius of x² + y² + 8x − 2y = 8. Show that (0, 4) lies on the circle.</span></div>', None, ""),
  (2, "pen", '<div class="wl s">' + num(1) + '<span class="pen">(x² + 8x) + (y² − 2y) = 8</span></div>', "Group the x terms", ""),
  (3, "pen", '<div class="wl s">' + num(2) + '<span class="pen">(x² + 8x + 16) + (y² − 2y + 1) = 8 + 16 + 1</span></div>', "Add sixteen and one", ""),
  (4, "pen", '<div class="wl s">' + num(3) + '<span class="pen">(x + 4)² + (y − 1)² = 25</span></div>', "twenty five", ""),
  (5, "pen", '<div class="wl s">' + num(4) + '<span class="pen">' + hl('centre (−4, 1), r = 5') + '</span></div>', "The centre is", ""),
  (6, "up",  '<div class="res s">' + TICK + '<span class="sm">(0 + 4)² + (4 − 1)² = 16 + 9 = 25 → on the circle</span></div>', "Sixteen plus nine", ""),]))
SCENES.append(dict(padtop=170, beats=["So, in one line. A circle is x minus h, all squared, plus y minus k, all squared, equals r squared. Flip the signs for the centre, square root for the radius. If it's expanded, complete the square. And a semicircle is plus or minus a square root.", "Next in the playlist is power functions and hyperbolas, including graphs that have asymptotes.", "And if you want more practice questions like these, the Show Your Working study guide for your course is linked below. See you in the next one."],
  label="Summary", layout="center", els=[
  (0, "up",  '<div class="big">' + hl('(x − h)² + (y − k)² = r²') + '</div>', None, ""),
  (0, "up",  '<div class="srow"><span class="eq">Centre</span><span class="sm">(h, k): flip the signs</span></div>', "Flip the signs", ""),
  (0, "up",  '<div class="srow"><span class="eq pn">Radius</span><span class="sm">r = √(right-hand side)</span></div>', "square root for the radius", ""),
  (0, "up",  '<div class="srow"><span class="eq mr">Semicircle</span><span class="sm">y = k ± √(r² − (x − h)²)</span></div>', "semicircle", ""),
  (1, "stamp", '<div class="tag gap">Next up: Power functions and hyperbolas →</div>', None, ""),]))

# --- packaging -------------------------------------------------------------
YT = dict(
    title="Equation of a Circle: Centre and Radius in 1 Minute",
    hook="How to find the centre and radius of a circle from its equation, (x − h)² + (y − k)² = r², including completing the square when the equation is expanded. Plus semicircles as functions, with their domain and range.",
    chapters=["The circle question", "Where the circle equation comes from", "Example 1: reading the centre and radius",
              "Example 2: completing the square", "Semicircles", "Example 3: a shifted semicircle",
              "Common mistakes that cost marks", "Exam-style circle question", "Summary"],
    covered=["The centre radius form (x − h)² + (y − k)² = r² from Pythagoras",
             "Reading the centre and radius, and writing the equation from them",
             "Completing the square to find the centre and radius",
             "Semicircles y = ±√(r² − x²) as functions, with domain and range",
             "Checking whether a point lies on a circle"],
    assumes="completing the square",
    problems=[(2, "Find the centre and radius of (x + 1)² + (y − 4)² = 9."),
              (3, "Find the centre and radius of x² + y² − 6x + 4y − 12 = 0."),
              (5, "Find the domain and range of y = √(9 − (x − 1)²) + 2."),
              (7, "Find the centre and radius of x² + y² + 8x − 2y = 8, and show (0, 4) lies on it.")],
    tags=["equation of a circle", "centre and radius of a circle", "circle completing the square", "semicircles",
          "circles and semicircles", "(x-h)^2+(y-k)^2=r^2", "semicircle domain and range", "circle equation", "find centre and radius"],
    hashtags=["maths", "circles", "completingthesquare"],
)
THUMB = dict(title_a="CIRCLE", title_b="EQUATIONS", pen="x² + y² − 6x + 4y = 12",
             head="<span class=\"strike\">r = 12<b></b></span><br><span class=\"hlwrap\">r = 5<b></b></span>",
             stamp_big="r²", stamp_small="centre")
SHORTS = [dict(title="Centre and radius in under a minute", scenes=[0, 3], caption_hook="The radius isn't 12. Here's the trick.")]
