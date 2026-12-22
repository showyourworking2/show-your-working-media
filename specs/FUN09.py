"""Polynomial division, remainder and factor theorems (FUN09)."""
from lib import graph, TICK, CROSS, hl, strike, frac, num

ID = "FUN09"
TITLE = "Remainder and factor theorems"
FOOTER = "Functions & algebra"

SCENES = []
SCENES.append(dict(padtop=150, beats=["Factorise this cubic. Two x cubed, minus three x squared, minus eleven x, plus six.", "No common factor. No grouping trick. And guessing brackets could take forever.", "But one simple test finds a factor in seconds. It's called the factor theorem, and by the end of this video you'll factorise cubics like this in seconds."],
  label="The hook", layout="center", els=[
  (0, "up",  '<div class="mono">Exam favourite · factorise fully</div>', None, ""),
  (0, "pen", '<div class="pen huge">2x³ − 3x² − 11x + 6</div>', "Two x cubed", ""),
  (1, "up",  '<div class="mid">No common factor. No grouping.</div>', "No common factor", ""),
  (1, "stamp", '<div class="tag">Don\'t guess the brackets.</div>', "guessing brackets", ""),
  (2, "up",  '<div class="big gap">' + hl('P(a) = 0 ⇒ (x − a) is a factor') + '</div>', "factor theorem", ""),
  (2, "up",  '<div class="mono">Remainder &amp; factor theorems</div>', "in seconds", ""),]))
SCENES.append(dict(padtop=60, beats=["Dividing polynomials works just like dividing numbers. Seventeen divided by five is three, remainder two. So seventeen equals five times three, plus two.", "Let's divide x cubed, minus four x squared, plus x, plus seven, by x minus two. We build the answer one term at a time.", "x cubed divided by x is x squared. Multiply: x squared, times x minus two, is x cubed minus two x squared. Subtract that, and you're left with negative two x squared, plus x, plus seven.", "Negative two x squared divided by x is negative two x. Multiply: negative two x squared, plus four x. Subtract, and you're left with negative three x, plus seven.", "Negative three x divided by x is negative three. Multiply: negative three x, plus six. Subtract, and you're left with just one. That's the remainder.", "So the quotient is x squared, minus two x, minus three, and the remainder is one. Just like the numbers: the polynomial equals x minus two, times the quotient, plus the remainder."],
  label="Polynomial long division", els=[
  (0, "up",  '<div class="mono">Dividing polynomials · just like numbers</div>', None, ""),
  (0, "pen", '<div class="mid">17 = 5 × 3 + 2</div>', "So seventeen equals", ""),
  (1, "pen", '<div class="pen huge">(x³ − 4x² + x + 7) ÷ (x − 2)</div>', "Let's divide", ""),
  (2, "pen", '<div class="wl">' + num(1) + '<span class="pen">x² · subtract x³ − 2x² → −2x² + x + 7</span></div>', "Subtract that", ""),
  (3, "pen", '<div class="wl">' + num(2) + '<span class="pen">−2x · subtract −2x² + 4x → −3x + 7</span></div>', "Subtract, and", ""),
  (4, "pen", '<div class="wl">' + num(3) + '<span class="pen">−3 · subtract −3x + 6 → 1</span></div>', "Subtract, and", ""),
  (5, "up",  '<div class="res">' + TICK + '<span class="sm">x³ − 4x² + x + 7 = (x − 2)(' + hl('x² − 2x − 3') + ') + ' + hl('1') + '</span></div>', "So the quotient", ""),]))
SCENES.append(dict(padtop=100, beats=["Now here's the shortcut. Any division by x minus a can be written like this: P of x equals x minus a, times a quotient Q of x, plus a remainder R.", "Put x equals a. The bracket x minus a becomes zero, so the whole first part disappears, and P of a equals R.", "That's the remainder theorem. When you divide P of x by x minus a, the remainder is P of a.", "Check it on our division. P of two is eight, minus sixteen, plus two, plus seven, which is one. The same remainder, with no long division.", "Dividing by x plus two instead? Then a is negative two. P of negative two is negative eight, minus sixteen, minus two, plus seven, which is negative nineteen.", "And for a divisor like a x minus b, the remainder is P of b over a."],
  label="The remainder theorem", els=[
  (0, "up",  '<div class="mono">The remainder theorem</div>', None, ""),
  (0, "pen", '<div class="pen huge">P(x) = (x − a)·Q(x) + R</div>', "P of x equals", ""),
  (1, "pen", '<div class="wl">' + num(1) + '<span class="pen">x = a:  P(a) = 0 · Q(a) + R = R</span></div>', "Put x equals a", ""),
  (2, "up",  '<div class="big">' + hl('remainder = P(a)') + '</div>', "remainder theorem", ""),
  (3, "pen", '<div class="wl">' + num(2) + '<span class="pen">÷ (x − 2):  P(2) = 8 − 16 + 2 + 7 = 1 ✓</span></div>', "P of two", ""),
  (4, "pen", '<div class="wl">' + num(3) + '<span class="pen">÷ (x + 2):  P(−2) = −8 − 16 − 2 + 7 = −19</span></div>', "P of negative two", ""),
  (5, "up",  '<div class="sm">÷ (ax − b):  remainder = P(b/a)</div>', "a x minus b", ""),]))
