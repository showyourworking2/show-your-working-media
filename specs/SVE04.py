"""Vector projections (SVE04)."""
from lib import TICK, CROSS, hl, strike, frac, num, table, plot

ID = "SVE04"
TITLE = "Vector projections"
FOOTER = "Vectors"
def L(n, t, c="wl"): return '<div class="%s">' % c + num(n) + '<span class="pen">' + t + '</span></div>'
def P(t, c="pen huge"): return '<div class="%s">%s</div>' % (c, t)
def mono(t): return '<div class="mono">%s</div>' % t
def bad(t): return '<div class="mrow"><div class="wrong">' + CROSS + '<span class="pen">' + strike(t) + '</span></div></div>'
def good(t): return '<div class="mrow"><div class="right">' + TICK + '<span class="pen">' + t + '</span></div></div>'
def srow(a, b, c=""): return '<div class="srow"><span class="eq %s">%s</span><span class="sm">%s</span></div>' % (c, a, b)
SIGN = "And if you want more practice questions like these, the Show Your Working study guide for your course is linked below. See you in the next one."

SCENES = []
SCENES.append(dict(padtop=90, beats=['You pull a sled with a force of one hundred newtons, on a rope at thirty degrees to the ground.', 'So a hundred newtons is dragging it forward, right?', "No. Only about eighty seven are. By the end of this video you'll split any vector along, and across, any direction."],
  label='The hook', layout="center", els=[
  (0, 'up', '<div class="mono">Specialist · vectors</div>', None, ''),
  (0, 'pen', '<div class="pen big">100 N at 30°: how much pulls forward?</div>', 'one hundred newtons', ''),
  (1, 'pen', '<div class="pen huge"><span class="strike">100 N forward<i></i></span></div>', 'a hundred newtons', ''),
  (2, 'stamp', '<div class="tag">86.6 N forward.</div>', 'eighty seven', ''),]))
SCENES.append(dict(padtop=50, beats=['Think of the shadow that a casts on b.', 'Its signed length is called the scalar resolute of a onto b.', "It's vector a, dot the unit vector in the direction of b. If it's negative, the shadow points backwards."],
  label='The scalar resolute', els=[
  (0, 'up', '<svg width="460" height="300" viewBox="0 0 460 300"><line x1="60" y1="250" x2="360" y2="150" stroke="#1F3A7A" stroke-width="6"/><path d="M360 150 L338 148 L344 165 Z" fill="#1F3A7A"/><line x1="60" y1="250" x2="195" y2="205" stroke="#C08A00" stroke-width="12"/><line x1="60" y1="250" x2="150" y2="70" stroke="#7A1F3D" stroke-width="6"/><path d="M150 70 L133 84 L149 92 Z" fill="#7A1F3D"/><line x1="150" y1="70" x2="195" y2="205" stroke="#1F3A7A" stroke-width="4" stroke-dasharray="12 10"/><text x="75" y="140" text-anchor="middle" font-size="32" font-weight="700" fill="#1F3A7A">a</text><text x="385" y="140" text-anchor="middle" font-size="32" font-weight="700" fill="#1F3A7A">b</text><text x="230" y="250" text-anchor="middle" font-size="32" font-weight="700" fill="#1F3A7A">shadow</text></svg>', None, ''),
  (1, 'pen', '<div class="wl"><span class="num">1</span><span class="pen">scalar resolute: signed length of shadow</span></div>', 'signed length', ''),
  (2, 'pen', '<div class="wl"><span class="num">2</span><span class="pen">= a · b̂</span></div>', 'unit vector', ''),
  (2, 'pen', '<div class="wl"><span class="num">3</span><span class="pen">negative: points against b</span></div>', 'backwards', ''),]))
SCENES.append(dict(padtop=60, beats=['The vector resolute is the shadow as a vector. Take that length and multiply by the unit vector along b.', 'A tidy version avoids square roots: a dot b, over b dot b, times b.'],
  label='The vector resolute', els=[
  (0, 'pen', '<div class="wl"><span class="num">1</span><span class="pen">vector resolute: the shadow itself</span></div>', 'as a vector', ''),
  (0, 'pen', '<div class="wl"><span class="num">2</span><span class="pen">= (a · b̂) b̂</span></div>', 'multiply by', ''),
  (1, 'pen', '<div class="wl"><span class="num">3</span><span class="pen">= (a·b ÷ b·b) b</span></div>', 'over b dot b', ''),]))
