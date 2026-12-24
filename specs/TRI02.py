"""Bearings (true and compass) (TRI02)."""
from lib import TICK, CROSS, hl, strike, frac, num, table, plot

ID = "TRI02"
TITLE = "Bearings (true and compass)"
FOOTER = "Trigonometry"
def L(n, t, c="wl"): return '<div class="%s">' % c + num(n) + '<span class="pen">' + t + '</span></div>'
def P(t, c="pen huge"): return '<div class="%s">%s</div>' % (c, t)
def mono(t): return '<div class="mono">%s</div>' % t
def bad(t): return '<div class="mrow"><div class="wrong">' + CROSS + '<span class="pen">' + strike(t) + '</span></div></div>'
def good(t): return '<div class="mrow"><div class="right">' + TICK + '<span class="pen">' + t + '</span></div></div>'
def srow(a, b, c=""): return '<div class="srow"><span class="eq %s">%s</span><span class="sm">%s</span></div>' % (c, a, b)
SIGN = "And if you want more practice questions like these, the Show Your Working study guide for your course is linked below. See you in the next one."

SCENES = []
SCENES.append(dict(padtop=50, beats=['A boat sails six kilometres on a bearing of zero four zero degrees, then eight kilometres on a bearing of one three zero.', 'How far is it from where it started, and which way should it head to get home?', "Ten kilometres, on a bearing of two seven three. By the end of this video you'll solve problems like this from a diagram."],
  label='The hook', layout="center", els=[
  (0, 'up', '<div class="mono">Trigonometry · bearings</div>', None, ''),
  (0, 'up', '<svg width="600" height="450" viewBox="0 -30 600 450"><line x1="110" y1="260" x2="110" y2="170" stroke="#222" stroke-width="3" stroke-dasharray="8 6"/><text x="110" y="160" text-anchor="middle" font-size="30" font-weight="700" fill="#222">N</text><line x1="233.41522105981554" y1="112.91946692115621" x2="233.41522105981554" y2="22.919466921156214" stroke="#222" stroke-width="3" stroke-dasharray="8 6"/><text x="233.41522105981554" y="12.919466921156214" text-anchor="middle" font-size="30" font-weight="700" fill="#222">N</text><line x1="110" y1="260" x2="233" y2="113" stroke="#1F3A7A" stroke-width="6"/><circle cx="233" cy="113" r="8" fill="#1F3A7A"/><line x1="233" y1="113" x2="430" y2="277" stroke="#1F3A7A" stroke-width="6"/><circle cx="430" cy="277" r="8" fill="#1F3A7A"/><line x1="110" y1="260" x2="430" y2="277" stroke="#7A1F3D" stroke-width="6"/><circle cx="430" cy="277" r="8" fill="#7A1F3D"/><text x="216" y="200" text-anchor="middle" font-size="32" font-weight="700" fill="#1F3A7A">6 km</text><text x="376" y="183" text-anchor="middle" font-size="32" font-weight="700" fill="#1F3A7A">8 km</text><text x="80" y="270" text-anchor="middle" font-size="32" font-weight="700" fill="#1F3A7A">S</text><text x="460" y="287" text-anchor="middle" font-size="32" font-weight="700" fill="#1F3A7A">F</text></svg>', 'boat sails', ''),
  (1, 'pen', '<div class="pen big">distance? bearing home?</div>', 'How far', ''),
  (2, 'stamp', '<div class="tag">10 km on 273°</div>', 'Ten kilometres', ''),]))
SCENES.append(dict(padtop=60, beats=['A true bearing is measured clockwise from north.', "It's always written with three figures. So forty degrees is zero four zero.", 'East is zero nine zero, south is one eight zero, and west is two seven zero.'],
  label='True bearings', els=[
  (0, 'up', '<div class="mono">True (three-figure) bearings</div>', None, ''),
  (0, 'pen', '<div class="wl"><span class="num">1</span><span class="pen">clockwise from north</span></div>', 'clockwise', ''),
  (1, 'pen', '<div class="wl"><span class="num">2</span><span class="pen">three figures: 040°</span></div>', 'three figures', ''),
  (2, 'pen', '<div class="wl"><span class="num">3</span><span class="pen">E 090° · S 180° · W 270°</span></div>', 'East is', ''),
  (0, 'up', '<svg width="480" height="400" viewBox="0 0 480 400"><line x1="220" y1="240" x2="220" y2="150" stroke="#222" stroke-width="3" stroke-dasharray="8 6"/><text x="220" y="140" text-anchor="middle" font-size="30" font-weight="700" fill="#222">N</text><line x1="220" y1="240" x2="335" y2="336" stroke="#1F3A7A" stroke-width="6"/><circle cx="335" cy="336" r="8" fill="#1F3A7A"/><text x="330" y="190" text-anchor="middle" font-size="32" font-weight="700" fill="#1F3A7A">130°</text><path d="M220 200 A40 40 0 0 1 251 266" fill="none" stroke="#1F3A7A" stroke-width="4"/></svg>', None, ''),]))
