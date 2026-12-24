"""Systems of linear equations (SVE11)."""
from lib import TICK, CROSS, hl, strike, frac, num, table, plot

ID = "SVE11"
TITLE = "Systems of linear equations"
FOOTER = "Vectors"
def L(n, t, c="wl"): return '<div class="%s">' % c + num(n) + '<span class="pen">' + t + '</span></div>'
def P(t, c="pen huge"): return '<div class="%s">%s</div>' % (c, t)
def mono(t): return '<div class="mono">%s</div>' % t
def bad(t): return '<div class="mrow"><div class="wrong">' + CROSS + '<span class="pen">' + strike(t) + '</span></div></div>'
def good(t): return '<div class="mrow"><div class="right">' + TICK + '<span class="pen">' + t + '</span></div></div>'
def srow(a, b, c=""): return '<div class="srow"><span class="eq %s">%s</span><span class="sm">%s</span></div>' % (c, a, b)
SIGN = "And if you want more practice questions like these, the Show Your Working study guide for your course is linked below. See you in the next one."

SCENES = []
SCENES.append(dict(padtop=90, beats=['Three equations and three unknowns. So there is always exactly one answer, right?', 'That would be nice.', 'It can also have none, or infinitely many. By the end of this video you will solve these with Gaussian elimination, and picture what each answer means.'],
  label='The hook', layout="center", els=[
  (0, 'up', '<div class="mono">Specialist · systems</div>', None, ''),
  (0, 'pen', '<div class="pen big">3 equations, 3 unknowns</div>', 'three unknowns', ''),
  (1, 'pen', '<div class="pen huge"><span class="strike">always one<i></i></span></div>', 'That would be', ''),
  (2, 'stamp', '<div class="tag">0, 1 or ∞</div>', 'infinitely many', ''),]))
SCENES.append(dict(padtop=40, beats=['Take x plus y plus z equals six, two x plus y minus z equals one, and x minus y plus two z equals five.', 'Row two minus twice row one gives negative y minus three z equals negative eleven.', 'Row three minus row one gives negative two y plus z equals negative one.', 'Now x has gone from two rows.'],
  label='Eliminate', els=[
  (0, 'pen', '<div class="wl"><span class="num">1</span><span class="pen">x+y+z=6, 2x+y−z=1, x−y+2z=5</span></div>', 'Take x', ''),
  (1, 'pen', '<div class="wl"><span class="num">2</span><span class="pen">R2 − 2R1: −y − 3z = −11</span></div>', 'Row two', ''),
  (2, 'pen', '<div class="wl"><span class="num">3</span><span class="pen">R3 − R1: −2y + z = −1</span></div>', 'Row three', ''),
  (3, 'pen', '<div class="wl"><span class="num">4</span><span class="pen">x eliminated</span></div>', 'has gone', ''),]))
SCENES.append(dict(padtop=50, beats=['Take the new third row, minus twice the new second row.', 'That leaves seven z equals twenty one, so z is three.', 'Back substitute. y is two, and then x is one.'],
  label='Finish', els=[
  (0, 'pen', '<div class="wl"><span class="num">1</span><span class="pen">new R3 − 2 × new R2</span></div>', 'third row', ''),
  (1, 'pen', '<div class="wl"><span class="num">2</span><span class="pen">7z = 21 ⇒ z = 3</span></div>', 'seven z', ''),
  (2, 'pen', '<div class="wl"><span class="num">3</span><span class="pen">y = 2</span></div>', 'y is two', ''),
  (2, 'pen', '<div class="wl"><span class="num">4</span><span class="pen">(x, y, z) = <span class="hlwrap"><span class="hlbar"></span>(1, 2, 3)</span></span></div>', 'x is one', ''),]))
SCENES.append(dict(padtop=60, beats=['Each equation is a plane.', 'One solution means the three planes meet at a single point.', 'No solution means there is no point on all three.', 'Infinitely many means they share a whole line, or are the same plane.'],
  label='Geometry', els=[
  (0, 'pen', '<div class="wl"><span class="num">1</span><span class="pen">each equation = a plane</span></div>', 'is a plane', ''),
  (1, 'pen', '<div class="wl"><span class="num">2</span><span class="pen">one: meet at a point</span></div>', 'single point', ''),
  (2, 'pen', '<div class="wl"><span class="num">3</span><span class="pen">none: no common point</span></div>', 'no point', ''),
  (3, 'pen', '<div class="wl"><span class="num">4</span><span class="pen">infinite: a line or a plane</span></div>', 'whole line', ''),]))
SCENES.append(dict(padtop=60, beats=['Look at x plus y plus z equals three, x minus y plus z equals one, and two x plus two z equals five.', 'Adding the first two gives two x plus two z equals four. The third says five. Subtract, and zero equals one, so there is no solution.', 'Change the five to a four, and it becomes zero equals zero. Then there are infinitely many solutions.'],
  label='No solution or many', els=[
  (0, 'pen', '<div class="wl"><span class="num">1</span><span class="pen">x+y+z=3, x−y+z=1, 2x+2z=5</span></div>', 'Look at', ''),
  (1, 'pen', '<div class="wl"><span class="num">2</span><span class="pen">R1 + R2: 2x + 2z = 4</span></div>', 'Adding', ''),
  (1, 'pen', '<div class="wl"><span class="num">3</span><span class="pen">0 = 1: none</span></div>', 'no solution', ''),
  (2, 'pen', '<div class="wl"><span class="num">4</span><span class="pen">with 4: 0 = 0, infinitely many</span></div>', 'Change', ''),]))
