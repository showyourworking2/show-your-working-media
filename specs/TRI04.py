"""The sine rule (TRI04)."""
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

ID = "TRI04"
TITLE = "The sine rule"
FOOTER = "Trigonometry"
def head(t): return '<div class="mono" style="text-transform:none">%s</div>' % t

def tri(left, right_, base, a, b, c):
    ink = "#1F3A7A"
    t = lambda x, y, s, an="middle": f'<text x="{x}" y="{y}" text-anchor="{an}" font-size="36" font-weight="700" fill="{ink}">{s}</text>'
    return ('<svg width="760" height="300" viewBox="0 0 760 300">'
            f'<path d="M120,240 L640,240 L425,30 Z" fill="none" stroke="{ink}" stroke-width="6"/>'
            + t(195, 228, a) + t(565, 228, b) + t(423, 98, c) + t(380, 285, base) + t(235, 120, left, "end") + t(560, 120, right_, "start") + '</svg>')

SCENES = []
SCENES.append(dict(padtop=90, beats=[
    "Two lookouts stand five hundred metres apart, and both spot the same fire.",
    "One measures an angle of fifty degrees from the line between them, and the other measures sixty degrees.",
    "There's no right angle anywhere, so so ca toa won't work directly. The sine rule puts the fire about four hundred and sixty one metres from the first lookout. By the end of this video you'll use it to find sides and angles in any triangle."],
  label="The hook", layout="center", els=[
  (0, "up",  head("How far is the fire?"), None, ""),
  (1, "up",  tri("x = ?", "", "500 m", "50°", "60°", ""), "fifty degrees", ""),
  (2, "stamp", '<div class="tag">No right angle.</div>', "no right angle", ""),
  (2, "up",  big('x ≈ 461 m'), "sixty one", ""),]))
SCENES.append(dict(padtop=90, beats=[
    "Label each side with the small letter of the angle facing it. Side a is opposite angle A.",
    "The sine rule says a over sine A equals b over sine B, which also equals c over sine C.",
    "To find an angle, it's easier to flip it, with the sines on top.",
    "You need one complete pair, a side and the angle opposite it."],
  label="The sine rule", layout="center", els=[
  (0, "up",  head("Side a faces angle A"), None, ""),
  (0, "up",  tri("b", "a", "c", "A", "B", "C"), "small letter", ""),
  (1, "pen", P(frac("a", "sin A") + " = " + frac("b", "sin B") + " = " + frac("c", "sin C"), "pen"), "sine rule says", ""),
  (3, "stamp", tag('one complete pair'), "complete pair", ""),]))
SCENES.append(dict(padtop=90, beats=[
    "Back to the fire. The angles in a triangle add to one hundred and eighty, so the angle at the fire is seventy degrees.",
    "Now we have a pair, five hundred metres facing seventy degrees.",
    "The distance x from the first lookout faces the sixty degree angle.",
    "So x equals five hundred times sine sixty over sine seventy, which is about four hundred and sixty one metres."],
  label="Finding a side", layout="center", els=[
  (0, "up",  head("Angle at the fire"), None, ""),
  (0, "pen", P("180° − 50° − 60° = 70°"), "seventy degrees", ""),
  (1, "pen", P("pair: 500 m and 70°", "pen"), "we have a pair", ""),
  (2, "pen", P(frac("x", "sin 60°") + " = " + frac("500", "sin 70°"), "pen"), "faces the sixty", ""),
  (3, "up",  big('x ≈ 461 m'), "So x equals", ""),]))
SCENES.append(dict(padtop=90, beats=[
    "Now find an angle. Say side a is ten, side b is seven, and angle A is sixty five degrees.",
    "Put the sines on top. Sine B over seven equals sine sixty five over ten.",
    "So sine B is about zero point six three four four.",
    "Inverse sine gives angle B as about thirty nine point four degrees. Because b is shorter than a, B has to be acute."],
  label="Finding an angle", layout="center", els=[
  (0, "up",  head("a = 10, b = 7, A = 65°"), None, ""),
  (1, "pen", P(frac("sin B", "7") + " = " + frac("sin 65°", "10"), "pen"), "sines on top", ""),
  (2, "pen", P("sin B ≈ 0.6344"), "So sine B", ""),
  (3, "up",  big('B ≈ 39.4°'), "Inverse sine", ""),]))
SCENES.append(dict(padtop=100, beats=[
    "Which rule should you pick? Use the sine rule when you have a side and its opposite angle, plus one more piece.",
    "Use the cosine rule when you have two sides and the angle between them, or all three sides.",
    "And if there is a right angle, stick with so ca toa. It's quicker."],
  label="Which rule?", layout="center", els=[
  (0, "up",  head("Choosing a rule"), None, ""),
  (0, "pen", P("opposite pair → sine rule", "pen"), "Use the sine", ""),
  (1, "pen", P("two sides and included angle → cosine", "pen"), "cosine rule", ""),
  (1, "pen", P("three sides → cosine", "pen"), "all three sides", ""),
  (2, "pen", P("right angle → SOH CAH TOA", "pen"), "right angle", ""),]))
