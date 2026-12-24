"""Roots of complex numbers (SCX05)."""
from lib import TICK, CROSS, hl, strike, frac, num, table, plot

ID = "SCX05"
TITLE = "Roots of complex numbers"
FOOTER = "Complex numbers"
def L(n, t, c="wl"): return '<div class="%s">' % c + num(n) + '<span class="pen">' + t + '</span></div>'
def P(t, c="pen huge"): return '<div class="%s">%s</div>' % (c, t)
def mono(t): return '<div class="mono">%s</div>' % t
def bad(t): return '<div class="mrow"><div class="wrong">' + CROSS + '<span class="pen">' + strike(t) + '</span></div></div>'
def good(t): return '<div class="mrow"><div class="right">' + TICK + '<span class="pen">' + t + '</span></div></div>'
def srow(a, b, c=""): return '<div class="srow"><span class="eq %s">%s</span><span class="sm">%s</span></div>' % (c, a, b)
SIGN = "And if you want more practice questions like these, the Show Your Working study guide for your course is linked below. See you in the next one."

SCENES = []
SCENES.append(dict(padtop=90, beats=['How many cube roots does eight have?', 'Just one: two. Right?', "No, there are three. By the end of this video you'll find every root of any complex number, and see the pattern they make."],
  label='The hook', layout="center", els=[
  (0, 'up', '<div class="mono">Specialist · complex numbers</div>', None, ''),
  (0, 'pen', '<div class="pen big">cube roots of 8: how many?</div>', 'cube roots', ''),
  (1, 'pen', '<div class="pen huge"><span class="strike">Just one<i></i></span></div>', 'Just one', ''),
  (2, 'stamp', '<div class="tag">Three.</div>', 'there are three', ''),]))
SCENES.append(dict(padtop=50, beats=['To solve z to the n equals a complex number, write that number in polar form: a modulus r and an argument theta.', 'Each root has modulus equal to the nth root of r.', 'Its argument is theta plus two pi k, all divided by n, for k from zero up to n minus one.'],
  label='The nth root rule', els=[
  (0, 'pen', '<div class="wl"><span class="num">1</span><span class="pen">z<sup>n</sup> = r cis θ</span></div>', 'polar form', ''),
  (1, 'pen', '<div class="wl"><span class="num">2</span><span class="pen">modulus: r<sup>1/n</sup></span></div>', 'nth root of r', ''),
  (2, 'pen', '<div class="wl"><span class="num">3</span><span class="pen">argument: (θ + 2πk) ÷ n</span></div>', 'Its argument', ''),
  (2, 'pen', '<div class="wl"><span class="num">4</span><span class="pen">k = 0, 1, …, n − 1</span></div>', 'from zero up', ''),]))
SCENES.append(dict(padtop=40, beats=['Eight has modulus eight and argument zero. So every cube root has modulus two.', 'The arguments are zero, two pi on three, and negative two pi on three.', 'That gives two, negative one plus root three i, and negative one minus root three i.', "On the Argand plane they're equally spaced around a circle of radius two."],
  label='Back to the hook', els=[
  (0, 'pen', '<div class="wl"><span class="num">1</span><span class="pen">8 = 8 cis 0, so |z| = 2</span></div>', 'modulus two', ''),
  (1, 'pen', '<div class="wl"><span class="num">2</span><span class="pen">arguments: 0, 2π/3, −2π/3</span></div>', 'arguments are', ''),
  (2, 'pen', '<div class="wl"><span class="num">3</span><span class="pen">z = 2, −1 ± √3i</span></div>', 'That gives', ''),
  (3, 'up', '<svg width="400" height="360" viewBox="0 0 400 360"><circle cx="200" cy="180" r="120" fill="none" stroke="#1F3A7A" stroke-width="3" stroke-dasharray="10 10"/><line x1="30" y1="180" x2="370" y2="180" stroke="#1F3A7A" stroke-width="3"/><line x1="200" y1="20" x2="200" y2="340" stroke="#1F3A7A" stroke-width="3"/><line x1="200" y1="180" x2="320" y2="180" stroke="#7A1F3D" stroke-width="6"/><path d="M320 180 L300 171 L300 189 Z" fill="#7A1F3D"/><text x="355" y="162" text-anchor="middle" font-size="32" font-weight="700" fill="#1F3A7A">2</text><line x1="200" y1="180" x2="140" y2="76" stroke="#7A1F3D" stroke-width="6"/><path d="M140 76 L142 98 L158 89 Z" fill="#7A1F3D"/><text x="105" y="65" text-anchor="middle" font-size="32" font-weight="700" fill="#1F3A7A">−1+√3i</text><line x1="200" y1="180" x2="140" y2="284" stroke="#7A1F3D" stroke-width="6"/><path d="M140 284 L158 271 L142 262 Z" fill="#7A1F3D"/><text x="105" y="320" text-anchor="middle" font-size="32" font-weight="700" fill="#1F3A7A">−1−√3i</text></svg>', 'Argand', ''),]))
