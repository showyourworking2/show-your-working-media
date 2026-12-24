"""Walks, trails, paths, circuits and cycles (NET04)."""
from lib import TICK, CROSS, hl, strike, num, table

ID = "NET04"
TITLE = "Walks, trails, paths, circuits and cycles"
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

# values used on screen (checked in work/NET04/check.py)
G_POS = {"B": (90, 80), "C": (90, 300), "A": (280, 190), "D": (470, 80), "E": (470, 300), "F": (470, 460)}
G_EDGES = [("A", "B"), ("B", "C"), ("C", "A"), ("A", "D"), ("D", "E"), ("E", "A"), ("E", "F")]
ROUTES = {                      # route: what it is (most specific name)
    "ABCAD": "trail",           # hook
    "ABCAB": "walk",
    "BCADEF": "path",
    "ABCADEA": "circuit",
    "ADEA": "cycle",
    "BACAD": "walk",            # mistake 2: AC then CA is the same edge
}
G_BRIDGES = [("E", "F")]
X_POS = {"P": (90, 90), "Q": (420, 90), "R": (420, 340), "S": (90, 340), "T": (90, 480)}
X_EDGES = [("P", "Q"), ("Q", "R"), ("R", "S"), ("S", "P"), ("P", "R"), ("S", "T")]
X_ROUTES = {"PQRSP": "cycle", "PRQPST": "trail"}
X_BRIDGES = [("S", "T")]

G = net("n1", 560, 510, G_POS, G_EDGES)
G_BRIDGE = net("n2", 560, 510, G_POS, G_EDGES, hot=[("E", "F")], dashed=[("E", "F")])
X = net("n3", 520, 530, X_POS, X_EDGES)

def dash(r): return " ".join(r)
NAMES_TABLE = table([["", "repeat edges?", "repeat vertices?", "start = end?"],
                     ["walk", "yes", "yes", "either"],
                     ["trail", "no", "yes", "either"],
                     ["path", "no", "no", "no"],
                     ["circuit", "no", "yes", "yes"],
                     ["cycle", "no", "only start = end", "yes"]]).replace('<table class="tbl">', '<table class="tbl" style="font-size:32px">')

SCENES = []
SCENES.append(dict(padtop=70, beats=[
    "Here's a route through this network. A, B, C, A, D.",
    "Is it a walk, a trail or a path? Plenty of students say path, because it doesn't use any road twice.",
    "It isn't a path. These five words sound alike, but each one has a strict rule. By the end of this video you'll name any route in seconds, and you'll know exactly why this one isn't a path."],
  label="The hook", right=G, right_beat=0, right_at="this network", els=[
  (0, "up",  '<div class="mono">Networks · routes</div>', None, ""),
  (0, "pen", P("A B C A D"), "A, B, C, A, D", ""),
  (1, "up",  '<div class="sm">walk? trail? path?</div>', "Is it a walk", ""),
  (2, "stamp", '<div class="tag">Not a path.</div>', "It isn't a path", ""),
  (2, "up",  '<div class="sm gap">walk · trail · path · circuit · cycle</div>', "five words", ""),]))
SCENES.append(dict(padtop=50, beats=[
    "Start with the most general word. A walk is any route that follows the edges, one after another. Anything goes: you can repeat vertices and you can repeat edges.",
    "For example, A, B, C, A, B. It goes round the triangle and then uses the edge A B a second time. That's allowed in a walk.",
    "The length of a walk is the number of edges it uses, counting repeats. This walk has length four.",
    "Every other word in this video is a walk with an extra rule."],
  label="Walks", right=G, right_beat=0, right_at="A walk is", els=[
  (0, "up",  '<div class="mono">Walk</div>', None, ""),
  (0, "pen", L(1, hl("walk") + ": any route along edges, repeats allowed"), "A walk is any route", ""),
  (1, "pen", L(2, "A B C A B: edge AB used twice, still a walk"), "For example", ""),
  (2, "pen", L(3, "length = number of edges = 4"), "The length of a walk", ""),
  (3, "up",  '<div class="sm gap">every other word = a walk + one extra rule</div>', "Every other word", ""),]))
