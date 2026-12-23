"""Finding the equation of a line (ALG05)."""
import math
from lib import TICK, CROSS, hl, strike, num, frac, table

def L(n, t, c="wl"): return '<div class="%s">' % c + num(n) + '<span class="pen">' + t + '</span></div>'
def P(t, c="pen huge"): return '<div class="%s">%s</div>' % (c, t)
def head(t): return '<div class="mono">%s</div>' % t
def big(t): return '<div class="big gap">' + hl(t) + '</div>'
def tag(t): return '<div class="tag gap">%s</div>' % t
def ans(t): return '<div class="answer">' + hl(t) + '</div>'
def wrong(t): return '<div class="mrow"><div class="wrong">' + CROSS + '<span class="pen">' + strike(t) + '</span></div></div>'
def right(t): return '<div class="mrow"><div class="right">' + TICK + '<span class="pen">' + t + '</span></div></div>'
def q(t): return '<div class="qbox"><span class="tag small">Exam-style</span><span class="qtext">' + t + '</span></div>'
MH = '<div class="mid mr">Mistakes that cost marks</div>'
NEXT = "If you want more practice questions like these, the Show Your Working study guide for your course is linked below. See you in the next one."

ID = "ALG05"
TITLE = "Equation of a line"
FOOTER = "Algebra"

SCENES = []
SCENES.append(dict(padtop=120, beats=[
    "Here are two points. One, three. And four, nine.",
    "How many straight lines go through both of them?",
    "Exactly one. So those two points are all you need to find its equation, and the same method works for any pair of points. By the end of this video you'll write it in three short steps."],
  label="The hook", layout="center", els=[
  (0, "up",  head("Two points"), None, ""),
  (0, "pen", P("(1, 3) &nbsp;&nbsp; (4, 9)"), "One, three", ""),
  (1, "pen", P("how many lines?", "pen"), "How many", ""),
  (2, "stamp", '<div class="tag">Exactly one.</div>', "Exactly one", ""),
  (2, "up",  big('y = ?'), "find its equation", ""),]))
SCENES.append(dict(padtop=90, beats=[
    "The gradient measures steepness. It's the change in y divided by the change in x.",
    "If you know the gradient m, and one point, x one, y one, you can use point gradient form.",
    "That's y minus y one equals m times x minus x one.",
    "It works for every line except a vertical one."],
  label="Point-gradient form", layout="center", els=[
  (0, "up",  head("Gradient"), None, ""),
  (0, "pen", P("m = " + frac("y₂ − y₁", "x₂ − x₁")), "change in y", ""),
  (2, "up",  big('y − y₁ = m(x − x₁)'), "y minus y one", ""),
  (3, "up",  '<div class="sm gap">vertical lines are x = a number</div>', "except a vertical", ""),]))
SCENES.append(dict(padtop=60, beats=[
    "Back to the hook. First, the gradient. Nine minus three is six. Four minus one is three. So m is two.",
    "Second, put in one point. y minus three equals two times x minus one.",
    "Third, tidy up. y equals two x plus one.",
    "Check with the other point. Two times four plus one is nine, which is exactly the y value we wanted, so the line is right."],
  label="Back to the hook", els=[
  (0, "up",  head("Line through (1, 3) and (4, 9)"), None, ""),
  (0, "pen", L(1, "m = " + frac("9 − 3", "4 − 1") + " = 2"), "Nine minus three", ""),
  (1, "pen", L(2, "y − 3 = 2(x − 1)"), "put in one point", ""),
  (2, "pen", L(3, hl("y = 2x + 1")), "tidy up", ""),
  (3, "stamp", right('2(4) + 1 = 9'), "Check with", ""),]))
SCENES.append(dict(padtop=90, beats=[
    "Parallel lines have the same gradient.",
    "So the parallel line through zero, five is y equals two x plus five.",
    "Perpendicular lines meet at a right angle, and their gradients multiply to negative one.",
    "So flip two and change the sign. You get negative one half.",
    "Through four, nine, that perpendicular line is y equals negative one half x plus eleven."],
  label="Parallel and perpendicular", layout="center", els=[
  (0, "up",  head("Compared with y = 2x + 1"), None, ""),
  (0, "pen", P("parallel: same m", "pen"), "same gradient", ""),
  (1, "pen", P("y = 2x + 5"), "through zero, five", ""),
  (2, "pen", P("perpendicular: m₁m₂ = −1", "pen"), "multiply to negative", ""),
  (3, "pen", P("2 → −½"), "flip two", ""),
  (4, "up",  big('y = −½x + 11'), "that perpendicular line", ""),]))
SCENES.append(dict(padtop=90, beats=[
    "Two more tools. The midpoint is the average of the x values and the average of the y values.",
    "For our two points, that's two point five, and six.",
    "The distance comes from Pythagoras. The run is three and the rise is six.",
    "So the distance is the square root of forty five, which is three root five."],
  label="Midpoint and distance", layout="center", els=[
  (0, "up",  head("Midpoint and distance"), None, ""),
  (0, "pen", P("M = (" + frac("x₁ + x₂", "2") + ", " + frac("y₁ + y₂", "2") + ")", "pen"), "average of the x", ""),
  (1, "pen", P("M = (2.5, 6)"), "For our two", ""),
  (2, "pen", P("d² = 3² + 6² = 45", "pen"), "run is three", ""),
  (3, "up",  big('d = 3√5'), "square root", ""),]))
