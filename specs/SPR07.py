"""Circle geometry theorems and their proofs (SPR07)."""
from math import sin, cos, tan, pi, radians, sqrt
from lib import graph, argand, circ, TICK, CROSS, hl, strike, frac, num

ID = "SPR07"
TITLE = "Circle geometry theorems"
FOOTER = "Proof & logic"
def L(n, t, c="wl"): return '<div class="%s">' % c + num(n) + '<span class="pen">' + t + '</span></div>'
def P(t, c="pen huge"): return '<div class="%s">%s</div>' % (c, t)
def mono(t, c="mono"): return '<div class="%s">%s</div>' % (c, t)
def res(t, c="res"): return '<div class="%s">' % c + TICK + '<span class="sm">' + t + '</span></div>'
def bad(t): return '<div class="mrow"><div class="wrong">' + CROSS + '<span class="pen">' + strike(t) + '</span></div></div>'
def good(t): return '<div class="mrow"><div class="right">' + TICK + '<span class="pen">' + t + '</span></div></div>'
def srow(a, b, c=""): return '<div class="srow"><span class="eq %s">%s</span><span class="sm">%s</span></div>' % (c, a, b)
def exam(t): return '<div class="qbox"><span class="tag small">Exam-style</span><span class="qtext">%s</span></div>' % t
def card(eq, g, cap, c=""): return '<div class="card"><div class="eq %s">%s</div>%s<div class="pen sm2">%s</div></div>' % (c, eq, g, cap)
SIGN = "And if you want more practice questions like these, the Show Your Working study guide for your course is linked below. See you in the next one."


O = (3, 3)
def p(d, r=2.4): return (3 + r * cos(radians(d)), 3 + r * sin(radians(d)))
def lab(d, t, r=2.75): x, y = p(d, r); return (x, y - 0.1, t, "middle")
def fig(gid, w, h, segs, pts, labels, xr=(0, 6), yr=(0, 6)):
    """Circle (centre O, radius 2.4) with coloured segments."""
    return argand(gid, w, h, xr, yr, curves=[(circ(3, 3, 2.4), "ink")] + segs, points=pts, labels=labels, axes=("", ""))
E1 = (0.2, 6)
A, B = p(215), p(325)

SCENES = []
SCENES.append(dict(padtop=20, label="The hook", layout="center", beats=[
  "Take two points on a circle, A and B. Now pick a third point, P, up here, and measure the angle A P B.",
  "Slide P along the arc. The lines swing around, the triangle changes shape, and the angle doesn't change at all.",
  "That's not a coincidence. One proof explains it, and that same proof gives you most of circle geometry for free."], els=[
  (0, "up", mono("Proof · circle geometry"), None, ""),
  (0, "up", fig("g0", 560, 540, [([A, p(60), B], "blue"), ([A, p(95), B], "maroon"), ([A, p(130), B], "blue")], [A, B, p(60), p(95), p(130)],
      [lab(215, "A"), lab(325, "B"), lab(60, "P"), lab(95, "P"), lab(130, "P")], E1, E1), "pick a third", ""),
  (1, "stamp", '<div class="tag gap">Same angle, every time</div>', "the angle doesn't", ""),]))
SCENES.append(dict(padtop=80, label="Two facts to start with", beats=[
  "Every proof here leans on two facts you already know.",
  "One. All radii are equal. So if you join two radii with a chord, you get an isosceles triangle, and its base angles are equal.",
  "Two. The exterior angle of a triangle equals the sum of the two opposite interior angles.",
  "So when you're stuck, draw in the radii. It makes isosceles triangles, and they do the work."],
  right=fig("g1", 520, 500, [([O, p(200), p(300), O], "blue")], [O], [(3.1, 3.2, "O", "start"), lab(200, "A"), lab(300, "B"), (1.45, 2.05, "x", "middle"), (3.75, 1.3, "x", "middle")], E1, E1), right_beat=1, right_at="All radii", els=[
  (1, "pen", L(1, "OA = OB: isosceles"), "All radii", ""),
  (1, "pen", L(2, "base angles equal"), "its base angles", ""),
  (2, "pen", L(3, "exterior angle = sum of the<br>two opposite interior angles"), "The exterior angle", ""),
  (3, "up", '<div class="mid gap">Stuck? ' + hl("Draw the radii.") + '</div>', "draw in the radii", ""),]))
