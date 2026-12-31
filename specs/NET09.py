"""Critical path extras (NET09)."""
ID = "NET09"
TITLE = "Critical path extras"
FOOTER = "Networks"
from lib import graph, argand, bell, net, table, TICK, CROSS, hl, strike, frac, num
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
def gantt(gid, w, h, rows, T, mark=None):
    """Gantt chart. rows = [(name, start, finish, latest finish, critical)]; the dashed box is float; mark = a dashed vertical at that time."""
    X = lambda t: 70 + t / T * (w - 100)
    rh = (h - 90) / len(rows)
    o = [f'<svg id="{gid}" width="{w}" height="{h}" viewBox="0 0 {w} {h}">']
    for t in range(T + 1):
        o.append(f'<line x1="{X(t):.0f}" y1="20" x2="{X(t):.0f}" y2="{h-62}" stroke="#C9C5B8" stroke-width="2"/><text x="{X(t):.0f}" y="{h-26}" text-anchor="middle" font-size="26" font-weight="600" fill="#55524A">{t}</text>')
    for i, (n, a, b, l, c) in enumerate(rows):
        y = 28 + i * rh; col = "#7A1F3D" if c else "#1F3A7A"
        o.append(f'<text x="30" y="{y+rh*0.56:.0f}" text-anchor="middle" font-size="34" font-weight="700" fill="{col}">{n}</text><rect x="{X(a):.0f}" y="{y:.0f}" width="{X(b)-X(a):.0f}" height="{rh*0.72:.0f}" rx="8" fill="{col}"/>')
        if l > b:
            o.append(f'<rect x="{X(b):.0f}" y="{y:.0f}" width="{X(l)-X(b):.0f}" height="{rh*0.72:.0f}" rx="8" fill="none" stroke="{col}" stroke-width="4" stroke-dasharray="10 8"/>')
    if mark is not None:
        o.append(f'<line x1="{X(mark):.0f}" y1="10" x2="{X(mark):.0f}" y2="{h-62}" stroke="#15140F" stroke-width="5" stroke-dasharray="14 10"/>')
    return "".join(o) + "</svg>"
POS = {"S": (40, 250), "1": (215, 90), "2": (215, 410), "3": (400, 250), "T": (600, 250)}
ED = [("S","1",0,"A 4"), ("S","2",0,"B 6"), ("1","2",0,"dummy 0"), ("1","3",0,"C 5"), ("2","3",0,"D 2"), ("3","T",0,"E 4")]
N = lambda i, hot=(), ed=ED: net(i, 640, 500, POS, ed, directed=True, r=30, dashed=[("1","2")], hot=hot)
CR = [("S","1"), ("1","3"), ("3","T")]
ROWS = [("A", 0, 4, 4, 1), ("C", 4, 9, 9, 1), ("E", 9, 13, 13, 1), ("B", 0, 6, 7, 0), ("D", 6, 8, 9, 0)]

S("The hook", [
 "Your project's running late. So you pay six hundred dollars to finish one critical job three days faster.",
 "How many days does the whole project save? Three, right?",
 "One. You paid for three days, and you got one. Here's why, and how to spend that money properly."],
 [(0,"up",mono("Networks · crashing"),None,""),(0,"pen",P("$600, 3 days faster","pen big2"),"three days faster",""),(1,"pen",'<div class="pen big2 gap">'+strike("saves 3 days")+'</div>',"Three, right",""),(2,"stamp",ans("saves 1 day"),"and you got one","")], padtop=130, layout="center")
S("Dummy activities", [
 "Here's the project. C comes after A. D comes after both A and B. That's a problem to draw.",
 "If A and B end at the same point, then C has to wait for B as well. And it shouldn't.",
 "So A and B end at different points, and you add a dummy activity from A's end to B's end. It's drawn dashed, and it takes zero time.",
 "The dummy says D has to wait for A too. It doesn't make C wait for B.",
 "You also need a dummy if two jobs start at the same point and finish at the same point. Each edge needs its own pair of ends."],
 [(0,"up",tb([["job","A","B","C","D","E"],["days","4","6","5","2","4"],["after","–","–","A","A, B","C, D"]],34),"Here's the project",""),(2,"pen",L(1,"dummy: dashed, 0 days","wl s"),"It's drawn dashed",""),(3,"pen",L(2,"D waits for A and B, &nbsp;C only for A","wl s"),"The dummy says",""),
  (4,"up",res("also: two jobs with the same start and finish","res s"),"You also need","")], right=N("n1"), right_beat=2, right_at="you add a dummy", padtop=40)
