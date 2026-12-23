"""Reducing-balance loans and amortisation tables (FIN12)."""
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

ID = "FIN12"
TITLE = "Reducing-balance loans"
FOOTER = "Financial maths"

HEAD = ["n", "payment", "interest", "principal", "balance"]
R0 = ["0", "–", "–", "–", "$10,000.00"]
R1 = ["1", "$500", "$100.00", "$400.00", "$9,600.00"]
R2 = ["2", "$500", "$96.00", "$404.00", "$9,196.00"]
R3 = ["3", "$500", "$91.96", "$408.04", "$8,787.96"]

def row(cells, head=False):
    """One table row with fixed column widths, so separate rows line up as one table."""
    tds = "".join('<td style="width:%dpx;border:2px solid #222;text-align:center;padding:6px 0;font-weight:700%s">%s</td>'
                  % (w, ";background:#FBEDB5" if head else "", c) for w, c in zip((80, 190, 190, 200, 250), cells))
    return '<table style="border-collapse:collapse;table-layout:fixed;font-size:34px;margin:-9px auto;background:#fff"><tr>' + tds + "</tr></table>"

SCENES = []
SCENES.append(dict(padtop=120, beats=[
    "You borrow ten thousand dollars and pay back five hundred a month.",
    "After one payment, you owe nine thousand five hundred. Right?",
    "No. You still owe nine thousand six hundred. The bank charges interest first. By the end of this video you'll know where that hundred dollars went, and how to track every payment."],
  label="The hook", layout="center", els=[
  (0, "up",  head("12% a year, charged monthly"), None, ""),
  (0, "pen", P("Borrow $10,000 · repay $500", "pen"), "borrow ten thousand", ""),
  (1, "pen", P("owe $9,500 ?", "pen"), "nine thousand five hundred", ""),
  (2, "stamp", '<div class="tag">Not quite.</div>', "No.", ""),
  (2, "up",  big('you owe $9,600'), "nine thousand six hundred", ""),]))
SCENES.append(dict(padtop=90, beats=[
    "A reducing balance loan charges interest on what you still owe.",
    "Each month, interest is added first. Then your repayment comes off.",
    "Twelve percent a year, charged monthly, is one percent a month.",
    "So the multiplier is one point zero one."],
  label="How the loan works", layout="center", els=[
  (0, "up",  head("Interest on the balance owing"), None, ""),
  (1, "pen", P("add interest, then repay", "pen"), "interest is added", ""),
  (2, "pen", P("12% ÷ 12 = 1% a month"), "Twelve percent", ""),
  (3, "up",  big('multiplier 1.01'), "multiplier", ""),]))
SCENES.append(dict(padtop=60, beats=[
    "Write it as a recurrence relation. V zero is ten thousand.",
    "The next balance is one point zero one times the current balance, minus five hundred.",
    "V one is one point zero one times ten thousand, minus five hundred. That's nine thousand six hundred, which matches the answer from the start.",
    "Put V one back in to get V two, which is nine thousand one hundred and ninety six."],
  label="The recurrence relation", els=[
  (0, "up",  head("Recurrence relation"), None, ""),
  (0, "pen", L(1, "V₀ = 10,000"), "V zero is", ""),
  (1, "pen", L(2, hl("Vₙ₊₁ = 1.01 Vₙ − 500")), "The next balance", ""),
  (2, "pen", L(3, "V₁ = 1.01(10,000) − 500 = 9,600"), "V one is", ""),
  (3, "pen", L(4, "V₂ = 1.01(9,600) − 500 = 9,196"), "get V two", ""),]))
SCENES.append(dict(padtop=90, beats=[
    "An amortisation table shows where every payment goes.",
    "In month one, the interest is one percent of ten thousand, which is one hundred dollars.",
    "The other four hundred pays off the loan itself. That's called the principal.",
    "In month two the interest is only ninety six dollars, so four hundred and four comes off.",
    "Month three: ninety one dollars ninety six of interest, and four hundred and eight dollars four off the loan."],
  label="The amortisation table", layout="center", els=[
  (0, "up",  head("Amortisation table"), None, ""),
  (0, "up",  row(HEAD, True), None, ""),
  (0, "up",  row(R0), "every payment goes", ""),
  (1, "up",  row(R1), "In month one", ""),
  (3, "up",  row(R2), "In month two", ""),
  (4, "up",  row(R3), "Month three", ""),
  (4, "up",  tag('interest falls, principal rises'), "off the loan", ""),]))
SCENES.append(dict(padtop=90, beats=[
    "What if the rate doubles to two percent a month?",
    "The first interest charge becomes two hundred dollars, so only three hundred comes off the loan.",
    "What if you pay six hundred instead? At one percent, five hundred comes off in the first month.",
    "A higher rate slows the loan down. A bigger repayment speeds it up and saves interest."],
  label="Rate and repayment changes", layout="center", els=[
  (0, "up",  head("Change the rate or the repayment"), None, ""),
  (1, "pen", P("2% a month: 500 − 200 = $300 off", "pen"), "first interest charge", ""),
  (2, "pen", P("pay $600: 600 − 100 = $500 off", "pen"), "pay six hundred", ""),
  (3, "up",  tag('bigger repayment, less interest'), "bigger repayment", ""),]))
