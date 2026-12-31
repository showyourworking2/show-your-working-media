"""Mean, variance and median of a continuous random variable (PRB12)."""
from math import sin, cos, pi, log, log2, exp, sqrt
from lib import graph, argand, circ, bell, TICK, CROSS, hl, strike, frac, num

ID = "PRB12"
TITLE = "Continuous random variables"
FOOTER = "Probability"
def L(n, t, c="wl"): return '<div class="%s">' % c + num(n) + '<span class="pen">' + t + '</span></div>'
def P(t, c="pen huge"): return '<div class="%s">%s</div>' % (c, t)
def mono(t, c="mono"): return '<div class="%s">%s</div>' % (c, t)
def res(t, c="res"): return '<div class="%s">' % c + TICK + '<span class="sm">' + t + '</span></div>'
def bad(t): return '<div class="mrow"><div class="wrong">' + CROSS + '<span class="pen">' + strike(t) + '</span></div></div>'
def good(t): return '<div class="mrow"><div class="right">' + TICK + '<span class="pen">' + t + '</span></div></div>'
def srow(a, b, c=""): return '<div class="srow"><span class="eq %s">%s</span><span class="sm">%s</span></div>' % (c, a, b)
def exam(t): return '<div class="qbox"><span class="tag small">Exam-style</span><span class="qtext">%s</span></div>' % t
def card(eq, g, cap, c=""): return '<div class="card"><div class="eq %s">%s</div>%s<div class="pen sm2">%s</div></div>' % (c, eq, g, cap)
SIGN = "And if you want more practice questions like these, the Show Your Working study guide for your course is linked below. See you in the next one."


def pw(b, p): return b + "<sup>" + p + "</sup>"
def cv(f, a, b, n=120): return [(a + (b - a) * i / n, f(a + (b - a) * i / n)) for i in range(n + 1)]
def I(a, b): return "∫<sub>" + a + "</sub><sup>" + b + "</sup> "
SCENES = []
SCENES.append(dict(padtop=0, label="The hook", beats=[
  "You throw a dart at a round board, one unit in radius. It always hits the board, and every spot is equally likely.",
  "On average, how far from the centre does it land? Most people say half way. It feels obvious.",
  "It's not half. It's further out than that. And finding out why shows you how to get the mean of any continuous random variable."],
  right=argand("g0", 620, 620, (-1.15, 1.15), (-1.15, 1.15), curves=[(circ(0, 0, 1), "ink"), ([(0, 0), (0.6, 0.45)], "maroon")], dashed=[(circ(0, 0, 0.5), "blue")], points=[(0, 0), (0.6, 0.45)], labels=[(0.36, 0.12, "R", "middle"), (0, -0.62, "half way", "middle")], axes=("", "")).replace('class="axis"', 'class="axis" style="display:none"'), right_beat=0, right_at="It always hits", els=[
  (0, "up", mono("Probability · continuous"), None, ""),
  (1, "up", '<div class="mid">Average distance?</div>', "On average", ""),
  (1, "pen", '<div class="pen big2 gap">' + strike("1/2") + '</div>', "half way", ""),
  (2, "stamp", '<div class="tag gap">Further out than half</div>', "further out than", ""),]))
SCENES.append(dict(padtop=40, label="The idea", beats=[
  "For a discrete random variable, the mean is the sum of each value times its probability.",
  "For a continuous one, f of x is a probability density function, or pdf. The sum turns into an integral. So E of X is the integral of x times f of x, over the whole domain.",
  "The variance works the same way as before. Find E of X squared, by integrating x squared times f of x. Then subtract the mean squared. The standard deviation is the square root of that.",
  "The median is different. It's the value m with half the area on its left. So integrate f of x from the bottom of the domain up to m, and put it equal to a half.",
  "Any percentile works the same way. For the ninetieth percentile, use zero point nine."], els=[
  (0, "up", '<div class="sm">Discrete: E(X) = Σ x p(x)</div>', "the mean is", ""),
  (1, "pen", L(1, "E(X) = μ = " + "∫ x f(x) dx", "wl s"), "So E of X is", ""),
  (2, "pen", L(2, "Var(X) = " + "∫ x² f(x) dx" + " − μ²", "wl s"), "Find E of X squared", ""),
  (3, "pen", L(3, "median m: &nbsp;" + I("a", "m") + "f(x) dx = 0.5", "wl s"), "So integrate f", ""),
  (4, "up", res("90th percentile: use 0.9"), "For the ninetieth", ""),]))
