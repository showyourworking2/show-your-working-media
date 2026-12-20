"""Average value and integration by recognition (INT09)."""
import math, re
from lib import graph, TICK, CROSS, hl, strike, frac, num

ID = "INT09"
TITLE = "Average value and integration by recognition"
FOOTER = "Integral calculus"

SCENES = []
SCENES.append(dict(padtop=150, beats=[
    "Quick one. Find the average value of y equals x squared, from x equals nought to x equals three.",
    "Lots of students integrate x squared from nought to three and write nine. It looks right. But that's the area under the curve, not the average height.",
    "The fix is dividing by the width of the interval, and then we'll use recognition for harder integrals."],
  label="The hook", layout="center", els=[
  (0, "up",  '<div class="mono">Exam trap · area is not average</div>', None, ""),
  (0, "pen", '<div class="pen huge">avg of x² on [0, 3] = ?</div>', "average value of y equals x squared", ""),
  (1, "pen", '<div class="pen mr big2">' + strike('∫₀³ x² dx = 9') + '</div>', "write nine", ""),
  (1, "stamp", '<div class="tag">That is the area.</div>', "that's the area under the curve", ""),
  (2, "up",  '<div class="big gap">Divide by the ' + hl('width') + '</div>', "The fix is dividing", ""),
  (2, "up",  '<div class="mono">average value · recognition · hence</div>', "recognition", ""),]))

SCENES.append(dict(padtop=100, beats=[
    "The average value of a function on an interval from a to b is one over b minus a, times the integral from a to b of f.",
    "Think of it as the height of a rectangle that has the same area as the curve, on the same width.",
    "So the area equals the average value, times the width."],
  label="The idea", els=[
  (0, "up",  '<div class="mono">Average value of f on [a, b]</div>', None, ""),
  (0, "pen", '<div class="wl">' + num(1) + '<span class="pen">f_avg = ' + hl('1/(b − a)') + ' ∫ₐᵇ f dx</span></div>', "one over b minus a", ""),
  (1, "pen", '<div class="wl">' + num(2) + '<span class="pen">same-area rectangle height</span></div>', "same area as the curve", ""),
  (2, "pen", '<div class="wl">' + num(3) + '<span class="pen">area = average × width</span></div>', "the average value, times the width", ""),]))

SCENES.append(dict(padtop=100, beats=[
    "Now, integration by recognition.",
    "Some integrals look hard, but they are a derivative you can spot. The method has three steps.",
    "Step one. Guess an antiderivative that looks like the integrand. Step two. Differentiate your guess with the chain rule.",
    "Step three. Compare it to the original. Then fix the constant by multiplying or dividing. And check by differentiating."],
  label="The rules", layout="center", els=[
  (0, "up",  '<div class="mono">Integration by recognition</div>', None, ""),
  (2, "pen", '<div class="wl">' + num(1) + '<span class="pen">guess a similar function</span></div>', "Guess an antiderivative", ""),
  (2, "pen", '<div class="wl">' + num(2) + '<span class="pen">differentiate it</span></div>', "Differentiate your guess", ""),
  (3, "pen", '<div class="wl">' + num(3) + '<span class="pen">' + hl('compare, then adjust the constant') + '</span></div>', "Compare it to the original", ""),]))

SCENES.append(dict(padtop=60, beats=[
    "Example one. Find the average value of f of x equals three x squared plus two, from one to three.",
    "The width is two. The antiderivative is x cubed plus two x.",
    "At three, that's twenty seven plus six, which is thirty three. At one, that's one plus two, which is three. The integral is thirty.",
    "Now divide by the width. Thirty over two is fifteen. The average value is fifteen."],
  label="Example 1", els=[
  (0, "up",  '<div class="mono">Example 1 · average value</div>', None, ""),
  (0, "pen", '<div class="pen huge">f = 3x² + 2 on [1, 3]</div>', "f of x equals three x squared plus two", ""),
  (1, "pen", '<div class="wl">' + num(1) + '<span class="pen">width 2, F = x³ + 2x</span></div>', "The width is two", ""),
  (2, "pen", '<div class="wl">' + num(2) + '<span class="pen">F(3) − F(1) = 33 − 3 = 30</span></div>', "thirty three", ""),
  (3, "up",  '<div class="res">' + TICK + '<span class="sm"><b>average = 30/2 = 15</b></span></div>', "Thirty over two is fifteen", ""),]))

