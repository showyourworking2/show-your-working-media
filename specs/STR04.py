"""Inverse trig functions (STR04)."""
from lib import TICK, CROSS, hl, strike, frac, num, table, plot

ID = "STR04"
TITLE = "Inverse trig functions"
FOOTER = "Further trigonometry"
def L(n, t, c="wl"): return '<div class="%s">' % c + num(n) + '<span class="pen">' + t + '</span></div>'
def P(t, c="pen huge"): return '<div class="%s">%s</div>' % (c, t)
def mono(t): return '<div class="mono">%s</div>' % t
def bad(t): return '<div class="mrow"><div class="wrong">' + CROSS + '<span class="pen">' + strike(t) + '</span></div></div>'
def good(t): return '<div class="mrow"><div class="right">' + TICK + '<span class="pen">' + t + '</span></div></div>'
def srow(a, b, c=""): return '<div class="srow"><span class="eq %s">%s</span><span class="sm">%s</span></div>' % (c, a, b)
SIGN = "And if you want more practice questions like these, the Show Your Working study guide for your course is linked below. See you in the next one."

SCENES = []
SCENES.append(dict(padtop=210, beats=['What is inverse sine of sine of five pi on six?', 'Surely the two cancel, and you get five pi on six.', 'They do not. By the end of this video you will know why, and you will handle all three inverse trig functions.'],
  label='The hook', layout="center", els=[
  (0, 'up', '<div class="mono">Specialist · trigonometry</div>', None, ''),
  (0, 'pen', '<div class="pen big">sin⁻¹(sin 5π/6)</div>', 'inverse sine', ''),
  (1, 'pen', '<div class="pen huge"><span class="strike">5π/6<i></i></span></div>', 'Surely the', ''),
  (2, 'stamp', '<div class="tag">π/6</div>', 'They do not', ''),]))
SCENES.append(dict(padtop=190, beats=['A function needs to be one to one to have an inverse. Sine repeats, so we keep only part of it.', 'Sine keeps negative pi on two to pi on two.', 'Cos keeps zero to pi. Tan keeps negative pi on two to pi on two, without the ends.'],
  label='Restricting the domain', els=[
  (0, 'pen', '<div class="wl"><span class="num">1</span><span class="pen">inverse needs one to one</span></div>', 'one to one', ''),
  (1, 'pen', '<div class="wl"><span class="num">2</span><span class="pen">sin: [−π/2, π/2]</span></div>', 'Sine keeps', ''),
  (2, 'pen', '<div class="wl"><span class="num">3</span><span class="pen">cos: [0, π]</span></div>', 'Cos keeps', ''),
  (2, 'pen', '<div class="wl"><span class="num">4</span><span class="pen">tan: (−π/2, π/2)</span></div>', 'Tan keeps', ''),]))
SCENES.append(dict(padtop=190, beats=['Domain and range swap. Inverse sine takes inputs from negative one to one, and gives angles from negative pi on two to pi on two.', 'Inverse cos takes the same inputs, and gives angles from zero to pi.', 'Inverse tan takes any real number, and gives angles strictly between negative pi on two and pi on two. Its graph has horizontal asymptotes at those two values.'],
  label='Domains and ranges', els=[
  (0, 'pen', '<div class="wl"><span class="num">1</span><span class="pen">sin⁻¹: [−1, 1] → [−π/2, π/2]</span></div>', 'Inverse sine', ''),
  (1, 'pen', '<div class="wl"><span class="num">2</span><span class="pen">cos⁻¹: [−1, 1] → [0, π]</span></div>', 'Inverse cos', ''),
  (2, 'pen', '<div class="wl"><span class="num">3</span><span class="pen">tan⁻¹: ℝ → (−π/2, π/2)</span></div>', 'Inverse tan', ''),]))
SCENES.append(dict(padtop=190, beats=['Sine of five pi on six is one half.', 'Inverse sine must answer between negative pi on two and pi on two. So the answer is pi on six.', 'In the same way, inverse cos of negative one half is two pi on three.'],
  label='Back to the hook', els=[
  (0, 'pen', '<div class="wl"><span class="num">1</span><span class="pen">sin(5π/6) = ½</span></div>', 'one half', ''),
  (1, 'pen', '<div class="wl"><span class="num">2</span><span class="pen">sin⁻¹(½) = <span class="hlwrap"><span class="hlbar"></span>π/6</span></span></div>', 'pi on six', ''),
  (2, 'pen', '<div class="wl"><span class="num">3</span><span class="pen">cos⁻¹(−½) = 2π/3</span></div>', 'inverse cos', ''),]))
SCENES.append(dict(padtop=190, beats=['For y equals two inverse sine of x minus one, the input x minus one stays between negative one and one.', 'So x runs from zero to two, and y runs from negative pi to pi.', 'To find cos of inverse sine of three fifths, draw a triangle with opposite three and hypotenuse five. The other side is four, so the answer is four fifths.'],
  label='Transforming and simplifying', els=[
  (0, 'pen', '<div class="wl"><span class="num">1</span><span class="pen">y = 2 sin⁻¹(x − 1)</span></div>', 'For y', ''),
  (1, 'pen', '<div class="wl"><span class="num">2</span><span class="pen">domain [0, 2], range [−π, π]</span></div>', 'x runs', ''),
  (2, 'pen', '<div class="wl"><span class="num">3</span><span class="pen">sides 3, 4, 5</span></div>', 'triangle', ''),
  (2, 'pen', '<div class="wl"><span class="num">4</span><span class="pen">cos(sin⁻¹(3/5)) = 4/5</span></div>', 'four fifths', ''),]))
