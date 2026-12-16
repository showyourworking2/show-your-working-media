"""Antiderivatives of exponentials, trig and f(ax + b) (INT01)."""
import math, re
from lib import graph, TICK, CROSS, hl, strike, frac, num

ID = "INT01"
TITLE = "Antiderivatives of exponentials, trig and f(ax + b)"
FOOTER = "Integral calculus"

SCENES = []
SCENES.append(dict(padtop=150, beats=[
    "Quick one. Antidifferentiate cos of three x.",
    "Lots of students write sin three x, plus c. It looks right. But differentiate it to check, and the chain rule gives three cos three x. That's three times too big.",
    "A one line fix, and then we'll use it on exponentials, trig functions, and brackets raised to a power."],
  label="The hook", layout="center", els=[
  (0, "up",  '<div class="mono">Exam trap · the inner function</div>', None, ""),
  (0, "pen", '<div class="pen huge">∫ cos 3x dx = ?</div>', "cos of three x", ""),
  (1, "pen", '<div class="pen mr big2">' + strike('sin 3x + c') + '</div>', "sin three x, plus c", ""),
  (1, "stamp", '<div class="tag">Three times too big.</div>', "three times too big", ""),
  (2, "up",  '<div class="big gap">A ' + hl('one line') + ' fix</div>', "one line fix", ""),
  (2, "up",  '<div class="mono">Exponentials · trig · (ax + b)ⁿ</div>', "exponentials", ""),]))

SCENES.append(dict(padtop=100, beats=[
    "Differentiating a function of a linear expression multiplies by the inner gradient. So when you reverse it, you divide by that gradient.",
    "For e to the k x, differentiating gives k e to the k x. So reversing it, you divide by k. The antiderivative is e to the k x, over k, plus c.",
    "For cos of k x, differentiating gives minus k sin k x. So the antiderivative of sin k x is minus cos k x, over k.",
    "And the antiderivative of cos k x is sin k x, over k. Angles are always in radians."],
  label="The idea", els=[
  (0, "up",  '<div class="mono">Reverse the chain rule: divide by k</div>', None, ""),
  (1, "pen", '<div class="wl">' + num(1) + '<span class="pen">∫ e^(kx) dx = e^(kx)/k + c</span></div>', "reversing it, you divide by k", ""),
  (2, "pen", '<div class="wl">' + num(2) + '<span class="pen">∫ sin kx dx = −cos(kx)/k + c</span></div>', "minus cos k x", ""),
  (3, "pen", '<div class="wl">' + num(3) + '<span class="pen">∫ cos kx dx = sin(kx)/k + c</span></div>', "sin k x, over k", ""),
  (3, "up",  '<div class="sm">angles in ' + hl('radians') + '</div>', "radians", ""),]))

SCENES.append(dict(padtop=100, beats=[
    "The same idea works for any linear inside, a x plus b.",
    "For e to the a x plus b, the antiderivative is e to the a x plus b, over a. The same goes for sine and cosine of a x plus b.",
    "For a bracket raised to a power, a x plus b, to the n, add one to the power, then divide by a times the new power. This needs n not equal to negative one.",
    "And it's linear. Constants come out, and sums are done term by term."],
  label="The rules", layout="center", els=[
  (0, "up",  '<div class="mono">Any linear inside, ax + b</div>', None, ""),
  (1, "pen", '<div class="wl">' + num(1) + '<span class="pen">∫ e^(ax+b) dx = e^(ax+b)/a + c</span></div>', "over a", ""),
  (2, "pen", '<div class="wl">' + num(2) + '<span class="pen">∫ (ax+b)ⁿ dx = (ax+b)ⁿ⁺¹ / [a(n + 1)] + c</span></div>', "add one to the power", ""),
  (3, "pen", '<div class="wl">' + num(3) + '<span class="pen">' + hl('constants out · term by term') + '</span></div>', "it's linear", ""),]))