SCENES.append(dict(padtop=60, beats=['The roots of z to the n equals one are called the roots of unity.', "For n equals four, they're one, i, negative one and negative i.", "They're spaced two pi on n apart, and for n of two or more, they add to zero."],
  label='Roots of unity', els=[
  (0, 'pen', '<div class="wl"><span class="num">1</span><span class="pen">z<sup>n</sup> = 1: roots of unity</span></div>', 'roots of unity', ''),
  (1, 'pen', '<div class="wl"><span class="num">2</span><span class="pen">n = 4: 1, i, −1, −i</span></div>', 'For n equals', ''),
  (2, 'pen', '<div class="wl"><span class="num">3</span><span class="pen">spacing: 2π ÷ n</span></div>', 'spaced', ''),
  (2, 'pen', '<div class="wl"><span class="num">4</span><span class="pen">sum of roots = <span class="hlwrap"><span class="hlbar"></span>0</span></span></div>', 'add to zero', ''),]))
SCENES.append(dict(padtop=60, beats=['Solve z squared equals four i.', 'Four i has modulus four and argument pi on two.', "So one root has modulus two and argument pi on four. That's root two plus root two i.", 'The other is directly opposite: negative root two minus root two i.'],
  label='Example: square roots', els=[
  (0, 'up', '<div class="mono">z² = 4i</div>', None, ''),
  (1, 'pen', '<div class="wl"><span class="num">1</span><span class="pen">4i = 4 cis (π/2)</span></div>', 'has modulus four', ''),
  (2, 'pen', '<div class="wl"><span class="num">2</span><span class="pen">z = 2 cis (π/4)</span></div>', 'one root', ''),
  (2, 'pen', '<div class="wl"><span class="num">3</span><span class="pen">= √2 + √2i</span></div>', 'root two plus', ''),
  (3, 'pen', '<div class="wl"><span class="num">4</span><span class="pen">and −√2 − √2i</span></div>', 'directly opposite', ''),]))
SCENES.append(dict(padtop=110, beats=['Now, the mistakes that cost marks.', 'Mistake one. Stopping after the first root.', 'An equation of degree n has n roots.', 'Mistake two. Dividing the modulus by n.', 'Take the nth root of the modulus. Only the argument gets divided.'],
  label='Mistakes that cost marks', layout="mistakes", els=[
  (0, 'up', '<div class="mid mr">Mistakes that cost marks</div>', None, ''),
  (1, 'up', '<div class="mono gap">Mistake 1 · one root</div>', None, ''),
  (1, 'pen', '<div class="mrow"><div class="wrong">' + CROSS + '<span class="pen"><span class="strike">z³ = 8 has only z = 2<i></i></span></span></div></div>', 'first root', ''),
  (2, 'pen', '<div class="mrow"><div class="right">' + TICK + '<span class="pen">z³ = 8 has three roots</span></div></div>', 'has n roots', ''),
  (3, 'up', '<div class="mono gap">Mistake 2 · the modulus</div>', None, ''),
  (3, 'pen', '<div class="mrow"><div class="wrong">' + CROSS + '<span class="pen"><span class="strike">|z| = r ÷ n<i></i></span></span></div></div>', 'Dividing the modulus', ''),
  (4, 'pen', '<div class="mrow"><div class="right">' + TICK + '<span class="pen">|z| = r<sup>1/n</sup></span></div></div>', 'Take the nth root', ''),]))
