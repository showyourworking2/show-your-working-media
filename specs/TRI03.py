"""Area of a triangle: ½ab sin C and Heron's rule (TRI03)."""
from lib import TICK, CROSS, hl, strike, num, frac

def L(n, t, c="wl"): return '<div class="%s">' % c + num(n) + '<span class="pen">' + t + '</span></div>'
def P(t, c="pen huge"): return '<div class="%s">%s</div>' % (c, t)
def head(t): return '<div class="mono" style="text-transform:none">%s</div>' % t
def big(t): return '<div class="big gap">' + hl(t) + '</div>'
def tag(t): return '<div class="tag gap">%s</div>' % t
def ans(t): return '<div class="answer">' + hl(t) + '</div>'
def wrong(t): return '<div class="mrow"><div class="wrong">' + CROSS + '<span class="pen">' + strike(t) + '</span></div></div>'
def right(t): return '<div class="mrow"><div class="right">' + TICK + '<span class="pen">' + t + '</span></div></div>'
def q(t): return '<div class="qbox"><span class="tag small">Exam-style</span><span class="qtext">' + t + '</span></div>'
MH = '<div class="mid mr">Mistakes that cost marks</div>'
NEXT = "If you want more practice questions like these, the Show Your Working study guide for your course is linked below. See you in the next one."

ID = "TRI03"
TITLE = "Area of a triangle: ½ab sin C and Heron's rule"
FOOTER = "Trigonometry"

INK = "#1F3A7A"
def _t(x, y, s, an="middle"):
    return f'<text x="{x}" y="{y}" text-anchor="{an}" font-size="36" font-weight="700" fill="{INK}">{s}</text>'

def tri(left, right_, base, a="", b="", c="", height=False):
    h = ('<path d="M425,30 L425,240" stroke="#7A1F2B" stroke-width="4" stroke-dasharray="12 10"/>'
         + _t(445, 170, "h", "start")) if height else ""
    return ('<svg width="760" height="300" viewBox="0 0 760 300">'
            f'<path d="M120,240 L640,240 L425,30 Z" fill="none" stroke="{INK}" stroke-width="6"/>' + h
            + _t(195, 228, a) + _t(565, 228, b) + _t(423, 98, c) + _t(380, 285, base)
            + _t(235, 120, left, "end") + _t(560, 120, right_, "start") + '</svg>')

HALF = "Area = ½ab sin C"
HERON = "Area = √(s(s − a)(s − b)(s − c))"

SCENES = []
SCENES.append(dict(padtop=90, beats=[
    "A triangular block of land has sides thirteen, fourteen and fifteen metres. No height. No angles.",
    "Half base times height is no use here, because nobody measured the height.",
    "But the area is exactly eighty four square metres, and by the end of this video you'll get that in about thirty seconds."],
  label="The hook", layout="center", els=[
  (0, "up",  head("What is the area of the block?"), None, ""),
  (0, "up",  tri("14 m", "13 m", "15 m"), "thirteen, fourteen and fifteen", ""),
  (1, "stamp", tag("No height given."), "nobody measured the height", ""),
  (2, "up",  big("Area = 84 m²"), "eighty four square metres", ""),]))
SCENES.append(dict(padtop=80, beats=[
    "Start with what you know. Area equals half base times height.",
    "Take side a as the base, and let C be the angle between sides a and b.",
    "Drop the height h. In that right-angled triangle, sine C equals h over b, so h equals b sine C.",
    "Put that into half base times height, and the area is half a b sine C. Two sides and the angle between them."],
  label="Where ½ab sin C comes from", layout="center", els=[
  (0, "up",  head("Area = ½ × base × height"), None, ""),
  (1, "up",  tri("b", "", "a", "C", "", "", height=True), "angle between sides a and b", ""),
  (2, "pen", P("sin C = " + frac("h", "b") + "  so  h = b sin C", "pen"), "so h equals b sine C", ""),
  (3, "stamp", big(HALF), "half a b sine C", ""),]))
SCENES.append(dict(padtop=90, beats=[
    "Example one. Two sides are eight centimetres and eleven centimetres, and the angle between them is thirty five degrees.",
    "Area equals half times eight times eleven times sine thirty five.",
    "Half of eight times eleven is forty four, so it's forty four sine thirty five.",
    "That's about twenty five point two four square centimetres."],
  label="Example 1: two sides and the angle", els=[
  (0, "up",  head("8 cm and 11 cm, with 35° between them"), None, ""),
  (1, "pen", L(1, "A = ½ × 8 × 11 × sin 35°"), "half times eight", ""),
  (2, "pen", L(2, "A = 44 sin 35°"), "forty four sine thirty five", ""),
  (3, "pen", L(3, "A ≈ " + hl("25.24 cm²")), "twenty five point two four", ""),]))
