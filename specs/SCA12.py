"""Slope fields and Euler's method (SCA12)."""
ID = "SCA12"
TITLE = "Slope fields and Euler's method"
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
import math
DY = frac("dy","dx")
def field(gid, w, h, f, xr, yr, step, curves=(), pts=(), poly=(), labs=(), wrap=True, ox=0, oy=0):
    """Slope field of dy/dx = f(x, y) with optional curves [(fn, colour)], dots, polylines and labels [(x, y, text)]."""
    (a, b), (c, d) = xr, yr
    s = min((w - 70) / (b - a), (h - 70) / (d - c)); lx, ly = ox + (w - s * (b - a)) / 2, oy + (h + s * (d - c)) / 2
    X, Y = lambda x: lx + (x - a) * s, lambda y: ly - (y - c) * s
    o = [f'<rect x="{ox+1.5}" y="{oy+1.5}" width="{w-3}" height="{h-3}" rx="18" class="gbox"/>']
    if c <= 0 <= d: o.append(f'<line x1="{X(a)-12:.0f}" y1="{Y(0):.0f}" x2="{X(b)+12:.0f}" y2="{Y(0):.0f}" class="axis"/>')
    if a <= 0 <= b: o.append(f'<line x1="{X(0):.0f}" y1="{Y(c)+12:.0f}" x2="{X(0):.0f}" y2="{Y(d)-12:.0f}" class="axis"/>')
    n, m = round((b - a) / step), round((d - c) / step)
    for i in range(n + 1):
        for j in range(m + 1):
            x, y = a + i * step, c + j * step; g = f(x, y); L = 0.33 * step / math.hypot(1, g)
            o.append(f'<line x1="{X(x-L):.1f}" y1="{Y(y-L*g):.1f}" x2="{X(x+L):.1f}" y2="{Y(y+L*g):.1f}" stroke="#1F3A7A" stroke-width="4" stroke-linecap="round"/>')
    for fn, col in curves:
        p = [(a + (b - a) * i / 200) for i in range(201)]; q = [(x, fn(x)) for x in p if c <= fn(x) <= d]
        o.append(f'<path d="M' + " L".join(f"{X(x):.1f},{Y(y):.1f}" for x, y in q) + f'" fill="none" stroke="{col}" stroke-width="7"/>')
    if poly: o.append('<path d="M' + " L".join(f"{X(x):.1f},{Y(y):.1f}" for x, y in poly) + '" fill="none" stroke="#7A1F3D" stroke-width="6" stroke-dasharray="14 9"/>')
    for x, y in list(pts) + list(poly): o.append(f'<circle cx="{X(x):.1f}" cy="{Y(y):.1f}" r="10" fill="#7A1F3D"/>')
    for x, y, t in labs: o.append(f'<text x="{X(x):.0f}" y="{Y(y):.0f}" font-size="28" font-weight="700" fill="#15140F" stroke="#FFFDF5" stroke-width="7" paint-order="stroke">{t}</text>')
    return f'<svg id="{gid}" class="graph" width="{w}" height="{h}" viewBox="0 0 {w} {h}">' + "".join(o) + "</svg>" if wrap else "".join(o)
F = lambda x, y: x + y
EX = lambda x: 2 * math.exp(x) - x - 1
HF = lambda i, **k: field(i, 620, 560, F, (-2, 2), (-2, 2), 0.5, **k)
def two(gid):
    a = field("", 300, 420, lambda x, y: x / 2, (-2, 2), (-2.5, 2.5), 0.5, wrap=False)
    b = field("", 300, 420, lambda x, y: -y / 2, (-2, 2), (-2.5, 2.5), 0.5, wrap=False, ox=320)
    t = lambda x, s: f'<text x="{x}" y="465" text-anchor="middle" font-size="34" font-weight="700" fill="#15140F">{s}</text>'
    return f'<svg id="{gid}" class="graph" width="620" height="480" viewBox="0 0 620 480">' + a + b + t(150, "P") + t(470, "Q") + "</svg>"
