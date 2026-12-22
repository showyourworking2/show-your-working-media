"""Summary statistics (STA04)."""
from lib import TICK, CROSS, hl, strike, num, frac

ID = "STA04"
TITLE = "Summary statistics"
FOOTER = "Statistics"

PAY = [52, 55, 58, 60, 275]
A = [4, 7, 7, 9, 13]
B = [3, 5, 6, 8, 10, 12, 15, 21]
C = [2, 4, 4, 4, 5, 5, 7, 9]
EX = [12, 15, 15, 18, 20, 22, 24, 26, 70]

def L(n, t, c="wl"): return '<div class="%s">' % c + num(n) + '<span class="pen">' + t + '</span></div>'
def E(t): return '<div class="pen huge">' + t + '</div>'
def M(t): return '<div class="mono">' + t + '</div>'

SCENES = []
SCENES.append(dict(padtop=150, beats=[
    "A company says its average salary is one hundred thousand dollars.",
    "But four of its five workers earn sixty thousand or less. So is the company lying?",
    "No. It just picked the average that suits it. Here's how to catch that."],
  label="The hook", layout="center", els=[
  (0, "up",  '<div class="mid">"Our average salary is <span class="mr">$100 000</span>"</div>', None, ""),
  (1, "pen", E('52, 55, 58, 60, 275'), "four of its five", ""),
  (1, "up",  M('salaries, thousands of dollars'), "sixty thousand", ""),
  (2, "stamp", '<div class="tag">Which average?</div>', "picked the average", ""),]))
SCENES.append(dict(padtop=80, beats=[
    "There are three measures of centre.",
    "The mean is the total divided by how many there are.",
    "The median is the middle value, once the data is in order.",
    "The mode is the value that appears most often.",
    "For the set four, seven, seven, nine, thirteen, the mean is forty over five, which is eight. The median is seven and the mode is seven."],
  label="Mean, median, mode", els=[
  (0, "up",  M('4, 7, 7, 9, 13'), None, ""),
  (1, "pen", L(1, 'mean = total ÷ count'), "total divided", ""),
  (2, "pen", L(2, 'median = middle value, in order'), "middle value", ""),
  (3, "pen", L(3, 'mode = most frequent'), "most often", ""),
  (4, "pen", L(4, 'mean = ' + frac('40', '5') + ' = 8'), "forty over five", ""),
  (4, "pen", L(5, 'median = 7, mode = 7'), "median is seven", ""),]))
SCENES.append(dict(padtop=80, beats=[
    "Now spread. The simplest is the range, the biggest value minus the smallest.",
    "Take three, five, six, eight, ten, twelve, fifteen, twenty one. The range is eighteen.",
    "With eight values, the median is halfway between the fourth and fifth. That's nine.",
    "The lower quartile is the median of the bottom half, five point five. The upper quartile is the median of the top half, thirteen point five.",
    "The interquartile range is the difference, eight. It's the spread of the middle half of the data."],
  label="Range and IQR", els=[
  (0, "up",  M('Example 1 · spread'), None, ""),
  (1, "pen", '<div class="pen">3, 5, 6, 8, 10, 12, 15, 21</div>', "Take three", ""),
  (1, "pen", L(1, 'range = 21 − 3 = 18'), "range is eighteen", ""),
  (2, "pen", L(2, 'median = ' + frac('8 + 10', '2') + ' = 9'), "halfway", ""),
  (3, "pen", L(3, 'Q₁ = 5.5, Q₃ = 13.5'), "lower quartile", ""),
  (4, "pen", L(4, 'IQR = 13.5 − 5.5 = ' + hl('8')), "difference", ""),]))
