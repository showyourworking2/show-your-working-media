"""Annuities: present value (loans and retirement income) (FIN14)."""
from lib import TICK, CROSS, hl, strike, frac, num, table, plot

ID = "FIN14"
TITLE = "Annuities: present value (loans and retirement income)"
FOOTER = "Financial maths"
def L(n, t, c="wl"): return '<div class="%s">' % c + num(n) + '<span class="pen">' + t + '</span></div>'
def P(t, c="pen huge"): return '<div class="%s">%s</div>' % (c, t)
def mono(t): return '<div class="mono">%s</div>' % t
def bad(t): return '<div class="mrow"><div class="wrong">' + CROSS + '<span class="pen">' + strike(t) + '</span></div></div>'
def good(t): return '<div class="mrow"><div class="right">' + TICK + '<span class="pen">' + t + '</span></div></div>'
def srow(a, b, c=""): return '<div class="srow"><span class="eq %s">%s</span><span class="sm">%s</span></div>' % (c, a, b)
SIGN = "And if you want more practice questions like these, the Show Your Working study guide for your course is linked below. See you in the next one."

SCENES = []
SCENES.append(dict(padtop=90, beats=['You can afford two thousand dollars a month for twenty five years, at six percent a year, compounded monthly. How much can you borrow?', "You'll pay back six hundred thousand dollars. But the bank won't lend you that.", "It's about three hundred and ten thousand. By the end of this video you'll find it in one line, and know when a savings balance runs out."],
  label='The hook', layout="center", els=[
  (0, 'up', '<div class="mono">Financial maths · annuities</div>', None, ''),
  (0, 'pen', '<div class="pen big">$2000 a month · 25 years · 6% p.a.</div>', 'two thousand dollars a month', ''),
  (1, 'pen', '<div class="pen huge"><span class="strike">$600 000<i></i></span></div>', 'six hundred thousand', ''),
  (2, 'stamp', '<div class="tag">About $310 000.</div>', 'three hundred and ten', ''),]))
SCENES.append(dict(padtop=60, beats=["Present value is the amount of money today that's worth the same as a set of future payments.", 'Take one thousand dollars paid at the end of each year for three years, at five percent.', 'Money paid later is worth less today, so divide each payment by the growth it misses.', 'The first is worth nine hundred and fifty two dollars thirty eight today. The second, nine hundred and seven dollars three. The third, eight hundred and sixty three dollars eighty four.', "Add them: two thousand seven hundred and twenty three dollars twenty five. That's the present value."],
  label='The idea', els=[
  (0, 'up', '<div class="mono">Worth today of future payments</div>', None, ''),
  (1, 'up', '<div class="sm">$1000 at the end of each year · 3 years · 5%</div>', 'Take one thousand', ''),
  (3, 'pen', '<div class="wl"><span class="num">1</span><span class="pen">1000 ÷ 1.05 = 952.38</span></div>', 'first is worth', ''),
  (3, 'pen', '<div class="wl"><span class="num">2</span><span class="pen">1000 ÷ 1.05² = 907.03</span></div>', 'second, nine', ''),
  (3, 'pen', '<div class="wl"><span class="num">3</span><span class="pen">1000 ÷ 1.05³ = 863.84</span></div>', 'third, eight', ''),
  (4, 'pen', '<div class="wl"><span class="num">4</span><span class="pen">present value = <span class="hlwrap"><span class="hlbar"></span>$2723.25</span></span></div>', 'Add them', ''),]))
SCENES.append(dict(padtop=80, beats=['The formula does that adding for you.', 'Present value equals M, times the bracket one minus one plus r to the power negative n, all divided by r.', 'M is the payment, r is the rate per period, and n is the number of payments.', 'Check it on our three payments. One minus one point zero five to the power negative three, divided by point zero five, is about two point seven two three two five. Times one thousand gives two thousand seven hundred and twenty three dollars twenty five.'],
  label='The formula', els=[
  (0, 'up', '<div class="mono">The formula</div>', None, ''),
  (1, 'pen', '<div class="pen big">PV = M × <span class="frac"><span class="fn">1 − (1 + r)<sup>−n</sup></span><span class="fd">r</span></span></div>', 'Present value equals', ''),
  (2, 'pen', '<div class="wl"><span class="num">1</span><span class="pen">M payment · r rate per period · n payments</span></div>', 'M is the payment', ''),
  (3, 'pen', '<div class="wl"><span class="num">2</span><span class="pen">1000 × 2.72325 = <span class="hlwrap"><span class="hlbar"></span>$2723.25</span> ✓</span></div>', 'Check it', ''),]))
