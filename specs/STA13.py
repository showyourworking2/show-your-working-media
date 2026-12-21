"""Predictions, extrapolation and correlation vs causation (STA13)."""
from lib import TICK, CROSS, hl, strike, frac, num

ID = "STA13"
TITLE = "Predictions, extrapolation and correlation vs causation"
FOOTER = "Statistics"

SCENES = []
SCENES.append(dict(padtop=140, beats=[
    "Ice cream sales and shark attacks rise and fall together, month after month. The correlation is strong. So does ice cream cause shark attacks?",
    "Of course not. But in an exam, you need to explain why, and you need the right words to do it.",
    "By the end of this video you'll know when a prediction is safe, and when a correlation does not mean a cause."],
  label="The hook", layout="center", els=[
  (0, "up",  '<div class="mono">Exam favourite · correlation and causation</div>', None, ""),
  (0, "pen", '<div class="pen huge">ice cream sales ↔ shark attacks</div>', "Ice cream sales and shark attacks", ""),
  (1, "stamp", '<div class="tag">Of course not.</div>', "Of course not", ""),
  (2, "up",  '<div class="big gap">' + hl('association ≠ causation') + '</div>', "does not mean a cause", ""),]))

SCENES.append(dict(padtop=120, beats=[
    "Predicting inside the range of the data is called interpolation. It's usually reliable.",
    "Predicting outside the range of the data is called extrapolation. It's risky, because the pattern might not continue.",
    "A strong correlation shows an association between two variables. It does not prove that one causes the other.",
    "Often a lurking variable, also called a confounding variable, affects both of them.",
    "Other times it's pure coincidence."],
  label="The idea", els=[
  (0, "up",  '<div class="mono">Two ideas</div>', None, ""),
  (0, "pen", '<div class="wl">' + num(1) + '<span class="pen">inside the data → ' + hl('interpolation') + ' → reliable</span></div>', "interpolation", ""),
  (1, "pen", '<div class="wl">' + num(2) + '<span class="pen">outside the data → ' + hl('extrapolation') + ' → risky</span></div>', "extrapolation", ""),
  (2, "pen", '<div class="wl">' + num(3) + '<span class="pen">association does not prove causation</span></div>', "does not prove", ""),
  (3, "pen", '<div class="wl">' + num(4) + '<span class="pen">a lurking variable affects both</span></div>', "lurking variable", ""),
  (4, "pen", '<div class="wl">' + num(5) + '<span class="pen">or it is just coincidence</span></div>', "pure coincidence", ""),]))

SCENES.append(dict(padtop=120, beats=[
    "Example one. The line y hat equals nineteen point two five plus five point three five x was fitted to study times between two and eight hours. Predict the marks for six hours and for twelve hours, and comment on each.",
    "For six hours, nineteen point two five plus five point three five times six is fifty one point three five. Six is inside the data, so that's interpolation, and it's reliable.",
    "For twelve hours, the line gives eighty three point four five. But twelve is outside two to eight, so that's extrapolation. We can't be sure the pattern continues."],
  label="Example 1", els=[
  (0, "up",  '<div class="mono">Example 1 · interpolation or extrapolation?</div>', None, ""),
  (0, "pen", '<div class="pen huge">ŷ = 19.25 + 5.35x<br>data: 2 to 8 hours</div>', "study times between two and eight", ""),
  (1, "pen", '<div class="wl">' + num(1) + '<span class="pen">x = 6: 51.35 · inside 2–8 → ' + hl('reliable') + '</span></div>', "For six hours", ""),
  (2, "pen", '<div class="wl">' + num(2) + '<span class="pen">x = 12: 83.45 · outside 2–8 → ' + hl('risky') + '</span></div>', "For twelve hours", ""),]))

SCENES.append(dict(padtop=120, beats=[
    "Example two. A child's height in centimetres is modelled by h equals seventy five plus six a, where a is age in years, fitted to children aged five to twelve. Predict the height at ten, and at thirty.",
    "At ten, seventy five plus sixty is one hundred and thirty five centimetres. Ten is inside five to twelve, so this is a sensible prediction.",
    "At thirty, the model gives two hundred and fifty five centimetres, which is absurd. Children stop growing, so the pattern doesn't continue. That's the danger of extrapolation."],
  label="Example 2", els=[
  (0, "up",  '<div class="mono">Example 2 · when extrapolation fails</div>', None, ""),
  (0, "pen", '<div class="pen huge">h = 75 + 6a<br>data: ages 5 to 12</div>', "aged five to twelve", ""),
  (1, "pen", '<div class="wl">' + num(1) + '<span class="pen">a = 10: 75 + 60 = 135 cm → sensible</span></div>', "At ten", ""),
  (2, "pen", '<div class="wl">' + num(2) + '<span class="pen">a = 30: 75 + 180 = 255 cm → ' + hl('absurd') + '</span></div>', "At thirty", ""),]))

