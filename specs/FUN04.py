"""The discriminant (FUN04). Reference spec: copy its shape for new videos."""
from lib import graph, TICK, CROSS, hl, strike, frac, num

ID = "FUN04"
TITLE = "The discriminant"          # topbar + chapter source
FOOTER = "Functions & algebra"      # footer right (never a year level)

SCENES = []
SCENES.append(dict(padtop=150, beats=["Here's a question that turns up in almost every Year 11 maths exam.", "Most students start trying to solve it. Don't.", "You only need one number. It's called the discriminant, and by the end of this video you'll find it in about ten seconds."],
  label="The hook", layout="center", els=[
  (0, "up",  '<div class="mono">Year 11 · exam favourite</div>', None, ""),
  (0, "up",  '<div class="mid">For what values of <span class="mr">k</span> does</div>', "question", ""),
  (0, "pen", '<div class="pen huge">x² + kx + 9 = 0</div>', "turns up", ""),
  (0, "up",  '<div class="mid">have two real solutions?</div>', "maths exam", ""),
  (1, "stamp", '<div class="tag">Don\'t solve it.</div>', "Don't", ""),
  (2, "up",  '<div class="big gap">' + hl('Δ = b² − 4ac') + '</div>', "called the discriminant", ""),
  (2, "up",  '<div class="mono">The discriminant · about 10 seconds</div>', "ten seconds", ""),]))
SCENES.append(dict(padtop=160, beats=['Start with the quadratic formula you already know.', 'Look at the part under the square root. b squared, minus four a c.', 'That part decides everything, so it gets its own name: the discriminant. We write it with the Greek letter delta.', "Why does it matter so much? Because you can't take the square root of a negative number. Not with real numbers, anyway."],
  label="The idea", layout="center", els=[
  (0, "up",  '<div class="mono">The quadratic formula</div>', None, ""),
  (0, "pen", '<div class="pen huge">x = ' + frac('−b ± √(' + hl('b² − 4ac') + ')', '2a') + '</div>', "quadratic formula", ""),
  (2, "up",  '<div class="big gap">Δ = b² − 4ac</div>', "own name", ""),
  (2, "up",  '<div class="mono">Δ is "delta" — the discriminant</div>', "Greek letter", ""),
  (3, "up",  '<div class="sm gap">You can\'t square-root a negative.</div>', "Because", ""),
  (3, "pen", '<div class="pen mr">√(negative) → no real answer</div>', "Not with real", ""),]))
SCENES.append(dict(padtop=70, beats=['So there are three cases.', 'If delta is positive, the square root gives a plus answer and a minus answer, so there are two different real solutions. The parabola crosses the x axis twice.', "If delta is zero, plus or minus zero gives the same answer, so there's just one repeated solution. The parabola touches the x axis and turns around.", 'And if delta is negative, there are no real solutions at all. The parabola never reaches the x axis.', 'One bonus. If delta is a perfect square, like one, four or twenty five, the roots are rational too, which means the quadratic factorises nicely.'],
  label="Three cases", layout="cards", els=[
  (0, "up",  '<div class="mid">Three cases</div>', None, ""),
  (1, "card", '<div class="card"><div class="eq">Δ &gt; 0</div>' + graph("g1", 470, 330, (-4, 4), (-5, 6), [(lambda x: x*x - 4, "ink")], points=[(-2, 0), (2, 0)]) + '<div class="pen sm2">two real roots</div></div>', None, ""),
  (2, "card", '<div class="card"><div class="eq pn">Δ = 0</div>' + graph("g2", 470, 330, (-4, 4), (-5, 6), [(lambda x: x*x, "blue")], points=[(0, 0)]) + '<div class="pen sm2">one repeated root</div></div>', None, ""),
  (3, "card", '<div class="card"><div class="eq mr">Δ &lt; 0</div>' + graph("g3", 470, 330, (-4, 4), (-5, 6), [(lambda x: x*x + 2, "maroon")]) + '<div class="pen sm2 mr">no real roots</div></div>', None, ""),
  (4, "up",  '<div class="sm">Bonus: if Δ is a ' + hl('perfect square') + ' (1, 4, 9, 16, 25 …), the roots are rational.</div>', "perfect square", ""),]))
