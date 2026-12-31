"""Geometric proofs using vectors (SVE05)."""
from lib import graph, argand, circ, TICK, CROSS, hl, strike, frac, num

ID = "SVE05"
TITLE = "Geometric proofs using vectors"
FOOTER = "Vectors"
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


def V(t):
    """Vector named by its end points, with an arrow over the top."""
    return ('<span style="position:relative;display:inline-block;padding-top:.12em">%s<svg viewBox="0 0 60 14" preserveAspectRatio="none" style="position:absolute;left:0;top:-.08em;width:100%%;height:.24em;overflow:visible">'
            '<path d="M2 7 H56 M46 1 L57 7 L46 13" fill="none" stroke="currentColor" stroke-width="3.5"/></svg></span>' % t)
def seg(*ps): return list(ps)
A, B, C, D = (1.2, 1.6), (7.2, 0.9), (8, 3.7), (2.9, 6.3)
mid = lambda p, q: ((p[0] + q[0]) / 2, (p[1] + q[1]) / 2)
PP, Q, R, S = mid(A, B), mid(B, C), mid(C, D), mid(D, A)
def quad(gid, w, h, names=True):
    return argand(gid, w, h, (0.5, 8.7), (0.2, 7), curves=[(seg(A, B, C, D, A), "ink"), (seg(PP, Q, R, S, PP), "blue")], points=[PP, Q, R, S],
        labels=([(1.0, 1.3, "A", "end"), (7.4, 0.6, "B", "start"), (8.15, 3.8, "C", "start"), (2.7, 6.5, "D", "end"), (4.2, 0.65, "P", "middle"), (7.85, 2.2, "Q", "start"), (5.6, 5.25, "R", "start"), (1.75, 4, "S", "end")] if names else []))

SCENES = []
SCENES.append(dict(padtop=20, label="The hook", layout="center", beats=[
  "Draw any four sided shape. As wonky as you like. Now join up the midpoints of the sides.",
  "You always get a parallelogram. Every single time. Try it.",
  "Proving that with angles and congruent triangles is a slog. With vectors, it takes three lines."], els=[
  (0, "up", mono("Vectors · geometric proofs"), None, ""),
  (0, "up", quad("g0", 700, 500, False), "Draw any four", ""),
  (1, "up", '<div class="mid">Always a ' + hl("parallelogram") + '</div>', "You always get", ""),
  (2, "stamp", '<div class="tag gap">Proof: 3 lines</div>', "it takes three", ""),]))
SCENES.append(dict(padtop=60, label="The toolkit", beats=[
  "You need five facts, and that's the whole toolkit.",
  "Pick an origin O. The position vector of A is little a, and the position vector of B is little b. Then the vector from A to B is b minus a. End minus start.",
  "The midpoint of A B is half of a plus b.",
  "Two vectors are parallel if one is a number times the other.",
  "They're perpendicular if their dot product is zero.",
  "And a vector dotted with itself is its length squared. On paper, put a tilde under each vector, so nobody mistakes it for a number."],
  right=argand("g1", 560, 480, (0.4, 7), (0.4, 6), curves=[(seg((1, 1), (6, 2)), "blue"), (seg((1, 1), (3, 5)), "blue"), (seg((6, 2), (3, 5)), "maroon")], points=[(1, 1), (6, 2), (3, 5), (4.5, 3.5)],
    labels=[(0.8, 0.6, "O", "middle"), (6.3, 1.9, "A", "start"), (2.9, 5.4, "B", "middle"), (3.6, 1, "a", "middle"), (1.7, 3.2, "b", "end"), (4.8, 3.8, "midpoint", "start")]), right_beat=1, right_at="Pick an origin", els=[
  (1, "pen", L(1, V("AB") + " = b − a"), "End minus start", ""),
  (2, "pen", L(2, "midpoint of AB: &nbsp;(1/2)(a + b)"), "half of a plus b", ""),
  (3, "pen", L(3, "parallel: &nbsp;u = kv"), "one is a number", ""),
  (4, "pen", L(4, "perpendicular: &nbsp;u · v = 0"), "their dot product", ""),
  (5, "pen", L(5, "a · a = |a|²"), "is its length squared", ""),]))
