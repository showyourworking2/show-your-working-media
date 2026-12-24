"""Shortest path (inspection and Dijkstra's algorithm) (NET06)."""
from lib import TICK, CROSS, hl, strike, num, table

ID = "NET06"
TITLE = "Shortest path (inspection and Dijkstra's algorithm)"
FOOTER = "Networks"

INK = "#1F3A7A"
MAROON = "#7A1F3D"
def net(gid, w, h, pos, edges, directed=False, loops=(), r=38, hot=(), dashed=()):
    """Network diagram. pos = {name: (x, y)}; edges = [(a, b)], [(a, b, bend)] or [(a, b, bend, weight)]
    (bend curves the edge, for multiple edges); loops = [(name, dx, dy)] draws a loop on that side of the vertex;
    hot = edges (a, b) drawn in maroon; dashed = edges (a, b) drawn dashed (e.g. a removed bridge)."""
    import math
    out = [f'<svg id="{gid}" width="{w}" height="{h}" viewBox="0 0 {w} {h}">',
           f'<defs><marker id="{gid}a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto">'
           f'<path d="M0,0 L10,5 L0,10 z" fill="{INK}"/></marker></defs>']
    m = f' marker-end="url(#{gid}a)"' if directed else ""
    labs = []
    for e in edges:
        a, b = e[0], e[1]; bend = e[2] if len(e) > 2 else 0; wt = e[3] if len(e) > 3 else None
        col = MAROON if ((a, b) in hot or (b, a) in hot) else INK
        sw = 8 if col == MAROON else 5
        da = ' stroke-dasharray="14 12"' if ((a, b) in dashed or (b, a) in dashed) else ""
        (x1, y1), (x2, y2) = pos[a], pos[b]
        d = math.hypot(x2 - x1, y2 - y1); ux, uy = (x2 - x1) / d, (y2 - y1) / d
        re = r + 4 if directed else r
        if not bend:
            out.append(f'<line x1="{x1 + ux*r:.0f}" y1="{y1 + uy*r:.0f}" x2="{x2 - ux*re:.0f}" y2="{y2 - uy*re:.0f}" stroke="{col}" stroke-width="{sw}"{da}{m}/>')
            mx, my = (x1 + x2) / 2, (y1 + y2) / 2
        else:
            cx, cy = (x1 + x2) / 2 - uy * bend, (y1 + y2) / 2 + ux * bend
            d1 = math.hypot(cx - x1, cy - y1); d2 = math.hypot(x2 - cx, y2 - cy)
            sx, sy = x1 + (cx - x1) / d1 * r, y1 + (cy - y1) / d1 * r
            ex, ey = x2 - (x2 - cx) / d2 * re, y2 - (y2 - cy) / d2 * re
            out.append(f'<path d="M{sx:.0f},{sy:.0f} Q{cx:.0f},{cy:.0f} {ex:.0f},{ey:.0f}" fill="none" stroke="{col}" stroke-width="{sw}"{da}{m}/>')
            mx, my = 0.25 * x1 + 0.5 * cx + 0.25 * x2, 0.25 * y1 + 0.5 * cy + 0.25 * y2
        if wt is not None:
            tw = 22 * len(str(wt)) + 18
            labs.append(f'<rect x="{mx - tw/2:.0f}" y="{my - 24:.0f}" width="{tw}" height="46" rx="10" fill="#FFFDF5" stroke="{MAROON}" stroke-width="3"/>'
                        f'<text x="{mx:.0f}" y="{my + 12:.0f}" text-anchor="middle" font-size="34" font-weight="700" fill="{MAROON}">{wt}</text>')
    for n, dx, dy in loops:
        x, y = pos[n]; L = math.hypot(dx, dy)
        out.append(f'<circle cx="{x + dx/L*(r + 16):.0f}" cy="{y + dy/L*(r + 16):.0f}" r="28" fill="none" stroke="{INK}" stroke-width="5"/>')
    for n, (x, y) in pos.items():
        fs = 40 if len(n) == 1 else (32 if len(n) == 2 else 24)
        out.append(f'<circle cx="{x}" cy="{y}" r="{r}" fill="#FFFDF5" stroke="{INK}" stroke-width="5"/>'
                   f'<text x="{x}" y="{y + fs*0.35:.0f}" text-anchor="middle" font-size="{fs}" font-weight="700" fill="{INK}">{n}</text>')
    return "".join(out) + "".join(labs) + "</svg>"
