"""Partial fractions (SFG01)."""
from lib import graph, TICK, CROSS, hl, strike, frac, num

def L(n, t, c="wl"): return '<div class="%s">' % c + num(n) + '<span class="pen">' + t + '</span></div>'
def mono(t, c=""): return '<div class="mono %s">%s</div>' % (c, t)
def bad(t): return '<div class="mrow"><div class="wrong">' + CROSS + '<span class="pen" style="font-size:52px">' + strike(t) + '</span></div></div>'
def good(t): return '<div class="mrow"><div class="right">' + TICK + '<span class="pen" style="font-size:52px">' + t + '</span></div></div>'
def srow(a, b, c=""): return '<div class="srow"><span class="eq %s">%s</span><span class="sm">%s</span></div>' % (c, a, b)
def res(t, c="res"): return '<div class="%s">' % c + TICK + '<span class="sm">' + t + '</span></div>'
def fin(t): return '<div class="res s">' + TICK + '<span class="pen" style="font-size:50px">' + t + '</span></div>'
SIGN = "And if you want more practice questions like these, the Show Your Working study guide for your course is linked below. See you in the next one."

ID = "SFG01"
TITLE = "Partial fractions"
FOOTER = "Functions & algebra"

SCENES = []
SCENES.append(dict(padtop=130, beats=[
  "Five x minus one, over x squared minus x minus two. How would you integrate that?",
  "As one fraction, you're stuck. There's no rule that fits.",
  "But split it into two simple fractions, and each one takes a single line. That's partial fractions, and there's a quick way to find the numbers on top."],
  label="The hook", layout="center", els=[
  (0, "up", mono("Specialist · algebra"), None, ""),
  (0, "pen", '<div class="pen huge">' + frac("5x − 1", "x² − x − 2") + '</div>', "Five x", ""),
  (1, "up", '<div class="mid mr">One fraction? Stuck.</div>', "stuck", ""),
  (2, "stamp", '<div class="tag gap">Split it.</div>', "split it", ""),]))
SCENES.append(dict(padtop=60, beats=[
  "You already know how to do this backwards.",
  "Three over x minus two, plus two over x plus one. To add them, you use a common denominator.",
  "The top becomes three lots of x plus one, plus two lots of x minus two. That's five x minus one.",
  "Partial fractions is that same addition, in reverse. We start with the single fraction, and find the pieces it came from."],
  label="The idea", els=[
  (0, "up", mono("Adding fractions, in reverse"), None, ""),
  (1, "pen", L(1, frac("3", "x − 2") + ' + ' + frac("2", "x + 1")), "Three over", ""),
  (2, "pen", L(2, '= ' + frac("3(x + 1) + 2(x − 2)", "(x − 2)(x + 1)")), "The top becomes", ""),
  (2, "pen", L(3, '= ' + frac("5x − 1", "(x − 2)(x + 1)")), "five x minus one", ""),
  (3, "up", res("Partial fractions goes from line 3 back to line 1"), "in reverse", ""),]))
SCENES.append(dict(padtop=40, beats=[
  "First, factorise the bottom. The factors tell you which pieces to write down.",
  "For each different linear factor, you write one constant over that factor.",
  "For a repeated factor, like x plus two squared, you need two pieces. One over x plus two, and one over x plus two, squared.",
  "And for a quadratic that won't factorise, like x squared plus one, the top has to be linear. B x plus C.",
  "All of this works when the top has a lower degree than the bottom. If it doesn't, divide first."],
  label="Choosing the pieces", els=[
  (0, "up", mono("Factorise the bottom, then choose"), None, ""),
  (1, "pen", L(1, 'linear (x − 2): &nbsp;' + frac("A", "x − 2")), "one constant", ""),
  (2, "pen", L(2, 'repeated (x + 2)²: &nbsp;' + frac("A", "x + 2") + ' + ' + frac("B", "(x + 2)²")), "two pieces", ""),
  (3, "pen", L(3, 'quadratic (x² + 1): &nbsp;' + frac("Bx + C", "x² + 1")), "has to be linear", ""),
  (4, "up", res("Top degree must be lower. If not, divide first."), "lower degree", ""),]))
