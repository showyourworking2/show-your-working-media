"""Differentiating logarithms (CAL12)."""
import math
from lib import graph, TICK, CROSS, hl, strike, frac, num

ID = "CAL12"
TITLE = "Differentiating logarithms"
FOOTER = "Differential calculus"

E = lambda p: 'e<sup>' + p + '</sup>'          # e to a power
D = 'dy/dx'
ln = math.log
ex = math.exp

import re
def ifr(a, b):
    a = a.strip(); b = b.strip()
    if re.search(r'[ +−\-]', a): a = '(' + a + ')'
    if re.search(r'[ +−\-]', b): b = '(' + b + ')'
    return a + '/' + b

SCENES = []
SCENES.append(dict(padtop=150, beats=[
    "Here's a trap. Differentiate y equals the natural log of five x.",
    "Lots of students write one over five x. It looks right. It's wrong.",
    "The real answer is simpler than that. By the end of this video you'll get it in one line, and see why, two different ways."],
  label="The hook", layout="center", els=[
  (0, "up",  '<div class="mono">Exam favourite · differentiate</div>', None, ""),
  (0, "pen", '<div class="pen huge">y = ln(5x)</div>', "Differentiate", ""),
  (1, "pen", '<div class="pen mr big2">' + strike(D + ' = ' + ifr('1', '5x')) + '</div>', "one over five x", ""),
  (1, "stamp", '<div class="tag">Wrong.</div>', "It's wrong.", ""),
  (2, "up",  '<div class="big gap">The answer is ' + hl('simpler') + '</div>', "simpler than that", ""),
  (2, "up",  '<div class="mono">One line · two ways to see it</div>', "one line", ""),]))

SCENES.append(dict(padtop=70, beats=[
    "Start with what you know. y equals the natural log of x is the inverse of y equals e to the x. Its graph is e to the x, reflected in the line y equals x.",
    "On e to the x, the point zero, one has gradient one. Reflect it, and on the log curve, the point one, zero also has gradient one.",
    "On e to the x, the point one, e has gradient e. Reflect it, and the point e, one on the log curve has gradient one over e. Reflecting in y equals x turns every gradient upside down.",
    "In general, the point a, e to the a, has gradient e to the a. So its reflection, the point e to the a, a, has gradient one over e to the a. That x coordinate is e to the a, so the gradient of the log curve is always one over x.",
    "Here's the algebra. If y equals the natural log of x, then x equals e to the y. So d x by d y equals e to the y, which is x. Flip it, because the inverse turns every gradient upside down, and d y by d x equals one over x."],
  label="The idea", right=graph("g1", 620, 560, (-2.5, 4), (-2.5, 4),
      [(ex, "blue"), (ln, "ink"), (lambda x: x, "maroon")], points=[(0, 1), (1, 0), (1, math.e), (math.e, 1)]),
  right_beat=0, right_at="reflected in the line y equals x", els=[
  (0, "up",  '<div class="mono">The inverse of e to the x</div>', None, ""),
  (0, "pen", '<div class="pen huge">y = ln x</div>', "the natural log of x", ""),
  (1, "pen", '<div class="wl">' + num(1) + '<span class="pen">(0, 1) on ' + E('x') + ', gradient 1 → (1, 0), gradient 1</span></div>', "has gradient one", ""),
  (2, "pen", '<div class="wl">' + num(2) + '<span class="pen">(1, e) on ' + E('x') + ', gradient e → (e, 1), gradient ' + ifr('1', 'e') + '</span></div>', "gradient one over e", ""),
  (3, "up",  '<div class="big gap">' + hl('gradient = ' + ifr('1', 'x')) + '</div>', "always one over x", ""),
  (4, "pen", '<div class="wl">' + num(3) + '<span class="pen">x = ' + E('y') + ' ⇒ ' + ifr('dx', 'dy') + ' = ' + E('y') + ' = x ⇒ ' + D + ' = ' + ifr('1', 'x') + '</span></div>', "x equals e to the y", ""),]))

