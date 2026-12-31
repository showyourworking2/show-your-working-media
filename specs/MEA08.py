"""Area of land (MEA08)."""
ID = "MEA08"
TITLE = "Area of land"
FOOTER = "Measurement"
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
def land(gid, w, h, pts, base, offs=(), labs=(), poly=True, curve=()):
    """Survey diagram. pts: outline (x, y) in metres, y up. base: ((x, y), (x, y)) dashed line. offs: [((x, y), (x, y))] dashed offsets.
    labs: [(x, y, text, anchor)]. curve: extra outline drawn as a smooth creek."""
    A = list(pts) + [p for o in offs for p in o] + list(base) + list(curve)
    a, b = min(p[0] for p in A), max(p[0] for p in A); c, d = min(p[1] for p in A), max(p[1] for p in A)
    s = min((w - 130) / (b - a), (h - 130) / (d - c)); ox, oy = (w - s * (b - a)) / 2, (h - s * (d - c)) / 2
    X = lambda x: ox + (x - a) * s
    Y = lambda y: h - oy - (y - c) * s
    path = lambda ps: "M" + " L".join(f"{X(x):.0f},{Y(y):.0f}" for x, y in ps)
    o = [f'<svg id="{gid}" class="graph" width="{w}" height="{h}" viewBox="0 0 {w} {h}"><rect x="1.5" y="1.5" width="{w-3}" height="{h-3}" rx="18" class="gbox"/>']
    if poly: o.append(f'<path d="{path(pts)} Z" fill="#F6D96B" fill-opacity=".5" stroke="#1F3A7A" stroke-width="6" stroke-linejoin="round"/>')
    if curve:
        P_ = [(X(x), Y(y)) for x, y in curve]; k = f"M{P_[0][0]:.0f},{P_[0][1]:.0f}"
        for i in range(len(P_) - 1):
            p0, p1, p2, p3 = P_[max(i-1, 0)], P_[i], P_[i+1], P_[min(i+2, len(P_)-1)]
            k += f" C{p1[0]+(p2[0]-p0[0])/6:.0f},{p1[1]+(p2[1]-p0[1])/6:.0f} {p2[0]-(p3[0]-p1[0])/6:.0f},{p2[1]-(p3[1]-p1[1])/6:.0f} {p2[0]:.0f},{p2[1]:.0f}"
        o.append(f'<path d="{k}" fill="none" stroke="#2F7FB5" stroke-width="9"/>')
    for ps in list(offs) + [base]:
        o.append(f'<path d="{path(ps)}" fill="none" stroke="#7A1F3D" stroke-width="4" stroke-dasharray="12 9"/>')
    for x, y, t, anc in labs:
        o.append(f'<text x="{X(x):.0f}" y="{Y(y):.0f}" class="glab" text-anchor="{anc}" font-weight="700">{t}</text>')
    return "".join(o) + "</svg>"
def creek(gid, ds, step, w=640, h=480, name="creek"):
    n = len(ds) - 1; top = [(i * step, d) for i, d in enumerate(ds)]; m = max(ds)
    return land(gid, w, h, [(0, 0)] + top + [(n * step, 0)], ((0, 0), (n * step, 0)), offs=[((i * step, 0), (i * step, d)) for i, d in enumerate(ds)],
                labs=[(i * step + step * 0.06, d * 0.45, str(d), "start") for i, d in enumerate(ds)] + [((i + 0.5) * step, -m * 0.13, str(step), "middle") for i in range(n)] + [(n * step / 2, m * 1.1, name, "middle")], curve=top)
CR = [18, 24, 27, 25, 20]
XR = [32, 38, 41, 36, 30]
SVL = [(7.5, 2, "15", "middle"), (29, 2, "25", "middle"), (50, 2, "20", "middle")]
SV = land("s1", 620, 600, [(0, 0), (15, 20), (40, 24), (60, 0), (25, -30)], ((0, 0), (60, 0)), offs=[((15, 0), (15, 20)), ((40, 0), (40, 24)), ((25, 0), (25, -30))],
          labs=[(-1, -4, "A", "end"), (61, -4, "B", "start"), (15, 22, "C", "middle"), (40, 26, "D", "middle"), (25, -35, "E", "middle"), (16, 9, "20", "start"), (41, 9, "24", "start"), (26, -17, "30", "start")])

