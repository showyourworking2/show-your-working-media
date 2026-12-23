"""Data transformations to linearity (STA14)."""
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

ID = "STA14"
TITLE = "Data transformations"
FOOTER = "Statistics"

X1, Y1 = [1, 2, 3, 4, 5], [7, 13, 23, 37, 55]          # y = 5 + 2x^2
X2, Y2 = [1, 10, 100, 1000], [20, 50, 80, 110]         # y = 20 + 30 log10 x
X3, Y3 = [1, 2, 4, 5, 8], [43, 23, 13, 11, 8]          # y = 3 + 40 / x

def scatter(gid, xs, ys, xlab, ylab, w=640, h=300):
    ink = "#1F3A7A"
    X = lambda v: 80 + v / max(xs) * (w - 120)
    Y = lambda v: h - 60 - v / max(ys) * (h - 90)
    out = [f'<svg id="{gid}" width="{w}" height="{h}" viewBox="0 0 {w} {h}">',
           f'<path d="M70,15 L70,{h-55} L{w-20},{h-55}" fill="none" stroke="#222" stroke-width="3"/>']
    out += [f'<circle cx="{X(a):.1f}" cy="{Y(b):.1f}" r="10" fill="{ink}"/>' for a, b in zip(xs, ys)]
    out.append(f'<text x="{(w+60)/2}" y="{h-12}" text-anchor="middle" font-size="32" font-weight="700" fill="{ink}">{xlab}</text>')
    out.append(f'<text x="36" y="{h/2}" text-anchor="middle" font-size="32" font-weight="700" fill="{ink}">{ylab}</text>')
    return "".join(out) + "</svg>"

def circle(gid):
    ink = "#1F3A7A"
    def t(x, y, s, a="middle"): return f'<text x="{x}" y="{y}" text-anchor="{a}" font-size="34" font-weight="700" fill="{ink}">{s}</text>'
    out = [f'<svg id="{gid}" width="900" height="420" viewBox="0 0 900 420">',
           f'<circle cx="450" cy="210" r="170" fill="none" stroke="{ink}" stroke-width="6"/>',
           '<path d="M230,210 L670,210 M450,0 L450,420" stroke="#999" stroke-width="3" stroke-dasharray="10 8"/>',
           t(590, 62, "x², y²", "start"), t(310, 62, "y², log x, 1/x", "end"),
           t(310, 378, "log x, 1/x, log y, 1/y", "end"), t(590, 378, "x², log y, 1/y", "start")]
    return "".join(out) + "</svg>"

SCENES = []
SCENES.append(dict(padtop=50, beats=[
    "These points curve upwards, so a straight line would fit them badly.",
    "So can you still use linear regression?",
    "Yes. Change the scale of one axis and the curve turns into a perfectly straight line. By the end of this video you'll know which change to make."],
  label="The hook", layout="center", els=[
  (0, "up",  head("A curved scatterplot"), None, ""),
  (0, "up",  '<div>' + scatter("s1", X1, Y1, "x", "y") + '</div>', "curve upwards", ""),
  (1, "pen", P("a straight line?", "pen"), "linear regression", ""),
  (2, "stamp", '<div class="tag">Straighten it.</div>', "Yes.", ""),
  (2, "up",  big('transform one axis'), "Change the scale", ""),]))
SCENES.append(dict(padtop=90, beats=[
    "A transformation changes every value of one variable using the same rule.",
    "You have three choices. Square it. Take the log, base ten. Or take the reciprocal, one divided by the value.",
    "Apply it to x or to y, never just to some of the points.",
    "Then fit a straight line to the new data."],
  label="What a transformation is", layout="center", els=[
  (0, "up",  head("Same rule for every value"), None, ""),
  (1, "pen", P("x² &nbsp;&nbsp; log x &nbsp;&nbsp; 1/x"), "three choices", ""),
  (1, "pen", P("y² &nbsp;&nbsp; log y &nbsp;&nbsp; 1/y"), "Take the log", ""),
  (2, "up",  '<div class="sm gap">one variable, every value</div>', "never just to some", ""),
  (3, "up",  tag('then fit a straight line'), "new data", ""),]))
