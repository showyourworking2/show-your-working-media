"""Graphing sin, cos and tan (TRG03)."""
import math
from lib import graph, TICK, CROSS, hl, strike, frac, num

ID = "TRG03"
TITLE = "Graphing sin, cos and tan"
FOOTER = "Trig functions"

PI = math.pi

def dom(f, lo, hi):
    """Restrict a curve to the sketch's domain (graph() skips None)."""
    return lambda x: f(x) if lo - 1e-9 <= x <= hi + 1e-9 else None

def asym(svg, xs, w, h, xr, yr):
    """Add dashed vertical asymptotes at xs to a graph() svg (same scaling as graph())."""
    (a, b), (c, d) = xr, yr
    X = lambda x: 30 + (x - a) / (b - a) * (w - 60)
    lines = "".join(f'<line x1="{X(x):.1f}" y1="30" x2="{X(x):.1f}" y2="{h-30}" class="axis" stroke-dasharray="12 10"/>' for x in xs)
    return svg.replace("</svg>", lines + "</svg>")
import re
def ifr(a, b):
    a = a.strip(); b = b.strip()
    if re.search(r'[ +−\-]', a): a = '(' + a + ')'
    if re.search(r'[ +−\-]', b): b = '(' + b + ')'
    return a + '/' + b

SCENES = []
SCENES.append(dict(padtop=150, beats=["Sketch y equals three sin two x, plus one, for x from zero to two pi.", "A lot of students see the two and stretch the graph out. Period four pi. Wrong way.", "The two squashes it. By the end of this video you'll read the amplitude, period and centre line straight off the rule, and sketch it in under a minute."],
  label="The hook", layout="center", els=[
  (0, "up",  '<div class="mono">Exam favourite · sketching trig graphs</div>', None, ""),
  (0, "pen", '<div class="pen huge">y = 3 sin 2x + 1</div>', "three sin two x", ""),
  (0, "up",  '<div class="mid">for 0 ≤ x ≤ 2π</div>', "from zero to two pi", ""),
  (1, "pen", '<div class="pen big2 mr">' + strike('period = 4π') + '</div>', "Period four pi", ""),
  (2, "stamp", '<div class="tag">The 2 squashes it.</div>', "The two squashes it", ""),
  (2, "up",  '<div class="big gap">' + hl('amplitude · period · centre') + '</div>', "read the amplitude", ""),]))
SCENES.append(dict(padtop=60, beats=["Start with the basic graphs. Y equals sin x starts at zero, rises to one at pi on two, back to zero at pi, down to negative one at three pi on two, and back to zero at two pi.", "Y equals cos x, the black curve, is the same wave, but it starts at the top: one at zero, negative one at pi, and one again at two pi.", "Both repeat every two pi. That's the period. And both go one unit above and below the x axis. That's the amplitude.", "Tan is different. Tan x is sin over cos, so it blows up wherever cos x is zero. It has vertical asymptotes at pi on two, three pi on two, and so on, and it repeats every pi."],
  label="The basic graphs", right=graph("g1", 640, 480, (-0.3, 6.6), (-1.5, 1.6), [(math.sin, "blue"), (math.cos, "ink")], points=[(PI / 2, 1), (PI, 0), (3 * PI / 2, -1), (2 * PI, 0)], labels=[(PI / 2, "π/2"), (PI, "π"), (3 * PI / 2, "3π/2"), (2 * PI, "2π")]), right_beat=0, right_at="starts at zero", els=[
  (0, "up",  '<div class="mono">The basic graphs</div>', None, ""),
  (0, "pen", '<div class="pen big2 pn">y = sin x: 0, 1, 0, −1, 0</div>', "rises to one", ""),
  (1, "pen", '<div class="pen big2">y = cos x: 1, 0, −1, 0, 1</div>', "starts at the top", ""),
  (2, "up",  '<div class="sm gap">sin, cos: period ' + hl('2π') + ', amplitude ' + hl('1') + '</div>', "That's the period", ""),
  (3, "up",  '<div class="sm gap">tan x: period ' + hl('π') + ', asymptotes at x = ' + frac('π', '2') + ', ' + frac('3π', '2') + ', …</div>', "vertical asymptotes", ""),]))
