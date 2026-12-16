"""The chain rule (CAL08)."""
import math, re
from lib import graph, TICK, CROSS, hl, strike, frac, num

ID = "CAL08"
TITLE = "The chain rule"
FOOTER = "Differential calculus"

def ifr(a, b):
    a = a.strip(); b = b.strip()
    if re.search(r'[ +−\-]', a): a = '(' + a + ')'
    if re.search(r'[ +−\-]', b): b = '(' + b + ')'
    return a + '/' + b

D = 'dy/dx'
exp, sin, cos, sqrt = math.exp, math.sin, math.cos, math.sqrt

SCENES = []
SCENES.append(dict(padtop=150, beats=[
    "Quick one. Differentiate y equals three x plus two, all to the power of five.",
    "Lots of students write five times three x plus two, to the power of four. It looks right. It isn't.",
    "There's a missing factor, and it costs you the mark. Get the chain rule right and this is one line. Then we'll use it on powers, exponentials, logs and trig."],
  label="The hook", layout="center", els=[
  (0, "up",  '<div class="mono">Exam favourite · differentiate</div>', None, ""),
  (0, "pen", '<div class="pen huge">y = (3x + 2)<sup>5</sup></div>', "Differentiate", ""),
  (1, "pen", '<div class="pen mr big2">' + strike(D + ' = 5(3x + 2)⁴') + '</div>', "five times three x plus two", ""),
  (1, "stamp", '<div class="tag">Not quite.</div>', "It isn't.", ""),
  (2, "up",  '<div class="big gap">A ' + hl('missing factor') + '</div>', "a missing factor", ""),
  (2, "up",  '<div class="mono">One line · then four function types</div>', "one line", ""),]))

SCENES.append(dict(padtop=100, beats=[
    "The chain rule is for a function inside a function. Here, three x plus two goes inside the fifth power.",
    "Call the inside u. So u equals three x plus two, and y equals u to the power of five.",
    "Differentiate each piece. d y by d u is five u to the fourth. d u by d x is three.",
    "Now multiply them. d y by d x equals d y by d u, times d u by d x. That's the chain rule.",
    "So the answer is five u to the fourth, times three. Put the inside back. Fifteen times three x plus two, to the power of four."],
  label="The idea", els=[
  (0, "up",  '<div class="mono">A function inside a function</div>', None, ""),
  (1, "pen", '<div class="wl">' + num(1) + '<span class="pen">u = 3x + 2, &nbsp;y = u⁵</span></div>', "Call the inside u", ""),
  (2, "pen", '<div class="wl">' + num(2) + '<span class="pen">dy/du = 5u⁴, &nbsp;du/dx = 3</span></div>', "Differentiate each piece", ""),
  (3, "pen", '<div class="wl">' + num(3) + '<span class="pen">' + hl('dy/dx = dy/du × du/dx') + '</span></div>', "That's the chain rule", ""),
  (4, "pen", '<div class="wl">' + num(4) + '<span class="pen">= 5u⁴ × 3 = ' + hl('15(3x + 2)⁴') + '</span></div>', "Fifteen times three x plus two", ""),]))

SCENES.append(dict(padtop=90, beats=[
    "Here is the shortcut for the four function types. Differentiate the outside, keep the inside, then multiply by the derivative of the inside.",
    "A power. f of x, to the n, gives n times f of x to the n minus one, times f dash of x.",
    "An exponential. e to the f of x gives f dash of x, times e to the f of x.",
    "A log. Natural log of f of x gives f dash of x, over f of x.",
    "And trig. sin of f of x gives f dash of x, times cos of f of x."],
  label="The rules", els=[
  (0, "up",  '<div class="mono">Outside, keep the inside, times the inside\'s derivative</div>', "Differentiate the outside", ""),
  (1, "pen", '<div class="wl">' + num(1) + '<span class="pen">[f(x)]ⁿ → n[f(x)]ⁿ⁻¹ × f′(x)</span></div>', "A power", ""),
  (2, "pen", '<div class="wl">' + num(2) + '<span class="pen">e^f(x) → f′(x) e^f(x)</span></div>', "An exponential", ""),
  (3, "pen", '<div class="wl">' + num(3) + '<span class="pen">ln f(x) → ' + ifr('f′(x)', 'f(x)') + '</span></div>', "A log", ""),
  (4, "pen", '<div class="wl">' + num(4) + '<span class="pen">sin f(x) → f′(x) cos f(x)</span></div>', "And trig", ""),]))

