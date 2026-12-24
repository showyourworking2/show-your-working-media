"""Vectors in context: forces and relative velocity (SVE06)."""
from lib import TICK, CROSS, hl, strike, frac, num, table, plot

ID = "SVE06"
TITLE = "Vectors in context: forces and relative velocity"
FOOTER = "Vectors"
def L(n, t, c="wl"): return '<div class="%s">' % c + num(n) + '<span class="pen">' + t + '</span></div>'
def P(t, c="pen huge"): return '<div class="%s">%s</div>' % (c, t)
def mono(t): return '<div class="mono">%s</div>' % t
def bad(t): return '<div class="mrow"><div class="wrong">' + CROSS + '<span class="pen">' + strike(t) + '</span></div></div>'
def good(t): return '<div class="mrow"><div class="right">' + TICK + '<span class="pen">' + t + '</span></div></div>'
def srow(a, b, c=""): return '<div class="srow"><span class="eq %s">%s</span><span class="sm">%s</span></div>' % (c, a, b)
SIGN = "And if you want more practice questions like these, the Show Your Working study guide for your course is linked below. See you in the next one."

SCENES = []
SCENES.append(dict(padtop=90, beats=['A boat points straight across a river and drives at four metres per second. The current flows at three.', 'So it goes straight across at four metres per second, right?', "No. It moves at five, and lands well downstream. By the end of this video you'll solve river, wind and force problems with vectors."],
  label='The hook', layout="center", els=[
  (0, 'up', '<div class="mono">Specialist · vectors</div>', None, ''),
  (0, 'pen', '<div class="pen big">boat 4 m/s, current 3 m/s</div>', 'points straight across', ''),
  (1, 'pen', '<div class="pen huge"><span class="strike">straight across<i></i></span></div>', 'So it goes', ''),
  (2, 'stamp', '<div class="tag">5 m/s, downstream.</div>', 'moves at five', ''),]))
SCENES.append(dict(padtop=50, beats=["The boat's velocity over the ground is its velocity through the water, plus the velocity of the water.", 'Add them head to tail, just like any vectors.', 'The same idea works for a plane: airspeed plus wind gives ground velocity.'],
  label='Velocities add', els=[
  (0, 'pen', '<div class="wl"><span class="num">1</span><span class="pen">ground = through water + current</span></div>', 'over the ground', ''),
  (1, 'pen', '<div class="wl"><span class="num">2</span><span class="pen">add head to tail</span></div>', 'head to tail', ''),
  (2, 'pen', '<div class="wl"><span class="num">3</span><span class="pen">plane: ground = air + wind</span></div>', 'a plane', ''),]))
SCENES.append(dict(padtop=40, beats=['The river is one hundred metres wide. Only the across part gets you to the other side.', 'So the time is one hundred divided by four, which is twenty five seconds.', 'In that time the current carries you three times twenty five, seventy five metres downstream.', 'Your actual speed is the magnitude: five metres per second.'],
  label='Back to the hook', els=[
  (0, 'up', '<svg width="460" height="330" viewBox="0 0 460 330"><line x1="80" y1="280" x2="80" y2="60" stroke="#1F3A7A" stroke-width="6"/><path d="M80 60 L71 80 L89 80 Z" fill="#1F3A7A"/><line x1="80" y1="60" x2="245" y2="60" stroke="#1F3A7A" stroke-width="6"/><path d="M245 60 L225 51 L225 69 Z" fill="#1F3A7A"/><line x1="80" y1="280" x2="245" y2="60" stroke="#7A1F3D" stroke-width="6"/><path d="M245 60 L226 71 L240 81 Z" fill="#7A1F3D"/><text x="40" y="175" text-anchor="middle" font-size="32" font-weight="700" fill="#1F3A7A">4</text><text x="165" y="42" text-anchor="middle" font-size="32" font-weight="700" fill="#1F3A7A">3</text><text x="195" y="185" text-anchor="middle" font-size="32" font-weight="700" fill="#1F3A7A">5</text></svg>', None, ''),
  (1, 'pen', '<div class="wl"><span class="num">1</span><span class="pen">time = 100 ÷ 4 = <span class="hlwrap"><span class="hlbar"></span>25 s</span></span></div>', 'the time is', ''),
  (2, 'pen', '<div class="wl"><span class="num">2</span><span class="pen">drift = 3 × 25 = <span class="hlwrap"><span class="hlbar"></span>75 m</span></span></div>', 'carries you', ''),
  (3, 'pen', '<div class="wl"><span class="num">3</span><span class="pen">speed = √(3² + 4²) = 5 m/s</span></div>', 'actual speed', ''),]))
