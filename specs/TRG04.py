"""Solving trig equations (TRG04)."""
import math
from lib import TICK, CROSS, hl, strike, frac, num, graph

ID = "TRG04"
TITLE = "Solving trig equations"
FOOTER = "Trig functions"

PI = math.pi
HALF = lambda x: 0.5
LAB4 = [(PI / 2, "π/2"), (PI, "π"), (3 * PI / 2, "3π/2"), (2 * PI, "2π")]

import re
def ifr(a, b):
    a = a.strip(); b = b.strip()
    if re.search(r'[ +−\-]', a): a = '(' + a + ')'
    if re.search(r'[ +−\-]', b): b = '(' + b + ')'
    return a + '/' + b

SCENES = []
SCENES.append(dict(padtop=150, beats=["Solve two sin two x equals one, for x from zero to two pi.", "Most students get pi on twelve, maybe five pi on twelve, and stop. That's half the marks gone, because there are four solutions.", "By the end of this video you'll have a four step method that finds every solution in the domain, every time."],
  label="The hook", layout="center", els=[
  (0, "up",  '<div class="mono">Exam favourite · solve in a domain</div>', None, ""),
  (0, "pen", '<div class="pen huge">2 sin 2x = 1</div>', "two sin two x", ""),
  (0, "up",  '<div class="mid">for 0 ≤ x ≤ 2π</div>', "from zero to two pi", ""),
  (1, "pen", '<div class="pen big2 mr">' + strike('x = π/12, 5π/12. Done?') + '</div>', "and stop", ""),
  (1, "stamp", '<div class="tag">There are four.</div>', "there are four solutions", ""),
  (2, "up",  '<div class="big gap">' + hl('every solution, every time') + '</div>', "four step method", ""),]))
SCENES.append(dict(padtop=70, beats=["Start with the simplest version. Sin x equals one half, for x from zero to two pi.", "Draw the graph of sin x and the line y equals one half. They cross twice, so there are two answers.", "Your exact values give the first one. Sin of pi on six is one half, so pi on six is the reference angle.", "Sine is positive in the first and second quadrants. In the first quadrant, x is pi on six. In the second, it's pi minus pi on six, which is five pi on six."],
  label="The idea", right=graph("g1", 640, 440, (-0.3, 6.6), (-1.4, 1.5), [(math.sin, "blue"), (HALF, "maroon")], points=[(PI / 6, 0.5), (5 * PI / 6, 0.5)], labels=LAB4), right_beat=1, right_at="They cross twice", els=[
  (0, "up",  '<div class="mono">The idea · sin x = ½</div>', None, ""),
  (0, "pen", '<div class="pen big2">sin x = ' + frac('1', '2') + ', &nbsp;0 ≤ x ≤ 2π</div>', "Sin x equals one half", ""),
  (1, "up",  '<div class="sm">graph crosses the line twice ⇒ two solutions</div>', "so there are two answers", ""),
  (2, "pen", '<div class="wl">' + num(1) + '<span class="pen">reference angle: ' + ifr('π', '6') + '</span></div>', "reference angle", ""),
  (3, "pen", '<div class="wl">' + num(2) + '<span class="pen">Q1: x = ' + ifr('π', '6') + '</span></div>', "In the first quadrant", ""),
  (3, "pen", '<div class="wl">' + num(3) + '<span class="pen">Q2: x = π − ' + ifr('π', '6') + ' = ' + hl(ifr('5π', '6')) + '</span></div>', "In the second", ""),]))
SCENES.append(dict(padtop=110, beats=["Here's the method that works every time. Four steps.", "Step one. Get the trig function on its own: sin of something equals a number.", "Step two. If the angle is two x, or x plus something, change the domain to match. Do this before you find any angles.", "Step three. Find the reference angle. Ignore the sign and use your exact values.", "Step four. Use A S T C to pick the quadrants where the function has that sign. Then add or subtract two pi to cover the whole new domain, and solve for x."],
  label="The four-step method", layout="center", els=[
  (0, "up",  '<div class="mid">The four-step method</div>', None, ""),
  (1, "pen", '<div class="wl">' + num(1) + '<span class="pen">isolate: sin( ) = number</span></div>', "Get the trig function", ""),
  (2, "pen", '<div class="wl">' + num(2) + '<span class="pen">' + hl('change the domain') + ' (2x, x + …)</span></div>', "change the domain", ""),
  (3, "pen", '<div class="wl">' + num(3) + '<span class="pen">reference angle (ignore the sign)</span></div>', "Find the reference angle", ""),
  (4, "pen", '<div class="wl">' + num(4) + '<span class="pen">ASTC quadrants, ± 2π, then solve for x</span></div>', "pick the quadrants", ""),]))
