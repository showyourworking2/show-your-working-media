"""Linear programming (ALG09)."""
from lib import TICK, CROSS, hl, strike, frac, num, table, plot

ID = "ALG09"
TITLE = "Linear programming"
FOOTER = "Algebra & linear"


def lp(gid, w, h, xr, yr, poly, lines=(), vlines=(), points=(), xt=(), yt=(), tags=()):
    """plot() with a shaded feasible region (polygon in data coordinates) and optional vertical lines."""
    svg = plot(gid, w, h, xr, yr, points=points, lines=lines, xt=xt, yt=yt, xlab="x", ylab="y", tags=tags)
    (a, b), (c, d) = xr, yr
    L, B, T_, R_ = 104, 92, 30, 34
    X = lambda x: L + (x - a) / (b - a) * (w - L - R_)
    Y = lambda y: h - B - (y - c) / (d - c) * (h - B - T_)
    pts = " ".join(f"{X(px):.1f},{Y(py):.1f}" for px, py in poly)
    extra = f'<polygon points="{pts}" fill="#F6D96B" fill-opacity=".45"/>'
    for vx, y0, y1, cls in vlines:
        extra += f'<path d="M{X(vx):.1f},{Y(y0):.1f} L{X(vx):.1f},{Y(y1):.1f}" class="curve {cls} draw" pathLength="1"/>'
    return svg.replace('class="gbox"/>', 'class="gbox"/>' + extra, 1)


SCENES = []
# 0 hook
SCENES.append(dict(padtop=130, beats=["A furniture maker earns forty dollars on every chair and fifty dollars on every table. But there are only so many hours in the workshop.", "Most students say, tables earn more, so just make tables. That gives four hundred dollars a day.", "It's wrong. The best plan earns four hundred and forty, and it's not all tables.", "This is linear programming. By the end of this video you'll find the best plan every time, using one graph and a few corner points."],
  label="The hook", layout="center", els=[
  (0, "up",  '<div class="mono">Exam favourite · linear programming</div>', None, ""),
  (0, "up",  '<div class="mid">Chair: $40 profit &nbsp;·&nbsp; Table: $50 profit</div>', "forty dollars", ""),
  (0, "up",  '<div class="sm">Limited workshop hours</div>', "only so many hours", ""),
  (1, "pen", '<div class="pen huge">' + strike('All tables: $400') + '</div>', "just make tables", ""),
  (2, "stamp", '<div class="tag">Best plan: $440</div>', "four hundred and forty", ""),
  (3, "up",  '<div class="mono gap">One graph · a few corner points</div>', "one graph", ""),]))
# 1 the idea
SCENES.append(dict(padtop=120, beats=["In linear programming, each limit becomes an inequality.", "Say the painting room has sixteen hours a day. A chair takes two hours and a table takes one. With x chairs and y tables, that's two x plus y is less than or equal to sixteen.", "Graph the line two x plus y equals sixteen using its intercepts. When x is zero, y is sixteen. When y is zero, x is eight.", "Which side do we keep? Test the origin. Zero is less than or equal to sixteen, which is true, so we keep the side with the origin.", "And you can't make a negative number of chairs or tables, so x and y are both at least zero. The shaded area is every plan the workshop can actually do. That's called the feasible region."],
  label="The idea", right=lp("g1", 600, 540, (0, 10), (0, 18), [(0, 0), (8, 0), (0, 16)], lines=[(lambda x: 16 - 2*x, "ink", 0, 8)], points=[(8, 0), (0, 16)], xt=[0, 4, 8], yt=[0, 8, 16]), right_beat=4, right_at="The shaded area", els=[
  (0, "up",  '<div class="mono">Each limit → an inequality</div>', None, ""),
  (1, "pen", '<div class="pen big">2x + y ≤ 16</div>', "two x plus y is less", ""),
  (2, "pen", '<div class="wl">' + num(1) + '<span class="pen">Intercepts: (0, 16) and (8, 0)</span></div>', "intercepts", ""),
  (3, "pen", '<div class="wl">' + num(2) + '<span class="pen">Test (0, 0): 0 ≤ 16 ✓ keep that side</span></div>', "Test the origin", ""),
  (4, "pen", '<div class="wl">' + num(3) + '<span class="pen">x ≥ 0,&nbsp; y ≥ 0</span></div>', "at least zero", ""),
  (4, "up",  '<div class="res">' + TICK + '<span class="sm">Shaded = ' + hl('feasible region') + '</span></div>', "feasible region", ""),]))
