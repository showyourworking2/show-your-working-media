"""Income tax, PAYG, Medicare levy and government payments (FIN02)."""
from lib import TICK, CROSS, hl, strike, frac, num, table

ID = "FIN02"
TITLE = "Income tax, PAYG, Medicare levy and government payments"
FOOTER = "Financial maths"

TAX = table([["Taxable income", "Tax on this income"],
             ["$0 – $18 200", "Nil"],
             ["$18 201 – $45 000", "16c for each $1 over $18 200"],
             ["$45 001 – $135 000", "$4288 + 30c for each $1 over $45 000"],
             ["$135 001 – $190 000", "$31 288 + 37c for each $1 over $135 000"],
             ["$190 001 and over", "$51 638 + 45c for each $1 over $190 000"]])

SCENES = []
SCENES.append(dict(padtop=130, beats=[
    "Your taxable income is fifty thousand dollars. That puts you in the thirty percent tax bracket.",
    "So your tax is thirty percent of fifty thousand. Fifteen thousand dollars, right? Wrong. It's under six thousand.",
    "By the end of this video you'll see why. Each rate only hits the part of your income over its threshold. Then we'll add the Medicare levy and work out whether you get a refund."],
  label="The hook", layout="center", els=[
  (0, "up",  '<div class="mono">Exam trap · tax brackets</div>', None, ""),
  (0, "pen", '<div class="pen huge">Taxable income $50 000</div>', "fifty thousand dollars", ""),
  (1, "pen", '<div class="pen mr big2">' + strike('30% × 50 000 = $15 000') + '</div>', "Fifteen thousand dollars", ""),
  (1, "stamp", '<div class="tag">Under $6000.</div>', "under six thousand", ""),
  (2, "up",  '<div class="big gap">' + hl('only the part over') + ' the threshold</div>', "part of your income over", ""),]))

SCENES.append(dict(padtop=110, beats=[
    "Start with gross income. That's everything you earn in the year: wages, overtime, bonuses, allowances, and government payments like pensions.",
    "Payments that come weekly or fortnightly get turned into a yearly amount. Times fifty two for weekly, times twenty six for fortnightly.",
    "Then take away your deductions. Those are work related costs, like a uniform, tools, or union fees.",
    "What's left is your taxable income. Gross income, minus deductions. Every tax question starts here."],
  label="Taxable income", els=[
  (0, "up",  '<div class="mono">Step one · taxable income</div>', None, ""),
  (0, "pen", '<div class="wl">' + num(1) + '<span class="pen">gross = wages + allowances + payments</span></div>', "everything you earn", ""),
  (1, "pen", '<div class="wl">' + num(2) + '<span class="pen">weekly × 52, fortnightly × 26</span></div>', "Times fifty two", ""),
  (2, "pen", '<div class="wl">' + num(3) + '<span class="pen">deductions: work related costs</span></div>', "work related costs", ""),
  (3, "pen", '<div class="wl">' + num(4) + '<span class="pen">' + hl('taxable = gross − deductions') + '</span></div>', "Gross income, minus deductions", ""),]))

SCENES.append(dict(padtop=60, beats=[
    "In the exam you're given a tax table. Here's the one we'll use. Always use the one your question gives you.",
    "The key idea is that each rate only applies to the dollars inside its own bracket.",
    "So in the thirty percent row, you pay four thousand two hundred and eighty eight dollars for everything below forty five thousand, plus thirty cents for each dollar over forty five thousand.",
    "On top of income tax there's the Medicare levy. It's two percent of your taxable income. We'll ignore tax offsets here, so check what your exam question tells you."],
  label="The tax table", layout="center", els=[
  (0, "up",  '<div class="mono">Example tax table (use the one in your question)</div>', None, ""),
  (0, "up",  '<div class="sm">' + TAX + '</div>', "Here's the one", ""),
  (1, "up",  '<div class="mid gap">' + hl('each rate only hits its own bracket') + '</div>', "only applies", ""),
  (2, "pen", '<div class="pen">$4288 + 0.30 × (income − 45 000)</div>', "thirty cents for each dollar", ""),
  (3, "up",  '<div class="mid">Medicare levy = 2% of taxable income</div>', "two percent of your taxable income", ""),]))

