"""Smoothing time series: moving averages (STA16)."""
from lib import plot, table, TICK, CROSS, hl, strike, frac, num

ID = "STA16"
TITLE = "Smoothing time series: moving averages"
FOOTER = "Statistics"


def joined(pts, cls="ink"):
    """Straight segments through the data points, as plot() lines (one per gap, so every corner is exact)."""
    return [((lambda x, a=a, b=b: a[1] + (b[1] - a[1]) * (x - a[0]) / (b[0] - a[0])), cls, a[0], b[0])
            for a, b in zip(pts, pts[1:])]


def ser(ys, x0=1): return [(x0 + i, y) for i, y in enumerate(ys)]


SHOP = [84, 52, 40, 72, 80, 48, 36, 68, 76, 44, 32, 64]            # quarterly sales, $000 (same shop as STA15)
SHOP_C = [61.5, 60.5, 59.5, 58.5, 57.5, 56.5, 55.5, 54.5]          # centred four-point means, quarters 3 to 10
CAFE = [14, 20, 11, 17, 23, 14, 20]                                # customers per hour, days 1 to 7
CAFE3 = [15, 16, 17, 18, 19]                                       # three-point means, days 2 to 6
MED = [3, 5, 4, 12, 6, 7, 9]                                       # median smoothing data, weeks 1 to 7
MED3 = [4, 5, 6, 7, 7]                                             # three-point medians, weeks 2 to 6
SNOW = [30, 46, 62, 42, 40]                                        # exam: bookings, Q1 Y1 to Q1 Y2
QT = ((1, "Y1"), (5, "Y2"), (9, "Y3"))

SCENES = []
SCENES.append(dict(padtop=130, beats=[
    "Four quarters of sales. Eighty four, fifty two, forty, seventy two. The average is sixty two. Looks simple, right?",
    "But where do you plot it? Quarter two? Quarter three?",
    "Neither! It lands in between them. This is the exact spot where people drop marks, and the fix is one extra step."],
  label="The hook", layout="center", els=[
  (0, "up",  '<div class="mono">Four-point moving average · quarterly sales ($000)</div>', None, ""),
  (0, "pen", '<div class="pen huge">84, 52, 40, 72 → 62</div>', "Eighty four", ""),
  (1, "up",  '<div class="mid">Which quarter does 62 belong to?</div>', "where do you plot it", ""),
  (2, "stamp", '<div class="tag">Neither Q2 nor Q3.</div>', "Neither", ""),
  (2, "up",  '<div class="big gap">' + hl('centre it') + '</div>', "one extra step", ""),]))

SCENES.append(dict(padtop=110, beats=[
    "Real data jumps around. Seasons and random fluctuations can hide the trend. Smoothing takes those bumps out.",
    "A moving average, or moving mean, does it like this. Take a few values in a row and find their average. Plot it at the middle of the group. Then slide along one, and do it again.",
    "How many values should you use? If the data is seasonal, match the season. Four for quarterly data, twelve for monthly data, seven for daily data with a weekly pattern.",
    "That way, every average includes each season exactly once, so the seasonal ups and downs cancel out."],
  label="The idea: slide an average along", right=plot("g1", 640, 560, (0, 13), (0, 100), points=ser(SHOP), lines=joined(ser(SHOP)) + joined(ser(SHOP_C, 3), "blue"), xt=QT, yt=(0, 20, 40, 60, 80, 100), xlab="quarter 1 of each year marked", ylab="sales ($000)", tags=[(6.5, 90, "smoothed line in blue", "middle")]), right_beat=0, right_at="Smoothing takes", els=[
  (0, "up",  '<div class="mono">Smoothing · take the bumps out, see the trend</div>', None, ""),
  (1, "pen", '<div class="wl s">' + num(1) + '<span class="pen">average a few values in a row</span></div>', "Take a few values", ""),
  (1, "pen", '<div class="wl s">' + num(2) + '<span class="pen">plot it at the ' + hl('middle') + '</span></div>', "Plot it at the middle", ""),
  (1, "pen", '<div class="wl s">' + num(3) + '<span class="pen">slide along one, repeat</span></div>', "slide along one", ""),
  (2, "up",  '<div class="res s"><span class="sm">quarterly → 4 · monthly → 12 · daily (weekly pattern) → 7</span></div>', "Four for quarterly", ""),
  (3, "up",  '<div class="sm">each season is counted once in every average</div>', "each season exactly once", ""),]))

