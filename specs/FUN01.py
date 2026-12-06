"""Index laws, negative and fractional indices (FUN01)."""
from lib import TICK, CROSS, hl, strike, frac, num

ID = "FUN01"
TITLE = "Index laws, negative and fractional indices"
FOOTER = "Functions & algebra"


def p(base, exp):
    return f'{base}<sup>{exp}</sup>'


SCENES = []
SCENES.append(dict(padtop=150, beats=[
    "Quick. What's eight to the power of negative two thirds?",
    "If you said negative something, you've fallen for a really common trap. A negative power doesn't make the answer negative.",
    "The answer is one quarter. By the end of this video, you'll get there in three quick moves."],
  label="The hook", layout="center", els=[
  (0, "up",  '<div class="mono">Index laws · quick question</div>', None, ""),
  (0, "pen", '<div class="pen huge">' + p('8', '−2/3') + ' = ?</div>', "eight to the power", ""),
  (1, "stamp", '<div class="tag">Not negative.</div>', "A negative power doesn't", ""),
  (2, "up",  '<div class="big gap">' + hl('= ' + frac('1', '4')) + '</div>', "one quarter", ""),
  (2, "up",  '<div class="mono">Index laws · three moves</div>', "three quick moves", ""),]))
SCENES.append(dict(padtop=110, beats=[
    "Every index law comes from one idea. A power is repeated multiplication.",
    "Two cubed times two squared is three twos, times two more twos. That's five twos, so two to the five. When you multiply, you add the powers.",
    "When you divide, you subtract them. a to the m, divided by a to the n, is a to the m minus n.",
    "A power of a power means you multiply the powers. a to the m, all to the n, is a to the m n.",
    "And a power of a product goes onto every factor. a b, all to the n, is a to the n, times b to the n."],
  label="The index laws", els=[
  (0, "up",  '<div class="mono">The index laws</div>', None, ""),
  (1, "pen", '<div class="pen">2³ × 2² = (2×2×2)(2×2) = 2⁵</div>', "Two cubed", ""),
  (1, "pen", '<div class="wl">' + num(1) + '<span class="pen">' + p('a', 'm') + ' × ' + p('a', 'n') + ' = ' + hl(p('a', 'm+n')) + '</span></div>', "you add the powers", ""),
  (2, "pen", '<div class="wl">' + num(2) + '<span class="pen">' + p('a', 'm') + ' ÷ ' + p('a', 'n') + ' = ' + hl(p('a', 'm−n')) + '</span></div>', "a to the m, divided", ""),
  (3, "pen", '<div class="wl">' + num(3) + '<span class="pen">' + p('(' + p('a', 'm') + ')', 'n') + ' = ' + hl(p('a', 'mn')) + '</span></div>', "a to the m, all", ""),
  (4, "pen", '<div class="wl">' + num(4) + '<span class="pen">' + p('(ab)', 'n') + ' = ' + hl(p('a', 'n') + p('b', 'n')) + '</span></div>', "a b, all", ""),]))
SCENES.append(dict(padtop=40, beats=[
    "Those laws give us three more rules.",
    "Zero power. a cubed divided by a cubed is one. But the subtraction law says it's a to the zero. So anything, except zero, to the power zero is one.",
    "Negative power. a squared divided by a to the five is a to the negative three. Cancel instead, and it's one over a cubed. So a negative power means one over. It flips. It doesn't go negative.",
    "Fractional power. a to the half, squared, is a to the one, so a to the half is the square root of a. The bottom of the fraction is the root. The top is the power."],
  label="Zero, negative and fractional", layout="cards", els=[
  (0, "up",  '<div class="mid">Three more rules</div>', None, ""),
  (1, "card", '<div class="card"><div class="eq">' + p('a', '0') + ' = 1</div><div class="sm">a³ ÷ a³ = ' + p('a', '0') + '</div><div class="pen sm2">a ≠ 0</div></div>', None, ""),
  (2, "card", '<div class="card"><div class="eq pn">' + p('a', '−n') + ' = ' + frac('1', p('a', 'n')) + '</div><div class="sm">a² ÷ a⁵ = ' + p('a', '−3') + ' = 1/a³</div><div class="pen sm2">negative → one over</div></div>', None, ""),
  (3, "card", '<div class="card"><div class="eq mr">' + p('a', '1/n') + ' = ⁿ√a</div><div class="sm">' + p('(' + p('a', '1/2') + ')', '2') + ' = a¹</div><div class="pen sm2 mr">' + p('a', '1/2') + ' = √a&nbsp; (a &gt; 0)</div></div>', None, ""),
  (3, "up",  '<div class="sm">' + hl(p('a', 'm/n') + ' = ' + p('(ⁿ√a)', 'm')) + ' · the bottom is the root, the top is the power</div>', "The top is the power", ""),]))
