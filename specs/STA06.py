"""Comparing groups: parallel box plots and back-to-back stem plots (STA06)."""
from lib import TICK, CROSS, hl, strike, num

ID = "STA06"
TITLE = "Comparing groups"
FOOTER = "Statistics"

A = [52, 55, 60, 62, 65, 68, 70, 72, 75, 78, 80]
B = [40, 48, 55, 66, 70, 74, 78, 82, 85, 90, 96]
X1 = [21, 25, 32, 34, 38, 43]
Y1 = [18, 22, 27, 29, 31, 36]

def pair(gid, w, h, rows, lo, hi, ticks):
    """Parallel box plots on one scale: rows = [(label, (min, Q1, med, Q3, max)), ...]."""
    X = lambda v: 90 + (v - lo) / (hi - lo) * (w - 130)
    out = [f'<svg id="{gid}" class="graph" width="{w}" height="{h}" viewBox="0 0 {w} {h}">',
           f'<line x1="90" y1="{h-55}" x2="{w-30}" y2="{h-55}" class="axis"/>']
    step = (h - 70) / len(rows)
    for i, (lab, (a, q1, m, q3, b)) in enumerate(rows):
        y, hh = step * i + step / 2, min(38, step / 2 - 10)
        out.append(f'<text x="30" y="{y+10}" class="glab" text-anchor="middle">{lab}</text>')
        for s, e in ((a, q1), (q3, b)):
            out.append(f'<path d="M{X(s):.1f},{y} L{X(e):.1f},{y}" class="curve ink draw" pathLength="1"/>')
        for v in (a, b):
            out.append(f'<path d="M{X(v):.1f},{y-22} L{X(v):.1f},{y+22}" class="curve ink draw" pathLength="1"/>')
        out.append(f'<rect x="{X(q1):.1f}" y="{y-hh}" width="{X(q3)-X(q1):.1f}" height="{2*hh}" fill="#F6D96B" fill-opacity=".5" stroke="#141414" stroke-width="5" class="pop"/>')
        out.append(f'<path d="M{X(m):.1f},{y-hh} L{X(m):.1f},{y+hh}" class="curve maroon draw" pathLength="1"/>')
    for t in ticks:
        out.append(f'<text x="{X(t):.1f}" y="{h-15}" class="glab" text-anchor="middle">{t}</text>')
    out.append("</svg>")
    return "".join(out)

def L(n, t, c="wl"): return '<div class="%s">' % c + num(n) + '<span class="pen">' + t + '</span></div>'
def M(t): return '<div class="mono">' + t + '</div>'

FA, FB = (52, 60, 68, 75, 80), (40, 55, 74, 85, 96)

SCENES = []
SCENES.append(dict(padtop=150, beats=[
    "Two classes sit the same test. Class B has the top mark, ninety six, and a higher median.",
    "So Class B did better, end of story?",
    "Not quite. A good comparison looks at more than one thing, and Class B is hiding a problem."],
  label="The hook", layout="center", els=[
  (0, "pen", '<div class="pen">Class B: top mark 96, median 74</div>', None, ""),
  (1, "up",  '<div class="mid">So B did better?</div>', None, ""),
  (2, "stamp", '<div class="tag">Check the spread.</div>', "more than one thing", ""),]))
SCENES.append(dict(padtop=60, beats=[
    "Parallel box plots put two or more groups on the same scale.",
    "Class A runs from fifty two to eighty, with a box from sixty to seventy five and a median of sixty eight.",
    "Class B runs from forty to ninety six, with a box from fifty five to eighty five and a median of seventy four.",
    "Because the scale is shared, you can compare them at a glance."],
  label="Parallel box plots", layout="center", els=[
  (0, "up",  '<div class="mid">Same scale, two groups</div>', None, ""),
  (1, "up",  pair("p0", 1200, 380, [("A", FA), ("B", FB)], 30, 100, [40, 50, 60, 70, 80, 90, 100]), "Class A runs", ""),
  (3, "up",  '<div class="big">' + hl('compare centre, spread, shape') + '</div>', "at a glance", ""),]))
SCENES.append(dict(padtop=50, beats=[
    "Start with centre. Compare the medians. Seventy four is six marks higher than sixty eight.",
    "Then spread. Class A has an interquartile range of fifteen. Class B has thirty, which is double.",
    "Then shape. In Class A the median sits near the middle of the box, so it's roughly symmetrical.",
    "In Class B the part below the median is longer, so it's negatively skewed.",
    "Finally, outliers. Neither class has any."],
  label="What to compare", right=pair("p1", 720, 400, [("A", FA), ("B", FB)], 30, 100, [40, 60, 80, 100]), right_beat=0, right_at="Start with centre", els=[
  (0, "up",  M('Four things'), None, ""),
  (0, "pen", L(1, 'centre: 68 vs 74'), "medians", ""),
  (1, "pen", L(2, 'IQR: 15 vs 30'), "Then spread", ""),
  (3, "pen", L(3, 'shape: B negative skew'), "negatively skewed", ""),
  (4, "pen", L(4, 'outliers: none'), "outliers", ""),]))
