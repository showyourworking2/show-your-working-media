"""Straight-line graphs: gradient, intercepts and y = mx + c (ALG03)."""
import math
from lib import graph, TICK, CROSS, hl, strike, frac, num


def tgraph(gid, w, h, xr, yr, fns, points=(), xs=(), ys=(), tags=()):
    """graph() plus light unit gridlines, numbered axis marks (xs, ys) and point labels (x, y, text, anchor, dx, dy)."""
    (a, b), (c, d) = xr, yr
    X = lambda x: 30 + (x - a) / (b - a) * (w - 60)
    Y = lambda y: h - 30 - (y - c) / (d - c) * (h - 60)
    base = graph(gid, w, h, xr, yr, fns, points=points)
    grid, txt = [], []
    for i in range(math.ceil(a), math.floor(b) + 1):
        grid.append(f'<line x1="{X(i):.1f}" y1="{Y(c):.1f}" x2="{X(i):.1f}" y2="{Y(d):.1f}" stroke="#DAD6C8" stroke-width="2"/>')
    for i in range(math.ceil(c), math.floor(d) + 1):
        grid.append(f'<line x1="{X(a):.1f}" y1="{Y(i):.1f}" x2="{X(b):.1f}" y2="{Y(i):.1f}" stroke="#DAD6C8" stroke-width="2"/>')
    f = lambda v: f"{v}".replace("-", "−")
    for v in xs: txt.append(f'<text x="{X(v):.1f}" y="{Y(0)+30:.1f}" class="glab" text-anchor="middle">{f(v)}</text>')
    for v in ys: txt.append(f'<text x="{X(0)-20:.1f}" y="{Y(v)+8:.1f}" class="glab" text-anchor="end">{f(v)}</text>')
    for (px, py, s, anc, dx, dy) in tags:
        txt.append(f'<text x="{X(px)+dx:.1f}" y="{Y(py)+dy:.1f}" class="glab pop" text-anchor="{anc}" style="fill:#161616">{s}</text>')
    i = base.index('class="gbox"/>') + len('class="gbox"/>')
    return base[:i] + "".join(grid) + base[i:].replace("</svg>", "".join(txt) + "</svg>")


ID = "ALG03"
TITLE = "Straight-line graphs"
FOOTER = "Algebra & linear"

SCENES = []
SCENES.append(dict(padtop=140, beats=[
    "Quick question. What's the gradient of the line two x plus three y equals twelve?",
    "If you said two, you've just made one of the most common mistakes with straight lines. The number in front of x is not always the gradient.",
    "By the end of this video you'll find a gradient from two points, from a graph or from an equation, and sketch any line using its intercepts."],
  label="The hook", layout="center", els=[
  (0, "up",  '<div class="mono">Straight lines · quick question</div>', None, ""),
  (0, "pen", '<div class="pen huge">2x + 3y = 12</div>', "two x plus three y", ""),
  (0, "up",  '<div class="mid">What\'s the gradient?</div>', "equals twelve", ""),
  (1, "stamp", '<div class="tag">It\'s not 2.</div>', "If you said two", ""),
  (2, "up",  '<div class="big gap">' + hl('y = mx + c') + '</div>', "find a gradient", ""),]))

SCENES.append(dict(padtop=90, beats=[
    "Every line that isn't vertical can be written as y equals m x plus c. Two numbers tell you everything.",
    "m is the gradient. It tells you how much y changes each time x goes up by one. We work it out as rise over run.",
    "c is the y intercept. That's where the line crosses the y axis, when x is zero.",
    "Take y equals two x plus one. It starts at one on the y axis. Then for every one step across, it goes up two.",
    "Some courses write the same thing as y equals a plus b x. Then b is the gradient, and a is the intercept. When y is on its own, the number multiplying x is always the gradient."],
  label="The idea: y = mx + c", right=tgraph("g1", 620, 560, (-2.5, 3.5), (-3, 7), [(lambda x: 2*x + 1, "ink")], points=[(0, 1), (1, 3)], xs=(1, 2, 3), ys=(1, 3, 5)), right_beat=3, right_at="Take y equals", els=[
  (0, "up",  '<div class="big">y = mx + c</div>', "y equals m x", ""),
  (1, "pen", '<div class="wl"><span class="pen">m = gradient = ' + frac('rise', 'run') + '</span></div>', "m is the gradient", ""),
  (2, "pen", '<div class="wl"><span class="pen">c = y-intercept (x = 0)</span></div>', "c is the y intercept", ""),
  (3, "pen", '<div class="wl"><span class="pen">y = 2x + 1: start at 1,</span></div>', "Take y equals", ""),
  (3, "pen", '<div class="wl"><span class="pen">then 1 across, ' + hl('2 up') + '</span></div>', "for every one step", ""),
  (4, "up",  '<div class="sm gap">Same line: y = a + bx (b is the gradient)</div>', "Some courses", ""),]))