SCENES.append(dict(padtop=120, beats=["Let's try one. How many real solutions does two x squared, minus five x, plus three equals zero have?", 'First, write down a, b and c. Include the signs.', 'Now substitute. Delta equals negative five, in brackets, squared, minus four times two times three.', "That's twenty five minus twenty four, which is one.", "One is positive, so there are two real solutions. And because one is a perfect square, they're rational as well."],
  label="Example 1", right=graph("g4", 620, 520, (0.2, 2.3), (-0.45, 2.4), [(lambda x: 2*x*x - 5*x + 3, "ink")], points=[(1, 0), (1.5, 0)]), right_beat=4, right_at="two real solutions", els=[
  (0, "up",  '<div class="mono">Example 1 · how many real solutions?</div>', None, ""),
  (0, "pen", '<div class="pen huge">2x² − 5x + 3 = 0</div>', "two x squared", ""),
  (1, "pen", '<div class="wl">' + num(1) + '<span class="pen">a = 2,&nbsp; b = −5,&nbsp; c = 3</span></div>', "write down", ""),
  (2, "pen", '<div class="wl">' + num(2) + '<span class="pen">Δ = (−5)² − 4(2)(3)</span></div>', "Delta equals", ""),
  (3, "pen", '<div class="wl">' + num(3) + '<span class="pen">= 25 − 24 = ' + hl('1') + '</span></div>', "twenty five", ""),
  (4, "up",  '<div class="res">' + TICK + '<span class="sm">Δ &gt; 0 → <b>two real solutions</b>, both rational</span></div>', "two real solutions", ""),]))
SCENES.append(dict(padtop=120, beats=['Next one. x squared, plus four x, plus seven equals zero.', 'a is one, b is four, and c is seven.', "Delta is four squared, minus four times one times seven. That's sixteen minus twenty eight, which is negative twelve.", 'Negative, so there are no real solutions. If you graphed it, the whole parabola would sit above the x axis.'],
  label="Example 2", right=graph("g5", 640, 560, (-6, 2), (-2, 10), [(lambda x: x*x + 4*x + 7, "maroon")]), right_beat=3, right_at="If you graphed", els=[
  (0, "up",  '<div class="mono">Example 2</div>', None, ""),
  (0, "pen", '<div class="pen huge">x² + 4x + 7 = 0</div>', "x squared", ""),
  (1, "pen", '<div class="wl">' + num(1) + '<span class="pen">a = 1,&nbsp; b = 4,&nbsp; c = 7</span></div>', None, ""),
  (2, "pen", '<div class="wl">' + num(2) + '<span class="pen">Δ = 4² − 4(1)(7)</span></div>', None, ""),
  (2, "pen", '<div class="wl">' + num(3) + '<span class="pen">= 16 − 28 = ' + hl('−12') + '</span></div>', "sixteen", ""),
  (3, "up",  '<div class="res">' + CROSS + '<span class="sm mr">Δ &lt; 0 → <b>no real solutions</b></span></div>', None, ""),]))
SCENES.append(dict(padtop=50, beats=['Now back to the exam question. For what values of k does x squared, plus k x, plus nine equals zero have two real solutions?', "Two real solutions means delta has to be greater than zero. Write that line down first. It's often worth a mark on its own.", 'Here a is one, b is k, and c is nine. So delta is k squared, minus four times one times nine, which is k squared minus thirty six.', 'So we need k squared minus thirty six to be greater than zero.', "Factorise it. k minus six, times k plus six, is greater than zero. That's a parabola in k with roots at negative six and six, and it's above zero on the outside of the roots.", 'So k is less than negative six, or k is greater than six. About ten seconds, once you know the trick.'],
  label="Example 3", right=graph("g6", 640, 560, (-10, 10), (-40, 50), [(lambda k: k*k - 36, "blue")], points=[(-6, 0), (6, 0)], shade=[(-10, -6), (6, 10)], labels=[(-6, "−6"), (6, "6")], axis="k"), right_beat=4, right_at="That's a parabola", els=[
  (0, "up",  '<div class="mono">Example 3 · back to the exam question</div>', None, ""),
  (0, "pen", '<div class="pen huge">x² + kx + 9 = 0</div>', "For what values", ""),
  (0, "up",  '<div class="sm">Two real solutions. Find k.</div>', "two real solutions", ""),
  (1, "pen", '<div class="wl">' + num(1) + '<span class="pen">Two real solutions ⇒ ' + hl('Δ &gt; 0') + '</span></div>', None, ""),
  (2, "pen", '<div class="wl">' + num(2) + '<span class="pen">Δ = k² − 4(1)(9) = k² − 36</span></div>', "So delta", ""),
  (3, "pen", '<div class="wl">' + num(3) + '<span class="pen">k² − 36 &gt; 0</span></div>', None, ""),
  (4, "pen", '<div class="wl">' + num(4) + '<span class="pen">(k − 6)(k + 6) &gt; 0</span></div>', None, ""),
  (5, "stamp", '<div class="answer">' + hl('k &lt; −6 &nbsp;or&nbsp; k &gt; 6') + '</div>', None, ""),]))
