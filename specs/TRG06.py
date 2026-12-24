"""Angle sum and difference identities (TRG06)."""
from lib import TICK, CROSS, hl, strike, frac, num

ID = "TRG06"
TITLE = "Angle sum and difference identities"
FOOTER = "Trig functions"

def L(n, t, c="wl"): return '<div class="%s">' % c + num(n) + '<span class="pen">' + t + '</span></div>'
def P(t, c="pen huge"): return '<div class="%s">%s</div>' % (c, t)
def S(n, t, px=42): return '<div class="wl s">' + num(n) + '<span class="pen" style="font-size:%dpx">' % px + t + '</span></div>'
R2, R3, R6 = "√2", "√3", "√6"
ANS75 = frac("√6 + √2", "4")

SCENES = []
SCENES.append(dict(padtop=140, beats=[
    "Find the exact value of sine seventy five degrees. No calculator.",
    "Here's the tempting move. Seventy five is forty five plus thirty, so add sine forty five and sine thirty. That gives root two plus one, all over two.",
    "That's about one point two one. But sine can never be bigger than one. So that answer is wrong.",
    "The fix is one formula, the angle sum identity. By the end of this video you'll get the exact value in three lines."],
  label="The hook", layout="center", els=[
  (0, "up",  '<div class="mono">Exact values · no calculator</div>', None, ""),
  (0, "pen", P("sin 75° = ?"), "sine seventy five", ""),
  (1, "pen", '<div class="pen mr">' + strike("sin 45° + sin 30° = " + frac("√2 + 1", "2")) + '</div>', "add sine forty five", ""),
  (2, "up",  '<div class="sm mr">≈ 1.21 &gt; 1 · impossible for sine</div>', "never be bigger than one", ""),
  (3, "stamp", '<div class="tag">Don\'t add the sines.</div>', "The fix", ""),
  (3, "up",  '<div class="mono gap">The angle sum identity · 3 lines</div>', "three lines", ""),]))
SCENES.append(dict(padtop=110, beats=[
    "Here are the identities. Sine of A plus or minus B equals sine A cos B, plus or minus cos A sine B.",
    "Sine mixes the functions, sine cos then cos sine, and it keeps the same sign as the angle.",
    "Cos of A plus or minus B equals cos A cos B, minus or plus sine A sine B.",
    "Cos keeps the functions together, cos cos then sine sine, and it flips the sign. A plus inside gives a minus outside.",
    "These come from the distance between two points on the unit circle. You don't need the proof today, but you do need the signs exactly right."],
  label="The identities", layout="center", els=[
  (0, "up",  '<div class="mono">Angle sum and difference identities</div>', None, ""),
  (0, "pen", P("sin(A ± B) = sin A cos B ± cos A sin B", "pen"), "Sine of A plus or minus B", ""),
  (1, "up",  '<div class="sm">sine: mixed · ' + hl('same sign') + '</div>', "keeps the same sign", ""),
  (2, "pen", P("cos(A ± B) = cos A cos B ∓ sin A sin B", "pen"), "Cos of A plus or minus B", ""),
  (3, "up",  '<div class="sm">cos: together · ' + hl('sign flips') + '</div>', "flips the sign", ""),]))
SCENES.append(dict(padtop=30, beats=[
    "Tan has its own version, and it comes straight from the other two. Tan of A plus B is sine of A plus B, over cos of A plus B.",
    "Expand both, then divide every term, top and bottom, by cos A cos B.",
    "Sine A cos B over cos A cos B is tan A. Cos A sine B over cos A cos B is tan B. On the bottom you get one, minus tan A tan B.",
    "So tan of A plus or minus B equals tan A plus or minus tan B, all over one, minus or plus tan A tan B. Same sign on top, opposite sign underneath."],
  label="The tan identity", els=[
  (0, "up",  '<div class="mono">The tan identity</div>', None, ""),
  (0, "pen", S(1, "tan(A + B) = " + frac("sin(A + B)", "cos(A + B)")), "Tan of A plus B is", ""),
  (1, "pen", S(2, "= " + frac("sin A cos B + cos A sin B", "cos A cos B − sin A sin B") + " &nbsp;÷ cos A cos B"), "Expand both", ""),
  (2, "pen", S(3, "= " + frac("tan A + tan B", "1 − tan A tan B")), "On the bottom", ""),
  (3, "up",  '<div class="sm">' + hl("tan(A ± B) = " + frac("tan A ± tan B", "1 ∓ tan A tan B")) + '</div>', "So tan of A plus or minus B", ""),]))