SCENES.append(dict(padtop=60, beats=[
    "Example one. Find the antiderivative of four e to the two x, minus three e to the negative x.",
    "Take each term separately. For four e to the two x, divide by two. Four over two is two, so two e to the two x.",
    "For minus three e to the negative x, divide by negative one. Minus three over negative one is plus three. So plus three e to the negative x.",
    "Add the constant. The answer is two e to the two x, plus three e to the negative x, plus c.",
    "Check by differentiating. Four e to the two x, minus three e to the negative x. It matches."],
  label="Example 1", els=[
  (0, "up",  '<div class="mono">Example 1 · exponentials</div>', None, ""),
  (0, "pen", '<div class="pen huge">∫ (4e^(2x) − 3e^(−x)) dx</div>', "four e to the two x", ""),
  (1, "pen", '<div class="wl">' + num(1) + '<span class="pen">4e^(2x) → 4/2 · e^(2x) = 2e^(2x)</span></div>', "divide by two", ""),
  (2, "pen", '<div class="wl">' + num(2) + '<span class="pen">−3e^(−x) → −3/(−1) · e^(−x) = +3e^(−x)</span></div>', "divide by negative one", ""),
  (3, "up",  '<div class="res">' + TICK + '<span class="sm"><b>2e^(2x) + 3e^(−x) + c</b></span></div>', "plus c", ""),
  (4, "up",  '<div class="sm">check: differentiate back ✓</div>', "Check by differentiating", ""),]))

SCENES.append(dict(padtop=60, beats=[
    "Example two. Find the antiderivative of three sin two x, plus four cos four x.",
    "For three sin two x, the antiderivative of sin two x is minus cos two x over two. Times three, that's minus three halves cos two x.",
    "For four cos four x, the antiderivative of cos four x is sin four x over four. Times four, that's sin four x.",
    "So the answer is minus three halves cos two x, plus sin four x, plus c.",
    "Check. Differentiating minus three halves cos two x gives three sin two x. Differentiating sin four x gives four cos four x. It matches."],
  label="Example 2", els=[
  (0, "up",  '<div class="mono">Example 2 · trig</div>', None, ""),
  (0, "pen", '<div class="pen huge">∫ (3 sin 2x + 4 cos 4x) dx</div>', "three sin two x", ""),
  (1, "pen", '<div class="wl">' + num(1) + '<span class="pen">3 sin 2x → 3 · (−cos 2x / 2) = −(3/2) cos 2x</span></div>', "minus cos two x over two", ""),
  (2, "pen", '<div class="wl">' + num(2) + '<span class="pen">4 cos 4x → 4 · (sin 4x / 4) = sin 4x</span></div>', "sin four x over four", ""),
  (3, "up",  '<div class="res">' + TICK + '<span class="sm"><b>−(3/2) cos 2x + sin 4x + c</b></span></div>', "plus c", ""),
  (4, "up",  '<div class="sm">check: differentiate back ✓</div>', "Check", ""),]))

SCENES.append(dict(padtop=60, beats=[
    "Example three. Given f dash of x is eight, times two x minus one, cubed, plus two e to the two x minus one, and f of a half is four, find f of x.",
    "For the bracket, add one to the power to get four, then divide by two times four. Eight over eight is one. So two x minus one, to the fourth.",
    "For the exponential, divide by two. Two over two is one. So e to the two x minus one.",
    "So f of x is two x minus one, to the fourth, plus e to the two x minus one, plus c.",
    "Now f of a half. When x is a half, two x minus one is zero. So zero, plus e to the zero, plus c, equals four. One plus c is four, so c is three."],
  label="Example 3", els=[
  (0, "up",  '<div class="mono">Example 3 · brackets and e^(ax+b)</div>', None, ""),
  (0, "pen", '<div class="pen huge">f′(x) = 8(2x − 1)³ + 2e^(2x−1)</div>', "eight, times two x minus one, cubed", ""),
  (1, "pen", '<div class="wl">' + num(1) + '<span class="pen">8(2x − 1)³ → 8/(2·4) · (2x − 1)⁴ = (2x − 1)⁴</span></div>', "divide by two times four", ""),
  (2, "pen", '<div class="wl">' + num(2) + '<span class="pen">2e^(2x−1) → e^(2x−1)</span></div>', "divide by two", ""),
  (3, "pen", '<div class="wl">' + num(3) + '<span class="pen">f(x) = (2x − 1)⁴ + e^(2x−1) + c</span></div>', "So f of x is", ""),
  (4, "up",  '<div class="res">' + TICK + '<span class="sm">f(½) = 0 + 1 + c = 4 ⇒ <b>c = 3</b></span></div>', "so c is three", ""),]))

