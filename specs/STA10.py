"""Correlation coefficient r and r squared (STA10)."""
from lib import TICK, CROSS, hl, strike, frac, num

ID = "STA10"
TITLE = "Correlation coefficient r and r²"
FOOTER = "Statistics"

SCENES = []
SCENES.append(dict(padtop=140, beats=[
    "A study finds a correlation coefficient of zero point nine between hours of study and test marks. What percentage of the variation in marks is explained by the hours of study?",
    "Most students say ninety percent. That's the classic trap, and it costs marks every year.",
    "By the end of this video you'll find r with technology, describe its strength and direction, and use r squared to explain variation."],
  label="The hook", layout="center", els=[
  (0, "up",  '<div class="mono">Exam favourite · r and r²</div>', None, ""),
  (0, "pen", '<div class="pen huge">study hours vs marks: r = 0.9</div>', "correlation coefficient of zero point nine", ""),
  (0, "up",  '<div class="mid">% of variation explained?</div>', "What percentage", ""),
  (1, "stamp", '<div class="tag">Not 90%.</div>', "ninety percent", ""),
  (2, "up",  '<div class="big gap">' + hl('r  →  r²') + '</div>', "r squared", ""),]))

SCENES.append(dict(padtop=120, beats=[
    "The correlation coefficient, r, measures how closely points on a scatterplot follow a straight line.",
    "It always lies between negative one and positive one. A positive r means the points rise from left to right. A negative r means they fall.",
    "The size tells you the strength. Plus or minus one is a perfect line, and zero means no linear relationship.",
    "A common guide is this. From zero point seven five up is strong, zero point five to zero point seven five is moderate, zero point two five to zero point five is weak, and below zero point two five is very weak or none.",
    "r squared, the coefficient of determination, is r multiplied by itself. It's always between zero and one, and as a percentage it tells you how much of the variation is explained by the other variable."],
  label="The idea", els=[
  (0, "up",  '<div class="mono">r = how linear</div>', None, ""),
  (1, "pen", '<div class="wl">' + num(1) + '<span class="pen">−1 ≤ r ≤ 1 · sign = direction</span></div>', "negative one and positive one", ""),
  (2, "pen", '<div class="wl">' + num(2) + '<span class="pen">|r| = strength · 0 = no linear link</span></div>', "The size tells you the strength", ""),
  (3, "pen", '<div class="wl">' + num(3) + '<span class="pen">≥ 0.75 strong · 0.5 moderate · 0.25 weak</span></div>', "A common guide", ""),
  (4, "pen", '<div class="wl">' + num(4) + '<span class="pen">r² = r × r, ' + hl('0 ≤ r² ≤ 1') + '</span></div>', "r multiplied by itself", ""),]))

SCENES.append(dict(padtop=120, beats=[
    "Let's try one. Seven students recorded hours of study, one to seven, and their test marks: forty eight, fifty five, fifty three, sixty two, sixty, seventy one and seventy.",
    "Enter the hours in one list and the marks in another. Then choose two variable statistics, or linear regression, on your calculator.",
    "The calculator gives r equals zero point nine four, and r squared equals zero point eight nine.",
    "So the correlation is strong and positive. About eighty nine percent of the variation in marks is explained by the variation in hours of study."],
  label="Example 1", els=[
  (0, "up",  '<div class="mono">Example 1 · r with technology</div>', None, ""),
  (0, "pen", '<div class="pen huge">hours 1–7 · marks 48, 55, 53, 62, 60, 71, 70</div>', "Seven students recorded", ""),
  (1, "pen", '<div class="wl">' + num(1) + '<span class="pen">list 1 = hours · list 2 = marks</span></div>', "Enter the hours", ""),
  (2, "pen", '<div class="wl">' + num(2) + '<span class="pen">r = 0.94 · r² = 0.89</span></div>', "The calculator gives", ""),
  (3, "pen", '<div class="wl">' + num(3) + '<span class="pen">' + hl('strong positive') + '</span></div>', "strong and positive", ""),
  (3, "pen", '<div class="wl">' + num(4) + '<span class="pen">89% of variation explained</span></div>', "eighty nine percent", ""),]))

