"""Box plots and outliers (STA05)."""
from lib import TICK, CROSS, hl, strike, num

ID = "STA05"
TITLE = "Box plots and outliers"
FOOTER = "Statistics"

D = [12, 14, 15, 17, 18, 19, 21, 22, 24, 26, 45]
D1 = [3, 5, 7, 8, 9, 11, 13, 14, 16, 18]
EX = [2, 11, 12, 14, 15, 16, 17, 19, 20, 22, 35]

def box(gid, w, h, five, lo, hi, ticks, outs=()):
    """Box plot: five = (whisker lo, Q1, median, Q3, whisker hi); outs = outlier values."""
    X = lambda v: 40 + (v - lo) / (hi - lo) * (w - 80)
    a, q1, m, q3, b = five
    y, hh = h / 2 - 20, 55
    out = [f'<svg id="{gid}" class="graph" width="{w}" height="{h}" viewBox="0 0 {w} {h}">',
           f'<line x1="20" y1="{h-60}" x2="{w-20}" y2="{h-60}" class="axis"/>']
    for s, e in ((a, q1), (q3, b)):
        out.append(f'<path d="M{X(s):.1f},{y} L{X(e):.1f},{y}" class="curve ink draw" pathLength="1"/>')
    for v in (a, b):
        out.append(f'<path d="M{X(v):.1f},{y-30} L{X(v):.1f},{y+30}" class="curve ink draw" pathLength="1"/>')
    out.append(f'<rect x="{X(q1):.1f}" y="{y-hh}" width="{X(q3)-X(q1):.1f}" height="{2*hh}" fill="#F6D96B" fill-opacity=".5" stroke="#141414" stroke-width="5" class="pop"/>')
    out.append(f'<path d="M{X(m):.1f},{y-hh} L{X(m):.1f},{y+hh}" class="curve maroon draw" pathLength="1"/>')
    for v in outs:
        out.append(f'<circle cx="{X(v):.1f}" cy="{y}" r="11" class="pt pop"/>')
    for t in ticks:
        out.append(f'<text x="{X(t):.1f}" y="{h-20}" class="glab" text-anchor="middle">{t}</text>')
    out.append("</svg>")
    return "".join(out)

def L(n, t, c="wl"): return '<div class="%s">' % c + num(n) + '<span class="pen">' + t + '</span></div>'
def M(t): return '<div class="mono">' + t + '</div>'

SCENES = []
SCENES.append(dict(padtop=150, beats=[
    "Here are eleven values. The biggest one is forty five.",
    "So the right whisker of the box plot goes out to forty five, doesn't it?",
    "Not this time. It stops at twenty six, and forty five gets a dot of its own. Let's see why."],
  label="The hook", layout="center", els=[
  (0, "pen", '<div class="pen">12, 14, 15, 17, 18, 19, 21, 22, 24, 26, 45</div>', None, ""),
  (1, "up",  '<div class="mid">Whisker out to <span class="mr">45</span>?</div>', "right whisker", ""),
  (2, "stamp", '<div class="tag">No. It stops at 26.</div>', "stops at twenty six", ""),]))
SCENES.append(dict(padtop=90, beats=[
    "A box plot draws the five number summary.",
    "The minimum, the lower quartile, the median, the upper quartile and the maximum.",
    "The box runs from the lower quartile to the upper quartile, with a line at the median. So the box holds the middle half of the data.",
    "Each of the four sections holds about a quarter of the values."],
  label="The five-number summary", layout="center", els=[
  (0, "up",  '<div class="mid">Five-number summary</div>', None, ""),
  (1, "up",  '<div class="sm">min · Q₁ · median · Q₃ · max</div>', "The minimum", ""),
  (2, "up",  box("p0", 1200, 340, (10, 25, 35, 50, 70), 0, 80, []), "box runs", ""),
  (3, "up",  '<div class="big">' + hl('25% in each section') + '</div>', "about a quarter", ""),]))
SCENES.append(dict(padtop=80, beats=[
    "Let's build one. Three, five, seven, eight, nine, eleven, thirteen, fourteen, sixteen, eighteen.",
    "Ten values, so the median is halfway between nine and eleven. That's ten.",
    "The lower half is the first five values, and its middle is seven. The upper half is the last five, and its middle is fourteen.",
    "Minimum three, maximum eighteen. Draw the box from seven to fourteen, the line at ten, then the whiskers."],
  label="Example 1: draw a box plot", right=box("p1", 720, 420, (3, 7, 10, 14, 18), 0, 20, [0, 5, 10, 15, 20]), right_beat=3, right_at="Draw the box", els=[
  (0, "up",  M('Example 1'), None, ""),
  (0, "pen", '<div class="pen">3, 5, 7, 8, 9, 11, 13, 14, 16, 18</div>', "Three, five", ""),
  (1, "pen", L(1, 'median = 10'), "That's ten", ""),
  (2, "pen", L(2, 'Q₁ = 7, Q₃ = 14'), "lower half", ""),
  (3, "pen", L(3, 'min = 3, max = 18'), "Minimum", ""),]))
