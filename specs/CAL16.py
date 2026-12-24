"""Small changes: the increments formula (CAL16)."""
from lib import graph, TICK, CROSS, hl, strike, frac, num

ID = "CAL16"
TITLE = "Small changes: the increments formula"
FOOTER = "Differential calculus"

def L(n, t, c="wl"): return '<div class="%s">' % c + num(n) + '<span class="pen">' + t + '</span></div>'
def P(t, c="pen huge"): return '<div class="%s">%s</div>' % (c, t)
DYDX = frac("dy", "dx")
INC = "δy ≈ " + DYDX + " × δx"

SCENES = []
SCENES.append(dict(padtop=150, beats=[
    "A circle's radius grows from ten centimetres to ten point one centimetres. Roughly how much does its area grow?",
    "You could square ten point one, subtract, and multiply by pi. That's slow, and it gets much worse with messier functions.",
    "There's a shortcut that uses the derivative. One multiplication, and by the end of this video you'll do it in your head."],
  label="The hook", layout="center", els=[
  (0, "up",  '<div class="mono">Small changes · estimate it</div>', None, ""),
  (0, "pen", P("r: 10 cm → 10.1 cm"), "radius grows", ""),
  (0, "up",  '<div class="mid">How much does the area grow?</div>', "Roughly how much", ""),
  (1, "up",  '<div class="sm mr">π(10.1² − 10²) = ? · slow</div>', "square ten point one", ""),
  (2, "stamp", '<div class="tag">Use the derivative.</div>', "shortcut", ""),
  (2, "up",  '<div class="big gap">' + hl(INC) + '</div>', "One multiplication", ""),]))
SCENES.append(dict(padtop=60, beats=[
    "Here's the idea. Zoom in close to a point on a smooth curve, and the curve looks almost exactly like its tangent.",
    "Now let x change by a small amount. We call it delta x. The Greek letter delta means a small change.",
    "The change in y is delta y. Along the tangent, rise over run is the gradient, so delta y over delta x is close to d y d x.",
    "Multiply both sides by delta x. Delta y is approximately d y d x, times delta x. That's the increments formula.",
    "It's an estimate, not an exact answer, and it gets better the smaller delta x is. Always work out d y d x at the starting value of x."],
  label="The idea", right=graph("g1", 620, 560, (0, 2), (-0.5, 4), [(lambda x: x * x, "ink"), (lambda x: 2 * x - 1, "maroon")], points=[(1, 1)]),
  right_beat=0, right_at="Zoom in close", els=[
  (0, "up",  '<div class="mono">Curve ≈ tangent, close up</div>', None, ""),
  (1, "pen", L(1, "δx = a small change in x"), "We call it delta x", ""),
  (2, "pen", L(2, frac("δy", "δx") + " ≈ " + DYDX), "rise over run", ""),
  (3, "pen", L(3, hl(INC)), "Multiply both sides", ""),
  (4, "up",  '<div class="sm gap">an estimate · ' + DYDX + ' at the starting x</div>', "an estimate", ""),]))
SCENES.append(dict(padtop=110, beats=[
    "Let's try one. y equals x cubed. Estimate the change in y when x increases from two to two point zero one.",
    "First, the derivative. d y d x equals three x squared. At x equals two, that's three times four, which is twelve.",
    "Next, the small change. Delta x is two point zero one minus two, which is zero point zero one.",
    "So delta y is approximately twelve times zero point zero one, which is zero point one two.",
    "The exact change is two point zero one cubed, minus eight, which is zero point one two zero six zero one. Very close."],
  label="Example 1", els=[
  (0, "up",  '<div class="mono">Example 1 · estimate the change</div>', None, ""),
  (0, "pen", P("y = x³, &nbsp;x: 2 → 2.01"), "y equals x cubed", ""),
  (1, "pen", L(1, DYDX + " = 3x² = 3(2)² = 12"), "three x squared", ""),
  (2, "pen", L(2, "δx = 2.01 − 2 = 0.01"), "Delta x is", ""),
  (3, "pen", L(3, "δy ≈ 12 × 0.01 = " + hl("0.12")), "twelve times", ""),
  (4, "up",  '<div class="res">' + TICK + '<span class="sm">exact: 2.01³ − 8 = 0.120601</span></div>', "The exact change", ""),]))
