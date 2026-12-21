"""Seasonal indices and deseasonalising (STA17)."""
from lib import plot, table, TICK, CROSS, hl, strike, frac, num

ID = "STA17"
TITLE = "Seasonal indices and deseasonalising"
FOOTER = "Statistics"


def joined(pts, cls="ink"):
    """Straight segments through the data points, as plot() lines (one per gap, so every corner is exact)."""
    return [((lambda x, a=a, b=b: a[1] + (b[1] - a[1]) * (x - a[0]) / (b[0] - a[0])), cls, a[0], b[0])
            for a, b in zip(pts, pts[1:])]


def ser(ys, x0=1): return [(x0 + i, y) for i, y in enumerate(ys)]


Y1 = [20, 45, 90, 45]                       # ski hire bookings, year 1 (mean 50)
Y2 = [30, 51, 105, 54]                      # year 2 (mean 60)
P1 = [0.4, 0.9, 1.8, 0.9]                   # value ÷ yearly mean
P2 = [0.5, 0.85, 1.75, 0.9]
SI = [0.45, 0.875, 1.775, 0.9]              # seasonal indices (sum 4)
DES = [v / SI[i % 4] for i, v in enumerate(Y1 + Y2)]
Q = ["Q1", "Q2", "Q3", "Q4"]
s_ = lambda xs: [f"{x:g}" for x in xs]

SCENES = []
SCENES.append(dict(padtop=130, beats=[
    "A ski hire shop takes one hundred and five bookings in winter, and only fifty four in spring. Which quarter was better?",
    "Winter, obviously? Not so fast! Winter is always busy for a ski shop. To compare them fairly, you have to take the season out.",
    "That's called deseasonalising. It takes one division, and it changes the answer."],
  label="The hook", layout="center", els=[
  (0, "up",  '<div class="mono">Ski hire shop · bookings</div>', None, ""),
  (0, "pen", '<div class="pen huge">winter 105 · spring 54</div>', "one hundred and five", ""),
  (0, "up",  '<div class="mid">Which quarter was better?</div>', "Which quarter was better", ""),
  (1, "stamp", '<div class="tag">Not so fast.</div>', "Not so fast", ""),
  (2, "up",  '<div class="big gap">' + hl('take the season out') + '</div>', "called deseasonalising", ""),]))

SCENES.append(dict(padtop=110, beats=[
    "A seasonal index tells you how a season compares with the average season. An index of one means exactly average.",
    "Say winter has an index of one point seven seven five. That means winter is typically seventy seven point five percent above the quarterly average.",
    "And if quarter one has an index of zero point four five, it's typically fifty five percent below average. Because one take away zero point four five is zero point five five.",
    "Here's a fact that saves you in exams. The indices average to one. So four quarterly indices always add to four. Twelve monthly ones add to twelve."],
  label="The idea: compare with average", els=[
  (0, "up",  '<div class="mono">Seasonal index (SI) · 1 = an average season</div>', None, ""),
  (1, "pen", '<div class="wl"><span class="pen">SI = 1.775 → ' + hl('77.5% above') + ' average</span></div>', "one point seven seven five", ""),
  (2, "pen", '<div class="wl"><span class="pen">SI = 0.45 → 55% below average</span></div>', "zero point four five", ""),
  (3, "up",  '<div class="res">' + TICK + '<span class="sm">4 quarterly indices add to 4 · 12 monthly add to 12</span></div>', "always add to four", ""),]))

SCENES.append(dict(padtop=50, beats=[
    "So how do you find them? Here are two years of bookings for the ski shop. We'll use the average percentage method. Three steps.",
    "Step one. Find the average for each year. Year one adds to two hundred. Divide by four. Fifty.",
    "Year two adds to two hundred and forty. Divide by four. Sixty.",
    "Step two. Divide each value by its own year's average. Year one, quarter one. Twenty divided by fifty is zero point four. That's forty percent of the average.",
    "Do that for the whole row. Forty five over fifty is zero point nine. Ninety over fifty is one point eight. And zero point nine again.",
    "Year two gets divided by sixty, not fifty. That gives zero point five, zero point eight five, one point seven five, and zero point nine."],
  label="Example 1: steps 1 and 2", els=[
  (0, "up",  table([["bookings"] + Q, ["year 1"] + s_(Y1), ["year 2"] + s_(Y2)]), "two years of bookings", ""),
  (1, "pen", '<div class="wl s">' + num(1) + '<span class="pen">year 1 mean: 200 ÷ 4 = ' + hl('50') + '</span></div>', "Year one adds", ""),
  (2, "pen", '<div class="wl s"><span class="num ghost"></span><span class="pen">year 2 mean: 240 ÷ 4 = ' + hl('60') + '</span></div>', "Year two adds", ""),
  (3, "pen", '<div class="wl s">' + num(2) + '<span class="pen">value ÷ its own year\'s mean: 20 ÷ 50 = 0.4</span></div>', "Divide each value", ""),
  (4, "up",  table([["year 1"] + s_(P1)], head=False), "Forty five over fifty", ""),
  (5, "up",  table([["year 2"] + s_(P2)], head=False), "That gives", ""),]))

