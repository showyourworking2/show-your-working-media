"""The Argand plane: modulus and argument (SCX02)."""
from lib import graph, argand, circ, TICK, CROSS, hl, strike, frac, num
from math import sqrt

ID = "SCX02"
TITLE = "The Argand plane"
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


ZB = '<span style="display:inline-block;line-height:.72;border-top:.075em solid currentColor">z</span>'

SCENES = []
SCENES.append(dict(padtop=80, label="The hook", layout="center", beats=[
  "What's the argument of negative one plus i? Your calculator says inverse tan of negative one, which is negative pi on four.",
  "That angle points down and to the right. But negative one plus i is up and to the left. The calculator gave you the exact opposite direction.",
  "It isn't broken. You just have to look at the picture first. Let's fix this for good."], els=[
  (0, "up", mono("Complex numbers · the Argand plane"), None, ""),
  (0, "pen", P("z = −1 + i", "pen big2"), "negative one plus i", ""),
  (0, "pen", '<div class="pen big2">' + strike("arg z = −π/4") + '</div>', "which is negative pi", ""),
  (1, "up", argand("g0", 420, 320, (-1.7, 1.7), (-1.25, 1.35), curves=[([(0, 0), (-1, 1)], "blue"), ([(0, 0), (1, -1)], "maroon")], points=[(-1, 1)], labels=[(-1.1, 1.15, "z", "end")]), "That angle points", ""),
  (2, "stamp", '<div class="tag gap">Look at the picture first.</div>', "look at the picture", ""),]))
SCENES.append(dict(padtop=60, label="The Argand plane", beats=[
  "To plot a complex number a plus b i, go a across and b up. The horizontal axis is the real axis. The vertical one is the imaginary axis.",
  "The modulus is the distance from the origin to z. It's Pythagoras. The square root of a squared plus b squared.",
  "The argument is the angle, measured from the positive real axis. Anticlockwise is positive. Clockwise is negative.",
  "You could keep going round forever, so we pick one answer. The principal argument, capital Arg, is greater than negative pi, and at most pi.",
  "Zero is the odd one out. Its modulus is zero, and it has no argument, because it doesn't point anywhere."],
  right=argand("g1", 580, 480, (-1, 5), (-1, 4), curves=[([(0, 0), (4, 3)], "blue"), ([(4, 0), (4, 3)], "ink"), (circ(0, 0, 1, 0, 36.87), "maroon")], points=[(4, 3)],
    labels=[(4.1, 3.3, "a + bi", "middle"), (1.8, 1.9, "|z|", "end"), (1.2, 0.3, "arg z", "start"), (2.6, -0.5, "a", "middle"), (4.2, 1.5, "b", "start")]), right_beat=0, right_at="go a across", els=[
  (0, "pen", L(1, "z = a + bi &nbsp;at&nbsp; (a, b)"), "go a across", ""),
  (1, "pen", L(2, "|z| = " + hl("√(a² + b²)")), "The square root", ""),
  (2, "pen", L(3, "arg z: angle from the +Re axis"), "The argument is", ""),
  (3, "pen", L(4, "−π &lt; Arg z ≤ π"), "is greater than", ""),
  (4, "up", '<div class="sm">z = 0: modulus 0, no argument.</div>', "Its modulus is zero", ""),]))
SCENES.append(dict(padtop=80, label="Example 1 · first quadrant", beats=[
  "Example one. z equals one plus root three i. Find the modulus and the argument.",
  "The modulus is the square root of one squared plus root three squared. That's root four, which is two.",
  "Now plot it. One across, about one point seven up. It's in the first quadrant, so inverse tan works straight away.",
  "Tan theta is root three over one. So the argument is pi on three."],
  right=argand("g2", 480, 500, (-0.8, 2.4), (-0.7, 2.4), curves=[([(0, 0), (1, sqrt(3))], "blue"), (circ(0, 0, 0.45, 0, 60), "maroon")], points=[(1, sqrt(3))], labels=[(1.1, 1.85, "1 + √3i", "start"), (0.55, 0.25, "π/3", "start")]), right_beat=2, right_at="Now plot it", els=[
  (0, "pen", P("z = 1 + √3 i", "pen big2"), "z equals one", ""),
  (1, "pen", L(1, "|z| = √(1 + 3) = " + hl("2")), "The modulus is", ""),
  (2, "pen", L(2, "first quadrant"), "It's in the first", ""),
  (3, "pen", L(3, "tan θ = √3"), "Tan theta is", ""),
  (3, "up", res("|z| = 2, &nbsp;Arg z = π/3"), "So the argument", ""),]))