SCENES.append(dict(padtop=70, beats=[
    "Before you calculate anything, look at which way the line goes.",
    "Reading from left to right, if the line goes up, the gradient is positive.",
    "If it goes down, the gradient is negative.",
    "If it's flat, the rise is zero, so the gradient is zero.",
    "And a vertical line, like x equals three, has a run of zero. You can't divide by zero, so its gradient is undefined."],
  label="Which way does it go?", layout="cards", els=[
  (0, "up",  '<div class="mid">Read it left to right</div>', None, ""),
  (1, "card", '<div class="card"><div class="eq">m &gt; 0</div>' + graph("g2", 470, 330, (-4, 4), (-4, 4), [(lambda x: x + 1, "ink")]) + '<div class="pen sm2">goes up</div></div>', None, ""),
  (2, "card", '<div class="card"><div class="eq mr">m &lt; 0</div>' + graph("g3", 470, 330, (-4, 4), (-4, 4), [(lambda x: -x + 1, "maroon")]) + '<div class="pen sm2 mr">goes down</div></div>', None, ""),
  (3, "card", '<div class="card"><div class="eq pn">m = 0</div>' + graph("g4", 470, 330, (-4, 4), (-4, 4), [(lambda x: 2, "blue")]) + '<div class="pen sm2">flat: y = c</div></div>', None, ""),
  (4, "up",  '<div class="sm">Vertical line, like x = 3: gradient is ' + hl('undefined') + '</div>', "a vertical line", ""),]))

SCENES.append(dict(padtop=60, beats=[
    "Example one. Find the gradient of the line through negative two, seven, and four, negative five.",
    "Gradient is the change in y over the change in x. That's y two minus y one, over x two minus x one.",
    "Put the numbers in, with brackets around the negatives. Negative five minus seven, over four minus negative two.",
    "The top is negative twelve. On the bottom, four minus negative two is four plus two, which is six.",
    "Negative twelve over six is negative two. The line goes down two for every one across, and that matches the picture."],
  label="Example 1", right=tgraph("g5", 600, 540, (-4, 6), (-7, 9), [(lambda x: -2*x + 3, "maroon")], points=[(-2, 7), (4, -5)], tags=[(-2, 7, "(−2, 7)", "start", 18, 0), (4, -5, "(4, −5)", "end", -20, 14)]), right_beat=4, right_at="The line goes down", els=[
  (0, "up",  '<div class="mono">Example 1 · gradient from two points</div>', None, ""),
  (0, "pen", '<div class="pen big2">(−2, 7) and (4, −5)</div>', "through negative two", ""),
  (1, "pen", '<div class="wl">' + num(1) + '<span class="pen">m = ' + frac('y₂ − y₁', 'x₂ − x₁') + '</span></div>', "the change in y", ""),
  (2, "pen", '<div class="wl">' + num(2) + '<span class="pen">m = ' + frac('−5 − 7', '4 − (−2)') + '</span></div>', "Negative five minus seven", ""),
  (3, "pen", '<div class="wl">' + num(3) + '<span class="pen">= −12 ÷ 6</span></div>', "The top is", ""),
  (4, "stamp", '<div class="answer">' + hl('m = −2') + '</div>', "Negative twelve over six", ""),]))

