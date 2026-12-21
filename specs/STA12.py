"""Residuals and residual plots (STA12)."""
from lib import TICK, CROSS, hl, strike, frac, num

ID = "STA12"
TITLE = "Residuals and residual plots"
FOOTER = "Statistics"

SCENES = []
SCENES.append(dict(padtop=140, beats=[
    "A regression line has a correlation of zero point nine eight. Surely that means a straight line is the right model?",
    "Not necessarily. A line with a very high r can still be completely wrong for the data, and there's one graph that shows it.",
    "By the end of this video you'll calculate residuals, read a residual plot, and use it to decide whether a line fits."],
  label="The hook", layout="center", els=[
  (0, "up",  '<div class="mono">Exam favourite · residual plots</div>', None, ""),
  (0, "pen", '<div class="pen huge">r = 0.98 · is a line the right model?</div>', "correlation of zero point nine eight", ""),
  (1, "stamp", '<div class="tag">Not necessarily.</div>', "Not necessarily", ""),
  (2, "up",  '<div class="big gap">' + hl('residual plot') + '</div>', "residual plot", ""),]))

SCENES.append(dict(padtop=120, beats=[
    "A residual is the actual value minus the predicted value. A positive residual means the point is above the line, and a negative one means it's below.",
    "The residuals from a least squares line always add up to zero.",
    "A residual plot graphs the residuals against x, with a horizontal line at zero.",
    "If the dots look like random scatter around zero, a straight line is a good model.",
    "If you see a curve, or a fan shape, a straight line is not a good model."],
  label="The idea", els=[
  (0, "up",  '<div class="mono">Residuals</div>', None, ""),
  (0, "pen", '<div class="wl">' + num(1) + '<span class="pen">residual = actual − predicted</span></div>', "A residual is", ""),
  (1, "pen", '<div class="wl">' + num(2) + '<span class="pen">the residuals add up to 0</span></div>', "add up to zero", ""),
  (2, "pen", '<div class="wl">' + num(3) + '<span class="pen">residual plot: residuals against x</span></div>', "residual plot", ""),
  (3, "pen", '<div class="wl">' + num(4) + '<span class="pen">random scatter → ' + hl('linear is a good model') + '</span></div>', "random scatter", ""),
  (4, "pen", '<div class="wl">' + num(5) + '<span class="pen">curve or fan → not linear</span></div>', "a curve, or a fan shape", ""),]))

SCENES.append(dict(padtop=120, beats=[
    "Take the line y hat equals nineteen point two five plus five point three five x, from the last video. A student studied for five hours and scored forty five. Find the residual and interpret it.",
    "First the predicted mark. Nineteen point two five plus five point three five times five is forty six.",
    "The residual is actual minus predicted, which is forty five minus forty six, so negative one.",
    "The student scored one mark below the line's prediction. The line over-predicted."],
  label="Example 1", els=[
  (0, "up",  '<div class="mono">Example 1 · one residual</div>', None, ""),
  (0, "pen", '<div class="pen huge">ŷ = 19.25 + 5.35x<br>x = 5 hours, actual mark 45</div>', "Take the line", ""),
  (1, "pen", '<div class="wl">' + num(1) + '<span class="pen">predicted = 19.25 + 5.35 × 5 = 46</span></div>', "First the predicted mark", ""),
  (2, "pen", '<div class="wl">' + num(2) + '<span class="pen">residual = 45 − 46 = ' + hl('−1') + '</span></div>', "actual minus predicted", ""),
  (3, "pen", '<div class="wl">' + num(3) + '<span class="pen">actual is 1 mark below the line</span></div>', "one mark below", ""),]))

SCENES.append(dict(padtop=120, beats=[
    "Now do all five students. The same line gives residuals of zero point zero five, zero point three five, negative one, zero point six five, and negative zero point zero five.",
    "Check they add to zero. Zero point zero five plus zero point three five is zero point four. Take off one, and that's negative zero point six. Add zero point six five to get zero point zero five, and take off zero point zero five to finish on zero.",
    "Plotted against hours, the residuals bounce above and below zero with no pattern. That's random scatter, so a straight line is a good model here."],
  label="Example 2", els=[
  (0, "up",  '<div class="mono">Example 2 · all five residuals</div>', None, ""),
  (0, "pen", '<div class="pen huge">0.05, 0.35, −1, 0.65, −0.05</div>', "all five students", ""),
  (1, "pen", '<div class="wl">' + num(1) + '<span class="pen">sum = 0.05 + 0.35 − 1 + 0.65 − 0.05 = 0</span></div>', "Check they add to zero", ""),
  (2, "pen", '<div class="wl">' + num(2) + '<span class="pen">no pattern → ' + hl('linear is a good model') + '</span></div>', "random scatter", ""),]))

