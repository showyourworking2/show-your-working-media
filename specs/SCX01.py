"""Introduction to complex numbers (SCX01)."""
from lib import graph, TICK, CROSS, hl, strike, frac, num

ID = "SCX01"
TITLE = "Introduction to complex numbers"
FOOTER = "Complex numbers"

ZB = '<span style="text-decoration:overline">z</span>'   # z bar (conjugate)

SCENES = []
SCENES.append(dict(padtop=150, beats=[
    "Solve x squared, minus four x, plus thirteen equals zero.",
    "Put it into the quadratic formula and you hit the square root of negative thirty six. It's tempting to stop there and write no real solutions.",
    "That's true, but there are still two solutions. They're just not real numbers. By the end of this video, you'll find them in a few lines."],
  label="The hook", layout="center", els=[
  (0, "up",  '<div class="mono">Complex numbers · solve it</div>', None, ""),
  (0, "pen", '<div class="pen huge">x² − 4x + 13 = 0</div>', "Solve", ""),
  (1, "up",  '<div class="mid mr">√(−36) = ?</div>', "square root of negative", ""),
  (1, "stamp", '<div class="tag">No real solutions?</div>', "no real solutions", ""),
  (2, "up",  '<div class="big gap">' + hl('x = 2 ± 3i') + '</div>', "two solutions", ""),
  (2, "up",  '<div class="mono">Complex numbers · a few lines</div>', "a few lines", ""),]))
SCENES.append(dict(padtop=160, beats=[
    "Here's the idea. No real number squares to give a negative. So mathematicians made a new number that does.",
    "It's called i. And i squared equals negative one.",
    "That's all you need. The square root of negative thirty six is six i, because six i, squared, is thirty six times i squared, which is negative thirty six.",
    "And powers of i go round in a cycle of four. i, negative one, negative i, one, then back to i."],
  label="The idea", layout="center", els=[
  (0, "up",  '<div class="mono">The imaginary unit</div>', None, ""),
  (0, "up",  '<div class="sm">No real number squared is negative.</div>', "No real number", ""),
  (1, "pen", '<div class="pen huge">' + hl('i² = −1') + '</div>', "i squared equals", ""),
  (2, "pen", '<div class="pen">√(−36) = 6i, since (6i)² = 36i² = −36</div>', "The square root of negative thirty six", ""),
  (3, "up",  '<div class="sm gap">i¹ = i · i² = −1 · i³ = −i · i⁴ = 1 · i⁵ = i</div>', "cycle of four", ""),]))
SCENES.append(dict(padtop=110, beats=[
    "Every complex number can be written as a plus b i, where a and b are real. That's called Cartesian form, and we usually call the number z.",
    "a is the real part, written Re of z. b is the imaginary part, written Im of z.",
    "So for z equals three minus two i, the real part is three, and the imaginary part is negative two. Just the number. No i.",
    "Two complex numbers are equal only when their real parts match and their imaginary parts match. That's how you'll solve for unknowns later."],
  label="Cartesian form", els=[
  (0, "up",  '<div class="mono">Cartesian form</div>', None, ""),
  (0, "pen", '<div class="pen huge">z = a + bi</div>', "plus b i", ""),
  (0, "up",  '<div class="sm">a and b are real numbers</div>', "a and b are real", ""),
  (1, "pen", '<div class="wl">' + num(1) + '<span class="pen">Re(z) = a</span></div>', "real part", ""),
  (1, "pen", '<div class="wl">' + num(2) + '<span class="pen">Im(z) = b</span></div>', "imaginary part", ""),
  (2, "pen", '<div class="wl">' + num(3) + '<span class="pen">z = 3 − 2i: Re = 3, Im = ' + hl('−2') + '</span></div>', "So for z", ""),
  (3, "up",  '<div class="res">' + TICK + '<span class="sm">a + bi = c + di ⇔ a = c and b = d</span></div>', "Two complex numbers", ""),]))