SCENES.append(dict(padtop=80, beats=[
    "Now write it properly. Every sentence needs a number and the context.",
    "Class B typically scored higher, with a median of seventy four marks compared with sixty eight.",
    "But Class A was more consistent, with an interquartile range of fifteen marks compared with thirty.",
    "That was the problem hiding in Class B. Its results are far more spread out, down to a mark of forty."],
  label="Back to the hook", layout="center", els=[
  (0, "up",  '<div class="mid">Number + context</div>', None, ""),
  (1, "pen", '<div class="pen">B scored higher: median 74 vs 68 marks</div>', "typically scored", ""),
  (2, "pen", '<div class="pen">A more consistent: IQR 15 vs 30 marks</div>', "more consistent", ""),
  (3, "stamp", '<div class="answer">' + hl('higher, but less consistent') + '</div>', "hiding in Class B", ""),]))
SCENES.append(dict(padtop=60, beats=[
    "For small data sets you can use a back to back stem plot.",
    "The stems go down the middle. One group's leaves go right, and the other group's leaves go left.",
    "On the left side, read outwards from the stem, so the smallest leaf is closest to the middle.",
    "Group X has a median of thirty three. Group Y has a median of twenty eight.",
    "So Group X typically takes five minutes longer."],
  label="Back-to-back stem plot", layout="center", els=[
  (0, "up",  '<div class="mid">Minutes to finish a task</div>', None, ""),
  (1, "up",  '<table class="pen" style="margin:0 auto;border-collapse:collapse;line-height:1.25"><tr><td style="text-align:right;padding-right:16px">X</td><td style="padding:0 28px;border-left:5px solid #141414;border-right:5px solid #141414">stem</td><td style="text-align:left;padding-left:16px">Y</td></tr><tr><td style="text-align:right;padding-right:16px"></td><td style="padding:0 28px;border-left:5px solid #141414;border-right:5px solid #141414">1</td><td style="text-align:left;padding-left:16px">8</td></tr><tr><td style="text-align:right;padding-right:16px">5 1</td><td style="padding:0 28px;border-left:5px solid #141414;border-right:5px solid #141414">2</td><td style="text-align:left;padding-left:16px">2 7 9</td></tr><tr><td style="text-align:right;padding-right:16px">8 4 2</td><td style="padding:0 28px;border-left:5px solid #141414;border-right:5px solid #141414">3</td><td style="text-align:left;padding-left:16px">1 6</td></tr><tr><td style="text-align:right;padding-right:16px">3</td><td style="padding:0 28px;border-left:5px solid #141414;border-right:5px solid #141414">4</td><td style="text-align:left;padding-left:16px"></td></tr></table>', "stems go down", ""),
  (1, "up",  '<div class="mono">Key: 2 | 7 = 27 min (Y)</div>', "leaves go right", ""),
  (3, "pen", '<div class="pen">median X = 33, median Y = 28</div>', "thirty three", ""),]))
SCENES.append(dict(padtop=80, beats=[
    "Try another pair. Two phone batteries are tested, and their lives are measured in hours.",
    "Brand P has a five number summary of ten, twelve, thirteen, fourteen and seventeen.",
    "Brand Q has nine, thirteen, fifteen, sixteen and seventeen.",
    "Brand Q typically lasts longer, with a median of fifteen hours compared with thirteen.",
    "Brand P is a little more consistent. Its interquartile range is two hours, compared with three.",
    "And the shapes differ. P's upper whisker is slightly longer, while Q's lower whisker is much longer."],
  label="Example: two batteries", right=pair("p3", 720, 380, [("P", (10, 12, 13, 14, 17)), ("Q", (9, 13, 15, 16, 17))], 6, 20, [8, 12, 16, 20]), right_beat=1, right_at="Brand P has", els=[
  (0, "up",  M('Battery life (hours)'), None, ""),
  (3, "pen", L(1, 'median: 13 vs 15'), "typically lasts", ""),
  (4, "pen", L(2, 'IQR: 2 vs 3'), "more consistent", ""),
  (5, "pen", L(3, 'P tail up, Q tail down'), "shapes differ", ""),]))
