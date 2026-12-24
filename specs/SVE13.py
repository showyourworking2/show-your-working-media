"""Projectile motion (SVE13)."""
from lib import TICK, CROSS, hl, strike, frac, num, table, plot

ID = "SVE13"
TITLE = "Projectile motion"
FOOTER = "Vectors"
def L(n, t, c="wl"): return '<div class="%s">' % c + num(n) + '<span class="pen">' + t + '</span></div>'
def P(t, c="pen huge"): return '<div class="%s">%s</div>' % (c, t)
def mono(t): return '<div class="mono">%s</div>' % t
def bad(t): return '<div class="mrow"><div class="wrong">' + CROSS + '<span class="pen">' + strike(t) + '</span></div></div>'
def good(t): return '<div class="mrow"><div class="right">' + TICK + '<span class="pen">' + t + '</span></div></div>'
def srow(a, b, c=""): return '<div class="srow"><span class="eq %s">%s</span><span class="sm">%s</span></div>' % (c, a, b)
SIGN = "And if you want more practice questions like these, the Show Your Working study guide for your course is linked below. See you in the next one."

SCENES = []
SCENES.append(dict(padtop=90, beats=['A ball is launched from level ground at twenty metres per second, at thirty degrees. How long is it in the air?', 'Twenty up, gravity ten, so two seconds up and two down. Four seconds, right?', 'No, it is half that. By the end of this video you will find the time, range, height and path of any projectile.'],
  label='The hook', layout="center", els=[
  (0, 'up', '<div class="mono">Specialist · mechanics</div>', None, ''),
  (0, 'pen', '<div class="pen big">20 m/s at 30°</div>', 'thirty degrees', ''),
  (1, 'pen', '<div class="pen huge"><span class="strike">4 seconds<i></i></span></div>', 'Four seconds', ''),
  (2, 'stamp', '<div class="tag">2 seconds</div>', 'half that', ''),]))
SCENES.append(dict(padtop=40, beats=['Split the launch velocity into two components.', 'Horizontally it is twenty cos thirty, which is ten root three.', 'Vertically it is twenty sine thirty, which is ten.', 'We will ignore air resistance and take g as ten.'],
  label='Split it', els=[
  (0, 'pen', '<div class="wl"><span class="num">1</span><span class="pen">split u into two parts</span></div>', 'two components', ''),
  (1, 'pen', '<div class="wl"><span class="num">2</span><span class="pen">u<sub>x</sub> = 20 cos 30° = 10√3</span></div>', 'Horizontally', ''),
  (2, 'pen', '<div class="wl"><span class="num">3</span><span class="pen">u<sub>y</sub> = 20 sin 30° = 10</span></div>', 'Vertically', ''),
  (3, 'pen', '<div class="wl"><span class="num">4</span><span class="pen">g = 10, no air resistance</span></div>', 'ignore air', ''),]))
SCENES.append(dict(padtop=50, beats=['Horizontally nothing pushes it, so the velocity is constant. x is ten root three t.', 'Vertically gravity pulls it down, so y is ten t minus five t squared.'],
  label='Two motions', els=[
  (0, 'pen', '<div class="wl"><span class="num">1</span><span class="pen">x = 10√3 t</span></div>', 'x is ten', ''),
  (1, 'pen', '<div class="wl"><span class="num">2</span><span class="pen">y = 10t − 5t²</span></div>', 'y is ten', ''),]))
SCENES.append(dict(padtop=50, beats=['It lands when y is zero.', 'Ten t minus five t squared is zero, so t is zero or two.', 'The flight lasts two seconds. The range is twenty root three, about thirty four point six metres.', 'It is highest halfway, at one second, where y is five metres.'],
  label='Back to the hook', els=[
  (0, 'pen', '<div class="wl"><span class="num">1</span><span class="pen">lands when y = 0</span></div>', 'lands when', ''),
  (1, 'pen', '<div class="wl"><span class="num">2</span><span class="pen">5t(2 − t) = 0 ⇒ t = 2 s</span></div>', 'so t is', ''),
  (2, 'pen', '<div class="wl"><span class="num">3</span><span class="pen">range = 20√3 ≈ 34.6 m</span></div>', 'range is', ''),
  (3, 'pen', '<div class="wl"><span class="num">4</span><span class="pen">max height = <span class="hlwrap"><span class="hlbar"></span>5 m</span></span></div>', 'y is five', ''),]))
SCENES.append(dict(padtop=60, beats=['To get the path, remove t. From the first equation, t is x over ten root three.', 'Substitute into y. You get x over root three, minus x squared over sixty.', 'That is a parabola.'],
  label='Path', els=[
  (0, 'pen', '<div class="wl"><span class="num">1</span><span class="pen">t = x / (10√3)</span></div>', 't is x over', ''),
  (1, 'pen', '<div class="wl"><span class="num">2</span><span class="pen">y = x/√3 − x²/60</span></div>', 'You get', ''),
  (2, 'pen', '<div class="wl"><span class="num">3</span><span class="pen">a parabola</span></div>', 'parabola', ''),]))