S("The hook", [
 "d y d x equals x plus y. You can't separate it. Try to move the y's to one side, and you get stuck.",
 "But you can still draw what the answers look like. And if y is one when x is zero, you can estimate y at x equals one, just by adding and multiplying.",
 "The quick estimate gives two and a half. The real answer's three point four four. So how do you close that gap?"],
 [(0,"up",mono("Specialist · differential equations"),None,""),(0,"pen",'<div class="pen big2">'+DY+' = x + y</div>',"d y d x equals",""),(1,"pen",P("y(0) = 1, &nbsp;y(1) = ?","pen big2"),"if y is one",""),(2,"stamp",ans("2.5, or 3.44?"),"The real answer's","")], padtop=90, right=HF("f1"), right_beat=1, right_at="you can still draw")
S("Slope fields", [
 "A differential equation tells you the gradient at every point. So pick a point, work out d y d x, and draw a tiny line with that gradient.",
 "For d y d x equals x plus y, at zero, one, the gradient is one. At one, one, it's two. At one, negative one, it's zero, so that line's flat.",
 "Do that on a grid of points, and you get a slope field. It's also called a direction field.",
 "To sketch a solution, start at the point you're given, and follow the little lines both ways. Your curve should run along them, never across them."],
 [(0,"pen",L(1,"pick a point, find "+DY+", draw a dash","wl s"),"pick a point",""),(1,"up",tb([["point","(0, 1)","(1, 1)","(1, −1)"],["x + y","1","2","0"]],34),"at zero, one",""),(2,"pen",L(2,"all the dashes: a slope field","wl s"),"Do that on",""),(3,"pen",L(3,"start at the point, follow the dashes","wl s"),"follow the little","")],
 right=HF("f2", curves=[(EX, "#7A1F3D")], pts=[(0, 1)], labs=[(-0.95, 1.25, "(0, 1)")]), right_beat=2, right_at="Do that on", padtop=40)
S("Example 1 · match the field", [
 "Example one. One of these fields is d y d x equals x over two. The other's d y d x equals negative y over two. Which is which?",
 "If the equation only has x, then every point with the same x has the same gradient. So the dashes match all the way up each column.",
 "If it only has y, they match all the way along each row.",
 "In field P, the columns match. So P is x over two. Check one. When x is zero, the gradient's zero, and the middle column is flat.",
 "In field Q, the rows match. So Q is negative y over two. Above the x axis, y is positive, so the dashes slope down. That fits."],
 [(1,"pen",L(1,"only x: columns match"),"So the dashes match",""),(2,"pen",L(2,"only y: rows match"),"they match all",""),(3,"up",res("P: dy/dx = x/2"),"So P is",""),(4,"up",res("Q: dy/dx = −y/2"),"So Q is","")], right=two("f3"), right_beat=0, right_at="One of these", padtop=100)
S("Euler's method", [
 "Now for the number. Euler's method just follows the slope field in short straight steps.",
 "You're at a point. Work out the gradient there, f of x, y. Walk along that gradient for a small step in x, called h.",
 "Gradient is rise over run. So the rise is h times the gradient. That gives the formula. New y equals old y, plus h times the gradient at the old point.",
 "Then x goes up by h, and you do it again from the new point."],
 [(0,"up",'<div class="mid">Short straight steps</div>',"in short straight",""),(1,"pen",L(1,"gradient at the old point: dy/dx = f(x, y)"),"Work out the",""),(2,"up",res("y<sub>n+1</sub> = y<sub>n</sub> + h × f(x<sub>n</sub>, y<sub>n</sub>)"),"New y equals",""),(3,"pen",L(2,"x<sub>n+1</sub> = x<sub>n</sub> + h, then repeat"),"Then x goes","")], padtop=100)