SCENES.append(dict(padtop=120, beats=[
    "Example three. A fire department finds a strong positive correlation between the number of fire trucks sent to a fire and the cost of the damage. Does sending more fire trucks cause more damage?",
    "No. The size of the fire is a lurking variable. A bigger fire needs more trucks, and a bigger fire also causes more damage.",
    "So the correct statement is that there is an association between trucks and damage, but we cannot conclude that one causes the other."],
  label="Example 3", els=[
  (0, "up",  '<div class="mono">Example 3 · find the lurking variable</div>', None, ""),
  (0, "pen", '<div class="pen huge">fire trucks ↔ damage cost<br>strong positive correlation</div>', "number of fire trucks", ""),
  (1, "pen", '<div class="wl">' + num(1) + '<span class="pen">lurking variable: ' + hl('size of the fire') + '</span></div>', "lurking variable", ""),
  (1, "pen", '<div class="wl">' + num(2) + '<span class="pen">bigger fire → more trucks and more damage</span></div>', "A bigger fire needs more trucks", ""),
  (2, "pen", '<div class="wl">' + num(3) + '<span class="pen">association, not causation</span></div>', "an association between", ""),]))

SCENES.append(dict(padtop=120, beats=[
    "Back to the hook. Ice cream sales and shark attacks rise together.",
    "The lurking variable is hot weather. In summer, more people buy ice cream, and more people swim, so there are more shark encounters.",
    "Neither one causes the other. Both are driven by the temperature."],
  label="Back to the hook", els=[
  (0, "up",  '<div class="mono">Back to the hook · the lurking variable</div>', None, ""),
  (1, "pen", '<div class="wl">' + num(1) + '<span class="pen">hot weather → more ice cream</span></div>', "hot weather", ""),
  (1, "pen", '<div class="wl">' + num(2) + '<span class="pen">hot weather → more swimmers → more shark encounters</span></div>', "more people swim", ""),
  (2, "stamp", '<div class="answer">' + hl('temperature drives both') + '</div>', "driven by the temperature", ""),]))

SCENES.append(dict(padtop=120, beats=[
    "Now, the mistakes that cost marks.",
    "Mistake one. Saying that x causes y just because r is high. Say there's an association, and name a possible lurking variable.",
    "Mistake two. Predicting far outside the data without a warning. Always say whether it's interpolation or extrapolation, and how reliable it is."],
  label="Mistakes that cost marks", layout="mistakes", els=[
  (0, "up",  '<div class="mid mr">Mistakes that cost marks</div>', None, ""),
  (1, "up",  '<div class="mono gap">Mistake 1 · claiming causation</div>', None, ""),
  (1, "pen", '<div class="mrow"><div class="wrong">' + CROSS + '<span class="pen">' + strike('r is high, so x causes y') + '</span></div></div>', "x causes y", ""),
  (1, "pen", '<div class="mrow"><div class="right">' + TICK + '<span class="pen">association · name a lurking variable</span></div></div>', "a possible lurking variable", ""),
  (2, "up",  '<div class="mono gap">Mistake 2 · no warning</div>', None, ""),
  (2, "pen", '<div class="mrow"><div class="wrong">' + CROSS + '<span class="pen">' + strike('just give the number') + '</span></div></div>', "without a warning", ""),
  (2, "pen", '<div class="mrow"><div class="right">' + TICK + '<span class="pen">say extrapolation and how reliable</span></div></div>', "how reliable it is", ""),]))

