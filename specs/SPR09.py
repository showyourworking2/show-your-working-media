"""Pigeonhole principle and inclusion–exclusion (SPR09)."""
from lib import TICK, CROSS, hl, strike, frac, num, table, plot

ID = "SPR09"
TITLE = "Pigeonhole principle and inclusion–exclusion"
FOOTER = "Proof & logic"
def L(n, t, c="wl"): return '<div class="%s">' % c + num(n) + '<span class="pen">' + t + '</span></div>'
def P(t, c="pen huge"): return '<div class="%s">%s</div>' % (c, t)
def mono(t): return '<div class="mono">%s</div>' % t
def bad(t): return '<div class="mrow"><div class="wrong">' + CROSS + '<span class="pen">' + strike(t) + '</span></div></div>'
def good(t): return '<div class="mrow"><div class="right">' + TICK + '<span class="pen">' + t + '</span></div></div>'
def srow(a, b, c=""): return '<div class="srow"><span class="eq %s">%s</span><span class="sm">%s</span></div>' % (c, a, b)
SIGN = "And if you want more practice questions like these, the Show Your Working study guide for your course is linked below. See you in the next one."

SCENES = []
SCENES.append(dict(padtop=90, beats=["Here's a promise about any group of thirteen people.", 'Do you need to ask when they were born?', "No. At least two of them share a birth month, guaranteed. By the end of this video you'll prove statements like that, and count overlapping groups without double counting."],
  label='The hook', layout="center", els=[
  (0, 'up', '<div class="mono">Proof & logic · counting</div>', None, ''),
  (0, 'pen', '<div class="pen big">13 people: same birth month?</div>', 'thirteen people', ''),
  (2, 'stamp', '<div class="tag">Guaranteed.</div>', 'guaranteed', ''),]))
SCENES.append(dict(padtop=60, beats=['This is the pigeonhole principle. Put more pigeons than holes, and some hole holds at least two.', 'Thirteen people are the pigeons, and twelve months are the holes.', 'More generally, with N objects in k boxes, some box holds at least N divided by k, rounded up.', 'So in a class of thirty, some month has at least thirty over twelve, rounded up, which is three birthdays.'],
  label='The pigeonhole principle', els=[
  (0, 'up', '<div class="mono">Pigeonhole principle</div>', None, ''),
  (0, 'up', '<div class="sm">more pigeons than holes → a hole with 2 or more</div>', 'more pigeons', ''),
  (1, 'pen', '<div class="wl"><span class="num">1</span><span class="pen">13 people, 12 months</span></div>', 'Thirteen people', ''),
  (2, 'pen', '<div class="wl"><span class="num">2</span><span class="pen">some box holds at least ⌈N ÷ k⌉</span></div>', 'More generally', ''),
  (3, 'pen', '<div class="wl"><span class="num">3</span><span class="pen">⌈30 ÷ 12⌉ = <span class="hlwrap"><span class="hlbar"></span>3</span></span></div>', 'class of thirty', ''),]))
SCENES.append(dict(padtop=70, beats=['A drawer has socks in three colours. You pull them out in the dark. How many guarantee a matching pair?', 'Think of the worst case. The first three could all be different.', 'The fourth must match one of them. So the answer is four.', "Guaranteed means it works in the worst case, not just when you're lucky."],
  label='Guaranteeing a match', els=[
  (0, 'up', '<div class="mono">3 colours of sock</div>', None, ''),
  (1, 'pen', '<div class="wl"><span class="num">1</span><span class="pen">worst case: 3 socks, all different</span></div>', 'worst case', ''),
  (2, 'pen', '<div class="wl"><span class="num">2</span><span class="pen">4th must match → <span class="hlwrap"><span class="hlbar"></span>4 socks</span></span></div>', 'The fourth', ''),
  (3, 'up', '<div class="sm gap">guaranteed = works in the worst case</div>', 'Guaranteed means', ''),]))
