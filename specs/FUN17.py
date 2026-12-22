"""Composite, sum and product functions (FUN17)."""
import math
from lib import graph, TICK, CROSS, hl, strike, frac, num

ID = "FUN17"
TITLE = "Composite, sum and product functions"
FOOTER = "Functions & algebra"

sq = math.sqrt

SCENES = []
SCENES.append(dict(padtop=150, beats=["Here's a question that catches out almost everyone. f of x is the square root of x, and g of x is x squared minus nine, for all real x. Does f of g of x exist?", "Most students just substitute, write the square root of x squared minus nine, and move on. That loses the marks.", "There's one check that decides it. By the end of this video you'll do it in seconds."],
  label="The hook", layout="center", els=[
  (0, "up",  '<div class="mono">Composite functions · exam favourite</div>', None, ""),
  (0, "pen", '<div class="pen huge">f(x) = √x, &nbsp;g(x) = x² − 9, x ∈ ℝ</div>', "f of x is", ""),
  (0, "up",  '<div class="mid">Does f(g(x)) exist?</div>', "Does f of g", ""),
  (1, "pen", '<div class="pen mr big2">' + strike('f(g(x)) = √(x² − 9). Done.') + '</div>', "just substitute", ""),
  (1, "stamp", '<div class="tag">Check first.</div>', "loses the marks", ""),
  (2, "up",  '<div class="big gap">' + hl('ran g ⊆ dom f') + '</div>', "one check", ""),]))
SCENES.append(dict(padtop=140, beats=["A composite function is a function of a function. f of g of x means: put x into g first, then put the answer into f.", "For example, if f of x is two x plus one, and g of x is x squared, then f of g of x is two x squared, plus one.", "Order matters. g of f of x is two x plus one, all squared. That's a different function.", "f of g is also called f composed with g, written f circle g. Inside first, outside second."],
  label="The idea", layout="center", els=[
  (0, "up",  '<div class="mono">A function of a function</div>', None, ""),
  (0, "pen", '<div class="pen huge">x → g → f → f(g(x))</div>', "put x into g", ""),
  (1, "pen", '<div class="wl">' + num(1) + '<span class="pen">f(x) = 2x + 1, &nbsp;g(x) = x²</span></div>', "For example", ""),
  (1, "pen", '<div class="wl">' + num(2) + '<span class="pen">f(g(x)) = ' + hl('2x² + 1') + '</span></div>', "then f of g", ""),
  (2, "pen", '<div class="wl">' + num(3) + '<span class="pen">g(f(x)) = (2x + 1)²</span></div>', "g of f of x", ""),
  (3, "up",  '<div class="sm gap">(f ∘ g)(x) = f(g(x)) · inside first</div>', "f circle g", ""),]))
SCENES.append(dict(padtop=150, beats=["But a composite only works if every output of g is allowed into f.", "So here's the rule. f of g exists when the range of g is a subset of the domain of f. Everything g spits out, f has to be able to take in.", "When it exists, the domain of f of g is just the domain of g.", "If it doesn't exist, restrict the domain of g until its range fits inside the domain of f."],
  label="When does it exist?", layout="center", els=[
  (0, "up",  '<div class="mono">When does f(g(x)) exist?</div>', None, ""),
  (1, "up",  '<div class="big">' + hl('ran g ⊆ dom f') + '</div>', "here's the rule", ""),
  (1, "up",  '<div class="sm">Every output of g must be an input f accepts</div>', "Everything g spits out", ""),
  (2, "pen", '<div class="pen gap">Then dom (f ∘ g) = dom g</div>', "the domain of f of g", ""),
  (3, "pen", '<div class="pen mr">If not: restrict dom g</div>', "restrict the domain", ""),]))
SCENES.append(dict(padtop=110, beats=["Example one. f of x is the square root of x, for x greater than or equal to zero. g of x is x plus two, with domain from negative one to four.", "Does f of g exist? Find the range of g. g is a straight line, so check the ends. g of negative one is one, and g of four is six. So the range of g is from one to six.", "Is that inside the domain of f? Every number from one to six is at least zero, so yes. f of g exists.", "f of g of x is the square root of, x plus two, with the whole x plus two under the root. And its domain is the domain of g: negative one to four.", "Now try the other order. The range of f is zero to infinity, but the domain of g only goes from negative one to four. Zero to infinity doesn't fit inside, so g of f does not exist."],
  label="Example 1", els=[
  (0, "up",  '<div class="mono">Example 1 · does it exist?</div>', None, ""),
  (0, "up",  '<div class="sm">f(x) = √x, x ≥ 0 &nbsp;·&nbsp; g(x) = x + 2, x ∈ [−1, 4]</div>', "g of x is x plus two", ""),
  (1, "pen", '<div class="wl">' + num(1) + '<span class="pen">g(−1) = 1, g(4) = 6 ⇒ ran g = [1, 6]</span></div>', "g of negative one", ""),
  (2, "pen", '<div class="wl">' + num(2) + '<span class="pen">[1, 6] ⊆ [0, ∞) ⇒ f ∘ g exists</span></div>', "so yes", ""),
  (3, "pen", '<div class="wl">' + num(3) + '<span class="pen">f(g(x)) = ' + hl('√(x + 2)') + ', x ∈ [−1, 4]</span></div>', "f of g of x is", ""),
  (4, "pen", '<div class="wl">' + num(4) + '<span class="pen">ran f = [0, ∞) ⊄ [−1, 4]</span></div>', "The range of f", ""),
  (4, "up",  '<div class="res">' + CROSS + '<span class="sm mr"><b>g ∘ f does not exist</b></span></div>', "does not exist", ""),]))