SCENES.append(dict(padtop=40, beats=[
    "A trail is a walk with no repeated edges. You can visit a vertex again, but you can't use any edge twice.",
    "A path is stricter. A path is a walk with no repeated vertices. Each vertex appears once at most.",
    "For example, B, C, A, D, E, F. Six different vertices, so it's a path. And because no vertex repeats, no edge can repeat either.",
    "So every path is a trail, and every trail is a walk. When a question asks you to name a route, give the most specific word that fits."],
  label="Trails and paths", right=G, right_beat=0, right_at="A trail is", els=[
  (0, "up",  '<div class="mono">Trail and path</div>', None, ""),
  (0, "pen", L(1, hl("trail") + ": no repeated edges"), "A trail is a walk", ""),
  (1, "pen", L(2, hl("path") + ": no repeated vertices"), "A path is a walk", ""),
  (2, "pen", L(3, "B C A D E F: all different, a path"), "For example", ""),
  (3, "up",  '<div class="sm gap">path ⊂ trail ⊂ walk · name the most specific</div>', "every path is a trail", ""),]))
SCENES.append(dict(padtop=40, beats=[
    "Now the closed versions, which start and finish at the same vertex.",
    "A circuit is a trail that starts and finishes at the same vertex. No repeated edges, but a vertex can come up more than once along the way.",
    "For example, A, B, C, A, D, E, A. It goes round one triangle, then the other. That's six edges, no edge is used twice, and it ends where it started. So it's a circuit. A does come up in the middle, but in a circuit that's allowed.",
    "A cycle is a path that returns to its start. No repeated vertices, except that the first and last are the same.",
    "For example, A, D, E, A. Every vertex is different until you get back to A. That's a cycle. And every cycle is also a circuit."],
  label="Circuits and cycles", right=G, right_beat=0, right_at="closed versions", els=[
  (0, "up",  '<div class="mono">Closed routes</div>', None, ""),
  (1, "pen", L(1, hl("circuit") + ": closed trail, no repeated edges"), "A circuit is a trail", ""),
  (2, "pen", L(2, "A B C A D E A: closed, no repeated edge → circuit"), "For example, A, B, C", ""),
  (3, "pen", L(3, hl("cycle") + ": closed path, only start = end repeats"), "A cycle is a path", ""),
  (4, "pen", L(4, "A D E A → cycle"), "For example, A, D, E, A", ""),
  (4, "up",  '<div class="sm gap">every cycle is also a circuit</div>', "every cycle is also a circuit", ""),]))
SCENES.append(dict(padtop=40, beats=[
    "Here are all five side by side. Read across each row.",
    "A walk can repeat anything. A trail can't repeat edges. A path can't repeat vertices.",
    "A circuit is a closed trail, and a cycle is a closed path.",
    "To name a route, ask three questions in order. Does an edge repeat? Does a vertex repeat, apart from the start and finish? Does it end where it started?"],
  label="Side by side", els=[
  (0, "up",  '<div class="mono">The five words</div>', None, ""),
  (0, "up",  '<div>' + NAMES_TABLE + '</div>', "side by side", ""),
  (3, "up",  '<div class="sm gap">ask: ' + hl('edge repeat?') + ' → ' + hl('vertex repeat (apart from start and finish)?') + ' → ' + hl('closed?') + '</div>', "ask three questions", ""),]))
