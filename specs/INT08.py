"""Applications of integration: total change and motion (INT08)."""
import math, re
from lib import graph, TICK, CROSS, hl, strike, frac, num

ID = "INT08"
TITLE = "Applications of integration: total change and motion"
FOOTER = "Integral calculus"

SCENES = []
SCENES.append(dict(padtop=150, beats=[
    "Quick one. A particle has velocity t squared, minus four t, plus three, for t from zero to four.",
    "Students integrate once, get four thirds, and call it the distance. It looks right. It isn't. Four thirds is the displacement. The distance is four.",
    "The difference is one idea. And we'll use it on total change, motion, and finding position."],
  label="The hook", layout="center", els=[
  (0, "up",  '<div class="mono">Exam trap · displacement vs distance</div>', None, ""),
  (0, "pen", '<div class="pen huge">v = t² − 4t + 3 · 0 ≤ t ≤ 4</div>', "t squared, minus four t, plus three", ""),
  (1, "pen", '<div class="pen mr big2">' + strike('distance = 4/3') + '</div>', "call it the distance", ""),
  (1, "stamp", '<div class="tag">That\'s displacement.</div>', "Four thirds is the displacement", ""),
  (2, "up",  '<div class="big gap">' + hl('Displacement') + ' ≠ distance</div>', "The difference is one idea", ""),
  (2, "up",  '<div class="mono">Total change · motion · position</div>', "total change", ""),]))

SCENES.append(dict(padtop=100, beats=[
    "A rate tells you how fast something changes. Add up the rate over time, and you get the total change. That's integration.",
    "So the integral of velocity is the change in position, called displacement.",
    "And the integral of acceleration is the change in velocity.",
    "Position is displacement plus where you started. Distance is different. It ignores direction."],
  label="The idea", els=[
  (0, "up",  '<div class="mono">Rate → total: integrate</div>', None, ""),
  (0, "pen", '<div class="wl">' + num(1) + '<span class="pen">∫ rate dt = total change</span></div>', "total change", ""),
  (1, "pen", '<div class="wl">' + num(2) + '<span class="pen">∫ v dt = displacement</span></div>', "change in position", ""),
  (2, "pen", '<div class="wl">' + num(3) + '<span class="pen">∫ a dt = change in velocity</span></div>', "change in velocity", ""),
  (3, "pen", '<div class="wl">' + num(4) + '<span class="pen">s = s(0) + ∫ v dt</span></div>', "displacement plus where you started", ""),
  (3, "up",  '<div class="sm">distance ignores ' + hl('direction') + '</div>', "ignores direction", ""),]))

SCENES.append(dict(padtop=100, beats=[
    "Two quantities, two methods.",
    "Displacement is the definite integral of v from a to b. It's signed, so backwards motion counts negative.",
    "For distance, find where v is zero. Split the interval there, integrate each piece, and add the sizes, ignoring the signs.",
    "For total change of any rate, it's the same definite integral. Add the starting amount to get the final amount."],
  label="The rules", layout="center", els=[
  (0, "up",  '<div class="mono">Two methods</div>', None, ""),
  (1, "pen", '<div class="wl">' + num(1) + '<span class="pen">∫ₐᵇ v dt = displacement (signed)</span></div>', "definite integral of v from a to b", ""),
  (2, "pen", '<div class="wl">' + num(2) + '<span class="pen">distance: split at v = 0, add sizes</span></div>', "find where v is zero", ""),
  (3, "pen", '<div class="wl">' + num(3) + '<span class="pen">' + hl('final = start + ∫ rate dt') + '</span></div>', "Add the starting amount", ""),]))