SCENES.append(dict(padtop=110, beats=["Now the general rule: y equals a sin, b, x minus h, plus k. Cos works exactly the same way.", "The size of a is the amplitude, the height above the centre line. If a is negative, the graph is flipped upside down.", "b changes the period. The period is two pi divided by b. For tan, it's pi divided by b. A bigger b means a shorter period: more waves squashed in.", "h is the phase shift. The graph moves h units to the right, or to the left if h is negative.", "And k is the vertical shift. It moves the centre line to y equals k. So the graph runs from k minus the amplitude, up to k plus the amplitude."],
  label="Amplitude, period and shifts", layout="center", els=[
  (0, "pen", '<div class="pen huge">y = a sin b(x − h) + k</div>', "the general rule", ""),
  (1, "up",  '<div class="srow"><span class="eq">a</span><span class="sm">amplitude |a| (negative a: flipped)</span></div>', "The size of a", ""),
  (2, "up",  '<div class="srow"><span class="eq pn">b</span><span class="sm">period ' + frac('2π', 'b') + ' (tan: ' + frac('π', 'b') + '), b &gt; 0</span></div>', "The period is", ""),
  (3, "up",  '<div class="srow"><span class="eq">h</span><span class="sm">shift h to the right</span></div>', "h is the phase shift", ""),
  (4, "up",  '<div class="srow"><span class="eq mr">k</span><span class="sm">centre line y = k, range [k − |a|, k + |a|]</span></div>', "k is the vertical shift", ""),]))
SCENES.append(dict(padtop=70, beats=["Example one. Sketch y equals two cos x, minus one, for x from zero to two pi.", "Amplitude two. Period two pi over one, which is two pi. Centre line y equals negative one. So the graph runs from negative three up to one.", "Cos starts at the top. So the graph starts at the maximum, zero comma one, drops to the minimum, pi comma negative three, and climbs back to two pi comma one.", "Where does it cross the x axis? Set two cos x minus one equal to zero. Cos x equals a half, so x is pi on three or five pi on three."],
  label="Example 1", right=graph("g2", 640, 520, (-0.3, 6.7), (-3.5, 1.7), [(dom(lambda x: 2 * math.cos(x) - 1, 0, 2 * PI), "ink")], points=[(0, 1), (PI, -3), (2 * PI, 1), (PI / 3, 0), (5 * PI / 3, 0)], labels=[(PI / 3, "π/3"), (PI, "π"), (5 * PI / 3, "5π/3"), (2 * PI, "2π")]), right_beat=2, right_at="Cos starts at the top", els=[
  (0, "up",  '<div class="mono">Example 1</div>', None, ""),
  (0, "pen", '<div class="pen big2">y = 2 cos x − 1, &nbsp;0 ≤ x ≤ 2π</div>', "Sketch y equals", ""),
  (1, "pen", '<div class="wl">' + num(1) + '<span class="pen">amp 2 · period 2π · centre y = −1</span></div>', "Amplitude two", ""),
  (1, "pen", '<div class="wl">' + num(2) + '<span class="pen">range: −3 ≤ y ≤ 1</span></div>', "So the graph runs", ""),
  (2, "pen", '<div class="wl">' + num(3) + '<span class="pen">(0, 1) → (π, −3) → (2π, 1)</span></div>', "starts at the maximum", ""),
  (3, "pen", '<div class="wl">' + num(4) + '<span class="pen">cos x = ' + ifr('1', '2') + ' ⇒ x = ' + hl(ifr('π', '3') + ', ' + ifr('5π', '3')) + '</span></div>', "Cos x equals a half", ""),]))
SCENES.append(dict(padtop=60, beats=["Example two, a tan graph. Sketch y equals tan two x, for x from zero to pi.", "For tan, the period is pi over b. So that's pi on two.", "Tan x has an asymptote at x equals pi on two. Here, two x equals pi on two gives x equals pi on four. Add a period to get the next one, at three pi on four.", "Tan is zero at zero, at pi on two, and at pi. Between the two asymptotes, the graph climbs from negative infinity, through zero at pi on two, up to positive infinity. The pieces at each end are half branches."],
  label="Example 2", right=asym(graph("g3", 640, 520, (-0.1, 3.3), (-4, 4), [(dom(lambda x: math.tan(2 * x), 0, PI), "blue")], points=[(0, 0), (PI / 2, 0), (PI, 0)], labels=[(PI / 4, "π/4"), (PI / 2, "π/2"), (3 * PI / 4, "3π/4"), (PI, "π")]), [PI / 4, 3 * PI / 4], 640, 520, (-0.1, 3.3), (-4, 4)), right_beat=3, right_at="Tan is zero", els=[
  (0, "up",  '<div class="mono">Example 2 · tan</div>', None, ""),
  (0, "pen", '<div class="pen big2">y = tan 2x, &nbsp;0 ≤ x ≤ π</div>', "Sketch y equals", ""),
  (1, "pen", '<div class="wl">' + num(1) + '<span class="pen">period = ' + ifr('π', '2') + '</span></div>', "the period is pi over b", ""),
  (2, "pen", '<div class="wl">' + num(2) + '<span class="pen">2x = ' + ifr('π', '2') + ' ⇒ x = ' + ifr('π', '4') + '</span></div>', "two x equals", ""),
  (2, "pen", '<div class="wl">' + num(3) + '<span class="pen">asymptotes: x = ' + hl(ifr('π', '4') + ', ' + ifr('3π', '4')) + '</span></div>', "Add a period", ""),
  (3, "pen", '<div class="wl">' + num(4) + '<span class="pen">zeros: x = 0, ' + ifr('π', '2') + ', π</span></div>', "Tan is zero", ""),]))
