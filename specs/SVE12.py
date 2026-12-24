"""Vector calculus (SVE12)."""
from lib import TICK, CROSS, hl, strike, frac, num, table, plot

ID = "SVE12"
TITLE = "Vector calculus"
FOOTER = "Vectors"
def L(n, t, c="wl"): return '<div class="%s">' % c + num(n) + '<span class="pen">' + t + '</span></div>'
def P(t, c="pen huge"): return '<div class="%s">%s</div>' % (c, t)
def mono(t): return '<div class="mono">%s</div>' % t
def bad(t): return '<div class="mrow"><div class="wrong">' + CROSS + '<span class="pen">' + strike(t) + '</span></div></div>'
def good(t): return '<div class="mrow"><div class="right">' + TICK + '<span class="pen">' + t + '</span></div></div>'
def srow(a, b, c=""): return '<div class="srow"><span class="eq %s">%s</span><span class="sm">%s</span></div>' % (c, a, b)
SIGN = "And if you want more practice questions like these, the Show Your Working study guide for your course is linked below. See you in the next one."

SCENES = []
SCENES.append(dict(padtop=90, beats=['A particle is at t squared, comma four t. How fast is it going when t is one and a half?', 'The velocity is three, comma four. So the speed is seven, right?', 'Not quite. By the end of this video you will move between position, velocity and acceleration with vectors.'],
  label='The hook', layout="center", els=[
  (0, 'up', '<div class="mono">Specialist · vectors</div>', None, ''),
  (0, 'pen', '<div class="pen big">r(t) = (t², 4t)</div>', 'four t', ''),
  (1, 'pen', '<div class="pen huge"><span class="strike">speed = 7<i></i></span></div>', 'speed is seven', ''),
  (2, 'stamp', '<div class="tag">v = r′(t)</div>', 'position, velocity', ''),]))
SCENES.append(dict(padtop=40, beats=['A position vector tells you where the particle is at time t.', 'Differentiate each component to get the velocity.', 'Differentiate again to get the acceleration.', 'Speed is the length of the velocity vector, so it is a single number.'],
  label='Differentiate', els=[
  (0, 'pen', '<div class="wl"><span class="num">1</span><span class="pen">r(t) = position</span></div>', 'where the particle', ''),
  (1, 'pen', '<div class="wl"><span class="num">2</span><span class="pen">v(t) = r′(t)</span></div>', 'each component', ''),
  (2, 'pen', '<div class="wl"><span class="num">3</span><span class="pen">a(t) = v′(t)</span></div>', 'again', ''),
  (3, 'pen', '<div class="wl"><span class="num">4</span><span class="pen">speed = |v(t)|</span></div>', 'length of', ''),]))
SCENES.append(dict(padtop=50, beats=['The velocity is two t, comma four.', 'At t equals one and a half, that is three, comma four.', 'The components are at right angles, so use Pythagoras. The speed is five.'],
  label='Back to the hook', els=[
  (0, 'pen', '<div class="wl"><span class="num">1</span><span class="pen">v(t) = (2t, 4)</span></div>', 'two t', ''),
  (1, 'pen', '<div class="wl"><span class="num">2</span><span class="pen">v(1.5) = (3, 4)</span></div>', 'that is three', ''),
  (2, 'pen', '<div class="wl"><span class="num">3</span><span class="pen">speed = √(3² + 4²) = <span class="hlwrap"><span class="hlbar"></span>5</span></span></div>', 'speed is', ''),]))
SCENES.append(dict(padtop=50, beats=['Going the other way, you integrate. Say the acceleration is two, comma six t, and the initial velocity is one, comma zero.', 'Integrating gives two t, comma three t squared, plus a constant vector.', 'The initial velocity fixes it. So v is two t plus one, comma three t squared.', 'Integrate again. If the particle starts at zero, comma two, then r is t squared plus t, comma t cubed plus two.'],
  label='Integrate', els=[
  (0, 'pen', '<div class="wl"><span class="num">1</span><span class="pen">a = (2, 6t), v(0) = (1, 0)</span></div>', 'Say the', ''),
  (1, 'pen', '<div class="wl"><span class="num">2</span><span class="pen">v = (2t, 3t²) + c</span></div>', 'Integrating', ''),
  (2, 'pen', '<div class="wl"><span class="num">3</span><span class="pen">v = (2t + 1, 3t²)</span></div>', 'So v is', ''),
  (3, 'pen', '<div class="wl"><span class="num">4</span><span class="pen">r = (t² + t, t³ + 2)</span></div>', 'then r is', ''),]))
SCENES.append(dict(padtop=60, beats=['To get the path, remove the parameter t.', 'For our first particle, y is four t, so t is y on four.', 'Then x is y squared on sixteen. For t from zero onwards, the path is the top half of a parabola.'],
  label='Path', els=[
  (0, 'pen', '<div class="wl"><span class="num">1</span><span class="pen">eliminate t</span></div>', 'parameter', ''),
  (1, 'pen', '<div class="wl"><span class="num">2</span><span class="pen">x = t², y = 4t ⇒ t = y/4</span></div>', 'y is four', ''),
  (2, 'pen', '<div class="wl"><span class="num">3</span><span class="pen">x = y²/16</span></div>', 'Then x', ''),]))
