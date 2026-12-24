"""Number systems, sets, rational and irrational numbers (SPR04)."""
from lib import TICK, CROSS, hl, strike, frac, num, table, plot

ID = "SPR04"
TITLE = "Number systems, sets, rational and irrational numbers"
FOOTER = "Proof & logic"
def L(n, t, c="wl"): return '<div class="%s">' % c + num(n) + '<span class="pen">' + t + '</span></div>'
def P(t, c="pen huge"): return '<div class="%s">%s</div>' % (c, t)
def mono(t): return '<div class="mono">%s</div>' % t
def bad(t): return '<div class="mrow"><div class="wrong">' + CROSS + '<span class="pen">' + strike(t) + '</span></div></div>'
def good(t): return '<div class="mrow"><div class="right">' + TICK + '<span class="pen">' + t + '</span></div></div>'
def srow(a, b, c=""): return '<div class="srow"><span class="eq %s">%s</span><span class="sm">%s</span></div>' % (c, a, b)
SIGN = "And if you want more practice questions like these, the Show Your Working study guide for your course is linked below. See you in the next one."

SCENES = []
SCENES.append(dict(padtop=90, beats=['Take zero point nine, with the nines repeating forever.', "Most people say it's just a tiny bit less than one.", "It isn't. It's exactly one. By the end of this video you'll prove it, sort numbers into sets, and prove that root two is irrational."],
  label='The hook', layout="center", els=[
  (0, 'up', '<div class="mono">Proof & logic · number systems</div>', None, ''),
  (0, 'pen', '<div class="pen big">0.999… vs 1</div>', 'zero point nine', ''),
  (1, 'pen', '<div class="pen huge"><span class="strike">0.999… < 1<i></i></span></div>', 'tiny bit less', ''),
  (2, 'stamp', '<div class="tag">0.999… = 1</div>', 'exactly one', ''),]))
SCENES.append(dict(padtop=50, beats=['Numbers come in nested sets. The natural numbers, N, are one, two, three, and so on.', 'The integers, Z, add zero and the negatives.', 'The rationals, Q, are all fractions of two integers, with a nonzero bottom.', 'The reals, R, add the irrationals, like root two and pi.', 'And the complex numbers, C, add the square root of negative one.'],
  label='The number sets', els=[
  (0, 'up', '<div class="mono">Nested sets</div>', None, ''),
  (0, 'pen', '<div class="wl"><span class="num">1</span><span class="pen">ℕ: 1, 2, 3, …</span></div>', 'natural numbers', ''),
  (1, 'pen', '<div class="wl"><span class="num">2</span><span class="pen">ℤ: …, −1, 0, 1, …</span></div>', 'The integers', ''),
  (2, 'pen', '<div class="wl"><span class="num">3</span><span class="pen">ℚ: p ÷ q, integers, q ≠ 0</span></div>', 'The rationals', ''),
  (3, 'pen', '<div class="wl"><span class="num">4</span><span class="pen">ℝ: rationals and irrationals</span></div>', 'The reals', ''),
  (4, 'pen', '<div class="wl"><span class="num">5</span><span class="pen">ℂ: a + bi, where i² = −1</span></div>', 'complex numbers', ''),
  (4, 'up', '<div class="pen big">ℕ ⊂ ℤ ⊂ ℚ ⊂ ℝ ⊂ ℂ</div>', None, ''),]))
SCENES.append(dict(padtop=60, beats=['A few symbols. This one means is an element of. So negative three is in Z, but not in N.', 'This one means is a subset of. Every integer is rational.', 'Union means in either set. Intersection means in both.', 'With A as one, two, three, and B as three, four, the union is one to four, and the intersection is just three.'],
  label='Set notation', els=[
  (0, 'up', '<div class="mono">Set notation</div>', None, ''),
  (0, 'pen', '<div class="wl"><span class="num">1</span><span class="pen">∈: −3 ∈ ℤ, −3 ∉ ℕ</span></div>', 'element of', ''),
  (1, 'pen', '<div class="wl"><span class="num">2</span><span class="pen">⊂: ℤ ⊂ ℚ</span></div>', 'subset of', ''),
  (2, 'pen', '<div class="wl"><span class="num">3</span><span class="pen">∪ either · ∩ both</span></div>', 'Union means', ''),
  (3, 'pen', '<div class="wl"><span class="num">4</span><span class="pen">A = {1,2,3}, B = {3,4}</span></div>', 'With A as', ''),
  (3, 'pen', '<div class="wl"><span class="num">5</span><span class="pen">A ∪ B = {1,2,3,4}, A ∩ B = {3}</span></div>', 'the union is', ''),]))