SCENES.append(dict(padtop=70, beats=[
    "Example one. An odd number of points is the friendly case. Here are a cafe's customers per hour, over seven days. Find the three point moving averages.",
    "Take days one, two and three. Fourteen, plus twenty, plus eleven, is forty five. Divide by three. That's fifteen.",
    "The middle of those three days is day two. So fifteen goes in the day two column.",
    "Now slide along one. Days two, three and four. Twenty, plus eleven, plus seventeen, is forty eight. Divide by three. Sixteen, and it goes on day three.",
    "Keep sliding. Day four is seventeen, day five is eighteen, and day six is nineteen. The bumps are gone, and you can see a steady increasing trend.",
    "Notice day one and day seven stay blank. They don't have a value on both sides. That's normal."],
  label="Example 1: three points", els=[
  (0, "up",  '<div class="mono">Example 1 · three-point moving average</div>', None, ""),
  (0, "up",  table([["day"] + [str(i) for i in range(1, 8)], ["customers"] + [str(v) for v in CAFE]]), "a cafe's customers", ""),
  (1, "pen", '<div class="wl s">' + num(1) + '<span class="pen">(14 + 20 + 11) ÷ 3 = 45 ÷ 3 = ' + hl('15') + '</span></div>', "Fourteen, plus twenty", ""),
  (2, "pen", '<div class="wl s"><span class="num ghost"></span><span class="pen">middle of days 1, 2, 3 → day 2</span></div>', "The middle of those", ""),
  (3, "pen", '<div class="wl s">' + num(2) + '<span class="pen">(20 + 11 + 17) ÷ 3 = 48 ÷ 3 = ' + hl('16') + ' → day 3</span></div>', "Twenty, plus eleven", ""),
  (4, "up",  table([["day"] + [str(i) for i in range(1, 8)], ["smoothed", "–"] + [str(v) for v in CAFE3] + ["–"]]), "Keep sliding", ""),
  (5, "up",  '<div class="res s">' + TICK + '<span class="sm">no smoothed value for the first and last day</span></div>', "stay blank", ""),]))

SCENES.append(dict(padtop=60, beats=[
    "Now the tricky case. An even number of points. Back to our four quarters.",
    "Quarters one to four average sixty two. But the middle of four quarters is halfway between quarter two and quarter three. There's no such quarter!",
    "So slide along one, and find the next average. Fifty two, forty, seventy two, and eighty. That's two hundred and forty four, divided by four. Sixty one. It sits halfway between quarter three and quarter four.",
    "Here's the extra step. Average the two averages. Sixty two plus sixty one, divided by two, is sixty one point five.",
    "And what's halfway between those two spots? Exactly quarter three. A real quarter. That's called centring."],
  label="Even points: centre it", els=[
  (0, "up",  table([["quarter", "Q1", "Q2", "Q3", "Q4", "Q1"], ["$000", "84", "52", "40", "72", "80"]]), "four quarters", ""),
  (1, "pen", '<div class="wl s">' + num(1) + '<span class="pen">(84 + 52 + 40 + 72) ÷ 4 = 62</span></div>', "average sixty two", ""),
  (1, "up",  '<div class="wl s"><span class="num ghost"></span><span class="sm">sits between Q2 and Q3</span></div>', "halfway between quarter two", ""),
  (2, "pen", '<div class="wl s">' + num(2) + '<span class="pen">(52 + 40 + 72 + 80) ÷ 4 = 61</span></div>', "Fifty two, forty", ""),
  (2, "up",  '<div class="wl s"><span class="num ghost"></span><span class="sm">sits between Q3 and Q4</span></div>', "halfway between quarter three", ""),
  (3, "pen", '<div class="wl s">' + num(3) + '<span class="pen">(62 + 61) ÷ 2 = ' + hl('61.5') + '</span></div>', "Sixty two plus sixty one", ""),
  (4, "stamp", '<div class="answer">61.5 goes on Q3</div>', "Exactly quarter three", ""),]))

