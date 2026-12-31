"""Exponential form of complex numbers (SCX08)."""
from lib import graph, argand, circ, TICK, CROSS, hl, strike, frac, num
from math import sqrt

ID = "SCX08"
TITLE = "Exponential form"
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


def e(p): return "e<sup>" + p + "</sup>"

SCENES = []
SCENES.append(dict(padtop=110, label="The hook", layout="center", beats=[
  "e is about two point seven. Pi is about three point one. i is the square root of negative one. So what's e to the power of i pi?",
  "It looks like nonsense. How do you multiply something by itself an imaginary number of times?",
  "But the answer is negative one. Exactly. And once you see why, multiplying complex numbers turns into index laws."], els=[
  (0, "up", mono("Complex numbers · exponential form"), None, ""),
  (0, "pen", P(e("iπ") + " = ?"), "what's e to the", ""),
  (1, "up", '<div class="mid gap">An imaginary power?</div>', "How do you multiply", ""),
  (2, "stamp", '<div class="tag gap">Exactly −1</div>', "negative one. Exactly", ""),]))
SCENES.append(dict(padtop=50, label="Euler's formula", beats=[
  "Here's the key. Euler's formula. e to the i theta equals cos theta plus i sine theta.",
  "Why would that be true? Differentiate the right side. Cos becomes negative sine, and i sine becomes i cos.",
  "Negative one is i squared, so take out an i. That's i times cos theta plus i sine theta. So the derivative is i times what you started with.",
  "That's exactly how e to the i theta behaves. And when theta is zero, both sides are one. Same start, same rule for changing, so they're the same function.",
  "Now, polar form is r times cos theta plus i sine theta. So any complex number can be written as r e to the i theta. r is the modulus. Theta is the argument, in radians.",
  "That's exponential form. It's polar form with a shorter name."], els=[
  (0, "pen", '<div class="pen big2">' + hl(e("iθ") + " = cos θ + i sin θ") + '</div>', "e to the i theta equals", ""),
  (1, "pen", L(1, "derivative: −sin θ + i cos θ"), "Cos becomes", ""),
  (2, "pen", L(2, "= i(cos θ + i sin θ)"), "That's i times", ""),
  (3, "pen", L(3, "θ = 0: both sides = 1"), "And when theta", ""),
  (4, "up", res("z = r(cos θ + i sin θ) = <b>r" + e("iθ") + "</b>"), "So any complex", ""),
  (4, "up", '<div class="sm gap">r = |z|, &nbsp;θ = arg z, in radians</div>', "r is the modulus", ""),]))
SCENES.append(dict(padtop=70, label="Example 1 · converting", beats=[
  "Example one. Write one plus root three i in exponential form.",
  "The modulus is the square root of one plus three, which is two. It's in the first quadrant, and tan theta is root three, so the argument is pi on three.",
  "So it's two e to the i pi on three. That's it.",
  "Now go backwards. Write four e to the negative i pi on six in the form a plus b i.",
  "Use Euler's formula. Four times cos of negative pi on six, plus i sine of negative pi on six. That's four times, in brackets, root three on two minus a half i.",
  "So it's two root three, minus two i."],
  right=argand("g1", 520, 480, (-1, 4.6), (-2.7, 2.6), curves=[([(0, 0), (1, sqrt(3))], "blue"), ([(0, 0), (2 * sqrt(3), -2)], "maroon")], points=[(1, sqrt(3)), (2 * sqrt(3), -2)], labels=[(1.2, 1.9, "2, angle π/3", "start"), (3.4, -2.55, "4, angle −π/6", "middle")]), right_beat=5, right_at="So it's two", els=[
  (0, "pen", '<div class="pen">z = 1 + √3 i</div>', "one plus root", ""),
  (1, "pen", L(1, "|z| = 2, &nbsp;arg z = π/3", "wl s"), "The modulus is", ""),
  (2, "up", res("z = 2" + e("iπ/3"), "res s"), "So it's two e", ""),
  (3, "pen", '<div class="pen gap">w = 4' + e("−iπ/6") + '</div>', "Write four e", ""),
  (4, "pen", L(2, "= 4(cos(−π/6) + i sin(−π/6))", "wl s"), "Four times cos", ""),
  (4, "pen", L(3, "= 4(√3/2 − (1/2)i)", "wl s"), "That's four times", ""),
  (5, "up", res("w = 2√3 − 2i", "res s"), "So it's two root", ""),]))
