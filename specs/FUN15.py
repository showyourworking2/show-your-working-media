"""Transformations of graphs (FUN15)."""
import math
from lib import graph, plot, table, TICK, CROSS, hl, strike, frac, num

ID = "FUN15"
TITLE = "Transformations of graphs"
FOOTER = "Functions & algebra"

GHOST = '<span class="num ghost"></span>'
X2 = 'x<sup>2</sup>'
SQ = lambda t: '√(' + t + ')'
XD, YD = 'x′', 'y′'

def rt(x):
    return math.sqrt(x)

SCENES = []
SCENES.append(dict(padtop=130, beats=[
    "Start with y equals x squared. Move it up three. Then stretch it vertically by a factor of two. What's the new rule?",
    "The quick answer is y equals two x squared, plus three. And it's wrong!",
    "The order you do the moves in changes the graph. Let's see exactly how, so you never lose these marks."],
  label="The hook", layout="center", els=[
  (0, "pen", '<div class="pen huge">y = ' + X2 + '</div>', "Start with y equals x squared", ""),
  (0, "up",  '<div class="mono">up 3, then stretch vertically × 2</div>', "Move it up three", ""),
  (0, "up",  '<div class="mid">New rule?</div>', "What's the new rule", ""),
  (1, "pen", '<div class="pen mr">' + strike('y = 2' + X2 + ' + 3') + '</div>', "two x squared, plus three", ""),
  (2, "up",  '<div class="big gap">' + hl('order matters') + '</div>', "The order you do the moves in", ""),]))

SCENES.append(dict(padtop=70, beats=[
    "First, translations. That's sliding the graph without changing its shape.",
    "Add a number outside the function, and the graph moves up. y equals x squared plus two is the same parabola, two units higher.",
    "Now change the inside. y equals x minus two, all squared, moves the graph two units to the right. Not left! Inside the function, everything does the opposite of what it looks like.",
    "Here's why. The new graph hits zero when x minus two is zero. That's at x equals two. So the vertex has moved right, to two, zero."],
  label="Translations: outside up, inside sideways", layout="cards", els=[
  (0, "up",  '<div class="mid">Translations: slide, same shape</div>', None, ""),
  (1, "card", '<div class="card"><div class="eq">y = ' + X2 + ' + 2</div>' + graph("g1", 470, 330, (-3.5, 3.5), (-1, 8), [(lambda x: x * x, "ink"), (lambda x: x * x + 2, "blue")]) + '<div class="pen sm2">up 2</div></div>', None, ""),
  (2, "card", '<div class="card"><div class="eq">y = (x − 2)<sup>2</sup></div>' + graph("g2", 470, 330, (-3, 5), (-1, 8), [(lambda x: x * x, "ink"), (lambda x: (x - 2) ** 2, "blue")], points=[(2, 0)]) + '<div class="pen sm2">right 2, not left</div></div>', None, ""),
  (3, "card", '<div class="card"><div class="eq pn">x − 2 = 0 ⇒ x = 2</div><div class="pen sm2">vertex (0, 0) → (2, 0)</div></div>', None, ""),]))

SCENES.append(dict(padtop=70, beats=[
    "Next, dilations and reflections. We'll use y equals root x, because it isn't symmetrical, so you can see every change.",
    "Multiply outside, and every y value is multiplied. y equals two root x is a dilation by a factor of two from the x axis. It's twice as tall.",
    "Change the inside, and again it does the opposite. y equals root of x on two is a dilation by a factor of two from the y axis. Every x value is doubled, so the graph is twice as wide.",
    "A negative outside reflects the graph in the x axis, so it flips upside down. A negative inside, root of negative x, reflects it in the y axis, so it flips left to right."],
  label="Dilations and reflections", layout="cards", els=[
  (0, "up",  '<div class="mid">Dilations and reflections of y = √x</div>', None, ""),
  (1, "card", '<div class="card"><div class="eq">y = 2√x</div>' + graph("g3", 470, 330, (-1, 9), (-1, 6.5), [(rt, "ink"), (lambda x: 2 * rt(x), "blue")]) + '<div class="pen sm2">× 2 from the x-axis</div></div>', None, ""),
  (2, "card", '<div class="card"><div class="eq pn">y = ' + SQ('x/2') + '</div>' + graph("g4", 470, 330, (-1, 9), (-1, 3.5), [(rt, "ink"), (lambda x: rt(x / 2), "blue")]) + '<div class="pen sm2">× 2 from the y-axis</div></div>', None, ""),
  (3, "card", '<div class="card"><div class="eq mr">y = −√x · y = ' + SQ('−x') + '</div>' + graph("g5", 470, 330, (-9, 9), (-3.5, 3.5), [(rt, "ink"), (lambda x: -rt(x), "maroon"), (lambda x: rt(-x), "blue")]) + '<div class="pen sm2 mr">flips</div></div>', None, ""),]))

