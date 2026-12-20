"""Simple interest and straight-line depreciation (FIN08)."""
from lib import graph, TICK, CROSS, hl, strike, frac, num, table

ID = "FIN08"
TITLE = "Simple interest and straight-line depreciation"
FOOTER = "Financial maths"

SCENES = []
SCENES.append(dict(padtop=130, beats=[
    "You invest five thousand dollars at four percent per year, simple interest. How many years until it's worth ten thousand dollars?",
    "Four percent sounds small, so it'll take a while. But you can find exactly how long in one line.",
    "By the end of this video you'll use I equals P r n for interest, the same idea for straight line depreciation, and see why both make a straight line graph."],
  label="The hook", layout="center", els=[
  (0, "up",  '<div class="mono">Exam favourite · doubling time</div>', None, ""),
  (0, "pen", '<div class="pen huge">$5000 at 4% p.a. → $10 000?</div>', "five thousand dollars", ""),
  (1, "stamp", '<div class="tag">One line.</div>', "in one line", ""),
  (2, "up",  '<div class="big gap">' + hl('I = P r n') + '</div>', "I equals P r n", ""),]))

SCENES.append(dict(padtop=90, beats=[
    "Simple interest is paid on the original amount only, called the principal, P.",
    "The interest is I equals P r n. P is the principal, r is the interest rate per year as a decimal, and n is the number of years.",
    "The total value is the principal plus the interest. A equals P plus I.",
    "Because the interest is the same every year, the value goes up by the same amount each year. That's linear growth, an arithmetic sequence, and its graph is a straight line."],
  label="Simple interest", right=graph("g1", 560, 480, (0, 6), (0, 8), [(lambda n: 5 + 0.2*n, "ink")], points=[(0, 5), (1, 5.2), (2, 5.4), (3, 5.6), (4, 5.8), (5, 6)], axis="n"), right_beat=3, right_at="same amount each year", els=[
  (0, "up",  '<div class="mono">Simple interest · graph in $ thousands</div>', None, ""),
  (1, "pen", '<div class="wl">' + num(1) + '<span class="pen">' + hl('I = Prn') + '</span></div>', "I equals P r n", ""),
  (1, "up",  '<div class="sm">r = rate per year as a decimal · n = years</div>', "as a decimal", ""),
  (2, "pen", '<div class="wl">' + num(2) + '<span class="pen">A = P + I</span></div>', "A equals P plus I", ""),
  (3, "pen", '<div class="wl">' + num(3) + '<span class="pen">same interest each year → straight line</span></div>', "straight line", ""),]))

SCENES.append(dict(padtop=90, beats=[
    "Straight line depreciation is the same idea, going down. Something like a car or a laptop loses the same amount of value every year.",
    "If it's bought for V nought and loses D dollars each year, its value after n years is V equals V nought minus D n.",
    "D is sometimes given as a percentage of the purchase price. That percentage is always of the original price, not the current value.",
    "As a recurrence, the next value is the last value minus D. So this is an arithmetic sequence too, and its graph is a straight line going down."],
  label="Straight-line depreciation", els=[
  (0, "up",  '<div class="mono">Straight-line (flat rate) depreciation</div>', None, ""),
  (1, "pen", '<div class="wl">' + num(1) + '<span class="pen">' + hl('V = V₀ − Dn') + '</span></div>', "V equals V nought minus D n", ""),
  (2, "pen", '<div class="wl">' + num(2) + '<span class="pen">D as a % → % of the purchase price</span></div>', "percentage of the purchase price", ""),
  (3, "pen", '<div class="wl">' + num(3) + '<span class="pen">V<sub>n+1</sub> = V<sub>n</sub> − D</span></div>', "the last value minus D", ""),]))

SCENES.append(dict(padtop=60, beats=[
    "Example one. Eight thousand dollars is invested at three point five percent per year simple interest for thirty months. Find the interest and the final value.",
    "n has to be in years. Thirty months is thirty over twelve, which is two point five years.",
    "I equals eight thousand, times nought point nought three five, times two point five. That's seven hundred dollars.",
    "So the final value is eight thousand seven hundred dollars."],
  label="Example 1", els=[
  (0, "up",  '<div class="mono">Example 1 · interest over months</div>', None, ""),
  (0, "pen", '<div class="pen huge">$8000, 3.5% p.a., 30 months</div>', "Eight thousand dollars", ""),
  (1, "pen", '<div class="wl">' + num(1) + '<span class="pen">n = 30 ÷ 12 = 2.5 years</span></div>', "two point five years", ""),
  (2, "pen", '<div class="wl">' + num(2) + '<span class="pen">I = 8000 × 0.035 × 2.5 = $700</span></div>', "seven hundred dollars", ""),
  (3, "up",  '<div class="res">' + TICK + '<span class="sm"><b>A = $8700</b></span></div>', "eight thousand seven hundred dollars", ""),]))