SCENES.append(dict(padtop=70, beats=[
    "Example two runs it backwards. A triangle has sides five and twelve centimetres and an area of twenty square centimetres. Find the angle between those sides.",
    "Twenty equals half times five times twelve times sine C. That's thirty sine C.",
    "So sine C equals twenty over thirty, which is two thirds.",
    "Inverse sine gives C as about forty one point eight degrees.",
    "But sine is also positive in the second quadrant, so C could be one hundred and eighty minus forty one point eight, about one hundred and thirty eight point two degrees. Both triangles have that area, so both answers count."],
  label="Example 2: find the angle", els=[
  (0, "up",  head("Sides 5 cm and 12 cm, area 20 cm². Find C."), None, ""),
  (1, "pen", L(1, "20 = ½ × 5 × 12 × sin C = 30 sin C"), "thirty sine C", ""),
  (2, "pen", L(2, "sin C = " + frac("20", "30") + " = " + frac("2", "3")), "two thirds", ""),
  (3, "pen", L(3, "C ≈ " + hl("41.8°")), "forty one point eight degrees", ""),
  (4, "pen", L(4, "or C ≈ 180° − 41.8° = " + hl("138.2°")), "one hundred and thirty eight point two", ""),]))
SCENES.append(dict(padtop=90, beats=[
    "What if you only have the three sides? That's Heron's rule.",
    "First find s, the semi-perimeter. That's half the perimeter, a plus b plus c, all over two.",
    "Then the area is the square root of s, times s minus a, times s minus b, times s minus c.",
    "No angles needed at all."],
  label="Heron's rule", layout="center", els=[
  (0, "up",  head("Three sides only? Heron's rule"), None, ""),
  (1, "pen", P("s = " + frac("a + b + c", "2"), "pen"), "semi-perimeter", ""),
  (2, "pen", P(HERON, "pen"), "the area is the square root", ""),
  (3, "stamp", tag("no angles needed"), "No angles needed", ""),]))
SCENES.append(dict(padtop=90, beats=[
    "Back to the block of land. Thirteen, fourteen and fifteen add to forty two, so s is twenty one.",
    "s minus a, s minus b and s minus c are eight, seven and six.",
    "Twenty one times eight times seven times six is seven thousand and fifty six.",
    "The square root of seven thousand and fifty six is exactly eighty four. The block is eighty four square metres."],
  label="Back to the block", layout="center", els=[
  (0, "pen", P("s = " + frac("13 + 14 + 15", "2") + " = 21", "pen"), "s is twenty one", ""),
  (1, "pen", P("s − a, s − b, s − c = 8, 7, 6", "pen"), "eight, seven and six", ""),
  (2, "pen", P("21 × 8 × 7 × 6 = 7056", "pen"), "seven thousand and fifty six", ""),
  (3, "up",  big("A = √7056 = 84 m²"), "exactly eighty four", ""),]))
SCENES.append(dict(padtop=90, beats=[
    "Example three. Find the area of a triangle with sides five, six and nine centimetres.",
    "The perimeter is twenty, so s is ten. Then s minus each side gives five, four and one.",
    "Ten times five times four times one is two hundred.",
    "So the area is root two hundred, about fourteen point one four square centimetres."],
  label="Example 3: Heron's rule", els=[
  (0, "up",  head("Sides 5 cm, 6 cm and 9 cm"), None, ""),
  (1, "pen", L(1, "s = " + frac("5 + 6 + 9", "2") + " = 10"), "s is ten", ""),
  (1, "pen", L(2, "s − a, s − b, s − c = 5, 4, 1"), "five, four and one", ""),
  (2, "pen", L(3, "10 × 5 × 4 × 1 = 200"), "two hundred", ""),
  (3, "pen", L(4, "A = √200 ≈ " + hl("14.14 cm²")), "fourteen point one four", ""),]))
SCENES.append(dict(padtop=110, beats=[
    "Now, the mistakes that cost marks.",
    "Mistake one. Using an angle that isn't between the two sides. In half a b sine C, angle C must sit between sides a and b.",
    "Mistake two. Using the whole perimeter in Heron's rule. s is half the perimeter.",
    "Mistake three. Calculator in radians. For an angle in degrees, check it's in degree mode."],
  label="Mistakes that cost marks", layout="mistakes", els=[
  (0, "up",  MH, None, ""),
  (1, "pen", wrong("any angle in the triangle"), "isn't between the two sides", ""),
  (1, "pen", right("the angle between a and b"), "must sit between", ""),
  (2, "pen", wrong("s = a + b + c"), "whole perimeter", ""),
  (2, "pen", right("s = (a + b + c) ÷ 2"), "half the perimeter", ""),
  (3, "pen", wrong("sin 35 in radians"), "Calculator in radians", ""),
  (3, "pen", right("degree mode"), "degree mode", ""),]))
