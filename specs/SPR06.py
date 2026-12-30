"""Algorithms and pseudocode (SPR06)."""
from lib import TICK, CROSS, hl, strike, frac, num, table, plot

ID = "SPR06"
TITLE = "Algorithms and pseudocode"
FOOTER = "Proof and logic"
def L(n, t, c="wl"): return '<div class="%s">' % c + num(n) + '<span class="pen">' + t + '</span></div>'
def P(t, c="pen huge"): return '<div class="%s">%s</div>' % (c, t)
def mono(t): return '<div class="mono">%s</div>' % t
def bad(t): return '<div class="mrow"><div class="wrong">' + CROSS + '<span class="pen">' + strike(t) + '</span></div></div>'
def good(t): return '<div class="mrow"><div class="right">' + TICK + '<span class="pen">' + t + '</span></div></div>'
def srow(a, b, c=""): return '<div class="srow"><span class="eq %s">%s</span><span class="sm">%s</span></div>' % (c, a, b)
SIGN = "And if you want more practice questions like these, the Show Your Working study guide for your course is linked below. See you in the next one."

SCENES = []
SCENES.append(dict(padtop=90, beats=['You are looking for one name in a sorted list of a thousand. How many names might you need to check?', 'A thousand, if you are unlucky?', 'Ten is enough. By the end of this video you will read, write and trace pseudocode.'],
  label='The hook', layout="center", els=[
  (0, 'up', '<div class="mono">Specialist · algorithms</div>', None, ''),
  (0, 'pen', '<div class="pen big">sorted list of 1000</div>', 'of a thousand', ''),
  (1, 'pen', '<div class="pen huge"><span class="strike">1000 checks<i></i></span></div>', 'unlucky', ''),
  (2, 'stamp', '<div class="tag">10 checks</div>', 'Ten is enough', ''),]))
SCENES.append(dict(padtop=40, beats=['An algorithm is a finite list of clear steps that solves a problem.', 'Sequence means steps in order. Selection means choosing with an if.', 'Repetition means looping with for or while.'],
  label='What is an algorithm?', els=[
  (0, 'pen', '<div class="wl"><span class="num">1</span><span class="pen">finite, clear steps</span></div>', 'finite list', ''),
  (1, 'pen', '<div class="wl"><span class="num">2</span><span class="pen">sequence: in order</span></div>', 'Sequence', ''),
  (1, 'pen', '<div class="wl"><span class="num">3</span><span class="pen">selection: if … then</span></div>', 'Selection', ''),
  (2, 'pen', '<div class="wl"><span class="num">4</span><span class="pen">repetition: for, while</span></div>', 'Repetition', ''),]))
SCENES.append(dict(padtop=50, beats=['Here is some pseudocode. Total starts at zero, then we loop i from one to four.', 'Each time we add i to the total.', 'A trace table records the values. The total goes one, three, six, ten.'],
  label='Trace it', els=[
  (0, 'pen', '<div class="wl"><span class="num">1</span><span class="pen">total ← 0</span></div>', 'starts at', ''),
  (0, 'pen', '<div class="wl"><span class="num">2</span><span class="pen">for i from 1 to 4</span></div>', 'loop i', ''),
  (1, 'pen', '<div class="wl"><span class="num">3</span><span class="pen">&nbsp;&nbsp;total ← total + i</span></div>', 'add i', ''),
  (2, 'up', '<table class="tbl"><tr><th>i</th><th>1</th><th>2</th><th>3</th><th>4</th></tr><tr><td>total</td><td>1</td><td>3</td><td>6</td><td>10</td></tr></table>', 'trace table', ''),]))
SCENES.append(dict(padtop=50, beats=['To find the largest number, start with the first one.', 'Check each other number. If it is bigger, it becomes the new maximum.', 'At the end, max holds the largest value.'],
  label='Selection', els=[
  (0, 'pen', '<div class="wl"><span class="num">1</span><span class="pen">max ← first item</span></div>', 'start with', ''),
  (1, 'pen', '<div class="wl"><span class="num">2</span><span class="pen">for each other item x</span></div>', 'Check each', ''),
  (1, 'pen', '<div class="wl"><span class="num">3</span><span class="pen">&nbsp;&nbsp;if x &gt; max then max ← x</span></div>', 'bigger', ''),
  (2, 'pen', '<div class="wl"><span class="num">4</span><span class="pen">print max</span></div>', 'At the end', ''),]))
SCENES.append(dict(padtop=50, beats=['Binary search checks the middle of a sorted list.', 'Then it throws away the half that cannot contain the name.', 'Halving a thousand reaches one item quickly, because two to the ten is one thousand and twenty four. At most ten checks.'],
  label='Back to the hook', els=[
  (0, 'pen', '<div class="wl"><span class="num">1</span><span class="pen">check the middle</span></div>', 'middle', ''),
  (1, 'pen', '<div class="wl"><span class="num">2</span><span class="pen">discard half, repeat</span></div>', 'throws away', ''),
  (2, 'pen', '<div class="wl"><span class="num">3</span><span class="pen">2¹⁰ = 1024, so at most <span class="hlwrap"><span class="hlbar"></span>10</span></span></div>', 'two to the ten', ''),]))
