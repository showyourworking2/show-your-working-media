"""Network flow (NET10)."""
ID = "NET10"
TITLE = "Network flow"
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
POS = {"S": (55, 250), "A": (215, 90), "B": (215, 410), "C": (425, 90), "D": (425, 410), "T": (585, 250)}
ED = [("S","A",0,10), ("S","B",0,8), ("A","C",0,6), ("A","B",0,2), ("B","D",0,7), ("D","C",0,3), ("C","T",0,9), ("D","T",0,8)]
def cut(svg, *lines):
    """Add dashed maroon cut lines: each a list of points."""
    p = "".join('<path d="M%s" fill="none" stroke="#7A1F3D" stroke-width="6" stroke-dasharray="16 12"/>' % " L".join("%d,%d" % q for q in l) for l in lines)
    return svg.replace("</svg>", p + "</svg>")
G = net("g1", 640, 500, POS, ED, directed=True)
C1 = cut(net("g2", 640, 500, POS, ED, directed=True), [(270, 20), (270, 480)])
C2 = cut(net("g3", 640, 500, POS, ED, directed=True), [(470, 20), (470, 290), (354, 330), (354, 480)])
XP = {"W": (50, 215), "A": (200, 75), "B": (200, 355), "C": (390, 75), "D": (390, 355), "T": (540, 215)}
XE = [("W","A",0,8), ("W","B",0,6), ("A","B",0,3), ("A","C",0,4), ("B","C",0,2), ("B","D",0,7), ("C","D",0,2), ("C","T",0,9), ("D","T",0,5)]
X = net("g5", 590, 430, XP, XE, directed=True, r=34)

S("The hook", [
 "Here's a water network. The numbers are the most each pipe can carry, in litres per second.",
 "Eighteen can leave the source, S. Seventeen can arrive at the sink, T. So how much can actually get through?",
 "Not eighteen. Not even seventeen. Something in the middle is holding it back, and there's a neat way to find it."],
 [(0,"up",mono("Networks · maximum flow"),None,""),(1,"pen",P("out of S: 18","pen big2"),"Eighteen can leave",""),(1,"pen",P("into T: 17","pen big2"),"Seventeen can arrive",""),
  (2,"stamp",ans("less than both"),"Not even seventeen","")], padtop=110, right=G, right_beat=0, right_at="Here's a water")
S("Source, sink and capacity", [
 "Flow starts at the source and ends at the sink. Each number is a capacity. It's the most that edge can carry, and only in the direction of the arrow.",
 "At every vertex in between, flow can't build up. Whatever goes in has to come out.",
 "Take one path. S, A, C, T. The capacities are ten, six and nine.",
 "So that path can only carry six. The smallest number is the bottleneck.",
 "In a whole network, the bottleneck isn't one pipe. It's a set of pipes. That's called a cut."],
 [(0,"pen",L(1,"capacity = the most it can carry","wl s"),"Each number is",""),(1,"pen",L(2,"flow in = flow out","wl s"),"Whatever goes in",""),(2,"pen",L(3,"S A C T: &nbsp;10, 6, 9","wl s"),"S, A, C, T",""),
  (3,"up",res("smallest = 6, the bottleneck"),"The smallest number",""),(4,"up",'<div class="sm gap">Whole network: look for a '+hl("cut")+'</div>',"That's called a cut","")], right=G, right_beat=0, right_at="Flow starts")
S("What a cut is", [
 "A cut is a line that separates the source from the sink. Remove every edge it crosses, and nothing can get from S to T.",
 "The capacity of a cut is the total of the edges going across it, from the source side to the sink side.",
 "This cut has S, A, B and C on the source side. It crosses three edges. C to T, D to C, and B to D.",
 "C to T goes across. Nine. B to D goes across. Seven.",
 "But D to C goes backwards, from the sink side to the source side. So don't count it. The capacity is nine plus seven. Sixteen."],
 [(0,"pen",L(1,"a cut separates S from T","wl s"),"A cut is",""),(1,"pen",L(2,"add edges going source → sink side","wl s"),"The capacity of a cut",""),(3,"pen",L(3,"CT 9 and BD 7 count","wl s"),"C to T goes across",""),
  (4,"pen",L(4,"DC goes backwards: 0","wl s"),"But D to C",""),(4,"up",res("cut capacity = 9 + 7 = <b>16</b>"),"The capacity is nine","")], right=C2, right_beat=2, right_at="This cut has")