SCENES.append(dict(padtop=60, beats=[
    "Example two. Two thousand four hundred dollars earns three hundred and seventy eight dollars of simple interest in three and a half years. Find the interest rate.",
    "Substitute into I equals P r n. Three seventy eight equals two thousand four hundred, times r, times three point five.",
    "Two thousand four hundred times three point five is eight thousand four hundred. So r equals three seventy eight over eight thousand four hundred, which is nought point nought four five.",
    "As a percentage, that's four point five percent per year."],
  label="Example 2", els=[
  (0, "up",  '<div class="mono">Example 2 · finding the rate</div>', None, ""),
  (0, "pen", '<div class="pen huge">$2400 earns $378 in 3.5 years</div>', "three hundred and seventy eight dollars", ""),
  (1, "pen", '<div class="wl">' + num(1) + '<span class="pen">378 = 2400 × r × 3.5</span></div>', "Three seventy eight equals", ""),
  (2, "pen", '<div class="wl">' + num(2) + '<span class="pen">r = 378 ÷ 8400 = 0.045</span></div>', "nought point nought four five", ""),
  (3, "up",  '<div class="res">' + TICK + '<span class="sm"><b>r = 4.5% p.a.</b></span></div>', "four point five percent", ""),]))

SCENES.append(dict(padtop=40, beats=[
    "Example three. A ute is bought for thirty six thousand dollars. It depreciates by twelve percent of its purchase price each year. Find its value after five years, and when it first drops below ten thousand dollars.",
    "Twelve percent of thirty six thousand is four thousand three hundred and twenty dollars a year.",
    "After five years, the value is thirty six thousand, minus four thousand three hundred and twenty times five. That's fourteen thousand four hundred dollars.",
    "For below ten thousand, solve thirty six thousand minus four thousand three hundred and twenty n, less than ten thousand. n has to be more than six point nought one.",
    "After six years it's still worth ten thousand and eighty dollars. After seven years it's five thousand seven hundred and sixty. So it first drops below ten thousand during the seventh year."],
  label="Example 3", right=graph("g2", 560, 500, (0, 8.5), (0, 40), [(lambda n: 36 - 4.32*n, "maroon"), (lambda n: 10, "blue")], points=[(5, 14.4), (6, 10.08), (7, 5.76)], labels=[(6, "6"), (7, "7")], axis="n"), right_beat=4, right_at="After six years", els=[
  (0, "up",  '<div class="mono">Example 3 · straight-line depreciation · graph in $ thousands</div>', None, ""),
  (0, "pen", '<div class="pen big2">$36 000, 12% of price per year</div>', "thirty six thousand dollars", ""),
  (1, "pen", '<div class="wl">' + num(1) + '<span class="pen">D = 0.12 × 36 000 = $4320</span></div>', "four thousand three hundred and twenty dollars", ""),
  (2, "pen", '<div class="wl">' + num(2) + '<span class="pen">V = 36 000 − 4320 × 5 = $14 400</span></div>', "fourteen thousand four hundred dollars", ""),
  (3, "pen", '<div class="wl">' + num(3) + '<span class="pen">36 000 − 4320n &lt; 10 000 ⇒ n &gt; 6.01…</span></div>', "six point nought one", ""),
  (4, "up",  '<div class="res">' + TICK + '<span class="sm"><b>below $10 000 during year 7</b></span></div>', "during the seventh year", ""),]))