SCENES.append(dict(padtop=60, beats=['Now counting with overlaps. How many whole numbers from one to one hundred are divisible by two or by five?', 'There are fifty multiples of two, and twenty multiples of five.', 'But the multiples of ten were counted twice. There are ten of them.', 'Add, then subtract the overlap: fifty plus twenty minus ten is sixty.'],
  label='Inclusion–exclusion: two sets', els=[
  (0, 'up', '<div class="mono">1 to 100 · divisible by 2 or 5</div>', None, ''),
  (1, 'pen', '<div class="wl"><span class="num">1</span><span class="pen">A (×2): 50 · B (×5): 20</span></div>', 'fifty multiples', ''),
  (2, 'pen', '<div class="wl"><span class="num">2</span><span class="pen">|A ∩ B| = 10 (multiples of 10)</span></div>', 'counted twice', ''),
  (3, 'pen', '<div class="wl"><span class="num">3</span><span class="pen">|A ∪ B| = 50 + 20 − 10 = <span class="hlwrap"><span class="hlbar"></span>60</span></span></div>', 'Add, then', ''),]))
SCENES.append(dict(padtop=50, beats=['With three sets, add the singles, subtract the pairs, then add back the triple.', 'Divisible by two, three or five. The singles are fifty, thirty three and twenty.', 'The pairs are multiples of six, ten and fifteen: sixteen, ten and six.', 'The triple is multiples of thirty, and there are three.', 'So the total is one hundred and three, minus thirty two, plus three, which is seventy four.'],
  label='Three sets', els=[
  (0, 'up', '<div class="pen big">singles − pairs + triple</div>', 'add the singles', ''),
  (1, 'pen', '<div class="wl"><span class="num">1</span><span class="pen">singles: 50 + 33 + 20 = 103</span></div>', 'The singles', ''),
  (2, 'pen', '<div class="wl"><span class="num">2</span><span class="pen">pairs: 16 + 10 + 6 = 32</span></div>', 'The pairs', ''),
  (3, 'pen', '<div class="wl"><span class="num">3</span><span class="pen">triple: 3</span></div>', 'The triple', ''),
  (4, 'pen', '<div class="wl"><span class="num">4</span><span class="pen">103 − 32 + 3 = <span class="hlwrap"><span class="hlbar"></span>74</span></span></div>', 'So the total', ''),]))
SCENES.append(dict(padtop=60, beats=["Counting one thing two ways also proves identities. Here's Pascal's rule.", 'Choosing r people from n can be done in n choose r ways.', 'Now pick one person, Alex. Either Alex is in the group, or not.', 'If Alex is in, choose the other r minus one from n minus one. If not, choose all r from n minus one.', "Those cases don't overlap, so add them. That proves the identity."],
  label='A combinatorial identity', els=[
  (0, 'up', '<div class="mono">Pascal\'s rule</div>', None, ''),
  (1, 'pen', '<div class="pen big"><sup>n</sup>C<sub>r</sub> = <sup>n−1</sup>C<sub>r−1</sub> + <sup>n−1</sup>C<sub>r</sub></div>', 'n choose r ways', ''),
  (3, 'pen', '<div class="wl"><span class="num">1</span><span class="pen">Alex in: <sup>n−1</sup>C<sub>r−1</sub></span></div>', 'Alex is in', ''),
  (3, 'pen', '<div class="wl"><span class="num">2</span><span class="pen">Alex out: <sup>n−1</sup>C<sub>r</sub></span></div>', 'If not', ''),
  (4, 'pen', '<div class="wl"><span class="num">3</span><span class="pen">check: <sup>5</sup>C<sub>2</sub> = 4 + 6 = <span class="hlwrap"><span class="hlbar"></span>10</span></span></div>', 'add them', ''),]))
SCENES.append(dict(padtop=110, beats=['Now, the mistakes that cost marks.', 'Mistake one. Answering what might happen, instead of what must happen.', 'Use the worst case, then add one more.', 'Mistake two. Forgetting to add back the triple overlap.', 'It was added three times and removed three times, so add it once.'],
  label='Mistakes that cost marks', layout="mistakes", els=[
  (0, 'up', '<div class="mid mr">Mistakes that cost marks</div>', None, ''),
  (1, 'up', '<div class="mono gap">Mistake 1 · worst case</div>', None, ''),
  (1, 'pen', '<div class="mrow"><div class="wrong">' + CROSS + '<span class="pen"><span class="strike">2 socks might match → answer 2<i></i></span></span></div></div>', 'what might happen', ''),
  (2, 'pen', '<div class="mrow"><div class="right">' + TICK + '<span class="pen">4 socks guarantee a pair</span></div></div>', 'worst case', ''),
  (3, 'up', '<div class="mono gap">Mistake 2 · overlaps</div>', None, ''),
  (3, 'pen', '<div class="mrow"><div class="wrong">' + CROSS + '<span class="pen"><span class="strike">|A ∪ B ∪ C| = singles − pairs<i></i></span></span></div></div>', 'add back the triple', ''),
  (4, 'pen', '<div class="mrow"><div class="right">' + TICK + '<span class="pen">singles − pairs + triple</span></div></div>', 'add it once', ''),]))