SCENES.append(dict(padtop=120, beats=[
    "Next, interpreting. A survey finds r equals negative zero point eight two between daily screen time and hours of sleep.",
    "The sign is negative, so as screen time goes up, sleep tends to go down. The size is above zero point seven five, so the relationship is strong.",
    "Now square it. Zero point eight two squared is zero point six seven two four, so about sixty seven percent.",
    "In words, about sixty seven percent of the variation in hours of sleep is explained by the variation in screen time. The other thirty three percent is due to other factors."],
  label="Example 2", els=[
  (0, "up",  '<div class="mono">Example 2 · interpret r and r²</div>', None, ""),
  (0, "pen", '<div class="pen huge">r = −0.82 · screen time vs sleep</div>', "negative zero point eight two", ""),
  (1, "pen", '<div class="wl">' + num(1) + '<span class="pen">negative → more screen, less sleep</span></div>', "The sign is negative", ""),
  (1, "pen", '<div class="wl">' + num(2) + '<span class="pen">|r| = 0.82 &gt; 0.75 → ' + hl('strong') + '</span></div>', "so the relationship is strong", ""),
  (2, "pen", '<div class="wl">' + num(3) + '<span class="pen">r² = 0.82² = 0.6724 ≈ 67%</span></div>', "Now square it", ""),
  (3, "pen", '<div class="wl s">' + num(4) + '<span class="pen">67% of the variation in sleep is explained by screen time</span></div>', "In words", ""),]))

SCENES.append(dict(padtop=120, beats=[
    "Now the other direction. A regression has r squared equal to zero point four nine, and the scatterplot slopes downward. What is r?",
    "Take the square root. The square root of zero point four nine is zero point seven.",
    "But r could be positive or negative, so look at the graph. The points slope downward, so r is negative zero point seven.",
    "If the scatterplot had sloped upward, r would be positive zero point seven. The sign always comes from the direction of the data."],
  label="Example 3", els=[
  (0, "up",  '<div class="mono">Example 3 · from r² back to r</div>', None, ""),
  (0, "pen", '<div class="pen huge">r² = 0.49 · slopes downward</div>', "r squared equal to zero point four nine", ""),
  (1, "pen", '<div class="wl">' + num(1) + '<span class="pen">√0.49 = 0.7</span></div>', "Take the square root", ""),
  (2, "pen", '<div class="wl">' + num(2) + '<span class="pen">downward → ' + hl('r = −0.7') + '</span></div>', "negative zero point seven", ""),
  (3, "pen", '<div class="wl">' + num(3) + '<span class="pen">upward would give r = +0.7</span></div>', "sloped upward", ""),]))

SCENES.append(dict(padtop=120, beats=[
    "Now back to the hook. r is zero point nine, so r squared is zero point nine times zero point nine, which is zero point eight one.",
    "As a percentage, that's eighty one percent. So eighty one percent of the variation in marks is explained by the hours of study, not ninety percent."],
  label="Back to the hook", els=[
  (0, "up",  '<div class="mono">Back to the hook · square it</div>', None, ""),
  (0, "pen", '<div class="wl">' + num(1) + '<span class="pen">r² = 0.9 × 0.9 = 0.81</span></div>', "r squared is", ""),
  (1, "stamp", '<div class="answer">' + hl('81%') + '</div>', "eighty one percent", ""),]))

SCENES.append(dict(padtop=120, beats=[
    "Now, the mistakes that cost marks.",
    "Mistake one. Reading r as a percentage. An r of zero point nine does not mean ninety percent is explained, it's r squared that gives the percentage, which is eighty one percent.",
    "Mistake two. Taking r squared as r. If r squared is zero point four nine, r is not zero point four nine. It's the square root, plus or minus zero point seven.",
    "And one more. A strong r does not prove that one variable causes the other. Correlation is not causation."],
  label="Mistakes that cost marks", layout="mistakes", els=[
  (0, "up",  '<div class="mid mr">Mistakes that cost marks</div>', None, ""),
  (1, "up",  '<div class="mono gap">Mistake 1 · r read as a percentage</div>', None, ""),
  (1, "pen", '<div class="mrow"><div class="wrong">' + CROSS + '<span class="pen">' + strike('r = 0.9 → 90% explained') + '</span></div></div>', "ninety percent is explained", ""),
  (1, "pen", '<div class="mrow"><div class="right">' + TICK + '<span class="pen">r² = 0.81 → 81% explained</span></div></div>', "eighty one percent", ""),
  (2, "up",  '<div class="mono gap">Mistake 2 · r² taken as r</div>', None, ""),
  (2, "pen", '<div class="mrow"><div class="wrong">' + CROSS + '<span class="pen">' + strike('r² = 0.49 → r = 0.49') + '</span></div></div>', "r is not zero point four nine", ""),
  (2, "pen", '<div class="mrow"><div class="right">' + TICK + '<span class="pen">r = ±√0.49 = ±0.7</span></div></div>', "the square root", ""),]))

