"""Inverse functions (FUN16)."""
from lib import graph, TICK, CROSS, hl, strike, frac, num

ID = "FUN16"
TITLE = "Inverse functions"
FOOTER = "Functions & algebra"

def _sq_r(x): return x * x if x >= 0 else None
def _f_hook(x): return (x - 2) ** 2 + 1 if x >= 2 else None
def _inv_hook(x): return 2 + (x - 1) ** 0.5 if x >= 1 else None
def _sqrt4(x): return (x + 4) ** 0.5 if x >= -4 else None
def _ex2_inv(x): return x * x - 4 if x >= 0 else None

SCENES = []
SCENES.append(dict(padtop=150, beats=["Classic exam question. f of x equals x minus two, all squared, plus one.", "Find the largest domain, x greater than or equal to a, so that f has an inverse. Then find f inverse of x.", "Most students just swap x and y, and lose marks. By the end of this video, you'll get every mark."],
  label="The hook", layout="center", els=[
  (0, "up",  '<div class="mono">Exam favourite · inverse functions</div>', None, ""),
  (0, "pen", '<div class="pen huge">f(x) = (x − 2)² + 1</div>', "x minus two", ""),
  (1, "up",  '<div class="mid">Largest domain x ≥ a so that f has an inverse?</div>', "largest domain", ""),
  (1, "up",  '<div class="mid">Then find <span class="mr">f⁻¹(x)</span>.</div>', "Then find", ""),
  (2, "stamp", '<div class="tag">Don\'t just swap x and y.</div>', "Most students", ""),
  (2, "up",  '<div class="mono">Inverse functions · every mark</div>', "every mark", ""),]))
SCENES.append(dict(padtop=150, beats=["An inverse function undoes whatever the function does.", "Take f of x equals two x plus one. Put in three, and you get seven.", "The inverse goes backwards. Put in seven, and you get three. We write it as f inverse, with a little negative one up top.", "So every point a, b on f becomes the point b, a on f inverse. The x and y values swap.", "And swapping x and y is a reflection in the line y equals x. That's the picture to keep in your head."],
  label="The idea", layout="center", els=[
  (0, "up",  '<div class="mono">The idea · an inverse undoes f</div>', None, ""),
  (1, "pen", '<div class="pen huge">f(x) = 2x + 1</div>', "two x plus one", ""),
  (1, "up",  '<div class="mid">f(3) = 7</div>', "you get seven", ""),
  (2, "up",  '<div class="mid">f⁻¹(7) = 3</div>', "you get three", ""),
  (3, "up",  '<div class="big gap">' + hl('(a, b) → (b, a)') + '</div>', "becomes the point", ""),
  (4, "up",  '<div class="mono">Swap x and y = reflect in y = x</div>', "reflection", ""),]))
SCENES.append(dict(padtop=70, beats=["But not every function has an inverse. The inverse has to be a function too, so each x value can only give one y value.", "That means f must be one to one: every y value comes from just one x value. Check with the horizontal line test. No horizontal line can cut the graph more than once. y equals x cubed passes.", "y equals x squared fails. The line y equals four cuts it at x equals two and at x equals negative two. Going backwards from four, you wouldn't know which one to pick.", "The fix is to restrict the domain. Keep only x greater than or equal to zero, and now it passes. Its inverse is the square root of x.", "And notice: the domain of f becomes the range of f inverse, and the range of f becomes the domain of f inverse. They swap, just like the points."],
  label="One-to-one", layout="cards", els=[
  (0, "up",  '<div class="mid">One-to-one? Use the horizontal line test</div>', None, ""),
  (1, "card", '<div class="card"><div class="eq">y = x³</div>' + graph("g1", 470, 330, (-2.5, 2.5), (-6, 6), [(lambda x: x ** 3, "ink")]) + '<div class="pen sm2">one-to-one ✓</div></div>', None, ""),
  (2, "card", '<div class="card"><div class="eq mr">y = x²</div>' + graph("g2", 470, 330, (-2.5, 2.5), (-1, 6), [(lambda x: x * x, "blue"), (lambda x: 4, "maroon")], points=[(-2, 4), (2, 4)]) + '<div class="pen sm2 mr">fails the test</div></div>', None, ""),
  (3, "card", '<div class="card"><div class="eq pn">y = x², x ≥ 0</div>' + graph("g3", 470, 330, (-2.5, 2.5), (-1, 6), [(_sq_r, "blue")]) + '<div class="pen sm2">restricted ✓</div></div>', None, ""),
  (4, "up",  '<div class="sm">Domain of f = ' + hl('range of f⁻¹') + ' · Range of f = ' + hl('domain of f⁻¹') + '</div>', "They swap", ""),]))
