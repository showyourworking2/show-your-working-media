"""Recurrence relations for interest and depreciation (FIN11)."""
from lib import TICK, CROSS, hl, strike, num

ID = "FIN11"
TITLE = "Interest and depreciation"
FOOTER = "Financial maths"

def L(n, t, c="wl"): return '<div class="%s">' % c + num(n) + '<span class="pen">' + t + '</span></div>'
def M(t): return '<div class="mono">' + t + '</div>'

SCENES = []
SCENES.append(dict(padtop=140, beats=[
    "A car costs twenty thousand dollars and loses fifteen percent of its value each year.",
    "After three years it has lost forty five percent, so it's worth eleven thousand dollars. Right?",
    "No. It's worth more than twelve thousand. The reason is the difference between flat and reducing balance."],
  label="The hook", layout="center", els=[
  (0, "pen", '<div class="pen">$20 000, losing 15% a year</div>', None, ""),
  (1, "up",  '<div class="mid">Worth $11 000 after 3 years?</div>', None, ""),
  (2, "stamp", '<div class="tag">No. $12 282.50</div>', "more than twelve", ""),]))
SCENES.append(dict(padtop=90, beats=[
    "In these problems, V is the value, n counts the time periods, and R is the multiplier.",
    "Every recurrence needs a starting value, and a rule that takes you one period forward.",
    "If the same amount is added or removed each time, you add or subtract.",
    "If the same percentage is added or removed each time, you multiply."],
  label="Two kinds of rule", layout="center", els=[
  (0, "up",  '<div class="mid">Value after n periods</div>', None, ""),
  (1, "up",  '<div class="sm">start V₀, then a rule</div>', "starting value", ""),
  (2, "pen", '<div class="pen huge">same $: Vₙ₊₁ = Vₙ ± d</div>', "same amount", ""),
  (3, "pen", '<div class="pen huge">same %: Vₙ₊₁ = R Vₙ</div>', "same percentage", ""),]))
SCENES.append(dict(padtop=80, beats=[
    "Say you invest five thousand dollars at six percent a year.",
    "With simple interest you earn six percent of the original amount every year. That's three hundred dollars, so add three hundred each time.",
    "With compound interest you earn six percent of the current amount, so multiply by one point zero six.",
    "After two years, simple interest gives five thousand six hundred. Compound gives five thousand six hundred and eighteen."],
  label="Example 1: simple vs compound", layout="center", els=[
  (0, "up",  '<div class="mid">$5000 at 6% a year</div>', None, ""),
  (1, "pen", '<div class="pen huge">simple: Vₙ₊₁ = Vₙ + 300</div>', "simple interest", ""),
  (2, "pen", '<div class="pen huge">compound: Vₙ₊₁ = 1.06 Vₙ</div>', "compound interest", ""),
  (3, "pen", '<div class="pen">V₂: $5600 vs $5618</div>', "After two years", ""),]))
SCENES.append(dict(padtop=90, beats=[
    "Back to the car. It loses fifteen percent of its current value, so it keeps eighty five percent.",
    "Year one is seventeen thousand dollars.",
    "Year two takes fifteen percent of seventeen thousand, not of twenty thousand. That leaves fourteen thousand four hundred and fifty.",
    "Year three leaves twelve thousand two hundred and eighty two dollars fifty.",
    "Each year's loss is smaller than the last. That's reducing balance depreciation."],
  label="Back to the hook", els=[
  (0, "up",  '<div class="mid">Vₙ₊₁ = 0.85 Vₙ</div>', None, ""),
  (1, "pen", L(1, 'V₁ = $17 000'), "Year one", ""),
  (2, "pen", L(2, 'V₂ = $14 450'), "Year two", ""),
  (3, "pen", L(3, 'V₃ = $12 282.50'), "Year three", ""),
  (4, "stamp", '<div class="answer">' + hl('losses shrink each year') + '</div>', "smaller than the last", ""),]))
SCENES.append(dict(padtop=90, beats=[
    "Watch the compounding period. Suppose four thousand eight hundred dollars earns six percent a year, compounded monthly.",
    "Divide the yearly rate by twelve. That's half a percent each month.",
    "So the rule multiplies by one point zero zero five, and n counts months, not years.",
    "After one month you have four thousand eight hundred and twenty four dollars."],
  label="Example 2: monthly compounding", layout="center", els=[
  (0, "up",  '<div class="mid">6% a year, monthly</div>', None, ""),
  (1, "pen", '<div class="pen huge">6% ÷ 12 = 0.5%</div>', "Divide", ""),
  (2, "pen", '<div class="pen huge">Vₙ₊₁ = 1.005 Vₙ</div>', "one point zero zero five", ""),
  (3, "pen", '<div class="pen">V₁ = 1.005 × 4800 = $4824</div>', "After one month", ""),]))
SCENES.append(dict(padtop=80, beats=[
    "Recurrence relations also tell you how long something takes.",
    "When does five thousand dollars at six percent a year, compounded annually, first pass six thousand?",
    "Keep multiplying by one point zero six. Year one is five thousand three hundred, and year two is five thousand six hundred and eighteen.",
    "Year three is five thousand nine hundred and fifty five dollars eight cents. Close, but not there yet.",
    "Year four is about six thousand three hundred and twelve. So it takes four years.",
    "On a calculator, enter five thousand first, then count each multiplication."],
  label="Example 3: how long?", els=[
  (0, "up",  M('$5000 at 6% p.a., annually'), None, ""),
  (1, "up",  '<div class="mid">Past $6000?</div>', "first pass", ""),
  (2, "pen", L(1, 'V₁ = 5300, V₂ = 5618'), "Year one", ""),
  (3, "pen", L(2, 'V₃ = 5955.08'), "Year three", ""),
  (4, "pen", L(3, hl('V₄ ≈ 6312: 4 years')), "Year four", ""),]))