SCENES.append(dict(padtop=100, padtop_v=0, beats=[
    "Now back to the opening question. Antidifferentiate cos of three x.",
    "The rule says, divide by the number in front of x. So the antiderivative is sin three x, over three, plus c.",
    "Check by differentiating. The derivative of sin three x over three is three cos three x, over three. That's cos three x. It matches.",
    "So it's one third sin three x, plus c. The one third is the mark. It cancels the three from the chain rule."],
  label="Back to the hook", layout="center", els=[
  (0, "pen", '<div class="pen huge">∫ cos 3x dx</div>', "cos of three x", ""),
  (1, "pen", '<div class="wl">' + num(1) + '<span class="pen">divide by 3: sin(3x)/3 + c</span></div>', "divide by the number in front of x", ""),
  (2, "pen", '<div class="wl">' + num(2) + '<span class="pen">d/dx [sin(3x)/3] = 3cos(3x)/3 = cos 3x</span></div>', "Check by differentiating", ""),
  (3, "up",  '<div class="res">' + TICK + '<span class="sm"><b>⅓ sin 3x + c</b></span></div>', "one third sin three x", ""),]))

SCENES.append(dict(padtop=120, beats=[
    "Now, the mistakes that cost marks.",
    "Mistake one. Forgetting to divide by k. Students write the antiderivative of e to the two x as e to the two x, plus c.",
    "Differentiate it and you get two e to the two x. So divide by two. The answer is a half, e to the two x.",
    "Mistake two. Getting the sign of sine wrong. Students write the antiderivative of sin x as cos x.",
    "Differentiating cos x gives minus sin x. So the antiderivative of sin x is minus cos x."],
  label="Mistakes that cost marks", layout="mistakes", els=[
  (0, "up",  '<div class="mid mr">Mistakes that cost marks</div>', None, ""),
  (1, "up",  '<div class="mono gap">Mistake 1 · forgetting ÷ k</div>', None, ""),
  (1, "pen", '<div class="mrow"><div class="wrong">' + CROSS + '<span class="pen">' + strike('∫ e^(2x) dx = e^(2x) + c') + '</span></div></div>', "as e to the two x, plus c", ""),
  (2, "pen", '<div class="mrow"><div class="right">' + TICK + '<span class="pen">∫ e^(2x) dx = ½ e^(2x) + c</span></div></div>', "divide by two", ""),
  (3, "up",  '<div class="mono gap">Mistake 2 · the sign of sine</div>', None, ""),
  (3, "pen", '<div class="mrow"><div class="wrong">' + CROSS + '<span class="pen">' + strike('∫ sin x dx = cos x + c') + '</span></div></div>', "as cos x", ""),
  (4, "pen", '<div class="mrow"><div class="right">' + TICK + '<span class="pen">∫ sin x dx = −cos x + c</span></div></div>', "minus cos x", ""),]))

SCENES.append(dict(padtop=0, beats=[
    "To finish, an exam style question. Given f dash of x equals four cos two x, minus six e to the negative three x, and f of zero equals five, find f of x.",
    "Pause the video and have a go first.",
    "Welcome back. For four cos two x, divide by two. That's two sin two x.",
    "For minus six e to the negative three x, divide by negative three. Minus six over negative three is plus two. So plus two e to the negative three x.",
    "So f of x is two sin two x, plus two e to the negative three x, plus c.",
    "Use f of zero equals five. Sin zero is zero, and e to the zero is one. So zero, plus two, plus c, equals five. c is three.",
    "So f of x is two sin two x, plus two e to the negative three x, plus three."],
  label="Exam-style question", pause=1, els=[
  (0, "up",  '<div class="qbox"><span class="tag small">Exam-style</span><span class="qtext">f′(x) = 4cos 2x − 6e^(−3x) and f(0) = 5. Find f(x).</span></div>', None, ""),
  (2, "pen", '<div class="wl s">' + num(1) + '<span class="pen">4cos 2x → 2 sin 2x</span></div>', "divide by two", ""),
  (3, "pen", '<div class="wl s">' + num(2) + '<span class="pen">−6e^(−3x) → +2e^(−3x)</span></div>', "divide by negative three", ""),
  (4, "pen", '<div class="wl s">' + num(3) + '<span class="pen">f(x) = 2 sin 2x + 2e^(−3x) + c</span></div>', "So f of x is", ""),
  (5, "pen", '<div class="wl s">' + num(4) + '<span class="pen">f(0) = 0 + 2 + c = 5 ⇒ c = 3</span></div>', "Use f of zero equals five", ""),
  (6, "pen", '<div class="wl s">' + num(5) + '<span class="pen ans">' + hl('f(x) = 2 sin 2x + 2e^(−3x) + 3') + '</span></div>', "plus three", ""),]))