SCENES.append(dict(padtop=60, beats=[
    "Let's use them. Simplify two x cubed y squared, all cubed, divided by four x to the five y.",
    "Start with the bracket. The power goes onto every factor. Two cubed is eight. x cubed, cubed, is x to the nine. y squared, cubed, is y to the six.",
    "Now divide. Eight over four is two.",
    "x to the nine over x to the five is x to the four. Subtract the powers.",
    "y to the six over y to the one is y to the five. So the answer is two x to the four, y to the five."],
  label="Example 1", els=[
  (0, "up",  '<div class="mono">Example 1 · simplify</div>', None, ""),
  (0, "pen", '<div class="pen big2">' + frac('(2x³y²)³', '4x⁵y') + '</div>', "Simplify", ""),
  (1, "pen", '<div class="wl">' + num(1) + '<span class="pen">(2x³y²)³ = 8x⁹y⁶</span></div>', "Start with the bracket", ""),
  (2, "pen", '<div class="wl">' + num(2) + '<span class="pen">8 ÷ 4 = 2</span></div>', "Eight over four", ""),
  (3, "pen", '<div class="wl">' + num(3) + '<span class="pen">x⁹ ÷ x⁵ = x⁴</span></div>', "x to the nine over", ""),
  (4, "pen", '<div class="wl">' + num(4) + '<span class="pen">y⁶ ÷ y¹ = y⁵</span></div>', "y to the six over", ""),
  (4, "stamp", '<div class="answer">' + hl('2x⁴y⁵') + '</div>', "So the answer", ""),]))
SCENES.append(dict(padtop=80, beats=[
    "Next. Write x squared root x, over the cube root of x, as a single power of x.",
    "First, turn every root into a fractional power. Root x is x to the half. The cube root of x is x to the one third.",
    "Multiply on top. x squared, times x to the half, is x to the two and a half. That's x to the five on two.",
    "Now divide by x to the one third. Five on two, minus one third. Over a common denominator of six, that's fifteen sixths minus two sixths, which is thirteen sixths.",
    "So it's x to the thirteen on six. You'll need this form before you differentiate or integrate, so it's worth getting fast."],
  label="Example 2", els=[
  (0, "up",  '<div class="mono">Example 2 · roots to index form</div>', None, ""),
  (0, "pen", '<div class="pen big2">' + frac('x²√x', '∛x') + '</div>', "Write x squared", ""),
  (1, "pen", '<div class="wl">' + num(1) + '<span class="pen">√x = ' + p('x', '1/2') + ',&nbsp; ∛x = ' + p('x', '1/3') + '</span></div>', "turn every root", ""),
  (2, "pen", '<div class="wl">' + num(2) + '<span class="pen">x² × ' + p('x', '1/2') + ' = ' + p('x', '5/2') + '</span></div>', "Multiply on top", ""),
  (3, "pen", '<div class="wl">' + num(3) + '<span class="pen">5/2 − 1/3 = 15/6 − 2/6 = 13/6</span></div>', "common denominator", ""),
  (4, "stamp", '<div class="answer">' + hl(p('x', '13/6')) + '</div>', "So it's x", ""),]))
SCENES.append(dict(padtop=80, beats=[
    "Index laws also run scientific notation. Work out three times ten to the four, times five times ten to the negative seven. Give the answer in scientific notation.",
    "Multiply the numbers. Three times five is fifteen.",
    "Multiply the powers of ten, so add the indices. Four plus negative seven is negative three.",
    "That gives fifteen times ten to the negative three. But in scientific notation, the first number has to be at least one and less than ten. Fifteen isn't.",
    "Fifteen is one point five times ten. So the answer is one point five times ten to the negative two."],
  label="Example 3", els=[
  (0, "up",  '<div class="mono">Example 3 · scientific notation</div>', None, ""),
  (0, "pen", '<div class="pen big2">(3 × 10⁴)(5 × ' + p('10', '−7') + ')</div>', "Work out", ""),
  (1, "pen", '<div class="wl">' + num(1) + '<span class="pen">3 × 5 = 15</span></div>', "Three times five", ""),
  (2, "pen", '<div class="wl">' + num(2) + '<span class="pen">10⁴ × ' + p('10', '−7') + ' = ' + p('10', '−3') + '</span></div>', "Four plus negative seven", ""),
  (3, "pen", '<div class="wl">' + num(3) + '<span class="pen">= 15 × ' + p('10', '−3') + '</span></div>', "That gives", ""),
  (3, "up",  '<div class="res">' + CROSS + '<span class="sm mr">needs 1 ≤ first number &lt; 10</span></div>', "at least one", ""),
  (4, "pen", '<div class="wl">' + num(4) + '<span class="pen">= 1.5 × 10¹ × ' + p('10', '−3') + ' = ' + hl('1.5 × ' + p('10', '−2')) + '</span></div>', "one point five times ten.", ""),]))
