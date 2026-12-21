"""Time series: trend, seasonality and irregular fluctuations (STA15)."""
from lib import plot, TICK, CROSS, hl, strike, num

ID = "STA15"
TITLE = "Time series: trend, seasonality and fluctuations"
FOOTER = "Statistics"


def joined(pts, cls="ink"):
    """Straight segments through the data points, as plot() lines (one per gap, so every corner is exact)."""
    return [((lambda x, a=a, b=b: a[1] + (b[1] - a[1]) * (x - a[0]) / (b[0] - a[0])), cls, a[0], b[0])
            for a, b in zip(pts, pts[1:])]


def ser(ys, x0=1): return [(x0 + i, y) for i, y in enumerate(ys)]


def mini(gid, ys, extra=()):
    return plot(gid, 470, 310, (0, len(ys) + 1), (0, 10), points=ser(ys), lines=joined(ser(ys)) + list(extra), card=True)


SHOP = [84, 52, 40, 72, 80, 48, 36, 68, 76, 44, 32, 64]          # quarterly sales, $000
LIB = [20, 22, 23, 26, 27, 12, 29, 31, 33, 34]                   # library visits, thousands, 2015 to 2024
BUS = [40, 42, 39, 41, 40, 42, 60, 62, 59, 61, 60, 62]           # passengers per day, by month
ELEC = [5, 8, 12, 7, 6, 9, 13, 8, 7, 10, 14, 9]                  # electricity use, hundreds of kWh
T_TREND = [2, 2.9, 3.2, 4.4, 4.8, 6, 6.3, 7.5, 8]
T_SEAS = [3, 5, 8, 5, 3, 5, 8, 5, 3, 5, 8, 5]
T_IRR = [5, 5.8, 4.6, 5.3, 6.1, 4.4, 5.2, 4.7, 5.6]
T_CYC = [4, 6, 7.5, 7, 5, 3, 2.5, 3.5, 5.5, 7.5, 8, 7.2, 5.6, 4.2]
T_STR = [3, 3.4, 2.8, 3.2, 3, 7, 7.3, 6.8, 7.2, 7]
T_OUT = [3, 3.6, 4, 4.4, 9, 5.2, 5.7, 6, 6.6]
QT = ((1, "Y1"), (5, "Y2"), (9, "Y3"))

SCENES = []
SCENES.append(dict(padtop=110, beats=[
    "An ice cream shop sells thirty two thousand dollars in one quarter. The next quarter, it sells sixty four thousand. Sales just doubled!",
    "The owner says, business is booming. But this shop is actually shrinking. Can you see why?",
    "You only need to know what to look for in a time series plot. Trend, seasonality, and irregular fluctuations."],
  label="The hook", right=plot("g1", 640, 560, (0, 13), (0, 100), points=ser(SHOP), lines=joined(ser(SHOP)), xt=QT, yt=(0, 20, 40, 60, 80, 100), xlab="quarter 1 of each year marked", ylab="sales ($000)"), right_beat=1, right_at="But this shop", els=[
  (0, "up",  '<div class="mono">Ice cream shop · quarterly sales</div>', None, ""),
  (0, "pen", '<div class="pen huge">$32 000 → $64 000</div>', "thirty two thousand", ""),
  (1, "pen", '<div class="pen big2">' + strike('“business is booming”') + '</div>', "business is booming", ""),
  (1, "stamp", '<div class="tag">It\'s shrinking.</div>', "actually shrinking", ""),
  (2, "up",  '<div class="sm gap">' + hl('trend + seasonality + fluctuations') + '</div>', "Trend, seasonality", ""),]))

