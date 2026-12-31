"""Solving exponential equations (same base) (EXP02)."""
from math import sin, cos, pi, log, log2, exp, sqrt
from lib import graph, argand, circ, TICK, CROSS, hl, strike, frac, num

ID = "EXP02"
TITLE = "Exponential equations"
FOOTER = "Exponentials & logs"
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


def pw(b, p): return b + "<sup>" + p + "</sup>"

SCENES = []
SCENES.append(dict(padtop=110, label="The hook", layout="center", beats=[
  "Four to the power of x equals eight. What's x?",
  "It's not two. Four squared is sixteen. It's not one either. So it's somewhere in between, and you haven't got a calculator.",
  "You don't need one. You don't need logs either. You need to notice that four and eight are secretly powers of the same number."], els=[
  (0, "up", mono("Algebra · exponential equations"), None, ""),
  (0, "pen", P(pw("4", "x") + " = 8"), "Four to the power", ""),
  (1, "up", '<div class="mid gap">4¹ = 4, &nbsp;4² = 16</div>', "Four squared is", ""),
  (2, "stamp", '<div class="tag gap">4 and 8 are both powers of 2</div>', "secretly powers", ""),]))
SCENES.append(dict(padtop=70, label="The idea", beats=[
  "Here's the rule. If b to the m equals b to the n, then m equals n. Same base, so the powers must match.",
  "That works for any positive base that isn't one, because an exponential graph never hits the same height twice.",
  "So the job is to write both sides with the same base. Then drop the bases, and solve what's left.",
  "To do that quickly, know your powers. Two, four, eight, sixteen, thirty two, sixty four. Three, nine, twenty seven, eighty one. Five, twenty five, one twenty five.",
  "And two more index facts help. One over b to the n is b to the negative n. The square root of b is b to the half."], els=[
  (0, "pen", '<div class="pen big2">' + hl(pw("b", "m") + " = " + pw("b", "n") + " ⇒ m = n") + '</div>', "If b to the m", ""),
  (1, "up", '<div class="sm">b &gt; 0, b ≠ 1</div>', "any positive base", ""),
  (3, "pen", L(1, "2: &nbsp;4, 8, 16, 32, 64"), "Two, four, eight", ""),
  (3, "pen", L(2, "3: &nbsp;9, 27, 81 &nbsp;&nbsp; 5: &nbsp;25, 125"), "Three, nine", ""),
  (4, "pen", L(3, "1/" + pw("b", "n") + " = " + pw("b", "−n") + ", &nbsp;&nbsp;√b = " + pw("b", "1/2")), "One over b", ""),]))
SCENES.append(dict(padtop=80, label="Example 1 · same base", beats=[
  "Example one. Nine to the x equals twenty seven to the x minus one.",
  "Nine is three squared. Twenty seven is three cubed. So the base is three.",
  "A power of a power, so multiply. On the left, three to the two x. On the right, three times the whole bracket. Three to the three x minus three.",
  "Same base, so match the powers. Two x equals three x minus three. So x is three.",
  "Check it. Nine cubed is seven hundred and twenty nine. Twenty seven squared is seven hundred and twenty nine. Good."], els=[
  (0, "pen", P(pw("9", "x") + " = " + pw("27", "x − 1"), "pen big2"), "Nine to the x", ""),
  (1, "pen", L(1, "(3²)<sup>x</sup> = (3³)<sup>x − 1</sup>"), "So the base", ""),
  (2, "pen", L(2, pw("3", "2x") + " = " + pw("3", "3x − 3")), "Three to the three x", ""),
  (3, "pen", L(3, "2x = 3x − 3"), "Two x equals", ""),
  (3, "up", res("<b>x = 3</b>"), "So x is three", ""),
  (4, "up", '<div class="sm gap">Check: 9³ = 729 = 27²</div>', "Nine cubed", ""),]))
SCENES.append(dict(padtop=80, label="Example 2 · fractions and roots", beats=[
  "Example two. One quarter to the x equals eight root two.",
  "Everything here is a power of two. One quarter is two to the negative two.",
  "Eight is two cubed, and root two is two to the half. Multiply them, and you add the powers. Three and a half, or seven over two.",
  "So two to the negative two x equals two to the seven over two.",
  "Negative two x is seven over two. Divide by negative two. x is negative seven over four."], els=[
  (0, "pen", P("(1/4)<sup>x</sup> = 8√2", "pen big2"), "One quarter to", ""),
  (1, "pen", L(1, "1/4 = " + pw("2", "−2")), "One quarter is two", ""),
  (2, "pen", L(2, "8√2 = 2³ × " + pw("2", "1/2") + " = " + pw("2", "7/2")), "Eight is two", ""),
  (3, "pen", L(3, pw("2", "−2x") + " = " + pw("2", "7/2") + " ⇒ −2x = 7/2"), "So two to the", ""),
  (4, "up", res("<b>x = −7/4</b>"), "x is negative seven", ""),]))
