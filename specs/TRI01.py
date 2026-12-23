"""Right-angled trigonometry (TRI01)."""
import math
from lib import TICK, CROSS, hl, strike, num, frac, table

def L(n, t, c="wl"): return '<div class="%s">' % c + num(n) + '<span class="pen">' + t + '</span></div>'
def P(t, c="pen huge"): return '<div class="%s">%s</div>' % (c, t)
def head(t): return '<div class="mono">%s</div>' % t
def big(t): return '<div class="big gap">' + hl(t) + '</div>'
def tag(t): return '<div class="tag gap">%s</div>' % t
def ans(t): return '<div class="answer">' + hl(t) + '</div>'
def wrong(t): return '<div class="mrow"><div class="wrong">' + CROSS + '<span class="pen">' + strike(t) + '</span></div></div>'
def right(t): return '<div class="mrow"><div class="right">' + TICK + '<span class="pen">' + t + '</span></div></div>'
def q(t): return '<div class="qbox"><span class="tag small">Exam-style</span><span class="qtext">' + t + '</span></div>'
MH = '<div class="mid mr">Mistakes that cost marks</div>'
NEXT = "If you want more practice questions like these, the Show Your Working study guide for your course is linked below. See you in the next one."

ID = "TRI01"
TITLE = "Right-angled trigonometry"
FOOTER = "Trigonometry"

def tri(base, side, ang, hyp=""):
    ink = "#1F3A7A"
    t = lambda x, y, s, a="middle": f'<text x="{x}" y="{y}" text-anchor="{a}" font-size="36" font-weight="700" fill="{ink}">{s}</text>'
    return ('<svg width="760" height="300" viewBox="0 0 760 300">'
            f'<path d="M80,240 L560,240 L560,40 Z" fill="none" stroke="{ink}" stroke-width="6"/>'
            '<path d="M530,240 L530,210 L560,210" fill="none" stroke="#222" stroke-width="3"/>'
            + t(320, 288, base) + t(580, 150, side, "start") + t(190, 228, ang) + t(280, 125, hyp) + '</svg>')

SCENES = []
SCENES.append(dict(padtop=90, beats=[
    "You want the height of a tree, but you're not climbing it.",
    "So you walk twenty metres away, look up at the top, and measure an angle of thirty five degrees from the ground.",
    "That's enough. One line of trigonometry gives a height of about fourteen metres. By the end of this video you'll find any side or angle in a right angled triangle."],
  label="The hook", layout="center", els=[
  (0, "up",  head("How tall is the tree?"), None, ""),
  (1, "up",  tri("20 m", "h = ?", "35°"), "twenty metres", ""),
  (2, "stamp", '<div class="tag">No climbing.</div>', "enough", ""),
  (2, "up",  big('h ≈ 14.0 m'), "fourteen metres", ""),]))
SCENES.append(dict(padtop=90, beats=[
    "Label the sides from the angle you care about. The hypotenuse is the longest side, facing the right angle.",
    "The opposite side faces your angle, and the adjacent side sits next to it.",
    "Then remember so ca toa. Sine is opposite over hypotenuse.",
    "Cosine is adjacent over hypotenuse, and tangent is opposite over adjacent."],
  label="SOH CAH TOA", layout="center", els=[
  (0, "up",  head("Label from the angle"), None, ""),
  (0, "up",  tri("adjacent", "opposite", "θ", "hyp"), "longest side", ""),
  (2, "pen", P("sin θ = O ÷ H", "pen"), "Sine is", ""),
  (3, "pen", P("cos θ = A ÷ H", "pen"), "Cosine is", ""),
  (3, "pen", P("tan θ = O ÷ A", "pen"), "tangent is", ""),]))
SCENES.append(dict(padtop=90, beats=[
    "Back to the tree. We know the adjacent side, twenty metres, and we want the opposite side, the height.",
    "Opposite and adjacent means tangent.",
    "So tan thirty five equals h divided by twenty.",
    "Multiply both sides by twenty. h equals twenty times tan thirty five, which is fourteen metres to one decimal place. Check your calculator is in degrees."],
  label="Finding a side", layout="center", els=[
  (0, "up",  head("Adjacent 20 m, opposite h"), None, ""),
  (1, "pen", P("use tan", "pen"), "means tangent", ""),
  (2, "pen", P("tan 35° = " + frac("h", "20")), "h divided", ""),
  (3, "pen", P("h = 20 tan 35°"), "Multiply both", ""),
  (3, "up",  big('h ≈ 14.0 m'), "one decimal", ""),]))
SCENES.append(dict(padtop=90, beats=[
    "To find an angle, use the inverse function. Say the opposite side is three and the adjacent side is four.",
    "Tan theta is three quarters, which is zero point seven five.",
    "So theta is inverse tan of zero point seven five, about thirty six point eight seven degrees.",
    "For degrees and minutes, multiply the decimal part by sixty. That gives thirty six degrees and fifty two minutes."],
  label="Finding an angle", layout="center", els=[
  (0, "up",  head("Opposite 3, adjacent 4"), None, ""),
  (1, "pen", P("tan θ = 0.75"), "zero point seven five", ""),
  (2, "pen", P("θ = tan⁻¹(0.75)"), "inverse tan", ""),
  (2, "pen", P("≈ 36.87°", "pen"), "thirty six point", ""),
  (3, "up",  big('36° 52′'), "fifty two minutes", ""),]))