def L(n, t, c="wl"): return '<div class="%s">' % c + num(n) + '<span class="pen">' + t + '</span></div>'
def P(t, c="pen huge"): return '<div class="%s">%s</div>' % (c, t)
def S(n, t, px=46): return '<div class="wl s">' + num(n) + '<span class="pen" style="font-size:%dpx">' % px + t + '</span></div>'


# values used on screen (checked in work/NET06/check.py)
G_POS = {"S": (60, 260), "A": (210, 80), "B": (210, 440), "C": (400, 80), "D": (400, 440), "T": (530, 260)}
G_W = [("S","A",4), ("S","B",2), ("B","A",1), ("A","C",5), ("B","C",8), ("B","D",10), ("C","D",2), ("C","T",6), ("D","T",3)]
I_POS = {"P": (70, 250), "Q": (280, 80), "R": (280, 420), "T": (490, 250)}
I_W = [("P","Q",6), ("P","R",3), ("R","Q",2), ("Q","T",4), ("R","T",8)]
I_ROUTES = {"PQT": 10, "PRT": 11, "PRQT": 9, "PQRT": 16}
X_POS = {"A": (60, 250), "B": (240, 80), "C": (240, 420), "D": (440, 420), "E": (500, 140)}
X_W = [("A","B",7), ("A","C",3), ("C","B",2), ("B","D",4), ("C","D",8), ("D","E",1), ("B","E",6)]
LABELS = {"S": 0, "A": 3, "B": 2, "C": 8, "D": 10, "T": 13}
SHORTEST = "SBACDT"

def E_(ws): return [(a, b, 0, w) for a, b, w in ws]
G = net("g1", 590, 520, G_POS, E_(G_W))
G_PATH = net("g2", 590, 520, G_POS, E_(G_W), hot=[("S","B"), ("B","A"), ("A","C"), ("C","D"), ("D","T")])
I = net("i1", 560, 500, I_POS, E_(I_W))
X = net("x1", 560, 500, X_POS, E_(X_W))
def tbl(rows): return '<div>' + table([["made permanent", "A", "B", "C", "D", "T"]] + rows).replace('<table class="tbl">', '<table class="tbl" style="font-size:34px">') + '</div>'
R1 = ["S = 0", "4", "2", "–", "–", "–"]
R2 = ["B = 2", "3", "·", "10", "12", "–"]
R3 = ["A = 3", "·", "·", "8", "12", "–"]
R4 = ["C = 8", "·", "·", "·", "10", "14"]
R5 = ["D = 10", "·", "·", "·", "·", "13"]

SCENES = []
SCENES.append(dict(padtop=70, beats=[
    "Here's a road network. The numbers are distances in kilometres. What's the shortest way from S to T?",
    "Most people look for a route with the fewest roads, like S, B, D, T. Three roads, fifteen kilometres.",
    "But there's a route with five roads that's shorter. By the end of this video you'll find it, and you'll be able to prove nothing beats it."],
  label="The hook", right=G, right_beat=0, right_at="road network", els=[
  (0, "up",  '<div class="mono">Networks · shortest path</div>', None, ""),
  (0, "pen", P("Shortest S → T?", "pen big"), "shortest way from S to T", ""),
  (1, "up",  '<div class="sm">fewest roads: S B D T = 2 + 10 + 3 = 15 km</div>', "S, B, D, T", ""),
  (2, "stamp", '<div class="tag">Not the shortest.</div>', "that's shorter", ""),]))
