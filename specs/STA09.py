"""Scatterplots and describing association (STA09)."""
from lib import plot, table, TICK, CROSS, hl, strike, num

ID = "STA09"
TITLE = "Scatterplots and describing association"
FOOTER = "Statistics"

STUDY = [(1, 42), (2, 50), (3, 52), (4, 60), (5, 63), (6, 72), (7, 74), (8, 83)]          # hours, mark
POS = [(1, 2), (2, 3), (3, 3.2), (4, 5), (5, 5.2), (6, 6.8), (7, 7), (8, 8.6)]
NEG = [(1, 8.5), (2, 7.2), (3, 7), (4, 5.4), (5, 5), (6, 3.6), (7, 3.2), (8, 1.6)]
NONE = [(1, 5), (2, 8), (2.5, 2), (4, 6.5), (4.5, 3), (6, 8), (6.5, 2.2), (8, 5.2)]
STRONG = [(1, 1.7), (2, 2.8), (3, 3.7), (4, 4.9), (5, 5.8), (6, 7), (7, 7.8), (8, 9)]
WEAK = [(1, 3.5), (2, 2), (3, 6.5), (4, 3), (5, 7.5), (6, 4), (7, 8), (8, 4.5)]
CURVE = [(0.5, 1.2), (1, 3.4), (1.7, 5.3), (2.6, 6.9), (3.8, 7.9), (5.2, 8.5), (6.6, 8.8), (8, 9)]
CHOC = [(8, 95), (11, 84), (14, 72), (17, 61), (20, 46), (23, 38), (26, 25)]              # temp, cups
CARS = [(1, 32), (2, 29), (3, 27), (4, 23), (5, 21), (6, 18), (7, 15), (8, 13)]           # age, $000
CAR_OUT = (9, 28)
CAFE = [(0.5, 310), (1, 290), (1.5, 255), (2, 240), (2.5, 205), (3, 190), (3.5, 150)]    # km, customers
CAFE_OUT = (4, 270)


def mini(gid, pts):
    return plot(gid, 470, 330, (0, 9), (0, 10), points=pts, card=True)


SCENES = []
SCENES.append(dict(padtop=120, beats=[
    "Here's a scatterplot of study time and test marks. The question says, describe the association. What would you write?",
    "Most students write, it goes up. That's only one part of the answer. The question is asking for three things.",
    "By the end of this video you'll describe any scatterplot in one full sentence. Direction, form and strength, plus any outliers."],
  label="The hook", right=plot("g1", 640, 560, (0, 9), (30, 90), points=STUDY, xt=(0, 2, 4, 6, 8), yt=(30, 50, 70, 90), xlab="study time (hours)", ylab="test mark (%)"), right_beat=0, right_at="Here's a scatterplot", els=[
  (0, "up",  '<div class="mono">Scatterplots · exam favourite</div>', None, ""),
  (0, "up",  '<div class="mid">Describe the association.</div>', "describe the association", ""),
  (1, "pen", '<div class="pen huge">' + strike('“it goes up”') + '</div>', "it goes up", ""),
  (1, "stamp", '<div class="tag">You need 3 things.</div>', "three things", ""),
  (2, "up",  '<div class="sm gap">' + hl('direction + form + strength') + '</div>', "Direction, form", ""),]))

SCENES.append(dict(padtop=180, beats=[
    "A scatterplot shows two numerical variables, measured on the same people or things. Each dot is one of them.",
    "Before you draw it, decide which variable goes where. The explanatory variable is the one you'd use to explain or predict the other. It goes on the horizontal axis.",
    "The response variable is the one that might respond. It goes on the vertical axis.",
    "For study time and test marks, study time might help explain the mark. So hours go across, and marks go up.",
    "You might also see them called the independent and dependent variables. It's the same idea."],
  label="The idea: which axis?", els=[
  (0, "up",  '<div class="mono">Two numerical variables · one dot each</div>', None, ""),
  (1, "pen", '<div class="wl"><span class="pen">explanatory → ' + hl('horizontal (x)') + '</span></div>', "The explanatory variable is", ""),
  (2, "pen", '<div class="wl"><span class="pen">response → ' + hl('vertical (y)') + '</span></div>', "The response variable is", ""),
  (3, "up",  '<div class="sm gap">study time (x) → test mark (y)</div>', "study time might help", ""),
  (4, "up",  '<div class="sm">also called independent (x) and dependent (y)</div>', "the independent and dependent", ""),]))