SCENES.append(dict(padtop=60, beats=['To land directly opposite, point upstream so your velocity cancels the current.', 'You need four sine theta to equal three, so theta is about forty eight point six degrees from straight across.', 'Now your speed across is only root seven, and the trip takes about thirty seven point eight seconds.'],
  label='Aiming upstream', els=[
  (0, 'pen', '<div class="wl"><span class="num">1</span><span class="pen">upstream part cancels the current</span></div>', 'cancels the current', ''),
  (1, 'pen', '<div class="wl"><span class="num">2</span><span class="pen">4 sin θ = 3 → θ ≈ <span class="hlwrap"><span class="hlbar"></span>48.6°</span></span></div>', 'four sine theta', ''),
  (2, 'pen', '<div class="wl"><span class="num">3</span><span class="pen">across: √(4² − 3²) = √7 m/s</span></div>', 'root seven', ''),
  (2, 'pen', '<div class="wl"><span class="num">4</span><span class="pen">time = 100 ÷ √7 ≈ 37.8 s</span></div>', 'the trip takes', ''),]))
SCENES.append(dict(padtop=60, beats=["The velocity of A relative to B is what B sees. It's the velocity of A minus the velocity of B.", 'Say car A goes east at sixty, and car B goes north at eighty.', 'Then A relative to B is sixty i minus eighty j, with a magnitude of one hundred.'],
  label='Relative velocity', els=[
  (0, 'pen', '<div class="wl"><span class="num">1</span><span class="pen">v of A relative to B = vA − vB</span></div>', 'minus the velocity', ''),
  (1, 'pen', '<div class="wl"><span class="num">2</span><span class="pen">vA = 60i, vB = 80j</span></div>', 'Say car A', ''),
  (2, 'pen', '<div class="wl"><span class="num">3</span><span class="pen">vA − vB = 60i − 80j</span></div>', 'sixty i minus', ''),
  (2, 'pen', '<div class="wl"><span class="num">4</span><span class="pen">speed = <span class="hlwrap"><span class="hlbar"></span>100 km/h</span></span></div>', 'magnitude of', ''),]))
SCENES.append(dict(padtop=60, beats=['If an object stays still, the forces on it add to zero.', 'A hundred newton sign hangs from two cables, each at forty five degrees to the horizontal.', 'The upward parts must hold the weight: two T sine forty five equals one hundred.', 'So each tension is about seventy point seven newtons.'],
  label='Forces in balance', els=[
  (0, 'pen', '<div class="wl"><span class="num">1</span><span class="pen">at rest: forces add to zero</span></div>', 'add to zero', ''),
  (1, 'pen', '<div class="wl"><span class="num">2</span><span class="pen">100 N sign, two cables at 45°</span></div>', 'hundred newton sign', ''),
  (2, 'pen', '<div class="wl"><span class="num">3</span><span class="pen">2T sin 45° = 100</span></div>', 'upward parts', ''),
  (3, 'pen', '<div class="wl"><span class="num">4</span><span class="pen">T ≈ <span class="hlwrap"><span class="hlbar"></span>70.7 N</span></span></div>', 'each tension', ''),]))
SCENES.append(dict(padtop=110, beats=['Now, the mistakes that cost marks.', 'Mistake one. Adding the speeds as plain numbers.', 'These velocities are at right angles, so use Pythagoras.', 'Mistake two. Subtracting the wrong way round.', 'A relative to B is A minus B.'],
  label='Mistakes that cost marks', layout="mistakes", els=[
  (0, 'up', '<div class="mid mr">Mistakes that cost marks</div>', None, ''),
  (1, 'up', '<div class="mono gap">Mistake 1 · adding speeds</div>', None, ''),
  (1, 'pen', '<div class="mrow"><div class="wrong">' + CROSS + '<span class="pen"><span class="strike">speed = 4 + 3 = 7<i></i></span></span></div></div>', 'plain numbers', ''),
  (2, 'pen', '<div class="mrow"><div class="right">' + TICK + '<span class="pen">√(4² + 3²) = 5</span></div></div>', 'use Pythagoras', ''),
  (3, 'up', '<div class="mono gap">Mistake 2 · the order</div>', None, ''),
  (3, 'pen', '<div class="mrow"><div class="wrong">' + CROSS + '<span class="pen"><span class="strike">A relative to B = vB − vA<i></i></span></span></div></div>', 'wrong way round', ''),
  (4, 'pen', '<div class="mrow"><div class="right">' + TICK + '<span class="pen">vA − vB</span></div></div>', 'A minus B', ''),]))