SCENES.append(dict(padtop=100, beats=[
    "Example two. This time you're given the graph, and you want its equation.",
    "Start where the line crosses the y axis. That's negative one, so c is negative one.",
    "Now find another point you can read exactly. This line goes through three, one.",
    "From zero, negative one, to three, one, the run is three and the rise is two. So the gradient is two thirds.",
    "Put them together. y equals two thirds x minus one.",
    "Check it with the point three, one. Two thirds of three is two, minus one is one. It works."],
  label="Example 2", right=tgraph("g6", 620, 540, (-2.5, 5.5), (-4, 4), [(lambda x: 2*x/3 - 1, "blue")], points=[(0, -1), (3, 1)], xs=(1, 2, 3, 4, 5), ys=(-3, -2, -1, 1, 2, 3)), right_beat=0, right_at="given the graph", els=[
  (0, "up",  '<div class="mono">Example 2 · equation from a graph</div>', None, ""),
  (1, "pen", '<div class="wl">' + num(1) + '<span class="pen">crosses y-axis at −1: c = −1</span></div>', "crosses the y axis", ""),
  (2, "pen", '<div class="wl">' + num(2) + '<span class="pen">(0, −1) to (3, 1)</span></div>', "This line goes through", ""),
  (3, "pen", '<div class="wl">' + num(3) + '<span class="pen">m = ' + frac('rise', 'run') + ' = ' + frac('2', '3') + '</span></div>', "the run is three", ""),
  (4, "stamp", '<div class="answer">' + hl('y = ' + frac('2', '3') + 'x − 1') + '</div>', "y equals two thirds", ""),
  (5, "up",  '<div class="sm">check x = 3: 2 − 1 = 1</div>', "Check it", ""),]))

SCENES.append(dict(padtop=90, beats=[
    "Example three. Sketch three x minus four y equals twenty four. When a line looks like this, the intercepts are the fastest way.",
    "For the y intercept, let x be zero. Negative four y equals twenty four, so y is negative six.",
    "For the x intercept, let y be zero. Three x equals twenty four, so x is eight.",
    "Mark both points, rule a straight line through them, and label them. That's your sketch.",
    "On a graphics calculator, you usually need y on its own first. Subtract three x, then divide every term by negative four. That's y equals three quarters x minus six. Then set the window so you can see both negative six and eight."],
  label="Example 3", right=tgraph("g7", 620, 540, (-3, 11), (-9, 4), [(lambda x: 3*x/4 - 6, "ink")], points=[(0, -6), (8, 0)], tags=[(0, -6, "−6", "end", -20, 0), (8, 0, "8", "start", 8, 38)]), right_beat=3, right_at="Mark both points", els=[
  (0, "up",  '<div class="mono">Example 3 · sketch using intercepts</div>', None, ""),
  (0, "pen", '<div class="pen big2">3x − 4y = 24</div>', "three x minus four y", ""),
  (1, "pen", '<div class="wl">' + num(1) + '<span class="pen">x = 0: −4y = 24 → y = ' + hl('−6') + '</span></div>', "let x be zero", ""),
  (2, "pen", '<div class="wl">' + num(2) + '<span class="pen">y = 0: 3x = 24 → x = ' + hl('8') + '</span></div>', "let y be zero", ""),
  (3, "pen", '<div class="wl">' + num(3) + '<span class="pen">plot (0, −6), (8, 0), rule</span></div>', "Mark both points", ""),
  (4, "up",  '<div class="wl"><span class="num ghost"></span><span class="sm">Calculator: −4y = −3x + 24 → y = ' + frac('3', '4') + 'x − 6</span></div>', "Subtract three x", ""),]))

