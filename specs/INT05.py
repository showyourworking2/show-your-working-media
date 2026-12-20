"""Area under a curve and signed area (INT05)."""
import math, re
from lib import graph, TICK, CROSS, hl, strike, frac, num

ID = "INT05"
TITLE = "Area under a curve and signed area"
FOOTER = "Integral calculus"

SCENES = []
SCENES.append(dict(padtop=150, beats=[
    "Quick one. Find the area between y equals x squared minus four and the x axis, from x equals nought to x equals three.",
    "Lots of students integrate and get negative three, then write that the area is three. It looks right. But the curve crosses the axis at x equals two. Part of it is below, and part is above, so they cancel.",
    "The fix is splitting at the intercept, and then we'll handle signed area and areas under the axis."],
  label="The hook", layout="center", els=[
  (0, "up",  '<div class="mono">Exam trap · crossing the axis</div>', None, ""),
  (0, "pen", '<div class="pen huge">y = x² − 4 on [0, 3]</div>', "y equals x squared minus four", ""),
  (1, "pen", '<div class="pen mr big2">' + strike('∫₀³ = −3, so area = 3') + '</div>', "negative three", ""),
  (1, "stamp", '<div class="tag">Parts cancel.</div>', "they cancel", ""),
  (2, "up",  '<div class="big gap">Split at the ' + hl('intercept') + '</div>', "The fix is splitting", ""),
  (2, "up",  '<div class="mono">signed area · split · absolute value</div>', "signed area", ""),]))

SCENES.append(dict(padtop=100, beats=[
    "A definite integral gives signed area.",
    "Where the curve is above the x axis, the integral is positive. Where it's below, the integral is negative.",
    "So if the curve crosses the axis, the positive and negative parts can cancel. That's why the integral and the area can be different numbers."],
  label="The idea", els=[
  (0, "up",  '<div class="mono">Integral = signed area</div>', None, ""),
  (1, "pen", '<div class="wl">' + num(1) + '<span class="pen">above the axis: ' + hl('positive') + '</span></div>', "above the x axis", ""),
  (1, "pen", '<div class="wl">' + num(2) + '<span class="pen">below the axis: negative</span></div>', "below, the integral is negative", ""),
  (2, "pen", '<div class="wl">' + num(3) + '<span class="pen">parts can cancel</span></div>', "can cancel", ""),]))

SCENES.append(dict(padtop=100, beats=[
    "Here is the method for the area between a curve and the x axis.",
    "Step one. Find where the curve crosses the axis, by solving y equals zero. Keep only the crossings inside your interval.",
    "Step two. Integrate on each piece separately.",
    "Step three. Take the absolute value of each piece, so every area is positive. Then add them."],
  label="The rules", layout="center", els=[
  (0, "up",  '<div class="mono">Area vs the x axis</div>', None, ""),
  (1, "pen", '<div class="wl">' + num(1) + '<span class="pen">solve y = 0 inside the interval</span></div>', "solving y equals zero", ""),
  (2, "pen", '<div class="wl">' + num(2) + '<span class="pen">integrate each piece</span></div>', "each piece separately", ""),
  (3, "pen", '<div class="wl">' + num(3) + '<span class="pen">' + hl('|piece| + |piece|') + '</span></div>', "absolute value of each piece", ""),]))

SCENES.append(dict(padtop=60, beats=[
    "Example one. Find the area between y equals x squared minus three x and the x axis.",
    "Solve y equals zero. x times x minus three equals zero. So x is nought or three. The curve sits between them.",
    "Integrate from nought to three. The antiderivative is x cubed over three, minus three x squared over two.",
    "At three, that's nine minus thirteen and a half, which is negative four and a half. At nought, it's zero.",
    "The curve is below the axis, so the integral is negative. The area is the absolute value. So the area is four and a half."],
  label="Example 1", els=[
  (0, "up",  '<div class="mono">Example 1 · entirely below the axis</div>', None, ""),
  (0, "pen", '<div class="pen huge">y = x² − 3x and the x axis</div>', "y equals x squared minus three x", ""),
  (1, "pen", '<div class="wl">' + num(1) + '<span class="pen">x(x − 3) = 0: x = 0, 3</span></div>', "x is nought or three", ""),
  (2, "pen", '<div class="wl">' + num(2) + '<span class="pen">F = x³/3 − 3x²/2</span></div>', "x cubed over three", ""),
  (3, "pen", '<div class="wl">' + num(3) + '<span class="pen">F(3) − F(0) = −4.5</span></div>', "negative four and a half", ""),
  (4, "up",  '<div class="res">' + TICK + '<span class="sm"><b>area = |−4.5| = 9/2</b></span></div>', "So the area is four and a half", ""),]))

