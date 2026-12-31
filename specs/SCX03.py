"""Polar form (SCX03)."""
from lib import TICK, CROSS, hl, strike, frac, num, table, plot

ID = "SCX03"
TITLE = "Polar form"
FOOTER = "Complex numbers"
def L(n, t, c="wl"): return '<div class="%s">' % c + num(n) + '<span class="pen">' + t + '</span></div>'
def P(t, c="pen huge"): return '<div class="%s">%s</div>' % (c, t)
def mono(t): return '<div class="mono">%s</div>' % t
def bad(t): return '<div class="mrow"><div class="wrong">' + CROSS + '<span class="pen">' + strike(t) + '</span></div></div>'
def good(t): return '<div class="mrow"><div class="right">' + TICK + '<span class="pen">' + t + '</span></div></div>'
def srow(a, b, c=""): return '<div class="srow"><span class="eq %s">%s</span><span class="sm">%s</span></div>' % (c, a, b)
SIGN = "And if you want more practice questions like these, the Show Your Working study guide for your course is linked below. See you in the next one."

SCENES = []
SCENES.append(dict(padtop=210, beats=['Multiply one plus root three i by root three plus i. The answer is just four i.', 'That looks like a lucky accident.', 'It is not. By the end of this video you will see it coming before you expand, using polar form.'],
  label='The hook', layout="center", els=[
  (0, 'up', '<div class="mono">Specialist · complex numbers</div>', None, ''),
  (0, 'pen', '<div class="pen big">(1 + √3 i)(√3 + i) = 4i</div>', 'just four', ''),
  (1, 'pen', '<div class="pen huge"><span class="strike">just luck<i></i></span></div>', 'lucky accident', ''),
  (2, 'stamp', '<div class="tag">not luck</div>', 'It is not', ''),]))
SCENES.append(dict(padtop=190, beats=['A complex number can be given by its modulus, r, which is its distance from the origin, and its argument, theta, which is its angle from the positive real axis.', 'Then z is r times cos theta plus i sine theta. We write it as r sis theta.', 'We usually give theta between negative pi and pi.'],
  label='Polar form', els=[
  (0, 'pen', '<div class="wl"><span class="num">1</span><span class="pen">r = modulus, θ = argument</span></div>', 'distance', ''),
  (1, 'pen', '<div class="wl"><span class="num">2</span><span class="pen">z = r(cos θ + i sin θ)</span></div>', 'Then z', ''),
  (1, 'pen', '<div class="wl"><span class="num">3</span><span class="pen">z = <span class="hlwrap"><span class="hlbar"></span>r cis θ</span></span></div>', 'We write', ''),
  (2, 'pen', '<div class="wl"><span class="num">4</span><span class="pen">−π < θ ≤ π</span></div>', 'usually', ''),]))
SCENES.append(dict(padtop=190, beats=['Take one plus root three i. The modulus is the square root of one plus three, which is two. The angle is pi on three.', 'Now take negative one plus i. The modulus is root two. It sits in the second quadrant, so the angle is three pi on four.', 'To go back, four sis pi on six is two root three, plus two i.'],
  label='Converting', els=[
  (0, 'pen', '<div class="wl"><span class="num">1</span><span class="pen">1 + √3 i = 2 cis(π/3)</span></div>', 'pi on three', ''),
  (1, 'pen', '<div class="wl"><span class="num">2</span><span class="pen">−1 + i = √2 cis(3π/4)</span></div>', 'three pi on four', ''),
  (2, 'pen', '<div class="wl"><span class="num">3</span><span class="pen">4 cis(π/6) = 2√3 + 2i</span></div>', 'To go back', ''),]))
SCENES.append(dict(padtop=190, beats=['To multiply, multiply the moduli and add the arguments.', 'To divide, divide the moduli and subtract the arguments.', 'So two sis pi on three, times three sis pi on six, is six sis pi on two. That is six i.'],
  label='Multiply and divide', els=[
  (0, 'pen', '<div class="wl"><span class="num">1</span><span class="pen">z₁z₂ = r₁r₂ cis(θ₁ + θ₂)</span></div>', 'add the', ''),
  (1, 'pen', '<div class="wl"><span class="num">2</span><span class="pen">z₁/z₂ = (r₁/r₂) cis(θ₁ − θ₂)</span></div>', 'subtract', ''),
  (2, 'pen', '<div class="wl"><span class="num">3</span><span class="pen">2 cis(π/3) × 3 cis(π/6) = 6i</span></div>', 'two sis', ''),]))
SCENES.append(dict(padtop=190, beats=['One plus root three i is two sis pi on three. Root three plus i is two sis pi on six.', 'Multiply the lengths to get four. Add the angles to get pi on two.', 'So the product is four i. Multiplying by a complex number stretches by r and rotates by theta.'],
  label='Back to the hook', els=[
  (0, 'pen', '<div class="wl"><span class="num">1</span><span class="pen">2 cis(π/3) × 2 cis(π/6)</span></div>', 'is two sis', ''),
  (1, 'pen', '<div class="wl"><span class="num">2</span><span class="pen">= 4 cis(π/2)</span></div>', 'Add the angles', ''),
  (2, 'pen', '<div class="wl"><span class="num">3</span><span class="pen">= <span class="hlwrap"><span class="hlbar"></span>4i</span></span></div>', 'four i', ''),
  (2, 'pen', '<div class="wl"><span class="num">4</span><span class="pen">scale by r, rotate by θ</span></div>', 'stretches', ''),]))