SCENES.append(dict(padtop=90, beats=[
    "Step three. Average each column. Those are the seasonal indices.",
    "Quarter one. Zero point four plus zero point five, divided by two, is zero point four five.",
    "Quarter two is zero point eight seven five. Quarter three is one point seven seven five. Quarter four is zero point nine.",
    "Now check. Add all four. Zero point four five, plus zero point eight seven five, plus one point seven seven five, plus zero point nine. Exactly four!",
    "If yours doesn't add to four, go back and look for the slip. If it's only out by a rounding error, that's fine."],
  label="Example 1: step 3", els=[
  (0, "up",  table([["÷ mean"] + Q, ["year 1"] + s_(P1), ["year 2"] + s_(P2)]), "Average each column", ""),
  (1, "pen", '<div class="wl s">' + num(3) + '<span class="pen">Q1: (0.4 + 0.5) ÷ 2 = ' + hl('0.45') + '</span></div>', "Zero point four plus", ""),
  (2, "up",  table([["SI"] + s_(SI)], head=False), "Quarter two is", ""),
  (3, "pen", '<div class="wl s"><span class="num ghost"></span><span class="pen">0.45 + 0.875 + 1.775 + 0.9 = 4</span></div>', "Zero point four five", ""),
  (4, "up",  '<div class="res">' + TICK + '<span class="sm">quarterly indices must add to 4</span></div>', "doesn't add to four", ""),]))

SCENES.append(dict(padtop=100, beats=[
    "Back to our question. Winter or spring? To take the season out, divide the actual value by its seasonal index.",
    "Winter is quarter three. The index is one point seven seven five. One hundred and five, divided by one point seven seven five, is about fifty nine point two.",
    "Spring is quarter four. The index is zero point nine. Fifty four, divided by zero point nine, is exactly sixty.",
    "Sixty beats fifty nine point two. So spring was actually the better quarter, once you allow for the season!",
    "It makes sense. Winter is high because of the snow, so dividing brings it down. Spring is a little below average, so dividing lifts it up."],
  label="Back to the hook: deseasonalise", els=[
  (0, "up",  '<div class="mono">Take the season out · divide by the index</div>', None, ""),
  (0, "pen", '<div class="pen">deseasonalised = ' + frac('actual', 'seasonal index') + '</div>', "divide the actual value", ""),
  (1, "pen", '<div class="wl">' + num(1) + '<span class="pen">winter: 105 ÷ 1.775 ≈ 59.2</span></div>', "One hundred and five", ""),
  (2, "pen", '<div class="wl">' + num(2) + '<span class="pen">spring: 54 ÷ 0.9 = ' + hl('60') + '</span></div>', "Fifty four", ""),
  (3, "stamp", '<div class="answer">spring was better</div>', "spring was actually", ""),]))