SCENES.append(dict(padtop=70, label="Example 3 · a hidden quadratic", beats=[
  "Example three. Nine to the x, minus four times three to the x, plus three, equals zero.",
  "Three terms, so you can't just match powers. But nine to the x is three to the x, squared.",
  "So let u be three to the x. Now it's u squared minus four u plus three equals zero. A quadratic.",
  "Factorise. u minus one, times u minus three. So u is one, or u is three.",
  "Don't stop there. You want x. Three to the x is one, so x is zero. Three to the x is three, so x is one."], els=[
  (0, "pen", P(pw("9", "x") + " − 4 × " + pw("3", "x") + " + 3 = 0", "pen big2"), "Nine to the x, minus", ""),
  (1, "pen", L(1, pw("9", "x") + " = (" + pw("3", "x") + ")²"), "But nine to the x", ""),
  (2, "pen", L(2, hl("u = " + pw("3", "x")) + ": &nbsp;u² − 4u + 3 = 0"), "So let u be", ""),
  (3, "pen", L(3, "(u − 1)(u − 3) = 0 ⇒ u = 1 or 3"), "u minus one", ""),
  (4, "pen", L(4, pw("3", "x") + " = 1 &nbsp;or&nbsp; " + pw("3", "x") + " = 3"), "Three to the x is one", ""),
  (4, "up", res("<b>x = 0 or x = 1</b>"), "so x is one", ""),]))
SCENES.append(dict(padtop=80, label="Example 4 · take out the common factor", beats=[
  "Example four. Two to the x plus two, plus two to the x, equals forty.",
  "The powers are added on, so split them up. Two to the x plus two is two squared times two to the x. That's four lots of two to the x.",
  "Four lots, plus one more lot, is five lots of two to the x.",
  "So five times two to the x is forty, and two to the x is eight. Two cubed. x is three."], els=[
  (0, "pen", P(pw("2", "x + 2") + " + " + pw("2", "x") + " = 40", "pen big2"), "Two to the x plus two", ""),
  (1, "pen", L(1, "4 × " + pw("2", "x") + " + " + pw("2", "x") + " = 40"), "That's four lots", ""),
  (2, "pen", L(2, "5 × " + pw("2", "x") + " = 40"), "is five lots", ""),
  (3, "pen", L(3, pw("2", "x") + " = 8 = 2³"), "and two to the x is eight", ""),
  (3, "up", res("<b>x = 3</b>"), "x is three", ""),]))
SCENES.append(dict(padtop=80, label="Back to the hook", beats=[
  "Back to four to the x equals eight. Four is two squared. Eight is two cubed.",
  "So two to the two x equals two to the three.",
  "Same base, so match the powers. Two x is three. x is three over two.",
  "Does that make sense? A power of three over two means square root, then cube. The square root of four is two, and two cubed is eight. It works."], els=[
  (0, "pen", P(pw("4", "x") + " = 8", "pen big2"), "four to the x", ""),
  (0, "pen", L(1, "4 = 2², &nbsp;8 = 2³"), "Four is two squared", ""),
  (1, "pen", L(2, pw("2", "2x") + " = " + pw("2", "3")), "So two to the", ""),
  (2, "pen", L(3, "2x = 3"), "Two x is", ""),
  (2, "up", res("<b>x = 3/2</b>"), "x is three over", ""),
  (3, "up", '<div class="sm gap">Check: ' + pw("4", "3/2") + ' = (√4)³ = 8</div>', "The square root of four", ""),]))
SCENES.append(dict(padtop=80, label="Mistakes that cost marks", layout="mistakes", beats=[
  "Now, the mistakes that cost marks.",
  "Mistake one. Matching powers across a plus sign. For two to the x plus two cubed equals two to the five, students write x plus three equals five.",
  "You can only drop the bases when each side is a single power. Here, two to the x is thirty two minus eight. Twenty four. That isn't a power of two, so you'd need logs.",
  "Mistake two. Accepting a negative. A quadratic gives you two to the x equals negative four, and students write x equals negative two.",
  "Two to a power is never negative. Two to the negative two is a quarter. So that one has no solution. Reject it, and check the other root."], els=[
  (0, "up", '<div class="mid mr">Mistakes that cost marks</div>', None, ""),
  (1, "up", '<div class="mono gap" style="text-transform:none">MISTAKE 1 · ' + pw("2", "x") + ' + 2³ = 2⁵</div>', None, ""),
  (1, "pen", bad("x + 3 = 5"), "students write", ""),
  (2, "pen", good(pw("2", "x") + " = 32 − 8 = 24"), "Here, two to the x", ""),
  (3, "up", '<div class="mono gap" style="text-transform:none">MISTAKE 2 · ' + pw("2", "x") + ' = −4</div>', None, ""),
  (3, "pen", bad("x = −2"), "students write", ""),
  (4, "pen", good("no solution, since " + pw("2", "x") + " &gt; 0"), "So that one has", ""),]))
