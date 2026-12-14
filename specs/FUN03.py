"""Quadratic equations: factorising, completing the square and the formula (FUN03)."""
from lib import graph, TICK, CROSS, hl, strike, frac, num

ID = "FUN03"
TITLE = "Quadratic equations"
FOOTER = "Functions & algebra"

SCENES = []
SCENES.append(dict(padtop=140, beats=["Solve x squared, minus six x, plus four, equals zero.", "Your first instinct is probably to factorise. But no two whole numbers multiply to four and add to negative six, so you're stuck.", "There are three ways to solve a quadratic. By the end of this video you'll know which one to reach for in about five seconds."],
  label="The hook", layout="center", els=[
  (0, "up",  '<div class="mono">Quadratic equations</div>', None, ""),
  (0, "up",  '<div class="mid">Solve:</div>', None, ""),
  (0, "pen", '<div class="pen huge">x² − 6x + 4 = 0</div>', "Solve x squared", ""),
  (1, "stamp", '<div class="tag">Doesn\'t factorise.</div>', "so you're stuck", ""),
  (2, "up",  '<div class="big gap">' + hl('3 methods') + '</div>', "three ways", ""),
  (2, "up",  '<div class="mono">Which one? About five seconds.</div>', "five seconds", ""),]))
SCENES.append(dict(padtop=150, beats=["Every method starts the same way. Get everything on one side, so the equation equals zero.", "Then there are three tools. Factorising, completing the square, and the quadratic formula. All three give the same answers. They just suit different questions.", "Factorising relies on the null factor law. If two things multiply to give zero, then at least one of them must be zero."],
  label="The idea", layout="center", els=[
  (0, "up",  '<div class="mono">Step zero</div>', None, ""),
  (0, "pen", '<div class="pen huge">ax² + bx + c = 0</div>', "equals zero", ""),
  (1, "up",  '<div class="mid gap">Factorise · Complete the square · Formula</div>', "three tools", ""),
  (2, "up",  '<div class="sm gap">' + hl('Null factor law') + '</div>', "null factor law", ""),
  (2, "pen", '<div class="pen big2">A × B = 0 ⇒ A = 0 or B = 0</div>', "If two things multiply", ""),]))
SCENES.append(dict(padtop=110, beats=["Method one: factorising. Solve x squared, minus x, minus twelve, equals zero.", "We need two numbers that multiply to negative twelve and add to negative one. That's negative four and three.", "So it factorises to x minus four, times x plus three, equals zero.", "Now the null factor law. Either x minus four is zero, or x plus three is zero. So x equals four, or x equals negative three.", "On the graph, those are exactly where the parabola crosses the x axis."],
  label="Factorising", right=graph("g1", 620, 540, (-5, 6), (-14, 8), [(lambda x: x*x - x - 12, "ink")], points=[(-3, 0), (4, 0)], labels=[(-3, "−3"), (4, "4")]), right_beat=4, right_at="On the graph", els=[
  (0, "up",  '<div class="mono">Method 1 · factorise</div>', None, ""),
  (0, "pen", '<div class="pen huge">x² − x − 12 = 0</div>', "Solve x squared", ""),
  (1, "pen", '<div class="wl">' + num(1) + '<span class="pen">−4 × 3 = −12,&nbsp; −4 + 3 = −1</span></div>', "two numbers", ""),
  (2, "pen", '<div class="wl">' + num(2) + '<span class="pen">(x − 4)(x + 3) = 0</span></div>', "So it factorises", ""),
  (3, "pen", '<div class="wl">' + num(3) + '<span class="pen">x − 4 = 0&nbsp; or&nbsp; x + 3 = 0</span></div>', "Either x minus four", ""),
  (3, "stamp", '<div class="answer">' + hl('x = 4 &nbsp;or&nbsp; x = −3') + '</div>', "So x equals four", ""),]))
