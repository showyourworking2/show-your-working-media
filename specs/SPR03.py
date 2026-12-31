"""Proving inequalities (and induction with inequalities) (SPR03)."""
from lib import graph, argand, circ, TICK, CROSS, hl, strike, frac, num

ID = "SPR03"
TITLE = "Proving inequalities"
FOOTER = "Proof & logic"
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
SCENES.append(dict(padtop=110, label="The hook", layout="center", beats=[
  "Pick any positive number. Add its reciprocal. Can you ever get less than two?",
  "Try one. You get two. Try a half. You get two and a half. Try ten. You get ten point one. It never drops below two.",
  "But testing numbers isn't a proof. To prove it for every positive number, you need one fact you already know. A square is never negative."], els=[
  (0, "up", mono("Proof · inequalities"), None, ""),
  (0, "pen", P("x + " + frac("1", "x") + " ≥ 2 &nbsp;?"), "Add its reciprocal", ""),
  (1, "up", '<div class="sm gap">x = 1: 2 &nbsp;&nbsp; x = 1/2: 2.5 &nbsp;&nbsp; x = 10: 10.1</div>', "Try one", ""),
  (2, "stamp", '<div class="tag gap">A square is never negative.</div>', "A square is never", ""),]))
SCENES.append(dict(padtop=80, label="The idea", beats=[
  "Take any real numbers a and b. a minus b, all squared, is at least zero. Always.",
  "Expand it. a squared, minus two a b, plus b squared, is at least zero.",
  "Move the middle term. a squared plus b squared is at least two a b. That's a brand new inequality, and we got it for free.",
  "So here's the method. To prove that the left side is at least the right side, look at left minus right.",
  "Then show it's a square, or a sum of squares, or a square over something positive. And it's exactly equal when the square is zero, so here, when a equals b."], els=[
  (0, "pen", L(1, "(a − b)² ≥ 0"), "a minus b", ""),
  (1, "pen", L(2, "a² − 2ab + b² ≥ 0"), "a squared, minus", ""),
  (2, "pen", L(3, hl("a² + b² ≥ 2ab")), "a squared plus", ""),
  (3, "up", '<div class="mid gap">LHS − RHS ≥ 0</div>', "look at left", ""),
  (4, "up", '<div class="sm">Make it a square. Equal when the square is 0.</div>', "show it's a square", ""),]))
SCENES.append(dict(padtop=70, label="Example 1 · three variables", beats=[
  "Example one. Prove that a squared plus b squared plus c squared is at least a b plus b c plus c a, for all real a, b and c.",
  "Use the result we just found, three times. Once for each pair.",
  "a squared plus b squared is at least two a b. b squared plus c squared is at least two b c. c squared plus a squared is at least two c a.",
  "Add all three. On the left, every square turns up twice. So two lots of the squares is at least two lots of the products.",
  "Halve both sides, and it's proved. It's equal when all three numbers are the same."], els=[
  (0, "pen", '<div class="pen">Prove a² + b² + c² ≥ ab + bc + ca</div>', "a squared plus", ""),
  (2, "pen", L(1, "a² + b² ≥ 2ab", "wl s"), "a squared plus b squared is", ""),
  (2, "pen", L(2, "b² + c² ≥ 2bc", "wl s"), "b squared plus c squared", ""),
  (2, "pen", L(3, "c² + a² ≥ 2ca", "wl s"), "c squared plus a squared", ""),
  (3, "pen", L(4, "add: 2(a² + b² + c²) ≥ 2(ab + bc + ca)", "wl s"), "So two lots", ""),
  (4, "up", res("a² + b² + c² ≥ ab + bc + ca"), "it's proved", ""),
  (4, "up", '<div class="sm gap">Equal when a = b = c.</div>', "It's equal when", ""),]))
SCENES.append(dict(padtop=10, label="Example 2 · AM–GM", beats=[
  "Example two is a famous one. For a and b not negative, the average is at least the square root of the product. It's called the A M G M inequality. Arithmetic mean, geometric mean.",
  "This time, square something with roots in it. Root a minus root b, all squared, is at least zero.",
  "Expand. a, minus two root a b, plus b, is at least zero.",
  "Move the root across and halve. a plus b over two is at least root a b. Equal when a equals b.",
  "It's handy for finding minimums without calculus. Take four x plus nine over x, with x positive.",
  "Double both sides of A M G M. The sum is at least two times the square root of the product. The product is thirty six, because the x cancels. So the sum is at least twelve.",
  "And it does reach twelve, when the two terms are equal. Four x equals nine over x, so x is three over two."], els=[
  (0, "pen", '<div class="pen">' + frac("a + b", "2") + ' ≥ √(ab), &nbsp;a, b ≥ 0</div>', "the average is", ""),
  (1, "pen", L(1, "(√a − √b)² ≥ 0", "wl s"), "Root a minus", ""),
  (2, "pen", L(2, "a − 2√(ab) + b ≥ 0", "wl s"), "a, minus two", ""),
  (3, "up", res("(a + b)/2 ≥ √(ab), equal when a = b", "res s"), "a plus b over two", ""),
  (4, "pen", '<div class="pen gap">4x + ' + frac("9", "x") + ', &nbsp;x &gt; 0</div>', "Take four x", ""),
  (5, "pen", L(3, "≥ 2√(4x × 9/x) = 2√36 = " + hl("12"), "wl s"), "The sum is at least", ""),
  (6, "up", res("minimum 12, at x = 3/2", "res s"), "And it does reach", ""),]))