SCENES.append(dict(padtop=110, beats=[
    "Now, the mistakes that cost marks.",
    "Mistake one. Using the yearly rate for a monthly loan. Divide twelve percent by twelve.",
    "Mistake two. Taking the whole repayment off the loan. Take the interest out first.",
    "Mistake three. Working out interest on the original amount every time. Use the current balance."],
  label="Mistakes that cost marks", layout="mistakes", els=[
  (0, "up",  MH, None, ""),
  (1, "pen", wrong('multiplier 1.12'), "yearly rate", ""),
  (1, "pen", right('multiplier 1.01'), "Divide twelve", ""),
  (2, "pen", wrong('principal = $500'), "whole repayment", ""),
  (2, "pen", right('principal = 500 − interest'), "interest out first", ""),
  (3, "pen", wrong('1% of 10,000 every month'), "original amount", ""),
  (3, "pen", right('1% of the current balance'), "current balance", ""),]))
SCENES.append(dict(padtop=0, beats=[
    "Here's an exam style question. A six thousand dollar loan charges eighteen percent a year, monthly, and is repaid at four hundred dollars a month. Part a. Write the recurrence relation. Part b. Find the balance after two payments. Part c. How much interest was paid in those two months?",
    "Pause the video and have a go first.",
    "Welcome back. Part a. Eighteen divided by twelve is one point five percent, so the multiplier is one point zero one five.",
    "Part b. The first balance is five thousand six hundred and ninety.",
    "The second is five thousand three hundred and seventy five dollars thirty five.",
    "Part c. The interest was ninety dollars, then eighty five dollars thirty five. That's one hundred and seventy five dollars thirty five in total."],
  label="Exam-style question", pause=1, els=[
  (0, "up",  q('$6,000 at 18% p.a. compounding monthly, repaid $400 a month. (a) Recurrence relation. (b) Balance after 2 payments. (c) Interest paid in those 2 months.'), None, ""),
  (2, "pen", L(1, "V₀ = 6,000, &nbsp; Vₙ₊₁ = 1.015 Vₙ − 400", "wl s"), "multiplier is", ""),
  (3, "pen", L(2, "V₁ = 6,090 − 400 = 5,690", "wl s"), "The first balance", ""),
  (4, "pen", L(3, "V₂ = 5,775.35 − 400 = " + hl("$5,375.35"), "wl s"), "The second is", ""),
  (5, "pen", L(4, "interest: 90 + 85.35", "wl s"), "The interest was", ""),
  (5, "stamp", ans('$175.35 interest'), "in total", ""),]))
SCENES.append(dict(padtop=150, beats=[
    "So, add the interest, take off the repayment, and repeat. As the balance falls, the interest falls, and more of each payment clears the loan.",
    NEXT],
  label="Summary", layout="center", els=[
  (0, "up",  '<div class="srow"><span class="eq">Vₙ₊₁</span><span class="sm">R × Vₙ − repayment</span></div>', "add the interest", ""),
  (0, "up",  '<div class="srow"><span class="eq pn">principal</span><span class="sm">repayment − interest</span></div>', "the balance falls", ""),
  (1, "stamp", tag('Practice makes it stick'), None, ""),]))

YT = dict(
    title="Reducing-Balance Loans and Amortisation Tables",
    hook="How a reducing-balance loan works: the recurrence relation, building an amortisation table, splitting each repayment into interest and principal, and the effect of rate and repayment changes.",
    chapters=["Where did $100 go?", "How the loan works", "The recurrence relation", "The amortisation table",
              "Rate and repayment changes", "Common mistakes that cost marks", "Exam-style question", "Summary"],
    covered=["Recurrence relations for loans", "Amortisation tables", "Interest and principal",
             "Effect of rate and repayment changes"],
    assumes="percentages and compound interest",
    problems=[(2, "Find the first two balances of a $10,000 loan."),
              (6, "Write the recurrence relation, find the balance and total interest.")],
    tags=["reducing balance loan", "amortisation table", "amortization", "recurrence relation", "loan repayments",
          "financial maths", "general maths", "interest and principal"],
    hashtags=["maths", "financialmaths", "loans"],
)
THUMB = dict(title_a="LOAN ", title_b="REPAYMENTS", pen="10,000 − 500 = ?",
             head="NOT <span class=\"hlwrap\">$9,500<b></b></span>", stamp_big="1%", stamp_small="a month")
SHORTS = [dict(title="Pay $500, owe only $400 less?", scenes=[0, 2],
               caption_hook="Where did your $100 go?")]