SCENES.append(dict(padtop=110, beats=[
    "Let's use them. Find the exact value of cos fifteen degrees.",
    "Write fifteen as two angles you know exactly. Forty five minus thirty.",
    "Cos of a difference, so the sign flips to a plus. Cos forty five cos thirty, plus sine forty five sine thirty.",
    "Substitute the exact values. Root two on two, times root three on two, plus root two on two, times a half.",
    "That's root six on four, plus root two on four. So cos fifteen degrees is root six plus root two, all over four."],
  label="Example 1", els=[
  (0, "up",  '<div class="mono">Example 1 · exact value</div>', None, ""),
  (0, "pen", P("cos 15°"), "cos fifteen degrees", ""),
  (1, "pen", L(1, "= cos(45° − 30°)"), "Forty five minus thirty", ""),
  (2, "pen", L(2, "= cos 45° cos 30° + sin 45° sin 30°"), "Cos forty five cos thirty", ""),
  (3, "pen", L(3, "= " + frac(R2, "2") + " · " + frac(R3, "2") + " + " + frac(R2, "2") + " · " + frac("1", "2")), "Substitute", ""),
  (4, "pen", L(4, "= " + frac(R6, "4") + " + " + frac(R2, "4") + " = " + hl(ANS75)), "That's root six on four", ""),]))
SCENES.append(dict(padtop=0, beats=[
    "Now radians. Find the exact value of tan pi on twelve.",
    "Pi on twelve is pi on three minus pi on four. Check it. Four twelfths minus three twelfths is one twelfth.",
    "Use the tan identity with a minus. Tan pi on three minus tan pi on four, over one plus tan pi on three tan pi on four.",
    "That's root three minus one, over one plus root three.",
    "Rationalise the denominator. Multiply top and bottom by root three minus one. The top becomes four minus two root three, and the bottom becomes two.",
    "Divide by two. Tan pi on twelve is two minus root three."],
  label="Example 2", els=[
  (0, "up",  '<div class="mono">Example 2 · radians</div>', None, ""),
  (0, "pen", P("tan(π/12)", "pen"), "tan pi on twelve", ""),
  (1, "pen", S(1, frac("π", "12") + " = " + frac("π", "3") + " − " + frac("π", "4")), "pi on three minus", ""),
  (2, "pen", S(2, "= " + frac("tan(π/3) − tan(π/4)", "1 + tan(π/3) tan(π/4)")), "Use the tan identity", ""),
  (3, "pen", S(3, "= " + frac("√3 − 1", "1 + √3")), "root three minus one", ""),
  (4, "pen", S(4, "= " + frac("(√3 − 1)²", "3 − 1") + " = " + frac("4 − 2√3", "2")), "Rationalise", ""),
  (5, "pen", S(5, "= " + hl("2 − √3")), "two minus root three", ""),]))
SCENES.append(dict(padtop=0, beats=[
    "Back to sine seventy five degrees. Seventy five is forty five plus thirty.",
    "Sine of a sum keeps the plus. Sine forty five cos thirty, plus cos forty five sine thirty.",
    "That's root two on two, times root three on two, plus root two on two, times a half.",
    "Root six on four, plus root two on four. So sine seventy five degrees is root six plus root two, all over four.",
    "That's about zero point nine six six, safely below one. And notice it's the same as cos fifteen degrees. That's no accident. Seventy five and fifteen add to ninety, so the sine of one is the cos of the other."],
  label="Back to the hook", els=[
  (0, "up",  '<div class="mono">Back to the hook</div>', None, ""),
  (0, "pen", S(1, "sin 75° = sin(45° + 30°)"), "Seventy five is", ""),
  (1, "pen", S(2, "= sin 45° cos 30° + cos 45° sin 30°"), "Sine forty five cos thirty", ""),
  (2, "pen", S(3, "= " + frac(R2, "2") + " · " + frac(R3, "2") + " + " + frac(R2, "2") + " · " + frac("1", "2")), "That's root two on two", ""),
  (3, "pen", S(4, "= " + frac(R6, "4") + " + " + frac(R2, "4")), "Root six on four", ""),
  (3, "stamp", '<div class="answer">' + hl("sin 75° = " + ANS75) + '</div>', "So sine seventy five", ""),
  (4, "up",  '<div class="res">' + TICK + '<span class="sm">≈ 0.966 · same as cos 15°, since 75° + 15° = 90°</span></div>', "safely below one", ""),]))
