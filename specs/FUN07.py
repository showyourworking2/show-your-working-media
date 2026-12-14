"""Piecewise and absolute value functions (FUN07)."""
from lib import graph, TICK, CROSS, hl, strike, frac, num

ID = "FUN07"
TITLE = "Piecewise and absolute value functions"
FOOTER = "Functions & algebra"

def _hyb(x):
    if x < -1:
        return x + 3
    if x <= 2:
        return x*x + 1
    return 5

SCENES = []
SCENES.append(dict(padtop=150, beats=["Quick one. Solve the absolute value of two x minus three, equals five.", "Most students write two x minus three equals five, get x equals four, and stop. That's only half the marks.", "There's a second answer hiding in there. By the end of this video, you'll never miss it again."],
  label="The hook", layout="center", els=[
  (0, "up",  '<div class="mono">Absolute value · solving</div>', None, ""),
  (0, "up",  '<div class="mid">Solve</div>', "Quick one", ""),
  (0, "pen", '<div class="pen huge">|2x − 3| = 5</div>', "Solve the absolute", ""),
  (1, "pen", '<div class="pen mr">x = 4 … and stop?</div>', "get x equals four", ""),
  (1, "stamp", '<div class="tag">Half the marks.</div>', "half the marks", ""),
  (2, "up",  '<div class="big gap">' + hl('2 answers') + '</div>', "second answer", ""),]))
SCENES.append(dict(padtop=120, beats=["Start with what absolute value means. The absolute value of x is the distance from x to zero on the number line.", "Distance is never negative. So the absolute value of four is four, and the absolute value of negative four is also four.", "That gives a piecewise rule. If x is zero or more, the absolute value of x is just x. If x is negative, it's negative x, which flips the sign and makes it positive.", "A function like this, with different rules on different parts of the domain, is called a piecewise, or hybrid, function."],
  label="The idea", layout="center", els=[
  (0, "up",  '<div class="mono">What |x| means</div>', None, ""),
  (0, "up",  '<div class="mid">|x| = distance from 0</div>', "distance from x to zero", ""),
  (1, "pen", '<div class="pen big">|4| = 4 &nbsp;&nbsp; |−4| = 4</div>', "absolute value of four", ""),
  (2, "pen", '<div class="pen mid">|x| = x, &nbsp;x ≥ 0</div>', "zero or more", ""),
  (2, "pen", '<div class="pen mid">|x| = −x, &nbsp;x &lt; 0</div>', "If x is negative", ""),
  (3, "up",  '<div class="sm gap">Different rules on different parts → ' + hl('piecewise (hybrid)') + '</div>', "is called a piecewise", ""),]))
SCENES.append(dict(padtop=70, beats=["Here's what that looks like on a graph.", "y equals the absolute value of x is a V shape, with its corner at the origin. Each arm has gradient one or negative one.", "Shift it like any other graph. y equals the absolute value of x minus two, plus one, moves the corner to two, one.", "And for the absolute value of a whole function, take every part that's below the x axis and reflect it up. Nothing stays below the axis."],
  label="Absolute value graphs", layout="cards", els=[
  (0, "up",  '<div class="mid">Absolute value graphs</div>', None, ""),
  (1, "card", '<div class="card"><div class="eq">y = |x|</div>' + graph("g1", 470, 330, (-4, 4), (-1, 5), [(lambda x: abs(x), "ink")], points=[(0, 0)]) + '<div class="pen sm2">corner at (0, 0)</div></div>', None, ""),
  (2, "card", '<div class="card"><div class="eq pn">y = |x − 2| + 1</div>' + graph("g2", 470, 330, (-2, 6), (-1, 6), [(lambda x: abs(x - 2) + 1, "blue")], points=[(2, 1)]) + '<div class="pen sm2">corner at (2, 1)</div></div>', None, ""),
  (3, "card", '<div class="card"><div class="eq mr">y = |x² − 4|</div>' + graph("g3", 470, 330, (-3.2, 3.2), (-1, 6), [(lambda x: abs(x*x - 4), "maroon")], points=[(-2, 0), (2, 0)]) + '<div class="pen sm2 mr">below the axis → reflect up</div></div>', None, ""),
  (3, "up",  '<div class="sm">reflect every part below the axis up</div>', "reflect it up", ""),]))
