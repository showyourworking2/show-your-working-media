"""Compound interest and the effective annual rate (FIN09)."""
from lib import graph, TICK, CROSS, hl, strike, frac, num, table

ID = "FIN09"
TITLE = "Compound interest and the effective annual rate"
FOOTER = "Financial maths"

SCENES = []
SCENES.append(dict(padtop=120, beats=[
    "Bank A pays six percent a year, compounded monthly. Bank B pays six point one percent a year, compounded once a year. Where should your savings go?",
    "Most people pick the bigger number. That can be the wrong move.",
    "By the end of this video you'll use the compound interest formula, and work out the effective annual rate, the one number that settles it."],
  label="The hook", layout="center", els=[
  (0, "up",  '<div class="mono">Exam favourite · comparing accounts</div>', None, ""),
  (0, "pen", '<div class="pen huge">A: 6% p.a. monthly</div>', "Bank A", ""),
  (0, "pen", '<div class="pen huge">B: 6.1% p.a. yearly</div>', "Bank B", ""),
  (1, "stamp", '<div class="tag">Bigger isn\'t always better.</div>', "wrong move", ""),
  (2, "up",  '<div class="big gap">' + hl('A = P(1 + r)ⁿ') + '</div>', "compound interest formula", ""),]))

SCENES.append(dict(padtop=90, beats=[
    "With compound interest, you earn interest on your interest.",
    "Say you invest one thousand dollars at five percent a year, compounded yearly. After one year you have one thousand and fifty dollars.",
    "In year two, the five percent is on one thousand and fifty, so you get fifty two dollars fifty, not just fifty. That takes you to eleven hundred and two dollars fifty.",
    "Each year you multiply by one point zero five. So after n years, A equals P times one plus r, all to the power of n. After ten years, that's about sixteen hundred and twenty nine dollars.",
    "Inflation works the same way. At three percent inflation, a four dollar fifty coffee costs four fifty times one point zero three to the power of ten, about six dollars and five cents, in ten years."],
  label="Interest on interest", right=graph("g1", 560, 480, (0, 10.5), (0, 1.8), [(lambda t: 1.05**t, "blue")], points=[(0, 1), (1, 1.05), (2, 1.1025), (10, 1.05**10)], axis="years"), right_beat=3, right_at="multiply by one point zero five", els=[
  (0, "up",  '<div class="mono">Compound interest · graph in $ thousands</div>', None, ""),
  (1, "pen", '<div class="wl">' + num(1) + '<span class="pen">1000 × 1.05 = $1050</span></div>', "one thousand and fifty dollars", ""),
  (2, "pen", '<div class="wl">' + num(2) + '<span class="pen">1050 × 1.05 = $1102.50</span></div>', "eleven hundred", ""),
  (3, "pen", '<div class="wl">' + num(3) + '<span class="pen">' + hl('A = P(1 + r)ⁿ') + '</span></div>', "A equals P", ""),
  (3, "up",  '<div class="sm">1000 × 1.05¹⁰ ≈ $1628.89</div>', "After ten years", ""),
  (4, "up",  '<div class="sm">Inflation: 4.50 × 1.03¹⁰ ≈ $6.05</div>', "Inflation", ""),]))

SCENES.append(dict(padtop=110, beats=[
    "Interest isn't always added once a year. It can be added half yearly, quarterly, monthly, even daily.",
    "So in the formula, r is the rate per compounding period, and n is the number of periods.",
    "To get r, divide the yearly rate by the number of periods in a year. Monthly at six percent is six percent divided by twelve, which is half a percent, or zero point zero zero five.",
    "To get n, multiply the years by the periods per year. Five years, compounded monthly, is sixty periods."],
  label="Compounding periods", els=[
  (0, "up",  '<div class="mono">How often is interest added?</div>', None, ""),
  (0, "up",  '<div class="sm">yearly 1 · half-yearly 2 · quarterly 4 · monthly 12 · daily 365</div>', "half yearly", ""),
  (1, "pen", '<div class="wl">' + num(1) + '<span class="pen">r = rate per period, n = number of periods</span></div>', "rate per compounding period", ""),
  (2, "pen", '<div class="wl">' + num(2) + '<span class="pen">r = 6% ÷ 12 = 0.5% = ' + hl('0.005') + '</span></div>', "divide the yearly rate", ""),
  (3, "pen", '<div class="wl">' + num(3) + '<span class="pen">n = 5 × 12 = ' + hl('60') + '</span></div>', "multiply the years", ""),]))

