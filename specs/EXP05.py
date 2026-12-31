"""Logarithmic graphs and the inverse of the exponential (EXP05)."""
from math import sin, cos, pi, log, log2, exp, sqrt
from lib import graph, argand, circ, TICK, CROSS, hl, strike, frac, num

ID = "EXP05"
TITLE = "Logarithmic graphs"
FOOTER = "Exponentials & logs"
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
def cv(f, a, b, n=160):
    """Curve points, packed closer together near a (the asymptote end)."""
    return [(a + (b - a) * (i / n) ** 3, f(a + (b - a) * (i / n) ** 3)) for i in range(n + 1)]

SCENES = []
SCENES.append(dict(padtop=110, label="The hook", layout="center", beats=[
  "Draw the graph of y equals log base two of x, with one centimetre for each unit. How far to the right do you have to go before the graph is twenty centimetres high?",
  "A metre? Ten metres?",
  "About ten and a half kilometres. Log graphs climb unbelievably slowly. And once you see where they come from, you can sketch one in under a minute."], els=[
  (0, "up", mono("Functions · log graphs"), None, ""),
  (0, "pen", P("y = log₂ x"), "log base two of x", ""),
  (0, "up", '<div class="mid gap">20 cm high. How far right?</div>', "How far to the", ""),
  (2, "stamp", '<div class="tag gap">10.5 km</div>', "About ten and", ""),]))
SCENES.append(dict(padtop=60, label="Where the graph comes from", beats=[
  "A log undoes an exponential. If y equals log base two of x, then two to the y equals x. It's two to the x, with x and y swapped.",
  "So they're inverse functions. Swapping x and y reflects a graph in the line y equals x.",
  "Two to the x goes through zero, one and one, two. Swap them. The log goes through one, zero and two, one.",
  "Two to the x has a horizontal asymptote, y equals zero. Swap it, and the log has a vertical asymptote, x equals zero.",
  "The domain and range swap too. You can only put positive numbers into a log, but you can get any real number out."],
  right=argand("g1", 580, 580, (-3.4, 5.4), (-3.4, 5.4), curves=[([(-3.4 + i * 5.8 / 100, 2 ** (-3.4 + i * 5.8 / 100)) for i in range(101)], "ink"), (cv(log2, 0.1, 5.4), "blue")], dashed=[([(-3, -3), (5, 5)], "maroon")],
      points=[(0, 1), (1, 2), (1, 0), (2, 1)], labels=[(-3.2, 1.2, "2 to the x", "start"), (3.4, 1.2, "log₂ x", "start"), (4.6, 4.1, "y = x", "start")], axes=("x", "y")), right_beat=1, right_at="reflects a graph", els=[
  (0, "pen", L(1, "y = log₂ x ⇔ " + pw("2", "y") + " = x"), "If y equals log", ""),
  (1, "pen", L(2, "inverses: reflect in y = x"), "So they're inverse", ""),
  (2, "pen", L(3, "through (1, 0) and (2, 1)"), "The log goes", ""),
  (3, "pen", L(4, "asymptote " + hl("x = 0")), "the log has a", ""),
  (4, "up", res("domain x &gt; 0, &nbsp;range: all real y"), "You can only", ""),]))
SCENES.append(dict(padtop=80, label="Transformations", beats=[
  "The general version is y equals a, log base b of x minus h, plus k. We'll keep the base bigger than one.",
  "h moves it sideways, and it takes the asymptote with it. So the asymptote is x equals h.",
  "A quick way to find it. Put the inside of the log equal to zero. And the domain is wherever the inside is positive.",
  "k moves it up or down. a stretches it vertically. A negative a flips it upside down.",
  "So sketch it in three steps. The asymptote. The x intercept, where y is zero. And the y intercept, if zero is in the domain."], els=[
  (0, "pen", P("y = a log<sub>b</sub>(x − h) + k", "pen big2"), "y equals a", ""),
  (1, "pen", L(1, "asymptote " + hl("x = h")), "So the asymptote", ""),
  (2, "pen", L(2, "inside = 0: asymptote<br>inside &gt; 0: domain"), "Put the inside", ""),
  (3, "pen", L(3, "k: up or down, &nbsp;a: stretch or flip"), "k moves it", ""),
  (4, "up", res("asymptote, x-intercept, y-intercept"), "The asymptote. The", ""),]))
