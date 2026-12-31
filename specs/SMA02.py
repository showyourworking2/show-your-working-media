"""Transformation matrices (SMA02)."""
from math import sin, cos, pi, log, log2, exp, sqrt
from lib import graph, argand, circ, TICK, CROSS, hl, strike, frac, num

ID = "SMA02"
TITLE = "Transformation matrices"
FOOTER = "Matrices"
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

def mx(rows, name=""):
    cells = "".join("<tr>" + "".join('<td style="padding:0 14px;text-align:center">%s</td>' % c for c in r) + "</tr>" for r in rows)
    br = ('<span style="display:inline-block;width:13px;align-self:stretch;border:5px solid #1F3A7A;border-%s:none"></span>')
    return ('<span style="display:inline-flex;align-items:center;vertical-align:middle;margin:0 5px">' + (name and name + " =&nbsp;") + br % "right"
            + '<table style="border-collapse:collapse;font:inherit;color:inherit;letter-spacing:inherit;line-height:1.1">' + cells + "</table>" + br % "left" + "</span>")

def tri(M, T=((0, 0), (3, 0), (3, 1.5))):
    """Triangle T (closed) after the matrix M."""
    r = [(M[0][0] * x + M[0][1] * y, M[1][0] * x + M[1][1] * y) for x, y in T]
    return r + [r[0]]
I2 = ((1, 0), (0, 1))

SCENES = []
SCENES.append(dict(padtop=90, label="The hook", layout="center", beats=[
  "Four little numbers in a square. They can spin, flip, stretch or slant every single point in the plane.",
  "So what does this one do? Zero, negative one, on the top. One, zero, on the bottom.",
  "You could test a bunch of points and plot them. Or you can read the answer straight off the columns, in about five seconds."], els=[
  (0, "up", mono("Matrices · transformations"), None, ""),
  (1, "pen", P(mx([["0", "−1"], ["1", "0"]]), "pen huge"), "Zero, negative one", ""),
  (1, "up", '<div class="mid gap">What does it do?</div>', "what does this one", ""),
  (2, "stamp", '<div class="tag gap">Read the columns.</div>', "straight off the", ""),]))
SCENES.append(dict(padtop=50, label="The idea", beats=[
  "Write a point as a column, x on top of y. Multiply by a two by two matrix, and you get a new point. That's called the image.",
  "Try the point one, zero. You get a, c. That's the first column.",
  "Try the point zero, one. You get b, d. That's the second column.",
  "So the columns tell you where one, zero and zero, one end up. Every other point is built from those two, so it follows along.",
  "It works backwards as well. To build a matrix, ask where those two points go, and write the answers as columns. The origin never moves."], els=[
  (0, "pen", L(1, mx([["a", "b"], ["c", "d"]]) + mx([["x"], ["y"]]) + " = " + mx([["ax + by"], ["cx + dy"]]), "wl s"), "Multiply by a", ""),
  (1, "pen", L(2, "(1, 0) → (a, c): " + hl("1st column")), "You get a, c", ""),
  (2, "pen", L(3, "(0, 1) → (b, d): " + hl("2nd column")), "You get b, d", ""),
  (4, "up", res("To build a matrix: where do (1, 0) and (0, 1) go?"), "To build a", ""),]))
SCENES.append(dict(padtop=0, label="The standard matrices", beats=[
  "Here are the standard ones. A rotation about the origin, anticlockwise by theta. One, zero goes to cos theta, sine theta. Zero, one goes to negative sine theta, cos theta.",
  "Reflections. In the x axis, y changes sign. In the y axis, x changes sign. In the line y equals x, the two coordinates swap. And for a line through the origin at angle theta to the x axis, it's cos two theta, sine two theta, then sine two theta, negative cos two theta.",
  "A dilation. Multiply x by p, and y by q. That's a factor of p from the y axis, and q from the x axis.",
  "A shear parallel to the x axis, with factor k. Zero, one slides across to k, one. Points on the x axis stay put.",
  "Don't memorise all of these. Draw one, zero and zero, one, see where they land, and write down the columns."], els=[
  (0, "pen", L(1, "rotation θ: " + mx([["cos θ", "−sin θ"], ["sin θ", "cos θ"]]), "wl s"), "One, zero goes to cos", ""),
  (1, "pen", L(2, '<span style="white-space:nowrap">x-axis: ' + mx([["1", "0"], ["0", "−1"]]) + " &nbsp;y-axis: " + mx([["−1", "0"], ["0", "1"]]) + " &nbsp;y = x: " + mx([["0", "1"], ["1", "0"]]) + "</span>", "wl s"), "In the x axis", ""),
  (1, "pen", L(3, "y = x tan θ: " + mx([["cos 2θ", "sin 2θ"], ["sin 2θ", "−cos 2θ"]]), "wl s"), "it's cos two theta", ""),
  (2, "pen", L(4, "dilation: " + mx([["p", "0"], ["0", "q"]]), "wl s"), "Multiply x by p", ""),
  (3, "pen", L(5, "shear along x: " + mx([["1", "k"], ["0", "1"]]), "wl s"), "Zero, one slides", ""),
  (4, "up", '<div class="sm">Draw (1, 0) and (0, 1). Write where they land.</div>', "Draw one, zero", ""),]))
