"""The cosine rule (TRI06)."""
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

ID = "TRI06"
TITLE = "The cosine rule"
FOOTER = "Trigonometry"

def tri(left, right_, base, a, b, c):
    ink = "#1F3A7A"
    t = lambda x, y, s, an="middle": f'<text x="{x}" y="{y}" text-anchor="{an}" font-size="36" font-weight="700" fill="{ink}">{s}</text>'
    return ('<svg width="760" height="300" viewBox="0 0 760 300">'
            f'<path d="M120,240 L640,240 L425,30 Z" fill="none" stroke="{ink}" stroke-width="6"/>'
            + t(195, 228, a) + t(565, 228, b) + t(423, 98, c) + t(380, 285, base) + t(235, 120, left, "end") + t(560, 120, right_, "start") + '</svg>')

COS_SIDE = "c² = a² + b² − 2ab cos C"
COS_ANG = "cos C = " + frac("a² + b² − c²", "2ab")

SCENES = []
SCENES.append(dict(padtop=90, beats=[
    "Two boats leave the same harbour. One sails eight kilometres, the other sails eleven kilometres, and the angle between their paths is forty degrees.",
    "How far apart are they? There's no right angle, and the sine rule needs a side with its opposite angle. We don't have one.",
    "The cosine rule cracks it in one line. They're about seven point zero eight kilometres apart. Let's see how."],
  label="The hook", layout="center", els=[
  (0, "up",  head("How far apart are the boats?"), None, ""),
  (0, "up",  tri("8 km", "11 km", "d = ?", "", "", "40°"), "eight kilometres", ""),
  (1, "stamp", tag("No opposite pair."), "We don't have one", ""),
  (2, "up",  big("d ≈ 7.08 km"), "seven point zero eight", ""),]))
SCENES.append(dict(padtop=90, beats=[
    "Start with something you know. In a right-angled triangle, where c is the hypotenuse, c squared equals a squared plus b squared.",
    "The cosine rule is Pythagoras with a correction term. c squared equals a squared plus b squared, minus two a b cos C.",
    "Angle C is the angle between sides a and b, and side c is opposite it.",
    "Check it. If C is ninety degrees, cos ninety is zero, the correction disappears, and you're back to Pythagoras."],
  label="Pythagoras with a correction", layout="center", els=[
  (0, "up",  head("Pythagoras: c² = a² + b²"), None, ""),
  (1, "pen", P(COS_SIDE, "pen"), "minus two a b cos C", ""),
  (2, "up",  tri("b", "a", "c", "A", "B", "C"), "opposite it", ""),
  (3, "stamp", tag("C = 90°: cos 90° = 0"), "cos ninety is zero", ""),]))
SCENES.append(dict(padtop=100, beats=[
    "There are two ways to use it.",
    "To find a side, you need two sides and the angle between them. Use the rule as it is.",
    "To find an angle, you need all three sides. Rearrange it: cos C equals a squared plus b squared minus c squared, all over two a b.",
    "The side opposite the angle you want is the one you subtract."],
  label="Two forms", layout="center", els=[
  (0, "up",  head("Two jobs, two forms"), None, ""),
  (1, "pen", P("side: " + COS_SIDE, "pen"), "Use the rule as it is", ""),
  (2, "pen", P("angle: " + COS_ANG, "pen"), "Rearrange it", ""),
  (3, "stamp", tag("subtract the opposite side"), "the one you subtract", ""),]))
SCENES.append(dict(padtop=80, beats=[
    "Example one. Two sides are five and seven, and the angle between them is one hundred and twenty degrees. Find the third side.",
    "c squared equals five squared plus seven squared, minus two times five times seven times cos one hundred and twenty.",
    "Cos one hundred and twenty is negative a half. So minus seventy times negative a half is plus thirty five.",
    "c squared is twenty five plus forty nine plus thirty five, which is one hundred and nine.",
    "So c is the square root of one hundred and nine, about ten point four four. The side opposite an obtuse angle is always the longest side."],
  label="Example 1: find a side", els=[
  (0, "up",  head("a = 5, b = 7, C = 120°. Find c."), None, ""),
  (1, "pen", L(1, "c² = 5² + 7² − 2(5)(7) cos 120°"), "c squared equals", ""),
  (2, "pen", L(2, "cos 120° = −½, so −70 × (−½) = +35"), "negative a half", ""),
  (3, "pen", L(3, "c² = 25 + 49 + 35 = 109"), "one hundred and nine", ""),
  (4, "pen", L(4, "c = √109 ≈ " + hl("10.44")), "about ten point four four", ""),]))
