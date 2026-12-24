"""Adjacency matrices (NET02)."""
from lib import TICK, CROSS, hl, strike, num, table

ID = "NET02"
TITLE = "Adjacency matrices"
FOOTER = "Networks"

INK = "#1F3A7A"
def L(n, t, c="wl"): return '<div class="%s">' % c + num(n) + '<span class="pen">' + t + '</span></div>'
def P(t, c="pen huge"): return '<div class="%s">%s</div>' % (c, t)
def mx(rows, name=""):
    cells = "".join("<tr>" + "".join('<td style="padding:2px 18px;text-align:center">%s</td>' % c for c in r) + "</tr>" for r in rows)
    br = ('<span style="display:inline-block;width:16px;align-self:stretch;border:5px solid #1F3A7A;border-%s:none"></span>')
    return ('<span style="display:inline-flex;align-items:center;vertical-align:middle">' + (name and name + " =&nbsp;") + br % "right"
            + '<table style="border-collapse:collapse;line-height:1.15">' + cells + "</table>" + br % "left" + "</span>")
def lab(names, M, extra=None):
    """Adjacency matrix as a labelled table (row = from, column = to)."""
    head = [""] + names + ([extra[0]] if extra else [])
    rows = [[n] + list(r) + ([extra[1][i]] if extra else []) for i, (n, r) in enumerate(zip(names, M))]
    return table([head] + rows)
def net(gid, w, h, pos, edges, directed=False):
    """Network diagram: pos = {name: (x, y)}; edges = [(a, b)] or [(a, b, bend)] (bend curves the edge, for multiple edges)."""
    import math
    r = 38
    out = [f'<svg id="{gid}" width="{w}" height="{h}" viewBox="0 0 {w} {h}">',
           f'<defs><marker id="{gid}a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto">'
           f'<path d="M0,0 L10,5 L0,10 z" fill="{INK}"/></marker></defs>']
    m = f' marker-end="url(#{gid}a)"' if directed else ""
    for e in edges:
        a, b = e[0], e[1]; bend = e[2] if len(e) > 2 else 0
        (x1, y1), (x2, y2) = pos[a], pos[b]
        d = math.hypot(x2 - x1, y2 - y1); ux, uy = (x2 - x1) / d, (y2 - y1) / d
        if not bend:
            out.append(f'<line x1="{x1 + ux*r:.0f}" y1="{y1 + uy*r:.0f}" x2="{x2 - ux*(r+4):.0f}" y2="{y2 - uy*(r+4):.0f}" stroke="{INK}" stroke-width="5"{m}/>')
            continue
        cx, cy = (x1 + x2) / 2 - uy * bend, (y1 + y2) / 2 + ux * bend
        d1 = math.hypot(cx - x1, cy - y1); d2 = math.hypot(x2 - cx, y2 - cy)
        sx, sy = x1 + (cx - x1) / d1 * r, y1 + (cy - y1) / d1 * r
        ex, ey = x2 - (x2 - cx) / d2 * (r + 4), y2 - (y2 - cy) / d2 * (r + 4)
        out.append(f'<path d="M{sx:.0f},{sy:.0f} Q{cx:.0f},{cy:.0f} {ex:.0f},{ey:.0f}" fill="none" stroke="{INK}" stroke-width="5"{m}/>')
    for n, (x, y) in pos.items():
        out.append(f'<circle cx="{x}" cy="{y}" r="{r}" fill="#FFFDF5" stroke="{INK}" stroke-width="5"/>'
                   f'<text x="{x}" y="{y + 14}" text-anchor="middle" font-size="40" font-weight="700" fill="{INK}">{n}</text>')
    return "".join(out) + "</svg>"