SCENES.append(dict(padtop=50, beats=['Split a, two i plus four j, along and across b, which is three i plus j.', 'a dot b is ten, and b dot b is ten. So the resolute is one times b.', "The perpendicular part is what's left: a minus that, which is negative i plus three j.", 'Check it. Its dot product with b is zero.'],
  label='Example: split a vector', els=[
  (0, 'up', '<div class="mono">a = 2i + 4j, b = 3i + j</div>', None, ''),
  (1, 'pen', '<div class="wl"><span class="num">1</span><span class="pen">a·b = 10, b·b = 10</span></div>', 'b dot b is ten', ''),
  (1, 'pen', '<div class="wl"><span class="num">2</span><span class="pen">parallel part: <span class="hlwrap"><span class="hlbar"></span>3i + j</span></span></div>', 'one times b', ''),
  (2, 'pen', '<div class="wl"><span class="num">3</span><span class="pen">perpendicular: a − (3i + j) = <span class="hlwrap"><span class="hlbar"></span>−i + 3j</span></span></div>', "what's left", ''),
  (3, 'pen', '<div class="wl"><span class="num">4</span><span class="pen">(−i + 3j)·(3i + j) = 0</span></div>', 'Check it', ''),]))
SCENES.append(dict(padtop=50, beats=['Back to the sled. Project the force onto the ground.', "That's one hundred times cos thirty, about eighty six point six newtons.", 'The other component, fifty newtons, lifts upward, at right angles to the ground.'],
  label='Back to the hook', els=[
  (0, 'up', '<svg width="460" height="280" viewBox="0 0 460 280"><line x1="60" y1="230" x2="320" y2="230" stroke="#1F3A7A" stroke-width="6"/><path d="M320 230 L300 221 L300 239 Z" fill="#1F3A7A"/><line x1="320" y1="230" x2="320" y2="80" stroke="#1F3A7A" stroke-width="6"/><path d="M320 80 L311 100 L329 100 Z" fill="#1F3A7A"/><line x1="60" y1="230" x2="320" y2="80" stroke="#7A1F3D" stroke-width="6"/><path d="M320 80 L298 82 L307 98 Z" fill="#7A1F3D"/><text x="190" y="270" text-anchor="middle" font-size="32" font-weight="700" fill="#1F3A7A">86.6 N</text><text x="385" y="165" text-anchor="middle" font-size="32" font-weight="700" fill="#1F3A7A">50 N</text><text x="150" y="130" text-anchor="middle" font-size="32" font-weight="700" fill="#1F3A7A">100 N</text></svg>', None, ''),
  (1, 'pen', '<div class="wl"><span class="num">1</span><span class="pen">forward: 100 cos 30° ≈ <span class="hlwrap"><span class="hlbar"></span>86.6 N</span></span></div>', 'cos thirty', ''),
  (2, 'pen', '<div class="wl"><span class="num">2</span><span class="pen">upward: 100 sin 30° = 50 N</span></div>', 'fifty newtons', ''),
  (2, 'stamp', '<div class="answer"><span class="hlwrap"><span class="hlbar"></span>86.6 N forward</span></div>', 'right angles', ''),]))
SCENES.append(dict(padtop=60, beats=['Projections also give shortest distances. How far is the point with coordinates two, four, from the line through the origin in the direction three i plus j?', 'The closest point is where the shadow lands, so the distance is the length of the perpendicular part.', "That's the magnitude of negative i plus three j: root ten, about three point one six."],
  label='Shortest distance', els=[
  (0, 'up', '<div class="mono">P(2, 4) to the line along 3i + j</div>', None, ''),
  (1, 'pen', '<div class="wl"><span class="num">1</span><span class="pen">closest point: foot of the shadow</span></div>', 'closest point', ''),
  (1, 'pen', '<div class="wl"><span class="num">2</span><span class="pen">distance = |perpendicular part|</span></div>', 'the distance is', ''),
  (2, 'pen', '<div class="wl"><span class="num">3</span><span class="pen">= √10 ≈ <span class="hlwrap"><span class="hlbar"></span>3.16</span></span></div>', 'root ten', ''),]))
SCENES.append(dict(padtop=110, beats=['Now, the mistakes that cost marks.', 'Mistake one. Dividing by the wrong magnitude.', 'Projecting onto b, everything you divide by comes from b.', 'Mistake two. Giving a number when a vector is asked for.', 'Multiply the length by the unit vector along b.'],
  label='Mistakes that cost marks', layout="mistakes", els=[
  (0, 'up', '<div class="mid mr">Mistakes that cost marks</div>', None, ''),
  (1, 'up', '<div class="mono gap">Mistake 1 · which vector</div>', None, ''),
  (1, 'pen', '<div class="mrow"><div class="wrong">' + CROSS + '<span class="pen"><span class="strike">a onto b: divide by |a|<i></i></span></span></div></div>', 'wrong magnitude', ''),
  (2, 'pen', '<div class="mrow"><div class="right">' + TICK + '<span class="pen">divide by the length of b</span></div></div>', 'comes from b', ''),
  (3, 'up', '<div class="mono gap">Mistake 2 · the type</div>', None, ''),
  (3, 'pen', '<div class="mrow"><div class="wrong">' + CROSS + '<span class="pen"><span class="strike">vector resolute = 7<i></i></span></span></div></div>', 'Giving a number', ''),
  (4, 'pen', '<div class="mrow"><div class="right">' + TICK + '<span class="pen">a vector: 7b̂</span></div></div>', 'by the unit vector', ''),]))
