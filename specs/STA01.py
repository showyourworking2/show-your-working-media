"""Types of data and the statistical investigation process (STA01)."""
from lib import TICK, CROSS, hl, strike, num

ID = "STA01"
TITLE = "Types of data and the statistical investigation process"
FOOTER = "Statistics"


def kind(name, cls, note):
    return f'<span class="pen {cls}">{name}</span><span class="sm">&nbsp;· {note}</span>'


SCENES = []
SCENES.append(dict(padtop=150, beats=[
    "Four thousand. Three thousand. Two thousand. Those are postcodes.",
    "They're numbers. So postcodes are numerical data, right?",
    "Wrong. It's a classic trick question. One quick test tells you whether data is categorical or numerical, and you'll have it in the next few minutes."],
  label="The hook", layout="center", els=[
  (0, "up",  '<div class="mono">Types of data · exam trap</div>', None, ""),
  (0, "pen", '<div class="pen huge">4000 · 3000 · 2000</div>', "Four thousand", ""),
  (1, "up",  '<div class="mid">Postcodes: numerical data?</div>', "numerical data, right", ""),
  (2, "stamp", '<div class="tag">Wrong.</div>', "Wrong", ""),
  (2, "up",  '<div class="mono gap">One quick test</div>', "One quick test", ""),]))
SCENES.append(dict(padtop=140, beats=[
    "Data is just the values a variable takes. And every variable belongs to one of two families.",
    "Categorical data puts things into groups, or categories. Like eye colour, or favourite sport.",
    "Numerical data is a count or a measurement. Like the number of siblings you have, or your height.",
    "Here's the quick test. Is it a count or a measurement, where an average actually means something? Then it's numerical. If the values are just labels, or ordered groups, it's categorical, even when they're written as numbers."],
  label="The idea", layout="center", els=[
  (0, "up",  '<div class="mono">Two families of data</div>', None, ""),
  (1, "up",  '<div class="mid">Categorical → groups</div>', "Categorical data", ""),
  (1, "up",  '<div class="sm">eye colour · favourite sport</div>', "Like eye colour", ""),
  (2, "up",  '<div class="mid pn">Numerical → counts or measurements</div>', "Numerical data", ""),
  (2, "up",  '<div class="sm">number of siblings · height</div>', "number of siblings", ""),
  (3, "pen", '<div class="pen gap">' + hl('Test: a count or a measurement?') + '</div>', "quick test", ""),]))
SCENES.append(dict(padtop=150, beats=[
    "Each family splits in two.",
    "Categorical data is nominal if the groups have no order, like eye colour.",
    "It's ordinal if the groups have a natural order, like small, medium and large, or a rating from strongly disagree to strongly agree.",
    "Numerical data is discrete if you count it. It can only take separate values, like zero, one or two siblings.",
    "And it's continuous if you measure it. It can take any value in a range, like a height of one hundred and sixty eight point four centimetres."],
  label="Four types of data", els=[
  (0, "up",  '<div class="mono">Four types of data</div>', None, ""),
  (1, "pen", '<div class="wl">' + num(1) + kind('Nominal', '', 'categorical, no order') + '</div>', "nominal", ""),
  (2, "pen", '<div class="wl">' + num(2) + kind('Ordinal', '', 'categorical, ordered') + '</div>', "ordinal", ""),
  (3, "pen", '<div class="wl">' + num(3) + kind('Discrete', 'mr', 'numerical, counted') + '</div>', "discrete", ""),
  (4, "pen", '<div class="wl">' + num(4) + kind('Continuous', 'mr', 'numerical, measured') + '</div>', "continuous", ""),
  (4, "up",  '<div class="res">' + TICK + '<span class="sm">Count → discrete · measure → continuous</span></div>', "one hundred and sixty eight", ""),]))