SCENES.append(dict(padtop=130, beats=[
    "Adding and subtracting is just collecting like terms. Real with real, imaginary with imaginary. Subtracting works the same way.",
    "Three plus two i, plus one minus five i. Three plus one is four. Two i minus five i is negative three i. So it's four minus three i.",
    "Multiplying works like expanding brackets. Three plus two i, times one minus five i.",
    "Three times one is three. Three times negative five i is negative fifteen i. Two i times one is two i. And two i times negative five i is negative ten i squared.",
    "Now the key move. i squared is negative one, so negative ten i squared is negative ten times negative one, which is plus ten.",
    "Three plus ten is thirteen, and negative fifteen i plus two i is negative thirteen i. The answer is thirteen minus thirteen i."],
  label="Add, subtract, multiply", els=[
  (0, "up",  '<div class="mono">Add, subtract, multiply</div>', None, ""),
  (1, "pen", '<div class="wl">' + num(1) + '<span class="pen">(3 + 2i) + (1 − 5i) = ' + hl('4 − 3i') + '</span></div>', "Three plus two i, plus", ""),
  (2, "pen", '<div class="wl">' + num(2) + '<span class="pen">(3 + 2i)(1 − 5i)</span></div>', "Three plus two i, times", ""),
  (3, "pen", '<div class="wl">' + num(3) + '<span class="pen">= 3 − 15i + 2i − 10i²</span></div>', "Three times one", ""),
  (4, "pen", '<div class="wl">' + num(4) + '<span class="pen">= 3 − 15i + 2i + 10</span></div>', "i squared is negative one", ""),
  (5, "pen", '<div class="wl">' + num(5) + '<span class="pen">= ' + hl('13 − 13i') + '</span></div>', "The answer", ""),]))
SCENES.append(dict(padtop=20, beats=[
    "The conjugate of a complex number flips the sign of the imaginary part. The conjugate of a plus b i is a minus b i. We write it as z bar.",
    "Here's why it matters. Multiply a complex number by its conjugate, and the i's disappear. a plus b i, times a minus b i, is a squared plus b squared. Always real.",
    "That's how we divide. Seven plus four i, divided by two minus i. Multiply the top and the bottom by the conjugate of the bottom, two plus i.",
    "Top: seven plus four i, times two plus i. That's fourteen, plus seven i, plus eight i, plus four i squared, which is ten plus fifteen i.",
    "Bottom: two squared plus one squared, which is five.",
    "Ten over five is two, and fifteen over five is three. So the answer is two plus three i."],
  label="Conjugates and dividing", els=[
  (0, "up",  '<div class="mono">Conjugates and dividing</div>', None, ""),
  (0, "pen", '<div class="wl s"><span class="num ghost"></span><span class="pen">z = a + bi ⇒ ' + ZB + ' = a − bi</span></div>', "The conjugate of a plus", ""),
  (1, "pen", '<div class="wl s">' + num(1) + '<span class="pen">(a + bi)(a − bi) = ' + hl('a² + b²') + '</span></div>', "Multiply a complex number", ""),
  (2, "pen", '<div class="wl s">' + num(2) + '<span class="pen">' + frac('7 + 4i', '2 − i') + ' × ' + frac('2 + i', '2 + i') + '</span></div>', "Seven plus four i", ""),
  (3, "pen", '<div class="wl s">' + num(3) + '<span class="pen">top: 14 + 7i + 8i + 4i² = 10 + 15i</span></div>', "Top", ""),
  (4, "pen", '<div class="wl s">' + num(4) + '<span class="pen">bottom: 2² + 1² = 5</span></div>', "Bottom", ""),
  (5, "pen", '<div class="wl s">' + num(5) + '<span class="pen">' + frac('10 + 15i', '5') + ' = ' + hl('2 + 3i') + '</span></div>', "So the answer", ""),]))