SCENES.append(dict(padtop=90, beats=[
    "Is a value unusual enough to be an outlier? There's a rule.",
    "Work out the interquartile range, then multiply it by one and a half.",
    "The lower fence is the lower quartile minus that amount. The upper fence is the upper quartile plus it.",
    "Anything outside the fences is an outlier. A value sitting exactly on a fence is not."],
  label="The 1.5 × IQR rule", layout="center", els=[
  (0, "up",  '<div class="mid">Outlier fences</div>', None, ""),
  (2, "pen", '<div class="pen huge">lower = Q₁ − 1.5 × IQR</div>', "lower fence", ""),
  (2, "pen", '<div class="pen huge">upper = Q₃ + 1.5 × IQR</div>', "upper fence", ""),
  (3, "up",  '<div class="big gap">' + hl('outside the fences = outlier') + '</div>', "outside the fences", ""),]))
SCENES.append(dict(padtop=50, beats=[
    "Back to our eleven values. The median is the sixth one, nineteen.",
    "Leave it out of both halves. The lower quartile is fifteen and the upper quartile is twenty four.",
    "The interquartile range is nine, and one and a half times nine is thirteen point five.",
    "So the upper fence is twenty four plus thirteen point five, which is thirty seven point five. The lower fence is fifteen minus thirteen point five, which is one point five, and nothing is below it.",
    "Forty five is above the fence, so it's an outlier. Plot it as a separate dot.",
    "And the whisker stops at twenty six, the largest value that is not an outlier."],
  label="Back to the hook", right=box("p2", 720, 420, (12, 15, 19, 24, 26), 10, 50, [10, 20, 30, 40, 50], outs=[45]), right_beat=4, right_at="separate dot", els=[
  (0, "up",  M('12, 14, 15, 17, 18, 19, 21, 22, 24, 26, 45'), None, ""),
  (0, "pen", L(1, 'median = 19'), "median is the sixth", ""),
  (1, "pen", L(2, 'Q₁ = 15, Q₃ = 24'), "lower quartile", ""),
  (2, "pen", L(3, 'IQR = 9, 1.5 × 9 = 13.5'), "interquartile", ""),
  (3, "pen", L(4, 'fences: 1.5 and 37.5'), "upper fence", ""),
  (4, "pen", L(5, '45 &gt; 37.5: outlier'), "above the fence", ""),
  (5, "stamp", '<div class="answer">' + hl('whisker ends at 26') + '</div>', "stops at twenty six", ""),]))
SCENES.append(dict(padtop=90, beats=[
    "Now reading one. This box plot runs from twenty to sixty, with a box from thirty to fifty and a median of thirty five.",
    "The interquartile range is twenty.",
    "Half the values lie between thirty and fifty, and a quarter are above fifty.",
    "The part of the box above the median is much longer than the part below, so the data is positively skewed."],
  label="Example 2: read a box plot", right=box("p3", 720, 420, (20, 30, 35, 50, 60), 10, 70, [20, 30, 40, 50, 60]), right_beat=0, right_at="This box plot", els=[
  (0, "up",  M('Example 2'), None, ""),
  (1, "pen", L(1, 'IQR = 50 − 30 = 20'), "interquartile", ""),
  (2, "pen", L(2, '50% between 30 and 50'), "Half the values", ""),
  (2, "pen", L(3, '25% above 50'), "a quarter", ""),
  (3, "up",  '<div class="res">' + TICK + '<span class="sm">positively skewed</span></div>', "positively skewed", ""),]))
SCENES.append(dict(padtop=120, beats=[
    "Now the mistakes that cost marks.",
    "Mistake one. Thinking a longer section holds more data.",
    "Each section holds about a quarter. A longer one just means those values are more spread out.",
    "Mistake two. Drawing the whisker out to the fence.",
    "The fence is only a test. The whisker ends at a real data value, the last one inside the fence."],
  label="Mistakes that cost marks", layout="mistakes", els=[
  (0, "up",  '<div class="mid mr">Mistakes that cost marks</div>', None, ""),
  (1, "up",  '<div class="mono gap">Mistake 1 · long sections</div>', None, ""),
  (1, "pen", '<div class="mrow"><div class="wrong">' + CROSS + '<span class="pen">' + strike('longer = more data') + '</span></div></div>', "holds more data", ""),
  (2, "pen", '<div class="mrow"><div class="right">' + TICK + '<span class="pen">longer = more spread out</span></div></div>', "more spread out", ""),
  (3, "up",  '<div class="mono gap">Mistake 2 · whiskers</div>', None, ""),
  (3, "pen", '<div class="mrow"><div class="wrong">' + CROSS + '<span class="pen">' + strike('whisker ends at 37.5') + '</span></div></div>', "out to the fence", ""),
  (4, "pen", '<div class="mrow"><div class="right">' + TICK + '<span class="pen">whisker ends at 26</span></div></div>', "real data value", ""),]))
