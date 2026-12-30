"""Rational functions and reciprocal graphs (SFG02)."""
from lib import graph, TICK, CROSS, hl, strike, frac, num

def L(n, t, c="wl"): return '<div class="%s">' % c + num(n) + '<span class="pen">' + t + '</span></div>'
def mono(t, c=""): return '<div class="mono %s">%s</div>' % (c, t)
def bad(t): return '<div class="mrow"><div class="wrong">' + CROSS + '<span class="pen" style="font-size:52px">' + strike(t) + '</span></div></div>'
def good(t): return '<div class="mrow"><div class="right">' + TICK + '<span class="pen" style="font-size:52px">' + t + '</span></div></div>'
def srow(a, b, c=""): return '<div class="srow"><span class="eq %s">%s</span><span class="sm">%s</span></div>' % (c, a, b)
def res(t, c="res"): return '<div class="%s">' % c + TICK + '<span class="sm">' + t + '</span></div>'
def fin(t): return '<div class="res s">' + TICK + '<span class="pen" style="font-size:50px">' + t + '</span></div>'
SIGN = "And if you want more practice questions like these, the Show Your Working study guide for your course is linked below. See you in the next one."

ID = "SFG02"
TITLE = "Rational functions & reciprocal graphs"
FOOTER = "Functions & algebra"

def agraph(gid, w, h, xr, yr, fns, va=(), asy=(), tags=(), **k):
    """graph() plus dashed asymptotes: vertical at x = va, others from asy = [(fn, x0, x1)]; tags = [(x, y, text)]."""
    Y = lambda y: h - 30 - (y - yr[0]) / (yr[1] - yr[0]) * (h - 60)
    X = lambda x: 30 + (x - xr[0]) / (xr[1] - xr[0]) * (w - 60)
    s = "".join(f'<line x1="{X(v):.1f}" y1="30" x2="{X(v):.1f}" y2="{h-30}" style="stroke:#7A1F3D;stroke-width:4;stroke-dasharray:14 12"/>' for v in va)
    s += "".join(f'<line x1="{X(a):.1f}" y1="{Y(f(a)):.1f}" x2="{X(b):.1f}" y2="{Y(f(b)):.1f}" style="stroke:#7A1F3D;stroke-width:4;stroke-dasharray:14 12"/>' for f, a, b in asy)
    s += "".join(f'<text x="{X(a):.1f}" y="{Y(b):.1f}" class="glab pop">{t}</text>' for a, b, t in tags)
    return graph(gid, w, h, xr, yr, fns, **k).replace("</svg>", s + "</svg>")

SCENES = []
SCENES.append(dict(padtop=130, beats=[
  "Sketch y equals one over x squared minus four. No calculator.",
  "Most students start plotting points. It takes ages, and you still miss the shape.",
  "You only need the graph on the bottom. Flip it, and the whole sketch falls out in about four steps."],
  label="The hook", layout="center", els=[
  (0, "up", mono("Specialist · sketching"), None, ""),
  (0, "pen", '<div class="pen huge">y = ' + frac("1", "x² − 4") + '</div>', "one over", ""),
  (1, "up", '<div class="mid"><span class="strike">Plot points<i></i></span></div>', "plotting points", ""),
  (2, "stamp", '<div class="tag gap">Flip the bottom.</div>', "Flip it", ""),]))
SCENES.append(dict(padtop=110, beats=[
  "Here's how flipping works. Take any graph, y equals f of x, and think about one over it.",
  "Where f is zero, you'd be dividing by zero. So the reciprocal has a vertical asymptote there.",
  "Where f is huge, one over it is tiny. So the reciprocal heads towards the x axis.",
  "Where f is one or negative one, nothing changes. Those points stay put.",
  "The sign never changes. And, as long as f isn't zero there, a minimum of f turns into a maximum of one over f."],
  label="The idea", right=agraph("g0", 600, 560, (-3, 5), (-4, 4), [(lambda x: x - 1, "ink"), (lambda x: 1/(x-1) if abs(x-1) > 1e-9 else None, "blue")], va=(1,), points=[(2, 1), (0, -1)], tags=[(2.7, 3.2, "f(x)"), (3.6, 0.7, "1/f(x)")]), right_beat=1, right_at="vertical asymptote", els=[
  (0, "up", mono("From f(x) to 1/f(x)"), None, ""),
  (1, "pen", L(1, 'f = 0 ⇒ vertical asymptote'), "vertical asymptote", ""),
  (2, "pen", L(2, 'f huge ⇒ 1/f close to 0'), "is tiny", ""),
  (3, "pen", L(3, 'f = 1 or −1 ⇒ stays put'), "stay put", ""),
  (4, "pen", L(4, 'same sign, min ↔ max'), "sign never", ""),]))
