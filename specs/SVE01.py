"""Introduction to vectors in 2D (SVE01)."""
from lib import TICK, CROSS, hl, strike, frac, num, table, plot

ID = "SVE01"
TITLE = "Introduction to vectors in 2D"
FOOTER = "Vectors"
def L(n, t, c="wl"): return '<div class="%s">' % c + num(n) + '<span class="pen">' + t + '</span></div>'
def P(t, c="pen huge"): return '<div class="%s">%s</div>' % (c, t)
def mono(t): return '<div class="mono">%s</div>' % t
def bad(t): return '<div class="mrow"><div class="wrong">' + CROSS + '<span class="pen">' + strike(t) + '</span></div></div>'
def good(t): return '<div class="mrow"><div class="right">' + TICK + '<span class="pen">' + t + '</span></div></div>'
def srow(a, b, c=""): return '<div class="srow"><span class="eq %s">%s</span><span class="sm">%s</span></div>' % (c, a, b)
SIGN = "And if you want more practice questions like these, the Show Your Working study guide for your course is linked below. See you in the next one."

SCENES = []
SCENES.append(dict(padtop=90, beats=['Walk three kilometres east, then four kilometres north.', "So you're seven kilometres from where you started?", "No, you're five. By the end of this video you'll add, subtract and scale vectors, and know why direction changes the answer."],
  label='The hook', layout="center", els=[
  (0, 'up', '<div class="mono">Specialist · vectors</div>', None, ''),
  (0, 'pen', '<div class="pen big">3 km east, then 4 km north</div>', 'three kilometres east', ''),
  (1, 'pen', '<div class="pen huge"><span class="strike">7 km<i></i></span></div>', 'seven kilometres', ''),
  (2, 'stamp', '<div class="tag">5 km away.</div>', "you're five", ''),]))
SCENES.append(dict(padtop=50, beats=['A scalar has size only. Distance, speed, mass and time are scalars.', 'A vector has size and direction. Displacement, velocity and force are vectors.', 'We write a vector with a squiggle underneath, or in bold in print. An arrow over two letters means from one point to another.', 'Its length is called the magnitude, written with bars. The two walks give a resultant of magnitude five.'],
  label='Vectors and scalars', els=[
  (0, 'pen', '<div class="wl"><span class="num">1</span><span class="pen">scalar: size only (distance, speed)</span></div>', 'scalar has size', ''),
  (1, 'pen', '<div class="wl"><span class="num">2</span><span class="pen">vector: size and direction (velocity)</span></div>', 'vector has size', ''),
  (2, 'pen', '<div class="wl"><span class="num">3</span><span class="pen">written <b>a</b> or <span style="text-decoration:underline wavy;text-underline-offset:8px">a</span> · A to B: <span style="position:relative">AB<span style="position:absolute;left:0;right:0;top:-.55em;text-align:center;font-size:.7em">→</span></span></span></div>', 'We write', ''),
  (3, 'pen', '<div class="wl"><span class="num">4</span><span class="pen">magnitude: |a|</span></div>', 'magnitude', ''),
  (3, 'up', '<svg width="440" height="330" viewBox="0 0 440 330"><line x1="60" y1="280" x2="248" y2="280" stroke="#1F3A7A" stroke-width="6"/><path d="M248 280 L228 271 L228 289 Z" fill="#1F3A7A"/><line x1="248" y1="280" x2="248" y2="30" stroke="#1F3A7A" stroke-width="6"/><path d="M248 30 L239 50 L257 50 Z" fill="#1F3A7A"/><line x1="60" y1="280" x2="248" y2="30" stroke="#7A1F3D" stroke-width="6"/><path d="M248 30 L229 41 L243 51 Z" fill="#7A1F3D"/><text x="154" y="318" text-anchor="middle" font-size="32" font-weight="700" fill="#1F3A7A">3 km E</text><text x="328" y="165" text-anchor="middle" font-size="32" font-weight="700" fill="#1F3A7A">4 km N</text><text x="105" y="140" text-anchor="middle" font-size="32" font-weight="700" fill="#1F3A7A">5 km</text></svg>', 'The two walks', ''),]))
