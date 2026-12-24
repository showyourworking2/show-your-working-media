"""Eulerian and Hamiltonian trails and circuits (NET05)."""
from lib import TICK, CROSS, hl, strike, num, table

ID = "NET05"
TITLE = "Eulerian and Hamiltonian trails and circuits"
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

# values used on screen (checked in work/NET05/check.py)
H_POS = {"A": (90, 440), "B": (430, 440), "C": (430, 200), "D": (90, 200), "E": (260, 60)}
H_EDGES = [("A","B"), ("B","C"), ("C","D"), ("D","A"), ("A","C"), ("B","D"), ("D","E"), ("C","E")]
H_TRAIL = "ABCEDCADB"
C_POS = {"B": (90, 80), "C": (90, 320), "A": (280, 200), "D": (470, 80), "E": (470, 320)}
C_EDGES = [("A","B"), ("B","C"), ("C","A"), ("A","D"), ("D","E"), ("E","A")]
C_CIRCUIT = "ABCADEA"
K_POS = {"N": (150, 70), "I": (150, 260), "S": (150, 450), "E": (450, 260)}
K_EDGES = [("N","I",70), ("N","I",-70), ("S","I",70), ("S","I",-70), ("N","E"), ("S","E"), ("I","E")]
M_POS = {"P": (160, 90), "Q": (420, 90), "R": (520, 270), "S": (420, 450), "T": (160, 450), "U": (60, 270)}
M_EDGES = [("P","Q"), ("Q","R"), ("R","S"), ("S","T"), ("T","U"), ("U","P"), ("P","S"), ("Q","T")]
M_CYCLE = "PQRSTUP"
X_POS = {"A": (90, 440), "B": (430, 440), "C": (430, 220), "D": (260, 70), "E": (90, 220)}
X_EDGES = [("A","B"), ("B","C"), ("C","D"), ("D","E"), ("E","A"), ("B","E"), ("B","D")]
X_TRAIL = "DCBAEBDE"
X_CYCLE = "ABCDEA"

HS = net("h1", 560, 510, H_POS, H_EDGES)
CS = net("c1", 560, 420, C_POS, C_EDGES)
KS = net("k1", 560, 520, K_POS, K_EDGES)
MS = net("m1", 580, 520, M_POS, M_EDGES)
XS = net("x1", 520, 510, X_POS, X_EDGES)

SCENES = []
SCENES.append(dict(padtop=60, beats=[
    "Can you draw this house without lifting your pen, and without going over any line twice?",
    "Most people start at the roof, E, get stuck, and try again. From the roof you'll fail every single time.",
    "Start at a bottom corner and it can be done. By the end of this video you'll know where to start, just by counting."],
  label="The hook", right=HS, right_beat=0, right_at="this house", els=[
  (0, "up",  '<div class="mono">Networks · Euler and Hamilton</div>', None, ""),
  (0, "pen", P("One stroke?", "pen big"), "without lifting your pen", ""),
  (1, "up",  '<div class="sm">start at the roof E: stuck every time</div>', "start at the roof", ""),
  (2, "stamp", '<div class="tag">Just count.</div>', "just by counting", ""),]))
SCENES.append(dict(padtop=40, beats=[
    "Two names to learn. An Euler trail uses every edge exactly once. An Euler circuit does the same, and finishes where it started.",
    "You may also see them written as Eulerian trail and Eulerian circuit. Same thing.",
    "The test uses degrees. A vertex is odd if an odd number of edges meet there, and even otherwise.",
    "In a connected graph, if every vertex is even, there's an Euler circuit.",
    "If exactly two vertices are odd, there's an Euler trail but no circuit. It starts at one odd vertex and ends at the other.",
    "With more than two odd vertices, there's neither."],
  label="Euler trails and circuits", els=[
  (0, "up",  '<div class="mono">Every edge exactly once</div>', None, ""),
  (0, "pen", L(1, hl("Euler trail") + ": every edge once"), "An Euler trail", ""),
  (0, "pen", L(2, hl("Euler circuit") + ": a trail that ends at the start"), "An Euler circuit", ""),
  (3, "pen", L(3, "connected, 0 odd vertices → circuit"), "every vertex is even", ""),
  (4, "pen", L(4, "exactly 2 odd → trail, odd to odd"), "exactly two vertices", ""),
  (5, "pen", L(5, "more than 2 odd → neither"), "more than two", ""),]))
SCENES.append(dict(padtop=50, beats=[
    "Here's why. Every time a route passes through a vertex, it uses two edges there, one in and one out.",
    "So a vertex you only pass through must have an even number of edges.",
    "Only the start and the finish can be odd. And if you finish where you started, even that vertex comes out even."],
  label="Why it works", right=CS, right_beat=0, right_at="Here's why", els=[
  (0, "up",  '<div class="mono">Why degrees decide it</div>', None, ""),
  (0, "pen", L(1, "pass through: 1 in + 1 out = 2"), "one in and one out", ""),
  (1, "pen", L(2, "passed-through vertices: even degree"), "must have an even number", ""),
  (2, "pen", L(3, "only start and finish can be odd"), "Only the start", ""),]))