SCENES.append(dict(padtop=110, beats=[
    "Let's try one. Eight thousand dollars is invested at four point eight percent a year, compounded monthly, for five years. Find the final amount and the interest earned.",
    "The rate per month is four point eight percent divided by twelve, which is zero point four percent, or zero point zero zero four. And n is five times twelve, which is sixty.",
    "So A equals eight thousand, times one point zero zero four, to the power of sixty.",
    "That's ten thousand, one hundred and sixty five dollars, and thirteen cents.",
    "The interest is the final amount minus what you put in. That's two thousand, one hundred and sixty five dollars, and thirteen cents."],
  label="Example 1", els=[
  (0, "up",  '<div class="mono">Example 1 · find A and the interest</div>', None, ""),
  (0, "pen", '<div class="pen huge">$8000 · 4.8% p.a. · monthly · 5 yrs</div>', "Eight thousand dollars", ""),
  (1, "pen", '<div class="wl">' + num(1) + '<span class="pen">r = 0.048 ÷ 12 = 0.004,&nbsp; n = 60</span></div>', "The rate per month", ""),
  (2, "pen", '<div class="wl">' + num(2) + '<span class="pen">A = 8000 × 1.004⁶⁰</span></div>', "So A equals", ""),
  (3, "pen", '<div class="wl">' + num(3) + '<span class="pen">A ≈ ' + hl('$10 165.13') + '</span></div>', "ten thousand", ""),
  (4, "up",  '<div class="res">' + TICK + '<span class="sm">I = A − P ≈ <b>$2165.13</b></span></div>', "minus what you put in", ""),]))

SCENES.append(dict(padtop=110, beats=[
    "Now going backwards. How much should you invest now, at three point six percent a year compounded quarterly, to have twenty thousand dollars in four years?",
    "This time A is twenty thousand, and P is the unknown. The rate per quarter is three point six percent divided by four, which is zero point nine percent, or zero point zero zero nine. And n is four times four, which is sixteen.",
    "So twenty thousand equals P, times one point zero zero nine, to the power of sixteen.",
    "Divide both sides by one point zero zero nine to the power of sixteen. P equals twenty thousand, divided by one point zero zero nine to the power of sixteen.",
    "That's about seventeen thousand, three hundred and twenty eight dollars, and ninety one cents. This is called the present value."],
  label="Example 2", els=[
  (0, "up",  '<div class="mono">Example 2 · find the present value P</div>', None, ""),
  (0, "pen", '<div class="pen huge">A = $20 000 · 3.6% p.a. · quarterly · 4 yrs</div>', "How much", ""),
  (1, "pen", '<div class="wl">' + num(1) + '<span class="pen">r = 0.036 ÷ 4 = 0.009,&nbsp; n = 16</span></div>', "The rate per quarter", ""),
  (2, "pen", '<div class="wl">' + num(2) + '<span class="pen">20 000 = P × 1.009¹⁶</span></div>', "So twenty thousand", ""),
  (3, "pen", '<div class="wl">' + num(3) + '<span class="pen">P = 20 000 ÷ 1.009¹⁶</span></div>', "Divide both sides", ""),
  (4, "up",  '<div class="res">' + TICK + '<span class="sm">P ≈ <b>$17 328.91</b> (present value)</span></div>', "seventeen thousand", ""),]))