SCENES.append(dict(padtop=120, beats=[
    "Now the mistakes that cost marks.",
    "Mistake one. Multiplying by zero point one five for a fifteen percent loss.",
    "That gives only the amount lost. Multiply by zero point eight five to get the value that remains.",
    "Mistake two. Using the yearly rate for monthly compounding.",
    "Divide the rate by twelve first, and count n in months."],
  label="Mistakes that cost marks", layout="mistakes", els=[
  (0, "up",  '<div class="mid mr">Mistakes that cost marks</div>', None, ""),
  (1, "up",  '<div class="mono gap">Mistake 1 · depreciation</div>', None, ""),
  (1, "pen", '<div class="mrow"><div class="wrong">' + CROSS + '<span class="pen">' + strike('Vₙ₊₁ = 0.15 Vₙ') + '</span></div></div>', "zero point one five", ""),
  (2, "pen", '<div class="mrow"><div class="right">' + TICK + '<span class="pen">Vₙ₊₁ = 0.85 Vₙ</span></div></div>', "zero point eight five", ""),
  (3, "up",  '<div class="mono gap">Mistake 2 · monthly rate</div>', None, ""),
  (3, "pen", '<div class="mrow"><div class="wrong">' + CROSS + '<span class="pen">' + strike('monthly: × 1.06') + '</span></div></div>', "yearly rate", ""),
  (4, "pen", '<div class="mrow"><div class="right">' + TICK + '<span class="pen">monthly: × 1.005</span></div></div>', "by twelve first", ""),]))
SCENES.append(dict(padtop=40, beats=[
    "Here's an exam style question. A machine costs eight thousand dollars and depreciates at twenty five percent a year, reducing balance.",
    "Write the recurrence relation, and find the first year in which it's worth less than three thousand dollars.",
    "Pause the video and have a go first.",
    "Welcome back. It keeps seventy five percent each year, so multiply by zero point seven five, starting from eight thousand.",
    "The values are six thousand, four thousand five hundred, then three thousand three hundred and seventy five.",
    "Year four gives two thousand five hundred and thirty one dollars twenty five. So it first drops below three thousand in year four."],
  label="Exam-style question", pause=2, els=[
  (0, "up",  '<div class="qbox"><span class="tag small">Exam-style</span><span class="qtext">$8000, depreciating 25% a year (reducing balance). Write the rule. When is it first worth less than $3000?</span></div>', None, ""),
  (3, "pen", L(1, 'Vₙ₊₁ = 0.75 Vₙ, V₀ = 8000', "wl s"), "seventy five percent", ""),
  (4, "pen", L(2, '6000, 4500, 3375', "wl s"), "The values are", ""),
  (5, "pen", L(3, 'V₄ = $2531.25', "wl s"), "Year four", ""),
  (5, "pen", L(4, hl('first below $3000: year 4'), "wl s"), "first drops", ""),]))
SCENES.append(dict(padtop=170, beats=[
    "So, add or subtract for a fixed amount, multiply for a fixed percentage, and match the rate to the time period.",
    "Next up, we look at loans, where interest is added and a repayment comes off.",
    "And if you want more practice questions like these, the Show Your Working study guide for your course is linked below. See you in the next one."],
  label="Summary", layout="center", els=[
  (0, "up",  '<div class="srow"><span class="eq">1</span><span class="sm">fixed $: add or subtract</span></div>', "add or subtract", ""),
  (0, "up",  '<div class="srow"><span class="eq pn">2</span><span class="sm">fixed %: multiply</span></div>', "multiply for", ""),
  (0, "up",  '<div class="srow"><span class="eq mr">3</span><span class="sm">rate matches period</span></div>', "match the rate", ""),
  (1, "stamp", '<div class="tag gap">Next up: Loans →</div>', None, ""),]))

YT = dict(
    title="Interest and Depreciation with Recurrence Relations",
    hook="How to write recurrence relations for simple interest, compound interest and depreciation, and use them to find values over time.",
    chapters=["Worth $11 000 after 3 years?", "Two kinds of rule", "Simple vs compound interest", "Back to the hook: reducing balance",
              "Monthly compounding", "How long to reach a target?", "Common mistakes that cost marks", "Exam-style question", "Summary"],
    covered=["Recurrence relations for simple and compound interest", "Reducing balance depreciation", "Monthly compounding",
             "Finding when a value passes a target"],
    assumes="percentages",
    problems=[(2, "Compare $5000 at 6% simple and compound interest."), (7, "Find when an $8000 machine is first worth less than $3000.")],
    tags=["recurrence relations", "compound interest", "simple interest", "depreciation", "reducing balance",
          "financial maths", "monthly compounding", "general maths"],
    hashtags=["maths", "finance", "interest"],
)
THUMB = dict(title_a="DEPRE", title_b="CIATION", pen="3 × 15% ≠ 45% off",
             head="WORTH <span class=\"hlwrap\">$11K?<b></b></span>", stamp_big="NO!", stamp_small="not $11k")
SHORTS = [dict(title="15% a year for 3 years is not 45%", scenes=[0, 3], caption_hook="The car is worth more than you think.")]