SCENES.append(dict(padtop=70, label="Example 1 · the midpoint theorem", beats=[
  "Example one. In triangle O A B, M is the midpoint of O A, and N is the midpoint of O B. Prove that M N is parallel to A B, and half as long.",
  "Use O as the origin. M is half a. N is half b.",
  "The vector from M to N is end minus start. Half b minus half a.",
  "Take out the half. It's half of b minus a. And b minus a is the vector from A to B.",
  "So M N is one half of A B. That one line proves both things. It's a number times A B, so it's parallel. And the number is a half, so it's half as long."],
  right=argand("g2", 560, 500, (0.4, 7), (0.4, 6.1), curves=[(seg((1, 1), (6, 2), (3, 5), (1, 1)), "ink"), (seg((3.5, 1.5), (2, 3)), "blue")], points=[(3.5, 1.5), (2, 3)],
    labels=[(0.8, 0.6, "O", "middle"), (6.3, 1.9, "A", "start"), (3, 5.4, "B", "middle"), (3.7, 1, "M", "middle"), (1.7, 3.2, "N", "end")]), right_beat=0, right_at="In triangle", els=[
  (0, "up", '<div class="sm">M, N midpoints of OA, OB. Prove MN ∥ AB and MN = ½AB.</div>', "M is the midpoint", ""),
  (1, "pen", L(1, "m = (1/2)a, &nbsp;n = (1/2)b"), "M is half a", ""),
  (2, "pen", L(2, V("MN") + " = (1/2)b − (1/2)a"), "Half b minus", ""),
  (3, "pen", L(3, "= (1/2)(b − a) = " + hl("(1/2)" + V("AB"))), "It's half of", ""),
  (4, "up", res("parallel, and half as long"), "That one line", ""),]))
SCENES.append(dict(padtop=70, label="Example 2 · diagonals bisect", beats=[
  "Example two. Prove that the diagonals of a parallelogram cut each other in half.",
  "Call the parallelogram O A B C. Let O A be the vector a, and O C be the vector c. Opposite sides are equal and parallel, so the vector from A to B is also c. That puts B at a plus c.",
  "The midpoint of diagonal O B is half of a plus c.",
  "The midpoint of diagonal A C is also half of a plus c.",
  "Same position vector, so it's the same point. Both diagonals go through each other's midpoint, so they bisect each other. No angles needed."],
  right=argand("g3", 600, 460, (0.3, 8.4), (0.3, 6), curves=[(seg((1, 1), (5.6, 1.6), (7.4, 5), (2.8, 4.4), (1, 1)), "ink"), (seg((1, 1), (7.4, 5)), "blue"), (seg((5.6, 1.6), (2.8, 4.4)), "maroon")], points=[(4.2, 3)],
    labels=[(0.8, 0.6, "O", "middle"), (5.9, 1.4, "A", "start"), (7.6, 5.2, "B", "start"), (2.6, 4.7, "C", "end")]), right_beat=1, right_at="Call the parallelogram", els=[
  (1, "pen", L(1, "O at 0, &nbsp;A at a, &nbsp;C at c"), "Let O A be", ""),
  (1, "pen", L(2, V("AB") + " = c, so B at a + c"), "so the vector from A", ""),
  (2, "pen", L(3, "midpoint of OB: &nbsp;" + hl("(1/2)(a + c)")), "The midpoint of diagonal O B", ""),
  (3, "pen", L(4, "midpoint of AC: &nbsp;" + hl("(1/2)(a + c)")), "The midpoint of diagonal A C", ""),
  (4, "up", res("same point, so they bisect"), "so it's the same", ""),]))
