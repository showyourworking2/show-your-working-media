"""Interest-only loans and comparing loans (FIN16)."""
import math
from lib import TICK, CROSS, hl, strike, num, frac, table

def L(n, t, c="wl"): return '<div class="%s">' % c + num(n) + '<span class="pen">' + t + '</span></div>'
def P(t, c="pen huge"): return '<div class="%s">%s</div>' % (c, t)
def head(t): return '<div class="mono">%s</div>' % t
def big(t): return '<div class="big gap">' + hl(t) + '</div>'
def tag(t): return '<div class="tag gap">%s</div>' % t
def ans(t): return '<div class="answer">' + hl(t) + '</div>'
def wrong(t): return '<div class="mrow"><div class="wrong">' + CROSS + '<span class="pen">' + strike(t) + '</span></div></div>'
def right(t): return '<div class="mrow"><div class="right">' + TICK + '<span class="pen">' + t + '</span></div></div>'
def q(t): return '<div class="qbox"><span class="tag small">Exam-style</span><span class="qtext">' + t + '</span></div>'
MH = '<div class="mid mr">Mistakes that cost marks</div>'
NEXT = "If you want more practice questions like these, the Show Your Working study guide for your course is linked below. See you in the next one."

ID = "FIN16"
TITLE = "Interest-only loans"
FOOTER = "Financial maths"

SCENES = []
SCENES.append(dict(padtop=120, beats=[
    "You borrow twenty thousand dollars and pay one hundred dollars every month for five years.",
    "That's six thousand dollars paid. So you must owe fourteen thousand. Right?",
    "No. You still owe the full twenty thousand. Every one of those payments went to the bank as interest. By the end of this video you'll see why, how extra repayments change that, and how to work out the numbers yourself."],
  label="The hook", layout="center", els=[
  (0, "up",  head("6% a year, charged monthly"), None, ""),
  (0, "pen", P("Borrow $20,000 · pay $100 a month", "pen"), "borrow twenty thousand", ""),
  (1, "pen", P("owe $14,000 ?", "pen"), "owe fourteen thousand", ""),
  (2, "stamp", '<div class="tag">Not a cent less.</div>', "No.", ""),
  (2, "up",  big('still owe $20,000'), "full twenty thousand", ""),]))
SCENES.append(dict(padtop=90, beats=[
    "This is an interest only loan. Each repayment is exactly the interest, so the amount you borrowed never changes.",
    "Six percent a year is half a percent a month.",
    "Half a percent of twenty thousand is one hundred dollars.",
    "Add one hundred dollars of interest, take off one hundred dollars, and you're back where you started."],
  label="Interest-only loans", layout="center", els=[
  (0, "up",  head("Repayment = interest"), None, ""),
  (1, "pen", P("6% ÷ 12 = 0.5% a month"), "Six percent", ""),
  (2, "pen", P("0.005 × 20,000 = $100", "pen"), "Half a percent of", ""),
  (3, "up",  big('Vₙ₊₁ = Vₙ'), "back where you started", ""),]))
SCENES.append(dict(padtop=60, beats=[
    "Now pay three hundred dollars a month instead. That's a principal and interest loan.",
    "Month one. One hundred dollars is interest, so two hundred comes off. You owe nineteen thousand eight hundred.",
    "Month two. The interest is ninety nine dollars, so two hundred and one comes off.",
    "Now you owe nineteen thousand five hundred and ninety nine."],
  label="Principal and interest", els=[
  (0, "up",  head("Pay $300 a month"), None, ""),
  (1, "pen", L(1, "interest $100, principal $200"), "Month one", ""),
  (1, "pen", L(2, "V₁ = " + hl("$19,800")), "You owe nineteen", ""),
  (2, "pen", L(3, "interest $99, principal $201"), "Month two", ""),
  (3, "pen", L(4, "V₂ = " + hl("$19,599")), "Now you owe", ""),]))
SCENES.append(dict(padtop=90, beats=[
    "Extra repayments go straight onto the loan.",
    "Pay four hundred in the first month, and three hundred comes off, not two hundred.",
    "You owe less, so next month's interest is smaller too.",
    "That's why extra money paid early saves the most."],
  label="Extra repayments", layout="center", els=[
  (0, "up",  head("Extra repayments"), None, ""),
  (1, "pen", P("400 − 100 = $300 off"), "Pay four hundred", ""),
  (2, "pen", P("less owing, less interest", "pen"), "You owe less", ""),
  (3, "up",  tag('early extra saves most'), "paid early", ""),]))
SCENES.append(dict(padtop=60, beats=[
    "Rates can change partway through a loan, and you can also refinance, which means moving the loan to a new deal.",
    "If the rate on the interest only loan rises to nine percent, that's zero point seven five percent a month.",
    "The repayment has to rise to one hundred and fifty dollars, just to stand still.",
    "To compare two loans, work out the new balance, the new rate and any fees, then compare the total cost."],
  label="Rate changes and refinancing", layout="center", els=[
  (0, "up",  head("Mid-loan changes"), None, ""),
  (1, "pen", P("9% ÷ 12 = 0.75% a month", "pen"), "nine percent", ""),
  (2, "pen", P("0.0075 × 20,000 = $150"), "one hundred and fifty", ""),
  (3, "up",  tag('compare total cost, including fees'), "To compare", ""),]))