SCENES.append(dict(padtop=30, label="Example 3 · induction", beats=[
  "Example three uses induction. Prove that two to the n is greater than n squared, for every integer n from five up.",
  "Base case. When n is five, two to the five is thirty two, and five squared is twenty five. True.",
  "Assume it's true for n equals k, where k is at least five. So two to the k is greater than k squared.",
  "Now n equals k plus one. Two to the k plus one is two times two to the k, which is greater than two k squared, using the assumption.",
  "We need that to beat k plus one, all squared. So look at the difference. Two k squared, minus k plus one, all squared, is k squared minus two k minus one.",
  "Complete the square. It's k minus one, all squared, minus two. k is at least five, so that's at least sixteen minus two. Fourteen, which is positive.",
  "So two to the k plus one is greater than two k squared, which is greater than k plus one, all squared. True for k means true for k plus one. By induction, it's true for all n from five up."], els=[
  (0, "pen", '<div class="pen">2<sup>n</sup> &gt; n², &nbsp;n ≥ 5</div>', "two to the n", ""),
  (1, "pen", L(1, "n = 5: &nbsp;32 &gt; 25 ✓".replace(" ✓", ", true"), "wl s"), "When n is five", ""),
  (2, "pen", L(2, "assume 2<sup>k</sup> &gt; k², &nbsp;k ≥ 5", "wl s"), "Assume it's true", ""),
  (3, "pen", L(3, "2<sup>k+1</sup> = 2 × 2<sup>k</sup> &gt; 2k²", "wl s"), "Two to the k plus one is two times", ""),
  (4, "pen", L(4, "2k² − (k + 1)² = k² − 2k − 1", "wl s"), "Two k squared, minus", ""),
  (5, "pen", L(5, "= (k − 1)² − 2 ≥ 14 &gt; " + "0", "wl s"), "It's k minus one", ""),
  (6, "up", res("2<sup>k+1</sup> &gt; 2k² &gt; (k + 1)², true by induction"), "So two to the k plus one", ""),]))
SCENES.append(dict(padtop=80, label="Back to the hook", beats=[
  "Back to x plus one over x, for x positive. Look at left minus right. x plus one over x, minus two.",
  "Put it over a common denominator. x squared, plus one, minus two x, all over x.",
  "The top is a perfect square. x minus one, all squared.",
  "The top is never negative. The bottom is positive. So the whole thing is at least zero.",
  "So x plus one over x is at least two, for every positive x. And it's equal only when x is one. Now it's a proof."],
  right=graph("g1", 520, 440, (-0.4, 4.5), (-0.6, 5.2), [(lambda x: x + 1 / x if x > 0.05 else None, "blue"), (lambda x: 2 if x >= 0 else None, "maroon")], points=[(1, 2)], labels=[(1, "1")]), right_beat=4, right_at="So x plus one over", els=[
  (0, "pen", L(1, "x + " + frac("1", "x") + " − 2", "wl s"), "x plus one over x, minus", ""),
  (1, "pen", L(2, "= " + frac("x² − 2x + 1", "x"), "wl s"), "x squared, plus one", ""),
  (2, "pen", L(3, "= " + hl(frac("(x − 1)²", "x")), "wl s"), "x minus one, all", ""),
  (3, "pen", L(4, "≥ 0, since x &gt; 0", "wl s"), "So the whole", ""),
  (4, "up", res("x + 1/x ≥ 2, equal at x = 1"), "it's equal only", ""),]))
SCENES.append(dict(padtop=80, label="Mistakes that cost marks", layout="mistakes", beats=[
  "Now, the mistakes that cost marks.",
  "Mistake one. Starting from the thing you're trying to prove. Students write x plus one over x is at least two, rearrange it, land on something true, and stop.",
  "That's backwards. You've assumed the answer. Start from something you know is true, or from left minus right, and finish on the result.",
  "Mistake two. Forgetting the condition. Students say x plus one over x is at least two for all x that aren't zero.",
  "Try x equals negative one. You get negative two. Dividing by x only keeps the sign when x is positive, so write that down."], els=[
  (0, "up", '<div class="mid mr">Mistakes that cost marks</div>', None, ""),
  (1, "up", mono("Mistake 1 · assuming the answer", "mono gap"), None, ""),
  (1, "pen", bad("x + 1/x ≥ 2 ⇒ … ⇒ (x − 1)² ≥ 0"), "Students write", ""),
  (2, "pen", good("(x − 1)² ≥ 0 ⇒ … ⇒ x + 1/x ≥ 2 &nbsp;(x &gt; 0)"), "Start from something", ""),
  (3, "up", mono("Mistake 2 · the condition", "mono gap"), None, ""),
  (3, "pen", bad("true for all x ≠ 0"), "for all x that", ""),
  (4, "pen", good("true for x &gt; 0 &nbsp;(x = −1 gives −2)"), "You get negative two", ""),]))