SCENES.append(dict(padtop=60, beats=['To add vectors, join them head to tail. Start b where a finishes.', 'The sum runs from the start of a to the end of b.', "The order doesn't matter: a plus b equals b plus a."],
  label='Adding vectors', els=[
  (0, 'up', '<div class="mono">Head to tail</div>', None, ''),
  (1, 'up', '<svg width="520" height="230" viewBox="0 0 520 230"><line x1="40" y1="190" x2="220" y2="60" stroke="#1F3A7A" stroke-width="6"/><path d="M220 60 L198 64 L209 79 Z" fill="#1F3A7A"/><line x1="220" y1="60" x2="460" y2="150" stroke="#1F3A7A" stroke-width="6"/><path d="M460 150 L444 135 L438 151 Z" fill="#1F3A7A"/><line x1="40" y1="190" x2="460" y2="150" stroke="#7A1F3D" stroke-width="6"/><path d="M460 150 L439 143 L441 161 Z" fill="#7A1F3D"/><text x="100" y="110" text-anchor="middle" font-size="32" font-weight="700" fill="#1F3A7A">a</text><text x="350" y="80" text-anchor="middle" font-size="32" font-weight="700" fill="#1F3A7A">b</text><text x="260" y="215" text-anchor="middle" font-size="32" font-weight="700" fill="#1F3A7A">a + b</text></svg>', 'The sum runs', ''),
  (1, 'pen', '<div class="wl"><span class="num">1</span><span class="pen">a + b: start of a to end of b</span></div>', 'The sum runs', ''),
  (2, 'pen', '<div class="wl"><span class="num">2</span><span class="pen">a + b = b + a</span></div>', "order doesn't", ''),]))
SCENES.append(dict(padtop=70, beats=['Multiplying a vector by a number stretches it.', 'Two a is twice as long, in the same direction.', 'Negative a has the same length, but points the opposite way.', 'So subtracting is just adding the negative: a minus b equals a plus negative b.'],
  label='Scalar multiples', els=[
  (0, 'up', '<div class="mono">Scalar multiples</div>', None, ''),
  (1, 'up', '<svg width="520" height="200" viewBox="0 0 520 200"><line x1="30" y1="60" x2="160" y2="60" stroke="#1F3A7A" stroke-width="6"/><path d="M160 60 L140 51 L140 69 Z" fill="#1F3A7A"/><line x1="220" y1="60" x2="480" y2="60" stroke="#1F3A7A" stroke-width="6"/><path d="M480 60 L460 51 L460 69 Z" fill="#1F3A7A"/><line x1="250" y1="150" x2="120" y2="150" stroke="#7A1F3D" stroke-width="6"/><path d="M120 150 L140 159 L140 141 Z" fill="#7A1F3D"/><text x="95" y="40" text-anchor="middle" font-size="32" font-weight="700" fill="#1F3A7A">a</text><text x="350" y="40" text-anchor="middle" font-size="32" font-weight="700" fill="#1F3A7A">2a</text><text x="185" y="190" text-anchor="middle" font-size="32" font-weight="700" fill="#1F3A7A">−a</text></svg>', 'Two a', ''),
  (1, 'pen', '<div class="wl"><span class="num">1</span><span class="pen">2a: twice as long, same way</span></div>', 'twice as long', ''),
  (2, 'pen', '<div class="wl"><span class="num">2</span><span class="pen">−a: same length, opposite way</span></div>', 'Negative a', ''),
  (3, 'pen', '<div class="wl"><span class="num">3</span><span class="pen">a − b = a + (−b)</span></div>', 'subtracting', ''),]))