SCENES.append(dict(padtop=60, label="Proof 1 · angle at the centre", beats=[
  "Here's the big one. The angle at the centre is twice the angle at the circumference, standing on the same arc.",
  "Draw the line from P through the centre O, and out to Q. That splits the angle at P into two pieces. Call them x and y.",
  "O A and O P are both radii. So triangle O A P is isosceles, and the angle at A is x as well.",
  "Angle A O Q is an exterior angle of that triangle. So it's x plus x. Two x.",
  "The other side works the same way. Angle B O Q is two y.",
  "Add them. Angle A O B is two x plus two y, which is twice x plus y. And x plus y is the whole angle at P. Done.",
  "If the centre falls outside the angle at P, you subtract instead of add, but the result is the same."],
  right=fig("g2", 560, 560, [([p(215), p(100), p(325)], "blue"), ([p(215), O, p(325)], "maroon"), ([p(100), p(280)], "ink")], [O, p(215), p(325), p(100), p(280)],
      [lab(215, "A"), lab(325, "B"), lab(100, "P"), lab(280, "Q"), (3.12, 3.12, "O", "start"), (2.33, 4.4, "x", "middle"), (2.92, 4.4, "y", "middle"), (1.5, 2.2, "x", "middle"), (4.45, 2.2, "y", "middle")], E1, E1), right_beat=1, right_at="Draw the line", els=[
  (0, "up", '<div class="sm">Prove: ∠AOB = 2 × ∠APB</div>', "is twice", ""),
  (1, "pen", L(1, "draw POQ: &nbsp;∠APB = x + y", "wl s"), "Call them x", ""),
  (2, "pen", L(2, "OA = OP: &nbsp;∠OAP = x", "wl s"), "the angle at A", ""),
  (3, "pen", L(3, "∠AOQ = 2x &nbsp;(exterior angle)", "wl s"), "So it's x plus x", ""),
  (4, "pen", L(4, "∠BOQ = 2y", "wl s"), "Angle B O Q", ""),
  (5, "pen", L(5, "∠AOB = 2x + 2y = 2(x + y)", "wl s"), "is two x plus", ""),
  (5, "up", res("∠AOB = 2 × ∠APB"), "Done", ""),]))
SCENES.append(dict(padtop=20, label="Three results for free", layout="cards", beats=[
  "Now watch what comes free.",
  "If A B is a diameter, the angle at the centre is a straight line. One hundred and eighty degrees. Half of that is ninety. So the angle in a semicircle is a right angle.",
  "Take two points on the same side of A B. Both angles are half of the same angle at the centre. So angles in the same segment are equal.",
  "Now four points on the circle. That's a cyclic quadrilateral. The two angles at the centre make a full turn, three hundred and sixty degrees. Half of that is one hundred and eighty. So opposite angles add to one hundred and eighty."], els=[
  (0, "up", '<div class="mid">All from the same theorem</div>', None, ""),
  (1, "card", card("90°", fig("c1", 440, 360, [([p(180), p(0)], "ink"), ([p(180), p(65), p(0)], "blue")], [O], [lab(180, "A", 2.8), lab(0, "B", 2.8), lab(65, "P")], E1, E1), "semicircle"), None, ""),
  (2, "card", card("equal", fig("c2", 440, 360, [([A, p(60), B], "blue"), ([A, p(120), B], "maroon")], [], [lab(215, "A"), lab(325, "B"), lab(60, "P"), lab(120, "Q")], E1, E1), "same segment", "pn"), None, ""),
  (3, "card", card("x + y = 180°", fig("c3", 440, 360, [([p(310), O, p(100)], "ink"), ([p(200), p(310), p(20), p(100), p(200)], "blue")], [O], [(1.15, 2.4, "x", "middle"), (4.8, 3.6, "y", "middle")], E1, E1), "cyclic quadrilateral", "mr"), None, ""),
  (3, "up", '<div class="sm gap">' + hl("Each angle is half of the angle at the centre.") + '</div>', "Half of that is one hundred and eighty", ""),]))
