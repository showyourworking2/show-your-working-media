"""The trapezium (trapezoidal) rule (INT07)."""
import math, re
from lib import graph, TICK, CROSS, hl, strike, frac, num

ID = "INT07"
TITLE = "The trapezium rule"
FOOTER = "Integral calculus"

SCENES = []
SCENES.append(dict(padtop=150, beats=[
    "Quick one. Use the trapezium rule with four strips to estimate the integral of x squared from nought to two.",
    "Lots of students write the heights down, add them up, and multiply by a half. They get one point eight seven five. It looks right. But the middle heights never got doubled.",
    "The fix is the pattern first plus last, plus twice the middle, and then we'll handle strip width and over and underestimates."],
  label="The hook", layout="center", els=[
  (0, "up",  '<div class="mono">Exam trap · the middle values</div>', None, ""),
  (0, "pen", '<div class="pen huge">∫₀² x² dx with 4 strips</div>', "integral of x squared", ""),
  (1, "pen", '<div class="pen mr big2">' + strike('¼(0 + ¼ + 1 + 9/4 + 4) = 1.875') + '</div>', "one point eight seven five", ""),
  (1, "stamp", '<div class="tag">Not doubled.</div>', "never got doubled", ""),
  (2, "up",  '<div class="big gap">Double the ' + hl('middle') + '</div>', "The fix is the pattern", ""),
  (2, "up",  '<div class="mono">first + last + 2 × middle</div>', "twice the middle", ""),]))

SCENES.append(dict(padtop=100, beats=[
    "The trapezium rule replaces the curve with straight lines.",
    "Each strip becomes a trapezium. Its area is half the strip width, times the two parallel heights added together.",
    "Add the trapeziums up. Every middle height is used by two neighbours, so each middle height counts twice."],
  label="The idea", els=[
  (0, "up",  '<div class="mono">Trapezium rule</div>', None, ""),
  (0, "pen", '<div class="wl">' + num(1) + '<span class="pen">curve → straight lines</span></div>', "straight lines", ""),
  (1, "pen", '<div class="wl">' + num(2) + '<span class="pen">strip = ½h (y₁ + y₂)</span></div>', "half the strip width", ""),
  (2, "pen", '<div class="wl">' + num(3) + '<span class="pen">' + hl('middle heights count twice') + '</span></div>', "counts twice", ""),]))

SCENES.append(dict(padtop=100, beats=[
    "Here is the method for the trapezium rule.",
    "Step one. Find the strip width. It's b minus a, divided by n, where n is the number of strips.",
    "Step two. List the heights at each x value. Four strips means five heights.",
    "Step three. The area is h over two, times first plus last, plus twice the sum of the middle heights."],
  label="The rules", layout="center", els=[
  (0, "up",  '<div class="mono">Trapezium rule</div>', None, ""),
  (1, "pen", '<div class="wl">' + num(1) + '<span class="pen">h = (b − a) / n</span></div>', "b minus a, divided by n", ""),
  (2, "pen", '<div class="wl">' + num(2) + '<span class="pen">n strips → n + 1 heights</span></div>', "five heights", ""),
  (3, "pen", '<div class="wl">' + num(3) + '<span class="pen">' + hl('h/2 [first + last + 2·middle]') + '</span></div>', "h over two", ""),]))

SCENES.append(dict(padtop=60, beats=[
    "Example one. Use the trapezium rule with four strips to estimate the integral of one over x, from one to three.",
    "The width is two over four, which is a half. The x values are one, one and a half, two, two and a half, and three.",
    "The heights are one, two thirds, a half, two fifths and a third.",
    "First plus last is four thirds. The middle three add to forty seven thirtieths, and doubling gives forty seven fifteenths.",
    "Add them to get sixty seven fifteenths. Times a quarter, the estimate is sixty seven sixtieths, about one point one one seven. The true value is the natural log of three, about one point zero nine nine."],
  label="Example 1", els=[
  (0, "up",  '<div class="mono">Example 1 · 1/x with 4 strips</div>', None, ""),
  (0, "pen", '<div class="pen huge">∫₁³ 1/x dx, n = 4</div>', "one over x, from one to three", ""),
  (1, "pen", '<div class="wl">' + num(1) + '<span class="pen">h = 2/4 = ½</span></div>', "a half", ""),
  (2, "pen", '<div class="wl">' + num(2) + '<span class="pen">1, 2/3, ½, 2/5, ⅓</span></div>', "two thirds", ""),
  (3, "pen", '<div class="wl">' + num(3) + '<span class="pen">4/3 + 2(47/30)</span></div>', "forty seven thirtieths", ""),
  (4, "up",  '<div class="res">' + TICK + '<span class="sm"><b>≈ 67/60 ≈ 1.117</b></span></div>', "the estimate is sixty seven sixtieths", ""),]))