SCENES.append(dict(padtop=60, beats=["Example one. Solve two cos x plus root three equals zero, for x from zero to two pi.", "First, two cos x equals negative root three, so cos x equals negative root three on two.", "Ignore the sign. Cos of pi on six is root three on two, so the reference angle is pi on six.", "Cos is negative in the second and third quadrants. Second quadrant: pi minus pi on six, which is five pi on six.", "Third quadrant: pi plus pi on six, which is seven pi on six. Two solutions."],
  label="Example 1", layout="center", els=[
  (0, "up",  '<div class="mono">Example 1 · cos, negative value</div>', None, ""),
  (0, "pen", '<div class="pen big2">2 cos x + √3 = 0, &nbsp;0 ≤ x ≤ 2π</div>', "Solve two cos x", ""),
  (1, "pen", '<div class="wl">' + num(1) + '<span class="pen">cos x = −' + ifr('√3', '2') + '</span></div>', "so cos x equals", ""),
  (2, "pen", '<div class="wl">' + num(2) + '<span class="pen">reference angle ' + ifr('π', '6') + '</span></div>', "the reference angle is", ""),
  (3, "pen", '<div class="wl">' + num(3) + '<span class="pen">Q2: π − ' + ifr('π', '6') + ' = ' + ifr('5π', '6') + '</span></div>', "Second quadrant", ""),
  (4, "pen", '<div class="wl">' + num(4) + '<span class="pen">Q3: π + ' + ifr('π', '6') + ' = ' + ifr('7π', '6') + '</span></div>', "Third quadrant", ""),
  (4, "stamp", '<div class="answer">' + hl('x = 5π/6, 7π/6') + '</div>', "Two solutions", ""),]))
SCENES.append(dict(padtop=60, beats=["Example two. Solve sin x equals root three cos x, for x from zero to two pi.", "There's a sin and a cos. Use the identity tan x equals sin x over cos x. Divide both sides by cos x, and you get tan x equals root three.", "Is dividing by cos x safe? If cos x were zero, sin x would be one or negative one, and the equation would say one equals zero. So no solutions are lost.", "Tan of pi on three is root three, so the reference angle is pi on three. Tan is positive in the first and third quadrants.", "So x is pi on three, or pi plus pi on three, which is four pi on three."],
  label="Example 2", layout="center", els=[
  (0, "up",  '<div class="mono">Example 2 · tan = sin ÷ cos</div>', None, ""),
  (0, "pen", '<div class="pen big2">sin x = √3 cos x, &nbsp;0 ≤ x ≤ 2π</div>', "Solve sin x equals", ""),
  (1, "pen", '<div class="wl">' + num(1) + '<span class="pen">÷ cos x: &nbsp;tan x = √3</span></div>', "Divide both sides", ""),
  (2, "up",  '<div class="sm">check: cos x = 0 ⇒ sin x = ±1 ⇒ ±1 = 0 ✗, nothing lost</div>', "Is dividing by cos x safe", ""),
  (3, "pen", '<div class="wl">' + num(2) + '<span class="pen">reference angle ' + ifr('π', '3') + ', Q1 and Q3</span></div>', "the reference angle is pi on three", ""),
  (4, "pen", '<div class="wl">' + num(3) + '<span class="pen">x = ' + ifr('π', '3') + ', π + ' + ifr('π', '3') + ' = ' + hl(ifr('4π', '3')) + '</span></div>', "So x is pi on three", ""),]))
