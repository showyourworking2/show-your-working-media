"""Equations of planes (SVE10)."""
from lib import TICK, CROSS, hl, strike, frac, num, table, plot

ID = "SVE10"
TITLE = "Equations of planes"
FOOTER = "Vectors"
def L(n, t, c="wl"): return '<div class="%s">' % c + num(n) + '<span class="pen">' + t + '</span></div>'
def P(t, c="pen huge"): return '<div class="%s">%s</div>' % (c, t)
def mono(t): return '<div class="mono">%s</div>' % t
def bad(t): return '<div class="mrow"><div class="wrong">' + CROSS + '<span class="pen">' + strike(t) + '</span></div></div>'
def good(t): return '<div class="mrow"><div class="right">' + TICK + '<span class="pen">' + t + '</span></div></div>'
def srow(a, b, c=""): return '<div class="srow"><span class="eq %s">%s</span><span class="sm">%s</span></div>' % (c, a, b)
SIGN = "And if you want more practice questions like these, the Show Your Working study guide for your course is linked below. See you in the next one."

SCENES = []
SCENES.append(dict(padtop=90, beats=['In three dimensions, what shape is x plus y equals one?', 'A straight line, right?', "No. It's a whole plane. By the end of this video you'll write planes, intersect them, and find distances to them."],
  label='The hook', layout="center", els=[
  (0, 'up', '<div class="mono">Specialist · vectors</div>', None, ''),
  (0, 'pen', '<div class="pen big">x + y = 1 in 3D</div>', 'what shape', ''),
  (1, 'pen', '<div class="pen huge"><span class="strike">a line<i></i></span></div>', 'A straight line', ''),
  (2, 'stamp', '<div class="tag">a plane</div>', 'whole plane', ''),]))
SCENES.append(dict(padtop=50, beats=['In two dimensions it is a line. But in three, z can be anything.', 'Stack that line at every height and you get a vertical wall: a plane.'],
  label='Back to the hook', els=[
  (0, 'pen', '<div class="wl"><span class="num">1</span><span class="pen">2D: x + y = 1 is a line</span></div>', 'two dimensions', ''),
  (0, 'pen', '<div class="wl"><span class="num">2</span><span class="pen">3D: z is free</span></div>', 'anything', ''),
  (1, 'pen', '<div class="wl"><span class="num">3</span><span class="pen">so it\'s a <span class="hlwrap"><span class="hlbar"></span>plane</span></span></div>', 'vertical wall', ''),]))
SCENES.append(dict(padtop=50, beats=['A plane is fixed by a point, and a normal vector n, at right angles to it.', "In Cartesian form it's a x plus b y plus c z equals d, where a, b, c is the normal.", 'Through one, two, three, with normal two, one, two: two x plus y plus two z equals ten.'],
  label='Normal form', els=[
  (0, 'pen', '<div class="wl"><span class="num">1</span><span class="pen">point + normal n</span></div>', 'normal vector', ''),
  (1, 'pen', '<div class="wl"><span class="num">2</span><span class="pen">ax + by + cz = d, n = (a,b,c)</span></div>', 'Cartesian', ''),
  (2, 'pen', '<div class="wl"><span class="num">3</span><span class="pen">d = 2 + 2 + 6 = 10</span></div>', 'Through', ''),
  (2, 'pen', '<div class="wl"><span class="num">4</span><span class="pen"><span class="hlwrap"><span class="hlbar"></span>2x + y + 2z = 10</span></span></div>', 'two x plus', ''),]))
SCENES.append(dict(padtop=60, beats=['To meet a line, substitute it in. The line t, t, t gives five t equals ten, so the point is two, two, two.', "Two planes that aren't parallel meet in a line. Take x plus y plus z equals six, and x minus y plus z equals two.", 'Subtract: two y equals four, so y is two and x plus z is four. The line is t, two, four minus t.'],
  label='Where they meet', els=[
  (0, 'pen', '<div class="wl"><span class="num">1</span><span class="pen">5t = 10, point (2,2,2)</span></div>', 'five t', ''),
  (1, 'pen', '<div class="wl"><span class="num">2</span><span class="pen">x + y + z = 6, x − y + z = 2</span></div>', 'Take x', ''),
  (2, 'pen', '<div class="wl"><span class="num">3</span><span class="pen">y = 2, x + z = 4</span></div>', 'Subtract', ''),
  (2, 'pen', '<div class="wl"><span class="num">4</span><span class="pen">line: <span class="hlwrap"><span class="hlbar"></span>(t, 2, 4 − t)</span></span></div>', 'The line is', ''),]))
SCENES.append(dict(padtop=60, beats=['The distance from a point to a plane: put the point into a x plus b y plus c z, minus d.', 'Take the absolute value, and divide by the length of the normal.', "From the origin to our plane, that's ten on three."],
  label='Distance to a plane', els=[
  (0, 'pen', '<div class="wl"><span class="num">1</span><span class="pen">distance = |ax + by + cz − d| / |n|</span></div>', 'put the point', ''),
  (2, 'pen', '<div class="wl"><span class="num">2</span><span class="pen">origin: |0 − 10| / 3</span></div>', 'From the origin', ''),
  (2, 'pen', '<div class="wl"><span class="num">3</span><span class="pen">= <span class="hlwrap"><span class="hlbar"></span>10/3</span></span></div>', 'ten on', ''),]))
