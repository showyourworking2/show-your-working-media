"""Related rates (SCA10)."""
ID = "SCA10"
TITLE = "Related rates"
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
INK, MR = "#1F3A7A", "#7A1F3D"
def svg(gid, w, h, *o): return f'<svg id="{gid}" class="graph" width="{w}" height="{h}" viewBox="0 0 {w} {h}"><rect x="1.5" y="1.5" width="{w-3}" height="{h-3}" rx="18" class="gbox"/>' + "".join(o) + "</svg>"
def ln(a, b, c, d, col=INK, s=6, dash=""): return f'<line x1="{a}" y1="{b}" x2="{c}" y2="{d}" stroke="{col}" stroke-width="{s}" stroke-linecap="round"' + (f' stroke-dasharray="{dash}"' if dash else "") + "/>"
def tx(x, y, t, col="#15140F", a="middle", s=32): return f'<text x="{x}" y="{y}" text-anchor="{a}" font-size="{s}" font-weight="700" fill="{col}">{t}</text>'
def arrow(x, y, dx, dy, col=MR):
    X, Y = x + dx, y + dy; ux, uy = (dx > 0) - (dx < 0), (dy > 0) - (dy < 0)
    return ln(x, y, X, Y, col, 7) + f'<path d="M{X+18*ux},{Y+18*uy} L{X-14*uy},{Y-14*ux} L{X+14*uy},{Y+14*ux} Z" fill="{col}"/>'
LAD = lambda i: svg(i, 560, 520, ln(100, 40, 100, 450, "#15140F", 8), ln(100, 450, 510, 450, "#15140F", 8), ln(100, 130, 340, 450, INK, 10),
    tx(78, 300, "y", INK, "end", 40), tx(220, 495, "x", INK, "middle", 40), tx(240, 270, "5 m", INK, "start", 34), arrow(365, 415, 80, 0), tx(405, 388, "1 m/s", MR), arrow(135, 60, 0, 60), tx(165, 98, "?", MR, "start", 38))
CONE = svg("d2", 560, 520, '<path d="M190,260 L390,260 L290,450 Z" fill="#9CC4E4" fill-opacity=".7"/>', f'<ellipse cx="290" cy="260" rx="100" ry="18" fill="#9CC4E4" stroke="{INK}" stroke-width="4"/>',
    f'<ellipse cx="290" cy="100" rx="184" ry="30" fill="none" stroke="{INK}" stroke-width="6"/>', ln(106, 100, 290, 450), ln(474, 100, 290, 450), ln(290, 260, 390, 260, MR, 5), tx(340, 234, "r", MR, "middle", 36), ln(290, 260, 290, 450, MR, 5, "10 8"), tx(306, 350, "h", MR, "start", 36),
    ln(290, 100, 474, 100, "#15140F", 4, "8 8"), tx(382, 58, "3 m"), ln(520, 100, 520, 450, "#15140F", 4), tx(508, 300, "6 m", "#15140F", "end"))
LAMP = svg("d3", 640, 460, ln(60, 390, 610, 390, "#15140F", 8), ln(90, 390, 90, 90, "#15140F", 10), '<circle cx="90" cy="82" r="20" fill="#F6D96B" stroke="#15140F" stroke-width="4"/>', ln(90, 90, 540, 390, MR, 4, "12 9"), ln(390, 390, 390, 290, INK, 12),
    tx(76, 250, "5.4 m", "#15140F", "end", 0), tx(108, 250, "5.4 m", "#15140F", "start"), tx(375, 350, "1.8 m", INK, "end", 28), tx(240, 435, "x", INK, "middle", 38), tx(465, 435, "s", MR, "middle", 38), arrow(410, 330, 60, 0, INK))