SCENES.append(dict(padtop=70, label="Example 2 · index laws", beats=[
  "Example two. z equals six e to the two pi i on three. w equals two e to the i pi on six. Find z w, z over w, and the conjugate of z.",
  "To multiply, multiply the front numbers and add the powers. Six times two is twelve. Two pi on three plus pi on six is five pi on six. So it's twelve e to the five pi i on six.",
  "To divide, divide the front numbers and subtract the powers. Six over two is three. Two pi on three minus pi on six is pi on two. Three e to the i pi on two.",
  "And e to the i pi on two is just i. So z over w is three i.",
  "For the conjugate, the modulus stays, and the angle changes sign. Six e to the negative two pi i on three.",
  "So the pattern is simple. Multiply, add the angles. Divide, subtract them."], els=[
  (0, "pen", '<div class="pen">z = 6' + e("2πi/3") + ', &nbsp;w = 2' + e("iπ/6") + '</div>', "z equals six", ""),
  (1, "pen", L(1, "zw = 12" + e("i(2π/3 + π/6)") + " = " + hl("12" + e("5πi/6"))), "Six times two", ""),
  (2, "pen", L(2, "z/w = 3" + e("i(2π/3 − π/6)") + " = 3" + e("iπ/2")), "Six over two", ""),
  (3, "pen", L(3, "= " + hl("3i")), "So z over w", ""),
  (4, "pen", L(4, "conjugate: 6" + e("−2πi/3")), "Six e to the negative", ""),
  (5, "up", '<div class="sm gap">Multiply: add the angles. &nbsp;Divide: subtract them.</div>', "Multiply, add", ""),]))
SCENES.append(dict(padtop=80, label="Example 3 · big powers", beats=[
  "Example three. Find one plus i, to the power of eight. You really don't want to expand that.",
  "Exponential form. The modulus is root two, and the argument is pi on four.",
  "Raise it to the eight. Root two to the eight is sixteen, because root two squared is two, and two to the four is sixteen. And eight times pi on four is two pi.",
  "So it's sixteen e to the two pi i. Two pi is one full turn, so e to the two pi i is one.",
  "The answer is sixteen. That power step is De Moivre's theorem. In exponential form, it's just an index law."], els=[
  (0, "pen", P("(1 + i)⁸", "pen big2"), "one plus i", ""),
  (1, "pen", L(1, "1 + i = √2" + e("iπ/4")), "The modulus is", ""),
  (2, "pen", L(2, "(√2)⁸" + e("8 × iπ/4") + " = 16" + e("2πi")), "Root two to the eight", ""),
  (3, "pen", L(3, e("2πi") + " = 1 &nbsp;(one full turn)"), "Two pi is one", ""),
  (4, "up", res("(1 + i)⁸ = <b>16</b>"), "The answer is", ""),]))
SCENES.append(dict(padtop=80, label="Back to the hook", beats=[
  "Back to e to the i pi. Put theta equals pi into Euler's formula, e to the i theta equals cos theta plus i sine theta.",
  "e to the i pi is cos pi, plus i sine pi. Cos pi is negative one. Sine pi is zero. So it's negative one.",
  "On the picture, e to the i theta is always on the unit circle. Theta just tells you how far round to go. Pi is half a turn, so you land on negative one.",
  "So an imaginary power isn't repeated multiplying. It's a rotation. Add one to both sides, and you get the most famous equation in maths. e to the i pi, plus one, equals zero."],
  right=argand("g2", 540, 520, (-1.6, 1.6), (-1.5, 1.6), curves=[(circ(0, 0, 1), "ink"), (circ(0, 0, 1, 0, 180), "blue")], points=[(1, 0), (-1, 0)], labels=[(1.08, -0.2, "1", "start"), (-1.08, -0.2, "−1", "end"), (0.55, 1.05, "half a turn", "start")]), right_beat=2, right_at="On the picture", els=[
  (0, "pen", L(1, e("iθ") + " = cos θ + i sin θ"), "e to the i theta equals", ""),
  (1, "pen", L(2, e("iπ") + " = cos π + i sin π"), "e to the i pi is", ""),
  (1, "pen", L(3, "= −1 + 0i = " + hl("−1")), "So it's negative", ""),
  (3, "up", res(e("iπ") + " + 1 = 0"), "you get the most", ""),]))
SCENES.append(dict(padtop=80, label="Mistakes that cost marks", layout="mistakes", beats=[
  "Now, the mistakes that cost marks.",
  "Mistake one. Adding with index laws. For e to the i pi on two, plus e to the i pi, students add the powers.",
  "Adding powers is for multiplying. To add, go back to a plus b i. That's i, plus negative one.",
  "Mistake two. Leaving a negative in front. Students say negative two e to the i pi on three has modulus negative two.",
  "A modulus can't be negative. Negative one is half a turn, so change the angle by pi. Pi on three minus pi is negative two pi on three. The modulus is two."], els=[
  (0, "up", '<div class="mid mr">Mistakes that cost marks</div>', None, ""),
  (1, "up", '<div class="mono gap">Mistake 1 · <span style="text-transform:none">' + e("iπ/2") + ' + ' + e("iπ") + '</span></div>', None, ""),
  (1, "pen", bad("= " + e("3πi/2")), "students add", ""),
  (2, "pen", good("= i + (−1) = −1 + i"), "That's i, plus", ""),
  (3, "up", '<div class="mono gap">Mistake 2 · <span style="text-transform:none">−2' + e("iπ/3") + '</span></div>', None, ""),
  (3, "pen", bad("modulus −2"), "has modulus negative", ""),
  (4, "pen", good("= 2" + e("−2πi/3") + ", modulus 2"), "Pi on three minus", ""),]))
