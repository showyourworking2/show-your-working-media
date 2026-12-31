"""Graphs of |f(x)|, f(|x|) and sums of functions (SFG03)."""
from math import sqrt
from lib import graph, argand, TICK, CROSS, hl, strike, frac, num

ID = "SFG03"
TITLE = "Absolute value graphs"
FOOTER = "Functions & graphs"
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

def I(a, b):
    """Integral sign with limits a (bottom) and b (top)."""
    return ('<span style="display:inline-flex;align-items:center;vertical-align:middle">∫<span style="display:inline-flex;flex-direction:column;'
            'justify-content:space-between;font-size:.6em;line-height:1;height:2.2em;margin:0 .35em 0 .1em"><span>%s</span><span>%s</span></span></span>' % (b, a))
def B(t, a, b):
    """Square brackets with limits."""
    return '[' + t + ']<span style="display:inline-flex;flex-direction:column;justify-content:space-between;vertical-align:middle;font-size:.6em;line-height:1;height:2.2em;margin-left:.1em"><span>%s</span><span>%s</span></span>' % (b, a)

SCENES = []
F = lambda x: x * x - 4 * x + 3
G = lambda x: x * x - 2 * x - 3
TS = [0.215 * (4.75 / 0.215) ** (i / 100) for i in range(101)]
RECIP = [(t, 1 / t) for t in TS]
SUM = [(t, t + 1 / t) for t in TS]

SCENES.append(dict(padtop=110, label="The hook", layout="center", beats=[
  "The absolute value of f of x. And f of the absolute value of x. They look almost the same on the page.",
  "But they're two completely different graphs, and mixing them up is one of the easiest ways to lose marks in this topic.",
  "One of them flips up. The other one mirrors across. By the end of this video you'll never swap them again."], els=[
  (0, "up", mono("Functions · graphs"), None, ""),
  (0, "pen", P("y = |f(x)|"), "The absolute value of f", ""),
  (0, "pen", '<div class="pen huge mr">y = f(|x|)</div>', "f of the absolute", ""),
  (1, "up", '<div class="mid">Same graph?</div>', "completely different", ""),
  (2, "stamp", '<div class="tag gap">Flip up, or mirror across?</div>', "One of them flips", ""),]))
SCENES.append(dict(padtop=70, label="The idea", beats=[
  "The trick is to ask what the absolute value is acting on.",
  "In the absolute value of f of x, it acts on the output, the y value. Negative y values become positive. So anything below the x axis gets reflected up.",
  "In f of the absolute value of x, it acts on the input, the x value. So negative two gives the same answer as positive two.",
  "That means the left side is a copy of the right side. Throw away whatever was on the left, and mirror the right hand side across the y axis.",
  "So outside means up. Inside means across."], els=[
  (0, "up", mono("What is the absolute value acting on?"), None, ""),
  (1, "pen", L(1, "|f(x)|: acts on " + hl("y")), "it acts on the output", ""),
  (1, "up", '<div class="sm">Below the x-axis? Reflect it up.</div>', "gets reflected up", ""),
  (2, "pen", L(2, "f(|x|): acts on " + hl("x")), "it acts on the input", ""),
  (3, "up", '<div class="sm">Keep x ≥ 0, then mirror it in the y-axis.</div>', "mirror the right", ""),
  (4, "up", '<div class="mid gap">Outside: up. Inside: across.</div>', "outside means up", ""),]))
SCENES.append(dict(padtop=40, label="Side by side", layout="cards", beats=[
  "Here they are side by side, starting from the same parabola.",
  "This is f of x. x squared minus four x plus three. It crosses the x axis at one and three, and dips below in between.",
  "The absolute value of f of x. The dip has flipped up. Everything else stays put.",
  "f of the absolute value of x. The right hand side stays, and a mirror copy appears on the left.",
  "Two quick checks. The absolute value of f of x never goes below the x axis. f of the absolute value of x is always symmetrical about the y axis."], els=[
  (0, "up", '<div class="mid">Same f, two graphs</div>', None, ""),
  (1, "card", card("f(x)", graph("c1", 470, 330, (-5, 5), (-2.2, 6), [(F, "ink")], points=[(1, 0), (3, 0)]), "x² − 4x + 3"), None, ""),
  (2, "card", card("|f(x)|", graph("c2", 470, 330, (-5, 5), (-2.2, 6), [(lambda x: abs(F(x)), "blue")], points=[(1, 0), (3, 0)]), "flip up", "pn"), None, ""),
  (3, "card", card("f(|x|)", graph("c3", 470, 330, (-5, 5), (-2.2, 6), [(lambda x: F(abs(x)), "maroon")], points=[(1, 0), (3, 0), (-1, 0), (-3, 0)]), "mirror across", "mr"), None, ""),
  (4, "up", '<div class="sm">|f(x)|: ' + hl("never below the x-axis") + '. &nbsp;f(|x|): ' + hl("symmetrical about the y-axis") + '.</div>', "The absolute value of f", ""),]))
