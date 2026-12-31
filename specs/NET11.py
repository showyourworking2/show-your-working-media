"""Assignment problems (NET11)."""
ID = "NET11"
TITLE = "Assignment problems"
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
ST = ["Back", "Breast", "Fly", "Free"]; WHO = ["Ana", "Ben", "Cal", "Dee"]
T0 = [[69, 80, 67, 59], [75, 82, 72, 63], [79, 83, 77, 70], [76, 89, 73, 67]]
T1 = [[10, 21, 8, 0], [12, 19, 9, 0], [9, 13, 7, 0], [9, 22, 6, 0]]
T2 = [[1, 8, 2, 0], [3, 6, 3, 0], [0, 0, 1, 0], [0, 9, 0, 0]]
T3 = [[0, 7, 1, 0], [2, 5, 2, 0], [0, 0, 1, 1], [0, 9, 0, 1]]
PICK = [0, 3, 1, 2]
YL = "background:#F6D96B"
def mt(M, rows=WHO, cols=ST, hot=(), lr=(), lc=(), px=36):
    """Labelled table: hot cells yellow and bold, covered rows / columns shaded grey-blue."""
    h = "<tr>" + "".join("<th>%s</th>" % c for c in [""] + list(cols)) + "</tr>"
    for i, r in enumerate(M):
        h += "<tr><td>%s</td>" % rows[i] + "".join('<td style="%s">%s</td>' % ("background:#F6D96B;font-weight:800" if (i, j) in hot else "background:#D5DCEC" if (i in lr or j in lc) else "", x) for j, x in enumerate(r)) + "</tr>"
    return '<div><table class="tbl" style="font-size:%dpx">%s</table></div>' % (px, h)
HOT = [(i, PICK[i]) for i in range(4)]
XM = [[11, 12, 9, 10], [8, 11, 7, 12], [8, 3, 6, 5], [9, 3, 12, 8]]
XC = [[1, 3, 0, 0], [0, 4, 0, 4], [4, 0, 3, 1], [5, 0, 9, 4]]
XD = [[1, 4, 0, 0], [0, 5, 0, 4], [3, 0, 2, 0], [4, 0, 8, 3]]
WK, JB = ["P", "Q", "R", "S"], ["J1", "J2", "J3", "J4"]
BP = net("b1", 560, 520, {"P": (110, 90), "Q": (110, 260), "R": (110, 430), "1": (450, 90), "2": (450, 260), "3": (450, 430)}, [("P","1"), ("P","2"), ("Q","2"), ("R","2"), ("R","3")])

S("The hook", [
 "Four swimmers, four strokes. Everyone swims one leg of the relay. These are their times, in seconds.",
 "Ana's the fastest at everything. So where do you put her?",
 "The obvious way is to go down the strokes, and pick the fastest swimmer left each time. That team takes two hundred and ninety four seconds.",
 "But there's a team that's six seconds faster. And there's a method that finds it every time."],
 [(0,"up",mt(T0),"These are their",""),(2,"up",'<div class="mid gap">Fastest left each time: 294 s</div>',"That team takes",""),(3,"stamp",ans("6 seconds faster"),"six seconds faster","")], padtop=50)
S("Bipartite graphs", [
 "An assignment problem matches one group to another, one to one. People to jobs. You can draw it as a bipartite graph. Two groups, and every edge goes from one group to the other.",
 "Here, P can do job one or two. Q can only do job two. R can do two or three.",
 "Start with whoever has the fewest choices. Q has to do job two.",
 "That leaves P with job one, and R with job three. Done, just by looking.",
 "But when everyone can do everything, and each choice has a cost, you need an algorithm."],
 [(0,"pen",L(1,"bipartite: two groups","wl s"),"Two groups",""),(2,"pen",L(2,"fewest choices first: Q → 2","wl s"),"Q has to",""),(3,"pen",L(3,"P → 1, &nbsp;R → 3","wl s"),"That leaves P",""),(4,"up",res("With costs: Hungarian algorithm"),"you need an algorithm","")], right=BP, right_beat=1, right_at="Here, P can")
S("The Hungarian algorithm", [
 "It's called the Hungarian algorithm. The idea is to turn the best choices into zeros.",
 "Step one. In each row, subtract the smallest number. Step two. In each column, subtract the smallest number.",
 "Step three. Cover all the zeros with as few straight lines as you can, across or down.",
 "If the number of lines equals the number of rows, you're ready. Allocate using the zeros.",
 "If not, find the smallest uncovered number. Subtract it from everything uncovered, add it wherever two lines cross, and cover the zeros again."],
 [(1,"pen",L(1,"subtract each row's minimum","wl s"),"In each row",""),(1,"pen",L(2,"subtract each column's minimum","wl s"),"In each column",""),(2,"pen",L(3,"cover the zeros, fewest lines","wl s"),"Cover all the",""),
  (3,"up",res("lines = rows: allocate","res s"),"If the number",""),(4,"pen",L(4,"if not: smallest uncovered number,<br>subtract if uncovered, add where lines cross","wl s"),"find the smallest","")])