SCENES.append(dict(padtop=120, beats=["Here's the method. Example one. Find the inverse of f of x equals three x minus six.", "Step one. Write y equals three x minus six.", "Step two. Swap x and y. So x equals three y minus six.", "Step three. Make y the subject. Add six, then divide by three. y equals x plus six, all over three.", "So f inverse of x equals x plus six, over three. Quick check: f of two is zero, and f inverse of zero is six over three, which is two. It works.", "On the graph, the two lines are reflections of each other in y equals x, and they meet on that line, at the point three, three."],
  label="Example 1", right=graph("g4", 580, 560, (-7, 9), (-7, 9), [(lambda x: x, "ink"), (lambda x: 3 * x - 6, "blue"), (lambda x: (x + 6) / 3, "maroon")], points=[(3, 3)]), right_beat=5, right_at="On the graph", els=[
  (0, "up",  '<div class="mono">Example 1 · swap, then solve</div>', None, ""),
  (0, "pen", '<div class="pen huge">f(x) = 3x − 6</div>', "three x minus six", ""),
  (1, "pen", '<div class="wl">' + num(1) + '<span class="pen">y = 3x − 6</span></div>', "Write y", ""),
  (2, "pen", '<div class="wl">' + num(2) + '<span class="pen">x = 3y − 6</span></div>', "So x equals", ""),
  (3, "pen", '<div class="wl">' + num(3) + '<span class="pen">3y = x + 6 ⇒ y = (x + 6)/3</span></div>', "y equals x plus six", ""),
  (4, "up",  '<div class="res">' + TICK + '<span class="sm">' + hl('f⁻¹(x) = (x + 6)/3') + ' · check: f(2) = 0, f⁻¹(0) = 2</span></div>', "Quick check", ""),]))
SCENES.append(dict(padtop=120, beats=["Example two. f of x equals the square root of, x plus four, for x greater than or equal to negative four. Find f inverse, and its domain.", "First, the range of f. A square root is never negative, so the range is y greater than or equal to zero.", "Now swap and solve. x equals the square root of, y plus four. Square both sides: x squared equals y plus four. So y equals x squared minus four.", "Here's the part people skip. The domain of f inverse is the range of f. So f inverse of x equals x squared minus four, for x greater than or equal to zero.", "Without that domain, you'd have a whole parabola, which isn't the inverse at all. With it, you get just the right half: the reflection of the square root curve in y equals x."],
  label="Example 2", right=graph("g5", 580, 560, (-5, 5), (-5, 5), [(lambda x: x, "ink"), (_sqrt4, "blue"), (_ex2_inv, "maroon")], points=[(-4, 0), (0, -4)]), right_beat=4, right_at="With it", els=[
  (0, "up",  '<div class="mono">Example 2 · don\'t forget the domain</div>', None, ""),
  (0, "pen", '<div class="pen huge">f(x) = √(x + 4), x ≥ −4</div>', "Example two", ""),
  (1, "pen", '<div class="wl">' + num(1) + '<span class="pen">Range of f: y ≥ 0</span></div>', "range is", ""),
  (2, "pen", '<div class="wl">' + num(2) + '<span class="pen">x = √(y + 4)</span></div>', "x equals the square root", ""),
  (2, "pen", '<div class="wl">' + num(3) + '<span class="pen">x² = y + 4 ⇒ y = x² − 4</span></div>', "Square both sides", ""),
  (3, "up",  '<div class="res">' + TICK + '<span class="sm">f⁻¹(x) = x² − 4, ' + hl('x ≥ 0') + '</span></div>', "for x greater", ""),]))
