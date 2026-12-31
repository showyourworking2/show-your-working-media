"""Volumes of revolution (SCA08)."""
ID = "SCA08"
TITLE = "Volumes of revolution"
FOOTER = "Further calculus"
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
def region(svg, w, h, xr, yr, top, bot, x0, x1):
    """Shade the region between two curves on a graph() of the same size and ranges."""
    (a, b), (c, d) = xr, yr
    X = lambda x: 30 + (x - a) / (b - a) * (w - 60)
    Y = lambda y: h - 30 - (y - c) / (d - c) * (h - 60)
    xs = [x0 + (x1 - x0) * i / 60 for i in range(61)]
    p = [(x, top(x)) for x in xs] + [(x, bot(x)) for x in reversed(xs)]
    i = svg.index("<line") if "<line" in svg else svg.index("<path")
    return svg[:i] + '<path d="M' + " L".join(f"{X(x):.1f},{Y(y):.1f}" for x, y in p) + ' Z" fill="#F6D96B" fill-opacity=".65"/>' + svg[i:]
def GR(gid, xr, yr, fns, top, bot, x0, x1, w=600, h=480, **k): return region(graph(gid, w, h, xr, yr, fns, **k), w, h, xr, yr, top, bot, x0, x1)
sq = lambda x: x * x
rt = lambda x: x ** 0.5 if x >= 0 else None
def rtf(x):
    if x < 0: raise ValueError
    return x ** 0.5
HK = lambda i: GR(i, (-0.2, 1.3), (-0.15, 1.3), [(lambda x: x, "blue"), (sq, "maroon")], lambda x: x, sq, 0, 1, points=[(1, 1)], labels=[(0.2, 0.62, "y = x"), (0.78, 0.5, "y = x²"), (1, "1")])
S("The hook", [
 "Take the region between y equals x and y equals x squared. Spin it around the x axis, and you get a solid with a hollow inside.",
 "To find its volume, a lot of students subtract the curves, then square. That answer's four times too small.",
 "The fix is to do those two steps the other way round. Here's why."],
 [(0,"up",mono("Specialist · calculus"),None,""),(1,"pen",'<div class="pen big2">'+strike("π ∫ (x − x²)² dx")+'</div>',"subtract the curves",""),(1,"stamp",ans("4 times too small"),"four times too small",""),(2,"up",'<div class="mid gap">Square first, then subtract</div>',"do those two","")], padtop=100, right=HK("g1"), right_beat=0, right_at="Take the region")
S("The disc method", [
 "Start with one curve. Take the region under it, and spin it around the x axis.",
 "Now slice the solid straight across. Each slice is a thin disc. Its radius is the height of the curve, y.",
 "The area of a circle is pi r squared. So the disc has area pi y squared, and thickness d x.",
 "Add up all the discs with an integral. The volume is pi, times the integral of y squared, d x."],
 [(1,"pen",L(1,"each slice is a disc, radius y"),"Each slice is",""),(2,"pen",L(2,"disc: πy² × dx"),"So the disc has",""),(3,"up",res("V = π ∫ y² dx, &nbsp;from x = a to x = b"),"The volume is pi","")],
 right=GR("g2", (-0.6, 4.6), (-0.4, 2.5), [(rtf, "blue")], rtf, lambda x: 0, 0, 4, points=[(4, 2)], labels=[(2.1, 1.95, "y = √x"), (3.6, "4")]), right_beat=0, right_at="Take the region", padtop=90)
S("Example 1 · about the x-axis", [
 "Example one. The region under y equals root x, from zero to four, is rotated about the x axis. Find the volume.",
 "V is pi, times the integral of root x, all squared, from zero to four.",
 "Root x squared is just x. That integrates to x squared over two.",
 "Put in four and you get eight. Put in zero and you get zero.",
 "So the volume is eight pi cubic units."],
 [(0,"up",'<div class="sm">y = √x, &nbsp;0 ≤ x ≤ 4, &nbsp;about the x-axis</div>',"is rotated about",""),(1,"pen",L(1,"V = π ∫₀⁴ (√x)² dx"),"V is pi",""),(2,"pen",L(2,"= π ∫₀⁴ x dx = π[x²/2]₀⁴"),"That integrates to",""),(3,"pen",L(3,"= π(8 − 0)"),"Put in four",""),(4,"up",res("V = <b>8π</b> units³"),"So the volume","")], padtop=70)
