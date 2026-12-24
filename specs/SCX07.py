"""Factorising polynomials over C (SCX07)."""
from lib import TICK, CROSS, hl, strike, frac, num, table, plot

ID = "SCX07"
TITLE = "Factorising polynomials over C"
FOOTER = "Complex numbers"
def L(n, t, c="wl"): return '<div class="%s">' % c + num(n) + '<span class="pen">' + t + '</span></div>'
def P(t, c="pen huge"): return '<div class="%s">%s</div>' % (c, t)
def mono(t): return '<div class="mono">%s</div>' % t
def bad(t): return '<div class="mrow"><div class="wrong">' + CROSS + '<span class="pen">' + strike(t) + '</span></div></div>'
def good(t): return '<div class="mrow"><div class="right">' + TICK + '<span class="pen">' + t + '</span></div></div>'
def srow(a, b, c=""): return '<div class="srow"><span class="eq %s">%s</span><span class="sm">%s</span></div>' % (c, a, b)
SIGN = "And if you want more practice questions like these, the Show Your Working study guide for your course is linked below. See you in the next one."

SCENES = []
SCENES.append(dict(padtop=90, beats=['Factorise x squared plus four.', "It can't be done. It never equals zero, right?", "Over the real numbers, sure. Over the complex numbers it splits easily. By the end of this video you'll factorise cubics and quartics completely."],
  label='The hook', layout="center", els=[
  (0, 'up', '<div class="mono">Specialist · complex numbers</div>', None, ''),
  (0, 'pen', '<div class="pen big">factorise x² + 4</div>', 'x squared plus four', ''),
  (1, 'pen', '<div class="pen huge"><span class="strike">can\'t be done<i></i></span></div>', 'never equals zero', ''),
  (2, 'stamp', '<div class="tag">(x − 2i)(x + 2i)</div>', 'splits easily', ''),]))
SCENES.append(dict(padtop=50, beats=['Set x squared plus four to zero. Then x squared is negative four, so x is plus or minus two i.', "Each root gives a factor. So it's x minus two i, times x plus two i.", 'Expand it to check: x squared, minus four i squared, which is x squared plus four.'],
  label='Back to the hook', els=[
  (0, 'pen', '<div class="wl"><span class="num">1</span><span class="pen">x² = −4, so x = ±2i</span></div>', 'plus or minus', ''),
  (1, 'pen', '<div class="wl"><span class="num">2</span><span class="pen">x² + 4 = (x − 2i)(x + 2i)</span></div>', 'Each root', ''),
  (2, 'pen', '<div class="wl"><span class="num">3</span><span class="pen">check: x² − 4i² = x² + 4</span></div>', 'Expand', ''),]))
SCENES.append(dict(padtop=60, beats=['If a polynomial has real coefficients, its non real roots come in conjugate pairs.', 'So if two plus three i is a root, two minus three i is a root too.', 'Those two factors multiply to z squared minus four z plus thirteen, with real coefficients.'],
  label='Conjugate root theorem', els=[
  (0, 'pen', '<div class="wl"><span class="num">1</span><span class="pen">real coefficients → conjugate pairs</span></div>', 'conjugate pairs', ''),
  (1, 'pen', '<div class="wl"><span class="num">2</span><span class="pen">2 + 3i a root → 2 − 3i too</span></div>', 'is a root too', ''),
  (2, 'pen', '<div class="wl"><span class="num">3</span><span class="pen">(z − 2 − 3i)(z − 2 + 3i)</span></div>', 'Those two', ''),
  (2, 'pen', '<div class="wl"><span class="num">4</span><span class="pen">= <span class="hlwrap"><span class="hlbar"></span>z² − 4z + 13</span></span></div>', 'multiply to', ''),]))
SCENES.append(dict(padtop=60, beats=['To factorise a cubic with real coefficients, first find one real root using the factor theorem.', 'For z cubed minus five z squared plus nine z minus five, putting in one gives zero.', 'Divide by z minus one. You get z squared minus four z plus five.', 'Its roots are two plus or minus i.'],
  label='Solving a cubic', els=[
  (0, 'pen', '<div class="wl"><span class="num">1</span><span class="pen">factor theorem: P(a) = 0</span></div>', 'factor theorem', ''),
  (1, 'up', '<div class="mono">P(z) = z³ − 5z² + 9z − 5</div>', None, ''),
  (1, 'pen', '<div class="wl"><span class="num">2</span><span class="pen">P(1) = 1 − 5 + 9 − 5 = 0</span></div>', 'gives zero', ''),
  (2, 'pen', '<div class="wl"><span class="num">3</span><span class="pen">(z − 1)(z² − 4z + 5)</span></div>', 'Divide by', ''),
  (3, 'pen', '<div class="wl"><span class="num">4</span><span class="pen">roots: 1, <span class="hlwrap"><span class="hlbar"></span>2 ± i</span></span></div>', 'Its roots', ''),]))
SCENES.append(dict(padtop=60, beats=['Some quartics split using difference of squares twice.', 'z to the four minus sixteen is z squared minus four, times z squared plus four.', 'So the four linear factors are z minus two, z plus two, z minus two i, and z plus two i.'],
  label='A quartic', els=[
  (0, 'up', '<div class="mono">z⁴ − 16</div>', None, ''),
  (1, 'pen', '<div class="wl"><span class="num">1</span><span class="pen">= (z² − 4)(z² + 4)</span></div>', 'z squared minus four', ''),
  (2, 'pen', '<div class="wl"><span class="num">2</span><span class="pen">= (z − 2)(z + 2)(z − 2i)(z + 2i)</span></div>', 'four linear factors', ''),
  (2, 'pen', '<div class="wl"><span class="num">3</span><span class="pen">four roots: ±2, ±2i</span></div>', 'z plus two i', ''),]))