SCENES.append(dict(padtop=30, beats=[
    "Now back to the opening question. x squared, minus four x, plus thirteen equals zero.",
    "a is one, b is negative four, and c is thirteen. The discriminant is sixteen minus fifty two, which is negative thirty six. Negative, so no real roots. The parabola never touches the x axis.",
    "But now we can keep going. x equals four, plus or minus the square root of negative thirty six, all over two.",
    "Using i, the square root of negative thirty six is six i, because six i, squared, is thirty six times i squared, which is negative thirty six. So x equals four plus or minus six i, over two.",
    "Divide both parts by two. x equals two plus three i, or two minus three i.",
    "Notice the two answers are conjugates of each other. When a quadratic has real coefficients, non-real roots always come in conjugate pairs."],
  label="Back to the hook", right=graph("c5", 560, 500, (-1, 5), (-2, 16), [(lambda x: x*x - 4*x + 13, "blue")]), right_beat=1, right_at="The parabola never touches", els=[
  (0, "up",  '<div class="mono">Back to the opening question</div>', None, ""),
  (0, "pen", '<div class="pen big2">x² − 4x + 13 = 0</div>', "x squared", ""),
  (1, "pen", '<div class="wl s">' + num(1) + '<span class="pen">Δ = (−4)² − 4(1)(13) = −36</span></div>', "The discriminant", ""),
  (2, "pen", '<div class="wl s">' + num(2) + '<span class="pen">x = ' + frac('4 ± √(−36)', '2') + '</span></div>', "x equals four", ""),
  (3, "pen", '<div class="wl s">' + num(3) + '<span class="pen">x = ' + frac('4 ± 6i', '2') + '</span></div>', "So x equals four", ""),
  (4, "stamp", '<div class="answer">' + hl('x = 2 ± 3i') + '</div>', "Divide both parts", ""),
  (5, "up",  '<div class="res s">' + TICK + '<span class="sm">Non-real roots come in conjugate pairs</span></div>', "conjugate pairs", ""),]))
SCENES.append(dict(padtop=120, beats=[
    "Now, the mistakes that cost marks.",
    "Mistake one. Forgetting that i squared is negative one. In the multiplication earlier, some students write negative ten i squared as negative ten, and get negative seven minus thirteen i.",
    "But i squared is negative one, so negative ten i squared is plus ten. The right answer is thirteen minus thirteen i.",
    "Mistake two. Saying the imaginary part of three minus two i is negative two i.",
    "The imaginary part is a real number. It's just the number in front of the i. Im of z is negative two."],
  label="Mistakes that cost marks", layout="mistakes", els=[
  (0, "up",  '<div class="mid mr">Mistakes that cost marks</div>', None, ""),
  (1, "up",  '<div class="mono gap">Mistake 1 · forgetting i² = −1</div>', None, ""),
  (1, "pen", '<div class="mrow"><div class="wrong">' + CROSS + '<span class="pen">' + strike('−10i² = −10') + '</span></div></div>', "some students write", ""),
  (2, "pen", '<div class="mrow"><div class="right">' + TICK + '<span class="pen">−10i² = −10(−1) = +10</span></div></div>', "so negative ten i squared", ""),
  (3, "up",  '<div class="mono gap">Mistake 2 · the imaginary part</div>', None, ""),
  (3, "pen", '<div class="mrow"><div class="wrong">' + CROSS + '<span class="pen">' + strike('Im(3 − 2i) = −2i') + '</span></div></div>', "Saying", ""),
  (4, "pen", '<div class="mrow"><div class="right">' + TICK + '<span class="pen">Im(3 − 2i) = −2</span></div></div>', "Im of z", ""),]))
SCENES.append(dict(padtop=0, beats=[
    "Here's an exam style question to finish. Find the real numbers a and b such that a plus b i, times two minus i, equals seven minus i.",
    "Pause the video and have a go first.",
    "Welcome back. Expand the left side. Two a, minus a i, plus two b i, minus b i squared.",
    "Minus b i squared is plus b. So group it: two a plus b, plus, two b minus a, all times i.",
    "Now equate the parts. Real parts: two a plus b equals seven. Imaginary parts: two b minus a equals negative one.",
    "From the second equation, a equals two b plus one. Substitute into the first: four b plus two, plus b, equals seven. So five b equals five, and b equals one.",
    "Then a equals two times one, plus one, which is three.",
    "Quick check. Three plus i, times two minus i, is six minus three i plus two i minus i squared. That's six minus i plus one, which is seven minus i. It works."],
  label="Exam-style question", pause=1, els=[
  (0, "up",  '<div class="qbox"><span class="tag small">Exam-style</span><span class="qtext">Find the real numbers a and b such that (a + bi)(2 − i) = 7 − i.</span></div>', None, ""),
  (2, "pen", '<div class="wl s">' + num(1) + '<span class="pen">2a − ai + 2bi − bi²</span></div>', "Expand", ""),
  (3, "pen", '<div class="wl s">' + num(2) + '<span class="pen">= (2a + b) + (2b − a)i</span></div>', "So group it", ""),
  (4, "pen", '<div class="wl s">' + num(3) + '<span class="pen">Re: 2a + b = 7 · Im: 2b − a = −1</span></div>', "Real parts", ""),
  (5, "pen", '<div class="wl s">' + num(4) + '<span class="pen">a = 2b + 1 ⇒ 2(2b + 1) + b = 7 ⇒ b = 1</span></div>', "Substitute", ""),
  (6, "pen", '<div class="wl s">' + num(5) + '<span class="pen">a = 2(1) + 1 ⇒</span><span class="pen ans">' + hl('a = 3, b = 1') + '</span></div>', "which is three", ""),
  (7, "up",  '<div class="res s">' + TICK + '<span class="sm">(3 + i)(2 − i) = 6 − 3i + 2i − i² = 6 − i + 1 = 7 − i</span></div>', "Quick check", ""),]))