SCENES.append(dict(padtop=70, label="Tangents and chords", beats=[
  "Next, tangents. A tangent touches the circle once, and it's perpendicular to the radius at that point. We'll take that one as known.",
  "Now draw two tangents from the same outside point T, touching at A and B. Prove that T A equals T B.",
  "Draw the radii O A and O B, and join O T. You get two right angled triangles.",
  "They share the hypotenuse, O T. And O A equals O B, because they're radii. So they're congruent, by R H S.",
  "So the matching sides are equal. T A equals T B.",
  "The same R H S idea proves that a line from the centre, perpendicular to a chord, cuts the chord in half."],
  right=argand("g3", 640, 480, (0.3, 9.4), (0.3, 5.8), curves=[(circ(3, 3, 2.4), "ink"), ([p(60), (7.8, 3), p(-60)], "blue"), ([p(60), O, p(-60)], "maroon"), ([O, (7.8, 3)], "ink")], points=[O, p(60), p(-60), (7.8, 3)],
      labels=[(2.75, 2.9, "O", "end"), (4.35, 5.4, "A", "start"), (4.35, 0.55, "B", "start"), (8.05, 2.9, "T", "start")]), right_beat=1, right_at="Now draw two", els=[
  (0, "pen", L(1, "tangent ⊥ radius"), "it's perpendicular", ""),
  (2, "pen", L(2, "∠OAT = ∠OBT = 90°"), "two right angled", ""),
  (3, "pen", L(3, "OT shared, &nbsp;OA = OB (radii)"), "They share the", ""),
  (3, "pen", L(4, "△OAT ≡ △OBT (RHS)"), "So they're congruent", ""),
  (4, "up", res("TA = TB"), "T A equals T B", ""),
  (5, "up", '<div class="sm gap">Also RHS: a perpendicular from O bisects a chord.</div>', "cuts the chord", ""),]))
SCENES.append(dict(padtop=70, label="Example · find the angle", beats=[
  "Let's use them. The tangents from T touch the circle at A and B, and angle A T B is fifty degrees. C is on the major arc. Find angle A C B.",
  "There's nothing linking T and C directly. So go through the centre.",
  "Look at the quadrilateral O A T B. It has two right angles, because each tangent is perpendicular to its radius.",
  "The four angles add to three hundred and sixty. So angle A O B is three sixty, minus ninety, minus ninety, minus fifty. One hundred and thirty degrees.",
  "The angle at C stands on the same arc A B. So it's half of that. Sixty five degrees."],
  right=argand("g4", 640, 480, (0.2, 9), (0.3, 5.8), curves=[(circ(3, 3, 2.4), "ink"), ([p(65), (3 + 2.4 / cos(radians(65)), 3), p(-65)], "blue"), ([p(65), O, p(-65)], "maroon"), ([p(65), p(170), p(-65)], "ink")], points=[O, p(65), p(-65), p(170)],
      labels=[(3.25, 2.9, "O", "start"), (4.1, 5.45, "A", "start"), (4.15, 0.4, "B", "start"), (8.7, 3.15, "T", "middle"), (0.45, 3.4, "C", "end"), (8, 2.88, "50°", "end")]), right_beat=0, right_at="The tangents from", els=[
  (0, "up", '<div class="sm">∠ATB = 50°. Find ∠ACB.</div>', "Find angle", ""),
  (2, "pen", L(1, "∠OAT = ∠OBT = 90°<br>(tangent ⊥ radius)", "wl s"), "It has two", ""),
  (3, "pen", L(2, "∠AOB = 360° − 90° − 90° − 50°", "wl s"), "So angle A O B", ""),
  (3, "pen", L(3, "= " + hl("130°"), "wl s"), "One hundred and thirty", ""),
  (4, "up", res("∠ACB = <b>65°</b> &nbsp;(half the angle at the centre)"), "Sixty five", ""),]))