SCENES.append(dict(padtop=110, beats=['Now, the mistakes that cost marks.', 'Mistake one. Putting d into the normal.', 'The normal only takes the coefficients of x, y and z.', 'Mistake two. Forgetting to divide.', 'Divide by the length of the normal.'],
  label='Mistakes that cost marks', layout="mistakes", els=[
  (0, 'up', '<div class="mid mr">Mistakes that cost marks</div>', None, ''),
  (1, 'up', '<div class="mono gap">Mistake 1 · the normal</div>', None, ''),
  (1, 'pen', '<div class="mrow"><div class="wrong">' + CROSS + '<span class="pen"><span class="strike">2x − y = 5: n = (2,−1,5)<i></i></span></span></div></div>', 'into the normal', ''),
  (2, 'pen', '<div class="mrow"><div class="right">' + TICK + '<span class="pen">n = (2,−1,0)</span></div></div>', 'only takes', ''),
  (3, 'up', '<div class="mono gap">Mistake 2 · the length</div>', None, ''),
  (3, 'pen', '<div class="mrow"><div class="wrong">' + CROSS + '<span class="pen"><span class="strike">distance = |ax + by + cz − d|<i></i></span></span></div></div>', 'Forgetting', ''),
  (4, 'pen', '<div class="mrow"><div class="right">' + TICK + '<span class="pen">divide by |n|</span></div></div>', 'Divide by', ''),]))
SCENES.append(dict(padtop=40, beats=["Here's an exam style question. Find the distance from P, three, one, two, to the plane two x minus two y plus z equals three.", 'Pause the video and have a go first.', 'Welcome back. Substituting gives six minus two plus two, minus three, which is three.', 'The normal has length three.', 'So the distance is three divided by three, which is one.'],
  label='Exam-style question', pause=1, els=[
  (0, 'up', '<div class="qbox"><span class="tag small">Exam-style</span><span class="qtext">Find the distance from P(3,1,2) to 2x − 2y + z = 3.</span></div>', None, ''),
  (2, 'pen', '<div class="wl s"><span class="num">1</span><span class="pen">6 − 2 + 2 − 3 = 3</span></div>', 'Substituting', ''),
  (3, 'pen', '<div class="wl s"><span class="num">2</span><span class="pen">|n| = √(4 + 4 + 1) = 3</span></div>', 'normal has', ''),
  (4, 'pen', '<div class="wl s"><span class="num">3</span><span class="pen">distance = 3/3 = <span class="hlwrap"><span class="hlbar"></span>1</span></span></div>', 'distance is', ''),]))
SCENES.append(dict(padtop=150, beats=['So, three things. A plane needs a point and a normal. Substitute to find where things meet. And divide by the length of the normal for distance.', 'Next up is vector calculus.', 'And if you want more practice questions like these, the Show Your Working study guide for your course is linked below. See you in the next one.'],
  label='Summary', layout="center", els=[
  (0, 'up', '<div class="srow"><span class="eq ">n</span><span class="sm">normal</span></div>', 'point and a normal', ''),
  (0, 'up', '<div class="srow"><span class="eq pn">substitute</span><span class="sm">intersections</span></div>', 'things meet', ''),
  (0, 'up', '<div class="srow"><span class="eq mr">÷ |n|</span><span class="sm">distance</span></div>', 'for distance', ''),
  (1, 'stamp', '<div class="tag gap">Next up: Vector calculus →</div>', None, ''),]))
YT = dict(title='Equations of Planes: Normals, Intersections, Distance',
    hook='Cartesian equations of planes from a point and a normal, line and plane intersections, and the distance from a point to a plane.',
    chapters=['What shape is x + y = 1?', 'Back to the hook', 'Normal form', 'Where they meet', 'Distance to a plane', 'Common mistakes that cost marks', 'Exam-style question', 'Summary'],
    covered=['Equations of planes', 'Line and plane intersections', 'Plane and plane intersections', 'Distance from a point'],
    assumes='3D vectors, dot and cross product',
    problems=[(0, 'What shape is x + y = 1 in 3D?'), (6, 'Find the distance from a point to a plane.')],
    tags=['equation of a plane', 'normal vector', 'distance point to plane', 'intersection of planes', 'cartesian form', 'specialist maths', 'vectors 3d'],
    hashtags=['maths', 'specialistmaths', 'vectors'])
THUMB = dict(title_a='EQUATIONS ', title_b='OF PLANES', pen='x + y = 1', head='NOT A <span class="hlwrap">LINE<b></b></span>', stamp_big='plane', stamp_small='in 3D')
SHORTS = [dict(title="x + y = 1 isn't a line in 3D #maths", scenes=[0, 1, 2], caption_hook="It's a whole wall.")]