SV3 = land("s3", 620, 600, [(0, 0), (15, 20), (40, 24), (60, 0), (25, -30)], ((0, 0), (60, 0)), offs=[((15, 0), (15, 20)), ((40, 0), (40, 24)), ((25, 0), (25, -30))],
          labs=[(-1, -4, "A", "end"), (61, -4, "B", "start"), (15, 22, "C", "middle"), (40, 26, "D", "middle"), (25, -35, "E", "middle"), (16, 11, "20", "start"), (41, 11, "24", "start"), (26, -17, "30", "start")] + SVL)
import math
def pol(r, brg): return (r * math.sin(math.radians(brg)), r * math.cos(math.radians(brg)))
OA, OB, OC = pol(40, 30), pol(50, 120), pol(30, 240)
RD = land("s2", 600, 520, [OA, OB, OC], ((0, 0), OA), offs=[((0, 0), OB), ((0, 0), OC)],
          labs=[(OA[0] + 1, OA[1] + 2, "A (030°)", "middle"), (OB[0] - 2, OB[1] - 6, "B (120°)", "middle"), (OC[0], OC[1] - 6, "C (240°)", "middle"), (-3, 3, "O", "end"), (13, 18, "40", "start"), (23, -11, "50", "start"), (-11, -13, "30", "start")])

S("The hook", [
 "This block of land has a creek down one side. There's no formula for a shape like that.",
 "But it's worth four hundred dollars a square metre. So you'd better get the area right.",
 "If you treat it as a rectangle, using the width at one end, you're out by about ninety two thousand dollars. And a surveyor can do much better with just five measurements."],
 [(0,"up",mono("Measurement · area of land"),None,""),(1,"pen",P("$400 per m²","pen big2"),"four hundred dollars",""),(1,"up",'<div class="mid gap">What\'s the area?</div>',"get the area",""),(2,"stamp",ans("five measurements"),"with just five","")], padtop=90, right=creek("c1", CR, 10), right_beat=0, right_at="This block of")
S("Offset surveys", [
 "If a block has straight sides, use an offset survey, also called a traverse survey. Walk in a straight line across the block, from A to B. That's the traverse line.",
 "Then go along it, and measure out at right angles to each of the other corners. Those distances are called offsets.",
 "That cuts the block into right angled triangles and trapeziums. You can find the area of every piece.",
 "The surveyor writes it all down in a field notebook. The middle column is the distance along the line, read from the bottom up. The offsets go on the left or the right, as you walk from A to B.",
 "So this one says, fifteen metres along, go twenty metres left to C."],
 [(1,"pen",L(1,"offsets are at 90° to the line","wl s"),"Those distances are",""),(2,"pen",L(2,"triangles and trapeziums","wl s"),"That cuts the",""),(3,"up",tb([["left","along AB","right"],["","60 (B)",""],["D 24","40",""],["","25","30 E"],["C 20","15",""],["","0 (A)",""]],30),"The middle column",""),(4,"up",'<div class="sm">15 m along, 20 m left: C</div>',"So this one says","")], padtop=30, right=SV, right_beat=0, right_at="Walk in a")
S("Example 1 · an offset survey", [
 "Example one. Find the area of this block. All lengths are in metres.",
 "Start above the line. The first triangle is fifteen along and twenty high. Half of fifteen times twenty is one hundred and fifty.",
 "The trapezium goes from fifteen to forty. Forty minus fifteen is twenty five, so it's twenty five wide, with parallel sides of twenty and twenty four. Half of forty four, times twenty five, is five hundred and fifty.",
 "The last triangle goes from forty to sixty. Twenty wide, and twenty four high. Two hundred and forty.",
 "Below the line it's one big triangle. The base is the whole sixty, and the height is thirty. Nine hundred.",
 "Add them all up. One thousand, eight hundred and forty square metres."],
 [(1,"pen",L(1,"(1/2) × 15 × 20 = 150","wl s"),"Half of fifteen",""),(2,"pen",L(2,"(1/2)(20 + 24) × 25 = 550","wl s"),"Half of forty four",""),(3,"pen",L(3,"(1/2) × 20 × 24 = 240","wl s"),"Twenty wide",""),(4,"pen",L(4,"(1/2) × 60 × 30 = 900","wl s"),"The base is",""),(5,"up",res("total = <b>1840 m²</b>"),"One thousand, eight","")], right=SV3, right_beat=0, right_at="Find the area", padtop=60)