SCENES.append(dict(padtop=100, beats=[
    "Example two. Now let's predict the future. The black zig zag is the actual bookings. Deseasonalise all eight quarters, and you get the blue points. The seasonal swings are gone, so a straight trend line makes sense. That's the maroon one.",
    "Technology gives the least squares line, rounded to one decimal place. Deseasonalised bookings equal forty five plus two point two t, where t is the quarter number. Year one, quarter one, is t equals one.",
    "Predict the bookings for quarter three of year three. First, find t. Two full years is eight quarters, plus three more. So t is eleven.",
    "Substitute. Two point two times eleven is twenty four point two. Add forty five. Sixty nine point two.",
    "But that's a deseasonalised value. The season is still missing! Put it back by multiplying by the winter index.",
    "Sixty nine point two times one point seven seven five is about one hundred and twenty three bookings.",
    "One warning. This is extrapolation. It assumes the trend and the seasons carry on the same way."],
  label="Example 2: forecast with a trend line", right=plot("g1", 640, 560, (0, 12), (0, 140), points=ser(Y1 + Y2), out_pts=ser(DES) , lines=joined(ser(Y1 + Y2)) + joined(ser(DES), "blue") + [((lambda t: 45 + 2.2 * t), "maroon", 1, 11)], xt=(1, 3, 5, 7, 9, 11), yt=(0, 20, 40, 60, 80, 100, 120, 140), xlab="quarter number t", ylab="bookings", tags=[(10, 80, "trend line", "middle")]), right_beat=0, right_at="Deseasonalise all", els=[
  (0, "up",  '<div class="mono">Example 2 · forecast Q3 of year 3</div>', None, ""),
  (1, "pen", '<div class="wl s"><span class="pen">deseasonalised = 45 + 2.2t</span></div>', "Deseasonalised bookings equal", ""),
  (2, "pen", '<div class="wl s">' + num(1) + '<span class="pen">t = 8 + 3 = 11</span></div>', "Two full years", ""),
  (3, "pen", '<div class="wl s">' + num(2) + '<span class="pen">45 + 2.2 × 11 = 69.2</span></div>', "Two point two times eleven", ""),
  (4, "up",  '<div class="wl s"><span class="num ghost"></span><span class="sm">put the season back: ' + hl('× index') + '</span></div>', "Put it back", ""),
  (5, "pen", '<div class="wl s">' + num(3) + '<span class="pen">69.2 × 1.775 ≈ ' + hl('123 bookings') + '</span></div>', "Sixty nine point two times", ""),
  (6, "up",  '<div class="res s"><span class="sm">extrapolation: assumes the pattern continues</span></div>', "This is extrapolation", ""),]))

SCENES.append(dict(padtop=100, beats=[
    "Now, the mistakes that cost marks.",
    "Mistake one. Multiplying when you should divide. To take the season out, divide. To put the season back in, multiply.",
    "Quick check. A busy season should come down when you deseasonalise it.",
    "Mistake two. Stopping at the trend line. Its answer has no season in it.",
    "For the actual forecast, multiply by the seasonal index at the end."],
  label="Mistakes that cost marks", layout="mistakes", els=[
  (0, "up",  '<div class="mid mr">Mistakes that cost marks</div>', None, ""),
  (1, "up",  '<div class="mono gap">Mistake 1 · multiply or divide?</div>', None, ""),
  (1, "pen", '<div class="mrow"><div class="wrong">' + CROSS + '<span class="pen">' + strike('deseasonalised = 105 × 1.775') + '</span></div></div>', "Multiplying when", ""),
  (1, "pen", '<div class="mrow"><div class="right">' + TICK + '<span class="pen">season out: ÷ index · season in: × index</span></div></div>', "To take the season out", ""),
  (3, "up",  '<div class="mono gap">Mistake 2 · stopping at the trend line</div>', None, ""),
  (3, "pen", '<div class="mrow"><div class="wrong">' + CROSS + '<span class="pen">' + strike('forecast = 69.2 bookings') + '</span></div></div>', "Stopping at", ""),
  (4, "pen", '<div class="mrow"><div class="right">' + TICK + '<span class="pen">69.2 × 1.775 ≈ 123 bookings</span></div></div>', "multiply by the seasonal index", ""),]))

SCENES.append(dict(padtop=0, beats=[
    "Here's an exam style question to finish. A gift shop's seasonal indices are one point three for quarter one, zero point eight for quarter two, and zero point seven for quarter three. Part a, find the index for quarter four. Part b, actual sales in one quarter three were fifty six thousand dollars. Deseasonalise them. Part c, the trend line is, deseasonalised sales equal seventy two plus one point five t, in thousands of dollars, with t equals one for quarter one of year one. Forecast the actual sales for quarter four of year three.",
    "Pause the video and have a go first.",
    "Welcome back. Part a. Four quarterly indices add to four. One point three, plus zero point eight, plus zero point seven, is two point eight. Four take away two point eight is one point two.",
    "Part b. Take the season out, so divide. Fifty six thousand, divided by zero point seven, is eighty thousand dollars.",
    "Part c. Quarter four of year three is the twelfth quarter. So t is twelve.",
    "One point five times twelve is eighteen. Add seventy two. That's ninety. So ninety thousand dollars, deseasonalised.",
    "Now put the season back. Ninety times one point two is one hundred and eight. The forecast is one hundred and eight thousand dollars."],
  label="Exam-style question", pause=1, els=[
  (0, "up",  '<div class="qbox"><span class="tag small">Exam-style</span><span class="qtext">Seasonal indices: Q1 1.3, Q2 0.8, Q3 0.7. (a) Find the Q4 index. (b) Deseasonalise actual Q3 sales of $56 000. (c) Trend: deseasonalised sales ($000) = 72 + 1.5t, with t = 1 for Q1 of year 1. Forecast actual sales for Q4 of year 3.</span></div>', None, ""),
  (2, "pen", '<div class="wl s">' + num("a") + '<span class="pen">4 − (1.3 + 0.8 + 0.7) = 4 − 2.8 = ' + hl('1.2') + '</span></div>', "One point three", ""),
  (3, "pen", '<div class="wl s">' + num("b") + '<span class="pen">56 000 ÷ 0.7 = ' + hl('$80 000') + '</span></div>', "Fifty six thousand", ""),
  (4, "pen", '<div class="wl s">' + num("c") + '<span class="pen">Q4 of year 3 → t = 12</span></div>', "Quarter four of year three", ""),
  (5, "pen", '<div class="wl s"><span class="num ghost"></span><span class="pen">72 + 1.5 × 12 = 90 (deseasonalised, $000)</span></div>', "One point five times", ""),
  (6, "pen", '<div class="wl s"><span class="num ghost"></span><span class="pen">90 × 1.2 = 108 → ' + hl('$108 000') + '</span></div>', "Ninety times", ""),]))