SCENES.append(dict(padtop=120, beats=[
    "A different data set. For x equals one to six, y is two, five, ten, seventeen, twenty six and thirty seven. The least squares line has a gradient of seven, and r is about zero point nine eight.",
    "The residuals are about three point three, negative zero point seven, negative two point seven, negative two point seven, negative zero point seven, and three point three.",
    "Plot them. Positive, then negative, then positive again. That's a U shape, a curve.",
    "So a straight line is not a good model, even though r is nearly one. These points follow a quadratic."],
  label="Example 3", els=[
  (0, "up",  '<div class="mono">Example 3 · a curved pattern</div>', None, ""),
  (0, "pen", '<div class="pen huge">x = 1 to 6 · y = 2, 5, 10, 17, 26, 37</div>', "For x equals one to six", ""),
  (0, "pen", '<div class="wl s">' + num(1) + '<span class="pen">b = 7 · r ≈ 0.98</span></div>', "gradient of seven", ""),
  (1, "pen", '<div class="wl s">' + num(2) + '<span class="pen">residuals: 3.3, −0.7, −2.7, −2.7, −0.7, 3.3</span></div>', "The residuals are about", ""),
  (2, "pen", '<div class="wl s">' + num(3) + '<span class="pen">+ then − then + → U shape</span></div>', "U shape", ""),
  (3, "pen", '<div class="wl s">' + num(4) + '<span class="pen">' + hl('curved → not linear') + '</span></div>', "not a good model", ""),]))

SCENES.append(dict(padtop=120, beats=[
    "Back to the hook. A correlation of zero point nine eight sounds perfect.",
    "But r only measures how close the points are to a straight line. It doesn't tell you the relationship is straight.",
    "The residual plot is the check. A high r and a curved residual plot means you should choose a different model."],
  label="Back to the hook", els=[
  (0, "up",  '<div class="mono">Back to the hook · r is not enough</div>', None, ""),
  (0, "pen", '<div class="wl">' + num(1) + '<span class="pen">r = 0.98 sounds perfect</span></div>', "sounds perfect", ""),
  (1, "pen", '<div class="wl">' + num(2) + '<span class="pen">r measures strength, not shape</span></div>', "how close the points are", ""),
  (2, "stamp", '<div class="answer">' + hl('check the residual plot') + '</div>', "The residual plot is the check", ""),]))

SCENES.append(dict(padtop=120, beats=[
    "Now, the mistakes that cost marks.",
    "Mistake one. Getting the sign backwards. A residual is actual minus predicted, not the other way round. A point above the line has a positive residual.",
    "Mistake two. Trusting r alone. A high r does not prove a linear model. Always look for a pattern in the residual plot."],
  label="Mistakes that cost marks", layout="mistakes", els=[
  (0, "up",  '<div class="mid mr">Mistakes that cost marks</div>', None, ""),
  (1, "up",  '<div class="mono gap">Mistake 1 · the sign</div>', None, ""),
  (1, "pen", '<div class="mrow"><div class="wrong">' + CROSS + '<span class="pen">' + strike('residual = predicted − actual') + '</span></div></div>', "Getting the sign backwards", ""),
  (1, "pen", '<div class="mrow"><div class="right">' + TICK + '<span class="pen">residual = actual − predicted</span></div></div>', "actual minus predicted", ""),
  (2, "up",  '<div class="mono gap">Mistake 2 · trusting r alone</div>', None, ""),
  (2, "pen", '<div class="mrow"><div class="wrong">' + CROSS + '<span class="pen">' + strike('r = 0.98, so it is linear') + '</span></div></div>', "Trusting r alone", ""),
  (2, "pen", '<div class="mrow"><div class="right">' + TICK + '<span class="pen">look at the residual plot</span></div></div>', "residual plot", ""),]))

