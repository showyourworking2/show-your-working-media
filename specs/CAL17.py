"""Antidifferentiation and finding f(x) from f'(x) (CAL17)."""
import math, re
from lib import graph, TICK, CROSS, hl, strike, frac, num

ID = "CAL17"
TITLE = "Antidifferentiation and finding f(x) from f′(x)"
FOOTER = "Differential calculus"

SCENES = []
SCENES.append(dict(padtop=150, beats=[
    "Quick one. The gradient function is six x squared, minus two x, and the curve passes through the point one, five. Find f of x.",
    "Lots of students reverse it to two x cubed, minus x squared, and stop. It looks complete. It isn't. That's one curve out of infinitely many.",
    "Add one constant and one fact, and you get the exact curve. Then we'll use it on polynomials, roots, fractions, and a curve with a minimum."],
  label="The hook", layout="center", els=[
  (0, "up",  '<div class="mono">Exam favourite · find f(x)</div>', None, ""),
  (0, "pen", '<div class="pen huge">f′(x) = 6x² − 2x · through (1, 5)</div>', "six x squared, minus two x", ""),
  (1, "pen", '<div class="pen mr big2">' + strike('f(x) = 2x³ − x²') + '</div>', "two x cubed, minus x squared", ""),
  (1, "stamp", '<div class="tag">One curve of infinitely many.</div>', "infinitely many", ""),
  (2, "up",  '<div class="big gap">One ' + hl('constant') + ' and one fact</div>', "one constant and one fact", ""),
  (2, "up",  '<div class="mono">Polynomials · roots · fractions · a minimum</div>', "polynomials", ""),]))

SCENES.append(dict(padtop=100, beats=[
    "Antidifferentiation is differentiation in reverse. You're given the gradient function, and you find the function it came from.",
    "Differentiating x to the n gives n x to the n minus one. So to reverse it, add one to the power, then divide by the new power.",
    "And always add a constant, c. Differentiate x squared plus two, or x squared minus two, and both give two x. So antidifferentiating two x gives a whole family of curves.",
    "To find c, you need one more fact, like a point the curve passes through."],
  label="The idea", right=graph("g1", 620, 560, (-3, 3), (-4, 8),
      [(lambda x: x ** 2 - 2, "blue"), (lambda x: x ** 2, "ink"), (lambda x: x ** 2 + 2, "maroon")]),
  right_beat=2, right_at="And always add a constant", els=[
  (0, "up",  '<div class="mono">Differentiation in reverse</div>', None, ""),
  (1, "pen", '<div class="wl">' + num(1) + '<span class="pen">xⁿ → xⁿ⁺¹/(n + 1)</span></div>', "add one to the power", ""),
  (2, "pen", '<div class="wl">' + num(2) + '<span class="pen">f′(x) = 2x ⇒ f(x) = x² ' + hl('+ c') + '</span></div>', "always add a constant", ""),
  (3, "up",  '<div class="mono">A point on the curve finds c</div>', "one more fact", ""),]))

SCENES.append(dict(padtop=100, beats=[
    "A few rules make this quick.",
    "It works term by term. Each term is reversed separately, and a constant k becomes k x.",
    "Rewrite roots and fractions as powers first. Square root of x is x to the half. One over x squared is x to the negative two.",
    "The rule fails for x to the negative one. That one needs a different tool, later in the course.",
    "And you can always check. Differentiate your answer, and you should get the gradient function back."],
  label="The rules", layout="center", els=[
  (0, "up",  '<div class="mono">Four quick rules</div>', None, ""),
  (1, "pen", '<div class="wl">' + num(1) + '<span class="pen">term by term · k → kx</span></div>', "term by term", ""),
  (2, "pen", '<div class="wl">' + num(2) + '<span class="pen">√x = x^(1/2) · 1/x² = x^(−2)</span></div>', "Rewrite roots and fractions", ""),
  (3, "up",  '<div class="sm">n = −1 fails · a different tool later</div>', "negative one", ""),
  (4, "pen", '<div class="wl">' + num(3) + '<span class="pen">' + hl('check: differentiate back') + '</span></div>', "you can always check", ""),]))

