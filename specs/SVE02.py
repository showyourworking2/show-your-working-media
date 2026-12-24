"""Vector components, unit vectors and position vectors (SVE02)."""
from lib import TICK, CROSS, hl, strike, frac, num, table, plot

ID = "SVE02"
TITLE = "Vector components, unit vectors and position vectors"
FOOTER = "Vectors"
def L(n, t, c="wl"): return '<div class="%s">' % c + num(n) + '<span class="pen">' + t + '</span></div>'
def P(t, c="pen huge"): return '<div class="%s">%s</div>' % (c, t)
def mono(t): return '<div class="mono">%s</div>' % t
def bad(t): return '<div class="mrow"><div class="wrong">' + CROSS + '<span class="pen">' + strike(t) + '</span></div></div>'
def good(t): return '<div class="mrow"><div class="right">' + TICK + '<span class="pen">' + t + '</span></div></div>'
def srow(a, b, c=""): return '<div class="srow"><span class="eq %s">%s</span><span class="sm">%s</span></div>' % (c, a, b)
SIGN = "And if you want more practice questions like these, the Show Your Working study guide for your course is linked below. See you in the next one."

SCENES = []
SCENES.append(dict(padtop=90, beats=['A plane flies two hundred kilometres on a bearing of zero six zero.', 'How far east has it actually gone? Not two hundred.', "It's about one hundred and seventy three. By the end of this video you'll split any vector into components and work with them."],
  label='The hook', layout="center", els=[
  (0, 'up', '<div class="mono">Specialist · vectors</div>', None, ''),
  (0, 'pen', '<div class="pen big">200 km on 060°: how far east?</div>', 'bearing of zero six zero', ''),
  (1, 'pen', '<div class="pen huge"><span class="strike">200 km east<i></i></span></div>', 'Not two hundred', ''),
  (2, 'stamp', '<div class="tag">173.2 km east.</div>', 'seventy three', ''),]))
SCENES.append(dict(padtop=50, beats=['A unit vector has length one. We call the one pointing east i, and the one pointing north j.', 'So three i plus four j means three across and four up.', 'You can also write it as a column: three on top, four underneath.'],
  label='Unit vectors i and j', els=[
  (0, 'pen', '<div class="wl"><span class="num">1</span><span class="pen">unit vector: length 1</span></div>', 'length one', ''),
  (0, 'pen', '<div class="wl"><span class="num">2</span><span class="pen">i: one east · j: one north</span></div>', 'pointing east', ''),
  (1, 'pen', '<div class="wl"><span class="num">3</span><span class="pen">3i + 4j: 3 across, 4 up</span></div>', 'three across', ''),
  (2, 'pen', '<div class="wl"><span class="num">4</span><span class="pen">as a column: <span style="display:inline-block;vertical-align:middle;line-height:1;text-align:center;border-left:3px solid;border-right:3px solid;border-radius:14px;padding:0 12px">3<br>4</span></span></div>', 'as a column', ''),]))
SCENES.append(dict(padtop=60, beats=["The magnitude comes from Pythagoras. For three i plus four j it's five.", 'To get a unit vector in the same direction, divide by the magnitude.', 'That gives zero point six i plus zero point eight j.'],
  label='Magnitude and unit vectors', els=[
  (0, 'up', '<div class="mono">a = 3i + 4j</div>', None, ''),
  (0, 'pen', '<div class="wl"><span class="num">1</span><span class="pen">|a| = √(3² + 4²) = <span class="hlwrap"><span class="hlbar"></span>5</span></span></div>', "it's five", ''),
  (1, 'pen', '<div class="wl"><span class="num">2</span><span class="pen">â = a ÷ |a|</span></div>', 'divide by', ''),
  (2, 'pen', '<div class="wl"><span class="num">3</span><span class="pen">â = 0.6i + 0.8j</span></div>', 'zero point six', ''),]))
