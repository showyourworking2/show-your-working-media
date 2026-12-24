"""Planar graphs and Euler's formula (NET03)."""
from lib import TICK, CROSS, hl, strike, num, table

ID = "NET03"
TITLE = "Planar graphs and Euler's formula"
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

# values used on screen (checked in work/NET03/check.py)
HOOK_V, HOOK_E, HOOK_F = 8, 12, 6
K4_EDGES = [("A", "B"), ("A", "C"), ("A", "D"), ("B", "C"), ("B", "D"), ("C", "D")]
K4_VEF = (4, 6, 4)
HOUSE_EDGES = [("A", "B"), ("B", "C"), ("C", "D"), ("D", "A"), ("A", "C"), ("D", "E"), ("C", "E")]
HOUSE_VEF = (5, 7, 4)
PRISM_EDGES = [("A", "B"), ("B", "C"), ("C", "A"), ("D", "E"), ("E", "F"), ("F", "D"), ("A", "E"), ("B", "D"), ("C", "F")]
PRISM_VEF = (6, 9, 5)
CUBE_EDGES = [("A", "B"), ("B", "C"), ("C", "D"), ("D", "A"), ("E", "F"), ("F", "G"), ("G", "H"), ("H", "E"),
              ("A", "E"), ("B", "F"), ("C", "G"), ("D", "H")]
EX2_V, EX2_F, EX2_E = 10, 7, 15
EXAM_E, EXAM_F, EXAM_V, EXAM_F2 = 8, 5, 5, 6

K4_CROSS = net("n1", 520, 440, {"A": (100, 90), "B": (420, 90), "C": (100, 350), "D": (420, 350)}, K4_EDGES)
K4_FLAT = net("n2", 420, 330, {"A": (210, 50), "C": (60, 280), "D": (360, 280), "B": (210, 195)}, K4_EDGES, r=34)
HOUSE = net("n3", 500, 500, {"E": (250, 70), "D": (90, 230), "C": (410, 230), "A": (90, 430), "B": (410, 430)}, HOUSE_EDGES)
PRISM_MESSY = net("n4", 540, 480, {"A": (90, 90), "B": (90, 390), "C": (160, 240), "D": (450, 90), "E": (450, 390), "F": (220, 60)}, PRISM_EDGES)
PRISM_FLAT = net("n5", 480, 420, {"A": (240, 45), "B": (50, 375), "C": (430, 375), "E": (240, 165), "D": (160, 300), "F": (320, 300)}, PRISM_EDGES, r=34)
CUBE = net("n6", 520, 520, {"A": (70, 70), "B": (450, 70), "C": (450, 450), "D": (70, 450),
                            "E": (180, 180), "F": (340, 180), "G": (340, 340), "H": (180, 340)}, CUBE_EDGES, r=34)

SCENES = []
SCENES.append(dict(padtop=70, beats=[
    "Here's an exam question. A connected planar graph has eight vertices and twelve edges. How many faces does it have?",
    "You could try to draw it and count the regions. That's slow, and it's easy to miss one.",
    "There's a famous formula that gives the answer in one line. By the end of this video, you'll know it, you'll know why it works, and you'll know the one face almost everybody forgets."],
  label="The hook", els=[
  (0, "up",  '<div class="mono">Networks · planar graphs</div>', None, ""),
  (0, "pen", P("8 vertices, 12 edges"), "eight vertices and twelve edges", ""),
  (0, "up",  '<div class="sm">connected and planar · how many ' + hl('faces') + '?</div>', "How many faces", ""),
  (1, "up",  '<div class="sm gap">draw it and count? slow, and easy to miss one</div>', "draw it and count", ""),
  (2, "stamp", '<div class="tag">One line.</div>', "one line", ""),]))
SCENES.append(dict(padtop=20, beats=[
    "First, what does planar mean? A graph is planar if it can be drawn on a flat page with no edges crossing.",
    "Look at this graph. Four vertices, and every pair is joined. The edges A D and B C cross in the middle. So is it planar?",
    "The key word is can. A graph is about which vertices are joined, not where you put the dots. So you're allowed to move vertices and bend edges.",
    "Move B into the middle of the triangle A, C, D. Every vertex is still joined to every other one, the same six edges. But now nothing crosses.",
    "So this graph is planar. If you can find just one drawing with no crossings, the graph is planar."],
  label="What planar means", right=K4_CROSS, right_beat=1, right_at="Look at this graph", els=[
  (0, "up",  '<div class="mono">Planar graphs</div>', None, ""),
  (0, "pen", L(1, hl("planar") + ": can be drawn with no edges crossing"), "A graph is planar if", ""),
  (1, "up",  '<div class="sm">AD and BC cross… not planar?</div>', "So is it planar", ""),
  (2, "pen", L(2, "move vertices, bend edges: same graph"), "The key word is can", ""),
  (3, "up",  '<div class="gap">' + K4_FLAT + '</div>', "Move B into the middle", ""),
  (4, "stamp", '<div class="tag">' + hl('Planar ') + TICK + '</div>', "So this graph is planar", ""),]))
