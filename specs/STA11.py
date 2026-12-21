"""Least-squares regression line (STA11)."""
from lib import TICK, CROSS, hl, strike, frac, num

ID = "STA11"
TITLE = "Least-squares regression line"
FOOTER = "Statistics"

SCENES = []
SCENES.append(dict(padtop=140, beats=[
    "A least squares line is fitted to five data points. How many of the five points does the line have to pass through?",
    "Most students say most of them, or at least two. The surprising answer is that it can pass through none of them, and still be the best line.",
    "By the end of this video you'll find the equation of the regression line, interpret it, and use it to predict safely."],
  label="The hook", layout="center", els=[
  (0, "up",  '<div class="mono">Exam favourite · regression line</div>', None, ""),
  (0, "pen", '<div class="pen huge">5 points · least-squares line</div>', "five data points", ""),
  (0, "up",  '<div class="mid">passes through how many?</div>', "How many of the five points", ""),
  (1, "stamp", '<div class="tag">Possibly none.</div>', "pass through none of them", ""),
  (2, "up",  '<div class="big gap">' + hl('ŷ = a + bx') + '</div>', "equation of the regression line", ""),]))

SCENES.append(dict(padtop=120, beats=[
    "A residual is the actual value minus the predicted value. Points above the line have positive residuals, and points below have negative ones.",
    "The least squares line is the one that makes the sum of the squared residuals as small as possible. That's where the name comes from.",
    "Its equation is y hat equals a plus b x. Here x is the explanatory variable, and y is the response.",
    "The gradient is b, which equals r times s y over s x. The intercept is a, which equals y bar minus b times x bar.",
    "One more fact. The line always passes through the mean point, x bar, y bar. You can use that to check your equation."],
  label="The idea", els=[
  (0, "up",  '<div class="mono">Least squares</div>', None, ""),
  (0, "pen", '<div class="wl">' + num(1) + '<span class="pen">residual = actual − predicted</span></div>', "A residual is", ""),
  (1, "pen", '<div class="wl">' + num(2) + '<span class="pen">minimise the sum of squared residuals</span></div>', "sum of the squared residuals", ""),
  (2, "pen", '<div class="wl">' + num(3) + '<span class="pen">ŷ = a + bx · x explains y</span></div>', "y hat equals a plus b x", ""),
  (3, "pen", '<div class="wl">' + num(4) + '<span class="pen">b = r · s<sub>y</sub> / s<sub>x</sub> · a = ȳ − b x̄</span></div>', "The gradient is b", ""),
  (4, "pen", '<div class="wl">' + num(5) + '<span class="pen">passes through ' + hl('(x̄, ȳ)') + '</span></div>', "mean point", ""),]))

SCENES.append(dict(padtop=120, beats=[
    "Let's try one. Students' study time has a mean of twelve hours and a standard deviation of three. Their marks have a mean of fifty and a standard deviation of nine. The correlation is zero point eight. Find the regression line.",
    "The gradient is r times s y over s x. That's zero point eight times nine over three, which is two point four.",
    "The intercept is y bar minus b x bar. Fifty minus two point four times twelve is twenty one point two.",
    "So the line is y hat equals twenty one point two plus two point four x."],
  label="Example 1", els=[
  (0, "up",  '<div class="mono">Example 1 · from summary statistics</div>', None, ""),
  (0, "pen", '<div class="pen huge">x̄ = 12, s = 3<br>ȳ = 50, s = 9 · r = 0.8</div>', "study time has a mean", ""),
  (1, "pen", '<div class="wl">' + num(1) + '<span class="pen">b = 0.8 × 9 ÷ 3 = 2.4</span></div>', "The gradient is", ""),
  (2, "pen", '<div class="wl">' + num(2) + '<span class="pen">a = 50 − 2.4 × 12 = 21.2</span></div>', "The intercept is", ""),
  (3, "pen", '<div class="wl">' + num(3) + '<span class="pen">' + hl('ŷ = 21.2 + 2.4x') + '</span></div>', "So the line is", ""),]))

SCENES.append(dict(padtop=120, beats=[
    "Next, with raw data. Five students studied for two, four, five, six and eight hours, and scored thirty, forty one, forty five, fifty two and sixty two.",
    "Enter the hours in one list and the marks in another, then choose linear regression on your calculator.",
    "It gives a equals nineteen point two five, and b equals five point three five.",
    "So the line is y hat equals nineteen point two five plus five point three five x. Notice that none of the five points sits exactly on this line."],
  label="Example 2", els=[
  (0, "up",  '<div class="mono">Example 2 · from raw data</div>', None, ""),
  (0, "pen", '<div class="pen huge">hours 2, 4, 5, 6, 8 · marks 30, 41, 45, 52, 62</div>', "Five students studied", ""),
  (1, "pen", '<div class="wl">' + num(1) + '<span class="pen">list 1 = hours · list 2 = marks → linear regression</span></div>', "Enter the hours", ""),
  (2, "pen", '<div class="wl">' + num(2) + '<span class="pen">a = 19.25 · b = 5.35</span></div>', "nineteen point two five", ""),
  (3, "pen", '<div class="wl">' + num(3) + '<span class="pen">' + hl('ŷ = 19.25 + 5.35x') + '</span></div>', "So the line is", ""),]))