SCENES.append(dict(padtop=60, beats=[
    "Example one. A curve has gradient function three x squared, minus four x, plus five, and passes through the point two, nine. Find its equation.",
    "Reverse each term. Three x squared becomes x cubed. Minus four x becomes minus two x squared. Five becomes five x. And add c.",
    "So f of x is x cubed, minus two x squared, plus five x, plus c.",
    "Now use the point. f of two equals nine. Eight, minus eight, plus ten, plus c, equals nine. So ten plus c is nine, and c is negative one.",
    "So f of x is x cubed, minus two x squared, plus five x, minus one."],
  label="Example 1", els=[
  (0, "up",  '<div class="mono">Example 1 · a polynomial</div>', None, ""),
  (0, "pen", '<div class="pen huge">f′(x) = 3x² − 4x + 5 · f(2) = 9</div>', "three x squared, minus four x, plus five", ""),
  (1, "pen", '<div class="wl">' + num(1) + '<span class="pen">f(x) = x³ − 2x² + 5x + c</span></div>', "Reverse each term", ""),
  (3, "pen", '<div class="wl">' + num(2) + '<span class="pen">f(2) = 8 − 8 + 10 + c = 9 ⇒ c = −1</span></div>', "Now use the point", ""),
  (4, "up",  '<div class="res">' + TICK + '<span class="sm">f(x) = <b>x³ − 2x² + 5x − 1</b></span></div>', "minus one", ""),]))

SCENES.append(dict(padtop=60, beats=[
    "Example two. Given f dash of x is six root x, plus two over x squared, and f of one is five, find f of x.",
    "Rewrite as powers. Six x to the half, plus two x to the negative two.",
    "Reverse the first term. Add one to the half to get three halves, then divide by three halves. Six divided by three halves is four. So four x to the three halves.",
    "Reverse the second. Negative two, plus one, is negative one. Divide by negative one, so two becomes negative two. That's minus two x to the negative one, which is minus two over x.",
    "So f of x is four x to the three halves, minus two over x, plus c. f of one is four minus two plus c, equals five, so c is three."],
  label="Example 2", els=[
  (0, "up",  '<div class="mono">Example 2 · roots and fractions</div>', None, ""),
  (0, "pen", '<div class="pen huge">f′(x) = 6√x + 2/x² · f(1) = 5</div>', "six root x, plus two over x squared", ""),
  (1, "pen", '<div class="wl">' + num(1) + '<span class="pen">f′(x) = 6x^(1/2) + 2x^(−2)</span></div>', "Rewrite as powers", ""),
  (2, "pen", '<div class="wl">' + num(2) + '<span class="pen">6x^(1/2) → 4x^(3/2)</span></div>', "Reverse the first term", ""),
  (3, "pen", '<div class="wl">' + num(3) + '<span class="pen">2x^(−2) → −2x^(−1) = −2/x</span></div>', "Reverse the second", ""),
  (4, "up",  '<div class="res">' + TICK + '<span class="sm">f(x) = <b>4x^(3/2) − 2/x + 3</b></span></div>', "c is three", ""),]))

SCENES.append(dict(padtop=60, beats=[
    "Example three. A curve has gradient two x minus six, and a minimum value of one. Find its equation.",
    "Reverse the gradient. y equals x squared, minus six x, plus c.",
    "A minimum is a stationary point, where the gradient is zero. Two x minus six equals zero, so x is three.",
    "The minimum value is one, so y is one when x is three. Nine, minus eighteen, plus c, equals one. So c is ten.",
    "The curve is y equals x squared, minus six x, plus ten."],
  label="Example 3", right=graph("g3", 600, 540, (-0.5, 6.5), (-1, 12),
      [(lambda x: x ** 2 - 6 * x + 10, "ink")], points=[(3, 1), (0, 10)]),
  right_beat=4, right_at="The curve is y equals", els=[
  (0, "up",  '<div class="mono">Example 3 · a minimum value</div>', None, ""),
  (0, "pen", '<div class="pen huge">dy/dx = 2x − 6 · min value 1</div>', "gradient two x minus six", ""),
  (1, "pen", '<div class="wl">' + num(1) + '<span class="pen">y = x² − 6x + c</span></div>', "Reverse the gradient", ""),
  (2, "pen", '<div class="wl">' + num(2) + '<span class="pen">2x − 6 = 0 ⇒ x = 3</span></div>', "stationary point", ""),
  (3, "pen", '<div class="wl">' + num(3) + '<span class="pen">9 − 18 + c = 1 ⇒ c = 10</span></div>', "The minimum value is one", ""),
  (4, "up",  '<div class="res">' + TICK + '<span class="sm">y = <b>x² − 6x + 10</b></span></div>', "plus ten", ""),]))