SCENES.append(dict(padtop=170, beats=[
    "So, complex numbers in one line. i squared equals negative one. Write every number as a plus b i, treat i like a variable, and swap i squared for negative one whenever it appears. To divide, multiply by the conjugate.",
    "Next in the playlist is the Argand plane, where you'll draw complex numbers as points and find their modulus and argument.",
    "And if you want more practice questions like these, the Show Your Working study guide for your course is linked below. See you in the next one."],
  label="Summary", layout="center", els=[
  (0, "up",  '<div class="big">' + hl('i² = −1') + '</div>', None, ""),
  (0, "up",  '<div class="sm">Cartesian form: z = a + bi</div>', "Write every number", ""),
  (0, "up",  '<div class="sm">Expand, then swap i² for −1</div>', "swap i squared", ""),
  (0, "up",  '<div class="sm">Divide: multiply top and bottom by the conjugate</div>', "To divide", ""),
  (1, "stamp", '<div class="tag gap">Next up: The Argand plane →</div>', None, ""),]))

# --- packaging -------------------------------------------------------------
YT = dict(
    title="Complex Numbers: How to Divide and Solve (4 Examples)",
    hook="How to work with complex numbers: the imaginary unit i (i² = −1), Cartesian form a + bi, adding and multiplying complex numbers, conjugates and dividing complex numbers. Then solve quadratics with complex roots, like x² − 4x + 13 = 0.",
    chapters=["The exam question", "The imaginary unit i", "Cartesian form: real and imaginary parts",
              "Adding, subtracting and multiplying", "Conjugates and dividing", "Solving a quadratic with complex roots",
              "Common mistakes that cost marks", "Exam-style question: equating parts", "Summary"],
    covered=["The imaginary unit i, where i² = −1, and square roots of negative numbers",
             "Cartesian form z = a + bi, Re(z) and Im(z), and equal complex numbers",
             "Adding, subtracting and multiplying complex numbers",
             "The conjugate and dividing complex numbers",
             "Solving quadratics with complex roots (conjugate pairs)",
             "Equating real and imaginary parts to find unknowns"],
    assumes="the quadratic formula and the discriminant",
    problems=[(3, "Simplify (3 + 2i) + (1 − 5i) and (3 + 2i)(1 − 5i)."), (4, "Express (7 + 4i)/(2 − i) in the form a + bi."),
              (5, "Solve x² − 4x + 13 = 0."), (7, "Find the real numbers a and b such that (a + bi)(2 − i) = 7 − i.")],
    tags=["complex numbers", "introduction to complex numbers", "imaginary numbers", "i squared = -1", "dividing complex numbers",
          "complex conjugate", "complex roots quadratic", "specialist maths complex numbers", "extension 2 complex numbers", "cartesian form"],
    hashtags=["maths", "complexnumbers", "specialistmaths"],
)
THUMB = dict(title_a="COMPLEX", title_b="NUMBERS", pen="x² − 4x + 13 = 0",
             head="<span class=\"strike\">NO<b></b></span><br><span class=\"hlwrap\">SOLUTION?<b></b></span>",
             stamp_big="i", stamp_small="i² = −1")
SHORTS = [dict(title="No real roots? Solve it anyway with i", scenes=[0, 5],
               caption_hook="√(−36)? There are still two solutions.")]