SCENES.append(dict(padtop=80, beats=[
    "Example two. A triangle has sides six, eight and eleven. Find the largest angle.",
    "The largest angle is opposite the longest side, eleven. So eleven is the side we subtract.",
    "Cos theta equals six squared plus eight squared minus eleven squared, all over two times six times eight.",
    "That's thirty six plus sixty four minus one hundred and twenty one, over ninety six. Negative twenty one over ninety six.",
    "Inverse cos gives theta as about one hundred and two point six degrees. A negative cosine means an obtuse angle, and the calculator handles it for you."],
  label="Example 2: find an angle", els=[
  (0, "up",  head("Sides 6, 8, 11. Find the largest angle."), None, ""),
  (1, "pen", L(1, "largest angle faces 11"), "opposite the longest side", ""),
  (2, "pen", L(2, "cos θ = " + frac("6² + 8² − 11²", "2(6)(8)")), "Cos theta equals", ""),
  (3, "pen", L(3, "cos θ = " + frac("−21", "96")), "Negative twenty one", ""),
  (4, "pen", L(4, "θ ≈ " + hl("102.6°")), "one hundred and two point six", ""),]))
SCENES.append(dict(padtop=70, beats=[
    "Example three mixes both rules. Two sides are nine and twelve with fifty degrees between them. Find the third side, then the smallest angle.",
    "Cosine rule first. c squared equals eighty one plus one hundred and forty four, minus two hundred and sixteen cos fifty.",
    "That's about eighty six point one six, so c is about nine point two eight. Keep the full value in your calculator.",
    "Now there's a complete pair: c with fifty degrees. The smallest angle faces the shortest side, nine.",
    "Sine rule. Sine A equals nine sine fifty over c, about zero point seven four two eight.",
    "So A is about forty eight point zero degrees. It faces the shortest side, so it must be acute."],
  label="Example 3: both rules", els=[
  (0, "up",  head("a = 9, b = 12, C = 50°. Find c, then the smallest angle."), None, ""),
  (1, "pen", L(1, "c² = 81 + 144 − 216 cos 50°"), "Cosine rule first", ""),
  (2, "pen", L(2, "c² ≈ 86.16, c ≈ 9.28"), "nine point two eight", ""),
  (3, "pen", L(3, "smallest angle faces 9"), "shortest side, nine", ""),
  (4, "pen", L(4, "sin A = " + frac("9 sin 50°", "c") + " ≈ 0.7428"), "Sine rule", ""),
  (5, "pen", L(5, "A ≈ " + hl("48.0°")), "forty eight point zero", ""),]))
SCENES.append(dict(padtop=90, beats=[
    "Back to the boats. Eight and eleven kilometres, with forty degrees between them.",
    "d squared equals eight squared plus eleven squared, minus two times eight times eleven times cos forty.",
    "That's one hundred and eighty five, minus one hundred and seventy six cos forty, which is about fifty point one eight.",
    "Square root, and the boats are about seven point zero eight kilometres apart."],
  label="Back to the boats", layout="center", els=[
  (0, "up",  tri("8 km", "11 km", "d", "", "", "40°"), "Back to the boats", ""),
  (1, "pen", P("d² = 8² + 11² − 2(8)(11) cos 40°", "pen"), "d squared equals", ""),
  (2, "pen", P("d² = 185 − 176 cos 40° ≈ 50.18", "pen"), "fifty point one eight", ""),
  (3, "up",  big("d ≈ 7.08 km"), "seven point zero eight", ""),]))
SCENES.append(dict(padtop=110, beats=[
    "Now, the mistakes that cost marks.",
    "Mistake one. Typing it into the calculator as twenty five plus forty nine minus seventy, all times cos one hundred and twenty. Multiply first: the cos belongs only to two a b.",
    "Mistake two. Losing the sign. Cos of an obtuse angle is negative, so minus two a b cos C becomes a plus.",
    "Mistake three. Stopping at c squared. Take the square root before you write the answer."],
  label="Mistakes that cost marks", layout="mistakes", els=[
  (0, "up",  MH, None, ""),
  (1, "pen", wrong("(25 + 49 − 70) cos 120°"), "all times cos", ""),
  (1, "pen", right("25 + 49 − 70 cos 120°"), "Multiply first", ""),
  (2, "pen", wrong("−70 cos 120° = −35"), "Losing the sign", ""),
  (2, "pen", right("−70 cos 120° = +35"), "becomes a plus", ""),
  (3, "pen", wrong("c = 109"), "Stopping at c squared", ""),
  (3, "pen", right("c = √109 ≈ 10.44"), "square root", ""),]))