SCENES.append(dict(padtop=40, beats=["Let's sketch a hybrid function. f of x equals x plus three when x is less than negative one. x squared plus one from negative one to two. And five when x is more than two.", "To find a value, first pick the right rule. f of negative three uses the first rule. Negative three plus three is zero.", "f of one uses the middle rule. One squared, plus one, is two.", "Now check where the pieces meet. At x equals negative one, the first rule gives two, and the middle rule gives one plus one, which is also two. They join.", "At x equals two, the middle rule gives four plus one, which is five, and the last rule is five. They join too, so there are no gaps.", "If the pieces didn't meet, you'd draw a closed dot on the end that's included, and an open dot on the end that isn't."],
  label="Example 1: a hybrid function", right=graph("g4", 560, 500, (-4, 4), (-1, 6), [(_hyb, "ink")], points=[(-3, 0), (-1, 2), (2, 5)]), right_beat=3, right_at="where the pieces meet", els=[
  (0, "up",  '<div class="mono">Example 1 · a hybrid function</div>', None, ""),
  (0, "up",  '<div class="sm">f(x) = x + 3, x &lt; −1 &nbsp;·&nbsp; x² + 1, −1 ≤ x ≤ 2 &nbsp;·&nbsp; 5, x &gt; 2</div>', "f of x equals", ""),
  (1, "pen", '<div class="wl">' + num(1) + '<span class="pen">f(−3) = −3 + 3 = ' + hl('0') + '</span></div>', "f of negative three", ""),
  (2, "pen", '<div class="wl">' + num(2) + '<span class="pen">f(1) = 1² + 1 = ' + hl('2') + '</span></div>', "f of one", ""),
  (3, "pen", '<div class="wl">' + num(3) + '<span class="pen">x = −1: −1 + 3 = 2, (−1)² + 1 = 2 ✓</span></div>', "At x equals negative one", ""),
  (4, "pen", '<div class="wl">' + num(4) + '<span class="pen">x = 2: 2² + 1 = 5, and 5 ✓</span></div>', "At x equals two", ""),
  (5, "up",  '<div class="mono">Gap? closed ● included · open ○ not included</div>', "closed dot", ""),]))
SCENES.append(dict(padtop=60, beats=["Now sketch y equals the absolute value of x squared, minus two x, minus three.", "Start with the graph inside. x squared minus two x minus three factorises to x minus three, times x plus one. So it crosses the x axis at negative one and three.", "Its turning point is halfway between the intercepts, at x equals one. One, minus two, minus three, is negative four. So the turning point is one, negative four.", "Between negative one and three, the graph is below the axis. Reflect that part up. The turning point flips to one, four.", "And the y intercept was negative three, so it becomes positive three. Everything outside negative one to three stays exactly where it was."],
  label="Example 2: sketching |f(x)|", right=graph("g5", 600, 540, (-2.5, 4.5), (-5, 9), [(lambda x: x*x - 2*x - 3, "maroon"), (lambda x: abs(x*x - 2*x - 3), "blue")], points=[(-1, 0), (3, 0), (1, 4), (0, 3)]), right_beat=3, right_at="Reflect that part up", els=[
  (0, "up",  '<div class="mono">Example 2 · sketching |f(x)|</div>', None, ""),
  (0, "pen", '<div class="pen huge">y = |x² − 2x − 3|</div>', "Now sketch", ""),
  (1, "pen", '<div class="wl">' + num(1) + '<span class="pen">x² − 2x − 3 = (x − 3)(x + 1)</span></div>', "factorises", ""),
  (1, "pen", '<div class="wl">' + num(2) + '<span class="pen">x-intercepts: −1 and 3</span></div>', "crosses the x axis", ""),
  (2, "pen", '<div class="wl">' + num(3) + '<span class="pen">halfway, x = 1: 1 − 2 − 3 = −4 → (1, −4)</span></div>', "turning point is halfway", ""),
  (3, "pen", '<div class="wl">' + num(4) + '<span class="pen">reflect up: (1, −4) → ' + hl('(1, 4)') + '</span></div>', "flips to", ""),
  (4, "pen", '<div class="wl">' + num(5) + '<span class="pen">y-intercept: −3 → ' + hl('3') + '</span></div>', "y intercept", ""),]))