SCENES.append(dict(padtop=70, beats=[
    "Part one is direction. Read the plot from left to right.",
    "If the dots drift upwards, the association is positive. As one variable increases, the other tends to increase.",
    "If they drift downwards, it's negative. As one increases, the other tends to decrease.",
    "And if there's no pattern at all, there's no association.",
    "Notice the words, tends to. It's a general pattern. Not every single dot has to follow it."],
  label="Direction", layout="cards", els=[
  (0, "up",  '<div class="mid">1. Direction</div>', None, ""),
  (1, "card", '<div class="card"><div class="eq pn">positive</div>' + mini("g2", POS) + '<div class="pen sm2">x up, y up</div></div>', None, ""),
  (2, "card", '<div class="card"><div class="eq mr">negative</div>' + mini("g3", NEG) + '<div class="pen sm2 mr">x up, y down</div></div>', None, ""),
  (3, "card", '<div class="card"><div class="eq">none</div>' + mini("g4", NONE) + '<div class="pen sm2">no pattern</div></div>', None, ""),
  (4, "up",  '<div class="sm">As x increases, y ' + hl('tends to') + ' increase or decrease</div>', "Notice the words", ""),]))

SCENES.append(dict(padtop=70, beats=[
    "Parts two and three are form and strength.",
    "Form means the shape. If the dots follow a straight line, it's linear. Strength is how closely they follow it. These dots hug the line, so this is strong.",
    "These dots still drift upwards, but they're spread out a lot. The form is linear, but it's weak. Anything in between is called moderate.",
    "And here the dots climb quickly, then level off, along a clear curve. It's still positive, but it's not a straight line. The form is non-linear. It's still a strong association, just not a linear one.",
    "An outlier is a dot that sits well away from the pattern of the others. If there is one, mention it."],
  label="Form and strength", layout="cards", els=[
  (0, "up",  '<div class="mid">2. Form &nbsp;·&nbsp; 3. Strength</div>', None, ""),
  (1, "card", '<div class="card"><div class="eq pn">strong</div>' + mini("g5", STRONG) + '<div class="pen sm2">linear, close to a line</div></div>', None, ""),
  (2, "card", '<div class="card"><div class="eq">weak</div>' + mini("g6", WEAK) + '<div class="pen sm2">linear, spread out</div></div>', None, ""),
  (3, "card", '<div class="card"><div class="eq mr">non-linear</div>' + mini("g7", CURVE) + '<div class="pen sm2 mr">follows a curve</div></div>', None, ""),
  (4, "up",  '<div class="sm">Outlier: a dot ' + hl('well away') + ' from the pattern</div>', "An outlier is", ""),]))

SCENES.append(dict(padtop=100, beats=[
    "Example one. A cafe records the temperature each day, and how many hot chocolates it sells. Which variable is explanatory?",
    "The temperature might explain the sales. Hot chocolate sales can't change the weather. So temperature goes on the horizontal axis.",
    "Direction. The dots go down from left to right, so it's negative.",
    "Form. They follow a straight line, so it's linear. Strength. They're very close to that line, so it's strong.",
    "Now put it in context. There is a strong, negative, linear association between temperature and hot chocolate sales. As the temperature increases, sales tend to decrease."],
  label="Example 1", right=plot("g8", 620, 560, (5, 30), (0, 110), points=CHOC, xt=(5, 10, 15, 20, 25, 30), yt=(0, 25, 50, 75, 100), xlab="temperature (°C)", ylab="hot chocolates sold"), right_beat=1, right_at="So temperature goes", els=[
  (0, "up",  '<div class="mono">Example 1 · hot chocolate sales</div>', None, ""),
  (1, "pen", '<div class="wl">' + num(1) + '<span class="pen">explanatory: temperature</span></div>', "The temperature might", ""),
  (2, "pen", '<div class="wl">' + num(2) + '<span class="pen">goes down → ' + hl('negative') + '</span></div>', "The dots go down", ""),
  (3, "pen", '<div class="wl">' + num(3) + '<span class="pen">straight → ' + hl('linear') + '</span></div>', "They follow a straight", ""),
  (3, "pen", '<div class="wl">' + num(4) + '<span class="pen">close to the line → ' + hl('strong') + '</span></div>', "They're very close", ""),
  (4, "up",  '<div class="res"><span class="sm">There is a strong, negative, linear association between temperature and hot chocolate sales.</span></div>', "There is a strong", ""),]))