SCENES.append(dict(padtop=170, beats=[
    "A time series is just one variable, measured again and again over time. Usually at equal gaps, like every month, every quarter, or every year.",
    "Time always goes on the horizontal axis, because time is the explanatory variable. The thing you're measuring goes on the vertical axis.",
    "Then plot each value, and join the points with straight lines, in order. The lines make the pattern easier to see.",
    "Here's the habit to build. Don't stare at one point and the next. Look at the whole plot, from left to right."],
  label="The idea: one variable over time", els=[
  (0, "up",  '<div class="mono">Same measurement · again and again · equal gaps</div>', None, ""),
  (1, "pen", '<div class="wl"><span class="pen">time → ' + hl('horizontal axis') + '</span></div>', "Time always goes", ""),
  (1, "pen", '<div class="wl"><span class="pen">the measurement → vertical axis</span></div>', "The thing you're measuring", ""),
  (2, "pen", '<div class="wl"><span class="pen">join the points in order</span></div>', "join the points", ""),
  (3, "up",  '<div class="res">' + TICK + '<span class="sm">read the whole plot, left to right</span></div>', "Look at the whole plot", ""),]))

SCENES.append(dict(padtop=70, beats=[
    "Three features turn up again and again.",
    "First, the trend. That's the long term direction. Is the data generally increasing, generally decreasing, or staying about level?",
    "Second, seasonality. That's a pattern that repeats at the same time in every period, over a year or less. Think every summer, every December, or every weekend.",
    "Third, irregular fluctuations. These are small, random ups and downs that you can't predict. Nearly every real data set has them.",
    "One plot can have all three at once."],
  label="Three features", layout="cards", els=[
  (0, "up",  '<div class="mid">Three features to name</div>', None, ""),
  (1, "card", '<div class="card"><div class="eq pn">trend</div>' + mini("g2", T_TREND) + '<div class="pen sm2">long-term direction</div></div>', None, ""),
  (2, "card", '<div class="card"><div class="eq mr">seasonality</div>' + mini("g3", T_SEAS) + '<div class="pen sm2 mr">repeats every period</div></div>', None, ""),
  (3, "card", '<div class="card"><div class="eq">irregular</div>' + mini("g4", T_IRR) + '<div class="pen sm2">random ups and downs</div></div>', None, ""),
  (4, "up",  '<div class="sm">One plot can have all three at once.</div>', None, ""),]))

SCENES.append(dict(padtop=70, beats=[
    "Three more words that earn marks when you see them.",
    "A cycle is a long rise and fall, over more than a year, and usually with no fixed length. The economy does this.",
    "A structural change is a sudden, lasting shift. The pattern jumps to a new level or a new direction, and it stays there.",
    "And an outlier is one value that sits well away from the pattern around it. Then everything goes back to normal.",
    "So one odd point is an outlier. A shift that lasts is a structural change."],
  label="Three more to spot", layout="cards", els=[
  (0, "up",  '<div class="mid">Three more to spot</div>', None, ""),
  (1, "card", '<div class="card"><div class="eq pn">cycle</div>' + mini("g5", T_CYC) + '<div class="pen sm2">longer than a year</div></div>', None, ""),
  (2, "card", '<div class="card"><div class="eq mr" style="font-size:54px;line-height:82px;white-space:nowrap">structural change</div>' + mini("g6", T_STR) + '<div class="pen sm2 mr">shifts and stays there</div></div>', None, ""),
  (3, "card", '<div class="card"><div class="eq">outlier</div>' + mini("g7", T_OUT) + '<div class="pen sm2">one odd value</div></div>', None, ""),
  (4, "up",  '<div class="sm">one odd point = outlier · a lasting shift = structural change</div>', "So one odd point", ""),]))

