"""Displaying data (STA03)."""
from lib import TICK, CROSS, hl, strike, num, table

ID = "STA03"
TITLE = "Displaying data"
FOOTER = "Statistics"

TIMES = [5, 8, 12, 14, 15, 17, 18, 21, 22, 22, 24, 25, 27, 29, 31, 33, 36, 41, 48, 57]
TFREQ = [2, 5, 7, 3, 2, 1]
SIBS = [0, 1, 1, 1, 1, 2, 2, 2, 2, 2, 3, 3, 4, 4, 6]
HEIGHTS = [1, 3, 6, 8, 2]

def bars(gid, w, h, freqs, labels, gap=0):
    """Histogram (gap=0, labels are class edges) or bar chart (gap>0, labels are categories)."""
    L, B, T = 50, 50, 40
    bw = (w - L - 20) / len(freqs)
    top = max(freqs)
    out = [f'<svg id="{gid}" class="graph" width="{w}" height="{h}" viewBox="0 0 {w} {h}">',
           f'<line x1="{L}" y1="{h-B}" x2="{w-10}" y2="{h-B}" class="axis"/>',
           f'<line x1="{L}" y1="{h-B}" x2="{L}" y2="10" class="axis"/>']
    for i, f in enumerate(freqs):
        x = L + i * bw + gap / 2
        bh = (h - B - T) * f / top
        out.append(f'<rect x="{x:.1f}" y="{h-B-bh:.1f}" width="{bw-gap:.1f}" height="{bh:.1f}" fill="#1F3A7A" fill-opacity=".75" stroke="#141414" stroke-width="3" class="pop"/>')
        out.append(f'<text x="{x+(bw-gap)/2:.1f}" y="{h-B-bh-10:.1f}" class="glab" text-anchor="middle">{f}</text>')
    for i, s in enumerate(labels):
        x = L + i * bw + (bw / 2 if gap else 0)
        out.append(f'<text x="{x:.1f}" y="{h-16}" class="glab" text-anchor="middle">{s}</text>')
    out.append("</svg>")
    return "".join(out)

def dots(gid, w, h, data, lo, hi):
    X = lambda v: 50 + (v - lo) / (hi - lo) * (w - 100)
    out = [f'<svg id="{gid}" class="graph" width="{w}" height="{h}" viewBox="0 0 {w} {h}">',
           f'<line x1="20" y1="{h-60}" x2="{w-20}" y2="{h-60}" class="axis"/>']
    seen = {}
    for v in data:
        k = seen.get(v, 0); seen[v] = k + 1
        out.append(f'<circle cx="{X(v):.1f}" cy="{h-90-k*44}" r="16" class="pt pop"/>')
    for v in range(lo, hi + 1):
        out.append(f'<text x="{X(v):.1f}" y="{h-20}" class="glab" text-anchor="middle">{v}</text>')
    out.append("</svg>")
    return "".join(out)

def M(t): return '<div class="mono">' + t + '</div>'

SCENES = []
SCENES.append(dict(padtop=150, beats=[
    "Bar chart or histogram? They look almost the same.",
    "But use the wrong one in an assignment or exam, and you've thrown away an easy mark.",
    "Here's how to pick the right graph every time, starting with one question about your data."],
  label="The hook", layout="center", els=[
  (0, "pen", '<div class="pen huge">Bar chart or histogram?</div>', None, ""),
  (1, "stamp", '<div class="tag">Easy mark. Easy to lose.</div>', "easy mark", ""),
  (2, "up",  '<div class="mid gap">What kind of data is it?</div>', "one question", ""),]))
SCENES.append(dict(padtop=130, beats=[
    "Data comes in two main kinds. Categorical data is names or groups, like eye colour or favourite sport.",
    "Numerical data is numbers you can do maths with. It splits again.",
    "Discrete data is counted, like the number of siblings. Continuous data is measured, like height or time."],
  label="Types of data", layout="center", els=[
  (0, "up",  '<div class="srow"><span class="eq">categorical</span><span class="sm">names or groups</span></div>', "Categorical data", ""),
  (1, "up",  '<div class="srow"><span class="eq pn">numerical</span><span class="sm">numbers you can calculate with</span></div>', "Numerical data", ""),
  (2, "up",  '<div class="srow"><span class="eq mr">discrete</span><span class="sm">counted: siblings</span></div>', "Discrete data", ""),
  (2, "up",  '<div class="srow"><span class="eq mr">continuous</span><span class="sm">measured: height, time</span></div>', "Continuous data", ""),]))