SCENES.append(dict(padtop=90, beats=[
    "Now back to the opening question. Eight to the power of negative two thirds.",
    "Move one. The negative means one over. So it's one over eight to the two thirds.",
    "Move two. The bottom of the fraction is the root. The cube root of eight is two.",
    "Move three. The top of the fraction is the power. Two squared is four.",
    "So eight to the negative two thirds is one quarter. Positive, and less than one. And do the root first. It keeps the numbers small."],
  label="Back to the hook", els=[
  (0, "up",  '<div class="mono">Back to the opening question</div>', None, ""),
  (0, "pen", '<div class="pen huge">' + p('8', '−2/3') + '</div>', "Eight to the power", ""),
  (1, "pen", '<div class="wl">' + num(1) + '<span class="pen">= ' + frac('1', p('8', '2/3')) + '</span></div>', "one over eight", ""),
  (2, "pen", '<div class="wl">' + num(2) + '<span class="pen">∛8 = 2</span></div>', "The cube root of eight", ""),
  (3, "pen", '<div class="wl">' + num(3) + '<span class="pen">2² = 4</span></div>', "Two squared", ""),
  (4, "stamp", '<div class="answer">' + hl(p('8', '−2/3') + ' = ' + frac('1', '4')) + '</div>', "one quarter", ""),]))
SCENES.append(dict(padtop=120, beats=[
    "Now, the mistakes that cost marks.",
    "Mistake one. Multiplying the bases. Two cubed times two to the four is not four to the seven.",
    "The base stays the same. Only the powers add. It's two to the seven, which is one hundred and twenty eight.",
    "Mistake two. Putting the number under the negative power. Three x to the negative two is not one over three x squared.",
    "The power only belongs to the x. So three x to the negative two is three over x squared."],
  label="Mistakes that cost marks", layout="mistakes", els=[
  (0, "up",  '<div class="mid mr">Mistakes that cost marks</div>', None, ""),
  (1, "up",  '<div class="mono gap">Mistake 1 · multiplying the bases</div>', None, ""),
  (1, "pen", '<div class="mrow"><div class="wrong">' + CROSS + '<span class="pen">' + strike('2³ × 2⁴ = 4⁷') + '</span></div></div>', "is not four", ""),
  (2, "pen", '<div class="mrow"><div class="right">' + TICK + '<span class="pen">2³ × 2⁴ = 2⁷ = 128</span></div></div>', "The base stays", ""),
  (3, "up",  '<div class="mono gap">Mistake 2 · where the power goes</div>', None, ""),
  (3, "pen", '<div class="mrow"><div class="wrong">' + CROSS + '<span class="pen">' + strike('3' + p('x', '−2') + ' = 1/(3x²)') + '</span></div></div>', "is not one over", ""),
  (4, "pen", '<div class="mrow"><div class="right">' + TICK + '<span class="pen">3' + p('x', '−2') + ' = 3/x²</span></div></div>', "So three x", ""),]))
SCENES.append(dict(padtop=0, beats=[
    "Here's an exam style question to finish. Simplify twenty seven x to the six, y to the negative three, all to the power of two thirds. Write it with positive indices, then evaluate it when x equals two and y equals three.",
    "Pause the video and have a go first.",
    "Welcome back. The power of two thirds goes onto every factor.",
    "Twenty seven to the two thirds. Cube root first: the cube root of twenty seven is three. Then square it: nine.",
    "x to the six, to the two thirds. Multiply the powers. Six times two thirds is four. So x to the four.",
    "y to the negative three, to the two thirds. Negative three times two thirds is negative two. So y to the negative two.",
    "That's nine x to the four, y to the negative two. With positive indices, it's nine x to the four, over y squared.",
    "Now substitute. Nine times two to the four is nine times sixteen. y squared is nine. Nine times sixteen, over nine, is sixteen."],
  label="Exam-style question", pause=1, els=[
  (0, "up",  '<div class="qbox"><span class="tag small">Exam-style</span><span class="qtext">Simplify ' + p('(27x⁶y⁻³)', '2/3') + ', writing your answer with positive indices. Then evaluate it when x = 2 and y = 3.</span></div>', None, ""),
  (2, "up",  '<div class="wl s"><span class="num ghost"></span><span class="mono">the power goes onto every factor</span></div>', "every factor", ""),
  (3, "pen", '<div class="wl s">' + num(1) + '<span class="pen">' + p('27', '2/3') + ' = (∛27)² = 3² = 9</span></div>', "cube root of twenty seven", ""),
  (4, "pen", '<div class="wl s">' + num(2) + '<span class="pen">' + p('(x⁶)', '2/3') + ' = x⁴</span></div>', "Multiply the powers", ""),
  (5, "pen", '<div class="wl s">' + num(3) + '<span class="pen">' + p('(y⁻³)', '2/3') + ' = y⁻²</span></div>', "Negative three times", ""),
  (6, "pen", '<div class="wl s">' + num(4) + '<span class="pen">= 9x⁴y⁻² = </span><span class="pen ans">' + hl(frac('9x⁴', 'y²')) + '</span></div>', "With positive indices", ""),
  (7, "pen", '<div class="wl s">' + num(5) + '<span class="pen">' + frac('9(2⁴)', '3²') + ' = ' + frac('9 × 16', '9') + ' = </span><span class="pen ans">' + hl('16') + '</span></div>', "Now substitute", ""),]))