S("Example 1 · rows, then columns", [
 "Do it for the relay. Ana's smallest is fifty nine, so take fifty nine off her row. Ten, twenty one, eight, zero.",
 "Ben, take off sixty three. Cal, seventy. Dee, sixty seven. Now every row has a zero, but they're all in freestyle.",
 "So do the columns. The smallest numbers are nine, thirteen, six and zero.",
 "Take those off. Now there are zeros in every column too."],
 [(0,"up",mono("After the rows"),None,""),(0,"up",mt(T1, px=32),"Ten, twenty one",""),(2,"up",'<div class="sm">column minimums: 9, 13, 6, 0</div>',"The smallest numbers",""),(3,"up",res("a zero in every row and column","res s"),"Now there are","")], padtop=20, right=mt(T2, px=34), right_beat=3, right_at="Take those off")
S("Example 1 · cover and adjust", [
 "Now cover the zeros. Three lines will do it. Cal's row, Dee's row, and the freestyle column.",
 "Three lines, but there are four rows. So we're not ready.",
 "The smallest uncovered number is one. Take one off every uncovered number.",
 "Add one where two lines cross. That's Cal's freestyle and Dee's freestyle. Everything else that's covered stays the same.",
 "Cover the zeros again. This time you need four lines. Cal, Dee, backstroke and freestyle. Four lines, four rows. We're ready."],
 [(0,"up",mt(T2, lr=(2, 3), lc=(3,), px=32),"Three lines will",""),(1,"up",'<div class="sm">3 lines, 4 rows: not ready</div>',"Three lines, but",""),(2,"up",'<div class="sm">smallest uncovered: '+hl("1")+'</div>',"The smallest uncovered",""),(3,"up",'<div class="sm">uncovered − 1, &nbsp;crossings + 1</div>',"Add one where",""),
  (4,"up",res("4 lines: ready","res s"),"This time you","")], padtop=20, right=mt(T3, px=34), right_beat=3, right_at="Add one where")
S("Example 2 · when you want the most", [
 "Example two. Three salespeople, three regions, and the sales they'd make, in thousands of dollars. This time you want the biggest total.",
 "The algorithm only finds the smallest. So flip it. Take every number away from the biggest one in the table. That's twenty.",
 "Now run it as usual. Take off the row minimums, zero, five and one. Then the column minimums, one, one and zero.",
 "Three lines are needed, so allocate. L only has a zero in west. So K takes north. That leaves J with south.",
 "Go back to the original table for the total. Nineteen plus fourteen plus nineteen is fifty two thousand dollars."],
 [(0,"up",mt([[8, 19, 20], [14, 10, 15], [8, 17, 19]], "JKL", ["North", "South", "West"], px=32),"Three salespeople",""),(1,"up",'<div class="sm">maximum: use '+hl("20 − each number")+'</div>',"Take every number",""),
  (1,"up",mt([[12, 1, 0], [6, 10, 5], [12, 3, 1]], "JKL", ["North", "South", "West"], px=32),"That's twenty",""),(3,"up",'<div class="sm">L west, K north, J south</div>',"L only has",""),
  (4,"up",res("19 + 14 + 19 = <b>$52 000</b>","res s"),"Nineteen plus fourteen","")], padtop=0, right=mt([[11, 0, 0], [0, 4, 0], [10, 1, 0]], "JKL", ["North", "South", "West"], hot=[(0, 1), (1, 0), (2, 2)], px=34), right_beat=2, right_at="Then the column")
S("Back to the hook", [
 "Back to the relay. Use the zeros from the Hungarian algorithm, and give each swimmer one stroke.",
 "Ben only has a zero in freestyle, so Ben swims freestyle. That leaves Ana with backstroke.",
 "Backstroke's taken, so Dee swims butterfly. And Cal swims breaststroke.",
 "Now add the real times. Sixty nine, plus sixty three, plus eighty three, plus seventy three. Two hundred and eighty eight seconds.",
 "Six seconds faster. And look where Ana is. Freestyle's her best time, but the team's faster with her in backstroke. The best team isn't everyone doing their best stroke."],
 [(0,"up",mt(T3, hot=HOT, px=32),"Use the zeros",""),(3,"up",res("69 + 63 + 83 + 73 = <b>288 s</b>","res s"),"Two hundred and eighty",""),(4,"stamp",ans("294 → 288"),"Six seconds faster","")], padtop=20, right=mt(T0, hot=HOT, px=34), right_beat=3, right_at="Now add the")
