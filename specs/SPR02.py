"""Proof by mathematical induction (SPR02)."""
from lib import TICK, CROSS, hl, strike, frac, num, table, plot

ID = "SPR02"
TITLE = "Proof by mathematical induction"
FOOTER = "Proof"
def L(n, t, c="wl"): return '<div class="%s">' % c + num(n) + '<span class="pen">' + t + '</span></div>'
def P(t, c="pen huge"): return '<div class="%s">%s</div>' % (c, t)
def mono(t): return '<div class="mono">%s</div>' % t
def bad(t): return '<div class="mrow"><div class="wrong">' + CROSS + '<span class="pen">' + strike(t) + '</span></div></div>'
def good(t): return '<div class="mrow"><div class="right">' + TICK + '<span class="pen">' + t + '</span></div></div>'
def srow(a, b, c=""): return '<div class="srow"><span class="eq %s">%s</span><span class="sm">%s</span></div>' % (c, a, b)
SIGN = "And if you want more practice questions like these, the Show Your Working study guide for your course is linked below. See you in the next one."

SCENES = []
SCENES.append(dict(padtop=90, beats=['Put one, two, three, and so on into n squared minus n plus forty one. Every answer seems to be prime.', "It works forty times in a row. So it's always prime, right?", "No. At forty one it fails. By the end of this video you'll prove statements for every whole number using induction."],
  label='The hook', layout="center", els=[
  (0, 'up', '<div class="mono">Specialist · proof</div>', None, ''),
  (0, 'pen', '<div class="pen big">n² − n + 41</div>', 'forty one', ''),
  (1, 'pen', '<div class="pen huge"><span class="strike">always prime<i></i></span></div>', 'always prime', ''),
  (2, 'stamp', '<div class="tag">n = 41 fails.</div>', 'it fails', ''),]))
SCENES.append(dict(padtop=50, beats=['Put in forty one. You get forty one squared, minus forty one, plus forty one.', "That's just forty one squared, which isn't prime.", 'Checking examples can never prove something for every n. Induction can.'],
  label='Back to the hook', els=[
  (0, 'pen', '<div class="wl"><span class="num">1</span><span class="pen">n = 41: 41² − 41 + 41</span></div>', 'forty one squared', ''),
  (1, 'pen', '<div class="wl"><span class="num">2</span><span class="pen">= 41², not prime</span></div>', "which isn't", ''),
  (2, 'pen', '<div class="wl"><span class="num">3</span><span class="pen">examples are not a proof</span></div>', 'never prove', ''),]))
SCENES.append(dict(padtop=50, beats=['Step one, the base case. Show the statement is true for the first value, usually n equals one.', "Step two, the assumption. Suppose it's true for n equals k.", "Step three. Use that to show it's true for n equals k plus one.", "It's like dominoes: the first one falls, and each one knocks over the next."],
  label='The three steps', els=[
  (0, 'pen', '<div class="wl"><span class="num">1</span><span class="pen">base case: true for n = 1</span></div>', 'true for the first', ''),
  (1, 'pen', '<div class="wl"><span class="num">2</span><span class="pen">assume: true for n = k</span></div>', 'Suppose', ''),
  (2, 'pen', '<div class="wl"><span class="num">3</span><span class="pen">prove: true for n = k + 1</span></div>', 'Use that', ''),
  (3, 'pen', '<div class="wl"><span class="num">4</span><span class="pen">so true for all n ≥ 1</span></div>', 'first one falls', ''),]))
SCENES.append(dict(padtop=40, beats=['Prove that one plus two, up to n, equals n times n plus one, on two.', 'For n equals one, both sides are one.', 'Assume the sum up to k is k times k plus one, on two.', 'Add the next term, k plus one. Take out the common factor, and you get k plus one, times k plus two, on two.'],
  label='A sum of series', els=[
  (0, 'up', '<div class="mono">1 + 2 + … + n = n(n + 1) ÷ 2, n ≥ 1</div>', None, ''),
  (1, 'pen', '<div class="wl"><span class="num">1</span><span class="pen">n = 1: LHS = 1 = RHS</span></div>', 'both sides', ''),
  (2, 'pen', '<div class="wl"><span class="num">2</span><span class="pen">assume S<sub>k</sub> = k(k + 1)/2</span></div>', 'Assume the sum', ''),
  (3, 'pen', '<div class="wl"><span class="num">3</span><span class="pen">S<sub>k+1</sub> = k(k + 1)/2 + (k + 1)</span></div>', 'Add the next', ''),
  (3, 'pen', '<div class="wl"><span class="num">4</span><span class="pen">= <span class="hlwrap"><span class="hlbar"></span>(k + 1)(k + 2)/2</span></span></div>', 'common factor', ''),]))
SCENES.append(dict(padtop=40, beats=['Now prove seven to the n, minus one, is divisible by six.', 'For n equals one you get six. True.', 'Assume seven to the k, minus one, equals six m, where m is a whole number.', 'Then seven to the k plus one, minus one, is seven times six m plus one, minus one.', "That's six times seven m plus one. So it's divisible by six."],
  label='Divisibility', els=[
  (0, 'up', '<div class="mono">6 divides 7ⁿ − 1, n ≥ 1</div>', None, ''),
  (1, 'pen', '<div class="wl"><span class="num">1</span><span class="pen">n = 1: 7 − 1 = 6</span></div>', 'you get six', ''),
  (2, 'pen', '<div class="wl"><span class="num">2</span><span class="pen">assume 7<sup>k</sup> − 1 = 6m</span></div>', 'Assume seven', ''),
  (3, 'pen', '<div class="wl"><span class="num">3</span><span class="pen">7<sup>k+1</sup> − 1 = 7(6m + 1) − 1</span></div>', 'seven times', ''),
  (4, 'pen', '<div class="wl"><span class="num">4</span><span class="pen">= <span class="hlwrap"><span class="hlbar"></span>6(7m + 1)</span></span></div>', 'six times', ''),]))
