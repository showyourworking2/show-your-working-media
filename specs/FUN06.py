"""Functions and relations: notation, domain and range (FUN06)."""
import math
from lib import graph, TICK, CROSS, hl, strike, frac, num

ID = "FUN06"
TITLE = "Functions and relations: notation, domain and range"
FOOTER = "Functions & algebra"

def _sq(v):
    return math.sqrt(v)

SCENES = []
SCENES.append(dict(padtop=150, beats=["Here's a domain question that catches out a lot of students. Find the maximal domain of f of x equals the square root of x minus three, all over x minus five.", "Most people write x is greater than or equal to three. And they lose the mark.", "There are two rules hiding in there. By the end of this video, you'll spot both in seconds."],
  label="The hook", layout="center", els=[
  (0, "up",  '<div class="mono">Functions · domain and range</div>', None, ""),
  (0, "up",  '<div class="mid">Find the maximal domain of</div>', "maximal domain", ""),
  (0, "pen", '<div class="pen huge">f(x) = ' + frac('√(x − 3)', 'x − 5') + '</div>', "square root", ""),
  (1, "pen", '<div class="pen mr">' + strike('x ≥ 3') + '</div>', "Most people", ""),
  (1, "stamp", '<div class="tag">Lose the mark.</div>', "lose the mark", ""),
  (2, "up",  '<div class="big gap">' + hl('2 rules') + '</div>', "two rules", ""),]))
SCENES.append(dict(padtop=110, beats=["First, some language. A relation is any set of ordered pairs, like a list of x, y points.", "A function is a special kind of relation. Every x value gives exactly one y value.", "So think about how the x values map to the y values. One-to-one, like y equals x plus one, is a function. Many-to-one, like y equals x squared, is a function too. Two different x values can share a y value.", "But one-to-many, or many-to-many, is not a function. One x value going to two different y values breaks the rule."],
  label="Relations and functions", layout="center", els=[
  (0, "up",  '<div class="mono">Relations and functions</div>', None, ""),
  (0, "up",  '<div class="sm">Relation: any set of ordered pairs (x, y)</div>', "ordered pairs", ""),
  (1, "pen", '<div class="pen mid">Function: each x → ' + hl('exactly one') + ' y</div>', "exactly one", ""),
  (2, "up",  '<div class="srow gap"><span class="eq">one-to-one</span><span class="sm">' + TICK + ' function</span></div>', "One-to-one", ""),
  (2, "up",  '<div class="srow"><span class="eq">many-to-one</span><span class="sm">' + TICK + ' function</span></div>', "Many-to-one", ""),
  (3, "up",  '<div class="srow"><span class="eq mr">one-to-many</span><span class="sm mr">' + CROSS + ' not a function</span></div>', "one-to-many", ""),
  (3, "up",  '<div class="srow"><span class="eq mr">many-to-many</span><span class="sm mr">' + CROSS + ' not a function</span></div>', "many-to-many", ""),]))
SCENES.append(dict(padtop=70, beats=["On a graph, you check this with the vertical line test.", "Slide a vertical line across the graph. If it ever cuts the graph more than once, it's not a function.", "y equals x cubed passes. Every vertical line cuts it once. It's one-to-one.", "y equals x squared passes too. It's many-to-one, but still a function.", "But the circle, x squared plus y squared equals four, fails. The line x equals one cuts it twice, at y equals root three and negative root three."],
  label="The vertical line test", layout="cards", els=[
  (0, "up",  '<div class="mid">The vertical line test</div>', None, ""),
  (1, "up",  '<div class="sm">Cuts more than once → ' + hl('not a function') + '</div>', "more than once", ""),
  (2, "card", '<div class="card"><div class="eq">y = x³</div>' + graph("g1", 470, 330, (-2.2, 2.2), (-5, 5), [(lambda x: x**3, "ink")]) + '<div class="pen sm2">function (one-to-one)</div></div>', None, ""),
  (3, "card", '<div class="card"><div class="eq pn">y = x²</div>' + graph("g2", 470, 330, (-2.4, 2.4), (-1, 5), [(lambda x: x*x, "blue")]) + '<div class="pen sm2">function (many-to-one)</div></div>', None, ""),
  (4, "card", '<div class="card"><div class="eq mr">x² + y² = 4</div>' + graph("g3", 470, 330, (-3, 3), (-2.6, 2.6), [(lambda x: _sq(4 - x*x), "maroon"), (lambda x: -_sq(4 - x*x), "maroon")], points=[(1, math.sqrt(3)), (1, -math.sqrt(3))]) + '<div class="pen sm2 mr">not a function</div></div>', None, ""),]))