SCENES.append(dict(padtop=40, beats=["Now back to the exam question. f of x equals x minus two, all squared, plus one.", "It's a parabola with turning point two, one, so on all real numbers it fails the horizontal line test. Keep the right-hand branch, x greater than or equal to two. So a equals two.", "Write the range too. With x greater than or equal to two, y is greater than or equal to one.", "Swap x and y. x equals y minus two, all squared, plus one. So y minus two, all squared, equals x minus one.", "Square root both sides. y minus two equals plus or minus the square root of, x minus one.", "Now choose the sign. The range of f inverse is the domain of f, so y is at least two, and y minus two can't be negative. Take the positive root.", "So f inverse of x equals two, plus the square root of, x minus one, with domain x greater than or equal to one."],
  label="Back to the exam question", right=graph("g6", 560, 560, (-1, 7), (-1, 7), [(lambda x: x, "ink"), (_f_hook, "blue"), (_inv_hook, "maroon")], points=[(2, 1), (1, 2)]), right_beat=5, right_at="Take the positive root", els=[
  (0, "pen", '<div class="pen huge">f(x) = (x − 2)² + 1</div>', "x minus two", ""),
  (1, "pen", '<div class="wl">' + num(1) + '<span class="pen">Turning point (2, 1) ⇒ x ≥ 2, ' + hl('a = 2') + '</span></div>', "Keep the right-hand branch", ""),
  (2, "pen", '<div class="wl">' + num(2) + '<span class="pen">Range of f: y ≥ 1</span></div>', None, ""),
  (3, "pen", '<div class="wl">' + num(3) + '<span class="pen">x = (y − 2)² + 1 ⇒ (y − 2)² = x − 1</span></div>', "Swap x and y", ""),
  (4, "pen", '<div class="wl">' + num(4) + '<span class="pen">y − 2 = ±√(x − 1)</span></div>', None, ""),
  (5, "pen", '<div class="wl">' + num(5) + '<span class="pen">Range of f⁻¹ = domain of f: y ≥ 2 ⇒ take +</span></div>', "Take the positive root", ""),
  (6, "stamp", '<div class="answer">' + hl('f⁻¹(x) = 2 + √(x − 1), x ≥ 1') + '</div>', None, ""),]))
SCENES.append(dict(padtop=120, beats=["Now, the mistakes that cost marks.", "Mistake one. Thinking f inverse means one over f. For f of x equals two x plus one, students write one over, two x plus one.", "That's the reciprocal, not the inverse. The negative one is notation, not a power. The inverse undoes f: f inverse of x equals x minus one, over two.", "Mistake two. Leaving the plus or minus in. Writing f inverse of x equals two, plus or minus the square root of, x minus one.", "That gives two y values for one x, so it isn't a function. Use the range of the inverse to pick one sign. Here it's plus: two, plus the square root of, x minus one."],
  label="Mistakes that cost marks", layout="mistakes", els=[
  (0, "up",  '<div class="mid mr">Mistakes that cost marks</div>', None, ""),
  (1, "up",  '<div class="mono gap">Mistake 1 · f⁻¹ is not 1/f</div>', None, ""),
  (1, "pen", '<div class="mrow"><div class="wrong">' + CROSS + '<span class="pen">' + strike('f⁻¹(x) = 1/(2x + 1)') + '</span></div></div>', "students write", ""),
  (2, "pen", '<div class="mrow"><div class="right">' + TICK + '<span class="pen">f⁻¹(x) = (x − 1)/2</span></div></div>', "The inverse undoes", ""),
  (3, "up",  '<div class="mono gap">Mistake 2 · keeping the ±</div>', None, ""),
  (3, "pen", '<div class="mrow"><div class="wrong">' + CROSS + '<span class="pen">' + strike('f⁻¹(x) = 2 ± √(x − 1)') + '</span></div></div>', "Writing f inverse", ""),
  (4, "pen", '<div class="mrow"><div class="right">' + TICK + '<span class="pen">f⁻¹(x) = 2 + √(x − 1)</span></div></div>', "Here it's plus", ""),]))
SCENES.append(dict(padtop=0, beats=["Here's an exam style question to finish. f of x equals three x plus one, over x minus two, for x not equal to two. Find f inverse of x, and state its domain.", "Pause the video and have a go first.", "Welcome back. f is a hyperbola, so it's one to one. Swap x and y. x equals three y plus one, over y minus two.", "Multiply both sides by y minus two. x y minus two x equals three y plus one.", "Get the y terms on one side. x y minus three y equals two x plus one.", "Factor out y. y, times x minus three, equals two x plus one. So f inverse of x equals two x plus one, over x minus three.", "The domain is x not equal to three. That's the range of f, because three x plus one, over x minus two, equals three plus seven over x minus two, which can never equal three.", "Quick check. f of three is ten over one, which is ten. And f inverse of ten is twenty one over seven, which is three. It works."],
  label="Exam-style question", pause=1, els=[
  (0, "up",  '<div class="qbox"><span class="tag small">Exam-style</span><span class="qtext">f(x) = (3x + 1)/(x − 2), x ≠ 2. Find f⁻¹(x) and state its domain.</span></div>', None, ""),
  (2, "pen", '<div class="wl s">' + num(1) + '<span class="pen">One-to-one ✓ · x = (3y + 1)/(y − 2)</span></div>', "Swap x and y", ""),
  (3, "pen", '<div class="wl s">' + num(2) + '<span class="pen">xy − 2x = 3y + 1</span></div>', "x y minus two x", ""),
  (4, "pen", '<div class="wl s">' + num(3) + '<span class="pen">xy − 3y = 2x + 1</span></div>', "x y minus three y", ""),
  (5, "pen", '<div class="wl s">' + num(4) + '<span class="pen">y(x − 3) = 2x + 1 ⇒</span><span class="pen ans">' + hl('f⁻¹(x) = (2x + 1)/(x − 3)') + '</span></div>', "So f inverse", ""),
  (6, "pen", '<div class="wl s">' + num(5) + '<span class="pen">Domain x ≠ 3 (f(x) = 3 + 7/(x − 2) ≠ 3)</span></div>', "The domain", ""),
  (7, "up",  '<div class="res s">' + TICK + '<span class="sm">f(3) = 10 and f⁻¹(10) = 21/7 = 3</span></div>', "Quick check", ""),]))
