"""Differentiating exponentials (CAL11)."""
import math
from lib import graph, TICK, CROSS, hl, strike, frac, num

ID = "CAL11"
TITLE = "Differentiating exponentials"
FOOTER = "Differential calculus"

E = lambda p: 'e<sup>' + p + '</sup>'          # e to a power
D = 'dy/dx'
DP = 'dP/dt'
DM = 'dM/dt'
ex = math.exp
P3 = lambda t: 200 * ex(0.3 * t)               # example 3 population

import re
def ifr(a, b):
    a = a.strip(); b = b.strip()
    if re.search(r'[ +−\-]', a): a = '(' + a + ')'
    if re.search(r'[ +−\-]', b): b = '(' + b + ')'
    return a + '/' + b

SCENES = []
SCENES.append(dict(padtop=150, beats=[
    "Here's one that looks easy. Differentiate y equals e to the three x.",
    "Lots of students use the power rule. Three x, times e to the power of three x minus one. Wrong.",
    "The power rule only works when x is the base. Here x is up in the power, so you need a different rule. Soon you'll do it in one line, and use it on growth questions."],
  label="The hook", layout="center", els=[
  (0, "up",  '<div class="mono">Exam favourite · differentiate</div>', None, ""),
  (0, "pen", '<div class="pen huge">y = ' + E('3x') + '</div>', "Differentiate", ""),
  (1, "pen", '<div class="pen mr big2">' + strike(D + ' = 3x ' + E('3x − 1')) + '</div>', "Three x, times e", ""),
  (1, "stamp", '<div class="tag">Wrong.</div>', "Wrong.", ""),
  (2, "up",  '<div class="big gap">x is in the ' + hl('power') + '</div>', "x is up in the power", ""),
  (2, "up",  '<div class="mono">One line · plus growth models</div>', "one line", ""),]))

SCENES.append(dict(padtop=120, beats=[
    "Start with the graph of y equals e to the x.",
    "At x equals zero, the height of the curve is one. And the gradient of the tangent there is also one.",
    "At x equals one, the height is e, about two point seven two, to two decimal places. The gradient there is also e.",
    "That happens at every point. The gradient equals the height. So e to the x is its own derivative."],
  label="The idea", right=graph("g1", 620, 560, (-2.5, 2), (-1, 7.5),
      [(ex, "ink"), (lambda x: x + 1, "blue"), (lambda x: math.e * x, "maroon")], points=[(0, 1), (1, math.e)]),
  right_beat=1, right_at="gradient of the tangent", els=[
  (0, "up",  '<div class="mono">The special curve</div>', None, ""),
  (0, "pen", '<div class="pen huge">y = ' + E('x') + '</div>', "e to the x", ""),
  (1, "pen", '<div class="wl">' + num(1) + '<span class="pen">x = 0: height 1, gradient 1</span></div>', "height of the curve is one", ""),
  (2, "pen", '<div class="wl">' + num(2) + '<span class="pen">x = 1: height e, gradient e</span></div>', "height is e", ""),
  (2, "up",  '<div class="mono">e ≈ 2.72 (2 d.p.)</div>', "two point seven two", ""),
  (3, "up",  '<div class="big gap">' + hl('gradient = height') + '</div>', "The gradient equals the height", ""),]))