SCENES.append(dict(padtop=60, beats=[
    "Example two. Use the trapezium rule with two strips to estimate the integral of sine x, from nought to pi.",
    "The width is pi over two. The x values are nought, pi over two, and pi.",
    "The heights are nought, one and nought.",
    "First plus last is zero. Twice the middle is two. The estimate is pi over four, times two, which is pi over two.",
    "That's about one point five seven, and the exact answer is two. The rule underestimates here, because the curve bends downward."],
  label="Example 2", els=[
  (0, "up",  '<div class="mono">Example 2 · sin x with 2 strips</div>', None, ""),
  (0, "pen", '<div class="pen huge">∫₀^π sin x dx, n = 2</div>', "integral of sine x", ""),
  (1, "pen", '<div class="wl">' + num(1) + '<span class="pen">h = π/2: x = 0, π/2, π</span></div>', "pi over two", ""),
  (2, "pen", '<div class="wl">' + num(2) + '<span class="pen">heights: 0, 1, 0</span></div>', "nought, one and nought", ""),
  (3, "pen", '<div class="wl">' + num(3) + '<span class="pen">π/4 [0 + 2(1) + 0] = π/2</span></div>', "pi over four", ""),
  (4, "up",  '<div class="res">' + TICK + '<span class="sm"><b>π/2 ≈ 1.57 < 2: under</b></span></div>', "underestimates", ""),]))

SCENES.append(dict(padtop=60, beats=[
    "Example three. A table gives y at x equals nought, one, two, three and four. The values are two, three, five, four and one. Estimate the area under the graph.",
    "The strips are one wide, so h is one. There are four strips and five heights.",
    "First plus last is two plus one, which is three.",
    "The middle heights are three, five and four. They add to twelve, and doubling gives twenty four.",
    "Add three and twenty four to get twenty seven. Times a half, the area is thirteen and a half."],
  label="Example 3", els=[
  (0, "up",  '<div class="mono">Example 3 · values from a table</div>', None, ""),
  (0, "pen", '<div class="pen huge">y = 2, 3, 5, 4, 1</div>', "two, three, five, four and one", ""),
  (1, "pen", '<div class="wl">' + num(1) + '<span class="pen">h = 1: four strips</span></div>', "h is one", ""),
  (2, "pen", '<div class="wl">' + num(2) + '<span class="pen">first + last = 2 + 1 = 3</span></div>', "which is three", ""),
  (3, "pen", '<div class="wl">' + num(3) + '<span class="pen">2(3 + 5 + 4) = 24</span></div>', "doubling gives twenty four", ""),
  (4, "up",  '<div class="res">' + TICK + '<span class="sm"><b>½ × 27 = 13.5</b></span></div>', "thirteen and a half", ""),]))

SCENES.append(dict(padtop=100, padtop_v=0, beats=[
    "Now back to the opening question. Use the trapezium rule with four strips to estimate the integral of x squared from nought to two.",
    "The width is two over four, which is a half. The heights at nought, a half, one, one and a half, and two are nought, a quarter, one, nine over four, and four.",
    "First plus last is four. The middle three add to three and a half, and doubling gives seven.",
    "Add four and seven to get eleven. Times a quarter, the estimate is two point seven five. It isn't one point eight seven five."],
  label="Back to the hook", layout="center", els=[
  (0, "pen", '<div class="pen huge">∫₀² x² dx, n = 4</div>', "integral of x squared", ""),
  (1, "pen", '<div class="wl">' + num(1) + '<span class="pen">h = ½: 0, ¼, 1, 9/4, 4</span></div>', "The width is two over four", ""),
  (2, "pen", '<div class="wl">' + num(2) + '<span class="pen">4 + 2(3.5) = 11</span></div>', "doubling gives seven", ""),
  (3, "up",  '<div class="res">' + TICK + '<span class="sm"><b>¼ × 11 = 2.75</b></span></div>', "two point seven five", ""),]))

SCENES.append(dict(padtop=120, beats=[
    "Now, the mistakes that cost marks.",
    "Mistake one. Not doubling the middle heights. Only the first and last are used once.",
    "Mistake two. Counting strips and heights the wrong way. Four strips means five heights, so there are three middle ones.",
    "Write out the x values before you start."],
  label="Mistakes that cost marks", layout="mistakes", els=[
  (0, "up",  '<div class="mid mr">Mistakes that cost marks</div>', None, ""),
  (1, "up",  '<div class="mono gap">Mistake 1 · no doubling</div>', None, ""),
  (1, "pen", '<div class="mrow"><div class="wrong">' + CROSS + '<span class="pen">' + strike('first + last + middle') + '</span></div></div>', "Not doubling", ""),
  (1, "pen", '<div class="mrow"><div class="right">' + TICK + '<span class="pen">first + last + 2 × middle</span></div></div>', "used once", ""),
  (2, "up",  '<div class="mono gap">Mistake 2 · strips vs heights</div>', None, ""),
  (2, "pen", '<div class="mrow"><div class="wrong">' + CROSS + '<span class="pen">' + strike('4 strips: 4 heights') + '</span></div></div>', "the wrong way", ""),
  (2, "pen", '<div class="mrow"><div class="right">' + TICK + '<span class="pen">4 strips: 5 heights</span></div></div>', "five heights", ""),]))