SCENES.append(dict(padtop=0, label="Exam-style question", pause=1, beats=[
  "Here's an exam style question. Part a. Solve four to the x, minus two to the x plus one, minus eight, equals zero. Part b. Solve these together. Two to the x times four to the y is thirty two. Three to the x minus y is nine.",
  "Pause the video and have a go first.",
  "Welcome back. Part a. Four to the x is two to the x, squared. Two to the x plus one is two lots of two to the x. So let u be two to the x.",
  "u squared minus two u minus eight is zero. That's u minus four, times u plus two.",
  "u is four, or negative two. Two to the x can't be negative, so reject that one. Two to the x is four, so x is two.",
  "Part b. Four to the y is two to the two y. So x plus two y equals five.",
  "Nine is three squared. So x minus y equals two.",
  "Subtract them. Three y is three, so y is one, and x is three."], els=[
  (0, "up", exam("(a) Solve " + pw("4", "x") + " − " + pw("2", "x + 1") + " − 8 = 0. &nbsp;(b) Solve " + pw("2", "x") + " × " + pw("4", "y") + " = 32 and " + pw("3", "x − y") + " = 9."), None, ""),
  (2, "pen", L(1, "u = " + pw("2", "x") + ": &nbsp;u² − 2u − 8 = 0", "wl s"), "So let u be", ""),
  (3, "pen", L(2, "(u − 4)(u + 2) = 0", "wl s"), "That's u minus", ""),
  (4, "up", res("(a) " + pw("2", "x") + " = 4 ⇒ x = 2 &nbsp;(reject −2)", "res s"), "Two to the x is four", ""),
  (5, "pen", L(3, pw("2", "x + 2y") + " = 2⁵ ⇒ x + 2y = 5", "wl s"), "So x plus two y", ""),
  (6, "pen", L(4, pw("3", "x − y") + " = 3² ⇒ x − y = 2", "wl s"), "So x minus y", ""),
  (7, "up", res("(b) x = 3, y = 1", "res s"), "Three y is", ""),]))
SCENES.append(dict(padtop=130, label="Summary", layout="center", beats=[
  "So, write both sides with the same base, and match the powers. If there are three terms, look for a hidden quadratic. If powers are added, split them and take out the common factor. And reject anything that makes an exponential zero or negative.",
  "Next up is logarithms, for when the bases won't match.",
  SIGN], els=[
  (0, "up", '<div class="big">' + hl("Same base, same power") + '</div>', None, ""),
  (0, "up", srow("3 terms", "let u = " + pw("b", "x")), "If there are three", ""),
  (0, "up", srow(pw("b", "x + 2"), "= b² × " + pw("b", "x"), "pn"), "If powers are", ""),
  (0, "up", srow(pw("b", "x") + " ≤ 0", "no solution", "mr"), "And reject", ""),
  (1, "stamp", '<div class="tag gap">Next up: Log laws →</div>', None, ""),]))

YT = dict(title="Exponential Equations: Solve 4ˣ = 8 Without a Calculator",
    hook="How to solve exponential equations by writing both sides with the same base, including fractions and roots, hidden quadratics, and equations where you take out a common power.",
    chapters=["What power of 4 gives 8?", "Same base, same power", "Example 1: 9ˣ = 27ˣ⁻¹", "Example 2: fractions and roots", "Example 3: a hidden quadratic", "Example 4: taking out a common power",
              "Back to 4ˣ = 8", "Common mistakes that cost marks", "Exam-style question", "Summary"],
    covered=["Writing both sides with the same base", "Negative and fractional powers", "Exponential equations that are quadratics", "Taking out a common power", "Rejecting solutions that can't exist"],
    assumes="index laws and factorising quadratics",
    problems=[(2, "Solve 9ˣ = 27ˣ⁻¹."), (3, "Solve (1/4)ˣ = 8√2."), (4, "Solve 9ˣ − 4 × 3ˣ + 3 = 0."), (5, "Solve 2ˣ⁺² + 2ˣ = 40."), (6, "Solve 4ˣ = 8."), (8, "Solve 4ˣ − 2ˣ⁺¹ − 8 = 0.")],
    tags=["exponential equations", "solving exponential equations", "same base", "index equations", "hidden quadratic", "index laws", "maths methods", "maths without a calculator"],
    hashtags=["maths", "algebra", "mathsmethods"])
THUMB = dict(title_a="EXPONENTIAL", title_b="EQUATIONS", pen="4ˣ = 8",
    head='SAME BASE,<br><span class="hlwrap">SAME POWER<b></b></span>', stamp_big="3/2", stamp_small="no logs")
SHORTS = [dict(title="4 to what power is 8?", scenes=[0, 6], caption_hook="No calculator. No logs. What's x?")]
