"""Quadratic models (General maths) (ALG12)."""
from lib import TICK, CROSS, hl, strike, frac, num, table, plot

ID = "ALG12"
TITLE = "Quadratic models (General maths)"
FOOTER = "Algebra"
def L(n, t, c="wl"): return '<div class="%s">' % c + num(n) + '<span class="pen">' + t + '</span></div>'
def P(t, c="pen huge"): return '<div class="%s">%s</div>' % (c, t)
def mono(t): return '<div class="mono">%s</div>' % t
def bad(t): return '<div class="mrow"><div class="wrong">' + CROSS + '<span class="pen">' + strike(t) + '</span></div></div>'
def good(t): return '<div class="mrow"><div class="right">' + TICK + '<span class="pen">' + t + '</span></div></div>'
def srow(a, b, c=""): return '<div class="srow"><span class="eq %s">%s</span><span class="sm">%s</span></div>' % (c, a, b)
SIGN = "And if you want more practice questions like these, the Show Your Working study guide for your course is linked below. See you in the next one."

H = plot("g1", 600, 520, (0, 4.5), (0, 25), lines=[(lambda t: -5 * t * t + 20 * t + 1, "ink", 0, 4)], points=[(0, 1), (1, 16), (2, 21), (3, 16), (4, 1)], xt=[0, 1, 2, 3, 4], yt=[0, 5, 10, 15, 20, 25], xlab="t (s)", ylab="h (m)")
PR = plot("g2", 600, 520, (0, 20), (0, 60), lines=[(lambda x: -2 * x * x + 40 * x - 150, "maroon", 5, 15)], points=[(5, 0), (10, 50), (15, 0)], xt=[0, 5, 10, 15, 20], yt=[0, 10, 20, 30, 40, 50], xlab="price x ($)", ylab="profit ($)")
AR = plot("g3", 600, 520, (0, 22), (0, 120), lines=[(lambda x: x * (20 - x), "blue", 0, 20)], points=[(0, 0), (10, 100), (20, 0)], xt=[0, 5, 10, 15, 20], yt=[0, 25, 50, 75, 100], xlab="width x (m)", ylab="area (m²)")
EX = plot("g4", 600, 380, (0, 7), (0, 10), lines=[(lambda x: -x * x + 6 * x, "ink", 0, 6)], points=[(0, 0), (3, 9), (6, 0)], xt=[0, 3, 6], yt=[0, 3, 6, 9], xlab="x (m)", ylab="h (m)")
SCENES = []
SCENES.append(dict(padtop=90, beats=["A ball is thrown upwards. Its height in metres is h equals negative five t squared, plus twenty t, plus one.",
    "How high does it get? You don't need calculus to answer that.",
    "By the end of this video you'll find the top of any parabola using symmetry, and use it for height, profit and area problems."],
  label="The hook", layout="center", els=[
  (0, "up",  mono("Algebra · quadratic models"), None, ""),
  (0, "pen", P("h = −5t² + 20t + 1", "pen huge"), "negative five t squared", ""),
  (1, "stamp", '<div class="tag">How high? No calculus.</div>', "How high does it get", ""),
  (2, "up",  '<div class="sm gap">height · profit · area</div>', "height, profit and area", ""),]))
SCENES.append(dict(padtop=60, beats=["A quadratic model has an x squared term, and its graph is a parabola.",
    "If the number in front of x squared is negative, the parabola opens down and has a maximum. If it's positive, it opens up and has a minimum.",
    "The turning point is called the vertex.",
    "The parabola is a mirror image either side of a vertical line through the vertex, called the axis of symmetry."],
  label="The parabola", els=[
  (0, "up",  mono("The parabola"), None, ""),
  (0, "pen", P("y = ax² + bx + c", "pen big"), "x squared term", ""),
  (1, "pen", L(1, "a &lt; 0: maximum · a &gt; 0: minimum"), "opens down", ""),
  (2, "pen", L(2, "turning point = " + hl("vertex")), "called the vertex", ""),
  (3, "pen", L(3, "mirror line = axis of symmetry"), "mirror image", ""),]))