SCENES.append(dict(padtop=110, beats=["Now sums and products. f plus g, of x, is just f of x plus g of x. And f g, of x, is f of x times g of x.", "The catch is the domain. You can only add or multiply where both functions exist. So the domain is the intersection: the domain of f, intersect the domain of g.", "Example two. f of x is the square root of x plus one, so x has to be at least negative one. g of x is the square root of three minus x, so x can be at most three.", "Both work from negative one to three. That's the domain of f plus g, and of f times g.", "Some quick values. f plus g, at three, is root four plus root zero, which is two. And f times g, at one, is root two times root two, which is also two."],
  label="Example 2: sums and products", els=[
  (0, "up",  '<div class="mono">Sums and products</div>', None, ""),
  (0, "up",  '<div class="sm">(f + g)(x) = f(x) + g(x) &nbsp;·&nbsp; (fg)(x) = f(x) × g(x)</div>', "f plus g, of x", ""),
  (1, "up",  '<div class="mid">' + hl('dom = dom f ∩ dom g') + '</div>', "the intersection", ""),
  (2, "pen", '<div class="wl">' + num(1) + '<span class="pen">f(x) = √(x + 1): x ≥ −1</span></div>', "Example two", ""),
  (2, "pen", '<div class="wl">' + num(2) + '<span class="pen">g(x) = √(3 − x): x ≤ 3</span></div>', "at most three", ""),
  (3, "pen", '<div class="wl">' + num(3) + '<span class="pen">dom (f + g) = dom (fg) = ' + hl('[−1, 3]') + '</span></div>', "Both work", ""),
  (4, "pen", '<div class="wl s">' + num(4) + '<span class="pen">(f+g)(3) = 2 · (fg)(1) = √2·√2 = 2</span></div>', "quick values", ""),]))
SCENES.append(dict(padtop=110, beats=["To graph a sum, add the heights. At each x, go up by f, then go up by g. This is called addition of ordinates.", "Take the two square root graphs from example two. At x equals negative one, f is zero and g is two, so the sum is two.", "At x equals three, it's the other way round. f is two and g is zero, so the sum is two again.", "In the middle, at x equals one, both are root two. So the sum is two root two, which is about two point eight three. That's the highest point.", "Join them up and you get a smooth hump from negative one to three. And the sum only exists where both of the original graphs exist."],
  label="Graphing a sum", right=graph("g1", 640, 560, (-1.6, 3.6), (-0.4, 3.3), [(lambda x: sq(x + 1), "ink"), (lambda x: sq(3 - x), "maroon"), (lambda x: sq(x + 1) + sq(3 - x), "blue")], points=[(-1, 2), (3, 2), (1, 2 * sq(2))]), right_beat=1, right_at="Take the two", els=[
  (0, "up",  '<div class="mono">Graphing a sum · addition of ordinates</div>', None, ""),
  (0, "up",  '<div class="sm">Height of f + g = height of f + height of g</div>', "add the heights", ""),
  (1, "pen", '<div class="wl">' + num(1) + '<span class="pen">x = −1: 0 + 2 = 2</span></div>', "At x equals negative one", ""),
  (2, "pen", '<div class="wl">' + num(2) + '<span class="pen">x = 3: 2 + 0 = 2</span></div>', "At x equals three", ""),
  (3, "pen", '<div class="wl">' + num(3) + '<span class="pen">x = 1: √2 + √2 = ' + hl('2√2 ≈ 2.83') + '</span></div>', "In the middle", ""),
  (4, "up",  '<div class="res">' + TICK + '<span class="sm">Only where <b>both</b> exist: [−1, 3]</span></div>', "only exists", ""),]))