SCENES.append(dict(padtop=150, beats=[
    "So, antiderivatives with a linear inside. Divide by the number in front of x.",
    "Exponentials give e to the k x over k. Sine gives minus cos over k, and cosine gives sin over k. Watch the sign, and check by differentiating.",
    "Next in the playlist is applications of integration.",
    "And if you want more practice questions like these, the Show Your Working study guide for your course is linked below. See you in the next one."],
  label="Summary", layout="center", els=[
  (0, "up",  '<div class="big">' + hl('divide by the number in front of x') + '</div>', None, ""),
  (1, "up",  '<div class="srow"><span class="eq">e^(kx)</span><span class="sm">e^(kx)/k</span></div>', "e to the k x over k", ""),
  (1, "up",  '<div class="srow"><span class="eq pn">sin kx</span><span class="sm">−cos(kx)/k</span></div>', "Sine gives minus cos over k", ""),
  (1, "up",  '<div class="srow"><span class="eq mr">cos kx</span><span class="sm">sin(kx)/k</span></div>', "cosine gives sin over k", ""),
  (2, "stamp", '<div class="tag gap">Next up: Applications of integration →</div>', None, ""),]))

# --- packaging -------------------------------------------------------------
YT = dict(
    title="Antiderivatives of e^x, sin and cos: Divide by k",
    hook="How to find antiderivatives of exponentials and trig functions: e^(kx), sin(kx), cos(kx) and (ax + b)^n. The reverse chain rule shortcut, why you divide by the coefficient of x, and the sign of the sine antiderivative. Worked examples including 4e^(2x) - 3e^(-x), 3 sin 2x + 4 cos 4x and finding f(x) from f'(x), plus the exam trap with the integral of cos 3x.",
    chapters=["The cos 3x trap", "Reverse the chain rule: divide by k", "Any linear inside: ax + b",
              "Example 1: exponentials", "Example 2: sin and cos", "Example 3: brackets and e^(ax+b)",
              "Back to the hook: cos 3x", "Common mistakes that cost marks", "Exam-style find f(x)", "Summary"],
    covered=["Antiderivative of e^(kx)",
             "Antiderivatives of sin(kx) and cos(kx)",
             "Antiderivative of (ax + b)^n",
             "Why you divide by the inner gradient",
             "The sign of the antiderivative of sine",
             "Finding the constant from a given value",
             "Checking by differentiating"],
    assumes="the chain rule, derivatives of e^x, sin and cos, and basic antidifferentiation",
    problems=[(0, "Find the integral of cos 3x."),
              (3, "Find the antiderivative of 4e^(2x) − 3e^(−x)."),
              (4, "Find the antiderivative of 3 sin 2x + 4 cos 4x."),
              (5, "Given f′(x) = 8(2x − 1)³ + 2e^(2x−1) and f(1/2) = 4, find f(x)."),
              (8, "Given f′(x) = 4cos 2x − 6e^(−3x) and f(0) = 5, find f(x).")],
    tags=["antiderivative of exponential", "integral of e^kx", "integral of sin kx", "integral of cos kx", "integration of trig functions",
          "integral of (ax+b)^n", "reverse chain rule", "integration shortcut", "maths methods calculus", "find f(x) from f'(x)"],
    hashtags=["maths", "calculus", "integration"],
)
THUMB = dict(title_a="INTEGRATING", title_b="e^x, TRIG", pen="∫ cos 3x dx",
             head="DIVIDE BY <span class=\"hlwrap\">k<b></b></span>",
             stamp_big="÷ k", stamp_small="chain rule")
SHORTS = [dict(title="∫cos 3x dx: why 'sin 3x' is wrong", scenes=[0, 6],
               caption_hook="Differentiate your answer. It's three times too big.")]