SCENES.append(dict(padtop=50, beats=[
    "Example one. Lena earns sixty eight thousand five hundred dollars and has two thousand three hundred dollars of deductions. Find her tax payable, including the Medicare levy.",
    "Taxable income is sixty eight thousand five hundred, minus two thousand three hundred. That's sixty six thousand two hundred dollars.",
    "That's in the thirty percent bracket. Sixty six thousand two hundred, minus forty five thousand, is twenty one thousand two hundred dollars over.",
    "Tax is four thousand two hundred and eighty eight, plus thirty percent of twenty one thousand two hundred. That's four thousand two hundred and eighty eight, plus six thousand three hundred and sixty, which is ten thousand six hundred and forty eight dollars.",
    "The Medicare levy is two percent of sixty six thousand two hundred, which is one thousand three hundred and twenty four dollars.",
    "So the total tax payable is eleven thousand nine hundred and seventy two dollars."],
  label="Example 1", els=[
  (0, "up",  '<div class="mono">Example 1 · tax payable</div>', None, ""),
  (0, "pen", '<div class="pen huge">$68 500 − $2300</div>', "sixty eight thousand five hundred dollars", ""),
  (1, "pen", '<div class="wl">' + num(1) + '<span class="pen">taxable = $66 200</span></div>', "sixty six thousand two hundred dollars", ""),
  (2, "pen", '<div class="wl">' + num(2) + '<span class="pen">66 200 − 45 000 = 21 200</span></div>', "twenty one thousand two hundred dollars over", ""),
  (3, "pen", '<div class="wl">' + num(3) + '<span class="pen">4288 + 0.30 × 21 200 = $10 648</span></div>', "ten thousand six hundred and forty eight dollars", ""),
  (4, "pen", '<div class="wl">' + num(4) + '<span class="pen">Medicare: 0.02 × 66 200 = $1324</span></div>', "one thousand three hundred and twenty four dollars", ""),
  (5, "up",  '<div class="res">' + TICK + '<span class="sm"><b>Total tax = $11 972</b></span></div>', "eleven thousand nine hundred and seventy two dollars", ""),]))

SCENES.append(dict(padtop=50, beats=[
    "Now, refunds. During the year your employer takes tax out of every pay. That's called PAYG, pay as you go.",
    "At tax time you compare. If more was withheld than you owe, you get a refund. If less was withheld, you pay the difference.",
    "Example two. Sam's taxable income is thirty eight thousand dollars, and his employer withheld three thousand six hundred and fifty dollars. Refund or amount owing?",
    "Thirty eight thousand is in the sixteen percent bracket. So it's sixteen percent of the amount over eighteen thousand two hundred. Thirty eight thousand minus eighteen thousand two hundred is nineteen thousand eight hundred, and sixteen percent of that is three thousand one hundred and sixty eight dollars.",
    "Medicare is two percent of thirty eight thousand, which is seven hundred and sixty dollars. Total, three thousand nine hundred and twenty eight dollars.",
    "Only three thousand six hundred and fifty was withheld, so Sam owes two hundred and seventy eight dollars."],
  label="Example 2: PAYG and refunds", els=[
  (0, "up",  '<div class="mono">PAYG · refund or owing?</div>', None, ""),
  (1, "up",  '<div class="sm">withheld &gt; tax → ' + hl('refund') + ' · withheld &lt; tax → owe</div>', "If more was withheld", ""),
  (2, "pen", '<div class="pen big2">Taxable $38 000, PAYG $3650</div>', "thirty eight thousand dollars", ""),
  (3, "pen", '<div class="wl">' + num(1) + '<span class="pen">0.16 × (38 000 − 18 200) = $3168</span></div>', "three thousand one hundred and sixty eight dollars", ""),
  (4, "pen", '<div class="wl">' + num(2) + '<span class="pen">+ 0.02 × 38 000 = $760 → $3928</span></div>', "three thousand nine hundred and twenty eight dollars", ""),
  (5, "pen", '<div class="wl">' + num(3) + '<span class="pen">3928 − 3650 = $278</span></div>', "two hundred and seventy eight dollars", ""),
  (5, "up",  '<div class="res">' + CROSS + '<span class="sm mr"><b>Sam owes $278</b></span></div>', "Sam owes", ""),]))