# 2 the method
SCENES.append(dict(padtop=80, beats=["So here's the whole method, in three steps.", "Step one. Write the constraints as inequalities, and write the objective function. That's the formula for the thing you want to maximise or minimise, like profit or cost.", "Step two. Graph every constraint and shade the feasible region.", "Step three. Find every corner point of the region, and substitute each one into the objective function. The biggest value is the maximum, the smallest is the minimum.", "Why only the corners? Because the objective function is linear, the best value, when there is one, always sits at a corner of the region."],
  label="The method", layout="cards", els=[
  (0, "up",  '<div class="mid">Three steps</div>', None, ""),
  (1, "card", '<div class="card"><div class="eq">1 · Write</div><div class="sm">constraints as inequalities</div><div class="pen sm2">objective: P = …</div></div>', None, ""),
  (2, "card", '<div class="card"><div class="eq pn">2 · Graph</div><div class="sm">every line, test a point</div><div class="pen sm2">shade the feasible region</div></div>', None, ""),
  (3, "card", '<div class="card"><div class="eq">3 · Corners</div><div class="sm">substitute every corner point</div><div class="pen sm2">biggest = max, smallest = min</div></div>', None, ""),
  (4, "up",  '<div class="sm">The best value is always at a ' + hl('corner point') + '.</div>', "always sits at a corner", ""),]))
# 3 example 1
SCENES.append(dict(padtop=110, beats=["Let's try one. Maximise P equals three x plus two y, subject to x plus y is at most six, x is at most four, and x and y are both at least zero.", "The line x plus y equals six goes through six on each axis. x equals four is a vertical line. The origin satisfies both, so shade towards it.", "The corners are zero zero, four zero, zero six, and where x equals four meets x plus y equals six. That's y equals two, so the point four two.", "Now substitute each corner. Zero zero gives zero. Four zero gives twelve. Four two gives twelve plus four, which is sixteen. Zero six gives twelve.", "The biggest is sixteen. So the maximum value of P is sixteen, at x equals four and y equals two."],
  label="Example 1", right=lp("g2", 600, 540, (0, 7), (0, 7), [(0, 0), (4, 0), (4, 2), (0, 6)], lines=[(lambda x: 6 - x, "ink", 0, 6)], vlines=[(4, 0, 7, "blue")], points=[(0, 0), (4, 0), (4, 2), (0, 6)], xt=[0, 2, 4, 6], yt=[0, 2, 4, 6]), right_beat=2, right_at="The corners are zero zero, four zero", els=[
  (0, "up",  '<div class="mono">Example 1 · maximise</div>', None, ""),
  (0, "pen", '<div class="pen big">P = 3x + 2y</div>', "Maximise", ""),
  (0, "up",  '<div class="sm">x + y ≤ 6,&nbsp; x ≤ 4,&nbsp; x ≥ 0,&nbsp; y ≥ 0</div>', "subject to", ""),
  (2, "pen", '<div class="wl">' + num(1) + '<span class="pen">x = 4, x + y = 6 ⇒ y = 2 → (4, 2)</span></div>', "where x equals four meets", ""),
  (3, "up",  table([["Corner", "(0, 0)", "(4, 0)", "(4, 2)", "(0, 6)"], ["P", "0", "12", hl("16"), "12"]]), "substitute each corner", ""),
  (4, "up",  '<div class="res">' + TICK + '<span class="sm">Max P = 16 at (4, 2)</span></div>', "The biggest", ""),]))