SCENES.append(dict(padtop=20, beats=[
    "To choose, use the circle of transformations. Match the bend of your data to a quarter of the circle.",
    "If the curve bulges to the right, try x squared. If it bulges to the left, try log x or one over x.",
    "If it bulges upwards, try y squared. If it bulges downwards, try log y or one over y.",
    "So every shape gives you a short list to test."],
  label="The circle of transformations", layout="center", els=[
  (0, "up",  head("Circle of transformations"), None, ""),
  (0, "up",  '<div>' + circle("c1") + '</div>', "quarter of the circle", ""),
  (1, "pen", P("right: x² &nbsp; left: log x, 1/x", "pen"), "bulges to the right", ""),
  (2, "pen", P("up: y² &nbsp; down: log y, 1/y", "pen"), "bulges upwards", ""),
  (3, "up",  tag('shape gives a short list'), "short list", ""),]))
SCENES.append(dict(padtop=30, beats=[
    "Back to the hook. The curve bulges down and to the right, so x squared is one choice.",
    "Square every x value. One, four, nine, sixteen, twenty five.",
    "Plot y against x squared, and the points fall on a straight line.",
    "The line is y equals five plus two times x squared.",
    "Notice the x squared stays in the equation. That's the new model, and you use it just like any other line of best fit."],
  label="Back to the hook", layout="center", els=[
  (0, "up",  head("Back to the hook"), None, ""),
  (1, "up",  table([["x²", "1", "4", "9", "16", "25"], ["y", "7", "13", "23", "37", "55"]], head=False), "Square every x", ""),
  (2, "up",  '<div>' + scatter("s2", [a*a for a in X1], Y1, "x²", "y") + '</div>', "straight line", ""),
  (3, "stamp", ans('y = 5 + 2x²'), "five plus two", ""),]))
SCENES.append(dict(padtop=60, beats=[
    "Now try data that rises quickly and then levels off. It bulges up and to the left, so log x is worth a go.",
    "When x is one, ten, one hundred and one thousand, log x is zero, one, two and three.",
    "The y values go up by thirty each time, so against log x it's a straight line.",
    "The model is y equals twenty plus thirty log x."],
  label="Using a log", layout="center", els=[
  (0, "up",  head("Rises, then levels off"), None, ""),
  (0, "up",  table([["x", "1", "10", "100", "1000"], ["y", "20", "50", "80", "110"]], head=False), "rises quickly", ""),
  (1, "up",  table([["log x", "0", "1", "2", "3"], ["y", "20", "50", "80", "110"]], head=False), "log x is zero", ""),
  (2, "pen", P("+30 each step: linear", "pen"), "go up by thirty", ""),
  (3, "stamp", ans('y = 20 + 30 log x'), "The model is", ""),]))
SCENES.append(dict(padtop=90, beats=[
    "To check a transformation worked, look at the new scatterplot and its residual plot.",
    "A random scatter of residuals means a line is a good fit. A clear curve means try another one.",
    "Between two choices that both look random, the higher r squared fits better."],
  label="Did it work?", layout="center", els=[
  (0, "up",  head("Check the fit"), None, ""),
  (1, "pen", P("residuals random: good", "pen"), "random scatter", ""),
  (1, "pen", P("residuals curved: try another", "pen"), "clear curve", ""),
  (2, "up",  big('then compare r²'), "higher r squared", ""),]))
SCENES.append(dict(padtop=110, beats=[
    "Now, the mistakes that cost marks.",
    "Mistake one. Leaving the transformation out of the equation. If you squared x, write x squared.",
    "Mistake two. Putting the raw x into the model. When you predict, transform it first.",
    "Mistake three. Forgetting to undo a transformation on y. If the model gives log y, raise ten to that power."],
  label="Mistakes that cost marks", layout="mistakes", els=[
  (0, "up",  MH, None, ""),
  (1, "pen", wrong('y = 5 + 2x'), "Leaving the transformation", ""),
  (1, "pen", right('y = 5 + 2x²'), "write x squared", ""),
  (2, "pen", wrong('x = 6 gives 5 + 2(6)'), "Putting the raw", ""),
  (2, "pen", right('5 + 2(6²) = 77'), "transform it first", ""),
  (3, "pen", wrong('log y = 2 so y = 2'), "Forgetting to undo", ""),
  (3, "pen", right('y = 10² = 100'), "raise ten", ""),]))
