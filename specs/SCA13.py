"""Differential equation models (SCA13)."""
ID = "SCA13"
TITLE = "Differential equation models"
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
D = lambda a, b="dt": frac("d"+a, b)
COF = lambda t: 20 + 70 * (5/7) ** (t / 5)
def tank(gid):
    """Mixing tank: 5 L/min in at 0.2 kg/L, 5 L/min out, 100 L."""
    A = lambda x, y, dx: f'<line x1="{x}" y1="{y}" x2="{x+dx}" y2="{y}" stroke="#7A1F3D" stroke-width="8"/><path d="M{x+dx+22},{y} L{x+dx-4},{y-16} L{x+dx-4},{y+16} Z" fill="#7A1F3D"/>'
    T = lambda x, y, t, a="middle", c="#15140F": f'<text x="{x}" y="{y}" text-anchor="{a}" font-size="30" font-weight="700" fill="{c}">{t}</text>'
    return (f'<svg id="{gid}" class="graph" width="600" height="480" viewBox="0 0 600 480"><rect x="1.5" y="1.5" width="597" height="477" rx="18" class="gbox"/>'
            '<rect x="170" y="190" width="205" height="220" fill="#9CC4E4" fill-opacity=".7"/><path d="M170,120 L170,410 L375,410 L375,120" fill="none" stroke="#1F3A7A" stroke-width="8"/>'
            + A(40, 150, 110) + A(383, 380, 110) + T(30, 80, "in: 5 L/min", "start", "#7A1F3D") + T(30, 116, "0.2 kg/L", "start", "#7A1F3D") + T(390, 345, "out: 5 L/min", "start", "#7A1F3D") + T(272, 290, "100 L") + T(272, 335, "Q kg salt", c="#1F3A7A") + "</svg>")
S("The hook", [
 "Your coffee's ninety degrees, and the room's twenty. Five minutes later, the coffee's down to seventy.",
 "So after another five minutes, it's fifty. Right?",
 "No. It lost twenty degrees the first time, but it won't lose twenty again. And one differential equation tells you exactly what it'll be."],
 [(0,"up",mono("Specialist · modelling"),None,""),(0,"pen",P("90°, then 70°","pen big2"),"Five minutes later",""),(1,"pen",'<div class="pen big2">'+strike("then 50°")+'</div>',"it's fifty",""),(2,"stamp",ans("it slows down"),"it won't lose","")], padtop=110, layout="center")
S("Growth and decay", [
 "Start with the simplest model. The more there is, the faster it changes. So the rate is proportional to the amount.",
 "d Q d t equals k Q. If k is positive, it grows. If k is negative, it decays.",
 "It's separable. One over Q, d Q, equals k d t. Integrate, and the natural log of Q is k t plus c. Q is positive here.",
 "e to the c is just the starting amount. So Q equals Q nought, times e to the k t. That's Q nought."],
 [(0,"up",'<div class="mid">rate ∝ amount</div>',"So the rate",""),(1,"pen",L(1,D("Q")+" = kQ"),"d Q d t equals",""),(2,"pen",L(2,"∫ "+frac("1","Q")+" dQ = ∫ k dt, &nbsp;ln Q = kt + c"),"One over Q",""),(3,"up",res("Q = Q₀ e<sup>kt</sup>"),"So Q equals","")], padtop=70)
S("Example 1 · bacteria", [
 "Example one. A colony grows at a rate proportional to its size. It starts at five hundred, and after two hours it's eight hundred. When does it reach four thousand?",
 "P equals five hundred e to the k t. Find k first. Eight hundred equals five hundred e to the two k.",
 "So e to the two k is one point six. k is half the natural log of one point six. About zero point two three five.",
 "Now solve four thousand equals five hundred e to the k t. e to the k t is eight.",
 "t is the natural log of eight, over k. About eight point eight hours. Keep the exact k in your calculator until the end."],
 [(0,"up",'<div class="sm">P(0) = 500, &nbsp;P(2) = 800, &nbsp;when is P = 4000?</div>',"It starts at",""),(1,"pen",L(1,"800 = 500e<sup>2k</sup>"),"Eight hundred equals",""),(2,"pen",L(2,"k = ½ ln 1.6 ≈ 0.235"),"k is half",""),(3,"pen",L(3,"e<sup>kt</sup> = 8"),"e to the k t is eight",""),(4,"up",res("t = "+frac("ln 8","k")+" ≈ <b>8.8</b> hours"),"t is the natural","")], padtop=60)