SCENES.append(dict(padtop=110, beats=[
    "Here are the rules. First, the derivative of the natural log of x is one over x, for x greater than zero.",
    "Second, the derivative of the natural log of f of x is f dash of x, over f of x, where f of x is positive. The derivative of the inside, over the inside. It's another case of the chain rule, which gets its own video soon.",
    "Third, and this is the time saver. Use log laws first. A log of a product becomes a sum, a log of a quotient becomes a difference, and a power comes out the front.",
    "Simplify first, and the derivative is usually one line."],
  label="The rules", els=[
  (0, "up",  '<div class="mono">Three rules</div>', None, ""),
  (0, "pen", '<div class="wl">' + num(1) + '<span class="pen">d/dx (ln x) = ' + ifr('1', 'x') + ', &nbsp;x &gt; 0</span></div>', "the derivative of the natural log of x", ""),
  (1, "pen", '<div class="wl">' + num(2) + '<span class="pen">d/dx (ln f(x)) = ' + ifr(hl("f′(x)"), 'f(x)') + ', &nbsp;f(x) &gt; 0</span></div>', "Second", ""),
  (1, "up",  '<div class="sm">Derivative of the inside, over the inside (chain rule · own video soon).</div>', "over the inside", ""),
  (2, "pen", '<div class="wl">' + num(3) + '<span class="pen">Log laws first: ln(ab) = ln a + ln b</span></div>', "Use log laws first", ""),
  (2, "up",  '<div class="sm">ln(a/b) = ln a − ln b &nbsp;·&nbsp; ln(aⁿ) = n ln a</div>', "a power comes out the front", ""),
  (3, "up",  '<div class="mono">Simplify first → one line</div>', "Simplify first", ""),]))

SCENES.append(dict(padtop=130, beats=[
    "Example one. Differentiate y equals four times the natural log of x, plus the natural log of, three x minus two. Then find the gradient at x equals one.",
    "The four stays in front, so the first term gives four over x.",
    "In the second term, the inside is three x minus two. Its derivative is three. So it gives three over three x minus two.",
    "So d y by d x equals four over x, plus three over three x minus two.",
    "At x equals one, that's four over one, plus three over one. The gradient is seven."],
  label="Example 1", els=[
  (0, "up",  '<div class="mono">Example 1 · ln of a function</div>', None, ""),
  (0, "pen", '<div class="pen huge">y = 4 ln x + ln(3x − 2)</div>', "four times the natural log of x", ""),
  (1, "pen", '<div class="wl">' + num(1) + '<span class="pen">4 ln x → ' + ifr('4', 'x') + '</span></div>', "four over x", ""),
  (2, "pen", '<div class="wl">' + num(2) + '<span class="pen">ln(3x − 2) → ' + ifr('3', '3x − 2') + '</span></div>', "three over three x minus two", ""),
  (3, "pen", '<div class="wl">' + num(3) + '<span class="pen">' + D + ' = ' + hl(ifr('4', 'x') + ' + ' + ifr('3', '3x − 2')) + '</span></div>', "So d y by d x", ""),
  (4, "up",  '<div class="res">' + TICK + '<span class="sm">At x = 1: 4 + 3 = <b>7</b></span></div>', "The gradient is seven", ""),]))

SCENES.append(dict(padtop=100, beats=[
    "Example two. Differentiate y equals the natural log of x cubed, over two x plus one, for x greater than zero.",
    "Don't differentiate that fraction. Use log laws first. A quotient becomes a difference, and the power of three comes out the front.",
    "So y equals three times the natural log of x, minus the natural log of two x plus one.",
    "Now each term is easy. d y by d x equals three over x, minus two over two x plus one.",
    "Over a common denominator, the top is three lots of two x plus one, minus two x, which is four x plus three. So d y by d x equals four x plus three, over x times two x plus one."],
  label="Example 2", els=[
  (0, "up",  '<div class="mono">Example 2 · log laws first</div>', None, ""),
  (0, "pen", '<div class="pen huge">y = ln' + frac('x³', '2x + 1') + '</div>', "the natural log of x cubed", ""),
  (1, "up",  '<div class="sm">quotient → difference · power → out the front</div>', "Use log laws first", ""),
  (2, "pen", '<div class="wl">' + num(1) + '<span class="pen">y = 3 ln x − ln(2x + 1)</span></div>', "So y equals three times", ""),
  (3, "pen", '<div class="wl">' + num(2) + '<span class="pen">' + D + ' = ' + ifr('3', 'x') + ' − ' + ifr('2', '2x + 1') + '</span></div>', "Now each term is easy", ""),
  (4, "pen", '<div class="wl">' + num(3) + '<span class="pen">' + D + ' = ' + hl(ifr('4x + 3', 'x(2x + 1)')) + '</span></div>', "Over a common denominator", ""),]))