SCENES.append(dict(padtop=150, beats=["So, inverse functions in one line. Check it's one to one, restricting the domain if you need to. Then swap x and y, make y the subject, and give the domain, which is the range of f.", "Next up is polynomial division, with the remainder and factor theorems: the fastest way to find the factors of a cubic.", "And if you want more practice questions like these, the Show Your Working study guide for your course is linked below. See you in the next one."],
  label="Summary", layout="center", els=[
  (0, "up",  '<div class="big">' + hl('(a, b) → (b, a)') + '</div>', None, ""),
  (0, "up",  '<div class="srow"><span class="eq">1</span><span class="sm">one-to-one? If not, restrict the domain</span></div>', "Check it's one to one", ""),
  (0, "up",  '<div class="srow"><span class="eq pn">2</span><span class="sm">swap x and y</span></div>', "swap x and y", ""),
  (0, "up",  '<div class="srow"><span class="eq pn">3</span><span class="sm">make y the subject</span></div>', "make y the subject", ""),
  (0, "up",  '<div class="srow"><span class="eq mr">4</span><span class="sm">domain of f⁻¹ = range of f</span></div>', "give the domain", ""),
  (1, "stamp", '<div class="tag gap">Next up: Polynomial division →</div>', None, ""),]))

# --- packaging -------------------------------------------------------------
YT = dict(
    title="Inverse Functions: Find f⁻¹ and Its Domain in 4 Steps",
    hook="How to find the inverse function f⁻¹(x): check the function is one-to-one, swap x and y, make y the subject, and state the domain (the range of f). Includes restricting the domain of a quadratic and the horizontal line test.",
    chapters=["The exam question", "What an inverse function does", "One-to-one and the horizontal line test",
              "Example 1: swap and solve", "Example 2: the domain of the inverse", "Back to the exam question: restricting the domain",
              "Common mistakes that cost marks", "Exam-style question", "Summary"],
    covered=["What an inverse function is: (a, b) becomes (b, a), a reflection in y = x",
             "One-to-one functions and the horizontal line test",
             "Finding f⁻¹(x) by swapping x and y and making y the subject",
             "The domain of f⁻¹ is the range of f (and the range of f⁻¹ is the domain of f)",
             "Restricting the domain of a quadratic so it has an inverse, and choosing the sign of the square root",
             "Why f⁻¹(x) is not 1/f(x)"],
    assumes="function notation, domain and range",
    problems=[(3, "Find the inverse of f(x) = 3x − 6."), (4, "Find the inverse of f(x) = √(x + 4), x ≥ −4, and its domain."),
              (5, "Find the largest domain x ≥ a for which f(x) = (x − 2)² + 1 has an inverse, then find f⁻¹(x)."),
              (7, "f(x) = (3x + 1)/(x − 2), x ≠ 2. Find f⁻¹(x) and state its domain.")],
    tags=["inverse functions", "inverse function", "how to find the inverse of a function", "f inverse", "one to one function",
          "horizontal line test", "restricting the domain", "domain and range of inverse", "inverse of a quadratic"],
    hashtags=["maths", "inversefunctions", "functions"],
)
THUMB = dict(title_a="INVERSE", title_b="FUNCTIONS", pen="f(x) = (x − 2)² + 1",
             head="SWAP<br><span class=\"hlwrap\">x &amp; y<b></b></span>",
             stamp_big="f⁻¹", stamp_small="y = x")
SHORTS = [dict(title="Find the inverse of a quadratic (every mark)", scenes=[0, 5], caption_hook="Don't just swap x and y. Here's the step everyone skips.")]