SCENES.append(dict(padtop=140, beats=[
    "Let's classify some. First, the number of goals scored in a game.",
    "You count goals, and you can't score two and a half. So it's discrete numerical.",
    "Next, the time to run a hundred metres. That's measured, and it can be any value, like twelve point eight three seconds. So it's continuous numerical.",
    "Hair colour. Groups with no order. Nominal categorical.",
    "Finishing place in a race. First, second, third. Groups with an order. Ordinal categorical."],
  label="Example 1", els=[
  (0, "up",  '<div class="mono">Example 1 · classify each variable</div>', None, ""),
  (1, "pen", '<div class="wl">' + num(1) + kind('Goals scored', '', 'discrete numerical') + '</div>', "You count goals", ""),
  (2, "pen", '<div class="wl">' + num(2) + kind('100 m time', '', 'continuous numerical') + '</div>', "That's measured", ""),
  (3, "pen", '<div class="wl">' + num(3) + kind('Hair colour', '', 'nominal categorical') + '</div>', "Hair colour", ""),
  (4, "pen", '<div class="wl">' + num(4) + kind('Finishing place', '', 'ordinal categorical') + '</div>', "Finishing place", ""),]))
SCENES.append(dict(padtop=120, beats=[
    "Now the second half of this topic. The statistical investigation process. It's four steps, and you'll often be asked to name them or use them.",
    "One. Pose a question that data can answer. Make it specific. Not, is sleep good? But, how much sleep do students in our class get on a school night?",
    "Two. Collect the data. Decide who you'll ask, how many, and how you'll measure each variable.",
    "Three. Analyse the data. Organise it, graph it, and calculate summary statistics, like the mean.",
    "Four. Interpret and communicate. Answer the original question in context, and mention any limitations. Your course might word these steps slightly differently, but the four steps are the same."],
  label="The investigation process", els=[
  (0, "up",  '<div class="mono">The statistical investigation process</div>', None, ""),
  (1, "pen", '<div class="wl">' + num(1) + '<span class="pen">Pose a question</span></div>', "Pose a question", ""),
  (2, "pen", '<div class="wl">' + num(2) + '<span class="pen">Collect the data</span></div>', "Collect the data", ""),
  (3, "pen", '<div class="wl">' + num(3) + '<span class="pen">Analyse the data</span></div>', "Analyse the data", ""),
  (4, "pen", '<div class="wl">' + num(4) + '<span class="pen">Interpret and communicate</span></div>', "Interpret and communicate", ""),
  (4, "up",  '<div class="sm gap">Answer the question in context. Mention limitations.</div>', "in context", ""),]))
SCENES.append(dict(padtop=110, beats=[
    "Let's run one. The question: how much sleep do students in our class get on a school night?",
    "Collect. We ask eight students how many hours they slept last night, which was a school night, to the nearest hour. Sleep time is measured, so it's continuous numerical data, even though we've rounded it.",
    "Here's the data. Seven, eight, six, nine, seven, eight, eight, seven.",
    "Analyse. Add them up. That's sixty hours. Divide by eight students, and the mean is seven point five hours.",
    "Interpret. On average, these eight students slept about seven and a half hours. But eight students is a small sample, so we should be careful about saying it's true for the whole class. And it's only one night."],
  label="Example 2", els=[
  (0, "up",  '<div class="mono">Example 2 · run the process</div>', None, ""),
  (0, "pen", '<div class="wl s">' + num(1) + '<span class="pen">Pose: hours of sleep on a school night?</span></div>', "The question", ""),
  (1, "pen", '<div class="wl s">' + num(2) + '<span class="pen">Collect: 8 students · continuous numerical</span></div>', "Collect", ""),
  (2, "pen", '<div class="wl s"><span class="num ghost"></span><span class="pen">7, 8, 6, 9, 7, 8, 8, 7</span></div>', "Seven, eight", ""),
  (3, "pen", '<div class="wl s">' + num(3) + '<span class="pen">Analyse: mean = 60 ÷ 8 = ' + hl('7.5 h') + '</span></div>', "Analyse", ""),
  (4, "pen", '<div class="wl s">' + num(4) + '<span class="pen">Interpret: about 7½ hours</span></div>', "Interpret", ""),
  (4, "up",  '<div class="res s"><span class="sm mr">Small sample, one night: careful generalising</span></div>', "small sample", ""),]))