SCENES.append(dict(padtop=170, beats=["And if the remainder is zero, x minus a divides in exactly. That's the factor theorem.", "If P of a equals zero, then x minus a is a factor of P of x. And it works backwards too: if x minus a is a factor, P of a is zero.", "So to factorise a cubic, hunt for a value that makes P zero. But which values do you try?", "With integer coefficients, any integer root must divide the constant term, and it can be positive or negative. If the leading coefficient isn't one, also try fractions: a factor of the constant, over a factor of the leading coefficient."],
  label="The factor theorem", layout="center", els=[
  (0, "up",  '<div class="mono">The factor theorem</div>', None, ""),
  (1, "up",  '<div class="big">' + hl('P(a) = 0 ⇔ (x − a) is a factor') + '</div>', "If P of a", ""),
  (2, "up",  '<div class="mid gap">Which values of a should you try?</div>', "which values", ""),
  (3, "up",  '<div class="sm">Integer roots: ± factors of the constant term</div>', "integer root", ""),
  (3, "up",  '<div class="sm">Fractions: ± (factor of constant) ÷ (factor of leading coefficient)</div>', "also try fractions", ""),]))
SCENES.append(dict(padtop=110, beats=["Example one. Factorise x cubed, minus two x squared, minus five x, plus six.", "The constant is six, so try one first. P of one is one, minus two, minus five, plus six, which is zero. So x minus one is a factor.", "Divide by x minus one, the same way as before. The quotient is x squared, minus x, minus six, with remainder zero.", "Now factorise the quadratic. x squared, minus x, minus six, is x minus three, times x plus two.", "So the cubic is x minus one, times x minus three, times x plus two. The graph crosses the x axis at one, three and negative two."],
  label="Example 1", right=graph("g1", 600, 540, (-3, 4), (-8, 10), [(lambda x: x**3 - 2*x**2 - 5*x + 6, "ink")], points=[(-2, 0), (1, 0), (3, 0)]), right_beat=4, right_at="The graph crosses", els=[
  (0, "up",  '<div class="mono">Example 1 · factorise fully</div>', None, ""),
  (0, "pen", '<div class="pen huge">x³ − 2x² − 5x + 6</div>', "Example one", ""),
  (1, "pen", '<div class="wl">' + num(1) + '<span class="pen">P(1) = 1 − 2 − 5 + 6 = 0 ⇒ (x − 1) is a factor</span></div>', "P of one", ""),
  (2, "pen", '<div class="wl">' + num(2) + '<span class="pen">÷ (x − 1) → x² − x − 6, remainder 0</span></div>', "The quotient", ""),
  (3, "pen", '<div class="wl">' + num(3) + '<span class="pen">x² − x − 6 = (x − 3)(x + 2)</span></div>', None, ""),
  (4, "stamp", '<div class="answer">' + hl('(x − 1)(x − 3)(x + 2)') + '</div>', None, ""),]))