SCENES.append(dict(padtop=100, padtop_v=0, beats=[
    "Now back to the opening question. f dash of x is six x squared, minus two x, and f of one is five.",
    "Reverse each term. Six x squared becomes two x cubed. Minus two x becomes minus x squared. Add c.",
    "f of one is two, minus one, plus c, which equals five. So c is four.",
    "So f of x is two x cubed, minus x squared, plus four. The constant is what made it the right curve, and the point is what fixed it."],
  label="Back to the hook", right=graph("g4", 600, 540, (-1.3, 1.8), (-3, 13),
      [(lambda x: 2 * x ** 3 - x ** 2 + 4, "ink")], points=[(1, 5), (0, 4)]),
  right_beat=3, right_at="So f of x is", els=[
  (0, "pen", '<div class="pen huge">f′(x) = 6x² − 2x · f(1) = 5</div>', "six x squared, minus two x", ""),
  (1, "pen", '<div class="wl">' + num(1) + '<span class="pen">f(x) = 2x³ − x² + c</span></div>', "Reverse each term", ""),
  (2, "pen", '<div class="wl">' + num(2) + '<span class="pen">f(1) = 2 − 1 + c = 5 ⇒ c = 4</span></div>', "f of one is two", ""),
  (3, "up",  '<div class="res">' + TICK + '<span class="sm">f(x) = <b>2x³ − x² + 4</b></span></div>', "plus four", ""),]))

SCENES.append(dict(padtop=120, beats=[
    "Now, the mistakes that cost marks.",
    "Mistake one. Forgetting the constant. Students write f of x equals two x cubed, minus x squared, and stop.",
    "Always add c, then use the given point to find it.",
    "Mistake two. Substituting the point into the gradient function. Students put x equals one into six x squared, minus two x.",
    "The point is on the curve, not on the gradient. Substitute into f of x, the antiderivative, to find c."],
  label="Mistakes that cost marks", layout="mistakes", els=[
  (0, "up",  '<div class="mid mr">Mistakes that cost marks</div>', None, ""),
  (1, "up",  '<div class="mono gap">Mistake 1 · no constant</div>', None, ""),
  (1, "pen", '<div class="mrow"><div class="wrong">' + CROSS + '<span class="pen">' + strike('f(x) = 2x³ − x²') + '</span></div></div>', "Forgetting the constant", ""),
  (2, "pen", '<div class="mrow"><div class="right">' + TICK + '<span class="pen">f(x) = 2x³ − x² + c, then find c</span></div></div>', "Always add c", ""),
  (3, "up",  '<div class="mono gap">Mistake 2 · the wrong function</div>', None, ""),
  (3, "pen", '<div class="mrow"><div class="wrong">' + CROSS + '<span class="pen">' + strike('f′(1) = 5') + '</span></div></div>', "into the gradient function", ""),
  (4, "pen", '<div class="mrow"><div class="right">' + TICK + '<span class="pen">f(1) = 5</span></div></div>', "Substitute into f of x", ""),]))

SCENES.append(dict(padtop=0, beats=[
    "To finish, an exam style question. The gradient of a curve is x plus one, times three x minus one. The curve passes through the point two, thirteen. Find the equation of the curve.",
    "Pause the video and have a go first.",
    "Welcome back. You can't reverse a product directly, so expand first. x plus one, times three x minus one, is three x squared, plus two x, minus one.",
    "Reverse each term. y equals x cubed, plus x squared, minus x, plus c.",
    "Use the point. Eight, plus four, minus two, plus c, equals thirteen. That's ten plus c, so c is three.",
    "So the curve is y equals x cubed, plus x squared, minus x, plus three. Differentiate to check. Three x squared, plus two x, minus one. It matches."],
  label="Exam-style question", pause=1, els=[
  (0, "up",  '<div class="qbox"><span class="tag small">Exam-style</span><span class="qtext">dy/dx = (x + 1)(3x − 1) and the curve passes through (2, 13). Find the equation of the curve.</span></div>', None, ""),
  (2, "pen", '<div class="wl s">' + num(1) + '<span class="pen">dy/dx = 3x² + 2x − 1</span></div>', "expand first", ""),
  (3, "pen", '<div class="wl s">' + num(2) + '<span class="pen">y = x³ + x² − x + c</span></div>', "Reverse each term", ""),
  (4, "pen", '<div class="wl s">' + num(3) + '<span class="pen">8 + 4 − 2 + c = 13 ⇒ c = 3</span></div>', "Use the point", ""),
  (5, "pen", '<div class="wl s">' + num(4) + '<span class="pen ans">' + hl('y = x³ + x² − x + 3') + '</span></div>', "So the curve is", ""),]))