SCENES.append(dict(padtop=110, beats=["Now back to the opening question. f of x is root x, and g of x is x squared minus nine, with domain all real numbers.", "The range of g is from negative nine up to infinity, because the lowest point of that parabola is at negative nine.", "The domain of f is zero to infinity. Negative nine to infinity doesn't fit inside it. So with all real numbers as its domain, f of g does not exist.", "To fix it, restrict g so its outputs are never negative. x squared minus nine is at least zero when x is less than or equal to negative three, or greater than or equal to three.", "With that domain, f of g of x is the square root of x squared minus nine, and now it exists."],
  label="Back to the hook", right=graph("g2", 600, 540, (-6, 6), (-11, 16), [(lambda x: x * x - 9, "blue")], points=[(-3, 0), (3, 0), (0, -9)], shade=[(-6, -3), (3, 6)], labels=[(-3, "−3"), (3, "3")]), right_beat=1, right_at="The range of g", els=[
  (0, "up",  '<div class="mono">Back to the hook</div>', None, ""),
  (0, "pen", '<div class="pen big2">f(x) = √x, &nbsp;g(x) = x² − 9, x ∈ ℝ</div>', "back to the opening", ""),
  (1, "pen", '<div class="wl">' + num(1) + '<span class="pen">ran g = [−9, ∞)</span></div>', "The range of g", ""),
  (2, "pen", '<div class="wl">' + num(2) + '<span class="pen">[−9, ∞) ⊄ [0, ∞) ⇒ no f ∘ g</span></div>', "doesn't fit", ""),
  (3, "pen", '<div class="wl">' + num(3) + '<span class="pen">x² − 9 ≥ 0 ⇒ x ≤ −3 or x ≥ 3</span></div>', "less than or equal to negative three", ""),
  (4, "stamp", '<div class="answer">' + hl('f(g(x)) = √(x² − 9)') + '<br><span style="font-size:.7em">' + hl('x ≤ −3 or x ≥ 3') + '</span></div>', "now it exists", ""),]))
SCENES.append(dict(padtop=120, beats=["Now, the mistakes that cost marks.", "Mistake one. Doing the functions in the wrong order. With f of x equals two x plus one, and g of x equals x squared, writing f of g of x as two x plus one, all squared.", "That's g of f. For f of g, g goes first: square x, then double it and add one. That's two x squared, plus one.", "Mistake two. Reading the domain off the final formula. In example one, f of g of x was root x plus two, so students write x greater than or equal to negative two.", "But the composite can only use x values that g accepts. Its domain is the domain of g, negative one to four."],
  label="Mistakes that cost marks", layout="mistakes", els=[
  (0, "up",  '<div class="mid mr">Mistakes that cost marks</div>', None, ""),
  (1, "up",  '<div class="mono gap">Mistake 1 · wrong order</div>', None, ""),
  (1, "pen", '<div class="mrow"><div class="wrong">' + CROSS + '<span class="pen">' + strike('f(g(x)) = (2x + 1)²') + '</span></div></div>', "writing f of g", ""),
  (2, "pen", '<div class="mrow"><div class="right">' + TICK + '<span class="pen">f(g(x)) = 2x² + 1</span></div></div>', "g goes first", ""),
  (3, "up",  '<div class="mono gap">Mistake 2 · domain from the formula</div>', None, ""),
  (3, "pen", '<div class="mrow"><div class="wrong">' + CROSS + '<span class="pen">' + strike('√(x + 2) ⇒ x ≥ −2') + '</span></div></div>', "students write", ""),
  (4, "pen", '<div class="mrow"><div class="right">' + TICK + '<span class="pen">dom (f ∘ g) = dom g = [−1, 4]</span></div></div>', "Its domain is", ""),]))