SCENES.append(dict(padtop=90, beats=[
  "So let's sketch it. The bottom is x squared minus four. A parabola, with zeros at negative two and two.",
  "Zeros become vertical asymptotes. x equals negative two, and x equals two.",
  "The parabola's lowest point is at zero, negative four. Flip it, and you get a highest point at zero, negative one quarter.",
  "Between the asymptotes, the parabola is negative, so our graph is below the axis. Outside them, it's positive, so it's above.",
  "And far out, the parabola is huge, so our graph flattens onto y equals zero. That's the whole sketch!"],
  label="Example 1 · reciprocal", right=agraph("g1", 640, 620, (-5, 5), (-3, 3), [(lambda x: 1/(x*x-4) if abs(abs(x)-2) > 1e-9 else None, "blue")], va=(-2, 2), points=[(0, -0.25)], labels=[(-2, "−2"), (2, "2")]), right_beat=3, right_at="Between the asymptotes", els=[
  (0, "up", '<div class="pen">y = ' + frac("1", "x² − 4") + '</div>', None, ""),
  (1, "pen", L(1, 'zeros ⇒ asymptotes ' + hl('x = ±2'), "wl s"), "vertical asymptotes", ""),
  (2, "pen", L(2, 'min (0, −4) ⇒ max (0, −¼)', "wl s"), "Flip it", ""),
  (3, "pen", L(3, 'negative inside, positive outside', "wl s"), "is negative", ""),
  (4, "pen", L(4, 'far out: y → 0', "wl s"), "flattens", ""),]))
SCENES.append(dict(padtop=40, beats=[
  "Now a fraction with x on the top as well. y equals two x plus one, over x minus one.",
  "Rewrite the top using the bottom. Two x plus one is two lots of x minus one, plus three.",
  "So y equals two, plus three over x minus one. That's a hyperbola you already know, moved.",
  "The bottom is zero at one, so x equals one is a vertical asymptote. As x gets huge, the fraction dies away, so y equals two is a horizontal asymptote.",
  "For the intercepts, x equals zero gives y equals negative one. And the top is zero when x is negative one half."],
  label="Example 2 · linear over linear", right=agraph("g2", 600, 600, (-6, 8), (-6, 10), [(lambda x: 2 + 3/(x-1) if abs(x-1) > 1e-9 else None, "blue")], va=(1,), asy=[(lambda x: 2, -6, 8)], tags=[(1.3, -5.6, "x = 1"), (5.4, 1.1, "y = 2")], points=[(0, -1), (-0.5, 0)]), right_beat=3, right_at="The bottom is zero", els=[
  (0, "pen", L(1, 'y = ' + frac("2x + 1", "x − 1"), "wl s"), "two x plus one", ""),
  (1, "pen", L(2, '= ' + frac("2(x − 1) + 3", "x − 1"), "wl s"), "two lots", ""),
  (2, "pen", L(3, '= 2 + ' + frac("3", "x − 1"), "wl s"), "three over", ""),
  (3, "pen", L(4, 'asymptotes: ' + hl('x = 1, y = 2'), "wl s"), "y equals two", ""),
  (4, "pen", L(5, 'intercepts: (0, −1), (−½, 0)', "wl s"), "For the intercepts", ""),]))
