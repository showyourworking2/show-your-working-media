"""Modelling with trig functions (TRG07)."""
import math
from lib import TICK, CROSS, hl, strike, frac, num, graph

ID = "TRG07"
TITLE = "Modelling with trig functions"
FOOTER = "Trig functions"

PI = math.pi
import re
def ifr(a, b):
    a = a.strip(); b = b.strip()
    if re.search(r'[ +−\-]', a): a = '(' + a + ')'
    if re.search(r'[ +−\-]', b): b = '(' + b + ')'
    return a + '/' + b

SCENES = []
SCENES.append(dict(padtop=150, beats=["A Ferris wheel is forty metres across, and its centre is twenty two metres above the ground. It turns once every ten minutes, and you get on at the bottom.", "How high are you after four minutes?", "You don't need to draw the wheel or use triangles. By the end of this video you'll write the rule for this in four numbers, and answer it in one line."],
  label="The hook", layout="center", els=[
  (0, "up",  '<div class="mono">Exam favourite · trig model</div>', None, ""),
  (0, "pen", '<div class="pen big2">diameter 40 m · centre 22 m up</div>', "forty metres across", ""),
  (0, "pen", '<div class="pen big2">1 turn every 10 min · start at the bottom</div>', "It turns once", ""),
  (1, "pen", '<div class="pen huge">h(4) = ?</div>', "after four minutes", ""),
  (2, "stamp", '<div class="tag">Four numbers. One line.</div>', "in four numbers", ""),]))
SCENES.append(dict(padtop=90, beats=["Anything that goes up and down on a regular cycle can be modelled with y equals a cos n t, plus c. Tides, daylight hours, temperatures, Ferris wheels.", "C is the centre line, halfway between the maximum and the minimum. So c equals max plus min, over two.", "A is the amplitude, the distance from the centre line to the top. A equals max minus min, over two.", "N comes from the period, the time for one full cycle. N equals two pi over the period.", "And the fourth number is where the cycle starts. That decides between cos, negative cos, or sin."],
  label="The four numbers", layout="center", els=[
  (0, "up",  '<div class="mono">The model</div>', None, ""),
  (0, "pen", '<div class="pen huge">y = a cos(nt) + c</div>', "y equals a cos n t", ""),
  (1, "pen", '<div class="wl">' + num(1) + '<span class="pen">centre: c = ' + ifr('max + min', '2') + '</span></div>', "c equals max plus min", ""),
  (2, "pen", '<div class="wl">' + num(2) + '<span class="pen">amplitude: a = ' + ifr('max − min', '2') + '</span></div>', "A equals max minus min", ""),
  (3, "pen", '<div class="wl">' + num(3) + '<span class="pen">' + hl('n = ' + ifr('2π', 'period')) + '</span></div>', "N equals two pi", ""),
  (4, "pen", '<div class="wl">' + num(4) + '<span class="pen">the start: cos, −cos or sin</span></div>', "where the cycle starts", ""),]))
SCENES.append(dict(padtop=50, beats=["Here's how to pick the function from where the cycle starts.", "If it starts at the top, at a maximum, use cos.", "If it starts at the bottom, at a minimum, use negative cos.", "And if it starts on the centre line going up, use sin."],
  label="Where does it start?", layout="cards", els=[
  (0, "up",  '<div class="mid">Where does it start?</div>', None, ""),
  (1, "card", '<div class="card"><div class="eq">cos</div>' + graph("c1", 470, 140, (-0.3, 6.6), (-1.5, 1.5), [(math.cos, "ink")], points=[(0, 1)]) + '<div class="pen sm2">starts at the top</div></div>', None, ""),
  (2, "card", '<div class="card"><div class="eq pn">−cos</div>' + graph("c2", 470, 140, (-0.3, 6.6), (-1.5, 1.5), [(lambda t: -math.cos(t), "blue")], points=[(0, -1)]) + '<div class="pen sm2">starts at the bottom</div></div>', None, ""),
  (3, "card", '<div class="card"><div class="eq mr">sin</div>' + graph("c3", 470, 140, (-0.3, 6.6), (-1.5, 1.5), [(math.sin, "maroon")], points=[(0, 0)]) + '<div class="pen sm2 mr">middle, going up</div></div>', None, ""),]))