SCENES.append(dict(padtop=60, beats=[
    "For a small network, you can find the shortest path by inspection. That just means listing every sensible route and adding up each one. Here we go from P to T.",
    "P, Q, T is six plus four, which is ten. P, R, T is three plus eight, which is eleven.",
    "P, R, Q, T is three plus two plus four, which is nine. And P, Q, R, T is six plus two plus eight, which is sixteen.",
    "So the shortest path is P, R, Q, T, with length nine. Notice that it has more roads than either of the first two routes."],
  label="By inspection", right=I, right_beat=0, right_at="small network", els=[
  (0, "up",  '<div class="mono">By inspection · P to T</div>', None, ""),
  (1, "pen", L(1, "PQT = 6 + 4 = 10"), "P, Q, T is", ""),
  (1, "pen", L(2, "PRT = 3 + 8 = 11"), "P, R, T is", ""),
  (2, "pen", L(3, "PRQT = 3 + 2 + 4 = 9"), "P, R, Q, T is", ""),
  (2, "pen", L(4, "PQRT = 6 + 2 + 8 = 16"), "P, Q, R, T is", ""),
  (3, "stamp", '<div class="answer">' + hl('shortest: PRQT, 9') + '</div>', "shortest path is", ""),]))
SCENES.append(dict(padtop=50, beats=[
    "Bigger networks have too many routes to list. That's where Dijkstra's algorithm comes in. Every vertex gets a label: the best distance found to it so far. Once it's permanent, that's the shortest.",
    "Step one. Label the start zero. That label is permanent, which means it can never change.",
    "Step two. From the newest permanent vertex, look at each neighbour. Add the road length to the permanent label. If that's smaller than the neighbour's current working value, replace it.",
    "Step three. Look at all the working values, and make the smallest one permanent.",
    "Repeat steps two and three until the finish is permanent. Then trace backwards to find the route."],
  label="Dijkstra's algorithm", els=[
  (0, "up",  '<div class="mono">Dijkstra\'s algorithm</div>', None, ""),
  (1, "pen", L(1, "label the start " + hl("0") + " (permanent)"), "Step one", ""),
  (2, "pen", L(2, "neighbours: label + road, keep the smaller"), "Step two", ""),
  (3, "pen", L(3, "smallest working value → permanent"), "Step three", ""),
  (4, "pen", L(4, "repeat until T is permanent"), "Repeat steps two and three", ""),
  (4, "pen", L(5, "trace back from T"), "trace backwards", ""),]))
SCENES.append(dict(padtop=40, beats=[
    "Back to our network. S is zero. Its neighbours are A, which gets four, and B, which gets two.",
    "The smallest working value is two, so B becomes permanent.",
    "Now work from B. To A is two plus one, which is three. That beats four, so cross out four and write three.",
    "C gets two plus eight, which is ten. D gets two plus ten, which is twelve.",
    "The smallest working value is now three, so A becomes permanent. From A, C is three plus five, which is eight. That beats ten."],
  label="Working through it", right=G, right_beat=0, right_at="Back to our network", els=[
  (0, "up",  '<div class="mono">Working values</div>', None, ""),
  (0, "up",  tbl([R1]), "A, which gets four", ""),
  (2, "pen", L(1, "from B: A = 2 + 1 = " + hl("3") + ", not " + strike("4")), "To A is two plus one", ""),
  (3, "pen", L(2, "C = 2 + 8 = 10 · D = 2 + 10 = 12"), "C gets two plus eight", ""),
  (4, "pen", L(3, "from A: C = 3 + 5 = " + hl("8") + " (beats 10)"), "From A, C is", ""),]))
