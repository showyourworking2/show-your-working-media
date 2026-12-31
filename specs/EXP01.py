"""Exponential functions and their graphs (EXP01)."""
from math import sin, cos, pi, log, log2, exp, sqrt
from lib import graph, argand, circ, TICK, CROSS, hl, strike, frac, num

ID = "EXP01"
TITLE = "Exponential graphs"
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

SCENES = []
SCENES.append(dict(padtop=110, label="The hook", layout="center", beats=[
  "A sheet of paper is a tenth of a millimetre thick. Fold it in half, and it's twice as thick. Fold it again, and it's four times as thick.",
  "If you could keep going, how many folds would it take to reach the Moon? A million? A thousand?",
  "Forty two. That's what exponential growth does. Let's see what the graph looks like, and how to sketch any version of it."], els=[
  (0, "up", mono("Functions · exponential graphs"), None, ""),
  (0, "pen", P("0.1 mm × 2 × 2 × …"), "it's twice as thick", ""),
  (1, "up", '<div class="mid gap">Folds to reach the Moon?</div>', "how many folds", ""),
  (2, "stamp", '<div class="tag gap">42</div>', "Forty two", ""),]))
SCENES.append(dict(padtop=60, label="The basic graph", beats=[
  "Start with y equals b to the x, where b is positive and isn't one. Take b equals two. That's the blue curve.",
  "When x is zero, y is one. Anything positive to the power of zero is one. So every basic exponential goes through zero, one.",
  "Go right, and it doubles each step. Two, four, eight. Go left, and it halves. A half, a quarter, an eighth.",
  "It gets closer and closer to zero, and never gets there. So the x axis, y equals zero, is a horizontal asymptote.",
  "x can be anything. y is always positive.",
  "If b is between zero and one, like one half, it's the mirror image in the y axis. It goes down instead of up. That's decay."],
  right=graph("g1", 600, 560, (-3.6, 3.6), (-1.2, 8.4), [(lambda x: 2 ** x, "blue"), (lambda x: 0.5 ** x, "maroon")], points=[(0, 1)], labels=[(0, 1.0, "&nbsp;1")]), right_beat=0, right_at="Take b equals", els=[
  (0, "pen", '<div class="pen">y = ' + pw("b", "x") + ', &nbsp;b &gt; 0, b ≠ 1</div>', "y equals b", ""),
  (1, "pen", L(1, "passes through (0, 1)"), "So every basic", ""),
  (3, "pen", L(2, "asymptote: " + hl("y = 0")), "is a horizontal", ""),
  (4, "pen", L(3, "domain: all real x"), "x can be", ""),
  (4, "pen", L(4, "range: y &gt; 0"), "y is always", ""),
  (5, "up", '<div class="sm gap">b &gt; 1: growth (blue) &nbsp;&nbsp; 0 &lt; b &lt; 1: decay (maroon)</div>', "it's the mirror", ""),]))
SCENES.append(dict(padtop=70, label="Transformations", beats=[
  "Now the general version. y equals a, times b to the x minus h, plus k.",
  "k moves it up or down, and it takes the asymptote with it. So the asymptote is y equals k.",
  "h moves it right. x minus three goes right three. x plus three goes left three.",
  "a stretches it away from the asymptote. If a is negative, the graph flips, and sits below the asymptote.",
  "So to sketch one, do three things. Draw the asymptote. Find the y intercept, with x equals zero. Find the x intercept, with y equals zero, if there is one."], els=[
  (0, "pen", P("y = a × " + pw("b", "x − h") + " + k", "pen big2"), "y equals a", ""),
  (1, "pen", L(1, "k: up or down, asymptote " + hl("y = k")), "k moves it", ""),
  (2, "pen", L(2, "h: right (x − h) or left (x + h)"), "h moves it", ""),
  (3, "pen", L(3, "a: stretch, and flip if a &lt; 0"), "a stretches", ""),
  (4, "up", res("asymptote, y-intercept, x-intercept"), "Draw the asymptote", ""),]))