SCENES.append(dict(padtop=70, beats=[
    "When there's more than one move, use mapping notation. It follows a single point, x, y, to its image, x dash, y dash.",
    "Say y equals x squared is dilated by a factor of three from the x axis. Every point x, y goes to x, three y.",
    "Then it's translated two units left and one unit down. So x, three y goes to x minus two, three y minus one.",
    "Now rearrange. x dash is x minus two, so x is x dash plus two. y dash is three y minus one, so y is y dash plus one, all over three.",
    "Substitute those into y equals x squared. y dash plus one, over three, equals x dash plus two, all squared.",
    "Make y dash the subject and drop the dashes. y equals three, times x plus two all squared, minus one."],
  label="Mapping notation: follow one point", els=[
  (0, "pen", '<div class="wl s"><span class="pen">(x, y) → (' + XD + ', ' + YD + ')</span></div>', "use mapping notation", ""),
  (1, "pen", '<div class="wl s">' + num(1) + '<span class="pen">× 3 from x-axis: (x, y) → (x, 3y)</span></div>', "Every point x, y goes to", ""),
  (2, "pen", '<div class="wl s">' + num(2) + '<span class="pen">2 left, 1 down: → (x − 2, 3y − 1)</span></div>', "So x, three y goes to", ""),
  (3, "pen", '<div class="wl s">' + num(3) + '<span class="pen">x = ' + XD + ' + 2, &nbsp;y = ' + frac(YD + ' + 1', '3') + '</span></div>', "Now rearrange", ""),
  (4, "pen", '<div class="wl s">' + num(4) + '<span class="pen">' + frac(YD + ' + 1', '3') + ' = (' + XD + ' + 2)<sup>2</sup></span></div>', "Substitute those into", ""),
  (5, "pen", '<div class="wl s">' + num(5) + '<span class="pen">' + hl('y = 3(x + 2)<sup>2</sup> − 1') + '</span></div>', "drop the dashes", ""),]))

SCENES.append(dict(padtop=80, beats=[
    "Let's try one. The graph of y equals root x is reflected in the y axis, then translated four units to the right. Find the new rule.",
    "Reflect in the y axis. Replace x with negative x. y equals root of negative x.",
    "Translate four right. Replace x with x minus four. That gives the root of negative, x minus four, which is the root of four minus x.",
    "Check with mapping notation. x, y goes to negative x plus four, y. The point one, one goes to three, one. And the root of four minus three is one. Tick.",
    "The endpoint zero, zero goes to four, zero. So the domain is x less than or equal to four."],
  label="Example 1: reflect, then translate", right=graph("g6", 560, 460, (-2, 9), (-1, 3.5), [(rt, "ink"), (lambda x: rt(4 - x), "blue")], points=[(4, 0), (3, 1)]), right_beat=2, right_at="Translate four right", els=[
  (0, "up",  '<div class="mono">Example 1 · y = √x: reflect in y-axis, then 4 right</div>', None, ""),
  (1, "pen", '<div class="wl">' + num(1) + '<span class="pen">y = ' + SQ('−x') + '</span></div>', "Replace x with negative x", ""),
  (2, "pen", '<div class="wl">' + num(2) + '<span class="pen">y = ' + SQ('−(x − 4)') + ' = ' + hl(SQ('4 − x')) + '</span></div>', "Replace x with x minus four", ""),
  (3, "pen", '<div class="wl">' + num(3) + '<span class="pen">(x, y) → (−x + 4, y): (1, 1) → (3, 1)</span>' + TICK + '</div>', "The point one, one", ""),
  (4, "up",  '<div class="res">' + TICK + '<span class="sm">endpoint (4, 0) · domain <b>x ≤ 4</b></span></div>', "The endpoint zero, zero", ""),]))