# values used on screen (checked in work/NET02/check.py)
NAMES_T = ["A", "B", "C", "D"]                                   # hook: four towns, every pair joined
T = [[0, 1, 1, 1], [1, 0, 1, 1], [1, 1, 0, 1], [1, 1, 1, 0]]
T2 = [[3, 2, 2, 2], [2, 3, 2, 2], [2, 2, 3, 2], [2, 2, 2, 3]]
NAMES_G = ["P", "Q", "R", "S"]                                   # undirected, two edges between Q and R
G = [[0, 1, 1, 0], [1, 0, 2, 0], [1, 2, 0, 1], [0, 0, 1, 0]]
G_DEG = [2, 3, 4, 1]
NAMES_D = ["J", "K", "L", "M"]                                   # digraph
D = [[0, 1, 1, 0], [0, 0, 1, 0], [1, 0, 0, 1], [0, 1, 0, 0]]
D_OUT, D_IN = [2, 1, 2, 1], [1, 2, 2, 1]
NAMES_H = ["A", "B", "C"]                                        # matrix -> graph
H = [[0, 2, 1], [2, 0, 0], [1, 0, 0]]
NAMES_E = ["A", "B", "C", "D"]                                   # exam digraph
E = [[0, 1, 0, 1], [0, 0, 1, 1], [1, 0, 0, 0], [0, 0, 1, 0]]

TOWNS = net("n1", 540, 480, {"A": (110, 110), "B": (430, 110), "C": (110, 370), "D": (430, 370)},
            [("A", "B"), ("A", "C"), ("A", "D"), ("B", "C"), ("B", "D"), ("C", "D")])
GRAPH_G = net("n2", 540, 520, {"P": (100, 100), "Q": (440, 100), "R": (270, 300), "S": (270, 470)},
              [("P", "Q"), ("P", "R"), ("Q", "R", 34), ("Q", "R", -34), ("R", "S")])
GRAPH_D = net("n3", 540, 480, {"J": (110, 110), "K": (430, 110), "L": (110, 370), "M": (430, 370)},
              [("J", "K"), ("K", "L"), ("J", "L", 40), ("L", "J", 40), ("M", "K"), ("L", "M")], directed=True)
GRAPH_H = net("n4", 540, 400, {"A": (270, 90), "B": (110, 320), "C": (430, 320)},
              [("A", "B", 34), ("A", "B", -34), ("A", "C")])
GRAPH_E = net("n5", 520, 460, {"A": (110, 110), "B": (410, 110), "C": (410, 350), "D": (110, 350)},
              [("A", "B"), ("A", "D"), ("B", "C"), ("B", "D"), ("C", "A"), ("D", "C")], directed=True)

def S(n, t, px=46): return '<div class="wl s">' + num(n) + '<span class="pen" style="font-size:%dpx">' % px + t + '</span></div>'
SCENES = []
SCENES.append(dict(padtop=40, beats=[
    "Four towns. Every pair of towns is joined by one road.",
    "How many different ways can you drive from A to D using exactly three roads? You can revisit towns and reuse roads.",
    "Most people start listing routes and lose count. You don't have to. One matrix, multiplied by itself, gives you the answer, and by the end of this video you'll get it in under a minute."],
  label="The hook", right=TOWNS, right_beat=0, right_at="Four towns", els=[
  (0, "up",  '<div class="mono">Networks · exam favourite</div>', None, ""),
  (1, "pen", P("A → D in exactly 3 roads?", "pen"), "How many different ways", ""),
  (1, "up",  '<div class="sm">Revisiting towns and reusing roads is allowed.</div>', "reuse roads", ""),
  (2, "stamp", '<div class="tag">Don\'t list them.</div>', "lose count", ""),
  (2, "up",  '<div class="big gap">' + hl('T³') + '</div>', "One matrix", ""),]))
SCENES.append(dict(padtop=40, beats=[
    "An adjacency matrix records a graph as a table of numbers. There's one row and one column for each vertex.",
    "The entry in row P, column Q is the number of edges joining P and Q. Here, P and Q are joined by one edge, so that entry is one.",
    "Q and R are joined by two edges, so row Q, column R is two. Multiple edges are counted, not just ticked off.",
    "Fill in the rest the same way. There are no loops, so the leading diagonal is all zeros. And every edge goes both ways, so the matrix is symmetric.",
    "One more thing. When there are no loops, add along a row and you get the degree of that vertex. P has degree two, Q three, R four and S one."],
  label="Graph to matrix", right=GRAPH_G, right_beat=0, right_at="records a graph", els=[
  (0, "up",  '<div class="mono">Adjacency matrix</div>', None, ""),
  (1, "up",  '<div class="sm">row P, column Q = ' + hl('number of edges') + ' joining P and Q</div>', "is the number of edges", ""),
  (3, "pen", '<div class="gap">' + lab(NAMES_G, G) + '</div>', "Fill in the rest", ""),
  (3, "up",  '<div class="sm gap">diagonal all 0 · symmetric</div>', "symmetric", ""),
  (4, "up",  '<div class="sm">no loops: row total = ' + hl('degree') + ': P 2 · Q 3 · R 4 · S 1</div>', "add along a row", ""),]))