S("Example 2 · about the y-axis", [
 "Example two. The curve y equals x squared plus one, between y equals one and y equals four, is rotated about the y axis to make a bowl. Find the volume it holds.",
 "Now the slices are flat, stacked up the y axis. So the radius is x, and the thickness is d y. V is pi, times the integral of x squared, d y.",
 "Everything has to be in terms of y, including the limits. Rearrange the curve. x squared equals y minus one.",
 "So integrate y minus one, from one to four. That's y squared over two, minus y.",
 "At four, it's eight minus four. Four. At one, it's a half minus one. Negative a half. Four minus negative a half is four and a half.",
 "So the bowl holds nine pi over two cubic units."],
 [(1,"up",res("V = π ∫ x² dy","res s"),"V is pi",""),(2,"pen",L(1,"x² = y − 1, &nbsp;y from 1 to 4","wl s"),"x squared equals",""),(3,"pen",L(2,"V = π ∫₁⁴ (y − 1) dy = π[y²/2 − y]₁⁴","wl s"),"So integrate y",""),(4,"pen",L(3,"= π(4 − (−1/2))","wl s"),"Four minus negative",""),(5,"up",res("V = "+frac("9π","2")+" units³"),"So the bowl","")],
 right=GR("g3", (-2.2, 2.6), (-0.4, 4.8), [(lambda x: x*x+1, "blue")], lambda x: 4, lambda x: x*x+1, -(3**0.5), 3**0.5, points=[(0, 1), (3**0.5, 4)], labels=[(0, 0.75, "1"), (1.72, 3.7, "y = 4")]), right_beat=0, right_at="The curve y", padtop=60)
S("Example 3 · between two curves", [
 "Now two curves. Example three. The region between y equals x plus two and y equals x squared is rotated about the x axis.",
 "Each slice is a disc with a hole in it. That's called a washer. Its area is the big circle, minus the small circle. Pi times the outer radius squared, minus the inner radius squared.",
 "First, find where they meet. x squared equals x plus two. Factorise, and that's at x equals negative one and x equals two. In between, the line is on top, so it's the outer radius.",
 "V is pi, times the integral of x plus two, all squared, minus x squared, all squared.",
 "Expand it. x squared, plus four x, plus four, minus x to the fourth. Then integrate each term.",
 "At two, it's one hundred and eighty four on fifteen. At negative one, it's negative thirty two on fifteen. Subtract, and you get two hundred and sixteen on fifteen, which is seventy two on five.",
 "So the volume is seventy two pi over five."],
 [(1,"up",res("V = π ∫ (outer² − inner²) dx","res s"),"Pi times the outer",""),(2,"pen",L(1,"(x − 2)(x + 1) = 0: &nbsp;x = −1, 2","wl s"),"Factorise, and",""),(3,"pen",L(2,"π ∫₋₁² ((x + 2)² − (x²)²) dx","wl s"),"V is pi",""),(4,"pen",L(3,"= π[x³/3 + 2x² + 4x − x⁵/5]₋₁²","wl s"),"Then integrate",""),(5,"pen",L(4,"= π(184/15 − (−32/15))","wl s"),"At two, it's",""),(6,"up",res("V = "+frac("72π","5")+" units³"),"So the volume","")],
 right=GR("g4", (-1.8, 2.7), (-0.5, 4.8), [(lambda x: x+2, "blue"), (sq, "maroon")], lambda x: x+2, sq, -1, 2, points=[(-1, 1), (2, 4)], labels=[(-1.38, 3.05, "y = x + 2"), (1.35, 1.3, "y = x²"), (-1, "−1"), (2, "2")]), right_beat=0, right_at="The region between", padtop=30)
S("Back to the hook", [
 "Back to y equals x and y equals x squared. They meet at zero and one, and the line's on top.",
 "Slice the solid, and each slice is a ring. The big circle has radius x. The hole has radius x squared.",
 "So square each one, then subtract. V is pi, times the integral of x squared minus x to the fourth. That's pi times a third minus a fifth. Two pi over fifteen.",
 "The wrong way is the integral of x minus x squared, all squared. That gives pi over thirty.",
 "Two fifteenths is four thirtieths. So the wrong way really is four times too small. It fills the hole in, and makes one small solid disc instead of a ring."],
 [(1,"pen",L(1,"ring: outer x, &nbsp;inner x²","wl s"),"The big circle",""),(2,"pen",L(2,"π ∫₀¹ (x² − x⁴) dx = π(1/3 − 1/5)","wl s"),"V is pi",""),(2,"up",res("V = "+frac("2π","15")),"Two pi over",""),(3,"pen",L(3,"π ∫₀¹ (x − x²)² dx = "+strike("π/30"),"wl s"),"That gives pi",""),(4,"stamp",ans("2π/15 = 4 × π/30"),"Two fifteenths is","")], right=HK("g5"), right_beat=0, right_at="Back to y", padtop=60)
mistakes("two curves", "π ∫ (outer − inner)² dx", "π ∫ (outer² − inner²) dx", "",
 "about the y-axis", "π ∫ (y − 1) dy with limits in x", "π ∫ (y − 1) dy with limits in y", "",
 ["Now, the mistakes that cost marks.",
  "Mistake one. Subtracting before you square. That's the one from the start.",
  "A ring is one circle minus another circle. So it's outer squared, minus inner squared.",
  "Mistake two. Rotating about the y axis, but using x values for the limits.",
  "If it says d y, the limits are y values. In example two, that's one and four."],
 ["Subtracting before","So it's outer","but using x","If it says"])