S("Example 2 · logistic growth", [
 "But nothing grows forever. Example two. A lake can hold one thousand fish. d P d t equals zero point five P, times one minus P over one thousand. It starts with one hundred. Find P.",
 "Rewrite the right side as zero point five P, times one thousand minus P, all over one thousand. Then separate, and use partial fractions. You get one over P, plus one over one thousand minus P.",
 "Integrate. Natural log of P, minus natural log of one thousand minus P, equals zero point five t plus c. That minus comes from the negative P.",
 "So P over one thousand minus P is A e to the zero point five t. At the start, that's one hundred over nine hundred. A is one ninth.",
 "Rearrange for P. Flip both sides, and one thousand over P, minus one, is nine e to the negative zero point five t. So P is one thousand, over one plus nine e to the negative zero point five t.",
 "As t gets big, P heads towards one thousand. And it grows fastest at half of that, five hundred fish, because P times one thousand minus P is a parabola that peaks halfway."],
 [(0,"pen",'<div class="pen">'+D("P")+' = 0.5P(1 − P/1000), &nbsp;P(0) = 100</div>',"d P d t equals",""),(1,"pen",L(1,"∫ ("+frac("1","P")+" + "+frac("1","1000 − P")+") dP = ∫ 0.5 dt","wl s"),"You get one",""),(2,"pen",L(2,"ln P − ln(1000 − P) = 0.5t + c","wl s"),"Natural log of P",""),(3,"pen",L(3,"P/(1000 − P) = (1/9)e<sup>0.5t</sup>","wl s"),"A is one",""),(4,"pen",L(4,"1000/P − 1 = 9e<sup>−0.5t</sup>","wl s"),"Flip both sides",""),(4,"up",res("P = "+frac("1000","1 + 9e<sup>−0.5t</sup>")),"So P is one thousand","")], padtop=20,
 right=graph("g1", 560, 480, (-0.6, 13), (-90, 1130), [(lambda t: 1000/(1+9*math.exp(-0.5*t)) if t >= 0 else None, "blue"), (lambda t: 1000 if t >= 0 else None, "maroon")], points=[(0, 100), (2*math.log(9), 500)], labels=[(4.4, 470, "500: fastest"), (0.2, 1040, "limit 1000")], axis="t"), right_beat=5, right_at="As t gets")
S("Example 3 · a mixing tank", [
 "Example three. A tank holds one hundred litres of pure water. Salt water with zero point two kilograms per litre runs in at five litres a minute. It's stirred, and runs out at five litres a minute. How much salt is in the tank after twenty minutes?",
 "Let Q be the salt in kilograms. d Q d t is the rate in, minus the rate out.",
 "Rate in. Five litres a minute, times zero point two, is one kilogram a minute.",
 "Rate out. Five in, five out, so it stays at one hundred litres. Each litre in the tank has Q over one hundred kilograms. Five litres a minute leave. So that's Q over twenty.",
 "d Q d t is one minus Q over twenty, which is twenty minus Q, all over twenty. Separate and integrate. The negative Q gives a minus log on the left, so twenty minus Q is A e to the negative t over twenty.",
 "At the start Q is zero, so A is twenty. Q is twenty, times one minus e to the negative t over twenty.",
 "At twenty minutes, it's twenty times one minus e to the negative one. About twelve point six kilograms."],
 [(0,"up",'<div class="sm">Q(0) = 0. Find Q(20).</div>',"How much salt",""),(1,"up",res("dQ/dt = rate in − rate out","res s"),"d Q d t is the",""),(2,"pen",L(1,"in: 5 × 0.2 = 1","wl s"),"Five litres a minute, times",""),(3,"pen",L(2,"out: 5 × Q/100 = Q/20","wl s"),"So that's Q",""),(4,"pen",L(3,D("Q")+" = "+frac("20 − Q","20")+", &nbsp;−ln(20 − Q) = "+frac("t","20")+" + c","wl s"),"which is twenty",""),(4,"pen",L(4,"20 − Q = Ae<sup>−t/20</sup>","wl s"),"so twenty minus Q",""),(5,"pen",L(5,"Q = 20(1 − e<sup>−t/20</sup>)","wl s"),"Q is twenty",""),(6,"up",res("Q(20) ≈ <b>12.6</b> kg"),"About twelve","")], right=tank("t1"), right_beat=0, right_at="A tank holds", padtop=20)