SCENES.append(dict(padtop=120, beats=[
    "A bar chart is for categorical data. Each category gets its own bar, and there are gaps between them.",
    "The gaps say these are separate groups. You could even swap the order around.",
    "A histogram is for numerical data grouped into intervals, especially measurements.",
    "Its bars touch, because one interval runs straight into the next. And the order can never change."],
  label="Bar chart vs histogram", els=[
  (0, "up",  M('Bar chart · frequency of favourite sport'), None, ""),
  (0, "up",  bars("b1", 900, 300, [8, 5, 7], ["netball", "tennis", "soccer"], gap=80), "gets its own bar", ""),
  (2, "up",  M('Histogram · frequency vs travel time (min)'), "A histogram", ""),
  (3, "up",  bars("b2", 900, 300, TFREQ, ["0", "10", "20", "30", "40", "50", "60"]), "bars touch", ""),]))
SCENES.append(dict(padtop=80, beats=[
    "Let's build one. Twenty students wrote down their travel time to school, in minutes.",
    "Group the times into equal intervals, and count how many land in each. That's your frequency table.",
    "Zero to under ten has two. Ten to under twenty has five. Twenty to under thirty has seven.",
    "Then three, two and one. Check they add to twenty.",
    "The tallest bar is the modal class. Here it's twenty to under thirty minutes."],
  label="Frequency table to histogram", right=bars("b3", 700, 560, TFREQ, ["0", "10", "20", "30", "40", "50", "60"]), right_beat=4, right_at="tallest bar", els=[
  (0, "up",  M('Example 1 · 20 travel times · histogram: frequency vs minutes'), None, ""),
  (1, "up",  table([["Time (min)", "Frequency"], ["0 to &lt;10", "2"], ["10 to &lt;20", "5"], ["20 to &lt;30", "7"], ["30 to &lt;40", "3"], ["40 to &lt;50", "2"], ["50 to &lt;60", "1"]]), "frequency table", ""),
  (3, "up",  '<div class="res s">' + TICK + '<span class="sm">total = 20</span></div>', "add to twenty", ""),
  (4, "up",  '<div class="sm">Modal class: ' + hl('20 to &lt;30') + '</div>', "modal class", ""),]))
SCENES.append(dict(padtop=80, beats=[
    "A stem and leaf plot does a similar job, but it keeps every actual value.",
    "The stem is the tens digit and the leaf is the units digit. So two, then a one, means twenty one.",
    "Write the leaves in order, and always include a key.",
    "Turn your head sideways and you'll see the same shape as the histogram we just built.",
    "And for small sets of counted data, use a dot plot. One dot per value. Here, the mode is two siblings, and six sits out on its own."],
  label="Stem plots and dot plots", right=dots("d1", 700, 420, SIBS, 0, 6), right_beat=4, right_at="use a dot plot", els=[
  (0, "up",  M('Stem-and-leaf · travel time'), None, ""),
  (1, "pen", '<div class="wl s"><span class="pen">0 | 5 8</span></div><div class="wl s"><span class="pen">1 | 2 4 5 7 8</span></div><div class="wl s"><span class="pen">2 | 1 2 2 4 5 7 9</span></div>', "The stem", ""),
  (1, "pen", '<div class="wl s"><span class="pen">3 | 1 3 6</span></div><div class="wl s"><span class="pen">4 | 1 8</span></div><div class="wl s"><span class="pen">5 | 7</span></div>', "tens digit", ""),
  (2, "up",  '<div class="sm">Key: 2 | 1 means 21 minutes</div>', "include a key", ""),
  (4, "up",  '<div class="sm">Dot plot: siblings, mode 2</div>', "mode is two", ""),]))
SCENES.append(dict(padtop=80, beats=[
    "Once it's drawn, describe the shape.",
    "Symmetrical means both sides look about the same.",
    "Positively skewed means there's a long tail to the right, towards the bigger values. Our travel times are positively skewed.",
    "Negatively skewed means the long tail points left.",
    "And if there are two clear peaks, it's bimodal. That often means two different groups are mixed together."],
  label="Describing shape", layout="cards", els=[
  (0, "up",  '<div class="mid">Shape</div>', None, ""),
  (1, "card", '<div class="card"><div class="eq">symmetric</div>' + bars("s1", 470, 300, [1, 3, 6, 3, 1], [], gap=2) + '</div>', "Symmetrical", ""),
  (2, "card", '<div class="card"><div class="eq pn">positive skew</div>' + bars("s2", 470, 300, [5, 7, 3, 2, 1], [], gap=2) + '</div>', "Positively skewed", ""),
  (3, "card", '<div class="card"><div class="eq mr">negative skew</div>' + bars("s3", 470, 300, [1, 2, 3, 7, 5], [], gap=2) + '</div>', "Negatively skewed", ""),
  (4, "up",  '<div class="sm">Two clear peaks: ' + hl('bimodal') + '</div>', "bimodal", ""),]))