S("Example 2 · two steps of Euler", [
 "Example two. d y d x equals x y, and y is two when x is one. Use a step of zero point one to estimate y when x is one point two.",
 "From one to one point two is two steps. Start at one, two. The gradient is one times two. Two.",
 "New y is two, plus zero point one times two. Two point two. And x is now one point one.",
 "Second step. The gradient is one point one times two point two. Two point four two. Use both new values.",
 "New y is two point two, plus zero point one times two point four two. Two point four four two.",
 "So y at one point two is about two point four four."],
 [(0,"up",'<div class="sm">dy/dx = xy, &nbsp;y(1) = 2, &nbsp;h = 0.1, &nbsp;find y(1.2)</div>',"Use a step",""),(1,"pen",L(1,"at (1, 2): gradient = 1 × 2 = 2"),"The gradient is one times",""),(2,"pen",L(2,"new y = 2 + 0.1 × 2 = 2.2"),"New y is two",""),(3,"pen",L(3,"at (1.1, 2.2): gradient = 1.1 × 2.2 = 2.42"),"The gradient is one point",""),(4,"pen",L(4,"new y = 2.2 + 0.1 × 2.42 = 2.442"),"New y is two",""),(5,"up",res("y(1.2) ≈ <b>2.44</b>"),"So y at","")], padtop=100)
S("Back to the hook", [
 "Back to d y d x equals x plus y, starting at zero, one. Use Euler's method, with a step of a half.",
 "At zero, one, the gradient is one. So go up a half, to one point five. At a half, one and a half, the gradient is two. Go up one, to two point five.",
 "That's the two point five. The real curve ends at three point four four.",
 "Here's why it's low. The real curve gets steeper as it goes. Each straight step uses the gradient from the start, which is already too small. So Euler falls behind.",
 "To close the gap, take smaller steps. With a step of zero point one, you get three point one nine. With zero point zero one, it's three point four one. That's a hundred little steps, so let a spreadsheet do it."],
 [(1,"pen",L(1,"1 + 0.5 × 1 = 1.5","wl s"),"So go up",""),(1,"pen",L(2,"1.5 + 0.5 × 2 = 2.5","wl s"),"Go up one",""),(3,"up",res("curve bends up: Euler is too low","res s"),"So Euler falls",""),(4,"up",tb([["h","0.5","0.1","0.01","exact"],["y(1)","2.50","3.19","3.41","3.44"]],34),"With a step of zero",""),(4,"stamp",ans("smaller steps"),"let a spreadsheet","")],
 right=field("f4", 560, 640, F, (-0.5, 1.5), (0, 3.5), 0.5, curves=[(EX, "#15140F")], poly=[(0, 1), (0.5, 1.5), (1, 2.5)], labs=[(1.06, 2.3, "2.5"), (0.45, 3.2, "3.44")]), right_beat=0, right_at="Use Euler's method", padtop=20)
mistakes("which gradient?", "2.2 + 0.1 × 2", "2.2 + 0.1 × (1.1 × 2.2)", "",
 "how many steps?", "x = 1 to 1.2, h = 0.1: 1 step", "(1.2 − 1) ÷ 0.1 = 2 steps", "",
 ["Now, the mistakes that cost marks.",
  "Mistake one. Using the old gradient again. In example two, students add zero point one times two both times.",
  "The gradient changes at every step. Work it out again, with the new x and the new y.",
  "Mistake two. Doing the wrong number of steps.",
  "Divide the distance in x by the step. Zero point two over zero point one is two. Write that down before you start."],
 ["students add zero","Work it out","Doing the wrong","Divide the distance"])