SCENES.append(dict(padtop=90, beats=[
    "Now back to the two banks. To compare rates that compound differently, use the effective annual rate. It's the rate you'd need, compounded once a year, to end up with the same money.",
    "Work it out like this. One plus the rate per period, to the power of the number of periods in a year, minus one.",
    "Bank A pays half a percent a month. So it's one point zero zero five, to the power of twelve, minus one.",
    "That's zero point zero six one seven, or about six point one seven percent a year.",
    "Bank B compounds once a year, so its effective rate is just six point one percent. Six point one seven beats six point one. So Bank A, with the smaller headline rate, actually pays more. Monthly compounding gives you interest on your interest sooner."],
  label="Effective annual rate", els=[
  (0, "up",  '<div class="mono">Back to the hook · effective annual rate</div>', None, ""),
  (1, "pen", '<div class="wl">' + num(1) + '<span class="pen">' + hl('EAR = (1 + r)ᵏ − 1') + '</span></div>', "Work it out", ""),
  (1, "up",  '<div class="sm">r = rate per period · k = periods per year</div>', "number of periods in a year", ""),
  (2, "pen", '<div class="wl">' + num(2) + '<span class="pen">A: (1.005)¹² − 1</span></div>', "Bank A pays", ""),
  (3, "pen", '<div class="wl">' + num(3) + '<span class="pen">= 0.0617 ≈ ' + hl('6.17% p.a.') + '</span></div>', "zero point zero six", ""),
  (4, "up",  '<div class="res">' + TICK + '<span class="sm">B: 6.1% · 6.17% &gt; 6.1% → <b>Bank A wins</b></span></div>', "Six point one seven beats", ""),]))

SCENES.append(dict(padtop=120, beats=[
    "Now, the mistakes that cost marks.",
    "Mistake one. Using the yearly rate with monthly periods. Eight thousand times one point zero four eight to the power of sixty gives over a hundred and thirty thousand dollars.",
    "That's sixty years of interest, not five. If n counts months, r must be the monthly rate. Zero point zero zero four, to the power of sixty.",
    "Mistake two. The question asks for the interest, and you write down the final amount.",
    "Interest is only the extra. Take away the principal. Ten thousand one hundred and sixty five dollars thirteen, minus eight thousand, is two thousand one hundred and sixty five dollars and thirteen cents."],
  label="Mistakes that cost marks", layout="mistakes", els=[
  (0, "up",  '<div class="mid mr">Mistakes that cost marks</div>', None, ""),
  (1, "up",  '<div class="mono gap">Mistake 1 · yearly rate, monthly periods</div>', None, ""),
  (1, "pen", '<div class="mrow"><div class="wrong">' + CROSS + '<span class="pen">' + strike('8000 × 1.048⁶⁰') + '</span></div></div>', "Eight thousand times", ""),
  (2, "pen", '<div class="mrow"><div class="right">' + TICK + '<span class="pen">8000 × 1.004⁶⁰</span></div></div>', "If n counts months", ""),
  (3, "up",  '<div class="mono gap">Mistake 2 · interest vs amount</div>', None, ""),
  (3, "pen", '<div class="mrow"><div class="wrong">' + CROSS + '<span class="pen">' + strike('I = $10 165.13') + '</span></div></div>', "write down the final amount", ""),
  (4, "pen", '<div class="mrow"><div class="right">' + TICK + '<span class="pen">I = A − P = $2165.13</span></div></div>', "Take away the principal", ""),]))

SCENES.append(dict(padtop=40, beats=[
    "Here's an exam style question to finish. Sam invests five thousand dollars at seven percent a year, compounded yearly. After how many whole years will the investment first be worth more than eight thousand dollars?",
    "Pause the video and have a go first.",
    "Welcome back. Write the rule first. A equals five thousand, times one point zero seven, to the power of n.",
    "You can solve this with your calculator's solver, or by trying values of n. Let's try six. Five thousand times one point zero seven to the sixth is about seven thousand, five hundred and three dollars sixty five. Not there yet.",
    "Now try seven. Five thousand times one point zero seven to the seventh is about eight thousand and twenty eight dollars ninety one. That's over eight thousand.",
    "So it first passes eight thousand dollars after seven years. If your solver gives n is about six point nine five, the answer is still seven, because interest is only added at the end of each year."],
  label="Exam-style question", right=graph("g2", 520, 450, (0, 8.5), (0, 9), [(lambda t: 5*1.07**t, "blue"), (lambda t: 8, "maroon")], points=[(6, 5*1.07**6), (7, 5*1.07**7)], axis="n"), right_beat=4, right_at="That's over eight thousand", pause=1, els=[
  (0, "up",  '<div class="qbox"><span class="tag small">Exam-style</span><span class="qtext">$5000 at 7% p.a. compounded yearly. After how many whole years is it first worth more than $8000?</span></div>', None, ""),
  (2, "pen", '<div class="wl s">' + num(1) + '<span class="pen">A = 5000 × 1.07ⁿ</span></div>', "Write the rule", ""),
  (3, "pen", '<div class="wl s">' + num(2) + '<span class="pen">n = 6: A ≈ $7503.65 (not yet)</span></div>', "Let's try six", ""),
  (4, "pen", '<div class="wl s">' + num(3) + '<span class="pen">n = 7: A ≈ $8028.91</span></div>', "Now try seven", ""),
  (4, "up",  '<div class="mono">graph: A in $ thousands</div>', None, ""),
  (5, "stamp", '<div class="answer">' + hl('7 years') + '</div>', "after seven years", ""),]))