SCENES.append(dict(padtop=70, beats=["Example one. At a harbour, high tide is five metres deep at midnight, and the next low tide is one metre deep at six a m. Model the depth d metres, t hours after midnight.", "Centre line: five plus one, over two, is three. Amplitude: five minus one, over two, is two.", "High to low takes six hours, so a full cycle, high to high, is twelve hours. N is two pi over twelve, which is pi on six.", "It starts at high tide, a maximum, so use cos. D equals two cos of pi t on six, plus three.", "How deep is it at two a m? Two cos of pi on three, plus three. Cos of pi on three is a half, so that's one plus three, four metres."],
  label="Example 1: tides", right=graph("g1", 600, 440, (-0.6, 13), (-0.6, 6), [(lambda t: 2 * math.cos(PI * t / 6) + 3 if 0 <= t <= 12 else None, "blue")], points=[(0, 5), (6, 1), (12, 5), (2, 4)], labels=[(6, "6"), (12, "12")], axis="t"), right_beat=3, right_at="so use cos", els=[
  (0, "up",  '<div class="mono">Example 1 · tides</div>', None, ""),
  (1, "pen", '<div class="wl s">' + num(1) + '<span class="pen">c = ' + ifr('5 + 1', '2') + ' = 3, &nbsp;a = ' + ifr('5 − 1', '2') + ' = 2</span></div>', "Centre line", ""),
  (2, "pen", '<div class="wl s">' + num(2) + '<span class="pen">period 12 h ⇒ n = ' + ifr('2π', '12') + ' = ' + ifr('π', '6') + '</span></div>', "a full cycle", ""),
  (3, "pen", '<div class="wl s">' + num(3) + '<span class="pen">' + hl('d = 2 cos(' + ifr('πt', '6') + ') + 3') + '</span></div>', "D equals two cos", ""),
  (4, "pen", '<div class="wl s">' + num(4) + '<span class="pen">d(2) = 2 cos ' + ifr('π', '3') + ' + 3 = 1 + 3 = ' + hl('4 m') + '</span></div>', "How deep is it", ""),]))
SCENES.append(dict(padtop=50, beats=["Now use the model backwards. A boat needs at least four metres of water. Between midnight and noon, when can it get in?", "Set up the inequality. Two cos of pi t on six, plus three, is at least four. So cos of pi t on six is at least one half.", "For t from zero to twelve, pi t on six goes from zero to two pi. Cos equals one half at pi on three and five pi on three, and it's bigger than a half outside those, near zero and near two pi.", "So pi t on six is from zero to pi on three, or from five pi on three to two pi. Multiply by six on pi: t is up to two, or from ten.", "The boat can get in from midnight to two a m, and from ten a m to noon."],
  label="Example 2: when?", layout="center", els=[
  (0, "up",  '<div class="mono">Example 2 · solve with the model</div>', None, ""),
  (0, "pen", '<div class="pen big2">d ≥ 4 for 0 ≤ t ≤ 12</div>', "at least four metres", ""),
  (1, "pen", '<div class="wl">' + num(1) + '<span class="pen">2 cos(' + ifr('πt', '6') + ') + 3 ≥ 4 ⇒ cos(' + ifr('πt', '6') + ') ≥ ' + ifr('1', '2') + '</span></div>', "Set up the inequality", ""),
  (2, "pen", '<div class="wl">' + num(2) + '<span class="pen">cos = ½ at ' + ifr('π', '3') + ', ' + ifr('5π', '3') + '</span></div>', "Cos equals one half", ""),
  (3, "pen", '<div class="wl">' + num(3) + '<span class="pen">0 ≤ ' + ifr('πt', '6') + ' ≤ ' + ifr('π', '3') + ' or ' + ifr('5π', '3') + ' ≤ ' + ifr('πt', '6') + ' ≤ 2π</span></div>', "So pi t on six is from zero", ""),
  (3, "pen", '<div class="wl">' + num(4) + '<span class="pen">0 ≤ t ≤ 2 or 10 ≤ t ≤ 12</span></div>', "Multiply by six on pi", ""),
  (4, "stamp", '<div class="answer">' + hl('midnight – 2 am, 10 am – noon') + '</div>', "The boat can get in", ""),]))