SCENES.append(dict(padtop=40, beats=[
    "When a planar graph is drawn with no crossings, its edges split the page into regions called faces.",
    "This graph looks like a house. Inside the square, the diagonal A C makes two triangles. That's two faces. The roof is a third face.",
    "And here's the one people forget. The region outside the graph, all the way around it, is a face too. It's called the outside face, or infinite face.",
    "So this graph has four faces. It has five vertices and seven edges."],
  label="Faces", right=HOUSE, right_beat=0, right_at="its edges split the page", els=[
  (0, "up",  '<div class="mono">Faces</div>', None, ""),
  (0, "pen", L(1, hl("face") + " = region the edges split the page into"), "regions called faces", ""),
  (1, "pen", L(2, "two triangles in the square + the roof = 3"), "That's two faces", ""),
  (2, "pen", L(3, "+ the " + hl("outside face") + " = 4"), "The region outside the graph", ""),
  (3, "stamp", '<div class="answer">v = 5 · e = 7 · f = 4</div>', "four faces", ""),]))
SCENES.append(dict(padtop=60, beats=[
    "Now try this. Vertices minus edges plus faces. Five minus seven plus four is two.",
    "Try the four vertex graph from before. Four vertices, six edges, and four faces: three triangles and the outside. Four minus six plus four is two again.",
    "That's Euler's formula. For any connected planar graph, v minus e plus f equals two.",
    "Connected means you can get from any vertex to any other along the edges. The graph is all in one piece. And you count the faces in a drawing with no crossings.",
    "Why does it work? Start with a single vertex: one vertex, no edges, and one face, the outside. One minus zero plus one is two. Adding an edge that splits a face adds one edge and one face, which cancel. Adding a new vertex on a new edge adds one of each, which also cancel. Every connected planar graph can be built with these two moves, so the answer stays at two."],
  label="Euler's formula", els=[
  (0, "up",  '<div class="mono">Spot the pattern</div>', None, ""),
  (0, "pen", L(1, "house: 5 − 7 + 4 = 2"), "Five minus seven", ""),
  (1, "pen", L(2, "four vertices: 4 − 6 + 4 = 2"), "Four minus six", ""),
  (2, "stamp", '<div class="answer">' + hl('v − e + f = 2') + '</div>', "v minus e plus f equals two", ""),
  (3, "up",  '<div class="sm gap">connected: all in one piece · count faces in a drawing with no crossings</div>', "Connected means", ""),
  (4, "up",  '<div class="sm">start: 1 − 0 + 1 = 2 · new edge across a face: +1 e, +1 f · new vertex on a new edge: +1 v, +1 e</div>', "Why does it work", ""),]))
SCENES.append(dict(padtop=0, beats=[
    "Example one. Show that this graph is planar, and check Euler's formula.",
    "It has two triangles, A B C and D E F, and three edges joining them: A E, B D and C F. Right now, some of the edges cross.",
    "Redraw it. Put triangle A B C on the outside and triangle D E F inside it, with E near A, D near B, and F near C. Now A E, B D and C F go straight across, and nothing crosses. So it's planar.",
    "Count the faces. The inner triangle is one. Between the triangles there are three regions, one between each pair of joining edges. Plus the outside face. That's five faces.",
    "Six vertices, nine edges, five faces. Six minus nine plus five is two. Euler's formula checks out."],
  label="Redraw it as planar", right=PRISM_MESSY, right_beat=0, right_at="Show that this graph", els=[
  (0, "up",  '<div class="mono">Example 1 · redraw it</div>', None, ""),
  (1, "pen", S(1, "triangles ABC, DEF · joined by AE, BD, CF"), "two triangles", ""),
  (2, "up",  '<div>' + PRISM_FLAT + '</div>', "Redraw it", ""),
  (3, "pen", S(2, "faces: 1 inside + 3 between + outside = 5"), "Count the faces", ""),
  (4, "pen", S(3, "6 − 9 + 5 = " + hl("2") + " " + TICK), "Six minus nine", ""),]))
