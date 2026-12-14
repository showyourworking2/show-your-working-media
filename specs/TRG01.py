"""Radians, arc length and sector area (TRG01)."""
import math
from lib import graph, TICK, CROSS, hl, strike, frac, num, sector

ID = "TRG01"
TITLE = "Radians, arc length and sector area"
FOOTER = "Trig functions"

PI = math.pi
SCENES = []
SCENES.append(dict(padtop=150, beats=["A sector has radius six centimetres and an angle of forty degrees. Find the arc length.", "Arc length is r theta, so six times forty is two hundred and forty centimetres. Right?", "Wrong. The whole circle is only about thirty eight centimetres around. The formula only works in radians, and by the end of this video you'll never fall for this again."],
  label="The hook", layout="center", els=[
  (0, "up",  '<div class="mono">Exam favourite · arc length</div>', None, ""),
  (0, "up",  '<div class="mid">Radius 6 cm, angle 40°. Find the arc length.</div>', "Find the arc length", ""),
  (1, "pen", '<div class="pen huge mr">' + strike('l = 6 × 40 = 240 cm') + '</div>', "six times forty", ""),
  (2, "stamp", '<div class="tag">Whole circle ≈ 38 cm!</div>', "only about thirty eight", ""),
  (2, "up",  '<div class="big gap">' + hl('Use radians.') + '</div>', "only works in radians", ""),]))
SCENES.append(dict(padtop=40, beats=["So what is a radian? Take a circle, and take its radius.", "Now bend that radius around the edge of the circle. The angle it makes at the centre is one radian.", "How many radians fit in a whole turn? The distance around the circle is two pi r, so the radius fits around two pi times. A full turn is two pi radians.", "A full turn is also three hundred and sixty degrees. So two pi radians is three sixty degrees, and halving both, pi radians is one hundred and eighty degrees. That's the one fact you need to remember."],
  label="The idea", right=sector("g1", 560, 520, 1.0, r_lab="r", th_lab="1 rad", arc_lab="arc = r"), right_beat=1, right_at="bend that radius", els=[
  (0, "up",  '<div class="mono">What is a radian?</div>', None, ""),
  (1, "pen", '<div class="pen big2">arc = radius ⇒ angle = 1 radian</div>', "The angle it makes", ""),
  (2, "up",  '<div class="sm gap">Circumference = 2πr = the radius 2π times</div>', "two pi r", ""),
  (2, "pen", '<div class="pen big2">full turn = 2π rad</div>', "A full turn is two pi", ""),
  (3, "pen", '<div class="pen big2">2π rad = 360°</div>', "So two pi radians", ""),
  (3, "up",  '<div class="big gap">' + hl('π rad = 180°') + '</div>', "halving both", ""),]))
SCENES.append(dict(padtop=120, beats=["To convert, use pi radians equals one eighty degrees.", "Degrees to radians: multiply by pi over one eighty. So sixty degrees is sixty pi over one eighty, which simplifies to pi on three.", "Radians to degrees: multiply by one eighty over pi. So three pi on four is three times one eighty, over four, which is one hundred and thirty five degrees.", "And one radian on its own is one eighty over pi, which is about fifty seven point three degrees. A bit less than sixty."],
  label="Converting", layout="center", els=[
  (0, "up",  '<div class="mono">Converting · π rad = 180°</div>', None, ""),
  (1, "up",  '<div class="sm">Degrees → radians: × ' + frac('π', '180') + '</div>', "Degrees to radians", ""),
  (1, "pen", '<div class="pen big2">60° = 60 × ' + frac('π', '180') + ' = ' + hl(frac('π', '3')) + '</div>', "So sixty degrees", ""),
  (2, "up",  '<div class="sm gap">Radians → degrees: × ' + frac('180', 'π') + '</div>', "Radians to degrees", ""),
  (2, "pen", '<div class="pen big2">' + frac('3π', '4') + ' = ' + frac('3 × 180°', '4') + ' = ' + hl('135°') + '</div>', "So three pi on four", ""),
  (3, "up",  '<div class="res">' + TICK + '<span class="sm">1 rad = ' + frac('180°', 'π') + ' ≈ 57.3°</span></div>', "one radian on its own", ""),]))