SCENES.append(dict(padtop=60, label="Example 1 · sketch it", beats=[
  "Example one. Sketch y equals three times two to the x, minus six.",
  "Asymptote first. k is negative six, so it's y equals negative six. It'll be a dashed line on the sketch.",
  "y intercept. Put x equals zero. Three times one, minus six, is negative three.",
  "x intercept. Put y equals zero. Three times two to the x is six, so two to the x is two, and x is one.",
  "a is positive and the base is bigger than one, so it rises from the asymptote. Join it up. The range is y greater than negative six."],
  right=argand("g2", 520, 600, (-4, 3), (-7, 5.2), curves=[([(-4 + i * 6 / 100, 3 * 2 ** (-4 + i * 6 / 100) - 6) for i in range(98)], "blue")], dashed=[([(-4, -6), (3, -6)], "maroon")], points=[(0, -3), (1, 0)],
      labels=[(0.3, -3.3, "−3", "start"), (1.2, -0.7, "1", "start"), (3, -5.6, "y = −6", "end")], axes=("x", "y")), right_beat=4, right_at="Join it up", els=[
  (0, "pen", '<div class="pen big2">y = 3 × ' + pw("2", "x") + ' − 6</div>', "y equals three", ""),
  (1, "pen", L(1, "asymptote y = −6"), "so it's y equals", ""),
  (2, "pen", L(2, "x = 0: &nbsp;y = 3 − 6 = −3"), "Three times one", ""),
  (3, "pen", L(3, "y = 0: &nbsp;" + pw("2", "x") + " = 2 ⇒ x = 1"), "Three times two to the x is", ""),
  (4, "up", res("range: y &gt; −6"), "The range is", ""),]))
SCENES.append(dict(padtop=60, label="Example 2 · flipped", beats=[
  "Example two. Sketch y equals four minus two to the x plus one.",
  "The asymptote is y equals four. The minus sign in front of the two flips the graph, so it sits below that line.",
  "Put x equals zero. Four minus two to the one is two. So the y intercept is two.",
  "Put y equals zero. Two to the x plus one is four, which is two squared. So x plus one is two, and x is one.",
  "It starts just under y equals four on the left, and drops faster and faster. The range is y less than four."],
  right=argand("g3", 560, 560, (-5, 3.4), (-4.4, 5.4), curves=[([(-5 + i * 7 / 100, 4 - 2 ** (-4 + i * 7 / 100)) for i in range(101)], "blue")], dashed=[([(-5, 4), (3.4, 4)], "maroon")], points=[(0, 2), (1, 0)],
      labels=[(0.3, 2.2, "2", "start"), (1.3, 0.3, "1", "start"), (3.4, 4.35, "y = 4", "end")], axes=("x", "y")), right_beat=4, right_at="It starts just", els=[
  (0, "pen", '<div class="pen big2">y = 4 − ' + pw("2", "x + 1") + '</div>', "y equals four", ""),
  (1, "pen", L(1, "asymptote y = 4, graph below it"), "The asymptote is", ""),
  (2, "pen", L(2, "x = 0: &nbsp;y = 4 − 2 = 2"), "Four minus two to the one", ""),
  (3, "pen", L(3, pw("2", "x + 1") + " = 4 = 2² ⇒ x = 1"), "Two to the x plus one is", ""),
  (4, "up", res("range: y &lt; 4"), "The range is", ""),]))
SCENES.append(dict(padtop=70, label="Example 3 · find the rule", beats=[
  "Example three goes backwards. A graph has the rule y equals a times b to the x, plus k, with b positive. Its asymptote is y equals one, and it goes through zero, four, and two, thirteen. Find the rule.",
  "The asymptote gives you k straight away. k is one.",
  "Use zero, four. b to the zero is one, so a plus one is four. a is three.",
  "Use two, thirteen. Three b squared plus one is thirteen. So b squared is four. b is positive, so b is two.",
  "The rule is y equals three times two to the x, plus one."], els=[
  (0, "pen", '<div class="pen">y = a × ' + pw("b", "x") + ' + k, &nbsp;b &gt; 0</div>', "y equals a", ""),
  (0, "up", '<div class="sm">asymptote y = 1, through (0, 4) and (2, 13)</div>', "Its asymptote", ""),
  (1, "pen", L(1, "k = 1"), "k is one", ""),
  (2, "pen", L(2, "(0, 4): &nbsp;a + 1 = 4 ⇒ a = 3"), "so a plus one", ""),
  (3, "pen", L(3, "(2, 13): &nbsp;3b² = 12 ⇒ b² = 4 ⇒ b = 2"), "Three b squared", ""),
  (4, "up", res("<b>y = 3 × " + pw("2", "x") + " + 1</b>"), "The rule is", ""),]))