SCENES.append(dict(padtop=60, beats=[
    "Example one. Differentiate y equals x squared plus one, all to the power of four. Then find the gradient at x equals one.",
    "The outside is the fourth power. The inside is x squared plus one, and its derivative is two x.",
    "So four times x squared plus one, cubed, times two x.",
    "Tidy up. Four times two x is eight x. So d y by d x equals eight x, times x squared plus one, cubed.",
    "At x equals one, x squared plus one is two, and two cubed is eight. So eight times one times eight. The gradient is sixty four."],
  label="Example 1", els=[
  (0, "up",  '<div class="mono">Example 1 · a power</div>', None, ""),
  (0, "pen", '<div class="pen huge">y = (x² + 1)⁴</div>', "x squared plus one", ""),
  (1, "pen", '<div class="wl">' + num(1) + '<span class="pen">inside u = x² + 1, &nbsp;u′ = 2x</span></div>', "The inside is", ""),
  (2, "pen", '<div class="wl">' + num(2) + '<span class="pen">' + D + ' = 4(x² + 1)³ × 2x</span></div>', "So four times", ""),
  (3, "pen", '<div class="wl">' + num(3) + '<span class="pen">' + D + ' = ' + hl('8x(x² + 1)³') + '</span></div>', "Four times two x is eight x", ""),
  (4, "pen", '<div class="wl">' + num(4) + '<span class="pen">x = 1: 8 × 1 × 2³</span></div>', "At x equals one", ""),
  (4, "up",  '<div class="res">' + TICK + '<span class="sm">gradient = <b>64</b></span></div>', "sixty four", ""),]))

SCENES.append(dict(padtop=60, beats=[
    "Example two. Find the equation of the tangent to y equals the square root of four x plus one, at x equals two.",
    "Write the root as a power. y equals four x plus one, to the power of one half.",
    "Outside first. A half times four x plus one, to the power of negative a half. Then times the inside's derivative, which is four.",
    "That simplifies to two over the square root of four x plus one.",
    "At x equals two, four x plus one is nine, and the root is three. So y is three and the gradient is two thirds.",
    "So y minus three equals two thirds, times x minus two. In the end, y equals two thirds x, plus five thirds."],
  label="Example 2", right=graph("g2", 600, 540, (-0.2, 6), (-0.5, 5.5),
      [(lambda x: sqrt(4 * x + 1), "ink"), (lambda x: 2 / 3 * x + 5 / 3, "maroon")], points=[(2, 3)]),
  right_beat=5, right_at="So y minus three", els=[
  (0, "up",  '<div class="mono">Example 2 · tangent to a root</div>', None, ""),
  (0, "pen", '<div class="pen huge">y = √(4x + 1)</div>', "square root of four x plus one", ""),
  (1, "pen", '<div class="wl">' + num(1) + '<span class="pen">y = (4x + 1)<sup>½</sup></span></div>', "Write the root as a power", ""),
  (2, "pen", '<div class="wl">' + num(2) + '<span class="pen">' + D + ' = ½(4x + 1)<sup>−½</sup> × 4</span></div>', "Outside first", ""),
  (3, "pen", '<div class="wl">' + num(3) + '<span class="pen">' + D + ' = ' + ifr('2', '√(4x + 1)') + '</span></div>', "That simplifies", ""),
  (4, "pen", '<div class="wl">' + num(4) + '<span class="pen">x = 2: y = 3, &nbsp;m = ' + ifr('2', '3') + '</span></div>', "At x equals two", ""),
  (5, "up",  '<div class="res">' + TICK + '<span class="sm">' + hl('y = ' + ifr('2x', '3') + ' + ' + ifr('5', '3')) + '</span></div>', "In the end", ""),]))

SCENES.append(dict(padtop=60, beats=[
    "Example three. Three layers at once. Differentiate y equals e to the power of sin three x.",
    "The outermost layer is e to the something. The something is sin three x. And inside that is three x.",
    "Work from the outside in. e to the sin three x stays as it is.",
    "Then multiply by the derivative of sin three x. That's cos three x, times the derivative of three x, which is three.",
    "So d y by d x equals three cos three x, times e to the sin three x.",
    "At x equals zero, cos zero is one, and e to the sin zero is e to the zero, which is one. So the gradient is three."],
  label="Example 3", els=[
  (0, "up",  '<div class="mono">Example 3 · three layers</div>', None, ""),
  (0, "pen", '<div class="pen huge">y = e<sup>sin 3x</sup></div>', "e to the power of sin three x", ""),
  (1, "pen", '<div class="wl">' + num(1) + '<span class="pen">e^( sin( 3x ) )</span></div>', "outermost layer", ""),
  (2, "pen", '<div class="wl">' + num(2) + '<span class="pen">outside: e<sup>sin 3x</sup></span></div>', "stays as it is", ""),
  (3, "pen", '<div class="wl">' + num(3) + '<span class="pen">× cos 3x × 3</span></div>', "That's cos three x", ""),
  (4, "pen", '<div class="wl">' + num(4) + '<span class="pen">' + D + ' = ' + hl('3 cos 3x · e<sup>sin 3x</sup>') + '</span></div>', "So d y by d x", ""),
  (5, "up",  '<div class="res">' + TICK + '<span class="sm">x = 0: 3 × 1 × 1 = <b>3</b></span></div>', "the gradient is three", ""),]))