SCENES.append(dict(padtop=40, beats=["Now, function notation. f of x is just the y value. Let's say f of x equals x squared, minus three x.", "f of two means put two in for x. Two squared, minus three times two, is four minus six, which is negative two.", "f of a plus one means put the whole bracket in for x. a plus one, all squared, minus three, times a plus one.", "Expand. a squared, plus two a, plus one, minus three a, minus three. That simplifies to a squared, minus a, minus two.", "And f of x equals ten is the other way round. Now you're finding x. x squared, minus three x, minus ten, equals zero.", "That factorises to x minus five, times x plus two. So x equals five, or x equals negative two."],
  label="Example 1: function notation", els=[
  (0, "up",  '<div class="mono">Example 1 · function notation</div>', None, ""),
  (0, "pen", '<div class="pen huge">f(x) = x² − 3x</div>', "Let's say", ""),
  (1, "pen", '<div class="wl">' + num(1) + '<span class="pen">f(2) = 2² − 3(2) = 4 − 6 = ' + hl('−2') + '</span></div>', "f of two", ""),
  (2, "pen", '<div class="wl">' + num(2) + '<span class="pen">f(a + 1) = (a + 1)² − 3(a + 1)</span></div>', "whole bracket", ""),
  (3, "pen", '<div class="wl">' + num(3) + '<span class="pen">= a² + 2a + 1 − 3a − 3 = ' + hl('a² − a − 2') + '</span></div>', "Expand", ""),
  (4, "pen", '<div class="wl">' + num(4) + '<span class="pen">f(x) = 10 ⇒ x² − 3x − 10 = 0</span></div>', "other way round", ""),
  (5, "pen", '<div class="wl">' + num(5) + '<span class="pen">(x − 5)(x + 2) = 0 ⇒ ' + hl('x = 5 or x = −2') + '</span></div>', "factorises", ""),]))
SCENES.append(dict(padtop=60, beats=["Next, the maximal domain, also called the natural domain. It's every x value you're allowed to put in.", "There are two rules. Rule one, you can't divide by zero. Rule two, you can't take the square root of a negative.", "So for g of x equals one over x plus two, the denominator can't be zero. x plus two isn't zero, so x can't be negative two.", "For h of x equals the square root of six minus two x, the inside has to be zero or more. Six minus two x is greater than or equal to zero.", "So two x is less than or equal to six, and x is less than or equal to three.", "And look at the graph. Its lowest point is zero, at x equals three, and it keeps rising as x gets smaller. So the range of h is y greater than or equal to zero."],
  label="Example 2: maximal domain", right=graph("g4", 600, 500, (-5, 5), (-1, 5), [(lambda x: _sq(6 - 2*x), "blue")], points=[(3, 0)]), right_beat=5, right_at="look at the graph", els=[
  (0, "up",  '<div class="mono">Example 2 · maximal (natural) domain</div>', None, ""),
  (1, "up",  '<div class="sm">Rule 1: denominator ≠ 0 &nbsp;·&nbsp; Rule 2: inside √ ≥ 0</div>', "Rule one", ""),
  (2, "pen", '<div class="wl">' + num(1) + '<span class="pen">g(x) = ' + frac('1', 'x + 2') + ' : &nbsp;x ≠ −2</span></div>', "one over", ""),
  (3, "pen", '<div class="wl">' + num(2) + '<span class="pen">h(x) = √(6 − 2x) : &nbsp;6 − 2x ≥ 0</span></div>', "the inside", ""),
  (4, "pen", '<div class="wl">' + num(3) + '<span class="pen">2x ≤ 6 ⇒ ' + hl('x ≤ 3') + '</span></div>', "two x", ""),
  (5, "up",  '<div class="res">' + TICK + '<span class="sm">Domain (−∞, 3] &nbsp;·&nbsp; range [0, ∞)</span></div>', "range of h", ""),]))
SCENES.append(dict(padtop=60, beats=["Range from a graph. f of x equals x squared, minus two x, minus three, but only for x between negative two and three.", "The range is every y value the graph actually reaches. So look at the lowest point and the highest point.", "The turning point is at x equals one. f of one is one, minus two, minus three, which is negative four. That's the lowest point.", "Now the endpoints. f of negative two is four, plus four, minus three, which is five. And f of three is nine, minus six, minus three, which is zero.", "The highest the graph gets is five, and the lowest is negative four. So the range is negative four, up to five."],
  label="Example 3: range from a graph", right=graph("g5", 600, 540, (-2, 3), (-5, 6), [(lambda x: x*x - 2*x - 3, "ink")], points=[(-2, 5), (1, -4), (3, 0)]), right_beat=1, right_at="lowest point", els=[
  (0, "up",  '<div class="mono">Example 3 · range from a graph</div>', None, ""),
  (0, "pen", '<div class="pen huge">f(x) = x² − 2x − 3</div>', "f of x", ""),
  (0, "up",  '<div class="sm">for −2 ≤ x ≤ 3</div>', "only for", ""),
  (2, "pen", '<div class="wl">' + num(1) + '<span class="pen">Turning point: f(1) = 1 − 2 − 3 = −4</span></div>', "turning point", ""),
  (3, "pen", '<div class="wl">' + num(2) + '<span class="pen">f(−2) = 4 + 4 − 3 = 5</span></div>', "f of negative two", ""),
  (3, "pen", '<div class="wl">' + num(3) + '<span class="pen">f(3) = 9 − 6 − 3 = 0</span></div>', "f of three", ""),
  (4, "stamp", '<div class="answer">' + hl('−4 ≤ y ≤ 5') + '</div>', "So the range", ""),]))