SCENES.append(dict(padtop=60, beats=[
    "Example three. Find the stationary point of y equals x minus two times the natural log of x, for x greater than zero, and decide what type it is.",
    "The derivative of x is one, and the derivative of two ln x is two over x. So d y by d x equals one minus two over x.",
    "Set that to zero. Two over x equals one, so x equals two.",
    "Then y equals two minus two ln two, which is about zero point six one, to two decimal places.",
    "Check the sign. At x equals one, d y by d x is negative one. At x equals four, it's one half. Negative to positive, so it's a minimum."],
  label="Example 3", right=graph("g3", 600, 540, (-0.3, 6), (-0.5, 3.5),
      [(lambda x: x - 2 * ln(x), "blue")], points=[(2, 2 - 2 * ln(2))]),
  right_beat=4, right_at="so it's a minimum", els=[
  (0, "up",  '<div class="mono">Example 3 · stationary point</div>', None, ""),
  (0, "pen", '<div class="pen huge">y = x − 2 ln x, &nbsp;x &gt; 0</div>', "x minus two times the natural log of x", ""),
  (1, "pen", '<div class="wl">' + num(1) + '<span class="pen">' + D + ' = 1 − ' + ifr('2', 'x') + '</span></div>', "So d y by d x equals one", ""),
  (2, "pen", '<div class="wl">' + num(2) + '<span class="pen">1 − ' + ifr('2', 'x') + ' = 0 ⇒ x = 2</span></div>', "so x equals two", ""),
  (3, "pen", '<div class="wl">' + num(3) + '<span class="pen">y = 2 − 2 ln 2 ≈ 0.61</span></div>', "two minus two ln two", ""),
  (4, "pen", '<div class="wl">' + num(4) + '<span class="pen">x = 1: −1 &nbsp;·&nbsp; x = 4: ½ ⇒ minimum</span></div>', "Check the sign", ""),
  (4, "up",  '<div class="res">' + TICK + '<span class="sm">Minimum at (2, 2 − 2 ln 2)</span></div>', "Negative to positive", ""),]))

SCENES.append(dict(padtop=100, beats=[
    "Now back to the opening question. Differentiate y equals the natural log of five x.",
    "Way one, the rule. The inside is five x, and its derivative is five. So d y by d x equals five over five x, which is one over x.",
    "Way two, log laws first. The natural log of five x is the natural log of five, plus the natural log of x. ln five is just a constant, so its derivative is zero. Again, one over x.",
    "And the graph agrees. The curve of ln five x is the ln x curve shifted up by ln five. Same shape, same gradients. So at x equals one, it's not one fifth. The gradient there is one."],
  label="Back to the hook", right=graph("g4", 600, 540, (-0.3, 5), (-2, 3.5),
      [(ln, "blue"), (lambda x: ln(5 * x), "ink")], points=[(1, 0), (1, ln(5))]),
  right_beat=3, right_at="shifted up by ln five", els=[
  (0, "up",  '<div class="mono">Back to the hook</div>', None, ""),
  (0, "pen", '<div class="pen huge">y = ln(5x)</div>', "the natural log of five x", ""),
  (1, "pen", '<div class="wl">' + num(1) + '<span class="pen">' + D + ' = ' + ifr('5', '5x') + ' = ' + hl(ifr('1', 'x')) + '</span></div>', "five over five x", ""),
  (2, "pen", '<div class="wl">' + num(2) + '<span class="pen">y = ln 5 + ln x ⇒ ' + D + ' = 0 + ' + ifr('1', 'x') + '</span></div>', "the natural log of five, plus", ""),
  (3, "up",  '<div class="res">' + CROSS + '<span class="sm mr">1/(5x) at x = 1 gives 1/5</span></div>', "not one fifth", ""),
  (3, "up",  '<div class="res">' + TICK + '<span class="sm">True gradient at x = 1: <b>1</b></span></div>', "The gradient there is one", ""),]))