SCENES.append(dict(padtop=120, beats=[
    "Now use it. What mark does the line predict for seven hours of study?",
    "Substitute seven. Five point three five times seven is thirty seven point four five. Add nineteen point two five, and that's fifty six point seven. About fifty seven marks.",
    "Seven hours is inside the data, between two and eight, so this is a safe prediction. That's interpolation.",
    "Now interpret the numbers. The gradient says that each extra hour of study is associated with about five point three five more marks, on average.",
    "The intercept, nineteen point two five, is the predicted mark for zero hours. Zero is outside the data, so don't lean on it. And at twenty hours the line gives over one hundred and twenty, which is impossible."],
  label="Example 3", els=[
  (0, "up",  '<div class="mono">Example 3 · predict and interpret</div>', None, ""),
  (1, "pen", '<div class="wl">' + num(1) + '<span class="pen">x = 7: 19.25 + 5.35 × 7 = 56.7 ≈ 57</span></div>', "Substitute seven", ""),
  (2, "pen", '<div class="wl">' + num(2) + '<span class="pen">7 is inside 2–8 → ' + hl('interpolation') + '</span></div>', "inside the data", ""),
  (3, "pen", '<div class="wl s">' + num(3) + '<span class="pen">b: +5.35 marks per extra hour, on average</span></div>', "The gradient says", ""),
  (4, "pen", '<div class="wl s">' + num(4) + '<span class="pen">a: 0 hours is outside the data · x = 20 → 126 marks</span></div>', "outside the data", ""),]))

SCENES.append(dict(padtop=120, beats=[
    "Back to the hook. The line doesn't have to pass through any of the data points.",
    "What it does pass through is the mean point. The mean of the hours is five, and the mean of the marks is forty six.",
    "Check it. Nineteen point two five plus five point three five times five is forty six. The line passes through five, forty six, even though no student scored exactly that on the line."],
  label="Back to the hook", els=[
  (0, "up",  '<div class="mono">Back to the hook · the mean point</div>', None, ""),
  (1, "pen", '<div class="wl">' + num(1) + '<span class="pen">x̄ = 5 · ȳ = 46</span></div>', "The mean of the hours", ""),
  (2, "pen", '<div class="wl">' + num(2) + '<span class="pen">19.25 + 5.35 × 5 = 46</span></div>', "Check it", ""),
  (2, "stamp", '<div class="answer">' + hl('(5, 46)') + '</div>', "five, forty six", ""),]))

SCENES.append(dict(padtop=120, beats=[
    "Now, the mistakes that cost marks.",
    "Mistake one. Swapping the variables. To predict hours from a mark, students rearrange the line, but that gives the wrong answer. The line was fitted to predict marks, so predicting hours needs a new regression with the variables swapped.",
    "Mistake two. Predicting far outside the data. Twenty hours of study gives one hundred and twenty six marks, which is impossible. Only predict inside the range, or just beyond it, and say so."],
  label="Mistakes that cost marks", layout="mistakes", els=[
  (0, "up",  '<div class="mid mr">Mistakes that cost marks</div>', None, ""),
  (1, "up",  '<div class="mono gap">Mistake 1 · swapping x and y</div>', None, ""),
  (1, "pen", '<div class="mrow"><div class="wrong">' + CROSS + '<span class="pen">' + strike('rearrange ŷ = 19.25 + 5.35x to predict x') + '</span></div></div>', "rearrange the line", ""),
  (1, "pen", '<div class="mrow"><div class="right">' + TICK + '<span class="pen">refit with the variables swapped</span></div></div>', "new regression", ""),
  (2, "up",  '<div class="mono gap">Mistake 2 · extrapolating</div>', None, ""),
  (2, "pen", '<div class="mrow"><div class="wrong">' + CROSS + '<span class="pen">' + strike('x = 20 → 126 marks') + '</span></div></div>', "one hundred and twenty six marks", ""),
  (2, "pen", '<div class="mrow"><div class="right">' + TICK + '<span class="pen">predict only inside the data</span></div></div>', "inside the range", ""),]))