SCENES.append(dict(padtop=70, label="Back to the hook", beats=[
  "Back to the sliding point P. Draw the radii to A and B.",
  "The angle A O B, at the centre, depends only on A and B. They don't move, so it doesn't change.",
  "And the angle at P is always half of the angle at the centre. Join P to O and extend it, just like the first proof. You get two isosceles triangles, and the exterior angles at the centre are exactly double.",
  "Half of something fixed is fixed. So wherever P goes on that arc, the angle is the same."],
  right=fig("g5", 560, 560, [([A, p(60), B], "blue"), ([A, p(130), B], "blue"), ([A, O, B], "maroon")], [O, A, B, p(60), p(130)], [lab(215, "A"), lab(325, "B"), lab(60, "P"), lab(130, "P"), (2.75, 2.93, "O", "end"), (3, 2.45, "110°", "middle")], E1, E1), right_beat=0, right_at="Draw the radii", els=[
  (1, "pen", L(1, "∠AOB is fixed"), "They don't move", ""),
  (2, "pen", L(2, "∠APB = (1/2) × ∠AOB"), "is always half", ""),
  (3, "up", res("∠APB never changes"), "the angle is the same", ""),
  (3, "up", '<div class="sm gap">Here: ∠AOB = 110°, so ∠APB = 55°.</div>', "the angle is the same", ""),]))
SCENES.append(dict(padtop=80, label="Mistakes that cost marks", layout="mistakes", beats=[
  "Now, the mistakes that cost marks.",
  "Mistake one. Using the wrong arc. Angle A O B is one hundred degrees, and P is on the short arc between A and B. Students say the angle at P is fifty.",
  "But P is on the other side, so it stands on the long way round. That's two hundred and sixty degrees at the centre. Half is one hundred and thirty.",
  "Mistake two. Leaving out reasons. A line like angle A C B equals sixty five degrees isn't a proof.",
  "Every line needs a reason in brackets. The name of the theorem is enough."], els=[
  (0, "up", '<div class="mid mr">Mistakes that cost marks</div>', None, ""),
  (1, "up", '<div class="mono gap" style="text-transform:none">MISTAKE 1 · ∠AOB = 100°, P on the minor arc</div>', None, ""),
  (1, "pen", bad("∠APB = 50°"), "Students say", ""),
  (2, "pen", good("∠APB = 260° ÷ 2 = 130°"), "Half is one", ""),
  (3, "up", mono("Mistake 2 · no reasons", "mono gap"), None, ""),
  (3, "pen", bad("∠ACB = 65°"), "A line like", ""),
  (4, "pen", good("∠ACB = 65° (angle at centre)"), "Every line needs", ""),]))