SCENES.append(dict(padtop=40, beats=[
    "Two more terms. A graph is connected if there's a path between every pair of vertices. This graph is connected: it's all in one piece.",
    "A bridge is an edge that, if you remove it, leaves the graph disconnected.",
    "Remove E F, and F is cut off from everything else. So E F is a bridge.",
    "Now remove any other edge, say A D. You can still get from A to D the long way round, through E. So A D isn't a bridge.",
    "Here's the quick test. An edge that's part of a cycle is never a bridge, because the rest of the cycle gives you another way round."],
  label="Connected graphs and bridges", right=G, right_beat=0, right_at="Two more terms", els=[
  (0, "up",  '<div class="mono">Connected · bridge</div>', None, ""),
  (0, "pen", L(1, hl("connected") + ": a path between every pair"), "A graph is connected if", ""),
  (1, "pen", L(2, hl("bridge") + ": remove it → disconnected"), "A bridge is an edge", ""),
  (2, "pen", L(3, "remove EF: F cut off → bridge"), "Remove E F", ""),
  (3, "pen", L(4, "remove AD: still A → E → D → not a bridge"), "remove any other edge", ""),
  (4, "up",  '<div class="sm gap">an edge in a cycle is ' + hl('never') + ' a bridge</div>', "never a bridge", ""),]))
SCENES.append(dict(padtop=60, beats=[
    "Back to the hook. A, B, C, A, D. Ask the three questions.",
    "Does an edge repeat? The edges are A B, B C, C A and A D. All different. So it's at least a trail.",
    "Does a vertex repeat? Yes. A appears twice. So it's not a path.",
    "Does it end where it started? No, it starts at A and ends at D. So it's not a circuit either. The answer is a trail."],
  label="Back to the hook", right=G, right_beat=0, right_at="Back to the hook", els=[
  (0, "up",  '<div class="mono">Back to the hook</div>', None, ""),
  (0, "pen", P("A B C A D", "pen big"), "A, B, C, A, D", ""),
  (1, "pen", L(1, "edges AB, BC, CA, AD: no repeats " + TICK), "Does an edge repeat", ""),
  (2, "pen", L(2, "A appears twice → not a path " + CROSS), "Does a vertex repeat", ""),
  (3, "pen", L(3, "starts A, ends D → not closed"), "Does it end where it started", ""),
  (3, "stamp", '<div class="answer">' + hl('a trail') + '</div>', "The answer is a trail", ""),]))
SCENES.append(dict(padtop=110, beats=[
    "Now, the mistakes that cost marks.",
    "Mistake one. Calling A, B, C, A, D, E, A a cycle, because it starts and finishes at A.",
    "A also appears in the middle, so a vertex repeats. It's a circuit, not a cycle.",
    "Mistake two. Calling B, A, C, A, D a trail, because no pair of letters is written twice.",
    "A C and C A are the same edge, travelled both ways. So an edge repeats, and it's only a walk."],
  label="Mistakes that cost marks", layout="mistakes", els=[
  (0, "up",  '<div class="mid mr">Mistakes that cost marks</div>', None, ""),
  (1, "up",  '<div class="mono gap">Mistake 1 · closed means cycle</div>', None, ""),
  (1, "pen", '<div class="mrow"><div class="wrong">' + CROSS + '<span class="pen">' + strike('A B C A D E A is a cycle') + '</span></div></div>', "Calling A, B, C", ""),
  (2, "pen", '<div class="mrow"><div class="right">' + TICK + '<span class="pen">A repeats in the middle → circuit</span></div></div>', "It's a circuit", ""),
  (3, "up",  '<div class="mono gap">Mistake 2 · AC and CA look different</div>', None, ""),
  (3, "pen", '<div class="mrow"><div class="wrong">' + CROSS + '<span class="pen">' + strike('B A C A D is a trail') + '</span></div></div>', "Calling B, A, C", ""),
  (4, "pen", '<div class="mrow"><div class="right">' + TICK + '<span class="pen">AC = CA: edge repeats → walk</span></div></div>', "the same edge", ""),]))