SCENES.append(dict(padtop=30, beats=[
  "Back to the opening question. The bottom factorises to x minus two, times x plus one.",
  "Two different factors, so we write A over x minus two, plus B over x plus one.",
  "Multiply both sides by the whole bottom. Five x minus one equals A times x plus one, plus B times x minus two.",
  "Now the quick part. This is true for every x, so choose an x that makes a bracket zero.",
  "Let x equal two. The B term disappears, and nine equals three A. So A is three.",
  "Let x equal negative one. The A term disappears, and negative six equals negative three B. So B is two.",
  "Three over x minus two, plus two over x plus one. Done!"],
  label="Example 1", els=[
  (0, "pen", L(1, frac("5x − 1", "x² − x − 2") + ' = ' + frac("5x − 1", "(x − 2)(x + 1)"), "wl s"), "The bottom factorises", ""),
  (1, "pen", L(2, '= ' + frac("A", "x − 2") + ' + ' + frac("B", "x + 1"), "wl s"), "A over", ""),
  (2, "pen", L(3, '5x − 1 = A(x + 1) + B(x − 2)', "wl s"), "Five x minus one equals", ""),
  (4, "pen", L(4, 'x = 2: &nbsp;9 = 3A ⇒ A = 3', "wl s"), "nine equals", ""),
  (5, "pen", L(5, 'x = −1: &nbsp;−6 = −3B ⇒ B = 2', "wl s"), "negative six", ""),
  (6, "pen", fin(frac("3", "x − 2") + ' + ' + frac("2", "x + 1")), "Three over", ""),]))
SCENES.append(dict(padtop=20, beats=[
  "Next, a repeated factor. Three x squared plus three x plus three, over x minus one, times x plus two, squared.",
  "That needs three pieces. A over x minus one, B over x plus two, and C over x plus two, squared.",
  "Multiply through by the bottom. A gets x plus two, squared. B gets x minus one, times x plus two. And C gets just x minus one.",
  "Let x equal one. Nine equals nine A, so A is one.",
  "Let x equal negative two. Nine equals negative three C, so C is negative three.",
  "No value of x gives B by itself. So compare the x squared terms. Three equals A plus B, so B is two.",
  "So the answer is one over x minus one, plus two over x plus two, minus three over x plus two, squared."],
  label="Example 2 · repeated factor", els=[
  (0, "pen", L(1, frac("3x² + 3x + 3", "(x − 1)(x + 2)²"), "wl s"), "Three x squared", ""),
  (1, "pen", L(2, '= ' + frac("A", "x − 1") + ' + ' + frac("B", "x + 2") + ' + ' + frac("C", "(x + 2)²"), "wl s"), "A over", ""),
  (2, "pen", '<div class="wl s">' + num(3) + '<span class="pen" style="font-size:42px;white-space:nowrap">3x² + 3x + 3 = A(x + 2)² + B(x − 1)(x + 2) + C(x − 1)</span></div>', "Multiply through", ""),
  (3, "pen", L(4, 'x = 1: &nbsp;9 = 9A ⇒ A = 1', "wl s"), "Nine equals", ""),
  (4, "pen", L(5, 'x = −2: &nbsp;9 = −3C ⇒ C = −3', "wl s"), "Nine equals", ""),
  (5, "pen", L(6, 'x² terms: &nbsp;3 = A + B ⇒ B = 2', "wl s"), "Three equals", ""),
  (6, "pen", fin(frac("1", "x − 1") + ' + ' + frac("2", "x + 2") + ' − ' + frac("3", "(x + 2)²")), "one over", ""),]))