SCENES.append(dict(padtop=80, beats=[
    "Example two. A connected planar graph has ten vertices, and it divides the plane into seven faces. How many edges does it have?",
    "Start with Euler's formula, v minus e plus f equals two. Substitute: ten minus e plus seven equals two.",
    "So seventeen minus e equals two. That means e is seventeen minus two, which is fifteen.",
    "Or rearrange first: e equals v plus f minus two. Ten plus seven minus two is fifteen edges."],
  label="Using the formula", els=[
  (0, "up",  '<div class="mono">Example 2 · find the edges</div>', None, ""),
  (0, "up",  '<div class="sm">connected, planar · v = 10, f = 7 · e = ?</div>', "ten vertices", ""),
  (1, "pen", L(1, "v − e + f = 2"), "Start with Euler's formula", ""),
  (1, "pen", L(2, "10 − e + 7 = 2"), "Substitute", ""),
  (2, "pen", L(3, "17 − e = 2"), "seventeen minus e", ""),
  (2, "pen", L(4, "e = 17 − 2 = " + hl("15")), "which is fifteen", ""),
  (3, "up",  '<div class="sm gap">shortcut: e = v + f − 2 = 10 + 7 − 2 = 15</div>', "rearrange first", ""),]))
SCENES.append(dict(padtop=60, beats=[
    "Back to the hook. A connected planar graph with eight vertices and twelve edges. How many faces?",
    "Rearrange Euler's formula for f. f equals two minus v plus e.",
    "Two minus eight plus twelve is six. It has six faces.",
    "And here's one graph like that: a cube, squashed flat. The inner square, four faces around it, and the outside face. Six, just like the formula said."],
  label="Back to the hook", right=CUBE, right_beat=3, right_at="a cube, squashed flat", els=[
  (0, "up",  '<div class="mono">Back to the hook</div>', None, ""),
  (0, "pen", L(1, "v = 8, e = 12, f = ?"), "eight vertices and twelve edges", ""),
  (1, "pen", L(2, "f = 2 − v + e"), "f equals two minus v plus e", ""),
  (2, "pen", L(3, "f = 2 − 8 + 12 = 6"), "Two minus eight", ""),
  (2, "stamp", '<div class="answer">' + hl('6 faces') + '</div>', "It has six faces", ""),
  (3, "up",  '<div class="sm gap">1 inner square + 4 around it + outside = 6 ' + TICK + '</div>', "The inner square", ""),]))
SCENES.append(dict(padtop=110, beats=[
    "Now, the mistakes that cost marks.",
    "Mistake one. Forgetting the outside face. For the house, students count three faces, and get five minus seven plus three, which is one.",
    "Count the outside face as well. That's four faces, and five minus seven plus four is two. If you ever get one instead of two, look for the outside face.",
    "Mistake two. Saying a graph isn't planar because its edges cross in the drawing you're given.",
    "A crossing in one drawing proves nothing. Planar means it can be redrawn with no crossings, like the four vertex graph we redrew."],
  label="Mistakes that cost marks", layout="mistakes", els=[
  (0, "up",  '<div class="mid mr">Mistakes that cost marks</div>', None, ""),
  (1, "up",  '<div class="mono gap">Mistake 1 · forgetting the outside face</div>', None, ""),
  (1, "pen", '<div class="mrow"><div class="wrong">' + CROSS + '<span class="pen">' + strike('house: f = 3, so 5 − 7 + 3 = 1') + '</span></div></div>', "students count three faces", ""),
  (2, "pen", '<div class="mrow"><div class="right">' + TICK + '<span class="pen">f = 4 with the outside: 5 − 7 + 4 = 2</span></div></div>', "Count the outside face", ""),
  (3, "up",  '<div class="mono gap">Mistake 2 · edges cross, so not planar</div>', None, ""),
  (3, "pen", '<div class="mrow"><div class="wrong">' + CROSS + '<span class="pen">' + strike('edges cross in this drawing → not planar') + '</span></div></div>', "isn't planar because", ""),
  (4, "pen", '<div class="mrow"><div class="right">' + TICK + '<span class="pen">redraw it with no crossings → planar</span></div></div>', "can be redrawn", ""),]))
