"""Motion: displacement, velocity and acceleration (CAL07)."""
from lib import graph, TICK, CROSS, hl, strike, num, frac

def L(n, t, c="wl"): return '<div class="%s">' % c + num(n) + '<span class="pen">' + t + '</span></div>'
def P(t, c="pen huge"): return '<div class="%s">%s</div>' % (c, t)
def head(t): return '<div class="mono" style="text-transform:none">%s</div>' % t
def big(t): return '<div class="big gap">' + hl(t) + '</div>'
def tag(t): return '<div class="tag gap">%s</div>' % t
def ans(t): return '<div class="answer">' + hl(t) + '</div>'
def res(t): return '<div class="res">' + TICK + '<span class="sm">' + t + '</span></div>'
def card(eq, t, c=""): return '<div class="card"><div class="eq %s">%s</div><div class="pen sm2">%s</div></div>' % (c, eq, t)
def wrong(t): return '<div class="mrow"><div class="wrong">' + CROSS + '<span class="pen">' + strike(t) + '</span></div></div>'
def right(t): return '<div class="mrow"><div class="right">' + TICK + '<span class="pen">' + t + '</span></div></div>'
def q(t): return '<div class="qbox"><span class="tag small">Exam-style</span><span class="qtext">' + t + '</span></div>'
MH = '<div class="mid mr">Mistakes that cost marks</div>'

X = lambda t: t**3 - 6*t**2 + 9*t
V = lambda t: 3*t**2 - 12*t + 9

ID = "CAL07"
TITLE = "Motion: displacement, velocity and acceleration"
FOOTER = "Differential calculus"

SCENES = []
SCENES.append(dict(padtop=150, beats=[
    "A particle moves along a line. Its displacement is x equals t cubed, minus six t squared, plus nine t, in metres, after t seconds.",
    "How far does it travel in the first four seconds? Most students put in t equals four, get four metres, and move on.",
    "Wrong. The real answer is twelve metres. By the end of this video you'll know exactly where the other eight metres went."],
  label="The hook", layout="center", els=[
  (0, "up",  head("A particle moves along a line"), None, ""),
  (0, "pen", P("x = t³ − 6t² + 9t"), "x equals t cubed", ""),
  (1, "up",  '<div class="mid">How far does it travel in the first 4 seconds?</div>', "How far", ""),
  (1, "up",  '<div class="sm mr">' + strike("x(4) = 4 m") + '</div>', "get four metres", ""),
  (2, "stamp", tag("Answer: 12 m"), "twelve metres", ""),]))
SCENES.append(dict(padtop=130, beats=[
    "Three quantities describe motion in a straight line.",
    "Displacement, x, is the position relative to the origin. It has a sign: positive on one side of the origin, negative on the other.",
    "Velocity, v, is the rate of change of displacement. So v is the derivative of x with respect to t.",
    "Acceleration, a, is the rate of change of velocity. So a is the derivative of v, which is the second derivative of x.",
    "Differentiate to go down the chain. Displacement, then velocity, then acceleration. Metres, metres per second, metres per second squared."],
  label="The idea", layout="center", els=[
  (0, "up",  head("Motion in a straight line"), None, ""),
  (1, "pen", L(1, "x · displacement (m) · signed position"), "Displacement, x", ""),
  (2, "pen", L(2, "v = dx/dt · velocity (m/s)"), "Velocity, v", ""),
  (3, "pen", L(3, "a = dv/dt = d²x/dt² · acceleration (m/s²)"), "Acceleration, a", ""),
  (4, "up",  big("x → v → a"), "Differentiate to go down", ""),]))
SCENES.append(dict(padtop=90, beats=[
    "Exam questions use a few key phrases. Learn what each one means in symbols.",
    "Initially means t equals zero.",
    "At rest means the velocity is zero. Not the acceleration, the velocity.",
    "And the sign of v gives the direction. Positive v means moving in the positive direction, usually to the right. Negative v means moving to the left."],
  label="Key phrases", layout="cards", els=[
  (0, "up",  '<div class="mid">Key phrases in symbols</div>', None, ""),
  (1, "card", card("t = 0", "initially"), None, ""),
  (2, "card", card("v = 0", "at rest", "pn"), None, ""),
  (3, "card", card("v &gt; 0 · v &lt; 0", "moving right · moving left", "mr"), None, ""),]))