SCENES.append(dict(padtop=20, beats=[
  "Now a quadratic factor. Three x squared plus two x minus one, over x minus one, times x squared plus one.",
  "x squared plus one has no real factors, so its top is B x plus C.",
  "Multiply through. A gets x squared plus one, and B x plus C gets x minus one.",
  "Let x equal one. Four equals two A, so A is two.",
  "Compare the x squared terms. Three equals A plus B, so B is one.",
  "Compare the constants. Negative one equals A minus C, so C is three.",
  "So the answer is two over x minus one, plus x plus three, over x squared plus one."],
  label="Example 3 · quadratic factor", els=[
  (0, "pen", L(1, frac("3x² + 2x − 1", "(x − 1)(x² + 1)") + ' = ' + '<span class="ink"></span>' + frac("A", "x − 1") + ' + ' + frac("Bx + C", "x² + 1"), "wl s"), "Three x squared", ""),
  (2, "pen", '<div class="wl s">' + num(2) + '<span class="pen" style="font-size:46px;white-space:nowrap">3x² + 2x − 1 = A(x² + 1) + (Bx + C)(x − 1)</span></div>', "Multiply through", ""),
  (3, "pen", L(3, 'x = 1: &nbsp;4 = 2A ⇒ A = 2', "wl s"), "Four equals", ""),
  (4, "pen", L(4, 'x² terms: &nbsp;3 = A + B ⇒ B = 1', "wl s"), "Three equals", ""),
  (5, "pen", L(5, 'constants: &nbsp;−1 = A − C ⇒ C = 3', "wl s"), "Negative one", ""),
  (6, "pen", fin(frac("2", "x − 1") + ' + ' + frac("x + 3", "x² + 1")), "two over", ""),]))
SCENES.append(dict(padtop=0, beats=[
  "Now, the mistakes that cost marks.",
  "Mistake one. Using only one piece for a repeated factor.",
  "x plus two, squared, needs both. One over x plus two, and one over x plus two, squared.",
  "Mistake two. Splitting straight away when the top's degree is not lower than the bottom's.",
  "x squared plus one, over x squared minus one, has equal degrees. Divide first. It's one, plus two over x squared minus one. Then split what's left."],
  label="Mistakes that cost marks", layout="mistakes", els=[
  (0, "up", '<div class="mid mr">Mistakes that cost marks</div>', None, ""),
  (1, "up", mono("Mistake 1 · repeated factor", "gap"), None, ""),
  (1, "pen", bad('(x + 2)² ⇒ ' + frac("B", "(x + 2)²") + ' only'), "only one piece", ""),
  (2, "pen", good(frac("A", "x + 2") + ' + ' + frac("B", "(x + 2)²")), "needs both", ""),
  (3, "up", mono("Mistake 2 · not dividing first", "gap"), None, ""),
  (3, "pen", bad(frac("x² + 1", "x² − 1") + ' = ' + frac("A", "x − 1") + ' + ' + frac("B", "x + 1")), "Splitting straight away", ""),
  (4, "pen", good(frac("x² + 1", "x² − 1") + ' = 1 + ' + frac("2", "x² − 1")), "Divide first", ""),]))