SCENES.append(dict(padtop=60, label="Example 1 · sketch it", beats=[
  "Example one. Sketch y equals log base two of x plus four, all inside the log, minus one.",
  "Put the inside equal to zero. x plus four is zero, so the asymptote is x equals negative four. The domain is x greater than negative four.",
  "x intercept. Put y equals zero. The log has to be one, so x plus four is two to the one. x is negative two.",
  "y intercept. Put x equals zero. Log base two of four is two. Two minus one is one.",
  "Draw the asymptote dashed. Start right next to it, way down low, go through both intercepts, and keep climbing, slower and slower."],
  right=argand("g2", 600, 480, (-5.4, 5.4), (-4.4, 3.4), curves=[(cv(lambda x: log2(x + 4) - 1, -3.9, 5.2), "blue")], dashed=[([(-4, -4.4), (-4, 3.4)], "maroon")], points=[(-2, 0), (0, 1)],
      labels=[(-1.9, -0.8, "−2", "start"), (0.25, 0.55, "1", "start"), (-3.8, 2.9, "x = −4", "start")], axes=("x", "y")), right_beat=4, right_at="Start right next", els=[
  (0, "pen", '<div class="pen big2">y = log₂(x + 4) − 1</div>', "y equals log", ""),
  (1, "pen", L(1, "asymptote x = −4, &nbsp;domain x &gt; −4", "wl s"), "x plus four is zero", ""),
  (2, "pen", L(2, "log₂(x + 4) = 1 ⇒ x + 4 = 2 ⇒ x = −2", "wl s"), "The log has", ""),
  (3, "pen", L(3, "x = 0: &nbsp;y = log₂ 4 − 1 = 1", "wl s"), "Log base two of four", ""),
  (4, "up", res("intercepts (−2, 0) and (0, 1)"), "go through both", ""),]))
SCENES.append(dict(padtop=60, label="Example 2 · facing the other way", beats=[
  "Example two. Sketch y equals log base two of four minus x.",
  "Inside equals zero when x is four. So the asymptote is x equals four.",
  "Inside is positive when x is less than four. So the whole graph is on the left of the asymptote. That negative x has flipped it sideways.",
  "x intercept. The log is zero when the inside is one. Four minus x is one, so x is three.",
  "y intercept. Log base two of four is two.",
  "So it climbs slowly to the left, and dives down next to x equals four."],
  right=argand("g3", 600, 500, (-5.2, 5), (-4, 4.2), curves=[(cv(lambda u: log2(4 - u), 3.93, -5.2), "blue")], dashed=[([(4, -4), (4, 4.2)], "maroon")], points=[(3, 0), (0, 2)],
      labels=[(2.9, -0.7, "3", "end"), (0.25, 2.25, "2", "start"), (3.8, 3.6, "x = 4", "end")], axes=("x", "y")), right_beat=5, right_at="So it climbs", els=[
  (0, "pen", '<div class="pen big2">y = log₂(4 − x)</div>', "y equals log", ""),
  (1, "pen", L(1, "4 − x = 0: &nbsp;asymptote x = 4"), "Inside equals zero", ""),
  (2, "pen", L(2, "4 − x &gt; 0: &nbsp;domain " + hl("x &lt; 4")), "Inside is positive", ""),
  (3, "pen", L(3, "4 − x = 1 ⇒ x = 3"), "Four minus x is one", ""),
  (4, "pen", L(4, "x = 0: &nbsp;y = log₂ 4 = 2"), "Log base two of four", ""),]))
SCENES.append(dict(padtop=70, label="Example 3 · find the inverse", beats=[
  "Example three. f of x equals two to the x minus one, all in the power, plus three. Find the inverse function, and its domain and range.",
  "Write y equals the rule, then swap x and y. x equals two to the y minus one, plus three.",
  "Now get y by itself. Take off the three. x minus three equals two to the y minus one.",
  "Turn it into a log. y minus one equals log base two of x minus three. So y is log base two of x minus three, plus one.",
  "The range of f is y greater than three, so that's the domain of the inverse. x greater than three. And the domain of f is all real numbers, so that's the range of the inverse."], els=[
  (0, "pen", '<div class="pen big2">f(x) = ' + pw("2", "x − 1") + ' + 3</div>', "f of x equals", ""),
  (1, "pen", L(1, "swap: &nbsp;x = " + pw("2", "y − 1") + " + 3"), "x equals two", ""),
  (2, "pen", L(2, "x − 3 = " + pw("2", "y − 1")), "x minus three equals", ""),
  (3, "up", res("f⁻¹(x) = <b>log₂(x − 3) + 1</b>"), "So y is log", ""),
  (4, "up", '<div class="sm gap">domain of f⁻¹: x &gt; 3, &nbsp;range: all real numbers</div>', "so that's the domain", ""),]))