SCENES.append(dict(padtop=50, beats=["Now back to the hook. x squared, minus six x, plus four, equals zero. It doesn't factorise, so let's complete the square.", "Move the four across. x squared, minus six x, equals negative four.", "Take half of the x coefficient. Half of negative six is negative three. Square it to get nine, and add nine to both sides.", "The left side is now a perfect square: x minus three, all squared. And the right side is negative four plus nine, which is five.", "Square root both sides, and don't forget the plus or minus. x minus three equals plus or minus root five.", "So x equals three plus root five, or three minus root five. That's about five point two four, and zero point seven six."],
  label="Completing the square", right=graph("g2", 600, 540, (-1, 7), (-6, 8), [(lambda x: x*x - 6*x + 4, "blue")], points=[(3 - 5**0.5, 0), (3 + 5**0.5, 0)], labels=[(3 - 5**0.5, "0.76"), (3 + 5**0.5, "5.24")]), right_beat=5, right_at="That's about", els=[
  (0, "up",  '<div class="mono">Method 2 · complete the square</div>', None, ""),
  (0, "pen", '<div class="pen huge">x² − 6x + 4 = 0</div>', "Now back to the hook", ""),
  (1, "pen", '<div class="wl">' + num(1) + '<span class="pen">x² − 6x = −4</span></div>', "Move the four", ""),
  (2, "pen", '<div class="wl">' + num(2) + '<span class="pen">x² − 6x + 9 = −4 + 9</span></div>', "add nine to both sides", ""),
  (3, "pen", '<div class="wl">' + num(3) + '<span class="pen">(x − 3)² = 5</span></div>', "perfect square", ""),
  (4, "pen", '<div class="wl">' + num(4) + '<span class="pen">x − 3 = ±√5</span></div>', "x minus three equals", ""),
  (5, "stamp", '<div class="answer">' + hl('x = 3 ± √5') + '</div>', "So x equals", ""),]))
SCENES.append(dict(padtop=40, beats=["Method three: the quadratic formula. It works on every quadratic. Solve two x squared, plus three x, minus four, equals zero.", "Write down a, b and c, with their signs. a is two, b is three, and c is negative four.", "x equals negative b, plus or minus the square root of b squared minus four a c, all over two a.", "Substitute. Negative three, plus or minus the root of three squared, minus four times two times negative four, all over four.", "Under the root, that's nine plus thirty two, which is forty one. So x equals negative three, plus or minus root forty one, all over four.", "That's about zero point eight five, or negative two point three five."],
  label="The quadratic formula", els=[
  (0, "up",  '<div class="mono">Method 3 · the quadratic formula</div>', None, ""),
  (0, "pen", '<div class="pen huge">2x² + 3x − 4 = 0</div>', "Solve two x squared", ""),
  (1, "pen", '<div class="wl">' + num(1) + '<span class="pen">a = 2,&nbsp; b = 3,&nbsp; c = −4</span></div>', "Write down", ""),
  (2, "pen", '<div class="wl">' + num(2) + '<span class="pen">x = ' + frac('−b ± √(b² − 4ac)', '2a') + '</span></div>', "x equals negative b", ""),
  (3, "pen", '<div class="wl">' + num(3) + '<span class="pen">x = ' + frac('−3 ± √(3² − 4(2)(−4))', '2(2)') + '</span></div>', "Substitute", ""),
  (4, "pen", '<div class="wl">' + num(4) + '<span class="pen">x = ' + frac('−3 ± √(9 + 32)', '4') + ' = ' + hl(frac('−3 ± √41', '4')) + '</span></div>', "So x equals", ""),
  (5, "up",  '<div class="res">' + TICK + '<span class="sm">x ≈ 0.85&nbsp; or&nbsp; x ≈ −2.35</span></div>', None, ""),]))
