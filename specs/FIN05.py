"""Buying on terms, buy now pay later and credit cards (FIN05)."""
from lib import TICK, CROSS, hl, strike, num, frac, table

ID = "FIN05"
TITLE = "Buying on terms, BNPL and credit cards"
FOOTER = "Financial maths"

def L(n, t, c="wl"): return '<div class="%s">' % c + num(n) + '<span class="pen">' + t + '</span></div>'
def P(t, c="pen huge"): return '<div class="%s">%s</div>' % (c, t)
def head(t): return '<div class="mono">%s</div>' % t
def big(t): return '<div class="big gap">' + hl(t) + '</div>'
def tag(t): return '<div class="tag gap">%s</div>' % t
def ans(t): return '<div class="answer">' + hl(t) + '</div>'
def res(t, ok=True): return '<div class="res">' + (TICK if ok else CROSS) + '<span class="sm">' + t + '</span></div>'
def wrong(t): return '<div class="mrow"><div class="wrong">' + CROSS + '<span class="pen">' + strike(t) + '</span></div></div>'
def right(t): return '<div class="mrow"><div class="right">' + TICK + '<span class="pen">' + t + '</span></div></div>'

NEXT = ("Next up is annuities, where you'll see what happens when you save with regular deposits instead. "
        "And if you want more practice questions like these, the Show Your Working study guide for your course is linked below. See you in the next one.")

SCENES = []
# 0 hook
SCENES.append(dict(padtop=140, beats=[
    "Same TV. Two ways to pay. One thousand, two hundred dollars cash today.",
    "Or a one hundred and twenty dollar deposit, then fifty dollars a week for twenty four weeks. No big payment at all.",
    "Which one costs more? And what interest rate are you really paying? By the end of this video, you'll work it out in under a minute."],
  label="The hook", layout="center", els=[
  (0, "up",  head('Same TV · two ways to pay'), None, ""),
  (0, "pen", P('Cash: $1200'), "cash today", ""),
  (1, "pen", P('$120 deposit + $50/week × 24 weeks', 'pen mid'), "deposit", ""),
  (2, "stamp", tag('Which costs more?'), "Which one", ""),
  (2, "up",  head('…and what interest rate is that?'), "what interest rate", ""),]))
# 1 the idea
SCENES.append(dict(padtop=150, beats=[
    "Buying on terms means you pay a deposit now, then regular repayments until it's paid off.",
    "The total you pay is the deposit, plus the repayment times the number of repayments.",
    "The interest is the total you pay, minus the cash price. That's the extra it costs you to borrow.",
    "And the amount you actually borrowed is the cash price, minus the deposit. Keep that one in mind. We'll need it later."],
  label="The idea", layout="center", els=[
  (0, "up",  head('Buying on terms'), None, ""),
  (1, "pen", P('Total paid = deposit + repayment × number', 'pen mid'), "deposit, plus", ""),
  (2, "pen", P('Interest = total paid − cash price', 'pen mid'), "minus the cash price", ""),
  (3, "pen", P('Amount borrowed = cash price − deposit', 'pen mid'), "actually borrowed", ""),
  (3, "up",  '<div class="sm gap">' + hl('borrowed') + ' ≠ cash price</div>', "Keep that one", ""),]))