SCENES.append(dict(padtop=110, beats=[
    "Example one. x equals t squared, minus four t, plus three. Describe the motion.",
    "Initially, put in t equals zero. x is three, so it starts three metres to the right of the origin.",
    "Velocity is the derivative, two t minus four. At t equals zero that's negative four, so it starts moving left at four metres per second.",
    "At rest when two t minus four equals zero, so t equals two. Then x is four, minus eight, plus three, which is negative one. It stops one metre to the left of the origin, then turns around.",
    "And the acceleration is the derivative of two t minus four, which is two metres per second squared, the whole time."],
  label="Example 1", els=[
  (0, "up",  head("Example 1"), None, ""),
  (0, "pen", P("x = t² − 4t + 3"), "t squared, minus four t", ""),
  (1, "pen", L(1, "x(0) = 3 m"), "x is three", ""),
  (2, "pen", L(2, "v = 2t − 4 · v(0) = −4 m/s (moving left)"), "two t minus four", ""),
  (3, "pen", L(3, "v = 0 ⇒ t = 2 · x(2) = 4 − 8 + 3 = −1 m"), "At rest when", ""),
  (4, "pen", L(4, "a = 2 m/s²"), "the acceleration", ""),
  (4, "up",  res("starts at 3, moves left, stops at −1, turns around"), "the whole time", ""),]))
SCENES.append(dict(padtop=110, beats=[
    "Now the particle from the start. x equals t cubed, minus six t squared, plus nine t.",
    "Velocity first. v equals three t squared, minus twelve t, plus nine.",
    "When is it at rest? Set v equal to zero. Take out the three: three, times t squared minus four t plus three. That factorises to three, times t minus one, times t minus three. So t equals one, or t equals three.",
    "Where is it then? At t equals one, x is one, minus six, plus nine, which is four. At t equals three, x is twenty seven, minus fifty four, plus twenty seven, which is zero. Back at the origin.",
    "And acceleration is six t minus twelve. That's negative six at t equals one, and positive six at t equals three."],
  label="Example 2", els=[
  (0, "up",  head("Example 2 · the opening particle"), None, ""),
  (0, "pen", P("x = t³ − 6t² + 9t"), "x equals t cubed", ""),
  (1, "pen", L(1, "v = 3t² − 12t + 9"), "Velocity first", ""),
  (2, "pen", L(2, "v = 3(t² − 4t + 3) = 3(t − 1)(t − 3) = 0"), "That factorises", ""),
  (2, "pen", L(3, hl("t = 1 s or t = 3 s")), "So t equals one", ""),
  (3, "pen", L(4, "x(1) = 1 − 6 + 9 = 4 · x(3) = 27 − 54 + 27 = 0"), "Where is it then", ""),
  (4, "pen", L(5, "a = 6t − 12 · a(1) = −6 m/s² · a(3) = 6 m/s²"), "acceleration is six t", ""),]))
SCENES.append(dict(padtop=90, beats=[
    "Now back to the opening question. How far does it travel in the first four seconds?",
    "Follow the particle. It starts at the origin, and moves right until it stops at t equals one, at x equals four. That's four metres.",
    "Then it turns around and moves left, back to the origin at t equals three. Another four metres.",
    "Then it turns again and moves right. At t equals four, x is sixty four, minus ninety six, plus thirty six, which is four. Four more metres.",
    "So the distance travelled is four plus four plus four, which is twelve metres. But the displacement after four seconds is only four metres, because it ended up four metres from where it started.",
    "That's the difference. Displacement is where you end up. Distance is how far you actually went. To find distance, always find where the particle stops and changes direction first."],
  label="Back to the hook", right=graph("g1", 600, 520, (0, 4.2), (-1, 6.5), [(X, "ink")], points=[(0, 0), (1, 4), (3, 0), (4, 4)], axis="t"), right_beat=1, right_at="Follow the particle", els=[
  (0, "up",  head("Back to the opening question"), None, ""),
  (1, "pen", L(1, "0 ≤ t ≤ 1: from x = 0 to x = 4 · 4 m"), "That's four metres", ""),
  (2, "pen", L(2, "1 ≤ t ≤ 3: from x = 4 to x = 0 · 4 m"), "Another four metres", ""),
  (3, "pen", L(3, "3 ≤ t ≤ 4: from x = 0 to x = 4 · 4 m"), "Four more metres", ""),
  (4, "stamp", ans("distance = 12 m"), "twelve metres", ""),
  (4, "up",  '<div class="sm">displacement = x(4) − x(0) = 4 m</div>', "But the displacement", ""),
  (5, "up",  '<div class="mono">Distance: find where it stops first</div>', "always find where", ""),]))