SCENES.append(dict(padtop=40, label="Example 2 · the other quadrants", beats=[
  "In the other quadrants, find the reference angle first. That's the acute angle between z and the real axis. Ignore the minus signs, and take inverse tan of b over a.",
  "Then use the picture. First quadrant, it's alpha. Second, pi minus alpha. Third, alpha minus pi. Fourth, negative alpha.",
  "Example two. z equals negative two root three, minus two i.",
  "The modulus is the square root of twelve plus four. Four.",
  "The reference angle has tan of two over two root three, which is one over root three. So alpha is pi on six.",
  "Both parts are negative, so it's the third quadrant. The argument is pi on six minus pi. That's negative five pi on six.",
  "If z is on an axis, don't calculate anything. Negative three points left, so its argument is pi. Negative two i points down, so it's negative pi on two."],
  right=argand("g3", 540, 440, (-4.6, 2.4), (-3.2, 2.4), curves=[([(0, 0), (-2 * sqrt(3), -2)], "blue"), (circ(0, 0, 1.2, 180, 210), "ink"), (circ(0, 0, 0.75, 0, -150), "maroon")], points=[(-2 * sqrt(3), -2)], labels=[(-3.3, -2.7, "z", "middle"), (-1.4, -0.42, "α", "end"), (0.55, -1, "−5π/6", "start")]), right_beat=5, right_at="it's the third quadrant", els=[
  (0, "up", '<div class="sm">Reference angle: &nbsp;α = tan⁻¹ |b/a|</div>', "take inverse tan", ""),
  (1, "up", '<div class="sm">Q1: α &nbsp; Q2: π − α &nbsp; Q3: α − π &nbsp; Q4: −α</div>', "First quadrant", ""),
  (2, "pen", '<div class="pen gap">z = −2√3 − 2i</div>', "z equals negative", ""),
  (3, "pen", L(1, "|z| = √(12 + 4) = " + hl("4"), "wl s"), "The modulus is", ""),
  (4, "pen", L(2, "tan α = 2/(2√3) = 1/√3, &nbsp;α = π/6", "wl s"), "The reference angle", ""),
  (5, "up", res("Arg z = π/6 − π = <b>−5π/6</b>", "res s"), "The argument is", ""),
  (6, "up", '<div class="sm">On an axis: &nbsp;Arg(−3) = π, &nbsp;Arg(−2i) = −π/2</div>', "Negative three points", ""),]))
SCENES.append(dict(padtop=70, label="Example 3 · adding and conjugates", beats=[
  "Example three. What do adding and conjugating look like? Take z equals three plus i, and w equals one plus two i.",
  "The sum is four plus three i. On the picture, it's the diagonal of a parallelogram. Complex numbers add exactly like vectors. We'll get to the dashed one below the axis in a second.",
  "The difference, z minus w, is two minus i. Its modulus is root five, and that's the distance between z and w.",
  "The conjugate of z is three minus i. Flip the sign of the imaginary part, and you've reflected z in the real axis.",
  "That's the dashed line. So the conjugate has the same modulus, and the opposite argument, as long as z isn't a negative real number."],
  right=argand("g4", 580, 520, (-0.8, 5), (-1.6, 3.7), curves=[([(0, 0), (3, 1)], "blue"), ([(0, 0), (1, 2)], "blue"), ([(0, 0), (4, 3)], "maroon")], dashed=[([(3, 1), (4, 3), (1, 2)], "ink"), ([(0, 0), (3, -1)], "ink")], points=[(3, 1), (1, 2), (4, 3), (3, -1)],
    labels=[(3.2, 0.75, "z", "start"), (0.8, 2.25, "w", "end"), (4.1, 3.3, "z + w", "middle"), (3.2, -1.15, "conjugate", "start")]), right_beat=1, right_at="On the picture", els=[
  (0, "pen", '<div class="pen">z = 3 + i, &nbsp;w = 1 + 2i</div>', "z equals three", ""),
  (1, "pen", L(1, "z + w = 4 + 3i"), "The sum is", ""),
  (2, "pen", L(2, "|z − w| = |2 − i| = √5"), "The difference", ""),
  (2, "up", '<div class="sm">|z − w| is the ' + hl("distance") + ' from z to w.</div>', "that's the distance", ""),
  (3, "pen", L(3, ZB + " = 3 − i"), "The conjugate of z", ""),
  (4, "up", res("same modulus, opposite argument"), "same modulus", ""),]))