SCENES.append(dict(padtop=110, beats=[
    "Example one. This plot shows the visits to a town library each year, from twenty fifteen to twenty twenty four. Describe the time series.",
    "Start with the trend. Visits go from twenty thousand up to thirty four thousand. So there's an increasing trend.",
    "Next, anything unusual? In twenty twenty, there were only twelve thousand visits. The years around it are close to thirty thousand. That's an outlier.",
    "Is it a structural change? No. In twenty twenty one, the visits are straight back to the old pattern.",
    "And seasonality? We can't tell. There's only one value per year, and seasonality happens inside a year.",
    "Now write it in context. Library visits show an increasing trend from twenty fifteen to twenty twenty four, with an outlier in twenty twenty."],
  label="Example 1", right=plot("g8", 640, 560, (2014, 2025), (0, 40), points=[p for p in ser(LIB, 2015) if p[0] != 2020], out_pts=[(2020, 12)], lines=joined(ser(LIB, 2015)), xt=(2015, 2018, 2021, 2024), yt=(0, 10, 20, 30, 40), xlab="year", ylab="visits (thousands)"), right_beat=0, right_at="This plot shows", els=[
  (0, "up",  '<div class="mono">Example 1 · describe the time series</div>', None, ""),
  (1, "pen", '<div class="wl s">' + num(1) + '<span class="pen">20 000 → 34 000: ' + hl('increasing trend') + '</span></div>', "Visits go from", ""),
  (2, "pen", '<div class="wl s">' + num(2) + '<span class="pen">2020: only 12 000 → ' + hl('outlier') + '</span></div>', "In twenty twenty", ""),
  (3, "pen", '<div class="wl s">' + num(3) + '<span class="pen">back to normal → not structural</span></div>', "straight back", ""),
  (4, "pen", '<div class="wl s">' + num(4) + '<span class="pen">yearly data → can\'t show seasonality</span></div>', "only one value per year", ""),
  (5, "up",  '<div class="res s">' + TICK + '<span class="sm">Library visits show an increasing trend from 2015 to 2024, with an outlier in 2020.</span></div>', "Library visits show", ""),]))

SCENES.append(dict(padtop=110, beats=[
    "Example two. A bus route records its average number of passengers per day, for twelve months. A train station opened nearby at the start of month seven. Describe what happened.",
    "For months one to six, the values stay close to forty. Just small irregular fluctuations. No clear trend.",
    "Then in month seven, it jumps to sixty. And look at what happens next. It stays close to sixty.",
    "A sudden shift that lasts. That's a structural change, between month six and month seven.",
    "This matters if you want to make a prediction. Use the data after the change. One line through all twelve months would mix two different patterns."],
  label="Example 2", right=plot("g9", 640, 560, (0, 13), (0, 80), points=ser(BUS), lines=joined(ser(BUS)), xt=(1, 3, 5, 7, 9, 11), yt=(0, 20, 40, 60, 80), xlab="month", ylab="passengers per day"), right_beat=0, right_at="for twelve months", els=[
  (0, "up",  '<div class="mono">Example 2 · what happened to the bus route?</div>', None, ""),
  (1, "pen", '<div class="wl s">' + num(1) + '<span class="pen">months 1–6: close to 40</span></div>', "close to forty", ""),
  (2, "pen", '<div class="wl s">' + num(2) + '<span class="pen">months 7–12: close to 60</span></div>', "It stays close to sixty", ""),
  (3, "pen", '<div class="wl s">' + num(3) + '<span class="pen">sudden + lasting → ' + hl('structural change') + '</span></div>', "A sudden shift", ""),
  (4, "up",  '<div class="res s">' + TICK + '<span class="sm">to predict, use only the data after the change</span></div>', "Use the data after", ""),]))

SCENES.append(dict(padtop=110, beats=[
    "Back to the ice cream shop. Sales doubled from quarter three to quarter four. But quarter three is winter, and quarter four heads into summer.",
    "That jump happens every single year. It's seasonality, not growth.",
    "To see the real direction, compare the same quarter in different years. Quarter four was seventy two thousand, then sixty eight, then sixty four.",
    "It drops by four thousand every year. And every other quarter does the same.",
    "So the trend is decreasing, with strong seasonality. The shop is shrinking, even though sales just doubled!"],
  label="Back to the hook", right=plot("g10", 640, 560, (0, 13), (0, 100), points=[p for p in ser(SHOP) if p[0] % 4], out_pts=[(4, 72), (8, 68), (12, 64)], lines=joined(ser(SHOP)) + [((lambda x: 76 - x), "maroon", 4, 12)], xt=QT, yt=(0, 20, 40, 60, 80, 100), xlab="quarter 1 of each year marked", ylab="sales ($000)"), right_beat=0, right_at="Sales doubled", els=[
  (0, "up",  '<div class="mono">Back to the hook · is the shop growing?</div>', None, ""),
  (1, "pen", '<div class="wl s">' + num(1) + '<span class="pen">up in Q4 every year → ' + hl('seasonality') + '</span></div>', "every single year", ""),
  (2, "pen", '<div class="wl s">' + num(2) + '<span class="pen">compare Q4 with Q4:</span></div>', "compare the same quarter", ""),
  (2, "pen", '<div class="wl"><span class="num ghost"></span><span class="pen">72 → 68 → 64</span></div>', "seventy two thousand", ""),
  (3, "up",  '<div class="wl"><span class="num ghost"></span><span class="sm">down $4000 every year</span></div>', "drops by four thousand", ""),
  (4, "stamp", '<div class="answer">' + hl('decreasing trend') + '</div>', "the trend is decreasing", ""),]))

