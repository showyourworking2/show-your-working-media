"""Trees and minimum spanning trees (NET07)."""
ID = "NET07"
TITLE = "Trees and minimum spanning trees"
FOOTER = "Networks"
from lib import graph, bell, table, TICK, CROSS, hl, strike, frac, num
def L(n, t, c="wl"): return '<div class="%s">' % c + num(n) + '<span class="pen">' + t + '</span></div>'
def P(t, c="pen huge"): return '<div class="%s">%s</div>' % (c, t)
def mono(t, c="mono"): return '<div class="%s">%s</div>' % (c, t)
def res(t, c="res"): return '<div class="%s">' % c + TICK + '<span class="sm">' + t + '</span></div>'
def bad(t): return '<div class="mrow"><div class="wrong">' + CROSS + '<span class="pen">' + strike(t) + '</span></div></div>'
def good(t): return '<div class="mrow"><div class="right">' + TICK + '<span class="pen">' + t + '</span></div></div>'
def srow(a, b, c=""): return '<div class="srow"><span class="eq %s">%s</span><span class="sm">%s</span></div>' % (c, a, b)
def exam(t): return '<div class="qbox"><span class="tag small">Exam-style</span><span class="qtext">%s</span></div>' % t
def ans(t): return '<div class="answer">' + hl(t) + '</div>'
def nxt(t): return '<div class="tag gap">Next up: %s →</div>' % t
def tb(rows, px=36): return '<div>' + table(rows).replace('<table class="tbl">', '<table class="tbl" style="font-size:%dpx">' % px) + '</div>'
SIGN = "And if you want more practice questions like these, the Show Your Working study guide for your course is linked below. See you in the next one."
def S(label, beats, els, padtop=60, **kw):
    SCENES.append(dict(label=label, beats=beats, els=els, padtop=padtop, **kw))
def mistakes(intro_a, wa, ra, ta, intro_b, wb, rb, tb_, beats, anchors):
    S("Mistakes that cost marks", beats, [
      (0, "up", '<div class="mid mr">Mistakes that cost marks</div>', None, ""),
      (1, "up", mono("Mistake 1 · " + intro_a, "mono gap"), None, ""),
      (1, "pen", bad(wa), anchors[0], ""), (2, "pen", good(ra), anchors[1], ""),
      (3, "up", mono("Mistake 2 · " + intro_b, "mono gap"), None, ""),
      (3, "pen", bad(wb), anchors[2], ""), (4, "pen", good(rb), anchors[3], "")], padtop=100, layout="mistakes")
SCENES = []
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
V = {"A": (70, 260), "B": (240, 80), "C": (240, 440), "D": (440, 90), "E": (480, 430)}
W = [("A","B",4), ("A","C",2), ("B","C",1), ("B","D",5), ("C","D",8), ("C","E",10), ("D","E",3)]
def E_(ws): return [(a, b, 0, w) for a, b, w in ws]
G = net("g1", 590, 520, V, E_(W))
T = net("g2", 590, 520, V, E_(W), hot=[("B","C"), ("A","C"), ("D","E"), ("B","D")])
V2 = {"P": (60, 250), "Q": (220, 90), "R": (220, 410), "S": (410, 90), "T": (410, 410), "U": (540, 250)}
W2 = [("P","Q",7), ("P","R",3), ("Q","R",5), ("Q","S",4), ("R","S",9), ("R","T",6), ("S","T",2), ("S","U",8), ("T","U",10)]
H = net("h1", 590, 500, V2, E_(W2))
H2 = net("h2", 590, 500, V2, E_(W2), hot=[("P","R"), ("Q","R"), ("Q","S"), ("S","T"), ("S","U")])
V3 = {"W": (60, 120), "A": (60, 400), "B": (230, 190), "C": (400, 130), "D": (540, 260), "E": (400, 420)}
W3 = [("W","A",6), ("W","B",4), ("A","B",3), ("A","C",7), ("B","C",5), ("B","D",9), ("C","D",2), ("C","E",8), ("D","E",4)]
X = net("x1", 600, 500, V3, E_(W3))
S("The hook", [
 "Five huts need to be joined by power cable. The numbers are the cost of each possible link, in thousands of dollars.",
 "Every hut must be connected, directly or through others. What's the cheapest way?",
 "There are twenty one ways to do it. You can find the best one in under a minute."],
 [(0,"up",mono("Networks · spanning trees"),None,""),(1,"pen",P("Connect all 5, cheapest?","pen big"),"cheapest way",""),(2,"stamp",'<div class="tag">Greedy works here.</div>',"under a minute","")], right=G, right_beat=0, right_at="Five huts")