SCENES.append(dict(padtop=60, beats=['A compass bearing starts from north or south, then turns towards east or west.', 'North forty east is the same as zero four zero.', "For one three zero, start at south. One eighty minus one thirty is fifty, so it's south fifty east.", "For two twenty, it's south forty west. And three twenty is north forty west."],
  label='Compass bearings', els=[
  (0, 'up', '<div class="mono">Compass bearings</div>', None, ''),
  (0, 'up', '<div class="sm">start at N or S, turn to E or W</div>', 'starts from', ''),
  (1, 'pen', '<div class="wl"><span class="num">1</span><span class="pen">040° = N40°E</span></div>', 'North forty', ''),
  (2, 'pen', '<div class="wl"><span class="num">2</span><span class="pen">130° = S50°E</span></div>', 'south fifty', ''),
  (3, 'pen', '<div class="wl"><span class="num">3</span><span class="pen">220° = S40°W</span></div>', 'south forty', ''),
  (3, 'pen', '<div class="wl"><span class="num">4</span><span class="pen">320° = N40°W</span></div>', 'north forty', ''),]))
SCENES.append(dict(padtop=60, beats=['The back bearing is the direction for the return trip.', 'If the bearing is less than one hundred and eighty, add one hundred and eighty.', "If it's one hundred and eighty or more, subtract one hundred and eighty.", 'So the back bearing of zero four zero is two two zero. And the back bearing of three ten is one three zero.'],
  label='Back bearings', els=[
  (0, 'up', '<div class="mono">Back bearings</div>', None, ''),
  (1, 'pen', '<div class="wl"><span class="num">1</span><span class="pen">under 180°: add 180°</span></div>', 'add one hundred', ''),
  (2, 'pen', '<div class="wl"><span class="num">2</span><span class="pen">180° or more: subtract 180°</span></div>', 'subtract', ''),
  (3, 'pen', '<div class="wl"><span class="num">3</span><span class="pen">040° → 220°</span></div>', 'back bearing of zero', ''),
  (3, 'pen', '<div class="wl"><span class="num">4</span><span class="pen">310° → 130°</span></div>', 'three ten', ''),]))
SCENES.append(dict(padtop=50, beats=['Back to the boat. The first leg is on zero four zero, the second on one three zero. They differ by ninety degrees, so the turn is a right angle.', 'Pythagoras gives the distance: the square root of six squared plus eight squared, which is ten kilometres.', "The angle at the start, between the first leg and the line to the finish, has tan equal to eight over six. That's about fifty three point one degrees.", 'So the finish is on a bearing of forty plus fifty three, about zero nine three from the start.', 'To get home, add one hundred and eighty: about two seven three.'],
  label='Back to the hook', els=[
  (0, 'up', '<svg width="600" height="450" viewBox="0 -30 600 450"><line x1="110" y1="260" x2="110" y2="170" stroke="#222" stroke-width="3" stroke-dasharray="8 6"/><text x="110" y="160" text-anchor="middle" font-size="30" font-weight="700" fill="#222">N</text><line x1="233.41522105981554" y1="112.91946692115621" x2="233.41522105981554" y2="22.919466921156214" stroke="#222" stroke-width="3" stroke-dasharray="8 6"/><text x="233.41522105981554" y="12.919466921156214" text-anchor="middle" font-size="30" font-weight="700" fill="#222">N</text><line x1="110" y1="260" x2="233" y2="113" stroke="#1F3A7A" stroke-width="6"/><circle cx="233" cy="113" r="8" fill="#1F3A7A"/><line x1="233" y1="113" x2="430" y2="277" stroke="#1F3A7A" stroke-width="6"/><circle cx="430" cy="277" r="8" fill="#1F3A7A"/><line x1="110" y1="260" x2="430" y2="277" stroke="#7A1F3D" stroke-width="6"/><circle cx="430" cy="277" r="8" fill="#7A1F3D"/><text x="216" y="200" text-anchor="middle" font-size="32" font-weight="700" fill="#1F3A7A">6 km</text><text x="376" y="183" text-anchor="middle" font-size="32" font-weight="700" fill="#1F3A7A">8 km</text><text x="80" y="270" text-anchor="middle" font-size="32" font-weight="700" fill="#1F3A7A">S</text><text x="460" y="287" text-anchor="middle" font-size="32" font-weight="700" fill="#1F3A7A">F</text></svg>', None, ''),
  (0, 'pen', '<div class="wl"><span class="num">1</span><span class="pen">130° − 040° = 90°</span></div>', 'right angle', ''),
  (1, 'pen', '<div class="wl"><span class="num">2</span><span class="pen">d = √(6² + 8²) = 10 km</span></div>', 'Pythagoras', ''),
  (2, 'pen', '<div class="wl"><span class="num">3</span><span class="pen">tan θ = 8 ÷ 6 → θ ≈ 53.1°</span></div>', 'fifty three point one', ''),
  (3, 'pen', '<div class="wl"><span class="num">4</span><span class="pen">040° + 53.1° ≈ 093°</span></div>', 'zero nine three', ''),
  (4, 'stamp', '<div class="answer"><span class="hlwrap"><span class="hlbar"></span>home: 273°</span></div>', 'two seven three', ''),]))