SCENES.append(dict(padtop=40, beats=["So which one do you use? Here's the five second check.", "If it factorises easily, factorise. It's the fastest, and the answers come out exact.", "If a is one and b is even, completing the square is quick and keeps the surds exact. It's also how you find the turning point of a parabola.", "Otherwise, use the formula. It never fails.", "And if the question allows technology, a CAS or graphics calculator will solve it too, or you can graph it and read off the x intercepts. That's a great way to check your algebra."],
  label="Which method?", layout="cards", els=[
  (0, "up",  '<div class="mid">Which method?</div>', None, ""),
  (1, "card", '<div class="card"><div class="eq">Factorise</div><div class="pen sm2">nice numbers<br>fastest · exact</div></div>', None, ""),
  (2, "card", '<div class="card"><div class="eq pn">(x − h)² = k</div><div class="pen sm2">complete the square<br>a = 1, b even</div></div>', None, ""),
  (3, "card", '<div class="card"><div class="eq mr">Formula</div><div class="pen sm2">anything else<br>never fails</div></div>', None, ""),
  (4, "up",  '<div class="sm">Technology: CAS solve, or graph it and read the ' + hl('x intercepts') + '. Great for checking.</div>', "if the question allows technology", ""),]))
SCENES.append(dict(padtop=110, beats=["Now, the mistakes that cost marks.", "Mistake one. x squared equals five x, so divide both sides by x, and get x equals five.", "Dividing by x throws away a solution. Bring everything to one side instead. x squared minus five x equals zero, so x, times x minus five, equals zero. That gives x equals zero, or x equals five.", "Mistake two. x minus one, times x minus two, equals six. So x minus one equals six, and x equals seven.", "No. The null factor law only works when the product is zero. Expand first. x squared, minus three x, plus two, equals six. So x squared, minus three x, minus four, equals zero. That's x minus four, times x plus one, so x equals four, or x equals negative one."],
  label="Mistakes that cost marks", layout="mistakes", els=[
  (0, "up",  '<div class="mid mr">Mistakes that cost marks</div>', None, ""),
  (1, "up",  '<div class="mono gap">Mistake 1 · dividing by x</div>', None, ""),
  (1, "pen", '<div class="mrow"><div class="wrong">' + CROSS + '<span class="pen">' + strike('x² = 5x ⇒ x = 5') + '</span></div></div>', "divide both sides", ""),
  (2, "pen", '<div class="mrow"><div class="right">' + TICK + '<span class="pen">x(x − 5) = 0 ⇒ x = 0 or x = 5</span></div></div>', "Bring everything", ""),
  (3, "up",  '<div class="mono gap">Mistake 2 · null factor law needs zero</div>', None, ""),
  (3, "pen", '<div class="mrow"><div class="wrong">' + CROSS + '<span class="pen">' + strike('(x − 1)(x − 2) = 6 ⇒ x = 7') + '</span></div></div>', "So x minus one equals six", ""),
  (4, "pen", '<div class="mrow"><div class="right">' + TICK + '<span class="pen">(x − 4)(x + 1) = 0 ⇒ x = 4 or x = −1</span></div></div>', "Expand first", ""),]))
SCENES.append(dict(padtop=0, beats=["Here's an exam style question to finish. Solve two x squared, minus four x, minus three, equals zero. Give exact answers in simplest form.", "Pause the video and have a go first.", "Welcome back. Check factorising first. Since a isn't one, we'd need two numbers that multiply to a times c, which is negative six, and add to negative four. There aren't any, so go to the formula.", "a is two, b is negative four, and c is negative three.", "x equals four, plus or minus the root of sixteen plus twenty four, all over four. Careful: negative b is positive four, and negative four times two times negative three is plus twenty four.", "That's four, plus or minus root forty, all over four.", "Simplify the surd. Root forty is root four times root ten, which is two root ten. So x equals four, plus or minus two root ten, all over four.", "Divide every term by two. x equals two, plus or minus root ten, all over two."],
  label="Exam-style question", pause=1, els=[
  (0, "up",  '<div class="qbox"><span class="tag small">Exam-style</span><span class="qtext">Solve 2x² − 4x − 3 = 0. Give exact answers in simplest form.</span></div>', None, ""),
  (2, "pen", '<div class="wl s">' + num(1) + '<span class="pen">ac = 2 × (−3) = −6: no pair adds to −4 → formula</span></div>', "Check factorising", ""),
  (3, "pen", '<div class="wl s">' + num(2) + '<span class="pen">a = 2,&nbsp; b = −4,&nbsp; c = −3</span></div>', None, ""),
  (4, "pen", '<div class="wl s">' + num(3) + '<span class="pen">x = ' + frac('4 ± √(16 + 24)', '4') + '</span></div>', "x equals four", ""),
  (5, "pen", '<div class="wl s">' + num(4) + '<span class="pen">x = ' + frac('4 ± √40', '4') + '</span></div>', "That's four, plus or minus root forty", ""),
  (6, "pen", '<div class="wl s">' + num(5) + '<span class="pen">√40 = 2√10 ⇒ x = ' + frac('4 ± 2√10', '4') + '</span></div>', "Simplify the surd", ""),
  (7, "pen", '<div class="wl s">' + num(6) + '<span class="pen">x =</span><span class="pen ans">' + hl(frac('2 ± √10', '2')) + '</span></div>', "Divide every term", ""),]))