SCENES.append(dict(padtop=20, beats=[
    "Here's an exam style question, using this graph. Part a. Name the route P, Q, R, S, P. Part b. Name the route P, R, Q, P, S, T. Part c. Which edge is a bridge?",
    "Pause the video and have a go first.",
    "Welcome back. Part a. P Q R S P uses four different edges, no vertex repeats apart from P at the start and finish, and it finishes where it started. That's a cycle.",
    "Part b. The edges are P R, R Q, Q P, P S and S T. All different, so no edge repeats. But P appears twice, and it ends at T, not P. So it's a trail.",
    "Part c. Remove S T, and T is cut off. Every other edge is part of a cycle, so S T is the only bridge."],
  label="Exam-style question", pause=1, right=X, right_beat=0, right_at="using this graph", els=[
  (0, "up",  '<div class="qbox"><span class="tag small">Exam-style</span><span class="qtext">(a) Name the route P Q R S P. (b) Name the route P R Q P S T. (c) Which edge is a bridge?</span></div>', None, ""),
  (2, "pen", L(1, "(a) no repeats, closed → " + hl("cycle"), "wl s"), "That's a cycle", ""),
  (3, "pen", L(2, "(b) PR, RQ, QP, PS, ST: no edge repeats", "wl s"), "The edges are", ""),
  (3, "pen", L(3, "P twice, ends at T → " + hl("trail"), "wl s"), "So it's a trail", ""),
  (4, "pen", L(4, "(c) remove ST: T cut off → " + hl("ST"), "wl s"), "Remove S T", ""),]))
SCENES.append(dict(padtop=150, beats=[
    "So, the five routes in one line each. A walk can repeat anything. A trail never repeats an edge, and a path never repeats a vertex. A circuit is a closed trail, and a cycle is a closed path. And a bridge is an edge that disconnects the graph when it's removed.",
    "Next up in the playlist is shortest paths, where you'll find the quickest route through a weighted network using Dijkstra's algorithm.",
    "And if you want more practice questions like these, the Show Your Working study guide for your course is linked below. See you in the next one."],
  label="Summary", layout="center", els=[
  (0, "up",  '<div class="srow"><span class="eq">walk</span><span class="sm">repeats allowed</span></div>', "A walk can repeat anything", ""),
  (0, "up",  '<div class="srow"><span class="eq pn">trail · path</span><span class="sm">no repeated edges · no repeated vertices</span></div>', "A trail never repeats", ""),
  (0, "up",  '<div class="srow"><span class="eq mr">circuit · cycle</span><span class="sm">closed trail · closed path</span></div>', "A circuit is a closed trail", ""),
  (0, "up",  '<div class="srow"><span class="eq">bridge</span><span class="sm">remove it → disconnected</span></div>', "a bridge is an edge", ""),
  (1, "stamp", '<div class="tag gap">Next up: Shortest path (inspection and Dijkstra\'s algorithm) →</div>', None, ""),]))

YT = dict(
    title="Walks, Trails, Paths, Circuits, Cycles in 3 Questions",
    hook="Walks, trails, paths, circuits and cycles in graphs and networks: the definitions side by side, how to name any route, and how to spot a bridge in a connected graph.",
    chapters=["Walk, trail or path?", "Walks", "Trails and paths", "Circuits and cycles", "All five side by side",
              "Connected graphs and bridges", "Back to the hook: it's a trail", "Common mistakes that cost marks",
              "Exam-style question", "Summary"],
    covered=["Walks and the length of a walk",
             "Trails (no repeated edges) and paths (no repeated vertices)",
             "Circuits (closed trails) and cycles (closed paths)",
             "Naming a route with three questions",
             "Connected graphs and bridges"],
    assumes="graph terms: vertices, edges and degree",
    problems=[(0, "Is the route A, B, C, A, D a walk, a trail or a path?"),
              (8, "Name the routes P Q R S P and P R Q P S T, and find the bridge.")],
    tags=["walks trails paths", "walk trail path circuit cycle", "difference between trail and path", "circuit vs cycle",
          "bridge graph theory", "connected graph", "graphs and networks", "networks general maths", "general maths"],
    hashtags=["maths", "networks", "generalmaths"],
)
THUMB = dict(title_a="TRAIL OR ", title_b="PATH?", pen="A B C A D",
             head='SPOT THE <span class="hlwrap">REPEAT<b></b></span>',
             stamp_big="5", stamp_small="routes")
SHORTS = [dict(title="Trail or path? The rule that catches students out", scenes=[0, 6],
               caption_hook="It doesn't repeat a road. It's still not a path.")]