SCENES.append(dict(padtop=40, beats=[
    "Example one. Here A has degree four, and B, C, D and E each have degree two. All even, so there's an Euler circuit.",
    "For instance A, B, C, A, D, E, A. Six edges, each used once, ending back at A."],
  label="Example: a circuit", right=CS, right_beat=0, right_at="Example one", els=[
  (0, "up",  '<div class="mono">Example 1</div>', None, ""),
  (0, "pen", L(1, "degrees: A 4 · B 2 · C 2 · D 2 · E 2"), "A has degree four", ""),
  (0, "pen", L(2, "all even → " + hl("Euler circuit")), "All even", ""),
  (1, "pen", L(3, "A B C A D E A"), "For instance", ""),]))
SCENES.append(dict(padtop=40, beats=[
    "Example two is a famous one, the bridges of Koenigsberg. Four areas of land, joined by seven bridges. Can you walk over every bridge exactly once?",
    "Count the degrees. The island, I, has five. N, S and E each have three.",
    "All four are odd. That's more than two, so there's no Euler trail and no circuit. The walk is impossible."],
  label="Example: the seven bridges", right=KS, right_beat=0, right_at="bridges of Koenigsberg", els=[
  (0, "up",  '<div class="mono">Example 2 · the seven bridges</div>', None, ""),
  (0, "up",  '<div class="sm">4 land areas · 7 bridges · cross each once?</div>', "seven bridges", ""),
  (1, "pen", L(1, "degrees: I 5 · N 3 · S 3 · E 3"), "Count the degrees", ""),
  (2, "pen", L(2, "4 odd vertices → neither"), "All four are odd", ""),
  (2, "stamp", '<div class="answer">' + hl('impossible') + '</div>', "walk is impossible", ""),]))
SCENES.append(dict(padtop=40, beats=[
    "Now switch from edges to vertices. A Hamiltonian path visits every vertex exactly once. A Hamiltonian cycle does that and returns to the start.",
    "You don't need to use every edge. Here, P, Q, R, S, T, U, P visits all six vertices once and comes home. That's a Hamiltonian cycle.",
    "There's no degree shortcut this time. You find one by trying routes.",
    "In context: a snow plough that must clear every road is an Euler problem. A courier who must visit every town is a Hamiltonian problem."],
  label="Hamiltonian paths and cycles", right=MS, right_beat=0, right_at="from edges to vertices", els=[
  (0, "up",  '<div class="mono">Every vertex exactly once</div>', None, ""),
  (0, "pen", L(1, hl("Hamiltonian path") + ": each vertex once"), "A Hamiltonian path", ""),
  (0, "pen", L(2, hl("cycle") + ": and back to the start"), "A Hamiltonian cycle", ""),
  (1, "pen", L(3, "P Q R S T U P"), "visits all six", ""),
  (2, "up",  '<div class="sm gap">no degree test: try routes</div>', "no degree shortcut", ""),
  (3, "up",  '<div class="sm">every road → Euler · every town → Hamilton</div>', "A courier", ""),]))
SCENES.append(dict(padtop=50, beats=[
    "Back to the house. Count the degrees. A and B have three. C and D have four. E, the roof, has two.",
    "Exactly two odd vertices, A and B. So there's an Euler trail, and it must start at one of them and end at the other.",
    "Start at A: A, B, C, E, D, C, A, D, B. All eight lines, once each, finishing at B. The diagonals cross in the middle, but there's no vertex there."],
  label="Back to the hook", right=HS, right_beat=0, right_at="Back to the house", els=[
  (0, "up",  '<div class="mono">Back to the hook</div>', None, ""),
  (0, "pen", L(1, "A 3 · B 3 · C 4 · D 4 · E 2"), "A and B have three", ""),
  (1, "pen", L(2, "2 odd: start at A, end at B"), "Exactly two odd", ""),
  (2, "pen", L(3, "A B C E D C A D B"), "Start at A", ""),
  (2, "stamp", '<div class="answer">' + hl('8 lines, one stroke') + '</div>', "All eight lines", ""),]))
SCENES.append(dict(padtop=110, beats=[
    "Now, the mistakes that cost marks.",
    "Mistake one. Saying a graph with two odd vertices has an Euler circuit.",
    "It has a trail, not a circuit. A circuit needs every vertex even.",
    "Mistake two. Using the degree test to decide whether a Hamiltonian cycle exists.",
    "The degree test is only for Euler. Euler is about edges. Hamiltonian is about vertices."],
  label="Mistakes that cost marks", layout="mistakes", els=[
  (0, "up",  '<div class="mid mr">Mistakes that cost marks</div>', None, ""),
  (1, "up",  '<div class="mono gap">Mistake 1 · trail or circuit</div>', None, ""),
  (1, "pen", '<div class="mrow"><div class="wrong">' + CROSS + '<span class="pen">' + strike('2 odd vertices → Euler circuit') + '</span></div></div>', "Saying a graph", ""),
  (2, "pen", '<div class="mrow"><div class="right">' + TICK + '<span class="pen">2 odd → trail only</span></div></div>', "a trail, not a circuit", ""),
  (3, "up",  '<div class="mono gap">Mistake 2 · wrong test</div>', None, ""),
  (3, "pen", '<div class="mrow"><div class="wrong">' + CROSS + '<span class="pen">' + strike('all even → Hamiltonian cycle') + '</span></div></div>', "Using the degree test", ""),
  (4, "pen", '<div class="mrow"><div class="right">' + TICK + '<span class="pen">Euler = edges · Hamilton = vertices</span></div></div>', "only for Euler", ""),]))
