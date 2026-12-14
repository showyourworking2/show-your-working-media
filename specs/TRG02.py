"""The unit circle and exact values (TRG02)."""
import math
from lib import TICK, CROSS, hl, strike, frac, num, table, unit_circle

ID = "TRG02"
TITLE = "The unit circle and exact values"
FOOTER = "Trig functions"

PI = math.pi
SCENES = []
SCENES.append(dict(padtop=150, beats=["Find the exact value of cos of five pi on four. No calculator.", "The calculator would say negative zero point seven zero seven one. But the exam wants an exact value, and that's where a lot of students get stuck.", "You don't need to memorise a giant table. You need one circle, two triangles and four letters. By the end of this video, you'll do this in three steps."],
  label="The hook", layout="center", els=[
  (0, "up",  '<div class="mono">Exam favourite · exact values</div>', None, ""),
  (0, "pen", '<div class="pen huge">cos ' + frac('5π', '4') + ' = ?</div>', "cos of five pi on four", ""),
  (0, "stamp", '<div class="tag">No calculator.</div>', "No calculator", ""),
  (1, "up",  '<div class="sm mr gap">' + strike('−0.7071…') + ' &nbsp;exact value wanted</div>', "negative zero point", ""),
  (2, "up",  '<div class="big gap">' + hl('1 circle · 2 triangles · 4 letters') + '</div>', "one circle", ""),]))
SCENES.append(dict(padtop=60, beats=["Here's the idea. Draw a circle with radius one, centred at the origin. That's the unit circle.", "Measure an angle theta anticlockwise from the positive x axis, and mark where it hits the circle.", "The x coordinate of that point is cos theta. The y coordinate is sin theta.", "And tan theta is sin over cos, which is y over x. That's the gradient of the radius.", "So every trig value is just a coordinate. That's why signs change around the circle: x and y are negative on some sides."],
  label="The unit circle", right=unit_circle("g1", 600, 560, 0.9, pt_lab="(cos θ, sin θ)"), right_beat=1, right_at="mark where it hits", els=[
  (0, "up",  '<div class="mono">The unit circle · radius 1</div>', None, ""),
  (1, "up",  '<div class="sm">Angle θ anticlockwise from the positive x axis</div>', "Measure an angle", ""),
  (2, "pen", '<div class="pen big2">x = cos θ</div>', "The x coordinate", ""),
  (2, "pen", '<div class="pen big2">y = sin θ</div>', "The y coordinate", ""),
  (3, "pen", '<div class="pen big2">tan θ = ' + frac('sin θ', 'cos θ') + ' = ' + frac('y', 'x') + '</div>', "tan theta is sin over cos", ""),
  (4, "up",  '<div class="big gap">' + hl('trig value = coordinate') + '</div>', "every trig value", ""),]))
SCENES.append(dict(padtop=80, beats=["Now the exact values. They all come from two triangles: half a square, and half an equilateral triangle. That gives the angles pi on six, pi on four and pi on three.", "Here's the trick for sine. Go zero, pi on six, pi on four, pi on three, pi on two, and write root zero, root one, root two, root three, root four, all over two.", "That simplifies to zero, a half, root two on two, root three on two, and one.", "Cos is the same list, backwards. One, root three on two, root two on two, a half, zero.", "And tan is sin over cos: zero, one on root three, one, root three, and undefined at pi on two."],
  label="Exact values", layout="center", els=[
  (0, "up",  '<div class="mono">Exact values · from two triangles</div>', None, ""),
  (1, "up",  '<div class="sm">sin: ' + frac('√0', '2') + ', ' + frac('√1', '2') + ', ' + frac('√2', '2') + ', ' + frac('√3', '2') + ', ' + frac('√4', '2') + '</div>', "write root zero", ""),
  (2, "up",  '<div class="gap">' + table([["θ", "0", "π/6", "π/4", "π/3", "π/2"],
                                       ["sin", "0", "1/2", "√2/2", "√3/2", "1"],
                                       ["cos", "1", "√3/2", "√2/2", "1/2", "0"],
                                       ["tan", "0", "1/√3", "1", "√3", "undef."]]) + '</div>', "That simplifies", ""),
  (3, "up",  '<div class="sm gap">cos = the sin row backwards</div>', "Cos is the same list", ""),
  (4, "up",  '<div class="sm">tan = sin ÷ cos</div>', "tan is sin over cos", ""),]))