SCENES.append(dict(padtop=20, beats=[
    "Now a directed graph, where every edge is an arrow.",
    "The rule changes a little. The entry in row J, column K is the number of arrows going from J to K. Row is from, column is to.",
    "J has arrows to K and to L, so row J is zero, one, one, zero. K points to L. L points to J and to M. And M points to K.",
    "This matrix isn't symmetric. There's an arrow from J to K, but no arrow back from K to J.",
    "Row totals now give the number of arrows leaving each vertex. Column totals give the number arriving. Both lots add to six, the number of arrows."],
  label="Directed graphs", right=GRAPH_D, right_beat=0, right_at="directed graph", els=[
  (0, "up",  '<div class="mono">Directed graphs</div>', None, ""),
  (1, "up",  '<div class="sm">' + hl('row = from, column = to') + '</div>', "Row is from", ""),
  (2, "pen", '<div class="gap">' + lab(NAMES_D, D, ("out", D_OUT)) + '</div>', "J has arrows", ""),
  (3, "up",  '<div class="sm gap">J → K: 1, but K → J: 0 · not symmetric</div>', "isn't symmetric", ""),
  (4, "up",  '<div class="sm">column totals (in): J 1, K 2, L 2, M 1 · both total 6 = arrows</div>', "Column totals", ""),]))
SCENES.append(dict(padtop=0, beats=[
    "You also need to go the other way, from a matrix back to a graph.",
    "This matrix is symmetric with zeros on the diagonal, so it's an undirected graph with no loops. Draw the three vertices first.",
    "Row A, column B is two, so draw two edges between A and B.",
    "Row A, column C is one, so draw one edge between A and C. Row B, column C is zero, so there's no edge there.",
    "Check it. The total of all the entries is six, and that's twice the number of edges, because each edge is counted once from each end. Six over two is three edges. It matches."],
  label="Matrix to graph", right=GRAPH_H, right_beat=1, right_at="Draw the three vertices", els=[
  (0, "up",  '<div class="mono">Matrix to graph</div>', None, ""),
  (0, "pen", '<div>' + lab(NAMES_H, H) + '</div>', "from a matrix", ""),
  (1, "pen", S(1, "symmetric, diagonal 0 → undirected"), "This matrix is symmetric", ""),
  (2, "pen", S(2, "A–B: 2 edges"), "two edges", ""),
  (3, "pen", S(3, "A–C: 1 edge · B–C: none"), "Row A, column C", ""),
  (4, "pen", S(4, "sum of entries = 6 = 2 × 3 edges " + TICK), "Check it", ""),]))
SCENES.append(dict(padtop=40, beats=[
    "Now the powerful part. A walk is any route along edges, and you're allowed to repeat vertices and edges.",
    "Square the adjacency matrix. Each entry of G squared is the number of walks of length two between those vertices. That means walks using exactly two edges.",
    "For example, row Q, column S of G squared. Multiply row Q of G by column S of G. That's one times zero, plus zero times zero, plus two times one, plus zero times zero. That's two.",
    "And the graph agrees. Q to R to S, using either of the two edges between Q and R. Two walks.",
    "This keeps going. G cubed counts walks of length three, and G to the power n counts walks of length n."],
  label="Counting walks", right=GRAPH_G, right_beat=0, right_at="A walk is", els=[
  (0, "up",  '<div class="mono">Counting walks</div>', None, ""),
  (1, "up",  '<div class="big">' + hl('Gⁿ') + ' counts walks of length n</div>', "Square the adjacency matrix", ""),
  (2, "pen", L(1, "G², row Q, column S = row Q · column S"), "For example", ""),
  (2, "pen", L(2, "(1)(0) + (0)(0) + (2)(1) + (0)(0) = " + hl("2")), "That's one times zero", ""),
  (3, "pen", L(3, "Q → R → S, along either Q–R edge " + TICK), "And the graph agrees", ""),
  (4, "up",  '<div class="sm gap">G² → length 2 · G³ → length 3 · Gⁿ → length n</div>', "This keeps going", ""),]))
