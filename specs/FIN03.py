"""Budgets and unit pricing (FIN03)."""
from lib import TICK, CROSS, hl, strike, frac, num, table

ID = "FIN03"
TITLE = "Budgets and unit pricing"
FOOTER = "Financial maths"

SCENES = []
SCENES.append(dict(padtop=120, beats=[
    "Quick one. A shop sells rice in two packs. Five hundred grams for four dollars, or one and a half kilograms for thirteen dollars fifty. Which is the better buy?",
    "Lots of students pick the bigger pack, because bigger packs are cheaper. It looks right. But you have to compare the price for the same amount.",
    "The fix is the unit price, and then we'll handle budgets as well."],
  label="The hook", layout="center", els=[
  (0, "up",  '<div class="mono">Exam favourite · best buy</div>', None, ""),
  (0, "pen", '<div class="pen huge">500 g: $4.00. 1.5 kg: $13.50.</div>', "Five hundred grams", ""),
  (1, "pen", '<div class="pen mr big2">' + strike('Bigger pack = cheaper') + '</div>', "bigger pack", ""),
  (1, "stamp", '<div class="tag">Same amount first.</div>', "same amount", ""),
  (2, "up",  '<div class="big gap">' + hl('unit price') + ' = price ÷ amount</div>', "unit price", ""),]))

SCENES.append(dict(padtop=100, beats=[
    "A unit price is the cost of one unit, such as one kilogram, one litre or one hundred grams.",
    "To find it, divide the price by the amount. The lower the unit price, the better the value.",
    "Both packs must use the same unit. Convert grams to kilograms, or millilitres to litres, first."],
  label="The idea", els=[
  (0, "up",  '<div class="mono">Comparing prices</div>', None, ""),
  (0, "pen", '<div class="wl">' + num(1) + '<span class="pen">price per 1 kg, 1 L or 100 g</span></div>', "cost of one unit", ""),
  (1, "pen", '<div class="wl">' + num(2) + '<span class="pen">' + hl('price ÷ amount') + ', lower is better</span></div>', "divide the price by the amount", ""),
  (2, "pen", '<div class="wl">' + num(3) + '<span class="pen">same unit for both packs</span></div>', "same unit", ""),]))

SCENES.append(dict(padtop=100, beats=[
    "Here are the rules for budgets.",
    "Income is the money coming in. Expenses are the money going out.",
    "Fixed expenses stay the same, like rent. Discretionary expenses are choices, like eating out.",
    "Surplus is income minus expenses. If it's negative, it's a deficit."],
  label="The rules", layout="center", els=[
  (0, "up",  '<div class="mono">Budget words</div>', None, ""),
  (1, "pen", '<div class="wl">' + num(1) + '<span class="pen">income in, expenses out</span></div>', "money coming in", ""),
  (2, "pen", '<div class="wl">' + num(2) + '<span class="pen">fixed vs discretionary</span></div>', "Fixed expenses", ""),
  (3, "pen", '<div class="wl">' + num(3) + '<span class="pen">' + hl('surplus = income − expenses') + '</span></div>', "income minus expenses", ""),]))

SCENES.append(dict(padtop=60, beats=[
    "Example one. Two litres of juice costs five dollars eighty. Seven hundred and fifty millilitres costs two dollars twenty five. Which is the better buy?",
    "Convert the small bottle to litres. Seven hundred and fifty millilitres is nought point seven five litres.",
    "The large bottle costs five eighty divided by two, which is two dollars ninety a litre.",
    "The small bottle costs two twenty five divided by nought point seven five, which is three dollars a litre. The large bottle is cheaper."],
  label="Example 1", els=[
  (0, "up",  '<div class="mono">Example 1 · juice</div>', None, ""),
  (0, "pen", '<div class="pen huge">2 L: $5.80. 750 mL: $2.25.</div>', "Two litres of juice", ""),
  (1, "pen", '<div class="wl">' + num(1) + '<span class="pen">750 mL = 0.75 L</span></div>', "nought point seven five litres", ""),
  (2, "pen", '<div class="wl">' + num(2) + '<span class="pen">$5.80 ÷ 2 = $2.90 per L</span></div>', "two dollars ninety a litre", ""),
  (3, "pen", '<div class="wl">' + num(3) + '<span class="pen">$2.25 ÷ 0.75 = $3.00 per L</span></div>', "three dollars a litre", ""),
  (3, "up",  '<div class="res">' + TICK + '<span class="sm"><b>2 L is the better buy</b></span></div>', "large bottle is cheaper", ""),]))

