"""Euler's number e and the natural log (EXP06)."""
import math
from lib import graph, TICK, CROSS, hl, strike, frac, num, table

ID = "EXP06"
TITLE = "Euler's number e and the natural log"
FOOTER = "Exponentials & logs"

def ep(p):
    return f'e<sup>{p}</sup>'

LIM = '(1 + ' + frac('1', 'n') + ')<sup>n</sup>'

SCENES = []
SCENES.append(dict(padtop=130, beats=["Put one dollar in a bank that pays one hundred percent interest a year. After one year, you've got two dollars.", "Get the interest paid monthly instead, and you end up with about two dollars sixty one. Daily, about two dollars seventy one. Every second?", "About two dollars seventy two. It hits a ceiling. That ceiling is e. So how long until your dollar becomes ten dollars? You'll answer that in one line."],
  label="The hook", layout="center", els=[
  (0, "up",  '<div class="mono">$1 · 100% interest a year</div>', None, ""),
  (0, "up",  '<div class="srow"><span class="eq">Yearly</span><span class="sm">$2.00</span></div>', "two dollars", ""),
  (1, "up",  '<div class="srow"><span class="eq">Monthly</span><span class="sm">$2.61</span></div>', "sixty one", ""),
  (1, "up",  '<div class="srow"><span class="eq">Daily</span><span class="sm">$2.71</span></div>', "seventy one", ""),
  (1, "up",  '<div class="srow"><span class="eq">Every second</span><span class="sm">?</span></div>', "Every second", ""),
  (2, "stamp", '<div class="tag">$2.72 · the ceiling is e</div>', "That ceiling is e", ""),
  (2, "up",  '<div class="mid gap">When does $1 become ' + hl('$10') + '?</div>', "ten dollars", ""),]))
SCENES.append(dict(padtop=90, beats=["If the bank pays interest n times a year, each payment is one over n of the hundred percent. So after a year, your dollar becomes one plus one on n, all to the power of n.", "With n equals one, that's two. With n equals two, it's one point five squared, which is two point two five.", "Twelve times a year gives about two point six one three. Three hundred and sixty five times gives about two point seven one five. A million times gives about two point seven one eight.", "It's closing in on a limit, and that limit is e.", "e equals the limit, as n goes to infinity, of one plus one on n, all to the power of n. It's about two point seven one eight, and like pi, its decimals never end and never repeat.", "Compounding infinitely often is called continuous compounding. After t years, one dollar at one hundred percent grows to e to the power of t dollars."],
  label="Where e comes from", right=table([["n (times a year)", "(1 + 1/n)<sup>n</sup>"], ["1", "2"], ["2", "2.25"], ["12", "≈ 2.613"], ["365", "≈ 2.715"], ["1 000 000", "≈ 2.718"]]), right_beat=2, right_at="Twelve times a year", els=[
  (0, "up",  '<div class="mono">Interest paid n times a year</div>', None, ""),
  (0, "pen", '<div class="pen huge">$1 → ' + LIM + '</div>', "one plus one on n", ""),
  (1, "pen", '<div class="pen">n = 1: 2 &nbsp;·&nbsp; n = 2: 1.5² = 2.25</div>', "With n equals one", ""),
  (3, "up",  '<div class="sm gap">As n grows, it closes in on a limit.</div>', "closing in", ""),
  (4, "pen", '<div class="pen">' + hl('e = lim<sub>n→∞</sub> ' + LIM) + '</div>', "e equals the limit", ""),
  (4, "up",  '<div class="mono">e ≈ 2.718 · never ends, never repeats</div>', "about two point seven one eight", ""),
  (5, "up",  '<div class="res">' + TICK + '<span class="sm">Continuous: $1 grows to <b>$' + ep('t') + '</b> after t years</span></div>', "After t years", ""),]))