SCENES.append(dict(padtop=110, beats=['Now, the mistakes that cost marks.', 'Mistake one. Reading the negative one as a power.', 'One on sine is cosec, not inverse sine.', 'Mistake two. A negative angle for inverse cos.', 'Inverse cos only gives angles from zero to pi.'],
  label='Mistakes that cost marks', layout="mistakes", els=[
  (0, 'up', '<div class="mid mr">Mistakes that cost marks</div>', None, ''),
  (1, 'up', '<div class="mono gap">Mistake 1 · notation</div>', None, ''),
  (1, 'pen', '<div class="mrow"><div class="wrong">' + CROSS + '<span class="pen"><span class="strike">sin⁻¹x = 1/sin x<i></i></span></span></div></div>', 'as a power', ''),
  (2, 'pen', '<div class="mrow"><div class="right">' + TICK + '<span class="pen">1/sin x = cosec x</span></div></div>', 'is cosec', ''),
  (3, 'up', '<div class="mono gap">Mistake 2 · the range</div>', None, ''),
  (3, 'pen', '<div class="mrow"><div class="wrong">' + CROSS + '<span class="pen"><span class="strike">cos⁻¹(−½) = −π/3<i></i></span></span></div></div>', 'negative angle', ''),
  (4, 'pen', '<div class="mrow"><div class="right">' + TICK + '<span class="pen">cos⁻¹(−½) = 2π/3</span></div></div>', 'only gives', ''),]))
SCENES.append(dict(padtop=100, beats=['Here is an exam style question. State the domain and range of y equals three inverse cos of two x.', 'Pause the video and have a go first.', 'Welcome back. Two x must lie between negative one and one.', 'So x lies between negative one half and one half.', 'Inverse cos runs from zero to pi, so y runs from zero to three pi.'],
  label='Exam-style question', pause=1, els=[
  (0, 'up', '<div class="qbox"><span class="tag small">Exam-style</span><span class="qtext">State the domain and range of y = 3 cos⁻¹(2x).</span></div>', None, ''),
  (2, 'pen', '<div class="wl s"><span class="num">1</span><span class="pen">−1 ≤ 2x ≤ 1</span></div>', 'must lie', ''),
  (3, 'pen', '<div class="wl s"><span class="num">2</span><span class="pen">domain: <span class="hlwrap"><span class="hlbar"></span>[−½, ½]</span></span></div>', 'So x', ''),
  (4, 'pen', '<div class="wl s"><span class="num">3</span><span class="pen">range: <span class="hlwrap"><span class="hlbar"></span>[0, 3π]</span></span></div>', 'three pi', ''),]))
SCENES.append(dict(padtop=170, beats=['So, three things. Restrict before you invert. Every answer must sit in the range. And the negative one means inverse, not reciprocal.', 'Next up is polar form.', 'And if you want more practice questions like these, the Show Your Working study guide for your course is linked below. See you in the next one.'],
  label='Summary', layout="center", els=[
  (0, 'up', '<div class="srow"><span class="eq ">one to one</span><span class="sm">restrict</span></div>', 'Restrict before', ''),
  (0, 'up', '<div class="srow"><span class="eq pn">check range</span><span class="sm">answers</span></div>', 'in the range', ''),
  (0, 'up', '<div class="srow"><span class="eq mr">sin⁻¹ ≠ cosec</span><span class="sm">notation</span></div>', 'not reciprocal', ''),
  (1, 'stamp', '<div class="tag gap">Next up: Polar form →</div>', None, ''),]))
YT = dict(title='Inverse Trig Functions: Domains, Ranges and Values',
    hook='Learn why trig functions are restricted, the domain and range of each inverse, exact values and simplifying.',
    chapters=['The cancelling trap', 'Restricting the domain', 'Domains and ranges', 'Back to the hook', 'Transforming and simplifying', 'Common mistakes that cost marks', 'Exam-style question', 'Summary'],
    covered=['Restricted domains', 'Domain and range', 'Exact values', 'Simplifying expressions'],
    assumes='exact trig values',
    problems=[(0, 'What is inverse sine of sine of five pi on six?'), (6, 'Find the domain and range of three inverse cos of two x.')],
    tags=['inverse trig functions', 'arcsin', 'arccos', 'arctan', 'domain and range', 'specialist maths', 'extension 1'],
    hashtags=['maths', 'specialistmaths', 'trigonometry'])
THUMB = dict(title_a='INVERSE ', title_b='TRIG', pen='sin⁻¹(sin 5π/6)', head='NOT <span class="hlwrap">5π/6<b></b></span>', stamp_big='π/6', stamp_small='answer')
SHORTS = [dict(title='These do not cancel #maths', scenes=[0, 1, 3], caption_hook='Check the range.')]