SCENES.append(dict(padtop=60, beats=['Every recurring decimal is rational. Let x equal zero point two seven, repeating.', 'Two digits repeat, so multiply by one hundred. That gives twenty seven point two seven repeating.', 'Subtract the original, and the tails cancel. Ninety nine x equals twenty seven.', 'So x is twenty seven over ninety nine, which is three elevenths.'],
  label='Recurring decimals', els=[
  (0, 'up', '<div class="mono">x = 0.272727…</div>', None, ''),
  (1, 'pen', '<div class="wl"><span class="num">1</span><span class="pen">100x = 27.272727…</span></div>', 'one hundred', ''),
  (2, 'pen', '<div class="wl"><span class="num">2</span><span class="pen">100x − x = 27</span></div>', 'Subtract the original', ''),
  (2, 'pen', '<div class="wl"><span class="num">3</span><span class="pen">99x = 27</span></div>', 'Ninety nine x', ''),
  (3, 'pen', '<div class="wl"><span class="num">4</span><span class="pen">x = 27 ÷ 99 = <span class="hlwrap"><span class="hlbar"></span>3/11</span></span></div>', 'So x is', ''),]))
SCENES.append(dict(padtop=70, beats=['Now the hook. Let x equal zero point nine repeating.', 'Ten x is nine point nine repeating.', 'Subtract x. Nine x equals nine exactly, because the tails match.', 'So x equals one. Two ways of writing the same number.'],
  label='Back to the hook', els=[
  (0, 'up', '<div class="mono">x = 0.999…</div>', None, ''),
  (1, 'pen', '<div class="wl"><span class="num">1</span><span class="pen">10x = 9.999…</span></div>', 'Ten x', ''),
  (2, 'pen', '<div class="wl"><span class="num">2</span><span class="pen">10x − x = 9</span></div>', 'Subtract x', ''),
  (3, 'pen', '<div class="wl"><span class="num">3</span><span class="pen">x = <span class="hlwrap"><span class="hlbar"></span>1</span></span></div>', 'So x equals', ''),
  (3, 'stamp', '<div class="answer"><span class="hlwrap"><span class="hlbar"></span>0.999… = 1</span></div>', 'same number', ''),]))
SCENES.append(dict(padtop=40, beats=['To prove root two is irrational, assume the opposite: it equals p over q, in lowest terms.', 'Square both sides. p squared equals two q squared, so p squared is even, which makes p even.', 'Write p as two k. Then four k squared equals two q squared, so q squared equals two k squared.', 'That makes q even as well.', 'Both even contradicts lowest terms. So root two is irrational.'],
  label='Proving √2 is irrational', els=[
  (0, 'up', '<div class="mono">Proof by contradiction</div>', None, ''),
  (0, 'pen', '<div class="wl"><span class="num">1</span><span class="pen">√2 = p/q, lowest terms</span></div>', 'assume the opposite', ''),
  (1, 'pen', '<div class="wl"><span class="num">2</span><span class="pen">p² = 2q² → p even</span></div>', 'Square both', ''),
  (2, 'pen', '<div class="wl"><span class="num">3</span><span class="pen">p = 2k → 4k² = 2q²</span></div>', 'two k', ''),
  (2, 'pen', '<div class="wl"><span class="num">4</span><span class="pen">q² = 2k² → q even</span></div>', 'q squared equals', ''),
  (4, 'stamp', '<div class="answer"><span class="hlwrap"><span class="hlbar"></span>contradiction</span></div>', 'contradicts', ''),]))
SCENES.append(dict(padtop=110, beats=['Now, the mistakes that cost marks.', 'Mistake one. Calling every square root irrational.', 'Root nine is three, which is a natural number.', "Mistake two. Using a calculator's decimal as a proof.", "A display shows only some digits. It's an approximation, so it proves nothing."],
  label='Mistakes that cost marks', layout="mistakes", els=[
  (0, 'up', '<div class="mid mr">Mistakes that cost marks</div>', None, ''),
  (1, 'up', '<div class="mono gap">Mistake 1 · which set</div>', None, ''),
  (1, 'pen', '<div class="mrow"><div class="wrong">' + CROSS + '<span class="pen"><span class="strike">√9 is irrational<i></i></span></span></div></div>', 'every square root', ''),
  (2, 'pen', '<div class="mrow"><div class="right">' + TICK + '<span class="pen">√9 = 3, a natural number</span></div></div>', 'Root nine', ''),
  (3, 'up', '<div class="mono gap">Mistake 2 · the proof</div>', None, ''),
  (3, 'pen', '<div class="mrow"><div class="wrong">' + CROSS + '<span class="pen"><span class="strike">1.414 = √2, so rational<i></i></span></span></div></div>', 'calculator', ''),
  (4, 'pen', '<div class="mrow"><div class="right">' + TICK + '<span class="pen">1.414 is only an approximation</span></div></div>', 'approximation', ''),]))