SCENES.append(dict(padtop=60, beats=['Back to the hook. The repayments are monthly, so r is point zero zero five, and n is three hundred.', 'Present value is two thousand times the bracket one minus one point zero zero five to the power negative three hundred, over point zero zero five.', "That's three hundred and ten thousand, four hundred and thirteen dollars seventy three.", 'The other two hundred and ninety thousand or so that you pay is interest.'],
  label='Back to the hook', els=[
  (0, 'up', '<div class="mono">Monthly → work in months</div>', None, ''),
  (0, 'pen', '<div class="wl"><span class="num">1</span><span class="pen">r = 0.005 · n = 300</span></div>', 'n is three hundred', ''),
  (1, 'pen', '<div class="wl"><span class="num">2</span><span class="pen">PV = 2000 × (1 − 1.005<sup>−300</sup>) ÷ 0.005</span></div>', 'Present value is', ''),
  (2, 'pen', '<div class="wl"><span class="num">3</span><span class="pen">PV = <span class="hlwrap"><span class="hlbar"></span>$310 413.73</span></span></div>', 'three hundred and ten thousand', ''),
  (3, 'stamp', '<div class="answer"><span class="hlwrap"><span class="hlbar"></span>interest $289 586.27</span></div>', 'is interest', ''),]))
SCENES.append(dict(padtop=60, beats=['The same formula works for retirement. You start with four hundred thousand dollars, at four point eight percent a year, compounded monthly.', 'You want equal monthly withdrawals for twenty years. So the lump sum is the present value.', 'r is point zero zero four, and n is two hundred and forty.', 'The bracket, divided by r, is about one hundred and fifty four point zero nine three.', 'Divide four hundred thousand by that. You can withdraw two thousand five hundred and ninety five dollars eighty three each month.'],
  label='Retirement income', els=[
  (0, 'up', '<div class="mono">$400 000 · 4.8% p.a. · 20 years</div>', None, ''),
  (2, 'pen', '<div class="wl"><span class="num">1</span><span class="pen">r = 0.004 · n = 240</span></div>', 'two hundred and forty', ''),
  (3, 'pen', '<div class="wl"><span class="num">2</span><span class="pen">(1 − 1.004<sup>−240</sup>) ÷ 0.004 ≈ 154.093</span></div>', 'The bracket', ''),
  (4, 'pen', '<div class="wl"><span class="num">3</span><span class="pen">M = 400 000 ÷ 154.093</span></div>', 'Divide four', ''),
  (4, 'stamp', '<div class="answer"><span class="hlwrap"><span class="hlbar"></span>$2595.83 a month</span></div>', 'You can withdraw', ''),]))
SCENES.append(dict(padtop=60, beats=['Now, when does the money run out? You have one hundred thousand dollars at six percent a year, compounded monthly, and you take one thousand a month.', 'Set the present value to one hundred thousand. One hundred thousand times point zero zero five, divided by one thousand, is point five.', 'So one minus one point zero zero five to the negative n is point five, which means one point zero zero five to the n equals two.', "Solving gives n of about one hundred and thirty nine, which you can find by trying values of n on your calculator. That's one hundred and thirty eight full withdrawals, then a slightly smaller one. About eleven and a half years."],
  label='When the money runs out', els=[
  (0, 'up', '<div class="mono">$100 000 · $1000 a month · 6% p.a.</div>', None, ''),
  (1, 'pen', '<div class="sm">100 000 = 1000 × (1 − 1.005<sup>−n</sup>) ÷ 0.005</div>', 'Set the present value', ''),
  (1, 'pen', '<div class="wl"><span class="num">1</span><span class="pen">1 − 1.005<sup>−n</sup> = 0.5</span></div>', 'is point five', ''),
  (2, 'pen', '<div class="wl"><span class="num">2</span><span class="pen">1.005<sup>n</sup> = 2</span></div>', 'equals two', ''),
  (3, 'pen', '<div class="wl"><span class="num">3</span><span class="pen">n ≈ 138.98 → <span class="hlwrap"><span class="hlbar"></span>139 months</span></span></div>', 'Solving gives', ''),
  (3, 'up', '<div class="sm gap">138 full withdrawals, then a smaller one</div>', 'full withdrawals', ''),]))
