"""Annuities: future value (saving with regular deposits) (FIN13)."""
from lib import TICK, CROSS, hl, strike, frac, num, table, plot

ID = "FIN13"
TITLE = "Annuities: future value (saving with regular deposits)"
FOOTER = "Financial maths"
def L(n, t, c="wl"): return '<div class="%s">' % c + num(n) + '<span class="pen">' + t + '</span></div>'
def P(t, c="pen huge"): return '<div class="%s">%s</div>' % (c, t)
def mono(t): return '<div class="mono">%s</div>' % t
def bad(t): return '<div class="mrow"><div class="wrong">' + CROSS + '<span class="pen">' + strike(t) + '</span></div></div>'
def good(t): return '<div class="mrow"><div class="right">' + TICK + '<span class="pen">' + t + '</span></div></div>'
def srow(a, b, c=""): return '<div class="srow"><span class="eq %s">%s</span><span class="sm">%s</span></div>' % (c, a, b)
SIGN = "And if you want more practice questions like these, the Show Your Working study guide for your course is linked below. See you in the next one."

FV = '<div class="pen big">FV = M × ' + frac("(1 + r)<sup>n</sup> − 1", "r") + '</div>'
SCENES = []
SCENES.append(dict(padtop=90, beats=["You put one hundred dollars away every month for ten years, earning six percent a year, compounded monthly. How much do you end up with?",
    "You deposit twelve thousand dollars. But that's not the answer.",
    "It's over sixteen thousand. By the end of this video you'll calculate it in one line, and work backwards to a savings target."],
  label="The hook", layout="center", els=[
  (0, "up",  mono("Financial maths · annuities"), None, ""),
  (0, "pen", P("$100 a month · 10 years · 6% p.a.", "pen big"), "one hundred dollars away", ""),
  (1, "pen", P(strike("$12 000")), "twelve thousand", ""),
  (2, "stamp", '<div class="tag">Over $16 000.</div>', "over sixteen thousand", ""),]))
SCENES.append(dict(padtop=60, beats=["An annuity is a series of equal payments made at regular times. Here, each one is paid at the end of its period.",
    "Take one thousand dollars at the end of each year for three years, at five percent.",
    "The first deposit earns interest for two years, so it grows to one thousand one hundred and two dollars fifty.",
    "The second earns one year: one thousand and fifty. The third earns nothing yet: one thousand.",
    "Add them: three thousand one hundred and fifty two dollars fifty. That total is the future value."],
  label="The idea", els=[
  (0, "up",  mono("Equal payments, regular times"), None, ""),
  (1, "up",  '<div class="sm">$1000 at the end of each year · 3 years · 5%</div>', "Take one thousand", ""),
  (2, "pen", L(1, "1000 × 1.05² = 1102.50"), "first deposit", ""),
  (3, "pen", L(2, "1000 × 1.05 = 1050"), "second earns", ""),
  (3, "pen", L(3, "1000 = 1000"), "third earns", ""),
  (4, "pen", L(4, "future value = " + hl("$3152.50")), "Add them", ""),]))
SCENES.append(dict(padtop=80, beats=["Adding one by one is slow for a hundred payments, so there's a formula.",
    "Future value equals M, times the bracket one plus r to the power n, minus one, all divided by r.",
    "M is the payment, r is the interest rate per period, and n is the number of payments.",
    "Check it on our three deposits. One point zero five cubed, minus one, divided by point zero five, is three point one five two five. Times one thousand gives three thousand one hundred and fifty two dollars fifty."],
  label="The formula", els=[
  (0, "up",  mono("The formula"), None, ""),
  (1, "pen", FV, "Future value equals", ""),
  (2, "pen", L(1, "M payment · r rate per period · n payments"), "M is the payment", ""),
  (3, "pen", L(2, "1000 × 3.1525 = " + hl("$3152.50") + " ✓"), "Check it", ""),]))
SCENES.append(dict(padtop=60, beats=["Back to the hook. The payments are monthly, so work in months.",
    "r is six percent divided by twelve, which is zero point zero zero five. n is ten times twelve, which is one hundred and twenty.",
    "Future value is one hundred times the bracket one point zero zero five to the power one hundred and twenty, minus one, over zero point zero zero five.",
    "That's sixteen thousand three hundred and eighty seven dollars and ninety three cents. Over four thousand of it is interest."],
  label="Back to the hook", els=[
  (0, "up",  mono("Monthly → work in months"), None, ""),
  (1, "pen", L(1, "r = 0.06 ÷ 12 = 0.005 · n = 120"), "r is six percent", ""),
  (2, "pen", L(2, "FV = 100 × (1.005<sup>120</sup> − 1) ÷ 0.005"), "Future value is", ""),
  (3, "pen", L(3, "FV = " + hl("$16 387.93")), "That's sixteen thousand", ""),
  (3, "stamp", '<div class="answer">' + hl("interest $4387.93") + '</div>', "is interest", ""),]))
SCENES.append(dict(padtop=70, beats=["Another one. Five hundred dollars each quarter, four percent a year compounded quarterly, for five years.",
    "r is point zero one, and n is twenty.",
    "Future value is five hundred times one point zero one to the power twenty, minus one, over point zero one.",
    "That's eleven thousand and nine dollars fifty."],
  label="Example: quarterly", els=[
  (0, "up",  mono("$500 a quarter · 4% p.a. · 5 years"), None, ""),
  (1, "pen", L(1, "r = 0.01 · n = 20"), "r is point zero one", ""),
  (2, "pen", L(2, "FV = 500 × (1.01<sup>20</sup> − 1) ÷ 0.01"), "Future value is five", ""),
  (3, "pen", L(3, "FV = " + hl("$11 009.50")), "eleven thousand", ""),]))