SCENES.append(dict(padtop=50, beats=['A position vector goes from the origin to a point.', 'Say A is one, two, and B is four, six.', "The vector from A to B is b minus a: end take start. That's three i plus four j.", 'So the distance from A to B is five.'],
  label='Position vectors', els=[
  (0, 'pen', '<div class="wl"><span class="num">1</span><span class="pen">position vector: origin → point</span></div>', 'from the origin', ''),
  (1, 'pen', '<div class="wl"><span class="num">2</span><span class="pen">a = i + 2j, b = 4i + 6j</span></div>', 'Say A', ''),
  (2, 'pen', '<div class="wl"><span class="num">3</span><span class="pen">AB = b − a = <span class="hlwrap"><span class="hlbar"></span>3i + 4j</span></span></div>', 'b minus a', ''),
  (3, 'pen', '<div class="wl"><span class="num">4</span><span class="pen">distance AB = 5</span></div>', 'is five', ''),]))
SCENES.append(dict(padtop=50, beats=['Back to the plane. A bearing is measured from north, so east is two hundred times sine sixty.', "That's about one hundred and seventy three point two kilometres.", 'North is two hundred times cos sixty, which is exactly one hundred.', 'So the position is one hundred and seventy three point two i plus one hundred j.'],
  label='Back to the hook', els=[
  (0, 'up', '<svg width="440" height="300" viewBox="0 0 440 300"><line x1="60" y1="250" x2="320" y2="250" stroke="#1F3A7A" stroke-width="6"/><path d="M320 250 L300 241 L300 259 Z" fill="#1F3A7A"/><line x1="320" y1="250" x2="320" y2="100" stroke="#1F3A7A" stroke-width="6"/><path d="M320 100 L311 120 L329 120 Z" fill="#1F3A7A"/><line x1="60" y1="250" x2="320" y2="100" stroke="#7A1F3D" stroke-width="6"/><path d="M320 100 L298 102 L307 118 Z" fill="#7A1F3D"/><text x="190" y="290" text-anchor="middle" font-size="32" font-weight="700" fill="#1F3A7A">173.2 E</text><text x="385" y="185" text-anchor="middle" font-size="32" font-weight="700" fill="#1F3A7A">100 N</text><text x="150" y="150" text-anchor="middle" font-size="32" font-weight="700" fill="#1F3A7A">200 km</text></svg>', None, ''),
  (1, 'pen', '<div class="wl"><span class="num">1</span><span class="pen">east = 200 sin 60° ≈ <span class="hlwrap"><span class="hlbar"></span>173.2</span></span></div>', 'seventy three point two', ''),
  (2, 'pen', '<div class="wl"><span class="num">2</span><span class="pen">north = 200 cos 60° = 100</span></div>', 'cos sixty', ''),
  (3, 'stamp', '<div class="answer"><span class="hlwrap"><span class="hlbar"></span>173.2i + 100j</span></div>', 'So the position', ''),]))
SCENES.append(dict(padtop=60, beats=['Components make vector arithmetic easy. Take a as two i plus five j, and b as four i minus j.', 'To add, add the i parts and add the j parts. You get six i plus four j.', 'For two a minus b, double a first, then subtract. The i parts cancel, leaving eleven j.'],
  label='Arithmetic in components', els=[
  (0, 'up', '<div class="mono">a = 2i + 5j, b = 4i − j</div>', None, ''),
  (1, 'pen', '<div class="wl"><span class="num">1</span><span class="pen">a + b = 6i + 4j</span></div>', 'You get six', ''),
  (2, 'pen', '<div class="wl"><span class="num">2</span><span class="pen">2a = 4i + 10j</span></div>', 'double a', ''),
  (2, 'pen', '<div class="wl"><span class="num">3</span><span class="pen">2a − b = <span class="hlwrap"><span class="hlbar"></span>11j</span></span></div>', 'leaving eleven', ''),]))
SCENES.append(dict(padtop=110, beats=['Now, the mistakes that cost marks.', 'Mistake one. Subtracting the wrong way round.', 'The vector from A to B is the end take the start.', 'Mistake two. Adding the components to get the length.', 'Use Pythagoras. The length is five, not seven.'],
  label='Mistakes that cost marks', layout="mistakes", els=[
  (0, 'up', '<div class="mid mr">Mistakes that cost marks</div>', None, ''),
  (1, 'up', '<div class="mono gap">Mistake 1 · direction</div>', None, ''),
  (1, 'pen', '<div class="mrow"><div class="wrong">' + CROSS + '<span class="pen"><span class="strike">AB = a − b<i></i></span></span></div></div>', 'wrong way round', ''),
  (2, 'pen', '<div class="mrow"><div class="right">' + TICK + '<span class="pen">AB = b − a: end take start</span></div></div>', 'end take the start', ''),
  (3, 'up', '<div class="mono gap">Mistake 2 · magnitude</div>', None, ''),
  (3, 'pen', '<div class="mrow"><div class="wrong">' + CROSS + '<span class="pen"><span class="strike">|3i + 4j| = 3 + 4<i></i></span></span></div></div>', 'Adding the components', ''),
  (4, 'pen', '<div class="mrow"><div class="right">' + TICK + '<span class="pen">√(3² + 4²) = 5</span></div></div>', 'Use Pythagoras', ''),]))