SCENES.append(dict(padtop=60, beats=[
    "Example two. Find the integral of x times x squared plus one, all to the power four.",
    "Guess x squared plus one, to the power five.",
    "Differentiate it. By the chain rule, that's five times x squared plus one to the four, times two x. That's ten x times x squared plus one to the four.",
    "That's ten times too big. So divide by ten.",
    "The answer is x squared plus one, to the five, over ten, plus c."],
  label="Example 2", els=[
  (0, "up",  '<div class="mono">Example 2 · recognise the chain rule</div>', None, ""),
  (0, "pen", '<div class="pen huge">∫ x(x² + 1)⁴ dx</div>', "x times x squared plus one", ""),
  (1, "pen", '<div class="wl">' + num(1) + '<span class="pen">guess (x² + 1)⁵</span></div>', "Guess x squared plus one", ""),
  (2, "pen", '<div class="wl">' + num(2) + '<span class="pen">d/dx = 10x(x² + 1)⁴</span></div>', "That's ten x times", ""),
  (3, "pen", '<div class="wl">' + num(3) + '<span class="pen">ten times too big: ÷ 10</span></div>', "divide by ten", ""),
  (4, "up",  '<div class="res">' + TICK + '<span class="sm"><b>(x²+1)⁵/10 + c</b></span></div>', "plus c", ""),]))

SCENES.append(dict(padtop=60, beats=[
    "Example three. Evaluate the integral from nought to one of x e to the x squared.",
    "Guess e to the x squared. Differentiate it. That's two x, times e to the x squared. That's twice the integrand.",
    "So the antiderivative is a half, e to the x squared.",
    "At one, that's a half e. At nought, that's a half. The answer is a half, times e minus one."],
  label="Example 3", els=[
  (0, "up",  '<div class="mono">Example 3 · definite, with e</div>', None, ""),
  (0, "pen", '<div class="pen huge">∫₀¹ x e^(x²) dx</div>', "x e to the x squared", ""),
  (1, "pen", '<div class="wl">' + num(1) + '<span class="pen">d/dx e^(x²) = 2x e^(x²)</span></div>', "That's two x", ""),
  (2, "pen", '<div class="wl">' + num(2) + '<span class="pen">F = ½ e^(x²)</span></div>', "a half, e to the x squared", ""),
  (3, "up",  '<div class="res">' + TICK + '<span class="sm"><b>½(e − 1)</b></span></div>', "a half, times e minus one", ""),]))

SCENES.append(dict(padtop=100, padtop_v=0, beats=[
    "Now back to the opening question. The average value of x squared, from nought to three.",
    "First the integral. The antiderivative is x cubed over three. At three, that's nine. At nought, that's zero. So the integral is nine.",
    "Now divide by the width, which is three. Nine over three is three.",
    "So the average value is three, not nine. Nine was the area."],
  label="Back to the hook", layout="center", els=[
  (0, "pen", '<div class="pen huge">avg of x² on [0, 3]</div>', "average value of x squared", ""),
  (1, "pen", '<div class="wl">' + num(1) + '<span class="pen">∫₀³ x² dx = 9</span></div>', "the integral is nine", ""),
  (2, "pen", '<div class="wl">' + num(2) + '<span class="pen">÷ width 3</span></div>', "divide by the width", ""),
  (3, "up",  '<div class="res">' + TICK + '<span class="sm"><b>average = 3</b></span></div>', "the average value is three", ""),]))

SCENES.append(dict(padtop=120, beats=[
    "Now, the mistakes that cost marks.",
    "Mistake one. Forgetting to divide by b minus a. Students leave the answer as the integral, which is the area.",
    "The average value is the integral divided by the width.",
    "Mistake two. Forgetting to adjust the constant in recognition. Students differentiate their guess and stop, even when it's ten times the integrand.",
    "Always compare, and then divide or multiply by the factor, and check by differentiating."],
  label="Mistakes that cost marks", layout="mistakes", els=[
  (0, "up",  '<div class="mid mr">Mistakes that cost marks</div>', None, ""),
  (1, "up",  '<div class="mono gap">Mistake 1 · no dividing by width</div>', None, ""),
  (1, "pen", '<div class="mrow"><div class="wrong">' + CROSS + '<span class="pen">' + strike('average = ∫₀³ x² dx = 9') + '</span></div></div>', "Forgetting to divide", ""),
  (2, "pen", '<div class="mrow"><div class="right">' + TICK + '<span class="pen">average = 9 ÷ 3 = 3</span></div></div>', "divided by the width", ""),
  (3, "up",  '<div class="mono gap">Mistake 2 · not adjusting</div>', None, ""),
  (3, "pen", '<div class="mrow"><div class="wrong">' + CROSS + '<span class="pen">' + strike('∫ x(x²+1)⁴ = (x²+1)⁵') + '</span></div></div>', "Students differentiate their guess", ""),
  (4, "pen", '<div class="mrow"><div class="right">' + TICK + '<span class="pen">= (x²+1)⁵ / 10 + c</span></div></div>', "divide or multiply by the factor", ""),]))

