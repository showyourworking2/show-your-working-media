"""Transition matrices and steady state (MAT06)."""
import math
from lib import TICK, CROSS, hl, strike, num, table

ID = "MAT06"
TITLE = "Transition matrices"
FOOTER = "Matrices"

def L(n, t, c="wl"): return '<div class="%s">' % c + num(n) + '<span class="pen">' + t + '</span></div>'
def mx(rows, name=""):
    cells = "".join("<tr>" + "".join('<td style="padding:2px 22px;text-align:center">%s</td>' % c for c in r) + "</tr>" for r in rows)
    br = ('<span style="display:inline-block;width:16px;align-self:stretch;border:5px solid #1F3A7A;border-%s:none"></span>')
    return ('<span style="display:inline-flex;align-items:center;vertical-align:middle">' + (name and name + " =&nbsp;") + br % "right"
            + '<table style="border-collapse:collapse;line-height:1.15">' + cells + "</table>" + br % "left" + "</span>")
def P(t, c="pen huge"): return '<div class="%s">%s</div>' % (c, t)
def diagram(gid):
    """Two-state transition diagram: A and B, loops for staying, curved arrows for switching."""
    ink = "#1F3A7A"
    def path(d): return f'<path d="{d}" fill="none" stroke="{ink}" stroke-width="5" marker-end="url(#{gid}a)"/>'
    def text(x, y, s, size=40): return f'<text x="{x}" y="{y}" text-anchor="middle" font-size="{size}" font-weight="700" fill="{ink}">{s}</text>'
    out = [f'<svg id="{gid}" width="900" height="380" viewBox="0 0 900 380">',
           f'<defs><marker id="{gid}a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto">'
           f'<path d="M0,0 L10,5 L0,10 z" fill="{ink}"/></marker></defs>',
           path("M300,155 Q450,60 600,155"), path("M600,225 Q450,320 300,225"),
           path("M222,143 C60,50 60,330 222,237"), path("M678,143 C840,50 840,330 678,237")]
    for x, n in ((260, "A"), (640, "B")):
        out.append(f'<circle cx="{x}" cy="190" r="62" fill="#FFFDF5" stroke="{ink}" stroke-width="5"/>')
        out.append(text(x, 208, n, 54))
    out += [text(450, 82, "20%"), text(450, 325, "30%"), text(46, 202, "80%"), text(854, 202, "70%")]
    return "".join(out) + "</svg>"

# values used on screen (checked in work/MAT06/check.py)
T = [["0.8", "0.3"], ["0.2", "0.7"]]
T2 = [["0.70", "0.45"], ["0.30", "0.55"]]
S0, S1, S2, S3, SS = [800, 200], [700, 300], [650, 350], [625, 375], [600, 400]
E = [["0.9", "0.4"], ["0.1", "0.6"]]
E0, E1, ESS = [300, 700], [550, 450], [800, 200]
def col(v): return mx([[v[0]], [v[1]]])

SCENES = []
SCENES.append(dict(padtop=120, beats=[
    "Every month, Gym A loses twenty percent of its members to Gym B. It starts with eight hundred.",
    "So does Gym A end up empty?",
    "No. It settles at exactly six hundred members and stays there. By the end of this video you'll find that number in under a minute."],
  label="The hook", layout="center", els=[
  (0, "up",  '<div class="mono">Two gyms · 1000 members</div>', None, ""),
  (0, "pen", P("Gym A: 800 &nbsp; loses 20% a month", "pen"), "loses twenty percent", ""),
  (1, "pen", P("800 → 700 → 650 → ... → 0 ?", "pen"), "end up empty", ""),
  (2, "stamp", '<div class="tag">Never empty.</div>', "No.", ""),
  (2, "up",  '<div class="big gap">' + hl('steady state: 600') + '</div>', "settles at exactly", ""),]))
SCENES.append(dict(padtop=90, beats=[
    "Start with a transition diagram. Each circle is a state, here Gym A or Gym B.",
    "Each month, eighty percent of A's members stay, and twenty percent switch to B.",
    "From B, seventy percent stay, and thirty percent switch to A.",
    "Check each state. The arrows leaving it must add to one hundred percent."],
  label="Transition diagrams", layout="center", els=[
  (0, "up",  '<div class="mono">Transition diagram</div>', None, ""),
  (0, "up",  '<div>' + diagram("d1") + '</div>', "Each circle", ""),
  (1, "pen", P("A: 80% + 20% = 100%", "pen"), "eighty percent", ""),
  (2, "pen", P("B: 70% + 30% = 100%", "pen"), "seventy percent", ""),
  (3, "up",  '<div class="tag gap">Arrows leaving a state add to 100%</div>', "must add", ""),]))