SCENES.append(dict(padtop=80, beats=["e to the power of x is the exponential function with base e. Its inverse is the natural log, written l n x.", "The natural log answers one question. e to the power of what gives y? So if y equals e to the power of x, then x equals the natural log of y.", "Because they're inverses, their graphs are reflections of each other in the line y equals x. e to the power of x passes through zero, one. The natural log passes through one, zero.", "Four facts follow. The natural log of one is zero, because e to the power of zero is one. And the natural log of e is one.", "e to the power of the natural log of x is just x. And the natural log of e to the power of x is also x.", "One catch. e to the power of x is always positive, so you can only take the natural log of a positive number."],
  label="The natural log", right=graph("g1", 560, 560, (-3, 5), (-3, 5), [(lambda x: x, "ink"), (lambda x: math.exp(x), "blue"), (lambda x: math.log(x), "maroon")], points=[(0, 1), (1, 0)]), right_beat=2, right_at="reflections", els=[
  (0, "up",  '<div class="mono">The inverse of ' + ep('x') + '</div>', None, ""),
  (0, "pen", '<div class="pen huge">ln x</div>', "natural log", ""),
  (1, "pen", '<div class="pen">y = ' + ep('x') + ' ⇔ x = ln y</div>', "So if y equals", ""),
  (2, "up",  '<div class="sm"><span class="pn">' + ep('x') + '</span> and <span class="mr">ln x</span> reflect in y = x</div>', "reflections", ""),
  (3, "pen", '<div class="pen">ln 1 = 0 &nbsp;·&nbsp; ln e = 1</div>', "The natural log of one", ""),
  (4, "pen", '<div class="pen">' + ep('ln x') + ' = x &nbsp;·&nbsp; ln(' + ep('x') + ') = x</div>', None, ""),
  (5, "up",  '<div class="res">' + CROSS + '<span class="sm mr">ln x only exists for <b>x &gt; 0</b></span></div>', "One catch", ""),]))
SCENES.append(dict(padtop=120, beats=["Let's solve some equations. First, e to the power of x equals five.", "The x is stuck in the power. To bring it down, take the natural log of both sides.", "The natural log of e to the power of x is just x. So x equals the natural log of five. That's the exact answer.", "On your calculator, that's about one point six one, to two decimal places.", "Quick check. e to the power of one point six one is about five. It works."],
  label="Example 1", right=graph("g2", 600, 520, (-2, 3), (-1, 7), [(lambda x: math.exp(x), "blue"), (lambda x: 5, "maroon")], points=[(math.log(5), 5)]), right_beat=4, right_at="Quick check", els=[
  (0, "up",  '<div class="mono">Example 1 · solve</div>', None, ""),
  (0, "pen", '<div class="pen huge">' + ep('x') + ' = 5</div>', "e to the power of x equals five", ""),
  (1, "pen", '<div class="wl">' + num(1) + '<span class="pen">ln(' + ep('x') + ') = ln 5</span></div>', "take the natural log", ""),
  (2, "pen", '<div class="wl">' + num(2) + '<span class="pen">x = ' + hl('ln 5') + '</span></div>', "So x equals", ""),
  (3, "pen", '<div class="wl">' + num(3) + '<span class="pen">x ≈ 1.61</span></div>', "about one point six one", ""),
  (4, "up",  '<div class="res">' + TICK + '<span class="sm">' + ep('1.61') + ' ≈ 5</span></div>', "about five", ""),]))