SCENES.append(dict(padtop=0, beats=[
    "To finish, an exam style question. Differentiate x e to the two x. Hence find the integral from nought to one of x e to the two x.",
    "Pause the video and have a go first.",
    "Welcome back. Using the product rule, the derivative of x e to the two x is e to the two x, plus two x e to the two x.",
    "So the integral of e to the two x plus two x e to the two x is x e to the two x. Split it. The integral of two x e to the two x is x e to the two x, minus a half e to the two x.",
    "Divide by two. The integral of x e to the two x is a half x e to the two x, minus a quarter e to the two x.",
    "At one, that's a half e squared minus a quarter e squared, which is a quarter e squared. At nought, it's negative a quarter.",
    "So the answer is a quarter e squared, plus a quarter. That's e squared plus one, over four."],
  label="Exam-style question", pause=1, els=[
  (0, "up",  '<div class="qbox"><span class="tag small">Exam-style</span><span class="qtext">Differentiate x e^(2x). Hence find ∫₀¹ x e^(2x) dx.</span></div>', None, ""),
  (2, "pen", '<div class="wl s">' + num(1) + '<span class="pen">d/dx = e^(2x) + 2x e^(2x)</span></div>', "Using the product rule", ""),
  (3, "pen", '<div class="wl s">' + num(2) + '<span class="pen">∫ 2x e^(2x) = x e^(2x) − ½ e^(2x)</span></div>', "Split it", ""),
  (4, "pen", '<div class="wl s">' + num(3) + '<span class="pen">F = ½x e^(2x) − ¼ e^(2x)</span></div>', "Divide by two", ""),
  (5, "pen", '<div class="wl s">' + num(4) + '<span class="pen">F(1) − F(0) = ¼e² + ¼</span></div>', "a quarter e squared", ""),
  (6, "pen", '<div class="wl s">' + num(5) + '<span class="pen ans">' + hl('(e² + 1)/4') + '</span></div>', "So the answer is", ""),]))

SCENES.append(dict(padtop=150, beats=[
    "So, average value and recognition. The average value is one over b minus a, times the integral.",
    "For recognition, guess, differentiate, compare, and adjust the constant.",
    "The word hence means use the earlier part.",
    "Next in the playlist is the trapezium rule.",
    "And if you want more practice questions like these, the Show Your Working study guide for your course is linked below. See you in the next one."],
  label="Summary", layout="center", els=[
  (0, "up",  '<div class="big">' + hl('guess, differentiate, adjust') + '</div>', None, ""),
  (0, "up",  '<div class="srow"><span class="eq">avg</span><span class="sm">1/(b−a) ∫ f</span></div>', "The average value", ""),
  (1, "up",  '<div class="srow"><span class="eq pn">guess</span><span class="sm">differentiate, compare</span></div>', "guess, differentiate, compare", ""),
  (2, "up",  '<div class="srow"><span class="eq mr">hence</span><span class="sm">use the earlier part</span></div>', "The word hence", ""),
  (3, "stamp", '<div class="tag gap">Next up: The trapezium rule →</div>', None, ""),]))

# --- packaging -------------------------------------------------------------
YT = dict(
    title="Average Value of a Function and Integration by Recognition",
    hook="How to find the average value of a function on an interval, and how to integrate by recognition (guess, differentiate, compare, adjust the constant). Worked examples with 3x^2 + 2, x(x^2 + 1)^4 and x e^(x^2), plus an exam-style 'differentiate, hence integrate' question with x e^(2x) and the exam trap with the average value of x^2.",
    chapters=["Area is not average", "Average value of a function", "Integration by recognition",
              "Example 1: average value", "Example 2: recognise the chain rule", "Example 3: a definite integral with e",
              "Back to the hook: average of x^2", "Common mistakes that cost marks", "Exam-style differentiate, hence integrate", "Summary"],
    covered=["The average value formula",
             "Area equals average value times width",
             "Integration by recognition",
             "Reverse chain rule with powers and e^x",
             "Differentiate, hence integrate questions",
             "Adjusting constants and checking by differentiating"],
    assumes="definite integrals and the chain and product rules",
    problems=[(0, "Find the average value of y = x^2 from x = 0 to x = 3."),
              (3, "Find the average value of f(x) = 3x^2 + 2 on [1, 3]."),
              (4, "Find the integral of x(x^2 + 1)^4."),
              (5, "Evaluate the integral from 0 to 1 of x e^(x^2)."),
              (8, "Differentiate x e^(2x). Hence find the integral from 0 to 1 of x e^(2x).")],
    tags=["average value of a function", "integration by recognition", "reverse chain rule", "differentiate hence integrate", "mean value of a function",
          "integral of x e^(x^2)", "integration maths methods", "hence question calculus", "maths methods calculus"],
    hashtags=["maths", "calculus", "integration"],
)
THUMB = dict(title_a="AVERAGE", title_b="VALUE", pen="avg of x² on [0, 3]",
             head="DIVIDE BY THE <span class=\"hlwrap\">WIDTH<b></b></span>",
             stamp_big="= 3", stamp_small="not 9")
SHORTS = [dict(title="Average value of x² on [0,3]: not 9", scenes=[0, 6],
               caption_hook="That nine is the area. Divide by the width.")]