SCENES.append(dict(padtop=40, beats=["Here's an exam style question. a is five i plus five j, and b is three i plus four j. Part a. Find the scalar resolute of a onto b. Part b. Find the vector resolute, and the part of a perpendicular to b.", 'Pause the video and have a go first.', 'Welcome back. a dot b is thirty five, and the magnitude of b is five, so the scalar resolute is seven.', 'Seven times the unit vector gives four point two i plus five point six j.', 'Subtract that from a: zero point eight i minus zero point six j.'],
  label='Exam-style question', pause=1, els=[
  (0, 'up', '<div class="qbox"><span class="tag small">Exam-style</span><span class="qtext">a = 5i + 5j, b = 3i + 4j. (a) Scalar resolute on b? (b) Vector resolute and ⟂ part?</span></div>', None, ''),
  (2, 'pen', '<div class="wl s"><span class="num">1</span><span class="pen">(a) 35 ÷ 5 = <span class="hlwrap"><span class="hlbar"></span>7</span></span></div>', 'is seven', ''),
  (3, 'pen', '<div class="wl s"><span class="num">2</span><span class="pen">(b) 7(0.6i + 0.8j)</span></div>', 'unit vector gives', ''),
  (3, 'pen', '<div class="wl s"><span class="num">3</span><span class="pen">= <span class="hlwrap"><span class="hlbar"></span>4.2i + 5.6j</span></span></div>', 'four point two', ''),
  (4, 'pen', '<div class="wl s"><span class="num">4</span><span class="pen">⟂ part: <span class="hlwrap"><span class="hlbar"></span>0.8i − 0.6j</span></span></div>', 'Subtract that', ''),]))
SCENES.append(dict(padtop=150, beats=["So, three things. The scalar resolute is a signed length, a dot b hat. The vector resolute points along b. And what's left over is perpendicular.", 'Next up is vectors in context: forces and relative velocity.', 'And if you want more practice questions like these, the Show Your Working study guide for your course is linked below. See you in the next one.'],
  label='Summary', layout="center", els=[
  (0, 'up', '<div class="srow"><span class="eq ">a·b̂</span><span class="sm">a signed length</span></div>', 'signed length', ''),
  (0, 'up', '<div class="srow"><span class="eq pn">(a·b̂)b̂</span><span class="sm">along b</span></div>', 'points along b', ''),
  (0, 'up', '<div class="srow"><span class="eq mr">a − (a·b̂)b̂</span><span class="sm">across b</span></div>', 'is perpendicular', ''),
  (1, 'stamp', '<div class="tag gap">Next up: Vectors in context →</div>', None, ''),]))
YT = dict(title='Vector Projections: Scalar and Vector Resolutes',
    hook='Vector projections: scalar and vector resolutes, splitting a vector into parallel and perpendicular parts, and shortest distance problems.',
    chapters=['How much pulls forward?', 'The scalar resolute', 'The vector resolute', 'Split a vector', 'Back to the hook', 'Shortest distance', 'Common mistakes that cost marks', 'Exam-style question', 'Summary'],
    covered=['Scalar resolute', 'Vector resolute', 'Parallel and perpendicular parts', 'Shortest distance'],
    assumes='The dot product',
    problems=[(0, '100 N at 30 degrees. How much pulls forward?'), (7, 'Resolve 5i+5j onto 3i+4j.')],
    tags=['vector projection', 'scalar resolute', 'vector resolute', 'dot product', 'specialist maths', 'shortest distance vectors', 'resolving vectors'],
    hashtags=['maths', 'specialistmaths', 'vectors'])
THUMB = dict(title_a='VECTOR ', title_b='SHADOWS', pen='100 N at 30°', head='NOT ALL <span class="hlwrap">USED<b></b></span>', stamp_big='86.6 N', stamp_small='forward')
SHORTS = [dict(title='Your 100 N pull is only 86.6 N #maths', scenes=[0, 3, 4], caption_hook='Project it.')]