S("Back to the hook", [
 "Back to the coffee. It cools at a rate proportional to the gap between it and the room. That's Newton's law of cooling.",
 "d T d t equals negative k, times T minus twenty. Separate, integrate, and T minus twenty is A e to the negative k t.",
 "So the gap decays, not the temperature. The gap starts at ninety minus twenty. Seventy. So A is seventy.",
 "After five minutes, the gap is fifty. So in five minutes it shrinks to five sevenths of what it was.",
 "Exponential decay multiplies by the same amount every five minutes. Five sevenths of fifty is about thirty six.",
 "Add the room back on. Twenty plus thirty six is fifty six degrees. Not fifty. The closer it gets to the room, the slower it cools."],
 [(1,"pen",L(1,D("T")+" = −k(T − 20)","wl s"),"d T d t equals",""),(1,"pen",L(2,"T − 20 = Ae<sup>−kt</sup>","wl s"),"T minus twenty is",""),(2,"pen",L(3,"A = 90 − 20 = 70","wl s"),"So A is seventy",""),(3,"pen",L(4,"gap: 70 → 50, that's × 5/7","wl s"),"it shrinks to",""),(4,"pen",L(5,"50 × 5/7 ≈ 35.7","wl s"),"Five sevenths of fifty",""),(5,"up",tb([["minutes","0","5","10"],["gap","70","50","35.7"],["coffee","90°","70°","55.7°"]],30),"Twenty plus thirty",""),(5,"stamp",ans("56°, not 50°"),"Twenty plus thirty","")], padtop=20,
 right=graph("g2", 560, 480, (-1.5, 26), (-8, 98), [(lambda t: COF(t) if t >= 0 else None, "blue"), (lambda t: 20 if t >= 0 else None, "maroon")], points=[(0, 90), (5, 70), (10, COF(10))], labels=[(0, 90, "90°"), (5, 70, "70°"), (10, COF(10), "56°"), (17, 8, "room 20°")], axis="t"), right_beat=5, right_at="Twenty plus thirty")
mistakes("cooling", "T = 90e⁻ᵏᵗ", "T = 20 + 70e⁻ᵏᵗ", "",
 "mixing", "rate out = 5Q", "rate out = 5 × Q/100", "",
 ["Now, the mistakes that cost marks.",
  "Mistake one. Forgetting the room. Ninety e to the negative k t heads down to zero, so your coffee would freeze.",
  "It's the gap that decays. Put the twenty back on, and the seventy in front.",
  "Mistake two. Getting the rate out wrong. Students multiply five litres by all the salt in the tank.",
  "You need the salt in each litre. That's Q over the volume. Then times five."],
 ["Ninety e to","Put the twenty","Students multiply","That's Q over"])