SCENES.append(dict(padtop=100, beats=[
    "Now, the mistakes that cost marks.",
    "Mistake one. Calling every up and down pattern seasonal. If the peaks are several years apart, it can't be seasonal.",
    "Seasonality repeats at the same time, within a year or less. Longer than that is a cycle.",
    "Mistake two. Writing, it goes up and down. That describes nothing.",
    "Name each feature, and put it in context. Sales show a decreasing trend, with seasonal peaks in quarter one."],
  label="Mistakes that cost marks", layout="mistakes", els=[
  (0, "up",  '<div class="mid mr">Mistakes that cost marks</div>', None, ""),
  (1, "up",  '<div class="mono gap">Mistake 1 · cycle or season?</div>', None, ""),
  (1, "pen", '<div class="mrow"><div class="wrong">' + CROSS + '<span class="pen">' + strike('peaks every 6 years, so it\'s seasonal') + '</span></div></div>', "several years apart", ""),
  (2, "pen", '<div class="mrow"><div class="right">' + TICK + '<span class="pen">longer than a year → a cycle</span></div></div>', "Longer than that", ""),
  (3, "up",  '<div class="mono gap">Mistake 2 · no features, no context</div>', None, ""),
  (3, "pen", '<div class="mrow"><div class="wrong">' + CROSS + '<span class="pen">' + strike('“it goes up and down”') + '</span></div></div>', "it goes up and down", ""),
  (4, "pen", '<div class="mrow"><div class="right">' + TICK + '<span class="pen">sales show a decreasing trend, with peaks in Q1</span></div></div>', "Sales show", ""),]))

SCENES.append(dict(padtop=0, beats=[
    "Here's an exam style question to finish. The plot shows a home's electricity use each quarter, for three years. Part a, describe the trend and the seasonality. Part b, in year three, the use fell from fourteen hundred to nine hundred kilowatt hours between quarter three and quarter four. Sam says this shows a decreasing trend. Is Sam correct?",
    "Pause the video and have a go first.",
    "Welcome back. Part a. Look at the peaks. Twelve hundred, thirteen hundred, fourteen hundred. They're rising. The low points rise too, from five, to six, to seven hundred.",
    "So electricity use has an increasing trend.",
    "The highest value is in quarter three, every year. That's winter heating. So there is seasonality, with a peak in quarter three and a low in quarter one.",
    "Part b. Sam is not correct. The use falls from quarter three to quarter four every year, so that drop is seasonal.",
    "Compare quarter four with quarter four instead. Seven hundred, eight hundred, nine hundred. It's going up. That's an increasing trend."],
  label="Exam-style question", right=plot("g11", 640, 500, (0, 13), (0, 16), points=ser(ELEC), lines=joined(ser(ELEC)), xt=QT, yt=(0, 4, 8, 12, 16), xlab="quarter 1 of each year marked", ylab="use (hundreds of kWh)"), right_beat=0, right_at="The plot shows", pause=1, els=[
  (0, "up",  '<div class="qbox"><span class="tag small">Exam-style</span><span class="qtext">(a) Describe the trend and seasonality in this home\'s electricity use. (b) Use fell from Q3 to Q4 in year 3. Sam says this shows a decreasing trend. Is Sam correct?</span></div>', None, ""),
  (2, "pen", '<div class="wl s">' + num("a") + '<span class="pen">peaks: 1200 → 1300 → 1400 kWh</span></div>', "Twelve hundred", ""),
  (3, "pen", '<div class="wl s"><span class="num ghost"></span><span class="pen">' + hl('increasing trend') + '</span></div>', "increasing trend", ""),
  (4, "pen", '<div class="wl s"><span class="num ghost"></span><span class="pen">seasonal: high in Q3, low in Q1</span></div>', "there is seasonality", ""),
  (5, "pen", '<div class="wl s">' + num("b") + '<span class="pen">No. Q4 is lower every year: seasonal</span></div>', "Sam is not correct", ""),
  (6, "pen", '<div class="wl s"><span class="num ghost"></span><span class="pen">Q4: 700 → 800 → 900, so ' + hl('up') + '</span></div>', "Seven hundred, eight hundred", ""),]))