SCENES.append(dict(padtop=0, beats=[
    "Here's an exam style question. Triangle X Y Z has sides x equals fourteen centimetres, y equals nine centimetres and z equals eight centimetres. Part a. Find the largest angle. Part b. Find angle Y. Part c. Find angle Z.",
    "Pause the video and have a go first.",
    "Welcome back. Part a. The largest angle is X, opposite fourteen. Cos X equals eighty one plus sixty four minus one hundred and ninety six, over one hundred and forty four.",
    "That's negative fifty one over one hundred and forty four, so X is about one hundred and ten point seven degrees.",
    "Part b. Cos Y equals one hundred and ninety six plus sixty four minus eighty one, over two hundred and twenty four. So Y is about thirty seven point zero degrees.",
    "Part c. The angles add to one hundred and eighty, so Z is about thirty two point three degrees."],
  label="Exam-style question", pause=1, els=[
  (0, "up",  q("Triangle XYZ: x = 14 cm, y = 9 cm, z = 8 cm. Find: (a) the largest angle. (b) Angle Y. (c) Angle Z."), None, ""),
  (2, "pen", L(1, "cos X = " + frac("9² + 8² − 14²", "2(9)(8)"), "wl s"), "Part a", ""),
  (3, "pen", L(2, "cos X = " + frac("−51", "144") + ", X ≈ " + hl("110.7°"), "wl s"), "one hundred and ten point seven", ""),
  (4, "pen", L(3, "cos Y = " + frac("14² + 8² − 9²", "2(14)(8)") + ", Y ≈ " + hl("37.0°"), "wl s"), "Part b", ""),
  (5, "stamp", ans("Z ≈ 180° − 110.7° − 37.0° ≈ 32.3°"), "thirty two point three", ""),]))
SCENES.append(dict(padtop=150, beats=[
    "So, two sides and the angle between them? Use the cosine rule to find the side. All three sides? Rearrange it to find an angle. Then the sine rule can finish the job.",
    NEXT],
  label="Summary", layout="center", els=[
  (0, "up",  '<div class="srow"><span class="eq">SAS</span><span class="sm">find the side: c² = a² + b² − 2ab cos C</span></div>', "find the side", ""),
  (0, "up",  '<div class="srow"><span class="eq pn">SSS</span><span class="sm">find an angle: rearranged form</span></div>', "find an angle", ""),
  (0, "up",  '<div class="srow"><span class="eq mr">+</span><span class="sm">sine rule finishes the job</span></div>', "finish the job", ""),
  (1, "stamp", tag("Next up: Area of a triangle →"), None, ""),]))

YT = dict(
    title="The Cosine Rule: Find Any Side or Angle (3 Examples)",
    hook="How to use the cosine rule to find a side (two sides and the included angle) or an angle (three sides) in a triangle with no right angle. c² = a² + b² − 2ab cos C, plus when to switch to the sine rule.",
    chapters=["The two boats problem", "Pythagoras with a correction", "Two forms: side or angle",
              "Example 1: find a side", "Example 2: find an angle", "Example 3: cosine rule then sine rule",
              "Back to the boats", "Common mistakes that cost marks", "Exam-style question", "Summary"],
    covered=["The cosine rule", "Finding a side", "Finding an angle", "Cosine rule then sine rule"],
    assumes="SOH CAH TOA and the sine rule",
    problems=[(3, "Find the third side when two sides are 5 and 7 with 120° between them."),
              (4, "Find the largest angle of a triangle with sides 6, 8 and 11."),
              (5, "Find the third side, then the smallest angle, of a triangle with sides 9 and 12 and 50° between them."),
              (6, "Find how far apart two boats are."),
              (8, "Find all three angles of triangle XYZ with sides 14, 9 and 8 cm.")],
    tags=["cosine rule", "law of cosines", "non right angled triangles", "find a side", "find an angle",
          "cosine rule and sine rule", "trigonometry", "obtuse angle"],
    hashtags=["maths", "trigonometry", "cosinerule"],
)
THUMB = dict(title_a="THE ", title_b="COSINE RULE", pen="8 km, 11 km, 40° apart",
             head="NO OPPOSITE <span class=\"hlwrap\">PAIR<b></b></span>", stamp_big="−2ab cos C", stamp_small="the fix")
SHORTS = [dict(title="No right angle, no pair? Use this", scenes=[0, 6],
               caption_hook="How far apart are the boats?")]