# 4 example 2
SCENES.append(dict(padtop=110, beats=["Next, a minimum. Minimise C equals four x plus six y, subject to x plus y is at least five, x plus three y is at least nine, and x and y at least zero.", "Testing the origin: zero is not at least five, so this time we shade away from the origin. The region is open, stretching up and to the right.", "The corners are nine zero, zero five, and where the two lines cross. Subtract the equations: two y equals four, so y equals two, and x equals three.", "Substitute. Nine zero gives thirty six. Zero five gives thirty. Three two gives twelve plus twelve, which is twenty four.", "The smallest is twenty four. So the minimum value of C is twenty four, at x equals three and y equals two."],
  label="Example 2", right=lp("g3", 600, 540, (0, 12), (0, 8), [(9, 0), (12, 0), (12, 8), (0, 8), (0, 5), (3, 2)], lines=[(lambda x: 5 - x, "ink", 0, 5), (lambda x: (9 - x) / 3, "blue", 0, 9)], points=[(9, 0), (0, 5), (3, 2)], xt=[0, 3, 6, 9, 12], yt=[0, 2, 4, 6, 8]), right_beat=2, right_at="The corners are nine zero", els=[
  (0, "up",  '<div class="mono">Example 2 · minimise</div>', None, ""),
  (0, "pen", '<div class="pen big">C = 4x + 6y</div>', "Minimise", ""),
  (0, "up",  '<div class="sm">x + y ≥ 5,&nbsp; x + 3y ≥ 9,&nbsp; x ≥ 0,&nbsp; y ≥ 0</div>', "subject to", ""),
  (2, "pen", '<div class="wl">' + num(1) + '<span class="pen">(x + 3y) − (x + y) = 9 − 5 ⇒ 2y = 4</span></div>', "Subtract the equations", ""),
  (2, "pen", '<div class="wl">' + num(2) + '<span class="pen">y = 2, x = 3 → (3, 2)</span></div>', "x equals three", ""),
  (3, "up",  table([["Corner", "(9, 0)", "(0, 5)", "(3, 2)"], ["C", "36", "30", hl("24")]]), "Substitute", ""),
  (4, "up",  '<div class="res">' + TICK + '<span class="sm">Min C = 24 at (3, 2)</span></div>', "The smallest", ""),]))
# 5 back to the hook: set up
SCENES.append(dict(padtop=90, beats=["Now back to the furniture maker. A chair takes two hours of carpentry and two hours of painting. A table takes three hours of carpentry and one hour of painting.", "There are twenty four carpentry hours and sixteen painting hours each day. Profit is forty dollars a chair and fifty dollars a table.", "Let x be the number of chairs and y the number of tables, both whole numbers. Carpentry gives two x plus three y is at most twenty four. Painting gives two x plus y is at most sixteen. And x and y are at least zero.", "The objective function is profit. P equals forty x plus fifty y. That's what we maximise."],
  label="Back to the hook: set up", right=lp("g4", 600, 540, (0, 13), (0, 17), [(0, 0), (8, 0), (6, 4), (0, 8)], lines=[(lambda x: (24 - 2*x) / 3, "ink", 0, 12), (lambda x: 16 - 2*x, "blue", 0, 8)], xt=[0, 4, 8, 12], yt=[0, 4, 8, 12, 16]), right_beat=2, right_at="Carpentry gives", els=[
  (0, "up",  '<div class="mono">Back to the hook</div>', None, ""),
  (0, "up",  table([["", "Carpentry", "Painting", "Profit"], ["Chair", "2 h", "2 h", "$40"], ["Table", "3 h", "1 h", "$50"], ["Limit", "24 h", "16 h", ""]]), "A chair takes", ""),
  (2, "pen", '<div class="wl">' + num(1) + '<span class="pen">2x + 3y ≤ 24</span></div>', "Carpentry gives", ""),
  (2, "pen", '<div class="wl">' + num(2) + '<span class="pen">2x + y ≤ 16</span></div>', "Painting gives", ""),
  (2, "pen", '<div class="wl">' + num(3) + '<span class="pen">x ≥ 0,&nbsp; y ≥ 0</span></div>', "at least zero", ""),
  (3, "pen", '<div class="wl">' + num(4) + '<span class="pen">' + hl('P = 40x + 50y') + '</span></div>', "P equals", ""),]))
# 6 back to the hook: corners
SCENES.append(dict(padtop=110, beats=["Here's the feasible region. Its corners are zero zero, eight zero, zero eight, and the point where the two lines cross.", "Subtract the painting equation from the carpentry one. Two y equals eight, so y equals four. Then two x plus four equals sixteen, so x equals six.", "Now the profit at each corner. Eight zero, all chairs, gives three hundred and twenty. Zero eight, all tables, gives four hundred.", "And six four gives two hundred and forty plus two hundred, which is four hundred and forty.", "So the best plan is six chairs and four tables a day, for a maximum profit of four hundred and forty dollars. All tables loses, because tables burn through the carpentry hours."],
  label="Back to the hook: corners", right=lp("g5", 600, 540, (0, 13), (0, 17), [(0, 0), (8, 0), (6, 4), (0, 8)], lines=[(lambda x: (24 - 2*x) / 3, "ink", 0, 12), (lambda x: 16 - 2*x, "blue", 0, 8)], points=[(0, 0), (8, 0), (6, 4), (0, 8)], xt=[0, 4, 8, 12], yt=[0, 4, 8, 12, 16]), right_beat=0, right_at="Here's the feasible region", els=[
  (0, "up",  '<div class="mono">Back to the hook · corner points</div>', None, ""),
  (1, "pen", '<div class="wl">' + num(1) + '<span class="pen">(2x + 3y) − (2x + y) = 24 − 16 ⇒ 2y = 8</span></div>', "Subtract", ""),
  (1, "pen", '<div class="wl">' + num(2) + '<span class="pen">y = 4, x = 6 → (6, 4)</span></div>', "x equals six", ""),
  (3, "up",  table([["Corner", "(0, 0)", "(8, 0)", "(0, 8)", "(6, 4)"], ["P ($)", "0", "320", "400", hl("440")]]), "And six four gives", ""),
  (4, "stamp", '<div class="answer">' + hl('6 chairs, 4 tables: $440') + '</div>', "the best plan", ""),]))