S("The hook", [
 "A five metre ladder's leaning on a wall. You pull the bottom away at a steady one metre per second.",
 "So does the top slide down at one metre per second too?",
 "No. It starts off slower than that. Then it speeds up, and near the ground it's going five times as fast as you're pulling."],
 [(0,"up",mono("Specialist · rates of change"),None,""),(0,"pen",P("bottom: 1 m/s","pen big2"),"You pull the bottom",""),(1,"pen",P("top: 1 m/s?","pen big2"),"So does the",""),(2,"stamp",ans("not even close"),"Then it speeds","")], padtop=100, right=LAD("d1"), right_beat=0, right_at="A five metre")
S("The method", [
 "Related rates means two things are changing, and they're connected. You know how fast one's changing. You want the other.",
 "Step one. Name the variables, and write down the rate you know and the rate you want.",
 "Step two. Find an equation that connects the variables.",
 "Step three. Differentiate with respect to time. That's the chain rule. d A d t is d A d r, times d r d t.",
 "Step four. Only now, put in the numbers. The variables are moving, so don't freeze them early."],
 [(1,"pen",L(1,"rate you know, rate you want","wl s"),"write down the rate",""),(2,"pen",L(2,"equation linking the variables","wl s"),"Find an equation",""),(3,"pen",L(3,frac("dA","dt")+" = "+frac("dA","dr")+" × "+frac("dr","dt"),"wl s"),"d A d t is",""),(4,"pen",L(4,"then substitute","wl s"),"Only now",""),(4,"up",res("differentiate first, numbers last"),"so don't freeze","")], padtop=60)
S("Example 1 · an expanding circle", [
 "Example one. An oil spill is a circle, and its radius grows at two metres per minute. How fast is the area growing when the radius is five metres?",
 "You know d r d t. It's two. You want d A d t.",
 "The link is A equals pi r squared. So d A d r is two pi r.",
 "Chain rule. d A d t is two pi r, times two. Four pi r.",
 "Now put in r equals five. Twenty pi. That's about sixty three square metres per minute."],
 [(0,"up",'<div class="sm">circle, radius grows at 2 m/min, r = 5 m</div>',"its radius grows",""),(1,"pen",L(1,frac("dr","dt")+" = 2, &nbsp;want "+frac("dA","dt"),"wl s"),"You know d r",""),(2,"pen",L(2,"A = πr², &nbsp;"+frac("dA","dr")+" = 2πr","wl s"),"The link is",""),(3,"pen",L(3,frac("dA","dt")+" = 2πr × 2 = 4πr","wl s"),"d A d t is",""),(4,"up",res("r = 5: &nbsp;<b>20π ≈ 62.8</b> m²/min"),"Now put in","")], padtop=60)
S("Example 2 · filling a cone", [
 "Example two. A cone shaped tank is six metres deep, and three metres in radius at the top. Water goes in at two cubic metres per minute. How fast is the level rising when the water's four metres deep?",
 "You know d V d t is two. You want d h d t. The volume of the water is a third pi r squared h.",
 "But that has two variables, r and h. Get rid of r. The water's the same shape as the tank, so by similar triangles, r over h is three over six. r is h over two.",
 "Put that in, and V is a third pi, h over two all squared, times h. That's pi h cubed, over twelve. So d V d h is pi h squared over four.",
 "At h equals four, that's four pi. d V d t is d V d h times d h d t. So two equals four pi times d h d t.",
 "d h d t is one over two pi. About zero point one six metres per minute."],
 [(1,"pen",L(1,frac("dV","dt")+" = 2, &nbsp;V = (1/3)πr²h","wl s"),"The volume of",""),(2,"pen",L(2,"r/h = 3/6, so r = h/2","wl s"),"r over h",""),(3,"pen",L(3,"V = (1/3)π(h/2)²h = "+frac("πh³","12")+", &nbsp;"+frac("dV","dh")+" = "+frac("πh²","4"),"wl s"),"Put that in",""),(4,"pen",L(4,"h = 4: &nbsp;2 = 4π × "+frac("dh","dt"),"wl s"),"So two equals",""),(5,"up",res(frac("dh","dt")+" = "+frac("1","2π")+" ≈ <b>0.16</b> m/min"),"d h d t is one","")], right=CONE, right_beat=0, right_at="A cone shaped", padtop=20)