SCENES.append(dict(padtop=40, beats=[
    "Here's an exam style question to finish. A café finds r equals zero point eight seven between daily maximum temperature and the number of iced coffees sold. Describe the strength and direction, find r squared as a percentage to the nearest whole number, and interpret it in context.",
    "Pause the video and have a go first.",
    "Welcome back. r is positive and above zero point seven five, so the correlation is strong and positive. Hotter days go with more iced coffees sold.",
    "Square it. Zero point eight seven squared is zero point seven five six nine, which is seventy six percent to the nearest whole number.",
    "In context, about seventy six percent of the variation in iced coffees sold is explained by the variation in daily maximum temperature. The other twenty four percent is due to other factors."],
  label="Exam-style question", pause=1, els=[
  (0, "up",  '<div class="qbox"><span class="tag small">Exam-style</span><span class="qtext">r = 0.87 between daily maximum temperature and iced coffees sold. Describe the strength and direction, find r² as a percentage (nearest whole number), and interpret it in context.</span></div>', None, ""),
  (2, "pen", '<div class="wl s">' + num(1) + '<span class="pen">r = 0.87 &gt; 0.75 → ' + hl('strong, positive') + '</span></div>', "strong and positive", ""),
  (3, "pen", '<div class="wl s">' + num(2) + '<span class="pen">r² = 0.87² = 0.7569 ≈ ' + hl('76%') + '</span></div>', "Square it", ""),
  (4, "pen", '<div class="wl s">' + num(3) + '<span class="pen">76% of the variation in coffees sold is explained by temperature</span></div>', "In context", ""),]))

SCENES.append(dict(padtop=170, beats=[
    "So, r and r squared in one line. r gives direction and strength, and r squared, as a percentage, gives how much of the variation is explained. Never read r as a percentage.",
    "Next in the playlist is the least squares regression line, where we use the relationship to make predictions.",
    "And if you want more practice questions like these, the Show Your Working study guide for your course is linked below. See you in the next one."],
  label="Summary", layout="center", els=[
  (0, "up",  '<div class="big">' + hl('% explained = r² × 100') + '</div>', None, ""),
  (0, "up",  '<div class="srow"><span class="eq">r</span><span class="sm">sign = direction, size = strength</span></div>', "direction and strength", ""),
  (0, "up",  '<div class="srow"><span class="eq pn">r²</span><span class="sm">square r, never read r as a %</span></div>', "Never read r as a percentage", ""),
  (1, "stamp", '<div class="tag gap">Next up: Least-squares regression line →</div>', None, ""),]))

# --- packaging -------------------------------------------------------------
YT = dict(
    title="Correlation Coefficient r and r²: Not 90%!",
    hook="How to find and interpret the correlation coefficient r and the coefficient of determination r²: calculating r with technology, describing strength and direction, converting between r and r², and writing the explained-variation sentence. Worked examples and an exam-style question.",
    chapters=["What does r = 0.9 explain?", "The idea: what r and r² measure", "Example 1: finding r with technology",
              "Example 2: interpreting r and r²", "Example 3: from r² back to r", "Back to the hook: 81%",
              "Common mistakes that cost marks", "Exam-style question: iced coffee and temperature", "Summary"],
    covered=["What the correlation coefficient r measures, and its range",
             "Describing strength and direction from r",
             "Finding r and r² with technology",
             "Interpreting r² as the percentage of variation explained",
             "Converting between r and r², and choosing the sign from the scatterplot"],
    assumes="scatterplots and basic calculator use",
    problems=[(0, "r = 0.9 between study hours and marks. What percentage of the variation in marks is explained?"),
              (2, "Find r and r² for hours 1–7 and marks 48, 55, 53, 62, 60, 71, 70."),
              (3, "r = −0.82 between screen time and sleep. Describe and interpret."),
              (4, "r² = 0.49 and the scatterplot slopes downward. Find r."),
              (7, "r = 0.87 between temperature and iced coffees sold. Describe, find r² as a percentage, interpret.")],
    tags=["correlation coefficient", "r squared", "coefficient of determination", "bivariate data", "scatterplot",
          "strength of correlation", "interpret r", "explained variation", "general maths", "statistics"],
    hashtags=["maths", "statistics", "correlation"],
)
THUMB = dict(title_a="CORRELATION", title_b="r AND r²", pen="r = 0.9 → ?",
             head="r IS NOT A <span class=\"hlwrap\">PERCENTAGE<b></b></span>",
             stamp_big="81%", stamp_small="not 90%")
SHORTS = [dict(title="r = 0.9: what % is explained? (not 90%)", scenes=[0, 5],
               caption_hook="Don't say 90%.")]
