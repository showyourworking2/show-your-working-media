"""Two-way tables and association between categorical variables (STA08)."""
from lib import table, TICK, CROSS, hl, strike, frac, num

ID = "STA08"
TITLE = "Two-way tables and association"
FOOTER = "Statistics"

SCENES = []
SCENES.append(dict(padtop=130, beats=[
    "A survey asked households if they own a dog. In the city, thirty six said yes. In the country, only twenty seven said yes. So are city households more likely to own a dog?",
    "Thirty six beats twenty seven, so most people say yes. And they're wrong. It's actually the other way around.",
    "By the end of this video you'll turn a two way table into percentages, spot an association, and write the conclusion properly."],
  label="The hook", layout="center", els=[
  (0, "up",  '<div class="mono">Two-way tables · quick question</div>', None, ""),
  (0, "pen", '<div class="pen huge">City 36 &nbsp;·&nbsp; Country 27</div>', "In the city", ""),
  (0, "up",  '<div class="mid">Who\'s more likely to own a dog?</div>', "So are city households", ""),
  (1, "stamp", '<div class="tag">Not the city.</div>', "And they're wrong", ""),
  (2, "up",  '<div class="big gap">' + hl('counts → percentages') + '</div>', "into percentages", ""),]))

SCENES.append(dict(padtop=70, beats=[
    "Here's the full table. It shows two categorical variables, where the household is, and whether it owns a dog.",
    "First, decide which variable might explain the other. Living in the city or the country could affect whether you own a dog. So location is the explanatory variable, and dog ownership is the response.",
    "I've put the explanatory variable across the top, so each group is a column.",
    "Now look at the totals. Ninety city households were asked, but only forty five in the country. The groups are different sizes, so comparing counts isn't fair.",
    "That's why we use percentages. Work them out inside each explanatory group, so each group adds to one hundred percent. Then compare across the groups. If the explanatory variable is down the side instead, use row percentages."],
  label="The idea: compare percentages", right=table([["", "City", "Country"], ["Dog", "36", "27"], ["No dog", "54", "18"], ["Total", "90", "45"]]), right_beat=0, right_at="Here's the full table", els=[
  (0, "up",  '<div class="mono">Two categorical variables</div>', "two categorical", ""),
  (1, "pen", '<div class="wl"><span class="pen">explanatory: location</span></div>', "location is the explanatory", ""),
  (1, "pen", '<div class="wl"><span class="pen">response: owns a dog?</span></div>', "dog ownership is the response", ""),
  (3, "up",  '<div class="sm mr gap">90 vs 45: counts aren\'t a fair comparison</div>', "The groups are different sizes", ""),
  (4, "up",  '<div class="sm">Each explanatory group adds to ' + hl('100%') + '</div>', "Work them out inside", ""),
  (4, "up",  '<div class="sm">Then compare across the groups</div>', "Then compare", ""),]))

SCENES.append(dict(padtop=70, beats=[
    "Example one. Two hundred students were surveyed. One hundred and twenty are juniors, and seventy eight of those juniors play sport. Altogether, one hundred and eighteen students play sport. Complete the table.",
    "Use the totals. Two hundred minus one hundred and twenty is eighty seniors. One hundred and eighteen minus seventy eight is forty seniors who play sport.",
    "For the no sport row, juniors are one hundred and twenty minus seventy eight, which is forty two. Seniors are eighty minus forty, which is forty.",
    "Year group is the explanatory variable, so take percentages down each column. Seventy eight out of one hundred and twenty is sixty five percent. Forty out of eighty is fifty percent.",
    "Sixty five percent and fifty percent are clearly different, so there is an association between year group and playing sport."],
  label="Example 1", right=table([["", "Junior", "Senior", "Total"], ["Sport", "78", "40", "118"], ["No sport", "42", "40", "82"], ["Total", "120", "80", "200"]]), right_beat=2, right_at="For the no sport row", els=[
  (0, "up",  '<div class="mono">Example 1 · complete it, then compare</div>', None, ""),
  (0, "up",  '<div class="sm">200 students: 120 juniors, 78 of them play sport.<br>118 play sport altogether.</div>', "One hundred and twenty are", ""),
  (1, "pen", '<div class="wl">' + num(1) + '<span class="pen">seniors: 200 − 120 = 80</span></div>', "Two hundred minus", ""),
  (1, "pen", '<div class="wl">' + num(2) + '<span class="pen">senior sport: 118 − 78 = 40</span></div>', "One hundred and eighteen minus", ""),
  (2, "pen", '<div class="wl">' + num(3) + '<span class="pen">no sport: 42 and 40</span></div>', "juniors are one hundred", ""),
  (3, "pen", '<div class="wl">' + num(4) + '<span class="pen">' + frac('78', '120') + ' = ' + hl('65%') + ' &nbsp; ' + frac('40', '80') + ' = ' + hl('50%') + '</span></div>', "Seventy eight out of", ""),
  (4, "up",  '<div class="res">' + TICK + '<span class="sm">65% vs 50% → <b>association</b></span></div>', "are clearly different", ""),]))