SCENES.append(dict(padtop=110, beats=['Now, the mistakes that cost marks.', 'Mistake one. Getting the sign wrong in a factor.', 'The factor is z minus the whole root.', 'Mistake two. Using conjugate pairs for any polynomial.', 'The theorem needs every coefficient to be real.'],
  label='Mistakes that cost marks', layout="mistakes", els=[
  (0, 'up', '<div class="mid mr">Mistakes that cost marks</div>', None, ''),
  (1, 'up', '<div class="mono gap">Mistake 1 · the sign</div>', None, ''),
  (1, 'pen', '<div class="mrow"><div class="wrong">' + CROSS + '<span class="pen"><span class="strike">root 2 + 3i → (z − 2 + 3i)<i></i></span></span></div></div>', 'sign wrong', ''),
  (2, 'pen', '<div class="mrow"><div class="right">' + TICK + '<span class="pen">(z − 2 − 3i)</span></div></div>', 'whole root', ''),
  (3, 'up', '<div class="mono gap">Mistake 2 · the condition</div>', None, ''),
  (3, 'pen', '<div class="mrow"><div class="wrong">' + CROSS + '<span class="pen"><span class="strike">conjugates always pair up<i></i></span></span></div></div>', 'any polynomial', ''),
  (4, 'pen', '<div class="mrow"><div class="right">' + TICK + '<span class="pen">only with real coefficients</span></div></div>', 'theorem needs', ''),]))
SCENES.append(dict(padtop=40, beats=["Here's an exam style question. One plus two i is a root of z cubed minus four z squared plus nine z minus ten. Find all the roots and factorise fully.", 'Pause the video and have a go first.', 'Welcome back. The coefficients are real, so one minus two i is also a root.', 'Together they give z squared minus two z plus five.', 'The constant is negative ten, so the last factor is z minus two. The third root is two.'],
  label='Exam-style question', pause=1, els=[
  (0, 'up', '<div class="qbox"><span class="tag small">Exam-style</span><span class="qtext">1 + 2i is a root of z³ − 4z² + 9z − 10. Find all roots and factorise.</span></div>', None, ''),
  (2, 'pen', '<div class="wl s"><span class="num">1</span><span class="pen">1 − 2i is a root</span></div>', 'also a root', ''),
  (3, 'pen', '<div class="wl s"><span class="num">2</span><span class="pen">z² − 2z + 5</span></div>', 'Together', ''),
  (4, 'pen', '<div class="wl s"><span class="num">3</span><span class="pen">(z − 2)(z − 1 − 2i)(z − 1 + 2i)</span></div>', 'last factor', ''),
  (4, 'pen', '<div class="wl s"><span class="num">4</span><span class="pen">roots: <span class="hlwrap"><span class="hlbar"></span>2, 1 ± 2i</span></span></div>', 'third root', ''),]))
SCENES.append(dict(padtop=150, beats=['So, three things. Every root gives a factor. With real coefficients, roots come in conjugate pairs. And over C, polynomials split completely.', "Next up is De Moivre's theorem.", 'And if you want more practice questions like these, the Show Your Working study guide for your course is linked below. See you in the next one.'],
  label='Summary', layout="center", els=[
  (0, 'up', '<div class="srow"><span class="eq ">z − a</span><span class="sm">root gives factor</span></div>', 'gives a factor', ''),
  (0, 'up', '<div class="srow"><span class="eq pn">a ± bi</span><span class="sm">conjugate pairs</span></div>', 'conjugate pairs', ''),
  (0, 'up', '<div class="srow"><span class="eq mr">C</span><span class="sm">splits fully</span></div>', 'split completely', ''),
  (1, 'stamp', '<div class="tag gap">Next up: De Moivre →</div>', None, ''),]))
YT = dict(title='Factorising Polynomials over C: Conjugate Roots',
    hook='Factorising over the complex numbers: the conjugate root theorem, the factor theorem with complex roots, and solving cubics and quartics over C.',
    chapters=['Factorise x^2 + 4', 'Back to the hook', 'Conjugate root theorem', 'Solving a cubic', 'A quartic', 'Common mistakes that cost marks', 'Exam-style question', 'Summary'],
    covered=['Conjugate root theorem', 'Factor theorem', 'Cubics and quartics over C'],
    assumes='Complex number arithmetic and polynomial division',
    problems=[(0, 'Factorise x^2 + 4.'), (6, '1+2i is a root of z^3-4z^2+9z-10. Find all roots.')],
    tags=['factorising over complex numbers', 'conjugate root theorem', 'complex roots', 'factor theorem', 'cubic equations', 'specialist maths', 'polynomials over C'],
    hashtags=['maths', 'specialistmaths', 'complexnumbers'])
THUMB = dict(title_a='COMPLEX ', title_b='FACTORS', pen='x² + 4 = ?', head='IT DOES <span class="hlwrap">SPLIT<b></b></span>', stamp_big='±2i', stamp_small='the roots')
SHORTS = [dict(title='x² + 4 does factorise #maths', scenes=[0, 1, 2], caption_hook='Use i.')]