SCENES.append(dict(padtop=110, beats=['Now, the mistakes that cost marks.', 'Mistake one. Skipping the base case.', 'Without the first domino, nothing falls.', "Mistake two. Starting with what you're trying to prove.", 'Start from the assumption, and work towards the result.'],
  label='Mistakes that cost marks', layout="mistakes", els=[
  (0, 'up', '<div class="mid mr">Mistakes that cost marks</div>', None, ''),
  (1, 'up', '<div class="mono gap">Mistake 1 · no base case</div>', None, ''),
  (1, 'pen', '<div class="mrow"><div class="wrong">' + CROSS + '<span class="pen"><span class="strike">skip n = 1<i></i></span></span></div></div>', 'Skipping the base', ''),
  (2, 'pen', '<div class="mrow"><div class="right">' + TICK + '<span class="pen">always test n = 1</span></div></div>', 'first domino', ''),
  (3, 'up', '<div class="mono gap">Mistake 2 · assuming the answer</div>', None, ''),
  (3, 'pen', '<div class="mrow"><div class="wrong">' + CROSS + '<span class="pen"><span class="strike">start from the k + 1 result<i></i></span></span></div></div>', 'trying to prove', ''),
  (4, 'pen', '<div class="mrow"><div class="right">' + TICK + '<span class="pen">start from the assumption for k</span></div></div>', 'Start from the assumption', ''),]))
SCENES.append(dict(padtop=40, beats=["Here's an exam style question. Prove by induction that the sum of the first n odd numbers equals n squared.", 'Pause the video and have a go first.', 'Welcome back. For n equals one, one equals one squared.', 'Assume the first k odd numbers add to k squared.', "Add the next odd number, two k plus one. You get k plus one, all squared. So it's true for all n."],
  label='Exam-style question', pause=1, els=[
  (0, 'up', '<div class="qbox"><span class="tag small">Exam-style</span><span class="qtext">Prove 1 + 3 + 5 + … + (2n − 1) = n² for n ≥ 1.</span></div>', None, ''),
  (2, 'pen', '<div class="wl s"><span class="num">1</span><span class="pen">n = 1: 1 = 1²</span></div>', 'one equals', ''),
  (3, 'pen', '<div class="wl s"><span class="num">2</span><span class="pen">assume sum = k²</span></div>', 'Assume the first', ''),
  (4, 'pen', '<div class="wl s"><span class="num">3</span><span class="pen">k² + (2k + 1) = <span class="hlwrap"><span class="hlbar"></span>(k + 1)²</span></span></div>', 'Add the next', ''),
  (4, 'pen', '<div class="wl s"><span class="num">4</span><span class="pen">true for all n ≥ 1</span></div>', 'You get', ''),]))
SCENES.append(dict(padtop=150, beats=['So, three things. Prove the base case. Assume it for k. Then prove it for k plus one.', "Next up is De Moivre's theorem.", 'And if you want more practice questions like these, the Show Your Working study guide for your course is linked below. See you in the next one.'],
  label='Summary', layout="center", els=[
  (0, 'up', '<div class="srow"><span class="eq ">n = 1</span><span class="sm">base case</span></div>', 'base case', ''),
  (0, 'up', '<div class="srow"><span class="eq pn">n = k</span><span class="sm">assume</span></div>', 'for k', ''),
  (0, 'up', '<div class="srow"><span class="eq mr">k + 1</span><span class="sm">prove</span></div>', 'k plus one', ''),
  (1, 'stamp', '<div class="tag gap">Next up: De Moivre →</div>', None, ''),]))
YT = dict(title='Proof by Mathematical Induction, Step by Step',
    hook='The three steps of mathematical induction written properly, with a series sum, a divisibility proof and the common mistakes.',
    chapters=['A pattern that fails', 'Back to the hook', 'The three steps', 'A sum of series', 'Divisibility', 'Common mistakes that cost marks', 'Exam-style question', 'Summary'],
    covered=['Base case and inductive step', 'Induction for series', 'Induction for divisibility'],
    assumes='Series and basic algebra',
    problems=[(0, 'Is n^2 - n + 41 always prime?'), (6, 'Prove the sum of the first n odd numbers is n^2.')],
    tags=['mathematical induction', 'proof by induction', 'inductive step', 'divisibility proof', 'sum of series', 'specialist maths', 'extension 1 maths'],
    hashtags=['maths', 'specialistmaths', 'induction'])
THUMB = dict(title_a='PROOF BY ', title_b='INDUCTION', pen='n² − n + 41', head='PRIME? <span class="hlwrap">NO<b></b></span>', stamp_big='n = 41', stamp_small='fails')
SHORTS = [dict(title='Prime 40 times, then it fails #maths', scenes=[0, 1, 2], caption_hook="Examples aren't proof.")]