SCENES.append(dict(padtop=110, beats=[
    "Here are the three rules. First, the derivative of e to the x is e to the x.",
    "Second, the derivative of e to the k x is k, e to the k x. Why the k? For k greater than zero, the graph of e to the k x is e to the x dilated by a factor of one over k from the y axis.",
    "Heights stay the same, but horizontal distances shrink, so every gradient is multiplied by k. If k is negative, the graph is also reflected in the y axis, so the gradients flip sign.",
    "Third, the derivative of e to the f of x is f dash of x, times e to the f of x. Multiply by the derivative of the power, and keep the exponential as it is.",
    "It's a case of the chain rule, which gets its own video soon."],
  label="The rules", els=[
  (0, "up",  '<div class="mono">Three rules</div>', None, ""),
  (0, "pen", '<div class="wl">' + num(1) + '<span class="pen">d/dx (' + E('x') + ') = ' + E('x') + '</span></div>', "the derivative of e to the x", ""),
  (1, "pen", '<div class="wl">' + num(2) + '<span class="pen">d/dx (' + E('kx') + ') = k' + E('kx') + '</span></div>', "Second", ""),
  (2, "up",  '<div class="sm">Dilate by 1/k from the y-axis → every gradient × k</div>', "multiplied by k", ""),
  (2, "up",  '<div class="mono">k negative: also reflected in the y-axis → gradients flip sign</div>', "If k is negative", ""),
  (3, "pen", '<div class="wl">' + num(3) + '<span class="pen">d/dx (' + E('f(x)') + ') = ' + hl("f′(x)") + ' ' + E('f(x)') + '</span></div>', "Third", ""),
  (3, "up",  '<div class="sm">Multiply by the derivative of the power (chain rule · own video soon).</div>', "Multiply by the derivative", ""),]))

SCENES.append(dict(padtop=130, beats=[
    "Example one. Differentiate y equals four e to the five x, minus e to the negative two x.",
    "Take each term on its own. The four stays in front. The power is five x, so multiply by five.",
    "In the second term, the power is negative two x, so multiply by negative two.",
    "Four times five is twenty, and minus negative two is plus two. So d y by d x equals twenty e to the five x, plus two e to the negative two x.",
    "The gradient at x equals zero? e to the zero is one, so it's twenty plus two, which is twenty two."],
  label="Example 1", els=[
  (0, "up",  '<div class="mono">Example 1 · e to the kx</div>', None, ""),
  (0, "pen", '<div class="pen huge">y = 4' + E('5x') + ' − ' + E('−2x') + '</div>', "four e to the five x", ""),
  (1, "pen", '<div class="wl">' + num(1) + '<span class="pen">4' + E('5x') + ' → 4 × 5' + E('5x') + '</span></div>', "multiply by five", ""),
  (2, "pen", '<div class="wl">' + num(2) + '<span class="pen">' + E('−2x') + ' → −2' + E('−2x') + '</span></div>', "multiply by negative two", ""),
  (3, "pen", '<div class="wl">' + num(3) + '<span class="pen">' + D + ' = ' + hl('20' + E('5x') + ' + 2' + E('−2x')) + '</span></div>', "So d y by d x", ""),
  (4, "up",  '<div class="res">' + TICK + '<span class="sm">At x = 0: 20 + 2 = <b>22</b></span></div>', "twenty plus two", ""),]))

SCENES.append(dict(padtop=60, beats=[
    "Example two. Differentiate y equals e to the x squared minus four x, and find where the gradient is zero.",
    "The power is x squared minus four x. Its derivative is two x minus four.",
    "So d y by d x equals two x minus four, times e to the x squared minus four x.",
    "Set that to zero. An exponential is always positive, so two x minus four must be zero.",
    "So x equals two, and y equals e to the negative four. d y by d x changes from negative to positive at x equals two, so it's a minimum."],
  label="Example 2", right=graph("g2", 600, 540, (-0.5, 4.5), (-0.5, 4),
      [(lambda x: ex(x * x - 4 * x), "blue")], points=[(2, ex(-4))]),
  right_beat=4, right_at="so it's a minimum", els=[
  (0, "up",  '<div class="mono">Example 2 · e to a function</div>', None, ""),
  (0, "pen", '<div class="pen huge">y = ' + E('x² − 4x') + '</div>', "e to the x squared", ""),
  (1, "pen", '<div class="wl">' + num(1) + '<span class="pen">power: x² − 4x → derivative 2x − 4</span></div>', "Its derivative", ""),
  (2, "pen", '<div class="wl">' + num(2) + '<span class="pen">' + D + ' = (2x − 4)' + E('x² − 4x') + '</span></div>', "So d y by d x", ""),
  (3, "pen", '<div class="wl">' + num(3) + '<span class="pen">' + E('x² − 4x') + ' &gt; 0, so 2x − 4 = 0</span></div>', "always positive", ""),
  (4, "pen", '<div class="wl">' + num(4) + '<span class="pen">' + D + ': − → + ⇒ minimum</span></div>', "changes from negative to positive", ""),
  (4, "up",  '<div class="res">' + TICK + '<span class="sm">Minimum at x = 2, &nbsp;y = ' + E('−4') + '</span></div>', "So x equals two", ""),]))

