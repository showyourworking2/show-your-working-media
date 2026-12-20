"""Percentage change: mark-ups, discounts, GST, profit and loss (FIN04)."""
from lib import TICK, CROSS, hl, strike, frac, num, table

ID = "FIN04"
TITLE = "Percentage change: mark-ups, discounts, GST, profit and loss"
FOOTER = "Financial maths"

SCENES = []
SCENES.append(dict(padtop=120, beats=[
    "Quick one. A price goes up by twenty percent, and then goes down by twenty percent. What's the new price compared with the start?",
    "Lots of students say it's back to where it started. It looks right. But the second percentage is taken of a bigger number, so the price ends up lower.",
    "The fix is to use multipliers, and then we'll handle discounts, G S T, and profit and loss."],
  label="The hook", layout="center", els=[
  (0, "up",  '<div class="mono">Exam trap · up then down</div>', None, ""),
  (0, "pen", '<div class="pen huge">+20% then −20%. Result?</div>', "twenty percent, and then", ""),
  (1, "pen", '<div class="pen mr big2">' + strike('back to the start') + '</div>', "back to where it started", ""),
  (1, "stamp", '<div class="tag">Bigger number first.</div>', "bigger number", ""),
  (2, "up",  '<div class="big gap">' + hl('multipliers') + ': × 1.2 × 0.8</div>', "multipliers", ""),]))

SCENES.append(dict(padtop=100, beats=[
    "Percentage change is the change divided by the original, times one hundred.",
    "An increase of a percent uses the multiplier one plus a over one hundred. A decrease uses one minus a over one hundred.",
    "So a twenty percent rise is times one point two, and a twenty percent fall is times nought point eight."],
  label="The idea", els=[
  (0, "up",  '<div class="mono">Percentage change</div>', None, ""),
  (0, "pen", '<div class="wl">' + num(1) + '<span class="pen">% change = change ÷ original × 100</span></div>', "change divided by the original", ""),
  (1, "pen", '<div class="wl">' + num(2) + '<span class="pen">' + hl('up: 1 + a/100, down: 1 − a/100') + '</span></div>', "multiplier", ""),
  (2, "pen", '<div class="wl">' + num(3) + '<span class="pen">+20% is × 1.2, −20% is × 0.8</span></div>', "one point two", ""),]))

SCENES.append(dict(padtop=100, beats=[
    "Here are the rules for money and percentages.",
    "A mark up is a percentage added to the cost price. A discount is a percentage taken off the price.",
    "G S T is ten percent. Add it by multiplying by one point one. Remove it by dividing by one point one.",
    "Profit is selling price minus cost. Percentage profit is profit over cost, times one hundred."],
  label="The rules", layout="center", els=[
  (0, "up",  '<div class="mono">Money and percentages</div>', None, ""),
  (1, "pen", '<div class="wl">' + num(1) + '<span class="pen">mark-up adds %, discount takes off %</span></div>', "A mark up", ""),
  (2, "pen", '<div class="wl">' + num(2) + '<span class="pen">' + hl('add GST × 1.1, remove ÷ 1.1') + '</span></div>', "dividing by one point one", ""),
  (3, "pen", '<div class="wl">' + num(3) + '<span class="pen">% profit = profit ÷ cost × 100</span></div>', "profit over cost", ""),]))

SCENES.append(dict(padtop=60, beats=[
    "Example one. A jacket costs one hundred and fifty dollars. It's discounted by twenty percent, and then a further ten percent is taken off at the register. Find the final price.",
    "Use multipliers. Twenty percent off is times nought point eight, and ten percent off is times nought point nine.",
    "One fifty, times nought point eight, times nought point nine, is one hundred and eight dollars.",
    "That isn't thirty percent off, which would be one hundred and five."],
  label="Example 1", els=[
  (0, "up",  '<div class="mono">Example 1 · two discounts</div>', None, ""),
  (0, "pen", '<div class="pen huge">$150, −20%, then −10%</div>', "one hundred and fifty dollars", ""),
  (1, "pen", '<div class="wl">' + num(1) + '<span class="pen">× 0.8 × 0.9</span></div>', "nought point eight", ""),
  (2, "pen", '<div class="wl">' + num(2) + '<span class="pen">150 × 0.8 × 0.9 = $108</span></div>', "one hundred and eight dollars", ""),
  (3, "up",  '<div class="res">' + CROSS + '<span class="sm mr">' + strike('30% off = $105') + '</span></div>', "thirty percent off", ""),]))