SCENES.append(dict(padtop=110, beats=[
    "Now, the mistakes that cost marks.",
    "Mistake one. Pairing a side with the wrong angle. Each side goes with the angle facing it.",
    "Mistake two. Rounding halfway through. Keep the full value in your calculator.",
    "Mistake three. Finding an angle and leaving it there when the question asks for a side. Read the question again."],
  label="Mistakes that cost marks", layout="mistakes", els=[
  (0, "up",  MH, None, ""),
  (1, "pen", wrong('side with the next angle'), "wrong angle", ""),
  (1, "pen", right('side with the facing angle'), "facing it", ""),
  (2, "pen", wrong('round halfway'), "Rounding halfway", ""),
  (2, "pen", right('round at the end'), "full value", ""),
  (3, "pen", wrong('stop at the angle'), "leaving it there", ""),
  (3, "pen", right('answer what was asked'), "Read the question", ""),]))
SCENES.append(dict(padtop=0, beats=[
    "Here's an exam style question. In triangle P Q R, angle P is thirty five degrees, angle Q is eighty degrees, and side p is twelve centimetres. Part a. Find angle R. Part b. Find side q. Part c. Find the area of the triangle.",
    "Pause the video and have a go first.",
    "Welcome back. Part a. One hundred and eighty minus thirty five minus eighty is sixty five degrees.",
    "Part b. q equals twelve times sine eighty over sine thirty five.",
    "That's about twenty point six centimetres.",
    "Part c. The area is half times p times q times sine R, which is about one hundred and twelve square centimetres."],
  label="Exam-style question", pause=1, els=[
  (0, "up",  q('Triangle PQR: P = 35°, Q = 80°, p = 12 cm. (a) Angle R. (b) Side q. (c) Area.'), None, ""),
  (2, "pen", L(1, "R = 180° − 35° − 80° = " + hl("65°"), "wl s"), "Part a", ""),
  (3, "pen", L(2, "q = 12 sin 80° ÷ sin 35°", "wl s"), "Part b", ""),
  (4, "pen", L(3, "q ≈ " + hl("20.6 cm"), "wl s"), "twenty point six", ""),
  (5, "pen", L(4, "area = ½ p q sin R", "wl s"), "Part c", ""),
  (5, "stamp", ans('≈ 112 cm²'), "one hundred and twelve", ""),]))
SCENES.append(dict(padtop=150, beats=[
    "So, find a side and its opposite angle, match every other side with the angle facing it, and solve. No pair? Reach for the cosine rule.",
    NEXT],
  label="Summary", layout="center", els=[
  (0, "up",  '<div class="srow"><span class="eq">1</span><span class="sm">find an opposite pair</span></div>', "opposite angle", ""),
  (0, "up",  '<div class="srow"><span class="eq pn">2</span><span class="sm">match side with facing angle</span></div>', "facing it", ""),
  (0, "up",  '<div class="srow"><span class="eq mr">3</span><span class="sm">no pair: cosine rule</span></div>', "cosine rule", ""),
  (1, "stamp", tag('Practice makes it stick'), None, ""),]))

YT = dict(
    title="The Sine Rule: Finding Sides and Angles",
    hook="How to use the sine rule to find sides and angles in triangles without a right angle, and when to use the cosine rule instead.",
    chapters=["The fire lookout problem", "The sine rule", "Finding a side", "Finding an angle",
              "Which rule?", "Common mistakes that cost marks", "Exam-style question", "Summary"],
    covered=["The sine rule", "Finding a side", "Finding an angle", "Sine rule or cosine rule"],
    assumes="SOH CAH TOA and angles in a triangle",
    problems=[(2, "Find the distance from a lookout to a fire."),
              (6, "Find an angle, a side and the area of triangle PQR.")],
    tags=["sine rule", "law of sines", "non right angled triangles", "find a side", "find an angle",
          "sine rule or cosine rule", "trigonometry", "area of a triangle"],
    hashtags=["maths", "trigonometry", "sinerule"],
)
THUMB = dict(title_a="THE ", title_b="SINE RULE", pen="50°, 60°, 500 m apart",
             head="NO RIGHT <span class=\"hlwrap\">ANGLE<b></b></span>", stamp_big="70°", stamp_small="the key")
SHORTS = [dict(title="No right angle? Use this", scenes=[0, 2],
               caption_hook="How far away is the fire?")]