SCENES.append(dict(padtop=60, beats=[
    "Example three. A bacteria population is P equals two hundred e to the zero point three t, with t in hours. How fast is it growing after five hours?",
    "The power is zero point three t, so multiply by zero point three. Zero point three times two hundred is sixty. So d P by d t equals sixty e to the zero point three t.",
    "Now substitute t equals five. That's sixty e to the one point five, which is about two hundred and sixty nine bacteria per hour, to the nearest whole number.",
    "Here's the big idea. Sixty e to the zero point three t is zero point three, times two hundred e to the zero point three t. That's just zero point three P.",
    "So the rate of growth is proportional to the population. d P by d t equals k P. Bigger means faster."],
  label="Example 3", right=graph("g3", 600, 540, (0, 8), (-150, 2400),
      [(P3, "ink"), (lambda t: P3(5) + 0.3 * P3(5) * (t - 5), "maroon")], points=[(5, P3(5))], axis="t"),
  right_beat=2, right_at="substitute t equals five", els=[
  (0, "up",  '<div class="mono">Example 3 · growth model (t in hours)</div>', None, ""),
  (0, "pen", '<div class="pen huge">P = 200' + E('0.3t') + '</div>', "P equals two hundred", ""),
  (1, "pen", '<div class="wl">' + num(1) + '<span class="pen">' + DP + ' = 0.3 × 200' + E('0.3t') + ' = 60' + E('0.3t') + '</span></div>', "multiply by zero point three", ""),
  (2, "pen", '<div class="wl">' + num(2) + '<span class="pen">t = 5: 60' + E('1.5') + ' ≈ ' + hl('269') + ' per hour</span></div>', "sixty e to the one point five", ""),
  (3, "pen", '<div class="wl">' + num(3) + '<span class="pen">' + DP + ' = 0.3(200' + E('0.3t') + ') = 0.3P</span></div>', "That's just zero point three P", ""),
  (4, "up",  '<div class="res">' + TICK + '<span class="sm">' + DP + ' = kP: rate is proportional to size</span></div>', "proportional to the population", ""),]))

SCENES.append(dict(padtop=110, beats=[
    "Now back to the opening question. Differentiate y equals e to the three x.",
    "The power is three x, and its derivative is three. So d y by d x equals three e to the three x. One line.",
    "And here's proof the power rule was wrong. At x equals zero, three x, times e to the three x minus one, gives zero. That says the curve is flat there.",
    "But the curve is climbing. The right answer gives three, times e to the zero, which is three. And that's exactly the slope of the tangent at x equals zero."],
  label="Back to the hook", right=graph("g4", 600, 540, (-1.2, 0.8), (-1, 6),
      [(lambda x: ex(3 * x), "ink"), (lambda x: 3 * x + 1, "blue"), (lambda x: 1, "maroon")], points=[(0, 1)]),
  right_beat=2, right_at="curve is flat", els=[
  (0, "up",  '<div class="mono">Back to the hook</div>', None, ""),
  (0, "pen", '<div class="pen huge">y = ' + E('3x') + '</div>', "e to the three x", ""),
  (1, "pen", '<div class="wl">' + num(1) + '<span class="pen">power 3x → derivative 3</span></div>', "its derivative is three", ""),
  (1, "pen", '<div class="wl">' + num(2) + '<span class="pen">' + D + ' = ' + hl('3' + E('3x')) + '</span></div>', "three e to the three x", ""),
  (2, "up",  '<div class="res">' + CROSS + '<span class="sm mr">Power rule at x = 0: 3(0)' + E('−1') + ' = 0 → flat?</span></div>', "gives zero", ""),
  (3, "up",  '<div class="res">' + TICK + '<span class="sm">Correct at x = 0: 3' + E('0') + ' = <b>3</b></span></div>', "which is three", ""),]))

