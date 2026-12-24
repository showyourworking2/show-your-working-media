"""Vector and Cartesian equations of lines (SVE09)."""
from lib import TICK, CROSS, hl, strike, frac, num, table, plot

ID = "SVE09"
TITLE = "Vector and Cartesian equations of lines"
FOOTER = "Vectors"
def L(n, t, c="wl"): return '<div class="%s">' % c + num(n) + '<span class="pen">' + t + '</span></div>'
def P(t, c="pen huge"): return '<div class="%s">%s</div>' % (c, t)
def mono(t): return '<div class="mono">%s</div>' % t
def bad(t): return '<div class="mrow"><div class="wrong">' + CROSS + '<span class="pen">' + strike(t) + '</span></div></div>'
def good(t): return '<div class="mrow"><div class="right">' + TICK + '<span class="pen">' + t + '</span></div></div>'
def srow(a, b, c=""): return '<div class="srow"><span class="eq %s">%s</span><span class="sm">%s</span></div>' % (c, a, b)
SIGN = "And if you want more practice questions like these, the Show Your Working study guide for your course is linked below. See you in the next one."

SCENES = []
SCENES.append(dict(padtop=90, beats=["Two lines aren't parallel. Do they have to cross?", 'Of course they do, right?', "Not in three dimensions. They can miss each other completely. By the end of this video you'll write lines as vectors and test how they meet."],
  label='The hook', layout="center", els=[
  (0, 'up', '<div class="mono">Specialist · vectors</div>', None, ''),
  (0, 'pen', '<div class="pen big">two lines, not parallel</div>', "aren't parallel", ''),
  (1, 'pen', '<div class="pen huge"><span class="strike">they must cross<i></i></span></div>', 'they do', ''),
  (2, 'stamp', '<div class="tag">skew!</div>', 'miss each other', ''),]))
SCENES.append(dict(padtop=50, beats=['A line needs a point a and a direction d. Every point is r equals a plus t times d.', 'Through A one, two, three, and B three, three, five, the direction is B minus A: two, one, two.', 'In Cartesian form, x minus one on two, equals y minus two on one, equals z minus three on two.'],
  label='Vector equation of a line', els=[
  (0, 'pen', '<div class="wl"><span class="num">1</span><span class="pen">r = a + t d</span></div>', 'Every point', ''),
  (1, 'pen', '<div class="wl"><span class="num">2</span><span class="pen">r = (1,2,3) + t(2,1,2)</span></div>', 'direction is', ''),
  (2, 'pen', '<div class="wl"><span class="num">3</span><span class="pen">(x−1)/2 = y−2 = (z−3)/2</span></div>', 'Cartesian', ''),]))
SCENES.append(dict(padtop=50, beats=['Take the x axis. Then take a line one unit above it, running in the y direction.', "Their directions aren't parallel. But the first line always has z equal to zero, and the second has z equal to one.", 'They never meet. Lines like this are called skew.'],
  label='Back to the hook', els=[
  (0, 'pen', '<div class="wl"><span class="num">1</span><span class="pen">r = t(1,0,0)</span></div>', 'x axis', ''),
  (0, 'pen', '<div class="wl"><span class="num">2</span><span class="pen">r = (0,0,1) + s(0,1,0)</span></div>', 'one unit above', ''),
  (1, 'pen', '<div class="wl"><span class="num">3</span><span class="pen">z = 0 and z = 1</span></div>', 'directions', ''),
  (2, 'pen', '<div class="wl"><span class="num">4</span><span class="pen">never meet: <span class="hlwrap"><span class="hlbar"></span>skew</span></span></div>', 'never meet', ''),]))
SCENES.append(dict(padtop=60, beats=['To test two lines, give them different parameters, t and s.', 'Set them equal, solve two of the equations, then check the third.', "If it works, they intersect. If not, and they aren't parallel, they're skew."],
  label='Do they intersect?', els=[
  (0, 'pen', '<div class="wl"><span class="num">1</span><span class="pen">use t for one, s for the other</span></div>', 'different parameters', ''),
  (1, 'pen', '<div class="wl"><span class="num">2</span><span class="pen">solve two, check the third</span></div>', 'solve two', ''),
  (2, 'pen', '<div class="wl"><span class="num">3</span><span class="pen">third works: they meet</span></div>', 'If it works', ''),
  (2, 'pen', '<div class="wl"><span class="num">4</span><span class="pen">fails, not parallel: skew</span></div>', 'If not', ''),]))
SCENES.append(dict(padtop=60, beats=['The angle between two lines is the acute angle between their direction vectors, so take the size of the dot product.', 'Take directions one, two, two, and two, three, six. The dot product is twenty.', "Their lengths are three and seven, so cos theta is twenty on twenty one. That's about seventeen point eight degrees."],
  label='Angle between lines', els=[
  (0, 'pen', '<div class="wl"><span class="num">1</span><span class="pen">cos θ = |d₁·d₂| / (|d₁||d₂|)</span></div>', 'direction vectors', ''),
  (1, 'pen', '<div class="wl"><span class="num">2</span><span class="pen">(1,2,2) · (2,3,6) = 20</span></div>', 'dot product', ''),
  (2, 'pen', '<div class="wl"><span class="num">3</span><span class="pen">cos θ = 20/21</span></div>', 'cos theta', ''),
  (2, 'pen', '<div class="wl"><span class="num">4</span><span class="pen">θ ≈ <span class="hlwrap"><span class="hlbar"></span>17.8°</span></span></div>', 'about', ''),]))