# 7 mistakes
SCENES.append(dict(padtop=120, beats=["Now, the mistakes that cost marks.", "Mistake one. Shading the wrong side. For x plus y is at least five, a lot of students shade towards the origin out of habit.", "Always test a point. Zero plus zero is at least five? False. So the origin is not in the region, and you shade the other side.", "Mistake two. Finishing with just the number. Writing maximum equals four hundred and forty, and stopping.", "The question is about a plan, so answer it in context. Make six chairs and four tables a day for a maximum profit of four hundred and forty dollars."],
  label="Mistakes that cost marks", layout="mistakes", els=[
  (0, "up",  '<div class="mid mr">Mistakes that cost marks</div>', None, ""),
  (1, "up",  '<div class="mono gap">Mistake 1 · shading the wrong side</div>', None, ""),
  (1, "pen", '<div class="mrow"><div class="wrong">' + CROSS + '<span class="pen">' + strike('x + y ≥ 5: shade towards (0, 0)') + '</span></div></div>', "shade towards the origin", ""),
  (2, "pen", '<div class="mrow"><div class="right">' + TICK + '<span class="pen">0 + 0 ≥ 5 is false → shade away from (0, 0)</span></div></div>', "Always test a point", ""),
  (3, "up",  '<div class="mono gap">Mistake 2 · no context</div>', None, ""),
  (3, "pen", '<div class="mrow"><div class="wrong">' + CROSS + '<span class="pen">' + strike('Max = 440') + '</span></div></div>', "Finishing with just", ""),
  (4, "pen", '<div class="mrow"><div class="right">' + TICK + '<span class="pen">6 chairs + 4 tables a day → max profit $440</span></div></div>', "answer it in context", ""),]))
# 8 exam-style question
SCENES.append(dict(padtop=0, beats=["Here's an exam style question to finish. A bakery makes x batches of muffins and y batches of scones a day, subject to x plus y is at most ten, three x plus y is at most eighteen, y is at most eight, and x and y at least zero. Profit is P equals twenty x plus fifteen y dollars. How many batches of each maximise the profit?", "Pause the video and have a go first.", "Welcome back. Graph the three lines and shade towards the origin. The corners are zero zero, six zero, zero eight, and two more where lines cross.", "x plus y equals ten meets three x plus y equals eighteen. Subtract: two x equals eight, so x equals four and y equals six.", "x plus y equals ten meets y equals eight, at x equals two. So the point two eight.", "Profit: zero zero gives zero, and six zero gives one hundred and twenty. Four six gives eighty plus ninety, which is one hundred and seventy. Two eight gives forty plus one hundred and twenty, which is one hundred and sixty. Zero eight gives one hundred and twenty.", "So make four batches of muffins and six batches of scones, for a maximum profit of one hundred and seventy dollars a day."],
  label="Exam-style question", right=lp("g6", 520, 460, (0, 11), (0, 19), [(0, 0), (6, 0), (4, 6), (2, 8), (0, 8)], lines=[(lambda x: 10 - x, "ink", 0, 10), (lambda x: 18 - 3*x, "blue", 0, 6), (lambda x: 8, "maroon", 0, 11)], points=[(0, 0), (6, 0), (4, 6), (2, 8), (0, 8)], xt=[0, 2, 4, 6, 8, 10], yt=[0, 6, 12, 18]), right_beat=4, right_at="So the point two eight", pause=1, els=[
  (0, "up",  '<div class="qbox"><span class="tag small">Exam-style</span><span class="qtext">x + y ≤ 10, 3x + y ≤ 18, y ≤ 8, x ≥ 0, y ≥ 0. Maximise P = 20x + 15y. How many batches of muffins (x) and scones (y)?</span></div>', None, ""),
  (3, "pen", '<div class="wl s">' + num(1) + '<span class="pen">x + y = 10 and 3x + y = 18 ⇒ 2x = 8 → (4, 6)</span></div>', "Subtract", ""),
  (4, "pen", '<div class="wl s">' + num(2) + '<span class="pen">x + y = 10 and y = 8 → (2, 8)</span></div>', "meets y equals eight", ""),
  (5, "up",  table([["Corner", "(0, 0)", "(6, 0)", "(4, 6)", "(2, 8)", "(0, 8)"], ["P ($)", "0", "120", hl("170"), "160", "120"]]), "Profit: zero zero", ""),
  (6, "up",  '<div class="res s">' + TICK + '<span class="sm">4 batches of muffins, 6 of scones: max ' + hl('$170') + '</span></div>', "So make four batches", ""),]))
