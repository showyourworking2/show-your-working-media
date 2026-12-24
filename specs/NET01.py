"""Graphs and networks: the key terms (NET01)."""
from lib import TICK, CROSS, hl, strike, num, table

ID = "NET01"
TITLE = "Graphs and networks: the key terms"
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

# values used on screen (checked in work/NET01/check.py)
HOOK_DEG = [3, 3, 2, 2, 1]                                       # impossible: sum 11 is odd
G1_POS = {"A": (90, 110), "B": (290, 110), "E": (470, 110), "C": (90, 330), "D": (380, 330)}
G1_EDGES = [("A", "B"), ("A", "C"), ("B", "C"), ("B", "D", 40), ("B", "D", -40)]
G1_LOOPS = [("D", 1, 1)]                                         # loop at D
G1_DEG = {"A": 2, "B": 4, "C": 2, "D": 4, "E": 0}
G1_E = 6
TOWNS = ["P", "Q", "R", "S", "T"]                                # distance table (km), "–" = no direct road
DIST = {("P", "Q"): 12, ("P", "R"): 8, ("Q", "R"): 5, ("Q", "S"): 9, ("R", "T"): 14, ("S", "T"): 6}
DIST_DEG = {"P": 2, "Q": 3, "R": 3, "S": 2, "T": 2}
DIST_TOTAL = 54
BORDERS = [("WA", "NT"), ("WA", "SA"), ("NT", "SA"), ("NT", "QLD"), ("SA", "QLD"), ("SA", "NSW"), ("SA", "VIC"),
           ("QLD", "NSW"), ("NSW", "VIC"), ("NSW", "ACT")]
STATE_DEG = {"WA": 2, "NT": 3, "SA": 5, "QLD": 3, "NSW": 4, "VIC": 2, "ACT": 1, "TAS": 0}
K4_E, K5_E, K6_E, K6_DEG = 6, 10, 15, 5
EXAM_SUM = 21                                                    # 7 vertices of degree 3

def dist_cell(a, b):
    return str(DIST.get((a, b), DIST.get((b, a), "–")))
DIST_TABLE = table([[""] + TOWNS] + [[a] + [dist_cell(a, b) if a != b else "–" for b in TOWNS] for a in TOWNS])

G1 = net("n1", 540, 460, G1_POS, G1_EDGES, loops=G1_LOOPS)
SIMPLE = net("n2", 470, 300, {"A": (80, 80), "B": (390, 80), "C": (80, 230), "D": (390, 230)},
             [("A", "B"), ("A", "C"), ("B", "D"), ("B", "C")], r=34)
K4 = net("n3", 470, 300, {"A": (110, 60), "B": (360, 60), "C": (110, 240), "D": (360, 240)},
         [("A", "B"), ("A", "C"), ("A", "D"), ("B", "C"), ("B", "D"), ("C", "D")], r=34)
BIP = net("n4", 470, 300, {"A": (130, 70), "B": (340, 70), "X": (60, 230), "Y": (235, 230), "Z": (410, 230)},
          [("A", "X"), ("A", "Y"), ("A", "Z"), ("B", "X"), ("B", "Y"), ("B", "Z")], r=34)
ROADS = net("n5", 560, 500, {"P": (80, 250), "Q": (270, 90), "R": (270, 410), "S": (480, 90), "T": (480, 410)},
            [(a, b, 0, w) for (a, b), w in DIST.items()])
AUS = net("n6", 580, 540, {"WA": (80, 250), "NT": (240, 90), "QLD": (440, 90), "SA": (250, 290), "NSW": (450, 290),
                           "VIC": (330, 450), "ACT": (530, 400), "TAS": (420, 495)}, BORDERS, r=36)