SCENES.append(dict(padtop=20, beats=[
    "Here's an exam style question. This network shows the roads between five towns. Part a. Is there a route that uses every road exactly once? Part b. An inspector must cover every road and return to the start. Which road must be travelled twice? Part c. Find a Hamiltonian cycle starting at A.",
    "Pause the video and have a go first.",
    "Welcome back. Part a. The degrees are A two, B four, C two, D three and E three. Exactly two odd, so yes, an Euler trail from D to E. For example D, C, B, A, E, B, D, E.",
    "Part b. The odd vertices are D and E. Repeating the road D E adds one to each, so every degree is even.",
    "Part c. A, B, C, D, E, A visits each town once and returns."],
  label="Exam-style question", pause=1, right=XS, right_beat=0, right_at="This network", els=[
  (0, "up",  '<div class="qbox"><span class="tag small">Exam-style</span><span class="qtext">(a) Every road exactly once? (b) Cover every road and return: which road twice? (c) A Hamiltonian cycle from A.</span></div>', None, ""),
  (2, "pen", L(1, "A 2 · B 4 · C 2 · D 3 · E 3", "wl s"), "The degrees are", ""),
  (2, "pen", L(2, "(a) yes: D C B A E B D E", "wl s"), "For example D", ""),
  (3, "pen", L(3, "(b) repeat DE → all even", "wl s"), "Repeating the road", ""),
  (4, "pen", L(4, "(c) " + hl("A B C D E A"), "wl s"), "visits each town", ""),]))
SCENES.append(dict(padtop=150, beats=[
    "So, in three lines. Euler means every edge once. All even gives a circuit, and two odd gives a trail. Hamiltonian means every vertex once, and you find it by trying.",
    "Next up in the playlist is trees and minimum spanning trees, where you'll connect every point using the least total length.",
    "And if you want more practice questions like these, the Show Your Working study guide for your course is linked below. See you in the next one."],
  label="Summary", layout="center", els=[
  (0, "up",  '<div class="srow"><span class="eq">Euler</span><span class="sm">every edge once</span></div>', "Euler means", ""),
  (0, "up",  '<div class="srow"><span class="eq pn">0 odd · 2 odd</span><span class="sm">circuit · trail</span></div>', "All even gives", ""),
  (0, "up",  '<div class="srow"><span class="eq mr">Hamilton</span><span class="sm">every vertex once</span></div>', "Hamiltonian means", ""),
  (1, "stamp", '<div class="tag gap">Next up: Trees and minimum spanning trees →</div>', None, ""),]))

YT = dict(
    title="Euler vs Hamiltonian: Draw It in 1 Stroke by Counting",
    hook="Eulerian trails and circuits, the odd and even degree test, and Hamiltonian paths and cycles in graphs and networks, with the seven bridges of Koenigsberg.",
    chapters=["Can you draw it in one stroke?", "Euler trails and circuits", "Why the degree test works", "Example: an Euler circuit",
              "Example: the seven bridges", "Hamiltonian paths and cycles", "Back to the hook: where to start",
              "Common mistakes that cost marks", "Exam-style question", "Summary"],
    covered=["Euler trails and Euler circuits",
             "The odd and even degree conditions",
             "The seven bridges of Koenigsberg",
             "Hamiltonian paths and cycles",
             "Route problems in context"],
    assumes="graph terms: vertices, edges, degree and connected graphs",
    problems=[(0, "Can you draw the house without lifting your pen or repeating a line?"),
              (8, "Find an Euler trail, the road to repeat, and a Hamiltonian cycle.")],
    tags=["eulerian trail", "eulerian circuit", "hamiltonian path", "hamiltonian cycle", "euler vs hamiltonian",
          "seven bridges of konigsberg", "graphs and networks", "networks general maths", "general maths"],
    hashtags=["maths", "networks", "generalmaths"],
)
THUMB = dict(title_a="EULER OR ", title_b="HAMILTON?", pen="one stroke?",
             head='WHERE TO <span class="hlwrap">START<b></b></span>',
             stamp_big="2", stamp_small="odd")
SHORTS = [dict(title="Draw the house in one stroke: where to start", scenes=[0, 6],
               caption_hook="Start at the roof and you'll fail every time.")]
