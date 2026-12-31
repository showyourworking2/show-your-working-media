"""Reciprocal trig functions (STR03)."""
from lib import TICK, CROSS, hl, strike, frac, num, table, plot

ID = "STR03"
TITLE = "Reciprocal trig functions"
FOOTER = "Further trigonometry"
def L(n, t, c="wl"): return '<div class="%s">' % c + num(n) + '<span class="pen">' + t + '</span></div>'
def P(t, c="pen huge"): return '<div class="%s">%s</div>' % (c, t)
def mono(t): return '<div class="mono">%s</div>' % t
def bad(t): return '<div class="mrow"><div class="wrong">' + CROSS + '<span class="pen">' + strike(t) + '</span></div></div>'
def good(t): return '<div class="mrow"><div class="right">' + TICK + '<span class="pen">' + t + '</span></div></div>'
def srow(a, b, c=""): return '<div class="srow"><span class="eq %s">%s</span><span class="sm">%s</span></div>' % (c, a, b)
SIGN = "And if you want more practice questions like these, the Show Your Working study guide for your course is linked below. See you in the next one."

SCENES = []
SCENES.append(dict(padtop=210, beats=['Solve sec x equals one half. It looks like any other trig equation.', 'So you find two angles and move on, right?', 'There are none. By the end of this video you will know why, and you will meet all three reciprocal functions, their asymptotes and their identities.'],
  label='The hook', layout="center", els=[
  (0, 'up', '<div class="mono">Specialist · trigonometry</div>', None, ''),
  (0, 'pen', '<div class="pen big">solve sec x = ½</div>', 'Solve sec', ''),
  (1, 'pen', '<div class="pen huge"><span class="strike">two solutions<i></i></span></div>', 'two angles', ''),
  (2, 'stamp', '<div class="tag">no solutions</div>', 'There are none', ''),]))
SCENES.append(dict(padtop=190, beats=['Sec x is one on cos x. Cosec x is one on sine x. Cot x is cos x on sine x.', 'Each one is undefined wherever its denominator is zero.'],
  label='Definitions', els=[
  (0, 'pen', '<div class="wl"><span class="num">1</span><span class="pen">sec x = 1/cos x</span></div>', 'Sec x', ''),
  (0, 'pen', '<div class="wl"><span class="num">2</span><span class="pen">cosec x = 1/sin x</span></div>', 'Cosec x', ''),
  (0, 'pen', '<div class="wl"><span class="num">3</span><span class="pen">cot x = cos x / sin x</span></div>', 'Cot x', ''),
  (1, 'pen', '<div class="wl"><span class="num">4</span><span class="pen">undefined: denominator 0</span></div>', 'denominator', ''),]))
SCENES.append(dict(padtop=190, beats=['Sec x has asymptotes where cos x is zero, at pi on two, plus any multiple of pi.', 'Cosec x and cot x have asymptotes where sine x is zero, at every multiple of pi.', 'Sec and cosec never take values strictly between negative one and one.'],
  label='Asymptotes and range', els=[
  (0, 'pen', '<div class="wl"><span class="num">1</span><span class="pen">sec: x = π/2 + kπ, k ∈ ℤ</span></div>', 'cos x is zero', ''),
  (1, 'pen', '<div class="wl"><span class="num">2</span><span class="pen">cosec, cot: x = kπ, k ∈ ℤ</span></div>', 'sine x is zero', ''),
  (2, 'pen', '<div class="wl"><span class="num">3</span><span class="pen">sec, cosec: y ≤ −1 or y ≥ 1</span></div>', 'never take', ''),]))
SCENES.append(dict(padtop=190, beats=['Start with sine squared plus cos squared equals one.', 'Divide every term by cos squared, and you get tan squared plus one equals sec squared.', 'Divide by sine squared instead, and you get one plus cot squared equals cosec squared.'],
  label='Identities', els=[
  (0, 'pen', '<div class="wl"><span class="num">1</span><span class="pen">sin²x + cos²x = 1</span></div>', 'sine squared', ''),
  (1, 'pen', '<div class="wl"><span class="num">2</span><span class="pen">tan²x + 1 = <span class="hlwrap"><span class="hlbar"></span>sec²x</span></span></div>', 'tan squared', ''),
  (2, 'pen', '<div class="wl"><span class="num">3</span><span class="pen">1 + cot²x = <span class="hlwrap"><span class="hlbar"></span>cosec²x</span></span></div>', 'cot squared', ''),]))
SCENES.append(dict(padtop=190, beats=['Sec x equals one half means cos x equals two.', 'Cos x is never bigger than one, so there are no solutions.', 'Now try sec x equals two, from zero to two pi. That means cos x is one half, so x is pi on three, or five pi on three.'],
  label='Back to the hook', els=[
  (0, 'pen', '<div class="wl"><span class="num">1</span><span class="pen">sec x = ½ → cos x = 2</span></div>', 'means cos', ''),
  (1, 'pen', '<div class="wl"><span class="num">2</span><span class="pen">no solutions</span></div>', 'never bigger', ''),
  (2, 'pen', '<div class="wl"><span class="num">3</span><span class="pen">sec x = 2 → cos x = ½</span></div>', 'Now try', ''),
  (2, 'pen', '<div class="wl"><span class="num">4</span><span class="pen">x = π/3, 5π/3</span></div>', 'pi on three', ''),]))