SCENES.append(dict(padtop=170, beats=[
    "So, compound interest in one line. A equals P times one plus r, to the power of n, with r per period and n periods. And to compare accounts, use the effective annual rate.",
    "Next in the playlist is buying and running a car, where you'll put this money maths to work on one of the biggest things you'll ever buy.",
    "And if you want more practice questions like these, the Show Your Working study guide for your course is linked below. See you in the next one."],
  label="Summary", layout="center", els=[
  (0, "up",  '<div class="big">' + hl('A = P(1 + r)ⁿ') + '</div>', None, ""),
  (0, "up",  '<div class="srow"><span class="eq">r</span><span class="sm">rate per period (yearly rate ÷ periods)</span></div>', "with r per period", ""),
  (0, "up",  '<div class="srow"><span class="eq pn">n</span><span class="sm">number of periods</span></div>', "n periods", ""),
  (0, "up",  '<div class="srow"><span class="eq">EAR</span><span class="sm">(1 + r)ᵏ − 1 compares accounts</span></div>', "effective annual rate", ""),
  (1, "stamp", '<div class="tag gap">Next up: Buying and running a car →</div>', None, ""),]))

# --- packaging -------------------------------------------------------------
YT = dict(
    title="Compound Interest: Why 6% Can Beat 6.1%",
    hook="How to use the compound interest formula A = P(1 + r)^n with monthly, quarterly and yearly compounding, find the present value, and use the effective annual rate to compare savings accounts. Worked examples and an exam-style question.",
    chapters=["6% monthly or 6.1% yearly?", "Interest on interest: A = P(1 + r)^n", "Compounding periods: finding r and n",
              "Example 1: monthly compounding", "Example 2: present value", "Back to the hook: effective annual rate",
              "Common mistakes that cost marks", "Exam-style question: how many years?", "Summary"],
    covered=["The compound interest formula A = P(1 + r)^n and interest I = A − P",
             "Rate per period and number of periods for yearly, quarterly, monthly and daily compounding",
             "Finding the principal (present value), and how many years by trial or solver",
             "The effective annual rate for comparing loans and investments",
             "Inflation as compound growth"],
    assumes="percentages and index notation",
    problems=[(0, "Which pays more: 6% p.a. compounded monthly or 6.1% p.a. compounded yearly?"),
              (3, "$8000 is invested at 4.8% p.a. compounded monthly for 5 years. Find the final amount and the interest."),
              (4, "How much must be invested at 3.6% p.a. compounded quarterly to have $20 000 in 4 years?"),
              (7, "$5000 at 7% p.a. compounded yearly. After how many whole years is it first worth more than $8000?")],
    tags=["compound interest", "compound interest formula", "A = P(1+r)^n", "effective annual rate", "effective interest rate",
          "compounding monthly", "present value", "financial maths", "general maths"],
    hashtags=["maths", "financialmaths", "compoundinterest"],
)
THUMB = dict(title_a="COMPOUND", title_b="INTEREST", pen="6% monthly vs 6.1%",
             head="<span class=\"strike\">BIGGER<b></b></span> <span class=\"hlwrap\">RATE?<b></b></span>",
             stamp_big="EAR", stamp_small="(1+r)ᵏ − 1")
SHORTS = [dict(title="6% vs 6.1%: the bigger rate can lose", scenes=[0, 5],
               caption_hook="6% beats 6.1%? Here's how.")]