SCENES.append(dict(padtop=60, beats=["Now the four letters. The axes split the circle into four quadrants, and the signs follow the coordinates.", "In the first quadrant, x and y are both positive, so All three ratios are positive.", "In the second quadrant, only y is positive, so only Sine is positive.", "In the third, x and y are both negative, so sin over cos is positive. Only Tan.", "And in the fourth, only x is positive, so only Cos. All, Sine, Tan, Cos. A S T C, going anticlockwise from the first quadrant.", "The other piece is the reference angle: the acute angle between the radius and the x axis. It tells you which exact value to use. The letters tell you the sign."],
  label="ASTC and reference angles", right=unit_circle("g2", 600, 560, None, quads=True), right_beat=1, right_at="first quadrant", els=[
  (0, "up",  '<div class="mono">Signs · four quadrants</div>', None, ""),
  (1, "pen", '<div class="wl">' + num(1) + '<span class="pen"><b>A</b>ll positive · Q1</span></div>', "All three", ""),
  (2, "pen", '<div class="wl">' + num(2) + '<span class="pen"><b>S</b>in positive · Q2</span></div>', "only Sine", ""),
  (3, "pen", '<div class="wl">' + num(3) + '<span class="pen"><b>T</b>an positive · Q3</span></div>', "Only Tan", ""),
  (4, "pen", '<div class="wl">' + num(4) + '<span class="pen"><b>C</b>os positive · Q4</span></div>', "only Cos", ""),
  (5, "up",  '<div class="sm gap">' + hl('reference angle') + ' → the value. ASTC → the sign.</div>', "reference angle", ""),]))
SCENES.append(dict(padtop=110, beats=["Example one. Find the exact value of sin of five pi on six.", "Step one: where is it? Five pi on six is pi minus pi on six. That's just short of a half turn, so it's in the second quadrant.", "Step two: the reference angle is pi on six.", "Step three: the sign. Second quadrant, Sine is positive.", "So sin of five pi on six equals plus sin of pi on six, which is a half."],
  label="Example 1", right=unit_circle("g3", 600, 540, 5 * PI / 6, th_lab="5π/6", proj=True, ref=True), right_beat=1, right_at="second quadrant", els=[
  (0, "up",  '<div class="mono">Example 1 · three steps</div>', None, ""),
  (0, "pen", '<div class="pen huge">sin ' + frac('5π', '6') + '</div>', "sin of five pi on six", ""),
  (1, "pen", '<div class="wl">' + num(1) + '<span class="pen">' + frac('5π', '6') + ' = π − ' + frac('π', '6') + ' → Q2</span></div>', "pi minus pi on six", ""),
  (2, "pen", '<div class="wl">' + num(2) + '<span class="pen">reference angle ' + frac('π', '6') + '</span></div>', "reference angle", ""),
  (3, "pen", '<div class="wl">' + num(3) + '<span class="pen">Q2: sin positive</span></div>', "Sine is positive", ""),
  (4, "stamp", '<div class="answer">' + hl('sin ' + frac('5π', '6') + ' = ' + frac('1', '2')) + '</div>', "which is a half", ""),]))
SCENES.append(dict(padtop=110, beats=["Example two. Find the exact value of tan of five pi on three.", "Where is it? Five pi on three is two pi minus pi on three. Just short of a full turn, so it's in the fourth quadrant.", "The reference angle is pi on three, and tan of pi on three is root three.", "Fourth quadrant: only Cos is positive, so tan is negative.", "So tan of five pi on three is negative root three."],
  label="Example 2", right=unit_circle("g4", 600, 540, 5 * PI / 3, th_lab="5π/3", proj=True, ref=True), right_beat=1, right_at="fourth quadrant", els=[
  (0, "up",  '<div class="mono">Example 2</div>', None, ""),
  (0, "pen", '<div class="pen huge">tan ' + frac('5π', '3') + '</div>', "tan of five pi on three", ""),
  (1, "pen", '<div class="wl">' + num(1) + '<span class="pen">' + frac('5π', '3') + ' = 2π − ' + frac('π', '3') + ' → Q4</span></div>', "two pi minus", ""),
  (2, "pen", '<div class="wl">' + num(2) + '<span class="pen">ref. angle ' + frac('π', '3') + ' → tan ' + frac('π', '3') + ' = √3</span></div>', "tan of pi on three", ""),
  (3, "pen", '<div class="wl">' + num(3) + '<span class="pen">Q4: tan negative</span></div>', "tan is negative", ""),
  (4, "stamp", '<div class="answer">' + hl('tan ' + frac('5π', '3') + ' = −√3') + '</div>', "negative root three", ""),]))
