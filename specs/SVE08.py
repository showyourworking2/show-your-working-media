"""The cross (vector) product (SVE08)."""
from lib import TICK, CROSS, hl, strike, frac, num, table, plot

ID = "SVE08"
TITLE = "The cross (vector) product"
FOOTER = "Vectors"
def L(n, t, c="wl"): return '<div class="%s">' % c + num(n) + '<span class="pen">' + t + '</span></div>'
def P(t, c="pen huge"): return '<div class="%s">%s</div>' % (c, t)
def mono(t): return '<div class="mono">%s</div>' % t
def bad(t): return '<div class="mrow"><div class="wrong">' + CROSS + '<span class="pen">' + strike(t) + '</span></div></div>'
def good(t): return '<div class="mrow"><div class="right">' + TICK + '<span class="pen">' + t + '</span></div></div>'
def srow(a, b, c=""): return '<div class="srow"><span class="eq %s">%s</span><span class="sm">%s</span></div>' % (c, a, b)
SIGN = "And if you want more practice questions like these, the Show Your Working study guide for your course is linked below. See you in the next one."

SCENES = []
SCENES.append(dict(padtop=90, beats=['Find a vector at right angles to both one, two, three, and four, five, six.', 'So you set up two dot products and solve them, right?', "You can, but there's a one line way. By the end of this video you'll use the cross product for perpendiculars and areas."],
  label='The hook', layout="center", els=[
  (0, 'up', '<div class="mono">Specialist · vectors</div>', None, ''),
  (0, 'pen', '<div class="pen big">⊥ to (1,2,3) and (4,5,6)</div>', 'right angles', ''),
  (1, 'pen', '<div class="pen huge"><span class="strike">solve equations<i></i></span></div>', 'two dot products', ''),
  (2, 'stamp', '<div class="tag">a × b</div>', 'one line way', ''),]))
SCENES.append(dict(padtop=40, beats=['The cross product of a and b is a new vector, at right angles to both.', 'The first component is a two b three, minus a three b two.', 'The second is a three b one, minus a one b three.', 'The third is a one b two, minus a two b one.'],
  label='The cross product', els=[
  (0, 'pen', '<div class="wl"><span class="num">1</span><span class="pen">a × b is ⊥ to a and b</span></div>', 'new vector', ''),
  (1, 'pen', '<div class="wl"><span class="num">2</span><span class="pen">x: a₂b₃ − a₃b₂</span></div>', 'first component', ''),
  (2, 'pen', '<div class="wl"><span class="num">3</span><span class="pen">y: a₃b₁ − a₁b₃</span></div>', 'second', ''),
  (3, 'pen', '<div class="wl"><span class="num">4</span><span class="pen">z: a₁b₂ − a₂b₁</span></div>', 'third', ''),]))
SCENES.append(dict(padtop=50, beats=['For our two vectors, the first component is twelve minus fifteen, negative three.', 'The second is twelve minus six, which is six. The third is five minus eight, negative three.', "Check with a dot product: negative three, plus twelve, minus nine, is zero. It's perpendicular."],
  label='Back to the hook', els=[
  (0, 'pen', '<div class="wl"><span class="num">1</span><span class="pen">x = 12 − 15 = −3</span></div>', 'first component', ''),
  (1, 'pen', '<div class="wl"><span class="num">2</span><span class="pen">y = 12 − 6 = 6</span></div>', 'second is', ''),
  (1, 'pen', '<div class="wl"><span class="num">3</span><span class="pen">z = 5 − 8 = −3</span></div>', 'third is', ''),
  (2, 'pen', '<div class="wl"><span class="num">4</span><span class="pen">a · (a × b) = <span class="hlwrap"><span class="hlbar"></span>0</span></span></div>', 'Check', ''),]))
SCENES.append(dict(padtop=60, beats=['The length of a cross b is the length of a, times the length of b, times sine theta.', "That's exactly the area of the parallelogram with sides a and b. A triangle is half of it.", 'Take a equals three, zero, zero, and b equals one, four, zero.', 'The cross product is zero, zero, twelve. So the triangle has area six.'],
  label='Area', els=[
  (0, 'pen', '<div class="wl"><span class="num">1</span><span class="pen">|a × b| = |a||b| sin θ</span></div>', 'length of', ''),
  (1, 'pen', '<div class="wl"><span class="num">2</span><span class="pen">parallelogram area; triangle is half</span></div>', 'parallelogram', ''),
  (2, 'pen', '<div class="wl"><span class="num">3</span><span class="pen">a = (3,0,0), b = (1,4,0)</span></div>', 'Take a', ''),
  (3, 'pen', '<div class="wl"><span class="num">4</span><span class="pen">triangle area = 12/2 = <span class="hlwrap"><span class="hlbar"></span>6</span></span></div>', 'triangle has', ''),]))
SCENES.append(dict(padtop=60, beats=['Order matters. b cross a points the opposite way to a cross b.', 'Parallel vectors give the zero vector, because sine theta is zero.', 'And i cross j equals k.'],
  label='Properties', els=[
  (0, 'pen', '<div class="wl"><span class="num">1</span><span class="pen">b × a = −(a × b)</span></div>', 'opposite way', ''),
  (1, 'pen', '<div class="wl"><span class="num">2</span><span class="pen">parallel: a × b = 0</span></div>', 'zero vector', ''),
  (2, 'pen', '<div class="wl"><span class="num">3</span><span class="pen">i × j = k</span></div>', 'i cross j', ''),]))