SCENES.append(dict(padtop=80, beats=[
    "The standard deviation measures the typical distance of the values from the mean.",
    "Take two, four, four, four, five, five, seven, nine. The mean is five.",
    "Subtract five from each value, square the results, and add them. That gives thirty two.",
    "Divide by the eight values to get four, and take the square root. The standard deviation is two.",
    "That's the population version. If your data is a sample, divide by seven instead. Your calculator shows both, so check which one your course wants."],
  label="Standard deviation", els=[
  (0, "up",  M('Example 2 · typical distance from the mean'), None, ""),
  (1, "pen", '<div class="pen">2, 4, 4, 4, 5, 5, 7, 9 · mean 5</div>', "Take two", ""),
  (2, "pen", L(1, '9+1+1+1+0+0+4+16 = 32'), "square the results", ""),
  (3, "pen", L(2, 'σ = √(32 ÷ 8) = ' + hl('2')), "Divide by", ""),
  (4, "pen", L(3, 's = √(32 ÷ 7) ≈ 2.14'), "sample", ""),
  (4, "up",  '<div class="sm">On the calculator: σx or sx</div>', "shows both", ""),]))
SCENES.append(dict(padtop=50, beats=[
    "Back to those salaries. Fifty two, fifty five, fifty eight, sixty, and two hundred and seventy five.",
    "The total is five hundred, so the mean is one hundred. That's the company's number.",
    "The median is the middle value, fifty eight thousand. That's much closer to what a worker actually earns.",
    "Take out the two hundred and seventy five, and the mean crashes to fifty six point two five. The median barely moves.",
    "That one extreme value is an outlier. It drags the mean towards it, but the median resists it."],
  label="Back to the hook: outliers", els=[
  (0, "up",  M('Salaries ($ thousands)'), None, ""),
  (0, "pen", E('52, 55, 58, 60, 275'), "Fifty two", ""),
  (1, "pen", L(1, 'mean = 500 ÷ 5 = ' + hl('100')), "total is five hundred", ""),
  (2, "pen", L(2, 'median = ' + hl('58')), "middle value", ""),
  (3, "pen", L(3, 'without 275: mean 56.25'), "mean crashes", ""),
  (3, "pen", L(4, 'without 275: median 56.5'), "barely moves", ""),
  (4, "stamp", '<div class="answer">' + hl('outliers drag the mean') + '</div>', "outlier", ""),]))
SCENES.append(dict(padtop=170, beats=[
    "So which should you use?",
    "If the data is roughly symmetrical, with no outliers, use the mean and the standard deviation.",
    "If it's skewed or has outliers, use the median and the interquartile range.",
    "In an exam, name your choice and say why. The reason is usually where the mark is."],
  label="Which measure?", layout="center", els=[
  (0, "up",  '<div class="mid">Which one?</div>', None, ""),
  (1, "up",  '<div class="srow"><span class="eq">symmetric</span><span class="sm">mean + standard deviation</span></div>', "roughly symmetrical", ""),
  (2, "up",  '<div class="srow"><span class="eq mr">skewed</span><span class="sm">or outliers: median + IQR</span></div>', "skewed or has", ""),
  (3, "stamp", '<div class="tag gap">Always say why</div>', "say why", ""),]))
SCENES.append(dict(padtop=120, beats=[
    "Now the mistakes that cost marks.",
    "Mistake one. For nine, three, seven, calling three the median because it's in the middle.",
    "Order the data first. Three, seven, nine. The median is seven.",
    "Mistake two. Writing the range as three to twenty one.",
    "In statistics the range is one number. Twenty one minus three, which is eighteen."],
  label="Mistakes that cost marks", layout="mistakes", els=[
  (0, "up",  '<div class="mid mr">Mistakes that cost marks</div>', None, ""),
  (1, "up",  '<div class="mono gap">Mistake 1 · median of 9, 3, 7</div>', None, ""),
  (1, "pen", '<div class="mrow"><div class="wrong">' + CROSS + '<span class="pen">' + strike('median = 3') + '</span></div></div>', "calling three", ""),
  (2, "pen", '<div class="mrow"><div class="right">' + TICK + '<span class="pen">3, 7, 9 → median = 7</span></div></div>', "Order the data", ""),
  (3, "up",  '<div class="mono gap">Mistake 2 · range of 3, 5, …, 21</div>', None, ""),
  (3, "pen", '<div class="mrow"><div class="wrong">' + CROSS + '<span class="pen">' + strike('range = 3 to 21') + '</span></div></div>', "three to twenty one", ""),
  (4, "pen", '<div class="mrow"><div class="right">' + TICK + '<span class="pen">range = 21 − 3 = 18</span></div></div>', "one number", ""),]))