SCENES.append(dict(padtop=90, beats=[
    "Now write it as a matrix, T. The columns are where you come from. The rows are where you go.",
    "Column A is zero point eight, then zero point two.",
    "Column B is zero point three, then zero point seven.",
    "Every column adds to one. If a column doesn't, something is in the wrong place."],
  label="The transition matrix", layout="center", els=[
  (0, "up",  '<div class="mono">columns: from &nbsp;·&nbsp; rows: to</div>', None, ""),
  (0, "up",  '<div class="sm">column order A, B &nbsp;·&nbsp; row order A, B</div>', "where you come from", ""),
  (1, "pen", P(mx(T, "T")), "Column A", ""),
  (3, "pen", P("0.8 + 0.2 = 1 &nbsp; 0.3 + 0.7 = 1", "pen"), "Every column", ""),
  (3, "up",  '<div class="tag gap">Columns add to 1</div>', "adds to one", ""),]))
SCENES.append(dict(padtop=60, beats=[
    "The starting numbers go in a column called the initial state, S zero. Eight hundred in A, two hundred in B.",
    "Next month's state, S one, is T times S zero. Matrix first.",
    "Top row: zero point eight times eight hundred, plus zero point three times two hundred. That's seven hundred.",
    "Bottom row: zero point two times eight hundred, plus zero point seven times two hundred. That's three hundred.",
    "The total is still one thousand. Nobody appears and nobody disappears."],
  label="Next month", els=[
  (0, "up",  '<div class="mono">Initial state</div>', None, ""),
  (0, "pen", P(mx([[800], [200]], "S₀"), "pen"), "Eight hundred in A", ""),
  (1, "pen", L(1, "S₁ = T S₀ = " + mx(T) + " " + col(S0)), "Next month's state", ""),
  (2, "pen", L(2, "A: 0.8(800) + 0.3(200) = 700"), "Top row", ""),
  (3, "pen", L(3, "B: 0.2(800) + 0.7(200) = 300"), "Bottom row", ""),
  (4, "stamp", '<div class="right">' + TICK + '<span class="pen">700 + 300 = 1000</span></div>', "still one thousand", ""),]))
SCENES.append(dict(padtop=90, beats=[
    "To go two months ahead, multiply by T again. S two is T times S one, which gives six hundred and fifty, and three hundred and fifty.",
    "You can also jump straight there. S n equals T to the power n, times S zero.",
    "Put T squared into your calculator, multiply by S zero, and you get the same six hundred and fifty.",
    "Month three gives six hundred and twenty five. The drop keeps halving: one hundred, then fifty, then twenty five."],
  label="Looking further ahead", layout="center", els=[
  (0, "pen", P("S₂ = T S₁ = " + col(S2), "pen"), "multiply by T again", ""),
  (1, "up",  '<div class="big">' + hl('Sₙ = Tⁿ S₀') + '</div>', "jump straight there", ""),
  (2, "pen", P("T² S₀ = " + mx(T2) + " " + col(S0) + " = " + col(S2), "pen"), "Put T squared", ""),
  (3, "pen", P("800 → 700 → 650 → 625", "pen"), "Month three", ""),]))
SCENES.append(dict(padtop=40, beats=[
    "Eventually the numbers stop changing. That's the steady state, when T times S equals S.",
    "In practice, the people moving each way balance. Call the steady numbers a and b.",
    "Twenty percent of a leave A, and thirty percent of b come back. Set them equal. Zero point two a equals zero point three b.",
    "There are one thousand members, so a plus b equals one thousand.",
    "Solve them together. a is six hundred, and b is four hundred.",
    "On a calculator, check with a big power, like T to the twenty. You should see six hundred and four hundred."],
  label="The steady state", els=[
  (0, "up",  '<div class="mono">Steady state: T S = S</div>', None, ""),
  (1, "pen", L(1, "moving out = moving in"), "moving each way", ""),
  (2, "pen", L(2, "0.2a = 0.3b"), "Set them equal", ""),
  (3, "pen", L(3, "a + b = 1000"), "so a plus b", ""),
  (4, "stamp", '<div class="answer">' + hl('a = 600,&nbsp; b = 400') + '</div>', "a is six hundred", ""),
  (5, "up",  '<div class="right">' + TICK + '<span class="pen">T²⁰ S₀ ≈ (600, 400)</span></div>', "big power", ""),]))
SCENES.append(dict(padtop=110, beats=[
    "Now, the mistakes that cost marks.",
    "Mistake one. Putting the from values across the rows. With from in the columns, it's the columns that add to one.",
    "Mistake two. Writing S zero times T. The matrix goes first: T times S zero.",
    "Mistake three. Saying the steady state means nobody moves. People still switch every month. The two flows are just equal."],
  label="Mistakes that cost marks", layout="mistakes", els=[
  (0, "up",  '<div class="mid mr">Mistakes that cost marks</div>', None, ""),
  (1, "pen", '<div class="mrow"><div class="wrong">' + CROSS + '<span class="pen">' + strike('rows add to 1') + '</span></div></div>', "across the rows", ""),
  (1, "pen", '<div class="mrow"><div class="right">' + TICK + '<span class="pen">columns add to 1</span></div></div>', "add to one", ""),
  (2, "pen", '<div class="mrow"><div class="wrong">' + CROSS + '<span class="pen">' + strike('S₁ = S₀ T') + '</span></div></div>', "Writing S zero", ""),
  (2, "pen", '<div class="mrow"><div class="right">' + TICK + '<span class="pen">S₁ = T S₀</span></div></div>', "goes first", ""),
  (3, "pen", '<div class="mrow"><div class="wrong">' + CROSS + '<span class="pen">' + strike('nobody moves') + '</span></div></div>', "nobody moves", ""),
  (3, "pen", '<div class="mrow"><div class="right">' + TICK + '<span class="pen">flow out = flow in</span></div></div>', "flows are just equal", ""),]))