SCENES.append(dict(padtop=60, beats=["Now the formulas. All of them need the angle in radians.", "Arc length. The arc is a fraction of the whole circumference: theta over two pi, times two pi r. The two pis cancel, and you're left with l equals r theta.", "Sector area. Same fraction, times the whole area, pi r squared. That gives A equals a half r squared theta.", "And a minor segment is the bit between the arc and the chord. It's the sector minus the triangle, and the triangle's area is a half r squared sine theta.", "So the segment area is a half r squared, times theta minus sine theta."],
  label="The formulas", right=sector("g2", 560, 520, 1.25, r_lab="r", th_lab="θ", arc_lab="l", chord=True), right_beat=1, right_at="Arc length", els=[
  (0, "up",  '<div class="mono">θ in radians</div>', None, ""),
  (1, "pen", '<div class="wl">' + num(1) + '<span class="pen">l = ' + frac('θ', '2π') + ' × 2πr = ' + hl('rθ') + '</span></div>', "The two pis cancel", ""),
  (2, "pen", '<div class="wl">' + num(2) + '<span class="pen">A = ' + frac('θ', '2π') + ' × πr² = ' + hl('½r²θ') + '</span></div>', "That gives", ""),
  (3, "pen", '<div class="wl">' + num(3) + '<span class="pen">segment = ½r²θ − ½r² sin θ</span></div>', "sector minus the triangle", ""),
  (4, "pen", '<div class="wl">' + num(4) + '<span class="pen">segment = ' + hl('½r²(θ − sin θ)') + '</span></div>', None, ""),]))
SCENES.append(dict(padtop=110, beats=["Example one. A sector has radius five centimetres and an angle of one point two radians. Find the arc length and the area.", "The angle is already in radians, so go straight in. l equals r theta, which is five times one point two. That's six centimetres.", "Area is a half r squared theta. A half, times twenty five, times one point two. That's fifteen square centimetres.", "Quick sense check. An arc of six on a radius of five is a bit more than one radius around the edge, and one point two radians is a bit more than one radian. It fits."],
  label="Example 1", right=sector("g3", 560, 500, 1.2, r_lab="5", th_lab="1.2", arc_lab="6"), right_beat=1, right_at="l equals r theta", els=[
  (0, "up",  '<div class="mono">Example 1 · arc and area</div>', None, ""),
  (0, "pen", '<div class="pen big2">r = 5 cm,&nbsp; θ = 1.2</div>', "radius five", ""),
  (1, "pen", '<div class="wl">' + num(1) + '<span class="pen">l = 5 × 1.2 = ' + hl('6 cm') + '</span></div>', "five times one point two", ""),
  (2, "pen", '<div class="wl">' + num(2) + '<span class="pen">A = ½ × 5² × 1.2</span></div>', "Area is", ""),
  (2, "pen", '<div class="wl">' + num(3) + '<span class="pen">= ½ × 25 × 1.2 = ' + hl('15 cm²') + '</span></div>', "That's fifteen", ""),
  (3, "up",  '<div class="res">' + TICK + '<span class="sm">l ≈ 1.2 radii ↔ θ = 1.2 rad</span></div>', "Quick sense check", ""),]))
SCENES.append(dict(padtop=60, beats=["Example two, a segment. A circle has radius ten centimetres. A chord makes an angle of pi on three at the centre. Find the area of the minor segment, to two decimal places.", "Segment area is a half r squared, times theta minus sine theta. So that's a half times one hundred, times pi on three, minus sine pi on three.", "Sine of pi on three is an exact value: root three on two. So we get fifty, times pi on three minus root three on two.", "That's fifty pi on three, minus twenty five root three. About fifty two point three six, minus forty three point three zero, which is nine point zero six square centimetres.", "And if you use the calculator for that sine, it must be in radian mode. More on that in a moment."],
  label="Example 2", right=sector("g4", 560, 500, PI / 3, r_lab="10", th_lab="π/3", chord=True, arc="maroon"), right_beat=0, right_at="minor segment", els=[
  (0, "up",  '<div class="mono">Example 2 · segment area</div>', None, ""),
  (0, "pen", '<div class="pen big2">r = 10 cm,&nbsp; θ = ' + frac('π', '3') + ' &nbsp;(2 d.p.)</div>', "radius ten", ""),
  (1, "pen", '<div class="wl">' + num(1) + '<span class="pen">A = ½(10)²(' + frac('π', '3') + ' − sin ' + frac('π', '3') + ')</span></div>', "So that's", ""),
  (2, "pen", '<div class="wl">' + num(2) + '<span class="pen">= 50(' + frac('π', '3') + ' − ' + frac('√3', '2') + ')</span></div>', "So we get", ""),
  (3, "pen", '<div class="wl">' + num(3) + '<span class="pen">= ' + frac('50π', '3') + ' − 25√3</span></div>', None, ""),
  (3, "pen", '<div class="wl">' + num(4) + '<span class="pen">≈ 52.36 − 43.30 = ' + hl('9.06 cm²') + '</span></div>', "About fifty two", ""),]))