SCENES.append(dict(padtop=120, beats=['Now, the mistakes that cost marks.', 'Mistake one. When b is negative, like negative five, a lot of students type negative five squared into the calculator and get negative twenty five.', 'The calculator squares the five first and then puts the minus sign on. Always use brackets. Negative five, in brackets, squared, is positive twenty five. A squared number is never negative.', 'Mistake two. Solving k squared greater than thirty six, and writing just k greater than six.', 'That misses every negative value. Negative ten squared is a hundred, which is bigger than thirty six too. The full answer is k less than negative six, or k greater than six.'],
  label="Mistakes that cost marks", layout="mistakes", els=[
  (0, "up",  '<div class="mid mr">Mistakes that cost marks</div>', None, ""),
  (1, "up",  '<div class="mono gap">Mistake 1 · negative b</div>', None, ""),
  (1, "pen", '<div class="mrow"><div class="wrong">' + CROSS + '<span class="pen">' + strike('−5² = −25') + '</span></div></div>', "type negative five", ""),
  (2, "pen", '<div class="mrow"><div class="right">' + TICK + '<span class="pen">(−5)² = 25</span></div></div>', "Always use brackets", ""),
  (3, "up",  '<div class="mono gap">Mistake 2 · squared inequalities</div>', None, ""),
  (3, "pen", '<div class="mrow"><div class="wrong">' + CROSS + '<span class="pen">' + strike('k² &gt; 36 ⇒ k &gt; 6') + '</span></div></div>', "Solving k squared", ""),
  (4, "pen", '<div class="mrow"><div class="right">' + TICK + '<span class="pen">k² &gt; 36 ⇒ k &lt; −6 or k &gt; 6</span></div></div>', "The full answer", ""),]))
SCENES.append(dict(padtop=0, beats=["Here's an exam style question to finish. The line y equals two x plus c is a tangent to the parabola y equals x squared, plus four x, plus five. Find c.", 'Pause the video and have a go first.', 'Welcome back. Tangent means the line touches the parabola at exactly one point. So when we set the two equations equal, we need exactly one solution. That means delta equals zero.', 'Set them equal. x squared, plus four x, plus five, equals two x plus c.', 'Move everything to one side. x squared, plus two x, plus five minus c, equals zero.', 'So a is one, b is two, and the constant term is the whole bracket, five minus c.', 'Delta equals two squared, minus four, times one, times five minus c. And that has to equal zero.', "That's four, minus twenty, plus four c, equals zero. So four c equals sixteen, and c equals four.", 'Quick check. With c equals four, the equation becomes x squared plus two x plus one, which is x plus one, all squared. One repeated root, at x equals negative one. It works.'],
  label="Exam-style question", right=graph("g7", 520, 450, (-4, 1.5), (-2, 9), [(lambda x: x*x + 4*x + 5, "blue"), (lambda x: 2*x + 4, "maroon")], points=[(-1, 2)]), right_beat=8, right_at="Quick check", pause=1, els=[
  (0, "up",  '<div class="qbox"><span class="tag small">Exam-style</span><span class="qtext">The line y = 2x + c is a tangent to y = x² + 4x + 5. Find c.</span></div>', None, ""),
  (2, "pen", '<div class="wl s">' + num(1) + '<span class="pen">Tangent ⇒ one point of contact ⇒ ' + hl('Δ = 0') + '</span></div>', "Tangent means", ""),
  (3, "pen", '<div class="wl s">' + num(2) + '<span class="pen">x² + 4x + 5 = 2x + c</span></div>', "x squared", ""),
  (4, "pen", '<div class="wl s">' + num(3) + '<span class="pen">x² + 2x + (5 − c) = 0</span></div>', "x squared", ""),
  (5, "up",  '<div class="wl s"><span class="num ghost"></span><span class="mono">a = 1 · b = 2 · constant = 5 − c</span></div>', None, ""),
  (6, "pen", '<div class="wl s">' + num(4) + '<span class="pen">Δ = 2² − 4(1)(5 − c) = 0</span></div>', None, ""),
  (7, "pen", '<div class="wl s">' + num(5) + '<span class="pen">4 − 20 + 4c = 0 ⇒ 4c = 16 ⇒</span><span class="pen ans">' + hl('c = 4') + '</span></div>', None, ""),
  (8, "up",  '<div class="res s">' + TICK + '<span class="sm">(x + 1)² = 0 → touches at (−1, 2)</span></div>', "One repeated root", ""),]))
