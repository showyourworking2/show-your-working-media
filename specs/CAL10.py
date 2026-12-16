"""The quotient rule (CAL10)."""
import math, re
from lib import graph, TICK, CROSS, hl, strike, frac, num

ID = "CAL10"
TITLE = "The quotient rule"
FOOTER = "Differential calculus"

def ifr(a, b):
    a = a.strip(); b = b.strip()
    if re.search(r'[ +−\-]', a): a = '(' + a + ')'
    if re.search(r'[ +−\-]', b): b = '(' + b + ')'
    return a + '/' + b

D = 'dy/dx'
exp, sin, cos = math.exp, math.sin, math.cos
nan = float('nan')

SCENES = []
SCENES.append(dict(padtop=150, beats=[
    "Quick one. Differentiate y equals two x plus three, over x minus one.",
    "Lots of students differentiate the top, differentiate the bottom, and divide. Two over one, so two. It looks tidy. It's wrong.",
    "When one function is divided by another, you need the quotient rule. Get it right and the answer is one tidy fraction. Then we'll use it on exponentials, trig and a classic proof."],
  label="The hook", layout="center", els=[
  (0, "up",  '<div class="mono">Exam favourite · differentiate</div>', None, ""),
  (0, "pen", '<div class="pen huge">y = ' + ifr('2x + 3', 'x − 1') + '</div>', "Differentiate", ""),
  (1, "pen", '<div class="pen mr big2">' + strike(D + ' = ' + ifr('2', '1') + ' = 2') + '</div>', "Two over one", ""),
  (1, "stamp", '<div class="tag">Wrong.</div>', "It's wrong.", ""),
  (2, "up",  '<div class="big gap">The ' + hl('quotient rule') + '</div>', "the quotient rule", ""),
  (2, "up",  '<div class="mono">One fraction · then exponentials, trig and a proof</div>', "one tidy fraction", ""),]))

SCENES.append(dict(padtop=100, beats=[
    "Why can't you just divide the derivatives? Test it on something you know.",
    "x squared over x is just x, and the derivative of x is one.",
    "But divide the derivatives of the top and bottom, two x over one, and you get two x. That's not one.",
    "So the top and bottom both matter, and the order matters too. The rule is v times u dash, minus u times v dash, all over v squared.",
    "That's the quotient rule. d by d x of u over v equals v u dash, minus u v dash, over v squared."],
  label="The idea", els=[
  (0, "up",  '<div class="mono">Why not divide the derivatives?</div>', None, ""),
  (1, "pen", '<div class="wl">' + num(1) + '<span class="pen">' + ifr('x²', 'x') + ' = x &nbsp;⇒&nbsp; derivative 1</span></div>', "the derivative of x is one", ""),
  (2, "pen", '<div class="wl">' + num(2) + '<span class="pen">' + strike(ifr('2x', '1') + ' = 2x') + ' ≠ 1</span></div>', "That's not one", ""),
  (3, "up",  '<div class="sm">order matters: v u′ − u v′, over v²</div>', "the order matters", ""),
  (4, "pen", '<div class="wl">' + num(3) + '<span class="pen">' + hl('(u/v)′ = ' + ifr('vu′ − uv′', 'v²')) + '</span></div>', "That's the quotient rule", ""),]))

SCENES.append(dict(padtop=100, beats=[
    "Here's how to run it. Name the top u and the bottom v. Find u dash and v dash.",
    "Plug into v u dash, minus u v dash, over v squared. Put brackets round everything, so the minus sign does its job.",
    "Then simplify the top. The bottom stays as v squared. Don't expand it.",
    "One warning. If the bottom is just a number or a single power of x, skip the rule. x cubed plus four x, over x squared, simplifies to x plus four over x, and that's easy to differentiate."],
  label="The rule", els=[
  (0, "up",  '<div class="mono">Four quick steps</div>', None, ""),
  (0, "pen", '<div class="wl">' + num(1) + '<span class="pen">top u, bottom v · find u′ and v′</span></div>', "Name the top u", ""),
  (1, "pen", '<div class="wl">' + num(2) + '<span class="pen">' + D + ' = ' + ifr('(v)(u′) − (u)(v′)', 'v²') + '</span></div>', "Plug into", ""),
  (2, "pen", '<div class="wl">' + num(3) + '<span class="pen">simplify the top · leave v² alone</span></div>', "The bottom stays as v squared", ""),
  (3, "up",  '<div class="sm">single power on the bottom? ' + ifr('x³ + 4x', 'x²') + ' = x + 4/x · no rule needed</div>', "skip the rule", ""),]))