SCENES.append(dict(padtop=70, beats=["Example three. On a summer day, the temperature is lowest, fourteen degrees, at four a m, and highest, twenty six degrees, at four p m. Model the temperature T degrees, t hours after midnight.", "Centre: fourteen plus twenty six, over two, is twenty. Amplitude: twenty six minus fourteen, over two, is six. Minimum to maximum is twelve hours, so the period is twenty four, and n is pi on twelve.", "The cycle starts at a minimum, so use negative cos. But the minimum is at t equals four, not zero, so shift it right by four: replace t with t minus four. Then the minimum happens when t minus four is zero, at t equals four.", "So the temperature T equals twenty, minus six cos of pi on twelve times t minus four.", "Check midnight, when t is zero. The temperature is twenty minus six cos of negative pi on three. Cos of negative pi on three is the same as cos of pi on three, which is a half. So that's twenty minus three, seventeen degrees."],
  label="Example 3: a shift", layout="center", els=[
  (0, "up",  '<div class="mono">Example 3 · temperature, with a shift</div>', None, ""),
  (1, "pen", '<div class="wl">' + num(1) + '<span class="pen">c = 20, &nbsp;a = 6, &nbsp;period 24 ⇒ n = ' + ifr('π', '12') + '</span></div>', "Centre: fourteen", ""),
  (2, "pen", '<div class="wl">' + num(2) + '<span class="pen">min at t = 4 ⇒ −cos, t → t − 4</span></div>', "use negative cos", ""),
  (3, "pen", '<div class="wl">' + num(3) + '<span class="pen">' + hl('T = 20 − 6 cos(' + ifr('π', '12') + '(t − 4))') + '</span></div>', "the temperature T equals", ""),
  (4, "pen", '<div class="wl">' + num(4) + '<span class="pen">T(0) = 20 − 6 cos(−' + ifr('π', '3') + ') = 20 − 6 × ½ = 17°C</span></div>', "Check midnight", ""),]))
SCENES.append(dict(padtop=90, beats=["Now back to the Ferris wheel.", "The highest point is twenty two plus twenty, which is forty two metres. The lowest is twenty two minus twenty, two metres. So the centre is twenty two, and the amplitude is twenty, the radius.", "One turn every ten minutes, so n is two pi over ten, which is pi on five.", "You get on at the bottom, a minimum, so use negative cos. H equals twenty two, minus twenty cos of pi t on five.", "After four minutes: twenty two minus twenty cos of four pi on five. With your calculator in radians, cos of four pi on five is about negative zero point eight zero nine. So that's about twenty two plus sixteen point two, and you're about thirty eight point two metres up."],
  label="Back to the hook", layout="center", els=[
  (0, "up",  '<div class="mono">Back to the Ferris wheel</div>', None, ""),
  (1, "pen", '<div class="wl">' + num(1) + '<span class="pen">max 42, min 2 ⇒ c = 22, a = 20</span></div>', "The highest point", ""),
  (2, "pen", '<div class="wl">' + num(2) + '<span class="pen">period 10 ⇒ n = ' + ifr('π', '5') + '</span></div>', "One turn every ten", ""),
  (3, "pen", '<div class="wl">' + num(3) + '<span class="pen">' + hl('h = 22 − 20 cos(' + ifr('πt', '5') + ')') + '</span></div>', "H equals twenty two", ""),
  (4, "pen", '<div class="wl">' + num(4) + '<span class="pen">h(4) = 22 − 20 cos(' + ifr('4π', '5') + ') ≈ 22 − 20(−0.809) ≈ 22 + 16.2</span></div>', "After four minutes", ""),
  (4, "stamp", '<div class="answer">' + hl('≈ 38.2 m') + '</div>', "thirty eight point two", ""),]))