SCENES.append(dict(padtop=0, beats=[
    "Back to the four towns. Call their adjacency matrix T. Every pair is joined, so every entry of T is one, except the zeros on the diagonal.",
    "We need walks of length three, so we need T cubed, row A, column D.",
    "First, T squared. Every diagonal entry is three, and every other entry is two.",
    "Now multiply row A of T squared by column D of T. That's three times one, plus two times one, plus two times one, plus two times zero.",
    "Three plus two plus two plus zero is seven. There are seven walks from A to D using exactly three roads.",
    "And here they are, if you want to check. Seven, with no counting by hand."],
  label="Back to the hook", right=TOWNS, right_beat=0, right_at="four towns", els=[
  (0, "up",  '<div class="mono">Back to the hook</div>', None, ""),
  (0, "pen", '<div>' + '<div class="pen" style="font-size:40px">' + mx(T, "T") + '</div>' + '</div>', "Every pair is joined", ""),
  (1, "pen", S(1, "need T³, row A, column D"), "We need walks", ""),
  (2, "pen", S(2, "T²: diagonal 3, everything else 2"), "First, T squared", ""),
  (3, "pen", S(3, "A to D in T²·T = 3 + 2 + 2 + 0"), "Now multiply", ""),
  (4, "stamp", '<div class="answer">' + hl('7 walks') + '</div>', "is seven", ""),
  (5, "up",  '<div class="sm">ABAD · ABCD · ACAD · ACBD · ADAD · ADBD · ADCD</div>', "here they are", ""),]))
SCENES.append(dict(padtop=110, beats=[
    "Now, the mistakes that cost marks.",
    "Mistake one. Finding G squared by squaring each entry. Row Q, column R of G is two, so students write four.",
    "G squared means G times G, a matrix multiplication. Row Q times column R gives one. There's only one walk of length two from Q to R, through P.",
    "Mistake two. Writing a directed graph's matrix the wrong way round. For an arrow from J to K, students put the one in row K, column J.",
    "Row is from, column is to. An arrow from J to K goes in row J, column K."],
  label="Mistakes that cost marks", layout="mistakes", els=[
  (0, "up",  '<div class="mid mr">Mistakes that cost marks</div>', None, ""),
  (1, "up",  '<div class="mono gap">Mistake 1 · squaring each entry</div>', None, ""),
  (1, "pen", '<div class="mrow"><div class="wrong">' + CROSS + '<span class="pen">' + strike('G² entry Q, R = 2² = 4') + '</span></div></div>', "students write four", ""),
  (2, "pen", '<div class="mrow"><div class="right">' + TICK + '<span class="pen">G² = G × G: row Q · column R = 1</span></div></div>', "a matrix multiplication", ""),
  (3, "up",  '<div class="mono gap">Mistake 2 · arrows the wrong way</div>', None, ""),
  (3, "pen", '<div class="mrow"><div class="wrong">' + CROSS + '<span class="pen">' + strike('J → K: 1 in row K, column J') + '</span></div></div>', "students put the one", ""),
  (4, "pen", '<div class="mrow"><div class="right">' + TICK + '<span class="pen">J → K: 1 in row J, column K</span></div></div>', "goes in row J", ""),]))