SCENES.append(dict(padtop=60, beats=[
    "Example one. Differentiate y equals x squared, over x plus one. Then find the gradient at x equals one.",
    "u is x squared, so u dash is two x. v is x plus one, so v dash is one.",
    "Plug in. v u dash is x plus one, times two x. Minus u v dash, which is x squared, times one. All over x plus one, squared.",
    "The top is two x squared plus two x, minus x squared. That's x squared plus two x, which is x times x plus two.",
    "At x equals one, the top is one times three, which is three. The bottom is two squared, which is four. The gradient is three quarters."],
  label="Example 1", els=[
  (0, "up",  '<div class="mono">Example 1 · power over linear</div>', None, ""),
  (0, "pen", '<div class="pen huge">y = ' + ifr('x²', 'x + 1') + '</div>', "x squared, over x plus one", ""),
  (1, "pen", '<div class="wl">' + num(1) + '<span class="pen">u = x², u′ = 2x &nbsp;·&nbsp; v = x + 1, v′ = 1</span></div>', "u is x squared", ""),
  (2, "pen", '<div class="wl">' + num(2) + '<span class="pen">' + D + ' = ' + ifr('(x + 1)(2x) − (x²)(1)', '(x + 1)²') + '</span></div>', "Plug in", ""),
  (3, "pen", '<div class="wl">' + num(3) + '<span class="pen">' + D + ' = ' + hl(ifr('x(x + 2)', '(x + 1)²')) + '</span></div>', "x times x plus two", ""),
  (4, "up",  '<div class="res">' + TICK + '<span class="sm">x = 1: ' + ifr('3', '4') + ' = <b>0.75</b></span></div>', "three quarters", ""),]))

SCENES.append(dict(padtop=60, beats=[
    "Example two. Find the stationary point of y equals e to the x, over x, for x greater than zero, and decide its nature.",
    "u is e to the x, so u dash is e to the x. v is x, so v dash is one.",
    "Plug in. x times e to the x, minus e to the x times one. All over x squared.",
    "Take out e to the x. d y by d x equals e to the x, times x minus one, over x squared.",
    "e to the x is never zero, and x squared is positive. So x minus one equals zero. x equals one, and y equals e, about two point seven two.",
    "For x below one, x minus one is negative. For x above one, it's positive. Negative to positive, so it's a minimum."],
  label="Example 2", right=graph("g2", 600, 540, (-0.1, 3), (-0.5, 9),
      [(lambda x: exp(x) / x if x > 0.12 else nan, "ink")], points=[(1, math.e)]),
  right_beat=5, right_at="so it's a minimum", els=[
  (0, "up",  '<div class="mono">Example 2 · stationary point of eˣ/x</div>', None, ""),
  (0, "pen", '<div class="pen huge">y = ' + ifr('eˣ', 'x') + '</div>', "e to the x, over x", ""),
  (1, "pen", '<div class="wl">' + num(1) + '<span class="pen">u = eˣ, u′ = eˣ &nbsp;·&nbsp; v = x, v′ = 1</span></div>', "u is e to the x", ""),
  (2, "pen", '<div class="wl">' + num(2) + '<span class="pen">' + D + ' = ' + ifr('xeˣ − eˣ', 'x²') + '</span></div>', "Plug in", ""),
  (3, "pen", '<div class="wl">' + num(3) + '<span class="pen">' + D + ' = ' + ifr('eˣ(x − 1)', 'x²') + '</span></div>', "Take out e to the x", ""),
  (4, "pen", '<div class="wl">' + num(4) + '<span class="pen">x = 1, &nbsp;y = e ≈ 2.72</span></div>', "x equals one, and y equals e", ""),
  (5, "up",  '<div class="res">' + TICK + '<span class="sm">' + hl('minimum at (1, e)') + '</span></div>', "it's a minimum", ""),]))