SCENES.append(dict(padtop=60, label="Example 1 · a rotation", beats=[
  "Example one. Rotate the point two, four, by sixty degrees anticlockwise about the origin.",
  "Cos sixty is one half. Sine sixty is root three on two. Put them in the rotation matrix.",
  "Now multiply. The top row gives a half times two, minus root three on two times four. One minus two root three.",
  "The bottom row gives root three on two times two, plus a half times four. Root three plus two.",
  "A rotation doesn't change the distance from the origin, so check that. Two, four is root twenty away. The new distance squared is thirteen minus four root three, plus seven plus four root three. Twenty. It works."], els=[
  (0, "pen", '<div class="pen">(2, 4), 60° anticlockwise</div>', "two, four, by", ""),
  (1, "pen", L(1, mx([["1/2", "−√3/2"], ["√3/2", "1/2"]]) + mx([["2"], ["4"]]), "wl s"), "Put them in", ""),
  (2, "pen", L(2, "x: &nbsp;1 − 2√3", "wl s"), "One minus two", ""),
  (3, "pen", L(3, "y: &nbsp;√3 + 2", "wl s"), "Root three plus two", ""),
  (3, "up", res("(1 − 2√3, &nbsp;2 + √3)"), "Root three plus two", ""),
  (4, "up", '<div class="sm gap">Check: distance² = (13 − 4√3) + (7 + 4√3) = 20 = 2² + 4²</div>', "The new distance squared", ""),]))
SCENES.append(dict(padtop=50, label="Example 2 · one after another", beats=[
  "Example two. Reflect in the line y equals x, then rotate ninety degrees clockwise. What single transformation is that?",
  "The point meets the first transformation first, so that matrix goes next to the point. On the right. The second one goes on the left.",
  "Clockwise means theta is negative ninety. Cos is zero, and sine is negative one. So the rotation is zero, one, negative one, zero. Put it on the left of the reflection, and multiply them. You get one, zero, zero, negative one.",
  "One, zero stays put. Zero, one goes to zero, negative one. That's a reflection in the x axis.",
  "Now swap the order. Reflection times rotation is negative one, zero, zero, one. That's a reflection in the y axis. Different answer. So the order matters."], els=[
  (0, "pen", '<div class="pen">Reflect in y = x, then rotate 90° clockwise</div>', "Reflect in the", ""),
  (1, "up", '<div class="sm">First transformation goes on the ' + hl("right") + '.</div>', "On the right", ""),
  (2, "pen", L(1, mx([["0", "1"], ["−1", "0"]]) + mx([["0", "1"], ["1", "0"]]) + " = " + mx([["1", "0"], ["0", "−1"]]), "wl s"), "multiply them", ""),
  (3, "up", res("reflection in the x-axis"), "That's a reflection in the x", ""),
  (4, "pen", L(2, "other order: " + mx([["−1", "0"], ["0", "1"]]) + ", reflection in the y-axis", "wl s"), "Reflection times rotation", ""),]))