SCENES.append(dict(padtop=60, beats=[
    "Example one. Water flows into a tank at twelve minus two t litres per minute. The tank starts with twenty litres. How much is in it after five minutes?",
    "The total change is the integral of the rate from zero to five.",
    "The antiderivative is twelve t, minus t squared. At five, that's sixty minus twenty five, which is thirty five.",
    "At zero it's zero, so the change is thirty five litres.",
    "Add the starting amount. Twenty plus thirty five is fifty five litres."],
  label="Example 1", els=[
  (0, "up",  '<div class="mono">Example 1 · total change</div>', None, ""),
  (0, "pen", '<div class="pen huge">R = 12 − 2t L/min · start 20 L</div>', "twelve minus two t litres per minute", ""),
  (1, "pen", '<div class="wl">' + num(1) + '<span class="pen">change = ∫₀⁵ (12 − 2t) dt</span></div>', "integral of the rate", ""),
  (2, "pen", '<div class="wl">' + num(2) + '<span class="pen">[12t − t²]₀⁵ = 60 − 25 = 35</span></div>', "twelve t, minus t squared", ""),
  (4, "up",  '<div class="res">' + TICK + '<span class="sm">20 + 35 = <b>55 litres</b></span></div>', "fifty five litres", ""),]))

SCENES.append(dict(padtop=60, beats=[
    "Example two. A particle has velocity t squared, minus six t, plus eight, for t from zero to five. Find the displacement and the distance.",
    "The antiderivative is t cubed over three, minus three t squared, plus eight t. Call it big F.",
    "Velocity is zero at t equals two and t equals four, since it factors as t minus two, times t minus four.",
    "F of zero is zero. F of two is twenty over three. F of four is sixteen over three. F of five is twenty over three.",
    "So the displacement is F of five, minus F of zero, which is twenty over three.",
    "For distance, add the sizes of the pieces. Twenty over three, plus four over three, plus four over three. That's twenty eight over three."],
  label="Example 2", els=[
  (0, "up",  '<div class="mono">Example 2 · displacement and distance</div>', None, ""),
  (0, "pen", '<div class="pen huge">v = t² − 6t + 8 · 0 ≤ t ≤ 5</div>', "velocity t squared, minus six t, plus eight", ""),
  (2, "pen", '<div class="wl">' + num(1) + '<span class="pen">v = (t − 2)(t − 4) = 0 ⇒ t = 2, 4</span></div>', "Velocity is zero at t equals two and t equals four", ""),
  (3, "pen", '<div class="wl">' + num(2) + '<span class="pen">F(0, 2, 4, 5) = 0, 20/3, 16/3, 20/3</span></div>', "F of zero is zero", ""),
  (4, "pen", '<div class="wl">' + num(3) + '<span class="pen">displacement = 20/3</span></div>', "the displacement is F of five", ""),
  (5, "up",  '<div class="res">' + TICK + '<span class="sm">distance = 20/3 + 4/3 + 4/3 = <b>28/3</b></span></div>', "twenty eight over three", ""),]))

SCENES.append(dict(padtop=60, beats=[
    "Example three. A particle has acceleration six t, minus four. At time zero its velocity is five and its position is two. Find its position at t equals two.",
    "Antidifferentiate the acceleration. v equals three t squared, minus four t, plus c. And v of zero is five, so c is five.",
    "Antidifferentiate again. s equals t cubed, minus two t squared, plus five t, plus d. And s of zero is two, so d is two.",
    "So s of t is t cubed, minus two t squared, plus five t, plus two.",
    "At t equals two, that's eight, minus eight, plus ten, plus two. The position is twelve."],
  label="Example 3", els=[
  (0, "up",  '<div class="mono">Example 3 · from acceleration</div>', None, ""),
  (0, "pen", '<div class="pen huge">a = 6t − 4 · v(0) = 5 · s(0) = 2</div>', "acceleration six t, minus four", ""),
  (1, "pen", '<div class="wl">' + num(1) + '<span class="pen">v = 3t² − 4t + 5</span></div>', "three t squared, minus four t, plus c", ""),
  (2, "pen", '<div class="wl">' + num(2) + '<span class="pen">s = t³ − 2t² + 5t + 2</span></div>', "t cubed, minus two t squared, plus five t, plus d", ""),
  (4, "up",  '<div class="res">' + TICK + '<span class="sm">s(2) = 8 − 8 + 10 + 2 = <b>12</b></span></div>', "The position is twelve", ""),]))