SCENES.append(dict(padtop=60, beats=["Example three, a phase shift. Sketch y equals two sin, x minus pi on three, for x from zero to two pi.", "Amplitude two, period two pi, and the whole sin curve moves pi on three to the right.", "So the cycle starts at pi on three instead of zero. Add a quarter period, pi on two, each time: the maximum is at five pi on six, back to zero at four pi on three, and the minimum is at eleven pi on six.", "Don't forget the ends of the domain. At x equals zero, y is two sin of negative pi on three, which is negative root three. That's about negative one point seven three. And at two pi, it's negative root three again."],
  label="Example 3", right=graph("g4", 640, 520, (-0.3, 6.7), (-2.6, 2.6), [(dom(lambda x: 2 * math.sin(x - PI / 3), 0, 2 * PI), "ink")], points=[(PI / 3, 0), (5 * PI / 6, 2), (4 * PI / 3, 0), (11 * PI / 6, -2), (0, -math.sqrt(3)), (2 * PI, -math.sqrt(3))], labels=[(PI / 3, "π/3"), (5 * PI / 6, "5π/6"), (4 * PI / 3, "4π/3"), (11 * PI / 6, "11π/6")]), right_beat=2, right_at="the maximum is at", els=[
  (0, "up",  '<div class="mono">Example 3 · phase shift</div>', None, ""),
  (0, "pen", '<div class="pen big2">y = 2 sin(x − ' + frac('π', '3') + '), &nbsp;0 ≤ x ≤ 2π</div>', "Sketch y equals", ""),
  (1, "pen", '<div class="wl">' + num(1) + '<span class="pen">amp 2 · period 2π · shift ' + ifr('π', '3') + ' right</span></div>', "Amplitude two", ""),
  (2, "pen", '<div class="wl">' + num(2) + '<span class="pen">max (' + ifr('5π', '6') + ', 2) · min (' + ifr('11π', '6') + ', −2)</span></div>', "the maximum is at", ""),
  (3, "pen", '<div class="wl">' + num(3) + '<span class="pen">ends: (0, −√3), (2π, −√3)</span></div>', "the ends of the domain", ""),
  (3, "up",  '<div class="res">' + TICK + '<span class="sm">−√3 ≈ −1.73</span></div>', "about negative one point", ""),]))
SCENES.append(dict(padtop=60, beats=["Now back to the opening question. Y equals three sin two x, plus one, from zero to two pi.", "Amplitude three. Period two pi over two, which is pi, not four pi. Centre line y equals one, so the graph runs from negative two up to four.", "Sin starts on the centre line, going up. Quarter periods are pi on four, so: zero comma one, then the maximum at pi on four comma four, back to one at pi on two, the minimum at three pi on four comma negative two, and back to one at pi.", "The period is pi and the domain is two pi long, so draw that cycle twice. Two full waves, ending at two pi comma one."],
  label="Back to the hook", right=graph("g5", 640, 520, (-0.3, 6.7), (-2.6, 4.6), [(dom(lambda x: 3 * math.sin(2 * x) + 1, 0, 2 * PI), "blue")], points=[(0, 1), (PI / 4, 4), (PI / 2, 1), (3 * PI / 4, -2), (PI, 1), (2 * PI, 1)], labels=[(PI / 4, "π/4"), (3 * PI / 4, "3π/4"), (PI, "π"), (2 * PI, "2π")]), right_beat=2, right_at="Sin starts on the centre line", els=[
  (0, "up",  '<div class="mono">Back to the opening question</div>', None, ""),
  (0, "pen", '<div class="pen big2">y = 3 sin 2x + 1, &nbsp;0 ≤ x ≤ 2π</div>', "Y equals three", ""),
  (1, "pen", '<div class="wl">' + num(1) + '<span class="pen">amp 3 · period ' + ifr('2π', '2') + ' = ' + hl('π') + ' · centre y = 1</span></div>', "Amplitude three", ""),
  (1, "pen", '<div class="wl">' + num(2) + '<span class="pen">range: −2 ≤ y ≤ 4</span></div>', "runs from negative two", ""),
  (2, "pen", '<div class="wl">' + num(3) + '<span class="pen">max (' + ifr('π', '4') + ', 4) · min (' + ifr('3π', '4') + ', −2)</span></div>', "the maximum at", ""),
  (3, "up",  '<div class="res">' + TICK + '<span class="sm">period π, domain 2π → <b>two full cycles</b></span></div>', "Two full waves", ""),]))