# 2 example 1: terms
SCENES.append(dict(padtop=120, beats=[
    "Let's try one. A fridge has a cash price of two thousand, four hundred dollars. On terms, it's a ten percent deposit, then one hundred and ten dollars a month for two years.",
    "First, the deposit. Ten percent of two thousand, four hundred is two hundred and forty dollars.",
    "Two years of monthly repayments is twenty four repayments. Twenty four times one hundred and ten is two thousand, six hundred and forty dollars.",
    "So the total paid is two hundred and forty, plus two thousand, six hundred and forty. That's two thousand, eight hundred and eighty dollars.",
    "Take away the cash price, and the interest is four hundred and eighty dollars. That's the cost of not paying up front."],
  label="Example 1: buying on terms", els=[
  (0, "up",  head('Example 1 · fridge on terms'), None, ""),
  (0, "up",  '<div class="sm">Cash $2400 · 10% deposit · $110/month for 2 years</div>', "cash price", ""),
  (1, "pen", L(1, 'Deposit = 10% × 2400 = $240'), "Ten percent of", ""),
  (2, "pen", L(2, 'Repayments = 24 × 110 = $2640'), "Twenty four times", ""),
  (3, "pen", L(3, 'Total = 240 + 2640 = $2880'), "So the total", ""),
  (4, "pen", L(4, 'Interest = 2880 − 2400 = ' + hl('$480')), "Take away", ""),]))
# 3 example 2: BNPL
SCENES.append(dict(padtop=120, beats=[
    "Now buy now, pay later. Headphones cost three hundred and sixty dollars, paid in four equal fortnightly instalments. The first one is paid on the day you buy.",
    "Three hundred and sixty divided by four is ninety dollars per instalment. There's no interest, so if you pay on time, it costs exactly three hundred and sixty.",
    "The catch is the fees. Say there's a ten dollar late fee for each missed payment, and you miss two.",
    "That's twenty dollars in fees, so the headphones cost three hundred and eighty dollars.",
    "Twenty out of three hundred and sixty is about five point six percent extra, and that's for just six weeks. No interest doesn't always mean no cost."],
  label="Example 2: buy now, pay later", els=[
  (0, "up",  head('Example 2 · buy now, pay later'), None, ""),
  (0, "up",  '<div class="sm">$360 · 4 fortnightly instalments · first one today</div>', "four equal", ""),
  (1, "pen", L(1, '360 ÷ 4 = $90 each'), "divided by four", ""),
  (2, "pen", L(2, 'Late fees = 2 × $10 = $20'), "Say there's", ""),
  (3, "pen", L(3, 'Total = 360 + 20 = ' + hl('$380')), "so the headphones", ""),
  (4, "pen", L(4, '20 ÷ 360 × 100% ≈ 5.6% extra'), "Twenty out of", ""),]))
# 4 example 3: credit card
SCENES.append(dict(padtop=90, beats=[
    "Last one: a credit card. You spend one thousand, five hundred dollars. The card charges twenty percent per annum, compounding daily.",
    "Many cards give an interest-free period if you pay the whole balance by the due date. In this question you don't, so interest is charged for thirty days.",
    "The daily rate is twenty percent divided by three hundred and sixty five. Use the compound interest formula. A equals one thousand, five hundred, times one plus point two over three six five, all to the power of thirty.",
    "That's one thousand, five hundred and twenty four dollars and eighty five cents.",
    "So the interest for the month is twenty four dollars and eighty five cents. Keep the daily rate as a fraction in your calculator. Rounding it early changes the cents."],
  label="Example 3: credit card interest", els=[
  (0, "up",  head('Example 3 · credit card'), None, ""),
  (0, "up",  '<div class="sm">$1500 · 20% p.a. · compounding daily · 30 days</div>', "You spend", ""),
  (2, "pen", L(1, 'daily rate = 0.2 ÷ 365'), "The daily rate", ""),
  (2, "pen", L(2, 'A = 1500(1 + 0.2/365)<sup>30</sup>'), "A equals", ""),
  (3, "pen", L(3, '= $1524.85'), "That's one thousand", ""),
  (4, "pen", L(4, 'Interest = 1524.85 − 1500 = ' + hl('$24.85')), "So the interest", ""),]))