SCENES.append(dict(padtop=110, beats=[
    "Do that for all twelve quarters, and look what happens. The big seasonal swings disappear.",
    "The smoothed values go from sixty one point five, down to fifty four point five. Now the decreasing trend is obvious.",
    "Centring with four points costs you two values at the start, and two at the end. So twelve values give eight smoothed ones.",
    "Want to do it in one line? Take the five values, eighty four to eighty, but halve the two on the ends. Half of eighty four is forty two. Half of eighty is forty. Then forty two, plus fifty two, plus forty, plus seventy two, plus forty, is two hundred and forty six. Divide by four. Sixty one point five again."],
  label="Back to the hook", right=plot("g2", 640, 560, (0, 13), (0, 100), points=ser(SHOP), out_pts=ser(SHOP_C, 3), lines=joined(ser(SHOP)) + joined(ser(SHOP_C, 3), "blue"), xt=QT, yt=(0, 20, 40, 60, 80, 100), xlab="quarter 1 of each year marked", ylab="sales ($000)"), right_beat=0, right_at="look what happens", els=[
  (0, "up",  '<div class="mono">Back to the hook · all twelve quarters</div>', None, ""),
  (1, "pen", '<div class="wl s"><span class="pen">61.5 → 54.5: ' + hl('decreasing trend') + '</span></div>', "go from sixty one", ""),
  (2, "pen", '<div class="wl s"><span class="pen">lose 2 at each end: 12 → 8 values</span></div>', "costs you two values", ""),
  (3, "up",  '<div class="mono gap">One-line version · halve the two ends</div>', "Want to do it in one line", ""),
  (3, "pen", '<div class="wl s"><span class="pen">(½×84 + 52 + 40 + 72 + ½×80) ÷ 4</span></div>', "Half of eighty four", ""),
  (3, "pen", '<div class="wl s"><span class="pen">= (42 + 52 + 40 + 72 + 40) ÷ 4 = 246 ÷ 4 = ' + hl('61.5') + '</span></div>', "two hundred and forty six", ""),]))

SCENES.append(dict(padtop=110, beats=[
    "Some courses also use median smoothing, and you can do it straight from the graph. No adding, no dividing. The blue dots are where we're heading.",
    "Take three points in a row. Go across to the middle one. Then go up to the middle height. Put a dot there.",
    "Try weeks three, four and five. The heights are four, twelve and six. The middle height is six. So the dot goes at week four, height six.",
    "See what happened to that twelve? It was an unusual spike, and the median just ignored it. A mean would have been pulled up.",
    "Slide along, and the smoothed values are four, five, six, seven, seven."],
  label="Example 2: median smoothing", right=plot("g3", 640, 560, (0, 8), (0, 14), points=ser(MED), out_pts=ser(MED3, 2), lines=joined(ser(MED)) + joined(ser(MED3, 2), "blue"), xt=(1, 2, 3, 4, 5, 6, 7), yt=(0, 2, 4, 6, 8, 10, 12, 14), xlab="week", ylab="units sold"), right_beat=0, right_at="straight from the graph", els=[
  (0, "up",  '<div class="mono">Example 2 · three-point median smoothing</div>', None, ""),
  (1, "pen", '<div class="wl s">' + num(1) + '<span class="pen">across: the middle point</span></div>', "Go across", ""),
  (1, "pen", '<div class="wl s">' + num(2) + '<span class="pen">up: the ' + hl('middle height') + '</span></div>', "the middle height", ""),
  (2, "pen", '<div class="wl s">' + num(3) + '<span class="pen">weeks 3, 4, 5: 4, 12, 6 → plot (4, 6)</span></div>', "The heights are", ""),
  (3, "up",  '<div class="res s">' + TICK + '<span class="sm">the median ignores the spike</span></div>', "just ignored it", ""),
  (4, "pen", '<div class="wl s"><span class="num ghost"></span><span class="pen">smoothed: 4, 5, 6, 7, 7</span></div>', "four, five, six", ""),]))