SCENES.append(dict(padtop=60, beats=[
    "Example two. For y equals x cubed minus x, from x equals negative one to one, find the integral, and the area.",
    "Factorise. x times x minus one times x plus one. The crossings are negative one, nought and one.",
    "The antiderivative is x to the fourth over four, minus x squared over two.",
    "From negative one to nought, it's nought minus negative a quarter, which is a quarter. From nought to one, it's negative a quarter.",
    "The integral is a quarter plus negative a quarter, which is zero. But the area is a quarter plus a quarter, which is a half."],
  label="Example 2", els=[
  (0, "up",  '<div class="mono">Example 2 · the parts cancel</div>', None, ""),
  (0, "pen", '<div class="pen huge">y = x³ − x on [−1, 1]</div>', "y equals x cubed minus x", ""),
  (1, "pen", '<div class="wl">' + num(1) + '<span class="pen">x(x − 1)(x + 1): −1, 0, 1</span></div>', "The crossings are negative one", ""),
  (2, "pen", '<div class="wl">' + num(2) + '<span class="pen">F = x⁴/4 − x²/2</span></div>', "x to the fourth over four", ""),
  (3, "pen", '<div class="wl">' + num(3) + '<span class="pen">[−1, 0]: ¼   [0, 1]: −¼</span></div>', "which is a quarter", ""),
  (4, "up",  '<div class="res">' + TICK + '<span class="sm"><b>integral 0 · area ½</b></span></div>', "which is zero", ""),]))

SCENES.append(dict(padtop=60, beats=[
    "Example three. Find the area between y equals sine x and the x axis, from nought to two pi.",
    "The curve crosses the axis at pi. Above on the first part, below on the second.",
    "From nought to pi, the integral of sine x is two. From pi to two pi, it's negative two.",
    "The total integral is zero. But the area is two plus two, which is four."],
  label="Example 3", els=[
  (0, "up",  '<div class="mono">Example 3 · a trig curve</div>', None, ""),
  (0, "pen", '<div class="pen huge">y = sin x on [0, 2π]</div>', "y equals sine x", ""),
  (1, "pen", '<div class="wl">' + num(1) + '<span class="pen">crosses the axis at x = π</span></div>', "crosses the axis at pi", ""),
  (2, "pen", '<div class="wl">' + num(2) + '<span class="pen">[0, π]: 2   [π, 2π]: −2</span></div>', "the integral of sine x is two", ""),
  (3, "up",  '<div class="res">' + TICK + '<span class="sm"><b>integral 0 · area 4</b></span></div>', "the area is two plus two", ""),]))

SCENES.append(dict(padtop=100, padtop_v=0, beats=[
    "Now back to the opening question. Find the area between y equals x squared minus four and the x axis, from nought to three.",
    "Solve y equals zero. x is two or negative two. Only two is in the interval, so split at two.",
    "From nought to two, the antiderivative x cubed over three minus four x gives negative sixteen thirds. That's below the axis, so the area is sixteen thirds.",
    "From two to three, it gives seven thirds, above the axis.",
    "Add the areas. Sixteen thirds plus seven thirds is twenty three thirds. The area isn't three. It's twenty three thirds."],
  label="Back to the hook", layout="center", els=[
  (0, "pen", '<div class="pen huge">y = x² − 4 on [0, 3]</div>', "x squared minus four", ""),
  (1, "pen", '<div class="wl">' + num(1) + '<span class="pen">x = 2 only: split at 2</span></div>', "split at two", ""),
  (2, "pen", '<div class="wl">' + num(2) + '<span class="pen">[0, 2]: −16/3 → area 16/3</span></div>', "negative sixteen thirds", ""),
  (3, "pen", '<div class="wl">' + num(3) + '<span class="pen">[2, 3]: 7/3</span></div>', "seven thirds", ""),
  (4, "up",  '<div class="res">' + TICK + '<span class="sm"><b>area = 23/3</b></span></div>', "twenty three thirds", ""),]))

SCENES.append(dict(padtop=120, beats=[
    "Now, the mistakes that cost marks.",
    "Mistake one. Writing a negative area. An area can never be negative. If you get a negative, take the absolute value.",
    "Mistake two. Splitting at an intercept outside the interval. For x squared minus four on nought to three, x equals negative two isn't in the interval.",
    "Only split where the curve crosses inside your limits."],
  label="Mistakes that cost marks", layout="mistakes", els=[
  (0, "up",  '<div class="mid mr">Mistakes that cost marks</div>', None, ""),
  (1, "up",  '<div class="mono gap">Mistake 1 · a negative area</div>', None, ""),
  (1, "pen", '<div class="mrow"><div class="wrong">' + CROSS + '<span class="pen">' + strike('area = −4.5') + '</span></div></div>', "Writing a negative area", ""),
  (1, "pen", '<div class="mrow"><div class="right">' + TICK + '<span class="pen">area = |−4.5| = 4.5</span></div></div>', "take the absolute value", ""),
  (2, "up",  '<div class="mono gap">Mistake 2 · intercept outside</div>', None, ""),
  (2, "pen", '<div class="mrow"><div class="wrong">' + CROSS + '<span class="pen">' + strike('split at −2 and 2') + '</span></div></div>', "outside the interval", ""),
  (3, "pen", '<div class="mrow"><div class="right">' + TICK + '<span class="pen">only x = 2 is inside [0, 3]</span></div></div>', "Only split where", ""),]))