SCENES.append(dict(padtop=120, beats=["Harder one. Three e to the power of two x, minus one, equals eleven.", "Don't take logs yet. Get the e part on its own. Add one, so three e to the power of two x equals twelve.", "Divide by three. e to the power of two x equals four.", "Now take the natural log of both sides. Two x equals the natural log of four.", "Divide by two. x equals the natural log of four, over two, which simplifies to the natural log of two. That's about zero point six nine, to two decimal places.", "Why? e to the power of two x is e to the power of x, all squared. So e to the power of x is two, because it's positive, and x equals the natural log of two."],
  label="Example 2", els=[
  (0, "up",  '<div class="mono">Example 2 · isolate the e part first</div>', None, ""),
  (0, "pen", '<div class="pen huge">3' + ep('2x') + ' − 1 = 11</div>', "Three e to the power", ""),
  (1, "pen", '<div class="wl">' + num(1) + '<span class="pen">3' + ep('2x') + ' = 12</span></div>', "Add one", ""),
  (2, "pen", '<div class="wl">' + num(2) + '<span class="pen">' + ep('2x') + ' = 4</span></div>', "Divide by three", ""),
  (3, "pen", '<div class="wl">' + num(3) + '<span class="pen">2x = ln 4</span></div>', "Two x equals", ""),
  (4, "pen", '<div class="wl">' + num(4) + '<span class="pen">x = ' + frac('ln 4', '2') + ' = ' + hl('ln 2') + '</span><span class="pen ans">≈ 0.69</span></div>', "x equals", ""),
  (5, "up",  '<div class="res">' + TICK + '<span class="sm">(' + ep('x') + ')² = 4 ⇒ ' + ep('x') + ' = 2 ⇒ x = ln 2</span></div>', "Why?", ""),]))
SCENES.append(dict(padtop=120, beats=["Now the log is on the outside. The natural log of x minus two equals three.", "To undo a natural log, raise e to the power of both sides. The left side becomes just x minus two. So x minus two equals e cubed.", "Add two. x equals e cubed plus two. That's the exact answer, and it's about twenty two point zero nine, to two decimal places.", "Always check the domain with logs. Here x minus two is e cubed, which is about twenty point zero nine. That's positive, so the answer stands."],
  label="Example 3", els=[
  (0, "up",  '<div class="mono">Example 3 · the log on the outside</div>', None, ""),
  (0, "pen", '<div class="pen huge">ln(x − 2) = 3</div>', "The natural log of x minus two", ""),
  (1, "pen", '<div class="wl">' + num(1) + '<span class="pen">' + ep('ln(x − 2)') + ' = ' + ep('3') + '</span></div>', "raise e to the power", ""),
  (1, "pen", '<div class="wl">' + num(2) + '<span class="pen">x − 2 = ' + ep('3') + '</span></div>', "So x minus two", ""),
  (2, "pen", '<div class="wl">' + num(3) + '<span class="pen">x = ' + hl(ep('3') + ' + 2') + '</span><span class="pen ans">≈ 22.09</span></div>', "x equals", ""),
  (3, "up",  '<div class="res">' + TICK + '<span class="sm">Domain: x − 2 = ' + ep('3') + ' ≈ 20.09 &gt; 0</span></div>', "That's positive", ""),]))
SCENES.append(dict(padtop=120, beats=["Back to the bank. Compounded continuously, one dollar grows to e to the power of t dollars after t years. How long until it's ten dollars?", "Set it up. e to the power of t equals ten.", "Take the natural log of both sides. t equals the natural log of ten.", "That's about two point three zero years, to two decimal places. One line, as promised."],
  label="Back to the bank", right=graph("g3", 600, 520, (-0.5, 3), (-1, 12), [(lambda t: math.exp(t), "blue"), (lambda t: 10, "maroon")], points=[(math.log(10), 10)], axis="t"), right_beat=1, right_at="Set it up", els=[
  (0, "up",  '<div class="mono">Back to the bank · continuous compounding</div>', None, ""),
  (0, "up",  '<div class="sm">$1 grows to $' + ep('t') + ' after t years. When is it $10?</div>', "How long", ""),
  (1, "pen", '<div class="pen huge">' + ep('t') + ' = 10</div>', "e to the power of t equals ten", ""),
  (2, "pen", '<div class="wl">' + num(1) + '<span class="pen">t = ' + hl('ln 10') + '</span></div>', "t equals", ""),
  (3, "stamp", '<div class="answer">' + hl('t ≈ 2.30 years') + '</div>', "two point three zero years", ""),]))