SCENES.append(dict(padtop=110, beats=[
    "Motion graphs show the same story.",
    "On a displacement time graph, the gradient is the velocity. Where the graph has a stationary point, with a horizontal tangent, the velocity is zero, so the particle is at rest.",
    "Here's the velocity time graph for our particle. It's above the axis before t equals one, so the particle moves right.",
    "Between t equals one and three, the graph is below the axis, so the particle moves left. After three, it's above again.",
    "And the gradient of the velocity time graph is the acceleration."],
  label="Motion graphs", right=graph("g2", 600, 520, (0, 4.2), (-4, 12), [(V, "blue")], points=[(1, 0), (3, 0)], shade=[(1, 3)], labels=[(1, "1"), (3, "3")], axis="t"), right_beat=2, right_at="velocity time graph", els=[
  (0, "up",  head("Motion graphs"), None, ""),
  (1, "pen", L(1, "x–t graph: gradient = v"), "the gradient is the velocity", ""),
  (1, "pen", L(2, "stationary point on x–t ⇒ v = 0 ⇒ at rest"), "stationary point", ""),
  (2, "pen", L(3, "v–t above the axis ⇒ moving right"), "above the axis", ""),
  (3, "pen", L(4, "v–t below the axis ⇒ moving left"), "below the axis", ""),
  (4, "pen", L(5, "v–t graph: gradient = a"), "the acceleration", ""),]))
SCENES.append(dict(padtop=120, beats=[
    "Now, the mistakes that cost marks.",
    "Mistake one. Finding when the particle is at rest by setting the acceleration to zero.",
    "At rest means not moving, so the velocity is zero. The acceleration can be anything. In our example, at t equals one the particle is at rest, but the acceleration is negative six.",
    "Mistake two. Saying a negative velocity means the particle is slowing down.",
    "Negative velocity just means it's moving left. It's slowing down when velocity and acceleration have opposite signs, and speeding up when they have the same sign."],
  label="Mistakes that cost marks", layout="mistakes", els=[
  (0, "up",  MH, None, ""),
  (1, "up",  '<div class="mono gap">Mistake 1 · at rest</div>', None, ""),
  (1, "pen", wrong("at rest ⇒ a = 0"), "setting the acceleration", ""),
  (2, "pen", right("at rest ⇒ v = 0"), "the velocity is zero", ""),
  (3, "up",  '<div class="mono gap">Mistake 2 · negative velocity</div>', None, ""),
  (3, "pen", wrong("v &lt; 0 ⇒ slowing down"), "Saying a negative velocity", ""),
  (4, "pen", right("v &lt; 0 ⇒ moving left"), "moving left", ""),
  (4, "up",  '<div class="sm">v, a opposite signs ⇒ slowing down · same sign ⇒ speeding up</div>', "opposite signs", ""),]))
SCENES.append(dict(padtop=0, beats=[
    "Here's an exam style question to finish. A particle has displacement x equals two t cubed, minus nine t squared, plus twelve t, minus four, in metres, for t greater than or equal to zero. Find when it's at rest, and the distance it travels in the first two seconds.",
    "Pause the video and have a go first.",
    "Welcome back. Velocity first. v equals six t squared, minus eighteen t, plus twelve.",
    "Set v equal to zero. Take out six: six, times t minus one, times t minus two. So it's at rest at t equals one and t equals two.",
    "Now the positions. At t equals zero, x is negative four. At t equals one, x is two, minus nine, plus twelve, minus four, which is one. At t equals two, x is sixteen, minus thirty six, plus twenty four, minus four, which is zero.",
    "So it moves from negative four to one, that's five metres. Then back from one to zero, that's one metre.",
    "The distance travelled in the first two seconds is five plus one, which is six metres."],
  label="Exam-style question", pause=1, els=[
  (0, "up",  q("x = 2t³ − 9t² + 12t − 4, t ≥ 0. When is the particle at rest? How far does it travel in the first 2 seconds?"), None, ""),
  (2, "pen", L(1, "v = 6t² − 18t + 12", "wl s"), "Velocity first", ""),
  (3, "pen", L(2, "v = 6(t² − 3t + 2) = 6(t − 1)(t − 2) = 0 ⇒ " + hl("t = 1 s, t = 2 s"), "wl s"), "Set v equal to zero", ""),
  (4, "pen", L(3, "x(0) = −4 · x(1) = 1 · x(2) = 0", "wl s"), "Now the positions", ""),
  (5, "pen", L(4, "−4 → 1: 5 m · 1 → 0: 1 m", "wl s"), "five metres", ""),
  (6, "stamp", ans("distance = 6 m"), "six metres", ""),]))