SCENES.append(dict(padtop=10, label="Example 3 · area and inverse", beats=[
  "Example three. M is three, one, on the top, and one, two, on the bottom. A triangle has area four. Find the area of its image.",
  "The determinant tells you. It's the area scale factor. Three times two, minus one times one, is five.",
  "So the new area is five times four. Twenty. If the determinant is negative, use its size. The minus sign means the shape has been flipped over.",
  "Next part. The image of a point P is ten, five. Find P.",
  "To undo a transformation, use the inverse matrix. One over five, times two, negative one, negative one, three.",
  "Multiply by ten, five. You get fifteen over five, and five over five. So P is three, one."], els=[
  (0, "pen", '<div class="pen">M = ' + mx([["3", "1"], ["1", "2"]]) + ', &nbsp;area 4</div>', "M is three", ""),
  (1, "pen", L(1, "det M = 6 − 1 = 5", "wl s"), "Three times two", ""),
  (2, "up", res("new area = |det M| × area = 5 × 4 = <b>20</b>", "res s"), "So the new area", ""),
  (3, "up", '<div class="sm">Image of P is (10, 5). Find P.</div>', "The image of a", ""),
  (4, "pen", L(2, "M⁻¹ = (1/5)" + mx([["2", "−1"], ["−1", "3"]]), "wl s"), "One over five", ""),
  (5, "pen", L(3, "(1/5)" + mx([["2", "−1"], ["−1", "3"]]) + mx([["10"], ["5"]]) + " = " + mx([["3"], ["1"]]), "wl s"), "Multiply by ten", ""),
  (5, "up", res("P = (3, 1)", "res s"), "So P is", ""),]))
SCENES.append(dict(padtop=60, label="Back to the hook", beats=[
  "Back to zero, negative one, one, zero. Read the columns.",
  "The first column is zero, one. So the point one, zero, has moved up to zero, one.",
  "The second column is negative one, zero. So zero, one has moved across to negative one, zero.",
  "Both have turned a quarter of a turn, anticlockwise. So it's a rotation of ninety degrees about the origin.",
  "Here's a triangle to prove it. Same shape, same size, turned ninety degrees. The determinant is one, so the area hasn't changed."],
  right=argand("g1", 580, 480, (-2.4, 3.8), (-1, 3.8), curves=[(tri(I2), "ink"), (tri(((0, -1), (1, 0))), "blue")], points=[(3, 1.5), (-1.5, 3)], labels=[(1.9, 0.3, "before", "middle"), (-1.6, 1.6, "after", "middle")], axes=("x", "y")), right_beat=4, right_at="Here's a triangle", els=[
  (0, "pen", '<div class="pen big2">' + mx([["0", "−1"], ["1", "0"]]) + '</div>', "zero, negative one", ""),
  (1, "pen", L(1, "(1, 0) → (0, 1)"), "So the point one", ""),
  (2, "pen", L(2, "(0, 1) → (−1, 0)"), "So zero, one has", ""),
  (3, "up", res("rotation of 90° anticlockwise"), "So it's a rotation", ""),
  (4, "up", '<div class="sm gap">det = 0 × 0 − (−1) × 1 = 1</div>', "The determinant is one", ""),]))
SCENES.append(dict(padtop=80, label="Mistakes that cost marks", layout="mistakes", beats=[
  "Now, the mistakes that cost marks.",
  "Mistake one. Multiplying in the order you read. For A first, then B, students write A B.",
  "The first transformation has to touch the point first, so it goes on the right. It's B A.",
  "Mistake two. A negative area. The determinant is negative six, the area is two, and students write negative twelve.",
  "Area is never negative. Use the size of the determinant. Twelve. The minus sign only tells you the shape was flipped."], els=[
  (0, "up", '<div class="mid mr">Mistakes that cost marks</div>', None, ""),
  (1, "up", mono("Mistake 1 · A first, then B", "mono gap"), None, ""),
  (1, "pen", bad("AB"), "students write", ""),
  (2, "pen", good("BA"), "It's B A", ""),
  (3, "up", mono("Mistake 2 · det = −6, area 2", "mono gap"), None, ""),
  (3, "pen", bad("new area = −12"), "and students write", ""),
  (4, "pen", good("new area = 6 × 2 = 12"), "Use the size", ""),]))