SCENES.append(dict(padtop=60, beats=[
    "Example three. Find the stationary points of y equals x, over x squared plus one, and decide their nature.",
    "u is x, so u dash is one. v is x squared plus one, so v dash is two x.",
    "Plug in. x squared plus one, times one. Minus x times two x. All over x squared plus one, squared.",
    "The top is x squared plus one, minus two x squared. That's one minus x squared.",
    "Set it to zero. x equals one or negative one. Then y is one half, or negative one half.",
    "Check the signs. The bottom is always positive, so only one minus x squared matters. It's negative below negative one, positive between, and negative above one. So negative one is a minimum, and one is a maximum."],
  label="Example 3", right=graph("g3", 600, 540, (-4, 4), (-0.8, 0.8),
      [(lambda x: x / (x * x + 1), "ink")], points=[(1, 0.5), (-1, -0.5)]),
  right_beat=5, right_at="Check the signs", els=[
  (0, "up",  '<div class="mono">Example 3 · stationary points of x/(x²+1)</div>', None, ""),
  (0, "pen", '<div class="pen huge">y = ' + ifr('x', 'x² + 1') + '</div>', "x, over x squared plus one", ""),
  (1, "pen", '<div class="wl">' + num(1) + '<span class="pen">u′ = 1 &nbsp;·&nbsp; v′ = 2x</span></div>', "u is x", ""),
  (2, "pen", '<div class="wl">' + num(2) + '<span class="pen">' + D + ' = ' + ifr('(x² + 1)(1) − (x)(2x)', '(x² + 1)²') + '</span></div>', "Plug in", ""),
  (3, "pen", '<div class="wl">' + num(3) + '<span class="pen">' + D + ' = ' + hl(ifr('1 − x²', '(x² + 1)²')) + '</span></div>', "one minus x squared", ""),
  (4, "pen", '<div class="wl">' + num(4) + '<span class="pen">x = ±1: &nbsp;y = ±½</span></div>', "x equals one or negative one", ""),
  (5, "up",  '<div class="res">' + TICK + '<span class="sm">−1: − → + (min) · 1: + → − (max)</span></div>', "negative one is a minimum", ""),]))

SCENES.append(dict(padtop=100, padtop_v=0, beats=[
    "Now back to the opening question. Differentiate y equals two x plus three, over x minus one.",
    "u dash is two, and v dash is one. So v u dash is x minus one, times two. Minus u v dash, which is two x plus three. All over x minus one, squared.",
    "The top is two x minus two, minus two x, minus three. That's negative five. So d y by d x equals negative five, over x minus one, squared.",
    "Here's proof the wrong answer fails. At x equals two, y is seven, and at two point one it's about six point five five. The curve is falling, by about four and a half per unit. The wrong answer, two, says it's rising. The right answer is negative five."],
  label="Back to the hook", right=graph("g4", 600, 540, (0.4, 4.2), (-4, 14),
      [(lambda x: (2 * x + 3) / (x - 1) if abs(x - 1) > 0.2 else nan, "ink"), (lambda x: 7 - 5 * (x - 2), "blue")], points=[(2, 7)]),
  right_beat=3, right_at="Here's proof", els=[
  (0, "pen", '<div class="pen huge">y = ' + ifr('2x + 3', 'x − 1') + '</div>', "two x plus three, over x minus one", ""),
  (2, "pen", '<div class="wl">' + num(1) + '<span class="pen">' + D + ' = ' + hl(ifr('−5', '(x − 1)²')) + '</span></div>', "So d y by d x equals negative five", ""),
  (3, "up",  '<div class="res">' + CROSS + '<span class="sm mr">wrong answer: 2 (rising)</span></div>', "The wrong answer", ""),
  (3, "up",  '<div class="res">' + TICK + '<span class="sm">x = 2: −5 / 1 = <b>−5</b> (falling)</span></div>', "The right answer is negative five", ""),]))