SCENES.append(dict(padtop=110, beats=['Now, the mistakes that cost marks.', 'Mistake one. Using the same parameter for both lines.', 'Each line needs its own parameter.', 'Mistake two. Using the starting points to find the angle.', 'Only the directions give the angle.'],
  label='Mistakes that cost marks', layout="mistakes", els=[
  (0, 'up', '<div class="mid mr">Mistakes that cost marks</div>', None, ''),
  (1, 'up', '<div class="mono gap">Mistake 1 · one parameter</div>', None, ''),
  (1, 'pen', '<div class="mrow"><div class="wrong">' + CROSS + '<span class="pen"><span class="strike">same t for both lines<i></i></span></span></div></div>', 'same parameter', ''),
  (2, 'pen', '<div class="mrow"><div class="right">' + TICK + '<span class="pen">t for one, s for the other</span></div></div>', 'own parameter', ''),
  (3, 'up', '<div class="mono gap">Mistake 2 · the angle</div>', None, ''),
  (3, 'pen', '<div class="mrow"><div class="wrong">' + CROSS + '<span class="pen"><span class="strike">angle from a and b<i></i></span></span></div></div>', 'starting points', ''),
  (4, 'pen', '<div class="mrow"><div class="right">' + TICK + '<span class="pen">angle from d₁ and d₂</span></div></div>', 'Only the directions', ''),]))
SCENES.append(dict(padtop=40, beats=["Here's an exam style question. Line one is two, zero, one, plus t times one, one, zero. Line two is one, one, three, plus s times one, zero, negative one. Show they intersect, and find the point.", 'Pause the video and have a go first.', 'Welcome back. From y, t equals one.', 'From z, one equals three minus s, so s equals two.', 'Check x: both give three. So they meet at three, one, one.'],
  label='Exam-style question', pause=1, els=[
  (0, 'up', '<div class="qbox"><span class="tag small">Exam-style</span><span class="qtext">r₁ = (2,0,1) + t(1,1,0), r₂ = (1,1,3) + s(1,0,−1). Find where they meet.</span></div>', None, ''),
  (2, 'pen', '<div class="wl s"><span class="num">1</span><span class="pen">y: t = 1</span></div>', 'From y', ''),
  (3, 'pen', '<div class="wl s"><span class="num">2</span><span class="pen">z: 1 = 3 − s, s = 2</span></div>', 'From z', ''),
  (4, 'pen', '<div class="wl s"><span class="num">3</span><span class="pen">x: 3 = 3 ✓</span></div>', 'Check x', ''),
  (4, 'pen', '<div class="wl s"><span class="num">4</span><span class="pen">point <span class="hlwrap"><span class="hlbar"></span>(3, 1, 1)</span></span></div>', 'they meet', ''),]))
SCENES.append(dict(padtop=150, beats=['So, three things. A line is a point plus a direction. Use two parameters. And skew lines never meet.', 'Next up is equations of planes.', 'And if you want more practice questions like these, the Show Your Working study guide for your course is linked below. See you in the next one.'],
  label='Summary', layout="center", els=[
  (0, 'up', '<div class="srow"><span class="eq ">a + t d</span><span class="sm">a line</span></div>', 'plus a direction', ''),
  (0, 'up', '<div class="srow"><span class="eq pn">t, s</span><span class="sm">two parameters</span></div>', 'two parameters', ''),
  (0, 'up', '<div class="srow"><span class="eq mr">skew</span><span class="sm">never meet</span></div>', 'never meet', ''),
  (1, 'stamp', '<div class="tag gap">Next up: Planes →</div>', None, ''),]))
YT = dict(title='Vector Equations of Lines: Parallel, Meeting or Skew',
    hook='Vector and Cartesian equations of lines, testing whether lines intersect, are parallel or skew, and the angle between them.',
    chapters=['Must lines cross?', 'Vector equation of a line', 'Back to the hook', 'Do they intersect?', 'Angle between lines', 'Common mistakes that cost marks', 'Exam-style question', 'Summary'],
    covered=['Vector and Cartesian forms', 'Intersecting and skew lines', 'Angle between lines'],
    assumes='3D vectors and the dot product',
    problems=[(0, 'Must two non-parallel lines cross?'), (6, 'Show two lines intersect and find the point.')],
    tags=['vector equation of a line', 'skew lines', 'intersection of lines', 'cartesian equation', 'specialist maths', 'vectors 3d'],
    hashtags=['maths', 'specialistmaths', 'vectors'])
THUMB = dict(title_a='LINES IN ', title_b='3D', pen='r = a + t d', head='NEVER <span class="hlwrap">MEET<b></b></span>', stamp_big='skew', stamp_small='lines')
SHORTS = [dict(title='Lines can miss in 3D #maths', scenes=[0, 1, 2], caption_hook='Not parallel, still no crossing.')]