SCENES.append(dict(padtop=60, beats=[
    "Example two. Cereal comes in three boxes. Two hundred and fifty grams for two dollars ten. Four hundred grams for three dollars twenty. One kilogram for eight dollars fifty. Which is the best value?",
    "Use the price per hundred grams. Two ten divided by two point five is eighty four cents.",
    "Three twenty divided by four is eighty cents.",
    "Eight fifty divided by ten is eighty five cents. The four hundred gram box is the best value."],
  label="Example 2", els=[
  (0, "up",  '<div class="mono">Example 2 · three boxes</div>', None, ""),
  (0, "up",  table([["size", "250 g", "400 g", "1 kg"], ["price", "$2.10", "$3.20", "$8.50"]]), "Two hundred and fifty grams", ""),
  (1, "pen", '<div class="wl">' + num(1) + '<span class="pen">$2.10 ÷ 2.5 = 84c per 100 g</span></div>', "eighty four cents", ""),
  (2, "pen", '<div class="wl">' + num(2) + '<span class="pen">$3.20 ÷ 4 = 80c per 100 g</span></div>', "eighty cents", ""),
  (3, "pen", '<div class="wl">' + num(3) + '<span class="pen">$8.50 ÷ 10 = 85c per 100 g</span></div>', "eighty five cents", ""),
  (3, "up",  '<div class="res">' + TICK + '<span class="sm"><b>400 g box is best</b></span></div>', "best value", ""),]))

SCENES.append(dict(padtop=60, beats=[
    "Example three. Sam earns two thousand six hundred dollars a fortnight. Fixed expenses are rent eleven hundred, bills three eighty and transport two sixty. Discretionary spending is food four twenty and entertainment three hundred. Find the surplus.",
    "Fixed expenses add to seventeen forty.",
    "Discretionary spending adds to seven twenty.",
    "Total expenses are two thousand four hundred and sixty. The surplus is one hundred and forty dollars."],
  label="Example 3", els=[
  (0, "up",  '<div class="mono">Example 3 · a fortnightly budget</div>', None, ""),
  (0, "pen", '<div class="pen huge">Income $2600 a fortnight</div>', "two thousand six hundred dollars", ""),
  (1, "pen", '<div class="wl">' + num(1) + '<span class="pen">fixed: 1100 + 380 + 260 = $1740</span></div>', "seventeen forty", ""),
  (2, "pen", '<div class="wl">' + num(2) + '<span class="pen">discretionary: 420 + 300 = $720</span></div>', "seven twenty", ""),
  (3, "pen", '<div class="wl">' + num(3) + '<span class="pen">total = $2460</span></div>', "two thousand four hundred and sixty", ""),
  (3, "up",  '<div class="res">' + TICK + '<span class="sm"><b>Surplus = $2600 − $2460 = $140</b></span></div>', "one hundred and forty dollars", ""),]))