SCENES.append(dict(padtop=70, label="Example 1 · |f(x)|", beats=[
  "Example one. Sketch y equals the absolute value of x squared minus four x plus three.",
  "Sketch the inside first. It factorises to x minus one, times x minus three. So the x intercepts are one and three, and the y intercept is three.",
  "The turning point is halfway, at x equals two. Four minus eight plus three is negative one.",
  "Now flip the part below the axis. The turning point goes from two, negative one, up to two, one. The x intercepts don't move, but they become sharp corners.",
  "The domain is all real x. The range is y greater than or equal to zero."],
  right=graph("g1", 600, 560, (-0.8, 4.8), (-1.6, 5), [(lambda x: F(x) if 1 <= x <= 3 else None, "maroon"), (lambda x: abs(F(x)), "blue")], points=[(1, 0), (3, 0), (2, 1), (0, 3)], labels=[(0.65, "1"), (3, "3")]), right_beat=3, right_at="flip the part", els=[
  (0, "pen", P("y = |x² − 4x + 3|", "pen big2"), "the absolute value", ""),
  (1, "pen", L(1, "(x − 1)(x − 3): x = 1, 3; &nbsp;(0, 3)"), "It factorises", ""),
  (2, "pen", L(2, "turning point (2, −1)"), "The turning point is", ""),
  (3, "pen", L(3, "flip up: " + hl("(2, 1)")), "up to two, one", ""),
  (4, "up", res("domain ℝ, &nbsp;range y ≥ 0"), "The range is", ""),]))
SCENES.append(dict(padtop=70, label="Example 2 · f(|x|)", beats=[
  "Example two. Same f, but now sketch f of the absolute value of x. The absolute value of x, squared, is just x squared. So that's x squared, minus four times the absolute value of x, plus three.",
  "For x greater than or equal to zero, nothing changes. It's the original parabola, starting from zero, three.",
  "Now mirror that in the y axis. So the intercepts are one, three, negative one and negative three.",
  "There are two turning points. Two, negative one, and negative two, negative one. And there's a sharp corner on the y axis at three.",
  "The domain is all real x. But this time the graph does go below the axis, so the range is y greater than or equal to negative one."],
  right=graph("g2", 600, 560, (-4.8, 4.8), (-1.8, 5), [(lambda x: F(x) if x >= 0 else None, "ink"), (lambda x: F(-x) if x <= 0 else None, "maroon")], points=[(1, 0), (3, 0), (-1, 0), (-3, 0), (0, 3), (2, -1), (-2, -1)]), right_beat=2, right_at="mirror that", els=[
  (0, "pen", P("y = x² − 4|x| + 3", "pen big2"), "that's x squared", ""),
  (1, "pen", L(1, "x ≥ 0: same as f(x)"), "nothing changes", ""),
  (2, "pen", L(2, "mirror: x = ±1, ±3"), "So the intercepts", ""),
  (3, "pen", L(3, "turning points (2, −1), (−2, −1)"), "Two, negative one", ""),
  (4, "up", res("domain ℝ, &nbsp;range y ≥ −1"), "so the range", ""),]))