SCENES.append(dict(padtop=30, label="Example 1 · mean and variance", beats=[
  "Example one. f of x equals three over thirty two, times x, times four minus x, for x from zero to four. Find the mean and the standard deviation.",
  "The graph is symmetrical about x equals two. So the mean is two, with no integration at all. Always look for that first.",
  "Now E of X squared. x squared times f of x is three over thirty two, times four x cubed minus x to the four.",
  "Integrate. x to the four, minus x to the five over five, from zero to four. That's two hundred and fifty six, minus two hundred and four point eight. Fifty one point two.",
  "Times three over thirty two is four point eight.",
  "Subtract the mean squared. Four point eight minus four is zero point eight. The standard deviation is root zero point eight, about zero point eight nine."],
  right=graph("g2", 460, 380, (-0.5, 4.5), (-0.06, 0.45), [(lambda x: 3 / 32 * x * (4 - x) if 0 <= x <= 4 else None, "blue")], points=[(2, 0.375)], labels=[(4, "4"), (2, "2")]), right_beat=1, right_at="The graph is", els=[
  (0, "pen", '<div class="pen">f(x) = (3/32) x(4 − x), &nbsp;0 ≤ x ≤ 4</div>', "f of x equals", ""),
  (1, "pen", L(1, "symmetrical ⇒ μ = 2", "wl s"), "So the mean is two", ""),
  (2, "pen", L(2, "E(X²) = (3/32) " + I("0", "4") + "(4x³ − x⁴) dx", "wl s"), "x squared times f", ""),
  (3, "pen", L(3, "= (3/32)[x⁴ − x⁵/5]<sub>0</sub><sup>4</sup> = (3/32)(51.2)", "wl s"), "x to the four, minus", ""),
  (4, "pen", '<div class="wl s"><span class="pen">= 4.8</span></div>', "is four point eight", ""),
  (5, "up", res("Var = 4.8 − 2² = <b>0.8</b>, &nbsp;σ ≈ <b>0.89</b>"), "Four point eight minus", ""),]))
SCENES.append(dict(padtop=50, label="Example 2 · median and percentile", beats=[
  "Example two. f of x equals x over eight, for x from zero to four. Find the median, and the ninetieth percentile.",
  "The area from zero to m is the integral of x over eight. That's m squared over sixteen.",
  "Put it equal to a half. m squared is eight. m has to be positive, so m is two root two, about two point eight three.",
  "For the ninetieth percentile, put it equal to zero point nine. x squared is fourteen point four, so x is about three point seven nine.",
  "Check they're both inside the domain, between zero and four. They are."],
  right=argand("g3", 560, 420, (-0.4, 4.6), (-0.6, 3), curves=[([(0, 0), (4, 2.5)], "blue"), ([(4, 2.5), (4, 0)], "blue")], polys=[[(0, 0), (2.828, 0), (2.828, 1.7675)]], labels=[(2.828, -0.45, "m", "middle"), (4, -0.45, "4", "middle"), (1.95, 0.3, "0.5", "middle")], axes=("x", "")), right_beat=1, right_at="The area from", els=[
  (0, "pen", '<div class="pen">f(x) = x/8, &nbsp;0 ≤ x ≤ 4</div>', "f of x equals", ""),
  (1, "pen", L(1, I("0", "m") + "(x/8) dx = m²/16", "wl s"), "That's m squared", ""),
  (2, "pen", L(2, "m²/16 = 0.5 ⇒ m² = 8", "wl s"), "m squared is eight", ""),
  (2, "up", res("median m = 2√2 ≈ <b>2.83</b>"), "so m is two", ""),
  (3, "up", res("90%: x²/16 = 0.9 ⇒ x ≈ <b>3.79</b>"), "x squared is fourteen", ""),]))