SCENES.append(dict(padtop=40, beats=["Here's an exam style question. Solve z cubed equals negative twenty seven, giving the roots in Cartesian form.", 'Pause the video and have a go first.', 'Welcome back. Negative twenty seven has modulus twenty seven and argument pi.', 'So each root has modulus three, with arguments pi on three, pi, and negative pi on three.', 'One root is negative three. The others are three halves, plus or minus three root three on two, i.'],
  label='Exam-style question', pause=1, els=[
  (0, 'up', '<div class="qbox"><span class="tag small">Exam-style</span><span class="qtext">Solve z³ = −27. Give roots in Cartesian form.</span></div>', None, ''),
  (2, 'pen', '<div class="wl s"><span class="num">1</span><span class="pen">−27 = 27 cis π</span></div>', 'has modulus', ''),
  (3, 'pen', '<div class="wl s"><span class="num">2</span><span class="pen">|z| = 3; args π/3, π, −π/3</span></div>', 'modulus three', ''),
  (4, 'pen', '<div class="wl s"><span class="num">3</span><span class="pen">z = <span class="hlwrap"><span class="hlbar"></span>−3</span></span></div>', 'One root', ''),
  (4, 'pen', '<div class="wl s"><span class="num">4</span><span class="pen">z = <span class="hlwrap"><span class="hlbar"></span>3/2 ± (3√3/2)i</span></span></div>', 'The others', ''),]))
SCENES.append(dict(padtop=150, beats=["So, three things. There are n roots. They share the same modulus. And they're equally spaced around a circle.", 'Next up is factorising polynomials over the complex numbers.', 'And if you want more practice questions like these, the Show Your Working study guide for your course is linked below. See you in the next one.'],
  label='Summary', layout="center", els=[
  (0, 'up', '<div class="srow"><span class="eq ">n</span><span class="sm">roots</span></div>', 'are n roots', ''),
  (0, 'up', '<div class="srow"><span class="eq pn">r<sup>1/n</sup></span><span class="sm">same modulus</span></div>', 'same modulus', ''),
  (0, 'up', '<div class="srow"><span class="eq mr">2π/n</span><span class="sm">apart</span></div>', 'equally spaced', ''),
  (1, 'stamp', '<div class="tag gap">Next up: Factorising →</div>', None, ''),]))
YT = dict(title='Roots of Complex Numbers and Roots of Unity',
    hook='Finding nth roots of complex numbers, roots of unity, and plotting the roots on the Argand plane.',
    chapters=['Cube roots of 8', 'The nth root rule', 'Back to the hook', 'Roots of unity', 'Square roots of 4i', 'Common mistakes that cost marks', 'Exam-style question', 'Summary'],
    covered=['nth roots', 'Roots of unity', 'Argand plane'],
    assumes="Polar form and De Moivre's theorem",
    problems=[(0, 'How many cube roots does 8 have?'), (6, 'Solve z^3 = -27.')],
    tags=['roots of complex numbers', 'roots of unity', 'nth roots', 'argand diagram', 'de moivre', 'specialist maths', 'complex numbers'],
    hashtags=['maths', 'specialistmaths', 'complexnumbers'])
THUMB = dict(title_a='CUBE ', title_b='ROOTS', pen='z³ = 8', head='NOT JUST <span class="hlwrap">2<b></b></span>', stamp_big='3', stamp_small='roots')
SHORTS = [dict(title='8 has three cube roots #maths', scenes=[0, 1, 2], caption_hook='Not just 2.')]