SCENES.append(dict(padtop=60, beats=["Back to the hook. The absolute value of two x minus three, equals five.", "The inside is five away from zero. So the inside could be five, or it could be negative five. Two cases.", "Case one. Two x minus three equals five. Two x equals eight, so x equals four.", "Case two. Two x minus three equals negative five. Two x equals negative two, so x equals negative one.", "Check them. Two times four, minus three, is five. Two times negative one, minus three, is negative five, and its absolute value is five. Both work.", "On the graph, the V shape meets the line y equals five twice. Two answers."],
  label="Back to the hook", right=graph("g6", 560, 500, (-3, 6), (-1, 9), [(lambda x: abs(2*x - 3), "blue"), (lambda x: 5, "maroon")], points=[(-1, 5), (4, 5)]), right_beat=5, right_at="On the graph", els=[
  (0, "up",  '<div class="mono">Back to the hook</div>', None, ""),
  (0, "pen", '<div class="pen huge">|2x − 3| = 5</div>', "Back to the hook", ""),
  (1, "up",  '<div class="sm">inside = 5 &nbsp;or&nbsp; inside = −5</div>', "Two cases", ""),
  (2, "pen", '<div class="wl">' + num(1) + '<span class="pen">2x − 3 = 5 ⇒ 2x = 8 ⇒ x = 4</span></div>', "Case one", ""),
  (3, "pen", '<div class="wl">' + num(2) + '<span class="pen">2x − 3 = −5 ⇒ 2x = −2 ⇒ x = −1</span></div>', "Case two", ""),
  (4, "pen", '<div class="wl">' + num(3) + '<span class="pen">check: |5| = 5 ✓ &nbsp;|−5| = 5 ✓</span></div>', "Check them", ""),
  (5, "stamp", '<div class="answer">' + hl('x = 4 or x = −1') + '</div>', "Two answers", ""),]))
SCENES.append(dict(padtop=110, beats=["Now, the mistakes that cost marks.", "Mistake one. Thinking absolute value means just make every sign positive. So the absolute value of x minus five becomes x plus five.", "Try x equals two. The absolute value of two minus five is the absolute value of negative three, which is three. But two plus five is seven. The absolute value works on the whole inside, after you've worked it out.", "Mistake two. Sketching y equals the absolute value of x squared minus two x minus three, and leaving the turning point at one, negative four.", "An absolute value graph never goes below the x axis. The part between negative one and three flips up, so the turning point is at one, four."],
  label="Mistakes that cost marks", layout="mistakes", els=[
  (0, "up",  '<div class="mid mr">Mistakes that cost marks</div>', None, ""),
  (1, "up",  '<div class="mono gap">Mistake 1 · making every sign positive</div>', None, ""),
  (1, "pen", '<div class="mrow"><div class="wrong">' + CROSS + '<span class="pen">' + strike('|x − 5| = x + 5') + '</span></div></div>', "becomes x plus five", ""),
  (2, "pen", '<div class="mrow"><div class="right">' + TICK + '<span class="pen">|2 − 5| = |−3| = 3, &nbsp;but 2 + 5 = 7</span></div></div>', "Try x equals two", ""),
  (3, "up",  '<div class="mono gap">Mistake 2 · nothing below the axis</div>', None, ""),
  (3, "pen", '<div class="mrow"><div class="wrong">' + CROSS + '<span class="pen">' + strike('turning point (1, −4)') + '</span></div></div>', "leaving the turning point", ""),
  (4, "pen", '<div class="mrow"><div class="right">' + TICK + '<span class="pen">turning point (1, 4)</span></div></div>', "flips up", ""),]))
