"""Logic and Boolean algebra (SPR05)."""
from lib import TICK, CROSS, hl, strike, frac, num, table, plot

ID = "SPR05"
TITLE = "Logic and Boolean algebra"
FOOTER = "Proof and logic"
def L(n, t, c="wl"): return '<div class="%s">' % c + num(n) + '<span class="pen">' + t + '</span></div>'
def P(t, c="pen huge"): return '<div class="%s">%s</div>' % (c, t)
def mono(t): return '<div class="mono">%s</div>' % t
def bad(t): return '<div class="mrow"><div class="wrong">' + CROSS + '<span class="pen">' + strike(t) + '</span></div></div>'
def good(t): return '<div class="mrow"><div class="right">' + TICK + '<span class="pen">' + t + '</span></div></div>'
def srow(a, b, c=""): return '<div class="srow"><span class="eq %s">%s</span><span class="sm">%s</span></div>' % (c, a, b)
SIGN = "And if you want more practice questions like these, the Show Your Working study guide for your course is linked below. See you in the next one."

SCENES = []
SCENES.append(dict(padtop=90, beats=['If it is raining, the ground is wet. The ground is wet. So is it raining?', 'It sounds like it must be raining.', 'Not necessarily. A sprinkler would do it. By the end of this video you will test arguments with truth tables, and simplify Boolean expressions.'],
  label='The hook', layout="center", els=[
  (0, 'up', '<div class="mono">Specialist · logic</div>', None, ''),
  (0, 'pen', '<div class="pen big">p → q, and q is true</div>', 'ground is wet', ''),
  (1, 'pen', '<div class="pen huge"><span class="strike">so p<i></i></span></div>', 'must be raining', ''),
  (2, 'stamp', '<div class="tag">not certain</div>', 'Not necessarily', ''),]))
SCENES.append(dict(padtop=40, beats=['A proposition is a statement that is true or false.', 'And needs both. Or needs at least one. Not flips the value.', 'If p then q is false in only one case, when p is true and q is false.'],
  label='Connectives', els=[
  (0, 'pen', '<div class="wl"><span class="num">1</span><span class="pen">proposition: true or false</span></div>', 'proposition', ''),
  (1, 'pen', '<div class="wl"><span class="num">2</span><span class="pen">p ∧ q, p ∨ q, ¬p</span></div>', 'needs both', ''),
  (2, 'pen', '<div class="wl"><span class="num">3</span><span class="pen">p → q false only if p T, q F</span></div>', 'only one case', ''),]))
SCENES.append(dict(padtop=50, beats=['Here is the table for if p then q.', 'Look at the rows where q is true. p can be true or false.', 'So knowing q does not tell you p. A statement that is true in every row is called a tautology, like p or not p.'],
  label='Truth table', els=[
  (0, 'up', '<table class="tbl"><tr><th>p</th><th>q</th><th>p → q</th></tr><tr><td>T</td><td>T</td><td>T</td></tr><tr><td>T</td><td>F</td><td>F</td></tr><tr><td>F</td><td>T</td><td>T</td></tr><tr><td>F</td><td>F</td><td>T</td></tr></table>', 'table', ''),
  (1, 'pen', '<div class="wl"><span class="num">1</span><span class="pen">q true: p is T or F</span></div>', 'rows where', ''),
  (2, 'pen', '<div class="wl"><span class="num">2</span><span class="pen">tautology: p ∨ ¬p</span></div>', 'tautology', ''),]))
SCENES.append(dict(padtop=50, beats=['In Boolean algebra, plus means or, a product means and, and a dash means not.', 'A or not A is one. A and not A is zero.', 'De Morgan says that negating the whole of a or b gives not a and not b.', 'So a b plus a not b is a, times b or not b, which is just a.'],
  label='Boolean algebra', els=[
  (0, 'pen', '<div class="wl"><span class="num">1</span><span class="pen">+ is or, ab is and, a′ is not</span></div>', 'plus means', ''),
  (1, 'pen', '<div class="wl"><span class="num">2</span><span class="pen">a + a′ = 1, aa′ = 0</span></div>', 'is one', ''),
  (2, 'pen', '<div class="wl"><span class="num">3</span><span class="pen">(a + b)′ = a′b′</span></div>', 'De Morgan', ''),
  (3, 'pen', '<div class="wl"><span class="num">4</span><span class="pen">ab + ab′ = a(b + b′) = <span class="hlwrap"><span class="hlbar"></span>a</span></span></div>', 'which is just', ''),]))
SCENES.append(dict(padtop=50, beats=['A Karnaugh map puts each input combination in a box. Here are three ones.', 'Circle neighbouring ones in the biggest groups you can, of size one, two, four and so on. The bottom row is a.', 'The right column is b. So the expression is a or b.'],
  label='Karnaugh map', els=[
  (0, 'up', '<table class="tbl"><tr><th></th><th>b = 0</th><th>b = 1</th></tr><tr><td>a = 0</td><td>0</td><td>1</td></tr><tr><td>a = 1</td><td>1</td><td>1</td></tr></table>', 'each input', ''),
  (1, 'pen', '<div class="wl"><span class="num">1</span><span class="pen">bottom row: a</span></div>', 'bottom row', ''),
  (2, 'pen', '<div class="wl"><span class="num">2</span><span class="pen">right column: b</span></div>', 'right column', ''),
  (2, 'pen', '<div class="wl"><span class="num">3</span><span class="pen">F = <span class="hlwrap"><span class="hlbar"></span>a + b</span></span></div>', 'So the', ''),]))