SCENES.append(dict(padtop=40, beats=[
  "What if the top has a higher degree? y equals x squared minus two x plus two, over x minus one.",
  "Same trick. The top is x minus one, all squared, plus one.",
  "Divide, and y equals x minus one, plus one over x minus one.",
  "Far out, the fraction dies away again. But this time what's left is a sloping line. y equals x minus one is an oblique asymptote.",
  "There's still a vertical asymptote at x equals one. On the right, one over x minus one is positive, so the graph sits above the line. On the left it's negative, so it's below.",
  "The y intercept is negative two. And the top is never zero, so there's no x intercept."],
  label="Example 3 · oblique asymptote", right=agraph("g3", 600, 600, (-4, 6), (-6, 6), [(lambda x: x - 1 + 1/(x-1) if abs(x-1) > 1e-9 else None, "blue")], va=(1,), asy=[(lambda x: x - 1, -4, 6)], tags=[(1.3, -5.6, "x = 1"), (3.0, 0.9, "y = x − 1"), (0.1, -1.4, "−2")], points=[(0, -2)]), right_beat=3, right_at="Far out", els=[
  (0, "pen", L(1, 'y = ' + frac("x² − 2x + 2", "x − 1"), "wl s"), "x squared minus", ""),
  (1, "pen", L(2, '= ' + frac("(x − 1)² + 1", "x − 1"), "wl s"), "all squared", ""),
  (2, "pen", L(3, '= x − 1 + ' + frac("1", "x − 1"), "wl s"), "y equals x", ""),
  (3, "pen", L(4, 'oblique: ' + hl('y = x − 1'), "wl s"), "oblique asymptote", ""),
  (4, "pen", L(5, 'vertical: x = 1', "wl s"), "still a vertical", ""),
  (5, "pen", L(6, 'y intercept (0, −2), no x intercept', "wl s"), "y intercept", ""),]))
SCENES.append(dict(padtop=0, beats=[
  "Now, the mistakes that cost marks.",
  "Mistake one. Calling every zero of the bottom an asymptote. Look at x minus two, over x squared minus four.",
  "The bottom is x minus two, times x plus two. So the x minus two cancels, leaving one over x plus two. At x equals two there's only a hole. The one vertical asymptote is x equals negative two.",
  "Mistake two. Saying a graph can never cross a horizontal asymptote.",
  "It can. y equals x over x squared plus one goes straight through the origin, and y equals zero is its asymptote. A horizontal asymptote only describes what happens far out."],
  label="Mistakes that cost marks", layout="mistakes", els=[
  (0, "up", '<div class="mid mr">Mistakes that cost marks</div>', None, ""),
  (1, "up", mono("Mistake 1 · holes", "gap"), None, ""),
  (1, "pen", bad(frac("x − 2", "x² − 4") + ' : asymptote at x = 2'), "x minus two, over", ""),
  (2, "pen", good(frac('x − 2', '(x − 2)(x + 2)') + ' : hole at x = 2'), "only a hole", ""),
  (3, "up", mono("Mistake 2 · crossing", "gap"), None, ""),
  (3, "pen", bad('never crosses y = 0'), "never cross", ""),
  (4, "pen", good('y = ' + frac("x", "x² + 1") + ' crosses at (0, 0)'), "straight through", ""),]))
