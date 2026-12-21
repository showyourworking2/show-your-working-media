"""Reducing-balance depreciation (FIN10)."""
from lib import plot, table, TICK, CROSS, hl, strike, frac, num

ID = "FIN10"
TITLE = "Reducing-balance depreciation"
FOOTER = "Financial maths"

V = 'V<sub>n</sub>'
V0 = 'V<sub>0</sub>'
GHOST = '<span class="num ghost"></span>'
RB = [60000 * 0.8 ** k for k in range(7)]          # reducing-balance, 20%
FR = [60000 - 9000 * k for k in range(7)]          # flat rate, 15% of cost

SCENES = []
SCENES.append(dict(padtop=130, beats=[
    "A car costs forty thousand dollars. It loses twenty percent of its value every year. What's it worth after five years?",
    "Twenty percent, times five years, is one hundred percent. So it's worth nothing? No way! It's still worth more than thirteen thousand dollars.",
    "This is called reducing-balance, or declining-balance, depreciation, and it takes one line on your calculator."],
  label="The hook", layout="center", els=[
  (0, "up",  '<div class="mono">Loses 20% of its value every year</div>', None, ""),
  (0, "pen", '<div class="pen huge">$40 000 car</div>', "forty thousand dollars", ""),
  (0, "up",  '<div class="mid">Worth after 5 years?</div>', "worth after five years", ""),
  (1, "pen", '<div class="pen mr">' + strike('5 × 20% = 100%, so $0') + '</div>', "one hundred percent", ""),
  (2, "up",  '<div class="big gap">' + hl('reducing-balance') + '</div>', "called reducing-balance", ""),]))

SCENES.append(dict(padtop=60, beats=[
    "Here's the key idea. The twenty percent is taken from what the car is worth at the start of that year. Not from the original price.",
    "In year one it loses twenty percent of forty thousand. That's eight thousand. So it's worth thirty two thousand.",
    "In year two it loses twenty percent of thirty two thousand. That's only six thousand four hundred. Now it's worth twenty five thousand six hundred.",
    "In year three it loses five thousand, one hundred and twenty. The loss gets smaller every year, because the value it comes from is smaller.",
    "There's a quicker way to see it. Lose twenty percent, and you keep eighty percent. So every year you just multiply by zero point eight. That's a geometric sequence, going down."],
  label="The idea: a percentage of what's left", els=[
  (0, "up",  '<div class="mono">20% of the value at the start of that year</div>', "twenty percent is taken", ""),
  (1, "up",  table([["year", "loses", "book value"], ["1", "$8000", "$32 000"]]), "That's eight thousand", ""),
  (2, "up",  table([["2", "$6400", "$25 600"]], head=False), "six thousand four hundred", ""),
  (3, "up",  table([["3", "$5120", "$20 480"]], head=False), "five thousand, one hundred", ""),
  (4, "pen", '<div class="wl"><span class="pen">lose 20% → keep 80% → ' + hl('× 0.8') + '</span></div>', "Lose twenty percent", ""),]))

SCENES.append(dict(padtop=70, beats=[
    "So here's the formula. The value after n years is the starting value, times one minus r, to the power of n. r is the yearly rate as a decimal. Your course might use S for the value. It's the same formula.",
    "Back to the car. The starting value is forty thousand, r is zero point two, and n is five.",
    "One minus zero point two is zero point eight. So it's forty thousand, times zero point eight to the power of five.",
    "That's thirteen thousand, one hundred and seven dollars, and twenty cents. That's called the book value. Not zero!",
    "How much value did it lose altogether? Forty thousand, take away thirteen thousand, one hundred and seven dollars twenty. That's twenty six thousand, eight hundred and ninety two dollars, and eighty cents."],
  label="The formula, and the hook", els=[
  (0, "pen", '<div class="pen huge">' + V + ' = ' + V0 + '(1 − r)<sup>n</sup></div>', "The value after n years", ""),
  (1, "pen", '<div class="wl">' + num(1) + '<span class="pen">' + V0 + ' = 40 000, &nbsp;r = 0.2, &nbsp;n = 5</span></div>', "The starting value", ""),
  (2, "pen", '<div class="wl">' + num(2) + '<span class="pen">V<sub>5</sub> = 40 000 × 0.8<sup>5</sup></span></div>', "forty thousand, times", ""),
  (3, "stamp", '<div class="answer">' + hl('$13 107.20') + '</div>', "thirteen thousand", ""),
  (4, "pen", '<div class="wl s"><span class="pen">total lost: 40 000 − 13 107.20 = $26 892.80</span></div>', "Forty thousand, take away", ""),]))