SCENES.append(dict(padtop=100, beats=["Now, the mistakes that cost marks.", "Mistake one. Putting the period straight into the rule. The tide repeats every twelve hours, so writing d equals two cos twelve t, plus three.", "N is not the period. N is two pi over the period, so it's two pi over twelve, which is pi on six.", "Mistake two. Forgetting to halve. High tide five, low tide one, so writing the amplitude as five minus one, which is four.", "The amplitude only goes from the centre line to the top. It's half of that: five minus one, over two, which is two."],
  label="Mistakes that cost marks", layout="mistakes", els=[
  (0, "up",  '<div class="mid mr">Mistakes that cost marks</div>', None, ""),
  (1, "up",  '<div class="mono gap">Mistake 1 · n is not the period</div>', None, ""),
  (1, "pen", '<div class="mrow"><div class="wrong">' + CROSS + '<span class="pen">' + strike('d = 2 cos(12t) + 3') + '</span></div></div>', "writing d equals", ""),
  (2, "pen", '<div class="mrow"><div class="right">' + TICK + '<span class="pen">n = 2π/12 = π/6</span></div></div>', "N is two pi over", ""),
  (3, "up",  '<div class="mono gap">Mistake 2 · amplitude</div>', None, ""),
  (3, "pen", '<div class="mrow"><div class="wrong">' + CROSS + '<span class="pen">' + strike('a = 5 − 1 = 4') + '</span></div></div>', "writing the amplitude", ""),
  (4, "pen", '<div class="mrow"><div class="right">' + TICK + '<span class="pen">a = (5 − 1)/2 = 2</span></div></div>', "It's half of that", ""),]))
SCENES.append(dict(padtop=0, beats=["Here's an exam style question to finish. In a town, the hours of daylight are modelled by D equals twelve plus two cos of two pi t on three hundred and sixty five, where t is the number of days after the longest day. Find the longest and shortest day lengths, and the fraction of the year with more than thirteen hours of daylight.", "Pause the video and have a go first.", "Welcome back. Cos goes from negative one to one, so D goes from twelve minus two, which is ten hours, to twelve plus two, which is fourteen hours.", "Now more than thirteen hours. Twelve plus two cos of two pi t on three six five is more than thirteen, so cos of two pi t on three six five is more than one half.", "Over one year, the angle goes from zero to two pi. Cos is more than a half when that angle, two pi t on three six five, is below pi on three, or above five pi on three.", "That's two pieces, each pi on three long, so two pi on three out of two pi. One third of the year has more than thirteen hours of daylight, about four months."],
  label="Exam-style question", pause=1, els=[
  (0, "up",  '<div class="qbox"><span class="tag small">Exam-style</span><span class="qtext">D = 12 + 2cos(2πt/365), t days after the longest day. Find the longest and shortest day lengths, and the fraction of the year with more than 13 hours of daylight.</span></div>', None, ""),
  (2, "pen", '<div class="wl s">' + num(1) + '<span class="pen">−1 ≤ cos ≤ 1 ⇒ ' + hl('10 h ≤ D ≤ 14 h') + '</span></div>', "Cos goes from negative one", ""),
  (3, "pen", '<div class="wl s">' + num(2) + '<span class="pen">12 + 2 cos(' + ifr('2πt', '365') + ') &gt; 13 ⇒ cos(' + ifr('2πt', '365') + ') &gt; ' + ifr('1', '2') + '</span></div>', "Now more than thirteen", ""),
  (4, "pen", '<div class="wl s">' + num(3) + '<span class="pen">' + ifr('2πt', '365') + ' &lt; ' + ifr('π', '3') + ' or ' + ifr('2πt', '365') + ' &gt; ' + ifr('5π', '3') + '</span></div>', "Cos is more than a half", ""),
  (5, "pen", '<div class="wl s">' + num(4) + '<span class="pen">' + ifr('2π/3', '2π') + ' = </span><span class="pen ans">' + hl(ifr('1', '3') + ' of the year') + '</span></div>', "That's two pieces", ""),]))