SCENES.append(dict(padtop=60, beats=[
    "Example two. A meal costs one hundred and thirty two dollars including G S T. Find the price before G S T, and the G S T paid.",
    "The price already includes ten percent, so it's one point one times the original.",
    "Divide by one point one. One thirty two over one point one is one hundred and twenty dollars.",
    "The G S T is one thirty two minus one twenty, which is twelve dollars."],
  label="Example 2", els=[
  (0, "up",  '<div class="mono">Example 2 · removing GST</div>', None, ""),
  (0, "pen", '<div class="pen huge">$132 including GST</div>', "one hundred and thirty two dollars", ""),
  (1, "pen", '<div class="wl">' + num(1) + '<span class="pen">price × 1.1 = 132</span></div>', "one point one times", ""),
  (2, "pen", '<div class="wl">' + num(2) + '<span class="pen">132 ÷ 1.1 = $120</span></div>', "one hundred and twenty dollars", ""),
  (3, "up",  '<div class="res">' + TICK + '<span class="sm"><b>GST = $132 − $120 = $12</b></span></div>', "twelve dollars", ""),]))

SCENES.append(dict(padtop=60, beats=[
    "Example three. A shop buys a bike for eighty dollars and sells it for one hundred and four dollars. Find the profit and the percentage profit.",
    "The profit is selling price minus cost. One oh four minus eighty is twenty four dollars.",
    "Percentage profit is profit over the cost price. Twenty four over eighty is nought point three.",
    "So the percentage profit is thirty percent."],
  label="Example 3", els=[
  (0, "up",  '<div class="mono">Example 3 · profit</div>', None, ""),
  (0, "pen", '<div class="pen huge">Cost $80, sold $104</div>', "eighty dollars", ""),
  (1, "pen", '<div class="wl">' + num(1) + '<span class="pen">profit = 104 − 80 = $24</span></div>', "twenty four dollars", ""),
  (2, "pen", '<div class="wl">' + num(2) + '<span class="pen">24 ÷ 80 = 0.3</span></div>', "nought point three", ""),
  (3, "up",  '<div class="res">' + TICK + '<span class="sm"><b>Profit = 30% of cost</b></span></div>', "thirty percent", ""),]))

SCENES.append(dict(padtop=100, padtop_v=0, beats=[
    "Now back to the opening question. A price goes up by twenty percent, then down by twenty percent.",
    "Start at one hundred. Times one point two is one hundred and twenty. Then times nought point eight is ninety six.",
    "It isn't back to one hundred. It's four percent lower."],
  label="Back to the hook", layout="center", els=[
  (0, "pen", '<div class="pen huge">+20% then −20%</div>', "twenty percent", ""),
  (1, "pen", '<div class="wl">' + num(1) + '<span class="pen">100 × 1.2 × 0.8 = 96</span></div>', "ninety six", ""),
  (2, "up",  '<div class="res">' + TICK + '<span class="sm"><b>4% lower, not 0%</b></span></div>', "four percent lower", ""),]))

SCENES.append(dict(padtop=120, beats=[
    "Now, the mistakes that cost marks.",
    "Mistake one. Adding or cancelling percentages. Twenty percent up then twenty percent down isn't zero. Multiply the multipliers.",
    "Mistake two. Taking ten percent off to remove G S T. Divide by one point one instead.",
    "Always say what the percentage is of."],
  label="Mistakes that cost marks", layout="mistakes", els=[
  (0, "up",  '<div class="mid mr">Mistakes that cost marks</div>', None, ""),
  (1, "up",  '<div class="mono gap">Mistake 1 · cancelling</div>', None, ""),
  (1, "pen", '<div class="mrow"><div class="wrong">' + CROSS + '<span class="pen">' + strike('+20% − 20% = 0%') + '</span></div></div>', "isn't zero", ""),
  (1, "pen", '<div class="mrow"><div class="right">' + TICK + '<span class="pen">× 1.2 × 0.8 = × 0.96</span></div></div>', "Multiply the multipliers", ""),
  (2, "up",  '<div class="mono gap">Mistake 2 · removing GST</div>', None, ""),
  (2, "pen", '<div class="mrow"><div class="wrong">' + CROSS + '<span class="pen">' + strike('132 × 0.9') + '</span></div></div>', "ten percent off", ""),
  (2, "pen", '<div class="mrow"><div class="right">' + TICK + '<span class="pen">132 ÷ 1.1 = 120</span></div></div>', "Divide by one point one", ""),]))