SCENES.append(dict(padtop=130, beats=[
    "Now back to postcodes. Four thousand, three thousand, two thousand.",
    "Use the test. What's the average of those postcodes? Three thousand. Does that tell you anything? No. The numbers are just labels for places.",
    "So postcodes are categorical data. And because they have no meaningful order, they're nominal.",
    "The same goes for phone numbers, jersey numbers and student ID numbers. If a number is a label, the data is categorical."],
  label="Back to the hook", els=[
  (0, "up",  '<div class="mono">Back to the opening question</div>', None, ""),
  (0, "pen", '<div class="pen big2">4000 · 3000 · 2000</div>', "Four thousand", ""),
  (1, "pen", '<div class="wl">' + num(1) + '<span class="pen">Average = 3000 → meaningless</span></div>', "Three thousand", ""),
  (1, "pen", '<div class="wl">' + num(2) + '<span class="pen">The numbers are labels</span></div>', "just labels", ""),
  (2, "stamp", '<div class="answer">' + hl('Nominal categorical') + '</div>', "they're nominal", ""),
  (3, "up",  '<div class="sm">Also labels: phone numbers, jersey numbers, ID numbers</div>', "The same goes", ""),]))
SCENES.append(dict(padtop=120, beats=[
    "Now, the mistakes that cost marks.",
    "Mistake one. Calling anything with numbers in it numerical. A jersey number like twenty three is not numerical data.",
    "It's a label, so it's categorical. Use the test, not whether it looks like a number.",
    "Mistake two. Mixing up discrete and continuous. Saying mass is discrete because the scales show seventy two kilograms.",
    "Mass is measured, so it's continuous. Rounding the reading doesn't change the type of data. Ask yourself: is it counted, or measured?"],
  label="Mistakes that cost marks", layout="mistakes", els=[
  (0, "up",  '<div class="mid mr">Mistakes that cost marks</div>', None, ""),
  (1, "up",  '<div class="mono gap">Mistake 1 · numbers that are labels</div>', None, ""),
  (1, "pen", '<div class="mrow"><div class="wrong">' + CROSS + '<span class="pen">' + strike('Jersey number 23 → numerical') + '</span></div></div>', "A jersey number", ""),
  (2, "pen", '<div class="mrow"><div class="right">' + TICK + '<span class="pen">Jersey number → categorical (a label)</span></div></div>', "It's a label", ""),
  (3, "up",  '<div class="mono gap">Mistake 2 · discrete vs continuous</div>', None, ""),
  (3, "pen", '<div class="mrow"><div class="wrong">' + CROSS + '<span class="pen">' + strike('Mass 72 kg → discrete') + '</span></div></div>', "Saying mass", ""),
  (4, "pen", '<div class="mrow"><div class="right">' + TICK + '<span class="pen">Mass is measured → continuous</span></div></div>', "Mass is measured", ""),]))
