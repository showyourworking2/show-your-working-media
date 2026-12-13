"""Combinations, Pascal's triangle and the binomial theorem (FUN11)."""
from lib import graph, TICK, CROSS, hl, strike, frac, num

ID = "FUN11"
TITLE = "The binomial theorem"
FOOTER = "Functions & algebra"

def C(n, r): return f'<sup>{n}</sup>C<sub>{r}</sub>'

SCENES = []
SCENES.append(dict(padtop=140, beats=["Here's an exam question. Find the coefficient of x cubed in the expansion of two x plus one, all to the power of five.", "You could multiply out five brackets. That's slow, and one slip ruins it.", "There's a formula that picks out any single term in one line. It's called the binomial theorem, and by the end of this video you'll use it in about thirty seconds."],
  label="The hook", layout="center", els=[
  (0, "up",  '<div class="mono">Binomial theorem · exam favourite</div>', None, ""),
  (0, "up",  '<div class="mid">Find the coefficient of x³ in</div>', "coefficient of x cubed", ""),
  (0, "pen", '<div class="pen huge">(2x + 1)⁵</div>', "two x plus one", ""),
  (1, "stamp", '<div class="tag">Don\'t expand it all.</div>', "That's slow", ""),
  (2, "up",  '<div class="big gap">' + hl('one term, one line') + '</div>', "any single term", ""),
  (2, "up",  '<div class="mono">The binomial theorem · about 30 seconds</div>', "thirty seconds", ""),]))
SCENES.append(dict(padtop=40, beats=["Start with combinations. n C r, said n choose r, is the number of ways to choose r things from n things, when the order doesn't matter.", "Say you're picking two people from four: A, B, C and D. The pairs are A B, A C, A D, B C, B D and C D. That's six.", "The formula is n factorial, over r factorial times n minus r factorial. Factorial means multiply down to one, so four factorial is four times three times two times one, which is twenty four.", "So four choose two is four factorial, over two factorial times two factorial. That's twenty four, over two times two, which is six. It matches. On a calculator, use the n C r button."],
  label="Combinations", layout="center", els=[
  (0, "up",  '<div class="mono">Combinations</div>', None, ""),
  (0, "pen", '<div class="pen huge">' + C('n', 'r') + '</div>', "n C r", ""),
  (0, "up",  '<div class="sm">ways to choose r from n · order doesn\'t matter</div>', "the number of ways", ""),
  (1, "up",  '<div class="mid">AB · AC · AD · BC · BD · CD → 6</div>', "The pairs are", ""),
  (2, "pen", '<div class="pen big2">' + C('n', 'r') + ' = ' + frac('n!', 'r!(n − r)!') + '</div>', "The formula is", ""),
  (2, "up",  '<div class="sm">4! = 4 × 3 × 2 × 1 = 24</div>', "four factorial is", ""),
  (3, "pen", '<div class="pen big2">' + C('4', '2') + ' = ' + frac('4!', '2! × 2!') + ' = ' + frac('24', '2 × 2') + ' = ' + hl('6') + '</div>', "So four choose two", ""),]))
SCENES.append(dict(padtop=40, beats=["Now Pascal's triangle. Start with a one at the top. Call that row zero. Then put ones down both sides.", "Every other number is the sum of the two numbers above it. One plus one is two. One plus two is three. Three plus three is six.", "Here's the link. Row four, which is one, four, six, four, one, is four choose zero, four choose one, all the way up to four choose four. There's the six again: four choose two.", "So Pascal's triangle is a table of n C r values. The next row is one, five, ten, ten, five, one. Row n gives you the coefficients when you expand something to the power of n."],
  label="Pascal's triangle", layout="center", els=[
  (0, "up",  '<div class="mono">Pascal\'s triangle</div>', None, ""),
  (0, "up",  '<div class="mid">1 <span class="sm">← row 0</span></div>', "a one at the top", ""),
  (0, "up",  '<div class="mid">1 &nbsp; 1</div>', "ones down both sides", ""),
  (1, "up",  '<div class="mid">1 &nbsp; 2 &nbsp; 1</div>', "One plus one is two", ""),
  (1, "up",  '<div class="mid">1 &nbsp; 3 &nbsp; 3 &nbsp; 1</div>', "One plus two is three", ""),
  (1, "up",  '<div class="mid">1 &nbsp; 4 &nbsp; ' + hl('6') + ' &nbsp; 4 &nbsp; 1</div>', "Three plus three is six", ""),
  (2, "up",  '<div class="sm">Row 4 = ' + C(4, 0) + ', ' + C(4, 1) + ', ' + C(4, 2) + ', ' + C(4, 3) + ', ' + C(4, 4) + ' · and ' + C(4, 2) + ' = 6</div>', "Here's the link", ""),
  (3, "up",  '<div class="mid">1 &nbsp; 5 &nbsp; 10 &nbsp; 10 &nbsp; 5 &nbsp; 1</div>', "The next row", ""),
  (3, "up",  '<div class="sm">Row n = the coefficients of (a + b)<sup>n</sup></div>', "Row n gives", ""),]))