SCENES.append(dict(padtop=90, padtop_v=0, beats=[
    "Now back to the opening question. Five thousand dollars at four percent simple interest. When is it worth ten thousand?",
    "To double, the interest has to equal the principal. So five thousand equals five thousand times nought point nought four times n.",
    "Five thousand times nought point nought four is two hundred dollars a year. Five thousand divided by two hundred is twenty five.",
    "Twenty five years. The line goes up by the same two hundred dollars every single year."],
  label="Back to the hook", right=graph("g3", 560, 480, (0, 30), (0, 12), [(lambda n: 5 + 0.2*n, "ink"), (lambda n: 10, "blue")], points=[(25, 10)], labels=[(25, "25")], axis="n"), right_beat=3, right_at="The line goes up", els=[
  (0, "up",  '<div class="mono">Back to the hook · graph in $ thousands</div>', None, ""),
  (0, "pen", '<div class="pen huge">$5000 at 4% → $10 000</div>', "Five thousand dollars", ""),
  (1, "pen", '<div class="wl">' + num(1) + '<span class="pen">I = P ⇒ 5000 = 5000 × 0.04 × n = 200n</span></div>', "interest has to equal the principal", ""),
  (2, "pen", '<div class="wl">' + num(2) + '<span class="pen">n = 5000 ÷ 200 = ' + hl('25') + '</span></div>', "is twenty five", ""),
  (3, "up",  '<div class="res">' + TICK + '<span class="sm"><b>25 years to double</b></span></div>', "Twenty five years", ""),]))

SCENES.append(dict(padtop=120, beats=[
    "Now, the mistakes that cost marks.",
    "Mistake one. Putting months straight into the formula. Eight thousand times nought point nought three five times thirty gives eight thousand four hundred dollars of interest. More than doubling your money? No.",
    "n is in years. Thirty months is two point five years, and the interest is seven hundred dollars.",
    "Mistake two. Taking the percentage of the current value. In year two of the ute, twelve percent of thirty one thousand six hundred and eighty is the wrong amount.",
    "Straight line means the same loss every year. It's always twelve percent of the purchase price, four thousand three hundred and twenty dollars."],
  label="Mistakes that cost marks", layout="mistakes", els=[
  (0, "up",  '<div class="mid mr">Mistakes that cost marks</div>', None, ""),
  (1, "up",  '<div class="mono gap">Mistake 1 · months, not years</div>', None, ""),
  (1, "pen", '<div class="mrow"><div class="wrong">' + CROSS + '<span class="pen">' + strike('8000 × 0.035 × 30 = $8400') + '</span></div></div>', "eight thousand four hundred dollars", ""),
  (2, "pen", '<div class="mrow"><div class="right">' + TICK + '<span class="pen">8000 × 0.035 × 2.5 = $700</span></div></div>', "n is in years", ""),
  (3, "up",  '<div class="mono gap">Mistake 2 · % of the current value</div>', None, ""),
  (3, "pen", '<div class="mrow"><div class="wrong">' + CROSS + '<span class="pen">' + strike('0.12 × 31 680') + '</span></div></div>', "wrong amount", ""),
  (4, "pen", '<div class="mrow"><div class="right">' + TICK + '<span class="pen">0.12 × 36 000 = $4320 every year</span></div></div>', "always twelve percent", ""),]))

SCENES.append(dict(padtop=0, beats=[
    "To finish, an exam style question. A laptop is bought for two thousand four hundred dollars. It depreciates by three hundred and fifty dollars a year, straight line, down to a scrap value of six hundred and fifty dollars. Write a rule and a recurrence for its value, find its value after three years, and find when it reaches its scrap value.",
    "Pause the video and have a go first.",
    "Welcome back. The rule is V equals two thousand four hundred, minus three hundred and fifty n.",
    "As a recurrence, V nought is two thousand four hundred, and each next value is the last one minus three hundred and fifty.",
    "After three years, V is two thousand four hundred, minus one thousand and fifty. That's one thousand three hundred and fifty dollars.",
    "It has to lose two thousand four hundred minus six hundred and fifty, which is one thousand seven hundred and fifty dollars.",
    "At three hundred and fifty a year, that's one thousand seven hundred and fifty over three hundred and fifty, which is five years."],
  label="Exam-style question", pause=1, els=[
  (0, "up",  '<div class="qbox"><span class="tag small">Exam-style</span><span class="qtext">$2400 laptop, −$350 per year, scrap value $650. Rule, recurrence, value after 3 years, years to scrap.</span></div>', None, ""),
  (2, "pen", '<div class="wl s">' + num(1) + '<span class="pen">V = 2400 − 350n</span></div>', "The rule is", ""),
  (3, "pen", '<div class="wl s">' + num(2) + '<span class="pen">V₀ = 2400, V<sub>n+1</sub> = V<sub>n</sub> − 350</span></div>', "As a recurrence", ""),
  (4, "pen", '<div class="wl s">' + num(3) + '<span class="pen">V = 2400 − 350 × 3 = $1350</span></div>', "one thousand three hundred and fifty dollars", ""),
  (5, "pen", '<div class="wl s">' + num(4) + '<span class="pen">2400 − 650 = $1750 to lose</span></div>', "one thousand seven hundred and fifty dollars", ""),
  (6, "pen", '<div class="wl s">' + num(5) + '<span class="pen ans">' + hl('1750 ÷ 350 = 5 years') + '</span></div>', "which is five years", ""),]))