SCENES.append(dict(padtop=70, label="Example 3 · perpendicular", beats=[
  "Example three. Prove that the diagonals of a rhombus are perpendicular.",
  "Same set up. A rhombus is a parallelogram with equal sides, so the length of a equals the length of c. Write that down, because it's the only extra fact we've got.",
  "The diagonals are O B, which is a plus c, and A C, which is c minus a.",
  "Perpendicular means dot product zero. So work out a plus c, dot c minus a.",
  "Expand it like brackets. a dot c, minus a dot a, plus c dot c, minus c dot a. The order doesn't matter in a dot product, so c dot a is the same as a dot c, and they cancel.",
  "What's left is the length of c squared, minus the length of a squared. The lengths are equal, so it's zero. Perpendicular."], 
  right=argand("g4", 520, 500, (0.3, 7.4), (0.3, 7), curves=[(seg((1, 1), (5, 2), (6, 6), (2, 5), (1, 1)), "ink"), (seg((1, 1), (6, 6)), "blue"), (seg((5, 2), (2, 5)), "maroon")], points=[(3.5, 3.5)],
    labels=[(0.8, 0.55, "O", "middle"), (5.3, 1.8, "A", "start"), (6.2, 6.3, "B", "start"), (1.8, 5.3, "C", "end")]), right_beat=1, right_at="Same set up", els=[
  (1, "pen", L(1, "rhombus: |a| = |c|"), "the length of a equals", ""),
  (2, "pen", L(2, V("OB") + " = a + c, &nbsp;" + V("AC") + " = c − a"), "The diagonals are", ""),
  (4, "pen", L(3, "(a + c) · (c − a)", "wl s"), "Expand it", ""),
  (4, "pen", L(4, "= a·c − a·a + c·c − c·a", "wl s"), "a dot c, minus", ""),
  (5, "pen", L(5, "= |c|² − |a|² = " + hl("0"), "wl s"), "What's left", ""),
  (5, "up", res("dot product 0, so perpendicular"), "Perpendicular", ""),]))
SCENES.append(dict(padtop=50, label="Back to the hook", beats=[
  "Back to the wonky shape. Call it A B C D, with midpoints P, Q, R and S. The corners have position vectors a, b, c and d.",
  "P is half of a plus b. Q is half of b plus c. So the vector from P to Q is half of c minus a. The b cancels.",
  "S is half of d plus a. R is half of c plus d. So the vector from S to R is half of c minus a. The d cancels.",
  "They're the same vector. So P Q and S R are equal in length, and parallel.",
  "One pair of opposite sides, equal and parallel, makes it a parallelogram. We never used the shape itself, so it works for every quadrilateral."],
  right=quad("g5", 540, 460), right_beat=0, right_at="Call it A B C D", els=[
  (1, "pen", L(1, '<span class="wrapv" style="white-space:nowrap">' + V("PQ") + " = (1/2)(b + c) − (1/2)(a + b) = " + hl("(1/2)(c − a)") + "</span>", "wl s"), "P is half of", ""),
  (2, "pen", L(2, V("SR") + " = (1/2)(c + d) − (1/2)(d + a) = " + hl("(1/2)(c − a)"), "wl s"), "S is half of", ""),
  (4, "up", res("equal and parallel, so PQRS is a parallelogram"), "One pair of opposite", ""),]))
SCENES.append(dict(padtop=80, label="Mistakes that cost marks", layout="mistakes", beats=[
  "Now, the mistakes that cost marks.",
  "Mistake one. Getting the direction backwards. Students write the vector from A to B as a minus b.",
  "It's end minus start. b minus a. One wrong sign and the proof falls over.",
  "Mistake two. Stopping at parallel. Students show that P Q is parallel to S R, and say it's a parallelogram.",
  "A trapezium has a pair of parallel sides too. If you're using one pair of sides, they have to be parallel and equal, so show that the vectors themselves are the same."], els=[
  (0, "up", '<div class="mid mr">Mistakes that cost marks</div>', None, ""),
  (1, "up", mono("Mistake 1 · direction", "mono gap"), None, ""),
  (1, "pen", bad(V("AB") + " = a − b"), "Students write", ""),
  (2, "pen", good(V("AB") + " = b − a"), "b minus a", ""),
  (3, "up", mono("Mistake 2 · only parallel", "mono gap"), None, ""),
  (3, "pen", bad("PQ ∥ SR, so it's a parallelogram"), "Students show", ""),
  (4, "pen", good(V("PQ") + " = " + V("SR") + ", so it's a parallelogram"), "If you're using", ""),]))