SCENES.append(dict(padtop=40, beats=["Now back to the opening question. Two sin two x equals one, for x from zero to two pi.", "Step one. Sin two x equals one half.", "Step two, change the domain. If x goes from zero to two pi, then two x goes from zero to four pi. That's two full laps of the circle.", "Step three and four. First lap: the reference angle is pi on six, and sine is positive in quadrants one and two. So two x is pi on six or five pi on six.", "Second lap: add two pi to each. Two x is thirteen pi on six or seventeen pi on six.", "Now divide everything by two. X equals pi on twelve, five pi on twelve, thirteen pi on twelve and seventeen pi on twelve. Four solutions, and the graph agrees."],
  label="Back to the hook", right=graph("g2", 600, 420, (-0.3, 6.6), (-1.4, 1.5), [(lambda x: math.sin(2 * x), "blue"), (HALF, "maroon")], points=[(PI / 12, 0.5), (5 * PI / 12, 0.5), (13 * PI / 12, 0.5), (17 * PI / 12, 0.5)], labels=LAB4), right_beat=5, right_at="the graph agrees", els=[
  (0, "up",  '<div class="mono">Back to the opening question</div>', None, ""),
  (1, "pen", '<div class="wl s">' + num(1) + '<span class="pen">sin 2x = ' + ifr('1', '2') + '</span></div>', "Sin two x equals", ""),
  (2, "pen", '<div class="wl s">' + num(2) + '<span class="pen">' + hl('0 ≤ 2x ≤ 4π') + '</span></div>', "two x goes from zero", ""),
  (3, "pen", '<div class="wl s">' + num(3) + '<span class="pen">2x = ' + ifr('π', '6') + ', ' + ifr('5π', '6') + '</span></div>', "First lap", ""),
  (4, "pen", '<div class="wl s">' + num(4) + '<span class="pen">2x = ' + ifr('13π', '6') + ', ' + ifr('17π', '6') + '</span></div>', "Second lap", ""),
  (5, "pen", '<div class="wl s">' + num(5) + '<span class="pen">x = ' + ifr('π', '12') + ', ' + ifr('5π', '12') + ', ' + ifr('13π', '12') + ', ' + ifr('17π', '12') + '</span></div>', "divide everything by two", ""),
  (5, "stamp", '<div class="tag">Four solutions</div>', "Four solutions", ""),]))
SCENES.append(dict(padtop=100, beats=["Now, the mistakes that cost marks.", "Mistake one. Stopping at the calculator answer. Sin x equals one half, so x equals pi on six, full stop.", "The calculator only gives one angle. Sine is also positive in the second quadrant, so five pi on six is a solution too. Always use A S T C to find the second angle.", "Mistake two. Dividing by a trig function that could be zero. In sin x cos x equals cos x, dividing by cos x leaves sin x equals one, so only pi on two.", "Instead, bring everything to one side and factorise. Cos x, times sin x minus one, equals zero. So cos x equals zero or sin x equals one, which gives pi on two and three pi on two."],
  label="Mistakes that cost marks", layout="mistakes", els=[
  (0, "up",  '<div class="mid mr">Mistakes that cost marks</div>', None, ""),
  (1, "up",  '<div class="mono gap">Mistake 1 · only one angle</div>', None, ""),
  (1, "pen", '<div class="mrow"><div class="wrong">' + CROSS + '<span class="pen">' + strike('sin x = ½ ⇒ x = π/6 only') + '</span></div></div>', "full stop", ""),
  (2, "pen", '<div class="mrow"><div class="right">' + TICK + '<span class="pen">x = π/6, 5π/6</span></div></div>', "five pi on six is a solution", ""),
  (3, "up",  '<div class="mono gap">Mistake 2 · dividing by cos x</div>', None, ""),
  (3, "pen", '<div class="mrow"><div class="wrong">' + CROSS + '<span class="pen">' + strike('sin x cos x = cos x ⇒ sin x = 1') + '</span></div></div>', "dividing by cos x leaves", ""),
  (4, "pen", '<div class="mrow"><div class="right">' + TICK + '<span class="pen">cos x(sin x − 1) = 0 ⇒ x = π/2, 3π/2</span></div></div>', "factorise", ""),]))