SCENES.append(dict(padtop=100, beats=["Now, the mistakes that cost marks.", "Mistake one. Multiplying by b instead of dividing. For y equals sin two x, writing the period as four pi.", "The period is two pi divided by b. Two pi over two is pi. Bigger b, shorter period.", "Mistake two. Reading the phase shift straight off the bracket. For y equals sin, two x minus pi on two, writing a shift of pi on two.", "Factorise the b out first. Two x minus pi on two is two, times x minus pi on four. So the shift is pi on four to the right."],
  label="Mistakes that cost marks", layout="mistakes", els=[
  (0, "up",  '<div class="mid mr">Mistakes that cost marks</div>', None, ""),
  (1, "up",  '<div class="mono gap">Mistake 1 · the period</div>', None, ""),
  (1, "pen", '<div class="mrow"><div class="wrong">' + CROSS + '<span class="pen">' + strike('y = sin 2x: period 4π') + '</span></div></div>', "writing the period", ""),
  (2, "pen", '<div class="mrow"><div class="right">' + TICK + '<span class="pen">period = 2π ÷ 2 = π</span></div></div>', "Two pi over two", ""),
  (3, "up",  '<div class="mono gap">Mistake 2 · the phase shift</div>', None, ""),
  (3, "pen", '<div class="mrow"><div class="wrong">' + CROSS + '<span class="pen">' + strike('sin(2x − π/2): shift π/2') + '</span></div></div>', "writing a shift", ""),
  (4, "pen", '<div class="mrow"><div class="right">' + TICK + '<span class="pen">sin 2(x − π/4): shift π/4 right</span></div></div>', "Factorise the b out", ""),]))
SCENES.append(dict(padtop=0, beats=["Here's an exam style question to finish. The graph of y equals a cos b x, plus k, with a and b positive, has a maximum at zero comma five, and the next minimum at pi on three comma negative one. Find a, b and k.", "Pause the video and have a go first.", "Welcome back. The amplitude is half the distance from the maximum to the minimum. Five minus negative one is six, and half of that is three. So a equals three.", "The centre line is halfway between them. Five plus negative one is four, and half of that is two. So k equals two.", "Max to the next min is half a period. So half the period is pi on three, and the period is two pi on three.", "Period equals two pi over b. So two pi over b equals two pi on three, and b equals three.", "So y equals three cos three x, plus two. Check it: at pi on three, three cos pi plus two is negative three plus two, which is negative one. It works."],
  label="Exam-style question", right=graph("g6", 520, 440, (-0.2, 2.3), (-1.6, 5.8), [(lambda x: 3 * math.cos(3 * x) + 2, "blue")], points=[(0, 5), (PI / 3, -1), (2 * PI / 3, 5)], labels=[(PI / 3, "π/3"), (2 * PI / 3, "2π/3")]), right_beat=0, right_at="has a maximum", pause=1, els=[
  (0, "up",  '<div class="qbox"><span class="tag small">Exam-style</span><span class="qtext">y = a cos bx + k (a, b positive) has a maximum at (0, 5) and the next minimum at (π/3, −1). Find a, b, k.</span></div>', None, ""),
  (2, "pen", '<div class="wl s">' + num(1) + '<span class="pen">a = ' + ifr('5 − (−1)', '2') + ' = 3</span></div>', "So a equals three", ""),
  (3, "pen", '<div class="wl s">' + num(2) + '<span class="pen">k = ' + ifr('5 + (−1)', '2') + ' = 2</span></div>', "So k equals two", ""),
  (4, "pen", '<div class="wl s">' + num(3) + '<span class="pen">½ period = ' + ifr('π', '3') + ' ⇒ period = ' + ifr('2π', '3') + '</span></div>', "half a period", ""),
  (5, "pen", '<div class="wl s">' + num(4) + '<span class="pen">' + ifr('2π', 'b') + ' = ' + ifr('2π', '3') + ' ⇒ b = 3</span></div>', "and b equals three", ""),
  (6, "pen", '<div class="wl s">' + num(5) + '<span class="pen ans">' + hl('y = 3 cos 3x + 2') + '</span></div>', "So y equals", ""),
  (6, "up",  '<div class="res s">' + TICK + '<span class="sm">x = π/3: 3 cos π + 2 = −1</span></div>', "Check it", ""),]))