# 5 back to the hook
SCENES.append(dict(padtop=60, beats=[
    "Now back to the TV. A one hundred and twenty dollar deposit, then fifty dollars a week for twenty four weeks.",
    "Total paid is one hundred and twenty, plus fifty times twenty four, which is one thousand, three hundred and twenty dollars.",
    "So the interest is one thousand, three hundred and twenty, minus one thousand, two hundred. One hundred and twenty dollars.",
    "Now the real rate. You only borrowed one thousand and eighty dollars, because you paid the deposit. And you borrowed it for twenty four weeks, which is twenty four over fifty two of a year.",
    "Use I equals P r n, and rearrange for r. r equals one hundred and twenty, divided by the product of one thousand and eighty and twenty four over fifty two.",
    "That's about zero point two four one. About twenty four point one percent per annum, flat rate. So cash wins by one hundred and twenty dollars."],
  label="Back to the hook", els=[
  (0, "up",  head('Back to the TV'), None, ""),
  (1, "pen", L(1, 'Total = 120 + 50 × 24 = $1320'), "Total paid", ""),
  (2, "pen", L(2, 'Interest = 1320 − 1200 = $120'), "So the interest", ""),
  (3, "pen", L(3, 'Borrowed = 1200 − 120 = $1080, n = 24/52'), "You only borrowed", ""),
  (4, "pen", L(4, 'r = I ÷ (Pn) = 120 ÷ (1080 × 24/52)'), "Use I equals", ""),
  (5, "stamp", ans('r ≈ 0.241 ≈ 24.1% p.a. flat'), "That's about", ""),
  (5, "up",  res('Cash is cheaper by $120'), "So cash wins", ""),]))
# 6 mistakes
SCENES.append(dict(padtop=110, beats=[
    "Now, the mistakes that cost marks.",
    "Mistake one. Fifty dollars times twenty four is one thousand, two hundred, the same as the cash price. So it's interest free, right?",
    "Wrong. You forgot the deposit. Total paid is one hundred and twenty, plus one thousand, two hundred. That's one thousand, three hundred and twenty dollars.",
    "Mistake two. Finding the rate with the cash price. One hundred and twenty out of one thousand, two hundred, over a whole year, gives ten percent.",
    "You didn't borrow the deposit, and it wasn't a whole year. Use the amount borrowed, one thousand and eighty, and n equals twenty four over fifty two."],
  label="Mistakes that cost marks", layout="mistakes", els=[
  (0, "up",  '<div class="mid mr">Mistakes that cost marks</div>', None, ""),
  (1, "up",  '<div class="mono gap">Mistake 1 · forgetting the deposit</div>', None, ""),
  (1, "pen", wrong('50 × 24 = $1200, interest free'), "Fifty dollars times", ""),
  (2, "pen", right('120 + 50 × 24 = $1320'), "You forgot", ""),
  (3, "up",  '<div class="mono gap">Mistake 2 · the wrong P and n</div>', None, ""),
  (3, "pen", wrong('r = 120 ÷ (1200 × 1) = 10%'), "Finding the rate", ""),
  (4, "pen", right('r = 120 ÷ (1080 × 24/52) ≈ 24.1%'), "Use the amount", ""),]))
# 7 exam-style
SCENES.append(dict(padtop=0, beats=[
    "Here's an exam style question to finish. A laptop costs nine hundred dollars. Option A: a credit card at eighteen percent per annum, compounding daily, paid off in full after sixty days. Option B: a ninety dollar deposit, then forty dollars a week for twenty four weeks. Option C: buy now, pay later, four payments of two hundred and twenty five dollars, with one ten dollar late fee. Which option is cheapest?",
    "Pause the video and have a go first.",
    "Welcome back. Option A. Nine hundred, times one plus point one eight over three six five, to the power of sixty. That's nine hundred and twenty seven dollars and two cents.",
    "Option B. Ninety, plus forty times twenty four. That's ninety plus nine hundred and sixty, which is one thousand and fifty dollars.",
    "Option C. Four times two hundred and twenty five is nine hundred, plus the ten dollar fee. Nine hundred and ten dollars.",
    "So option C is cheapest at nine hundred and ten dollars, then A, and B costs one hundred and fifty dollars more than the cash price."],
  label="Exam-style question", pause=1, els=[
  (0, "up",  '<div class="qbox"><span class="tag small">Exam-style</span><span class="qtext">A $900 laptop. A: credit card, 18% p.a. compounding daily, paid in full after 60 days. B: $90 deposit + $40/week for 24 weeks. C: BNPL 4 × $225 with one $10 late fee. Which is cheapest?</span></div>', None, ""),
  (2, "pen", L(1, 'A = 900(1 + 0.18/365)<sup>60</sup> = $927.02', 'wl s'), "Option A", ""),
  (3, "pen", L(2, 'B = 90 + 40 × 24 = $1050', 'wl s'), "Option B", ""),
  (4, "pen", L(3, 'C = 4 × 225 + 10 = $910', 'wl s'), "Option C", ""),
  (5, "stamp", ans('C is cheapest: $910'), "So option C", ""),]))