SCENES.append(dict(padtop=60, label="Example 3 · scaling and shifting", beats=[
  "Example three. X is the number of hours a repair job takes, with the pdf from example one. So the mean is two, and the variance is zero point eight.",
  "The cost is C, equals fifty X plus thirty. Fifty dollars an hour, plus a thirty dollar call out fee. Find the mean and standard deviation of the cost.",
  "For the mean, just put it through the rule. Fifty times two, plus thirty. One hundred and thirty dollars.",
  "For the variance, the plus thirty does nothing. It moves every value, but it doesn't spread them out. And the fifty gets squared.",
  "Two thousand five hundred times zero point eight is two thousand. The square root is about forty four dollars seventy two."], els=[
  (0, "up", '<div class="sm">E(X) = 2, &nbsp;Var(X) = 0.8</div>', "So the mean is two", ""),
  (1, "pen", '<div class="pen big2">C = 50X + 30</div>', "equals fifty X", ""),
  (2, "pen", L(1, "E(aX + b) = aE(X) + b: &nbsp;50 × 2 + 30 = " + hl("$130"), "wl s"), "Fifty times two", ""),
  (3, "pen", L(2, "Var(aX + b) = a² Var(X)"), "And the fifty", ""),
  (4, "up", res("Var(C) = 2500 × 0.8 = 2000, &nbsp;σ ≈ <b>$44.72</b>"), "Two thousand five", ""),]))
SCENES.append(dict(padtop=40, label="Back to the hook", beats=[
  "Back to the dart. R is the distance from the centre, from zero to one.",
  "The chance of landing within r of the centre is the area of the small circle, over the area of the board. That's r squared.",
  "Differentiate that to get the pdf. f of r is two r. Big distances are more likely, because there's more board out there.",
  "Now the mean. Integrate r times two r, from zero to one. That's two r cubed over three.",
  "Two thirds. So on average, the dart lands two thirds of the way out, not half way.",
  "And the median? r squared equals a half, so r is about zero point seven one. Half the darts land further out than that."], els=[
  (1, "pen", L(1, "P(R ≤ r) = πr²/π = r²"), "The chance of", ""),
  (2, "pen", L(2, "f(r) = 2r, &nbsp;0 ≤ r ≤ 1"), "f of r is", ""),
  (3, "pen", L(3, "E(R) = " + I("0", "1") + "r × 2r dr = [2r³/3]<sub>0</sub><sup>1</sup>"), "Integrate r times", ""),
  (4, "up", res("mean = <b>2/3</b>"), "Two thirds. So", ""),
  (5, "up", res("median: r² = 0.5 ⇒ r ≈ <b>0.71</b>"), "r squared equals", ""),]))
SCENES.append(dict(padtop=80, label="Mistakes that cost marks", layout="mistakes", beats=[
  "Now, the mistakes that cost marks.",
  "Mistake one. Using the middle of the domain as the median. For f of x equals x over eight, students say the median is two.",
  "That only works if the graph's symmetrical. This one has more of its area on the right. You need half the area, and that's two point eight three.",
  "Mistake two. Stopping at E of X squared. In example one, students write the variance as four point eight.",
  "You still have to subtract the mean squared. Four point eight minus four is zero point eight."], els=[
  (0, "up", '<div class="mid mr">Mistakes that cost marks</div>', None, ""),
  (1, "up", '<div class="mono gap" style="text-transform:none">MISTAKE 1 · f(x) = x/8 on [0, 4]</div>', None, ""),
  (1, "pen", bad("median = 2"), "students say", ""),
  (2, "pen", good("m²/16 = 0.5 ⇒ m ≈ 2.83"), "You need half", ""),
  (3, "up", '<div class="mono gap" style="text-transform:none">MISTAKE 2 · E(X²) = 4.8, μ = 2</div>', None, ""),
  (3, "pen", bad("Var(X) = 4.8"), "students write", ""),
  (4, "pen", good("Var(X) = 4.8 − 2² = 0.8"), "Four point eight minus", ""),]))