SCENES.append(dict(padtop=0, beats=[
  "Here's an exam style question. Find the exact value of the integral, from three to four, of x plus seven, over x squared minus x minus two.",
  "Pause the video and have a go first.",
  "Welcome back. The bottom is x minus two, times x plus one, so x plus seven equals A times x plus one, plus B times x minus two.",
  "Let x equal two. Nine equals three A, so A is three. Let x equal negative one. Six equals negative three B, so B is negative two.",
  "Now each piece integrates to a log. Three log of x minus two, take away two log of x plus one, from three to four.",
  "At four, that's three log two, minus two log five. At three, it's three log one, which is zero, minus two log four.",
  "Subtract. Three log two, plus two log four, minus two log five. That's log eight, plus log sixteen, minus log twenty five.",
  "As one log, that's log of one hundred and twenty eight over twenty five."],
  label="Exam-style question", pause=1, els=[
  (0, "up", '<div class="qbox"><span class="tag small">Exam-style</span><span class="qtext">Find the exact value of ∫₃⁴ (x + 7)/(x² − x − 2) dx.</span></div>', None, ""),
  (2, "pen", L(1, 'x + 7 = A(x + 1) + B(x − 2)', "wl s"), "x plus seven equals", ""),
  (3, "pen", L(2, 'x = 2: A = 3 &nbsp;&nbsp; x = −1: B = −2', "wl s"), "Nine equals", ""),
  (4, "pen", L(3, '[ 3 ln|x − 2| − 2 ln|x + 1| ]₃⁴', "wl s"), "Three log", ""),
  (5, "pen", '<div class="wl s">' + num(4) + '<span class="pen" style="white-space:nowrap">(3 ln 2 − 2 ln 5) − (0 − 2 ln 4)</span></div>', "At four", ""),
  (6, "pen", L(5, '= ln 8 + ln 16 − ln 25', "wl s"), "log eight", ""),
  (7, "pen", fin('ln ' + frac("128", "25")), "As one log", ""),]))
SCENES.append(dict(padtop=100, beats=[
  "So, partial fractions in three steps. Factorise the bottom. Write one piece for each factor, with an extra piece for a repeat. Then choose x values that make brackets zero, and compare coefficients for anything left.",
  "Next up is graphing rational functions, where the bottom of the fraction tells you where the graph breaks.",
  SIGN],
  label="Summary", layout="center", els=[
  (0, "up", srow("1. Factorise", "the bottom"), "Factorise", ""),
  (0, "up", srow("2. Pieces", "one per factor, extra for a repeat", "pn"), "Write one piece", ""),
  (0, "up", srow("3. Substitute", "zero a bracket, then compare", "mr"), "Then choose", ""),
  (1, "stamp", '<div class="tag gap">Next up: Rational functions →</div>', None, ""),]))

YT = dict(title="Partial Fractions: The Quick Way to Find A and B",
  hook="How to do partial fractions step by step: linear factors, repeated factors and irreducible quadratic factors, finding A and B by substitution, then using partial fractions to integrate.",
  chapters=["Can you integrate this?", "Where partial fractions come from", "Choosing the pieces", "Example 1: linear factors", "Example 2: repeated factor",
            "Example 3: quadratic factor", "Common mistakes that cost marks", "Exam-style integral", "Summary"],
  covered=["Splitting a rational function into partial fractions", "Finding the constants by substituting x values", "Comparing coefficients for repeated and quadratic factors",
           "Dividing first when the fraction is improper", "Integrating with partial fractions to get logs"],
  assumes="factorising quadratics (and basic log integrals for the last question)",
  problems=[(3, "Write (5x − 1)/(x² − x − 2) in partial fractions."), (4, "Write (3x² + 3x + 3)/((x − 1)(x + 2)²) in partial fractions."),
            (5, "Write (3x² + 2x − 1)/((x − 1)(x² + 1)) in partial fractions."), (7, "Find the exact value of the integral of (x + 7)/(x² − x − 2) from 3 to 4.")],
  tags=["partial fractions", "partial fraction decomposition", "how to do partial fractions", "partial fractions repeated factors", "partial fractions quadratic factor",
        "integration by partial fractions", "specialist maths", "maths extension 2", "a level maths"],
  hashtags=["maths", "partialfractions", "calculus"])
THUMB = dict(title_a="PARTIAL ", title_b="FRACTIONS", pen="(5x − 1)/(x² − x − 2)", head='STUCK?<br><span class="hlwrap">SPLIT IT<b></b></span>', stamp_big="A, B", stamp_small="x = 2")
SHORTS = [dict(title="Find A and B in one line each #maths", scenes=[0, 3], caption_hook="Stuck integrating this? Split it.")]