SCENES.append(dict(padtop=60, beats=["Back to the opening question. Factorise two x cubed, minus three x squared, minus eleven x, plus six.", "Try the factors of six, in order. P of one is negative six. P of negative one is twelve. P of two is negative twelve. No luck yet.", "P of negative two is negative sixteen, minus twelve, plus twenty two, plus six. That's zero! So x plus two is a factor.", "Divide by x plus two. The quotient is two x squared, minus seven x, plus three, remainder zero.", "Factorise the quadratic: two x minus one, times x minus three.", "So the cubic equals x plus two, times two x minus one, times x minus three. Roots at negative two, one half, and three."],
  label="Back to the opening question", right=graph("g2", 600, 560, (-3, 4), (-14, 14), [(lambda x: 2*x**3 - 3*x**2 - 11*x + 6, "blue")], points=[(-2, 0), (0.5, 0), (3, 0)]), right_beat=5, right_at="Roots at", els=[
  (0, "up",  '<div class="mono">Back to the opening question</div>', None, ""),
  (0, "pen", '<div class="pen huge">2x³ − 3x² − 11x + 6</div>', "Factorise two", ""),
  (1, "pen", '<div class="wl">' + num(1) + '<span class="pen">P(1) = −6,  P(−1) = 12,  P(2) = −12</span></div>', "P of one", ""),
  (2, "pen", '<div class="wl">' + num(2) + '<span class="pen">P(−2) = −16 − 12 + 22 + 6 = 0 ⇒ (x + 2)</span></div>', "That's zero", ""),
  (3, "pen", '<div class="wl">' + num(3) + '<span class="pen">÷ (x + 2) → 2x² − 7x + 3</span></div>', "The quotient", ""),
  (4, "pen", '<div class="wl">' + num(4) + '<span class="pen">2x² − 7x + 3 = (2x − 1)(x − 3)</span></div>', None, ""),
  (5, "stamp", '<div class="answer">' + hl('(x + 2)(2x − 1)(x − 3)') + '</div>', None, ""),]))
SCENES.append(dict(padtop=120, beats=["Now, the mistakes that cost marks.", "Mistake one. Getting the sign of a wrong. To find the remainder when dividing by x plus two, students work out P of two.", "But x plus two is x minus negative two, so a is negative two. You need P of negative two. Set the divisor equal to zero to find the value.", "Mistake two. Stopping too early. Writing x plus two, times two x squared, minus seven x, plus three, and calling it done.", "The question said factorise fully. That quadratic factorises, so keep going: x plus two, times two x minus one, times x minus three."],
  label="Mistakes that cost marks", layout="mistakes", els=[
  (0, "up",  '<div class="mid mr">Mistakes that cost marks</div>', None, ""),
  (1, "up",  '<div class="mono gap">Mistake 1 · the sign of a</div>', None, ""),
  (1, "pen", '<div class="mrow"><div class="wrong">' + CROSS + '<span class="pen">' + strike('÷ (x + 2) → P(2)') + '</span></div></div>', "students work out", ""),
  (2, "pen", '<div class="mrow"><div class="right">' + TICK + '<span class="pen">÷ (x + 2) → P(−2)</span></div></div>', "You need", ""),
  (3, "up",  '<div class="mono gap">Mistake 2 · not factorising fully</div>', None, ""),
  (3, "pen", '<div class="mrow"><div class="wrong">' + CROSS + '<span class="pen">' + strike('(x + 2)(2x² − 7x + 3)') + '</span></div></div>', "Writing x plus two", ""),
  (4, "pen", '<div class="mrow"><div class="right">' + TICK + '<span class="pen">(x + 2)(2x − 1)(x − 3)</span></div></div>', "keep going", ""),]))
SCENES.append(dict(padtop=0, beats=["Here's an exam style question to finish. P of x equals x cubed, plus a x squared, plus b x, plus twelve. x minus two is a factor, and when P of x is divided by x plus one, the remainder is eighteen. Find a and b, then factorise P of x fully.", "Pause the video and have a go first.", "Welcome back. x minus two is a factor, so P of two equals zero. Eight, plus four a, plus two b, plus twelve, equals zero. That simplifies to two a plus b equals negative ten.", "The remainder for x plus one is P of negative one. Negative one, plus a, minus b, plus twelve, equals eighteen. So a minus b equals seven.", "Add the two equations. Three a equals negative three, so a equals negative one, and then b equals negative eight.", "So P of x is x cubed, minus x squared, minus eight x, plus twelve. Divide by x minus two to get x squared, plus x, minus six.", "And x squared, plus x, minus six, is x plus three, times x minus two. So P of x equals x minus two, all squared, times x plus three."],
  label="Exam-style question", pause=1, els=[
  (0, "up",  '<div class="qbox"><span class="tag small">Exam-style</span><span class="qtext">P(x) = x³ + ax² + bx + 12. (x − 2) is a factor, and dividing by (x + 1) leaves remainder 18. Find a and b, then factorise P(x) fully.</span></div>', None, ""),
  (2, "pen", '<div class="wl s">' + num(1) + '<span class="pen">P(2) = 0: 8 + 4a + 2b + 12 = 0 ⇒ 2a + b = −10</span></div>', "P of two equals zero", ""),
  (3, "pen", '<div class="wl s">' + num(2) + '<span class="pen">P(−1) = 18: −1 + a − b + 12 = 18 ⇒ a − b = 7</span></div>', "The remainder", ""),
  (4, "pen", '<div class="wl s">' + num(3) + '<span class="pen">3a = −3 ⇒ </span><span class="pen ans">' + hl('a = −1, b = −8') + '</span></div>', "Add the two", ""),
  (5, "pen", '<div class="wl s">' + num(4) + '<span class="pen">P(x) = x³ − x² − 8x + 12 = (x − 2)(x² + x − 6)</span></div>', "Divide by", ""),
  (6, "pen", '<div class="wl s">' + num(5) + '<span class="pen">x² + x − 6 = (x + 3)(x − 2) ⇒ </span><span class="pen ans">' + hl('P(x) = (x − 2)²(x + 3)') + '</span></div>', "So P of x equals", ""),]))