SCENES = []
SCENES.append(dict(padtop=60, beats=[
    "Here's a quick challenge. Draw a graph with five vertices, where the degrees are three, three, two, two and one.",
    "Go on, try it. Most people start drawing, add an edge, rub it out, and add another.",
    "But it can never work, no matter how clever you are. There's a one-line reason, and by the end of this video you'll spot it in two seconds."],
  label="The hook", els=[
  (0, "up",  '<div class="mono">Networks · the key terms</div>', None, ""),
  (0, "pen", P("Degrees: 3, 3, 2, 2, 1"), "the degrees are", ""),
  (0, "up",  '<div class="sm">Five vertices. Draw the graph.</div>', "Draw a graph", ""),
  (1, "up",  '<div class="sm gap">add an edge… rub it out… add another…</div>', "Most people start drawing", ""),
  (2, "stamp", '<div class="tag">It can never work.</div>', "it can never work", ""),
  (2, "up",  '<div class="big gap">Why? ' + hl('One line.') + '</div>', "one-line reason", ""),]))
SCENES.append(dict(padtop=20, beats=[
    "First, the words. A graph, or network, is a set of dots called vertices, joined by lines called edges.",
    "The degree of a vertex is the number of edges that meet at it. A has two edges, so A has degree two. B has degree four.",
    "Between B and D there are two edges. These are called multiple edges, and both of them count.",
    "At D there's an edge that starts and finishes at the same vertex. That's a loop, and a loop adds two to the degree, because both of its ends are at D. So D has degree two plus two, which is four.",
    "And E has no edges at all. It's an isolated vertex, with degree zero."],
  label="Vertices, edges, degree", right=G1, right_beat=0, right_at="A graph, or network", els=[
  (0, "up",  '<div class="mono">The words</div>', None, ""),
  (0, "pen", L(1, "vertex = dot · edge = line joining two vertices"), "called vertices", ""),
  (1, "pen", L(2, hl("degree") + " = number of edges at a vertex"), "The degree of a vertex", ""),
  (1, "up",  '<div class="sm">deg A = 2 · deg B = 4</div>', "A has degree two", ""),
  (2, "pen", L(3, "multiple edges: B–D twice, both count"), "multiple edges", ""),
  (3, "pen", L(4, "loop at D adds " + hl("2") + ": deg D = 2 + 2 = 4"), "That's a loop", ""),
  (4, "pen", L(5, "isolated vertex: deg E = 0"), "isolated vertex", ""),]))
SCENES.append(dict(padtop=60, beats=[
    "Now add up all the degrees. Two plus four plus two plus four plus zero is twelve.",
    "Count the edges. A B, A C, B C, two between B and D, and the loop. That's six edges. And twelve is exactly two times six.",
    "That's no accident. Every edge has two ends, so every edge adds exactly two to the total degree. A loop too: both its ends are at the same vertex.",
    "So the sum of the degrees is always twice the number of edges. Which means the sum of the degrees is always even."],
  label="The degree sum", right=G1, right_beat=0, right_at="add up all the degrees", els=[
  (0, "up",  '<div class="mono">Add up the degrees</div>', None, ""),
  (0, "pen", L(1, "2 + 4 + 2 + 4 + 0 = 12"), "Two plus four", ""),
  (1, "pen", L(2, "edges: AB, AC, BC, BD, BD, loop = 6"), "Count the edges", ""),
  (1, "pen", L(3, "12 = 2 × 6 " + TICK), "two times six", ""),
  (2, "up",  '<div class="sm gap">every edge has two ends → adds 2 to the total</div>', "Every edge has two ends", ""),
  (3, "stamp", '<div class="answer">' + hl('sum of degrees = 2 × edges') + '</div>', "always twice the number of edges", ""),
  (3, "up",  '<div class="sm">so the sum of the degrees is always ' + hl('even') + '</div>', "always even", ""),]))
