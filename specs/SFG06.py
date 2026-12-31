"""Inequalities: cubic, rational and absolute value (SFG06)."""
from lib import graph, TICK, CROSS, hl, strike, frac, num

ID = "SFG06"
TITLE = "Harder inequalities"
FOOTER = "Functions & graphs"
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


XY = ("x", "y")
def par(fx, fy, a, b, n=120):
    """Points of a parametric curve."""
    return [(fx(a + (b - a) * i / n), fy(a + (b - a) * i / n)) for i in range(n + 1)]

SCENES = []
SCENES.append(dict(padtop=110, label="The hook", layout="center", beats=[
  "Solve x plus one, over x minus two, is greater than or equal to two.",
  "Multiply both sides by x minus two, tidy up, and you get x is at most five. Easy. But try x equals zero. The left side is negative one half. That's not bigger than two.",
  "So that answer is wrong, and it's the most common mistake in this whole topic. Here's how to fix it."], els=[
  (0, "up", mono("Functions · inequalities"), None, ""),
  (0, "pen", P(frac("x + 1", "x − 2") + " ≥ 2"), "x plus one", ""),
  (1, "pen", '<div class="pen big2 gap">' + strike("x ≤ 5") + '</div>', "x is at most", ""),
  (1, "up", '<div class="sm">x = 0 gives −1/2, not ≥ 2</div>', "The left side is", ""),
  (2, "stamp", '<div class="tag gap">What went wrong?</div>', "that answer is wrong", ""),]))
SCENES.append(dict(padtop=80, label="The idea", beats=[
  "When you multiply an inequality by a negative number, the sign flips. You know that.",
  "The problem is, x minus two might be positive, or it might be negative. You don't know, so you don't know whether to flip.",
  "The fix is to multiply by something that can't be negative. The square of the bottom.",
  "x minus two, squared, is always positive, as long as x isn't two. So the sign never flips.",
  "Then get everything on one side, factorise, and read the answer off a sketch. That sketch is how you'll finish every cubic and rational inequality."], els=[
  (0, "up", '<div class="sm">Multiply by a negative ⇒ the sign flips.</div>', "the sign flips", ""),
  (1, "pen", L(1, "x − 2: positive or negative?"), "might be positive", ""),
  (2, "pen", L(2, "× " + hl("(bottom)²")), "The square of", ""),
  (3, "pen", L(3, "(x − 2)² &gt; 0, &nbsp;x ≠ 2"), "is always positive", ""),
  (4, "up", '<div class="mid gap">One side. Factorise. Sketch.</div>', "get everything on", ""),]))
SCENES.append(dict(padtop=80, label="Example 1 · a cubic", beats=[
  "Example one. x cubed, minus x squared, minus six x, is greater than zero.",
  "It's already on one side. Factorise. Take out x, and the quadratic splits into x minus three, times x plus two.",
  "So the cubic crosses the axis at negative two, zero and three.",
  "It's a positive cubic, so it comes up from the bottom left. We want where it's above the axis.",
  "That's between negative two and zero, and again to the right of three. Strictly greater, so the ends aren't included."],
  right=graph("g1", 600, 560, (-3, 4.2), (-10, 10), [(lambda x: x ** 3 - x * x - 6 * x, "blue")], shade=[(-2, 0), (3, 4.2)], opens=[(-2, 0), (0, 0), (3, 0)], labels=[(-2, "−2"), (3, "3")]), right_beat=3, right_at="it comes up from", els=[
  (0, "pen", P("x³ − x² − 6x &gt; 0", "pen big2"), "x cubed", ""),
  (1, "pen", L(1, "x(x − 3)(x + 2) &gt; 0"), "Take out x", ""),
  (2, "pen", L(2, "crosses at −2, 0, 3"), "crosses the axis", ""),
  (3, "pen", L(3, "above the axis?"), "We want where", ""),
  (4, "up", res("<b>−2 &lt; x &lt; 0 &nbsp;or&nbsp; x &gt; 3</b>"), "That's between", ""),]))
SCENES.append(dict(padtop=70, label="Example 2 · absolute value", beats=[
  "Example two. The absolute value of two x minus three is less than five.",
  "Absolute value means distance from zero. If the distance is less than five, then two x minus three is between negative five and five.",
  "Add three to every part. Two x is between negative two and eight.",
  "Halve every part. x is between negative one and four.",
  "Now flip the question. What if it's at least five? Then two x minus three is at least five, or at most negative five. So x is at least four, or at most negative one.",
  "Less than gives one piece in the middle. Greater than gives two pieces on the outside."], els=[
  (0, "pen", P("|2x − 3| &lt; 5", "pen big2"), "The absolute value", ""),
  (1, "pen", L(1, "−5 &lt; 2x − 3 &lt; 5"), "is between negative five", ""),
  (2, "pen", L(2, "−2 &lt; 2x &lt; 8"), "Two x is between", ""),
  (3, "up", res("<b>−1 &lt; x &lt; 4</b>"), "x is between negative one", ""),
  (4, "up", res("|2x − 3| ≥ 5: &nbsp;<b>x ≤ −1 or x ≥ 4</b>"), "So x is at least", ""),
  (5, "up", '<div class="sm gap">&lt; ' + hl("one piece, middle") + ' &nbsp; &gt; ' + hl("two pieces, outside") + '</div>', "Less than gives", ""),]))