SCENES.append(dict(padtop=100, beats=[
    "Back to the opening question. Two x plus three y equals twelve. You can only read off the gradient when y is on its own.",
    "Subtract two x from both sides. Three y equals negative two x plus twelve.",
    "Now divide every term by three. y equals negative two thirds x, plus four.",
    "So the gradient is negative two thirds, not two. And you get the y intercept for free. It's four."],
  label="Back to the hook", right=tgraph("g8", 600, 520, (-2, 8), (-2, 6), [(lambda x: -2*x/3 + 4, "maroon")], points=[(0, 4), (6, 0)], tags=[(0, 4, "4", "end", -20, 16), (6, 0, "6", "end", -8, 38)]), right_beat=3, right_at="So the gradient is", els=[
  (0, "up",  '<div class="mono">Back to the hook · get y on its own</div>', None, ""),
  (0, "pen", '<div class="pen big2">2x + 3y = 12</div>', "Two x plus three y", ""),
  (1, "pen", '<div class="wl">' + num(1) + '<span class="pen">− 2x: 3y = −2x + 12</span></div>', "Subtract two x", ""),
  (2, "pen", '<div class="wl">' + num(2) + '<span class="pen">÷ 3: y = −' + frac('2', '3') + 'x + 4</span></div>', "divide every term", ""),
  (3, "stamp", '<div class="answer">' + hl('m = −' + frac('2', '3')) + '</div>', "So the gradient is", ""),]))

SCENES.append(dict(padtop=120, beats=[
    "Now, the mistakes that cost marks.",
    "Mistake one. Putting the gradient upside down. For the points one, two, and three, eight, students write two over six, and get one third.",
    "It's rise over run, so the change in y goes on top. Six over two is three.",
    "Mistake two. Mixing up the intercepts. For y equals two x minus six, students say the x intercept is negative six.",
    "Negative six is the y intercept. For the x intercept, let y be zero. Two x equals six, so x is three."],
  label="Mistakes that cost marks", layout="mistakes", els=[
  (0, "up",  '<div class="mid mr">Mistakes that cost marks</div>', None, ""),
  (1, "up",  '<div class="mono gap">Mistake 1 · gradient of (1, 2) to (3, 8)</div>', None, ""),
  (1, "pen", '<div class="mrow"><div class="wrong">' + CROSS + '<span class="pen">' + strike('run ÷ rise = 2 ÷ 6 = 1/3') + '</span></div></div>', "two over six", ""),
  (2, "pen", '<div class="mrow"><div class="right">' + TICK + '<span class="pen">rise ÷ run = 6 ÷ 2 = 3</span></div></div>', "rise over run", ""),
  (3, "up",  '<div class="mono gap">Mistake 2 · x-intercept of y = 2x − 6</div>', None, ""),
  (3, "pen", '<div class="mrow"><div class="wrong">' + CROSS + '<span class="pen">' + strike('x-intercept = −6') + '</span></div></div>', "the x intercept is negative six", ""),
  (4, "pen", '<div class="mrow"><div class="right">' + TICK + '<span class="pen">y = 0: 2x = 6 → x = 3</span></div></div>', "let y be zero", ""),]))

SCENES.append(dict(padtop=40, beats=[
    "Here's an exam style question to finish. A line passes through zero, six, and four, negative two. Find its equation, find where it crosses the x axis, and decide whether the point ten, negative fourteen is on the line.",
    "Pause the video and have a go first.",
    "Welcome back. Gradient first. Negative two minus six, over four minus zero. That's negative eight over four, which is negative two.",
    "The point zero, six is on the y axis, so c is six. The equation is y equals negative two x plus six.",
    "For the x intercept, let y be zero. Two x equals six, so x is three. It crosses at three, zero.",
    "To test the last point, substitute x equals ten. Negative twenty plus six is negative fourteen. That matches, so yes, the point is on the line."],
  label="Exam-style question", right=tgraph("g9", 520, 450, (-2, 6), (-4, 8), [(lambda x: -2*x + 6, "ink")], points=[(0, 6), (4, -2), (3, 0)], tags=[(0, 6, "6", "end", -20, 16), (3, 0, "3", "end", -10, 38), (4, -2, "(4, −2)", "start", 18, 6)]), right_beat=4, right_at="It crosses at", pause=1, els=[
  (0, "up",  '<div class="qbox"><span class="tag small">Exam-style</span><span class="qtext">A line passes through (0, 6) and (4, −2). Find its equation and its x-intercept. Is (10, −14) on the line?</span></div>', None, ""),
  (2, "pen", '<div class="wl s">' + num(1) + '<span class="pen">m = ' + frac('−2 − 6', '4 − 0') + ' = ' + frac('−8', '4') + ' = −2</span></div>', "Negative two minus six", ""),
  (3, "pen", '<div class="wl s">' + num(2) + '<span class="pen">c = 6 → ' + hl('y = −2x + 6') + '</span></div>', "so c is six", ""),
  (4, "pen", '<div class="wl s">' + num(3) + '<span class="pen">y = 0: 2x = 6 → ' + hl('(3, 0)') + '</span></div>', "let y be zero", ""),
  (5, "pen", '<div class="wl s">' + num(4) + '<span class="pen">x = 10: −20 + 6 = −14</span></div>', "substitute x equals ten", ""),
  (5, "up",  '<div class="res s">' + TICK + '<span class="sm">Yes, (10, −14) is on the line</span></div>', "That matches", ""),]))