SCENES.append(dict(padtop=0, beats=["Here's an exam style question to finish. Solve two sin of x plus pi on three, equals root three, for x from zero to two pi.", "Pause the video and have a go first.", "Welcome back. Step one. Sin of x plus pi on three equals root three on two.", "Step two, change the domain. Add pi on three to every part: x plus pi on three goes from pi on three to seven pi on three.", "The reference angle is pi on three, and sine is positive in quadrants one and two. So the angles are pi on three and two pi on three. Add two pi: seven pi on three is still in the domain, but eight pi on three isn't.", "So x plus pi on three equals pi on three, two pi on three, or seven pi on three.", "Subtract pi on three from each. X equals zero, pi on three, and two pi. Three solutions, and both end points count."],
  label="Exam-style question", pause=1, els=[
  (0, "up",  '<div class="qbox"><span class="tag small">Exam-style</span><span class="qtext">Solve 2 sin(x + π/3) = √3 for 0 ≤ x ≤ 2π.</span></div>', None, ""),
  (2, "pen", '<div class="wl s">' + num(1) + '<span class="pen">sin(x + ' + ifr('π', '3') + ') = ' + ifr('√3', '2') + '</span></div>', "Sin of x plus pi on three equals", ""),
  (3, "pen", '<div class="wl s">' + num(2) + '<span class="pen">' + ifr('π', '3') + ' ≤ x + ' + ifr('π', '3') + ' ≤ ' + ifr('7π', '3') + '</span></div>', "change the domain", ""),
  (4, "pen", '<div class="wl s">' + num(3) + '<span class="pen">' + ifr('π', '3') + ', ' + ifr('2π', '3') + ', ' + ifr('7π', '3') + ' &nbsp;(' + strike(ifr('8π', '3')) + ')</span></div>', "Add two pi", ""),
  (5, "pen", '<div class="wl s">' + num(4) + '<span class="pen">x + ' + ifr('π', '3') + ' = ' + ifr('π', '3') + ', ' + ifr('2π', '3') + ', ' + ifr('7π', '3') + '</span></div>', "So x plus pi on three equals", ""),
  (6, "pen", '<div class="wl s">' + num(5) + '<span class="pen ans">' + hl('x = 0, π/3, 2π') + '</span></div>', "Subtract pi on three", ""),]))
SCENES.append(dict(padtop=150, beats=["So, in one line. Isolate the trig function, change the domain, find the reference angle, and use A S T C for the quadrants. And factorise, never divide by a trig function that could be zero.", "Next in the playlist is modelling with trig functions, where these equations answer real questions like when the tide is high enough.", "And if you want more practice questions like these, the Show Your Working study guide for your course is linked below. See you in the next one."],
  label="Summary", layout="center", els=[
  (0, "up",  '<div class="big">' + hl('isolate → domain → ref. angle → ASTC') + '</div>', None, ""),
  (0, "up",  '<div class="srow"><span class="eq">sin 2x</span><span class="sm">0 ≤ 2x ≤ 4π: two laps</span></div>', "change the domain", ""),
  (0, "up",  '<div class="srow"><span class="eq pn">factorise</span><span class="sm">don\'t divide by sin x or cos x</span></div>', "And factorise", ""),
  (1, "stamp", '<div class="tag gap">Next up: Modelling with trig functions →</div>', None, ""),]))

# --- packaging -------------------------------------------------------------
YT = dict(
    title="Solving Trig Equations Like 2sin(2x) = 1",
    hook="How to solve trig equations like 2sin(2x) = 1 and find all solutions in a domain, using the reference angle, ASTC quadrants and the identity tan x = sin x / cos x.",
    chapters=["The 2 sin 2x = 1 question", "The idea: sin x = 1/2", "The four-step method", "Example 1: cos x = −√3/2",
              "Example 2: using tan = sin/cos", "Back to the opening question", "Common mistakes that cost marks",
              "Exam-style question", "Summary"],
    covered=["Solving sin x = k, cos x = k and tan x = k in a domain",
             "Reference angles and ASTC quadrants",
             "Changing the domain for 2x and x + π/3",
             "Using tan x = sin x / cos x",
             "Factorising instead of dividing by a trig function"],
    assumes="the unit circle, ASTC and exact values",
    problems=[(3, "Solve 2cos x + √3 = 0 for 0 ≤ x ≤ 2π."),
              (4, "Solve sin x = √3 cos x for 0 ≤ x ≤ 2π."),
              (5, "Solve 2sin(2x) = 1 for 0 ≤ x ≤ 2π."),
              (7, "Solve 2sin(x + π/3) = √3 for 0 ≤ x ≤ 2π.")],
    tags=["solving trig equations", "trig equations", "solve sin 2x = 1/2", "all solutions in a domain", "trigonometric equations",
          "reference angle", "ASTC", "tan = sin/cos", "maths methods trig"],
    hashtags=["maths", "trigonometry", "equations"],
)
THUMB = dict(title_a="TRIG", title_b="EQUATIONS", pen="2 sin 2x = 1",
             head="<span class=\"strike\">2 ANSWERS<b></b></span><br><span class=\"hlwrap\">IT'S 4.<b></b></span>",
             stamp_big="×4", stamp_small="solutions")
SHORTS = [dict(title="2 sin 2x = 1 has FOUR solutions, not two", scenes=[0, 5], caption_hook="You found two answers. There are four.")]