SCENES.append(dict(padtop=70, label="Example 3 · use a graph", beats=[
  "Example three. The absolute value of x minus one is at most half x plus one. There's an x on both sides, so draw both graphs.",
  "The left side is a V, with its point at x equals one. The right side is a straight line.",
  "Find where they meet. On the right arm of the V, x minus one equals half x plus one. So half x is two, and x is four.",
  "On the left arm, one minus x equals half x plus one. So x is zero.",
  "We want the V to be at or below the line. That's between the crossing points. So x is from zero to four, inclusive."],
  right=graph("g2", 600, 540, (-2.5, 6), (-1, 5.5), [(lambda x: abs(x - 1), "blue"), (lambda x: x / 2 + 1, "maroon")], points=[(0, 1), (4, 3)], shade=[(0, 4)], labels=[(4, "4")]), right_beat=1, right_at="is a V", els=[
  (0, "pen", P("|x − 1| ≤ " + frac("1", "2") + "x + 1", "pen big2"), "The absolute value", ""),
  (2, "pen", L(1, "x − 1 = x/2 + 1 ⇒ x = 4"), "x minus one equals", ""),
  (3, "pen", L(2, "1 − x = x/2 + 1 ⇒ x = 0"), "one minus x", ""),
  (4, "pen", L(3, "V at or below the line"), "We want the V", ""),
  (4, "up", res("<b>0 ≤ x ≤ 4</b>"), "from zero to four", ""),]))
SCENES.append(dict(padtop=30, label="Back to the hook", beats=[
  "Back to x plus one, over x minus two, at least two. First, x can't be two.",
  "x minus two could be negative, which would flip the sign, but its square can't be. So multiply both sides by x minus two, squared. On the left, one factor cancels. x plus one, times x minus two, is at least two times x minus two squared.",
  "Don't expand. Bring it to one side, and take out x minus two.",
  "x minus two, times, x plus one minus two times x minus two. That bracket is five minus x.",
  "So x minus two, times five minus x, is at least zero. That's an upside down parabola, so it's above the axis between two and five.",
  "But x can't be two. So x is greater than two, and at most five."],
  right=graph("g3", 560, 480, (0.5, 6.5), (-3, 3.2), [(lambda x: (x - 2) * (5 - x), "blue")], points=[(5, 0)], shade=[(2, 5)], opens=[(2, 0)], labels=[(2, "2"), (4.4, "5")]), right_beat=4, right_at="upside down parabola", els=[
  (0, "pen", '<div class="pen">' + frac("x + 1", "x − 2") + " ≥ 2, &nbsp;" + hl("x ≠ 2") + '</div>', "x plus one", ""),
  (1, "pen", L(1, "(x + 1)(x − 2) ≥ 2(x − 2)²", "wl s"), "x plus one, times", ""),
  (2, "pen", L(2, "(x + 1)(x − 2) − 2(x − 2)² ≥ 0", "wl s"), "Bring it to", ""),
  (3, "pen", L(3, "(x − 2)[(x + 1) − 2(x − 2)] ≥ 0", "wl s"), "x minus two, times", ""),
  (4, "pen", L(4, "(x − 2)(5 − x) ≥ 0", "wl s"), "So x minus two", ""),
  (5, "up", res("<b>2 &lt; x ≤ 5</b>"), "x is greater than", ""),]))
SCENES.append(dict(padtop=80, label="Mistakes that cost marks", layout="mistakes", beats=[
  "Now, the mistakes that cost marks.",
  "Mistake one. Including a value that makes the bottom zero. In that last question, students write x from two to five, including both ends.",
  "At x equals two you'd be dividing by zero. So two is always out, even with an or equals sign.",
  "Mistake two. Assuming the sign changes at every root. For x minus one squared, times x minus four, greater than zero, students write x less than one, or x greater than four.",
  "But the squared factor is never negative, so the graph touches at one and doesn't cross. The only answer is x greater than four."], els=[
  (0, "up", '<div class="mid mr">Mistakes that cost marks</div>', None, ""),
  (1, "up", mono("Mistake 1 · the zero on the bottom", "mono gap"), None, ""),
  (1, "pen", bad("2 ≤ x ≤ 5"), "students write", ""),
  (2, "pen", good("2 &lt; x ≤ 5"), "So two is always", ""),
  (3, "up", '<div class="mono gap">Mistake 2 · <span style="text-transform:none">(x − 1)²(x − 4) &gt; 0</span></div>', None, ""),
  (3, "pen", bad("x &lt; 1 or x &gt; 4"), "students write", ""),
  (4, "pen", good("x &gt; 4"), "The only answer", ""),]))
