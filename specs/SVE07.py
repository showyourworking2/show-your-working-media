"""Vectors in 3D (SVE07)."""
from lib import TICK, CROSS, hl, strike, frac, num, table, plot

ID = "SVE07"
TITLE = "Vectors in 3D"
FOOTER = "Vectors"
def L(n, t, c="wl"): return '<div class="%s">' % c + num(n) + '<span class="pen">' + t + '</span></div>'
def P(t, c="pen huge"): return '<div class="%s">%s</div>' % (c, t)
def mono(t): return '<div class="mono">%s</div>' % t
def bad(t): return '<div class="mrow"><div class="wrong">' + CROSS + '<span class="pen">' + strike(t) + '</span></div></div>'
def good(t): return '<div class="mrow"><div class="right">' + TICK + '<span class="pen">' + t + '</span></div></div>'
def srow(a, b, c=""): return '<div class="srow"><span class="eq %s">%s</span><span class="sm">%s</span></div>' % (c, a, b)
SIGN = "And if you want more practice questions like these, the Show Your Working study guide for your course is linked below. See you in the next one."

SCENES = []
SCENES.append(dict(padtop=90, beats=["A box is three by four by twelve. What's the longest straight stick that fits inside?", 'Twelve, the longest side, right?', "No. It's thirteen, corner to corner. By the end of this video you'll handle lengths, angles and points in three dimensions with vectors."],
  label='The hook', layout="center", els=[
  (0, 'up', '<div class="mono">Specialist · vectors</div>', None, ''),
  (0, 'pen', '<div class="pen big">a 3 × 4 × 12 box</div>', 'by twelve', ''),
  (1, 'pen', '<div class="pen huge"><span class="strike">longest stick: 12<i></i></span></div>', 'longest side', ''),
  (2, 'stamp', '<div class="tag">13.</div>', 'corner to corner', ''),]))
SCENES.append(dict(padtop=50, beats=['In three dimensions we add a third unit vector, k, pointing up.', 'A vector is written x i plus y j plus z k.', 'Its magnitude is the square root of x squared plus y squared plus z squared.'],
  label='i, j and k', els=[
  (0, 'pen', '<div class="wl"><span class="num">1</span><span class="pen">i, j, k: the three directions</span></div>', 'third unit', ''),
  (1, 'pen', '<div class="wl"><span class="num">2</span><span class="pen">a = xi + yj + zk</span></div>', 'is written', ''),
  (2, 'pen', '<div class="wl"><span class="num">3</span><span class="pen">|a| = √(x² + y² + z²)</span></div>', 'square root', ''),]))
SCENES.append(dict(padtop=60, beats=['The diagonal of the box is the vector three i plus four j plus twelve k.', 'Its magnitude is the square root of nine plus sixteen plus one hundred and forty four.', "That's the square root of one hundred and sixty nine, which is thirteen."],
  label='Back to the hook', els=[
  (0, 'pen', '<div class="wl"><span class="num">1</span><span class="pen">d = 3i + 4j + 12k</span></div>', 'three i', ''),
  (1, 'pen', '<div class="wl"><span class="num">2</span><span class="pen">|d| = √(9 + 16 + 144)</span></div>', 'nine plus', ''),
  (2, 'pen', '<div class="wl"><span class="num">3</span><span class="pen">= √169 = <span class="hlwrap"><span class="hlbar"></span>13</span></span></div>', 'which is', ''),]))
SCENES.append(dict(padtop=50, beats=['Take a equals two i minus j plus two k. Its magnitude is three.', 'Divide by three to get the unit vector in the same direction.', 'Now take b equals i plus two j plus two k. The dot product is two, minus two, plus four, which is four.', 'Both have magnitude three, so cos theta is four ninths, and the angle is about sixty three point six degrees.'],
  label='Unit vectors and angles', els=[
  (0, 'pen', '<div class="wl"><span class="num">1</span><span class="pen">a = 2i − j + 2k, |a| = 3</span></div>', 'is three', ''),
  (1, 'pen', '<div class="wl"><span class="num">2</span><span class="pen">â = (2i − j + 2k)/3</span></div>', 'unit vector', ''),
  (2, 'pen', '<div class="wl"><span class="num">3</span><span class="pen">b = i + 2j + 2k: a · b = 4</span></div>', 'dot product', ''),
  (3, 'pen', '<div class="wl"><span class="num">4</span><span class="pen">cos θ = 4/9, θ ≈ <span class="hlwrap"><span class="hlbar"></span>63.6°</span></span></div>', 'cos theta', ''),]))
SCENES.append(dict(padtop=60, beats=['Three points are collinear if they sit on one straight line.', 'Take A, one two three. B, three five four. C, seven eleven six.', 'A B is two, three, one. A C is six, nine, three.', 'A C is three times A B, and they share the point A. So the points are collinear.'],
  label='Collinear points', els=[
  (0, 'up', '<div class="mono">A(1,2,3) B(3,5,4) C(7,11,6)</div>', None, ''),
  (2, 'pen', '<div class="wl"><span class="num">1</span><span class="pen">AB = (2, 3, 1)</span></div>', 'A B is', ''),
  (2, 'pen', '<div class="wl"><span class="num">2</span><span class="pen">AC = (6, 9, 3)</span></div>', 'A C is', ''),
  (3, 'pen', '<div class="wl"><span class="num">3</span><span class="pen">AC = 3 AB</span></div>', 'three times', ''),
  (3, 'pen', '<div class="wl"><span class="num">4</span><span class="pen">so <span class="hlwrap"><span class="hlbar"></span>collinear</span></span></div>', 'share the point', ''),]))