SCENES.append(dict(padtop=0, beats=["Here's an exam style question to finish. Solve the absolute value of x minus one, equals two x plus one.", "Pause the video and have a go first.", "Welcome back. Same two cases. Case one. x minus one equals two x plus one. Take x from both sides. Negative one equals x plus one, so x equals negative two.", "Case two. x minus one equals the negative of the whole bracket, two x plus one. That's x minus one equals negative two x minus one. So three x equals zero, and x equals zero.", "Now the step that gets the marks. Check each one in the original equation. x equals negative two. The left side is the absolute value of negative three, which is three. The right side is negative four plus one, which is negative three. They don't match. Reject it.", "x equals zero. The left side is the absolute value of negative one, which is one. The right side is zero plus one, which is one. That works.", "So the only solution is x equals zero. The right side has an x in it, so it could be negative, and an absolute value can never equal a negative number. That's why you always check."],
  label="Exam-style question", right=graph("g7", 520, 450, (-3, 3), (-5, 5), [(lambda x: abs(x - 1), "blue"), (lambda x: 2*x + 1, "maroon")], points=[(0, 1)]), right_beat=6, right_at="the only solution", pause=1, els=[
  (0, "up",  '<div class="qbox"><span class="tag small">Exam-style</span><span class="qtext">Solve |x − 1| = 2x + 1.</span></div>', None, ""),
  (2, "pen", '<div class="wl s">' + num(1) + '<span class="pen">x − 1 = 2x + 1 ⇒ −1 = x + 1 ⇒ x = −2</span></div>', "Case one", ""),
  (3, "pen", '<div class="wl s">' + num(2) + '<span class="pen">x − 1 = −2x − 1 ⇒ 3x = 0 ⇒ x = 0</span></div>', "Case two", ""),
  (4, "pen", '<div class="wl s">' + num(3) + '<span class="pen">x = −2: |−3| = 3, but 2(−2) + 1 = −3 ' + CROSS + '</span></div>', "Reject it", ""),
  (5, "pen", '<div class="wl s">' + num(4) + '<span class="pen">x = 0: |−1| = 1, and 2(0) + 1 = 1 ' + TICK + '</span></div>', "That works", ""),
  (6, "stamp", '<div class="answer">' + hl('x = 0') + '</div>', "only solution", ""),]))
SCENES.append(dict(padtop=170, beats=["So, in one line. Absolute value is distance from zero. To solve, split into two cases, inside equals plus or minus. Then check every answer. And to sketch the absolute value of f of x, reflect everything below the axis up.", "Next in the playlist is circles and semicircles, where you'll find the centre and radius from an equation.", "And if you want more practice questions like these, the Show Your Working study guide for your course is linked below. See you in the next one."],
  label="Summary", layout="center", els=[
  (0, "up",  '<div class="big">' + hl('|x| = distance from 0') + '</div>', None, ""),
  (0, "up",  '<div class="srow"><span class="eq">Solve</span><span class="sm">two cases: inside = ± · then check</span></div>', "To solve", ""),
  (0, "up",  '<div class="srow"><span class="eq pn">Sketch</span><span class="sm">reflect below the axis up</span></div>', "to sketch", ""),
  (1, "stamp", '<div class="tag gap">Next up: Circles and semicircles →</div>', None, ""),]))

# --- packaging -------------------------------------------------------------
YT = dict(
    title="Absolute Value Equations: The 2nd Answer You Miss",
    hook="How to solve absolute value equations with two cases, and why you must check each answer. Also: sketching piecewise (hybrid) functions, the graph of y = |x| and how to sketch y = |f(x)| by reflecting the part below the x axis.",
    chapters=["The absolute value equation", "What absolute value means", "Absolute value graphs", "Example 1: a hybrid function",
              "Example 2: sketching |f(x)|", "Back to the hook: two cases", "Common mistakes that cost marks",
              "Exam-style absolute value equation", "Summary"],
    covered=["Absolute value as distance from zero, and its piecewise definition",
             "Sketching piecewise (hybrid) functions and checking where the pieces join",
             "Graphs of y = |x|, y = |x − h| + k and y = |f(x)|",
             "Solving absolute value equations with two cases",
             "Checking for answers that don't work"],
    assumes="factorising quadratics and solving linear equations",
    problems=[(3, "Evaluate a hybrid function and check where its pieces join."),
              (4, "Sketch y = |x² − 2x − 3|."),
              (5, "Solve |2x − 3| = 5."),
              (7, "Solve |x − 1| = 2x + 1.")],
    tags=["absolute value equations", "absolute value", "solving absolute value equations", "piecewise functions",
          "hybrid functions", "modulus function", "graph of y = |f(x)|", "absolute value graphs", "modulus equations"],
    hashtags=["maths", "absolutevalue", "functions"],
)
THUMB = dict(title_a="ABSOLUTE", title_b="VALUE", pen="|2x − 3| = 5",
             head="x = 4<br><span class=\"hlwrap\">AND …?<b></b></span>",
             stamp_big="±", stamp_small="2 cases")
SHORTS = [dict(title="The absolute value answer everyone misses", scenes=[0, 5], caption_hook="x = 4? You're missing an answer.")]