SCENES.append(dict(padtop=0, label="Exam-style question", pause=1, beats=[
  "Here's an exam style question. f of x equals one over x, for x from one to e, and zero everywhere else. Part a. Show that f is a probability density function. Part b. Find the exact mean, and the variance to three decimal places. Part c. Find the exact median.",
  "Pause the video and have a go first.",
  "Welcome back. Part a. One over x is positive on that interval. And the integral is log e minus log one, which is one. You need to say both.",
  "Part b. x times one over x is just one. Integrate one, from one to e. The mean is e minus one.",
  "x squared times one over x is x. Integrate, and you get e squared minus one, over two.",
  "Subtract the mean squared, using the exact value. The variance is about zero point two four two.",
  "Part c. The integral from one to m is log m. Put it equal to a half. m is e to the half, which is root e. About one point six five."], els=[
  (0, "up", exam("f(x) = 1/x for 1 ≤ x ≤ e, and 0 elsewhere. (a) Show that f is a pdf. (b) Find the exact mean, and the variance to 3 decimal places. (c) Find the exact median."), None, ""),
  (2, "up", res("(a) f(x) ≥ 0 and " + I("1", "e") + "(1/x) dx = ln e − ln 1 = 1", "res s"), "And the integral is", ""),
  (3, "up", res("(b) E(X) = " + I("1", "e") + "1 dx = e − 1", "res s"), "The mean is e", ""),
  (4, "pen", L(1, "E(X²) = " + I("1", "e") + "x dx = (e² − 1)/2", "wl s"), "Integrate, and you", ""),
  (5, "up", res("Var(X) = (e² − 1)/2 − (e − 1)² ≈ 0.242", "res s"), "Subtract the mean", ""),
  (6, "up", res("(c) " + I("1", "m") + "(1/x) dx = ln m = 0.5 ⇒ m = √e", "res s"), "Put it equal", ""),]))
SCENES.append(dict(padtop=130, label="Summary", layout="center", beats=[
  "So, for the mean, integrate x times f. For the variance, integrate x squared times f, and subtract the mean squared. For the median, find where the area reaches a half. And look for symmetry first.",
  "Next up is the normal distribution.",
  SIGN], els=[
  (0, "up", '<div class="mid">' + hl("E(X) = ∫ x f(x) dx") + '</div>', None, ""),
  (0, "up", srow("Var(X)", "E(X²) − μ²"), "For the variance", ""),
  (0, "up", srow("median", "area = 0.5", "pn"), "For the median", ""),
  (0, "up", srow("symmetry", "gives the mean for free", "mr"), "And look for", ""),
  (1, "stamp", '<div class="tag gap">Next up: The normal distribution →</div>', None, ""),]))

YT = dict(title="Mean, Variance and Median of a PDF in 3 Integrals",
    hook="How to find the mean, variance, standard deviation, median and percentiles of a continuous random variable from its pdf, with worked examples and an exam question.",
    chapters=["The average dart throw", "The formulas", "Example 1: mean and variance", "Example 2: median and percentile", "Example 3: scaling and shifting", "Back to the dart",
              "Common mistakes that cost marks", "Exam-style question", "Summary"],
    covered=["The mean of a continuous random variable", "Variance and standard deviation by integration", "Median and percentiles from a pdf", "E(aX + b) and Var(aX + b)", "Using symmetry to save time"],
    assumes="definite integrals and what a pdf is",
    problems=[(0, "A dart is equally likely to land anywhere on a round board of radius 1. What is its average distance from the centre?"), (2, "f(x) = (3/32)x(4 − x) on [0, 4]. Find the mean and standard deviation."),
              (3, "f(x) = x/8 on [0, 4]. Find the median and the 90th percentile."), (7, "f(x) = 1/x on [1, e]. Show it is a pdf, and find the mean, variance and median.")],
    tags=["continuous random variables", "probability density function", "mean of a pdf", "variance of a pdf", "median of a pdf", "percentiles", "expected value", "maths methods", "maths advanced"],
    hashtags=["maths", "probability", "mathsmethods"])
THUMB = dict(title_a="PDF", title_b="MEAN & MEDIAN", pen="E(X) = ∫ x f(x) dx",
    head='AVERAGE<br><span class="strike">HALF WAY?<b></b></span>', stamp_big="2/3", stamp_small="of the way")
SHORTS = [dict(title="Average dart distance: it's NOT half way", scenes=[0, 5], caption_hook="Everyone says half. It's further out.")]