S("The idea", [
 "A tree is a connected network with no cycles.",
 "A spanning tree includes every vertex. With n vertices, it always has exactly n minus one edges.",
 "The minimum spanning tree is the spanning tree with the smallest total weight.",
 "That solves any minimum connector problem, like cable, pipe or track."],
 [(0,"up",mono("Trees"),None,""),(0,"pen",L(1,"tree: connected, no cycles"),"A tree is",""),(1,"pen",L(2,"spanning tree: every vertex, n − 1 edges"),"spanning tree includes",""),
  (2,"pen",L(3,"minimum: smallest total weight"),"smallest total",""),(3,"stamp",ans("minimum connector"),"minimum connector","")])
S("Prim's algorithm", [
 "Prim's algorithm grows one tree. Start at any vertex. Here, A.",
 "Look at every edge from your tree to a new vertex, and take the shortest. That's A C, two.",
 "Now the tree has A and C. The shortest edge out is C B, one.",
 "From A, C or B, the shortest edge to a new vertex is B D, five.",
 "Last, D E, three. Every hut is in. The total is two plus one plus five plus three, which is eleven."],
 [(0,"up",mono("Prim · start at A"),None,""),(1,"pen",L(1,"AC = 2"),"A C, two",""),(2,"pen",L(2,"CB = 1"),"C B, one",""),(3,"pen",L(3,"BD = 5"),"B D, five",""),
  (4,"pen",L(4,"DE = 3"),"D E, three",""),(4,"stamp",ans("total = 11"),"which is eleven","")], right=G, right_beat=0, right_at="grows one tree")
S("Kruskal's algorithm", [
 "Kruskal's algorithm sorts the edges instead. Take the shortest edge anywhere, as long as it doesn't make a cycle.",
 "B C is one. A C is two. D E is three.",
 "Next is A B, four. But A and B are already joined through C, so it would make a cycle. Skip it.",
 "B D, five, joins the two pieces. Four edges, total eleven. The same answer."],
 [(0,"up",mono("Kruskal · shortest first, no cycles"),None,""),(1,"pen",L(1,"BC 1 · AC 2 · DE 3"),"B C is one",""),(2,"pen",L(2,strike("AB 4")+" makes a cycle"),"make a cycle",""),
  (3,"pen",L(3,"BD 5"),"joins the two",""),(3,"stamp",ans("total = 11"),"total eleven","")], right=G, right_beat=0, right_at="sorts the edges")
S("A bigger network", [
 "Try a bigger one with Prim, starting at P.",
 "P R is three. Then R Q is five. Then Q S is four.",
 "Now the shortest edge to a new vertex is S T, two.",
 "Only U is left. S U is eight, which beats T U at ten.",
 "Three plus five plus four plus two plus eight gives twenty two."],
 [(0,"up",mono("Prim · start at P"),None,""),(1,"pen",L(1,"PR 3 · RQ 5 · QS 4"),"P R is three",""),(2,"pen",L(2,"ST 2"),"S T, two",""),(3,"pen",L(3,"SU 8, not TU 10"),"S U is eight",""),
  (4,"stamp",ans("total = 22"),"twenty two","")], right=H, right_beat=0, right_at="bigger one")
S("Back to the hook", [
 "Back to the huts. Seven links are possible, but a tree on five huts needs exactly four.",
 "Those are B C, A C, D E and B D.",
 "Eleven thousand dollars. No other way of connecting all five is cheaper."],
 [(0,"up",mono("The cheapest cable"),None,""),(0,"pen",L(1,"5 huts → 4 links"),"exactly four",""),(1,"pen",L(2,"BC, AC, DE, BD"),"Those are",""),
  (2,"stamp",ans("$11 000"),"Eleven thousand","")], right=T, right_beat=0, right_at="Back to the huts")