SCENES.append(dict(padtop=120, beats=[
    "Now, the mistakes that cost marks.",
    "Mistake one. Differentiating e to the x squared and writing e to the two x. That differentiates the power and throws away the exponential.",
    "The power stays as it is. Multiply by its derivative instead. The answer is two x, e to the x squared.",
    "Mistake two. Dropping the negative in decay. Say a mass is M equals eighty e to the negative zero point zero five t. Students often write d M by d t equals four e to the negative zero point zero five t.",
    "The derivative of the power is negative zero point zero five, so the answer is negative four e to the negative zero point zero five t. It's negative because the mass is decreasing."],
  label="Mistakes that cost marks", layout="mistakes", els=[
  (0, "up",  '<div class="mid mr">Mistakes that cost marks</div>', None, ""),
  (1, "up",  '<div class="mono gap">Mistake 1 · changing the power</div>', None, ""),
  (1, "pen", '<div class="mrow"><div class="wrong">' + CROSS + '<span class="pen">' + strike('d/dx (' + E('x²') + ') = ' + E('2x')) + '</span></div></div>', "writing e to the two x", ""),
  (2, "pen", '<div class="mrow"><div class="right">' + TICK + '<span class="pen">d/dx (' + E('x²') + ') = 2x' + E('x²') + '</span></div></div>', "The answer is", ""),
  (3, "up",  '<div class="mono gap">Mistake 2 · losing the negative</div>', None, ""),
  (3, "pen", '<div class="mrow"><div class="wrong">' + CROSS + '<span class="pen">' + strike('M = 80' + E('−0.05t') + ' ⇒ ' + DM + ' = 4' + E('−0.05t')) + '</span></div></div>', "Students often write", ""),
  (4, "pen", '<div class="mrow"><div class="right">' + TICK + '<span class="pen">' + DM + ' = −4' + E('−0.05t') + '</span></div></div>', "so the answer is", ""),]))

SCENES.append(dict(padtop=0, beats=[
    "To finish, an exam style question. P equals fifteen hundred e to the zero point zero four t, where t is in years. Show that d P by d t equals zero point zero four P. Then find when it's growing at a hundred and twenty per year, to one decimal place.",
    "Pause the video and have a go first.",
    "Welcome back. Multiply by zero point zero four. So d P by d t equals zero point zero four times fifteen hundred e to the zero point zero four t, which is sixty e to the zero point zero four t.",
    "And fifteen hundred e to the zero point zero four t is just P. So d P by d t equals zero point zero four P. Shown.",
    "Now set the rate to a hundred and twenty. Sixty e to the zero point zero four t equals one hundred and twenty, so e to the zero point zero four t equals two.",
    "Take the natural log of both sides. Zero point zero four t equals the natural log of two, so t equals the natural log of two, divided by zero point zero four.",
    "That's seventeen point three two eight and so on, so about seventeen point three years, to one decimal place.",
    "Quick check. The population is then three thousand, and zero point zero four times three thousand is a hundred and twenty."],
  label="Exam-style question", pause=1, els=[
  (0, "up",  '<div class="qbox"><span class="tag small">Exam-style</span><span class="qtext">P = 1500' + E('0.04t') + ', t in years. Show ' + DP + ' = 0.04P, then find when the population is growing at 120 per year (1 d.p.).</span></div>', None, ""),
  (2, "pen", '<div class="wl s">' + num(1) + '<span class="pen">' + DP + ' = 0.04 × 1500' + E('0.04t') + ' = 60' + E('0.04t') + '</span></div>', "So d P by d t", ""),
  (3, "pen", '<div class="wl s">' + num(2) + '<span class="pen">1500' + E('0.04t') + ' = P, so ' + hl(DP + ' = 0.04P') + '</span></div>', "is just P", ""),
  (4, "pen", '<div class="wl s">' + num(3) + '<span class="pen">60' + E('0.04t') + ' = 120 ⇒ ' + E('0.04t') + ' = 2</span></div>', "Sixty e to the", ""),
  (5, "pen", '<div class="wl s">' + num(4) + '<span class="pen">0.04t = ln 2 ⇒ t = ' + ifr('ln 2', '0.04') + '</span></div>', "Take the natural log", ""),
  (6, "pen", '<div class="wl s">' + num(5) + '<span class="pen">t = 17.328…</span><span class="pen ans">' + hl('t ≈ 17.3 years') + '</span></div>', "seventeen point three two eight", ""),
  (7, "up",  '<div class="res s">' + TICK + '<span class="sm">P = 3000 → 0.04 × 3000 = 120</span></div>', "Quick check", ""),]))