SCENES.append(dict(padtop=100, padtop_v=0, beats=[
    "Now back to the opening question. Velocity is t squared, minus four t, plus three, for t from zero to four.",
    "It factors as t minus one, times t minus three, so velocity is zero at t equals one and t equals three.",
    "The antiderivative F is t cubed over three, minus two t squared, plus three t. F of zero is zero, F of one is four thirds, F of three is zero, and F of four is four thirds.",
    "The three pieces each have size four thirds. The displacement is four thirds, but the distance is four."],
  label="Back to the hook", layout="center", els=[
  (0, "pen", '<div class="pen huge">v = t² − 4t + 3</div>', "t squared, minus four t, plus three", ""),
  (1, "pen", '<div class="wl">' + num(1) + '<span class="pen">v = 0 at t = 1 and t = 3</span></div>', "velocity is zero at t equals one and t equals three", ""),
  (2, "pen", '<div class="wl">' + num(2) + '<span class="pen">F(0, 1, 3, 4) = 0, 4/3, 0, 4/3</span></div>', "F of zero is zero", ""),
  (3, "up",  '<div class="res">' + TICK + '<span class="sm"><b>distance = 4</b> (displacement 4/3)</span></div>', "the distance is four", ""),]))

SCENES.append(dict(padtop=120, beats=[
    "Now, the mistakes that cost marks.",
    "Mistake one. Using the plain integral as the distance. Velocity changes sign, so the pieces cancel, and you get displacement.",
    "Split at every zero of velocity, and add the sizes of the pieces.",
    "Mistake two. Forgetting the starting position. Integrating velocity from zero to two gives ten, but that's the change in position.",
    "The position is the starting two, plus ten. That's twelve."],
  label="Mistakes that cost marks", layout="mistakes", els=[
  (0, "up",  '<div class="mid mr">Mistakes that cost marks</div>', None, ""),
  (1, "up",  '<div class="mono gap">Mistake 1 · distance vs displacement</div>', None, ""),
  (1, "pen", '<div class="mrow"><div class="wrong">' + CROSS + '<span class="pen">' + strike('distance = ∫ v dt = 4/3') + '</span></div></div>', "plain integral as the distance", ""),
  (2, "pen", '<div class="mrow"><div class="right">' + TICK + '<span class="pen">distance = 4/3 + 4/3 + 4/3 = 4</span></div></div>', "add the sizes of the pieces", ""),
  (3, "up",  '<div class="mono gap">Mistake 2 · the starting position</div>', None, ""),
  (3, "pen", '<div class="mrow"><div class="wrong">' + CROSS + '<span class="pen">' + strike('s(2) = ∫₀² v dt = 10') + '</span></div></div>', "gives ten", ""),
  (4, "pen", '<div class="mrow"><div class="right">' + TICK + '<span class="pen">s(2) = 2 + 10 = 12</span></div></div>', "That's twelve", ""),]))

SCENES.append(dict(padtop=0, beats=[
    "To finish, an exam style question. A particle has velocity t squared, minus five t, plus four metres per second, for t from zero to five. Find the total distance travelled.",
    "Pause the video and have a go first.",
    "Welcome back. Velocity is t minus one, times t minus four, so it's zero at t equals one and t equals four.",
    "The antiderivative is t cubed over three, minus five t squared over two, plus four t.",
    "F of zero is zero. F of one is eleven over six. F of four is minus eight over three. F of five is minus five over six.",
    "The pieces are eleven over six, then minus nine over two, then eleven over six. Adding the sizes, that's eleven over six, plus twenty seven over six, plus eleven over six.",
    "So the distance is forty nine over six metres."],
  label="Exam-style question", pause=1, els=[
  (0, "up",  '<div class="qbox"><span class="tag small">Exam-style</span><span class="qtext">v = t² − 5t + 4 m/s, 0 ≤ t ≤ 5. Find the total distance.</span></div>', None, ""),
  (2, "pen", '<div class="wl s">' + num(1) + '<span class="pen">v = (t − 1)(t − 4) = 0 ⇒ t = 1, 4</span></div>', "it's zero at t equals one and t equals four", ""),
  (3, "pen", '<div class="wl s">' + num(2) + '<span class="pen">F = t³/3 − 5t²/2 + 4t</span></div>', "t cubed over three, minus five t squared over two", ""),
  (4, "pen", '<div class="wl s">' + num(3) + '<span class="pen">F(0, 1, 4, 5) = 0, 11/6, −8/3, −5/6</span></div>', "F of zero is zero", ""),
  (5, "pen", '<div class="wl s">' + num(4) + '<span class="pen">pieces: 11/6, −9/2, 11/6</span></div>', "The pieces are eleven over six", ""),
  (6, "pen", '<div class="wl s">' + num(5) + '<span class="pen ans">' + hl('distance = 49/6 m') + '</span></div>', "forty nine over six metres", ""),]))