SCENES.append(dict(padtop=0, beats=[
    "To finish, an exam style question. A shop buys a television for six hundred and forty dollars. It marks the price up by forty five percent, then sells it at a ten percent discount off the marked price. Find the selling price, the profit, and the percentage profit on cost.",
    "Pause the video and have a go first.",
    "Welcome back. The marked price is six forty times one point four five, which is nine hundred and twenty eight dollars.",
    "The discount takes it to nine twenty eight times nought point nine, which is eight hundred and thirty five dollars twenty.",
    "The profit is eight thirty five twenty minus six forty, which is one hundred and ninety five dollars twenty.",
    "The percentage profit is one ninety five twenty over six forty, times one hundred.",
    "That's thirty point five percent."],
  label="Exam-style question", pause=1, els=[
  (0, "up",  '<div class="qbox"><span class="tag small">Exam-style</span><span class="qtext">Cost $640. Marked up 45%, then 10% discount. Selling price, profit, % profit.</span></div>', None, ""),
  (2, "pen", '<div class="wl s">' + num(1) + '<span class="pen">640 × 1.45 = $928</span></div>', "nine hundred and twenty eight dollars", ""),
  (3, "pen", '<div class="wl s">' + num(2) + '<span class="pen">928 × 0.9 = $835.20</span></div>', "eight hundred and thirty five dollars twenty", ""),
  (4, "pen", '<div class="wl s">' + num(3) + '<span class="pen">835.20 − 640 = $195.20</span></div>', "one hundred and ninety five dollars twenty", ""),
  (5, "pen", '<div class="wl s">' + num(4) + '<span class="pen">195.20 ÷ 640 × 100</span></div>', "over six forty", ""),
  (6, "pen", '<div class="wl s">' + num(5) + '<span class="pen ans">' + hl('30.5% profit') + '</span></div>', "thirty point five percent", ""),]))

SCENES.append(dict(padtop=150, beats=[
    "So, percentage change. Use multipliers. One plus a percent for a rise, one minus a percent for a fall.",
    "Successive changes multiply, they don't cancel. G S T is times one point one, and removed by dividing by one point one.",
    "Percentage profit is profit over cost.",
    "Next in the playlist is currency exchange.",
    "And if you want more practice questions like these, the Show Your Working study guide for your course is linked below. See you in the next one."],
  label="Summary", layout="center", els=[
  (0, "up",  '<div class="big">' + hl('× 1.2 × 0.8 = × 0.96') + '</div>', None, ""),
  (0, "up",  '<div class="srow"><span class="eq">rise</span><span class="sm">1 + a/100, fall 1 − a/100</span></div>', "Use multipliers", ""),
  (1, "up",  '<div class="srow"><span class="eq pn">GST</span><span class="sm">× 1.1, remove ÷ 1.1</span></div>', "times one point one", ""),
  (2, "up",  '<div class="srow"><span class="eq mr">profit</span><span class="sm">over cost, not selling</span></div>', "profit over cost", ""),
  (3, "stamp", '<div class="tag gap">Next up: Currency exchange →</div>', None, ""),]))

YT = dict(
    title="Percentage Change: Discounts, GST, Mark-ups and Profit",
    hook="Percentage change for financial maths: multipliers for increases and decreases, successive discounts, adding and removing GST, mark-ups, profit and percentage profit. Worked examples, an exam-style question, plus the trap of thinking a 20% rise and a 20% fall cancel out.",
    chapters=["The up then down trap", "Percentage change and multipliers", "Money and percentages",
              "Example 1: two discounts", "Example 2: removing GST", "Example 3: profit and percentage profit",
              "Back to the hook: +20% then -20%", "Common mistakes that cost marks", "Exam-style question: mark-up and discount", "Summary"],
    covered=["Percentage change as change over original",
             "Multipliers for increases and decreases",
             "Successive discounts",
             "Adding and removing 10% GST",
             "Mark-ups and discounts",
             "Profit and percentage profit on cost"],
    assumes="percentages and decimals",
    problems=[(0, "A price rises 20% then falls 20%. What is the net change?"),
              (3, "A $150 jacket is discounted 20%, then a further 10%. Find the final price."),
              (4, "A meal costs $132 including GST. Find the price before GST and the GST paid."),
              (5, "A bike bought for $80 sells for $104. Find the profit and the percentage profit."),
              (8, "A TV costs $640, is marked up 45%, then sold at 10% off. Find the selling price, profit and % profit.")],
    tags=["percentage change", "percentage increase and decrease", "successive discounts", "remove GST", "mark up and discount",
          "profit and loss percentage", "multiplier percentage", "consumer arithmetic", "financial maths", "general maths"],
    hashtags=["maths", "financialmaths", "percentages"],
)
THUMB = dict(title_a="+20% −20%", title_b="= 0?", pen="100 × 1.2 × 0.8 = ?",
             head="<span class=\"hlwrap\">MULTIPLY<b></b></span> THEM",
             stamp_big="96", stamp_small="not 100")
SHORTS = [dict(title="Up 20% then down 20%: it isn't back to 100", scenes=[0, 6],
               caption_hook="Up 20 percent, down 20 percent. Back to the start? No.")]