SCENES.append(dict(padtop=0, beats=[
    "Here's an exam style question. In triangle P Q R, P Q is nine centimetres, Q R is twelve centimetres, and angle P Q R is forty eight degrees. Part a. Find the area. Part b. Find the perpendicular height from P to Q R.",
    "Pause the video and have a go first.",
    "Welcome back. Part a. Angle Q sits between the two given sides, so the area is half times nine times twelve times sine forty eight.",
    "That's fifty four sine forty eight, about forty point one three square centimetres.",
    "Part b. Area is half base times height, with Q R as the base. So the height is two times the area, over twelve.",
    "That's about six point six nine centimetres. Check: nine sine forty eight gives the same height."],
  label="Exam-style question", pause=1, els=[
  (0, "up",  q("Triangle PQR: PQ = 9 cm, QR = 12 cm, ∠PQR = 48°. Find: (a) the area, (b) the perpendicular height from P to QR."), None, ""),
  (2, "pen", L(1, "A = ½ × 9 × 12 × sin 48°", "wl s"), "Part a", ""),
  (3, "pen", L(2, "A = 54 sin 48° ≈ " + hl("40.13 cm²"), "wl s"), "forty point one three", ""),
  (4, "pen", L(3, "h = " + frac("2A", "12") + " = " + frac("2 × 54 sin 48°", "12"), "wl s"), "Part b", ""),
  (5, "stamp", ans("h ≈ 6.69 cm"), "six point six nine", ""),
  (5, "up",  L(4, "check: 9 sin 48° ≈ 6.69", "wl s"), "nine sine forty eight", ""),]))
SCENES.append(dict(padtop=150, beats=[
    "So, two sides and the angle between them? Area is half a b sine C. Three sides and no angles? Use Heron's rule, with s as half the perimeter.",
    NEXT],
  label="Summary", layout="center", els=[
  (0, "up",  '<div class="srow"><span class="eq">SAS</span><span class="sm">Area = ½ab sin C</span></div>', "half a b sine C", ""),
  (0, "up",  '<div class="srow"><span class="eq pn">SSS</span><span class="sm">Heron: √(s(s − a)(s − b)(s − c))</span></div>', "Heron's rule", ""),
  (0, "up",  '<div class="srow"><span class="eq mr">s</span><span class="sm">half the perimeter</span></div>', "half the perimeter", ""),
  (1, "stamp", tag("Next up: Units, scientific notation and significant figures →"), None, ""),]))

YT = dict(
    title="Area of a Triangle: ½ab sin C and Heron's Rule (4 Examples)",
    hook="How to find the area of a triangle without the height: use area = ½ab sin C with two sides and the included angle, or Heron's rule (formula) when you only know the three sides.",
    chapters=["The block of land problem", "Where ½ab sin C comes from", "Example 1: two sides and the angle",
              "Example 2: find the angle from the area", "Heron's rule", "Back to the block of land",
              "Example 3: Heron's rule", "Common mistakes that cost marks", "Exam-style question", "Summary"],
    covered=["Area = ½ab sin C", "Finding an angle from the area", "Heron's rule", "Perpendicular height"],
    assumes="SOH CAH TOA and area of a triangle (half base times height)",
    problems=[(2, "Find the area of a triangle with sides 8 cm and 11 cm and 35° between them."),
              (3, "Find the possible angles between sides 5 cm and 12 cm when the area is 20 cm²."),
              (5, "Find the area of a block of land with sides 13, 14 and 15 m."),
              (6, "Find the area of a triangle with sides 5, 6 and 9 cm."),
              (8, "Find the area and perpendicular height of triangle PQR.")],
    tags=["area of a triangle", "half ab sin c", "heron's rule", "heron's formula", "area of a non right triangle",
          "trigonometry", "semi perimeter", "area using sine"],
    hashtags=["maths", "trigonometry", "heronsformula"],
)
THUMB = dict(title_a="TRIANGLE ", title_b="AREA", pen="13 m, 14 m, 15 m",
             head="NO <span class=\"hlwrap\">HEIGHT<b></b></span>?", stamp_big="84 m²", stamp_small="exactly")
SHORTS = [dict(title="Triangle area with no height", scenes=[0, 5],
               caption_hook="No height? Still 84 m².")]