SCENES.append(dict(padtop=40, beats=['Back to the walk. East and north are at right angles, so use Pythagoras.', 'The square root of three squared plus four squared is five kilometres.', 'For direction, measure from north. Tan theta is three over four, so theta is about thirty six point nine degrees.', 'So the displacement is five kilometres, on a bearing of about zero three seven.'],
  label='Back to the hook', els=[
  (0, 'up', '<svg width="440" height="330" viewBox="0 0 440 330"><line x1="60" y1="280" x2="248" y2="280" stroke="#1F3A7A" stroke-width="6"/><path d="M248 280 L228 271 L228 289 Z" fill="#1F3A7A"/><line x1="248" y1="280" x2="248" y2="30" stroke="#1F3A7A" stroke-width="6"/><path d="M248 30 L239 50 L257 50 Z" fill="#1F3A7A"/><line x1="60" y1="280" x2="248" y2="30" stroke="#7A1F3D" stroke-width="6"/><path d="M248 30 L229 41 L243 51 Z" fill="#7A1F3D"/><text x="154" y="318" text-anchor="middle" font-size="32" font-weight="700" fill="#1F3A7A">3 km E</text><text x="328" y="165" text-anchor="middle" font-size="32" font-weight="700" fill="#1F3A7A">4 km N</text><text x="105" y="140" text-anchor="middle" font-size="32" font-weight="700" fill="#1F3A7A">5 km</text><line x1="60" y1="280" x2="60" y2="185" stroke="#1F3A7A" stroke-width="3" stroke-dasharray="8 8"/><path d="M60 220 A60 60 0 0 1 96 232" fill="none" stroke="#7A1F3D" stroke-width="4"/><text x="82" y="208" text-anchor="middle" font-size="32" font-weight="700" fill="#7A1F3D">θ</text><text x="60" y="175" text-anchor="middle" font-size="28" font-weight="700" fill="#1F3A7A">N</text></svg>', None, ''),
  (1, 'pen', '<div class="wl"><span class="num">1</span><span class="pen">|d| = √(3² + 4²) = <span class="hlwrap"><span class="hlbar"></span>5 km</span></span></div>', 'square root', ''),
  (2, 'pen', '<div class="wl"><span class="num">2</span><span class="pen">tan θ = 3 ÷ 4 → θ ≈ 36.9°</span></div>', 'Tan theta', ''),
  (3, 'stamp', '<div class="answer"><span class="hlwrap"><span class="hlbar"></span>5 km on 037°</span></div>', 'zero three seven', ''),]))
SCENES.append(dict(padtop=60, beats=["A car drives at twenty metres per second east, then turns and drives at twenty north. What's the change in velocity?", "The speed hasn't changed, so is it zero? No.", 'Change is final minus initial: north minus east, which is north plus west.', 'Its magnitude is twenty root two, about twenty eight point three metres per second, towards the north west.'],
  label='Example: change in velocity', els=[
  (0, 'up', '<div class="mono">20 m/s east → 20 m/s north</div>', None, ''),
  (2, 'pen', '<div class="wl"><span class="num">1</span><span class="pen">Δv = final − initial</span></div>', 'final minus initial', ''),
  (2, 'pen', '<div class="wl"><span class="num">2</span><span class="pen">= 20 north + 20 west</span></div>', 'north plus west', ''),
  (3, 'pen', '<div class="wl"><span class="num">3</span><span class="pen">|Δv| = 20√2 ≈ <span class="hlwrap"><span class="hlbar"></span>28.3 m/s</span></span></div>', 'magnitude is', ''),
  (3, 'pen', '<div class="wl"><span class="num">4</span><span class="pen">direction: north-west</span></div>', 'north west', ''),]))
SCENES.append(dict(padtop=110, beats=['Now, the mistakes that cost marks.', 'Mistake one. Adding the magnitudes.', 'That only works when both vectors point the same way.', 'Mistake two. Subtracting in the wrong order.', 'A change is always final minus initial.'],
  label='Mistakes that cost marks', layout="mistakes", els=[
  (0, 'up', '<div class="mid mr">Mistakes that cost marks</div>', None, ''),
  (1, 'up', '<div class="mono gap">Mistake 1 · lengths</div>', None, ''),
  (1, 'pen', '<div class="mrow"><div class="wrong">' + CROSS + '<span class="pen"><span class="strike">|a + b| = |a| + |b|<i></i></span></span></div></div>', 'Adding the magnitudes', ''),
  (2, 'pen', '<div class="mrow"><div class="right">' + TICK + '<span class="pen">only if a and b point the same way</span></div></div>', 'same way', ''),
  (3, 'up', '<div class="mono gap">Mistake 2 · subtraction</div>', None, ''),
  (3, 'pen', '<div class="mrow"><div class="wrong">' + CROSS + '<span class="pen"><span class="strike">change = initial − final<i></i></span></span></div></div>', 'wrong order', ''),
  (4, 'pen', '<div class="mrow"><div class="right">' + TICK + '<span class="pen">change = final − initial</span></div></div>', 'always final', ''),]))