SCENES.append(dict(padtop=120, beats=["Back to the hook. f of x equals the square root of x minus three, all over x minus five.", "Rule two. There's a square root, so the inside can't be negative. x minus three is greater than or equal to zero, so x is greater than or equal to three.", "Rule one. There's a denominator, so it can't be zero. x minus five isn't zero, so x can't be five. This is the line most students miss.", "Put them together. x is greater than or equal to three, but x isn't five. In interval notation, that's three to five, including three, joined to five to infinity."],
  label="Back to the hook", els=[
  (0, "up",  '<div class="mono">Back to the hook</div>', None, ""),
  (0, "pen", '<div class="pen huge">f(x) = ' + frac('√(x − 3)', 'x − 5') + '</div>', "Back to the hook", ""),
  (1, "pen", '<div class="wl">' + num(1) + '<span class="pen">√ : x − 3 ≥ 0 ⇒ x ≥ 3</span></div>', "Rule two", ""),
  (2, "pen", '<div class="wl">' + num(2) + '<span class="pen">denominator: x − 5 ≠ 0 ⇒ ' + hl('x ≠ 5') + '</span></div>', "Rule one", ""),
  (3, "stamp", '<div class="answer">' + hl('x ≥ 3, x ≠ 5') + '</div>', "Put them together", ""),
  (3, "up",  '<div class="mono">[3, 5) ∪ (5, ∞)</div>', "interval notation", ""),]))
SCENES.append(dict(padtop=110, beats=["Now, the mistakes that cost marks.", "Mistake one. Finding the range by only checking the endpoints. For x squared minus two x minus three, on negative two to three, the endpoints give zero and five.", "But the graph dips down to negative four in between, at the turning point. Always check for a turning point inside the domain. The range is negative four to five.", "Mistake two. One over the square root of x minus three. Students write x is greater than or equal to three.", "But if x equals three, the bottom is the square root of zero, which is zero, and you can't divide by zero. So x has to be strictly greater than three."],
  label="Mistakes that cost marks", layout="mistakes", els=[
  (0, "up",  '<div class="mid mr">Mistakes that cost marks</div>', None, ""),
  (1, "up",  '<div class="mono gap">Mistake 1 · range from endpoints only</div>', None, ""),
  (1, "pen", '<div class="mrow"><div class="wrong">' + CROSS + '<span class="pen">' + strike('0 ≤ y ≤ 5') + '</span></div></div>', "the endpoints give", ""),
  (2, "pen", '<div class="mrow"><div class="right">' + TICK + '<span class="pen">−4 ≤ y ≤ 5 (turning point)</span></div></div>', "The range is", ""),
  (3, "up",  '<div class="mono gap">Mistake 2 · √ in the denominator</div>', None, ""),
  (3, "pen", '<div class="mrow"><div class="wrong">' + CROSS + '<span class="pen">' + strike('1/√(x − 3): x ≥ 3') + '</span></div></div>', "Students write", ""),
  (4, "pen", '<div class="mrow"><div class="right">' + TICK + '<span class="pen">1/√(x − 3): x &gt; 3</span></div></div>', "strictly greater", ""),]))
