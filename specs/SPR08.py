"""Graph theory proofs (SPR08)."""
from lib import TICK, CROSS, hl, strike, frac, num, table, plot

ID = "SPR08"
TITLE = "Graph theory proofs"
FOOTER = "Proof and logic"
def L(n, t, c="wl"): return '<div class="%s">' % c + num(n) + '<span class="pen">' + t + '</span></div>'
def P(t, c="pen huge"): return '<div class="%s">%s</div>' % (c, t)
def mono(t): return '<div class="mono">%s</div>' % t
def bad(t): return '<div class="mrow"><div class="wrong">' + CROSS + '<span class="pen">' + strike(t) + '</span></div></div>'
def good(t): return '<div class="mrow"><div class="right">' + TICK + '<span class="pen">' + t + '</span></div></div>'
def srow(a, b, c=""): return '<div class="srow"><span class="eq %s">%s</span><span class="sm">%s</span></div>' % (c, a, b)
SIGN = "And if you want more practice questions like these, the Show Your Working study guide for your course is linked below. See you in the next one."

SCENES = []
SCENES.append(dict(padtop=90, beats=['Nine people are at a party. Can every person shake hands with exactly three others?', 'Nine is plenty of people, so surely you can arrange it.', 'You cannot. By the end of this video you will prove it, and a few other facts about graphs.'],
  label='The hook', layout="center", els=[
  (0, 'up', '<div class="mono">Specialist · graph theory</div>', None, ''),
  (0, 'pen', '<div class="pen big">9 people, 3 handshakes each</div>', 'exactly three', ''),
  (1, 'pen', '<div class="pen huge"><span class="strike">easy to arrange<i></i></span></div>', 'surely you', ''),
  (2, 'stamp', '<div class="tag">impossible</div>', 'You cannot', ''),]))
SCENES.append(dict(padtop=40, beats=['A graph is a set of vertices joined by edges. The degree of a vertex is the number of edges at it.', 'Every edge has two ends, so it adds exactly two to the total degree.', 'So the sum of the degrees is twice the number of edges. It is always even.'],
  label='Handshaking lemma', els=[
  (0, 'pen', '<div class="wl"><span class="num">1</span><span class="pen">degree = edges at a vertex</span></div>', 'degree of', ''),
  (1, 'pen', '<div class="wl"><span class="num">2</span><span class="pen">each edge adds 2</span></div>', 'two ends', ''),
  (2, 'pen', '<div class="wl"><span class="num">3</span><span class="pen">sum of degrees = <span class="hlwrap"><span class="hlbar"></span>2E</span></span></div>', 'twice', ''),]))
SCENES.append(dict(padtop=50, beats=['Nine people with three handshakes each gives a degree sum of twenty seven.', 'Twenty seven is odd, but the sum must be even. So it is impossible.', 'In general, the number of vertices with odd degree is always even.'],
  label='Back to the hook', els=[
  (0, 'pen', '<div class="wl"><span class="num">1</span><span class="pen">9 × 3 = 27</span></div>', 'twenty seven', ''),
  (1, 'pen', '<div class="wl"><span class="num">2</span><span class="pen">odd, so impossible</span></div>', 'is odd', ''),
  (2, 'pen', '<div class="wl"><span class="num">3</span><span class="pen">odd-degree vertices: an even number</span></div>', 'In general', ''),]))
SCENES.append(dict(padtop=50, beats=['A tree is a connected graph with no cycles. A tree with n vertices has n minus one edges.', 'Prove it by induction. One vertex has no edges.', 'A bigger tree has a leaf. Remove the leaf and its edge, and you have a smaller tree.', 'By the induction assumption, that smaller tree has n minus two edges, so putting the leaf back gives n minus one.'],
  label='Trees', els=[
  (0, 'pen', '<div class="wl"><span class="num">1</span><span class="pen">tree: connected, no cycles</span></div>', 'A tree is', ''),
  (1, 'pen', '<div class="wl"><span class="num">2</span><span class="pen">n = 1: 0 edges ✓</span></div>', 'One vertex', ''),
  (2, 'pen', '<div class="wl"><span class="num">3</span><span class="pen">remove a leaf</span></div>', 'Remove the', ''),
  (3, 'pen', '<div class="wl"><span class="num">4</span><span class="pen">(n − 2) + 1 = <span class="hlwrap"><span class="hlbar"></span>n − 1</span></span></div>', 'putting the leaf', ''),]))
SCENES.append(dict(padtop=50, beats=['A planar graph can be drawn with no edges crossing. If it is connected, v minus e plus f equals two.', 'A cube graph has eight vertices, twelve edges and six faces. That gives two.', 'For a simple connected planar graph with at least three vertices, e is at most three v minus six.', 'The complete graph on five vertices has ten edges, but the limit is nine. So it is not planar.'],
  label='Planar graphs', els=[
  (0, 'pen', '<div class="wl"><span class="num">1</span><span class="pen">Euler: v − e + f = 2</span></div>', 'v minus e', ''),
  (1, 'pen', '<div class="wl"><span class="num">2</span><span class="pen">cube: 8 − 12 + 6 = 2</span></div>', 'cube graph', ''),
  (2, 'pen', '<div class="wl"><span class="num">3</span><span class="pen">simple planar: e ≤ 3v − 6</span></div>', 'at most', ''),
  (3, 'pen', '<div class="wl"><span class="num">4</span><span class="pen">K₅: 10 > 9, not planar</span></div>', 'ten edges', ''),]))