SCENES.append(dict(padtop=20, beats=[
    "Here's an exam style question to finish. The data is twelve, fifteen, fifteen, eighteen, twenty, twenty two, twenty four, twenty six and seventy.",
    "Find the median, the interquartile range and the mean, then say which measure of centre suits this data.",
    "Pause the video and have a go first.",
    "Welcome back. There are nine values, so the median is the fifth, which is twenty.",
    "Leave the median out of both halves. The lower quartile is fifteen and the upper quartile is twenty five. So the interquartile range is ten.",
    "The total is two hundred and twenty two, so the mean is about twenty four point seven.",
    "Seventy is pulling the mean up, so the median is the better measure of centre."],
  label="Exam-style question", pause=2, els=[
  (0, "up",  '<div class="qbox"><span class="tag small">Exam-style</span><span class="qtext">12, 15, 15, 18, 20, 22, 24, 26, 70. Find the median, IQR and mean. Which centre suits?</span></div>', None, ""),
  (3, "pen", L(1, 'median = 5th value = ' + hl('20'), "wl s"), "nine values", ""),
  (4, "pen", L(2, 'Q₁ = 15, Q₃ = 25', "wl s"), "lower quartile", ""),
  (4, "pen", L(3, 'IQR = ' + hl('10'), "wl s"), "range is ten", ""),
  (5, "pen", L(4, 'mean = 222 ÷ 9 ≈ ' + hl('24.7'), "wl s"), "total is", ""),
  (6, "up",  '<div class="res s">' + TICK + '<span class="sm">median: 70 is an outlier</span></div>', "better measure", ""),]))
SCENES.append(dict(padtop=170, beats=[
    "So, centre is the mean, median or mode. Spread is the range, interquartile range or standard deviation. And outliers decide which pair to trust.",
    "Next in the playlist is box plots, the five number summary and outliers.",
    "And if you want more practice questions like these, the Show Your Working study guide for your course is linked below. See you in the next one."],
  label="Summary", layout="center", els=[
  (0, "up",  '<div class="srow"><span class="eq">centre</span><span class="sm">mean, median, mode</span></div>', "centre is", ""),
  (0, "up",  '<div class="srow"><span class="eq pn">spread</span><span class="sm">range, IQR, standard deviation</span></div>', "Spread is", ""),
  (0, "up",  '<div class="big">' + hl('check for outliers') + '</div>', "outliers decide", ""),
  (1, "stamp", '<div class="tag gap">Next up: Box plots →</div>', None, ""),]))

YT = dict(
    title="Mean vs Median: The $100 000 Salary Trick",
    hook="How to find the mean, median, mode, range, IQR and standard deviation, when to use the median instead of the mean, and how outliers change them.",
    chapters=["The average salary trick", "Mean, median and mode", "Range and IQR", "Standard deviation",
              "Back to the salaries", "Which measure to use", "Common mistakes that cost marks", "Exam-style question", "Summary"],
    covered=["Mean, median and mode", "Range, quartiles and interquartile range", "Population and sample standard deviation",
             "The effect of outliers", "Choosing mean or median and justifying it"],
    assumes="basic arithmetic",
    problems=[(2, "Find the range and IQR of 3, 5, 6, 8, 10, 12, 15, 21."), (3, "Find the standard deviation of 2, 4, 4, 4, 5, 5, 7, 9."),
              (7, "Find the median, IQR and mean of 12, 15, 15, 18, 20, 22, 24, 26, 70.")],
    tags=["mean median mode", "summary statistics", "standard deviation", "interquartile range", "median vs mean",
          "outliers", "quartiles", "univariate data"],
    hashtags=["maths", "statistics", "mean"],
)
THUMB = dict(title_a="MEAN VS ", title_b="MEDIAN", pen="52, 55, 58, 60, 275",
             head="IS IT <span class=\"hlwrap\">LYING?<b></b></span>", stamp_big="$100k", stamp_small="average?")
SHORTS = [dict(title="The average salary trick", scenes=[0, 4], caption_hook="Average salary $100k? Look again.")]