S("Example 1 · the critical path", [
 "Example one. Find the minimum time and the critical path.",
 "There are three paths. A, C, E is four plus five plus four. Thirteen.",
 "B, D, E is six plus two plus four. Twelve. And A, the dummy, D, E is four, zero, two, four. Ten.",
 "The longest path wins. So it takes thirteen days, and the critical path is A, C, E.",
 "B and D aren't critical. The path through them is only one day shorter. Remember that one day."],
 [(1,"pen",L(1,"A C E: &nbsp;4 + 5 + 4 = 13"),"A, C, E is",""),(2,"pen",L(2,"B D E: &nbsp;6 + 2 + 4 = 12"),"B, D, E is",""),(2,"pen",L(3,"A dummy D E: &nbsp;10"),"And A, the dummy",""),(3,"up",res("13 days, critical path <b>A C E</b>"),"So it takes","")], right=N("n2", CR), right_beat=3, right_at="The longest path")
S("Gantt charts", [
 "A Gantt chart shows the same project on a time line. Each bar is a job, from its earliest start to its finish.",
 "The critical jobs run end to end, with no gaps. A, then C, then E.",
 "The dashed boxes are float. It's how far a bar can slide without delaying the project. B and D have one day, and they share it.",
 "To see what's happening at some time, draw a line straight down. Five days in, C and B are both under way.",
 "So if each job needs its own worker, you need two workers at that moment."],
 [(0,"pen",L(1,"each bar: a job","wl s"),"Each bar is",""),(1,"pen",L(2,"critical jobs: no gaps","wl s"),"The critical jobs",""),(2,"pen",L(3,"dashed: float","wl s"),"The dashed boxes",""),(3,"up",res("5 days in: B and C"),"Five days in","")], right=gantt("g1", 780, 520, ROWS, 13, 5), right_beat=0, right_at="Each bar is", padtop=80)
S("Example 2 · crashing", [
 "Example two. Crashing means paying to shorten a job. C can be cut by up to three days, at two hundred dollars a day. B can be cut by one day, at two hundred and fifty. E can be cut by one day, at five hundred. Get the project down to eleven days, as cheaply as you can.",
 "Only critical jobs help. C is the cheapest one. Cut it by one day. Two hundred dollars, and A, C, E is twelve.",
 "Now stop, and check the paths again. B, D, E is twelve too. There are two critical paths.",
 "To save another day, you have to shorten both of them. You could cut E, because it's on both. Five hundred dollars.",
 "Or cut C and B together. Two hundred plus two hundred and fifty. Four hundred and fifty. That's cheaper.",
 "So eleven days costs two hundred plus four hundred and fifty. Six hundred and fifty dollars."],
 [(0,"up",tb([["job","B","C","E"],["cost per day","$250","$200","$500"],["most days cut","1","3","1"]],32),"Crashing means",""),(1,"pen",L(1,"C − 1: $200, now 12 days","wl s"),"Two hundred dollars, and",""),(2,"pen",L(2,"A C E = 12 and B D E = 12","wl s"),"B, D, E is twelve too",""),
  (3,"pen",L(3,"E − 1: $500","wl s"),"You could cut E",""),(4,"pen",L(4,"C − 1 and B − 1: "+hl("$450"),"wl s"),"Or cut C and",""),(5,"up",res("11 days for $200 + $450 = <b>$650</b>"),"So eleven days","")], right=N("n3", CR+[("S","2"), ("2","3")], [e if e[3] != "C 5" else ("1","3",0,"C 4") for e in ED]), right_beat=2, right_at="There are two", padtop=20)
S("Back to the hook", [
 "Back to that six hundred dollars. The project takes thirteen days. The critical path is A, C, E.",
 "You cut C by three days, at two hundred dollars a day. A, C, E drops from thirteen to ten.",
 "But there's another path. B, D, E takes twelve days, and you haven't touched it.",
 "The project can't finish before its longest path. That's twelve now. So you saved one day, and the other two days of cutting did nothing.",
 "So crash one day at a time. After each day, find the critical path again, before you spend any more."],
 [(0,"pen",L(1,"A C E = 13, &nbsp;B D E = 12"),"The critical path is",""),(1,"pen",L(2,"C − 3: &nbsp;A C E = 10"),"drops from thirteen",""),(2,"pen",L(3,"B D E = "+hl("12")+", untouched"),"takes twelve days",""),(3,"up",res("13 → 12: <b>one day</b> for $600"),"So you saved",""),(4,"stamp",ans("crash one day at a time"),"So crash one","")], padtop=80)
mistakes("which job to crash", "crash B, it's the longest job", "crash a job on the critical path", "",
 "the dummy", "dummy takes 1 day", "dummy takes 0 days", "",
 ["Now, the mistakes that cost marks.",
  "Mistake one. Crashing the wrong job. In our project, B is the longest single job, so students cut that first.",
  "B isn't on the critical path, so the project still takes thirteen days. Only a critical job makes a difference.",
  "Mistake two. Giving the dummy a time. It isn't a real job. It only shows the order.",
  "It always takes zero. But you still scan through it, because it can change an earliest start."],
 ["B is the longest","Only a critical","Giving the dummy","It always takes"])