SCENES.append(dict(padtop=120, beats=[
    "Now, the mistakes that cost marks.",
    "Mistake one. Dividing the derivatives. Students differentiate x over x plus one, and write one over one.",
    "The quotient rule gives x plus one, minus x, over x plus one, squared. That's one over x plus one, squared.",
    "Mistake two. Getting the order backwards. Students write u v dash, minus v u dash. For x squared over x plus one, that has the wrong sign on everything.",
    "Remember v u dash first. Then minus u v dash. The bottom times the derivative of the top comes first."],
  label="Mistakes that cost marks", layout="mistakes", els=[
  (0, "up",  '<div class="mid mr">Mistakes that cost marks</div>', None, ""),
  (1, "up",  '<div class="mono gap">Mistake 1 · dividing the derivatives</div>', None, ""),
  (1, "pen", '<div class="mrow"><div class="wrong">' + CROSS + '<span class="pen">' + strike('d/dx ' + ifr('x', 'x + 1') + ' = ' + ifr('1', '1')) + '</span></div></div>', "write one over one", ""),
  (2, "pen", '<div class="mrow"><div class="right">' + TICK + '<span class="pen">d/dx ' + ifr('x', 'x + 1') + ' = ' + ifr('1', '(x + 1)²') + '</span></div></div>', "That's one over x plus one, squared", ""),
  (3, "up",  '<div class="mono gap">Mistake 2 · the order</div>', None, ""),
  (3, "pen", '<div class="mrow"><div class="wrong">' + CROSS + '<span class="pen">' + strike(ifr('uv′ − vu′', 'v²')) + '</span></div></div>', "write u v dash, minus v u dash", ""),
  (4, "pen", '<div class="mrow"><div class="right">' + TICK + '<span class="pen">' + ifr('vu′ − uv′', 'v²') + '</span></div></div>', "v u dash first", ""),]))

SCENES.append(dict(padtop=0, beats=[
    "To finish, a classic exam question. Use the quotient rule to show that the derivative of tan x is one over cos squared x.",
    "Pause the video and have a go first.",
    "Welcome back. Write tan x as sin x over cos x. u is sin x, so u dash is cos x. v is cos x, so v dash is negative sin x.",
    "Plug in. cos x times cos x. Minus sin x times negative sin x. All over cos squared x.",
    "Minus a negative is a plus. The top is cos squared x, plus sin squared x.",
    "And that's one. So d y by d x is one over cos squared x, which you may also see written sec squared x. That's what we wanted to show."],
  label="Exam-style question", pause=1, els=[
  (0, "up",  '<div class="qbox"><span class="tag small">Exam-style</span><span class="qtext">Use the quotient rule to show d/dx (tan x) = 1/cos²x.</span></div>', None, ""),
  (2, "pen", '<div class="wl s">' + num(1) + '<span class="pen">tan x = ' + ifr('sin x', 'cos x') + ' · u′ = cos x, v′ = −sin x</span></div>', "Welcome back", ""),
  (3, "pen", '<div class="wl s">' + num(2) + '<span class="pen">' + D + ' = ' + ifr('cos x · cos x − sin x · (−sin x)', 'cos²x') + '</span></div>', "Plug in", ""),
  (4, "pen", '<div class="wl s">' + num(3) + '<span class="pen">= ' + ifr('cos²x + sin²x', 'cos²x') + '</span></div>', "Minus a negative is a plus", ""),
  (5, "pen", '<div class="wl s">' + num(4) + '<span class="pen ans">' + hl('= ' + ifr('1', 'cos²x') + ' = sec²x') + '</span></div>', "sec squared x", ""),]))