SCENES.append(dict(padtop=120, beats=[
    "For a long list, let a spreadsheet do it. Say your first data value is in cell B two, and the rest go down the column.",
    "For three points, click on C three, next to the second value. Type equals average, open bracket, B two, colon, B four. Then fill down.",
    "For four points, centred, start in C four, next to the third value. It's the average of two averages. B two to B five, and B three to B six.",
    "Stop filling when the formula would run past the end of your data."],
  label="Using a spreadsheet", els=[
  (0, "up",  '<div class="mono">Spreadsheet · data starts in B2</div>', None, ""),
  (1, "up",  '<div class="mono gap">Three points · type in C3, fill down</div>', "click on C three", ""),
  (1, "pen", '<div class="pen">=AVERAGE(B2:B4)</div>', "equals average", ""),
  (2, "up",  '<div class="mono gap">Four points, centred · type in C4, fill down</div>', "start in C four", ""),
  (2, "pen", '<div class="pen" style="white-space:nowrap">=AVERAGE(AVERAGE(B2:B5), AVERAGE(B3:B6))</div>', "the average of two averages", ""),
  (3, "up",  '<div class="res">' + TICK + '<span class="sm">stop before the formula runs past your data</span></div>', "Stop filling", ""),]))

SCENES.append(dict(padtop=100, beats=[
    "Now, the mistakes that cost marks.",
    "Mistake one. Putting a four point average straight onto a quarter. It doesn't belong there yet.",
    "With an even number of points, centre it first. Average two averages in a row.",
    "Mistake two. Making up values for the ends, just to fill the table.",
    "The first and last spots don't have enough neighbours. Leave them blank."],
  label="Mistakes that cost marks", layout="mistakes", els=[
  (0, "up",  '<div class="mid mr">Mistakes that cost marks</div>', None, ""),
  (1, "up",  '<div class="mono gap">Mistake 1 · forgetting to centre</div>', None, ""),
  (1, "pen", '<div class="mrow"><div class="wrong">' + CROSS + '<span class="pen">' + strike('mean of Q1 to Q4 plotted at Q3') + '</span></div></div>', "straight onto a quarter", ""),
  (2, "pen", '<div class="mrow"><div class="right">' + TICK + '<span class="pen">even number → average two averages</span></div></div>', "centre it first", ""),
  (3, "up",  '<div class="mono gap">Mistake 2 · filling in the ends</div>', None, ""),
  (3, "pen", '<div class="mrow"><div class="wrong">' + CROSS + '<span class="pen">' + strike('copy the first value across') + '</span></div></div>', "Making up values", ""),
  (4, "pen", '<div class="mrow"><div class="right">' + TICK + '<span class="pen">leave the ends blank</span></div></div>', "Leave them blank", ""),]))

SCENES.append(dict(padtop=0, beats=[
    "Here's an exam style question to finish. A ski hire shop records its bookings for five quarters in a row. Thirty, forty six, sixty two, forty two, and forty. Part a, find the five point moving average for quarter three. Part b, find the four point centred moving average for quarter three. Part c, which one is better for this data, and why?",
    "Pause the video and have a go first.",
    "Welcome back. Part a. Quarter three is the middle of all five values. They add to two hundred and twenty. Divide by five. Forty four.",
    "Part b. The first four values add to one hundred and eighty. Divide by four. Forty five.",
    "The last four add to one hundred and ninety. Divide by four. Forty seven point five.",
    "Now centre. Forty five plus forty seven point five, divided by two, is forty six point two five.",
    "Part c. Four points, centred. The data is quarterly, so four points cover every season once. Five points counted quarter one twice."],
  label="Exam-style question", pause=1, els=[
  (0, "up",  '<div class="qbox"><span class="tag small">Exam-style</span><span class="qtext">Ski hire bookings: Q1 30, Q2 46, Q3 62, Q4 42, Q1 40. (a) Find the five-point moving average for Q3. (b) Find the four-point centred moving average for Q3. (c) Which is better here, and why?</span></div>', None, ""),
  (2, "pen", '<div class="wl s">' + num("a") + '<span class="pen">(30 + 46 + 62 + 42 + 40) ÷ 5 = 220 ÷ 5 = ' + hl('44') + '</span></div>', "They add to", ""),
  (3, "pen", '<div class="wl s">' + num("b") + '<span class="pen">(30 + 46 + 62 + 42) ÷ 4 = 180 ÷ 4 = 45</span></div>', "The first four", ""),
  (4, "pen", '<div class="wl s"><span class="num ghost"></span><span class="pen">(46 + 62 + 42 + 40) ÷ 4 = 190 ÷ 4 = 47.5</span></div>', "The last four", ""),
  (5, "pen", '<div class="wl s"><span class="num ghost"></span><span class="pen">(45 + 47.5) ÷ 2 = ' + hl('46.25') + '</span></div>', "Forty five plus", ""),
  (6, "pen", '<div class="wl s">' + num("c") + '<span class="pen">four-point: quarterly data, each season once</span></div>', "Four points, centred", ""),]))