SCENES.append(dict(padtop=0, beats=["Here's an exam style question to finish. f of x is the square root of x minus one, for x at least one. g of x is three minus x squared, for all real x. Explain why f of g doesn't exist. Then find the largest domain of g that makes it exist, and write the rule.", "Pause the video and have a go first.", "Welcome back. g is an upside down parabola with its top at three, so the range of g is from negative infinity up to three.", "The domain of f starts at one. Numbers below one, like zero, are in the range of g but not in the domain of f. So f of g doesn't exist.", "We need every output of g to be at least one. So three minus x squared is greater than or equal to one.", "That means x squared is less than or equal to two, so x is between negative root two and root two.", "Then f of g of x is the square root of three minus x squared, minus one. That simplifies to the square root of two minus x squared.", "Quick check. At x equals zero, that's root two. At x equals root two, it's zero. Both are real. And just past root two, g drops below one, which f can't take. That's why root two is the limit."],
  label="Exam-style question", right=graph("g3", 480, 420, (-2, 2), (-0.4, 2), [(lambda x: sq(2 - x * x), "blue")], points=[(0, sq(2)), (-sq(2), 0), (sq(2), 0)]), right_beat=7, right_at="Quick check", pause=1, els=[
  (0, "up",  '<div class="qbox"><span class="tag small">Exam-style</span><span class="qtext">f(x) = √(x − 1), x ≥ 1 and g(x) = 3 − x², x ∈ ℝ. Explain why f ∘ g does not exist. Find the largest domain of g for which it does, and the rule for f(g(x)).</span></div>', None, ""),
  (2, "pen", '<div class="wl s">' + num(1) + '<span class="pen">ran g = (−∞, 3]</span></div>', "the range of g", ""),
  (3, "pen", '<div class="wl s">' + num(2) + '<span class="pen">(−∞, 3] ⊄ [1, ∞) ⇒ f ∘ g doesn\'t exist</span></div>', "So f of g doesn't exist", ""),
  (4, "pen", '<div class="wl s">' + num(3) + '<span class="pen">Need 3 − x² ≥ 1</span></div>', "three minus x squared", ""),
  (5, "pen", '<div class="wl s">' + num(4) + '<span class="pen">x² ≤ 2 ⇒</span><span class="pen ans">' + hl('−√2 ≤ x ≤ √2') + '</span></div>', None, ""),
  (6, "pen", '<div class="wl s">' + num(5) + '<span class="pen">f(g(x)) = √(3 − x² − 1) =</span><span class="pen ans">' + hl('√(2 − x²)') + '</span></div>', "That simplifies", ""),
  (7, "up",  '<div class="res s">' + TICK + '<span class="sm">f(g(0)) = √2, &nbsp;f(g(√2)) = 0</span></div>', "Quick check", ""),]))
SCENES.append(dict(padtop=150, beats=["So, composite functions in one line. f of g means g first, then f. It exists when the range of g fits inside the domain of f, and its domain is the domain of g. Sums and products live where both functions exist.", "Next up is solving equations with logarithms.", "And if you want more practice questions like these, the Show Your Working study guide for your course is linked below. See you in the next one."],
  label="Summary", layout="center", els=[
  (0, "up",  '<div class="big">' + hl('ran g ⊆ dom f') + '</div>', None, ""),
  (0, "up",  '<div class="srow"><span class="eq">f(g(x))</span><span class="sm">g first, then f</span></div>', "g first", ""),
  (0, "up",  '<div class="srow"><span class="eq pn">dom (f ∘ g)</span><span class="sm">= dom g</span></div>', "its domain", ""),
  (0, "up",  '<div class="srow"><span class="eq mr">f + g, fg</span><span class="sm">dom f ∩ dom g</span></div>', "Sums and products", ""),
  (1, "stamp", '<div class="tag gap">Next up: Solving equations with logarithms →</div>', None, ""),]))

# --- packaging -------------------------------------------------------------
YT = dict(
    title="Composite Functions f(g(x)): 4 Exam Questions",
    hook="How to find composite functions f(g(x)), check when a composite exists (range of g inside the domain of f) and find its domain. Plus sum and product functions, their domains and graphing by addition of ordinates.",
    chapters=["The exam question", "What f(g(x)) means", "When does a composite exist?",
              "Example 1: does it exist?", "Example 2: sum and product functions", "Graphing a sum: addition of ordinates",
              "Back to the hook", "Common mistakes that cost marks", "Exam-style question: restricting the domain", "Summary"],
    covered=["Composite functions f(g(x)) and why order matters",
             "The existence condition: range of g is a subset of the domain of f",
             "The domain of a composite, and restricting a domain so a composite exists",
             "Sum and product functions and their domain (the intersection)",
             "Graphing a sum by addition of ordinates"],
    assumes="domain and range",
    problems=[(3, "f(x) = √x, x ≥ 0 and g(x) = x + 2, x ∈ [−1, 4]. Do f ∘ g and g ∘ f exist?"),
              (4, "f(x) = √(x + 1), g(x) = √(3 − x). Find the domain of f + g and fg."),
              (6, "f(x) = √x and g(x) = x² − 9, x ∈ ℝ. Does f ∘ g exist?"),
              (8, "f(x) = √(x − 1), x ≥ 1 and g(x) = 3 − x². Find the largest domain of g for which f ∘ g exists, and its rule.")],
    tags=["composite functions", "f(g(x))", "composite function domain", "when does a composite function exist",
          "range subset of domain", "sum and product functions", "addition of ordinates", "functions", "maths methods"],
    hashtags=["maths", "functions", "compositefunctions"],
)
THUMB = dict(title_a="COMPOSITE", title_b="FUNCTIONS", pen="f(g(x)) = √(x² − 9)",
             head="CHECK<br><span class=\"hlwrap\">FIRST.<b></b></span>",
             stamp_big="f ∘ g", stamp_small="ran ⊆ dom")
SHORTS = [dict(title="Does f(g(x)) exist? Check this first", scenes=[0, 6], caption_hook="Don't just substitute. Check the range first.")]