SCENES.append(dict(padtop=150, beats=["So, quadratic equations in one line each. Make it equal zero. Factorise if it's nice. Complete the square when a is one and b is even. And the formula always works.", "Next in the playlist is graphing parabolas, where completing the square hands you the turning point straight away.", "And if you want more practice questions like these, the Show Your Working study guide for your course is linked below. See you in the next one."],
  label="Summary", layout="center", els=[
  (0, "up",  '<div class="big">' + hl('ax² + bx + c = 0') + '</div>', None, ""),
  (0, "up",  '<div class="srow"><span class="eq" style="width:420px;white-space:nowrap">Factorise</span><span class="sm">if it\'s nice</span></div>', "Factorise if", ""),
  (0, "up",  '<div class="srow"><span class="eq pn" style="width:420px;white-space:nowrap">(x − h)² = k</span><span class="sm">a = 1, b even</span></div>', "Complete the square", ""),
  (0, "up",  '<div class="srow"><span class="eq mr" style="width:420px;white-space:nowrap">Formula</span><span class="sm">always works</span></div>', "the formula always works", ""),
  (1, "stamp", '<div class="tag gap">Next up: Graphing parabolas →</div>', None, ""),]))

# --- packaging -------------------------------------------------------------
YT = dict(
    title="Quadratic Equations: Pick the Right Method in 5 Seconds",
    hook="How to solve quadratic equations by factorising, completing the square and the quadratic formula, and how to pick the right method in seconds. Includes exact answers with surds and checking with technology.",
    chapters=["The exam question", "Step zero and the null factor law", "Method 1: factorising",
              "Method 2: completing the square", "Method 3: the quadratic formula", "Which method to use",
              "Common mistakes that cost marks", "Exam-style question", "Summary"],
    covered=["Solving quadratics with the null factor law",
             "Factorising, completing the square and the quadratic formula",
             "Choosing the quickest method, and checking with a CAS or graph",
             "Exact answers with surds in simplest form",
             "The dividing-by-x and null-factor mistakes that lose marks"],
    assumes="factorising simple quadratics and simplifying surds",
    problems=[(2, "Solve x² − x − 12 = 0."), (3, "Solve x² − 6x + 4 = 0 by completing the square."),
              (4, "Solve 2x² + 3x − 4 = 0."), (7, "Solve 2x² − 4x − 3 = 0, giving exact answers in simplest form.")],
    tags=["quadratic equations", "solving quadratics", "quadratic formula", "completing the square", "factorising quadratics",
          "null factor law", "exact answers surds", "how to solve a quadratic", "quadratic equations exam"],
    hashtags=["maths", "quadratics", "quadraticformula"],
)
THUMB = dict(title_a="QUADRATIC", title_b="EQUATIONS", pen="x² − 6x + 4 = 0",
             head="WHICH<br><span class=\"hlwrap\">METHOD?<b></b></span>",
             stamp_big="±", stamp_small="3 methods")
SHORTS = [dict(title="Can't factorise it? Do this", scenes=[0, 3], caption_hook="It doesn't factorise. Complete the square.")]