SCENES.append(dict(padtop=0, label="Exam-style question", pause=1, beats=[
  "Here's an exam style question. A B is a diameter of a circle with centre O, and C is any other point on the circle. Use vectors to prove that angle A C B is a right angle.",
  "Pause the video and have a go first.",
  "Welcome back. Put the origin at the centre. Let A have position vector a. B is at the other end of the diameter, so it's negative a. And C is c.",
  "Every point is on the circle, so the length of a and the length of c are both the radius.",
  "The angle is at C, so use the vectors going out of C. C to A is a minus c. C to B is negative a minus c.",
  "Now dot them. Negative a dot a, minus a dot c, plus c dot a, plus c dot c.",
  "a dot c and c dot a are the same, so they cancel. That leaves the length of c squared, minus the length of a squared, which is zero.",
  "So C A and C B are perpendicular, and the angle is ninety degrees."],
  right=argand("g6", 480, 440, (0.2, 6.6), (0.6, 6.4), curves=[(circ(3.4, 3.5, 2.5), "ink"), (seg((0.9, 3.5), (5.9, 3.5)), "ink"), (seg((0.9, 3.5), (4.9, 5.5), (5.9, 3.5)), "blue")], points=[(3.4, 3.5), (4.9, 5.5)],
    labels=[(0.75, 3.4, "A", "end"), (6.05, 3.4, "B", "start"), (5.1, 5.75, "C", "start"), (3.4, 3, "O", "middle")]), right_beat=2, right_at="Put the origin", els=[
  (0, "up", exam("AB is a diameter of a circle, centre O. C is on the circle. Prove ∠ACB = 90°."), None, ""),
  (2, "pen", L(1, "A: a, &nbsp;B: −a, &nbsp;C: c", "wl s"), "Let A have", ""),
  (3, "pen", L(2, "|a| = |c| &nbsp;(radius)", "wl s"), "the length of a and", ""),
  (4, "pen", L(3, V("CA") + " = a − c, &nbsp;" + V("CB") + " = −a − c", "wl s"), "C to A is", ""),
  (5, "pen", L(4, "dot: −a·a − a·c + c·a + c·c", "wl s"), "Negative a dot a", ""),
  (6, "pen", L(5, "= |c|² − |a|² = " + hl("0"), "wl s"), "That leaves", ""),
  (7, "up", res("∠ACB = 90°", "res s"), "the angle is ninety", ""),]))
SCENES.append(dict(padtop=130, label="Summary", layout="center", beats=[
  "So, pick an origin and name the position vectors. Write each side as end minus start. Show a number times the other vector for parallel, or dot product zero for perpendicular. And finish with a sentence that says what you've proved.",
  "Next up is vectors in three D.",
  SIGN], els=[
  (0, "up", '<div class="mid">' + hl("End minus start: b − a") + '</div>', None, ""),
  (0, "up", srow("u = kv", "parallel"), "for parallel", ""),
  (0, "up", srow("u · v = 0", "perpendicular", "pn"), "for perpendicular", ""),
  (1, "stamp", '<div class="tag gap">Next up: Vectors in 3D →</div>', None, ""),]))

YT = dict(title="Geometric Proofs Using Vectors: 5 Facts, 5 Proofs",
    hook="How to prove geometry results with vectors: the midpoint theorem, diagonals of a parallelogram and a rhombus, midpoints of any quadrilateral, and the angle in a semicircle.",
    chapters=["Midpoints of any quadrilateral", "The 5 facts you need", "Example 1: the midpoint theorem", "Example 2: diagonals of a parallelogram", "Example 3: diagonals of a rhombus",
              "Back to the quadrilateral", "Common mistakes that cost marks", "Exam-style question: angle in a semicircle", "Summary"],
    covered=["Position vectors and midpoints", "Proving lines are parallel with vectors", "Proving lines are perpendicular with the dot product", "Diagonals of a parallelogram and a rhombus", "The angle in a semicircle"],
    assumes="adding vectors, position vectors and the dot product",
    problems=[(2, "Prove that the line joining the midpoints of two sides of a triangle is parallel to the third side and half as long."), (3, "Prove that the diagonals of a parallelogram bisect each other."),
              (4, "Prove that the diagonals of a rhombus are perpendicular."), (5, "Prove that joining the midpoints of any quadrilateral gives a parallelogram."),
              (7, "Prove that the angle in a semicircle is a right angle.")],
    tags=["geometric proofs using vectors", "vector proof", "midpoint theorem vectors", "diagonals of a parallelogram", "rhombus diagonals perpendicular", "angle in a semicircle", "vectors",
          "specialist maths", "extension 2"],
    hashtags=["maths", "vectors", "proof"])
THUMB = dict(title_a="VECTOR", title_b="PROOFS", pen="PQ = SR",
    head='ANY SHAPE<br><span class="hlwrap">3 LINES<b></b></span>', stamp_big="90°", stamp_small="a · b = 0")
SHORTS = [dict(title="Join the midpoints of any quadrilateral", scenes=[0, 5], caption_hook="Any four sided shape. Join the midpoints. Watch.")]