# 9 summary
SCENES.append(dict(padtop=170, beats=["So, linear programming in one breath. Write the constraints and the objective function. Graph the feasible region, testing a point to pick the side. Then check every corner. Biggest is the maximum, smallest is the minimum, and answer in context.", "Next in the playlist is practical formulas, like speed, stopping distance, blood alcohol and dosages.", "And if you want more practice questions like these, the Show Your Working study guide for your course is linked below. See you in the next one."],
  label="Summary", layout="center", els=[
  (0, "up",  '<div class="srow"><span class="eq">1 · Write</span><span class="sm">constraints + objective function</span></div>', "Write the constraints", ""),
  (0, "up",  '<div class="srow"><span class="eq pn">2 · Graph</span><span class="sm">test a point, shade the feasible region</span></div>', "Graph the feasible", ""),
  (0, "up",  '<div class="srow"><span class="eq">3 · Corners</span><span class="sm">biggest = max, smallest = min</span></div>', "check every corner", ""),
  (0, "up",  '<div class="srow"><span class="eq mr">Answer</span><span class="sm">in context</span></div>', "answer in context", ""),
  (1, "stamp", '<div class="tag gap">Next up: Practical formulas →</div>', None, ""),]))

# --- packaging -------------------------------------------------------------
YT = dict(
    title="Linear Programming: Find the Max Profit in 3 Steps",
    hook="How to solve linear programming problems: write the constraints as inequalities, graph the feasible region, then test the corner points in the objective function to find the maximum profit or minimum cost.",
    chapters=["The exam question", "Constraints and the feasible region", "The three-step method",
              "Example 1: maximise", "Example 2: minimise", "Back to the hook: setting up",
              "Back to the hook: corner points", "Common mistakes that cost marks", "Exam-style question", "Summary"],
    covered=["Writing constraints as linear inequalities",
             "Graphing the feasible region using intercepts and a test point",
             "The objective function and the corner point principle",
             "Finding a maximum profit and a minimum cost",
             "Finding corner points with simultaneous equations and answering in context"],
    assumes="graphing straight lines and simultaneous equations",
    problems=[(3, "Maximise P = 3x + 2y subject to x + y ≤ 6, x ≤ 4, x, y ≥ 0."), (4, "Minimise C = 4x + 6y subject to x + y ≥ 5, x + 3y ≥ 9, x, y ≥ 0."),
              (5, "Chairs and tables: 2x + 3y ≤ 24, 2x + y ≤ 16. Maximise P = 40x + 50y."), (8, "Muffins and scones: x + y ≤ 10, 3x + y ≤ 18, y ≤ 8. Maximise P = 20x + 15y.")],
    tags=["linear programming", "feasible region", "corner point method", "objective function", "linear programming maximise profit",
          "linear programming minimise cost", "graphing inequalities", "sace general maths", "constraints inequalities"],
    hashtags=["maths", "linearprogramming", "generalmaths"],
)
THUMB = dict(title_a="LINEAR", title_b="PROGRAMMING", pen="P = 40x + 50y",
             head="NOT ALL<br><span class=\"strike\">TABLES<b></b></span>",
             stamp_big="$440", stamp_small="max profit")
SHORTS = [dict(title="Linear programming: why 'all tables' is wrong", scenes=[0, 6], caption_hook="Tables earn more. So make only tables? Wrong.")]