SCENES.append(dict(padtop=100, padtop_v=0, beats=[
    "Now back to the opening question. Differentiate y equals three x plus two, to the power of five.",
    "The inside is three x plus two, with derivative three. So d y by d x is five times three x plus two to the fourth, times three. That's fifteen times three x plus two, to the fourth.",
    "Here's proof the first answer fails. At x equals zero, the function is thirty two. At x equals zero point zero zero one, it's about thirty two point two four.",
    "That's a rise of about zero point two four over zero point zero zero one, so a gradient of about two hundred and forty. Fifteen times sixteen is two hundred and forty. The wrong answer gives only eighty."],
  label="Back to the hook", right=graph("g4", 600, 540, (-0.6, 0.3), (-10, 220),
      [(lambda x: (3 * x + 2) ** 5, "ink"), (lambda x: 32 + 240 * x, "blue")], points=[(0, 32)]),
  right_beat=3, right_at="That's a rise of", els=[
  (0, "pen", '<div class="pen huge">y = (3x + 2)<sup>5</sup></div>', "three x plus two, to the power of five", ""),
  (1, "pen", '<div class="wl">' + num(1) + '<span class="pen">' + D + ' = 5(3x + 2)⁴ × 3 = ' + hl('15(3x + 2)⁴') + '</span></div>', "That's fifteen times", ""),
  (2, "up",  '<div class="res">' + CROSS + '<span class="sm mr">x = 0 → 32 · x = 0.001 → 32.24</span></div>', "At x equals zero", ""),
  (3, "up",  '<div class="res">' + TICK + '<span class="sm">gradient ≈ 240 = 15 × 16 (the wrong answer gives 80)</span></div>', "two hundred and forty", ""),]))

SCENES.append(dict(padtop=120, beats=[
    "Now, the mistakes that cost marks.",
    "Mistake one. Forgetting the inside's derivative. Students differentiate two x plus one, cubed, and write three times two x plus one, squared.",
    "The inside is two x plus one, with derivative two. So the answer is six times two x plus one, squared.",
    "Mistake two. Leaving out the top of a log. Students differentiate natural log of x squared plus three, and write one over x squared plus three.",
    "The top should be the derivative of the inside, which is two x. So the answer is two x, over x squared plus three."],
  label="Mistakes that cost marks", layout="mistakes", els=[
  (0, "up",  '<div class="mid mr">Mistakes that cost marks</div>', None, ""),
  (1, "up",  '<div class="mono gap">Mistake 1 · forgetting the inside</div>', None, ""),
  (1, "pen", '<div class="mrow"><div class="wrong">' + CROSS + '<span class="pen">' + strike('d/dx (2x + 1)³ = 3(2x + 1)²') + '</span></div></div>', "write three times two x plus one, squared", ""),
  (2, "pen", '<div class="mrow"><div class="right">' + TICK + '<span class="pen">d/dx (2x + 1)³ = 6(2x + 1)²</span></div></div>', "six times two x plus one, squared", ""),
  (3, "up",  '<div class="mono gap">Mistake 2 · the top of a log</div>', None, ""),
  (3, "pen", '<div class="mrow"><div class="wrong">' + CROSS + '<span class="pen">' + strike('d/dx ln(x² + 3) = ' + ifr('1', 'x² + 3')) + '</span></div></div>', "write one over x squared plus three", ""),
  (4, "pen", '<div class="mrow"><div class="right">' + TICK + '<span class="pen">d/dx ln(x² + 3) = ' + ifr('2x', 'x² + 3') + '</span></div></div>', "two x, over x squared plus three", ""),]))