S("Exam-style question", [
 "Here's an exam style question. A tank holds fifty litres of water with four kilograms of salt in it. Fresh water runs in at two litres a minute, and the mixture runs out at two litres a minute. Part a. Write a differential equation for the salt, Q. Part b. Solve it. Part c. When is there one kilogram left? Part d. Suppose it runs out at three litres a minute instead. Write the new differential equation.",
 "Pause the video and have a go first.",
 "Welcome back. Part a. Fresh water brings in no salt. Going out, it's two times Q over fifty. So d Q d t is negative Q over twenty five.",
 "Part b. That's decay, with k equal to negative one over twenty five, and it starts at four. Q is four e to the negative t over twenty five.",
 "Part c. One equals four e to the negative t over twenty five. So t is twenty five times the natural log of four. About thirty five minutes.",
 "Part d. Two in and three out means the tank loses one litre a minute. So the volume is fifty minus t.",
 "The rate out is three times Q over fifty minus t. d Q d t is negative three Q, over fifty minus t, until the tank's empty at fifty minutes."],
 [(0,"up",exam("A 50 L tank has 4 kg of salt. Fresh water in at 2 L/min, mixture out at 2 L/min. (a) Write a DE for Q, the salt in kg. (b) Solve it. (c) When is 1 kg left? (d) If it runs out at 3 L/min instead, write the new DE."),None,""),
  (2,"up",res("(a) dQ/dt = −2 × Q/50 = −Q/25","res s"),"So d Q d t is",""),(3,"up",res("(b) Q = 4e<sup>−t/25</sup>","res s"),"Q is four",""),(4,"up",res("(c) t = 25 ln 4 ≈ 34.7 min","res s"),"So t is",""),(5,"pen",L(1,"volume = 50 − t","wl s"),"So the volume",""),(6,"up",res("(d) dQ/dt = −3Q/(50 − t), &nbsp;0 ≤ t &lt; 50","res s"),"d Q d t is negative","")], padtop=0, pause=1)
S("Summary", [
 "So, for growth and decay, the rate is k Q. For cooling, it's the gap that decays. Logistic growth levels off at a limit. And for a tank, it's rate in minus rate out, using the salt in each litre.",
 "Next up is acceleration that depends on position or velocity.", SIGN],
 [(0,"up",'<div class="mid">'+hl("Set up the rate, then separate")+'</div>',None,""),(0,"up",srow("cooling","T − room decays"),"For cooling",""),(0,"up",srow("logistic","levels off at a limit","pn"),"Logistic growth",""),(0,"up",srow("mixing","rate in − rate out","mr"),"for a tank",""),
  (1,"stamp",nxt("Kinematics"),None,"")], padtop=130, layout="center")
YT = dict(title="Newton's Law of Cooling: 90°, 70°, Then Not 50°",
 hook="Four differential equation models: exponential growth and decay, Newton's law of cooling, logistic growth and mixing tanks.",
 chapters=["How fast does coffee cool?","Growth and decay","Example 1: bacteria","Example 2: logistic growth","Example 3: a mixing tank","Back to the coffee","Common mistakes that cost marks","Exam-style question","Summary"],
 covered=["dQ/dt = kQ and its solution","Newton's law of cooling","Logistic growth with partial fractions","Mixing tank problems","Finding k from data"],
 assumes="separation of variables, partial fractions and log laws",
 problems=[(2,"A colony grows from 500 to 800 in 2 hours. When does it reach 4000?"),(3,"Solve dP/dt = 0.5P(1 − P/1000), P(0) = 100."),(4,"A 100 L tank of pure water takes in 0.2 kg/L salt water at 5 L/min and drains at 5 L/min. How much salt after 20 minutes?"),(7,"A 50 L tank with 4 kg of salt is flushed with fresh water. Set up and solve the DE, then change the outflow.")],
 tags=["newtons law of cooling","differential equation models","logistic growth","mixing tank problem","exponential growth and decay","specialist maths","extension maths","logistic differential equation","separation of variables"],
 hashtags=["maths","calculus","specialistmaths"])
THUMB = dict(title_a="LAW OF ", title_b="COOLING", pen="90° → 70° → ?", head='NOT 50. <span class="hlwrap">WHY?<b></b></span>', stamp_big="56°", stamp_small="after 10")
SHORTS = [dict(title="Coffee drops 90 to 70. Next stop isn't 50", scenes=[0, 5], caption_hook="It lost 20 degrees. It won't lose 20 again.")]