SCENES.append(dict(padtop=50, label="Example 3 · adding graphs", beats=[
  "Example three is a different skill. Adding two graphs. y equals x, plus one over x.",
  "Sketch both pieces, then add the heights. At x equals one, the heights are one and one, so the sum is two. At x equals two, it's two plus a half.",
  "Near zero, one over x is huge, so it takes over. That gives a vertical asymptote at x equals zero.",
  "Far away, one over x is almost nothing, so the graph hugs the line y equals x. That's an oblique asymptote.",
  "For the turning points, differentiate. One minus one over x squared is zero when x is one or negative one. So the lowest point on the right is one, two, and the highest point on the left is negative one, negative two.",
  "For the domain, both pieces have to exist, so x can't be zero. The range is y at most negative two, or y at least two. And to sketch f minus g, you subtract the heights instead."],
  right=argand("g3", 600, 600, (-5, 5), (-5, 5), axes=("x", "y"), dashed=[([(-4.8, -4.8), (4.8, 4.8)], "ink")], curves=[(RECIP, "maroon"), ([(-a, -b) for a, b in RECIP], "maroon"), (SUM, "blue"), ([(-a, -b) for a, b in SUM], "blue")], points=[(1, 2), (-1, -2)],
    labels=[(3.3, 2.55, "y = x", "start"), (3.2, 0.75, "1/x", "start"), (0.75, 4.3, "x + 1/x", "start")]), right_beat=1, right_at="Sketch both pieces", els=[
  (0, "pen", P("y = x + " + frac("1", "x"), "pen big2"), "y equals x", ""),
  (1, "pen", L(1, "add heights: x = 1 → 1 + 1 = 2", "wl s"), "At x equals one", ""),
  (2, "pen", L(2, "asymptote x = 0", "wl s"), "a vertical asymptote", ""),
  (3, "pen", L(3, "asymptote y = x", "wl s"), "the line y equals", ""),
  (4, "pen", L(4, "1 − 1/x² = 0: (1, 2), (−1, −2)", "wl s"), "One minus one", ""),
  (5, "up", res("x ≠ 0; &nbsp;y ≤ −2 or y ≥ 2", "res s"), "The range is", ""),]))
SCENES.append(dict(padtop=100, label="Back to the hook", beats=[
  "So back to the two lookalikes. Let's test them at one x value, using f of x equals x squared minus four x plus three.",
  "Take x equals negative two. f of negative two is four plus eight plus three, which is fifteen.",
  "The absolute value of f of negative two is fifteen as well. It was already positive, so nothing happens.",
  "But f of the absolute value of negative two is f of two. Which is negative one.",
  "Fifteen and negative one. Same x, very different graphs. Outside flips up. Inside mirrors across."],
  right=graph("g4", 560, 560, (-4.6, 4.6), (-2.2, 17), [(lambda x: abs(F(x)), "blue"), (lambda x: F(abs(x)), "maroon")], points=[(-2, 15), (-2, -1)]), right_beat=4, right_at="Fifteen and", els=[
  (0, "up", '<div class="mono" style="text-transform:none">Test x = −2 in f(x) = x² − 4x + 3</div>', None, ""),
  (1, "pen", L(1, "f(−2) = 4 + 8 + 3 = 15"), "f of negative two", ""),
  (2, "pen", L(2, "|f(−2)| = " + hl("15")), "The absolute value of f", ""),
  (3, "pen", L(3, "f(|−2|) = f(2) = " + hl("−1")), "f of the absolute", ""),
  (4, "up", '<div class="mid gap">Outside: up. Inside: across.</div>', "Outside flips", ""),]))
SCENES.append(dict(padtop=80, label="Mistakes that cost marks", layout="mistakes", beats=[
  "Now, the mistakes that cost marks.",
  "Mistake one. For f of the absolute value of x, reflecting the wrong half. Students keep the left side and copy it to the right.",
  "The input is never negative, so the graph only ever uses the right hand side of f. Keep the right, and mirror it to the left.",
  "Mistake two. Domains of sums. For root x plus root four minus x, students only check the first piece.",
  "Both pieces have to exist at once. Root x needs x at least zero. Root four minus x needs x at most four. So the domain is zero to four, inclusive."], els=[
  (0, "up", '<div class="mid mr">Mistakes that cost marks</div>', None, ""),
  (1, "up", mono("Mistake 1 · the wrong half", "mono gap"), None, ""),
  (1, "pen", bad("f(|x|): keep the left side"), "Students keep", ""),
  (2, "pen", good("f(|x|): keep x ≥ 0, mirror it"), "Keep the right", ""),
  (3, "up", '<div class="mono gap">Mistake 2 · domain of <span style="text-transform:none">√x + √(4 − x)</span></div>', None, ""),
  (3, "pen", bad("x ≥ 0"), "only check", ""),
  (4, "pen", good("0 ≤ x ≤ 4"), "So the domain", ""),]))