SCENES.append(dict(padtop=0, beats=["Here's an exam style question to finish. Find the maximal domain and the range of f of x equals one over the square root of four minus x squared.", "Pause the video and have a go first.", "Welcome back. There's a square root and it's on the bottom. So the inside can't be negative, and it can't be zero either. Four minus x squared has to be greater than zero.", "So x squared is less than four, which means x is between negative two and two. Don't include the ends.", "Now the range. The biggest four minus x squared can be is four, when x is zero. So the square root is at most two, and it's always more than zero.", "One over something greater than zero, but at most two, is at least one half. And as x gets close to two or negative two, the bottom gets tiny, so f of x shoots up forever.", "So the domain is negative two to two, not including the ends, and the range is y greater than or equal to one half."],
  label="Exam-style question", right=graph("g6", 520, 450, (-2.5, 2.5), (-0.6, 4), [(lambda x: 1 / _sq(4 - x*x), "blue")], points=[(0, 0.5)]), right_beat=5, right_at="shoots up", pause=1, els=[
  (0, "up",  '<div class="qbox"><span class="tag small">Exam-style</span><span class="qtext">Find the maximal domain and range of f(x) = 1/√(4 − x²).</span></div>', None, ""),
  (2, "pen", '<div class="wl s">' + num(1) + '<span class="pen">√ on the bottom ⇒ ' + hl('4 − x² &gt; 0') + '</span></div>', "greater than zero", ""),
  (3, "pen", '<div class="wl s">' + num(2) + '<span class="pen">x² &lt; 4 ⇒ −2 &lt; x &lt; 2</span></div>', "x squared is less", ""),
  (4, "pen", '<div class="wl s">' + num(3) + '<span class="pen">max of 4 − x² is 4 ⇒ 0 &lt; √(4 − x²) ≤ 2</span></div>', "biggest", ""),
  (5, "pen", '<div class="wl s">' + num(4) + '<span class="pen">f(x) ≥ ' + frac('1', '2') + ' (and no upper limit)</span></div>', "at least one half", ""),
  (6, "up",  '<div class="res s">' + TICK + '<span class="sm">Domain (−2, 2) &nbsp;·&nbsp; range ' + hl('[½, ∞)') + '</span></div>', "So the domain", ""),]))
SCENES.append(dict(padtop=160, beats=["So, in one line. A function gives each x exactly one y. For the maximal domain, check the denominator isn't zero and the square root isn't negative. For the range, check the endpoints and the turning points.", "Next in the playlist is piecewise and absolute value functions, where one function follows different rules on different parts of its domain.", "And if you want more practice questions like these, the Show Your Working study guide for your course is linked below. See you in the next one."],
  label="Summary", layout="center", els=[
  (0, "up",  '<div class="big">' + hl('each x → one y') + '</div>', None, ""),
  (0, "up",  '<div class="srow"><span class="eq">Domain</span><span class="sm">denominator ≠ 0 · inside √ ≥ 0</span></div>', "maximal domain", ""),
  (0, "up",  '<div class="srow"><span class="eq pn">Range</span><span class="sm">endpoints + turning points</span></div>', "For the range", ""),
  (1, "stamp", '<div class="tag gap">Next up: Piecewise and absolute value functions →</div>', None, ""),]))

# --- packaging -------------------------------------------------------------
YT = dict(
    title="Domain and Range: 2 Rules for the Maximal Domain",
    hook="How to find the domain and range of a function: the vertical line test, f(x) notation, the two rules for the maximal (natural) domain, and how to read the range from a graph. Includes square roots in the denominator and interval notation.",
    chapters=["The domain question", "Relations and functions", "The vertical line test", "Example 1: function notation",
              "Example 2: maximal domain", "Example 3: range from a graph", "Back to the hook",
              "Common mistakes that cost marks", "Exam-style domain and range question", "Summary"],
    covered=["Relations, functions and the four mapping types",
             "The vertical line test",
             "Function notation: f(2), f(a + 1) and solving f(x) = 10",
             "The maximal (natural) domain: denominator not zero, square root not negative",
             "Finding the range from a graph, including turning points",
             "Interval notation"],
    assumes="factorising quadratics",
    problems=[(3, "If f(x) = x² − 3x, find f(2), f(a + 1) and solve f(x) = 10."),
              (4, "Find the maximal domain of g(x) = 1/(x + 2) and h(x) = √(6 − 2x)."),
              (5, "Find the range of f(x) = x² − 2x − 3 for −2 ≤ x ≤ 3."),
              (6, "Find the maximal domain of f(x) = √(x − 3)/(x − 5)."),
              (8, "Find the maximal domain and range of f(x) = 1/√(4 − x²).")],
    tags=["domain and range", "maximal domain", "natural domain", "functions and relations", "function notation",
          "vertical line test", "range from a graph", "interval notation", "domain of a square root function"],
    hashtags=["maths", "functions", "domainandrange"],
)
THUMB = dict(title_a="DOMAIN AND", title_b="RANGE", pen="√(x − 3) / (x − 5)",
             head="<span class=\"strike\">x ≥ 3<b></b></span><br><span class=\"hlwrap\">x ≠ 5<b></b></span>",
             stamp_big="f(x)", stamp_small="2 rules")
SHORTS = [dict(title="The domain mistake almost everyone makes", scenes=[0, 6], caption_hook="x ≥ 3? Not quite. You missed a rule.")]