SCENES.append(dict(padtop=150, beats=["So, in one line. For y equals a sin, b, x minus h, plus k: the amplitude is the size of a, the period is two pi over b, the graph shifts h to the right, and the centre line is y equals k. For tan, the period is pi over b.", "Next in the playlist is trig identities and symmetry properties, where these graphs explain every identity you'll need.", "And if you want more practice questions like these, the Show Your Working study guide for your course is linked below. See you in the next one."],
  label="Summary", layout="center", els=[
  (0, "up",  '<div class="big">' + hl('y = a sin b(x − h) + k') + '</div>', None, ""),
  (0, "up",  '<div class="srow"><span class="eq">|a|</span><span class="sm">amplitude</span></div>', "the amplitude is the size of a", ""),
  (0, "up",  '<div class="srow"><span class="eq pn">' + frac('2π', 'b') + '</span><span class="sm">period (tan: π/b)</span></div>', "the period is", ""),
  (0, "up",  '<div class="srow"><span class="eq mr">h, k</span><span class="sm">shift right h · centre line y = k</span></div>', "shifts h", ""),
  (1, "stamp", '<div class="tag gap">Next up: Trig identities and symmetry properties →</div>', None, ""),]))

# --- packaging -------------------------------------------------------------
YT = dict(
    title="Graphing Sin, Cos and Tan: Why sin 2x Has Period π",
    hook="How to graph sin, cos and tan: read the amplitude, period (2π/b), phase shift and centre line straight off y = a sin b(x − h) + k, sketch over a domain, and find the rule from a graph.",
    chapters=["The sketch question", "The basic sin, cos and tan graphs", "Amplitude, period and shifts",
              "Example 1: y = 2cos x − 1", "Example 2: y = tan 2x", "Example 3: phase shift",
              "Back to the opening question", "Common mistakes that cost marks", "Exam-style: find the rule from a graph", "Summary"],
    covered=["The graphs of y = sin x, y = cos x and y = tan x",
             "Amplitude, period (2π/b, or π/b for tan), phase shift and vertical shift",
             "Sketching over a given domain, including the endpoints and x-intercepts",
             "Asymptotes of tan graphs",
             "Finding a, b and k from a graph's maximum and minimum"],
    assumes="the unit circle and exact values",
    problems=[(3, "Sketch y = 2cos x − 1 for 0 ≤ x ≤ 2π."), (4, "Sketch y = tan 2x for 0 ≤ x ≤ π."),
              (5, "Sketch y = 2sin(x − π/3) for 0 ≤ x ≤ 2π."), (6, "Sketch y = 3sin 2x + 1 for 0 ≤ x ≤ 2π."),
              (8, "y = a cos bx + k has a maximum at (0, 5) and the next minimum at (π/3, −1). Find a, b and k.")],
    tags=["graphing trig functions", "sin graph", "cos graph", "tan graph", "amplitude and period", "phase shift",
          "trig graph transformations", "sketching trig graphs", "period of a trig function"],
    hashtags=["maths", "trigonometry", "graphs"],
)
THUMB = dict(title_a="TRIG", title_b="GRAPHS", pen="y = 3 sin 2x + 1",
             head="<span class=\"strike\">4π<b></b></span><br><span class=\"hlwrap\">PERIOD π.<b></b></span>",
             stamp_big="2π/b", stamp_small="period")
SHORTS = [dict(title="Period of sin 2x: it's NOT 4π", scenes=[0, 6], caption_hook="Period 4π? The 2 squashes it.")]