SCENES.append(dict(padtop=0, beats=[
    "To finish, an exam style question. For y equals x cubed minus four x, from nought to three, find the value of the integral, and the total area between the curve and the x axis.",
    "Pause the video and have a go first.",
    "Welcome back. Factorise. x times x minus two times x plus two. In the interval, the crossings are nought and two.",
    "The antiderivative is x to the fourth over four, minus two x squared.",
    "From nought to two, it's four minus eight, which is negative four. From two to three, it's twenty point two five minus eighteen, minus negative four, which is six and a quarter.",
    "The integral is negative four plus six and a quarter, which is two and a quarter. The area is four plus six and a quarter, which is ten and a quarter.",
    "So the integral is nine over four, and the area is forty one over four."],
  label="Exam-style question", pause=1, els=[
  (0, "up",  '<div class="qbox"><span class="tag small">Exam-style</span><span class="qtext">y = x³ − 4x on [0, 3]. Find ∫ and the total area.</span></div>', None, ""),
  (2, "pen", '<div class="wl s">' + num(1) + '<span class="pen">x(x−2)(x+2): crossing at x = 2</span></div>', "In the interval", ""),
  (3, "pen", '<div class="wl s">' + num(2) + '<span class="pen">F = x⁴/4 − 2x²</span></div>', "x to the fourth over four", ""),
  (4, "pen", '<div class="wl s">' + num(3) + '<span class="pen">[0, 2]: −4   [2, 3]: 25/4</span></div>', "which is negative four", ""),
  (5, "pen", '<div class="wl s">' + num(4) + '<span class="pen">∫ = 9/4   area = 4 + 25/4</span></div>', "two and a quarter", ""),
  (6, "pen", '<div class="wl s">' + num(5) + '<span class="pen ans">' + hl('∫ = 9/4 · area = 41/4') + '</span></div>', "So the integral is nine over four", ""),]))

SCENES.append(dict(padtop=150, beats=[
    "So, area under a curve. A definite integral gives signed area.",
    "To find the area, solve y equals zero inside the interval, integrate each piece, take absolute values, and add.",
    "Never write a negative area, and only split at crossings inside your limits.",
    "Next in the playlist is the area between two curves.",
    "And if you want more practice questions like these, the Show Your Working study guide for your course is linked below. See you in the next one."],
  label="Summary", layout="center", els=[
  (0, "up",  '<div class="big">' + hl('split, then absolute value') + '</div>', None, ""),
  (0, "up",  '<div class="srow"><span class="eq">∫</span><span class="sm">signed area</span></div>', "signed area", ""),
  (1, "up",  '<div class="srow"><span class="eq pn">area</span><span class="sm">sum of |pieces|</span></div>', "take absolute values", ""),
  (2, "up",  '<div class="srow"><span class="eq mr">never</span><span class="sm">a negative area</span></div>', "Never write a negative area", ""),
  (3, "stamp", '<div class="tag gap">Next up: Area between two curves →</div>', None, ""),]))

# --- packaging -------------------------------------------------------------
YT = dict(
    title="Area Under a Curve: Signed Area and the x-Axis",
    hook="How to find the area between a curve and the x-axis, including curves that cross the axis. Signed area, splitting at the x-intercepts, absolute values, and why the integral and the area can differ. Worked examples with x^2 - 3x, x^3 - x and sin x, an exam-style x^3 - 4x question, plus the exam trap with y = x^2 - 4 from 0 to 3.",
    chapters=["The curve that crosses the axis", "Integral equals signed area", "The three step method",
              "Example 1: entirely below the axis", "Example 2: the parts cancel", "Example 3: sin x",
              "Back to the hook: x^2 - 4", "Common mistakes that cost marks", "Exam-style integral and area", "Summary"],
    covered=["Signed area and the definite integral",
             "Finding where a curve crosses the x-axis",
             "Splitting the interval at intercepts",
             "Using absolute values for area",
             "Integral versus area",
             "Intercepts outside the interval"],
    assumes="definite integrals and factorising",
    problems=[(0, "Find the area between y = x^2 - 4 and the x-axis from x = 0 to x = 3."),
              (3, "Find the area between y = x^2 - 3x and the x-axis."),
              (4, "For y = x^3 - x on [-1, 1], find the integral and the area."),
              (5, "Find the area between y = sin x and the x-axis from 0 to 2 pi."),
              (8, "For y = x^3 - 4x on [0, 3], find the value of the integral and the total area.")],
    tags=["area under a curve", "signed area", "area between curve and x axis", "integral vs area", "area below the x axis",
          "split at intercepts", "integration maths methods", "definite integral area", "maths methods calculus"],
    hashtags=["maths", "calculus", "integration"],
)
THUMB = dict(title_a="AREA UNDER", title_b="A CURVE", pen="y = x² − 4 on [0, 3]",
             head="<span class=\"hlwrap\">SPLIT<b></b></span> AT THE AXIS",
             stamp_big="23/3", stamp_small="not 3")
SHORTS = [dict(title="Area of y = x² − 4 on [0,3]: it isn't 3", scenes=[0, 6],
               caption_hook="Integrate and you get negative three. The parts cancel.")]