S("The trapezoidal rule", [
 "For a curved side, use the trapezoidal rule. Measure straight across the block at equal gaps. Call the gap h. Each strip between two measurements is nearly a trapezium.",
 "One strip is h over two, times its two sides added together.",
 "With lots of strips, every measurement in the middle gets used twice. Once for the strip on its left, and once for the strip on its right.",
 "So the area is about h over two, times the first, plus the last, plus two times all the middle ones."],
 [(1,"pen",L(1,"one strip: &nbsp;"+frac("h","2")+"(left side + right side)"),"One strip is",""),(2,"pen",L(2,"middle ones count twice"),"every measurement in",""),(3,"up",res("A ≈ "+frac("h","2")+"(first + last + 2 × middles)"),"So the area is","")], right=creek("c2", CR, 10, 600, 440), right_beat=0, right_at="Measure straight across", padtop=90)
S("Example 2 · a radial survey", [
 "Example two is a radial survey. You stand at one point, O, inside the block, and measure the distance and bearing to each corner. Find the area.",
 "Subtract the bearings to get the angles at O. A to B is one hundred and twenty minus thirty. Ninety degrees. B to C is one hundred and twenty degrees.",
 "C back to A is what's left out of three hundred and sixty. One hundred and fifty degrees.",
 "Now use half a b sine C for each triangle. For the first, half times forty times fifty times sine ninety is one thousand.",
 "Half times fifty times thirty times sine one hundred and twenty is about six hundred and fifty. Half times thirty times forty times sine one hundred and fifty is three hundred.",
 "Altogether, it's about one thousand nine hundred and fifty square metres."],
 [(1,"pen",L(1,"angles at O: 90°, 120°, 150°","wl s"),"A to B is",""),(3,"up",res("each triangle: ½ab sin C","res s"),"Now use half",""),(3,"pen",L(2,"(1/2) × 40 × 50 × sin 90° = 1000","wl s"),"half times forty",""),(4,"pen",L(3,"(1/2) × 50 × 30 × sin 120° ≈ 649.5","wl s"),"Half times fifty",""),(4,"pen",L(4,"(1/2) × 30 × 40 × sin 150° = 300","wl s"),"Half times thirty",""),(5,"up",res("total ≈ <b>1950 m²</b>"),"Altogether, it's about","")], right=RD, right_beat=0, right_at="You stand at", padtop=50)
S("Back to the hook", [
 "Back to the creek block. The fence is forty metres long. Every ten metres, measure straight across to the creek. Eighteen, twenty four, twenty seven, twenty five, twenty.",
 "Use the trapezoidal rule. h over two, times the first, plus the last, plus twice the middles. The gap is ten, so h over two is five.",
 "First plus last is eighteen plus twenty. Thirty eight. The middle ones add up to seventy six. Double that is one hundred and fifty two.",
 "Five times one hundred and ninety is nine hundred and fifty. So it's about nine hundred and fifty square metres. At four hundred dollars each, that's three hundred and eighty thousand dollars.",
 "The rectangle, using the first width, was forty times eighteen. Only seven hundred and twenty square metres. That's about ninety two thousand dollars too low."],
 [(0,"pen",L(1,"18, 24, 27, 25, 20, &nbsp;h = 10","wl s"),"Eighteen, twenty four",""),(1,"up",'<div class="sm">A ≈ h/2 × (first + last + 2 × middles)</div>',"h over two, times",""),(2,"pen",L(2,"5 × (18 + 20 + 2 × 76)","wl s"),"The middle ones",""),(3,"up",res("5 × 190: <b>about 950 m²</b>"),"Five times one",""),(3,"pen",L(3,"950 × $400 = $380 000","wl s"),"At four hundred",""),(4,"pen",L(4,"rectangle: 720 m², $288 000","wl s"),"The rectangle, using","")], right=creek("c3", CR, 10), right_beat=0, right_at="Every ten metres", padtop=60)
mistakes("the middle widths", "5 × (18 + 24 + 27 + 25 + 20)", "5 × (18 + 20 + 2 × 76)", "",
 "hectares", "1840 m² = 1.84 ha", "1840 ÷ 10 000 = 0.184 ha", "",
 ["Now, the mistakes that cost marks.",
  "Mistake one. Forgetting to double the middle widths. That gives five hundred and seventy, which is far too small.",
  "Only the first and the last are used once. Everything between them is used twice.",
  "Mistake two. Dividing by one thousand to get hectares.",
  "A hectare is one hundred metres by one hundred metres. That's ten thousand square metres. So divide by ten thousand."],
 ["Forgetting to double","Everything between","Dividing by one","So divide by"])