SCENES.append(dict(padtop=150, beats=[
    "So, to sum up motion. Differentiate displacement to get velocity, and velocity to get acceleration. At rest means v equals zero. And for distance, always find where the particle stops and changes direction first.",
    "Next in the playlist is small changes, where the derivative helps you estimate how much a quantity changes.",
    "And if you want more practice questions like these, the Show Your Working study guide for your course is linked below. See you in the next one."],
  label="Summary", layout="center", els=[
  (0, "up",  big("x → v → a"), None, ""),
  (0, "up",  '<div class="srow"><span class="eq">v = dx/dt · a = dv/dt</span><span class="sm">differentiate</span></div>', "Differentiate displacement", ""),
  (0, "up",  '<div class="srow"><span class="eq pn">v = 0</span><span class="sm">at rest</span></div>', "At rest means", ""),
  (0, "up",  '<div class="srow"><span class="eq mr">distance</span><span class="sm">find where it stops first</span></div>', "for distance", ""),
  (1, "stamp", tag("Next up · Small changes: the increments formula →"), None, ""),]))

# --- packaging -------------------------------------------------------------
YT = dict(
    title="Motion Calculus: Distance vs Displacement (12 m, Not 4 m)",
    hook="How to find velocity and acceleration from displacement using derivatives, find when a particle is at rest, which way it's moving, and the difference between distance travelled and displacement. Includes motion graphs and an exam-style question.",
    chapters=["The exam question", "Displacement, velocity and acceleration", "Key phrases: initially, at rest, direction",
              "Example 1: describing the motion", "Example 2: when is it at rest?",
              "Distance vs displacement", "Motion graphs", "Common mistakes that cost marks",
              "Exam-style question", "Summary"],
    covered=["Displacement, velocity and acceleration as derivatives: v = dx/dt and a = dv/dt",
             "What initially, at rest and the sign of velocity mean",
             "Finding when a particle is at rest and where it is then",
             "Distance travelled vs displacement",
             "Reading displacement-time and velocity-time graphs",
             "Speeding up vs slowing down, and the mistakes that lose marks"],
    assumes="differentiating polynomials with the power rule",
    problems=[(3, "x = t² − 4t + 3. Describe the motion of the particle."),
              (4, "x = t³ − 6t² + 9t. When is the particle at rest, and where is it then?"),
              (5, "x = t³ − 6t² + 9t. How far does the particle travel in the first 4 seconds?"),
              (8, "x = 2t³ − 9t² + 12t − 4, t ≥ 0. When is the particle at rest? How far does it travel in the first 2 seconds?")],
    tags=["motion calculus", "displacement velocity acceleration", "kinematics calculus", "particle at rest",
          "distance vs displacement", "rates of change motion", "velocity derivative", "acceleration second derivative",
          "motion in a straight line", "motion graphs"],
    hashtags=["maths", "calculus", "kinematics"],
)
THUMB = dict(title_a="MOTION", title_b="CALCULUS", pen="x = t³ − 6t² + 9t",
             head="NOT <span class=\"strike\">4 m<b></b></span> <span class=\"hlwrap\">12 m<b></b></span>",
             stamp_big="v = 0", stamp_small="at rest")
# Shorts: hook + the scene that pays it off.
SHORTS = [dict(title="Distance vs displacement: the 8 metres most students miss", scenes=[0, 5],
               caption_hook="It travels 12 m, not 4 m. Here's why.")]