SCENES.append(dict(padtop=100, beats=[
    "Example two. This plot shows the age and price of nine used cars. Describe the association, and comment on any outliers.",
    "Eight of the cars follow a clear pattern. Older cars tend to be cheaper. It's strong, negative and linear.",
    "But one dot doesn't fit. It's a nine year old car, selling for twenty eight thousand dollars. The pattern would put it at around ten thousand.",
    "That's an outlier. It might be a typing error, or it might be a real car that's special, like a collector's model.",
    "So check it. Don't just delete it. You only remove an outlier if you have a good reason, like a mistake in the data."],
  label="Example 2", right=plot("g9", 620, 560, (0, 10), (0, 36), points=CARS, out_pts=[CAR_OUT], xt=(0, 2, 4, 6, 8, 10), yt=(0, 10, 20, 30), xlab="age (years)", ylab="price ($ thousands)"), right_beat=0, right_at="This plot shows", els=[
  (0, "up",  '<div class="mono">Example 2 · used car prices</div>', None, ""),
  (1, "pen", '<div class="wl">' + num(1) + '<span class="pen">strong, negative, linear</span></div>', "It's strong", ""),
  (2, "pen", '<div class="wl">' + num(2) + '<span class="pen">outlier: 9 years, $28 000</span></div>', "It's a nine year old", ""),
  (2, "pen", '<div class="wl">' + num(3) + '<span class="pen">pattern predicts about $10 000</span></div>', "The pattern would", ""),
  (4, "up",  '<div class="sm gap">' + hl('Check it') + ', don\'t just delete it</div>', "So check it", ""),]))

SCENES.append(dict(padtop=100, beats=[
    "Back to the study plot, and that answer, it goes up. Let's do it properly.",
    "Direction. Up from left to right, so positive. Form. The dots follow a straight line, so linear.",
    "Strength. They sit close to the line, so strong. And there are no outliers.",
    "Here's the sentence. There is a strong, positive, linear association between study time and test mark. As study time increases, test marks tend to increase.",
    "Three describing words, both variables, and what it means. Done!"],
  label="Back to the hook", right=plot("g10", 620, 560, (0, 9), (30, 90), points=STUDY, xt=(0, 2, 4, 6, 8), yt=(30, 50, 70, 90), xlab="study time (hours)", ylab="test mark (%)"), right_beat=0, right_at="Back to the study", els=[
  (0, "up",  '<div class="mono">Back to the hook · the full sentence</div>', None, ""),
  (1, "pen", '<div class="wl">' + num(1) + '<span class="pen">direction: ' + hl('positive') + '</span></div>', "Up from left", ""),
  (1, "pen", '<div class="wl">' + num(2) + '<span class="pen">form: ' + hl('linear') + '</span></div>', "The dots follow", ""),
  (2, "pen", '<div class="wl">' + num(3) + '<span class="pen">strength: ' + hl('strong') + '</span></div>', "They sit close", ""),
  (3, "up",  '<div class="res"><span class="sm">There is a strong, positive, linear association between study time and test mark.</span></div>', "There is a strong", ""),]))

SCENES.append(dict(padtop=120, beats=[
    "Now, the mistakes that cost marks.",
    "Mistake one. Thinking strong means steep. Students see a steep pattern and call it strong.",
    "Strength is about how close the dots are to the pattern. A gentle slope can be strong, if the dots hug the line.",
    "Mistake two. Claiming a cause. On days with more ice cream sales, more people get sunburnt. So students write, ice cream causes sunburn.",
    "A scatterplot only shows an association. Here, hot sunny weather drives both of them. Write, tends to, not causes."],
  label="Mistakes that cost marks", layout="mistakes", els=[
  (0, "up",  '<div class="mid mr">Mistakes that cost marks</div>', None, ""),
  (1, "up",  '<div class="mono gap">Mistake 1 · what strong means</div>', None, ""),
  (1, "pen", '<div class="mrow"><div class="wrong">' + CROSS + '<span class="pen">' + strike('steep, so it\'s strong') + '</span></div></div>', "a steep pattern", ""),
  (2, "pen", '<div class="mrow"><div class="right">' + TICK + '<span class="pen">close to the line, so it\'s strong</span></div></div>', "how close the dots", ""),
  (3, "up",  '<div class="mono gap">Mistake 2 · association is not cause</div>', None, ""),
  (3, "pen", '<div class="mrow"><div class="wrong">' + CROSS + '<span class="pen">' + strike('ice cream causes sunburn') + '</span></div></div>', "ice cream causes", ""),
  (4, "pen", '<div class="mrow"><div class="right">' + TICK + '<span class="pen">as sales increase, sunburn tends to increase</span></div></div>', "Write, tends to", ""),]))

