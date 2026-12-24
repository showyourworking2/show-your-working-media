"""Differentiating polynomials: the power rule (CAL03)."""
from lib import graph, TICK, CROSS, hl, strike, num, frac

def L(n, t, c="wl"): return '<div class="%s">' % c + num(n) + '<span class="pen">' + t + '</span></div>'
def P(t, c="pen huge"): return '<div class="%s">%s</div>' % (c, t)
def head(t): return '<div class="mono" style="text-transform:none">%s</div>' % t
def big(t): return '<div class="big gap">' + hl(t) + '</div>'
def tag(t): return '<div class="tag gap">%s</div>' % t
def ans(t): return '<div class="answer">' + hl(t) + '</div>'
def res(t): return '<div class="res">' + TICK + '<span class="sm">' + t + '</span></div>'
def card(eq, t, c=""): return '<div class="card"><div class="eq %s">%s</div><div class="pen sm2">%s</div></div>' % (c, eq, t)
def wrong(t): return '<div class="mrow"><div class="wrong">' + CROSS + '<span class="pen">' + strike(t) + '</span></div></div>'
def right(t): return '<div class="mrow"><div class="right">' + TICK + '<span class="pen">' + t + '</span></div></div>'
def q(t): return '<div class="qbox"><span class="tag small">Exam-style</span><span class="qtext">' + t + '</span></div>'
MH = '<div class="mid mr">Mistakes that cost marks</div>'

ID = "CAL03"
TITLE = "Differentiating polynomials (power rule)"
FOOTER = "Differential calculus"

SCENES = []
SCENES.append(dict(padtop=150, beats=[
    "Differentiate this. y equals four root x, minus three over x squared.",
    "There's a root and a fraction, so a lot of students panic, or reach for first principles. Don't.",
    "Rewrite it as powers of x, and one rule does the whole thing. It's called the power rule, and it's the rule you'll use more than any other in calculus."],
  label="The hook", layout="center", els=[
  (0, "up",  head("Differentiate"), None, ""),
  (0, "pen", P("y = 4√x − 3/x²"), "four root x", ""),
  (1, "stamp", tag("Don't use first principles."), "Don't", ""),
  (2, "up",  big("d/dx (xⁿ) = nxⁿ⁻¹"), "one rule", ""),
  (2, "up",  '<div class="mono">The power rule</div>', "power rule", ""),]))
SCENES.append(dict(padtop=120, beats=[
    "Recall what first principles gives you for a few simple powers.",
    "The derivative of x squared is two x. The derivative of x cubed is three x squared. And the derivative of x to the four is four x cubed.",
    "See the pattern? The old power comes down to the front, and the new power is one less.",
    "That's the power rule. The derivative of x to the n is n times x to the n minus one. And it works for any real power: whole numbers, negatives and fractions."],
  label="The idea", layout="center", els=[
  (0, "up",  head("Results from first principles"), None, ""),
  (1, "pen", L(1, "x² → 2x"), "x squared is two x", ""),
  (1, "pen", L(2, "x³ → 3x²"), "x cubed is three x squared", ""),
  (1, "pen", L(3, "x⁴ → 4x³"), "x to the four", ""),
  (2, "up",  '<div class="sm gap">Power comes down to the front · new power is ' + hl('one less') + '</div>', "comes down", ""),
  (3, "up",  big("d/dx (xⁿ) = nxⁿ⁻¹"), "That's the power rule", ""),
  (3, "up",  '<div class="mono">any real n · whole, negative, fraction</div>', "any real power", ""),]))
SCENES.append(dict(padtop=90, beats=[
    "Three rules go with it.",
    "A number in front just stays there and multiplies. So five x cubed becomes five times three x squared, which is fifteen x squared.",
    "Sums and differences go term by term. Differentiate each piece on its own.",
    "And a constant on its own disappears. Its derivative is zero, because a flat line has a gradient of zero."],
  label="The rules", layout="cards", els=[
  (0, "up",  '<div class="mid">Three rules that go with it</div>', None, ""),
  (1, "card", card("5x³ → 15x²", "numbers in front stay and multiply"), None, ""),
  (2, "card", card("f ± g → f′ ± g′", "term by term", "pn"), None, ""),
  (3, "card", card("7 → 0", "a constant disappears", "mr"), None, ""),]))