SCENES.append(dict(padtop=0, label="Exam-style question", pause=1, beats=[
  "Here's an exam style question. Part a. Show that e to the i theta, plus e to the negative i theta, equals two cos theta. Part b. Hence write cos cubed theta in terms of cos three theta and cos theta.",
  "Pause the video and have a go first.",
  "Welcome back. Part a. The first is cos theta plus i sine theta. The second is cos theta minus i sine theta, because cos is even and sine is odd. Add them. The sines cancel, and you get two cos theta.",
  "Part b. Cube both sides. Eight cos cubed theta equals e to the i theta plus e to the negative i theta, all cubed.",
  "Expand with one, three, three, one. The powers go three i theta, i theta, negative i theta, negative three i theta.",
  "Pair them up using part a. The outside pair is two cos three theta. The inside pair is three lots of two cos theta. Six cos theta.",
  "Divide by eight. Cos cubed theta is a quarter cos three theta, plus three quarters cos theta. That form is easy to integrate."], els=[
  (0, "up", exam("(a) Show " + e("iθ") + " + " + e("−iθ") + " = 2 cos θ. (b) Hence write cos³θ in terms of cos 3θ and cos θ."), None, ""),
  (2, "pen", L(1, "(cos θ + i sin θ) + (cos θ − i sin θ)", "wl s"), "The first is", ""),
  (2, "up", res("(a) = 2 cos θ", "res s"), "you get two", ""),
  (3, "pen", L(2, "8cos³θ = (" + e("iθ") + " + " + e("−iθ") + ")³", "wl s"), "Eight cos cubed", ""),
  (4, "pen", L(3, "= " + e("3iθ") + " + 3" + e("iθ") + " + 3" + e("−iθ") + " + " + e("−3iθ"), "wl s"), "Expand with", ""),
  (5, "pen", L(4, "= 2 cos 3θ + 6 cos θ", "wl s"), "Pair them up", ""),
  (6, "up", res("(b) cos³θ = (1/4) cos 3θ + (3/4) cos θ", "res s"), "Cos cubed theta is", ""),]))
SCENES.append(dict(padtop=130, label="Summary", layout="center", beats=[
  "So, r e to the i theta is polar form with a shorter name. Multiply, and the angles add. Divide, and they subtract. Take a power, and the angle multiplies. But to add two complex numbers, go back to a plus b i.",
  "Next up is roots of complex numbers.",
  SIGN], els=[
  (0, "up", '<div class="big">' + hl("z = r" + e("iθ")) + '</div>', None, ""),
  (0, "up", srow("× and ÷", "add or subtract the angles"), "the angles add", ""),
  (0, "up", srow("zⁿ", "= rⁿ" + e("inθ"), "pn"), "Take a power", ""),
  (0, "up", srow("+ and −", "go back to a + bi", "mr"), "But to add", ""),
  (1, "stamp", '<div class="tag gap">Next up: Roots of complex numbers →</div>', None, ""),]))

YT = dict(title="Exponential Form of Complex Numbers: Why e^(iπ) = −1",
    hook="Euler's formula and the exponential form of a complex number: converting to and from a + bi, multiplying, dividing and powers with index laws, and writing cos³θ using multiple angles.",
    chapters=["What is e to the iπ?", "Euler's formula and why it works", "Example 1: converting both ways", "Example 2: multiplying and dividing", "Example 3: (1 + i)⁸",
              "Back to e^(iπ)", "Common mistakes that cost marks", "Exam-style question: cos³θ", "Summary"],
    covered=["Euler's formula", "Writing complex numbers in exponential form", "Multiplying, dividing and conjugates with index laws", "Powers of complex numbers", "Using e^(iθ) + e^(−iθ) = 2 cos θ"],
    assumes="modulus and argument, and polar form",
    problems=[(2, "Write 1 + √3 i in exponential form, and 4e^(−iπ/6) in the form a + bi."), (3, "For z = 6e^(2πi/3) and w = 2e^(iπ/6), find zw, z/w and the conjugate of z."),
              (4, "Find (1 + i)⁸."), (7, "Show e^(iθ) + e^(−iθ) = 2 cos θ, and hence write cos³θ in terms of cos 3θ and cos θ.")],
    tags=["exponential form of complex numbers", "euler's formula", "euler's identity", "e to the i pi", "complex numbers", "de moivre's theorem", "polar form", "cos cubed theta",
          "extension 2", "specialist maths"],
    hashtags=["maths", "complexnumbers", "euler"])
THUMB = dict(title_a="EXPONENTIAL", title_b="FORM", pen="e<sup style=\"font-size:.68em;line-height:0\">iπ</sup> + 1 = 0",
    head='IT\'S JUST<br><span class="hlwrap">A TURN<b></b></span>', stamp_big="−1", stamp_small="exactly")
SHORTS = [dict(title="Why e to the i pi is exactly −1", scenes=[0, 5], caption_hook="An imaginary power is a rotation.")]