SCENES.append(dict(padtop=40, beats=[
    "Next smallest is C, at eight, so C is permanent.",
    "From C, D is eight plus two, which is ten. That beats twelve. And T gets eight plus six, which is fourteen.",
    "Don't stop here. T has a value, but it isn't permanent yet.",
    "D is now the smallest, at ten. From D, T is ten plus three, which is thirteen. That beats fourteen.",
    "Thirteen is the only working value left, so T is permanent. The shortest distance is thirteen kilometres."],
  label="Finishing the table", right=G, right_beat=0, right_at="Next smallest", els=[
  (1, "pen", L(1, "from C: D = 8 + 2 = " + hl("10") + " · T = 8 + 6 = 14"), "From C, D is", ""),
  (2, "up",  '<div class="sm">T is not permanent yet: keep going</div>', "Don't stop here", ""),
  (3, "pen", L(2, "from D: T = 10 + 3 = " + hl("13") + " (beats 14)"), "From D, T is", ""),
  (3, "up",  tbl([R1, R2, R3, R4, R5]), "That beats fourteen", ""),
  (4, "stamp", '<div class="answer">' + hl('shortest distance = 13 km') + '</div>', "shortest distance is", ""),]))
SCENES.append(dict(padtop=60, beats=[
    "Back to the hook. We know the distance is thirteen. To find the route, trace backwards from T.",
    "Ask which neighbour's label plus the road gives exactly this label. D is ten, and ten plus three is thirteen. So we came from D.",
    "From D, C works, because eight plus two is ten. From C, A works, because three plus five is eight. From A, it's B, and B comes from S.",
    "So the route is S, B, A, C, D, T. Five roads, thirteen kilometres. Two kilometres shorter than the obvious way."],
  label="Back to the hook", right=G_PATH, right_beat=0, right_at="Back to the hook", els=[
  (0, "up",  '<div class="mono">Trace back from T</div>', None, ""),
  (1, "pen", L(1, "13 − 3 = 10 → came from D"), "ten plus three", ""),
  (2, "pen", L(2, "10 − 2 = 8 → from C"), "C works", ""),
  (2, "pen", L(3, "8 − 5 = 3 → from A"), "A works", ""),
  (2, "pen", L(4, "3 − 1 = 2 → from B, then S"), "it's B", ""),
  (3, "stamp", '<div class="answer">' + hl('S B A C D T = 13 km') + '</div>', "So the route is", ""),]))
SCENES.append(dict(padtop=110, beats=[
    "Now, the mistakes that cost marks.",
    "Mistake one. Stopping as soon as T gets a value. In our table that gives fourteen.",
    "Keep going until T is permanent. A shorter way in can still turn up, and here it did: thirteen.",
    "Mistake two. Always taking the shortest road out of the vertex you're standing on.",
    "Dijkstra doesn't compare single roads. It compares total distances from the start, and picks the smallest working value anywhere in the table."],
  label="Mistakes that cost marks", layout="mistakes", els=[
  (0, "up",  '<div class="mid mr">Mistakes that cost marks</div>', None, ""),
  (1, "up",  '<div class="mono gap">Mistake 1 · stopping too early</div>', None, ""),
  (1, "pen", '<div class="mrow"><div class="wrong">' + CROSS + '<span class="pen">' + strike('T has a value: answer 14') + '</span></div></div>', "Stopping as soon as", ""),
  (2, "pen", '<div class="mrow"><div class="right">' + TICK + '<span class="pen">wait until T is permanent: 13</span></div></div>', "until T is permanent", ""),
  (3, "up",  '<div class="mono gap">Mistake 2 · shortest next road</div>', None, ""),
  (3, "pen", '<div class="mrow"><div class="wrong">' + CROSS + '<span class="pen">' + strike('compare single roads') + '</span></div></div>', "Always taking", ""),
  (4, "pen", '<div class="mrow"><div class="right">' + TICK + '<span class="pen">compare totals from the start</span></div></div>', "compares total distances", ""),]))