SCENES.append(dict(padtop=110, beats=[
    "Now, the mistakes that cost marks.",
    "Mistake one. Putting x over y in the gradient. It's rise over run.",
    "Mistake two. Mixing the order of the points. Start with the same point on the top and the bottom.",
    "Mistake three. Only flipping for a perpendicular gradient. Flip it and change the sign."],
  label="Mistakes that cost marks", layout="mistakes", els=[
  (0, "up",  MH, None, ""),
  (1, "pen", wrong('m = run ÷ rise'), "x over y", ""),
  (1, "pen", right('m = rise ÷ run'), "rise over run", ""),
  (2, "pen", wrong('(9 − 3) ÷ (1 − 4)'), "Mixing the order", ""),
  (2, "pen", right('(9 − 3) ÷ (4 − 1)'), "same point", ""),
  (3, "pen", wrong('2 → ½'), "Only flipping", ""),
  (3, "pen", right('2 → −½'), "change the sign", ""),]))
SCENES.append(dict(padtop=0, beats=[
    "Here's an exam style question. A is negative two, seven, and B is four, negative one. Part a. Find the equation of the line through A and B. Part b. Find the distance from A to B. Part c. Find the perpendicular bisector of A B.",
    "Pause the video and have a go first.",
    "Welcome back. Part a. The gradient is negative eight over six, which is negative four thirds.",
    "The line is y equals negative four thirds x, plus thirteen thirds.",
    "Part b. The run is six and the rise is eight, so the distance is ten.",
    "Part c. The midpoint is one, three, and the perpendicular gradient is three quarters. So y equals three quarters x, plus nine quarters."],
  label="Exam-style question", pause=1, els=[
  (0, "up",  q('A(−2, 7), B(4, −1). (a) Equation of AB. (b) Distance AB. (c) Perpendicular bisector of AB.'), None, ""),
  (2, "pen", L(1, "m = −8 ÷ 6 = −4/3", "wl s"), "The gradient is", ""),
  (3, "pen", L(2, hl("y = −4/3 x + 13/3"), "wl s"), "The line is", ""),
  (4, "pen", L(3, "d = √(6² + 8²) = " + hl("10"), "wl s"), "Part b", ""),
  (5, "pen", L(4, "M(1, 3), m = 3/4", "wl s"), "The midpoint is", ""),
  (5, "stamp", ans('y = 3/4 x + 9/4'), "So y equals", ""),]))
SCENES.append(dict(padtop=150, beats=[
    "So, find the gradient, use a point, then tidy up. Parallel lines keep the gradient. Perpendicular lines flip it and change the sign.",
    NEXT],
  label="Summary", layout="center", els=[
  (0, "up",  '<div class="srow"><span class="eq">m</span><span class="sm">rise ÷ run, then y − y₁ = m(x − x₁)</span></div>', "find the gradient", ""),
  (0, "up",  '<div class="srow"><span class="eq pn">∥</span><span class="sm">same gradient</span></div>', "keep the gradient", ""),
  (0, "up",  '<div class="srow"><span class="eq mr">⊥</span><span class="sm">m₁ × m₂ = −1</span></div>', "change the sign", ""),
  (1, "stamp", tag('Practice makes it stick'), None, ""),]))

YT = dict(
    title="Equation of a Line: Two Points, Parallel, Perpendicular",
    hook="How to find the equation of a straight line with point-gradient form, from two points, and for parallel and perpendicular lines, plus midpoint and distance.",
    chapters=["Two points, one line", "Point-gradient form", "A line through two points", "Parallel and perpendicular",
              "Midpoint and distance", "Common mistakes that cost marks", "Exam-style question", "Summary"],
    covered=["Gradient and point-gradient form", "A line through two points",
             "Parallel and perpendicular lines", "Midpoint and distance"],
    assumes="plotting points and rearranging equations",
    problems=[(2, "Find the equation of the line through (1, 3) and (4, 9)."),
              (6, "Find a line, a distance and a perpendicular bisector.")],
    tags=["equation of a line", "point gradient form", "two points", "parallel lines", "perpendicular lines",
          "midpoint formula", "distance formula", "coordinate geometry"],
    hashtags=["maths", "algebra", "coordinategeometry"],
)
THUMB = dict(title_a="EQUATION ", title_b="OF A LINE", pen="(1, 3) and (4, 9)",
             head="FIND <span class=\"hlwrap\">THE LINE<b></b></span>", stamp_big="m", stamp_small="rise/run")
SHORTS = [dict(title="Two points. Find the line in 3 steps", scenes=[0, 2],
               caption_hook="Can you find the line from two points?")]