SCENES.append(dict(padtop=80, beats=[
    "Back to the hook. Up three first. Every point x, y goes to x, y plus three.",
    "Then the vertical stretch, a dilation by a factor of two from the x axis, doubles every y coordinate. Including the three you just added! So x, y goes to x, two y plus six.",
    "So y dash is two y plus six, and y is y dash minus six, all over two. Substitute into y equals x squared, and you get y equals two x squared, plus six.",
    "The vertex ends up at zero, six, not zero, three. Two x squared plus three is what you get if you stretch first, then move up."],
  label="Back to the hook: order matters", right=graph("g7", 560, 520, (-3, 3), (-1, 14), [(lambda x: x * x, "ink"), (lambda x: 2 * x * x + 6, "blue"), (lambda x: 2 * x * x + 3, "maroon")], points=[(0, 6), (0, 3)]), right_beat=3, right_at="The vertex ends up", els=[
  (0, "up",  '<div class="mono">y = x² · up 3, then × 2 from the x-axis</div>', None, ""),
  (0, "pen", '<div class="wl">' + num(1) + '<span class="pen">(x, y) → (x, y + 3)</span></div>', "Every point x, y goes to", ""),
  (1, "pen", '<div class="wl">' + num(2) + '<span class="pen">→ (x, 2(y + 3)) = (x, 2y + 6)</span></div>', "So x, y goes to x, two y plus six", ""),
  (2, "pen", '<div class="wl">' + num(3) + '<span class="pen">' + frac(YD + ' − 6', '2') + ' = ' + XD + '<sup>2</sup></span></div>', "Substitute into y equals x squared", ""),
  (2, "pen", '<div class="wl">' + GHOST + '<span class="pen">' + hl('y = 2' + X2 + ' + 6') + '</span></div>', "and you get y equals", ""),
  (3, "up",  '<div class="res"><span class="sm">stretch first, then up 3: <b>y = 2x² + 3</b></span></div>', "if you stretch first", ""),]))

SCENES.append(dict(padtop=70, beats=[
    "Exams also go the other way. Describe the transformations that take y equals x squared to y equals negative two, times x plus one all squared, plus five.",
    "Reading a rule like this, do the dilations and reflections first, then the translations.",
    "The two outside is a dilation by a factor of two from the x axis. The negative outside is a reflection in the x axis.",
    "The plus one inside is a translation one unit left. Remember, inside does the opposite. And the plus five outside is a translation five units up.",
    "As a mapping, x, y goes to x minus one, negative two y plus five. Check the vertex. Zero, zero goes to negative one, five. Tick."],
  label="Example 2: read the moves from the rule", right=graph("g8", 560, 520, (-4, 3), (-4, 6.5), [(lambda x: x * x, "ink"), (lambda x: -2 * (x + 1) ** 2 + 5, "blue")], points=[(-1, 5)]), right_beat=4, right_at="Check the vertex", els=[
  (0, "up",  '<div class="mono">Example 2 · y = x² → y = −2(x + 1)² + 5</div>', None, ""),
  (1, "up",  '<div class="wl s"><span class="sm">' + hl('dilate & reflect first, then translate') + '</span></div>', "do the dilations and reflections first", ""),
  (2, "pen", '<div class="wl s">' + num(1) + '<span class="pen">× 2 from the x-axis</span></div>', "The two outside", ""),
  (2, "pen", '<div class="wl s">' + num(2) + '<span class="pen">reflect in the x-axis</span></div>', "The negative outside", ""),
  (3, "pen", '<div class="wl s">' + num(3) + '<span class="pen">1 left, then 5 up</span></div>', "The plus one inside", ""),
  (4, "pen", '<div class="wl s">' + num(4) + '<span class="pen">(x, y) → (x − 1, −2y + 5): (0, 0) → (−1, 5)</span>' + TICK + '</div>', "As a mapping", ""),]))