SCENES.append(dict(padtop=0, beats=[
    "Here's an exam style question. A town has one thousand coffee drinkers who use Cafe X or Cafe Y. Each week, ninety percent of X's customers stay, and forty percent of Y's customers switch to X. This week three hundred use X. Part a. Write the transition matrix. Part b. How many use X next week? Part c. Find the steady state.",
    "Pause the video and have a go first.",
    "Welcome back. Part a. Ninety percent stay at X, so ten percent leave. Forty percent leave Y, so sixty percent stay.",
    "Part b. Multiply T by the state, three hundred and seven hundred. Zero point nine times three hundred, plus zero point four times seven hundred, is five hundred and fifty.",
    "Part c. In the steady state the flows balance, so zero point one x equals zero point four y. That means x is four times y.",
    "With x plus y equal to one thousand, X has eight hundred customers and Y has two hundred."],
  label="Exam-style question", pause=1, els=[
  (0, "up",  '<div class="qbox"><span class="tag small">Exam-style</span><span class="qtext">1000 drinkers, Cafe X or Y. Weekly: 90% of X stay, 40% of Y switch to X. Now 300 use X. (a) Write T. (b) How many use X next week? (c) Find the steady state.</span></div>', None, ""),
  (2, "pen", L(1, mx(E, "T"), "wl s"), "Ninety percent stay", ""),
  (3, "pen", L(2, "X: 0.9(300) + 0.4(700) = " + hl("550"), "wl s"), "Part b", ""),
  (4, "pen", L(3, "0.1x = 0.4y ⇒ x = 4y", "wl s"), "flows balance", ""),
  (5, "pen", L(4, "x + y = 1000", "wl s"), "With x plus y", ""),
  (5, "stamp", '<div class="answer">' + hl('X: 800,&nbsp; Y: 200') + '</div>', "eight hundred customers", ""),]))
SCENES.append(dict(padtop=150, beats=[
    "So, columns are from, rows are to, and each column adds to one. The state n steps ahead is T to the n times S zero. And the steady state is where T times S equals S.",
    "If you want more practice questions like these, the Show Your Working study guide for your course is linked below. See you in the next one."],
  label="Summary", layout="center", els=[
  (0, "up",  '<div class="srow"><span class="eq">T</span><span class="sm">columns: from · each adds to 1</span></div>', "columns are from", ""),
  (0, "up",  '<div class="srow"><span class="eq pn">Sₙ</span><span class="sm">Tⁿ S₀</span></div>', "n steps ahead", ""),
  (0, "up",  '<div class="srow"><span class="eq mr">S</span><span class="sm">steady state: T S = S</span></div>', "steady state is", ""),
  (1, "stamp", '<div class="tag gap">Practice makes it stick</div>', None, ""),]))

YT = dict(
    title="Transition Matrices: Find the Steady State Fast",
    hook="How to set up a transition matrix from a transition diagram, predict future states with S_n = T^n S_0, and find the long-run steady state, with an exam-style question.",
    chapters=["Does Gym A end up empty?", "Transition diagrams", "Building the transition matrix", "Predicting next month",
              "Further ahead with powers of T", "The steady state", "Common mistakes that cost marks",
              "Exam-style question", "Summary"],
    covered=["Transition diagrams", "Setting up a transition matrix", "Initial and future state matrices",
             "Sₙ = Tⁿ S₀", "Long-run steady state"],
    assumes="matrix multiplication",
    problems=[(3, "Find the number of members at each gym after one month."),
              (7, "Write a transition matrix, find next week's state, and find the steady state.")],
    tags=["transition matrix", "steady state", "transition diagram", "state matrix", "markov chain",
          "matrices", "VCE general maths matrices", "general maths"],
    hashtags=["maths", "matrices", "generalmaths"],
)
THUMB = dict(title_a="TRANSITION ", title_b="MATRICES", pen="800 → 700 → ?",
             head="EMPTY <span class=\"hlwrap\">GYM?<b></b></span>", stamp_big="600", stamp_small="steady")
SHORTS = [dict(title="Lose 20% every month. Still never empty", scenes=[0, 5],
               caption_hook="Losing 20% a month, but never empty?")]