SCENES.append(dict(padtop=70, label="Back to the hook", beats=[
  "Back to negative one plus i. Picture first. One left, one up. So it's in the second quadrant.",
  "The modulus is the square root of one plus one. Root two.",
  "Reference angle. Ignore the minus sign. Inverse tan of one is pi on four.",
  "Second quadrant means pi minus that. So the argument is three pi on four. Not negative pi on four.",
  "Your calculator only sees b over a, and negative one plus i has the same b over a as one minus i. The picture tells them apart."],
  right=argand("g5", 540, 500, (-2, 1.6), (-1.5, 1.9), curves=[([(0, 0), (-1, 1)], "blue"), (circ(0, 0, 0.45, 0, 135), "maroon")], dashed=[([(0, 0), (1, -1)], "ink")], points=[(-1, 1)], opens=[(1, -1)], labels=[(-1.1, 1.2, "−1 + i", "end"), (0.4, 0.45, "arg z", "start"), (0.9, -1.25, "1 − i", "end")]), right_beat=0, right_at="Picture first", els=[
  (0, "pen", P("z = −1 + i", "pen big2"), "negative one plus i", ""),
  (0, "pen", L(1, "second quadrant"), "So it's in the", ""),
  (1, "pen", L(2, "|z| = √2"), "Root two", ""),
  (2, "pen", L(3, "α = tan⁻¹ 1 = π/4"), "Inverse tan of one", ""),
  (3, "up", res("Arg z = π − π/4 = <b>3π/4</b>"), "So the argument", ""),]))
SCENES.append(dict(padtop=80, label="Mistakes that cost marks", layout="mistakes", beats=[
  "Now, the mistakes that cost marks.",
  "Mistake one. Putting the i into Pythagoras. For three minus four i, students square negative four i, get negative sixteen, and end up with the root of negative seven.",
  "Only use the numbers. Three and negative four. The root of nine plus sixteen is five. A modulus is a distance, so it's never negative and never imaginary.",
  "Mistake two. Going past pi. For negative one minus i, students say five pi on four.",
  "The direction is right, but it isn't the principal argument. Take off two pi. It's negative three pi on four."], els=[
  (0, "up", '<div class="mid mr">Mistakes that cost marks</div>', None, ""),
  (1, "up", '<div class="mono gap">Mistake 1 · <span style="text-transform:none">|3 − 4i|</span></div>', None, ""),
  (1, "pen", bad("√(3² + (−4i)²) = √(−7)"), "students square", ""),
  (2, "pen", good("√(3² + (−4)²) = 5"), "The root of nine", ""),
  (3, "up", '<div class="mono gap">Mistake 2 · <span style="text-transform:none">Arg(−1 − i)</span></div>', None, ""),
  (3, "pen", bad("5π/4"), "students say", ""),
  (4, "pen", good("5π/4 − 2π = −3π/4"), "Take off two", ""),]))