SCENES.append(dict(padtop=110, padtop_v=0, beats=[
    "Now back to the opening question. Taxable income, fifty thousand dollars.",
    "Fifty thousand minus forty five thousand is five thousand. Only that five thousand is taxed at thirty percent, which is one thousand five hundred dollars.",
    "Add the four thousand two hundred and eighty eight for everything below. The tax is five thousand seven hundred and eighty eight dollars. Not fifteen thousand dollars.",
    "Add the Medicare levy, two percent of fifty thousand, which is one thousand dollars. Six thousand seven hundred and eighty eight dollars in total."],
  label="Back to the hook", layout="center", els=[
  (0, "pen", '<div class="pen huge">Taxable income $50 000</div>', "fifty thousand dollars", ""),
  (1, "pen", '<div class="wl">' + num(1) + '<span class="pen">0.30 × 5000 = $1500</span></div>', "one thousand five hundred dollars", ""),
  (2, "pen", '<div class="wl">' + num(2) + '<span class="pen">4288 + 1500 = ' + hl('$5788') + '</span></div>', "five thousand seven hundred and eighty eight dollars", ""),
  (3, "pen", '<div class="wl">' + num(3) + '<span class="pen">+ Medicare $1000 = $6788</span></div>', "one thousand dollars", ""),
  (2, "up",  '<div class="res">' + TICK + '<span class="sm"><b>$5788 tax, not $15 000</b></span></div>', "Not fifteen thousand dollars", ""),]))

SCENES.append(dict(padtop=120, beats=[
    "Now, the mistakes that cost marks.",
    "Mistake one. Applying the top rate to your whole income. Thirty percent of fifty thousand is not the tax.",
    "Use the row. Four thousand two hundred and eighty eight, plus thirty percent of only the five thousand over the threshold.",
    "Mistake two. Taking the Medicare levy as two percent of the tax. It's two percent of the taxable income.",
    "Two percent of five thousand seven hundred and eighty eight is the wrong number. Two percent of fifty thousand, one thousand dollars, is right."],
  label="Mistakes that cost marks", layout="mistakes", els=[
  (0, "up",  '<div class="mid mr">Mistakes that cost marks</div>', None, ""),
  (1, "up",  '<div class="mono gap">Mistake 1 · whole income at the top rate</div>', None, ""),
  (1, "pen", '<div class="mrow"><div class="wrong">' + CROSS + '<span class="pen">' + strike('0.30 × 50 000') + '</span></div></div>', "Thirty percent of fifty thousand", ""),
  (2, "pen", '<div class="mrow"><div class="right">' + TICK + '<span class="pen">4288 + 0.30 × 5000</span></div></div>', "Use the row", ""),
  (3, "up",  '<div class="mono gap">Mistake 2 · Medicare on the wrong amount</div>', None, ""),
  (4, "pen", '<div class="mrow"><div class="wrong">' + CROSS + '<span class="pen">' + strike('0.02 × 5788') + '</span></div></div>', "wrong number", ""),
  (4, "pen", '<div class="mrow"><div class="right">' + TICK + '<span class="pen">0.02 × 50 000 = $1000</span></div></div>', "is right", ""),]))

SCENES.append(dict(padtop=0, beats=[
    "To finish, an exam style question. Mia earns one thousand one hundred and fifty dollars a week, plus a forty five dollar weekly tool allowance, for fifty two weeks. She has one thousand six hundred and forty dollars of deductions, and two hundred dollars PAYG tax is withheld each week. Use the tax table. Does she get a refund, or owe tax?",
    "Pause the video and have a go first.",
    "Welcome back. The allowance counts as income. Gross income is one thousand one hundred and ninety five dollars a week, times fifty two. That's sixty two thousand one hundred and forty dollars.",
    "Minus the deductions, her taxable income is sixty thousand five hundred dollars.",
    "Tax is four thousand two hundred and eighty eight, plus thirty percent of fifteen thousand five hundred. That's eight thousand nine hundred and thirty eight dollars.",
    "Medicare is two percent of sixty thousand five hundred, which is one thousand two hundred and ten dollars. Total, ten thousand one hundred and forty eight dollars.",
    "PAYG withheld is two hundred times fifty two, which is ten thousand four hundred dollars.",
    "More was withheld than she owes, so Mia gets a refund of two hundred and fifty two dollars."],
  label="Exam-style question", pause=1, els=[
  (0, "up",  '<div class="qbox"><span class="tag small">Exam-style</span><span class="qtext">$1150/week + $45/week allowance, 52 weeks. Deductions $1640. PAYG $200/week. Use the tax table. Refund or owing?</span></div>', None, ""),
  (2, "pen", '<div class="wl s">' + num(1) + '<span class="pen">(1150 + 45) × 52 = 1195 × 52 = $62 140</span></div>', "sixty two thousand one hundred and forty dollars", ""),
  (3, "pen", '<div class="wl s">' + num(2) + '<span class="pen">62 140 − 1640 = $60 500</span></div>', "sixty thousand five hundred dollars", ""),
  (4, "pen", '<div class="wl s">' + num(3) + '<span class="pen">4288 + 0.30 × 15 500 = $8938</span></div>', "eight thousand nine hundred and thirty eight dollars", ""),
  (5, "pen", '<div class="wl s">' + num(4) + '<span class="pen">+ 0.02 × 60 500 = $1210 → $10 148</span></div>', "ten thousand one hundred and forty eight dollars", ""),
  (6, "pen", '<div class="wl s">' + num(5) + '<span class="pen">PAYG: 200 × 52 = $10 400</span></div>', "ten thousand four hundred dollars", ""),
  (7, "pen", '<div class="wl s">' + num(6) + '<span class="pen ans">' + hl('refund $10 400 − $10 148 = $252') + '</span></div>', "refund of two hundred and fifty two dollars", ""),]))