SCENES.append(dict(padtop=110, beats=['Now, the mistakes that cost marks.', 'Mistake one. Not giving a variable a starting value.', 'Set the total to zero before the loop.', 'Mistake two. Stopping one step early.', 'To include n, use less than or equal.'],
  label='Mistakes that cost marks', layout="mistakes", els=[
  (0, 'up', '<div class="mid mr">Mistakes that cost marks</div>', None, ''),
  (1, 'up', '<div class="mono gap">Mistake 1 · the start</div>', None, ''),
  (1, 'pen', '<div class="mrow"><div class="wrong">' + CROSS + '<span class="pen"><span class="strike">total never set<i></i></span></span></div></div>', 'starting value', ''),
  (2, 'pen', '<div class="mrow"><div class="right">' + TICK + '<span class="pen">total ← 0 first</span></div></div>', 'to zero', ''),
  (3, 'up', '<div class="mono gap">Mistake 2 · the loop</div>', None, ''),
  (3, 'pen', '<div class="mrow"><div class="wrong">' + CROSS + '<span class="pen"><span class="strike">i ← 1, while i &lt; n<i></i></span></span></div></div>', 'one step early', ''),
  (4, 'pen', '<div class="mrow"><div class="right">' + TICK + '<span class="pen">i ← 1, while i ≤ n</span></div></div>', 'or equal', ''),]))
SCENES.append(dict(padtop=40, beats=['Here is an exam style question. Set a to one and b to one. Repeat four times: c becomes a plus b, then a becomes b, then b becomes c. What is b at the end?', 'Pause the video and have a go first.', 'Welcome back. After the first pass, b is two.', 'Then b is three, then five.', 'After the fourth pass, b is eight.'],
  label='Exam-style question', pause=1, els=[
  (0, 'up', '<div class="qbox"><span class="tag small">Exam-style</span><span class="qtext">a ← 1, b ← 1. Repeat 4 times: c ← a + b, a ← b, b ← c. Final b?</span></div>', None, ''),
  (2, 'pen', '<div class="wl s"><span class="num">1</span><span class="pen">pass 1: a = 1, b = 2</span></div>', 'first pass', ''),
  (3, 'pen', '<div class="wl s"><span class="num">2</span><span class="pen">pass 2: a = 2, b = 3</span></div>', 'Then b', ''),
  (3, 'pen', '<div class="wl s"><span class="num">3</span><span class="pen">pass 3: a = 3, b = 5</span></div>', 'then five', ''),
  (4, 'pen', '<div class="wl s"><span class="num">4</span><span class="pen">pass 4: b = <span class="hlwrap"><span class="hlbar"></span>8</span></span></div>', 'fourth', ''),]))
SCENES.append(dict(padtop=150, beats=['So, three things. Algorithms use sequence, selection and repetition. Trace them with a table. And halving makes a search fast.', 'Next up is partial fractions.', 'And if you want more practice questions like these, the Show Your Working study guide for your course is linked below. See you in the next one.'],
  label='Summary', layout="center", els=[
  (0, 'up', '<div class="srow"><span class="eq ">if, for, while</span><span class="sm">building blocks</span></div>', 'selection and repetition', ''),
  (0, 'up', '<div class="srow"><span class="eq pn">trace table</span><span class="sm">check</span></div>', 'with a table', ''),
  (0, 'up', '<div class="srow"><span class="eq mr">halve</span><span class="sm">binary search</span></div>', 'search fast', ''),
  (1, 'stamp', '<div class="tag gap">Next up: Partial fractions →</div>', None, ''),]))
YT = dict(title='Algorithms and Pseudocode: Write and Trace Them',
    hook='Sequence, selection and repetition, writing and tracing pseudocode, and why binary search is so fast.',
    chapters=['Finding one name', 'What is an algorithm?', 'Trace it', 'Selection', 'Back to the hook', 'Common mistakes that cost marks', 'Exam-style question', 'Summary'],
    covered=['What an algorithm is', 'Pseudocode', 'Trace tables', 'Binary search'],
    assumes='no coding experience',
    problems=[(0, 'How many checks to find a name in a sorted list of 1000?'), (6, 'Trace the loop and find the final value of b.')],
    tags=['algorithms', 'pseudocode', 'trace table', 'binary search', 'selection and repetition', 'specialist maths', 'vce'],
    hashtags=['maths', 'specialistmaths', 'algorithms'])
THUMB = dict(title_a='BINARY ', title_b='SEARCH', pen='sorted list: 1000', head='ONLY <span class="hlwrap">10 CHECKS<b></b></span>', stamp_big='10', stamp_small='checks')
SHORTS = [dict(title='1000 sorted names, 10 checks #maths', scenes=[0, 1, 4], caption_hook='Halve it.')]