S("Example 1 · the minimum cut", [
 "Everything has to cross every cut. So the flow can never be more than any cut's capacity.",
 "And here's the theorem. The maximum flow equals the capacity of the smallest cut. Max flow, min cut.",
 "So try some cuts. S on its own is ten plus eight. Eighteen. S and A is eight, plus two, plus six. Sixteen.",
 "Just before T is seventeen. And the one we did was sixteen.",
 "Now S, A and B together. It only crosses A to C, and B to D. Six plus seven. Thirteen. None of the other cuts is smaller.",
 "So the maximum flow is thirteen litres per second."],
 [(1,"up",'<div class="mid">'+hl("max flow = min cut")+'</div>',"Max flow, min cut",""),(2,"up",tb([["source side","cut"],["S","10 + 8 = 18"],["S, A","8 + 2 + 6 = 16"],["S, A, B, C, D","9 + 8 = 17"],["S, A, B, C","9 + 7 = 16"],["S, A, B","6 + 7 = <b>13</b>"]],32),"So try some",""),
  (5,"up",res("maximum flow = <b>13</b> L/s"),"So the maximum","")], right=C1, right_beat=2, right_at="So try some", padtop=40)
S("Example 2 · upgrading a pipe", [
 "Example two. You can afford to upgrade one pipe by four litres per second. Which pipes are worth it?",
 "S to A? It isn't in the minimum cut. So that cut's still thirteen, and nothing changes. It's money wasted.",
 "It has to be an edge in the minimum cut. Try A to C, from six up to ten.",
 "That cut's now ten plus seven, seventeen. But careful. The cut we found earlier, C to T with B to D, is still sixteen.",
 "So sixteen is the new minimum. The flow goes up by three, not four. After any change, check the other cuts again."],
 [(0,"up",mono("Upgrade one edge by 4"),None,""),(1,"pen",L(1,"SA + 4: &nbsp;still 13","wl s"),"So that cut's",""),(2,"pen",L(2,"AC: 6 → 10","wl s"),"Try A to C",""),(3,"pen",L(3,"that cut: 10 + 7 = 17","wl s"),"That cut's now",""),
  (3,"pen",L(4,"cut CT, BD: 9 + 7 = "+hl("16"),"wl s"),"is still sixteen",""),(4,"up",res("new maximum <b>16</b>, up by 3, not 4"),"So sixteen is","")], right=C1.replace("g2", "g6"), right_beat=0, right_at="You can afford")
S("Back to the hook", [
 "Back to our network. Eighteen can leave, and seventeen can arrive. But look at the middle.",
 "To get from the left side to the right side, water has to use A to C, or B to D. There's no other way across.",
 "Those two carry six and seven. So thirteen is the limit, however big the other pipes are.",
 "And you can actually reach it. Send six along S, A, C, T. Send seven along S, B, D, T.",
 "Thirteen in total. When both of those middle pipes are full, you can't do any better."],
 [(0,"pen",P("18 out, 17 in","pen big2"),"Eighteen can leave",""),(1,"pen",L(1,"only AC and BD cross the middle","wl s"),"water has to use",""),(2,"pen",L(2,"6 + 7 = 13","wl s"),"Those two carry",""),
  (3,"pen",L(3,"SACT: 6, &nbsp;SBDT: 7","wl s"),"Send six along",""),(4,"stamp",ans("maximum flow 13"),"Thirteen in total","")], right=C1.replace("g2", "g7"), right_beat=0, right_at="Back to our")
mistakes("backward edges", "CT + DC + BD = 9 + 3 + 7 = 19", "DC goes backwards: 9 + 7 = 16", "",
 "using the source edges", "max flow = 10 + 8 = 18", "max flow = smallest cut = 13", "",
 ["Now, the mistakes that cost marks.",
  "Mistake one. Counting an edge that goes the wrong way. In our first cut, with S, A, B and C on the source side, students add D to C, and get nineteen.",
  "Check each arrow. If it goes from the sink side back to the source side, it counts as zero. The cut is sixteen.",
  "Mistake two. Just adding the edges out of the source. That gives eighteen.",
  "That's only one cut. The maximum flow is the smallest cut, and here that's thirteen."],
 ["students add","If it goes","Just adding","The maximum flow is"])