SCENES.append(dict(padtop=20, beats=[
    "Exam questions also expect you to name the type of graph. Here are three you need.",
    "A simple graph has no loops and no multiple edges. At most one edge joins any two vertices.",
    "A complete graph is a simple graph where every pair of vertices is joined. With four vertices, that's six edges.",
    "A bipartite graph splits its vertices into two groups, and every edge joins a vertex in one group to a vertex in the other. No edge stays inside a group.",
    "For complete graphs there's a shortcut. With n vertices, each one joins to n minus one others, but that counts every edge twice. So the number of edges is n times n minus one, all over two."],
  label="Types of graph", layout="cards", els=[
  (0, "up",  '<div class="mid">Name the type</div>', None, ""),
  (1, "card", '<div class="card"><div class="eq">simple</div>' + SIMPLE + '<div class="pen sm2">no loops, no multiple edges</div></div>', None, ""),
  (2, "card", '<div class="card"><div class="eq pn">complete</div>' + K4 + '<div class="pen sm2">every pair joined: 6 edges</div></div>', None, ""),
  (3, "card", '<div class="card"><div class="eq mr">bipartite</div>' + BIP + '<div class="pen sm2">edges only between {A, B} and {X, Y, Z}</div></div>', None, ""),
  (4, "up",  '<div class="sm">complete graph, n vertices: ' + hl('n(n − 1) ÷ 2') + ' edges</div>', "there's a shortcut", ""),]))
SCENES.append(dict(padtop=10, beats=[
    "Example one. Drawing a network from a table. The table gives the road distances in kilometres between five towns. A dash means there's no direct road.",
    "Draw a vertex for each town. Then each number in one half of the table becomes an edge. P to Q is twelve, P to R is eight, Q to R is five.",
    "Q to S is nine, R to T is fourteen, and S to T is six. The table is symmetric, so read only one half of it, or you'll draw every road twice.",
    "A graph with numbers on its edges is a weighted graph. The weights can be distances, times or costs. The total length of these roads is fifty four kilometres.",
    "And if some roads were one way, those edges would become arrows. That's a directed graph, or digraph."],
  label="Network from a table", right=ROADS, right_beat=1, right_at="Draw a vertex", els=[
  (0, "up",  '<div class="mono">Example 1 · from a table</div>', None, ""),
  (0, "up",  '<div>' + DIST_TABLE + '</div>', "The table gives", ""),
  (2, "up",  '<div class="sm gap">symmetric table: read one half only</div>', "read only one half", ""),
  (3, "pen", L(1, hl("weighted graph") + ": total = 12 + 8 + 5 + 9 + 14 + 6 = 54 km", "wl s"), "weighted graph", ""),
  (4, "pen", L(2, "one-way roads → arrows: a " + hl("directed graph"), "wl s"), "those edges would become arrows", ""),]))
SCENES.append(dict(padtop=30, beats=[
    "Example two. Drawing a network from a map. Each Australian state and territory is a vertex, and an edge joins two of them if they share a land border.",
    "Western Australia borders the Northern Territory and South Australia. The Northern Territory also borders South Australia and Queensland. South Australia borders Queensland, New South Wales and Victoria too.",
    "Queensland borders New South Wales. New South Wales borders Victoria, and it completely surrounds the A C T. And Tasmania has no land border, so it's an isolated vertex.",
    "That's ten edges. Check it with the degree sum. Two, three, five, three, four, two, one and zero add to twenty, which is two times ten. It checks out.",
    "Notice the network doesn't care about shape or distance. It only shows which places are connected."],
  label="Network from a map", right=AUS, right_beat=0, right_at="Each Australian state", els=[
  (0, "up",  '<div class="mono">Example 2 · from a map</div>', None, ""),
  (0, "up",  '<div class="sm">vertex = state or territory · edge = shared land border</div>', "an edge joins two", ""),
  (1, "pen", S(1, "WA: NT, SA · NT: SA, QLD · SA: QLD, NSW, VIC"), "Western Australia borders", ""),
  (2, "pen", S(2, "QLD: NSW · NSW: VIC, ACT · TAS: none"), "Queensland borders", ""),
  (3, "pen", S(3, "10 edges · degrees 2+3+5+3+4+2+1+0 = 20"), "That's ten edges", ""),
  (3, "pen", S(4, "20 = 2 × 10 " + TICK), "two times ten", ""),
  (4, "up",  '<div class="sm gap">a network shows ' + hl('connections') + ', not shape or distance</div>', "doesn't care about shape", ""),]))