SCENES.append(dict(padtop=100, padtop_v=0, beats=[
    "Now back to the opening question. Five hundred grams for four dollars, or one and a half kilograms for thirteen dollars fifty.",
    "Five hundred grams is nought point five kilograms. Four divided by nought point five is eight dollars a kilogram.",
    "Thirteen fifty divided by one point five is nine dollars a kilogram. The small pack is cheaper per kilogram."],
  label="Back to the hook", layout="center", els=[
  (0, "pen", '<div class="pen huge">500 g: $4.00, 1.5 kg: $13.50</div>', "Five hundred grams for four dollars", ""),
  (1, "pen", '<div class="wl">' + num(1) + '<span class="pen">$4 ÷ 0.5 kg = $8 per kg</span></div>', "eight dollars a kilogram", ""),
  (2, "pen", '<div class="wl">' + num(2) + '<span class="pen">$13.50 ÷ 1.5 kg = $9 per kg</span></div>', "nine dollars a kilogram", ""),
  (2, "up",  '<div class="res">' + TICK + '<span class="sm"><b>The small pack wins</b></span></div>', "small pack is cheaper", ""),]))

SCENES.append(dict(padtop=120, beats=[
    "Now, the mistakes that cost marks.",
    "Mistake one. Comparing prices without converting units. Seven hundred and fifty millilitres is not seven hundred and fifty litres.",
    "Mistake two. Finding a percentage of expenses instead of income. A budget percentage is always out of income.",
    "Convert first, then divide."],
  label="Mistakes that cost marks", layout="mistakes", els=[
  (0, "up",  '<div class="mid mr">Mistakes that cost marks</div>', None, ""),
  (1, "up",  '<div class="mono gap">Mistake 1 · units</div>', None, ""),
  (1, "pen", '<div class="mrow"><div class="wrong">' + CROSS + '<span class="pen">' + strike('$2.25 ÷ 750 = per L') + '</span></div></div>', "without converting units", ""),
  (1, "pen", '<div class="mrow"><div class="right">' + TICK + '<span class="pen">$2.25 ÷ 0.75 L = $3 per L</span></div></div>', "not seven hundred and fifty litres", ""),
  (2, "up",  '<div class="mono gap">Mistake 2 · percentages</div>', None, ""),
  (2, "pen", '<div class="mrow"><div class="wrong">' + CROSS + '<span class="pen">' + strike('% of expenses') + '</span></div></div>', "percentage of expenses", ""),
  (2, "pen", '<div class="mrow"><div class="right">' + TICK + '<span class="pen">% of income</span></div></div>', "out of income", ""),]))

SCENES.append(dict(padtop=0, beats=[
    "To finish, an exam style question. Priya earns four thousand two hundred dollars a month. Fixed expenses are rent sixteen hundred, loan repayment four fifty and insurance one fifty. Discretionary spending is groceries six hundred, eating out two fifty and subscriptions ninety. She wants to save twenty percent of her income. What percentage of her income is fixed expenses, and can she meet her goal?",
    "Pause the video and have a go first.",
    "Welcome back. Fixed expenses are sixteen hundred plus four fifty plus one fifty, which is twenty two hundred.",
    "As a percentage of income, that's twenty two hundred over forty two hundred, about fifty two point four percent.",
    "Discretionary spending is six hundred plus two fifty plus ninety, which is nine hundred and forty.",
    "Total expenses are thirty one forty. That leaves ten sixty. Twenty percent of her income is eight forty.",
    "Ten sixty is more than eight forty, so yes, she can meet her goal, with two hundred and twenty dollars to spare."],
  label="Exam-style question", pause=1, els=[
  (0, "up",  '<div class="qbox"><span class="tag small">Exam-style</span><span class="qtext">Income $4200. Fixed 1600, 450, 150. Other 600, 250, 90. Fixed % of income? Save 20%?</span></div>', None, ""),
  (2, "pen", '<div class="wl s">' + num(1) + '<span class="pen">fixed = 1600 + 450 + 150 = $2200</span></div>', "twenty two hundred", ""),
  (3, "pen", '<div class="wl s">' + num(2) + '<span class="pen">2200 ÷ 4200 ≈ 52.4%</span></div>', "fifty two point four percent", ""),
  (4, "pen", '<div class="wl s">' + num(3) + '<span class="pen">other = 600 + 250 + 90 = $940</span></div>', "nine hundred and forty", ""),
  (5, "pen", '<div class="wl s">' + num(4) + '<span class="pen">left = 4200 − 3140 = $1060; 20% = $840</span></div>', "ten sixty", ""),
  (6, "pen", '<div class="wl s">' + num(5) + '<span class="pen ans">' + hl('Yes, $220 to spare') + '</span></div>', "two hundred and twenty dollars", ""),]))