SCENES.append(dict(padtop=40, beats=["Here's an exam style question. Part a. How many people guarantee that at least four share a birth month? Part b. How many integers from one to two hundred are divisible by three or by seven?", 'Pause the video and have a go first.', "Welcome back. In the worst case, every month has three people. That's thirty six, so one more makes thirty seven.", 'For part b, there are sixty six multiples of three, twenty eight multiples of seven, and nine multiples of twenty one.', 'Sixty six plus twenty eight minus nine is eighty five.'],
  label='Exam-style question', pause=1, els=[
  (0, 'up', '<div class="qbox"><span class="tag small">Exam-style</span><span class="qtext">(a) People needed so 4 share a birth month? (b) 1 to 200 divisible by 3 or 7?</span></div>', None, ''),
  (2, 'pen', '<div class="wl s"><span class="num">1</span><span class="pen">(a) 12 × 3 = 36, then +1</span></div>', 'worst case', ''),
  (2, 'pen', '<div class="wl s"><span class="num">2</span><span class="pen">answer: <span class="hlwrap"><span class="hlbar"></span>37 people</span></span></div>', 'thirty seven', ''),
  (3, 'pen', '<div class="wl s"><span class="num">3</span><span class="pen">(b) 66, 28, overlap 9</span></div>', 'For part b', ''),
  (4, 'pen', '<div class="wl s"><span class="num">4</span><span class="pen">66 + 28 − 9 = <span class="hlwrap"><span class="hlbar"></span>85</span></span></div>', 'eighty five', ''),]))
SCENES.append(dict(padtop=150, beats=['So, three things. For pigeonhole, decide what the boxes are. For guarantees, use the worst case. And for overlaps, add singles, subtract pairs, add back triples.', 'Next up is number systems: rational and irrational numbers.', 'And if you want more practice questions like these, the Show Your Working study guide for your course is linked below. See you in the next one.'],
  label='Summary', layout="center", els=[
  (0, 'up', '<div class="srow"><span class="eq ">boxes</span><span class="sm">choose them first</span></div>', 'what the boxes', ''),
  (0, 'up', '<div class="srow"><span class="eq pn">worst</span><span class="sm">case, then one more</span></div>', 'worst case', ''),
  (0, 'up', '<div class="srow"><span class="eq mr">∪</span><span class="sm">singles − pairs + triples</span></div>', 'add back triples', ''),
  (1, 'stamp', '<div class="tag gap">Next up: Number systems →</div>', None, ''),]))
YT = dict(title='Pigeonhole Principle and Inclusion-Exclusion',
    hook='The pigeonhole principle, inclusion-exclusion for two and three sets, and proving a combinatorial identity by counting two ways.',
    chapters=['13 people and birth months', 'The pigeonhole principle', 'Guaranteeing a match', 'Two sets', 'Three sets', "Pascal's rule", 'Common mistakes that cost marks', 'Exam-style question', 'Summary'],
    covered=['The pigeonhole principle', 'Worst-case counting', 'Inclusion-exclusion', "Pascal's rule"],
    assumes='basic combinations',
    problems=[(0, 'Why must two of 13 people share a birth month?'), (7, 'How many integers from 1 to 200 are divisible by 3 or 7?')],
    tags=['pigeonhole principle', 'inclusion exclusion principle', 'combinatorics', 'counting principles', 'specialist maths', 'extension 1 maths', 'pascals identity'],
    hashtags=['maths', 'specialistmaths', 'combinatorics'])
THUMB = dict(title_a='PIGEON', title_b='HOLES', pen='13 people, 12 months', head='SAME <span class="hlwrap">MONTH<b></b></span>', stamp_big='100%', stamp_small='certain')
SHORTS = [dict(title='13 people: two share a birth month #maths', scenes=[0, 1, 2], caption_hook='Think about the worst case.')]