SCENES.append(dict(padtop=110, beats=[
    "Now the notation. You'll see the derivative written two ways, and they mean exactly the same thing.",
    "If the curve is written y equals, we write d y d x. That's Leibniz notation. If it's written as a function, f of x, we write f dash of x.",
    "Here's the big idea. The derivative is itself a function. Put in any x, and it gives you the gradient of the curve at that point.",
    "For f of x equals x squared, f dash of x is two x. So at x equals three, the gradient is f dash of three, which is six. The tangent at the point three, nine has a gradient of six."],
  label="Notation", right=graph("g1", 600, 520, (-1, 5), (-2, 20), [(lambda x: x*x, "ink"), (lambda x: 6*x - 9, "maroon")], points=[(3, 9)]), right_beat=3, right_at="The tangent at the point", els=[
  (0, "up",  head("Two notations · same meaning"), None, ""),
  (1, "pen", L(1, "y = x² ⇒ dy/dx = 2x"), "d y d x", ""),
  (1, "pen", L(2, "f(x) = x² ⇒ f′(x) = 2x"), "f dash of x", ""),
  (2, "up",  '<div class="sm gap">The derivative is the ' + hl('gradient function') + '</div>', "itself a function", ""),
  (3, "pen", L(3, "f′(3) = 2(3) = 6"), "f dash of three", ""),
  (3, "up",  res("gradient of the tangent at (3, 9) is 6"), "The tangent at the point", ""),]))
SCENES.append(dict(padtop=120, beats=[
    "Example one. f of x equals two x to the four, minus five x cubed, plus x, minus seven. Find f dash of x, then the gradient at x equals negative one.",
    "Term by term. Two x to the four becomes two times four x cubed, which is eight x cubed.",
    "Negative five x cubed becomes negative fifteen x squared. x becomes one. And the seven disappears.",
    "So f dash of x equals eight x cubed, minus fifteen x squared, plus one.",
    "Now put in negative one. Eight times negative one cubed is negative eight. Minus fifteen times one is minus fifteen. Plus one. That's negative twenty two."],
  label="Example 1", els=[
  (0, "up",  head("Example 1"), None, ""),
  (0, "pen", P("f(x) = 2x⁴ − 5x³ + x − 7"), "two x to the four", ""),
  (1, "pen", L(1, "2x⁴ → 8x³"), "Term by term", ""),
  (2, "pen", L(2, "−5x³ → −15x² · x → 1 · −7 → 0"), "negative fifteen", ""),
  (3, "pen", L(3, "f′(x) = " + hl("8x³ − 15x² + 1")), "So f dash", ""),
  (4, "pen", L(4, "f′(−1) = 8(−1)³ − 15(−1)² + 1"), "Now put in", ""),
  (4, "stamp", ans("f′(−1) = −22"), "negative twenty two", ""),]))
SCENES.append(dict(padtop=110, beats=[
    "Example two has negative and fractional powers. y equals two over x cubed, plus nine times the cube root of x.",
    "Step one is always the same. Rewrite every term as a power of x. Two over x cubed is two x to the negative three. The cube root of x is x to the power of one third.",
    "Now the power rule. Two x to the negative three becomes two times negative three, x to the negative four. That's negative six x to the negative four.",
    "Nine x to the one third becomes nine times one third, x to the negative two thirds. That's three x to the negative two thirds.",
    "So d y d x equals negative six over x to the four, plus three over the cube root of x squared. Writing it back without negative powers is the neat way to finish."],
  label="Example 2", els=[
  (0, "up",  head("Example 2 · negative and fractional powers"), None, ""),
  (0, "pen", P("y = 2/x³ + 9∛x"), "two over x cubed", ""),
  (1, "pen", L(1, "y = 2x<sup>−3</sup> + 9x<sup>1/3</sup>"), "Rewrite every term", ""),
  (2, "pen", L(2, "2x<sup>−3</sup> → −6x<sup>−4</sup>"), "negative six x", ""),
  (3, "pen", L(3, "9x<sup>1/3</sup> → 3x<sup>−2/3</sup>"), "three x to the negative two thirds", ""),
  (4, "stamp", ans("dy/dx = −6/x⁴ + 3/∛(x²)"), "So d y d x", ""),]))