SCENES.append(dict(padtop=40, beats=["Here's an exam style question. P is negative one, three, and Q is five, negative five. Part a. Find the vector P Q and the distance. Part b. Find a unit vector in the direction of P Q.", 'Pause the video and have a go first.', 'Welcome back. End take start: five minus negative one is six, and negative five minus three is negative eight.', 'The magnitude of six i minus eight j is ten.', 'Divide by ten: the unit vector is zero point six i minus zero point eight j.'],
  label='Exam-style question', pause=1, els=[
  (0, 'up', '<div class="qbox"><span class="tag small">Exam-style</span><span class="qtext">P(−1, 3), Q(5, −5). (a) PQ and distance? (b) Unit vector along PQ?</span></div>', None, ''),
  (2, 'pen', '<div class="wl s"><span class="num">1</span><span class="pen">PQ = 6i − 8j</span></div>', 'End take start', ''),
  (3, 'pen', '<div class="wl s"><span class="num">2</span><span class="pen">(a) |PQ| = √(36 + 64) = <span class="hlwrap"><span class="hlbar"></span>10</span></span></div>', 'is ten', ''),
  (4, 'pen', '<div class="wl s"><span class="num">3</span><span class="pen">(b) <span class="hlwrap"><span class="hlbar"></span>0.6i − 0.8j</span></span></div>', 'unit vector is', ''),]))
SCENES.append(dict(padtop=150, beats=['So, three things. Split a vector into i and j components. Magnitude is Pythagoras. And from A to B is b minus a.', 'Next up is the scalar, or dot, product.', 'And if you want more practice questions like these, the Show Your Working study guide for your course is linked below. See you in the next one.'],
  label='Summary', layout="center", els=[
  (0, 'up', '<div class="srow"><span class="eq ">i, j</span><span class="sm">split into components</span></div>', 'i and j components', ''),
  (0, 'up', '<div class="srow"><span class="eq pn">|a|</span><span class="sm">Pythagoras</span></div>', 'is Pythagoras', ''),
  (0, 'up', '<div class="srow"><span class="eq mr">b − a</span><span class="sm">from A to B</span></div>', 'b minus a', ''),
  (1, 'stamp', '<div class="tag gap">Next up: Dot product →</div>', None, ''),]))
YT = dict(title='Vector Components, Unit Vectors and Position Vectors',
    hook='Vector components in 2D: i and j form, column vectors, magnitude, unit vectors, position vectors and the vector between two points.',
    chapters=['200 km on 060', 'Unit vectors i and j', 'Magnitude and unit vectors', 'Position vectors', 'Back to the hook', 'Arithmetic in components', 'Common mistakes that cost marks', 'Exam-style question', 'Summary'],
    covered=['i-j component form', 'Magnitude', 'Unit vectors', 'Position vectors'],
    assumes='Pythagoras, bearings and basic trigonometry',
    problems=[(0, 'A plane flies 200 km on a bearing of 060. How far east?'), (7, 'Find a unit vector from P(-1,3) to Q(5,-5).')],
    tags=['vector components', 'unit vectors', 'position vectors', 'i j form', 'specialist maths', 'column vectors', 'magnitude of a vector'],
    hashtags=['maths', 'specialistmaths', 'vectors'])
THUMB = dict(title_a='VECTOR ', title_b='PARTS', pen='200 km, 060°', head='HOW FAR <span class="hlwrap">EAST<b></b></span>', stamp_big='173', stamp_small='km east')
SHORTS = [dict(title='How far east is 200 km on 060°? #maths', scenes=[0, 3, 4], caption_hook='Split it into components.')]