SCENES.append(dict(padtop=40, beats=[
    "Here's an exam style question to finish. A line y hat equals forty plus two point five x was fitted to data with x between ten and thirty. Predict y when x is twenty, and when x is fifty, and say which prediction is more reliable. A study also finds a correlation of zero point nine between hours of television and weight, and a student concludes that television causes weight gain. Comment.",
    "Pause the video and have a go first.",
    "Welcome back. At twenty, forty plus two point five times twenty is ninety. At fifty, it's one hundred and sixty five.",
    "Twenty is inside ten to thirty, so that's interpolation and it's more reliable. Fifty is outside, so it's extrapolation and much less reliable.",
    "For the study, a strong correlation shows an association only. It doesn't prove that television causes weight gain. A lurking variable, such as lack of exercise, could affect both."],
  label="Exam-style question", pause=1, els=[
  (0, "up",  '<div class="qbox"><span class="tag small">Exam-style</span><span class="qtext">ŷ = 40 + 2.5x, data for x from 10 to 30. Predict y at x = 20 and x = 50, and say which is more reliable. Also: r = 0.9 between TV hours and weight, so “TV causes weight gain”. Comment.</span></div>', None, ""),
  (2, "pen", '<div class="wl s">' + num(1) + '<span class="pen">x = 20: 90 · x = 50: 165</span></div>', "At twenty", ""),
  (3, "pen", '<div class="wl s">' + num(2) + '<span class="pen">20 is interpolation → ' + hl('more reliable') + '</span></div>', "Twenty is inside", ""),
  (4, "pen", '<div class="wl s">' + num(3) + '<span class="pen">association only · lurking variable: exercise</span></div>', "lurking variable", ""),]))

SCENES.append(dict(padtop=170, beats=[
    "So, predicting inside the data is interpolation and is reliable. Predicting outside is extrapolation and is risky. And a strong correlation is an association, not proof of cause.",
    "Next in the playlist is time series, where we look at trend, seasonality and irregular fluctuations.",
    "And if you want more practice questions like these, the Show Your Working study guide for your course is linked below. See you in the next one."],
  label="Summary", layout="center", els=[
  (0, "up",  '<div class="big">' + hl('association ≠ causation') + '</div>', None, ""),
  (0, "up",  '<div class="srow"><span class="eq">✓</span><span class="sm">inside the data, interpolation, reliable</span></div>', "interpolation", ""),
  (0, "up",  '<div class="srow"><span class="eq pn">✗</span><span class="sm">outside the data, extrapolation, risky</span></div>', "extrapolation", ""),
  (1, "stamp", '<div class="tag gap">Next up: Time series →</div>', None, ""),]))

# --- packaging -------------------------------------------------------------
YT = dict(
    title="Correlation vs Causation: Do Ice Creams Cause Sharks?",
    hook="How to make predictions from a regression line and know when to trust them: interpolation vs extrapolation, why correlation does not prove causation, and how to spot a lurking variable. Worked examples and an exam-style question.",
    chapters=["Ice cream and shark attacks", "The idea: interpolation, extrapolation and causation", "Example 1: interpolation or extrapolation?",
              "Example 2: when extrapolation fails", "Example 3: find the lurking variable", "Back to the hook: temperature drives both",
              "Common mistakes that cost marks", "Exam-style question: predictions and TV", "Summary"],
    covered=["Interpolation vs extrapolation and how reliable each is",
             "Why a strong correlation does not prove causation",
             "Lurking (confounding) variables and coincidence",
             "Writing exam answers that comment on reliability and cause",
             "Common mistakes to avoid"],
    assumes="the regression line and correlation coefficient",
    problems=[(0, "Ice cream sales and shark attacks are strongly correlated. Does one cause the other?"),
              (2, "ŷ = 19.25 + 5.35x for x from 2 to 8. Predict at x = 6 and x = 12 and comment."),
              (3, "h = 75 + 6a for ages 5 to 12. Predict at 10 and at 30 and comment."),
              (4, "Fire trucks and damage cost are strongly correlated. Do more trucks cause more damage?"),
              (7, "ŷ = 40 + 2.5x for x from 10 to 30. Predict at 20 and 50, and comment on a TV and weight study with r = 0.9.")],
    tags=["extrapolation", "interpolation", "correlation vs causation", "lurking variable", "confounding variable", "association",
          "regression predictions", "bivariate data", "general maths", "statistics"],
    hashtags=["maths", "statistics", "causation"],
)
THUMB = dict(title_a="CORRELATION", title_b="≠ CAUSE", pen="ice cream ↔ sharks",
             head="DOES ICE CREAM <span class=\"hlwrap\">CAUSE SHARKS<b></b></span>?",
             stamp_big="r = high", stamp_small="so what?")
SHORTS = [dict(title="Does ice cream cause shark attacks?", scenes=[0, 5],
               caption_hook="Strong correlation. No cause.")]
