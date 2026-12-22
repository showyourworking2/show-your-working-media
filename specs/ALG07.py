"""Break-even analysis (ALG07)."""
from lib import TICK, CROSS, hl, strike, num, plot, table

ID = "ALG07"
TITLE = "Break-even analysis"
FOOTER = "Algebra"

def L(n, t, c="wl"): return '<div class="%s">' % c + num(n) + '<span class="pen">' + t + '</span></div>'

G = plot("be", 1000, 500, (0, 80), (0, 1600), lines=[(lambda n: 600+8*n, "maroon", 0, 80), (lambda n: 20*n, "blue", 0, 80)],
         points=[(50, 1000)], xt=(0, 20, 40, 60, 80), yt=(0, 600, 1000, 1600), xlab="shirts", ylab="dollars",
         tags=[(12, 850, "cost", "middle"), (72, 1530, "revenue", "end"), (52, 880, "(50, 1000)", "start")])

SCENES = []
SCENES.append(dict(padtop=140, beats=[
    "A club prints shirts. Each one costs eight dollars to make and sells for twenty.",
    "They've sold forty shirts, so they're up twelve dollars a shirt. Time to celebrate?",
    "Not yet. They paid six hundred dollars to set up, so they're still one hundred and twenty dollars behind."],
  label="The hook", layout="center", els=[
  (0, "pen", '<div class="pen">cost $8 each, sell $20 each</div>', None, ""),
  (1, "up",  '<div class="mid">40 sold. Profit?</div>', None, ""),
  (2, "stamp", '<div class="tag">No. $120 loss.</div>', "still one hundred", ""),]))
SCENES.append(dict(padtop=90, beats=[
    "Split the money into two straight line models. Let n be the number of shirts.",
    "Cost has a fixed part you pay no matter what, plus a variable part for each shirt. So C equals six hundred plus eight n.",
    "Revenue is the money coming in. It's twenty dollars for each shirt, so R equals twenty n.",
    "Profit is revenue take away cost."],
  label="Cost and revenue", layout="center", els=[
  (0, "up",  '<div class="mid">Two linear models</div>', None, ""),
  (1, "pen", '<div class="pen huge">C = 600 + 8n</div>', "So C equals", ""),
  (2, "pen", '<div class="pen huge">R = 20n</div>', "so R equals", ""),
  (3, "pen", '<div class="pen huge">' + hl('P = R − C') + '</div>', "Profit is", ""),]))
SCENES.append(dict(padtop=100, beats=[
    "You break even when revenue equals cost. No profit, and no loss.",
    "So set twenty n equal to six hundred plus eight n.",
    "Take eight n from both sides, and twelve n equals six hundred.",
    "So n is fifty. At fifty shirts, cost and revenue are both one thousand dollars."],
  label="The break-even point", layout="center", els=[
  (0, "up",  '<div class="mid">Break-even: R = C</div>', None, ""),
  (1, "pen", '<div class="pen huge">20n = 600 + 8n</div>', "set twenty", ""),
  (2, "pen", '<div class="pen huge">12n = 600</div>', "twelve n equals", ""),
  (3, "stamp", '<div class="answer">' + hl('n = 50, $1000') + '</div>', "n is fifty", ""),]))
SCENES.append(dict(padtop=30, beats=[
    "On a graph, cost starts at six hundred on the vertical axis, and revenue starts at zero.",
    "The lines cross at the break-even point, fifty shirts and one thousand dollars.",
    "To the left, the cost line is higher, so that's the loss region.",
    "To the right, revenue is higher, so that's profit. The vertical gap between the lines is the size of it."],
  label="Reading the graph", layout="center", els=[
  (0, "up",  G, None, ""),
  (2, "pen", '<div class="pen">left of 50: loss</div>', "To the left", ""),
  (3, "pen", '<div class="pen">right of 50: profit</div>', "To the right", ""),]))
SCENES.append(dict(padtop=80, beats=[
    "A spreadsheet does the same job with one row for each value of n.",
    "At forty shirts, cost is nine hundred and twenty and revenue is eight hundred, so the profit is negative one hundred and twenty.",
    "At fifty, both are one thousand, so profit is zero.",
    "At sixty, profit is one hundred and twenty. The break-even point is where profit changes from negative to positive."],
  label="Spreadsheet version", layout="center", els=[
  (0, "up",  '<div class="mid">One row per value of n</div>', None, ""),
  (1, "up",  table([["n", "cost", "revenue", "profit"], ["40", "920", "800", "−120"], ["50", "1000", "1000", "0"], ["60", "1080", "1200", "120"]]), "At forty", ""),
  (3, "pen", '<div class="pen">= 600 + 8*A2, = 20*A2, = C2 − B2</div>', "changes from", ""),]))
SCENES.append(dict(padtop=100, beats=[
    "Questions also run the other way. How many shirts give a profit of six hundred dollars?",
    "The profit is twenty n, minus six hundred plus eight n. That simplifies to twelve n minus six hundred.",
    "Set it equal to six hundred. Twelve n is one thousand two hundred, so n is one hundred shirts.",
    "If an answer isn't a whole number, round up, because you can't sell part of a shirt."],
  label="Target profit", layout="center", els=[
  (0, "up",  '<div class="mid">Profit of $600?</div>', None, ""),
  (1, "pen", '<div class="pen huge">P = 12n − 600</div>', "simplifies to", ""),
  (2, "pen", '<div class="pen huge">12n = 1200, n = 100</div>', "Set it equal", ""),
  (3, "pen", '<div class="pen">not whole? round up</div>', "round up", ""),]))