SCENES.append(dict(padtop=110, beats=[
    "You can also use it to estimate a value. Estimate the square root of sixteen point two, without a calculator.",
    "Pick a nearby value you know exactly. The square root of sixteen is four. So y equals root x, x equals sixteen, and delta x is zero point two.",
    "y equals x to the power of a half, so d y d x is one over two root x. At x equals sixteen, that's one over eight.",
    "Delta y is approximately one eighth times zero point two, which is zero point zero two five.",
    "So the square root of sixteen point two is about four plus zero point zero two five, which is four point zero two five. A calculator gives four point zero two four nine, to four decimal places."],
  label="Example 2", els=[
  (0, "up",  '<div class="mono">Example 2 · estimate a value</div>', None, ""),
  (0, "pen", P("√16.2 ≈ ?"), "square root of sixteen point two", ""),
  (1, "pen", L(1, "y = √x, &nbsp;x = 16, &nbsp;δx = 0.2"), "Pick a nearby value", ""),
  (2, "pen", L(2, "y = x<sup>1/2</sup> ⇒ " + DYDX + " = " + frac("1", "2√x") + " = " + frac("1", "2 × 4") + " = " + frac("1", "8")), "one over two root x", ""),
  (3, "pen", L(3, "δy ≈ " + frac("1", "8") + " × 0.2 = 0.025"), "one eighth times", ""),
  (4, "pen", L(4, "√16.2 ≈ 4 + 0.025 = " + hl("4.025")), "about four plus", ""),
  (4, "up",  '<div class="res">' + TICK + '<span class="sm">calculator: 4.0249 (4 d.p.)</span></div>', "A calculator gives", ""),]))
SCENES.append(dict(padtop=120, beats=[
    "Back to the circle. Area is pi r squared, so d A d r is two pi r.",
    "At r equals ten, that's twenty pi. And delta r is zero point one.",
    "So delta A is approximately twenty pi times zero point one, which is two pi. About six point two eight square centimetres.",
    "The exact increase is pi times ten point one squared minus a hundred, which is two point zero one pi, about six point three one. One multiplication got us within a few hundredths."],
  label="Back to the hook", els=[
  (0, "up",  '<div class="mono">Back to the hook</div>', None, ""),
  (0, "pen", L(1, "A = πr², &nbsp;" + frac("dA", "dr") + " = 2πr"), "Area is pi r squared", ""),
  (1, "pen", L(2, "r = 10: &nbsp;" + frac("dA", "dr") + " = 20π, &nbsp;δr = 0.1"), "twenty pi", ""),
  (2, "pen", L(3, "δA ≈ 20π × 0.1 = 2π"), "twenty pi times", ""),
  (2, "stamp", '<div class="answer">' + hl("δA ≈ 2π ≈ 6.28 cm²") + '</div>', "About six point two eight", ""),
  (3, "up",  '<div class="res">' + TICK + '<span class="sm">exact: π(10.1² − 100) = 2.01π ≈ 6.31 cm²</span></div>', "The exact increase", ""),]))
SCENES.append(dict(padtop=70, beats=[
    "Exam questions love percentage changes. The radius of a sphere increases by two percent. Estimate the percentage change in its volume.",
    "V equals four thirds pi r cubed, so d V d r is four pi r squared.",
    "A two percent increase means delta r is zero point zero two r. We don't know r, so leave it as a letter.",
    "Delta V is approximately four pi r squared, times zero point zero two r. That's zero point zero eight pi r cubed.",
    "For the percentage, divide by V. Zero point zero eight pi r cubed, over four thirds pi r cubed. The pi r cubed cancels, leaving zero point zero six.",
    "So the volume increases by about six percent. Notice that it's three times two percent, because of the power of three."],
  label="Percentage changes", els=[
  (0, "up",  '<div class="mono">Percentage change</div>', None, ""),
  (0, "up",  '<div class="sm">r increases by 2%. Estimate the % change in V.</div>', "increases by two percent", ""),
  (1, "pen", L(1, "V = " + frac("4", "3") + "πr³, &nbsp;" + frac("dV", "dr") + " = 4πr²"), "four thirds pi r cubed", ""),
  (2, "pen", L(2, "δr = 0.02r"), "zero point zero two r", ""),
  (3, "pen", L(3, "δV ≈ 4πr² × 0.02r = 0.08πr³"), "Delta V is approximately", ""),
  (4, "pen", L(4, frac("δV", "V") + " ≈ " + frac("0.08πr³", "(4/3)πr³") + " = 0.06"), "divide by V", ""),
  (5, "stamp", '<div class="answer">' + hl("≈ 6% increase") + '</div>', "about six percent", ""),]))
