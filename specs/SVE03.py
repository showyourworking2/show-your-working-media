"""The scalar (dot) product (SVE03)."""
from lib import TICK, CROSS, hl, strike, frac, num, table, plot

ID = "SVE03"
TITLE = "The scalar (dot) product"
FOOTER = "Vectors"
def L(n, t, c="wl"): return '<div class="%s">' % c + num(n) + '<span class="pen">' + t + '</span></div>'
def P(t, c="pen huge"): return '<div class="%s">%s</div>' % (c, t)
def mono(t): return '<div class="mono">%s</div>' % t
def bad(t): return '<div class="mrow"><div class="wrong">' + CROSS + '<span class="pen">' + strike(t) + '</span></div></div>'
def good(t): return '<div class="mrow"><div class="right">' + TICK + '<span class="pen">' + t + '</span></div></div>'
def srow(a, b, c=""): return '<div class="srow"><span class="eq %s">%s</span><span class="sm">%s</span></div>' % (c, a, b)
SIGN = "And if you want more practice questions like these, the Show Your Working study guide for your course is linked below. See you in the next one."

SCENES = []
SCENES.append(dict(padtop=90, beats=['Here are two vectors: three i plus four j, and eight i minus six j.', "Are they at right angles? You don't need a diagram, or any trigonometry.", "One line of arithmetic says yes. By the end of this video you'll use the dot product to find any angle between vectors."],
  label='The hook', layout="center", els=[
  (0, 'up', '<div class="mono">Specialist · vectors</div>', None, ''),
  (0, 'pen', '<div class="pen big">3i + 4j and 8i − 6j: at 90°?</div>', 'three i plus four j', ''),
  (2, 'stamp', '<div class="tag">Yes: 24 − 24 = 0</div>', 'says yes', ''),]))
SCENES.append(dict(padtop=50, beats=['The dot product multiplies two vectors and gives a number, not a vector.', 'Multiply the i parts, multiply the j parts, and add.', "For two i plus j and i plus three j, that's two plus three, which is five."],
  label='The dot product', els=[
  (0, 'pen', '<div class="wl"><span class="num">1</span><span class="pen">vector · vector = a number</span></div>', 'gives a number', ''),
  (1, 'pen', '<div class="wl"><span class="num">2</span><span class="pen">a·b = a₁b₁ + a₂b₂</span></div>', 'and add', ''),
  (2, 'pen', '<div class="wl"><span class="num">3</span><span class="pen">(2i + j)·(i + 3j) = 2 + 3 = <span class="hlwrap"><span class="hlbar"></span>5</span></span></div>', 'which is five', ''),]))
SCENES.append(dict(padtop=60, beats=["There's a second formula. a dot b equals the magnitude of a, times the magnitude of b, times cos theta.", 'Theta is the angle between them when they start at the same point.', 'Rearrange it, and cos theta is the dot product over the product of the magnitudes.'],
  label='The angle form', els=[
  (0, 'pen', '<div class="wl"><span class="num">1</span><span class="pen">a·b = |a| |b| cos θ</span></div>', 'times cos theta', ''),
  (1, 'pen', '<div class="wl"><span class="num">2</span><span class="pen">θ: between them, tails together</span></div>', 'same point', ''),
  (2, 'pen', '<div class="wl"><span class="num">3</span><span class="pen">cos θ = a·b ÷ (|a| |b|)</span></div>', 'over the product', ''),]))
SCENES.append(dict(padtop=50, beats=['Back to two i plus j and i plus three j. The dot product was five.', 'The magnitudes are root five and root ten.', 'So cos theta is five over root fifty, which is one over root two.', 'The angle is forty five degrees.'],
  label='Finding an angle', els=[
  (0, 'up', '<div class="mono">a = 2i + j, b = i + 3j</div>', None, ''),
  (1, 'pen', '<div class="wl"><span class="num">1</span><span class="pen">|a| = √5, |b| = √10</span></div>', 'root five and', ''),
  (2, 'pen', '<div class="wl"><span class="num">2</span><span class="pen">cos θ = 5 ÷ √50 = 1 ÷ √2</span></div>', 'over root fifty', ''),
  (3, 'pen', '<div class="wl"><span class="num">3</span><span class="pen">θ = <span class="hlwrap"><span class="hlbar"></span>45°</span></span></div>', 'forty five', ''),]))