SCENES.append(dict(padtop=110, beats=['Now, the mistakes that cost marks.', 'Mistake one. Flipping the middle component.', 'It starts with a three b one.', 'Mistake two. Swapping the order.', 'Swapping the order reverses the direction.'],
  label='Mistakes that cost marks', layout="mistakes", els=[
  (0, 'up', '<div class="mid mr">Mistakes that cost marks</div>', None, ''),
  (1, 'up', '<div class="mono gap">Mistake 1 · the middle</div>', None, ''),
  (1, 'pen', '<div class="mrow"><div class="wrong">' + CROSS + '<span class="pen"><span class="strike">y: a₁b₃ − a₃b₁<i></i></span></span></div></div>', 'middle component', ''),
  (2, 'pen', '<div class="mrow"><div class="right">' + TICK + '<span class="pen">y: a₃b₁ − a₁b₃</span></div></div>', 'starts with', ''),
  (3, 'up', '<div class="mono gap">Mistake 2 · the order</div>', None, ''),
  (3, 'pen', '<div class="mrow"><div class="wrong">' + CROSS + '<span class="pen"><span class="strike">a × b = b × a<i></i></span></span></div></div>', 'Swapping the order', ''),
  (4, 'pen', '<div class="mrow"><div class="right">' + TICK + '<span class="pen">a × b = −(b × a)</span></div></div>', 'reverses', ''),]))
SCENES.append(dict(padtop=40, beats=["Here's an exam style question. Find the area of the triangle with vertices A one, zero, zero, B zero, two, zero, and C zero, zero, three.", 'Pause the video and have a go first.', 'Welcome back. A B is negative one, two, zero. A C is negative one, zero, three.', 'Their cross product is six, three, two.', 'Its length is seven, so the area is three and a half.'],
  label='Exam-style question', pause=1, els=[
  (0, 'up', '<div class="qbox"><span class="tag small">Exam-style</span><span class="qtext">A(1,0,0), B(0,2,0), C(0,0,3). Find the area of triangle ABC.</span></div>', None, ''),
  (2, 'pen', '<div class="wl s"><span class="num">1</span><span class="pen">AB = (−1,2,0), AC = (−1,0,3)</span></div>', 'A B is', ''),
  (3, 'pen', '<div class="wl s"><span class="num">2</span><span class="pen">AB × AC = (6,3,2)</span></div>', 'cross product', ''),
  (4, 'pen', '<div class="wl s"><span class="num">3</span><span class="pen">|AB × AC| = 7</span></div>', 'length is', ''),
  (4, 'pen', '<div class="wl s"><span class="num">4</span><span class="pen">area = <span class="hlwrap"><span class="hlbar"></span>3.5</span></span></div>', 'so the area', ''),]))
SCENES.append(dict(padtop=150, beats=['So, three things. The cross product is perpendicular to both. Its length is an area. And order matters.', 'Next up is equations of lines.', 'And if you want more practice questions like these, the Show Your Working study guide for your course is linked below. See you in the next one.'],
  label='Summary', layout="center", els=[
  (0, 'up', '<div class="srow"><span class="eq ">a × b</span><span class="sm">perpendicular</span></div>', 'perpendicular to both', ''),
  (0, 'up', '<div class="srow"><span class="eq pn">|a × b|</span><span class="sm">area</span></div>', 'is an area', ''),
  (0, 'up', '<div class="srow"><span class="eq mr">b × a</span><span class="sm">opposite</span></div>', 'order matters', ''),
  (1, 'stamp', '<div class="tag gap">Next up: Lines →</div>', None, ''),]))
YT = dict(title='The Cross Product: Perpendicular Vectors and Areas',
    hook='How to calculate the vector (cross) product, find perpendicular vectors, and use it for areas of parallelograms and triangles.',
    chapters=['The perpendicular puzzle', 'The cross product', 'Back to the hook', 'Area', 'Properties', 'Common mistakes that cost marks', 'Exam-style question', 'Summary'],
    covered=['Cross product formula', 'Perpendicular vectors', 'Areas', 'Properties'],
    assumes='3D vectors and the dot product',
    problems=[(0, 'Find a vector perpendicular to (1,2,3) and (4,5,6).'), (6, 'Find the area of a triangle from three points.')],
    tags=['cross product', 'vector product', 'perpendicular vector', 'area of triangle vectors', '3d vectors', 'specialist maths', 'vectors'],
    hashtags=['maths', 'specialistmaths', 'vectors'])
THUMB = dict(title_a='THE CROSS ', title_b='PRODUCT', pen='(1,2,3) × (4,5,6)', head='ONE <span class="hlwrap">LINE<b></b></span>', stamp_big='a × b', stamp_small='new vector')
SHORTS = [dict(title='Perpendicular in one line #maths', scenes=[0, 1, 2], caption_hook='No equations needed.')]
