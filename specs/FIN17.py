"""Annuity interest-factor tables (FIN17)."""
from lib import TICK, CROSS, hl, strike, frac, num, table, plot

ID = "FIN17"
TITLE = "Annuity interest-factor tables"
FOOTER = "Financial maths"
def L(n, t, c="wl"): return '<div class="%s">' % c + num(n) + '<span class="pen">' + t + '</span></div>'
def P(t, c="pen huge"): return '<div class="%s">%s</div>' % (c, t)
def mono(t): return '<div class="mono">%s</div>' % t
def bad(t): return '<div class="mrow"><div class="wrong">' + CROSS + '<span class="pen">' + strike(t) + '</span></div></div>'
def good(t): return '<div class="mrow"><div class="right">' + TICK + '<span class="pen">' + t + '</span></div></div>'
def srow(a, b, c=""): return '<div class="srow"><span class="eq %s">%s</span><span class="sm">%s</span></div>' % (c, a, b)
SIGN = "And if you want more practice questions like these, the Show Your Working study guide for your course is linked below. See you in the next one."

SCENES = []
SCENES.append(dict(padtop=90, beats=["Five hundred dollars a quarter for three years, at eight percent a year, compounded quarterly. What's it worth?", 'No long formula. No powers.', "One number from a table, one multiplication: six thousand seven hundred and six dollars. By the end of this video you'll read these tables forwards and backwards."],
  label='The hook', layout="center", els=[
  (0, 'up', '<div class="mono">Financial maths · annuities</div>', None, ''),
  (0, 'pen', '<div class="pen big">$500 a quarter · 3 years · 8% p.a.</div>', 'Five hundred dollars', ''),
  (1, 'stamp', '<div class="tag">No formula.</div>', 'No powers', ''),
  (2, 'pen', '<div class="pen huge"><span class="hlwrap"><span class="hlbar"></span>$6706</span></div>', 'six thousand seven hundred', ''),]))
SCENES.append(dict(padtop=60, beats=['This is a future value table. Each number is what a payment of one dollar per period grows to.', 'Rows are the number of periods, n. Columns are the interest rate per period.', "So to get your annuity's value, multiply the factor by your payment."],
  label='Future value table', els=[
  (0, 'up', '<div class="mono">Future value factors · $1 per period</div>', None, ''),
  (0, 'up', '<table class="tbl"><tr><th>n</th><th>1%</th><th>1.5%</th><th>2%</th></tr><tr><td>4</td><td>4.060</td><td>4.091</td><td>4.122</td></tr><tr><td>8</td><td>8.286</td><td>8.433</td><td>8.583</td></tr><tr><td>12</td><td>12.683</td><td>13.041</td><td>13.412</td></tr></table>', None, ''),
  (2, 'pen', '<div class="pen big">FV = payment × factor</div>', 'multiply the factor', ''),]))
SCENES.append(dict(padtop=60, beats=['Back to the hook. Payments are quarterly, so divide the yearly rate by four. Eight percent becomes two percent per quarter.', 'Three years of quarters is twelve periods.', 'Go to the row for twelve and the column for two percent. The factor is thirteen point four one two.', 'Five hundred times thirteen point four one two is six thousand seven hundred and six dollars.', 'You put in six thousand, so the interest is seven hundred and six dollars.'],
  label='Back to the hook', els=[
  (0, 'up', '<div class="mono">$500 a quarter · 3 years · 8% p.a.</div>', None, ''),
  (0, 'pen', '<div class="wl"><span class="num">1</span><span class="pen">r = 8% ÷ 4 = 2%</span></div>', 'per quarter', ''),
  (1, 'pen', '<div class="wl"><span class="num">2</span><span class="pen">n = 3 × 4 = 12</span></div>', 'twelve periods', ''),
  (2, 'pen', '<div class="wl"><span class="num">3</span><span class="pen">factor = 13.412</span></div>', 'The factor', ''),
  (3, 'pen', '<div class="wl"><span class="num">4</span><span class="pen">FV = 500 × 13.412 = <span class="hlwrap"><span class="hlbar"></span>$6706</span></span></div>', 'Five hundred times', ''),
  (4, 'stamp', '<div class="answer"><span class="hlwrap"><span class="hlbar"></span>interest $706</span></div>', 'the interest is', ''),]))