SCENES.append(dict(padtop=150, beats=["So, two theorems, one line each. Remainder theorem: dividing by x minus a leaves remainder P of a. Factor theorem: if P of a is zero, x minus a is a factor. Then a cubic takes three steps: find a root, divide, and factorise the quadratic.", "Next up is counting: the multiplication principle, permutations and combinations.", "And if you want more practice questions like these, the Show Your Working study guide for your course is linked below. See you in the next one."],
  label="Summary", layout="center", els=[
  (0, "up",  '<div class="big">' + hl('remainder = P(a)') + '</div>', None, ""),
  (0, "up",  '<div class="srow"><span class="eq">P(a) = 0</span><span class="sm">(x − a) is a factor</span></div>', "Factor theorem", ""),
  (0, "up",  '<div class="srow"><span class="eq pn">1</span><span class="sm">find a root: try ± factors of the constant</span></div>', "find a root", ""),
  (0, "up",  '<div class="srow"><span class="eq pn">2</span><span class="sm">divide by (x − a)</span></div>', "divide", ""),
  (0, "up",  '<div class="srow"><span class="eq pn">3</span><span class="sm">factorise the quadratic</span></div>', "factorise the quadratic", ""),
  (1, "stamp", '<div class="tag gap">Next up: Permutations and combinations →</div>', None, ""),]))

# --- packaging -------------------------------------------------------------
YT = dict(
    title="Remainder and Factor Theorems: Cubics in 3 Steps",
    hook="How to use the remainder theorem and the factor theorem to factorise a cubic: polynomial long division, finding the remainder with P(a), and testing values to find a factor. Includes finding unknown coefficients a and b.",
    chapters=["The exam question", "Polynomial long division", "The remainder theorem", "The factor theorem",
              "Example 1: factorise a cubic", "Back to the exam question", "Common mistakes that cost marks",
              "Exam-style question: find a and b", "Summary"],
    covered=["Polynomial long division: quotient and remainder",
             "The remainder theorem: dividing P(x) by (x − a) leaves remainder P(a)",
             "The factor theorem: P(a) = 0 means (x − a) is a factor",
             "Which values to test: factors of the constant term (and fractions when the leading coefficient isn't 1)",
             "Factorising cubics fully, and finding unknown coefficients"],
    assumes="factorising quadratics",
    problems=[(1, "Divide x³ − 4x² + x + 7 by x − 2."), (4, "Factorise x³ − 2x² − 5x + 6."),
              (5, "Factorise 2x³ − 3x² − 11x + 6 fully."),
              (7, "P(x) = x³ + ax² + bx + 12 has factor (x − 2) and leaves remainder 18 when divided by (x + 1). Find a and b, then factorise P(x).")],
    tags=["factor theorem", "remainder theorem", "polynomial long division", "factorising cubics", "how to factorise a cubic",
          "dividing polynomials", "polynomials", "remainder and factor theorem"],
    hashtags=["maths", "factortheorem", "polynomials"],
)
THUMB = dict(title_a="FACTOR", title_b="THEOREM", pen="2x³ − 3x² − 11x + 6",
             head="NO<br><span class=\"hlwrap\">GUESSING<b></b></span>",
             stamp_big="P(a) = 0", stamp_small="÷ (x − a)")
SHORTS = [dict(title="Factorise a cubic without guessing", scenes=[0, 5], caption_hook="Don't guess the brackets. Test one number.")]