SCENES.append(dict(padtop=80, label="Back to the hook", beats=[
  "Back to the paper. After n folds, the thickness is zero point one, times two to the n, in millimetres.",
  "It's an exponential, with a equal to zero point one, base two, and no shift.",
  "Ten folds is about ten centimetres. Twenty folds is about a hundred metres. It still doesn't look like much.",
  "But it keeps doubling. At forty two folds, it's about four hundred and forty thousand kilometres. The Moon is about three hundred and eighty four thousand.",
  "That's the shape of the graph. Nearly flat, and then suddenly not."],
  right=graph("g4", 540, 480, (-1, 10.6), (-9, 110), [(lambda x: 0.1 * 2 ** x if x >= 0 else None, "blue")], points=[(0, 0.1), (10, 102.4)], labels=[(9.1, "10")], axis="n"), right_beat=4, right_at="Nearly flat", els=[
  (0, "pen", '<div class="pen big2">T = 0.1 × ' + pw("2", "n") + ' mm</div>', "zero point one, times", ""),
  (2, "pen", L(1, "n = 10: &nbsp;about 10 cm"), "Ten folds", ""),
  (2, "pen", L(2, "n = 20: &nbsp;about 105 m"), "Twenty folds", ""),
  (3, "pen", L(3, "n = 42: &nbsp;about " + hl("440 000 km")), "At forty two", ""),
  (3, "up", res("The Moon: about 384 000 km"), "The Moon is", ""),]))
SCENES.append(dict(padtop=80, label="Mistakes that cost marks", layout="mistakes", beats=[
  "Now, the mistakes that cost marks.",
  "Mistake one. Multiplying the front number into the base. Students turn three times two to the x into six to the x.",
  "The power only belongs to the two. Try x equals two. Three times four is twelve. Six squared is thirty six. Leave it alone.",
  "Mistake two. Drawing the asymptote on the x axis every time. For y equals two to the x plus five, with the five outside the power, students leave it at y equals zero.",
  "The whole graph moved up five, so the asymptote did too. It's y equals five. And label it, because it's worth a mark."], els=[
  (0, "up", '<div class="mid mr">Mistakes that cost marks</div>', None, ""),
  (1, "up", '<div class="mono gap" style="text-transform:none">MISTAKE 1 · 3 × ' + pw("2", "x") + '</div>', None, ""),
  (1, "pen", bad("= " + pw("6", "x")), "into six", ""),
  (2, "pen", good("stays as 3 × " + pw("2", "x")), "Leave it alone", ""),
  (3, "up", '<div class="mono gap" style="text-transform:none">MISTAKE 2 · y = ' + pw("2", "x") + ' + 5</div>', None, ""),
  (3, "pen", bad("asymptote y = 0"), "students leave", ""),
  (4, "pen", good("asymptote y = 5"), "It's y equals five", ""),]))