SCENES.append(dict(padtop=130, beats=[
    "So, three features. Trend is the long term direction. Seasonality repeats at the same time every period. Irregular fluctuations are random. And watch for outliers and structural change.",
    "Next in the playlist is smoothing with moving averages. It's how you flatten out the seasons, so the trend is easy to see.",
    "And if you want more practice questions like these, the Show Your Working study guide for your course is linked below. See you in the next one."],
  label="Summary", layout="center", els=[
  (0, "up",  '<div class="mid">' + hl('Describe a time series') + '</div>', None, ""),
  (0, "up",  '<div class="srow gap"><span class="eq">trend</span><span class="sm">long-term direction</span></div>', "Trend is", ""),
  (0, "up",  '<div class="srow"><span class="eq pn">seasonality</span><span class="sm">repeats at the same time every period</span></div>', "Seasonality repeats", ""),
  (0, "up",  '<div class="srow"><span class="eq">irregular</span><span class="sm">random ups and downs</span></div>', "Irregular fluctuations", ""),
  (0, "up",  '<div class="srow"><span class="eq mr">also</span><span class="sm">outliers and structural change</span></div>', "watch for outliers", ""),
  (1, "stamp", '<div class="tag gap">Next up: Moving averages →</div>', None, ""),]))

# --- packaging -------------------------------------------------------------
YT = dict(
    title="Time Series: Trend, Seasonality and the $64k Trap",
    hook="How to describe a time series plot: trend, seasonality and irregular fluctuations, plus cycles, outliers and structural change. Worked examples in context, and an exam-style question on telling a seasonal drop from a decreasing trend.",
    chapters=["Sales doubled, but the shop is shrinking", "What a time series is", "Trend, seasonality and irregular fluctuations",
              "Cycles, structural change and outliers", "Example 1: library visits", "Example 2: a structural change",
              "Back to the ice cream shop", "Common mistakes that cost marks", "Exam-style question: electricity use", "Summary"],
    covered=["Reading a time series plot, with time on the horizontal axis",
             "Trend, seasonality and irregular fluctuations",
             "Cycles, outliers and structural change, and how to tell them apart",
             "Comparing the same season in different years to see the trend",
             "Describing a time series in context for full marks"],
    assumes="reading a line graph",
    problems=[(4, "Describe the time series of yearly library visits from 2015 to 2024."),
              (5, "A bus route averages about 40 passengers a day, then about 60 from month 7. Describe what happened."),
              (6, "An ice cream shop's sales double from Q3 to Q4. Is the business growing?"),
              (8, "Describe the trend and seasonality in a home's electricity use. Does a fall from Q3 to Q4 show a decreasing trend?")],
    tags=["time series", "time series plot", "trend and seasonality", "seasonality", "irregular fluctuations", "structural change",
          "time series analysis", "describe a time series", "general maths", "data analysis"],
    hashtags=["maths", "timeseries", "statistics"],
)
THUMB = dict(title_a="TIME", title_b="SERIES", pen="$32k → $64k",
             head="SALES UP?<br><span class=\"hlwrap\">LOOK AGAIN<b></b></span>",
             stamp_big="$64k", stamp_small="Q4 vs Q4")
SHORTS = [dict(title="Sales doubled, but the shop is shrinking", scenes=[0, 6],
               caption_hook="Sales doubled. The shop is shrinking.")]