SCENES.append(dict(padtop=120, beats=[
    "Now the mistakes that cost marks.",
    "Mistake one. Naming the skew after where the tall bars are.",
    "Skew is named after the tail. Tall bars on the left with a tail to the right is positive skew.",
    "Mistake two. Drawing a histogram for eye colour.",
    "Eye colour is categorical, so it needs a bar chart with gaps."],
  label="Mistakes that cost marks", layout="mistakes", els=[
  (0, "up",  '<div class="mid mr">Mistakes that cost marks</div>', None, ""),
  (1, "up",  '<div class="mono gap">Mistake 1 · skew</div>', None, ""),
  (1, "pen", '<div class="mrow"><div class="wrong">' + CROSS + '<span class="pen">' + strike('named by the peak') + '</span></div></div>', "tall bars", ""),
  (2, "pen", '<div class="mrow"><div class="right">' + TICK + '<span class="pen">named by the tail</span></div></div>', "after the tail", ""),
  (3, "up",  '<div class="mono gap">Mistake 2 · eye colour</div>', None, ""),
  (3, "pen", '<div class="mrow"><div class="wrong">' + CROSS + '<span class="pen">' + strike('histogram') + '</span></div></div>', "histogram for eye", ""),
  (4, "pen", '<div class="mrow"><div class="right">' + TICK + '<span class="pen">bar chart</span></div></div>', "needs a bar chart", ""),]))
SCENES.append(dict(padtop=20, beats=[
    "Here's an exam style question to finish. The histogram shows the heights of twenty students.",
    "Part a, state the modal class. Part b, what percentage are at least one hundred and eighty centimetres tall? Part c, describe the shape.",
    "Pause the video and have a go first.",
    "Welcome back. Part a. The tallest bar is one hundred and eighty to under one hundred and ninety.",
    "Part b. Eight plus two is ten students. Ten out of twenty is fifty percent.",
    "Part c. The long tail points to the left, so the distribution is negatively skewed."],
  label="Exam-style question", right=bars("b4", 700, 520, HEIGHTS, ["150", "160", "170", "180", "190", "200"]), right_beat=0, right_at="histogram shows", pause=2, els=[
  (0, "up",  '<div class="qbox"><span class="tag small">Exam-style</span><span class="qtext">Frequency histogram of 20 heights (cm). (a) Modal class? (b) % at least 180 cm? (c) Shape?</span></div>', None, ""),
  (3, "pen", '<div class="wl s">' + num("a") + '<span class="pen">180 to &lt;190</span></div>', "tallest bar", ""),
  (4, "pen", '<div class="wl s">' + num("b") + '<span class="pen">(8 + 2) / 20 = ' + hl('50%') + '</span></div>', "Eight plus two", ""),
  (5, "pen", '<div class="wl s">' + num("c") + '<span class="pen">' + hl('negatively skewed') + '</span></div>', "long tail", ""),]))
SCENES.append(dict(padtop=170, beats=[
    "So, start with the type of data. Categories get a bar chart. Grouped measurements get a histogram. Small data sets suit a dot plot or stem plot.",
    "Next in the playlist is summary statistics, where we put numbers on the centre and the spread.",
    "And if you want more practice questions like these, the Show Your Working study guide for your course is linked below. See you in the next one."],
  label="Summary", layout="center", els=[
  (0, "up",  '<div class="srow"><span class="eq">categories</span><span class="sm">bar chart</span></div>', "Categories get", ""),
  (0, "up",  '<div class="srow"><span class="eq pn">grouped measurements</span><span class="sm">histogram</span></div>', "Grouped measurements", ""),
  (0, "up",  '<div class="srow"><span class="eq mr">small data set</span><span class="sm">dot plot or stem plot</span></div>', "Small data sets", ""),
  (1, "stamp", '<div class="tag gap">Next up: Summary statistics →</div>', None, ""),]))

YT = dict(
    title="Histograms vs Bar Charts: Pick the Right Graph",
    hook="How to display data: bar chart vs histogram, frequency tables with grouped data, stem and leaf plots, dot plots, and describing skew and modes.",
    chapters=["Bar chart or histogram?", "Types of data", "Bar charts and histograms", "Frequency table to histogram",
              "Stem plots and dot plots", "Describing shape", "Common mistakes that cost marks", "Exam-style question", "Summary"],
    covered=["Categorical, discrete and continuous data", "When to use a bar chart, histogram, stem plot or dot plot",
             "Building a grouped frequency table and histogram", "Modal class", "Symmetry, positive skew, negative skew and bimodal data"],
    assumes="percentages",
    problems=[(3, "Group 20 travel times into classes and draw a histogram."), (7, "For a histogram of 20 heights, find the modal class, the percentage at least 180 cm, and the shape.")],
    tags=["histogram", "bar chart", "histogram vs bar chart", "stem and leaf plot", "dot plot", "frequency table",
          "skewness", "modal class", "univariate data"],
    hashtags=["maths", "statistics", "histograms"],
)
THUMB = dict(title_a="DATA ", title_b="DISPLAYS", pen="bar chart ≠ histogram",
             head="WHICH <span class=\"hlwrap\">GRAPH?<b></b></span>", stamp_big="?", stamp_small="gaps or no")
SHORTS = [dict(title="Bar chart or histogram? Know the difference", scenes=[0, 1, 2], caption_hook="Gaps or no gaps? It matters.")]