SCENES.append(dict(padtop=0, beats=[
    "To finish, an exam style question. Find the stationary point of y equals x squared minus four x plus five, all cubed, and decide its nature.",
    "Pause the video and have a go first.",
    "Welcome back. d y by d x equals three times x squared minus four x plus five, squared, times two x minus four.",
    "Set it to zero. The bracket squared can never be zero, because x squared minus four x plus five is x minus two, squared, plus one. That's always at least one.",
    "So the only solution is two x minus four equals zero. x equals two. Then y is one cubed, which is one.",
    "Check the signs. At x equals one, the factor two x minus four is negative. At x equals three, it's positive. So the gradient goes from negative to positive.",
    "That's a local minimum at the point two, one."],
  label="Exam-style question", pause=1, els=[
  (0, "up",  '<div class="qbox"><span class="tag small">Exam-style</span><span class="qtext">y = (x² − 4x + 5)³. Find the stationary point and its nature.</span></div>', None, ""),
  (2, "pen", '<div class="wl s">' + num(1) + '<span class="pen">' + D + ' = 3(x² − 4x + 5)² × (2x − 4)</span></div>', "Welcome back", ""),
  (3, "pen", '<div class="wl s">' + num(2) + '<span class="pen">x² − 4x + 5 = (x − 2)² + 1 ≥ 1, never 0</span></div>', "can never be zero", ""),
  (4, "pen", '<div class="wl s">' + num(3) + '<span class="pen">2x − 4 = 0 ⇒ x = 2, &nbsp;y = 1³ = 1</span></div>', "x equals two", ""),
  (5, "pen", '<div class="wl s">' + num(4) + '<span class="pen">x = 1: negative &nbsp;·&nbsp; x = 3: positive</span></div>', "Check the signs", ""),
  (6, "pen", '<div class="wl s">' + num(5) + '<span class="pen ans">' + hl('local minimum at (2, 1)') + '</span></div>', "local minimum", ""),]))

SCENES.append(dict(padtop=150, beats=[
    "So, the chain rule. Differentiate the outside, keep the inside, then multiply by the derivative of the inside.",
    "For a power, bring the power down. For an exponential, e stays. For a log, divide by the inside. For trig, sin becomes cos, with the inside's derivative on the front.",
    "Next in the playlist is the product rule.",
    "And if you want more practice questions like these, the Show Your Working study guide for your course is linked below. See you in the next one."],
  label="Summary", layout="center", els=[
  (0, "up",  '<div class="big">' + hl('dy/dx = dy/du × du/dx') + '</div>', None, ""),
  (1, "up",  '<div class="srow"><span class="eq">[f]ⁿ</span><span class="sm">→ n[f]ⁿ⁻¹ × f′</span></div>', "bring the power down", ""),
  (1, "up",  '<div class="srow"><span class="eq pn">e^f</span><span class="sm">→ f′ e^f</span></div>', "e stays", ""),
  (1, "up",  '<div class="srow"><span class="eq mr">ln f</span><span class="sm">→ ' + ifr('f′', 'f') + '</span></div>', "divide by the inside", ""),
  (2, "stamp", '<div class="tag gap">Next up: The product rule →</div>', None, ""),]))

# --- packaging -------------------------------------------------------------
YT = dict(
    title="The Chain Rule Explained: Powers, e^x, ln and Trig",
    hook="How to use the chain rule to differentiate a function inside a function: dy/dx = dy/du x du/dx. Differentiate (3x+2)^5, e^(sin 3x) and ln(x^2+3), find tangents and stationary points, and avoid the mistakes that lose marks.",
    chapters=["The exam question", "The chain rule idea", "Shortcuts for powers, exponentials, logs and trig",
              "Example 1: (x² + 1)⁴", "Example 2: tangent to √(4x + 1)", "Example 3: three layers, e^(sin 3x)",
              "Back to the hook: (3x + 2)⁵", "Common mistakes that cost marks", "Exam-style stationary point question", "Summary"],
    covered=["Composite functions: the inside and the outside",
             "The chain rule dy/dx = dy/du × du/dx",
             "The shortcut for powers, exponentials, logs and trig",
             "Differentiating a square root as a power",
             "Finding the equation of a tangent",
             "Differentiating three layers at once",
             "Finding and classifying a stationary point",
             "The forgotten-inside and log-numerator mistakes"],
    assumes="the power rule and the derivatives of e^x, ln x and sin x",
    problems=[(0, "Differentiate y = (3x + 2)^5."),
              (3, "Differentiate y = (x² + 1)⁴ and find the gradient at x = 1."),
              (4, "Find the equation of the tangent to y = √(4x + 1) at x = 2."),
              (5, "Differentiate y = e^(sin 3x)."),
              (8, "Find the stationary point of y = (x² − 4x + 5)³ and its nature.")],
    tags=["chain rule", "chain rule differentiation", "differentiate composite functions", "chain rule examples", "chain rule calculus",
          "derivative of e to the f(x)", "derivative of ln f(x)", "differentiate sin(3x)", "maths methods calculus", "differentiation rules"],
    hashtags=["maths", "calculus", "chainrule"],
)
THUMB = dict(title_a="THE CHAIN", title_b="RULE", pen="y = (3x + 2)⁵",
             head="DON'T <span class=\"hlwrap\">SKIP<b></b></span> THE 3",
             stamp_big="15(3x+2)⁴", stamp_small="not 5(…)⁴")
SHORTS = [dict(title="Differentiate (3x+2)^5: you forgot the 3", scenes=[0, 6],
               caption_hook="(3x+2)^5 differentiates to 5(3x+2)^4? You forgot the 3.")]