SCENES.append(dict(padtop=150, beats=[
    "So, budgets and unit pricing. The unit price is price divided by amount, in the same unit, and lower is better.",
    "A budget is income minus expenses. Fixed expenses stay the same, and discretionary ones are choices.",
    "Percentages are out of income.",
    "Next in the playlist is percentage change, with mark ups, discounts and G S T.",
    "And if you want more practice questions like these, the Show Your Working study guide for your course is linked below. See you in the next one."],
  label="Summary", layout="center", els=[
  (0, "up",  '<div class="big">' + hl('price ÷ amount') + '</div>', None, ""),
  (0, "up",  '<div class="srow"><span class="eq">unit price</span><span class="sm">lower is better</span></div>', "lower is better", ""),
  (1, "up",  '<div class="srow"><span class="eq pn">surplus</span><span class="sm">income − expenses</span></div>', "income minus expenses", ""),
  (2, "up",  '<div class="srow"><span class="eq mr">% budget</span><span class="sm">is out of income</span></div>', "out of income", ""),
  (3, "stamp", '<div class="tag gap">Next up: Percentage change, GST and profit →</div>', None, ""),]))

YT = dict(
    title="Budgets and Unit Pricing: Which Is the Better Buy?",
    hook="How to compare prices with unit pricing and how to build a budget: price divided by amount in the same unit, fixed and discretionary expenses, surplus and deficit, and percentages of income. Worked examples, an exam-style question, plus the trap of assuming the bigger pack is cheaper.",
    chapters=["The better buy question", "What a unit price is", "Budget words",
              "Example 1: juice in different units", "Example 2: three cereal boxes", "Example 3: a fortnightly budget",
              "Back to the question: rice", "Common mistakes that cost marks", "Exam-style question: a savings goal", "Summary"],
    covered=["Unit price as price divided by amount",
             "Converting units before comparing",
             "Income, fixed and discretionary expenses",
             "Surplus and deficit",
             "Percentages of income",
             "Checking a savings goal"],
    assumes="percentages and decimals",
    problems=[(0, "500 g of rice for $4.00 or 1.5 kg for $13.50. Which is the better buy?"),
              (3, "2 L of juice for $5.80 or 750 mL for $2.25. Which is cheaper per litre?"),
              (4, "Cereal: 250 g for $2.10, 400 g for $3.20, 1 kg for $8.50. Which is the best value?"),
              (5, "Income $2600 a fortnight, fixed $1740, discretionary $720. Find the surplus."),
              (8, "Income $4200 a month, fixed $2200, other $940. Fixed as a percentage of income? Can she save 20%?")],
    tags=["unit pricing", "best buy maths", "unit price", "budget maths", "fixed and discretionary expenses",
          "surplus and deficit", "consumer arithmetic", "financial maths", "general maths"],
    hashtags=["maths", "financialmaths", "budgeting"],
)
THUMB = dict(title_a="BEST BUY", title_b="UNIT PRICE", pen="500 g $4 or 1.5 kg $13.50?",
             head="<span class=\"hlwrap\">SAME UNIT<b></b></span> FIRST",
             stamp_big="$8/kg", stamp_small="not $9")
SHORTS = [dict(title="Rice: 500 g for $4 or 1.5 kg for $13.50", scenes=[0, 6],
               caption_hook="Bigger pack means cheaper? Not here.")]