SCENES.append(dict(padtop=20, beats=[
    "Here's an exam style question, using this network. Part a. Find the shortest path from A to E, and its length. Part b. The road from C to B is closed. How much longer is the shortest path now?",
    "Pause the video and have a go first.",
    "Welcome back. Part a. A is zero. C is three. B improves to five through C. D is five plus four, which is nine, and E is nine plus one, which is ten.",
    "Tracing back gives A, C, B, D, E, with length ten kilometres.",
    "Part b. Without that road, B is seven and C is three. D is eleven, and E is twelve. So it's two kilometres longer. Two routes tie: A, B, D, E and A, C, D, E."],
  label="Exam-style question", pause=1, right=X, right_beat=0, right_at="using this network", els=[
  (0, "up",  '<div class="qbox"><span class="tag small">Exam-style</span><span class="qtext">(a) Shortest path from A to E, and its length? (b) Road CB closes. How much longer is the shortest path?</span></div>', None, ""),
  (2, "pen", L(1, "(a) C 3 · B 5 · D 9 · E 10", "wl s"), "A is zero", ""),
  (3, "pen", L(2, "A C B D E = " + hl("10 km"), "wl s"), "Tracing back", ""),
  (4, "pen", L(3, "(b) B 7 · C 3 · D 11 · E 12", "wl s"), "Without that road", ""),
  (4, "pen", L(4, "12 − 10 = " + hl("2 km longer"), "wl s"), "two kilometres longer", ""),
  (4, "pen", L(5, "A B D E or A C D E", "wl s"), "Two routes tie", ""),]))
SCENES.append(dict(padtop=150, beats=[
    "So, shortest paths in three lines. Small network, list the routes. Bigger network, use Dijkstra: update the neighbours, lock in the smallest, repeat. Then trace backwards from the finish.",
    "Next up in the playlist is Eulerian and Hamiltonian trails and circuits, where you'll find out which drawings can be traced without lifting your pen.",
    "And if you want more practice questions like these, the Show Your Working study guide for your course is linked below. See you in the next one."],
  label="Summary", layout="center", els=[
  (0, "up",  '<div class="srow"><span class="eq">small</span><span class="sm">list the routes</span></div>', "Small network", ""),
  (0, "up",  '<div class="srow"><span class="eq pn">Dijkstra</span><span class="sm">update · lock the smallest · repeat</span></div>', "Bigger network", ""),
  (0, "up",  '<div class="srow"><span class="eq mr">route</span><span class="sm">trace back from the finish</span></div>', "trace backwards", ""),
  (1, "stamp", '<div class="tag gap">Next up: Eulerian and Hamiltonian trails →</div>', None, ""),]))

YT = dict(
    title="Dijkstra's Algorithm: Shortest Path in 3 Steps",
    hook="How to find the shortest path in a weighted network, by inspection and step by step with Dijkstra's algorithm, then trace back to get the route.",
    chapters=["The shortest route isn't the obvious one", "Shortest path by inspection", "Dijkstra's algorithm", "Working values",
              "Finishing the table", "Back to the hook: tracing the route", "Common mistakes that cost marks",
              "Exam-style question", "Summary"],
    covered=["Shortest path by inspection",
             "Permanent labels and working values",
             "Dijkstra's algorithm step by step",
             "Tracing back to find the route",
             "What happens when a road closes"],
    assumes="weighted graphs: vertices, edges and weights",
    problems=[(0, "What is the shortest distance from S to T in this network?"),
              (7, "Find the shortest path from A to E, then again with road CB closed.")],
    tags=["dijkstra's algorithm", "shortest path", "dijkstra algorithm explained", "shortest path networks",
          "weighted graph", "dijkstra table method", "graphs and networks", "networks general maths", "general maths"],
    hashtags=["maths", "networks", "generalmaths"],
)
THUMB = dict(title_a="SHORTEST ", title_b="PATH", pen="S to T = ?",
             head='NOT THE <span class="hlwrap">OBVIOUS ONE<b></b></span>',
             stamp_big="13", stamp_small="not 15")
SHORTS = [dict(title="The shortest route uses MORE roads", scenes=[0, 5],
               caption_hook="Fewest roads is not the shortest way.")]