SCENES.append(dict(padtop=90, beats=[
    "Back to the challenge. Five vertices with degrees three, three, two, two and one.",
    "Add the degrees. Three plus three plus two plus two plus one is eleven.",
    "But the sum of the degrees must be twice the number of edges, so it must be even. Eleven is odd.",
    "So that graph is impossible. There's no point drawing at all. And here's the quick way to see it: a graph always has an even number of odd degree vertices. This list has three odd degrees, three, three and one. So it's out."],
  label="Back to the hook", els=[
  (0, "up",  '<div class="mono">Back to the hook</div>', None, ""),
  (0, "pen", P("Degrees: 3, 3, 2, 2, 1", "pen big"), "Five vertices with degrees", ""),
  (1, "pen", L(1, "3 + 3 + 2 + 2 + 1 = 11"), "Add the degrees", ""),
  (2, "pen", L(2, "sum of degrees = 2 × edges → must be even"), "must be twice", ""),
  (2, "pen", L(3, "11 is odd " + CROSS), "Eleven is odd", ""),
  (3, "stamp", '<div class="answer">' + hl('Impossible') + '</div>', "that graph is impossible", ""),
  (3, "up",  '<div class="sm">odd-degree vertices always come in an ' + hl('even number') + ' · here there are 3</div>', "even number of odd degree vertices", ""),]))
SCENES.append(dict(padtop=110, beats=[
    "Now, the mistakes that cost marks.",
    "Mistake one. Counting a loop as one towards the degree. Think back to vertex D, with its loop and two other edges. Students say D has degree three.",
    "A loop has two ends, and both are at D, so it adds two. D has degree four.",
    "Mistake two. Counting the edges of a complete graph with five vertices. Each vertex joins to four others, so students write five times four, which is twenty.",
    "That counts every edge twice, once from each end. Divide by two. Five times four over two is ten edges."],
  label="Mistakes that cost marks", layout="mistakes", els=[
  (0, "up",  '<div class="mid mr">Mistakes that cost marks</div>', None, ""),
  (1, "up",  '<div class="mono gap">Mistake 1 · a loop counted once</div>', None, ""),
  (1, "pen", '<div class="mrow"><div class="wrong">' + CROSS + '<span class="pen">' + strike('deg D = 2 + 1 = 3') + '</span></div></div>', "Students say", ""),
  (2, "pen", '<div class="mrow"><div class="right">' + TICK + '<span class="pen">a loop adds 2: deg D = 2 + 2 = 4</span></div></div>', "so it adds two", ""),
  (3, "up",  '<div class="mono gap">Mistake 2 · complete graph edges</div>', None, ""),
  (3, "pen", '<div class="mrow"><div class="wrong">' + CROSS + '<span class="pen">' + strike('5 vertices: 5 × 4 = 20 edges') + '</span></div></div>', "students write", ""),
  (4, "pen", '<div class="mrow"><div class="right">' + TICK + '<span class="pen">5 × 4 ÷ 2 = 10 edges</span></div></div>', "Divide by two", ""),]))
SCENES.append(dict(padtop=40, beats=[
    "Here's an exam style question. Part a. A complete graph has six vertices. How many edges does it have? Part b. What is the degree of each vertex? Part c. Is it possible to draw a graph with seven vertices, each of degree three?",
    "Pause the video and have a go first.",
    "Welcome back. Part a. Use n times n minus one, over two, with n equal to six. Six times five is thirty, and thirty over two is fifteen edges.",
    "Part b. In a complete graph, each vertex is joined to every other vertex. There are five others, so each vertex has degree five. Check: six vertices times five is thirty, which is two times fifteen.",
    "Part c. Seven vertices of degree three give a degree sum of seven times three, which is twenty one. That's odd, but the degree sum must be even. So no, it's impossible."],
  label="Exam-style question", pause=1, els=[
  (0, "up",  '<div class="qbox"><span class="tag small">Exam-style</span><span class="qtext">(a) A complete graph has 6 vertices. How many edges? (b) What is the degree of each vertex? (c) Can a graph have 7 vertices, each of degree 3?</span></div>', None, ""),
  (2, "pen", L(1, "(a) 6 × 5 ÷ 2 = 30 ÷ 2 = " + hl("15 edges"), "wl s"), "Six times five", ""),
  (3, "pen", L(2, "(b) joined to 5 others: degree " + hl("5"), "wl s"), "each vertex has degree five", ""),
  (3, "pen", L(3, "check: 6 × 5 = 30 = 2 × 15 " + TICK, "wl s"), "Check", ""),
  (4, "pen", L(4, "(c) 7 × 3 = 21, odd", "wl s"), "seven times three", ""),
  (4, "pen", L(5, "degree sum must be even → " + hl("impossible"), "wl s"), "it's impossible", ""),]))