SCENES.append(dict(padtop=0, beats=[
    "To finish, an exam style question. Use the trapezium rule with four strips to estimate the integral of x cubed from nought to two. Then say whether it's an over or an underestimate.",
    "Pause the video and have a go first.",
    "Welcome back. The width is a half. The x values are nought, a half, one, one and a half, and two.",
    "The heights are nought, one eighth, one, twenty seven eighths, and eight.",
    "First plus last is eight. The middle three add to four and a half, and doubling gives nine.",
    "Add eight and nine to get seventeen. Times a quarter, the estimate is four and a quarter.",
    "The exact value is four. The curve bends upward, so the straight lines sit above it. It's an overestimate."],
  label="Exam-style question", pause=1, els=[
  (0, "up",  '<div class="qbox"><span class="tag small">Exam-style</span><span class="qtext">∫₀² x³ dx, n = 4. Over or under?</span></div>', None, ""),
  (2, "pen", '<div class="wl s">' + num(1) + '<span class="pen">h = ½: x = 0, ½, 1, 3/2, 2</span></div>', "The width is a half", ""),
  (3, "pen", '<div class="wl s">' + num(2) + '<span class="pen">y = 0, ⅛, 1, 27/8, 8</span></div>', "one eighth", ""),
  (4, "pen", '<div class="wl s">' + num(3) + '<span class="pen">8 + 2(4.5) = 17</span></div>', "doubling gives nine", ""),
  (5, "pen", '<div class="wl s">' + num(4) + '<span class="pen">¼ × 17 = 4.25</span></div>', "four and a quarter", ""),
  (6, "pen", '<div class="wl s">' + num(5) + '<span class="pen ans">' + hl('4.25 > 4: over') + '</span></div>', "an overestimate", ""),]))

SCENES.append(dict(padtop=150, beats=[
    "So, the trapezium rule. Find the strip width, list the heights, then half the width times first plus last plus twice the middle.",
    "Four strips means five heights. Only the first and last are used once.",
    "If the curve bends upward, the rule overestimates. If it bends downward, it underestimates.",
    "And if you want more practice questions like these, the Show Your Working study guide for your course is linked below. See you in the next one."],
  label="Summary", layout="center", els=[
  (0, "up",  '<div class="big">' + hl('first + last + 2 × middle') + '</div>', None, ""),
  (0, "up",  '<div class="srow"><span class="eq">h/2</span><span class="sm">times the bracket</span></div>', "half the width times", ""),
  (1, "up",  '<div class="srow"><span class="eq pn">n + 1</span><span class="sm">heights for n strips</span></div>', "five heights", ""),
  (2, "up",  '<div class="srow"><span class="eq mr">bends up</span><span class="sm">overestimate</span></div>', "overestimates", ""),]))

# --- packaging -------------------------------------------------------------
YT = dict(
    title="The Trapezium Rule: Estimating Integrals Step by Step",
    hook="How to use the trapezium rule to estimate a definite integral: the strip width, the first plus last plus twice the middle pattern, strips versus heights, and whether the answer is an over or underestimate. Worked examples with 1/x, sin x and a table of values, an exam-style x^3 question, plus the exam trap with x^2 from 0 to 2.",
    chapters=["The trapezium rule trap", "Straight lines instead of a curve", "The three step method",
              "Example 1: 1/x", "Example 2: sin x", "Example 3: a table of values",
              "Back to the hook: x^2", "Common mistakes that cost marks", "Exam-style over or under", "Summary"],
    covered=["The trapezium rule formula",
             "Strip width h = (b - a)/n",
             "Doubling the middle heights",
             "Strips versus number of heights",
             "Estimating from a table of values",
             "Over and underestimates from the shape of the curve"],
    assumes="definite integrals and function notation",
    problems=[(0, "Use the trapezium rule with four strips to estimate the integral of x^2 from 0 to 2."),
              (3, "Use the trapezium rule with four strips to estimate the integral of 1/x from 1 to 3."),
              (4, "Use the trapezium rule with two strips to estimate the integral of sin x from 0 to pi."),
              (5, "Use a table of values y = 2, 3, 5, 4, 1 at x = 0 to 4 to estimate the area."),
              (8, "Use the trapezium rule with four strips to estimate the integral of x^3 from 0 to 2. Over or under?")],
    tags=["trapezium rule", "trapezoidal rule", "estimate integral", "numerical integration", "overestimate underestimate trapezium",
          "trapezium rule table of values", "integration maths methods", "approximating definite integrals", "maths methods calculus"],
    hashtags=["maths", "calculus", "integration"],
)
THUMB = dict(title_a="THE TRAPEZIUM", title_b="RULE", pen="∫₀² x² dx with 4 strips",
             head="<span class=\"hlwrap\">DOUBLE<b></b></span> THE MIDDLE",
             stamp_big="2.75", stamp_small="not 1.875")
SHORTS = [dict(title="Trapezium rule on x² from 0 to 2: it isn't 1.875", scenes=[0, 6],
               caption_hook="One point eight seven five. The middle heights were never doubled.")]