SCENES.append(dict(padtop=0, label="Exam-style question", pause=1, beats=[
  "Here's an exam style question. T is a shear parallel to the x axis with factor two, followed by a reflection in the x axis. Part a. Find the matrix of T. Part b. Find the equation of the image of the line y equals x plus one.",
  "Pause the video and have a go first.",
  "Welcome back. Part a. The shear is one, two, zero, one. The reflection is one, zero, zero, negative one. The shear is first, so it goes on the right.",
  "Multiply. The matrix of T is one, two, on the top, and zero, negative one, on the bottom.",
  "Part b. Call the image point big X, big Y. Big X is x plus two y. Big Y is negative y.",
  "Turn those around. y is negative big Y. x is big X minus two y, which is big X plus two big Y.",
  "Substitute into y equals x plus one. Negative big Y equals big X plus two big Y plus one.",
  "So negative three big Y is big X plus one. Divide by negative three, and go back to ordinary x and y. The image is y equals negative one third of x plus one, in brackets."], els=[
  (0, "up", exam("T is a shear parallel to the x-axis with factor 2, then a reflection in the x-axis. (a) Find the matrix of T. (b) Find the image of the line y = x + 1."), None, ""),
  (3, "pen", L(1, "(a) T = " + mx([["1", "0"], ["0", "−1"]]) + mx([["1", "2"], ["0", "1"]]) + " = " + hl(mx([["1", "2"], ["0", "−1"]])), "wl s"), "Multiply. The", ""),
  (4, "pen", L(2, "X = x + 2y, &nbsp;Y = −y", "wl s"), "Big X is x", ""),
  (5, "pen", L(3, "y = −Y, &nbsp;x = X + 2Y", "wl s"), "y is negative big", ""),
  (6, "pen", L(4, "−Y = X + 2Y + 1 ⇒ −3Y = X + 1", "wl s"), "Negative big Y equals", ""),
  (7, "up", res("(b) y = −(1/3)(x + 1)", "res s"), "The image is y", ""),]))
SCENES.append(dict(padtop=130, label="Summary", layout="center", beats=[
  "So, the columns are the images of one, zero and zero, one. When you combine transformations, the first one goes on the right. The size of the determinant is the area scale factor. And the inverse matrix undoes it.",
  "Next up is Leslie matrices and population models.",
  SIGN], els=[
  (0, "up", '<div class="big">' + hl("Read the columns.") + '</div>', None, ""),
  (0, "up", srow("A then B", "BA"), "the first one goes", ""),
  (0, "up", srow("|det M|", "area scale factor", "pn"), "The size of the", ""),
  (0, "up", srow("M⁻¹", "undoes it", "mr"), "And the inverse", ""),
  (1, "stamp", '<div class="tag gap">Next up: Leslie matrices →</div>', None, ""),]))

YT = dict(title="Transformation Matrices: Read Any 2×2 in 5 Seconds",
    hook="How 2 by 2 matrices rotate, reflect, dilate and shear the plane: reading the columns, combining transformations in the right order, the determinant as an area scale factor, and inverses.",
    chapters=["What does this matrix do?", "The columns tell you everything", "Rotations, reflections, dilations and shears", "Example 1: rotating a point", "Example 2: one after another", "Example 3: area and the inverse",
              "Back to the mystery matrix", "Common mistakes that cost marks", "Exam-style question", "Summary"],
    covered=["Reading a transformation from the columns of a matrix", "Rotation, reflection, dilation and shear matrices", "Composite transformations and their order", "The determinant as an area scale factor", "Undoing a transformation with the inverse"],
    assumes="multiplying matrices and finding a 2 by 2 inverse",
    problems=[(3, "Rotate the point (2, 4) by 60° anticlockwise about the origin."), (4, "Reflect in y = x, then rotate 90° clockwise. What single transformation is it?"),
              (5, "M has rows (3, 1) and (1, 2). Find the image area of a triangle with area 4, and the point whose image is (10, 5)."),
              (8, "T is a shear parallel to the x-axis with factor 2, then a reflection in the x-axis. Find its matrix and the image of y = x + 1.")],
    tags=["transformation matrices", "rotation matrix", "reflection matrix", "shear matrix", "matrix transformations", "determinant area scale factor", "composite transformations", "matrices",
          "specialist maths"],
    hashtags=["maths", "matrices", "specialistmaths"])
THUMB = dict(title_a="MATRIX", title_b="TRANSFORMS", pen="read the columns",
    head='WHAT DOES<br><span class="hlwrap">IT DO?<b></b></span>', stamp_big="90°", stamp_small="turn")
SHORTS = [dict(title="Read any 2×2 matrix in 5 seconds", scenes=[0, 6], caption_hook="The columns tell you everything.")]