S("Exam-style question", [
 "Here's an exam style question. d y d x equals x minus y, and y is two when x is zero. Part a. Find the gradient at two, negative one. Part b. Where are the dashes in the slope field flat? Part c. Use Euler's method, with a step of zero point five, to estimate y when x is one. Part d. The exact solution is y equals x minus one, plus three e to the negative x. Is the estimate too high or too low, and why?",
 "Pause the video and have a go first.",
 "Welcome back. Part a. Two minus negative one is three.",
 "Part b. Flat means x minus y is zero. So they're flat along the line y equals x.",
 "Part c. At zero, two, the gradient is negative two. Two plus zero point five times negative two is one.",
 "At a half, one, the gradient is negative a half. One plus zero point five times negative a half is zero point seven five.",
 "Part d. Put x equals one into the exact solution. It's three over e, about one point one zero. So the estimate's too low. The first derivative is one minus three e to the negative x, so the second derivative is three e to the negative x. That's always positive, so the curve is concave up, and Euler's straight steps end up below it."],
 [(0,"up",exam("dy/dx = x − y, y(0) = 2. (a) Find the gradient at (2, −1). (b) Where is the slope field flat? (c) Use Euler's method with h = 0.5 to estimate y(1). (d) The exact solution is y = x − 1 + 3e<sup>−x</sup>. Is the estimate too high or too low? Why?"),None,""),
  (2,"up",res("(a) 2 − (−1) = 3","res s"),"Two minus negative",""),(3,"up",res("(b) x − y = 0: along y = x","res s"),"So they're flat",""),(4,"pen",L(1,"2 + 0.5 × (−2) = 1","wl s"),"Two plus zero",""),(5,"up",res("(c) 1 + 0.5 × (−0.5) = 0.75","res s"),"One plus zero",""),(6,"up",res("(d) too low: y(1) = 3/e ≈ 1.10, and y″ = 3e<sup>−x</sup> &gt; 0","res s"),"so the second derivative","")], padtop=0, pause=1)
S("Summary", [
 "So, a slope field draws the gradient at every point, and a solution follows the dashes. Euler's method takes straight steps. New y is old y, plus h times the gradient. Smaller steps get closer. And if the curve is concave up, Euler comes out low.",
 "Next up is differential equation models, like cooling and population growth.", SIGN],
 [(0,"up",'<div class="mid">'+hl("Follow the gradient, step by step")+'</div>',None,""),(0,"up",srow("slope field","gradient at each point"),"a slope field",""),(0,"up",srow("Euler","new y = old y + h × gradient","pn"),"New y is",""),(0,"up",srow("concave up","estimate too low","mr"),"if the curve is",""),
  (1,"stamp",nxt("DE models"),None,"")], padtop=130, layout="center")
YT = dict(title="Slope Fields and Euler's Method: Why 2.5 Should Be 3.44",
 hook="How to read and sketch slope fields, match them to a differential equation, and use Euler's method step by step.",
 chapters=["The equation you can't separate","Drawing a slope field","Example 1: match the field","How Euler's method works","Example 2: two steps of Euler","Back to 2.5 vs 3.44","Common mistakes that cost marks","Exam-style question","Summary"],
 covered=["Slope (direction) fields","Sketching a solution curve through a point","Matching a field to an equation","Euler's method","Why the estimate is too high or too low"],
 assumes="derivatives, gradients and what a differential equation is",
 problems=[(2,"Which slope field is dy/dx = x/2, and which is dy/dx = −y/2?"),(4,"dy/dx = xy, y(1) = 2. Use Euler's method with h = 0.1 to estimate y(1.2)."),(7,"dy/dx = x − y, y(0) = 2. Find where the field is flat, estimate y(1) with h = 0.5, and explain the error.")],
 tags=["slope fields","eulers method","direction fields","differential equations","euler method step by step","specialist maths","extension maths","numerical solution of differential equations","solution curve"],
 hashtags=["maths","calculus","specialistmaths"])
THUMB = dict(title_a="SLOPE FIELDS ", title_b="+ EULER", pen="dy/dx = x + y", head='WHY IS IT <span class="hlwrap">TOO LOW?<b></b></span>', stamp_big="2.5", stamp_small="not 3.44")
SHORTS = [dict(title="You can't separate this one. Do this instead", scenes=[0, 5], caption_hook="Two straight steps give 2.5. The real answer is 3.44.")]