S("Exam-style question", [
 "Here's an exam style question. Water flows from a dam, W, to a town, T. Capacities are in megalitres per day. Part a. Find the capacity of the cut with W, A, B and D on the source side. Part b. Find the maximum flow. Part c. The pipe from D to T is upgraded from five to eight. Find the new maximum flow.",
 "Pause the video and have a go first.",
 "Welcome back. Part a. The edges going across are A to C, four, B to C, two, and D to T, five. C to D goes backwards, so leave it out. Eleven.",
 "Part b. Check other cuts. W on its own is fourteen. W, A and B is four, plus two, plus seven. Thirteen. Just before T, it's nine plus five. Fourteen.",
 "None of the cuts is below eleven, so the maximum flow is eleven megalitres per day. You can reach it. C sends six on to T, and D sends five.",
 "Part c. That cut's now four, plus two, plus eight. Fourteen. But the cut with W, A and B is still thirteen, and no other cut is smaller.",
 "So the new maximum is thirteen. The pipe got three bigger, but the flow only went up by two."],
 [(0,"up",exam("(a) Find the capacity of the cut with W, A, B, D on the source side. (b) Find the maximum flow from W to T. (c) DT is upgraded from 5 to 8. Find the new maximum flow."),None,""),
  (2,"up",res("(a) AC 4 + BC 2 + DT 5 = 11","res s"),"The edges going",""),(3,"pen",L(1,"W: 14 · WAB: 13 · before T: 14","wl s"),"Check other cuts",""),
  (4,"up",res("(b) max flow = min cut = 11 ML/day","res s"),"so the maximum flow",""),(5,"pen",L(2,"WABD: 14, &nbsp;WAB: still 13","wl s"),"That cut's now",""),(6,"up",res("(c) 13 ML/day, up by only 2","res s"),"So the new maximum","")],
 padtop=0, pause=1, right=X, right_beat=0, right_at="Water flows")
S("Summary", [
 "So, a cut separates the source from the sink. Add only the edges going forwards. Backwards counts as zero. The smallest cut is the maximum flow. And to get more through, upgrade an edge in that cut, then check again.",
 "Next up is assignment problems and the Hungarian algorithm.", SIGN],
 [(0,"up",'<div class="mid">'+hl("max flow = min cut")+'</div>',None,""),(0,"up",srow("forwards","add the capacity"),"Add only",""),(0,"up",srow("backwards","counts as 0","pn"),"Backwards counts",""),(0,"up",srow("upgrade","an edge in the min cut","mr"),"upgrade an edge",""),
  (1,"stamp",nxt("Hungarian algorithm"),None,"")], padtop=130, layout="center")
YT = dict(title="Maximum Flow, Minimum Cut: Why 18 Out Is Only 13",
 hook="How to find the maximum flow through a network: sources and sinks, the capacity of a cut, the max-flow min-cut theorem, and what happens when you upgrade an edge.",
 chapters=["18 out, 17 in, how much gets through?","Source, sink and capacity","What a cut is","Example 1: the minimum cut","Example 2: upgrading a pipe","Back to the network","Common mistakes that cost marks","Exam-style question","Summary"],
 covered=["Sources, sinks and capacities","The capacity of a cut","The max-flow min-cut theorem","Edges that go backwards across a cut","The effect of changing an edge's capacity"],
 assumes="directed networks and weighted edges",
 problems=[(3,"Find the maximum flow from S to T by comparing cuts."),(4,"Upgrade one pipe by 4 L/s. What is the new maximum flow?"),(7,"Find a cut capacity and the maximum flow from a dam to a town, then upgrade one pipe.")],
 tags=["network flow","maximum flow","minimum cut","max flow min cut","cut capacity","source and sink","networks general maths","general maths networks","further maths"],
 hashtags=["maths","networks","generalmaths"])
THUMB = dict(title_a="NETWORK ", title_b="FLOW", pen="18 out, 17 in", head='HOW MUCH <span class="hlwrap">GETS THROUGH?<b></b></span>', stamp_big="13", stamp_small="not 17")
SHORTS = [dict(title="18 leaves, 17 can arrive. Only 13 gets through", scenes=[0, 5], caption_hook="The bottleneck isn't where you think.")]