SCENES.append(dict(padtop=50, beats=["Back to the ball. Make a table. At t equals zero, h is one. At one second, sixteen. At two seconds, twenty one. At three, sixteen again. At four, one.",
    "See the mirror pattern, sixteen on both sides, one on both sides. The middle is t equals two.",
    "So the ball reaches its maximum height of twenty one metres after two seconds.",
    "And the plus one at the end is the y intercept: the ball was thrown from one metre up."],
  label="Back to the hook", right=H, right_beat=0, right_at="Make a table", els=[
  (0, "up",  table([["t (s)", "0", "1", "2", "3", "4"], ["h (m)", "1", "16", "21", "16", "1"]]), "Make a table", ""),
  (1, "pen", L(1, "mirror pattern → axis t = 2"), "mirror pattern", ""),
  (2, "stamp", '<div class="answer">' + hl("max 21 m at 2 s") + '</div>', "maximum height", ""),
  (3, "pen", L(2, "y-intercept 1: thrown from 1 m"), "y intercept", ""),]))
SCENES.append(dict(padtop=50, beats=["Now a profit problem. The graph shows profit against the price of a ticket. It crosses the axis at five dollars and fifteen dollars.",
    "Those are the x intercepts, where profit is zero. They're the break even prices.",
    "The axis of symmetry is halfway between them. Five plus fifteen, divided by two, is ten.",
    "At a price of ten dollars, the graph reads fifty. So the maximum profit is fifty dollars, at a ten dollar price.",
    "You can check it in the model, y equals negative two x squared plus forty x minus one hundred and fifty. At x equals ten, that's negative two hundred, plus four hundred, minus one hundred and fifty, which is fifty.",
    "Charge more than ten and you sell too few tickets. Charge less and you earn too little on each one."],
  label="Example: profit", right=PR, right_beat=0, right_at="The graph shows", els=[
  (0, "up",  mono("Example 1 · profit"), None, ""),
  (1, "pen", L(1, "intercepts x = 5, x = 15: break even"), "x intercepts", ""),
  (2, "pen", L(2, "axis: (5 + 15) ÷ 2 = 10"), "halfway between", ""),
  (3, "pen", L(3, "max profit " + hl("$50") + " at $10"), "maximum profit", ""),
  (4, "pen", L(4, "−200 + 400 − 150 = 50 ✓"), "negative two hundred", ""),
  (5, "up",  '<div class="sm gap">too dear: few sales · too cheap: little per ticket</div>', "Charge more", ""),]))
SCENES.append(dict(padtop=50, beats=["Here's an area problem. A rectangle has a perimeter of forty metres. If one side is x metres, the other is twenty minus x.",
    "So the area is x times twenty minus x.",
    "The area is zero when x is zero or twenty. Halfway is ten.",
    "Substitute ten: ten times ten is one hundred square metres. The biggest rectangle is a square.",
    "Notice the pattern with the profit question. Find the two zeros, go halfway, then substitute. Those three moves solve most of these problems."],
  label="Example: area", right=AR, right_beat=1, right_at="So the area", els=[
  (0, "up",  mono("Example 2 · perimeter 40 m"), None, ""),
  (0, "pen", L(1, "sides x and 20 − x"), "other is twenty minus x", ""),
  (1, "pen", L(2, "A = x(20 − x)"), "So the area", ""),
  (2, "pen", L(3, "zeros 0 and 20 → axis x = 10"), "Halfway is ten", ""),
  (3, "pen", L(4, "A = 10 × 10 = " + hl("100 m²")), "Substitute ten", ""),
  (4, "up",  '<div class="sm gap">zeros → halfway → substitute</div>', "three moves", ""),]))