SCENES.append(dict(padtop=110, beats=['Now, the mistakes that cost marks.', 'Mistake one. Subtracting a squared negative.', 'A negative component squared is positive.', 'Mistake two. Getting A B backwards.', "It's the end minus the start: b minus a."],
  label='Mistakes that cost marks', layout="mistakes", els=[
  (0, 'up', '<div class="mid mr">Mistakes that cost marks</div>', None, ''),
  (1, 'up', '<div class="mono gap">Mistake 1 · a negative</div>', None, ''),
  (1, 'pen', '<div class="mrow"><div class="wrong">' + CROSS + '<span class="pen"><span class="strike">|a| = √(4 − 1 + 4)<i></i></span></span></div></div>', 'squared negative', ''),
  (2, 'pen', '<div class="mrow"><div class="right">' + TICK + '<span class="pen">|a| = √(4 + 1 + 4) = 3</span></div></div>', 'is positive', ''),
  (3, 'up', '<div class="mono gap">Mistake 2 · the order</div>', None, ''),
  (3, 'pen', '<div class="mrow"><div class="wrong">' + CROSS + '<span class="pen"><span class="strike">AB = a − b<i></i></span></span></div></div>', 'backwards', ''),
  (4, 'pen', '<div class="mrow"><div class="right">' + TICK + '<span class="pen">AB = b − a</span></div></div>', 'end minus the start', ''),]))
SCENES.append(dict(padtop=40, beats=["Here's an exam style question. P is two, negative one, three. Q is eight, two, one. Find the distance P Q, and a unit vector in that direction.", 'Pause the video and have a go first.', 'Welcome back. P Q is Q minus P: six, three, negative two.', 'The magnitude is the square root of thirty six plus nine plus four, which is seven.', 'So the unit vector is six, three, negative two, all over seven.'],
  label='Exam-style question', pause=1, els=[
  (0, 'up', '<div class="qbox"><span class="tag small">Exam-style</span><span class="qtext">P(2, −1, 3), Q(8, 2, 1). Find |PQ| and a unit vector along PQ.</span></div>', None, ''),
  (2, 'pen', '<div class="wl s"><span class="num">1</span><span class="pen">PQ = (6, 3, −2)</span></div>', 'Q minus P', ''),
  (3, 'pen', '<div class="wl s"><span class="num">2</span><span class="pen">|PQ| = √(36 + 9 + 4)</span></div>', 'square root', ''),
  (3, 'pen', '<div class="wl s"><span class="num">3</span><span class="pen">= <span class="hlwrap"><span class="hlbar"></span>7</span></span></div>', 'which is', ''),
  (4, 'pen', '<div class="wl s"><span class="num">4</span><span class="pen">unit: <span class="hlwrap"><span class="hlbar"></span>(6, 3, −2)/7</span></span></div>', 'unit vector', ''),]))
SCENES.append(dict(padtop=150, beats=['So, three things. Square all three components. To find A B, take end minus start. And use the dot product for angles.', 'Next up is the cross product.', 'And if you want more practice questions like these, the Show Your Working study guide for your course is linked below. See you in the next one.'],
  label='Summary', layout="center", els=[
  (0, 'up', '<div class="srow"><span class="eq ">√(x²+y²+z²)</span><span class="sm">length</span></div>', 'all three', ''),
  (0, 'up', '<div class="srow"><span class="eq pn">b − a</span><span class="sm">AB</span></div>', 'end minus start', ''),
  (0, 'up', '<div class="srow"><span class="eq mr">a · b</span><span class="sm">angles</span></div>', 'for angles', ''),
  (1, 'stamp', '<div class="tag gap">Next up: Cross product →</div>', None, ''),]))
YT = dict(title='Vectors in 3D: Magnitude, Angles and Collinear Points',
    hook='Three dimensional vectors: i, j, k notation, magnitude, unit vectors, the dot product, angles and collinear points.',
    chapters=['The box puzzle', 'i, j and k', 'Back to the hook', 'Unit vectors and angles', 'Collinear points', 'Common mistakes that cost marks', 'Exam-style question', 'Summary'],
    covered=['3D vector notation', 'Magnitude and unit vectors', 'Dot product and angles', 'Collinearity'],
    assumes='Vectors in two dimensions',
    problems=[(0, 'What is the longest stick that fits in a 3 by 4 by 12 box?'), (6, 'Find the distance PQ and a unit vector along PQ.')],
    tags=['3d vectors', 'magnitude', 'unit vector', 'dot product', 'collinear points', 'specialist maths', 'ijk notation'],
    hashtags=['maths', 'specialistmaths', 'vectors'])
THUMB = dict(title_a='VECTORS ', title_b='IN 3D', pen='3 × 4 × 12', head='NOT <span class="hlwrap">12<b></b></span>', stamp_big='13', stamp_small='diagonal')
SHORTS = [dict(title="The longest stick isn't 12 #maths", scenes=[0, 1, 2], caption_hook='Think corner to corner.')]