SCENES.append(dict(padtop=40, beats=["Here's an exam style question. A plane heads north with an airspeed of two hundred kilometres per hour. A wind of fifty blows towards the east. Part a. Find the ground speed. Part b. Find the bearing it travels on.", 'Pause the video and have a go first.', 'Welcome back. The velocity is fifty i plus two hundred j.', 'Its magnitude is about two hundred and six kilometres per hour.', 'Tan theta from north is fifty over two hundred, so the bearing is about zero one four.'],
  label='Exam-style question', pause=1, els=[
  (0, 'up', '<div class="qbox"><span class="tag small">Exam-style</span><span class="qtext">Air velocity 200 km/h north, wind 50 km/h east. (a) Ground speed? (b) Bearing?</span></div>', None, ''),
  (2, 'pen', '<div class="wl s"><span class="num">1</span><span class="pen">v = 50i + 200j</span></div>', 'velocity is', ''),
  (3, 'pen', '<div class="wl s"><span class="num">2</span><span class="pen">(a) √(50² + 200²) ≈ <span class="hlwrap"><span class="hlbar"></span>206 km/h</span></span></div>', 'magnitude is', ''),
  (4, 'pen', '<div class="wl s"><span class="num">3</span><span class="pen">tan θ = 50 ÷ 200</span></div>', 'Tan theta', ''),
  (4, 'pen', '<div class="wl s"><span class="num">4</span><span class="pen">(b) bearing <span class="hlwrap"><span class="hlbar"></span>014°</span></span></div>', 'bearing is', ''),]))
SCENES.append(dict(padtop=150, beats=['So, three things. Velocities add as vectors. Relative velocity is a subtraction. And forces in balance add to zero.', 'Next up is vectors in three dimensions.', 'And if you want more practice questions like these, the Show Your Working study guide for your course is linked below. See you in the next one.'],
  label='Summary', layout="center", els=[
  (0, 'up', '<div class="srow"><span class="eq ">v + c</span><span class="sm">velocities add</span></div>', 'add as vectors', ''),
  (0, 'up', '<div class="srow"><span class="eq pn">vA − vB</span><span class="sm">relative velocity</span></div>', 'is a subtraction', ''),
  (0, 'up', '<div class="srow"><span class="eq mr">ΣF = 0</span><span class="sm">in balance</span></div>', 'add to zero', ''),
  (1, 'stamp', '<div class="tag gap">Next up: Vectors in 3D →</div>', None, ''),]))
YT = dict(title='Vectors in Context: Rivers, Wind and Forces',
    hook='Applying vectors: resultant velocity, boats crossing rivers, planes in wind, relative velocity and forces in equilibrium.',
    chapters=['The river boat', 'Velocities add', 'Back to the hook', 'Aiming upstream', 'Relative velocity', 'Forces in balance', 'Common mistakes that cost marks', 'Exam-style question', 'Summary'],
    covered=['Resultant velocity', 'River and wind problems', 'Relative velocity', 'Equilibrium of forces'],
    assumes='Vector components, Pythagoras and trigonometry',
    problems=[(0, 'A boat at 4 m/s crosses a 3 m/s current. Where does it land?'), (7, 'Find the ground speed and bearing of a plane in a crosswind.')],
    tags=['relative velocity', 'river boat problem', 'vectors forces', 'equilibrium', 'plane wind problem', 'specialist maths', 'vector applications'],
    hashtags=['maths', 'specialistmaths', 'vectors'])
THUMB = dict(title_a='RIVER ', title_b='CROSSING', pen='4 m/s + 3 m/s', head='NOT <span class="hlwrap">7 M/S<b></b></span>', stamp_big='5 m/s', stamp_small='downstream')
SHORTS = [dict(title="4 m/s plus 3 m/s isn't 7 #maths", scenes=[0, 2, 3], caption_hook='The river pushes back.')]