mistakes("adding up the zeros' table", "total = 0 + 0 + 0 + 0", "total = 69 + 63 + 83 + 73 = 288", "",
 "where two lines cross", "leave the crossings alone", "add the 1 at each crossing", "",
 ["Now, the mistakes that cost marks.",
  "Mistake one. Finding the total from the reduced table. The zeros only tell you who goes where.",
  "Go back to the original table and add those numbers. Two hundred and eighty eight.",
  "Mistake two. In the adjusting step, students subtract from the uncovered numbers, but forget the crossings.",
  "Where two lines cross, you have to add the same number. Cover with one line, no change. Two lines, add. None, subtract."],
 ["The zeros only","Go back to","but forget","Where two lines"])
S("Exam-style question", [
 "Here's an exam style question. The table shows the cost, in hundreds of dollars, for four contractors, P, Q, R and S, to do four jobs. Each does one job. Part a. Carry out the row and column steps. Part b. Explain why another step is needed. Part c. Find the cheapest allocation and its cost.",
 "Pause the video and have a go first.",
 "Welcome back. Part a. The row minimums are nine, seven, three and three. After that, the column minimums are one, zero, zero and one. That gives this table.",
 "Part b. All the zeros can be covered with three lines. P's row, Q's row, and the job two column. Three is less than four, so you have to adjust.",
 "The smallest uncovered number is one. Subtract it from the uncovered numbers, and add it at the crossings. Now it takes four lines, so you can allocate.",
 "Part c. S only has a zero in job two. So R takes job four. Then P takes job three, and Q takes job one.",
 "Nine, plus eight, plus five, plus three is twenty five. In hundreds, that's two thousand five hundred dollars."],
 [(0,"up",'<div class="sm"><span class="tag small">Exam-style</span> &nbsp;Costs in $100s. (a) Do the row and column steps. (b) Why is another step needed? (c) Cheapest allocation and cost?</div>',None,""),(2,"up",mt(XC, WK, JB, lr=(0, 1), lc=(1,), px=30),"That gives this",""),
  (4,"up",mt(XD, WK, JB, hot=[(0, 2), (1, 0), (2, 3), (3, 1)], px=30).replace("<div>", '<div style="margin:-324px 0 0 510px">', 1),"Subtract it from",""),
  (3,"up",'<div class="sm">(b) 3 lines cover the zeros, and 3 &lt; 4</div>',"Three is less",""),
  (6,"up",res("(c) P3, Q1, R4, S2: 9 + 8 + 5 + 3 = 25, so $2500","res s"),"Nine, plus eight","")], padtop=0, pause=1, right=mt(XM, WK, JB, px=34), right_beat=0, right_at="The table shows")
S("Summary", [
 "So, rows first, then columns. Cover the zeros. If you've got enough lines, allocate. If not, adjust and try again. For a maximum, subtract everything from the biggest number first. And always total from the original table.",
 "Next up is critical path extras, with dummy activities and crashing.", SIGN],
 [(0,"up",'<div class="mid">'+hl("Turn the best choices into zeros")+'</div>',None,""),(0,"up",srow("lines = rows","allocate"),"If you've got",""),(0,"up",srow("too few","adjust and repeat","pn"),"If not, adjust",""),(0,"up",srow("maximum","biggest − each number","mr"),"For a maximum",""),
  (1,"stamp",nxt("Critical path extras"),None,"")], padtop=130, layout="center")
YT = dict(title="Hungarian Algorithm: The Relay Team That's 6 s Faster",
 hook="How to solve assignment problems: bipartite graphs, the Hungarian algorithm step by step, the adjusting step, and how to handle maximum problems.",
 chapters=["Four swimmers, four strokes","Bipartite graphs","The Hungarian algorithm","Example 1: rows, then columns","Example 1: cover and adjust","Example 2: finding a maximum","Back to the relay","Common mistakes that cost marks","Exam-style question","Summary"],
 covered=["Bipartite graphs and allocation by inspection","Row and column reduction","Covering zeros and the adjusting step","Minimum cost assignments","Maximum profit assignments"],
 assumes="reading a table of costs or times",
 problems=[(0,"Four swimmers have different times for each stroke. Find the fastest relay team."),(5,"Three salespeople and three regions: find the allocation with the biggest total sales."),(8,"Four contractors and four jobs: find the cheapest allocation.")],
 tags=["hungarian algorithm","assignment problem","bipartite graph","allocation problems","minimum cost assignment","networks general maths","general maths networks","further maths","hungarian method"],
 hashtags=["maths","networks","generalmaths"])
THUMB = dict(title_a="HUNGARIAN ", title_b="ALGORITHM", pen="294 s → 288 s", head='WHO SWIMS <span class="hlwrap">WHAT?<b></b></span>', stamp_big="−6 s", stamp_small="same team")
SHORTS = [dict(title="Your fastest swimmer is in the wrong spot", scenes=[0, 6], caption_hook="She's fastest at everything. Where does she go?")]