SCENES.append(dict(padtop=120, beats=[
    "Now, the mistakes that cost marks.",
    "Mistake one. Saying y equals x minus two, all squared, is the graph of x squared moved two units left.",
    "Inside does the opposite. It's two units right. The vertex is at two, zero, where x minus two is zero.",
    "Mistake two. Root x is dilated by a factor of one half from the y axis, then translated three right. Writing y equals root of two x minus three.",
    "The translation has to replace x itself with x minus three. So it's the root of two, times x minus three. That's the root of two x minus six."],
  label="Mistakes that cost marks", layout="mistakes", els=[
  (0, "up",  '<div class="mid mr">Mistakes that cost marks</div>', None, ""),
  (1, "up",  '<div class="mono gap">Mistake 1 · y = (x − 2)²</div>', None, ""),
  (1, "pen", '<div class="mrow"><div class="wrong">' + CROSS + '<span class="pen">' + strike('2 units left') + '</span></div></div>', "moved two units left", ""),
  (2, "pen", '<div class="mrow"><div class="right">' + TICK + '<span class="pen">2 units right · vertex (2, 0)</span></div></div>', "It's two units right", ""),
  (3, "up",  '<div class="mono gap">Mistake 2 · y = √(2x), then 3 right</div>', None, ""),
  (3, "pen", '<div class="mrow"><div class="wrong">' + CROSS + '<span class="pen">' + strike('y = ' + SQ('2x − 3')) + '</span></div></div>', "Writing y equals root of two x minus three", ""),
  (4, "pen", '<div class="mrow"><div class="right">' + TICK + '<span class="pen">y = ' + SQ('2(x − 3)') + ' = ' + SQ('2x − 6') + '</span></div></div>', "So it's the root of two", ""),]))

SCENES.append(dict(padtop=30, beats=[
    "Here's an exam style question to finish. The graph of y equals root x is dilated by a factor of one third from the y axis, then translated two units right and four units down. Part a, write the mapping. Part b, find the new rule. Part c, find the image of the point nine, three.",
    "Pause the video and have a go first.",
    "Welcome back. Part a. The dilation from the y axis multiplies x by one third. Then add two to x and take four from y. So x, y goes to x on three plus two, y minus four.",
    "Part b. x dash is x on three plus two, so x is three, times x dash minus two. And y is y dash plus four.",
    "Substitute into y equals root x. y dash plus four equals the root of three, times x dash minus two. So the rule is y equals the root of three x minus six, minus four.",
    "Part c. Nine on three plus two is five, and three minus four is negative one. So the image is five, negative one.",
    "Check it in the rule. The root of fifteen minus six is the root of nine, which is three. Three minus four is negative one. Tick. Done!"],
  label="Exam-style question", pause=1, els=[
  (0, "up",  '<div class="qbox"><span class="tag small">Exam-style</span><span class="qtext">y = √x is dilated by a factor of ⅓ from the y-axis, then translated 2 units right and 4 units down. (a) Write the mapping. (b) Find the new rule. (c) Find the image of (9, 3).</span></div>', None, ""),
  (2, "pen", '<div class="wl s">' + num("a") + '<span class="pen">(x, y) → (' + frac('x', '3') + ' + 2, y − 4)</span></div>', "So x, y goes to", ""),
  (3, "pen", '<div class="wl s">' + num("b") + '<span class="pen">x = 3(' + XD + ' − 2), &nbsp;y = ' + YD + ' + 4</span></div>', "so x is three", ""),
  (4, "pen", '<div class="wl s">' + GHOST + '<span class="pen">' + YD + ' + 4 = ' + SQ('3(' + XD + ' − 2)') + ' ⇒ ' + hl('y = ' + SQ('3x − 6') + ' − 4') + '</span></div>', "y dash plus four equals", ""),
  (5, "pen", '<div class="wl s">' + num("c") + '<span class="pen">(9, 3) → (3 + 2, 3 − 4) = ' + hl('(5, −1)') + '</span></div>', "So the image is", ""),
  (6, "pen", '<div class="wl s">' + GHOST + '<span class="pen">' + SQ('15 − 6') + ' − 4 = 3 − 4 = −1</span>' + TICK + '</div>', "Check it in the rule", ""),]))