SCENES.append(dict(padtop=40, beats=["Here's an exam style question. A force of twelve newtons east and a force of five newtons north act on an object. Part a. Find the resultant. Part b. What third force would keep it in balance?", 'Pause the video and have a go first.', 'Welcome back. The forces are at right angles, so the magnitude is the square root of twelve squared plus five squared, which is thirteen newtons.', 'Tan theta from north is twelve over five, so the bearing is about zero six seven.', 'To balance it, apply the negative: thirteen newtons on a bearing of about two four seven.'],
  label='Exam-style question', pause=1, els=[
  (0, 'up', '<div class="qbox"><span class="tag small">Exam-style</span><span class="qtext">12 N east and 5 N north. (a) Resultant? (b) Third force for balance?</span></div>', None, ''),
  (2, 'pen', '<div class="wl s"><span class="num">1</span><span class="pen">|R| = √(12² + 5²) = 13 N</span></div>', 'magnitude is', ''),
  (3, 'pen', '<div class="wl s"><span class="num">2</span><span class="pen">tan θ = 12 ÷ 5 → θ ≈ 67.4°</span></div>', 'Tan theta', ''),
  (3, 'pen', '<div class="wl s"><span class="num">3</span><span class="pen">(a) <span class="hlwrap"><span class="hlbar"></span>13 N on 067°</span></span></div>', 'bearing is', ''),
  (4, 'pen', '<div class="wl s"><span class="num">4</span><span class="pen">(b) −R: <span class="hlwrap"><span class="hlbar"></span>13 N on 247°</span></span></div>', 'To balance', ''),]))
SCENES.append(dict(padtop=150, beats=['So, three things. A vector has magnitude and direction. Add them head to tail. And a change, or a difference, is adding the negative.', 'Next up is vector components and unit vectors.', 'And if you want more practice questions like these, the Show Your Working study guide for your course is linked below. See you in the next one.'],
  label='Summary', layout="center", els=[
  (0, 'up', '<div class="srow"><span class="eq "><b>a</b></span><span class="sm">size, plus a direction</span></div>', 'magnitude and direction', ''),
  (0, 'up', '<div class="srow"><span class="eq pn">a + b</span><span class="sm">head to tail</span></div>', 'head to tail', ''),
  (0, 'up', '<div class="srow"><span class="eq mr">a − b</span><span class="sm">add the negative</span></div>', 'adding the negative', ''),
  (1, 'stamp', '<div class="tag gap">Next up: Components →</div>', None, ''),]))
YT = dict(title='Vectors in 2D: Adding, Subtracting and Scaling',
    hook='Introduction to vectors: vectors vs scalars, magnitude and direction, adding head to tail, subtracting and scalar multiples.',
    chapters=['3 km east then 4 km north', 'Vectors and scalars', 'Adding vectors', 'Scalar multiples', 'Back to the hook', 'Change in velocity', 'Common mistakes that cost marks', 'Exam-style question', 'Summary'],
    covered=['Vectors and scalars', 'Magnitude and direction', 'Adding and subtracting', 'Scalar multiples'],
    assumes='Pythagoras and bearings',
    problems=[(0, '3 km east then 4 km north. How far from the start?'), (7, 'Find the resultant of 12 N east and 5 N north.')],
    tags=['vectors introduction', 'adding vectors', 'magnitude and direction', 'scalar multiples', 'specialist maths', 'vectors 2d', 'extension maths vectors'],
    hashtags=['maths', 'specialistmaths', 'vectors'])
THUMB = dict(title_a='VECTORS ', title_b='BASICS', pen='3 E + 4 N = ?', head='NOT <span class="hlwrap">7 KM<b></b></span>', stamp_big='5 km', stamp_small='on 037°')
SHORTS = [dict(title="3 km + 4 km isn't 7 km #maths", scenes=[0, 1, 4], caption_hook='Direction matters.')]