SCENES.append(dict(padtop=80, beats=[
    "Example two. Is being left handed associated with eye colour? Here are one hundred people with brown eyes, and forty eight with blue eyes.",
    "Twelve out of one hundred brown eyed people are left handed. That's twelve percent.",
    "Six out of forty eight blue eyed people are left handed. That's twelve point five percent.",
    "Those are almost the same. Knowing someone's eye colour tells you almost nothing about which hand they use. So there's no evidence of an association.",
    "There's no single magic cut-off. Survey percentages always wobble a little, so a tiny gap isn't enough. Look for a clear difference, and quote the numbers."],
  label="Example 2", right=table([["", "Brown", "Blue"], ["Left", "12", "6"], ["Right", "88", "42"], ["Total", "100", "48"]]), right_beat=0, right_at="Here are one hundred", els=[
  (0, "up",  '<div class="mono">Example 2 · hand and eye colour</div>', None, ""),
  (1, "pen", '<div class="wl">' + num(1) + '<span class="pen">brown: ' + frac('12', '100') + ' = ' + hl('12%') + '</span></div>', "Twelve out of", ""),
  (2, "pen", '<div class="wl">' + num(2) + '<span class="pen">blue: ' + frac('6', '48') + ' = ' + hl('12.5%') + '</span></div>', "Six out of", ""),
  (3, "up",  '<div class="res"><span class="sm">Nearly equal → <b>no evidence of association</b></span></div>', "almost the same", ""),
  (4, "up",  '<div class="sm">No magic cut-off: look for a clear gap</div>', "There's no single", ""),]))

SCENES.append(dict(padtop=80, beats=[
    "Example three has three categories. How do people travel to work, in inner suburbs and in outer suburbs? This table already has percentages, and each column adds to one hundred.",
    "To write the conclusion, you need three things. Say there is an association, name both variables, and back it up with percentages.",
    "Pick one category and compare it. Cars. Thirty five percent of inner suburb workers drive, compared with seventy percent in the outer suburbs.",
    "So here's the full answer. There is an association between suburb type and travel method. The percentage who drive is higher in outer suburbs, seventy percent, than in inner suburbs, thirty five percent.",
    "You could use the bus as well. Forty percent of inner suburb workers catch it, but only twenty percent of outer suburb workers."],
  label="Example 3", right=table([["%", "Inner", "Outer"], ["Car", "35", "70"], ["Bus", "40", "20"], ["Walk", "25", "10"], ["Total", "100", "100"]]), right_beat=0, right_at="This table already", els=[
  (0, "up",  '<div class="mono">Example 3 · writing the conclusion</div>', None, ""),
  (1, "pen", '<div class="wl">' + num(1) + '<span class="pen">there is an association</span></div>', "Say there is", ""),
  (1, "pen", '<div class="wl">' + num(2) + '<span class="pen">name both variables</span></div>', "name both", ""),
  (1, "pen", '<div class="wl">' + num(3) + '<span class="pen">quote percentages</span></div>', "back it up", ""),
  (3, "up",  '<div class="res"><span class="sm">There is an association between suburb type and travel method: 70% of outer suburb workers drive, compared with 35% of inner suburb workers.</span></div>', "There is an association between", ""),]))