SCENES.append(dict(padtop=110, beats=["Now back to the opening question. Cos of five pi on four.", "Where is it? Five pi on four is pi plus pi on four. Just past a half turn, so it's in the third quadrant.", "The reference angle is pi on four, and cos of pi on four is root two on two.", "Third quadrant: only Tan is positive, so cos is negative.", "So cos of five pi on four is negative root two on two. And negative root two on two is about negative zero point seven zero seven one, which matches the calculator."],
  label="Back to the hook", right=unit_circle("g5", 600, 540, 5 * PI / 4, th_lab="5π/4", proj=True, ref=True), right_beat=1, right_at="third quadrant", els=[
  (0, "up",  '<div class="mono">Back to the opening question</div>', None, ""),
  (0, "pen", '<div class="pen huge">cos ' + frac('5π', '4') + '</div>', "Cos of five pi on four", ""),
  (1, "pen", '<div class="wl">' + num(1) + '<span class="pen">' + frac('5π', '4') + ' = π + ' + frac('π', '4') + ' → Q3</span></div>', "pi plus pi on four", ""),
  (2, "pen", '<div class="wl">' + num(2) + '<span class="pen">ref. angle ' + frac('π', '4') + ' → cos ' + frac('π', '4') + ' = ' + frac('√2', '2') + '</span></div>', "cos of pi on four", ""),
  (3, "pen", '<div class="wl">' + num(3) + '<span class="pen">Q3: cos negative</span></div>', "cos is negative", ""),
  (4, "stamp", '<div class="answer">' + hl('cos ' + frac('5π', '4') + ' = −' + frac('√2', '2')) + '</div>', "So cos of five pi on four is negative", ""),
  (4, "up",  '<div class="res">' + TICK + '<span class="sm">−√2/2 ≈ −0.7071 ✓ matches the calculator</span></div>', "which matches", ""),]))
SCENES.append(dict(padtop=100, beats=["Now, the mistakes that cost marks.", "Mistake one. Getting the right number with the wrong sign. Writing cos of two pi on three equals a half.", "Two pi on three is in the second quadrant, where only sine is positive. So cos of two pi on three is negative a half.", "Mistake two. Mixing up the values. Writing sin of pi on three equals a half.", "Sine gets bigger as the angle goes from zero up to pi on two. Pi on three is the bigger angle, so it gets the bigger value. Sin of pi on three is root three on two. Sin of pi on six is the half."],
  label="Mistakes that cost marks", layout="mistakes", els=[
  (0, "up",  '<div class="mid mr">Mistakes that cost marks</div>', None, ""),
  (1, "up",  '<div class="mono gap">Mistake 1 · the sign</div>', None, ""),
  (1, "pen", '<div class="mrow"><div class="wrong">' + CROSS + '<span class="pen">' + strike('cos(2π/3) = 1/2') + '</span></div></div>', "Writing cos", ""),
  (2, "pen", '<div class="mrow"><div class="right">' + TICK + '<span class="pen">Q2 ⇒ cos(2π/3) = −1/2</span></div></div>', "So cos of two pi", ""),
  (3, "up",  '<div class="mono gap">Mistake 2 · mixing up values</div>', None, ""),
  (3, "pen", '<div class="mrow"><div class="wrong">' + CROSS + '<span class="pen">' + strike('sin(π/3) = 1/2') + '</span></div></div>', "Writing sin", ""),
  (4, "pen", '<div class="mrow"><div class="right">' + TICK + '<span class="pen">sin(π/3) = √3/2</span></div></div>', "Sin of pi on three is root", ""),]))