SCENES.append(dict(padtop=90, beats=[
    "An angle of elevation is measured up from the horizontal. An angle of depression is measured down from the horizontal.",
    "They're never measured from the vertical.",
    "From a forty five metre cliff, a boat has an angle of depression of eighteen degrees.",
    "Looking back up from the boat, the angle of elevation is also eighteen degrees. So the distance is forty five over tan eighteen, about one hundred and thirty eight and a half metres."],
  label="Elevation and depression", layout="center", els=[
  (0, "up",  head("From the horizontal"), None, ""),
  (0, "pen", P("elevation ↑ &nbsp; depression ↓", "pen"), "measured up", ""),
  (2, "up",  tri("d = ?", "45 m", "18°"), "forty five metre", ""),
  (3, "up",  big('d = 45 ÷ tan 18° ≈ 138.5 m'), "distance is", ""),]))
SCENES.append(dict(padtop=110, beats=[
    "Now, the mistakes that cost marks.",
    "Mistake one. Leaving the calculator in radians. Set it to degrees.",
    "Mistake two. Measuring the angle of depression from the cliff face. Measure it from the horizontal.",
    "Mistake three. Reading a decimal as minutes. Point eight seven of a degree is fifty two minutes, not eighty seven."],
  label="Mistakes that cost marks", layout="mistakes", els=[
  (0, "up",  MH, None, ""),
  (1, "pen", wrong('radian mode'), "in radians", ""),
  (1, "pen", right('degree mode'), "to degrees", ""),
  (2, "pen", wrong('angle from the cliff face'), "from the cliff", ""),
  (2, "pen", right('angle from the horizontal'), "from the horizontal", ""),
  (3, "pen", wrong('36.87° = 36° 87′'), "decimal as minutes", ""),
  (3, "pen", right('36.87° ≈ 36° 52′'), "fifty two", ""),]))
SCENES.append(dict(padtop=0, beats=[
    "Here's an exam style question. From the top of a sixty metre lighthouse, a boat has an angle of depression of twenty five degrees. It sails straight towards the lighthouse until the angle is forty degrees. Part a. How far away was it first? Part b. How far away is it now? Part c. How far did it sail?",
    "Pause the video and have a go first.",
    "Welcome back. Part a. The angle at the boat is twenty five degrees, so the distance is sixty over tan twenty five.",
    "That's about one hundred and twenty eight point seven metres.",
    "Part b. Sixty over tan forty is about seventy one point five metres.",
    "Part c. Subtract before rounding. The boat sailed about fifty seven point two metres."],
  label="Exam-style question", pause=1, els=[
  (0, "up",  q('From a 60 m lighthouse a boat is at 25° depression. It sails straight in until 40°. (a) First distance. (b) New distance. (c) Distance sailed.'), None, ""),
  (2, "pen", L(1, "d₁ = 60 ÷ tan 25°", "wl s"), "Part a", ""),
  (3, "pen", L(2, "d₁ ≈ " + hl("128.7 m"), "wl s"), "one hundred and twenty eight", ""),
  (4, "pen", L(3, "d₂ = 60 ÷ tan 40° ≈ " + hl("71.5 m"), "wl s"), "Part b", ""),
  (5, "pen", L(4, "d₁ − d₂", "wl s"), "Part c", ""),
  (5, "stamp", ans('57.2 m'), "fifty seven", ""),]))
SCENES.append(dict(padtop=150, beats=[
    "So, label the sides, pick sine, cosine or tangent, then solve. Use the inverse function for an angle, and measure elevation and depression from the horizontal.",
    NEXT],
  label="Summary", layout="center", els=[
  (0, "up",  '<div class="srow"><span class="eq">△</span><span class="sm">label O, A, H</span></div>', "label the sides", ""),
  (0, "up",  '<div class="srow"><span class="eq pn">θ</span><span class="sm">inverse trig for an angle</span></div>', "inverse function", ""),
  (0, "up",  '<div class="srow"><span class="eq mr">—</span><span class="sm">measure from the horizontal</span></div>', "from the horizontal", ""),
  (1, "stamp", tag('Practice makes it stick'), None, ""),]))

YT = dict(
    title="SOH CAH TOA, Angles of Elevation and Depression",
    hook="How to find sides and angles in right-angled triangles, convert to degrees and minutes, and solve elevation and depression problems.",
    chapters=["The tree problem", "SOH CAH TOA", "Finding a side", "Finding an angle",
              "Elevation and depression", "Common mistakes that cost marks", "Exam-style question", "Summary"],
    covered=["SOH CAH TOA", "Finding sides and angles", "Degrees and minutes", "Elevation and depression"],
    assumes="Pythagoras and solving simple equations",
    problems=[(2, "Find the height of a tree from 20 m away."),
              (6, "A boat sails towards a lighthouse. How far did it travel?")],
    tags=["soh cah toa", "right angled trigonometry", "angle of elevation", "angle of depression",
          "degrees and minutes", "inverse trig", "trigonometry word problems"],
    hashtags=["maths", "trigonometry", "sohcahtoa"],
)
THUMB = dict(title_a="SOH CAH ", title_b="TOA", pen="20 m away, 35° up",
             head="HOW <span class=\"hlwrap\">TALL?<b></b></span>", stamp_big="35°", stamp_small="no climb")
SHORTS = [dict(title="Measure a tree without climbing it", scenes=[0, 2],
               caption_hook="How tall is this tree?")]