SCENES.append(dict(padtop=80, beats=[
    "Next one. A laptop costs two thousand four hundred dollars, and depreciates at thirty five percent a year, reducing-balance. How much does it lose during the third year?",
    "Careful. That's not the value after three years. You want the drop during year three. So find the value after two years, and after three years, then subtract.",
    "Lose thirty five percent, keep sixty five percent. After two years, it's two thousand four hundred, times zero point six five squared. One thousand and fourteen dollars.",
    "After three years, use the power of three. Six hundred and fifty nine dollars, and ten cents.",
    "Subtract. It loses three hundred and fifty four dollars, and ninety cents, in year three.",
    "Quick check. Thirty five percent of one thousand and fourteen is three hundred and fifty four dollars ninety. It works!"],
  label="Example 1: the loss in one year", els=[
  (0, "up",  '<div class="mono">Example 1 · $2400 laptop · 35% a year</div>', None, ""),
  (1, "pen", '<div class="wl">' + num(1) + '<span class="pen">loss in year 3 = V<sub>2</sub> − V<sub>3</sub></span></div>', "So find the value", ""),
  (2, "pen", '<div class="wl">' + num(2) + '<span class="pen">V<sub>2</sub> = 2400 × 0.65<sup>2</sup> = $1014</span></div>', "After two years", ""),
  (3, "pen", '<div class="wl">' + num(3) + '<span class="pen">V<sub>3</sub> = 2400 × 0.65<sup>3</sup> = $659.10</span></div>', "After three years", ""),
  (4, "pen", '<div class="wl">' + num(4) + '<span class="pen">1014 − 659.10 = ' + hl('$354.90') + '</span></div>', "Subtract", ""),
  (5, "up",  '<div class="res">' + TICK + '<span class="sm">35% of $1014 = $354.90</span></div>', "Thirty five percent of one thousand", ""),]))

SCENES.append(dict(padtop=70, beats=[
    "How does that compare with flat rate, also called straight-line depreciation? Take a sixty thousand dollar van.",
    "Flat rate takes the same amount every year, a percentage of the original cost. Fifteen percent of sixty thousand is nine thousand a year. The graph is a straight line.",
    "Reducing-balance at twenty percent takes twelve thousand in the first year, then a smaller amount every year after that. The graph is a curve that flattens out.",
    "Early on, reducing-balance is lower. After three years, it's thirty thousand, seven hundred and twenty dollars, against thirty three thousand for flat rate.",
    "But after four years, they've swapped. Twenty four thousand, five hundred and seventy six, against twenty four thousand.",
    "Flat rate hits zero before the end of year seven. Reducing-balance never quite gets there."],
  label="Flat rate vs reducing-balance", right=plot("g4", 640, 560, (0, 7), (0, 65), points=[(k, v / 1000) for k, v in enumerate(RB)], out_pts=[(k, v / 1000) for k, v in enumerate(FR)],
      lines=[(lambda x: 60 - 9 * x, "blue", 0, 20 / 3), (lambda x: 60 * 0.8 ** x, "maroon", 0, 6)], xt=(1, 2, 3, 4, 5, 6), yt=(20, 40, 60), xlab="years", ylab="value ($000)"), right_beat=1, right_at="The graph is a straight line", els=[
  (0, "up",  '<div class="mono">$60 000 van · two methods</div>', None, ""),
  (1, "pen", '<div class="wl s"><span class="pen pn">flat 15%: − $9000 a year</span></div>', "nine thousand a year", ""),
  (2, "pen", '<div class="wl s"><span class="pen mr">reducing 20%: × 0.8 a year</span></div>', None, ""),
  (3, "up",  table([["after", "flat", "reducing"], ["3 years", "$33 000", "$30 720"]]), "After three years", ""),
  (4, "up",  table([["4 years", "$24 000", "$24 576"]], head=False), "Twenty four thousand, five", ""),
  (5, "up",  '<div class="sm">Flat rate hits $0. Reducing-balance ' + hl('never does') + '.</div>', "Reducing-balance never", ""),]))