SCENES.append(dict(padtop=150, beats=[
    "So, applications of integration. The integral of a rate is the total change.",
    "Displacement is the integral of velocity. For distance, split where velocity is zero and add the sizes. Position needs the starting value.",
    "Next in the playlist is average value and integration by recognition.",
    "And if you want more practice questions like these, the Show Your Working study guide for your course is linked below. See you in the next one."],
  label="Summary", layout="center", els=[
  (0, "up",  '<div class="big">' + hl('integrate the rate') + '</div>', None, ""),
  (1, "up",  '<div class="srow"><span class="eq">∫ v dt</span><span class="sm">displacement</span></div>', "Displacement is the integral of velocity", ""),
  (1, "up",  '<div class="srow"><span class="eq pn">v = 0</span><span class="sm">split for distance</span></div>', "split where velocity is zero", ""),
  (1, "up",  '<div class="srow"><span class="eq mr">s(0)</span><span class="sm">add the start</span></div>', "Position needs the starting value", ""),
  (2, "stamp", '<div class="tag gap">Next up: Average value and recognition →</div>', None, ""),]))

# --- packaging -------------------------------------------------------------
YT = dict(
    title="Integration Applications: Displacement vs Distance",
    hook="How to use integration for total change and motion: displacement, distance travelled and position from velocity and acceleration. Why the plain integral of velocity is displacement, how to split at the zeros of velocity to find distance, and how to use starting values. Worked examples with water flowing into a tank, v = t^2 - 6t + 8 and finding position from acceleration, plus the exam trap with v = t^2 - 4t + 3.",
    chapters=["The displacement vs distance trap", "Rates and total change", "Two methods: displacement and distance",
              "Example 1: water in a tank", "Example 2: displacement and distance", "Example 3: position from acceleration",
              "Back to the hook: distance is 4", "Common mistakes that cost marks", "Exam-style total distance", "Summary"],
    covered=["Total change as the integral of a rate",
             "Displacement as the integral of velocity",
             "Distance travelled by splitting at zeros of velocity",
             "Velocity and position from acceleration",
             "Using starting values to find constants",
             "Final amount as start plus total change",
             "Why the plain integral can cancel"],
    assumes="antidifferentiation, definite integrals and the link between displacement, velocity and acceleration",
    problems=[(0, "Find the displacement and the distance for v = t² − 4t + 3 from t = 0 to t = 4."),
              (3, "Water flows into a tank at 12 − 2t litres per minute. It starts with 20 litres. Find the volume after 5 minutes."),
              (4, "A particle has velocity v = t² − 6t + 8 for 0 ≤ t ≤ 5. Find the displacement and the distance."),
              (5, "A particle has acceleration 6t − 4, v(0) = 5 and s(0) = 2. Find s(2)."),
              (8, "A particle has velocity v = t² − 5t + 4 for 0 ≤ t ≤ 5. Find the total distance.")],
    tags=["displacement vs distance", "integration applications", "distance travelled calculus", "velocity integral", "position from acceleration",
          "total change integral", "rate of change integration", "maths methods calculus", "definite integral motion", "particle motion calculus"],
    hashtags=["maths", "calculus", "integration"],
)
THUMB = dict(title_a="DISPLACEMENT", title_b="≠ DISTANCE", pen="v = t² − 4t + 3",
             head="SPLIT AT <span class=\"hlwrap\">v = 0<b></b></span>",
             stamp_big="4", stamp_small="not 4/3")
SHORTS = [dict(title="Distance isn't the integral of velocity", scenes=[0, 6],
               caption_hook="The integral gave 4/3. The distance is 4.")]