SCENES.append(dict(padtop=0, label="Exam-style question", pause=1, beats=[
  "Here's an exam style question. f of x equals nine times one third to the x, minus one. Part a. Sketch the graph, with the asymptote and intercepts labelled. Part b. For which values of x is f of x positive? Part c. Describe two translations that take y equals one third to the x onto the graph of f.",
  "Pause the video and have a go first.",
  "Welcome back. The asymptote is y equals negative one. When x is zero, y is nine minus one. Eight.",
  "When y is zero, nine times one third to the x is one. So one third to the x is one ninth. That's one third squared, so x is two.",
  "The base is less than one, so it's a decay curve. It comes down through eight, crosses at two, and flattens out above negative one.",
  "Part b. Read it off the sketch. It's above the axis to the left of two. So x is less than two.",
  "Part c. Nine is one third to the negative two. So nine times one third to the x is one third to the x minus two. That's a shift of two to the right. The minus one is a shift of one down."],
  right=argand("g5", 460, 500, (-1.6, 6.4), (-1.8, 10.2), curves=[([(-0.15 + i * 6.5 / 100, 9 * (1 / 3) ** (-0.15 + i * 6.5 / 100) - 1) for i in range(101)], "blue")], dashed=[([(-1.6, -1), (6.4, -1)], "maroon")], points=[(0, 8), (2, 0)],
      labels=[(0.4, 8.1, "8", "start"), (2.1, 0.4, "2", "start"), (6.4, -1.7, "y = −1", "end")], axes=("x", "y")), right_beat=4, right_at="It comes down", els=[
  (0, "up", exam("f(x) = 9 × (1/3)<sup>x</sup> − 1. (a) Sketch y = f(x). (b) When is f(x) &gt; 0? (c) Describe two translations taking y = (1/3)<sup>x</sup> to y = f(x)."), None, ""),
  (2, "pen", L(1, "asymptote y = −1, &nbsp;y-intercept 8", "wl s"), "The asymptote is", ""),
  (3, "pen", L(2, "(1/3)<sup>x</sup> = 1/9 ⇒ x = 2", "wl s"), "one third to the x is one ninth", ""),
  (5, "up", res("(b) x &lt; 2", "res s"), "So x is less", ""),
  (6, "pen", L(3, "9 × (1/3)<sup>x</sup> = (1/3)<sup>x − 2</sup>", "wl s"), "So nine times", ""),
  (6, "up", res("(c) 2 right, 1 down", "res s"), "The minus one is", ""),]))
SCENES.append(dict(padtop=130, label="Summary", layout="center", beats=[
  "So, find the asymptote first, y equals k. Then the y intercept, then the x intercept. A base bigger than one grows, and a base between zero and one decays. A negative in front flips it.",
  "Next up is solving exponential equations.",
  SIGN], els=[
  (0, "up", '<div class="big">' + hl("Asymptote first: y = k") + '</div>', None, ""),
  (0, "up", srow("x = 0", "y-intercept"), "Then the y", ""),
  (0, "up", srow("y = 0", "x-intercept, if there is one", "pn"), "then the x", ""),
  (0, "up", srow("a &lt; 0", "flips below the asymptote", "mr"), "A negative in", ""),
  (1, "stamp", '<div class="tag gap">Next up: Exponential equations →</div>', None, ""),]))

YT = dict(title="Exponential Graphs: Sketch Any One in 3 Steps",
    hook="How to sketch exponential functions of the form y = a × b^(x − h) + k: the asymptote, intercepts, transformations, domain and range, and finding the rule from a graph.",
    chapters=["Folding paper to the Moon", "The basic graph y = b^x", "Transformations", "Example 1: sketch 3 × 2^x − 6", "Example 2: a flipped graph", "Example 3: finding the rule",
              "Back to the paper", "Common mistakes that cost marks", "Exam-style question", "Summary"],
    covered=["The shape of y = b^x for growth and decay", "Horizontal asymptotes, domain and range", "Translations, dilations and reflections", "Finding x and y intercepts", "Finding the rule of an exponential graph"],
    assumes="index laws and basic graph transformations",
    problems=[(3, "Sketch y = 3 × 2^x − 6."), (4, "Sketch y = 4 − 2^(x + 1)."), (5, "y = a × b^x + k has asymptote y = 1 and passes through (0, 4) and (2, 13). Find the rule."),
              (8, "Sketch f(x) = 9 × (1/3)^x − 1, and find where f(x) is positive.")],
    tags=["exponential graphs", "exponential functions", "sketching exponential graphs", "asymptote", "exponential growth and decay", "graph transformations", "maths methods",
          "maths advanced", "functions"],
    hashtags=["maths", "exponentials", "mathsmethods"])
THUMB = dict(title_a="EXPONENTIAL", title_b="GRAPHS", pen="y = 3 × 2ˣ − 6",
    head='FOLD TO<br><span class="hlwrap">THE MOON<b></b></span>', stamp_big="42", stamp_small="folds")
SHORTS = [dict(title="42 folds of paper would reach the Moon", scenes=[0, 6], caption_hook="How many folds to reach the Moon?")]