SCENES.append(dict(padtop=120, beats=[
    "Now, the mistakes that cost marks.",
    "Mistake one. Differentiating the natural log of x squared plus one, and writing one over x squared plus one. That forgets the derivative of the inside.",
    "The inside is x squared plus one, with derivative two x. So the answer is two x, over x squared plus one.",
    "Mistake two. Splitting a log of a sum. Students write the natural log of x plus three as log x plus log three, then get one over x.",
    "There's no log law for a sum. The natural log of x plus three stays as it is, and its derivative is one over x plus three."],
  label="Mistakes that cost marks", layout="mistakes", els=[
  (0, "up",  '<div class="mid mr">Mistakes that cost marks</div>', None, ""),
  (1, "up",  '<div class="mono gap">Mistake 1 · forgetting the inside</div>', None, ""),
  (1, "pen", '<div class="mrow"><div class="wrong">' + CROSS + '<span class="pen">' + strike('d/dx ln(x² + 1) = ' + ifr('1', 'x² + 1')) + '</span></div></div>', "writing one over x squared plus one", ""),
  (2, "pen", '<div class="mrow"><div class="right">' + TICK + '<span class="pen">d/dx ln(x² + 1) = ' + ifr('2x', 'x² + 1') + '</span></div></div>', "So the answer is", ""),
  (3, "up",  '<div class="mono gap">Mistake 2 · splitting a log of a sum</div>', None, ""),
  (3, "pen", '<div class="mrow"><div class="wrong">' + CROSS + '<span class="pen">' + strike('ln(x + 3) = ln x + ln 3 ⇒ ' + ifr('1', 'x')) + '</span></div></div>', "Students write", ""),
  (4, "pen", '<div class="mrow"><div class="right">' + TICK + '<span class="pen">d/dx ln(x + 3) = ' + ifr('1', 'x + 3') + '</span></div></div>', "its derivative is", ""),]))

SCENES.append(dict(padtop=0, beats=[
    "To finish, an exam style question. y equals the natural log of the square root of four x plus one. Find d y by d x, then the equation of the tangent at x equals two.",
    "Pause the video and have a go first.",
    "Welcome back. A square root is a power of one half, so it comes out the front. y equals one half times the natural log of four x plus one.",
    "So d y by d x equals one half, times four over four x plus one, which is two over four x plus one.",
    "At x equals two, the gradient is two over nine. And y equals one half ln nine, which is the natural log of three.",
    "The tangent is y minus ln three equals two ninths, times x minus two.",
    "So y equals two ninths x, minus four ninths, plus the natural log of three.",
    "Quick check. Put x equals two into the tangent. Four ninths minus four ninths is zero, which leaves ln three. It passes through the point."],
  label="Exam-style question", pause=1, els=[
  (0, "up",  '<div class="qbox"><span class="tag small">Exam-style</span><span class="qtext">y = ln √(4x + 1). Find ' + D + ', then the equation of the tangent at x = 2.</span></div>', None, ""),
  (2, "pen", '<div class="wl s">' + num(1) + '<span class="pen">y = ½ ln(4x + 1)</span></div>', "comes out the front", ""),
  (3, "pen", '<div class="wl s">' + num(2) + '<span class="pen">' + D + ' = ½ × ' + ifr('4', '4x + 1') + ' = ' + hl(ifr('2', '4x + 1')) + '</span></div>', "So d y by d x", ""),
  (4, "pen", '<div class="wl s">' + num(3) + '<span class="pen">x = 2: m = ' + ifr('2', '9') + ', &nbsp;y = ½ ln 9 = ln 3</span></div>', "the gradient is two over nine", ""),
  (5, "pen", '<div class="wl s">' + num(4) + '<span class="pen">y − ln 3 = ' + ifr('2', '9') + '(x − 2)</span></div>', "The tangent is", ""),
  (6, "pen", '<div class="wl s">' + num(5) + '<span class="pen ans">' + hl('y = ' + ifr('2', '9') + 'x − ' + ifr('4', '9') + ' + ln 3') + '</span></div>', "So y equals two ninths x", ""),
  (7, "up",  '<div class="res s">' + TICK + '<span class="sm">x = 2: ' + frac('4', '9') + ' − ' + frac('4', '9') + ' + ln 3 = ln 3</span></div>', "Quick check", ""),]))