SCENES.append(dict(padtop=90, beats=["Now back to the opening question. Radius six centimetres, angle forty degrees. Find the arc length.", "First, convert. Forty degrees times pi over one eighty is forty pi over one eighty, which simplifies to two pi on nine.", "Now l equals r theta. Six times two pi on nine is twelve pi on nine, which is four pi on three. That's about four point one nine centimetres.", "Check it against the whole circumference, twelve pi, about thirty seven point seven. Forty degrees is one ninth of a full turn, and four pi on three is exactly one ninth of twelve pi. It works."],
  label="Back to the hook", right=sector("g5", 560, 500, 2 * PI / 9, r_lab="6", th_lab="40°", arc_lab="4π/3"), right_beat=2, right_at="Now l equals", els=[
  (0, "up",  '<div class="mono">Back to the opening question</div>', None, ""),
  (0, "pen", '<div class="pen big2">r = 6 cm,&nbsp; θ = 40°</div>', "Radius six", ""),
  (1, "pen", '<div class="wl">' + num(1) + '<span class="pen">θ = 40 × ' + frac('π', '180') + ' = ' + frac('2π', '9') + '</span></div>', "Forty degrees times", ""),
  (2, "pen", '<div class="wl">' + num(2) + '<span class="pen">l = 6 × ' + frac('2π', '9') + ' = ' + frac('12π', '9') + ' = ' + frac('4π', '3') + '</span></div>', "Six times", ""),
  (2, "stamp", '<div class="answer">' + hl('l ≈ 4.19 cm') + '</div>', "about four point one nine", ""),
  (3, "up",  '<div class="res">' + TICK + '<span class="sm">40° = ' + frac('1', '9') + ' turn, and 12π ÷ 9 = ' + frac('4π', '3') + '</span></div>', "one ninth of a full turn", ""),]))
SCENES.append(dict(padtop=100, beats=["Now, the mistakes that cost marks.", "Mistake one. Putting degrees straight into r theta. Six times forty gives two hundred and forty, which is longer than the whole circle.", "l equals r theta and a half r squared theta only work in radians. Convert first. Forty degrees is two pi on nine, so the arc is four pi on three centimetres.", "Mistake two. Working out sine of pi on three with the calculator in degree mode. You get about zero point zero one eight, and the segment area comes out completely wrong.", "Switch to radian mode, or use the exact value. Sine of pi on three is root three on two, about zero point eight six six."],
  label="Mistakes that cost marks", layout="mistakes", els=[
  (0, "up",  '<div class="mid mr">Mistakes that cost marks</div>', None, ""),
  (1, "up",  '<div class="mono gap">Mistake 1 · degrees in rθ</div>', None, ""),
  (1, "pen", '<div class="mrow"><div class="wrong">' + CROSS + '<span class="pen">' + strike('l = 6 × 40 = 240 cm') + '</span></div></div>', "Six times forty", ""),
  (2, "pen", '<div class="mrow"><div class="right">' + TICK + '<span class="pen">θ = 2π/9 ⇒ l = 4π/3 cm</span></div></div>', "Convert first", ""),
  (3, "up",  '<div class="mono gap">Mistake 2 · degree mode</div>', None, ""),
  (3, "pen", '<div class="mrow"><div class="wrong">' + CROSS + '<span class="pen">' + strike('sin(π/3) ≈ 0.018') + '</span></div></div>', "You get about", ""),
  (4, "pen", '<div class="mrow"><div class="right">' + TICK + '<span class="pen">sin(π/3) = √3/2 ≈ 0.866</span></div></div>', "Sine of pi on three", ""),]))