SCENES.append(dict(padtop=110, beats=['Now, the mistakes that cost marks.', 'Mistake one. Forgetting the constant vector.', 'Use the initial velocity to find it.', 'Mistake two. Adding the components to get speed.', 'Speed is the length of the vector.'],
  label='Mistakes that cost marks', layout="mistakes", els=[
  (0, 'up', '<div class="mid mr">Mistakes that cost marks</div>', None, ''),
  (1, 'up', '<div class="mono gap">Mistake 1 · the constant</div>', None, ''),
  (1, 'pen', '<div class="mrow"><div class="wrong">' + CROSS + '<span class="pen"><span class="strike">v = (2t, 3t²)<i></i></span></span></div></div>', 'constant vector', ''),
  (2, 'pen', '<div class="mrow"><div class="right">' + TICK + '<span class="pen">v = (2t + 1, 3t²)</span></div></div>', 'initial velocity', ''),
  (3, 'up', '<div class="mono gap">Mistake 2 · the speed</div>', None, ''),
  (3, 'pen', '<div class="mrow"><div class="wrong">' + CROSS + '<span class="pen"><span class="strike">speed = 3 + 4<i></i></span></span></div></div>', 'Adding the', ''),
  (4, 'pen', '<div class="mrow"><div class="right">' + TICK + '<span class="pen">speed = √(3² + 4²)</span></div></div>', 'length of', ''),]))
SCENES.append(dict(padtop=40, beats=['Here is an exam style question. A particle has position two t, comma t squared minus four t, for t at least zero. Find its minimum speed, and the Cartesian equation of its path.', 'Pause the video and have a go first.', 'Welcome back. The velocity is two, comma two t minus four.', 'The speed is smallest when the second component is zero, at t equals two. The minimum speed is two.', 'Since t is x on two, y equals x squared on four, minus two x.'],
  label='Exam-style question', pause=1, els=[
  (0, 'up', '<div class="qbox"><span class="tag small">Exam-style</span><span class="qtext">r(t) = (2t, t² − 4t), t ≥ 0. Find the minimum speed and the path.</span></div>', None, ''),
  (2, 'pen', '<div class="wl s"><span class="num">1</span><span class="pen">v = (2, 2t − 4)</span></div>', 'velocity is', ''),
  (3, 'pen', '<div class="wl s"><span class="num">2</span><span class="pen">minimum when t = 2: speed = <span class="hlwrap"><span class="hlbar"></span>2</span></span></div>', 'smallest', ''),
  (4, 'pen', '<div class="wl s"><span class="num">3</span><span class="pen">t = x/2</span></div>', 'Since t', ''),
  (4, 'pen', '<div class="wl s"><span class="num">4</span><span class="pen">y = x²/4 − 2x, x ≥ 0</span></div>', 'y equals', ''),]))
SCENES.append(dict(padtop=150, beats=['So, three things. Differentiate to go from position to velocity to acceleration. Integrate to go back, with a constant vector. And speed is the length of the velocity.', 'Next up is projectile motion.', 'And if you want more practice questions like these, the Show Your Working study guide for your course is linked below. See you in the next one.'],
  label='Summary', layout="center", els=[
  (0, 'up', '<div class="srow"><span class="eq ">r → v → a</span><span class="sm">differentiate</span></div>', 'to acceleration', ''),
  (0, 'up', '<div class="srow"><span class="eq pn">∫ + c</span><span class="sm">go back</span></div>', 'constant vector', ''),
  (0, 'up', '<div class="srow"><span class="eq mr">|v|</span><span class="sm">speed</span></div>', 'length of the velocity', ''),
  (1, 'stamp', '<div class="tag gap">Next up: Projectile motion →</div>', None, ''),]))
YT = dict(title='Vector Calculus: Position, Velocity and Acceleration',
    hook='How to differentiate and integrate vector functions, find speed, and find the Cartesian path of a particle.',
    chapters=['How fast is it going?', 'Differentiate', 'Back to the hook', 'Integrate', 'The path', 'Common mistakes that cost marks', 'Exam-style question', 'Summary'],
    covered=['Vector functions', 'Velocity and acceleration', 'Integrating with initial conditions', 'Cartesian equation of a path'],
    assumes='basic differentiation and integration',
    problems=[(0, 'r(t) = (t², 4t). Find the speed at t = 1.5.'), (6, 'Find the minimum speed and the path.')],
    tags=['vector calculus', 'position vector', 'velocity vector', 'acceleration vector', 'speed of a particle', 'specialist maths', 'vectors'],
    hashtags=['maths', 'specialistmaths', 'vectors'])
THUMB = dict(title_a='VECTOR ', title_b='CALCULUS', pen='r = (t², 4t)', head='SPEED ISN’T <span class="hlwrap">7<b></b></span>', stamp_big='v(t)', stamp_small='vectors')
SHORTS = [dict(title='The speed is not 3 + 4 #maths', scenes=[0, 1, 2], caption_hook='Use the length.')]