SCENES.append(dict(padtop=60, beats=['Another one. You walk five kilometres on a bearing of zero six zero. How far north and how far east have you gone?', 'Draw the right angled triangle. The angle from north is sixty degrees.', 'North is the adjacent side: five cos sixty, which is two point five kilometres.', 'East is the opposite side: five sine sixty, about four point three three kilometres.'],
  label='Example: north and east', els=[
  (0, 'up', '<div class="mono">5 km on 060°</div>', None, ''),
  (1, 'up', '<svg width="460" height="340" viewBox="0 0 460 340"><path d="M80 300 L80 125 L383 125 Z" fill="none" stroke="#1F3A7A" stroke-width="6"/><path d="M80 260 A40 40 0 0 1 115 280" fill="none" stroke="#222" stroke-width="3"/><path d="M80 147 L102 147 L102 125" fill="none" stroke="#222" stroke-width="3"/><g font-size="30" font-weight="700" fill="#222" text-anchor="middle"><text x="112" y="250">60°</text><text x="260" y="245">5 km</text><text x="40" y="220">north</text><text x="230" y="108">east</text></g></svg>', 'Draw the right', ''),
  (1, 'pen', '<div class="wl"><span class="num">1</span><span class="pen">angle from north = 60°</span></div>', 'angle from north', ''),
  (2, 'pen', '<div class="wl"><span class="num">2</span><span class="pen">north = 5 cos 60° = <span class="hlwrap"><span class="hlbar"></span>2.5 km</span></span></div>', 'five cos', ''),
  (3, 'pen', '<div class="wl"><span class="num">3</span><span class="pen">east = 5 sin 60° ≈ <span class="hlwrap"><span class="hlbar"></span>4.33 km</span></span></div>', 'five sine', ''),]))
SCENES.append(dict(padtop=110, beats=['Now, the mistakes that cost marks.', 'Mistake one. Measuring anticlockwise, or from the east like in graphs.', 'Bearings start at north and go clockwise.', 'Mistake two. Writing only two figures.', 'A true bearing has three figures, so write zero four zero.'],
  label='Mistakes that cost marks', layout="mistakes", els=[
  (0, 'up', '<div class="mid mr">Mistakes that cost marks</div>', None, ''),
  (1, 'up', '<div class="mono gap">Mistake 1 · direction</div>', None, ''),
  (1, 'pen', '<div class="mrow"><div class="wrong">' + CROSS + '<span class="pen"><span class="strike">anticlockwise from north<i></i></span></span></div></div>', 'anticlockwise', ''),
  (2, 'pen', '<div class="mrow"><div class="right">' + TICK + '<span class="pen">clockwise from north</span></div></div>', 'start at north', ''),
  (3, 'up', '<div class="mono gap">Mistake 2 · format</div>', None, ''),
  (3, 'pen', '<div class="mrow"><div class="wrong">' + CROSS + '<span class="pen"><span class="strike">bearing 40°<i></i></span></span></div></div>', 'two figures', ''),
  (4, 'pen', '<div class="mrow"><div class="right">' + TICK + '<span class="pen">bearing 040°</span></div></div>', 'zero four zero', ''),]))