SCENES.append(dict(padtop=0, beats=[
  "Here's an exam style question. Sketch y equals two x squared minus eight, over x squared minus one, showing all asymptotes and intercepts.",
  "Pause the video and have a go first.",
  "Welcome back. Vertical asymptotes first. The bottom is zero at x equals one and negative one, and the top isn't zero there.",
  "The degrees are equal, so divide the leading coefficients. Two over one. The horizontal asymptote is y equals two.",
  "The top is zero when x squared is four, so the x intercepts are negative two and two.",
  "At x equals zero, negative eight over negative one is eight. So the y intercept is eight.",
  "Divide, and y equals two, minus six over x squared minus one. Outside, we're taking away something positive, so the graph is under two. In the middle, x squared minus one is negative, so it's above two, and lowest at x equals zero.",
  "Now join it up. The middle piece is a cup sitting on eight. The outside pieces cross the x axis at two and negative two. Moving outwards, they climb, and level off just under y equals two."],
  label="Exam-style question", pause=1, right=agraph("g4", 600, 500, (-6, 6), (-10, 16), [(lambda x: (2*x*x-8)/(x*x-1) if abs(abs(x)-1) > 1e-9 else None, "blue")], va=(-1, 1), asy=[(lambda x: 2, -6, 6)], tags=[(1.6, -9.4, "x = 1"), (-3.6, -9.4, "x = −1"), (3.9, 3.0, "y = 2"), (0.15, 6.2, "8"), (2.2, -1.9, "2"), (-3.0, -1.9, "−2")], points=[(-2, 0), (2, 0), (0, 8)]), right_beat=7, right_at="Now join it up", els=[
  (0, "up", '<div class="qbox"><span class="tag small">Exam-style</span><span class="qtext">Sketch y = (2x² − 8)/(x² − 1), showing asymptotes and intercepts.</span></div>', None, ""),
  (2, "pen", L(1, 'x² − 1 = 0 ⇒ ' + hl('x = ±1'), "wl s"), "The bottom", ""),
  (3, "pen", L(2, 'equal degrees ⇒ ' + hl('y = 2'), "wl s"), "The horizontal", ""),
  (4, "pen", L(3, '2x² − 8 = 0 ⇒ (±2, 0)', "wl s"), "x intercepts", ""),
  (5, "pen", L(4, 'x = 0 ⇒ (0, 8)', "wl s"), "is eight", ""),
  (6, "pen", L(5, 'y = 2 − ' + frac("6", "x² − 1"), "wl s"), "minus six", ""),
  (7, "up", res("Middle: a cup on 8. Outside: just under y = 2", "res s"), "The outside", ""),]))
SCENES.append(dict(padtop=100, beats=[
  "So, for any rational function. Zeros of the bottom give vertical asymptotes, unless they cancel. Divide to find what's left far out. Then add the intercepts, and join it up.",
  "Next up is graphs with absolute values, where part of the graph folds over.",
  SIGN],
  label="Summary", layout="center", els=[
  (0, "up", srow("Bottom = 0", "vertical asymptote (or a hole)"), "Zeros of", ""),
  (0, "up", srow("Divide", "horizontal or oblique asymptote", "pn"), "Divide to", ""),
  (0, "up", srow("Intercepts", "then join it up", "mr"), "Then add", ""),
  (1, "stamp", '<div class="tag gap">Next up: Absolute value graphs →</div>', None, ""),]))

YT = dict(title="Rational Functions: Sketch 1/f(x) in 4 Steps",
  hook="How to sketch reciprocal graphs y = 1/f(x) and rational functions: vertical, horizontal and oblique asymptotes, holes and intercepts, without plotting points.",
  chapters=["Sketch this without plotting", "How 1/f(x) works", "Example 1: reciprocal of a parabola", "Example 2: linear over linear", "Example 3: oblique asymptote",
            "Common mistakes that cost marks", "Exam-style sketch", "Summary"],
  covered=["Turning the graph of f(x) into 1/f(x)", "Vertical, horizontal and oblique asymptotes", "Rewriting a rational function by dividing", "Holes from cancelled factors", "A full exam-style sketch"],
  assumes="sketching parabolas and basic hyperbolas",
  problems=[(2, "Sketch y = 1/(x² − 4)."), (3, "Find the asymptotes and intercepts of y = (2x + 1)/(x − 1)."), (4, "Find the asymptotes of y = (x² − 2x + 2)/(x − 1)."),
            (6, "Sketch y = (2x² − 8)/(x² − 1), showing asymptotes and intercepts.")],
  tags=["rational functions", "reciprocal graphs", "graph of 1/f(x)", "asymptotes", "oblique asymptote", "horizontal asymptote", "sketching rational functions", "specialist maths", "maths extension 1"],
  hashtags=["maths", "graphs", "asymptotes"])
THUMB = dict(title_a="RECIPROCAL ", title_b="GRAPHS", pen="y = 1/(x² − 4)", head='DON\'T <span class="strike">PLOT<b></b></span><br><span class="hlwrap">FLIP IT<b></b></span>', stamp_big="1/f", stamp_small="4 steps")
SHORTS = [dict(title="Sketch 1/(x² − 4) without plotting points #maths", scenes=[0, 2], caption_hook="Don't plot points. Flip the bottom.")]