S("Exam-style question", [
 "Here's an exam style question. The table shows a project. The project ends when S and T are both done. Part a. Why does the network need a dummy? Part b. Find the minimum time and the critical path. Part c. Find the float of S. Part d. The last two columns show how many days you can cut from each job, and the cost per day. Find the lowest cost to finish in ten days.",
 "Pause the video and have a go first.",
 "Welcome back. Part a. S needs both P and Q, but R only needs P. So P's end needs a dummy across to Q's end.",
 "Part b. P, R, T is three, four, five. Twelve. Q, S is five plus six. Eleven. P, S is nine. So it's twelve days, and P, R, T is critical.",
 "Part c. S can start at five, once Q is done. It has to start by twelve minus six, which is six. The float is one day.",
 "Part d. The first day. R is the cheapest critical job. Three hundred dollars. Now P, R, T and Q, S are both eleven.",
 "The second day, you need to cut both paths. R again, three hundred, and Q, one hundred and fifty. That's four hundred and fifty more. Seven hundred and fifty dollars altogether."],
 [(0,"up",'<div class="sm"><span class="tag small">Exam-style</span> &nbsp;(a) Why a dummy? (b) Time and critical path? (c) Float of S? (d) Cost to finish in 10?</div>',None,""),
  (2,"up",res("(a) S needs P and Q, but R needs only P","res s"),"S needs both",""),(3,"pen",L(1,"PRT = 12, &nbsp;QS = 11, &nbsp;PS = 9","wl s"),"P, R, T is three",""),(3,"up",res("(b) 12 days, P R T","res s"),"So it's twelve",""),
  (4,"up",res("(c) latest 6 − earliest 5 = 1 day","res s"),"The float is",""),(5,"pen",L(2,"R − 1: $300, both paths now 11","wl s"),"R is the cheapest",""),(6,"up",res("(d) then R − 1 and Q − 1: $450, total $750","res s"),"That's four hundred","")], padtop=0, pause=1, right=tb([["job","days","after","can cut","$ per day"],["P","3","–","–","–"],["Q","5","–","1 day","150"],["R","4","P","2 days","300"],["S","6","P, Q","–","–"],["T","5","R","2 days","400"]],32), right_beat=0, right_at="The table shows")
S("Summary", [
 "So, a dummy is dashed and takes no time. It keeps the order right. On a Gantt chart, critical jobs have no gaps. And when you crash, pick the cheapest critical job, cut one day, and check the paths again.",
 "Next up in the networks videos is network flow.", SIGN],
 [(0,"up",'<div class="mid">'+hl("Crash one day. Check again.")+'</div>',None,""),(0,"up",srow("dummy","dashed, 0 days"),"a dummy is",""),(0,"up",srow("Gantt","critical jobs have no gaps","pn"),"On a Gantt",""),(0,"up",srow("crashing","cheapest critical job first","mr"),"pick the cheapest",""),
  (1,"stamp",nxt("Network flow"),None,"")], padtop=130, layout="center")
YT = dict(title="Crashing a Project: Why $600 Saved Only 1 Day",
 hook="Critical path extras: when you need a dummy activity, how to read a Gantt chart, and how to crash a project to a deadline for the lowest cost.",
 chapters=["$600 for one day","Dummy activities","Example 1: the critical path","Gantt charts","Example 2: crashing at the lowest cost","Back to the $600","Common mistakes that cost marks","Exam-style question","Summary"],
 covered=["When a dummy activity is needed","Gantt charts and float","Crashing critical activities","When a second path becomes critical","The lowest cost for a deadline"],
 assumes="activity networks and finding a critical path",
 problems=[(2,"Find the minimum completion time and the critical path."),(4,"Crash the project to 11 days for the lowest cost."),(7,"Explain the dummy, find the critical path and a float, then find the lowest cost to finish in 10 days.")],
 tags=["crashing critical path","dummy activity","gantt chart","critical path analysis","activity network","project crashing","networks general maths","general maths networks","float time"],
 hashtags=["maths","networks","generalmaths"])
THUMB = dict(title_a="CRITICAL ", title_b="PATH EXTRAS", pen="C: 5 days → 2 days", head='PAID FOR 3, <span class="hlwrap">GOT?<b></b></span>', stamp_big="1 day", stamp_small="for $600")
SHORTS = [dict(title="Paid $600 to save 3 days. Saved 1", scenes=[0, 5], caption_hook="You sped up the right job. So what went wrong?")]