SCENES.append(dict(padtop=60, beats=['Two graphs are isomorphic if you can relabel one to get the other, keeping every edge.', 'The complement of a graph has exactly the edges that are missing.', 'Together they make the complete graph, with n times n minus one on two edges.'],
  label='Isomorphism and complements', els=[
  (0, 'pen', '<div class="wl"><span class="num">1</span><span class="pen">isomorphic: same graph, relabelled</span></div>', 'relabel', ''),
  (1, 'pen', '<div class="wl"><span class="num">2</span><span class="pen">complement: the missing edges</span></div>', 'complement', ''),
  (2, 'pen', '<div class="wl"><span class="num">3</span><span class="pen">e + e′ = n(n − 1)/2</span></div>', 'Together', ''),]))
SCENES.append(dict(padtop=110, beats=['Now, the mistakes that cost marks.', 'Mistake one. Matching degrees and stopping there.', 'Different graphs can have the same degrees.', 'Mistake two. Using the edge limit backwards.', 'Passing the test does not prove a graph is planar.'],
  label='Mistakes that cost marks', layout="mistakes", els=[
  (0, 'up', '<div class="mid mr">Mistakes that cost marks</div>', None, ''),
  (1, 'up', '<div class="mono gap">Mistake 1 · isomorphism</div>', None, ''),
  (1, 'pen', '<div class="mrow"><div class="wrong">' + CROSS + '<span class="pen"><span class="strike">same degrees ⇒ isomorphic<i></i></span></span></div></div>', 'Matching degrees', ''),
  (2, 'pen', '<div class="mrow"><div class="right">' + TICK + '<span class="pen">same degrees is only necessary</span></div></div>', 'Different graphs', ''),
  (3, 'up', '<div class="mono gap">Mistake 2 · planarity</div>', None, ''),
  (3, 'pen', '<div class="mrow"><div class="wrong">' + CROSS + '<span class="pen"><span class="strike">e ≤ 3v − 6 ⇒ planar<i></i></span></span></div></div>', 'backwards', ''),
  (4, 'pen', '<div class="mrow"><div class="right">' + TICK + '<span class="pen">planar ⇒ e ≤ 3v − 6</span></div></div>', 'does not prove', ''),]))
SCENES.append(dict(padtop=40, beats=['Here is an exam style question. A connected planar graph has six vertices, each of degree four. How many faces does it have?', 'Pause the video and have a go first.', 'Welcome back. The degree sum is twenty four, so there are twelve edges.', 'Euler gives six minus twelve plus f equals two.', 'So f is eight.'],
  label='Exam-style question', pause=1, els=[
  (0, 'up', '<div class="qbox"><span class="tag small">Exam-style</span><span class="qtext">Connected planar graph, 6 vertices, each of degree 4. How many faces?</span></div>', None, ''),
  (2, 'pen', '<div class="wl s"><span class="num">1</span><span class="pen">2E = 24, E = 12</span></div>', 'degree sum', ''),
  (3, 'pen', '<div class="wl s"><span class="num">2</span><span class="pen">6 − 12 + f = 2</span></div>', 'Euler gives', ''),
  (4, 'pen', '<div class="wl s"><span class="num">3</span><span class="pen">f = <span class="hlwrap"><span class="hlbar"></span>8</span></span></div>', 'So f', ''),]))
SCENES.append(dict(padtop=150, beats=['So, three things. Degrees add to twice the edges. A tree has one less edge than vertices. And connected planar graphs obey the Euler formula.', 'Next up is logic.', 'And if you want more practice questions like these, the Show Your Working study guide for your course is linked below. See you in the next one.'],
  label='Summary', layout="center", els=[
  (0, 'up', '<div class="srow"><span class="eq ">Σ deg = 2E</span><span class="sm">handshaking</span></div>', 'twice the edges', ''),
  (0, 'up', '<div class="srow"><span class="eq pn">E = n − 1</span><span class="sm">trees</span></div>', 'one less edge', ''),
  (0, 'up', '<div class="srow"><span class="eq mr">v − e + f = 2</span><span class="sm">connected planar</span></div>', 'Euler formula', ''),
  (1, 'stamp', '<div class="tag gap">Next up: Logic →</div>', None, ''),]))
YT = dict(title='Graph Theory Proofs: Handshaking, Trees, Planar Graphs',
    hook='Prove the handshaking lemma, count edges in a tree, use the Euler formula for planar graphs, and tell graphs apart.',
    chapters=['The party puzzle', 'Handshaking lemma', 'Back to the hook', 'Trees', 'Planar graphs', 'Isomorphism and complements', 'Common mistakes that cost marks', 'Exam-style question', 'Summary'],
    covered=['Handshaking lemma', 'Proofs about trees', 'Planar graphs and the Euler formula', 'Isomorphism and complements'],
    assumes='proof by induction',
    problems=[(0, 'Can nine people each shake hands with exactly three others?'), (7, 'How many faces does the planar graph have?')],
    tags=['graph theory', 'handshaking lemma', 'planar graphs', 'euler formula', 'trees', 'specialist maths', 'proof'],
    hashtags=['maths', 'specialistmaths', 'graphtheory'])
THUMB = dict(title_a='GRAPH ', title_b='PROOFS', pen='9 people, 3 each', head='IS IT <span class="hlwrap">POSSIBLE?<b></b></span>', stamp_big='27', stamp_small='odd')
SHORTS = [dict(title='This handshake party is impossible #maths', scenes=[0, 1, 2], caption_hook='Count the ends.')]