SCENES.append(dict(padtop=80, label="Back to the hook", beats=[
  "Back to y equals log base two of x. We want the height to be twenty.",
  "So log base two of x is twenty. Turn it around. x is two to the twenty.",
  "That's one million, forty eight thousand, five hundred and seventy six. That many centimetres is about ten and a half kilometres.",
  "And to get one more centimetre of height, you'd have to go twice as far. Every time you double x, the log only goes up by one.",
  "But it never levels off. There's no horizontal asymptote. Go far enough, and it gets as high as you like."],
  right=graph("g4", 600, 420, (-1.5, 17), (-3.2, 5.2), [(lambda x: log2(x) if x > 0.11 else None, "blue")], points=[(1, 0), (2, 1), (4, 2), (8, 3), (16, 4)], labels=[(8, "8"), (4, "4"), (15.2, "16")]), right_beat=3, right_at="Every time you", els=[
  (0, "pen", '<div class="pen big2">y = log₂ x = 20</div>', "We want the height", ""),
  (1, "pen", L(1, "x = " + pw("2", "20")), "x is two to", ""),
  (2, "pen", L(2, "= 1 048 576 cm"), "one million", ""),
  (2, "up", res("≈ <b>10.5 km</b>"), "is about ten", ""),
  (3, "up", '<div class="sm gap">Double x ⇒ the log goes up by 1</div>', "Every time you", ""),]))
SCENES.append(dict(padtop=80, label="Mistakes that cost marks", layout="mistakes", beats=[
  "Now, the mistakes that cost marks.",
  "Mistake one. The asymptote on the wrong side. For log base two of x plus four in brackets, students write x equals four.",
  "Put the inside equal to zero. x plus four is zero, so x is negative four. The graph moved left.",
  "Mistake two. Splitting the log of a sum. Students turn that same log into log base two of x, plus log base two of four.",
  "That's the rule for a product, not a sum. You can't split it. Test it with x equals four. Log base two of eight is three. The split version gives two plus two."], els=[
  (0, "up", '<div class="mid mr">Mistakes that cost marks</div>', None, ""),
  (1, "up", '<div class="mono gap" style="text-transform:none">MISTAKE 1 · y = log₂(x + 4)</div>', None, ""),
  (1, "pen", bad("asymptote x = 4"), "students write", ""),
  (2, "pen", good("asymptote x = −4"), "so x is negative", ""),
  (3, "up", '<div class="mono gap" style="text-transform:none">MISTAKE 2 · log₂(x + 4)</div>', None, ""),
  (3, "pen", bad("= log₂ x + log₂ 4"), "Students turn", ""),
  (4, "pen", good("log₂(x + 4) can't be split"), "You can't split", ""),]))