SCENES.append(dict(padtop=150, beats=[
    "So, the quotient rule. d by d x of u over v equals v u dash, minus u v dash, over v squared.",
    "Name u and v. Find u dash and v dash. Plug in with brackets. Simplify the top, and leave the bottom squared. Don't divide the derivatives, and keep the order.",
    "Next in the playlist is the second derivative.",
    "And if you want more practice questions like these, the Show Your Working study guide for your course is linked below. See you in the next one."],
  label="Summary", layout="center", els=[
  (0, "up",  '<div class="big">' + hl('(u/v)′ = ' + ifr('vu′ − uv′', 'v²')) + '</div>', None, ""),
  (1, "up",  '<div class="srow"><span class="eq">Name</span><span class="sm">u (top) and v (bottom)</span></div>', "Name u and v", ""),
  (1, "up",  '<div class="srow"><span class="eq pn">Plug in</span><span class="sm">brackets round everything</span></div>', "Plug in with brackets", ""),
  (1, "up",  '<div class="srow"><span class="eq mr">Simplify</span><span class="sm">top only · bottom stays v²</span></div>', "leave the bottom squared", ""),
  (2, "stamp", '<div class="tag gap">Next up: The second derivative →</div>', None, ""),]))

# --- packaging -------------------------------------------------------------
YT = dict(
    title="The Quotient Rule Explained: 3 Examples and a Proof",
    hook="How to use the quotient rule: (u/v)' = (v u' - u v') / v^2. Differentiate (2x+3)/(x-1), x^2/(x+1), e^x/x and x/(x^2+1), find stationary points, and prove that the derivative of tan x is sec^2 x.",
    chapters=["The exam question", "Why you can't divide the derivatives", "The quotient rule in four steps",
              "Example 1: x² / (x + 1)", "Example 2: stationary point of eˣ / x", "Example 3: x / (x² + 1)",
              "Back to the hook: (2x + 3) / (x − 1)", "Common mistakes that cost marks", "Exam-style proof: d/dx tan x", "Summary"],
    covered=["Why the derivative of a quotient isn't the quotient of the derivatives",
             "The quotient rule (u/v)' = (vu' - uv') / v^2",
             "Quotients with powers, exponentials and trig",
             "When to skip the rule by simplifying first",
             "Finding and classifying stationary points",
             "Proving the derivative of tan x with the quotient rule",
             "The divided-derivatives and wrong-order mistakes"],
    assumes="the product rule and the derivatives of e^x, sin x and cos x",
    problems=[(0, "Differentiate y = (2x + 3)/(x − 1)."),
              (3, "Differentiate y = x²/(x + 1) and find the gradient at x = 1."),
              (4, "Find the stationary point of y = e^x/x for x > 0 and its nature."),
              (5, "Find the stationary points of y = x/(x² + 1) and their nature."),
              (8, "Use the quotient rule to show d/dx(tan x) = sec² x.")],
    tags=["quotient rule", "quotient rule differentiation", "quotient rule calculus", "quotient rule examples", "differentiate a fraction",
          "derivative of tan x proof", "differentiate e^x over x", "u over v rule", "maths methods calculus", "differentiation rules"],
    hashtags=["maths", "calculus", "quotientrule"],
)
THUMB = dict(title_a="THE QUOTIENT", title_b="RULE", pen="y = (2x+3)/(x−1)",
             head="DON'T <span class=\"hlwrap\">DIVIDE<b></b></span>",
             stamp_big="vu′ − uv′", stamp_small="over v²")
SHORTS = [dict(title="Differentiate (2x+3)/(x−1): don't divide derivatives", scenes=[0, 6],
               caption_hook="(2x+3)/(x−1) differentiates to 2? Wrong.")]