SCENES.append(dict(padtop=110, beats=['Now, the mistakes that cost marks.', 'Mistake one. Keeping the or when you negate.', 'The or becomes and.', 'Mistake two. Swapping the direction of an implication.', 'You must swap and negate. That is the contrapositive.'],
  label='Mistakes that cost marks', layout="mistakes", els=[
  (0, 'up', '<div class="mid mr">Mistakes that cost marks</div>', None, ''),
  (1, 'up', '<div class="mono gap">Mistake 1 · De Morgan</div>', None, ''),
  (1, 'pen', '<div class="mrow"><div class="wrong">' + CROSS + '<span class="pen"><span class="strike">(a + b)′ = a′ + b′<i></i></span></span></div></div>', 'Keeping the or', ''),
  (2, 'pen', '<div class="mrow"><div class="right">' + TICK + '<span class="pen">(a + b)′ = a′b′</span></div></div>', 'becomes and', ''),
  (3, 'up', '<div class="mono gap">Mistake 2 · the converse</div>', None, ''),
  (3, 'pen', '<div class="mrow"><div class="wrong">' + CROSS + '<span class="pen"><span class="strike">p → q means q → p<i></i></span></span></div></div>', 'Swapping the direction', ''),
  (4, 'pen', '<div class="mrow"><div class="right">' + TICK + '<span class="pen">p → q means ¬q → ¬p</span></div></div>', 'contrapositive', ''),]))
SCENES.append(dict(padtop=40, beats=['Here is an exam style question. Simplify F equals a b, plus a not b, plus not a b.', 'Pause the video and have a go first.', 'Welcome back. The first two terms give a.', 'Now we have a plus not a b. That is a or not a, times a or b.', 'So F is a or b. The circuit is a single or gate.'],
  label='Exam-style question', pause=1, els=[
  (0, 'up', '<div class="qbox"><span class="tag small">Exam-style</span><span class="qtext">Simplify F = ab + ab′ + a′b.</span></div>', None, ''),
  (2, 'pen', '<div class="wl s"><span class="num">1</span><span class="pen">ab + ab′ = a</span></div>', 'first two', ''),
  (3, 'pen', '<div class="wl s"><span class="num">2</span><span class="pen">a + a′b = (a + a′)(a + b)</span></div>', 'Now we have', ''),
  (4, 'pen', '<div class="wl s"><span class="num">3</span><span class="pen">F = <span class="hlwrap"><span class="hlbar"></span>a + b</span></span></div>', 'So F', ''),
  (4, 'pen', '<div class="wl s"><span class="num">4</span><span class="pen">one OR gate</span></div>', 'single or', ''),]))
SCENES.append(dict(padtop=150, beats=['So, three things. Use a truth table to test a statement. Negating swaps and with or. And the contrapositive is equivalent, but the converse need not be.', 'Next up is algorithms.', 'And if you want more practice questions like these, the Show Your Working study guide for your course is linked below. See you in the next one.'],
  label='Summary', layout="center", els=[
  (0, 'up', '<div class="srow"><span class="eq ">truth table</span><span class="sm">test</span></div>', 'test a statement', ''),
  (0, 'up', '<div class="srow"><span class="eq pn">(a + b)′ = a′b′</span><span class="sm">De Morgan</span></div>', 'swaps and', ''),
  (0, 'up', '<div class="srow"><span class="eq mr">¬q → ¬p</span><span class="sm">contrapositive</span></div>', 'contrapositive is', ''),
  (1, 'stamp', '<div class="tag gap">Next up: Algorithms →</div>', None, ''),]))
YT = dict(title='Logic: Truth Tables, Boolean Algebra and Karnaugh Maps',
    hook='Connectives and truth tables, Boolean algebra laws, Karnaugh maps and simplifying Boolean expressions.',
    chapters=['Is it raining?', 'Connectives', 'Truth table', 'Boolean algebra', 'Karnaugh map', 'Common mistakes that cost marks', 'Exam-style question', 'Summary'],
    covered=['Propositions and connectives', 'Truth tables and tautologies', 'Boolean algebra laws', 'Karnaugh maps'],
    assumes='no prior logic',
    problems=[(0, 'If it rains the ground is wet. The ground is wet. Did it rain?'), (6, 'Simplify ab + ab′ + a′b.')],
    tags=['logic', 'truth tables', 'boolean algebra', 'logic gates', 'karnaugh map', 'specialist maths', 'vce'],
    hashtags=['maths', 'specialistmaths', 'logic'])
THUMB = dict(title_a='TRUTH ', title_b='TABLES', pen='p → q, q true', head='SO IS <span class="hlwrap">p?<b></b></span>', stamp_big='p→q', stamp_small='logic')
SHORTS = [dict(title='Wet ground does not prove rain #maths', scenes=[0, 1, 2], caption_hook='Check the table.')]