SCENES.append(dict(padtop=50, beats=['Back to the start. Cos of ninety degrees is zero.', 'So two non zero vectors are perpendicular exactly when their dot product is zero.', 'Three times eight is twenty four. Four times negative six is negative twenty four.', "Add them and you get zero, so they're at right angles."],
  label='Back to the hook', els=[
  (0, 'pen', '<div class="wl"><span class="num">1</span><span class="pen">cos 90° = 0</span></div>', 'is zero', ''),
  (1, 'pen', '<div class="wl"><span class="num">2</span><span class="pen">perpendicular ⇔ a·b = 0</span></div>', 'perpendicular exactly', ''),
  (2, 'pen', '<div class="wl"><span class="num">3</span><span class="pen">3×8 + 4×(−6) = 24 − 24</span></div>', 'twenty four', ''),
  (3, 'stamp', '<div class="answer"><span class="hlwrap"><span class="hlbar"></span>a·b = 0, so 90°</span></div>', 'right angles', ''),]))
SCENES.append(dict(padtop=60, beats=['You can use this to find unknowns. When is k i plus two j perpendicular to three i minus six j?', 'Set the dot product to zero: three k minus twelve is zero, so k is four.', 'Parallel is different. Parallel vectors are multiples of each other, like two i plus three j, and four i plus six j.'],
  label='Perpendicular and parallel', els=[
  (0, 'up', '<div class="mono">(ki + 2j) ⟂ (3i − 6j)</div>', None, ''),
  (1, 'pen', '<div class="wl"><span class="num">1</span><span class="pen">3k − 12 = 0</span></div>', 'Set the dot', ''),
  (1, 'pen', '<div class="wl"><span class="num">2</span><span class="pen">k = <span class="hlwrap"><span class="hlbar"></span>4</span></span></div>', 'k is four', ''),
  (2, 'pen', '<div class="wl"><span class="num">3</span><span class="pen">parallel: b = ka</span></div>', 'multiples of each', ''),
  (2, 'pen', '<div class="wl"><span class="num">4</span><span class="pen">2i + 3j ∥ 4i + 6j</span></div>', 'like two', ''),]))
SCENES.append(dict(padtop=110, beats=['Now, the mistakes that cost marks.', 'Mistake one. Writing the dot product as a vector.', 'Add the two products. The answer is just a number.', 'Mistake two. Thinking a zero dot product means a zero vector.', 'Two non zero vectors at right angles also give zero.'],
  label='Mistakes that cost marks', layout="mistakes", els=[
  (0, 'up', '<div class="mid mr">Mistakes that cost marks</div>', None, ''),
  (1, 'up', '<div class="mono gap">Mistake 1 · the answer type</div>', None, ''),
  (1, 'pen', '<div class="mrow"><div class="wrong">' + CROSS + '<span class="pen"><span class="strike">a·b = 2i + 3j<i></i></span></span></div></div>', 'as a vector', ''),
  (2, 'pen', '<div class="mrow"><div class="right">' + TICK + '<span class="pen">a·b = 2 + 3 = 5, a number</span></div></div>', 'just a number', ''),
  (3, 'up', '<div class="mono gap">Mistake 2 · zero</div>', None, ''),
  (3, 'pen', '<div class="mrow"><div class="wrong">' + CROSS + '<span class="pen"><span class="strike">a·b = 0 means a or b is zero<i></i></span></span></div></div>', 'means a zero', ''),
  (4, 'pen', '<div class="mrow"><div class="right">' + TICK + '<span class="pen">or they are perpendicular</span></div></div>', 'also give zero', ''),]))