SCENES.append(dict(padtop=0, beats=["Here's an exam style question to finish. Find the exact value of sin of seven pi on six, plus cos of eleven pi on six.", "Pause the video and have a go first.", "Welcome back. Take them one at a time. Seven pi on six is pi plus pi on six, so it's in the third quadrant, where sine is negative.", "So sin of seven pi on six is negative sin of pi on six, which is negative a half.", "Eleven pi on six is two pi minus pi on six. That's the fourth quadrant, where cos is positive.", "So cos of eleven pi on six is cos of pi on six, which is root three on two.", "Add them. Negative a half plus root three on two is root three minus one, all over two.", "Quick check. Root three is about one point seven three, so the answer is about zero point three seven. A calculator in radian mode gives the same."],
  label="Exam-style question", right=unit_circle("g6", 480, 440, 7 * PI / 6, th_lab="7π/6", proj=True, ref=True), right_beat=2, right_at="third quadrant", pause=1, els=[
  (0, "up",  '<div class="qbox"><span class="tag small">Exam-style</span><span class="qtext">Find the exact value of sin(7π/6) + cos(11π/6).</span></div>', None, ""),
  (2, "pen", '<div class="wl s">' + num(1) + '<span class="pen">' + frac('7π', '6') + ' = π + ' + frac('π', '6') + ' → Q3, sin negative</span></div>', "Seven pi on six is", ""),
  (3, "pen", '<div class="wl s">' + num(2) + '<span class="pen">sin ' + frac('7π', '6') + ' = −' + frac('1', '2') + '</span></div>', "negative a half", ""),
  (4, "pen", '<div class="wl s">' + num(3) + '<span class="pen">' + frac('11π', '6') + ' = 2π − ' + frac('π', '6') + ' → Q4, cos positive</span></div>', "Eleven pi on six", ""),
  (5, "pen", '<div class="wl s">' + num(4) + '<span class="pen">cos ' + frac('11π', '6') + ' = ' + frac('√3', '2') + '</span></div>', "root three on two", ""),
  (6, "pen", '<div class="wl s">' + num(5) + '<span class="pen">−' + frac('1', '2') + ' + ' + frac('√3', '2') + ' =</span><span class="pen ans">' + hl(frac('√3 − 1', '2')) + '</span></div>', "Add them", ""),
  (7, "up",  '<div class="res s">' + TICK + '<span class="sm">≈ 0.37, same as the calculator (radian mode)</span></div>', "Quick check", ""),]))
SCENES.append(dict(padtop=150, beats=["So, in one line. On the unit circle, cos is the x coordinate and sin is the y coordinate. Find the quadrant, find the reference angle, then use A S T C for the sign.", "Next in the playlist is graphing sin, cos and tan, where you'll watch these coordinates turn into waves.", "And if you want more practice questions like these, the Show Your Working study guide for your course is linked below. See you in the next one."],
  label="Summary", layout="center", els=[
  (0, "up",  '<div class="big">' + hl('(cos θ, sin θ)') + '</div>', None, ""),
  (0, "up",  '<div class="srow"><span class="eq">1</span><span class="sm">find the quadrant</span></div>', "Find the quadrant", ""),
  (0, "up",  '<div class="srow"><span class="eq pn">2</span><span class="sm">reference angle → exact value</span></div>', "find the reference angle", ""),
  (0, "up",  '<div class="srow"><span class="eq mr">3</span><span class="sm">ASTC → the sign</span></div>', "use A S T C", ""),
  (1, "stamp", '<div class="tag gap">Next up: Graphing sin, cos and tan →</div>', None, ""),]))

# --- packaging -------------------------------------------------------------
YT = dict(
    title="The Unit Circle and Exact Values: ASTC in 3 Steps",
    hook="How to use the unit circle to find exact values of sin, cos and tan for multiples of π/6, π/4 and π/3 (where defined), using reference angles and the ASTC rule. Exact value table, worked examples and an exam-style question.",
    chapters=["The exam question", "The unit circle", "Exact values table", "ASTC and reference angles",
              "Example 1: sin 5π/6", "Example 2: tan 5π/3", "Back to the opening question: cos 5π/4",
              "Common mistakes that cost marks", "Exam-style question", "Summary"],
    covered=["Why cos θ and sin θ are the coordinates of a point on the unit circle",
             "Exact values for 0, π/6, π/4, π/3 and π/2",
             "The ASTC rule for the sign in each quadrant",
             "Reference angles for multiples of π/6, π/4 and π/3",
             "The sign and value mix-ups that lose marks"],
    assumes="radians",
    problems=[(4, "Find the exact value of sin(5π/6)."), (5, "Find the exact value of tan(5π/3)."),
              (6, "Find the exact value of cos(5π/4)."), (8, "Find the exact value of sin(7π/6) + cos(11π/6).")],
    tags=["unit circle", "exact values", "exact trig values", "ASTC", "all stations to central", "reference angle",
          "unit circle radians", "exact values table", "trig exact values"],
    hashtags=["maths", "unitcircle", "trigonometry"],
)
THUMB = dict(title_a="UNIT", title_b="CIRCLE", pen="cos 5π/4 = ?",
             head="NO<br>CALCULATOR <span class=\"hlwrap\">NEEDED.<b></b></span>",
             stamp_big="ASTC", stamp_small="3 steps")
SHORTS = [dict(title="cos 5π/4 without a calculator", scenes=[0, 6], caption_hook="Exact value of cos 5π/4? Three steps.")]
