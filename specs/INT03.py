"""Estimating area with rectangles (INT03)."""
import math, re
from lib import graph, TICK, CROSS, hl, strike, frac, num

ID = "INT03"
TITLE = "Estimating area with rectangles"
FOOTER = "Integral calculus"

SCENES = []
SCENES.append(dict(padtop=150, beats=[
    "Quick one. Use four rectangles and right endpoints to estimate the area under y equals x squared, from zero to two.",
    "Lots of students write a half, times zero plus a quarter plus one plus two and a quarter. That gives one point seven five. It looks right. But look at the heights. Those start at zero. That's the left endpoint sum, not the right.",
    "The fix is knowing exactly which heights to use, and then we'll check over and under estimates."],
  label="The hook", layout="center", els=[
  (0, "up",  '<div class="mono">Exam trap · left or right?</div>', None, ""),
  (0, "pen", '<div class="pen huge">y = x² on [0, 2], n = 4</div>', "y equals x squared", ""),
  (1, "pen", '<div class="pen mr big2">' + strike('½(0 + ¼ + 1 + 9/4) = 1.75') + '</div>', "one point seven five", ""),
  (1, "stamp", '<div class="tag">That is the left sum.</div>', "That's the left endpoint sum", ""),
  (2, "up",  '<div class="big gap">Pick the ' + hl('right heights') + '</div>', "The fix is knowing", ""),
  (2, "up",  '<div class="mono">width · heights · over or under</div>', "over and under estimates", ""),]))

SCENES.append(dict(padtop=100, beats=[
    "To estimate the area under a curve, split it into n strips of equal width, and draw a rectangle on each one.",
    "The width of every strip is h, which is b minus a, divided by n. Then the x values start at a and go up in steps of h.",
    "Each rectangle's area is its width times its height. Add them up. That's the estimate."],
  label="The idea", els=[
  (0, "up",  '<div class="mono">Split the area into strips</div>', None, ""),
  (0, "pen", '<div class="wl">' + num(1) + '<span class="pen">n strips of equal width</span></div>', "n strips of equal width", ""),
  (1, "pen", '<div class="wl">' + num(2) + '<span class="pen">h = (b − a)/n</span></div>', "b minus a, divided by n", ""),
  (2, "pen", '<div class="wl">' + num(3) + '<span class="pen">area ≈ ' + hl('h × (sum of heights)') + '</span></div>', "width times its height", ""),]))

SCENES.append(dict(padtop=100, beats=[
    "Now the two sums.",
    "For the left endpoint sum, each rectangle's height comes from its left side. You use the first n heights, and the last x value is not used.",
    "For the right endpoint sum, the height comes from the right side. You use the last n heights, and the first x value is not used.",
    "If the curve is increasing, the left sum is an underestimate and the right sum is an overestimate. If the curve is decreasing, it flips."],
  label="The rules", layout="center", els=[
  (0, "up",  '<div class="mono">Two sums</div>', None, ""),
  (1, "pen", '<div class="wl">' + num(1) + '<span class="pen">left: f(a) … skip f(b)</span></div>', "the last x value is not used", ""),
  (2, "pen", '<div class="wl">' + num(2) + '<span class="pen">right: skip f(a) … f(b)</span></div>', "the first x value is not used", ""),
  (3, "pen", '<div class="wl">' + num(3) + '<span class="pen">' + hl('increasing: left under, right over') + '</span></div>', "the left sum is an underestimate", ""),
  (3, "pen", '<div class="wl">' + num(4) + '<span class="pen">decreasing: it flips</span></div>', "If the curve is decreasing", ""),]))

SCENES.append(dict(padtop=60, beats=[
    "Example one. Use four rectangles to find the left and right sums for y equals x squared plus one, from zero to two.",
    "The width is two minus zero, over four. That's a half. The x values are zero, a half, one, one and a half, and two.",
    "The heights are one, one and a quarter, two, three and a quarter, and five.",
    "Left sum. A half, times one plus one and a quarter plus two plus three and a quarter. That's a half times seven and a half, which is three point seven five.",
    "Right sum. A half, times one and a quarter plus two plus three and a quarter plus five. That's a half times eleven and a half, which is five point seven five.",
    "The curve is increasing, so the area is between three point seven five and five point seven five."],
  label="Example 1", els=[
  (0, "up",  '<div class="mono">Example 1 · left and right sums</div>', None, ""),
  (0, "pen", '<div class="pen huge">y = x² + 1 on [0, 2], n = 4</div>', "y equals x squared plus one", ""),
  (1, "pen", '<div class="wl">' + num(1) + '<span class="pen">h = (2 − 0)/4 = ½</span></div>', "That's a half", ""),
  (2, "pen", '<div class="wl">' + num(2) + '<span class="pen">heights: 1, 1¼, 2, 3¼, 5</span></div>', "The heights are one", ""),
  (3, "pen", '<div class="wl">' + num(3) + '<span class="pen">L = ½(7.5) = 3.75</span></div>', "which is three point seven five", ""),
  (4, "pen", '<div class="wl">' + num(4) + '<span class="pen">R = ½(11.5) = 5.75</span></div>', "which is five point seven five", ""),
  (5, "up",  '<div class="res">' + TICK + '<span class="sm"><b>3.75 < area < 5.75</b></span></div>', "the area is between", ""),]))