SCENES.append(dict(padtop=40, beats=[
    "Here's an exam style question. A connected planar graph has eight edges and five faces. Part a. How many vertices does it have? Part b. One more edge is added, joining two of the existing vertices, and the graph is still planar. How many faces does it have now?",
    "Pause the video and have a go first.",
    "Welcome back. Part a. Rearrange Euler's formula for v. v equals two plus e minus f. That's two plus eight minus five, which is five vertices.",
    "Part b. There are still five vertices, and now there are nine edges. So f equals two minus five plus nine, which is six faces.",
    "That makes sense. The new edge cuts one face into two, so you gain exactly one face."],
  label="Exam-style question", pause=1, els=[
  (0, "up",  '<div class="qbox"><span class="tag small">Exam-style</span><span class="qtext">A connected planar graph has 8 edges and 5 faces. (a) How many vertices? (b) One more edge joins two existing vertices, still planar. How many faces now?</span></div>', None, ""),
  (2, "pen", L(1, "(a) v = 2 + e − f", "wl s"), "Rearrange Euler's formula for v", ""),
  (2, "pen", L(2, "v = 2 + 8 − 5 = " + hl("5 vertices"), "wl s"), "which is five vertices", ""),
  (3, "pen", L(3, "(b) v = 5, e = 9", "wl s"), "now there are nine edges", ""),
  (3, "pen", L(4, "f = 2 − 5 + 9 = " + hl("6 faces"), "wl s"), "which is six faces", ""),
  (4, "up",  '<div class="sm gap">one new edge splits one face: +1 face</div>', "cuts one face into two", ""),]))
SCENES.append(dict(padtop=150, beats=[
    "So, planar graphs in one line each. Planar means it can be drawn with no edges crossing. Faces are the regions, and that includes the outside face. And for a connected planar graph, v minus e plus f equals two.",
    "Next up in the playlist is walks, trails, paths, circuits and cycles, the words exam questions use for every kind of route through a network.",
    "And if you want more practice questions like these, the Show Your Working study guide for your course is linked below. See you in the next one."],
  label="Summary", layout="center", els=[
  (0, "up",  '<div class="srow"><span class="eq">planar</span><span class="sm">can be drawn with no edges crossing</span></div>', "Planar means", ""),
  (0, "up",  '<div class="srow"><span class="eq pn">faces</span><span class="sm">regions, including the outside face</span></div>', "Faces are the regions", ""),
  (0, "up",  '<div class="srow"><span class="eq mr">v − e + f = 2</span><span class="sm">connected planar graphs</span></div>', "v minus e plus f equals two", ""),
  (1, "stamp", '<div class="tag gap">Next up: Walks, trails, paths, circuits and cycles →</div>', None, ""),]))

# fit-to-screen: shrink the contents of tall slides
for _i, _z in {1: 84}.items():
    _e = SCENES[_i]['els'][0]
    SCENES[_i]['els'][0] = (_e[0], _e[1], _e[2] + '<i class="fit%d"></i><style>.scene .content:has(.fit%d) > * { zoom:%.2f }</style>' % (_z, _z, _z / 100)) + tuple(_e[3:])
    SCENES[_i]['padtop'] = 0
# end fit

YT = dict(
    title="Euler's Formula for Planar Graphs: Find the Faces in 1 Line",
    hook="Planar graphs and Euler's formula v − e + f = 2: how to redraw a graph as planar, how to count faces (including the outside face), and how to use Euler's formula to find the number of faces, edges or vertices.",
    chapters=["How many faces?", "What planar means", "Faces and the outside face", "Euler's formula: v − e + f = 2",
              "Redrawing a graph as planar", "Using Euler's formula to find edges", "Back to the hook: 6 faces",
              "Common mistakes that cost marks", "Exam-style question", "Summary"],
    covered=["Planar graphs: graphs that can be drawn with no edges crossing",
             "Redrawing a graph to remove crossings",
             "Faces, including the outside (infinite) face",
             "Euler's formula v − e + f = 2 for connected planar graphs, and why it works",
             "Rearranging Euler's formula to find faces, edges or vertices"],
    assumes="graph terms: vertices, edges and degree",
    problems=[(0, "A connected planar graph has 8 vertices and 12 edges. How many faces?"),
              (4, "Redraw a graph with crossings as a planar graph and check Euler's formula."),
              (5, "A connected planar graph has 10 vertices and 7 faces. How many edges?"),
              (8, "A connected planar graph has 8 edges and 5 faces. Find the vertices, then the faces after one more edge is added.")],
    tags=["planar graphs", "euler's formula", "euler's formula graphs", "v - e + f = 2", "faces of a graph",
          "planar graph", "graphs and networks", "networks general maths", "general maths"],
    hashtags=["maths", "networks", "generalmaths"],
)
THUMB = dict(title_a="EULER'S ", title_b="FORMULA", pen="8 vertices, 12 edges",
             head='THE <span class="hlwrap">FORGOTTEN<b></b></span> FACE',
             stamp_big="v − e + f", stamp_small="= 2")
SHORTS = [dict(title="Count the faces of a graph without drawing it", scenes=[0, 6],
               caption_hook="Don't draw it. One line gives the faces.")]