SCENES.append(dict(padtop=80, beats=[
    "Back to the dogs. Thirty six city households, twenty seven country households. Turn each one into a percentage of its own group.",
    "City. Thirty six out of ninety is forty percent.",
    "Country. Twenty seven out of forty five is sixty percent.",
    "So it's the country households that are more likely to own a dog. Sixty percent compared with forty percent. The city only looked bigger because twice as many city households were asked."],
  label="Back to the hook", right=table([["", "City", "Country"], ["Dog", "36", "27"], ["No dog", "54", "18"], ["Total", "90", "45"]]), right_beat=0, right_at="Turn each one", els=[
  (0, "up",  '<div class="mono">Back to the hook · dog owners</div>', None, ""),
  (1, "pen", '<div class="wl">' + num(1) + '<span class="pen">city: ' + frac('36', '90') + ' = ' + hl('40%') + '</span></div>', "Thirty six out of", ""),
  (2, "pen", '<div class="wl">' + num(2) + '<span class="pen">country: ' + frac('27', '45') + ' = ' + hl('60%') + '</span></div>', "Twenty seven out of", ""),
  (3, "stamp", '<div class="answer">Country wins.</div>', "So it's the country", ""),]))

SCENES.append(dict(padtop=120, beats=[
    "Now, the mistakes that cost marks.",
    "Mistake one. Backing up your answer with counts. Students write, thirty six is more than twenty seven, so city households are more likely to own a dog.",
    "Counts depend on how many people were asked. Use the percentages. Forty percent compared with sixty percent.",
    "Mistake two. Using the wrong total. There are sixty three dog owners altogether, so students write thirty six over sixty three, and say about fifty seven percent of city households own a dog.",
    "That's the percentage of dog owners who live in the city, which is a different question. For city households, divide by the city total. Thirty six over ninety is forty percent."],
  label="Mistakes that cost marks", layout="mistakes", els=[
  (0, "up",  '<div class="mid mr">Mistakes that cost marks</div>', None, ""),
  (1, "up",  '<div class="mono gap">Mistake 1 · comparing counts</div>', None, ""),
  (1, "pen", '<div class="mrow"><div class="wrong">' + CROSS + '<span class="pen">' + strike('36 &gt; 27, so city is more likely') + '</span></div></div>', "thirty six is more", ""),
  (2, "pen", '<div class="mrow"><div class="right">' + TICK + '<span class="pen">40% vs 60%, so country is more likely</span></div></div>', "Forty percent compared", ""),
  (3, "up",  '<div class="mono gap">Mistake 2 · % of city households with a dog</div>', None, ""),
  (3, "pen", '<div class="mrow"><div class="wrong">' + CROSS + '<span class="pen">' + strike('36 ÷ 63 ≈ 57%') + '</span></div></div>', "thirty six over sixty three", ""),
  (4, "pen", '<div class="mrow"><div class="right">' + TICK + '<span class="pen">36 ÷ 90 = 40%</span></div></div>', "Thirty six over ninety", ""),]))

