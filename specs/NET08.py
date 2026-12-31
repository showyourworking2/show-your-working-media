"""Critical path analysis (NET08)."""
ID = "NET08"
TITLE = "Critical path analysis"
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
POS = {"S": (60, 260), "1": (190, 100), "2": (320, 400), "3": (330, 100), "4": (460, 260), "T": (590, 260)}
ED = [("S","1",0,"A 3"), ("S","2",0,"B 6"), ("1","2",0,"C 2"), ("1","3",0,"D 4"), ("2","4",0,"E 3"), ("3","4",0,"F 6"), ("4","T",0,"G 2")]
G = net("g1", 650, 500, POS, ED, directed=True, r=30)
H = net("g2", 650, 500, POS, ED, directed=True, r=30, hot=[("S","1"), ("1","3"), ("3","4"), ("4","T")])
S("The hook", [
 "You're organising a school formal. Seven jobs, and their times add up to twenty six days.",
 "But you only have sixteen days. Panic?",
 "No. The whole project takes just fifteen. Critical path analysis shows you why, and which jobs you can't afford to delay."],
 [(0,"up",mono("Networks · critical path"),None,""),(0,"pen",P("7 jobs, 26 days of work","pen big2"),"twenty six days",""),(1,"up",'<div class="mid gap">Only 16 days?</div>',"sixteen days",""),
  (2,"stamp",ans("done in 15"),"just fifteen","")], padtop=150, layout="center")
S("The activity network", [
 "Here's the precedence table. It lists each job, how many days it takes, and what must be finished first.",
 "In the network, each arrow is a job. An arrow can only start once every arrow into that point is done.",
 "So E waits for both B and C, and G waits for both E and F."],
 [(0,"up",tb([["job","A","B","C","D","E","F","G"],["days","3","6","2","4","3","6","2"],["after","–","–","A","A","B, C","D","E, F"]],34),"precedence table",""),
  (1,"up",'<div class="sm gap">arrow = job · node = all before it are done</div>',"each arrow",""),(2,"up",'<div class="sm">E needs B and C · G needs E and F</div>',"E waits","")], right=G, right_beat=1, right_at="In the network")
S("Forward scan", [
 "Scan forwards to find each job's earliest start time, or E S T.",
 "A and B start at zero. C and D start at three, when A is done.",
 "E needs B, done at six, and C, done at five. Take the larger. E starts at six.",
 "F starts at seven, so it finishes at thirteen. E finishes at nine. G takes the larger, thirteen.",
 "G takes two days, so the project finishes at fifteen."],
 [(0,"up",mono("Forward scan: take the LARGEST"),None,""),(1,"pen",L(1,"A 0 · B 0 · C 3 · D 3"),"start at zero",""),(2,"pen",L(2,"E = max(6, 5) = 6"),"Take the larger",""),
  (3,"pen",L(3,"F = 7 · G = max(9, 13) = 13"),"F starts at seven",""),(4,"stamp",ans("minimum time 15"),"finishes at fifteen","")], right=G, right_beat=0, right_at="Scan forwards")
S("Backward scan", [
 "Now scan backwards from fifteen to find the latest start time, L S T.",
 "G must start by thirteen. So F must start by seven, and E by ten.",
 "D must start by three, because F needs it done by seven.",
 "C must start by eight, and B by four.",
 "A comes before both C and D. Take the smaller deadline, so A must start by zero."],
 [(0,"up",mono("Backward scan: take the SMALLEST"),None,""),(1,"pen",L(1,"G 13 · F 7 · E 10"),"G must start",""),(2,"pen",L(2,"D 3"),"D must start",""),(3,"pen",L(3,"C 8 · B 4"),"C must start",""),
  (4,"pen",L(4,"A = min(8, 3) − 3 = 0"),"smaller deadline","")], right=G, right_beat=0, right_at="Now scan")
S("Float and the critical path", [
 "Float is latest start minus earliest start. It's how long a job can slip without delaying the project.",
 "B has four days of float. C has five. E has four.",
 "A, D, F and G have zero float. They form the critical path.",
 "Add them. Three plus four plus six plus two is fifteen. The critical path is the longest path through the network."],
 [(0,"up",mono("Float = LST − EST"),None,""),(1,"up",tb([["job","A","B","C","D","E","F","G"],["EST","0","0","3","3","6","7","13"],["LST","0","4","8","3","10","7","13"],["float","0","4","5","0","4","0","0"]],32),"four days of float",""),
  (2,"stamp",ans("critical: A D F G"),"zero float",""),(3,"up",res("3 + 4 + 6 + 2 = 15, the longest path"),"Add them","")], right=H, right_beat=2, right_at="critical path")