SCENES.append(dict(padtop=110, beats=['Now, the mistakes that cost marks.', 'Mistake one. Forgetting the right hand side.', 'Do the row operation to the whole row.', 'Mistake two. Reading zero equals zero as no solution.', 'It means infinitely many, unless another row is false.'],
  label='Mistakes that cost marks', layout="mistakes", els=[
  (0, 'up', '<div class="mid mr">Mistakes that cost marks</div>', None, ''),
  (1, 'up', '<div class="mono gap">Mistake 1 · the right side</div>', None, ''),
  (1, 'pen', '<div class="mrow"><div class="wrong">' + CROSS + '<span class="pen"><span class="strike">R2 − 2R1: −y − 3z = 1<i></i></span></span></div></div>', 'right hand side', ''),
  (2, 'pen', '<div class="mrow"><div class="right">' + TICK + '<span class="pen">R2 − 2R1: −y − 3z = −11</span></div></div>', 'whole row', ''),
  (3, 'up', '<div class="mono gap">Mistake 2 · zero equals zero</div>', None, ''),
  (3, 'pen', '<div class="mrow"><div class="wrong">' + CROSS + '<span class="pen"><span class="strike">0 = 0: no solution<i></i></span></span></div></div>', 'as no solution', ''),
  (4, 'pen', '<div class="mrow"><div class="right">' + TICK + '<span class="pen">0 = 0: infinitely many</span></div></div>', 'infinitely many', ''),]))
SCENES.append(dict(padtop=40, beats=['Here is an exam style question. x plus two y plus z equals four, x plus three y plus two z equals six, and two x plus five y plus k z equals ten. For which k are there infinitely many solutions?', 'Pause the video and have a go first.', 'Welcome back. Row two minus row one gives y plus z equals two.', 'Row three minus twice row one gives y plus k minus two, z, equals two.', 'Subtracting leaves k minus three, z, equals zero. So k equals three.'],
  label='Exam-style question', pause=1, els=[
  (0, 'up', '<div class="qbox"><span class="tag small">Exam-style</span><span class="qtext">x+2y+z=4, x+3y+2z=6, 2x+5y+kz=10. Which k gives infinitely many?</span></div>', None, ''),
  (2, 'pen', '<div class="wl s"><span class="num">1</span><span class="pen">y + z = 2</span></div>', 'gives y', ''),
  (3, 'pen', '<div class="wl s"><span class="num">2</span><span class="pen">y + (k − 2)z = 2</span></div>', 'Row three', ''),
  (4, 'pen', '<div class="wl s"><span class="num">3</span><span class="pen">(k − 3)z = 0</span></div>', 'Subtracting', ''),
  (4, 'pen', '<div class="wl s"><span class="num">4</span><span class="pen">k = <span class="hlwrap"><span class="hlbar"></span>3</span></span></div>', 'So k', ''),]))
SCENES.append(dict(padtop=150, beats=['So, three things. Eliminate one variable at a time. Then back substitute. And a false row means none, while zero equals zero can mean many.', 'Next up is graph theory proofs.', 'And if you want more practice questions like these, the Show Your Working study guide for your course is linked below. See you in the next one.'],
  label='Summary', layout="center", els=[
  (0, 'up', '<div class="srow"><span class="eq ">eliminate</span><span class="sm">one at a time</span></div>', 'at a time', ''),
  (0, 'up', '<div class="srow"><span class="eq pn">0 = 1</span><span class="sm">none</span></div>', 'false row', ''),
  (0, 'up', '<div class="srow"><span class="eq mr">0 = 0</span><span class="sm">many</span></div>', 'can mean many', ''),
  (1, 'stamp', '<div class="tag gap">Next up: Graph proofs →</div>', None, ''),]))
YT = dict(title='Three Equations, Three Unknowns: Gaussian Elimination',
    hook='How to solve systems of three linear equations with Gaussian elimination, and what no, one or infinitely many solutions mean.',
    chapters=['Is there always one answer?', 'Eliminate', 'Finish', 'Geometry', 'None or many', 'Common mistakes that cost marks', 'Exam-style question', 'Summary'],
    covered=['Gaussian elimination', 'Back substitution', 'Unique, none and infinitely many solutions', 'Planes meeting'],
    assumes='solving simultaneous equations',
    problems=[(0, 'Solve three equations in x, y and z.'), (6, 'Which value of k gives infinitely many solutions?')],
    tags=['gaussian elimination', 'system of linear equations', 'three variables', 'simultaneous equations', 'infinitely many solutions', 'specialist maths', 'matrices'],
    hashtags=['maths', 'specialistmaths', 'matrices'])
THUMB = dict(title_a='THREE ', title_b='EQUATIONS', pen='x + y + z = 6', head='NOT ALWAYS <span class="hlwrap">ONE<b></b></span>', stamp_big='0=1', stamp_small='no answer')
SHORTS = [dict(title='There is not always one answer #maths', scenes=[0, 1, 2], caption_hook='Three planes can miss.')]
