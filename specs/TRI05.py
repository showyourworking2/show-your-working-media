"""The ambiguous case (TRI05)."""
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

ID = "TRI05"
TITLE = "The ambiguous case"
FOOTER = "Trigonometry"
def head(t): return '<div class="mono" style="text-transform:none">%s</div>' % t

def amb():
    ink = "#1F3A7A"
    t = lambda x, y, s, an="middle": f'<text x="{x}" y="{y}" text-anchor="{an}" font-size="36" font-weight="700" fill="{ink}">{s}</text>'
    return ('<svg width="760" height="300" viewBox="0 0 760 300">'
            f'<path d="M80,250 L660,250" stroke="{ink}" stroke-width="6" fill="none"/>'
            f'<path d="M80,250 L392,70" stroke="{ink}" stroke-width="6" fill="none"/>'
            f'<path d="M392,70 L233,250 M392,70 L551,250" stroke="{ink}" stroke-width="6" fill="none"/>'
            + t(52, 262, "A") + t(392, 50, "C") + t(233, 292, "B₂") + t(551, 292, "B₁")
            + t(190, 240, "30°") + t(215, 140, "12") + t(335, 180, "8") + t(495, 150, "8") + '</svg>')

SCENES = []
SCENES.append(dict(padtop=90, beats=[
    "Angle A is thirty degrees. Side b is twelve, and side a is eight.",
    "Draw that triangle.",
    "Here's the catch. There are two different triangles that fit, and if you only give one, you lose marks. By the end of this video you'll know when that happens and how to find both."],
  label="The hook", layout="center", els=[
  (0, "up",  head("A = 30°, b = 12, a = 8"), None, ""),
  (1, "up",  amb(), "Draw", ""),
  (2, "stamp", '<div class="tag">Two triangles.</div>', "two different", ""),
  (2, "up",  big('which one?'), "only give one", ""),]))
SCENES.append(dict(padtop=90, beats=[
    "Why does it happen? Side a can swing from corner C like a gate, and it can touch the base in two places.",
    "Your calculator only gives the acute angle from inverse sine.",
    "But the sine of an angle equals the sine of one hundred and eighty minus that angle.",
    "So there's a second, obtuse angle with exactly the same sine."],
  label="Why two answers", layout="center", els=[
  (0, "up",  head("Side a swings from C"), None, ""),
  (0, "up",  amb(), "swing from", ""),
  (1, "pen", P("sin⁻¹ gives the acute angle", "pen"), "only gives", ""),
  (2, "pen", P("sin θ = sin(180° − θ)"), "sine of an angle", ""),
  (3, "stamp", tag('check the obtuse one'), "second, obtuse", ""),]))
SCENES.append(dict(padtop=90, beats=[
    "Let's solve it. Sine B over twelve equals sine thirty over eight.",
    "So sine B is zero point seven five.",
    "Angle B is about forty eight point six degrees.",
    "Or one hundred and eighty minus that, which is one hundred and thirty one point four degrees."],
  label="Both angles", layout="center", els=[
  (0, "up",  head("Solve for B"), None, ""),
  (0, "pen", P(frac("sin B", "12") + " = " + frac("sin 30°", "8"), "pen"), "over twelve", ""),
  (1, "pen", P("sin B = 0.75"), "seven five", ""),
  (2, "up",  big('B₁ ≈ 48.6°'), "forty eight", ""),
  (3, "up",  big('B₂ ≈ 131.4°'), "Or one hundred", ""),]))
SCENES.append(dict(padtop=90, beats=[
    "Check each one by adding angle A. The total must stay under one hundred and eighty.",
    "Thirty plus forty eight point six is fine, and so is thirty plus one hundred and thirty one point four.",
    "Each triangle then has its own angle C and its own third side.",
    "Side c is about fifteen point seven in the first triangle, and about five point one in the second."],
  label="Which are valid?", layout="center", els=[
  (0, "up",  head("A + B must be under 180°"), None, ""),
  (1, "pen", P("30° + 48.6° = 78.6° ✓", "pen"), "is fine", ""),
  (1, "pen", P("30° + 131.4° = 161.4° ✓", "pen"), "and so is", ""),
  (2, "pen", P("C₁ ≈ 101.4°, C₂ ≈ 18.6°"), "own angle C", ""),
  (3, "up",  big('c ≈ 15.7 or 5.1'), "Side c", ""),]))
SCENES.append(dict(padtop=90, beats=[
    "A quick test. Ambiguity is only possible when you know two sides and an angle that is not between them.",
    "If side a is at least as long as side b, there's only one triangle.",
    "If a is shorter than b but longer than b sine A, there are two.",
    "And if a is shorter than b sine A, it can't reach the base, so there's no triangle at all."],
  label="One, two or none", layout="center", els=[
  (0, "up",  head("Given A, a and b (A acute)"), None, ""),
  (1, "pen", P("a ≥ b → one", "pen"), "at least as long", ""),
  (2, "pen", P("b sin A &lt; a &lt; b → two", "pen"), "there are two", ""),
  (3, "pen", P("a &lt; b sin A → none", "pen"), "can't reach", ""),
  (3, "pen", P("here b sin A = 6, a = 8", "pen"), "no triangle", ""),]))