SCENES.append(dict(padtop=110, beats=['Now, the mistakes that cost marks.', 'Mistake one. Pairing sec with sine.', 'Sec goes with cos.', 'Mistake two. Reading inverse cos as sec.', 'Inverse cos gives an angle. Sec is one on cos.'],
  label='Mistakes that cost marks', layout="mistakes", els=[
  (0, 'up', '<div class="mid mr">Mistakes that cost marks</div>', None, ''),
  (1, 'up', '<div class="mono gap">Mistake 1 · which ratio</div>', None, ''),
  (1, 'pen', '<div class="mrow"><div class="wrong">' + CROSS + '<span class="pen"><span class="strike">sec x = 1/sin x<i></i></span></span></div></div>', 'with sine', ''),
  (2, 'pen', '<div class="mrow"><div class="right">' + TICK + '<span class="pen">sec x = 1/cos x</span></div></div>', 'goes with', ''),
  (3, 'up', '<div class="mono gap">Mistake 2 · notation</div>', None, ''),
  (3, 'pen', '<div class="mrow"><div class="wrong">' + CROSS + '<span class="pen"><span class="strike">cos⁻¹x = sec x<i></i></span></span></div></div>', 'as sec', ''),
  (4, 'pen', '<div class="mrow"><div class="right">' + TICK + '<span class="pen">sec x = 1/cos x, cos⁻¹x is the inverse</span></div></div>', 'gives an angle', ''),]))
SCENES.append(dict(padtop=100, beats=['Here is an exam style question. Solve tan squared x, plus sec x, equals one, for x from zero to two pi.', 'Pause the video and have a go first.', 'Welcome back. Replace tan squared with sec squared minus one. That gives sec squared plus sec, minus two, equals zero.', 'It factorises, so sec x is one, or negative two.', 'So x is zero, two pi on three, four pi on three, or two pi.'],
  label='Exam-style question', pause=1, els=[
  (0, 'up', '<div class="qbox"><span class="tag small">Exam-style</span><span class="qtext">Solve tan²x + sec x = 1 for 0 ≤ x ≤ 2π.</span></div>', None, ''),
  (2, 'pen', '<div class="wl s"><span class="num">1</span><span class="pen">sec²x + sec x − 2 = 0</span></div>', 'That gives', ''),
  (3, 'pen', '<div class="wl s"><span class="num">2</span><span class="pen">sec x = 1 or −2</span></div>', 'factorises', ''),
  (3, 'pen', '<div class="wl s"><span class="num">3</span><span class="pen">cos x = 1 or −½</span></div>', 'negative two', ''),
  (4, 'pen', '<div class="wl s"><span class="num">4</span><span class="pen">x = <span class="hlwrap"><span class="hlbar"></span>0, 2π/3, 4π/3, 2π</span></span></div>', 'So x', ''),]))
SCENES.append(dict(padtop=170, beats=['So, three things. Flip cos, sine or tan. Asymptotes sit where the denominator is zero. And tan squared plus one equals sec squared.', 'Next up is inverse trig functions.', 'And if you want more practice questions like these, the Show Your Working study guide for your course is linked below. See you in the next one.'],
  label='Summary', layout="center", els=[
  (0, 'up', '<div class="srow"><span class="eq ">1/cos = sec</span><span class="sm">flip</span></div>', 'Flip cos', ''),
  (0, 'up', '<div class="srow"><span class="eq pn">÷ 0</span><span class="sm">asymptote</span></div>', 'denominator', ''),
  (0, 'up', '<div class="srow"><span class="eq mr" style="font-size:56px;white-space:nowrap">tan² + 1 = sec²</span><span class="sm">identity</span></div>', 'plus one', ''),
  (1, 'stamp', '<div class="tag gap">Next up: Inverse trig →</div>', None, ''),]))
YT = dict(title='Sec, Cosec and Cot: Asymptotes and Identities',
    hook='Meet the reciprocal trig functions: their definitions, asymptotes, identities and how to solve equations with them.',
    chapters=['The impossible equation', 'Definitions', 'Asymptotes and range', 'Identities', 'Back to the hook', 'Common mistakes that cost marks', 'Exam-style question', 'Summary'],
    covered=['sec, cosec and cot', 'Asymptotes and range', 'Reciprocal identities', 'Solving equations'],
    assumes='the unit circle',
    problems=[(0, 'How many solutions does sec x = one half have?'), (6, 'Solve tan squared x plus sec x equals one.')],
    tags=['sec cosec cot', 'reciprocal trig functions', 'trig identities', 'trig equations', 'asymptotes', 'specialist maths', 'trigonometry'],
    hashtags=['maths', 'specialistmaths', 'trigonometry'])
THUMB = dict(title_a='SEC ', title_b='AND COSEC', pen='sec x = ½', head='SOLVE <span class="hlwrap">IT<b></b></span>', stamp_big='0', stamp_small='solutions')
SHORTS = [dict(title='This trig equation has no solutions #maths', scenes=[0, 1, 4], caption_hook='Flip it first.')]