SCENES.append(dict(padtop=0, beats=[
    "Here's an exam style question. When x is one, two, four, five and eight, y is forty three, twenty three, thirteen, eleven and eight. Part a. Apply a reciprocal transformation to x. Part b. Write the equation of the line. Part c. Predict y when x is ten.",
    "Pause the video and have a go first.",
    "Welcome back. Part a. One over x gives one, zero point five, zero point two five, zero point two, and zero point one two five.",
    "Part b. When one over x goes from zero point five to one, y goes from twenty three to forty three. So the slope is twenty divided by zero point five, which is forty.",
    "Forty three minus forty is three, so y equals three plus forty over x.",
    "Part c. Put in ten. Three plus four is seven."],
  label="Exam-style question", pause=1, els=[
  (0, "up",  q('x: 1, 2, 4, 5, 8 &nbsp; y: 43, 23, 13, 11, 8. (a) Apply 1/x. (b) Find the line. (c) Predict y when x = 10.'), None, ""),
  (2, "up",  table([["1/x", "1", "0.5", "0.25", "0.2", "0.125"], ["y", "43", "23", "13", "11", "8"]], head=False), "One over x gives", ""),
  (3, "pen", L(1, "slope = (43 − 23) ÷ (1 − 0.5) = 40", "wl s"), "So the slope", ""),
  (4, "pen", L(2, "y = 3 + " + hl("40 ÷ x"), "wl s"), "three plus forty", ""),
  (5, "stamp", ans('x = 10: y = 7'), "Put in ten", ""),]))
SCENES.append(dict(padtop=150, beats=[
    "So, look at the bend, pick from the circle, fit the line, and check the residuals. And keep the transformation in your equation.",
    NEXT],
  label="Summary", layout="center", els=[
  (0, "up",  '<div class="srow"><span class="eq">1</span><span class="sm">look at the bend</span></div>', "look at the bend", ""),
  (0, "up",  '<div class="srow"><span class="eq pn">2</span><span class="sm">transform one axis and fit a line</span></div>', "pick from the circle", ""),
  (0, "up",  '<div class="srow"><span class="eq mr">3</span><span class="sm">check the residuals</span></div>', "check the residuals", ""),
  (1, "stamp", tag('Practice makes it stick'), None, ""),]))

YT = dict(
    title="Data Transformations: Turn Curves into Straight Lines",
    hook="How to straighten a curved scatterplot with squared, log and reciprocal transformations, choose one with the circle of transformations, and use the new model to predict.",
    chapters=["A curve, not a line", "What a transformation is", "The circle of transformations", "Squaring x",
              "Using a log", "Checking the fit", "Common mistakes that cost marks", "Exam-style question", "Summary"],
    covered=["Squared, log and reciprocal transformations", "The circle of transformations",
             "Writing the transformed model", "Predicting and checking residuals"],
    assumes="fitting a least squares line",
    problems=[(3, "Apply a squared transformation and write the model."),
              (7, "Apply a reciprocal transformation, find the line and predict.")],
    tags=["data transformations", "circle of transformations", "linearisation", "log transformation",
          "reciprocal transformation", "residual plot", "VCE general maths data analysis", "statistics"],
    hashtags=["maths", "statistics", "generalmaths"],
)
THUMB = dict(title_a="STRAIGHTEN ", title_b="DATA", pen="x² · log x · 1/x",
             head="CURVE TO <span class=\"hlwrap\">LINE<b></b></span>", stamp_big="x²", stamp_small="try it")
SHORTS = [dict(title="Turn a curve into a straight line", scenes=[0, 3],
               caption_hook="Can a curve become a straight line?")]