S("Example 3 · a shadow", [
 "Example three. A street light is five point four metres high. Someone one point eight metres tall walks away from it at one point five metres per second. How fast is their shadow getting longer?",
 "Let x be the distance from the light, and s the length of the shadow. d x d t is one point five. You want d s d t.",
 "Similar triangles again. The small one is one point eight high and s long. The big one is five point four high, and x plus s long.",
 "Five point four is three times one point eight. So x plus s is three s. That means s is x over two.",
 "Differentiate. d s d t is half of d x d t. Zero point seven five metres per second.",
 "There's no x left in the answer. So the shadow grows at the same rate, wherever they are."],
 [(1,"pen",L(1,frac("dx","dt")+" = 1.5, &nbsp;want "+frac("ds","dt"),"wl s"),"d x d t is one",""),(2,"pen",L(2,frac("x + s","s")+" = "+frac("5.4","1.8")+" = 3","wl s"),"The big one",""),(3,"pen",L(3,"x + s = 3s, so s = x/2","wl s"),"So x plus s",""),(4,"up",res(frac("ds","dt")+" = 0.5 × 1.5 = <b>0.75</b> m/s"),"d s d t is half",""),(5,"up",'<div class="sm">no x left: a constant rate</div>',"There's no x","")], right=LAMP, right_beat=0, right_at="A street light", padtop=50)
S("Back to the hook", [
 "Back to the ladder. x is how far out the bottom is, and y is how high the top is. d x d t is one, and you want d y d t.",
 "Pythagoras connects them. x squared plus y squared is twenty five.",
 "Differentiate both sides with respect to time. Two x d x d t, plus two y d y d t, is zero. The twenty five never changes, so its rate is zero.",
 "Rearrange. d y d t is negative x over y, times d x d t. It's negative because the top is moving down.",
 "When x is three, y is four. So the top slides at three quarters of a metre per second. When x is four, y is three. Now it's one and a third.",
 "And when x is four point nine, y is only about one. The top's doing nearly five metres per second. Same steady pull, but the closer to the ground, the faster it drops."],
 [(1,"pen",L(1,"x² + y² = 25","wl s"),"x squared plus",""),(2,"pen",L(2,"2x "+frac("dx","dt")+" + 2y "+frac("dy","dt")+" = 0","wl s"),"Two x d x",""),(3,"pen",L(3,frac("dy","dt")+" = −"+frac("x","y")+" "+frac("dx","dt"),"wl s"),"d y d t is negative",""),(4,"up",tb([["x","3","4","4.9"],["top slides at (m/s)","0.75","1.33","4.92"]],34),"When x is three",""),(5,"stamp",ans("nearly 5 m/s"),"The top's doing","")], right=LAD("d4"), right_beat=0, right_at="Back to the", padtop=30)
mistakes("putting numbers in early", "y = 4, so dy/dt = 0", "dy/dt = −(x/y) dx/dt, then y = 4", "",
 "the sign", "level falling: dh/dt = 0.2", "level falling: dh/dt = −0.2", "",
 ["Now, the mistakes that cost marks.",
  "Mistake one. Putting the numbers in before you differentiate. If you write y equals four, it's a constant, and its derivative is zero.",
  "Differentiate while everything's still a letter. Then substitute.",
  "Mistake two. Losing the negative sign. If something's getting smaller, its rate of change is negative.",
  "So if a water level is dropping at zero point two metres per minute, write negative zero point two."],
 ["If you write","Differentiate while","Losing the negative","So if a"])