SCENES.append(dict(padtop=150, beats=[
    "So, differentiating logarithms. The derivative of ln x is one over x. For ln of f of x, it's f dash of x over f of x.",
    "And use log laws first. Products, quotients and powers become sums, differences and numbers out the front.",
    "Next in the playlist is differentiating sin, cos and tan.",
    "And if you want more practice questions like these, the Show Your Working study guide for your course is linked below. See you in the next one."],
  label="Summary", layout="center", els=[
  (0, "up",  '<div class="big">' + hl('d/dx (ln x) = ' + frac('1', 'x')) + '</div>', None, ""),
  (0, "up",  '<div class="srow"><span class="eq pn">ln f(x)</span><span class="sm">→ ' + frac('f′(x)', 'f(x)') + '</span></div>', "For ln of f of x", ""),
  (1, "up",  '<div class="srow"><span class="eq mr">log laws first</span><span class="sm">→ one-line derivative</span></div>', "use log laws first", ""),
  (2, "stamp", '<div class="tag gap">Next up: Differentiating sin, cos and tan →</div>', None, ""),]))

# --- packaging -------------------------------------------------------------
YT = dict(
    title="Differentiating Logarithms: ln x, ln f(x) and 5 Examples",
    hook="How to differentiate logarithms: the derivative of ln x is 1/x, and the derivative of ln(f(x)) is f'(x)/f(x). Use log laws first to simplify, then find gradients, stationary points and tangents to log curves.",
    chapters=["The exam question", "Why the derivative of ln x is 1/x", "The three rules for logarithms",
              "Example 1: ln of a function", "Example 2: log laws first", "Example 3: stationary point",
              "Back to the hook: ln(5x)", "Common mistakes that cost marks", "Exam-style tangent question", "Summary"],
    covered=["Why the derivative of ln x is 1/x: reflecting e^x in y = x",
             "Differentiating ln(f(x)): derivative of the inside over the inside",
             "Using log laws first to simplify before differentiating",
             "Finding and classifying a stationary point of a log function",
             "Finding the equation of a tangent to a log curve",
             "The forgotten-inside and log-of-a-sum mistakes that lose marks"],
    assumes="the power rule, derivatives of exponentials and the log laws",
    problems=[(0, "Differentiate y = ln(5x)."),
              (3, "Differentiate y = 4 ln x + ln(3x − 2) and find the gradient at x = 1."),
              (4, "Differentiate y = ln(x³/(2x + 1)) for x positive."),
              (5, "Find and classify the stationary point of y = x − 2 ln x."),
              (8, "y = ln √(4x + 1). Find dy/dx and the equation of the tangent at x = 2.")],
    tags=["differentiating logarithms", "derivative of ln x", "derivative of ln(f(x))", "differentiate ln", "log derivative",
          "derivative of natural log", "log laws calculus", "derivative of ln 5x", "tangent to log curve", "maths methods calculus"],
    hashtags=["maths", "calculus", "logarithms"],
)
THUMB = dict(title_a="DIFFERENTIATING", title_b="ln x", pen="y = ln(5x)",
             head="<span class=\"strike\">1/5x<b></b></span> <span class=\"hlwrap\">1/x<b></b></span>",
             stamp_big="1/x", stamp_small="f′/f")
SHORTS = [dict(title="Differentiate ln(5x): it's NOT 1/(5x)", scenes=[0, 6],
               caption_hook="ln(5x) is not 1/(5x). Here's the real answer.")]