SCENES.append(dict(padtop=90, beats=[
    "Some courses add a third method. Unit cost depreciation. This one ignores time, and counts how much you use the thing.",
    "Same sixty thousand dollar van. Say it loses twenty five cents for every kilometre it drives.",
    "If it drives thirty two thousand kilometres in a year, that's thirty two thousand, times zero point two five. Eight thousand dollars lost.",
    "So after one year, it's worth fifty two thousand dollars. Drive less next year, and it loses less.",
    "So here's how to tell them apart. Percentage of the original cost? Flat rate. Percentage of the current value? Reducing-balance. So much per kilometre, per hour or per page? Unit cost."],
  label="Unit cost: pay by use", els=[
  (0, "up",  '<div class="mono">Unit cost · $60 000 van · $0.25 per km</div>', None, ""),
  (2, "pen", '<div class="wl">' + num(1) + '<span class="pen">32 000 × $0.25 = $8000 lost</span></div>', "thirty two thousand, times", ""),
  (3, "pen", '<div class="wl">' + num(2) + '<span class="pen">60 000 − 8000 = ' + hl('$52 000') + '</span></div>', "worth fifty two", ""),
  (4, "up",  '<div class="srow gap"><span class="eq pn">flat rate</span><span class="sm">% of the original cost</span></div>', "Percentage of the original", ""),
  (4, "up",  '<div class="srow"><span class="eq mr">reducing</span><span class="sm">% of the current value</span></div>', "Percentage of the current", ""),
  (4, "up",  '<div class="srow"><span class="eq">unit cost</span><span class="sm">$ per km, hour or page</span></div>', "So much per kilometre", ""),]))

SCENES.append(dict(padtop=120, beats=[
    "Now, the mistakes that cost marks.",
    "Mistake one. Putting the rate itself to the power. Forty thousand, times zero point two to the power of five.",
    "That says the car is worth twelve dollars eighty. Always use one minus the rate. What you keep, not what you lose.",
    "Mistake two. The question asks for the total depreciation, and you give the value.",
    "The formula gives what it's still worth. For the depreciation, subtract that from the original cost. Read the last line of the question twice."],
  label="Mistakes that cost marks", layout="mistakes", els=[
  (0, "up",  '<div class="mid mr">Mistakes that cost marks</div>', None, ""),
  (1, "up",  '<div class="mono gap">Mistake 1 · what you keep</div>', None, ""),
  (1, "pen", '<div class="mrow"><div class="wrong">' + CROSS + '<span class="pen">' + strike('40 000 × 0.2<sup>5</sup> = $12.80') + '</span></div></div>', "Forty thousand, times", ""),
  (2, "pen", '<div class="mrow"><div class="right">' + TICK + '<span class="pen">40 000 × 0.8<sup>5</sup> = $13 107.20</span></div></div>', "Always use one minus", ""),
  (3, "up",  '<div class="mono gap">Mistake 2 · value or depreciation?</div>', None, ""),
  (3, "pen", '<div class="mrow"><div class="wrong">' + CROSS + '<span class="pen">' + strike('depreciation = ' + V) + '</span></div></div>', "and you give the value", ""),
  (4, "pen", '<div class="mrow"><div class="right">' + TICK + '<span class="pen">depreciation = ' + V0 + ' − ' + V + '</span></div></div>', "subtract that", ""),]))

SCENES.append(dict(padtop=30, beats=[
    "Here's an exam style question to finish. A machine costs fifty thousand dollars. With reducing-balance depreciation, it's worth thirty six thousand, four hundred and fifty dollars after three years. Part a, find the yearly rate. Part b, after how many whole years is it first worth less than half its cost?",
    "Pause the video and have a go first.",
    "Welcome back. Part a. Put in what you know. Fifty thousand, times one minus r, cubed, equals thirty six thousand, four hundred and fifty.",
    "Divide by fifty thousand. One minus r, cubed, is zero point seven two nine.",
    "Take the cube root. One minus r is zero point nine. So r is zero point one. That's ten percent a year.",
    "Part b. Half the cost is twenty five thousand. Try whole years. After six years, it's about twenty six thousand, five hundred and seventy two dollars. Still too high.",
    "After seven years, it's about twenty three thousand, nine hundred and fifteen dollars. That's under. So the answer is seven years. Done!"],
  label="Exam-style question", pause=1, els=[
  (0, "up",  '<div class="qbox"><span class="tag small">Exam-style</span><span class="qtext">A $50 000 machine is worth $36 450 after 3 years of reducing-balance depreciation. (a) Find the yearly rate. (b) After how many whole years is it first worth less than half its cost?</span></div>', None, ""),
  (2, "pen", '<div class="wl s">' + num("a") + '<span class="pen">50 000(1 − r)<sup>3</sup> = 36 450</span></div>', "Fifty thousand, times", ""),
  (3, "pen", '<div class="wl s">' + GHOST + '<span class="pen">(1 − r)<sup>3</sup> = 0.729</span></div>', "One minus r, cubed", ""),
  (4, "pen", '<div class="wl s">' + GHOST + '<span class="pen">1 − r = 0.9 ⇒ r = 0.1 ⇒ ' + hl('10% a year') + '</span></div>', "One minus r is", ""),
  (5, "pen", '<div class="wl s">' + num("b") + '<span class="pen">V<sub>6</sub> = 50 000 × 0.9<sup>6</sup> ≈ $26 572</span></div>', "After six years", ""),
  (6, "pen", '<div class="wl s">' + GHOST + '<span class="pen">V<sub>7</sub> = 50 000 × 0.9<sup>7</sup> ≈ $23 915 ⇒ ' + hl('7 years') + '</span></div>', "After seven years", ""),]))