S("Exam-style question", [
 "Here's an exam style question. Air's pumped into a spherical balloon at one hundred cubic centimetres per second. Part a. How fast is the radius growing when the radius is five centimetres? Part b. How fast is the surface area growing at that moment? Part c. Find the radius when the radius is growing at zero point one centimetres per second.",
 "Pause the video and have a go first.",
 "Welcome back. Part a. V is four thirds pi r cubed, so d V d r is four pi r squared. That means one hundred equals four pi r squared, times d r d t.",
 "At r equals five, four pi r squared is one hundred pi. So d r d t is one over pi. About zero point three two centimetres per second.",
 "Part b. S is four pi r squared, so d S d r is eight pi r. At five, that's forty pi. Times one over pi is forty square centimetres per second.",
 "Part c. One hundred equals four pi r squared, times zero point one. So r squared is two hundred and fifty over pi.",
 "Take the positive square root. r is about eight point nine centimetres."],
 [(0,"up",exam("A spherical balloon fills at 100 cm³/s. (a) Find dr/dt when r = 5 cm. (b) Find the rate of change of the surface area at that moment. (c) Find r when dr/dt = 0.1 cm/s."),None,""),
  (2,"pen",L(1,"V = (4/3)πr³, &nbsp;100 = 4πr² × "+frac("dr","dt"),"wl s"),"That means one",""),(3,"up",res("(a) dr/dt = 100 ÷ 100π = 1/π ≈ 0.32 cm/s","res s"),"So d r d t",""),(4,"up",res("(b) dS/dt = 8πr × dr/dt = 40π × 1/π = 40 cm²/s","res s"),"Times one over",""),(5,"pen",L(2,"r² = 100 ÷ (4π × 0.1) = 250/π","wl s"),"So r squared",""),(6,"up",res("(c) r ≈ 8.9 cm","res s"),"r is about","")], padtop=0, pause=1)
S("Summary", [
 "So, write the rate you know and the rate you want. Find the equation that links the variables. Differentiate with respect to time. And put the numbers in last.",
 "Next up is separable differential equations.", SIGN],
 [(0,"up",'<div class="mid">'+hl("Differentiate first, numbers last")+'</div>',None,""),(0,"up",srow("know, want","write both rates"),"write the rate",""),(0,"up",srow("link","one equation","pn"),"Find the equation",""),(0,"up",srow("d/dt","chain rule, then numbers","mr"),"Differentiate with respect",""),
  (1,"stamp",nxt("Differential equations"),None,"")], padtop=130, layout="center")
YT = dict(title="Related Rates: Pull at 1 m/s, the Top Falls at 5 m/s",
 hook="How to solve related rates questions with one method: expanding circles, filling a cone, a moving shadow and the sliding ladder.",
 chapters=["The sliding ladder","The 4-step method","Example 1: an expanding circle","Example 2: filling a cone","Example 3: a moving shadow","Back to the ladder","Common mistakes that cost marks","Exam-style question","Summary"],
 covered=["Setting up a related rates problem","The chain rule with respect to time","Similar triangles to remove a variable","Implicit differentiation with Pythagoras","Negative rates"],
 assumes="the chain rule and implicit differentiation",
 problems=[(2,"A circle's radius grows at 2 m/min. Find the rate of change of its area when r = 5 m."),(3,"A cone 6 m deep with top radius 3 m fills at 2 m³/min. How fast is the level rising at 4 m deep?"),(4,"A person 1.8 m tall walks away from a 5.4 m light at 1.5 m/s. How fast does the shadow grow?"),(7,"A spherical balloon fills at 100 cm³/s. Find dr/dt and dS/dt when r = 5, and r when dr/dt = 0.1.")],
 tags=["related rates","related rates of change","ladder problem","cone tank problem","chain rule rates","specialist maths","extension maths","shadow problem calculus","implicit differentiation"],
 hashtags=["maths","calculus","specialistmaths"])
THUMB = dict(title_a="RELATED ", title_b="RATES", pen="bottom: 1 m/s", head='HOW FAST IS <span class="hlwrap">THE TOP?<b></b></span>', stamp_big="5 m/s", stamp_small="near floor")
SHORTS = [dict(title="Pull a ladder at 1 m/s. The top hits 5 m/s", scenes=[0, 5], caption_hook="Steady pull. So why does the top speed up?")]