SCENES.append(dict(padtop=120, beats=["Now, the mistakes that cost marks.", "Mistake one. Taking logs too early. With e to the power of x, plus three, equals eight, some students write x plus the natural log of three equals the natural log of eight.", "But the natural log of a sum is not the sum of the logs. Get the e part on its own first. e to the power of x equals five, so x equals the natural log of five.", "Mistake two. Undoing the log the wrong way. From the natural log of x minus two equals three, some students write x minus two equals the natural log of three.", "The inverse of the natural log is e to the power. So x minus two equals e cubed."],
  label="Mistakes that cost marks", layout="mistakes", els=[
  (0, "up",  '<div class="mid mr">Mistakes that cost marks</div>', None, ""),
  (1, "up",  '<div class="mono gap">Mistake 1 · logs too early</div>', None, ""),
  (1, "pen", '<div class="mrow"><div class="wrong">' + CROSS + '<span class="pen">' + strike(ep('x') + ' + 3 = 8 ⇒ x + ln 3 = ln 8') + '</span></div></div>', "some students write", ""),
  (2, "pen", '<div class="mrow"><div class="right">' + TICK + '<span class="pen">' + ep('x') + ' = 5 ⇒ x = ln 5</span></div></div>', "Get the e part", ""),
  (3, "up",  '<div class="mono gap">Mistake 2 · undoing ln</div>', None, ""),
  (3, "pen", '<div class="mrow"><div class="wrong">' + CROSS + '<span class="pen">' + strike('ln(x − 2) = 3 ⇒ x − 2 = ln 3') + '</span></div></div>', "some students write", ""),
  (4, "pen", '<div class="mrow"><div class="right">' + TICK + '<span class="pen">ln(x − 2) = 3 ⇒ x − 2 = ' + ep('3') + '</span></div></div>', "So x minus two", ""),]))
SCENES.append(dict(padtop=0, beats=["Here's an exam style question to finish. Solve e to the power of two x, minus e to the power of x, minus six, equals zero. Give an exact answer.", "Pause the video and have a go first.", "Welcome back. The trick is to spot that e to the power of two x is e to the power of x, all squared. So this is a quadratic in disguise.", "Let u equal e to the power of x. Then the equation becomes u squared, minus u, minus six, equals zero.", "Factorise. u minus three, times u plus two, equals zero. So u equals three, or u equals negative two.", "Now swap back. e to the power of x equals three, or e to the power of x equals negative two.", "But e to the power of x is always positive, so it can never equal negative two. Reject that one.", "So x equals the natural log of three. That's about one point one zero, to two decimal places.", "Quick check. e to the power of two x is then nine, and nine minus three minus six is zero. It works."],
  label="Exam-style question", pause=1, els=[
  (0, "up",  '<div class="qbox"><span class="tag small">Exam-style</span><span class="qtext">Solve ' + ep('2x') + ' − ' + ep('x') + ' − 6 = 0. Give an exact answer.</span></div>', None, ""),
  (2, "pen", '<div class="wl s">' + num(1) + '<span class="pen">' + ep('2x') + ' = (' + ep('x') + ')² &nbsp;·&nbsp; let ' + hl('u = ' + ep('x')) + '</span></div>', "The trick", ""),
  (3, "pen", '<div class="wl s">' + num(2) + '<span class="pen">u² − u − 6 = 0</span></div>', "Then the equation", ""),
  (4, "pen", '<div class="wl s">' + num(3) + '<span class="pen">(u − 3)(u + 2) = 0 ⇒ u = 3 or u = −2</span></div>', "Factorise", ""),
  (5, "pen", '<div class="wl s">' + num(4) + '<span class="pen">' + ep('x') + ' = 3 &nbsp;or&nbsp; ' + ep('x') + ' = −2</span></div>', "Now swap back", ""),
  (6, "up",  '<div class="wl s"><span class="num ghost"></span>' + CROSS + '<span class="pen mr">' + strike(ep('x') + ' = −2') + '</span><span class="sm mr">&nbsp;' + ep('x') + ' is always positive</span></div>', "Reject that one", ""),
  (7, "pen", '<div class="wl s">' + num(5) + '<span class="pen">x = </span><span class="pen ans">' + hl('ln 3') + '</span><span class="pen">≈ 1.10</span></div>', "So x equals", ""),
  (8, "up",  '<div class="res s">' + TICK + '<span class="sm">9 − 3 − 6 = 0</span></div>', "It works", ""),]))