SCENES.append(dict(padtop=120, beats=[
    "Now the mistakes that cost marks.",
    "Mistake one. Leaving the brackets off when you subtract cost.",
    "The whole cost comes off, so the eight n is subtracted as well.",
    "Mistake two. Giving only the number of items.",
    "A break-even point has two coordinates, the quantity and the dollar value."],
  label="Mistakes that cost marks", layout="mistakes", els=[
  (0, "up",  '<div class="mid mr">Mistakes that cost marks</div>', None, ""),
  (1, "up",  '<div class="mono gap">Mistake 1 · brackets</div>', None, ""),
  (1, "pen", '<div class="mrow"><div class="wrong">' + CROSS + '<span class="pen">' + strike('20n − 600 + 8n') + '</span></div></div>', "brackets off", ""),
  (2, "pen", '<div class="mrow"><div class="right">' + TICK + '<span class="pen">20n − (600 + 8n)</span></div></div>', "whole cost", ""),
  (3, "up",  '<div class="mono gap">Mistake 2 · the point</div>', None, ""),
  (3, "pen", '<div class="mrow"><div class="wrong">' + CROSS + '<span class="pen">' + strike('answer: 50') + '</span></div></div>', "number of items", ""),
  (4, "pen", '<div class="mrow"><div class="right">' + TICK + '<span class="pen">50 shirts, $1000</span></div></div>', "two coordinates", ""),]))
SCENES.append(dict(padtop=40, beats=[
    "Here's an exam style question. A coffee cart costs one hundred and fifty dollars a day, plus one dollar fifty per cup.",
    "Each cup sells for four dollars. Find the break-even point, and the profit on one hundred cups.",
    "Pause the video and have a go first.",
    "Welcome back. Set four n equal to one hundred and fifty plus one point five n.",
    "Two point five n is one hundred and fifty, so n is sixty cups, which is two hundred and forty dollars.",
    "At one hundred cups, revenue is four hundred and cost is three hundred, so the profit is one hundred dollars."],
  label="Exam-style question", pause=2, els=[
  (0, "up",  '<div class="qbox"><span class="tag small">Exam-style</span><span class="qtext">A coffee cart costs $150 a day plus $1.50 a cup. Cups sell for $4. Find the break-even point and the profit on 100 cups.</span></div>', None, ""),
  (3, "pen", L(1, '4n = 150 + 1.5n', "wl s"), "Set four n", ""),
  (4, "pen", L(2, '2.5n = 150, n = 60', "wl s"), "Two point five", ""),
  (4, "pen", L(3, '60 cups, $240', "wl s"), "sixty cups", ""),
  (5, "pen", L(4, hl('P = 400 − 300 = $100'), "wl s"), "At one hundred", ""),]))
SCENES.append(dict(padtop=170, beats=[
    "So, write cost and revenue as lines, set them equal, and remember that profit is revenue minus cost.",
    "Next up in the playlist is piecewise and step graphs.",
    "And if you want more practice questions like these, the Show Your Working study guide for your course is linked below. See you in the next one."],
  label="Summary", layout="center", els=[
  (0, "up",  '<div class="srow"><span class="eq">1</span><span class="sm">C = fixed + variable</span></div>', "cost and revenue", ""),
  (0, "up",  '<div class="srow"><span class="eq pn">2</span><span class="sm">break-even: R = C</span></div>', "set them equal", ""),
  (0, "up",  '<div class="srow"><span class="eq mr">3</span><span class="sm">P = R − C</span></div>', "minus cost", ""),
  (1, "stamp", '<div class="tag gap">Next up: Step graphs →</div>', None, ""),]))

YT = dict(
    title="Break-Even Analysis: Cost, Revenue and Profit",
    hook="How to model cost and revenue as straight lines, find the break-even point, read profit and loss regions and use a spreadsheet.",
    chapters=["40 sold. Profit?", "Cost and revenue models", "Finding the break-even point", "Reading the graph",
              "Spreadsheet version", "Target profit", "Common mistakes that cost marks", "Exam-style question", "Summary"],
    covered=["Cost and revenue as linear models", "The break-even point", "Profit and loss regions", "Spreadsheet tables", "Target profit"],
    assumes="linear equations and straight-line graphs",
    problems=[(2, "Find the break-even point for C = 600 + 8n and R = 20n."), (7, "Find the break-even point and profit for a coffee cart.")],
    tags=["break even analysis", "break even point", "cost revenue profit", "linear modelling", "linear equations", "profit and loss",
          "simultaneous equations", "general maths"],
    hashtags=["maths", "algebra", "breakeven"],
)
THUMB = dict(title_a="BREAK ", title_b="EVEN", pen="$8 to make, $20 to sell",
             head="PROFIT <span class=\"hlwrap\">YET?<b></b></span>", stamp_big="50", stamp_small="shirts")
SHORTS = [dict(title="Sold 40 shirts and still losing money", scenes=[0, 1, 2], caption_hook="Count the set-up cost.")]