S("Exam-style question", [
 "Here's an exam style question. A farm paddock has a straight road on one side and a river on the other. Every fifteen metres along the road, the distance to the river is measured. Part a. Use the trapezoidal rule to estimate the area. Part b. Write it in hectares. Part c. The river bank curves outwards. Is the estimate too big or too small? Part d. Thirty millimetres of rain falls on the paddock. How many litres is that?",
 "Pause the video and have a go first.",
 "Welcome back. Part a. h is fifteen, so h over two is seven point five. First plus last is thirty two plus thirty, sixty two. The middles are thirty eight, forty one and thirty six. One hundred and fifteen. Doubled, two hundred and thirty.",
 "Seven point five times two hundred and ninety two is two thousand, one hundred and ninety square metres.",
 "Part b. Divide by ten thousand. Zero point two one nine hectares.",
 "Part c. The straight tops of the trapeziums sit inside the curve. So they miss a bit, and the estimate is too small.",
 "Part d. Thirty millimetres is zero point zero three metres. Times the area is sixty five point seven cubic metres. There are a thousand litres in each one. Sixty five thousand, seven hundred litres."],
 [(0,"up",exam("Widths every 15 m: 32, 38, 41, 36, 30 m. (a) Estimate the area with the trapezoidal rule. (b) Convert to hectares. (c) The bank curves outwards. Too big or too small? (d) 30 mm of rain falls. How many litres?"),None,""),
  (2,"pen",L(1,"7.5 × (32 + 30 + 2 × 115)","wl s"),"The middles are",""),(3,"up",res("(a) 7.5 × 292 = 2190 m²","res s"),"Seven point five times",""),(4,"up",res("(b) 0.219 ha","res s"),"Zero point two",""),(5,"up",res("(c) too small","res s"),"So they miss",""),
  (6,"up",res("(d) 2190 × 0.03 = 65.7 m³ = 65 700 L","res s"),"Times the area","")], padtop=0, pause=1, right=creek("c4", XR, 15, 560, 420, "river"), right_beat=0, right_at="Every fifteen")
S("Summary", [
 "So, for straight sides, use offsets, and add up the triangles and trapeziums. For a curved side, use the trapezoidal rule, and double the middle widths. For a radial survey, use half a b sine C. And to get hectares, divide by ten thousand.",
 "Next up is relative frequency and probability.", SIGN],
 [(0,"up",'<div class="mid">'+hl("Cut it into shapes you know")+'</div>',None,""),(0,"up",srow("offsets","triangles + trapeziums"),"use offsets",""),(0,"up",srow("curved side","double the middle widths","pn"),"For a curved",""),(0,"up",srow("radial","½ab sin C each"),"For a radial",""),(0,"up",srow("hectares","m² ÷ 10 000","mr"),"And to get",""),
  (1,"stamp",nxt("Relative frequency"),None,"")], padtop=130, layout="center")
YT = dict(title="Area of Land: 3 Ways to Measure an Irregular Block",
 hook="How to find the area of an irregular block of land: offset (traverse) surveys, the trapezoidal rule for a curved boundary, radial surveys, and converting to hectares.",
 chapters=["A block with a creek","Offset surveys and field notebooks","Example 1: an offset survey","The trapezoidal rule","Example 2: a radial survey","Back to the creek block","Common mistakes that cost marks","Exam-style question","Summary"],
 covered=["Reading a field notebook","Area from an offset survey","The trapezoidal rule","Radial surveys and bearings","Square metres to hectares"],
 assumes="areas of triangles and trapeziums, and half a b sin C",
 problems=[(2,"Find the area of a block from an offset survey."),(4,"Find the area of a block from a radial survey with three bearings."),(5,"Estimate the area of a block with a creek boundary from five widths."),(7,"Estimate the area of a paddock, convert it to hectares, and find the volume of 30 mm of rain.")],
 tags=["trapezoidal rule","area of land","offset survey","traverse survey","radial","irregular area","field diagram","hectares","maths standard 2"],
 hashtags=["maths","measurement","mathsstandard"])
THUMB = dict(title_a="AREA ", title_b="OF LAND", pen="A ≈ h/2 (first + last + 2 × middles)", head='NO STRAIGHT <span class="hlwrap">SIDE?<b></b></span>', stamp_big="$92k", stamp_small="too low")
SHORTS = [dict(title="Measure the area of ANY block of land", scenes=[0, 5], caption_hook="A creek for a boundary. Now what?")]