SCENES.append(dict(padtop=150, beats=[
    "So, simple interest is I equals P r n, with r as a decimal and n in years. The value grows by the same amount every year.",
    "Straight line depreciation is V equals V nought minus D n. The value drops by the same amount every year.",
    "Both are arithmetic sequences, and both graph as straight lines.",
    "Next in the playlist is compound interest, where the interest itself earns interest.",
    "And if you want more practice questions like these, the Show Your Working study guide for your course is linked below. See you in the next one."],
  label="Summary", layout="center", els=[
  (0, "up",  '<div class="big">' + hl('I = P r n') + '</div>', None, ""),
  (0, "up",  '<div class="srow"><span class="eq">interest</span><span class="sm">same amount up each year</span></div>', "grows by the same amount", ""),
  (1, "up",  '<div class="srow"><span class="eq mr">V = V₀ − Dn</span><span class="sm">same amount down each year</span></div>', "drops by the same amount", ""),
  (2, "up",  '<div class="srow"><span class="eq pn">both</span><span class="sm">arithmetic · straight-line graphs</span></div>', "arithmetic sequences", ""),
  (3, "stamp", '<div class="tag gap">Next up: Compound interest →</div>', None, ""),]))

YT = dict(
    title="Simple Interest: How Long to Double $5000 at 4%?",
    hook="How to use the simple interest formula I = Prn and straight-line (flat rate) depreciation V = V0 − Dn: finding interest, the rate and the time, depreciation as a percentage of the purchase price, recurrence relations and straight-line graphs. Worked examples and an exam-style question.",
    chapters=["How long to double your money?", "Simple interest: I = Prn", "Straight-line depreciation",
              "Example 1: interest over months", "Example 2: finding the rate", "Example 3: depreciating a ute",
              "Back to the hook: 25 years", "Common mistakes that cost marks", "Exam-style question: laptop depreciation", "Summary"],
    covered=["Simple interest I = Prn and total value A = P + I",
             "Finding the interest rate or time from I = Prn",
             "Straight-line depreciation V = V0 − Dn, including D as a percentage of the purchase price",
             "Both as linear growth and decay: arithmetic sequences, recurrence relations and straight-line graphs",
             "Scrap value and when an item drops below a given value"],
    assumes="percentages and substituting into a formula",
    problems=[(0, "$5000 is invested at 4% p.a. simple interest. How many years until it is worth $10 000?"),
              (3, "$8000 at 3.5% p.a. simple interest for 30 months. Find the interest and final value."),
              (4, "$2400 earns $378 simple interest in 3.5 years. Find the rate."),
              (5, "A $36 000 ute depreciates by 12% of its price each year. Find its value after 5 years and when it drops below $10 000."),
              (8, "A $2400 laptop depreciates $350 a year to a $650 scrap value. Rule, recurrence, value after 3 years, years to scrap.")],
    tags=["simple interest", "I = Prn", "simple interest formula", "straight line depreciation", "flat rate depreciation",
          "linear growth and decay", "arithmetic sequence finance", "recurrence relation depreciation", "financial maths", "general maths"],
    hashtags=["maths", "financialmaths", "simpleinterest"],
)
THUMB = dict(title_a="SIMPLE", title_b="INTEREST", pen="$5000 at 4% → $10 000?",
             head="<span class=\"hlwrap\">25<b></b></span> YEARS?!",
             stamp_big="I = Prn", stamp_small="n in years")
SHORTS = [dict(title="How long to double your money at 4% simple interest?", scenes=[0, 6],
               caption_hook="$5000 at 4%. How long until it doubles?")]