SCENES.append(dict(padtop=150, beats=[
    "So, antidifferentiation. Add one to the power, divide by the new power, and always add c.",
    "Use a point on the curve to find c, substituting into f of x, not f dash. Rewrite roots and fractions as powers first, and check by differentiating.",
    "Next in the playlist is antiderivatives of exponentials and trig functions.",
    "And if you want more practice questions like these, the Show Your Working study guide for your course is linked below. See you in the next one."],
  label="Summary", layout="center", els=[
  (0, "up",  '<div class="big">' + hl('xⁿ → xⁿ⁺¹/(n + 1) + c') + '</div>', None, ""),
  (1, "up",  '<div class="srow"><span class="eq">f(1) = 5</span><span class="sm">sub into f, not f′</span></div>', "not f dash", ""),
  (1, "up",  '<div class="srow"><span class="eq pn">√x, 1/x²</span><span class="sm">rewrite as powers</span></div>', "as powers first", ""),
  (1, "up",  '<div class="srow"><span class="eq mr">Check</span><span class="sm">differentiate back</span></div>', "check by differentiating", ""),
  (2, "stamp", '<div class="tag gap">Next up: Antiderivatives of exponentials and trig →</div>', None, ""),]))

# --- packaging -------------------------------------------------------------
YT = dict(
    title="Antidifferentiation: Finding f(x) from f'(x)",
    hook="How to antidifferentiate: the reverse power rule, why you must add +c, and how to find f(x) from f'(x) using a point on the curve. Worked examples with polynomials, square roots and fractions (x^(1/2), 1/x^2), and a curve with a minimum value, plus the exam trap with f'(x) = 6x^2 - 2x.",
    chapters=["The missing constant trap", "Differentiation in reverse", "Four quick rules",
              "Example 1: a polynomial", "Example 2: roots and fractions", "Example 3: a curve with a minimum",
              "Back to the hook: f′(x) = 6x² − 2x", "Common mistakes that cost marks", "Exam-style expand then reverse", "Summary"],
    covered=["Antidifferentiation as the reverse of differentiation",
             "The reverse power rule",
             "Why every antiderivative needs a constant c",
             "Families of curves",
             "Finding c from a point on the curve",
             "Antiderivatives of roots and fractions",
             "Using a minimum value to find c"],
    assumes="the power rule for differentiation and stationary points",
    problems=[(0, "Given f′(x) = 6x² − 2x and f(1) = 5, find f(x)."),
              (3, "Given f′(x) = 3x² − 4x + 5 and f(2) = 9, find f(x)."),
              (4, "Given f′(x) = 6√x + 2/x² and f(1) = 5, find f(x)."),
              (5, "A curve has gradient 2x − 6 and a minimum value of 1. Find its equation."),
              (8, "dy/dx = (x + 1)(3x − 1) and the curve passes through (2, 13). Find the equation of the curve.")],
    tags=["antidifferentiation", "antiderivative", "finding f(x) from f'(x)", "reverse power rule", "plus c constant of integration",
          "find the equation of a curve from its gradient", "antiderivative of root x", "maths methods calculus", "family of curves", "indefinite integral basics"],
    hashtags=["maths", "calculus", "antiderivative"],
)
THUMB = dict(title_a="ANTI-", title_b="DIFFERENTIATION", pen="f′(x) = 6x² − 2x",
             head="DON'T FORGET <span class=\"hlwrap\">+c<b></b></span>",
             stamp_big="+ c", stamp_small="find f(x)")
SHORTS = [dict(title="f′(x) = 6x² − 2x: why '2x³ − x²' loses marks", scenes=[0, 6],
               caption_hook="You're missing the one thing that fixes the curve.")]