SCENES.append(dict(padtop=170, beats=['So, the discriminant in one line. Delta equals b squared minus four a c. Positive means two real roots. Zero means one. Negative means none.', "Next in the playlist is graphing parabolas, where you'll see exactly why the discriminant tells you where the graph sits.", 'And if you want more practice questions like these, the Show Your Working study guide for your course is linked below. See you in the next one.'],
  label="Summary", layout="center", els=[
  (0, "up",  '<div class="big">' + hl('Δ = b² − 4ac') + '</div>', None, ""),
  (0, "up",  '<div class="srow"><span class="eq">Δ &gt; 0</span><span class="sm">two real roots</span></div>', "Positive", ""),
  (0, "up",  '<div class="srow"><span class="eq pn">Δ = 0</span><span class="sm">one repeated root</span></div>', "Zero means", ""),
  (0, "up",  '<div class="srow"><span class="eq mr">Δ &lt; 0</span><span class="sm">no real roots</span></div>', "Negative means", ""),
  (1, "stamp", '<div class="tag gap">Next up: Graphing parabolas →</div>', None, ""),]))

# --- packaging -------------------------------------------------------------
YT = dict(
    title="The Discriminant: Find k in 10 Seconds",
    hook="How to use the discriminant (b² − 4ac) to tell how many real solutions a quadratic has, without solving it. Then use it to find the values of k for two, one or no solutions, and to answer tangent questions.",
    chapters=["The exam question", "Where the discriminant comes from", "Three cases: two, one or no solutions",
              "Example 1: how many solutions?", "Example 2: no real solutions", "Example 3: finding k",
              "Common mistakes that cost marks", "Exam-style tangent question", "Summary"],
    covered=["The discriminant Δ = b² − 4ac and why it comes from the quadratic formula",
             "Δ positive: two real solutions. Δ = 0: one (repeated) solution. Δ negative: no real solutions",
             "Finding the values of k that give two real solutions",
             "Showing a line is a tangent to a parabola using Δ = 0",
             "The sign and bracket mistakes that lose marks"],
    assumes="the quadratic formula",
    problems=[(3, "How many real solutions does 2x² − 5x + 3 = 0 have?"), (4, "How many real solutions does x² + 4x + 7 = 0 have?"),
              (5, "For what values of k does x² + kx + 9 = 0 have two real solutions?"), (7, "The line y = 2x + c is a tangent to y = x² + 4x + 5. Find c.")],
    tags=["discriminant", "the discriminant", "b^2-4ac", "b squared minus 4ac", "discriminant quadratic", "find k discriminant",
          "nature of roots", "quadratic equations", "tangent discriminant"],
    hashtags=["maths", "discriminant", "quadratics"],
)
THUMB = dict(title_a="THE", title_b="DISCRIMINANT", pen="x² + kx + 9 = 0",
             head="DON'T<br><span class=\"strike\">SOLVE<b></b></span> <span class=\"hlwrap\">IT.<b></b></span>",
             stamp_big="Δ", stamp_small="b² − 4ac")
# Shorts: each is (title, [scene indexes]). Scene 0 is the hook; pick a scene that pays it off. Under 60 s ideally, never over 170 s.
SHORTS = [dict(title="Find k without solving the quadratic", scenes=[0, 5], caption_hook="Don't solve it. Use the discriminant.")]