S("Exam-style question", [
 "Here's an exam style question. A region in the first quadrant is bounded by y equals four minus x squared and the two axes. Part a. Find the volume when it's rotated about the x axis. Part b. Find the volume when it's rotated about the y axis. Part c. The line y equals four minus two x is drawn. Find the volume when the region between the curve and the line is rotated about the x axis.",
 "Pause the video and have a go first.",
 "Welcome back. Part a. The curve hits the x axis at two. So integrate four minus x squared, all squared, from zero to two. That's sixteen, minus eight x squared, plus x to the fourth.",
 "You get thirty two, minus sixty four on three, plus thirty two on five. Two hundred and fifty six pi on fifteen.",
 "Part b. x squared equals four minus y, with y from zero to four. It integrates to four y, minus y squared over two. That's sixteen minus eight. Eight pi.",
 "Part c. They meet at zero and two, and the curve is on top. So take away the cone the line makes. Pi times the integral of four minus two x, all squared, is thirty two pi on three.",
 "That's one hundred and sixty on fifteen. Two hundred and fifty six minus one hundred and sixty is ninety six. Ninety six on fifteen is thirty two pi on five."],
 [(0,"up",exam("First-quadrant region under y = 4 − x². Find the volume when it is rotated (a) about the x-axis, (b) about the y-axis. (c) The region between y = 4 − x² and y = 4 − 2x is rotated about the x-axis. Find the volume."),None,""),
  (2,"pen",L(1,"π ∫₀² (16 − 8x² + x⁴) dx","wl s"),"That's sixteen, minus",""),(3,"up",res("(a) π(32 − 64/3 + 32/5) = 256π/15","res s"),"You get thirty",""),(4,"up",res("(b) π ∫₀⁴ (4 − y) dy = π[4y − y²/2]₀⁴ = 8π","res s"),"That's sixteen minus",""),(5,"pen",L(2,"π ∫₀² (4 − 2x)² dx = 32π/3","wl s"),"Pi times the integral",""),(6,"up",res("(c) 256π/15 − 160π/15 = 32π/5","res s"),"Ninety six on","")], padtop=0, pause=1,
 right=GR("g6", (-0.5, 2.5), (-0.6, 4.6), [(lambda x: 4-x*x, "blue"), (lambda x: 4-2*x, "maroon")], lambda x: 4-x*x, lambda x: 4-2*x, 0, 2, 480, 420, points=[(0, 4), (2, 0)], labels=[(2, "2")]), right_beat=5, right_at="They meet at")
S("Summary", [
 "So, about the x axis, it's pi times the integral of y squared, d x. About the y axis, it's x squared, d y, with y limits. And between two curves, square first, then subtract.",
 "Next up is related rates of change.", SIGN],
 [(0,"up",'<div class="mid">'+hl("Square first, then subtract")+'</div>',None,""),(0,"up",srow("x-axis","V = π ∫ y² dx"),"about the x",""),(0,"up",srow("y-axis","V = π ∫ x² dy","pn"),"About the y",""),(0,"up",srow("two curves","outer² − inner²","mr"),"And between two",""),
  (1,"stamp",nxt("Related rates"),None,"")], padtop=130, layout="center")
YT = dict(title="Volumes of Revolution: Why (x − x²)² Is 4x Too Small",
 hook="Volumes of solids of revolution: discs about the x-axis, rotating about the y-axis, and washers for the region between two curves.",
 chapters=["Subtract then square?","The disc method","Example 1: about the x-axis","Example 2: about the y-axis","Example 3: between two curves","Back to the hollow solid","Common mistakes that cost marks","Exam-style question","Summary"],
 covered=["Why V = π ∫ y² dx","Rotating about the x-axis","Rotating about the y-axis","Volumes between two curves (washers)"],
 assumes="definite integrals and expanding brackets",
 problems=[(2,"Find the volume when the region under y = √x, 0 ≤ x ≤ 4, is rotated about the x-axis."),(3,"y = x² + 1 between y = 1 and y = 4 is rotated about the y-axis. Find the volume."),(4,"The region between y = x + 2 and y = x² is rotated about the x-axis. Find the volume."),(7,"Rotate the first-quadrant region under y = 4 − x² about each axis, then the region between it and y = 4 − 2x about the x-axis.")],
 tags=["volumes of revolution","solids of revolution","washer method","disc method","volume by integration","specialist maths","extension maths","applications of integration","rotate about y axis"],
 hashtags=["maths","calculus","specialistmaths"])
THUMB = dict(title_a="VOLUMES OF ", title_b="REVOLUTION", pen="π ∫ (x − x²)² dx", head='SPOT THE <span class="hlwrap">MISTAKE<b></b></span>', stamp_big="4×", stamp_small="too small")
SHORTS = [dict(title="This volume is 4 times too small. Why?", scenes=[0, 5], caption_hook="Subtract then square, or square then subtract?")]