SCENES.append(dict(padtop=40, beats=["Here's an exam style question. a is four i minus three j, and b is i plus seven j. Part a. Find the angle between them. Part b. Find m if m i plus six j is parallel to a.", 'Pause the video and have a go first.', 'Welcome back. The dot product is four minus twenty one, which is negative seventeen.', 'The magnitudes are five and root fifty, so theta is about one hundred and eighteen point seven degrees.', 'For parallel, the multiple is six over negative three, which is negative two. So m is negative eight.'],
  label='Exam-style question', pause=1, els=[
  (0, 'up', '<div class="qbox"><span class="tag small">Exam-style</span><span class="qtext">a = 4i − 3j, b = i + 7j. (a) Angle? (b) m so mi + 6j ∥ a?</span></div>', None, ''),
  (2, 'pen', '<div class="wl s"><span class="num">1</span><span class="pen">a·b = 4 − 21 = −17</span></div>', 'dot product is', ''),
  (3, 'pen', '<div class="wl s"><span class="num">2</span><span class="pen">cos θ = −17 ÷ (5√50)</span></div>', 'magnitudes are', ''),
  (3, 'pen', '<div class="wl s"><span class="num">3</span><span class="pen">(a) θ ≈ <span class="hlwrap"><span class="hlbar"></span>118.7°</span></span></div>', 'eighteen point seven', ''),
  (4, 'pen', '<div class="wl s"><span class="num">4</span><span class="pen">(b) m = (−2)(4) = <span class="hlwrap"><span class="hlbar"></span>−8</span></span></div>', 'm is negative', ''),]))
SCENES.append(dict(padtop=150, beats=['So, three things. The dot product is a number. It gives the angle through cos theta. And zero means perpendicular.', 'Next up is vector projections.', 'And if you want more practice questions like these, the Show Your Working study guide for your course is linked below. See you in the next one.'],
  label='Summary', layout="center", els=[
  (0, 'up', '<div class="srow"><span class="eq ">a·b</span><span class="sm">a number</span></div>', 'is a number', ''),
  (0, 'up', '<div class="srow"><span class="eq pn">cos θ</span><span class="sm">a·b over |a||b|</span></div>', 'through cos theta', ''),
  (0, 'up', '<div class="srow"><span class="eq mr">= 0</span><span class="sm">perpendicular</span></div>', 'means perpendicular', ''),
  (1, 'stamp', '<div class="tag gap">Next up: Projections →</div>', None, ''),]))
YT = dict(title='The Dot Product: Angles and Perpendicular Vectors',
    hook='The scalar (dot) product in both forms, the angle between two vectors, and tests for perpendicular and parallel vectors.',
    chapters=['Are they at 90 degrees?', 'The dot product', 'The angle form', 'Finding an angle', 'Back to the hook', 'Perpendicular and parallel', 'Common mistakes that cost marks', 'Exam-style question', 'Summary'],
    covered=['Dot product', 'Angle between vectors', 'Perpendicular vectors', 'Parallel vectors'],
    assumes='Vector components and magnitude',
    problems=[(0, 'Are 3i+4j and 8i-6j at right angles?'), (7, 'Find the angle between 4i-3j and i+7j.')],
    tags=['dot product', 'scalar product', 'angle between vectors', 'perpendicular vectors', 'parallel vectors', 'specialist maths', 'vectors'],
    hashtags=['maths', 'specialistmaths', 'vectors'])
THUMB = dict(title_a='DOT ', title_b='PRODUCT', pen='a·b = ?', head='ARE THEY <span class="hlwrap">90°<b></b></span>', stamp_big='= 0', stamp_small='so yes')
SHORTS = [dict(title='Right angle? One line of maths #maths', scenes=[0, 3, 4], caption_hook='No trig needed.')]