SCENES.append(dict(padtop=0, beats=[
    "Exam questions also give you the ratios instead of the angles. A and B are acute, sine A is three fifths, and cos B is five thirteenths. Find sine of A plus B, and cos of A plus B.",
    "First, find the missing ratios. A is acute with sine three fifths, so a three, four, five triangle gives cos A equals four fifths. And a five, twelve, thirteen triangle gives sine B equals twelve thirteenths.",
    "Sine of A plus B is sine A cos B plus cos A sine B. Three fifths times five thirteenths, plus four fifths times twelve thirteenths. That's fifteen sixty fifths plus forty eight sixty fifths, which is sixty three sixty fifths.",
    "Cos of A plus B is cos A cos B minus sine A sine B. Four fifths times five thirteenths, minus three fifths times twelve thirteenths. That's twenty sixty fifths minus thirty six sixty fifths, which is negative sixteen sixty fifths.",
    "Sine positive, cos negative. So A plus B is obtuse, between ninety and a hundred and eighty degrees, even though A and B are both acute."],
  label="Example 3", els=[
  (0, "up",  '<div class="mono">Example 3 · given the ratios</div>', None, ""),
  (0, "up",  '<div class="sm">A, B acute · sin A = ' + frac("3", "5") + ' · cos B = ' + frac("5", "13") + '</div>', "sine A is three fifths", ""),
  (1, "pen", S(1, "cos A = " + frac("4", "5") + " &nbsp;·&nbsp; sin B = " + frac("12", "13")), "find the missing ratios", ""),
  (2, "pen", S(2, "sin(A + B) = " + frac("3", "5") + "·" + frac("5", "13") + " + " + frac("4", "5") + "·" + frac("12", "13") + " = " + frac("15 + 48", "65") + " = " + hl(frac("63", "65"))), "Three fifths times", ""),
  (3, "pen", S(3, "cos(A + B) = " + frac("4", "5") + "·" + frac("5", "13") + " − " + frac("3", "5") + "·" + frac("12", "13") + " = " + frac("20 − 36", "65") + " = " + hl("−" + frac("16", "65"))), "Four fifths times", ""),
  (4, "up",  '<div class="res">' + TICK + '<span class="sm">sin positive, cos negative → A + B is obtuse</span></div>', "Sine positive", ""),]))
SCENES.append(dict(padtop=0, beats=[
    "Now, the mistakes that cost marks.",
    "Mistake one. Splitting sine of a sum into a sum of sines. Sine of thirty plus sixty is not sine thirty plus sine sixty.",
    "Check it. Sine ninety is one, but sine thirty plus sine sixty is one plus root three, all over two, which is about one point three seven. The identity gets it right. Sine thirty cos sixty, plus cos thirty sine sixty, is a quarter plus three quarters, which is one.",
    "Mistake two. Keeping the plus sign in cos of A plus B.",
    "Cos flips the sign. Cos of A plus B is cos A cos B, minus sine A sine B. Try A and B both forty five degrees. Cos ninety is zero, and a half minus a half is zero. With a plus, you'd get one."],
  label="Mistakes that cost marks", layout="mistakes", els=[
  (0, "up",  '<div class="mid mr">Mistakes that cost marks</div>', None, ""),
  (1, "up",  '<div class="mono ">Mistake 1 · splitting the sine</div>', None, ""),
  (1, "pen", '<div class="mrow"><div class="wrong">' + CROSS + '<span class="pen" style="font-size:50px">' + strike('sin(30° + 60°) = sin 30° + sin 60°') + '</span></div></div>', "is not sine thirty", ""),
  (2, "up",  '<div class="sm mr">sin 90° = 1, but ' + "(1 + √3) ÷ 2" + ' ≈ 1.37</div>', "Check it", ""),
  (2, "pen", '<div class="mrow"><div class="right">' + TICK + '<span class="pen" style="font-size:50px">sin 30° cos 60° + cos 30° sin 60° = ¼ + ¾ = 1</span></div></div>', "The identity gets it right", ""),
  (3, "up",  '<div class="mono ">Mistake 2 · the cos sign</div>', None, ""),
  (3, "pen", '<div class="mrow"><div class="wrong">' + CROSS + '<span class="pen" style="font-size:50px">' + strike('cos(A + B) = cos A cos B + sin A sin B') + '</span></div></div>', "Keeping the plus sign", ""),
  (4, "pen", '<div class="mrow"><div class="right">' + TICK + '<span class="pen" style="font-size:50px">cos(A + B) = cos A cos B − sin A sin B</span></div></div>', "Cos flips the sign", ""),
  (4, "up",  '<div class="sm">A = B = 45°: cos 90° = 0 = ½ − ½ · with + you\'d get 1</div>', "Try A and B", ""),]))