SCENES.append(dict(padtop=30, beats=["Here's an exam style question. From A, town B is twelve kilometres away on a bearing of zero seven zero. From B, town C is five kilometres away on a bearing of one six zero. Part a. Find the distance from A to C. Part b. Find the bearing of C from A.", 'Pause the video and have a go first.', "Welcome back. One six zero minus zero seven zero is ninety, so there's a right angle at B.", 'The distance is the square root of twelve squared plus five squared, which is thirteen kilometres.', 'The angle at A has tan equal to five over twelve, about twenty two point six degrees. So the bearing of C is seventy plus twenty two point six, about zero nine three.'],
  label='Exam-style question', pause=1, els=[
  (0, 'up', '<div class="qbox"><span class="tag small">Exam-style</span><span class="qtext">B is 12 km from A on 070°. C is 5 km from B on 160°. (a) AC? (b) Bearing of C from A?</span></div>', None, ''),
  (0, 'up', '<svg width="560" height="330" viewBox="0 -55 560 330"><line x1="90" y1="200" x2="90" y2="110" stroke="#222" stroke-width="3" stroke-dasharray="8 6"/><text x="90" y="100" text-anchor="middle" font-size="30" font-weight="700" fill="#222">N</text><line x1="428.289343482927" y1="76.87274840275923" x2="428.289343482927" y2="-13.127251597240772" stroke="#222" stroke-width="3" stroke-dasharray="8 6"/><text x="428.289343482927" y="-23.12725159724077" text-anchor="middle" font-size="30" font-weight="700" fill="#222">N</text><line x1="90" y1="200" x2="428" y2="77" stroke="#1F3A7A" stroke-width="6"/><circle cx="428" cy="77" r="8" fill="#1F3A7A"/><line x1="428" y1="77" x2="480" y2="218" stroke="#1F3A7A" stroke-width="6"/><circle cx="480" cy="218" r="8" fill="#1F3A7A"/><line x1="90" y1="200" x2="480" y2="218" stroke="#7A1F3D" stroke-width="6"/><circle cx="480" cy="218" r="8" fill="#7A1F3D"/><text x="259" y="114" text-anchor="middle" font-size="32" font-weight="700" fill="#1F3A7A">12 km</text><text x="504" y="147" text-anchor="middle" font-size="32" font-weight="700" fill="#1F3A7A">5 km</text><text x="62" y="210" text-anchor="middle" font-size="32" font-weight="700" fill="#1F3A7A">A</text><text x="458" y="77" text-anchor="middle" font-size="32" font-weight="700" fill="#1F3A7A">B</text><text x="508" y="232" text-anchor="middle" font-size="32" font-weight="700" fill="#1F3A7A">C</text></svg>', None, ''),
  (2, 'pen', '<div class="wl s"><span class="num">1</span><span class="pen">right angle at B</span></div>', 'Welcome back', ''),
  (3, 'pen', '<div class="wl s"><span class="num">2</span><span class="pen">(a) AC = √(12² + 5²) = 13 km</span></div>', 'The distance', ''),
  (4, 'pen', '<div class="wl s"><span class="num">3</span><span class="pen">tan A = 5 ÷ 12 → A ≈ 22.6°</span></div>', 'angle at A', ''),
  (4, 'pen', '<div class="wl s"><span class="num">4</span><span class="pen">(b) 070° + 22.6° ≈ <span class="hlwrap"><span class="hlbar"></span>093°</span></span></div>', 'So the bearing', ''),]))
SCENES.append(dict(padtop=150, beats=['So, three things. True bearings go clockwise from north and have three figures. A back bearing differs by one hundred and eighty. And always draw a diagram with a north line at each turn.', "Next up is area of land, using traverse and offset surveys.", 'And if you want more practice questions like these, the Show Your Working study guide for your course is linked below. See you in the next one.'],
  label='Summary', layout="center", els=[
  (0, 'up', '<div class="srow"><span class="eq ">040°</span><span class="sm">clockwise, three figures</span></div>', 'clockwise', ''),
  (0, 'up', '<div class="srow"><span class="eq pn">± 180°</span><span class="sm">back bearing</span></div>', 'back bearing', ''),
  (0, 'up', '<div class="srow"><span class="eq mr">N</span><span class="sm">draw it at each turn</span></div>', 'north line', ''),
  (1, 'stamp', '<div class="tag gap">Next up: Traverse and offset surveys →</div>', None, ''),]))
YT = dict(title="Bearings: True, Compass and Back Bearings",
    hook="Bearings in trigonometry: three-figure and compass bearings, back bearings, drawing the diagram and solving navigation problems.",
    chapters=["The boat problem", "True bearings", "Compass bearings", "Back bearings", "Back to the boat", "North and east distances", "Common mistakes that cost marks", "Exam-style question", "Summary"],
    covered=["Three-figure bearings", "Compass bearings", "Back bearings", "Navigation problems"],
    assumes="right-angled trigonometry",
    problems=[(0, "6 km on 040° then 8 km on 130°. How far and which way home?"), (7, "Find the distance and bearing of C from A.")],
    tags=["bearings", "true bearings", "compass bearings", "back bearing", "trigonometry bearings", "navigation maths", "general maths"],
    hashtags=["maths", "trigonometry", "bearings"])
THUMB = dict(title_a="BEARINGS ", title_b="EASY", pen="040° then 130°", head='WAY <span class="hlwrap">HOME?<b></b></span>', stamp_big="273°", stamp_small="10 km")
SHORTS = [dict(title="Which bearing gets the boat home? #maths", scenes=[0, 4], caption_hook="Right angle, then Pythagoras.")]