SCENES.append(dict(padtop=0, label="Exam-style question", pause=1, beats=[
  "Here's an exam style question. The line T A is a tangent to a circle at A. A B is a chord, and C is on the circle, on the other side of the chord from T. Angle T A B is acute. Prove that angle T A B equals angle A C B.",
  "Pause the video and have a go first.",
  "Welcome back. This is called the alternate segment theorem. Start by drawing the radii, O A and O B, and let angle T A B be x.",
  "The tangent is perpendicular to the radius. So angle O A B is ninety minus x.",
  "O A equals O B, so triangle O A B is isosceles, and angle O B A is ninety minus x too.",
  "The angles in the triangle add to one eighty. So angle A O B is one eighty, minus two lots of ninety minus x. That's two x.",
  "The angle at C is half the angle at the centre. So it's x, the same as angle T A B."],
  right=argand("g6", 540, 480, (0.2, 6.6), (0, 5.8), curves=[(circ(3, 3, 2.4), "ink"), ([(0.6, 0.6), (6.3, 0.6)], "maroon"), ([p(270), p(20), p(130), p(270)], "blue"), ([p(270), O, p(20)], "ink")], points=[O, p(270), p(20), p(130)],
      labels=[(3, 0.15, "A", "middle"), (6.2, 0.75, "T", "middle"), (5.45, 3.85, "B", "start"), (1.3, 5, "C", "end"), (2.8, 3.1, "O", "end"), (3.75, 0.85, "x", "middle")], axes=("", "")).replace('class="axis"', 'class="axis" style="display:none"'), right_beat=2, right_at="Start by drawing", els=[
  (0, "up", exam("TA is a tangent at A, AB is a chord, and ∠TAB is acute. C is on the circle, on the other side of AB from T. Prove ∠TAB = ∠ACB."), None, ""),
  (2, "pen", L(1, "let ∠TAB = x", "wl s"), "let angle", ""),
  (3, "pen", L(2, "∠OAB = 90° − x &nbsp;(tangent ⊥ radius)", "wl s"), "So angle O A B", ""),
  (4, "pen", L(3, "∠OBA = 90° − x &nbsp;(OA = OB)", "wl s"), "angle O B A", ""),
  (5, "pen", L(4, "∠AOB = 180° − 2(90° − x) = 2x", "wl s"), "So angle A O B", ""),
  (6, "up", res("∠ACB = x = ∠TAB &nbsp;(angle at centre)", "res s"), "So it's x", ""),]))
SCENES.append(dict(padtop=130, label="Summary", layout="center", beats=[
  "So, draw the radii and look for isosceles triangles. The angle at the centre is twice the angle at the circumference, and that gives you the semicircle, the same segment, and cyclic quadrilaterals. For tangents, start with the right angle. And give a reason for every line.",
  "Next up is compound and double angle formulas.",
  SIGN], els=[
  (0, "up", '<div class="big">' + hl("Draw the radii.") + '</div>', None, ""),
  (0, "up", srow("centre", "= 2 × circumference"), "The angle at the centre", ""),
  (0, "up", srow("cyclic", "opposite angles add to 180°", "pn"), "and cyclic", ""),
  (0, "up", srow("tangent", "90° to the radius", "mr"), "For tangents", ""),
  (1, "stamp", '<div class="tag gap">Next up: Double angle formulas →</div>', None, ""),]))

YT = dict(title="Circle Geometry Theorems: 1 Proof Gives You 4",
    hook="Circle geometry theorems with full proofs: the angle at the centre, angles in a semicircle and the same segment, cyclic quadrilaterals, tangents, and the alternate segment theorem.",
    chapters=["The angle that never changes", "Two facts to start with", "Proof: angle at the centre", "Semicircle, same segment, cyclic quadrilaterals", "Tangents and chords", "Example: tangents and an angle",
              "Back to the moving point", "Common mistakes that cost marks", "Exam-style question: alternate segment theorem", "Summary"],
    covered=["Proving the angle at the centre theorem", "Angles in a semicircle and in the same segment", "Opposite angles of a cyclic quadrilateral", "Tangents from an external point", "Proving the alternate segment theorem"],
    assumes="angles in triangles and congruent triangles",
    problems=[(2, "Prove that the angle at the centre is twice the angle at the circumference."), (4, "Prove that two tangents from the same point are equal in length."),
              (5, "Tangents from T touch a circle at A and B, and angle ATB is 50°. C is on the major arc. Find angle ACB."), (8, "Prove the alternate segment theorem.")],
    tags=["circle geometry", "circle theorems", "circle theorems proof", "angle at the centre", "cyclic quadrilateral", "alternate segment theorem", "tangent to a circle", "geometric proof",
          "specialist maths"],
    hashtags=["maths", "geometry", "circletheorems"])
THUMB = dict(title_a="CIRCLE", title_b="GEOMETRY", pen="∠AOB = 2 × ∠APB",
    head='DRAW THE<br><span class="hlwrap">RADII<b></b></span>', stamp_big="2×", stamp_small="centre")
SHORTS = [dict(title="Move the point. The angle won't change", scenes=[0, 6], caption_hook="Slide P around the circle. Watch the angle.")]