SCENES.append(dict(padtop=0, label="Exam-style question", pause=1, beats=[
  "Here's an exam style question. Solve six over x plus one, is less than or equal to x.",
  "Pause the video and have a go first.",
  "Welcome back. First, x can't be negative one. Then multiply both sides by x plus one, squared.",
  "Six times x plus one, is at most x times x plus one squared.",
  "Bring everything to the right hand side, and take out x plus one. So x plus one, times, x times x plus one, minus six, is at least zero.",
  "That bracket is x squared plus x minus six, which factorises to x plus three, times x minus two.",
  "So it's a positive cubic, with roots at negative three, negative one and two. It's at or above zero between negative three and negative one, and from two onwards.",
  "Leave out negative one. So x is at least negative three and less than negative one, or x is at least two."],
  right=graph("g4", 500, 440, (-4, 3), (-9, 9), [(lambda x: (x + 1) * (x + 3) * (x - 2), "blue")], points=[(-3, 0), (2, 0)], shade=[(-3, -1), (2, 3)], opens=[(-1, 0)], labels=[(-3, "−3"), (-1, "−1"), (2, "2")]), right_beat=6, right_at="positive cubic", els=[
  (0, "up", exam("Solve 6/(x + 1) ≤ x."), None, ""),
  (2, "pen", L(1, "x ≠ −1, &nbsp;multiply by (x + 1)²", "wl s"), "x can't be", ""),
  (3, "pen", L(2, "6(x + 1) ≤ x(x + 1)²", "wl s"), "Six times", ""),
  (4, "pen", L(3, "(x + 1)[x(x + 1) − 6] ≥ 0", "wl s"), "So x plus one", ""),
  (5, "pen", L(4, "(x + 1)(x + 3)(x − 2) ≥ 0", "wl s"), "x plus three, times", ""),
  (7, "up", res("<b>−3 ≤ x &lt; −1 &nbsp;or&nbsp; x ≥ 2</b>", "res s"), "So x is at least", ""),]))
SCENES.append(dict(padtop=130, label="Summary", layout="center", beats=[
  "So, for a cubic, get everything on one side, factorise, and sketch. With x on the bottom, multiply by the square of the bottom, and leave out any zero. With an absolute value, think distance, or draw both graphs.",
  "Next up is sums and products of roots, where that touching root comes back.",
  SIGN], els=[
  (0, "up", '<div class="mid">' + hl("One side. Factorise. Sketch.") + '</div>', None, ""),
  (0, "up", srow("…/(x − a)", "× (bottom)², leave out zeros", "mr"), "multiply by the square", ""),
  (0, "up", srow("|ax + b|", "distance, or draw both graphs", "pn"), "think distance", ""),
  (1, "stamp", '<div class="tag gap">Next up: Sums and products of roots →</div>', None, ""),]))

YT = dict(title="Rational Inequalities: Why x ≤ 5 Is Wrong",
    hook="How to solve rational, cubic and absolute value inequalities: multiply by the square of the denominator, factorise, and read the answer from a sketch.",
    chapters=["The answer that fails", "Why you can't just multiply", "Example 1: a cubic inequality", "Example 2: an absolute value inequality", "Example 3: using two graphs",
              "Back to the rational inequality", "Common mistakes that cost marks", "Exam-style question", "Summary"],
    covered=["Solving cubic inequalities from a sketch", "Absolute value inequalities of the form |ax + b|", "Solving inequalities graphically", "Rational inequalities and excluded values", "What happens at a repeated root"],
    assumes="factorising cubics and sketching their graphs",
    problems=[(2, "Solve x³ − x² − 6x greater than 0."), (3, "Solve |2x − 3| less than 5."), (4, "Solve |x − 1| ≤ x/2 + 1."), (5, "Solve (x + 1)/(x − 2) ≥ 2."), (7, "Solve 6/(x + 1) ≤ x.")],
    tags=["rational inequalities", "cubic inequalities", "absolute value inequalities", "solving inequalities", "inequalities with x in the denominator", "modulus inequalities",
          "extension 1", "specialist maths"],
    hashtags=["maths", "inequalities", "algebra"])
THUMB = dict(title_a="HARDER", title_b="INEQUALITIES", pen="(x + 1)/(x − 2) ≥ 2",
    head='DON\'T JUST<br><span class="hlwrap">MULTIPLY<b></b></span>', stamp_big="( )²", stamp_small="× bottom²")
SHORTS = [dict(title="Why multiplying gives the wrong answer", scenes=[0, 5], caption_hook="Don't multiply by the bottom. Square it.")]