SCENES.append(dict(padtop=40, beats=[
    "Here's an exam style question to finish. A gym recorded when its members train, and whether they renewed their membership. Name the explanatory variable. Then decide if there's an association, and support your answer with percentages.",
    "Pause the video and have a go first.",
    "Welcome back. Training time might explain whether someone renews. So the explanatory variable is training time.",
    "Morning members. Forty five out of sixty renewed. That's seventy five percent.",
    "Evening members. Fifty four out of ninety renewed. That's sixty percent.",
    "So yes, there is an association between training time and renewing. Seventy five percent of morning members renewed, compared with sixty percent of evening members.",
    "One warning. An association doesn't prove a cause. This doesn't show that switching to mornings would make someone renew."],
  label="Exam-style question", right=table([["", "Morning", "Evening"], ["Renewed", "45", "54"], ["Did not", "15", "36"], ["Total", "60", "90"]]), right_beat=0, right_at="A gym recorded", pause=1, els=[
  (0, "up",  '<div class="qbox"><span class="tag small">Exam-style</span><span class="qtext">Name the explanatory variable. Is there an association between training time and renewing? Support your answer with percentages.</span></div>', None, ""),
  (2, "pen", '<div class="wl s">' + num(1) + '<span class="pen">explanatory: training time</span></div>', "So the explanatory", ""),
  (3, "pen", '<div class="wl s">' + num(2) + '<span class="pen">morning: 45 ÷ 60 = ' + hl('75%') + '</span></div>', "Forty five out of", ""),
  (4, "pen", '<div class="wl s">' + num(3) + '<span class="pen">evening: 54 ÷ 90 = ' + hl('60%') + '</span></div>', "Fifty four out of", ""),
  (5, "up",  '<div class="res s">' + TICK + '<span class="sm">Association: 75% of morning members renewed, compared with 60% of evening members</span></div>', "there is an association", ""),
  (6, "up",  '<div class="sm mr">Association is not proof of a cause</div>', "An association doesn't", ""),]))

SCENES.append(dict(padtop=170, beats=[
    "Here's two way tables in one line. Turn counts into percentages inside each explanatory group, compare across the groups, and quote the numbers. A clear difference means an association. Nearly equal means no evidence of an association.",
    "Next in the playlist is scatterplots, where both variables are numbers instead of categories.",
    "And if you want more practice questions like these, the Show Your Working study guide for your course is linked below. See you in the next one."],
  label="Summary", layout="center", els=[
  (0, "up",  '<div class="big">' + hl('compare percentages') + '</div>', None, ""),
  (0, "up",  '<div class="srow"><span class="eq">different</span><span class="sm">there is an association</span></div>', "A clear difference", ""),
  (0, "up",  '<div class="srow"><span class="eq pn">nearly equal</span><span class="sm">no evidence of an association</span></div>', "Nearly equal", ""),
  (1, "stamp", '<div class="tag gap">Next up: Scatterplots and describing association →</div>', None, ""),]))

# --- packaging -------------------------------------------------------------
YT = dict(
    title="Two-Way Tables: Why 27 Beats 36 (Association Explained)",
    hook="How to use a two-way table to decide if there's an association between two categorical variables: explanatory and response variables, column percentages, and how to write the conclusion. Worked examples and an exam-style question.",
    chapters=["Who's more likely to own a dog?", "The idea: compare percentages, not counts", "Example 1: completing a two-way table",
              "Example 2: when there's no association", "Example 3: writing the conclusion", "Back to the hook: dog owners",
              "Common mistakes that cost marks", "Exam-style question: gym members", "Summary"],
    covered=["Completing a two-way (frequency) table",
             "Choosing the explanatory and response variables",
             "Calculating row or column percentages",
             "Deciding whether there is an association",
             "Writing a conclusion that quotes percentages"],
    assumes="percentages of a total",
    problems=[(0, "36 of 90 city households and 27 of 45 country households own a dog. Which are more likely to own a dog?"),
              (2, "200 students: 120 juniors, 78 of whom play sport, and 118 play sport altogether. Complete the table and compare."),
              (3, "12 of 100 brown-eyed people and 6 of 48 blue-eyed people are left-handed. Is there an association?"),
              (7, "45 of 60 morning members and 54 of 90 evening members renewed. Is there an association?")],
    tags=["two way tables", "two-way frequency table", "association categorical variables", "column percentages", "row percentages",
          "explanatory and response variables", "categorical data", "bivariate data", "general maths statistics", "statistics"],
    hashtags=["maths", "statistics", "twowaytables"],
)
THUMB = dict(title_a="TWO-WAY", title_b="TABLES", pen="36 of 90 or 27 of 45",
             head="<span class=\"strike\">36<b></b></span> <span class=\"hlwrap\">27 WINS<b></b></span>",
             stamp_big="60%", stamp_small="not 40%")
SHORTS = [dict(title="36 dog owners vs 27: why the 27 wins", scenes=[0, 5],
               caption_hook="36 beats 27, right? Wrong.")]