SCENES.append(dict(padtop=110, beats=[
    "Now, the mistakes that cost marks.",
    "Mistake one. Multiplying by the new value of x instead of the change. For x going from two to two point zero one, students write twelve times two point zero one.",
    "Delta x is the change, the new value minus the old one. Here that's zero point zero one, so delta y is about twelve times zero point zero one.",
    "Mistake two. Saying a two percent increase in the radius means a two percent increase in the volume.",
    "Use the formula. Delta r is zero point zero two r, and the volume changes by about six percent, not two."],
  label="Mistakes that cost marks", layout="mistakes", els=[
  (0, "up",  '<div class="mid mr">Mistakes that cost marks</div>', None, ""),
  (1, "up",  '<div class="mono gap">Mistake 1 · the new x, not the change</div>', None, ""),
  (1, "pen", '<div class="mrow"><div class="wrong">' + CROSS + '<span class="pen">' + strike('δy ≈ 12 × 2.01') + '</span></div></div>', "students write", ""),
  (2, "pen", '<div class="mrow"><div class="right">' + TICK + '<span class="pen">δx = 2.01 − 2 = 0.01 ⇒ δy ≈ 12 × 0.01</span></div></div>', "Delta x is the change", ""),
  (3, "up",  '<div class="mono gap">Mistake 2 · copying the percentage</div>', None, ""),
  (3, "pen", '<div class="mrow"><div class="wrong">' + CROSS + '<span class="pen">' + strike('r up 2% ⇒ V up 2%') + '</span></div></div>', "Saying a two percent", ""),
  (4, "pen", '<div class="mrow"><div class="right">' + TICK + '<span class="pen">δr = 0.02r ⇒ V up about 6%</span></div></div>', "Use the formula", ""),]))
SCENES.append(dict(padtop=0, beats=[
    "Here's an exam style question. The side of a cube is measured as twenty centimetres, with a possible error of point one of a centimetre. Use the increments formula to estimate the maximum error in the volume, and the percentage error.",
    "Pause the video and have a go first.",
    "Welcome back. V equals x cubed, so d V d x is three x squared.",
    "At x equals twenty, that's three times four hundred, which is twelve hundred.",
    "The error in x is delta x equals zero point one. So delta V is approximately twelve hundred times zero point one, which is a hundred and twenty cubic centimetres.",
    "For the percentage error, divide by the volume. The volume is twenty cubed, which is eight thousand. A hundred and twenty over eight thousand is zero point zero one five, or one point five percent.",
    "Quick check. The side's percentage error is point one over twenty, which is half a percent. The volume has a power of three, so it's about three times that, one point five percent. It matches."],
  label="Exam-style question", pause=1, els=[
  (0, "up",  '<div class="qbox"><span class="tag small">Exam-style</span><span class="qtext">A cube\'s side is measured as 20 cm, with a possible error of 0.1 cm. Use the increments formula to estimate the maximum error in the volume, and the percentage error.</span></div>', None, ""),
  (2, "pen", L(1, "V = x³, &nbsp;" + frac("dV", "dx") + " = 3x²", "wl s"), "V equals x cubed", ""),
  (3, "pen", L(2, "x = 20: &nbsp;" + frac("dV", "dx") + " = 3(400) = 1200", "wl s"), "three times four hundred", ""),
  (4, "pen", L(3, "δV ≈ 1200 × 0.1 = " + hl("120 cm³"), "wl s"), "twelve hundred times", ""),
  (5, "pen", L(4, "V = 20³ = 8000 &nbsp;⇒&nbsp; " + frac("120", "8000") + " = 0.015 = " + hl("1.5%"), "wl s"), "divide by the volume", ""),
  (6, "up",  '<div class="res s">' + TICK + '<span class="sm">side: ' + frac("0.1", "20") + ' = 0.5% · volume ≈ 3 × 0.5% = 1.5%</span></div>', "Quick check", ""),]))