SCENES.append(dict(padtop=60, beats=['Now backwards. You want ten thousand dollars in two years, saving quarterly at six percent a year, compounded quarterly.', 'The rate per quarter is one point five percent, and there are eight periods.', 'The factor is eight point four three three.', 'This time, divide. Ten thousand divided by eight point four three three is one thousand one hundred and eighty five dollars eighty two a quarter.'],
  label='Finding the payment', els=[
  (0, 'up', '<div class="mono">Target $10 000 · 2 years · 6% p.a. quarterly</div>', None, ''),
  (0, 'up', '<table class="tbl"><tr><th>n</th><th>1%</th><th>1.5%</th><th>2%</th></tr><tr><td>4</td><td>4.060</td><td>4.091</td><td>4.122</td></tr><tr><td>8</td><td>8.286</td><td>8.433</td><td>8.583</td></tr><tr><td>12</td><td>12.683</td><td>13.041</td><td>13.412</td></tr></table>', None, ''),
  (1, 'pen', '<div class="wl"><span class="num">1</span><span class="pen">r = 1.5% · n = 8</span></div>', 'eight periods', ''),
  (2, 'pen', '<div class="wl"><span class="num">2</span><span class="pen">factor = 8.433</span></div>', 'The factor', ''),
  (3, 'pen', '<div class="wl"><span class="num">3</span><span class="pen">payment = 10 000 ÷ 8.433</span></div>', 'divide', ''),
  (3, 'stamp', '<div class="answer"><span class="hlwrap"><span class="hlbar"></span>$1185.82 a quarter</span></div>', 'a quarter', ''),]))
SCENES.append(dict(padtop=60, beats=['For loans, you need the present value table. Each number is what one dollar per period is worth today.', 'A fifteen thousand dollar loan, repaid monthly over one year, at twelve percent a year, compounded monthly.', "That's one percent a month for twelve months. The factor is eleven point two five five.", 'Divide the loan by the factor. Fifteen thousand divided by eleven point two five five is one thousand three hundred and thirty two dollars seventy four a month.'],
  label='Present value table', els=[
  (0, 'up', '<div class="mono">Present value factors · $1 per period</div>', None, ''),
  (0, 'up', '<table class="tbl"><tr><th>n</th><th>1%</th><th>1.5%</th><th>2%</th></tr><tr><td>4</td><td>3.902</td><td>3.854</td><td>3.808</td></tr><tr><td>8</td><td>7.652</td><td>7.486</td><td>7.325</td></tr><tr><td>12</td><td>11.255</td><td>10.908</td><td>10.575</td></tr></table>', None, ''),
  (1, 'up', '<div class="sm">$15 000 · monthly · 1 year · 12% p.a. monthly</div>', 'fifteen thousand', ''),
  (2, 'pen', '<div class="wl"><span class="num">1</span><span class="pen">r = 1%, n = 12 → 11.255</span></div>', 'The factor', ''),
  (3, 'pen', '<div class="wl"><span class="num">2</span><span class="pen">15 000 ÷ 11.255 = <span class="hlwrap"><span class="hlbar"></span>$1332.74</span></span></div>', 'Divide the loan', ''),]))
SCENES.append(dict(padtop=110, beats=['Now, the mistakes that cost marks.', 'Mistake one. Using the yearly rate and the number of years.', 'Convert both to the payment period first.', 'Mistake two. Using the future value table for a loan.', 'A loan is money now, so use the present value table.'],
  label='Mistakes that cost marks', layout="mistakes", els=[
  (0, 'up', '<div class="mid mr">Mistakes that cost marks</div>', None, ''),
  (1, 'up', '<div class="mono gap">Mistake 1 · the rate</div>', None, ''),
  (1, 'pen', '<div class="mrow"><div class="wrong">' + CROSS + '<span class="pen"><span class="strike">r = 8%, n = 3<i></i></span></span></div></div>', 'yearly rate', ''),
  (2, 'pen', '<div class="mrow"><div class="right">' + TICK + '<span class="pen">r = 2%, n = 12</span></div></div>', 'payment period', ''),
  (3, 'up', '<div class="mono gap">Mistake 2 · which table</div>', None, ''),
  (3, 'pen', '<div class="mrow"><div class="wrong">' + CROSS + '<span class="pen"><span class="strike">loan → future value table<i></i></span></span></div></div>', 'future value table for a loan', ''),
  (4, 'pen', '<div class="mrow"><div class="right">' + TICK + '<span class="pen">loan → present value table</span></div></div>', 'present value table', ''),]))