SCENES.append(dict(padtop=120, beats=[
    "Now back to the opening question. y equals four root x, minus three over x squared.",
    "Rewrite as powers. Four x to the one half, minus three x to the negative two.",
    "Four x to the one half becomes four times a half, x to the negative one half. That's two x to the negative one half.",
    "Negative three x to the negative two becomes negative three times negative two, x to the negative three. Negative times negative, so that's plus six x to the negative three.",
    "So d y d x equals two over root x, plus six over x cubed. No first principles. Just rewrite, then one rule."],
  label="Back to the hook", els=[
  (0, "up",  head("Back to the opening question"), None, ""),
  (0, "pen", P("y = 4√x − 3/x²"), "four root x", ""),
  (1, "pen", L(1, "y = 4x<sup>1/2</sup> − 3x<sup>−2</sup>"), "Rewrite as powers", ""),
  (2, "pen", L(2, "4x<sup>1/2</sup> → 2x<sup>−1/2</sup>"), "two x to the negative one half", ""),
  (3, "pen", L(3, "−3x<sup>−2</sup> → " + hl("+6x<sup>−3</sup>")), "plus six x", ""),
  (4, "stamp", ans("dy/dx = 2/√x + 6/x³"), "So d y d x", ""),]))
SCENES.append(dict(padtop=120, beats=[
    "Now, the mistakes that cost marks.",
    "Mistake one. Taking one off a negative power the wrong way. Students write the derivative of x to the negative two as negative two x to the negative one.",
    "Taking one away from negative two gives negative three, not negative one. So it's negative two x to the negative three.",
    "Mistake two. Differentiating each bracket of a product separately. For x plus three, times two x minus one, they write one times two, which is two.",
    "The power rule doesn't work on brackets multiplied together. Expand first. Two x squared, minus x, plus six x, minus three, which is two x squared, plus five x, minus three. Then the derivative is four x plus five."],
  label="Mistakes that cost marks", layout="mistakes", els=[
  (0, "up",  MH, None, ""),
  (1, "up",  '<div class="mono gap">Mistake 1 · negative powers</div>', None, ""),
  (1, "pen", wrong("x<sup>−2</sup> → −2x<sup>−1</sup>"), "Students write", ""),
  (2, "pen", right("x<sup>−2</sup> → −2x<sup>−3</sup>"), "So it's negative two", ""),
  (3, "up",  '<div class="mono gap">Mistake 2 · products</div>', None, ""),
  (3, "pen", wrong("(x + 3)(2x − 1) → (1)(2) = 2"), "they write one times two", ""),
  (4, "pen", right("expand: 2x² + 5x − 3, then 4x + 5"), "Expand first", ""),]))
SCENES.append(dict(padtop=0, beats=[
    "Here's an exam style question to finish. f of x equals x squared minus three x, all over root x. Find the gradient of the curve at x equals four.",
    "Pause the video and have a go first.",
    "Welcome back. There's a fraction, but you don't need a quotient rule. Split it, and divide each term by x to the one half.",
    "Dividing means subtracting the powers. x squared over x to the one half is x to the two minus a half, which is x to the three halves. Three x over x to the one half is three x to the one half. So f of x equals x to the three halves, minus three x to the one half.",
    "Power rule. f dash of x equals three halves x to the one half, minus three halves x to the negative one half.",
    "Now x equals four. Four to the one half is two, and four to the negative one half is one half.",
    "So f dash of four equals three halves times two, minus three halves times a half. That's three, minus three quarters, which is nine quarters.",
    "The gradient at x equals four is nine quarters, or two point two five."],
  label="Exam-style question", pause=1, els=[
  (0, "up",  q("f(x) = (x² − 3x)/√x. Find the gradient of the curve at x = 4."), None, ""),
  (2, "pen", L(1, "Split: divide each term by x<sup>1/2</sup>", "wl s"), "Split it", ""),
  (3, "up",  '<div class="mono" style="text-transform:none">xᵃ ÷ xᵇ = xᵃ⁻ᵇ · 2 − 1/2 = 3/2</div>', "subtracting the powers", ""),
  (3, "pen", L(2, "f(x) = x<sup>3/2</sup> − 3x<sup>1/2</sup>", "wl s"), "So f of x equals", ""),
  (4, "pen", L(3, "f′(x) = (3/2)x<sup>1/2</sup> − (3/2)x<sup>−1/2</sup>", "wl s"), "Power rule", ""),
  (5, "pen", L(4, "4<sup>1/2</sup> = 2, 4<sup>−1/2</sup> = 1/2", "wl s"), "Now x equals four", ""),
  (6, "pen", L(5, "f′(4) = (3/2)(2) − (3/2)(1/2) = 3 − 3/4", "wl s"), "So f dash of four", ""),
  (7, "stamp", ans("f′(4) = 9/4"), "nine quarters", ""),]))