# 8 summary
SCENES.append(dict(padtop=150, beats=[
    "So, three ways to pay later. Terms: deposit plus repayments, minus the cash price, is the interest. Buy now, pay later: watch the fees. Credit cards: compound interest, using a daily rate.",
    NEXT],
  label="Summary", layout="center", els=[
  (0, "up",  '<div class="srow"><span class="eq">Terms</span><span class="sm">interest = deposit + repayments − cash price</span></div>', "Terms", ""),
  (0, "up",  '<div class="srow"><span class="eq pn">BNPL</span><span class="sm">no interest, but watch the fees</span></div>', "watch the fees", ""),
  (0, "up",  '<div class="srow"><span class="eq mr">Card</span><span class="sm">A = P(1 + r/365)<sup>days</sup></span></div>', "Credit cards", ""),
  (1, "stamp", tag('Next up: Annuities (future value) →'), None, ""),]))

# --- packaging -------------------------------------------------------------
YT = dict(
    title="Buying on Terms, BNPL and Credit Cards: 3 Ways Compared",
    hook="How to work out the total cost and interest when buying on terms, the real cost of buy now pay later fees, and credit card interest compounding daily. Then compare payment methods to find the cheapest.",
    chapters=["Which way costs more?", "How buying on terms works", "Example 1: buying on terms",
              "Example 2: buy now, pay later fees", "Example 3: credit card interest", "Back to the TV: the real interest rate",
              "Common mistakes that cost marks", "Exam-style question: which is cheapest?", "Summary"],
    covered=["Deposits, repayments, total cost and interest when buying on terms",
             "Finding the flat interest rate from I = Prn using the amount borrowed",
             "Buy now, pay later instalments and late fees",
             "Credit card interest compounding daily",
             "Comparing payment methods"],
    assumes="percentages, simple interest and compound interest",
    problems=[(2, "A $2400 fridge: 10% deposit, then $110 a month for 2 years. Find the interest."),
              (3, "$360 in 4 BNPL instalments with two $10 late fees. Find the total cost."),
              (4, "$1500 on a credit card at 20% p.a. compounding daily for 30 days. Find the interest."),
              (5, "$120 deposit then $50 a week for 24 weeks on a $1200 TV. Find the flat interest rate."),
              (7, "Which is cheapest: credit card, terms or BNPL for a $900 laptop?")],
    tags=["buying on terms", "buy now pay later", "credit card interest", "flat rate interest", "deposit and repayments",
          "financial maths", "maths standard managing money", "SACE general maths", "compound interest daily"],
    hashtags=["maths", "financialmaths", "creditcards"],
)
THUMB = dict(title_a="BUY NOW ", title_b="PAY LATER", pen="$120 + $50 × 24",
             head="REALLY <span class=\"hlwrap\">24%?<b></b></span>", stamp_big="$", stamp_small="true cost")
SHORTS = [dict(title="$50 a week for a $1200 TV is a trap", scenes=[0, 5],
               caption_hook="$50 a week sounds cheap. It isn't.")]