SCENES.append(dict(padtop=110, beats=['Now, the mistakes that cost marks.', 'Mistake one. Using the full speed vertically.', 'Only the vertical component goes up.', 'Mistake two. Stopping at the top.', 'The top is only halfway. Double it here.'],
  label='Mistakes that cost marks', layout="mistakes", els=[
  (0, 'up', '<div class="mid mr">Mistakes that cost marks</div>', None, ''),
  (1, 'up', '<div class="mono gap">Mistake 1 · the component</div>', None, ''),
  (1, 'pen', '<div class="mrow"><div class="wrong">' + CROSS + '<span class="pen"><span class="strike">u<sub>y</sub> = 20<i></i></span></span></div></div>', 'full speed', ''),
  (2, 'pen', '<div class="mrow"><div class="right">' + TICK + '<span class="pen">u<sub>y</sub> = 20 sin 30°</span></div></div>', 'vertical component', ''),
  (3, 'up', '<div class="mono gap">Mistake 2 · the time</div>', None, ''),
  (3, 'pen', '<div class="mrow"><div class="wrong">' + CROSS + '<span class="pen"><span class="strike">flight time = 1 s<i></i></span></span></div></div>', 'at the top', ''),
  (4, 'pen', '<div class="mrow"><div class="right">' + TICK + '<span class="pen">flight time = 2 s</span></div></div>', 'Double it', ''),]))
SCENES.append(dict(padtop=40, beats=['Here is an exam style question. A ball is thrown from a fifteen metre cliff, with horizontal velocity eight metres per second and upward velocity ten metres per second. Take g as ten. How far from the base does it land?', 'Pause the video and have a go first.', 'Welcome back. y is fifteen, plus ten t, minus five t squared.', 'Set y to zero. Divide by negative five, and t squared minus two t minus three is zero.', 'So t is three. Then x is eight times three, which is twenty four metres.'],
  label='Exam-style question', pause=1, els=[
  (0, 'up', '<div class="qbox"><span class="tag small">Exam-style</span><span class="qtext">From a 15 m cliff: horizontal 8 m/s, upward 10 m/s, g = 10. How far from the base?</span></div>', None, ''),
  (2, 'pen', '<div class="wl s"><span class="num">1</span><span class="pen">y = 15 + 10t − 5t²</span></div>', 'y is fifteen', ''),
  (3, 'pen', '<div class="wl s"><span class="num">2</span><span class="pen">t² − 2t − 3 = 0</span></div>', 'Divide', ''),
  (4, 'pen', '<div class="wl s"><span class="num">3</span><span class="pen">t = 3 (t > 0)</span></div>', 'So t is', ''),
  (4, 'pen', '<div class="wl s"><span class="num">4</span><span class="pen">x = 8 × 3 = <span class="hlwrap"><span class="hlbar"></span>24 m</span></span></div>', 'Then x', ''),]))
SCENES.append(dict(padtop=150, beats=['So, three things. Split the velocity into components. Horizontal velocity stays constant. And vertical motion has gravity.', 'Next up is systems of equations.', 'And if you want more practice questions like these, the Show Your Working study guide for your course is linked below. See you in the next one.'],
  label='Summary', layout="center", els=[
  (0, 'up', '<div class="srow"><span class="eq ">u<sub>x</sub>, u<sub>y</sub></span><span class="sm">split</span></div>', 'into components', ''),
  (0, 'up', '<div class="srow"><span class="eq pn">x = u<sub>x</sub> t</span><span class="sm">constant</span></div>', 'stays constant', ''),
  (0, 'up', '<div class="srow"><span class="eq mr">y = u<sub>y</sub> t − 5t²</span><span class="sm">gravity</span></div>', 'has gravity', ''),
  (1, 'stamp', '<div class="tag gap">Next up: Three equations →</div>', None, ''),]))
YT = dict(title='Projectile Motion: Time of Flight, Range and Height',
    hook='How to split the launch velocity, find the time of flight, range and maximum height, and get the Cartesian path.',
    chapters=['How long is it in the air?', 'Split the velocity', 'Two motions', 'Back to the hook', 'The path', 'Common mistakes that cost marks', 'Exam-style question', 'Summary'],
    covered=['Velocity components', 'Time of flight and range', 'Maximum height', 'Cartesian equation of the path'],
    assumes='basic trigonometry and quadratics',
    problems=[(0, 'Launched at 20 m/s at 30°. How long is it in the air?'), (6, 'A ball is thrown from a 15 m cliff. Where does it land?')],
    tags=['projectile motion', 'time of flight', 'range of a projectile', 'maximum height', 'mechanics', 'specialist maths', 'vectors'],
    hashtags=['maths', 'specialistmaths', 'mechanics'])
THUMB = dict(title_a='PROJECTILE ', title_b='MOTION', pen='20 m/s at 30°', head='NOT <span class="hlwrap">4 SEC<b></b></span>', stamp_big='30°', stamp_small='launch')
SHORTS = [dict(title='It is not 4 seconds #maths', scenes=[0, 1, 2, 3], caption_hook='Split it first.')]