SCENES.append(dict(padtop=40, beats=[
    "Here's an exam style question to finish. The scatterplot shows eight beach town cafes, their distance from the beach in kilometres, and their number of customers in a day. Name the response variable, identify any outlier, and describe the association.",
    "Pause the video and have a go first.",
    "Welcome back. Distance might explain how busy a cafe is. So distance is explanatory, and the number of customers is the response.",
    "The outlier is the cafe four kilometres away, with two hundred and seventy customers. That's far more than the pattern suggests.",
    "The other seven go down from left to right, they follow a straight line, and they sit close to it. Strong, negative, linear.",
    "In context, as the distance from the beach increases, the number of customers tends to decrease."],
  label="Exam-style question", right=plot("g11", 600, 480, (0, 4.5), (100, 340), points=CAFE + [CAFE_OUT], xt=(0, 1, 2, 3, 4), yt=(100, 200, 300), xlab="distance (km)", ylab="customers"), right_beat=0, right_at="The scatterplot shows", pause=1, els=[
  (0, "up",  '<div class="qbox"><span class="tag small">Exam-style</span><span class="qtext">Eight cafes: distance from the beach and customers per day. Name the response variable, identify any outlier and describe the association.</span></div>', None, ""),
  (2, "pen", '<div class="wl s">' + num(1) + '<span class="pen">response: number of customers</span></div>', "the number of customers is", ""),
  (3, "pen", '<div class="wl s">' + num(2) + '<span class="pen">outlier: (4 km, 270 customers)</span></div>', "The outlier is", ""),
  (4, "pen", '<div class="wl s">' + num(3) + '<span class="pen">' + hl('strong, negative, linear') + '</span></div>', "Strong, negative", ""),
  (5, "up",  '<div class="res s">' + TICK + '<span class="sm">As distance increases, the number of customers tends to decrease</span></div>', "as the distance", ""),]))

SCENES.append(dict(padtop=150, beats=[
    "Here's scatterplots in one line. Direction, form and strength, then outliers, then say what it means in context.",
    "Next in the playlist is the correlation coefficient, r, where strength stops being a judgement and becomes a number.",
    "And if you want more practice questions like these, the Show Your Working study guide for your course is linked below. See you in the next one."],
  label="Summary", layout="center", els=[
  (0, "up",  '<div class="srow"><span class="eq">direction</span><span class="sm">positive or negative</span></div>', "Direction", ""),
  (0, "up",  '<div class="srow"><span class="eq pn">form</span><span class="sm">linear or non-linear</span></div>', "form", ""),
  (0, "up",  '<div class="srow"><span class="eq mr">strength</span><span class="sm">strong, moderate or weak</span></div>', "strength", ""),
  (0, "up",  '<div class="srow"><span class="eq">outliers</span><span class="sm">dots well away from the pattern</span></div>', "then outliers", ""),
  (1, "stamp", '<div class="tag gap">Next up: Correlation coefficient r and r² →</div>', None, ""),]))

# --- packaging -------------------------------------------------------------
YT = dict(
    title="Scatterplots: Direction, Form and Strength in 3 Steps",
    hook="How to describe a scatterplot: direction, form and strength of the association, plus outliers. Explanatory vs response variable, which axis each goes on, and how to write the full sentence, with an exam-style question.",
    chapters=["Why 'it goes up' isn't enough", "The idea: explanatory and response variables", "Direction: positive, negative or none",
              "Form and strength", "Example 1: hot chocolate sales", "Example 2: spotting an outlier",
              "Back to the hook: the full sentence", "Common mistakes that cost marks", "Exam-style question: beach cafes", "Summary"],
    covered=["Choosing the explanatory and response variables, and the axes",
             "Describing direction, form and strength",
             "Identifying outliers and what to do with them",
             "Writing the association in context",
             "Why association doesn't mean causation"],
    assumes="reading points from a graph",
    problems=[(0, "A scatterplot shows study time and test marks. Describe the association."),
              (4, "Describe the association between temperature and hot chocolate sales."),
              (5, "Nine used cars: describe the association between age and price, and comment on any outliers."),
              (8, "Eight cafes: name the response variable, identify any outlier and describe the association.")],
    tags=["scatterplots", "scatter graph", "describing association", "direction form strength", "explanatory and response variables",
          "outliers scatterplot", "bivariate data", "positive negative correlation", "general maths statistics", "statistics"],
    hashtags=["maths", "statistics", "scatterplots"],
)
THUMB = dict(title_a="SCATTER", title_b="PLOTS", pen="strong, positive, linear",
             head="<span class=\"strike\">IT GOES UP<b></b></span>",
             stamp_big="3 things", stamp_small="describe")
SHORTS = [dict(title="Don't write 'it goes up' for a scatterplot", scenes=[0, 6],
               caption_hook="Never just write 'it goes up'.")]