SCENES.append(dict(padtop=110, beats=['Now, the mistakes that cost marks.', 'Mistake one. Using the future value formula for a loan.', "A loan is money you get today, so it's a present value.", 'Mistake two. Dropping the negative sign on the power.', 'Present value uses one plus r to the negative n. Check your calculator entry.'],
  label='Mistakes that cost marks', layout="mistakes", els=[
  (0, 'up', '<div class="mid mr">Mistakes that cost marks</div>', None, ''),
  (1, 'up', '<div class="mono gap">Mistake 1 · which formula</div>', None, ''),
  (1, 'pen', '<div class="mrow"><div class="wrong">' + CROSS + '<span class="pen"><span class="strike">borrow = M × ((1 + r)<sup>n</sup> − 1) ÷ r<i></i></span></span></div></div>', 'future value formula', ''),
  (2, 'pen', '<div class="mrow"><div class="right">' + TICK + '<span class="pen">borrow = M × (1 − (1 + r)<sup>−n</sup>) ÷ r</span></div></div>', 'present value', ''),
  (3, 'up', '<div class="mono gap">Mistake 2 · sign</div>', None, ''),
  (3, 'pen', '<div class="mrow"><div class="wrong">' + CROSS + '<span class="pen"><span class="strike">(1 + r)<sup>n</sup> in PV<i></i></span></span></div></div>', 'negative sign', ''),
  (4, 'pen', '<div class="mrow"><div class="right">' + TICK + '<span class="pen">(1 + r)<sup>−n</sup> in PV</span></div></div>', 'negative n', ''),]))
SCENES.append(dict(padtop=40, beats=["Here's an exam style question. Sam borrows eighteen thousand dollars for a car, at seven point two percent a year, compounded monthly, repaid monthly over four years. Part a. Find the monthly repayment. Part b. How much interest does he pay?", 'Pause the video and have a go first.', 'Welcome back. r is point zero zero six and n is forty eight.', 'Divide eighteen thousand by the bracket over r, about forty one point five nine nine. The repayment is four hundred and thirty two dollars seventy.', 'Forty eight payments of four hundred and thirty two dollars seventy is twenty thousand seven hundred and sixty nine dollars sixty. So the interest is two thousand seven hundred and sixty nine dollars sixty.'],
  label='Exam-style question', pause=1, els=[
  (0, 'up', '<div class="qbox"><span class="tag small">Exam-style</span><span class="qtext">Borrow $18 000 at 7.2% p.a. monthly, 4 years. (a) Monthly repayment? (b) Interest paid?</span></div>', None, ''),
  (2, 'pen', '<div class="wl s"><span class="num">1</span><span class="pen">r = 0.006 · n = 48</span></div>', 'Welcome back', ''),
  (3, 'pen', '<div class="wl s"><span class="num">2</span><span class="pen">(a) M = 18 000 ÷ 41.599 = $432.70</span></div>', 'The repayment is', ''),
  (4, 'pen', '<div class="wl s"><span class="num">3</span><span class="pen">total 48 × 432.70 = 20 769.60</span></div>', 'Forty eight payments', ''),
  (4, 'pen', '<div class="wl s"><span class="num">4</span><span class="pen">(b) interest = <span class="hlwrap"><span class="hlbar"></span>$2769.60</span></span></div>', 'So the interest', ''),]))
SCENES.append(dict(padtop=150, beats=['So, three things. Present value is what future payments are worth today. Loans and retirement lump sums are present values. And interest is total payments minus the amount borrowed.', 'Next up in the playlist is interest factor tables, which do the bracket work for you.', 'And if you want more practice questions like these, the Show Your Working study guide for your course is linked below. See you in the next one.'],
  label='Summary', layout="center", els=[
  (0, 'up', '<div class="srow"><span class="eq ">PV</span><span class="sm">worth today</span></div>', 'worth today', ''),
  (0, 'up', '<div class="srow"><span class="eq pn">loans</span><span class="sm">use present value</span></div>', 'Loans and retirement', ''),
  (0, 'up', '<div class="srow"><span class="eq mr">interest</span><span class="sm">payments − amount borrowed</span></div>', 'interest is total', ''),
  (1, 'stamp', '<div class="tag gap">Next up: Interest factor tables →</div>', None, ''),]))
YT = dict(title="Present Value of an Annuity: How Much Can You Borrow?",
    hook="Present value of an annuity: loans, how much you can borrow, retirement withdrawals and when a lump sum runs out.",
    chapters=["$2000 a month: how much can you borrow?", "What present value is", "The formula", "Back to the hook", "Retirement income", "When the money runs out", "Common mistakes that cost marks", "Exam-style question", "Summary"],
    covered=["Present value of regular payments", "Borrowing capacity", "Retirement withdrawals", "When a lump sum runs out"],
    assumes="future value of an annuity",
    problems=[(0, "$2000 a month for 25 years at 6% p.a. How much can you borrow?"), (7, "Find the repayment and interest on an $18 000 car loan.")],
    tags=["present value of an annuity", "annuity formula", "loan repayments", "borrowing capacity", "annuities general maths", "retirement income maths", "financial maths"],
    hashtags=["maths", "financialmaths", "generalmaths"])
THUMB = dict(title_a="PRESENT ", title_b="VALUE", pen="$2000 × 300 = ?", head='NOT <span class="hlwrap">$600 000<b></b></span>', stamp_big="310k", stamp_small="borrow")
SHORTS = [dict(title="Pay $600,000, borrow only $310,000 #maths", scenes=[0, 3], caption_hook="The rest is interest.")]