SCENES.append(dict(padtop=110, beats=[
    "Now, the mistakes that cost marks.",
    "Mistake one. Subtracting the repayments from an interest only loan. The balance doesn't move.",
    "Mistake two. Keeping the old repayment after the rate changes. Recalculate the interest first.",
    "Mistake three. Comparing loans by the monthly repayment alone. Compare everything you pay."],
  label="Mistakes that cost marks", layout="mistakes", els=[
  (0, "up",  MH, None, ""),
  (1, "pen", wrong('20,000 − 60 × 100'), "Subtracting the repayments", ""),
  (1, "pen", right('balance stays 20,000'), "doesn\'t move", ""),
  (2, "pen", wrong('still pay $100 at 9%'), "Keeping the old", ""),
  (2, "pen", right('pay $150 at 9%'), "Recalculate", ""),
  (3, "pen", wrong('smallest repayment wins'), "repayment alone", ""),
  (3, "pen", right('total paid + fees + owing'), "everything you pay", ""),]))
SCENES.append(dict(padtop=0, beats=[
    "Here's an exam style question. A fifty thousand dollar interest only loan charges four point eight percent a year, monthly. Part a. Find the monthly repayment. Part b. How much is paid over three years, and what is still owed? Part c. The rate rises to five point four percent. Find the new repayment.",
    "Pause the video and have a go first.",
    "Welcome back. Part a. Four point eight divided by twelve is zero point four percent. Zero point four percent of fifty thousand is two hundred dollars.",
    "Part b. Thirty six payments of two hundred is seven thousand two hundred dollars. You still owe fifty thousand.",
    "Part c. Five point four divided by twelve is zero point four five percent.",
    "That gives a repayment of two hundred and twenty five dollars."],
  label="Exam-style question", pause=1, els=[
  (0, "up",  q('$50,000 interest-only at 4.8% p.a. monthly. (a) Monthly repayment. (b) Total paid in 3 years and amount still owed. (c) New repayment if the rate rises to 5.4%.'), None, ""),
  (2, "pen", L(1, "0.004 × 50,000 = " + hl("$200"), "wl s"), "Zero point four percent of", ""),
  (3, "pen", L(2, "36 × 200 = $7,200 paid", "wl s"), "Thirty six", ""),
  (3, "pen", L(3, "still owing: $50,000", "wl s"), "still owe fifty", ""),
  (4, "pen", L(4, "5.4% ÷ 12 = 0.45%", "wl s"), "Five point four divided", ""),
  (5, "stamp", ans('new repayment $225'), "That gives", ""),]))
SCENES.append(dict(padtop=150, beats=[
    "So, interest only means the balance stays put. Anything you pay above the interest reduces it. And when the rate changes, recalculate.",
    NEXT],
  label="Summary", layout="center", els=[
  (0, "up",  '<div class="srow"><span class="eq">=</span><span class="sm">repayment equals interest: balance stays</span></div>', "stays put", ""),
  (0, "up",  '<div class="srow"><span class="eq pn">+</span><span class="sm">anything extra reduces the loan</span></div>', "above the interest", ""),
  (1, "stamp", tag('Practice makes it stick'), None, ""),]))

YT = dict(
    title="Interest-Only Loans vs Principal and Interest",
    hook="How interest-only loans work, how they compare with principal-and-interest loans, what extra repayments do, and how to handle a rate change or refinance.",
    chapters=["Still owing $20,000?", "Interest-only loans", "Principal and interest", "Extra repayments",
              "Rate changes and refinancing", "Common mistakes that cost marks", "Exam-style question", "Summary"],
    covered=["Interest-only loans", "Principal-and-interest loans", "Extra repayments",
             "Changing rates and refinancing"],
    assumes="reducing-balance loans and percentages",
    problems=[(2, "Find the balance of a $20,000 loan after two repayments."),
              (6, "Find interest-only repayments before and after a rate rise.")],
    tags=["interest only loan", "principal and interest", "extra repayments", "refinancing", "loan comparison",
          "financial maths", "VCE general maths finance", "recurrence relation"],
    hashtags=["maths", "financialmaths", "loans"],
)
THUMB = dict(title_a="INTEREST ", title_b="ONLY", pen="$100 × 60 = $6,000",
             head="STILL OWE <span class=\"hlwrap\">ALL?<b></b></span>", stamp_big="$0", stamp_small="paid off")
SHORTS = [dict(title="Pay $6,000, still owe $20,000?", scenes=[0, 1],
               caption_hook="Paid $6,000 and owe the same?")]