SCENES.append(dict(padtop=0, beats=[
    "Here's an exam style question to finish. A café records four things about each customer. The drink they order. Their cup size: small, medium or large. The number of sugars. And how long they wait. Classify each variable.",
    "Pause the video and have a go first.",
    "Welcome back. Drink ordered. Coffee, tea, hot chocolate. Groups with no order. Nominal categorical.",
    "Cup size. Small, medium, large. Groups with a natural order. Ordinal categorical.",
    "Number of sugars. You count them: zero, one, two. Discrete numerical.",
    "Waiting time. That's measured, and it could be three minutes and forty point two seconds. Continuous numerical.",
    "If you got all four, you've got this topic. If you missed one, check cup size. Groups with an order are still categories."],
  label="Exam-style question", pause=1, els=[
  (0, "up",  '<div class="qbox"><span class="tag small">Exam-style</span><span class="qtext">A café records, for each customer: the drink ordered, the cup size (small, medium, large), the number of sugars and the waiting time. Classify each variable.</span></div>', None, ""),
  (2, "pen", '<div class="wl s">' + num(1) + kind('Drink ordered', '', 'nominal categorical') + '</div>', "Drink ordered", ""),
  (3, "pen", '<div class="wl s">' + num(2) + kind('Cup size', '', 'ordinal categorical') + '</div>', "Cup size", ""),
  (4, "pen", '<div class="wl s">' + num(3) + kind('Number of sugars', '', 'discrete numerical') + '</div>', "Number of sugars", ""),
  (5, "pen", '<div class="wl s">' + num(4) + kind('Waiting time', '', 'continuous numerical') + '</div>', "Waiting time", ""),
  (6, "up",  '<div class="res s">' + TICK + '<span class="sm">Ordered groups are still categorical</span></div>', "check cup size", ""),]))
SCENES.append(dict(padtop=170, beats=[
    "So, types of data in one go. Categorical data is groups: nominal with no order, ordinal with an order. Numerical data is counts or measurements: discrete if you count, continuous if you measure. And the investigation process is pose, collect, analyse, then interpret and communicate.",
    "Next in the playlist is sampling methods, surveys and bias. That's all about step two: collecting data you can trust.",
    "And if you want more practice questions like these, the Show Your Working study guide for your course is linked below. See you in the next one."],
  label="Summary", layout="center", els=[
  (0, "up",  '<div class="mid">Categorical → nominal · ordinal</div>', "Categorical data is groups", ""),
  (0, "up",  '<div class="mid pn">Numerical → discrete · continuous</div>', "Numerical data is counts", ""),
  (0, "up",  '<div class="sm gap">' + hl('Pose → Collect → Analyse → Interpret & communicate') + '</div>', "pose, collect", ""),
  (1, "stamp", '<div class="tag gap">Next up: Sampling methods, surveys and bias →</div>', None, ""),]))

# --- packaging -------------------------------------------------------------
YT = dict(
    title="Types of Data: Categorical vs Numerical in 1 Quick Test",
    hook="Types of data explained: categorical (nominal and ordinal) vs numerical (discrete and continuous) data, with one quick test to classify any variable. Plus the four steps of the statistical investigation process: pose a question, collect, analyse and interpret.",
    chapters=["The exam trap", "Categorical vs numerical data", "Nominal, ordinal, discrete and continuous",
              "Example 1: classifying variables", "The statistical investigation process", "Example 2: running an investigation",
              "Why postcodes are categorical", "Common mistakes that cost marks", "Exam-style question", "Summary"],
    covered=["Categorical vs numerical data, and the average test",
             "Nominal and ordinal categorical data",
             "Discrete and continuous numerical data",
             "The statistical investigation process: pose, collect, analyse, interpret",
             "Numbers that are labels (postcodes, jersey numbers) and why they're categorical"],
    assumes="the mean (average)",
    problems=[(3, "Classify: goals scored, 100 m time, hair colour, finishing place."),
              (5, "Eight students slept 7, 8, 6, 9, 7, 8, 8, 7 hours. Find the mean and interpret it."),
              (8, "A café records drink ordered, cup size, number of sugars and waiting time. Classify each variable.")],
    tags=["types of data", "categorical and numerical data", "nominal ordinal discrete continuous", "discrete and continuous data",
          "categorical data", "numerical data", "statistical investigation process", "general maths data", "univariate data", "types of variables"],
    hashtags=["maths", "statistics", "generalmaths"],
)
THUMB = dict(title_a="TYPES OF", title_b="DATA", pen="4000 · 3000 · 2000",
             head="NOT<br><span class=\"strike\">NUMERICAL<b></b></span>",
             stamp_big="4", stamp_small="types")
SHORTS = [dict(title="Postcodes are numbers. So why aren't they numerical?", scenes=[0, 6],
               caption_hook="Postcodes are numerical data? Wrong.")]