SCENES.append(dict(padtop=170, beats=[
    "Here's the whole topic in one line. Get y on its own, then m is the gradient and c is the y intercept. Gradient is rise over run. For the intercepts, let the other variable be zero.",
    "Next in the playlist is linear models, where the gradient and the intercept start to mean real things, like a cost per kilometre and a fixed fee.",
    "And if you want more practice questions like these, the Show Your Working study guide for your course is linked below. See you in the next one."],
  label="Summary", layout="center", els=[
  (0, "up",  '<div class="big">' + hl('y = mx + c') + '</div>', "Get y on its own", ""),
  (0, "up",  '<div class="srow"><span class="eq">gradient</span><span class="sm">rise over run</span></div>', "rise over run", ""),
  (0, "up",  '<div class="srow"><span class="eq pn">y-intercept</span><span class="sm">let x = 0</span></div>', "For the intercepts", ""),
  (0, "up",  '<div class="srow"><span class="eq mr">x-intercept</span><span class="sm">let y = 0</span></div>', "let the other variable", ""),
  (1, "stamp", '<div class="tag gap">Next up: Linear models in context →</div>', None, ""),]))

# --- packaging -------------------------------------------------------------
YT = dict(
    title="Straight-Line Graphs: Find the Gradient 3 Ways (y = mx + c)",
    hook="How to find the gradient of a line from two points, a graph or an equation, and how to sketch a straight line using its x-intercept and y-intercept. y = mx + c explained, with worked examples and an exam-style question.",
    chapters=["What's the gradient of 2x + 3y = 12?", "The idea: y = mx + c", "Positive, negative, zero and undefined gradients",
              "Example 1: gradient from two points", "Example 2: equation from a graph", "Example 3: sketching with intercepts",
              "Back to the hook: get y on its own", "Common mistakes that cost marks", "Exam-style question", "Summary"],
    covered=["What m and c mean in y = mx + c (or y = a + bx)",
             "Finding the gradient from two points, a graph and an equation",
             "Finding the x-intercept and y-intercept",
             "Sketching a line by hand, plus a graphics calculator tip",
             "Checking whether a point is on a line"],
    assumes="plotting points and solving simple linear equations",
    problems=[(0, "What is the gradient of 2x + 3y = 12?"),
              (3, "Find the gradient of the line through (−2, 7) and (4, −5)."),
              (4, "A line passes through (0, −1) and (3, 1). Find its equation."),
              (5, "Sketch 3x − 4y = 24, showing both intercepts."),
              (8, "A line passes through (0, 6) and (4, −2). Find its equation and x-intercept. Is (10, −14) on the line?")],
    tags=["straight line graphs", "gradient of a line", "y = mx + c", "y intercept", "x intercept", "rise over run",
          "gradient from two points", "sketching linear graphs", "linear equations and graphs", "general maths"],
    hashtags=["maths", "algebra", "lineargraphs"],
)
THUMB = dict(title_a="STRAIGHT", title_b="LINES", pen="2x + 3y = 12",
             head="<span class=\"strike\">m = 2<b></b></span> <span class=\"hlwrap\">NOPE<b></b></span>",
             stamp_big="m = ?", stamp_small="gradient")
SHORTS = [dict(title="The gradient of 2x + 3y = 12 is NOT 2", scenes=[0, 6],
               caption_hook="The gradient isn't 2. Here's why.")]