SCENES.append(dict(padtop=170, beats=[
    "So, the increments formula in one line. Delta y is approximately d y d x, times delta x. Work out the derivative at the starting value, multiply by the small change, and for a percentage, divide by the original value.",
    "Next up in the playlist is the second derivative, where you'll use the gradient of the gradient to find concavity and points of inflection.",
    "And if you want more practice questions like these, the Show Your Working study guide for your course is linked below. See you in the next one."],
  label="Summary", layout="center", els=[
  (0, "up",  '<div class="big">' + hl(INC) + '</div>', None, ""),
  (0, "up",  '<div class="srow"><span class="eq">' + DYDX + '</span><span class="sm">at the starting x</span></div>', "Work out the derivative", ""),
  (0, "up",  '<div class="srow"><span class="eq pn">δx</span><span class="sm">the small change: new − old</span></div>', "multiply by the small change", ""),
  (0, "up",  '<div class="srow"><span class="eq mr">' + frac("δy", "y") + '</span><span class="sm">× 100 for a percentage</span></div>', "for a percentage", ""),
  (1, "stamp", '<div class="tag gap">Next up: The second derivative →</div>', None, ""),]))


# fit-to-screen: shrink the contents of tall slides
for _i, _z in {3: 84, 4: 92, 7: 82, 8: 80}.items():
    _e = SCENES[_i]['els'][0]
    SCENES[_i]['els'][0] = (_e[0], _e[1], _e[2] + '<i class="fit%d"></i><style>.scene .content:has(.fit%d) > * { zoom:%.2f }</style>' % (_z, _z, _z / 100)) + tuple(_e[3:])
    SCENES[_i]['padtop'] = 0
# end fit

YT = dict(
    title="Increments Formula: Estimate Any Small Change in 1 Step",
    hook="How to use the increments formula δy ≈ (dy/dx) × δx to estimate small changes, approximate values like √16.2, and find percentage changes and errors with derivatives.",
    chapters=["How much does the area grow?", "The idea: curve ≈ tangent", "Example 1: estimate a change",
              "Example 2: estimate √16.2", "Back to the hook: the circle", "Percentage changes",
              "Common mistakes that cost marks", "Exam-style question: error in a cube", "Summary"],
    covered=["Why δy ≈ (dy/dx) × δx: the tangent approximates the curve close to a point",
             "Estimating a small change in y", "Approximating a value such as √16.2",
             "Percentage changes and percentage errors", "The two mistakes that lose marks"],
    assumes="differentiating powers of x",
    problems=[(0, "A circle's radius grows from 10 cm to 10.1 cm. Estimate the increase in area."),
              (2, "For y = x³, estimate the change in y when x goes from 2 to 2.01."),
              (3, "Use the increments formula to estimate √16.2."),
              (5, "A sphere's radius increases by 2%. Estimate the percentage change in its volume."),
              (7, "A cube's side is 20 cm with an error of 0.1 cm. Estimate the error and percentage error in the volume.")],
    tags=["increments formula", "small changes calculus", "delta y approx dy/dx delta x", "linear approximation",
          "percentage error calculus", "small changes derivative", "methods calculus", "differentiation applications", "calculus"],
    hashtags=["maths", "calculus", "derivatives"],
)
THUMB = dict(title_a="SMALL ", title_b="CHANGES", pen="δy ≈ (dy/dx) δx",
             head="ONE <span class=\"hlwrap\">MULTIPLY<b></b></span>",
             stamp_big="2π", stamp_small="cm² more")
SHORTS = [dict(title="Estimate the change without a calculator", scenes=[0, 4],
               caption_hook="Don't recalculate it. Use the derivative.")]