SCENES.append(dict(padtop=60, beats=[
    "Example two. Estimate the area under y equals one over x, from one to three, using four rectangles. Say whether each sum is an over or underestimate.",
    "The width is a half. The x values are one, one and a half, two, two and a half, and three.",
    "The heights are one, two thirds, a half, two fifths, and one third.",
    "Left sum. A half, times one plus two thirds plus a half plus two fifths. That's about one point two eight.",
    "Right sum. A half, times two thirds plus a half plus two fifths plus one third. That's exactly nought point nine five.",
    "This curve is decreasing, so the left sum is an overestimate and the right sum is an underestimate."],
  label="Example 2", els=[
  (0, "up",  '<div class="mono">Example 2 · a decreasing curve</div>', None, ""),
  (0, "pen", '<div class="pen huge">y = 1/x on [1, 3], n = 4</div>', "y equals one over x", ""),
  (1, "pen", '<div class="wl">' + num(1) + '<span class="pen">h = ½, x = 1, 1.5, 2, 2.5, 3</span></div>', "The width is a half", ""),
  (2, "pen", '<div class="wl">' + num(2) + '<span class="pen">heights: 1, ⅔, ½, ⅖, ⅓</span></div>', "The heights are one", ""),
  (3, "pen", '<div class="wl">' + num(3) + '<span class="pen">L = ½(2.567) ≈ 1.28</span></div>', "about one point two eight", ""),
  (4, "pen", '<div class="wl">' + num(4) + '<span class="pen">R = ½(1.9) = 0.95</span></div>', "exactly nought point nine five", ""),
  (5, "up",  '<div class="res">' + TICK + '<span class="sm"><b>L over, R under</b></span></div>', "the left sum is an overestimate", ""),]))

SCENES.append(dict(padtop=100, padtop_v=0, beats=[
    "Now back to the opening question. Right endpoints, four rectangles, y equals x squared, from zero to two.",
    "The width is a half. The x values are zero, a half, one, one and a half, and two. For the right sum, skip the first one, and use the last four.",
    "The heights are a quarter, one, two and a quarter, and four.",
    "A half, times a quarter plus one plus two and a quarter plus four. That's a half times seven and a half, which is three point seven five.",
    "So three point seven five is the right sum. The one point seven five was the left sum. The true area is eight thirds, and it sits between them."],
  label="Back to the hook", layout="center", els=[
  (0, "pen", '<div class="pen huge">y = x² on [0, 2], right sum</div>', "Right endpoints", ""),
  (1, "pen", '<div class="wl">' + num(1) + '<span class="pen">skip f(0), use f(½) … f(2)</span></div>', "skip the first one", ""),
  (2, "pen", '<div class="wl">' + num(2) + '<span class="pen">heights: ¼, 1, 2¼, 4</span></div>', "The heights are a quarter", ""),
  (3, "pen", '<div class="wl">' + num(3) + '<span class="pen">R = ½(7.5) = 3.75</span></div>', "seven and a half", ""),
  (4, "up",  '<div class="res">' + TICK + '<span class="sm"><b>1.75 < 8/3 < 3.75</b></span></div>', "The true area is eight thirds", ""),]))

SCENES.append(dict(padtop=120, beats=[
    "Now, the mistakes that cost marks.",
    "Mistake one. Forgetting to multiply by the width. Students add up the heights, and write that as the area.",
    "The area is the width times the sum of the heights.",
    "Mistake two. Assuming the left sum is always the underestimate. That's only true when the curve is increasing.",
    "On a decreasing curve it flips. Always check which way the curve goes first."],
  label="Mistakes that cost marks", layout="mistakes", els=[
  (0, "up",  '<div class="mid mr">Mistakes that cost marks</div>', None, ""),
  (1, "up",  '<div class="mono gap">Mistake 1 · forgetting the width</div>', None, ""),
  (1, "pen", '<div class="mrow"><div class="wrong">' + CROSS + '<span class="pen">' + strike('area = 1 + 1¼ + 2 + 3¼ = 7.5') + '</span></div></div>', "add up the heights", ""),
  (2, "pen", '<div class="mrow"><div class="right">' + TICK + '<span class="pen">area ≈ ½ × 7.5 = 3.75</span></div></div>', "the width times the sum", ""),
  (3, "up",  '<div class="mono gap">Mistake 2 · left is always under</div>', None, ""),
  (3, "pen", '<div class="mrow"><div class="wrong">' + CROSS + '<span class="pen">' + strike('left = underestimate, always') + '</span></div></div>', "always the underestimate", ""),
  (4, "pen", '<div class="mrow"><div class="right">' + TICK + '<span class="pen">decreasing: left = overestimate</span></div></div>', "If the curve is decreasing", ""),]))