SCENES.append(dict(padtop=150, beats=[
    "So, average a few values, plot it in the middle, and slide along. With an odd number of points, you're done. With an even number, centre it by averaging two averages. And leave the ends blank.",
    "Next in the playlist is seasonal indices and deseasonalising. That's how you measure the seasons, instead of just smoothing them away.",
    "And if you want more practice questions like these, the Show Your Working study guide for your course is linked below. See you in the next one."],
  label="Summary", layout="center", els=[
  (0, "up",  '<div class="big">' + hl('Moving averages') + '</div>', None, ""),
  (0, "up",  '<div class="srow gap"><span class="eq">odd</span><span class="sm">plot at the middle point</span></div>', "With an odd number", ""),
  (0, "up",  '<div class="srow"><span class="eq pn">even</span><span class="sm">centre: average two averages</span></div>', "With an even number", ""),
  (0, "up",  '<div class="srow"><span class="eq mr">ends</span><span class="sm">leave them blank</span></div>', "leave the ends blank", ""),
  (1, "stamp", '<div class="tag gap">Next up: Seasonal indices →</div>', None, ""),]))

# --- packaging -------------------------------------------------------------
YT = dict(
    title="Moving Averages: Why 4 Points Need Centring",
    hook="How to smooth a time series with moving averages: three-point and five-point moving means, four-point centred moving averages, median smoothing from a graph, and the spreadsheet formulas. Worked examples and an exam-style question.",
    chapters=["Where do you plot a four-point average?", "What smoothing does", "Example 1: three-point moving average",
              "Four points: how to centre it", "Smoothing three years of sales", "Example 2: median smoothing from a graph",
              "Moving averages in a spreadsheet", "Common mistakes that cost marks", "Exam-style question: ski hire bookings", "Summary"],
    covered=["What a moving average (moving mean) does and how many points to use",
             "Odd-number smoothing: three-point and five-point",
             "Even-number smoothing: centring a four-point moving average",
             "Three-point median smoothing straight from a graph",
             "Spreadsheet formulas for smoothing",
             "Why the first and last values are left blank"],
    assumes="finding a mean and a median, and reading a time series plot",
    problems=[(2, "Find the three-point moving averages of 14, 20, 11, 17, 23, 14, 20."),
              (3, "Quarterly sales are 84, 52, 40, 72, 80 ($000). Find the four-point centred moving average for Q3."),
              (5, "Use three-point median smoothing on 3, 5, 4, 12, 6, 7, 9."),
              (8, "Bookings are 30, 46, 62, 42, 40 for Q1 to Q1. Find the five-point and the four-point centred moving averages for Q3.")],
    tags=["moving average", "moving averages", "centred moving average", "four point moving average", "smoothing time series",
          "median smoothing", "moving mean", "time series", "general maths", "data analysis"],
    hashtags=["maths", "timeseries", "statistics"],
)
THUMB = dict(title_a="MOVING", title_b="AVERAGES", pen="84, 52, 40, 72 → 62",
             head="PLOT IT<br><span class=\"hlwrap\">WHERE?<b></b></span>",
             stamp_big="÷ 4", stamp_small="then ÷ 2")
SHORTS = [dict(title="Where do you plot a 4-point average?", scenes=[0, 3],
               caption_hook="It's not Q2. It's not Q3.")]