SCENES.append(dict(padtop=150, beats=[
    "So, index laws in one breath. Multiply, add the powers. Divide, subtract them. Power of a power, multiply them. A power of a product goes onto every factor. Anything except zero, to the power zero, is one. A negative power means one over. And a fractional power is a root: the bottom is the root, the top is the power.",
    "Next in the playlist is surds, where you'll simplify and rationalise them, and these fractional powers come in handy.",
    "And if you want more practice questions like these, the Show Your Working study guide for your course is linked below. See you in the next one."],
  label="Summary", layout="center", els=[
  (0, "up",  '<div class="big">' + hl(p('a', 'm') + ' × ' + p('a', 'n') + ' = ' + p('a', 'm+n')) + '</div>', None, ""),
  (0, "up",  '<div class="sm">' + p('a', 'm') + ' ÷ ' + p('a', 'n') + ' = ' + p('a', 'm−n') + ' · ' + p('(' + p('a', 'm') + ')', 'n') + ' = ' + p('a', 'mn') + '</div>', "Divide", ""),
  (0, "up",  '<div class="sm">' + p('(ab)', 'n') + ' = ' + p('a', 'n') + p('b', 'n') + ' · ' + p('a', '0') + ' = 1 (a ≠ 0)</div>', "product", ""),
  (0, "up",  '<div class="sm">' + p('a', '−n') + ' = 1/' + p('a', 'n') + ' · one over</div>', "A negative power", ""),
  (0, "up",  '<div class="sm">' + p('a', 'm/n') + ' = ' + p('(ⁿ√a)', 'm') + ' · root, then power</div>', "fractional power", ""),
  (1, "stamp", '<div class="tag gap">Next up: Surds →</div>', None, ""),]))

# --- packaging -------------------------------------------------------------
YT = dict(
    title="Index Laws: Negative & Fractional Indices (5 Examples)",
    hook="How to use the index laws, including negative indices and fractional indices: multiplying, dividing, power of a power, the zero power, and writing roots (surds) in index form. Plus scientific notation, and evaluating powers like 8 to the power of −2/3 without a calculator.",
    chapters=["The opening question", "The index laws", "Zero, negative and fractional indices",
              "Example 1: simplifying with index laws", "Example 2: roots to index form", "Example 3: scientific notation",
              "Solving the opening question", "Common mistakes that cost marks", "Exam-style question", "Summary"],
    covered=["The index laws for multiplying, dividing, powers of powers and powers of products",
             "The zero index, negative indices and fractional indices",
             "Writing roots and surds in index form",
             "Multiplying in scientific notation",
             "Evaluating powers like 8^(−2/3) and 27^(2/3) without a calculator",
             "The base and coefficient mistakes that lose marks"],
    assumes="powers as repeated multiplication",
    problems=[(3, "Simplify (2x³y²)³ ÷ (4x⁵y)."), (4, "Write x²√x ÷ ∛x as a single power of x."),
              (5, "Find (3 × 10⁴)(5 × 10⁻⁷) in scientific notation."), (6, "Evaluate 8^(−2/3)."),
              (8, "Simplify (27x⁶y⁻³)^(2/3) with positive indices, then evaluate when x = 2 and y = 3.")],
    tags=["index laws", "negative indices", "fractional indices", "index laws maths", "exponent laws", "fractional powers",
          "negative powers", "surds to index form", "scientific notation", "maths methods index laws"],
    hashtags=["maths", "indexlaws", "algebra"],
)
THUMB = dict(title_a="INDEX", title_b="LAWS", pen="8<sup>−2/3</sup> = ?",
             head="NOT<br><span class=\"hlwrap\">NEGATIVE.<b></b></span>",
             stamp_big="a⁻ⁿ", stamp_small="= 1/aⁿ")
SHORTS = [dict(title="8 to the power of −2/3 in 3 moves", scenes=[0, 6],
               caption_hook="Negative power? The answer isn't negative.")]