SCENES.append(dict(padtop=140, beats=[
    "So, changes outside the function act on y, and do exactly what they say. Changes inside act on x, and do the opposite. When there are several moves, follow a point with mapping notation, so the order looks after itself.",
    "Next in the playlist is inverse functions, where you swap x and y and reflect the graph in the line y equals x.",
    "And if you want more practice questions like these, the Show Your Working study guide for your course is linked below. See you in the next one."],
  label="Summary", layout="center", els=[
  (0, "up",  '<div class="srow gap"><span class="eq pn">outside</span><span class="sm">acts on y · does what it says</span></div>', "changes outside the function", ""),
  (0, "up",  '<div class="srow"><span class="eq mr">inside</span><span class="sm">acts on x · does the opposite</span></div>', "Changes inside act on x", ""),
  (0, "up",  '<div class="big gap">' + hl('(x, y) → (' + XD + ', ' + YD + ')') + '</div>', "follow a point with mapping notation", ""),
  (1, "stamp", '<div class="tag gap">Next up: Inverse functions →</div>', None, ""),]))

# --- packaging -------------------------------------------------------------
YT = dict(
    title="Transformations of Graphs: Why f(x − 2) Moves Right",
    hook="How to do transformations of graphs: translations, dilations and reflections of y = f(x), mapping notation, and finding the new rule. Worked examples, including why the order of transformations changes the answer, plus an exam-style question.",
    chapters=["Up 3, then stretch: what's the rule?", "Translations: inside does the opposite", "Dilations and reflections",
              "Mapping notation: follow one point", "Example 1: reflect, then translate", "Back to the hook: order matters",
              "Example 2: read the transformations from a rule", "Common mistakes that cost marks",
              "Exam-style question: mapping, rule and image", "Summary"],
    covered=["Translations: why f(x − h) moves right and f(x) + k moves up",
             "Dilations from the x-axis and from the y-axis",
             "Reflections in the x-axis and the y-axis",
             "Mapping notation (x, y) → (x′, y′) and using it to find the new rule",
             "Why the order of transformations matters",
             "Describing the transformations from a rule like y = a(x − h)² + k"],
    assumes="function notation and the graphs of y = x² and y = √x",
    problems=[(0, "y = x² is translated 3 up, then dilated by a factor of 2 from the x-axis. Find the new rule."),
              (4, "y = √x is reflected in the y-axis, then translated 4 units right. Find the new rule."),
              (6, "Describe the transformations that take y = x² to y = −2(x + 1)² + 5."),
              (8, "y = √x is dilated by a factor of 1/3 from the y-axis, then translated 2 right and 4 down. Find the mapping, the rule and the image of (9, 3).")],
    tags=["transformations of graphs", "graph transformations", "transformations of functions", "translations dilations reflections",
          "mapping notation", "dilation from the y axis", "horizontal dilation", "order of transformations", "f(x - h)"],
    hashtags=["maths", "transformations", "functions"],
)
THUMB = dict(title_a="GRAPH", title_b="TRANSFORMATIONS", pen="y = 2(x² + 3)",
             head="ORDER<br><span class=\"hlwrap\">MATTERS<b></b></span>",
             stamp_big="f(x − h)", stamp_small="→ right")
SHORTS = [dict(title="Up 3 then stretch: it's NOT 2x² + 3", scenes=[0, 5],
               caption_hook="Move up, then stretch? Your rule is probably wrong.")]