SCENES.append(dict(padtop=140, beats=[
    "So, reducing-balance means a percentage of what's left. Multiply by one minus the rate, once for every year. That gives the book value. Subtract it from the cost to get the total depreciation.",
    "Next in this topic is recurrence relations for interest and depreciation, where you build the same thing one year at a time.",
    "And if you want more practice questions like these, the Show Your Working study guide for your course is linked below. See you in the next one."],
  label="Summary", layout="center", els=[
  (0, "up",  '<div class="big">' + hl(V + ' = ' + V0 + '(1 − r)<sup>n</sup>') + '</div>', None, ""),
  (0, "up",  '<div class="srow gap"><span class="eq">1 − r</span><span class="sm">what you keep each year</span></div>', "one minus the rate", ""),
  (0, "up",  '<div class="srow"><span class="eq pn">' + V + '</span><span class="sm">book value after n years</span></div>', "the book value", ""),
  (0, "up",  '<div class="srow"><span class="eq mr">' + V0 + ' − ' + V + '</span><span class="sm">total depreciation</span></div>', "Subtract it", ""),
  (1, "stamp", '<div class="tag gap">Next up: Recurrence relations for interest and depreciation →</div>', None, ""),]))

# --- packaging -------------------------------------------------------------
YT = dict(
    title="Reducing-Balance Depreciation: Why 5 × 20% Isn't 100%",
    hook="How to calculate reducing-balance depreciation (declining balance) with the formula value = cost × (1 − r)ⁿ. Find the book value, the depreciation in one year and the rate, and compare it with flat-rate and unit-cost depreciation.",
    chapters=["A $40 000 car losing 20% a year", "A percentage of what's left", "The formula, and the car's value",
              "Example 1: the loss in one year", "Flat rate vs reducing-balance", "Unit cost depreciation",
              "Common mistakes that cost marks", "Exam-style question: find the rate", "Summary"],
    covered=["Why reducing-balance losses get smaller every year",
             "The declining-balance formula and book value",
             "Depreciation during one particular year, and total depreciation",
             "Flat-rate, reducing-balance and unit-cost depreciation compared",
             "Finding the rate and the number of years"],
    assumes="percentages and powers",
    problems=[(2, "A $40 000 car loses 20% of its value each year. What is it worth after 5 years?"),
              (3, "A $2400 laptop depreciates at 35% a year, reducing-balance. How much does it lose in the third year?"),
              (5, "A $60 000 van loses $0.25 per km. What is it worth after a year of 32 000 km?"),
              (7, "A $50 000 machine is worth $36 450 after 3 years. Find the yearly rate, and when it is first worth less than half its cost.")],
    tags=["reducing balance depreciation", "declining balance depreciation", "depreciation formula", "book value", "salvage value",
          "flat rate depreciation", "unit cost depreciation", "depreciation maths", "general maths"],
    hashtags=["maths", "depreciation", "financialmaths"],
)
THUMB = dict(title_a="REDUCING", title_b="BALANCE", pen="−20% a year × 5",
             head="WORTH<br><span class=\"strike\">$0?<b></b></span>",
             stamp_big="× 0.8", stamp_small="every year")
SHORTS = [dict(title="Losing 20% a year for 5 years isn't losing 100%", scenes=[0, 2],
               caption_hook="20% a year for 5 years. Worth $0? Nope.")]