SCENES.append(dict(padtop=150, beats=["So, in one line. Centre is max plus min over two, amplitude is max minus min over two, n is two pi over the period, and the start picks cos, negative cos or sin.", "Next in the playlist is the angle sum and difference identities, for exact values of angles like pi on twelve.", "And if you want more practice questions like these, the Show Your Working study guide for your course is linked below. See you in the next one."],
  label="Summary", layout="center", els=[
  (0, "up",  '<div class="big">' + hl('y = a cos(nt) + c') + '</div>', None, ""),
  (0, "up",  '<div class="srow"><span class="eq">c, a</span><span class="sm">(max + min)/2, (max − min)/2</span></div>', "Centre is max plus min", ""),
  (0, "up",  '<div class="srow"><span class="eq pn">n</span><span class="sm">2π ÷ period</span></div>', "n is two pi over the period", ""),
  (0, "up",  '<div class="srow"><span class="eq mr">start</span><span class="sm">top: cos · bottom: −cos · middle: sin</span></div>', "the start picks", ""),
  (1, "stamp", '<div class="tag gap">Next up: Angle sum and difference identities →</div>', None, ""),]))

# --- packaging -------------------------------------------------------------
YT = dict(
    title="Trig Modelling: The Ferris Wheel Question in 1 Line",
    hook="How to model tides, Ferris wheels, temperature and daylight hours with a sine or cosine function: find the centre line, amplitude, period and starting point to write y = a cos(nt) + c, then use it to solve problems.",
    chapters=["The Ferris wheel question", "The four numbers", "Where does it start?", "Example 1: tides",
              "Example 2: when is it deep enough?", "Example 3: temperature with a shift", "Back to the Ferris wheel",
              "Common mistakes that cost marks", "Exam-style question", "Summary"],
    covered=["Building y = a cos(nt) + c from a maximum, minimum and period",
             "n = 2π ÷ period",
             "Choosing cos, −cos or sin from the starting point",
             "Horizontal shifts in a model",
             "Solving with a model: when is it above a value?"],
    assumes="graphing sin and cos and solving trig equations",
    problems=[(3, "High tide is 5 m at midnight and low tide is 1 m at 6 am. Model the depth and find it at 2 am."),
              (4, "Using d = 2cos(πt/6) + 3, when is the depth at least 4 m between midnight and noon?"),
              (5, "The temperature is 14°C at 4 am (lowest) and 26°C at 4 pm (highest). Model the temperature."),
              (6, "A Ferris wheel 40 m across, centre 22 m up, turns once every 10 minutes from the bottom. How high are you after 4 minutes?"),
              (8, "D = 12 + 2cos(2πt/365). Find the longest and shortest days and the fraction of the year with more than 13 hours of daylight.")],
    tags=["trig modelling", "modelling with trig functions", "sinusoidal model", "ferris wheel problem", "tides trig",
          "daylight hours model", "amplitude period centre line", "trig applications", "maths methods trig"],
    hashtags=["maths", "trigonometry", "modelling"],
)
THUMB = dict(title_a="TRIG", title_b="MODELLING", pen="h = 22 − 20 cos(πt/5)",
             head="<span class=\"strike\">NO TRIANGLES<b></b></span><br><span class=\"hlwrap\">4 NUMBERS.<b></b></span>",
             stamp_big="≈ 38.2 m", stamp_small="Ferris")
SHORTS = [dict(title="The Ferris wheel question in one line", scenes=[0, 6], caption_hook="How high are you after 4 minutes? One line.")]