SCENES.append(dict(padtop=40, beats=["Here's an exam style question. Part a. Write zero point one six, with the six repeating, as a fraction. Part b. Prove that three plus root two is irrational.", 'Pause the video and have a go first.', 'Welcome back. Ten x is one point six six repeating, and one hundred x is sixteen point six six repeating.', 'Subtract: ninety x equals fifteen, so x is one sixth.', "For part b, suppose three plus root two is rational. Subtracting three would make root two rational, which is false. So it's irrational."],
  label='Exam-style question', pause=1, els=[
  (0, 'up', '<div class="qbox"><span class="tag small">Exam-style</span><span class="qtext">(a) Write 0.1666… as a fraction. (b) Prove 3 + √2 is irrational.</span></div>', None, ''),
  (2, 'pen', '<div class="wl s"><span class="num">1</span><span class="pen">10x = 1.666… · 100x = 16.666…</span></div>', 'Ten x', ''),
  (3, 'pen', '<div class="wl s"><span class="num">2</span><span class="pen">(a) 90x = 15 → x = <span class="hlwrap"><span class="hlbar"></span>1/6</span></span></div>', 'ninety x', ''),
  (4, 'pen', '<div class="wl s"><span class="num">3</span><span class="pen">(b) suppose 3 + √2 = r, rational</span></div>', 'suppose', ''),
  (4, 'pen', '<div class="wl s"><span class="num">4</span><span class="pen">then √2 = r − 3, rational: false</span></div>', 'Subtracting three', ''),]))
SCENES.append(dict(padtop=150, beats=["So, three things. The sets nest from naturals up to complex. Recurring decimals are rational. And to prove a number is irrational, assume it's a fraction and find a contradiction.", 'Next up is proof by mathematical induction.', 'And if you want more practice questions like these, the Show Your Working study guide for your course is linked below. See you in the next one.'],
  label='Summary', layout="center", els=[
  (0, 'up', '<div class="srow"><span class="eq ">ℕ⊂ℂ</span><span class="sm">nested sets</span></div>', 'sets nest', ''),
  (0, 'up', '<div class="srow"><span class="eq pn">0.2727…</span><span class="sm">always a fraction</span></div>', 'Recurring decimals', ''),
  (0, 'up', '<div class="srow"><span class="eq mr">√2</span><span class="sm">proof by contradiction</span></div>', 'contradiction', ''),
  (1, 'stamp', '<div class="tag gap">Next up: Proof by induction →</div>', None, ''),]))
YT = dict(title='Number Sets: Rational, Irrational and 0.999… = 1',
    hook='Number sets and notation, recurring decimals to fractions, why 0.999… equals 1, and proving root 2 is irrational.',
    chapters=['Is 0.999… less than 1?', 'The number sets', 'Set notation', 'Recurring decimals', 'Back to the hook', 'Proving root 2 is irrational', 'Common mistakes that cost marks', 'Exam-style question', 'Summary'],
    covered=['N, Z, Q, R and C', 'Set notation', 'Recurring decimals to fractions', 'Proof by contradiction'],
    assumes='basic algebra',
    problems=[(0, 'Is 0.999… less than 1?'), (7, 'Write 0.1666… as a fraction and prove 3 + √2 is irrational.')],
    tags=['rational and irrational numbers', 'number sets', 'set notation', 'recurring decimals to fractions', 'prove root 2 is irrational', 'proof by contradiction', 'specialist maths'],
    hashtags=['maths', 'specialistmaths', 'proof'])
THUMB = dict(title_a='NUMBER ', title_b='SETS', pen='0.999… < 1 ?', head='IT IS <span class="hlwrap">ONE<b></b></span>', stamp_big='= 1', stamp_small='proof')
SHORTS = [dict(title='0.999… is exactly 1 #maths', scenes=[0, 3, 4], caption_hook='Ten x minus x.')]