SCENES.append(dict(padtop=0, beats=[
    "Here's an exam style question. Prove that sine of x plus y, times sine of x minus y, equals sine squared x, minus sine squared y.",
    "Pause the video and have a go first.",
    "Welcome back. Start with the left hand side and expand both brackets with the identities. Sine x cos y plus cos x sine y, times sine x cos y minus cos x sine y.",
    "That's a difference of two squares. Sine squared x cos squared y, minus cos squared x sine squared y.",
    "The right hand side only has sines, so swap the cos squareds using cos squared equals one minus sine squared.",
    "Expand. Sine squared x, minus sine squared x sine squared y, minus sine squared y, plus sine squared x sine squared y.",
    "The middle terms cancel, leaving sine squared x minus sine squared y. That's the right hand side, so the identity is proved."],
  label="Exam-style question", pause=1, els=[
  (0, "up",  '<div class="qbox"><span class="tag small">Exam-style</span><span class="qtext">Prove that sin(x + y) sin(x − y) = sin²x − sin²y.</span></div>', None, ""),
  (2, "pen", L(1, "LHS = (sin x cos y + cos x sin y)(sin x cos y − cos x sin y)", "wl s"), "expand both brackets", ""),
  (3, "pen", L(2, "= sin²x cos²y − cos²x sin²y", "wl s"), "difference of two squares", ""),
  (4, "pen", L(3, "= sin²x(1 − sin²y) − (1 − sin²x) sin²y", "wl s"), "swap the cos squareds", ""),
  (5, "pen", L(4, "= sin²x − sin²x sin²y − sin²y + sin²x sin²y", "wl s"), "Expand", ""),
  (6, "pen", L(5, "= sin²x − sin²y = RHS", "wl s"), "The middle terms cancel", ""),
  (6, "stamp", '<div class="answer">' + hl("Proved " + "∎") + '</div>', "identity is proved", ""),]))
SCENES.append(dict(padtop=140, beats=[
    "So, the angle sum and difference identities. Sine mixes the functions and keeps the sign. Cos keeps them together and flips the sign. Tan has the same sign on top and the opposite sign underneath.",
    "Next up in the playlist is compound and double angle formulas, which drop straight out of these when you make A and B the same angle.",
    "And if you want more practice questions like these, the Show Your Working study guide for your course is linked below. See you in the next one."],
  label="Summary", layout="center", els=[
  (0, "up",  '<div class="srow"><span class="eq">sin(A ± B)</span><span class="sm">sin A cos B ± cos A sin B</span></div>', "Sine mixes", ""),
  (0, "up",  '<div class="srow"><span class="eq pn">cos(A ± B)</span><span class="sm">cos A cos B ∓ sin A sin B</span></div>', "Cos keeps them", ""),
  (0, "up",  '<div class="srow"><span class="eq mr">tan(A ± B)</span><span class="sm">' + frac("tan A ± tan B", "1 ∓ tan A tan B") + '</span></div>', "Tan has the same sign", ""),
  (1, "stamp", '<div class="tag gap">Next up: Compound and double angle formulas →</div>', None, ""),]))

YT = dict(
    title="Angle Sum Identities: Exact sin 75° in 3 Lines",
    hook="How to use the angle sum and difference identities for sin(A ± B), cos(A ± B) and tan(A ± B) to find exact values like sin 75°, cos 15° and tan(π/12), and to prove trig identities.",
    chapters=["The sin 75° trap", "The sin and cos identities", "The tan identity",
              "Example 1: cos 15°", "Example 2: tan(π/12)", "Back to the hook: sin 75°",
              "Example 3: given sin A and cos B", "Common mistakes that cost marks", "Exam-style proof", "Summary"],
    covered=["sin(A ± B) and cos(A ± B), and how to remember the signs",
             "Deriving tan(A ± B) from the sin and cos identities",
             "Exact values of non-standard angles in degrees and radians",
             "Finding sin(A + B) and cos(A + B) from given ratios",
             "Proving an identity with the compound angle formulas"],
    assumes="exact values of 30°, 45° and 60° and the Pythagorean identity",
    problems=[(3, "Find the exact value of cos 15°."), (4, "Find the exact value of tan(π/12)."),
              (5, "Find the exact value of sin 75°."),
              (6, "A and B are acute, sin A = 3/5 and cos B = 5/13. Find sin(A + B) and cos(A + B)."),
              (8, "Prove that sin(x + y) sin(x − y) = sin²x − sin²y.")],
    tags=["angle sum identities", "compound angle formulas", "sin(A+B)", "cos(A-B)", "tan(A+B)", "exact value sin 75",
          "sum and difference identities", "trig identities", "trigonometry"],
    hashtags=["maths", "trigonometry", "identities"],
)
THUMB = dict(title_a="ANGLE SUM ", title_b="IDENTITIES", pen="sin 75° = ?",
             head="DON'T <span class=\"strike\">ADD<b></b></span> <span class=\"hlwrap\">THE SINES<b></b></span>",
             stamp_big="A ± B", stamp_small="exact")
SHORTS = [dict(title="Don't add the sines: exact sin 75°", scenes=[0, 5],
               caption_hook="sin 75° is NOT sin 45° + sin 30°.")]