mistakes("cycles", "take AB 4: it's next shortest", "skip any edge that makes a cycle", "",
 "Prim", "only look from the last vertex", "look from every vertex in the tree", "",
 ["Now, the mistakes that cost marks.",
  "Mistake one. In Kruskal, taking the next shortest edge without checking it.",
  "If both ends are already connected, it makes a cycle. Skip it.",
  "Mistake two. In Prim, only looking from the vertex you added last.",
  "Check the edges from every vertex already in the tree."],
 ["next shortest","makes a cycle","added last","every vertex already"])
S("Exam-style question", [
 "Here's an exam style question. A water tank, W, must be piped to five sheds. Costs are in thousands of dollars. Part a. Find the minimum total cost. Part b. The pipe from B to C can't be laid. How much more does it cost now?",
 "Pause the video and have a go first.",
 "Welcome back. Part a. Using Kruskal, take C D two, A B three, W B four, D E four, then B C five.",
 "That's five edges for six vertices, so we're done. The total is eighteen thousand dollars.",
 "Part b. Without B C, W A would make a cycle, so take A C, seven. The total becomes twenty, which is two thousand dollars more."],
 [(0,"up",exam("Pipe tank W to sheds A–E, costs in $000. (a) Minimum cost? (b) BC can't be laid: extra cost?"),None,""),
  (2,"pen",L(1,"(a) CD 2, AB 3, WB 4, DE 4, BC 5","wl s"),"Using Kruskal",""),(3,"pen",L(2,"total "+hl("$18 000"),"wl s"),"total is eighteen",""),
  (4,"pen",L(3,"(b) AC 7 replaces BC: $20 000","wl s"),"take A C",""),(4,"stamp",ans("$2000 more"),"thousand dollars more","")], padtop=40, pause=1, right=X, right_beat=0, right_at="water tank")
S("Summary", [
 "So, minimum spanning trees in three lines. Prim grows one tree from a start. Kruskal takes the shortest edges anywhere. Neither ever makes a cycle, and you stop at n minus one edges.",
 "Next up in the networks videos is critical path analysis, where the longest path is the one that matters.", SIGN],
 [(0,"up",srow("Prim","grow one tree"),"Prim grows",""),(0,"up",srow("Kruskal","shortest edges anywhere","pn"),"Kruskal takes",""),(0,"up",srow("stop","n − 1 edges, no cycles","mr"),"Neither ever",""),
  (1,"stamp",nxt("Critical path analysis"),None,"")], padtop=170, layout="center")
YT = dict(title="Minimum Spanning Tree: Prim and Kruskal in 3 Steps",
 hook="How to find a minimum spanning tree with Prim's algorithm and Kruskal's algorithm, and solve minimum connector problems.",
 chapters=["Cheapest way to connect","Trees and spanning trees","Prim's algorithm","Kruskal's algorithm","A bigger network","Back to the huts","Common mistakes that cost marks","Exam-style question","Summary"],
 covered=["Trees and spanning trees","Prim's algorithm","Kruskal's algorithm","Minimum connector problems"],
 assumes="weighted graphs: vertices, edges and weights",
 problems=[(0,"What is the cheapest way to connect the five huts?"),(7,"Find the minimum pipe cost, then again without pipe BC.")],
 tags=["minimum spanning tree","prim's algorithm","kruskal's algorithm","spanning tree","minimum connector","trees networks","networks general maths","graphs and networks","prims algorithm explained"],
 hashtags=["maths","networks","generalmaths"])
THUMB = dict(title_a="SPANNING ", title_b="TREES", pen="n − 1 edges", head='CHEAPEST <span class="hlwrap">WAY?<b></b></span>', stamp_big="11", stamp_small="minimum")
SHORTS = [dict(title="Connect everything for the least money", scenes=[0, 5], caption_hook="Shortest first. No cycles.")]