SCENES.append(dict(padtop=150, beats=["e is the limit of one plus one on n, all to the power of n, which is about two point seven one eight. And the natural log undoes e to the power of x.", "To solve, get the e part or the log part on its own first. Then take the natural log, or raise e to the power, and check the domain.", "Next up is solving equations with logarithms, where we use the log laws to solve harder equations.", "And if you want more practice questions like these, the Show Your Working study guide for your course is linked below. See you in the next one."],
  label="Summary", layout="center", els=[
  (0, "up",  '<div class="big">' + hl('e ≈ 2.718') + '</div>', None, ""),
  (0, "up",  '<div class="srow"><span class="eq">e</span><span class="sm">= lim<sub>n→∞</sub> ' + LIM + '</span></div>', "e is the limit", ""),
  (0, "up",  '<div class="srow"><span class="eq pn">ln x</span><span class="sm">undoes ' + ep('x') + '</span></div>', "undoes", ""),
  (1, "up",  '<div class="srow"><span class="eq">' + ep('x') + ' = k</span><span class="sm">⇒ x = ln k</span></div>', "take the natural log", ""),
  (1, "up",  '<div class="srow"><span class="eq mr">ln x = k</span><span class="sm">⇒ x = ' + ep('k') + ' (check x &gt; 0)</span></div>', "raise e to the power", ""),
  (2, "stamp", '<div class="tag gap">Next up: Solving equations with logarithms →</div>', None, ""),]))

# --- packaging -------------------------------------------------------------
YT = dict(
    title="Euler's Number e: Why $1 Stops at $2.72",
    hook="What is Euler's number e, where it comes from (the limit of (1 + 1/n)^n and continuous compounding), and how the natural log ln x undoes e^x. Then how to solve exponential equations like e^x = 5, 3e^(2x) − 1 = 11 and ln(x − 2) = 3, with exact answers and decimals.",
    chapters=["The compound interest question", "Where e comes from: the limit", "The natural log ln x and its graph",
              "Example 1: solve e^x = 5", "Example 2: isolate the e part first", "Example 3: solve ln(x − 2) = 3",
              "Back to the bank: continuous compounding", "Common mistakes that cost marks", "Exam-style question: a hidden quadratic", "Summary"],
    covered=["Euler's number e as the limit of (1 + 1/n)^n and continuous compounding",
             "The natural log ln x as the inverse of e^x, and their graphs reflected in y = x",
             "ln 1 = 0, ln e = 1, e^(ln x) = x and ln(e^x) = x",
             "Solving equations with base e, exact answers then decimals",
             "Domain checks for ln and the mistakes that lose marks"],
    assumes="index laws and inverse functions",
    problems=[(3, "Solve e^x = 5."), (4, "Solve 3e^(2x) − 1 = 11."), (5, "Solve ln(x − 2) = 3."),
              (6, "$1 at 100% interest compounded continuously grows to $e^t after t years. When is it worth $10?"),
              (8, "Solve e^(2x) − e^x − 6 = 0. Give an exact answer.")],
    tags=["euler's number", "what is e", "natural log", "ln x", "e and ln", "solving exponential equations", "continuous compounding",
          "e^x", "natural logarithm", "maths methods exponentials"],
    hashtags=["maths", "eulersnumber", "logarithms"],
)
THUMB = dict(title_a="EULER'S", title_b="NUMBER e", pen="(1 + 1/n)ⁿ",
             head="<span class=\"strike\">FOREVER?<b></b></span><br><span class=\"hlwrap\">STUCK.<b></b></span>",
             stamp_big="e", stamp_small="≈ 2.718")
SHORTS = [dict(title="Why $1 can't grow past $2.72", scenes=[0, 6], caption_hook="Compound it every second. It still stops at e.")]