SCENES.append(dict(padtop=0, label="Exam-style question", pause=1, beats=[
  "Here's an exam style question. f of x is x squared minus two x minus three. Part a. For which values of k does the absolute value of f of x equal k have exactly four solutions? Part b. Solve f of the absolute value of x equals negative three.",
  "Pause the video and have a go first.",
  "Welcome back. Factorise f. x minus three, times x plus one. So the intercepts are negative one and three, and the turning point is at x equals one, where f is negative four.",
  "For part a, flip the dip up. The turning point becomes one, four.",
  "Now slide a horizontal line up the graph. At zero it touches two points. Between zero and four, it cuts the graph four times. At four, three times. Above four, only twice.",
  "So exactly four solutions means k is between zero and four, not including the ends.",
  "For part b, replace x with the absolute value of x. The threes cancel, leaving the absolute value of x, squared, minus two times the absolute value of x, equals zero.",
  "So the absolute value of x is zero or two. That gives three solutions. x equals zero, two and negative two."],
  right=graph("g5", 520, 470, (-3, 5), (-1, 8), [(lambda x: abs(G(x)), "blue"), (lambda x: 2.0, "maroon")], points=[(-1, 0), (3, 0), (1, 4)]), right_beat=3, right_at="flip the dip", els=[
  (0, "up", exam("f(x) = x² − 2x − 3. (a) For which k does |f(x)| = k have exactly 4 solutions? (b) Solve f(|x|) = −3."), None, ""),
  (2, "pen", L(1, "(x − 3)(x + 1), turning point (1, −4)", "wl s"), "x minus three", ""),
  (3, "pen", L(2, "flip up: (1, 4)", "wl s"), "The turning point becomes", ""),
  (5, "up", res("(a) <b>0 &lt; k &lt; 4</b>", "res s"), "k is between", ""),
  (6, "pen", L(3, "|x|² − 2|x| − 3 = −3", "wl s"), "replace x with", ""),
  (7, "pen", L(4, "|x|(|x| − 2) = 0", "wl s"), "So the absolute value", ""),
  (7, "up", res("(b) <b>x = 0, 2, −2</b>", "res s"), "x equals zero", ""),]))
SCENES.append(dict(padtop=130, label="Summary", layout="center", beats=[
  "So, absolute value on the outside flips up anything below the x axis. Absolute value on the inside keeps the right hand side, and mirrors it across. And to add two graphs, add the heights, wherever both of them exist.",
  "Next up is parametric equations.",
  SIGN], els=[
  (0, "up", '<div class="mid">' + hl("Outside: up. Inside: across.") + '</div>', None, ""),
  (0, "up", srow("|f(x)|", "flip up below the x-axis", "pn"), "flips up", ""),
  (0, "up", srow("f(|x|)", "keep x ≥ 0, mirror it", "mr"), "keeps the right", ""),
  (0, "up", srow("f(x) + g(x)", "add the heights"), "add the heights", ""),
  (1, "stamp", '<div class="tag gap">Next up: Parametric equations →</div>', None, ""),]))

YT = dict(title="Graphs of |f(x)| vs f(|x|): 1 Rule to Tell Them Apart",
    hook="How to sketch y = |f(x)| and y = f(|x|) from the graph of f(x), how they differ, and how to sketch sums of functions by adding heights, with domains and ranges.",
    chapters=["Two graphs that look the same", "What the absolute value acts on", "Side by side", "Example 1: sketching |f(x)|", "Example 2: sketching f(|x|)",
              "Example 3: adding two graphs", "The one-point test", "Common mistakes that cost marks", "Exam-style question: number of solutions", "Summary"],
    covered=["Reflecting the part of a graph below the x-axis", "Mirroring the right hand side in the y-axis", "Domain and range of each graph", "Sketching f(x) + g(x) by adding heights",
             "Counting solutions with a horizontal line"],
    assumes="sketching parabolas and absolute value",
    problems=[(3, "Sketch y = |x² − 4x + 3| and state its range."), (4, "Sketch y = x² − 4|x| + 3 and state its range."), (5, "Sketch y = x + 1/x."),
              (8, "If f(x) = x² − 2x − 3, for which k does |f(x)| = k have exactly 4 solutions? Solve f(|x|) = −3.")],
    tags=["graph of |f(x)|", "graph of f(|x|)", "absolute value graphs", "modulus graphs", "graph transformations", "addition of ordinates", "x + 1/x graph",
          "extension 1", "specialist maths", "functions"],
    hashtags=["maths", "graphs", "functions"])
THUMB = dict(title_a="ABS VALUE", title_b="GRAPHS", pen="|f(x)| vs f(|x|)",
    head='FLIP OR<br><span class="hlwrap">MIRROR?<b></b></span>', stamp_big="|x|", stamp_small="in or out")
SHORTS = [dict(title="|f(x)| and f(|x|) are not the same", scenes=[0, 6], caption_hook="Outside flips up. Inside mirrors across.")]