SCENES.append(dict(padtop=0, label="Exam-style question", pause=1, beats=[
  "Here's an exam style question. a and b are positive. Part a. Prove that a over b, plus b over a, is at least two. Part b. Hence prove that a plus b, times one over a plus one over b, is at least four.",
  "Pause the video and have a go first.",
  "Welcome back. Part a. Left minus right is a over b, plus b over a, minus two.",
  "Over a common denominator, that's a squared plus b squared minus two a b, over a b. The top is a minus b, all squared.",
  "a and b are both positive, so a b is positive, and the whole thing is at least zero. That's part a.",
  "Part b says hence, so use part a. Expand the brackets. You get one, plus a over b, plus b over a, plus one.",
  "The middle two add to at least two. So the total is at least two plus two. Four.",
  "It's equal when a equals b."], els=[
  (0, "up", exam("a, b &gt; 0. (a) Prove a/b + b/a ≥ 2. (b) Hence prove (a + b)(1/a + 1/b) ≥ 4."), None, ""),
  (2, "pen", L(1, frac("a", "b") + " + " + frac("b", "a") + " − 2", "wl s"), "Left minus right", ""),
  (3, "pen", L(2, "= " + frac("a² + b² − 2ab", "ab") + " = " + frac("(a − b)²", "ab"), "wl s"), "Over a common", ""),
  (4, "up", res("(a) ≥ 0, since ab &gt; 0", "res s"), "a and b are both", ""),
  (5, "pen", L(3, "(a + b)(1/a + 1/b) = 1 + a/b + b/a + 1", "wl s"), "You get one", ""),
  (6, "up", res("(b) ≥ 2 + 2 = 4", "res s"), "So the total", ""),
  (7, "up", '<div class="sm">Equal when a = b.</div>', "It's equal when", ""),]))
SCENES.append(dict(padtop=130, label="Summary", layout="center", beats=[
  "So, look at left minus right, and turn it into a square. For roots and averages, use A M G M. For induction, use your assumption, then check the gap is positive. And always say when it's equal, and what has to be positive.",
  "Next up is circle geometry theorems and their proofs.",
  SIGN], els=[
  (0, "up", '<div class="big">' + hl("LHS − RHS ≥ 0") + '</div>', None, ""),
  (0, "up", srow("(…)² ≥ 0", "make a square"), "turn it into", ""),
  (0, "up", srow("AM–GM", "a + b ≥ 2√(ab), a, b ≥ 0", "pn"), "use A M G M", ""),
  (0, "up", srow("induction", "assume, then check the gap", "mr"), "For induction", ""),
  (1, "stamp", '<div class="tag gap">Next up: Circle geometry →</div>', None, ""),]))

YT = dict(title="Proving Inequalities: x + 1/x ≥ 2 for Every Positive x",
    hook="How to prove inequalities using the fact that a square is never negative: LHS minus RHS, the AM–GM inequality, and proof by induction with inequalities.",
    chapters=["Can it ever be less than 2?", "A square is never negative", "Example 1: three variables", "Example 2: the AM–GM inequality", "Example 3: induction with an inequality",
              "Back to x + 1/x", "Common mistakes that cost marks", "Exam-style question", "Summary"],
    covered=["Proving inequalities with LHS − RHS", "Using squares that are never negative", "The AM–GM inequality and when it is equal", "Finding a minimum without calculus", "Proving 2ⁿ is greater than n² by induction"],
    assumes="algebraic proof and the steps of mathematical induction",
    problems=[(2, "Prove a² + b² + c² ≥ ab + bc + ca for all real a, b, c."), (3, "Find the minimum of 4x + 9/x for positive x, without calculus."),
              (4, "Prove that 2ⁿ is greater than n² for all integers n ≥ 5."), (5, "Prove that x + 1/x ≥ 2 for all positive x."),
              (7, "For positive a and b, prove a/b + b/a ≥ 2, and hence (a + b)(1/a + 1/b) ≥ 4.")],
    tags=["proving inequalities", "am gm inequality", "induction inequality", "proof by induction inequalities", "arithmetic mean geometric mean", "nature of proof", "2^n greater than n^2",
          "extension 2", "specialist maths"],
    hashtags=["maths", "proof", "inequalities"])
THUMB = dict(title_a="PROVING", title_b="INEQUALITIES", pen="x + 1/x",
    head='USE A<br><span class="hlwrap">SQUARE<b></b></span>', stamp_big="≥ 2", stamp_small="for x > 0")
SHORTS = [dict(title="A positive number plus its reciprocal: at least 2", scenes=[0, 5], caption_hook="x is positive. Can x + 1/x ever be less than 2?")]