S("Delays and crashing", [
 "What if B runs three days late? It has four days of float, so nothing changes.",
 "What if D runs two days late? It's critical, so the project takes seventeen.",
 "And if you pay to do F in four days instead of six, the project drops to thirteen. That's called crashing."],
 [(0,"up",mono("What if?"),None,""),(0,"pen",L(1,"B +3 days: still 15"),"nothing changes",""),(1,"pen",L(2,"D +2 days: 17"),"takes seventeen",""),(2,"pen",L(3,"F 6 → 4: 13 (crashing)"),"drops to thirteen","")], right=H, right_beat=0, right_at="What if B")
mistakes("forward scan", "E starts at 5 (smaller)", "E starts at 6: wait for both", "",
 "adding every job", "3+6+2+4+3+6+2 = 26 days", "longest path = 15 days", "",
 ["Now, the mistakes that cost marks.",
  "Mistake one. Taking the smaller time going forwards, so E starts at five.",
  "A job waits for everything before it. Take the larger. Six.",
  "Mistake two. Adding up every activity to get the project time.",
  "Jobs run side by side. The time is the longest path, fifteen."],
 ["smaller time","Take the larger","every activity","longest path"])
S("Exam-style question", [
 "Here's an exam style question. P takes four days and Q takes three, and both can start now. R takes five days, after P. S takes six, after Q. T takes two, after R and S. U takes four, after S. Part a. Find the minimum time and the critical path. Part b. R is delayed by three days. What happens?",
 "Pause the video and have a go first.",
 "Welcome back. Earliest starts are R four, S three, T nine and U nine.",
 "T finishes at eleven and U at thirteen. So the minimum time is thirteen days, and the critical path is Q, S, U.",
 "Part b. The project ends at thirteen, so T can start as late as eleven, and R, which takes five days, as late as six. R's earliest start is four, so its float is two. A three day delay pushes T to finish at fourteen, so the project is one day longer."],
 [(0,"up",tb([["job","P","Q","R","S","T","U"],["days","4","3","5","6","2","4"],["after","–","–","P","Q","R, S","S"]],40),None,""),
  (0,"up",'<div class="sm gap">(a) Minimum time and critical path? (b) R is delayed 3 days.</div>',"Part a",""),
  (2,"pen",L(1,"EST: R 4 · S 3 · T 9 · U 9","wl s"),"Earliest starts",""),(3,"pen",L(2,"(a) "+hl("13 days, Q S U"),"wl s"),"minimum time is",""),
  (4,"pen",L(3,"(b) R: LST = 13 − 2 − 5 = 6, float = 6 − 4 = 2","wl s"),"as late as six",""),
  (4,"pen",L(4,"delay 3 → "+hl("14 days"),"wl s"),"float is two","")], padtop=60, pause=1)
S("Summary", [
 "So, critical path analysis in three lines. Forwards, take the largest. Backwards, take the smallest. Zero float means critical.",
 "Next up in the networks videos is network flow, where you find the most that can get through.", SIGN],
 [(0,"up",srow("forward","largest → EST"),"Forwards",""),(0,"up",srow("backward","smallest → LST","pn"),"Backwards",""),(0,"up",srow("float 0","critical path","mr"),"Zero float",""),
  (1,"stamp",nxt("Network flow"),None,"")], padtop=170, layout="center")
YT = dict(title="Critical Path Analysis: EST, LST and Float in 3 Steps",
 hook="How to do critical path analysis: draw the activity network, forward and backward scan, find EST, LST, float and the critical path.",
 chapters=["26 days of work, 15 days","The activity network","Forward scan","Backward scan","Float and the critical path","Delays and crashing","Common mistakes that cost marks","Exam-style question","Summary"],
 covered=["Activity networks from a precedence table","Forward and backward scanning","EST, LST and float","Critical path and minimum completion time","Delays and crashing"],
 assumes="networks: vertices and directed edges",
 problems=[(2,"Find the earliest start times and the minimum completion time."),(7,"Find the minimum time and critical path, then delay R by 3 days.")],
 tags=["critical path analysis","critical path","forward and backward scan","earliest start time","latest start time","float time","activity network","precedence table","general maths networks"],
 hashtags=["maths","networks","criticalpath"])
THUMB = dict(title_a="CRITICAL ", title_b="PATH", pen="float = LST − EST", head='26 DAYS IN <span class="hlwrap">15?<b></b></span>', stamp_big="15", stamp_small="not 26")
SHORTS = [dict(title="26 days of work done in 15", scenes=[0, 4], caption_hook="Find the longest path, not the total.")]