SCENES.append(dict(padtop=100, beats=["Now the binomial theorem. Expand x plus two, all cubed.", "Three rules. The coefficients come from row three of Pascal's triangle: one, three, three, one. The powers of the first term go down from three, and the powers of the second term go up from zero.", "So it's x cubed, plus three x squared times two, plus three x times two squared, plus two cubed.", "Tidy up. x cubed, plus six x squared, plus twelve x, plus eight.", "In general, the term with b to the power k is n choose k, times a to the power n minus k, times b to the power k."],
  label="The binomial theorem", els=[
  (0, "up",  '<div class="mono">The binomial theorem</div>', None, ""),
  (0, "pen", '<div class="pen huge">(x + 2)³</div>', "Expand x plus two", ""),
  (1, "pen", '<div class="wl">' + num(1) + '<span class="pen">Row 3: 1, 3, 3, 1 · powers of x ↓ · powers of 2 ↑</span></div>', "Three rules", ""),
  (2, "pen", '<div class="wl">' + num(2) + '<span class="pen">= x³ + 3x²(2) + 3x(2²) + 2³</span></div>', "So it's x cubed", ""),
  (3, "pen", '<div class="wl">' + num(3) + '<span class="pen">= ' + hl('x³ + 6x² + 12x + 8') + '</span></div>', "Tidy up", ""),
  (4, "up",  '<div class="mono gap">General term</div>', "In general", ""),
  (4, "pen", '<div class="pen big2">' + C('n', 'k') + ' a<sup>n − k</sup> b<sup>k</sup></div>', "n choose k", ""),]))
SCENES.append(dict(padtop=100, beats=["Example two. Expand two x minus one, all to the power of four.", "Treat the first term as two x, in brackets, and the second term as negative one, sign included. The coefficients are row four: one, four, six, four, one.", "Two x, to the fourth, is sixteen x to the fourth. Then four, times two x all cubed, times negative one, is negative thirty two x cubed.", "Then six, times two x all squared, times negative one squared, is twenty four x squared. Then four, times two x, times negative one cubed, is negative eight x. And negative one to the fourth is one.", "So the answer is sixteen x to the fourth, minus thirty two x cubed, plus twenty four x squared, minus eight x, plus one. The signs alternate, because of the negative one."],
  label="Example 2", els=[
  (0, "up",  '<div class="mono">Example 2 · a negative term</div>', None, ""),
  (0, "pen", '<div class="pen huge">(2x − 1)⁴</div>', "Expand two x minus one", ""),
  (1, "pen", '<div class="wl">' + num(1) + '<span class="pen">a = 2x,&nbsp; b = −1 · row 4: 1, 4, 6, 4, 1</span></div>', "Treat the first term", ""),
  (2, "pen", '<div class="wl">' + num(2) + '<span class="pen">(2x)⁴ = 16x⁴,&nbsp; 4(2x)³(−1) = −32x³</span></div>', "Two x, to the fourth", ""),
  (3, "pen", '<div class="wl">' + num(3) + '<span class="pen">6(2x)²(−1)² = 24x²,&nbsp; 4(2x)(−1)³ = −8x,&nbsp; (−1)⁴ = 1</span></div>', "Then six", ""),
  (4, "pen", '<div class="wl">' + num(4) + '<span class="pen">= ' + hl('16x⁴ − 32x³ + 24x² − 8x + 1') + '</span></div>', "So the answer", ""),]))