SCENES.append(dict(padtop=120, beats=[
    "Now the mistakes that cost marks.",
    "Mistake one. Comparing only the biggest values.",
    "One extreme value says very little about the whole group. Compare medians instead.",
    "Mistake two. Saying one group is more spread out, with no figures.",
    "Quote both interquartile ranges, and say what they mean in the context of the question."],
  label="Mistakes that cost marks", layout="mistakes", els=[
  (0, "up",  '<div class="mid mr">Mistakes that cost marks</div>', None, ""),
  (1, "up",  '<div class="mono gap">Mistake 1 · centre</div>', None, ""),
  (1, "pen", '<div class="mrow"><div class="wrong">' + CROSS + '<span class="pen">' + strike('B is better: top is 96') + '</span></div></div>', "biggest values", ""),
  (2, "pen", '<div class="mrow"><div class="right">' + TICK + '<span class="pen">median 74 vs 68</span></div></div>', "Compare medians", ""),
  (3, "up",  '<div class="mono gap">Mistake 2 · spread</div>', None, ""),
  (3, "pen", '<div class="mrow"><div class="wrong">' + CROSS + '<span class="pen">' + strike('B is more spread') + '</span></div></div>', "no figures", ""),
  (4, "pen", '<div class="mrow"><div class="right">' + TICK + '<span class="pen">IQR 30 vs 15 marks</span></div></div>', "both interquartile", ""),]))
SCENES.append(dict(padtop=20, beats=[
    "Here's an exam style question. Two bus routes record their delays in minutes.",
    "Route one has a five number summary of one, three, five, eight and twelve. Route two has nought, two, four, twelve and twenty.",
    "Which route would you choose if you need to be on time? Compare centre and spread.",
    "Pause the video and have a go first.",
    "Welcome back. The median delay is five minutes on route one and four on route two, so route two is only slightly lower.",
    "The interquartile range is five minutes on route one and ten on route two.",
    "Route one is far more predictable, and its longest delay is twelve minutes, not twenty. Choose route one."],
  label="Exam-style question", right=pair("p2", 620, 380, [("1", (1, 3, 5, 8, 12)), ("2", (0, 2, 4, 12, 20))], 0, 22, [0, 5, 10, 15, 20]), right_beat=1, right_at="Route one has", pause=3, els=[
  (0, "up",  '<div class="qbox"><span class="tag small">Exam-style</span><span class="qtext">Bus delays (min). Route 1: 1, 3, 5, 8, 12. Route 2: 0, 2, 4, 12, 20. Which would you choose to be on time?</span></div>', None, ""),
  (4, "pen", L(1, 'median: 5 vs 4', "wl s"), "median delay", ""),
  (5, "pen", L(2, 'IQR: 5 vs 10', "wl s"), "interquartile range", ""),
  (6, "pen", L(3, hl('Route 1: predictable'), "wl s"), "Choose route one", ""),]))
SCENES.append(dict(padtop=170, beats=[
    "So, compare centre, spread, shape and outliers, and put numbers and context in every sentence.",
    "Next up in the statistics playlist, we look at how two variables are connected.",
    "And if you want more practice questions like these, the Show Your Working study guide for your course is linked below. See you in the next one."],
  label="Summary", layout="center", els=[
  (0, "up",  '<div class="srow"><span class="eq">1</span><span class="sm">centre: medians</span></div>', "compare centre", ""),
  (0, "up",  '<div class="srow"><span class="eq pn">2</span><span class="sm">spread, shape, outliers</span></div>', "spread, shape", ""),
  (0, "up",  '<div class="srow"><span class="eq mr">3</span><span class="sm">numbers + context</span></div>', "numbers and context", ""),
  (1, "stamp", '<div class="tag gap">Next up: Two variables →</div>', None, ""),]))

YT = dict(
    title="Comparing Box Plots: Which Group Did Better?",
    hook="How to compare two groups with parallel box plots and back-to-back stem plots, and write a comparison that earns the marks.",
    chapters=["Which class did better?", "Parallel box plots", "Centre, spread, shape, outliers", "Back to the hook",
              "Back-to-back stem plots", "Example: battery life", "Common mistakes that cost marks", "Exam-style question", "Summary"],
    covered=["Reading parallel box plots", "Comparing centre, spread, shape and outliers", "Writing comparisons in context",
             "Back-to-back stem plots"],
    assumes="medians, quartiles and box plots",
    problems=[(1, "Compare two classes using parallel box plots."), (7, "Choose the more reliable bus route from two five-number summaries.")],
    tags=["parallel box plots", "compare box plots", "back to back stem plot", "stem and leaf", "interquartile range", "median",
          "comparing data sets", "univariate data"],
    hashtags=["maths", "statistics", "boxplots"],
)
THUMB = dict(title_a="BOX ", title_b="PLOTS", pen="median 74 vs 68",
             head="WHO <span class=\"hlwrap\">WON?<b></b></span>", stamp_big="96!", stamp_small="top mark")
SHORTS = [dict(title="Higher median does not mean better", scenes=[0, 2, 3], caption_hook="Look past the top mark.")]