SCENES.append(dict(padtop=30, beats=["Here's an exam style question. Priya borrows twenty thousand dollars at eight percent a year, compounded quarterly, and repays it quarterly over three years. Use the table. Part a. Find the repayment. Part b. Find the total interest.", 'Pause the video and have a go first.', 'Welcome back. The rate is two percent and n is twelve, so the factor is ten point five seven five.', 'Twenty thousand divided by ten point five seven five is one thousand eight hundred and ninety one dollars twenty five.', 'Twelve repayments total twenty two thousand six hundred and ninety five dollars. So the interest is two thousand six hundred and ninety five dollars.'],
  label='Exam-style question', pause=1, els=[
  (0, 'up', '<div class="qbox"><span class="tag small">Exam-style</span><span class="qtext">$20 000 at 8% p.a. quarterly, 3 years. (a) Repayment? (b) Total interest?</span></div>', None, ''),
  (0, 'up', '<table class="tbl"><tr><th>n</th><th>1%</th><th>1.5%</th><th>2%</th></tr><tr><td>4</td><td>3.902</td><td>3.854</td><td>3.808</td></tr><tr><td>8</td><td>7.652</td><td>7.486</td><td>7.325</td></tr><tr><td>12</td><td>11.255</td><td>10.908</td><td>10.575</td></tr></table>', None, ''),
  (2, 'pen', '<div class="wl s"><span class="num">1</span><span class="pen">r = 2%, n = 12 → 10.575</span></div>', 'Welcome back', ''),
  (3, 'pen', '<div class="wl s"><span class="num">2</span><span class="pen">(a) 20 000 ÷ 10.575 = $1891.25</span></div>', 'divided by', ''),
  (4, 'pen', '<div class="wl s"><span class="num">3</span><span class="pen">12 × 1891.25 = 22 695</span></div>', 'Twelve repayments', ''),
  (4, 'pen', '<div class="wl s"><span class="num">4</span><span class="pen">(b) interest = <span class="hlwrap"><span class="hlbar"></span>$2695</span></span></div>', 'So the interest', ''),]))
SCENES.append(dict(padtop=150, beats=['So, three things. Match the rate and periods to the payments. Multiply the factor to find a value. Divide by the factor to find a payment.', 'Next up is perpetuities, a balance that pays out forever.', 'And if you want more practice questions like these, the Show Your Working study guide for your course is linked below. See you in the next one.'],
  label='Summary', layout="center", els=[
  (0, 'up', '<div class="srow"><span class="eq ">r, n</span><span class="sm">per payment period</span></div>', 'Match the rate', ''),
  (0, 'up', '<div class="srow"><span class="eq pn">×</span><span class="sm">to find the value</span></div>', 'Multiply', ''),
  (0, 'up', '<div class="srow"><span class="eq mr">÷</span><span class="sm">to find the payment</span></div>', 'Divide by', ''),
  (1, 'stamp', '<div class="tag gap">Next up: Perpetuities →</div>', None, ''),]))
YT = dict(title="Annuity Tables: Future and Present Value in One Step",
    hook="How to read annuity interest factor tables: future value, present value, finding the payment and loan repayments without the formula.",
    chapters=["$500 a quarter for 3 years", "The future value table", "Back to the hook", "Finding the payment", "The present value table", "Common mistakes that cost marks", "Exam-style question", "Summary"],
    covered=["Reading future value factors", "Finding the payment", "Present value factors", "Loan repayments"],
    assumes="compound interest",
    problems=[(0, "$500 a quarter for 3 years at 8% p.a. What is it worth?"), (6, "Find the repayment and interest on a $20 000 loan.")],
    tags=["annuity tables", "interest factor tables", "future value table", "present value table", "maths standard 2", "annuities", "financial maths"],
    hashtags=["maths", "financialmaths", "mathsstandard"])
THUMB = dict(title_a="ANNUITY ", title_b="TABLES", pen="500 × 13.412", head='ONE <span class="hlwrap">STEP<b></b></span>', stamp_big="$6706", stamp_small="3 years")
SHORTS = [dict(title="Annuity value with one multiplication", scenes=[0, 2], caption_hook="Read the table, then multiply.")]