SCENES.append(dict(padtop=150, beats=[
    "So, differentiating exponentials in one line. e to the x is its own derivative. For e to the k x, multiply by k. For e to the f of x, multiply by f dash of x.",
    "And for growth models, P equals P nought, e to the k t, gives d P by d t equals k P.",
    "Next in the playlist is differentiating logarithms.",
    "And if you want more practice questions like these, the Show Your Working study guide for your course is linked below. See you in the next one."],
  label="Summary", layout="center", els=[
  (0, "up",  '<div class="big">' + hl('d/dx (' + E('x') + ') = ' + E('x')) + '</div>', None, ""),
  (0, "up",  '<div class="srow"><span class="eq">' + E('kx') + '</span><span class="sm">→ k' + E('kx') + '</span></div>', "multiply by k", ""),
  (0, "up",  '<div class="srow"><span class="eq pn">' + E('f(x)') + '</span><span class="sm">→ f′(x)' + E('f(x)') + '</span></div>', "multiply by f dash", ""),
  (1, "up",  '<div class="srow"><span class="eq mr">P = P₀' + E('kt') + '</span><span class="sm">→ ' + DP + ' = kP</span></div>', "growth models", ""),
  (2, "stamp", '<div class="tag gap">Next up: Differentiating logarithms →</div>', None, ""),]))

# --- packaging -------------------------------------------------------------
YT = dict(
    title="Differentiating Exponentials: 3 Rules and 5 Examples",
    hook="How to differentiate exponentials: the derivative of e^x is e^x, the derivative of e^(kx) is ke^(kx), and the derivative of e^(f(x)) is f'(x)e^(f(x)). Then use it on growth models like P = P0 e^(kt) to find rates of growth and show dP/dt = kP.",
    chapters=["The exam question", "Why e^x is its own derivative", "The three rules for exponentials",
              "Example 1: e to the kx", "Example 2: e to a function", "Example 3: rate of growth of a population",
              "Back to the hook: e^(3x)", "Common mistakes that cost marks", "Exam-style growth question", "Summary"],
    covered=["Why the derivative of e^x is e^x: the gradient equals the height",
             "Differentiating e^(kx) and A e^(kx)",
             "Differentiating e^(f(x)): multiply by the derivative of the power",
             "Finding where the gradient of an exponential curve is zero",
             "Growth models P = P0 e^(kt): rate of growth at a time, dP/dt = kP, and when the rate reaches a value",
             "The power-rule and sign mistakes that lose marks"],
    assumes="the power rule, the number e and natural logarithms",
    problems=[(0, "Differentiate y = e^(3x)."),
              (3, "Differentiate y = 4e^(5x) − e^(−2x) and find the gradient at x = 0."),
              (4, "Differentiate y = e^(x² − 4x) and find where the gradient is zero."),
              (5, "P = 200e^(0.3t) bacteria, t in hours. How fast is the population growing after 5 hours?"),
              (8, "P = 1500e^(0.04t), t in years. Show dP/dt = 0.04P and find when the population is growing at 120 per year.")],
    tags=["differentiating exponentials", "derivative of e^x", "derivative of e^kx", "differentiate e^x", "exponential derivative",
          "derivative of e to the power of x", "exponential growth calculus", "dP/dt = kP", "rate of growth", "maths methods calculus"],
    hashtags=["maths", "calculus", "exponentials"],
)
THUMB = dict(title_a="DIFFERENTIATING", title_b="eˣ", pen="y = e³ˣ",
             head="NO <span class=\"strike\">POWER<b></b></span> <span class=\"hlwrap\">RULE<b></b></span>",
             stamp_big="3e³ˣ", stamp_small="dP/dt = kP")
SHORTS = [dict(title="Differentiate e^(3x): why the power rule fails", scenes=[0, 6],
               caption_hook="The power rule gives the wrong answer here.")]