SCENES.append(dict(padtop=40, beats=[
    "Here's an exam style question to finish. A regression line is y hat equals three plus two x. At x equals five, the actual value is eleven. Find the residual and interpret it. A residual plot shows residuals that fan out as x increases. Is a linear model appropriate?",
    "Pause the video and have a go first.",
    "Welcome back. The predicted value is three plus two times five, which is thirteen.",
    "The residual is eleven minus thirteen, which is negative two. The actual value is two below the prediction.",
    "A fan shape means the spread of the residuals isn't constant. That's a pattern, so a linear model is not appropriate."],
  label="Exam-style question", pause=1, els=[
  (0, "up",  '<div class="qbox"><span class="tag small">Exam-style</span><span class="qtext">ŷ = 3 + 2x. At x = 5 the actual value is 11. Find the residual and interpret it. The residual plot fans out as x increases. Is a linear model appropriate?</span></div>', None, ""),
  (2, "pen", '<div class="wl s">' + num(1) + '<span class="pen">predicted = 3 + 2 × 5 = 13</span></div>', "The predicted value", ""),
  (3, "pen", '<div class="wl s">' + num(2) + '<span class="pen">residual = 11 − 13 = ' + hl('−2') + ' → 2 below the line</span></div>', "The residual is", ""),
  (4, "pen", '<div class="wl s">' + num(3) + '<span class="pen">fan shape → pattern → not linear</span></div>', "A fan shape", ""),]))

SCENES.append(dict(padtop=170, beats=[
    "So, residual equals actual minus predicted. The residuals add to zero, and a good residual plot looks like random scatter. A curve or a fan means a line is not a good model.",
    "Next in the playlist is predictions, extrapolation, and correlation versus causation.",
    "And if you want more practice questions like these, the Show Your Working study guide for your course is linked below. See you in the next one."],
  label="Summary", layout="center", els=[
  (0, "up",  '<div class="big">' + hl('residual = actual − predicted') + '</div>', None, ""),
  (0, "up",  '<div class="srow"><span class="eq">✓</span><span class="sm">random scatter, so a line fits</span></div>', "random scatter", ""),
  (0, "up",  '<div class="srow"><span class="eq pn">✗</span><span class="sm">curve or fan, so try another model</span></div>', "A curve or a fan", ""),
  (1, "stamp", '<div class="tag gap">Next up: Predictions and causation →</div>', None, ""),]))

# --- packaging -------------------------------------------------------------
YT = dict(
    title="Residuals and Residual Plots: When r = 0.98 Is Wrong",
    hook="How to calculate and interpret residuals, and how to read a residual plot to decide whether a linear model is appropriate. Worked examples with random scatter and a curved pattern, plus an exam-style question.",
    chapters=["A high r that can still be wrong", "The idea: residuals and residual plots", "Example 1: one residual",
              "Example 2: all five residuals", "Example 3: a curved pattern", "Back to the hook: r is not enough",
              "Common mistakes that cost marks", "Exam-style question: fan shape", "Summary"],
    covered=["Residual = actual − predicted, and what its sign means",
             "Why the residuals from a least squares line add to zero",
             "Reading a residual plot: random scatter, curve or fan",
             "Why a high r does not prove a linear model",
             "Writing the conclusion in an exam"],
    assumes="the least squares regression line and the correlation coefficient r",
    problems=[(0, "A regression line has r = 0.98. Is a straight line necessarily the right model?"),
              (2, "ŷ = 19.25 + 5.35x. A student studied 5 hours and scored 45. Find and interpret the residual."),
              (3, "Find all five residuals and check that they add to zero."),
              (4, "x = 1 to 6 and y = 2, 5, 10, 17, 26, 37. Describe the residual pattern."),
              (7, "ŷ = 3 + 2x, actual 11 at x = 5. Find the residual. The residual plot fans out. Is a linear model appropriate?")],
    tags=["residuals", "residual plot", "regression line", "least squares regression", "linearity", "bivariate data",
          "interpret residual plot", "line of best fit", "general maths", "statistics"],
    hashtags=["maths", "statistics", "residuals"],
)
THUMB = dict(title_a="RESIDUAL", title_b="PLOTS", pen="r = 0.98",
             head="STILL <span class=\"hlwrap\">NOT LINEAR<b></b></span>?",
             stamp_big="U shape", stamp_small="= curve")
SHORTS = [dict(title="A correlation of 0.98 can still be the wrong model", scenes=[0, 5],
               caption_hook="High r doesn't mean it's a line.")]