SCENES.append(dict(padtop=100, beats=["Now back to the hook. The coefficient of x cubed in two x plus one, all to the power of five.", "Here a is two x, b is one, and n is five. The general term is five choose k, times two x to the power five minus k, times one to the power k.", "We want x cubed, so five minus k equals three, which means k equals two.", "So the term is five choose two, times two x, all cubed, times one squared. Five choose two is ten, and two x, all cubed, is eight x cubed.", "Ten times eight is eighty. The coefficient is eighty. One line, no expanding."],
  label="Back to the hook", els=[
  (0, "up",  '<div class="mono">Back to the hook</div>', None, ""),
  (0, "pen", '<div class="pen huge">(2x + 1)⁵ → x³</div>', "Now back to the hook", ""),
  (1, "pen", '<div class="wl">' + num(1) + '<span class="pen">Term: ' + C(5, 'k') + ' (2x)<sup>5 − k</sup> (1)<sup>k</sup></span></div>', "The general term", ""),
  (2, "pen", '<div class="wl">' + num(2) + '<span class="pen">5 − k = 3 ⇒ k = 2</span></div>', "We want x cubed", ""),
  (3, "pen", '<div class="wl">' + num(3) + '<span class="pen">' + C(5, 2) + ' (2x)³ (1)² = 10 × 8x³</span></div>', "So the term is", ""),
  (4, "stamp", '<div class="answer">Coefficient = ' + hl('80') + '</div>', "The coefficient is eighty", ""),]))
SCENES.append(dict(padtop=120, beats=["Now, the mistakes that cost marks.", "Mistake one. Writing two x, all cubed, as two x cubed.", "The power applies to the whole bracket, including the two. Two x, all cubed, is two cubed times x cubed, which is eight x cubed. Keep the brackets on every term.", "Mistake two. Expanding two x minus one, to the fourth, and making every sign a plus.", "The second term is negative one, not one. Odd powers of negative one are negative, so the signs alternate. Plus, minus, plus, minus, plus."],
  label="Mistakes that cost marks", layout="mistakes", els=[
  (0, "up",  '<div class="mid mr">Mistakes that cost marks</div>', None, ""),
  (1, "up",  '<div class="mono gap">Mistake 1 · the coefficient inside the bracket</div>', None, ""),
  (1, "pen", '<div class="mrow"><div class="wrong">' + CROSS + '<span class="pen">' + strike('(2x)³ = 2x³') + '</span></div></div>', "Writing two x", ""),
  (2, "pen", '<div class="mrow"><div class="right">' + TICK + '<span class="pen">(2x)³ = 2³x³ = 8x³</span></div></div>', "The power applies", ""),
  (3, "up",  '<div class="mono gap">Mistake 2 · losing the negative</div>', None, ""),
  (3, "pen", '<div class="mrow"><div class="wrong">' + CROSS + '<span class="pen">' + strike('(2x − 1)⁴ = 16x⁴ + 32x³ + …') + '</span></div></div>', "making every sign a plus", ""),
  (4, "pen", '<div class="mrow"><div class="right">' + TICK + '<span class="pen">16x⁴ − 32x³ + 24x² − 8x + 1</span></div></div>', "the signs alternate", ""),]))