SCENES.append(dict(padtop=20, beats=[
    "Here's an exam style question to finish. The data is two, eleven, twelve, fourteen, fifteen, sixteen, seventeen, nineteen, twenty, twenty two and thirty five.",
    "Find any outliers, then state where the whiskers end.",
    "Pause the video and have a go first.",
    "Welcome back. The median is sixteen, the lower quartile is twelve and the upper quartile is twenty.",
    "The interquartile range is eight, so one and a half times that is twelve. The fences are zero and thirty two.",
    "Thirty five is above thirty two, so it's an outlier. Two is inside the fences, so it isn't.",
    "The whiskers run from two to twenty two."],
  label="Exam-style question", right=box("p4", 620, 420, (2, 12, 16, 20, 22), 0, 40, [0, 10, 20, 30, 40], outs=[35]), right_beat=6, right_at="whiskers run", pause=2, els=[
  (0, "up",  '<div class="qbox"><span class="tag small">Exam-style</span><span class="qtext">2, 11, 12, 14, 15, 16, 17, 19, 20, 22, 35. Find any outliers and where the whiskers end.</span></div>', None, ""),
  (3, "pen", L(1, 'Q₁ = 12, med = 16, Q₃ = 20', "wl s"), "median is sixteen", ""),
  (4, "pen", L(2, 'IQR = 8, fences 0 and 32', "wl s"), "fences are", ""),
  (5, "pen", L(3, hl('35 is an outlier'), "wl s"), "above thirty two", ""),
  (6, "pen", L(4, 'whiskers: 2 to 22', "wl s"), "whiskers run", ""),]))
SCENES.append(dict(padtop=170, beats=[
    "So, find the five number summary, test the fences, then draw the whiskers to the last values inside them.",
    "Next in the playlist is comparing groups, with parallel box plots and back to back stem plots.",
    "And if you want more practice questions like these, the Show Your Working study guide for your course is linked below. See you in the next one."],
  label="Summary", layout="center", els=[
  (0, "up",  '<div class="srow"><span class="eq">1</span><span class="sm">five-number summary</span></div>', "five number", ""),
  (0, "up",  '<div class="srow"><span class="eq pn">2</span><span class="sm">fences: 1.5 × IQR</span></div>', "test the fences", ""),
  (0, "up",  '<div class="srow"><span class="eq mr">3</span><span class="sm">whiskers to real values</span></div>', "draw the whiskers", ""),
  (1, "stamp", '<div class="tag gap">Next up: Comparing groups →</div>', None, ""),]))

YT = dict(
    title="Box Plots and Outliers: The 1.5 × IQR Rule",
    hook="How to draw a box plot from the five-number summary, find quartiles, and use the 1.5 × IQR fences to identify outliers.",
    chapters=["Where does the whisker end?", "The five-number summary", "Draw a box plot", "The 1.5 × IQR rule",
              "Back to the hook", "Read a box plot", "Common mistakes that cost marks", "Exam-style question", "Summary"],
    covered=["The five-number summary and quartiles", "Drawing and reading box plots", "Lower and upper fences",
             "Plotting outliers and ending whiskers correctly", "Describing skew from a box plot"],
    assumes="median and quartiles",
    problems=[(2, "Draw a box plot for 3, 5, 7, 8, 9, 11, 13, 14, 16, 18."), (4, "Is 45 an outlier in 12, 14, 15, 17, 18, 19, 21, 22, 24, 26, 45?"),
              (7, "Find outliers and whisker ends for 2, 11, 12, 14, 15, 16, 17, 19, 20, 22, 35.")],
    tags=["box plot", "outliers", "five number summary", "1.5 x IQR", "interquartile range", "quartiles",
          "box and whisker plot", "univariate data"],
    hashtags=["maths", "statistics", "boxplots"],
)
THUMB = dict(title_a="BOX ", title_b="PLOTS", pen="Q₃ + 1.5 × IQR",
             head="WHERE DOES THE <span class=\"hlwrap\">WHISKER<b></b></span> END?", stamp_big="45?", stamp_small="outlier")
SHORTS = [dict(title="The whisker does NOT go to the biggest value", scenes=[0, 4], caption_hook="Your whisker is probably wrong.")]