SCENES.append(dict(padtop=0, label="Exam-style question", pause=1, beats=[
  "Here's an exam style question. z equals two minus two root three i. Part a. Find the modulus and principal argument of z. Part b. Plot z, its conjugate, and their sum. Part c. Find the distance between z and its conjugate.",
  "Pause the video and have a go first.",
  "Welcome back. Part a. The modulus is the square root of four plus twelve, which is four.",
  "The reference angle has tan of root three, so it's pi on three. Real part positive, imaginary part negative. That's the fourth quadrant, so the argument is negative pi on three.",
  "Part b. The conjugate is two plus two root three i. Add them, and the imaginary parts cancel. The sum is four, on the real axis.",
  "On the plot, z and its conjugate are reflections of each other, and four is the far corner of the parallelogram.",
  "Part c. z minus its conjugate is negative four root three i. So the distance is four root three."],
  right=argand("g6", 480, 460, (-1, 5.2), (-4.2, 4.4), curves=[([(0, 0), (2, -2 * sqrt(3))], "blue"), ([(0, 0), (2, 2 * sqrt(3))], "blue")], dashed=[([(2, -2 * sqrt(3)), (4, 0), (2, 2 * sqrt(3))], "ink")], points=[(2, -2 * sqrt(3)), (2, 2 * sqrt(3)), (4, 0)], labels=[(2.3, -3.7, "z", "start"), (2.3, 3.6, "conjugate", "start"), (4.1, -0.7, "4", "start")]), right_beat=5, right_at="On the plot", els=[
  (0, "up", exam("z = 2 − 2√3 i. (a) Find |z| and Arg z. (b) Plot z, its conjugate, and their sum. (c) Find the distance between z and its conjugate."), None, ""),
  (2, "pen", L(1, "|z| = √(4 + 12) = " + hl("4"), "wl s"), "The modulus is", ""),
  (3, "pen", L(2, "tan α = √3, &nbsp;α = π/3, &nbsp;Q4", "wl s"), "The reference angle", ""),
  (3, "up", res("(a) |z| = 4, &nbsp;Arg z = −π/3", "res s"), "so the argument is", ""),
  (4, "pen", L(3, "z + " + ZB + " = " + hl("4"), "wl s"), "The sum is", ""),
  (6, "pen", L(4, "z − " + ZB + " = −4√3 i", "wl s"), "z minus its", ""),
  (6, "up", res("(c) distance = 4√3", "res s"), "So the distance", ""),]))
SCENES.append(dict(padtop=130, label="Summary", layout="center", beats=[
  "So, plot it first. The modulus is Pythagoras, with no i. For the argument, find the reference angle, then let the quadrant decide. And keep it between negative pi and pi.",
  "Next up is polar form, where modulus and argument do the multiplying for you.",
  SIGN], els=[
  (0, "up", '<div class="big">' + hl("Plot it first.") + '</div>', None, ""),
  (0, "up", srow("|z|", "√(a² + b²), no i"), "The modulus is", ""),
  (0, "up", srow("α", "tan⁻¹ |b/a|, then the quadrant", "pn"), "find the reference", ""),
  (0, "up", srow("Arg z", "above −π, up to π", "mr"), "And keep it", ""),
  (1, "stamp", '<div class="tag gap">Next up: Polar form →</div>', None, ""),]))

YT = dict(title="Argand Plane: Why arg(−1 + i) Isn't −π/4",
    hook="How to plot complex numbers on the Argand plane and find the modulus and principal argument in every quadrant, plus what adding and conjugating look like.",
    chapters=["The calculator's wrong answer", "Plotting, modulus and argument", "Example 1: first quadrant", "Example 2: the other quadrants", "Example 3: adding and conjugates",
              "Back to −1 + i", "Common mistakes that cost marks", "Exam-style question", "Summary"],
    covered=["Plotting complex numbers on the Argand plane", "Finding the modulus", "Finding the principal argument in all four quadrants", "Adding complex numbers as vectors", "The conjugate as a reflection"],
    assumes="basic complex number arithmetic and exact trig values",
    problems=[(2, "Find the modulus and argument of 1 + √3 i."), (3, "Find the modulus and principal argument of −2√3 − 2i."), (4, "For z = 3 + i and w = 1 + 2i, find z + w and |z − w|."),
              (5, "Find the principal argument of −1 + i."), (7, "z = 2 − 2√3 i. Find |z|, Arg z, and the distance between z and its conjugate.")],
    tags=["argand plane", "argand diagram", "modulus and argument", "principal argument", "complex numbers", "complex conjugate", "modulus of a complex number",
          "specialist maths", "extension 2"],
    hashtags=["maths", "complexnumbers", "specialistmaths"])
THUMB = dict(title_a="ARGAND", title_b="PLANE", pen="z = −1 + i",
    head='PLOT IT<br><span class="hlwrap">FIRST<b></b></span>', stamp_big="3π/4", stamp_small="up, left")
SHORTS = [dict(title="Your calculator gets this angle wrong", scenes=[0, 5], caption_hook="Plot it before you touch inverse tan.")]