SCENES.append(dict(padtop=150, beats=[
    "So, the power rule in one line. Bring the power down, then take one off it. Rewrite roots and fractions as powers first, expand any brackets, and go term by term.",
    "Next in the playlist is motion, where these derivatives turn into velocity and acceleration.",
    "And if you want more practice questions like these, the Show Your Working study guide for your course is linked below. See you in the next one."],
  label="Summary", layout="center", els=[
  (0, "up",  big("d/dx (xⁿ) = nxⁿ⁻¹"), None, ""),
  (0, "up",  '<div class="srow"><span class="eq">√x, 1/xⁿ</span><span class="sm">rewrite as powers first</span></div>', "Rewrite roots", ""),
  (0, "up",  '<div class="srow"><span class="eq pn">(…)(…)</span><span class="sm">expand before you differentiate</span></div>', "expand any brackets", ""),
  (0, "up",  '<div class="srow"><span class="eq mr">c → 0</span><span class="sm">term by term · constants vanish</span></div>', "term by term", ""),
  (1, "stamp", tag("Next up: Motion: displacement, velocity and acceleration →"), None, ""),]))

# --- packaging -------------------------------------------------------------
YT = dict(
    title="The Power Rule: Differentiate √x and 1/x² Easily",
    hook="How to differentiate using the power rule: d/dx of x to the n is nx to the n − 1. Rewrite roots and fractions as powers, then differentiate polynomials, negative powers and fractional powers term by term, in f′(x) and dy/dx notation.",
    chapters=["The exam question", "Where the power rule comes from", "Constants, sums and numbers in front",
              "dy/dx, f′(x) and the gradient function", "Example 1: a polynomial and its gradient",
              "Example 2: negative and fractional powers", "Back to the opening question",
              "Common mistakes that cost marks", "Exam-style question", "Summary"],
    covered=["The power rule d/dx (xⁿ) = nxⁿ⁻¹ for any real n",
             "Constant multiples, sums and differences, and why constants differentiate to zero",
             "Leibniz notation dy/dx and function notation f′(x)",
             "The derivative as the gradient function, and finding the gradient at a point",
             "Rewriting roots and fractions as powers before differentiating",
             "The negative-power and product mistakes that lose marks"],
    assumes="index laws and the idea of a gradient",
    problems=[(4, "Find f′(x) for f(x) = 2x⁴ − 5x³ + x − 7, then find f′(−1)."),
              (5, "Differentiate y = 2/x³ + 9∛x."),
              (6, "Differentiate y = 4√x − 3/x²."),
              (8, "f(x) = (x² − 3x)/√x. Find the gradient of the curve at x = 4.")],
    tags=["power rule", "power rule differentiation", "differentiating polynomials", "how to differentiate",
          "differentiate square root", "differentiate fractions", "negative powers derivative", "fractional powers derivative",
          "dy/dx", "f dash of x", "gradient function", "derivative rules"],
    hashtags=["maths", "calculus", "derivatives"],
)
THUMB = dict(title_a="POWER", title_b="RULE", pen="y = 4√x − 3/x²",
             head="NO <span class=\"hlwrap\">FIRST PRINCIPLES<b></b></span>",
             stamp_big="nxⁿ⁻¹", stamp_small="d/dx xⁿ")
# Shorts: hook + the scene that pays it off.
SHORTS = [dict(title="Differentiate a root and a fraction in one line", scenes=[0, 6],
               caption_hook="Don't use first principles. Rewrite it as powers.")]