SCENES.append(dict(padtop=0, beats=[
    "To finish, an exam style question. For y equals x cubed, from one to three, use four rectangles. Find the left sum, the right sum, and the average of the two.",
    "Pause the video and have a go first.",
    "Welcome back. The width is a half. The x values are one, one and a half, two, two and a half, and three. The heights are one, three point three seven five, eight, fifteen point six two five, and twenty seven.",
    "Left sum. A half, times one plus three point three seven five plus eight plus fifteen point six two five. That's a half times twenty eight, which is fourteen.",
    "Right sum. A half, times the last four heights, which add to fifty four. That's twenty seven.",
    "The average is fourteen plus twenty seven, over two. That's twenty point five.",
    "So the left sum is fourteen, the right sum is twenty seven, and the average is twenty point five."],
  label="Exam-style question", pause=1, els=[
  (0, "up",  '<div class="qbox"><span class="tag small">Exam-style</span><span class="qtext">y = x³ on [1, 3], n = 4. Find L, R and their average.</span></div>', None, ""),
  (2, "pen", '<div class="wl s">' + num(1) + '<span class="pen">h = ½, heights: 1, 3.375, 8, 15.625, 27</span></div>', "The width is a half", ""),
  (3, "pen", '<div class="wl s">' + num(2) + '<span class="pen">L = ½(28) = 14</span></div>', "which is fourteen", ""),
  (4, "pen", '<div class="wl s">' + num(3) + '<span class="pen">R = ½(54) = 27</span></div>', "That's twenty seven", ""),
  (5, "pen", '<div class="wl s">' + num(4) + '<span class="pen">average = (14 + 27)/2 = 20.5</span></div>', "twenty point five", ""),
  (6, "pen", '<div class="wl s">' + num(5) + '<span class="pen ans">' + hl('L 14 · R 27 · avg 20.5') + '</span></div>', "So the left sum is fourteen", ""),]))

SCENES.append(dict(padtop=150, beats=[
    "So, estimating area with rectangles. The width is b minus a, over n.",
    "Left sums use the first n heights. Right sums use the last n heights. Multiply the sum of heights by the width.",
    "On an increasing curve left is under and right is over. On a decreasing curve it flips.",
    "Next in the playlist is definite integrals and the fundamental theorem.",
    "And if you want more practice questions like these, the Show Your Working study guide for your course is linked below. See you in the next one."],
  label="Summary", layout="center", els=[
  (0, "up",  '<div class="big">' + hl('width × sum of heights') + '</div>', None, ""),
  (0, "up",  '<div class="srow"><span class="eq">h</span><span class="sm">(b − a)/n</span></div>', "b minus a, over n", ""),
  (1, "up",  '<div class="srow"><span class="eq pn">left</span><span class="sm">first n heights</span></div>', "Left sums use the first", ""),
  (1, "up",  '<div class="srow"><span class="eq mr">right</span><span class="sm">last n heights</span></div>', "Right sums use the last", ""),
  (3, "stamp", '<div class="tag gap">Next up: Definite integrals →</div>', None, ""),]))

# --- packaging -------------------------------------------------------------
YT = dict(
    title="Estimating Area with Rectangles: Left and Right Sums",
    hook="How to estimate the area under a curve with rectangles: the strip width, left and right endpoint sums, and when each is an over or underestimate. Worked examples with x^2 + 1 and 1/x, an exam-style x^3 question with the average of the two sums, plus the exam trap with right endpoints for y = x^2.",
    chapters=["The left or right trap", "Split the area into strips", "Left and right sums",
              "Example 1: x^2 + 1", "Example 2: 1/x, a decreasing curve", "Back to the hook: right endpoints",
              "Common mistakes that cost marks", "Exam-style left, right and average", "Summary"],
    covered=["The strip width h = (b - a)/n",
             "Left endpoint sums",
             "Right endpoint sums",
             "Over and underestimates for increasing and decreasing curves",
             "Averaging the left and right sums",
             "Common mistakes with the width"],
    assumes="function notation and basic substitution",
    problems=[(0, "Use four right endpoint rectangles to estimate the area under y = x^2 from 0 to 2."),
              (3, "Find the left and right sums for y = x^2 + 1 on [0, 2] with n = 4."),
              (4, "Estimate the area under y = 1/x from 1 to 3 using four rectangles. Over or under?"),
              (7, "For y = x^3 on [1, 3], n = 4, find the left sum, right sum and their average.")],
    tags=["estimating area with rectangles", "left endpoint sum", "right endpoint sum", "riemann sum", "area under a curve estimate",
          "overestimate underestimate rectangles", "integration maths methods", "approximating area", "maths methods calculus"],
    hashtags=["maths", "calculus", "integration"],
)
THUMB = dict(title_a="ESTIMATING", title_b="AREA", pen="y = x² on [0, 2]",
             head="LEFT <span class=\"hlwrap\">or<b></b></span> RIGHT?",
             stamp_big="R ≠ L", stamp_small="the sum")
SHORTS = [dict(title="Right endpoints for x²: why 1.75 is wrong", scenes=[0, 5],
               caption_hook="Those heights start at zero. That's the left sum.")]