SCENES.append(dict(padtop=140, beats=[
    "So, to find the indices, divide each value by its year's average, then average each season. Divide by the index to take the season out. Multiply by the index to put it back.",
    "Next in the playlist is arithmetic sequences, where you add the same amount every time.",
    "And if you want more practice questions like these, the Show Your Working study guide for your course is linked below. See you in the next one."],
  label="Summary", layout="center", els=[
  (0, "up",  '<div class="big">' + hl('Seasonal indices') + '</div>', None, ""),
  (0, "up",  '<div class="srow gap"><span class="eq">find it</span><span class="sm">value ÷ year\'s mean, then average</span></div>', "divide each value", ""),
  (0, "up",  '<div class="srow"><span class="eq pn">season out</span><span class="sm">actual ÷ index</span></div>', "Divide by the index", ""),
  (0, "up",  '<div class="srow"><span class="eq mr">season in</span><span class="sm">deseasonalised × index</span></div>', "Multiply by the index", ""),
  (1, "stamp", '<div class="tag gap">Next up: Arithmetic sequences →</div>', None, ""),]))

# --- packaging -------------------------------------------------------------
YT = dict(
    title="Seasonal Indices: When 54 Beats 105",
    hook="How to find seasonal indices with the average percentage method, deseasonalise data, and forecast with a trend line. Seasonal index formula: deseasonalised = actual ÷ seasonal index. Worked examples and an exam-style question.",
    chapters=["Winter 105, spring 54: which is better?", "What a seasonal index means", "Example 1: yearly averages and percentages",
              "Example 1: the seasonal indices", "How to deseasonalise", "Example 2: forecasting with a trend line",
              "Common mistakes that cost marks", "Exam-style question: gift shop sales", "Summary"],
    covered=["What a seasonal index means, as a percentage above or below average",
             "Finding seasonal indices with the average percentage method",
             "Checking that quarterly indices add to 4",
             "Deseasonalising: divide by the seasonal index",
             "Forecasting with a trend line, then reseasonalising: multiply by the index"],
    assumes="time series plots and least squares lines",
    problems=[(2, "Find the seasonal indices for bookings of 20, 45, 90, 45 (year 1) and 30, 51, 105, 54 (year 2)."),
              (4, "Deseasonalise 105 winter bookings (index 1.775) and 54 spring bookings (index 0.9). Which quarter was better?"),
              (5, "Deseasonalised bookings = 45 + 2.2t. Forecast the actual bookings for Q3 of year 3 (index 1.775)."),
              (7, "Indices are 1.3, 0.8 and 0.7 for Q1 to Q3. Find the Q4 index, deseasonalise $56 000, and forecast Q4 of year 3.")],
    tags=["seasonal index", "seasonal indices", "deseasonalising", "deseasonalised data", "average percentage method", "reseasonalise",
          "time series forecasting", "time series", "general maths", "trend line"],
    hashtags=["maths", "timeseries", "statistics"],
)
THUMB = dict(title_a="SEASONAL", title_b="INDICES", pen="winter 105 · spring 54",
             head="SPRING<br><span class=\"hlwrap\">WINS?<b></b></span>",
             stamp_big="÷ SI", stamp_small="not × SI")
SHORTS = [dict(title="Why 54 bookings beats 105", scenes=[0, 4],
               caption_hook="105 looks better than 54. It isn't.")]