SCENES.append(dict(padtop=0, beats=["Here's an exam style question to finish. A sector has radius four centimetres and area twenty four square centimetres. Find the angle at the centre in radians, and the perimeter of the sector.", "Pause the video and have a go first.", "Welcome back. Start with the area formula. Twenty four equals a half, times four squared, times theta.", "A half times sixteen is eight. So twenty four equals eight theta, and theta equals three radians.", "Now the arc. l equals r theta, which is four times three, so twelve centimetres.", "The perimeter is the arc plus the two straight edges. Twelve plus four plus four is twenty centimetres.", "Quick check. Three radians is a bit less than pi, so this sector is a bit less than half the circle. Half the circle has area eight pi, about twenty five, so twenty four makes sense."],
  label="Exam-style question", right=sector("g6", 520, 450, 3.0, r_lab="4", th_lab="3 rad", arc_lab="12"), right_beat=6, right_at="Quick check", pause=1, els=[
  (0, "up",  '<div class="qbox"><span class="tag small">Exam-style</span><span class="qtext">A sector has radius 4 cm and area 24 cm². Find the angle in radians and the perimeter.</span></div>', None, ""),
  (2, "pen", '<div class="wl s">' + num(1) + '<span class="pen">24 = ½ × 4² × θ</span></div>', "Twenty four equals", ""),
  (3, "pen", '<div class="wl s">' + num(2) + '<span class="pen">24 = 8θ ⇒</span><span class="pen ans">' + hl('θ = 3 rad') + '</span></div>', "So twenty four", ""),
  (4, "pen", '<div class="wl s">' + num(3) + '<span class="pen">l = 4 × 3 = 12 cm</span></div>', "four times three", ""),
  (5, "pen", '<div class="wl s">' + num(4) + '<span class="pen">P = 12 + 4 + 4 =</span><span class="pen ans">' + hl('20 cm') + '</span></div>', "Twelve plus four", ""),
  (6, "up",  '<div class="res s">' + TICK + '<span class="sm">3 &lt; π, and half circle = 8π ≈ 25.1 cm²</span></div>', "Half the circle", ""),]))
SCENES.append(dict(padtop=150, beats=["So, in one line. Pi radians is one eighty degrees. Arc length is r theta, sector area is a half r squared theta, and a segment is a half r squared, times theta minus sine theta. Always in radians.", "Next in the playlist is the unit circle and exact values, where radians really start to pay off.", "And if you want more practice questions like these, the Show Your Working study guide for your course is linked below. See you in the next one."],
  label="Summary", layout="center", els=[
  (0, "up",  '<div class="big">' + hl('π rad = 180°') + '</div>', None, ""),
  (0, "up",  '<div class="srow"><span class="eq">l = rθ</span><span class="sm">arc length</span></div>', "Arc length", ""),
  (0, "up",  '<div class="srow"><span class="eq pn">A = ½r²θ</span><span class="sm">sector area</span></div>', "sector area", ""),
  (0, "up",  '<div class="srow"><span class="eq mr">A = ½r²(θ − sin θ)</span><span class="sm">segment area</span></div>', "and a segment", ""),
  (1, "stamp", '<div class="tag gap">Next up: The unit circle and exact values →</div>', None, ""),]))

# --- packaging -------------------------------------------------------------
YT = dict(
    title="Radians, Arc Length and Sector Area (Why 240 cm Is Wrong)",
    hook="How to convert degrees to radians, then find arc length (l = rθ), sector area (½r²θ) and segment area (½r²(θ − sin θ)). Worked examples, the degree-mode trap, and an exam-style sector perimeter question.",
    chapters=["The 240 cm mistake", "What a radian is", "Converting degrees and radians",
              "Arc length, sector and segment formulas", "Example 1: arc length and area", "Example 2: segment area",
              "Back to the opening question", "Common mistakes that cost marks", "Exam-style sector question", "Summary"],
    covered=["What a radian is, and why π radians = 180°",
             "Converting between degrees and radians",
             "Arc length l = rθ and sector area A = ½r²θ",
             "Segment area A = ½r²(θ − sin θ)",
             "Finding the angle and perimeter of a sector from its area"],
    assumes="the area and circumference of a circle",
    problems=[(4, "A sector has radius 5 cm and angle 1.2 radians. Find the arc length and area."),
              (5, "A chord of a circle with radius 10 cm makes an angle of π/3 at the centre. Find the area of the minor segment, to 2 decimal places."),
              (6, "A sector has radius 6 cm and angle 40°. Find the arc length."),
              (8, "A sector has radius 4 cm and area 24 cm². Find the angle in radians and the perimeter.")],
    tags=["radians", "arc length", "sector area", "segment area", "degrees to radians", "convert degrees to radians",
          "arc length formula", "area of a sector", "radian measure"],
    hashtags=["maths", "radians", "trigonometry"],
)
THUMB = dict(title_a="ARC", title_b="LENGTH", pen="l = rθ",
             head="<span class=\"strike\">DEGREES<b></b></span><br><span class=\"hlwrap\">RADIANS.<b></b></span>",
             stamp_big="π rad = 180°", stamp_small="radians")
SHORTS = [dict(title="Arc length: why 6 × 40 = 240 cm is wrong", scenes=[0, 6], caption_hook="6 × 40 = 240 cm? Not even close.")]