SCENES.append(dict(padtop=0, beats=[
    "Here's an exam style question. A directed graph has the adjacency matrix M shown. Part a. How many arrows end at vertex C? Part b. How many walks of length two go from A to C? Part c. How many walks of length three start and finish at C?",
    "Pause the video and have a go first.",
    "Welcome back. Part a. Arrows ending at C are in column C. Column C is zero, one, zero, one, so two arrows end at C. They come from B and D.",
    "Part b. We need row A, column C of M squared. Multiply row A of M by column C of M. Row A is zero, one, zero, one, and column C is zero, one, zero, one.",
    "That's zero plus one plus zero plus one, which is two. The two walks are A to B to C, and A to D to C.",
    "Part c. We need row C, column C of M cubed. First, row C of M is one, zero, zero, zero, so row C of M squared is just row A of M: zero, one, zero, one. Multiply that by column C of M.",
    "Zero plus one plus zero plus one is two again. The walks are C to A to B to C, and C to A to D to C."],
  label="Exam-style question", pause=1, right='<div><span class="mono">M =</span>' + lab(NAMES_E, E) + '</div>', right_beat=0, right_at="adjacency matrix M", els=[
  (0, "up",  '<div class="qbox"><span class="tag small">Exam-style</span><span class="qtext">Directed graph, adjacency matrix below (row = from). (a) How many arrows end at C? (b) Walks of length 2 from A to C? (c) Walks of length 3 from C back to C?</span></div>', None, ""),
  (2, "pen", L(1, "column C: 0 + 1 + 0 + 1 = " + hl("2 arrows"), "wl s"), "Column C is", ""),
  (3, "pen", L(2, "M², row A, column C = (0, 1, 0, 1) · (0, 1, 0, 1)", "wl s"), "Part b", ""),
  (4, "pen", L(3, "= 0 + 1 + 0 + 1 = " + hl("2") + " · A→B→C, A→D→C", "wl s"), "which is two", ""),
  (5, "pen", L(4, "row C of M² = row A of M = (0, 1, 0, 1)", "wl s"), "Part c", ""),
  (5, "pen", L(5, "M³, row C, column C = (0, 1, 0, 1) · (0, 1, 0, 1)", "wl s"), "Multiply that by", ""),
  (6, "pen", L(6, "= " + hl("2") + " · C→A→B→C, C→A→D→C", "wl s"), "two again", ""),]))
SCENES.append(dict(padtop=150, beats=[
    "So, adjacency matrices in one line each. Each entry counts the edges joining two vertices. For a directed graph, row is from and column is to. And the matrix to the power n counts the walks of length n.",
    "Next up in the playlist is the key terms for graphs and networks, so you can name every part of a graph exactly the way exam questions do.",
    "And if you want more practice questions like these, the Show Your Working study guide for your course is linked below. See you in the next one."],
  label="Summary", layout="center", els=[
  (0, "up",  '<div class="srow"><span class="eq">entry</span><span class="sm">number of edges joining two vertices</span></div>', "Each entry counts", ""),
  (0, "up",  '<div class="srow"><span class="eq pn">row → col</span><span class="sm">directed: row is from, column is to</span></div>', "row is from", ""),
  (0, "up",  '<div class="srow"><span class="eq mr">Mⁿ</span><span class="sm">walks of length n</span></div>', "to the power n", ""),
  (1, "stamp", '<div class="tag gap">Next up: Graphs and networks: the key terms →</div>', None, ""),]))

YT = dict(
    title="Adjacency Matrix: Cube It, Count 7 Walks",
    hook="How to write the adjacency matrix of a graph or directed graph, draw a graph from its matrix, and use powers of the adjacency matrix to count walks of length 2, 3 or n between two vertices.",
    chapters=["How many routes from A to D?", "Graph to adjacency matrix", "Directed graphs: row is from, column is to",
              "Matrix to graph", "Counting walks with G²", "Back to the hook: T³",
              "Common mistakes that cost marks", "Exam-style question", "Summary"],
    covered=["Writing the adjacency matrix of an undirected graph, including multiple edges",
             "Row totals and degree; the sum of the entries is twice the number of edges",
             "Adjacency matrices of directed graphs: row is from, column is to",
             "Drawing a graph from its adjacency matrix",
             "Counting walks of length n with the nth power of the adjacency matrix"],
    assumes="matrix multiplication",
    problems=[(0, "Four towns are all joined to each other. How many walks of length 3 go from A to D?"),
              (3, "Draw the graph with a given adjacency matrix."),
              (4, "Use G² to count walks of length 2 from Q to S."),
              (7, "From a directed graph's adjacency matrix, count arrows into a vertex and walks of length 2 and 3.")],
    tags=["adjacency matrix", "adjacency matrices", "adjacency matrix directed graph", "counting walks matrix",
          "graphs and networks", "networks general maths", "matrix powers walks", "general maths", "networks"],
    hashtags=["maths", "networks", "generalmaths"],
)
THUMB = dict(title_a="ADJACENCY ", title_b="MATRICES", pen="T³",
             head="DON'T <span class=\"strike\">LIST<b></b></span> <span class=\"hlwrap\">ROUTES<b></b></span>",
             stamp_big="Mⁿ", stamp_small="walks")
SHORTS = [dict(title="Count routes in a network without listing them", scenes=[0, 5],
               caption_hook="Stop listing routes. Cube the matrix.")]