SCENES.append(dict(padtop=60, beats=["Now work backwards. You want twenty thousand dollars in four years. Deposits are monthly, at six percent a year compounded monthly.",
    "r is point zero zero five and n is forty eight.",
    "The bracket part, divided by r, is about fifty four point zero nine eight.",
    "So M times fifty four point zero nine eight equals twenty thousand. Divide: you need to save three hundred and sixty nine dollars seventy a month."],
  label="Finding the payment", els=[
  (0, "up",  mono("Target $20 000 in 4 years"), None, ""),
  (1, "pen", L(1, "r = 0.005 · n = 48"), "n is forty eight", ""),
  (2, "pen", L(2, "(1.005<sup>48</sup> − 1) ÷ 0.005 ≈ 54.098"), "bracket part", ""),
  (3, "pen", L(3, "M = 20 000 ÷ 54.098"), "Divide", ""),
  (3, "stamp", '<div class="answer">' + hl("$369.70 a month") + '</div>', "three hundred and sixty nine", ""),]))
SCENES.append(dict(padtop=110, beats=["Now, the mistakes that cost marks.", 'Mistake one. Using the yearly rate with monthly payments.', 'Match them. Monthly payments need the monthly rate, and n counts months.', 'Mistake two. Using the compound interest formula for one lump sum on a regular deposit.', 'P times one plus r to the n is for a single deposit. Regular payments need the annuity formula.'],
  label="Mistakes that cost marks", layout="mistakes", els=[
  (0, "up",  '<div class="mid mr">Mistakes that cost marks</div>', None, ""),
  (1, "up",  '<div class="mono gap">Mistake 1 · matching</div>', None, ""),
  (1, "pen", bad('r = 0.06, n = 120'), 'yearly rate with monthly', ""),
  (2, "pen", good('r = 0.005, n = 120'), 'monthly rate', ""),
  (3, "up",  '<div class="mono gap">Mistake 2 · which formula</div>', None, ""),
  (3, "pen", bad('100 × 1.005<sup>120</sup>'), 'lump sum on a regular', ""),
  (4, "pen", good('100 × (1.005<sup>120</sup> − 1) ÷ 0.005'), 'need the annuity formula', ""),]))
SCENES.append(dict(padtop=40, beats=["Here's an exam style question. Mia deposits two hundred and fifty dollars at the end of each month into an account paying four point eight percent a year, compounded monthly, for six years. Part a. Find the future value. Part b. How much interest does she earn?",
    "Pause the video and have a go first.",
    "Welcome back. r is point zero zero four and n is seventy two.",
    "The future value is two hundred and fifty times one point zero zero four to the power seventy two, minus one, over point zero zero four. That's twenty thousand eight hundred and eleven dollars ninety six.",
    "Part b. She deposited seventy two lots of two hundred and fifty, which is eighteen thousand. So the interest is two thousand eight hundred and eleven dollars ninety six."],
  label="Exam-style question", pause=1, els=[
  (0, "up",  '<div class="qbox"><span class="tag small">Exam-style</span><span class="qtext">$250 a month, 4.8% p.a. compounded monthly, 6 years. (a) Future value? (b) Interest earned?</span></div>', None, ""),
  (2, "pen", L(1, "r = 0.004 · n = 72", "wl s"), "Welcome back", ""),
  (3, "pen", L(2, "(a) FV = $20 811.96", "wl s"), "That's twenty thousand", ""),
  (4, "pen", L(3, "deposits 72 × 250 = 18 000", "wl s"), "seventy two lots", ""),
  (4, "pen", L(4, "(b) interest = " + hl("$2811.96"), "wl s"), "So the interest", ""),]))
SCENES.append(dict(padtop=150, beats=["So, three things. Match the rate and the number of payments to the payment period. Use the annuity formula for regular deposits. And interest is future value minus everything you put in.",
    "Next up in the playlist is present value of annuities, the maths behind loans and retirement income.", SIGN],
  label="Summary", layout="center", els=[
  (0, "up",  srow("r, n", "per payment period"), "Match the rate", ""),
  (0, "up",  srow("regular", "annuity formula", "pn"), "annuity formula for regular", ""),
  (0, "up",  srow("interest", "FV − deposits", "mr"), "interest is future value", ""),
  (1, "stamp", '<div class="tag gap">Next up: Present value of annuities →</div>', None, ""),]))
YT = dict(title="Future Value of an Annuity: $100 a Month Becomes What?",
    hook="Future value of an annuity: regular deposits with compound interest, the formula, finding the payment to reach a savings target, and interest earned.",
    chapters=["$100 a month for 10 years", "What an annuity is", "The formula", "Back to the hook", "Quarterly deposits", "Finding the payment", "Common mistakes that cost marks", "Exam-style question", "Summary"],
    covered=["Future value of regular deposits", "The annuity formula", "Finding the deposit for a target", "Interest earned"],
    assumes="compound interest",
    problems=[(0, "$100 a month for 10 years at 6% p.a. How much?"), (7, "Find the future value and interest on $250 a month.")],
    tags=["future value of an annuity", "annuity formula", "annuities general maths", "regular deposits", "savings plan maths", "superannuation maths", "compound interest", "financial maths"],
    hashtags=["maths", "financialmaths", "generalmaths"])
THUMB = dict(title_a="FUTURE ", title_b="VALUE", pen="$100 × 120 = ?", head='NOT <span class="hlwrap">$12 000<b></b></span>', stamp_big="16k", stamp_small="in 10 yrs")
SHORTS = [dict(title="$100 a month for 10 years isn't $12,000", scenes=[0, 3], caption_hook="The interest adds over $4000.")]