SCENES.append(dict(padtop=110, beats=['Now, the mistakes that cost marks.', 'Mistake one. Trusting inverse tan for the angle.', 'Sketch the point first to find the quadrant.', 'Mistake two. Adding the moduli.', 'The moduli multiply. It is the arguments that add.'],
  label='Mistakes that cost marks', layout="mistakes", els=[
  (0, 'up', '<div class="mid mr">Mistakes that cost marks</div>', None, ''),
  (1, 'up', '<div class="mono gap">Mistake 1 · the quadrant</div>', None, ''),
  (1, 'pen', '<div class="mrow"><div class="wrong">' + CROSS + '<span class="pen"><span class="strike">arg(−1 + i) = −π/4<i></i></span></span></div></div>', 'inverse tan', ''),
  (2, 'pen', '<div class="mrow"><div class="right">' + TICK + '<span class="pen">arg(−1 + i) = 3π/4</span></div></div>', 'quadrant', ''),
  (3, 'up', '<div class="mono gap">Mistake 2 · the rule</div>', None, ''),
  (3, 'pen', '<div class="mrow"><div class="wrong">' + CROSS + '<span class="pen"><span class="strike">moduli add<i></i></span></span></div></div>', 'Adding the', ''),
  (4, 'pen', '<div class="mrow"><div class="right">' + TICK + '<span class="pen">moduli multiply, arguments add</span></div></div>', 'moduli multiply', ''),]))
SCENES.append(dict(padtop=100, beats=['Here is an exam style question. If z is root three plus i, and w is one plus i, find z w in polar form.', 'Pause the video and have a go first.', 'Welcome back. z is two sis pi on six.', 'w is root two sis pi on four.', 'So z w is two root two, sis five pi on twelve.'],
  label='Exam-style question', pause=1, els=[
  (0, 'up', '<div class="qbox"><span class="tag small">Exam-style</span><span class="qtext">z = √3 + i, w = 1 + i. Find zw in polar form.</span></div>', None, ''),
  (2, 'pen', '<div class="wl s"><span class="num">1</span><span class="pen">z = 2 cis(π/6)</span></div>', 'two sis', ''),
  (3, 'pen', '<div class="wl s"><span class="num">2</span><span class="pen">w = √2 cis(π/4)</span></div>', 'root two', ''),
  (4, 'pen', '<div class="wl s"><span class="num">3</span><span class="pen">zw = <span class="hlwrap"><span class="hlbar"></span>2√2 cis(5π/12)</span></span></div>', 'So z w', ''),]))
SCENES.append(dict(padtop=170, beats=['So, three things. Polar form is a length and an angle. Multiply the lengths and add the angles. And check the quadrant.', 'Next up is regions in the complex plane.', 'And if you want more practice questions like these, the Show Your Working study guide for your course is linked below. See you in the next one.'],
  label='Summary', layout="center", els=[
  (0, 'up', '<div class="srow"><span class="eq ">r cis θ</span><span class="sm">polar form</span></div>', 'length and an angle', ''),
  (0, 'up', '<div class="srow"><span class="eq pn">× r, + θ</span><span class="sm">multiply</span></div>', 'add the angles', ''),
  (0, 'up', '<div class="srow"><span class="eq mr">sketch</span><span class="sm">quadrant</span></div>', 'quadrant', ''),
  (1, 'stamp', '<div class="tag gap">Next up: Regions →</div>', None, ''),]))
YT = dict(title='Polar Form of Complex Numbers: Multiply and Divide',
    hook='Convert complex numbers to and from polar form, then multiply and divide them by scaling and rotating.',
    chapters=['The four i surprise', 'Polar form', 'Converting', 'Multiply and divide', 'Back to the hook', 'Common mistakes that cost marks', 'Exam-style question', 'Summary'],
    covered=['Modulus and argument', 'Converting forms', 'Multiplying and dividing', 'Rotation and scaling'],
    assumes='the Argand diagram',
    problems=[(0, 'Why is this product purely imaginary?'), (6, 'Find z w in polar form.')],
    tags=['polar form', 'modulus argument form', 'complex numbers', 'cis', 'argand diagram', 'specialist maths', 'extension 2'],
    hashtags=['maths', 'specialistmaths', 'complexnumbers'])
THUMB = dict(title_a='POLAR ', title_b='FORM', pen='(1+√3i)(√3+i)', head='WHY <span class="hlwrap">4i?<b></b></span>', stamp_big='π/2', stamp_small='angle')
SHORTS = [dict(title='Why is this answer just 4i? #maths', scenes=[0, 1, 4], caption_hook='Add the angles.')]