SCENES.append(dict(padtop=0, label="Exam-style question", pause=1, beats=[
  "Here's an exam style question. The graph of y equals a, log base two of x plus b, plus c, has the asymptote x equals negative two. It goes through negative one, three, and two, seven. Part a. Find a, b and c. Part b. Find the exact x intercept, and the y intercept.",
  "Pause the video and have a go first.",
  "Welcome back. The inside is zero at the asymptote. Negative two plus b is zero, so b is two.",
  "Use negative one, three. The inside is one, and log of one is zero. So c is three.",
  "Use two, seven. The inside is four, and log base two of four is two. Two a plus three is seven, so a is two.",
  "Part b. The rule is two, log base two of x plus two, plus three. When x is zero, log base two of two is one. Two plus three is five. The y intercept is five.",
  "When y is zero, two lots of the log is negative three. So the log is negative three over two.",
  "x plus two is two to the negative three over two. So x is two to the negative three over two, minus two. That's about negative one point six five."],
  right=argand("g5", 440, 520, (-4.9, 4.6), (-2.6, 9), curves=[(cv(lambda x: 2 * log2(x + 2) + 3, -1.86, 4.6), "blue")], dashed=[([(-2, -2.6), (-2, 9)], "maroon")], points=[(-1, 3), (2, 7), (0, 5), (2 ** -1.5 - 2, 0)],
      labels=[(0.3, 4.6, "5", "start"), (2.2, 6.5, "(2, 7)", "start"), (0.2, 2.7, "(−1, 3)", "start"), (-2.15, -0.9, "−1.65", "end"), (-2.2, 8.3, "x = −2", "end")], axes=("x", "y")), right_beat=7, right_at="That's about", els=[
  (0, "up", exam("y = a log₂(x + b) + c has asymptote x = −2 and passes through (−1, 3) and (2, 7). (a) Find a, b and c. (b) Find the exact axis intercepts."), None, ""),
  (2, "pen", L(1, "−2 + b = 0 ⇒ " + hl("b = 2"), "wl s"), "Negative two plus b", ""),
  (3, "pen", L(2, "(−1, 3): &nbsp;a × 0 + c = 3 ⇒ " + hl("c = 3"), "wl s"), "The inside is one", ""),
  (4, "pen", L(3, "(2, 7): &nbsp;2a + 3 = 7 ⇒ " + hl("a = 2"), "wl s"), "Two a plus", ""),
  (5, "up", res("(b) y = 2 log₂(x + 2) + 3, &nbsp;y-intercept 5", "res s"), "Two plus three", ""),
  (6, "pen", L(4, "2 log₂(x + 2) = −3 ⇒ log₂(x + 2) = −3/2", "wl s"), "So the log is", ""),
  (7, "up", res("x-intercept: x = " + pw("2", "−3/2") + " − 2 ≈ −1.65", "res s"), "So x is two", ""),]))
SCENES.append(dict(padtop=130, label="Summary", layout="center", beats=[
  "So, a log graph is an exponential reflected in y equals x. Put the inside equal to zero for the asymptote, and keep it positive for the domain. Then find the intercepts, and join them up.",
  "Next up is exponential and log models.",
  SIGN], els=[
  (0, "up", '<div class="mid">' + hl("Inside = 0 gives the asymptote") + '</div>', None, ""),
  (0, "up", srow("log ↔ exp", "reflect in y = x"), "a log graph is", ""),
  (0, "up", srow("inside &gt; 0", "the domain", "pn"), "keep it positive", ""),
  (0, "up", srow("log 1 = 0", "helps with the x-intercept", "mr"), "Then find the", ""),
  (1, "stamp", '<div class="tag gap">Next up: Exponential and log models →</div>', None, ""),]))

YT = dict(title="Log Graphs: Sketch Any Logarithm in 3 Steps",
    hook="How to sketch logarithmic graphs: the asymptote, intercepts, domain and range, transformations, and why log and exponential functions are inverses.",
    chapters=["A graph 20 cm high and 10 km long", "Logs as inverses of exponentials", "Transformations", "Example 1: sketch log₂(x + 4) − 1", "Example 2: sketch log₂(4 − x)", "Example 3: finding an inverse",
              "Back to y = log₂ x", "Common mistakes that cost marks", "Exam-style question", "Summary"],
    covered=["The graph of y = log x and its vertical asymptote", "Log and exponential functions as inverses", "Transformations of log graphs", "Domain, range and intercepts", "Finding the rule of a log graph"],
    assumes="exponential graphs and what a logarithm means",
    problems=[(3, "Sketch y = log₂(x + 4) − 1."), (4, "Sketch y = log₂(4 − x)."), (5, "Find the inverse of f(x) = 2^(x − 1) + 3, with its domain and range."),
              (8, "y = a log₂(x + b) + c has asymptote x = −2 and passes through (−1, 3) and (2, 7). Find a, b and c, and the intercepts.")],
    tags=["log graphs", "logarithmic graphs", "sketching log graphs", "vertical asymptote", "inverse of exponential", "logarithmic functions", "graph transformations", "maths methods", "maths advanced"],
    hashtags=["maths", "logarithms", "mathsmethods"])
THUMB = dict(title_a="LOG", title_b="GRAPHS", pen="y = log₂ x",
    head='HOW FAR<br><span class="hlwrap">ACROSS?<b></b></span>', stamp_big="10.5", stamp_small="km")
SHORTS = [dict(title="This graph is 10 km long and 20 cm high", scenes=[0, 6], caption_hook="How far right before it's 20 cm high?")]