SCENES.append(dict(padtop=150, beats=[
    "So, the key terms in one line each. The degree of a vertex counts its edges, and a loop counts twice. The sum of the degrees is twice the number of edges. And a complete graph with n vertices has n times n minus one over two edges.",
    "Next up in the playlist is planar graphs and Euler's formula, where you'll find out when a graph can be drawn with no edges crossing.",
    "And if you want more practice questions like these, the Show Your Working study guide for your course is linked below. See you in the next one."],
  label="Summary", layout="center", els=[
  (0, "up",  '<div class="srow"><span class="eq">degree</span><span class="sm">edges at a vertex · a loop counts 2</span></div>', "The degree of a vertex", ""),
  (0, "up",  '<div class="srow"><span class="eq pn">sum = 2e</span><span class="sm">so the degree sum is always even</span></div>', "twice the number of edges", ""),
  (0, "up",  '<div class="srow"><span class="eq mr">n(n − 1) ÷ 2</span><span class="sm">edges in a complete graph</span></div>', "a complete graph", ""),
  (1, "stamp", '<div class="tag gap">Next up: Planar graphs and Euler\'s formula →</div>', None, ""),]))

YT = dict(
    title="Network Key Terms: Spot an Impossible Graph in 2 Seconds",
    hook="Graphs and networks key terms explained: vertices, edges, the degree of a vertex, loops and multiple edges, the sum of degrees rule, the number of edges in a complete graph, simple, bipartite, weighted and directed graphs, and how to draw a network from a table or a map.",
    chapters=["Can you draw this graph?", "Vertices, edges and degree", "The sum of the degrees",
              "Simple, complete and bipartite graphs", "Drawing a network from a table", "Drawing a network from a map",
              "Back to the hook: why it's impossible", "Common mistakes that cost marks", "Exam-style question", "Summary"],
    covered=["Vertices, edges, degree, loops, multiple edges and isolated vertices",
             "The sum of the degrees is twice the number of edges",
             "Simple, complete and bipartite graphs; edges in a complete graph",
             "Weighted and directed graphs",
             "Drawing a network from a table of distances and from a map"],
    assumes="nothing beyond basic arithmetic",
    problems=[(0, "Draw a graph with five vertices of degrees 3, 3, 2, 2 and 1."),
              (4, "Draw a weighted network from a table of road distances."),
              (5, "Draw a network of Australian states and territories that share a land border."),
              (8, "Find the edges and degrees of a complete graph with 6 vertices; can 7 vertices all have degree 3?")],
    tags=["graphs and networks", "network terminology", "degree of a vertex", "sum of degrees", "complete graph",
          "bipartite graph", "simple graph", "weighted graph", "directed graph", "networks general maths", "general maths"],
    hashtags=["maths", "networks", "generalmaths"],
)
THUMB = dict(title_a="NETWORK ", title_b="TERMS", pen="degrees 3, 3, 2, 2, 1?",
             head='CAN\'T <span class="hlwrap">DRAW IT<b></b></span>',
             stamp_big="sum = 2e", stamp_small="degrees")
SHORTS = [dict(title="Why this graph can never be drawn", scenes=[0, 6],
               caption_hook="Don't even try drawing this graph.")]