SCENES.append(dict(padtop=150, beats=[
    "So, income tax in four steps. Taxable income is gross income minus deductions.",
    "Use the row of the tax table you land in, and only tax the part over the threshold at that rate.",
    "Add the Medicare levy, two percent of taxable income. Then compare with PAYG withheld for a refund or an amount owing.",
    "Next in the playlist is budgets and unit pricing.",
    "And if you want more practice questions like these, the Show Your Working study guide for your course is linked below. See you in the next one."],
  label="Summary", layout="center", els=[
  (0, "up",  '<div class="big">' + hl('taxable = gross − deductions') + '</div>', None, ""),
  (1, "up",  '<div class="srow"><span class="eq">tax</span><span class="sm">base + rate × amount over threshold</span></div>', "only tax the part over", ""),
  (2, "up",  '<div class="srow"><span class="eq pn">Medicare</span><span class="sm">2% of taxable income</span></div>', "Medicare levy", ""),
  (2, "up",  '<div class="srow"><span class="eq mr">PAYG</span><span class="sm">withheld − tax: positive = refund, negative = owe</span></div>', "compare with PAYG", ""),
  (3, "stamp", '<div class="tag gap">Next up: Budgets and unit pricing →</div>', None, ""),]))

YT = dict(
    title="Income Tax and PAYG: Work Out Your Refund in 4 Steps",
    hook="How to calculate income tax in Australia from a tax table: taxable income, deductions, tax brackets, the Medicare levy, and whether PAYG withholding gives you a tax refund or an amount owing. Worked examples and an exam-style question, plus why you don't pay the top rate on your whole income.",
    chapters=["The tax bracket trap", "Gross income, deductions and taxable income", "Reading the tax table and the Medicare levy",
              "Example 1: tax payable", "Example 2: PAYG, refund or owing", "Back to the hook: $50 000",
              "Common mistakes that cost marks", "Exam-style question: wage, allowance and PAYG", "Summary"],
    covered=["Gross income, including allowances and government payments",
             "Deductions and taxable income",
             "Using a tax table: base amount plus rate on the amount over the threshold",
             "The Medicare levy as 2% of taxable income",
             "PAYG withholding, refunds and amounts owing"],
    assumes="percentages",
    problems=[(0, "Taxable income is $50 000. Using the tax table, find the tax payable."),
              (3, "Lena earns $68 500 with $2300 of deductions. Find her tax payable including the Medicare levy."),
              (4, "Sam's taxable income is $38 000 and $3650 PAYG was withheld. Refund or amount owing?"),
              (7, "Mia earns $1150/week plus a $45/week allowance for 52 weeks, with $1640 deductions and $200/week PAYG. Refund or owing?")],
    tags=["income tax", "how to calculate income tax", "tax brackets explained", "tax table", "medicare levy", "taxable income",
          "PAYG tax", "tax refund", "consumer arithmetic", "financial maths", "general maths"],
    hashtags=["maths", "financialmaths", "incometax"],
)
THUMB = dict(title_a="INCOME", title_b="TAX", pen="30% × $50 000?",
             head="<span class=\"strike\">$15 000<b></b></span> <span class=\"hlwrap\">$5788<b></b></span>",
             stamp_big="2%", stamp_small="Medicare")
SHORTS = [dict(title="30% tax bracket? You don't pay 30% of everything", scenes=[0, 5],
               caption_hook="In the 30% tax bracket? You don't pay 30% of everything.")]