SCENES.append(dict(padtop=110, beats=["Now, the mistakes that cost marks.", 'Mistake one. Giving the time at the top as the maximum height.', 'The vertex has two numbers. Two seconds is when. Twenty one metres is how high. Read what the question asks.', 'Mistake two. Using the model where it makes no sense.', "Time and length can't be negative, and a ball stops at the ground. Only use the part of the curve that fits the situation."],
  label="Mistakes that cost marks", layout="mistakes", els=[
  (0, "up",  '<div class="mid mr">Mistakes that cost marks</div>', None, ""),
  (1, "up",  '<div class="mono gap">Mistake 1 · which number</div>', None, ""),
  (1, "pen", bad('max height = 2 m'), 'Giving the time', ""),
  (2, "pen", good('max height 21 m, at 2 s'), 'Twenty one metres is how high', ""),
  (3, "up",  '<div class="mono gap">Mistake 2 · context</div>', None, ""),
  (3, "pen", bad('t = −1 s'), 'makes no sense', ""),
  (4, "pen", good('use only sensible values'), 'part of the curve', ""),]))
SCENES.append(dict(padtop=30, beats=["Here's an exam style question. A water jet follows h equals negative x squared plus six x, with h and x in metres. Part a. Where does the water land? Part b. What's its greatest height? Part c. Does it clear a two metre wall that's five and a half metres from the nozzle?",
    "Pause the video and have a go first.",
    "Welcome back. Part a. h is zero when x is zero or six. So it lands six metres away.",
    "Part b. Halfway is x equals three. h is negative nine plus eighteen, which is nine metres.",
    "Part c. At x equals five point five, h is negative thirty point two five plus thirty three, which is two point seven five metres. That's above two metres, so yes, it clears the wall."],
  label="Exam-style question", pause=1, right=EX, right_beat=2, right_at="Welcome back", els=[
  (0, "up",  '<div class="qbox"><span class="tag small">Exam-style</span><span class="qtext">h = −x² + 6x. (a) Lands where? (b) Greatest height? (c) Clears a 2 m wall 5.5 m away?</span></div>', None, ""),
  (2, "pen", L(1, "(a) x = 0 or 6: lands at 6 m", "wl s"), "So it lands", ""),
  (3, "pen", L(2, "(b) x = 3: h = 9 m", "wl s"), "Halfway is x equals three", ""),
  (4, "pen", L(3, "(c) h(5.5) = 2.75 m", "wl s"), "At x equals five point five", ""),
  (4, "stamp", '<div class="answer">' + hl("yes, it clears") + '</div>', "it clears the wall", ""),]))
SCENES.append(dict(padtop=150, beats=["So, three things. A negative x squared term means a maximum. The axis of symmetry is halfway between the intercepts. And the vertex gives you both where and how high.",
    "Next up in the playlist is annuities, where regular savings build up with compound interest.", SIGN],
  label="Summary", layout="center", els=[
  (0, "up",  srow("a &lt; 0", "maximum"), "means a maximum", ""),
  (0, "up",  srow("axis", "halfway between intercepts", "pn"), "halfway between", ""),
  (0, "up",  srow("vertex", "where and how high", "mr"), "vertex gives", ""),
  (1, "stamp", '<div class="tag gap">Next up: Annuities →</div>', None, ""),]))
YT = dict(title="Quadratic Models: Find the Maximum Without Calculus",
    hook="Quadratic models and parabolas in context: vertex, axis of symmetry and intercepts, with maximum height, profit and area problems.",
    chapters=["How high does the ball go?", "The parabola", "Back to the hook: 21 metres", "A profit problem", "An area problem", "Common mistakes that cost marks", "Exam-style question", "Summary"],
    covered=["Vertex and axis of symmetry", "Reading intercepts from a graph", "Maximum height, profit and area", "Limits of a model in context"],
    assumes="substituting into formulas and reading graphs",
    problems=[(0, "How high does a ball with h = −5t² + 20t + 1 go?"), (6, "Does a water jet clear a 2 m wall?")],
    tags=["quadratic models", "parabola", "axis of symmetry", "vertex of a parabola", "maximum height", "general maths", "maths standard", "quadratic word problems"],
    hashtags=["maths", "mathsstandard", "algebra"])
THUMB = dict(title_a="QUADRATIC ", title_b="MODELS", pen="−5t² + 20t + 1", head='NO <span class="hlwrap">CALCULUS<b></b></span>', stamp_big="21", stamp_small="metres")
SHORTS = [dict(title="How high does the ball go? No calculus", scenes=[0, 2], caption_hook="A table and a mirror line find the top.")]