SCENES.append(dict(padtop=40, beats=[
    "Here's an exam style question to finish. For used cars, the age has a mean of six years and a standard deviation of two. The price has a mean of eighteen thousand dollars and a standard deviation of four thousand. The correlation is negative zero point eight five. Find the regression line for price on age, predict the price of a four year old car, and interpret the gradient.",
    "Pause the video and have a go first.",
    "Welcome back. The gradient is negative zero point eight five times four over two, which is negative one point seven.",
    "The intercept is eighteen plus one point seven times six, which is twenty eight point two. So price equals twenty eight point two minus one point seven times age, in thousands of dollars.",
    "For age four, twenty eight point two minus six point eight is twenty one point four. That's about twenty one thousand four hundred dollars.",
    "And the gradient means that each extra year of age is associated with a drop of about one thousand seven hundred dollars in price, on average."],
  label="Exam-style question", pause=1, els=[
  (0, "up",  '<div class="qbox"><span class="tag small">Exam-style</span><span class="qtext">Car age: mean 6 yr, s = 2. Price: mean $18 000, s = $4 000. r = −0.85. Find the line for price on age, predict the price at 4 years, and interpret the gradient.</span></div>', None, ""),
  (2, "pen", '<div class="wl s">' + num(1) + '<span class="pen">b = −0.85 × 4 ÷ 2 = −1.7</span></div>', "The gradient is", ""),
  (3, "pen", '<div class="wl s">' + num(2) + '<span class="pen">a = 18 + 1.7 × 6 = 28.2 → ' + hl('P = 28.2 − 1.7t') + '</span></div>', "The intercept is", ""),
  (4, "pen", '<div class="wl s">' + num(3) + '<span class="pen">t = 4: 28.2 − 6.8 = 21.4 → $21 400</span></div>', "For age four", ""),
  (5, "pen", '<div class="wl s">' + num(4) + '<span class="pen">each extra year → about $1 700 less, on average</span></div>', "each extra year of age", ""),]))

SCENES.append(dict(padtop=170, beats=[
    "So, the regression line in one line. b equals r times s y over s x, a equals y bar minus b x bar, and the line always passes through the mean point. Predict inside the data.",
    "Next in the playlist is residuals and residual plots, where we check whether a straight line was a good choice.",
    "And if you want more practice questions like these, the Show Your Working study guide for your course is linked below. See you in the next one."],
  label="Summary", layout="center", els=[
  (0, "up",  '<div class="big">' + hl('ŷ = a + bx') + '</div>', None, ""),
  (0, "up",  '<div class="srow"><span class="eq">b</span><span class="sm">r × s<sub>y</sub> ÷ s<sub>x</sub>, the gradient</span></div>', "r times s y over s x", ""),
  (0, "up",  '<div class="srow"><span class="eq pn">a</span><span class="sm">ȳ − b x̄, through the mean point</span></div>', "mean point", ""),
  (1, "stamp", '<div class="tag gap">Next up: Residuals and residual plots →</div>', None, ""),]))

# --- packaging -------------------------------------------------------------
YT = dict(
    title="Least-Squares Regression Line: Through No Points?",
    hook="How to find and use the least-squares regression line: residuals, the equation y hat = a + bx, finding a and b from summary statistics or with technology, interpreting the gradient and intercept, and predicting safely. Worked examples and an exam-style question.",
    chapters=["How many points does the line pass through?", "The idea: residuals and least squares", "Example 1: from summary statistics",
              "Example 2: from raw data", "Example 3: predict and interpret", "Back to the hook: the mean point",
              "Common mistakes that cost marks", "Exam-style question: used car prices", "Summary"],
    covered=["What a residual is, and what least squares minimises",
             "The equation of the line, with b = r s_y / s_x and a = ȳ − b x̄",
             "Finding the line from summary statistics and with technology",
             "Interpreting the gradient and the intercept in context",
             "Predicting inside the data, and why extrapolation is risky"],
    assumes="scatterplots, the correlation coefficient r and basic calculator use",
    problems=[(0, "A least-squares line is fitted to five points. How many must it pass through?"),
              (2, "x̄ = 12, s = 3; ȳ = 50, s = 9; r = 0.8. Find the regression line."),
              (3, "Hours 2, 4, 5, 6, 8 and marks 30, 41, 45, 52, 62. Find the regression line."),
              (4, "Predict the mark for 7 hours and interpret the gradient."),
              (7, "Car age: mean 6, s = 2. Price: mean $18 000, s = $4 000. r = −0.85. Find the line and predict at 4 years.")],
    tags=["least squares regression", "regression line", "line of best fit", "equation of regression line", "interpret gradient and intercept",
          "residuals", "bivariate data", "interpolation and extrapolation", "general maths", "statistics"],
    hashtags=["maths", "statistics", "regression"],
)
THUMB = dict(title_a="REGRESSION", title_b="LINE", pen="ŷ = a + bx",
             head="THROUGH <span class=\"hlwrap\">NO POINTS<b></b></span>",
             stamp_big="(x̄, ȳ)", stamp_small="always")
SHORTS = [dict(title="Does the best-fit line pass through your data points?", scenes=[0, 5],
               caption_hook="It might hit none of them.")]