SCENES.append(dict(padtop=0, beats=["Here's an exam style question to finish. Find the term independent of x in the expansion of x squared, plus two over x, all to the power of six.", "Pause the video and have a go first.", "Welcome back. Independent of x means the constant term. The power of x is zero.", "The general term is six choose k, times x squared to the power six minus k, times two over x, to the power k.", "Collect the powers of x. x squared, to the power six minus k, is x to the twelve minus two k. And two over x, to the power k, is two to the k, times x to the negative k.", "So the power of x is twelve minus three k. Set that to zero, and k equals four.", "The term is six choose four, times two to the fourth. Six choose four is fifteen, and two to the fourth is sixteen.", "Fifteen times sixteen is two hundred and forty. The term independent of x is two hundred and forty."],
  label="Exam-style question", pause=1, els=[
  (0, "up",  '<div class="qbox"><span class="tag small">Exam-style</span><span class="qtext">Find the term independent of x in the expansion of (x² + 2/x)⁶.</span></div>', None, ""),
  (2, "pen", '<div class="wl s">' + num(1) + '<span class="pen">Independent of x ⇒ power of x is 0</span></div>', "Independent of x means", ""),
  (3, "pen", '<div class="wl s">' + num(2) + '<span class="pen">Term: ' + C(6, 'k') + ' (x²)<sup>6 − k</sup> (2/x)<sup>k</sup></span></div>', "The general term", ""),
  (4, "pen", '<div class="wl s">' + num(3) + '<span class="pen">= ' + C(6, 'k') + ' 2<sup>k</sup> x<sup>12 − 2k</sup> x<sup>−k</sup></span></div>', "Collect the powers", ""),
  (5, "pen", '<div class="wl s">' + num(4) + '<span class="pen">12 − 3k = 0 ⇒ k = 4</span></div>', "Set that to zero", ""),
  (6, "pen", '<div class="wl s">' + num(5) + '<span class="pen">' + C(6, 4) + ' × 2⁴ = 15 × 16</span></div>', "The term is", ""),
  (7, "stamp", '<div class="answer">' + hl('240') + '</div>', "Fifteen times sixteen", ""),]))
SCENES.append(dict(padtop=150, beats=["So, the binomial theorem in one line. The term with b to the power k is n choose k, times a to the n minus k, times b to the k. Get the coefficients from Pascal's triangle or the n C r button, and keep the sign of b.", "Next up is polynomials and their graphs, where you'll use expansions like these on cubics and quartics.", "And if you want more practice questions like these, the Show Your Working study guide for your course is linked below. See you in the next one."],
  label="Summary", layout="center", els=[
  (0, "up",  '<div class="big">' + hl(C('n', 'k') + ' a<sup>n − k</sup> b<sup>k</sup>') + '</div>', None, ""),
  (0, "up",  '<div class="srow"><span class="eq">' + C('n', 'r') + '</span><span class="sm">n! ÷ (r!(n − r)!) or Pascal\'s triangle</span></div>', "Get the coefficients", ""),
  (0, "up",  '<div class="srow"><span class="eq pn">(2x)³</span><span class="sm">bracket the whole term</span></div>', "times a to the n minus k", ""),
  (0, "up",  '<div class="srow"><span class="eq mr">(−1)<sup>k</sup></span><span class="sm">keep the sign of b</span></div>', "keep the sign of b", ""),
  (1, "stamp", '<div class="tag gap">Next up: Polynomials →</div>', None, ""),]))

# --- packaging -------------------------------------------------------------
YT = dict(
    title="Binomial Theorem: Find Any Term in 30 Seconds",
    hook="How to use nCr, Pascal's triangle and the binomial theorem to expand (a + b)^n, and how to find a specific term, like the coefficient of x³ or the term independent of x, without expanding everything.",
    chapters=["The exam question", "Combinations: nCr", "Pascal's triangle",
              "The binomial theorem", "Example 2: a negative term", "Back to the exam question",
              "Common mistakes that cost marks", "Exam-style question", "Summary"],
    covered=["nCr notation, the formula n! ÷ (r!(n − r)!) and what it counts",
             "Pascal's triangle and its link to nCr",
             "Expanding (a + b)^n with the binomial theorem",
             "Finding a specific term: a coefficient, or the term independent of x",
             "The bracket and sign mistakes that lose marks"],
    assumes="index laws and expanding brackets",
    problems=[(1, "How many ways can 2 people be chosen from 4?"), (3, "Expand (x + 2)³."), (4, "Expand (2x − 1)⁴."),
              (5, "Find the coefficient of x³ in (2x + 1)⁵."), (7, "Find the term independent of x in (x² + 2/x)⁶.")],
    tags=["binomial theorem", "binomial expansion", "pascal's triangle", "nCr", "combinations", "n choose r",
          "term independent of x", "coefficient of x", "general term binomial"],
    hashtags=["maths", "binomialtheorem", "pascalstriangle"],
)
THUMB = dict(title_a="BINOMIAL", title_b="THEOREM", pen="(2x + 1)⁵",
             head="DON'T<br><span class=\"strike\">EXPAND<b></b></span>",
             stamp_big="nCr", stamp_small="x³ → 80")
SHORTS = [dict(title="Find one term without expanding", scenes=[0, 5], caption_hook="Don't expand 5 brackets. Do this.")]