SCENES.append(dict(padtop=110, beats=[
    "Now, the mistakes that cost marks.",
    "Mistake one. Writing only the calculator answer. Always test one hundred and eighty minus it.",
    "Mistake two. Keeping an obtuse angle that doesn't fit. Check the angle sum.",
    "Mistake three. Reusing the same angle C for both triangles. Recalculate everything that follows."],
  label="Mistakes that cost marks", layout="mistakes", els=[
  (0, "up",  MH, None, ""),
  (1, "pen", wrong('one answer only'), "only the calculator", ""),
  (1, "pen", right('test 180° − B'), "Always test", ""),
  (2, "pen", wrong('keep every obtuse angle'), "doesn't fit", ""),
  (2, "pen", right('A + B under 180°'), "angle sum", ""),
  (3, "pen", wrong('same C twice'), "same angle C", ""),
  (3, "pen", right('new C and c each time'), "Recalculate", ""),]))
SCENES.append(dict(padtop=0, beats=[
    "Here's an exam style question. In triangle A B C, angle A is forty degrees, a is nine and b is eleven. Part a. Find both possible values of angle B. Part b. Find the two values of angle C. Part c. Find the two possible lengths of side c.",
    "Pause the video and have a go first.",
    "Welcome back. Part a. Sine B equals eleven sine forty over nine, about zero point seven eight five six.",
    "So B is fifty one point eight degrees, or one hundred and twenty eight point two degrees.",
    "Part b. Subtracting from one hundred and eighty gives C as eighty eight point two, or eleven point eight degrees.",
    "Part c. Using the sine rule again, c is fourteen point zero, or two point nine."],
  label="Exam-style question", pause=1, els=[
  (0, "up",  q('Triangle ABC: A = 40°, a = 9, b = 11. (a) Both values of B. (b) Both values of C. (c) Both lengths of c.'), None, ""),
  (2, "pen", L(1, "sin B = 11 sin 40° ÷ 9 ≈ 0.7856", "wl s"), "Part a", ""),
  (3, "pen", L(2, "B ≈ " + hl("51.8° or 128.2°"), "wl s"), "So B is", ""),
  (4, "pen", L(3, "C ≈ " + hl("88.2° or 11.8°"), "wl s"), "Part b", ""),
  (5, "pen", L(4, "c = 9 sin C ÷ sin 40°", "wl s"), "Part c", ""),
  (5, "stamp", ans('c ≈ 14.0 or 2.9'), "fourteen point", ""),]))
SCENES.append(dict(padtop=150, beats=[
    "So, when you're given two sides and an angle that isn't between them, find the acute angle, test one hundred and eighty minus it, and finish each triangle separately.",
    NEXT],
  label="Summary", layout="center", els=[
  (0, "up",  '<div class="srow"><span class="eq">1</span><span class="sm">find the acute angle</span></div>', "acute angle", ""),
  (0, "up",  '<div class="srow"><span class="eq pn">2</span><span class="sm">test 180° minus it</span></div>', "test one hundred", ""),
  (0, "up",  '<div class="srow"><span class="eq mr">3</span><span class="sm">finish each triangle</span></div>', "each triangle", ""),
  (1, "stamp", tag('Practice makes it stick'), None, ""),]))

YT = dict(
    title="Ambiguous Case of the Sine Rule: Two Triangles",
    hook="Why the sine rule can give two triangles, how to find both angles, and how to decide which answers are valid.",
    chapters=["Two triangles fit", "Why two answers", "Finding both angles", "Which are valid?",
              "One, two or none", "Common mistakes that cost marks", "Exam-style question", "Summary"],
    covered=["The ambiguous case", "Finding both angles", "Checking validity", "One, two or no triangles"],
    assumes="the sine rule",
    problems=[(2, "Find both angles when A = 30°, a = 8, b = 12."),
              (6, "Solve both triangles when A = 40°, a = 9, b = 11.")],
    tags=["ambiguous case", "sine rule", "two triangles", "obtuse angle", "law of sines",
          "non right angled triangles", "trigonometry"],
    hashtags=["maths", "trigonometry", "sinerule"],
)
THUMB = dict(title_a="AMBIGUOUS ", title_b="CASE", pen="30°, sides 12 and 8",
             head="TWO <span class=\"hlwrap\">ANSWERS?<b></b></span>", stamp_big="2", stamp_small="triangles")
SHORTS = [dict(title="One triangle? There are two", scenes=[0, 1, 2],
               caption_hook="Can you draw both triangles?")]
