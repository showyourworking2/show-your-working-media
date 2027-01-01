"""Perpetuities (FIN15)."""
ID = "FIN15"
TITLE = "Perpetuities"
FOOTER = "Financial maths"
from lib import graph, bell, table, TICK, CROSS, hl, strike, frac, num
def L(n, t, c="wl"): return '<div class="%s">' % c + num(n) + '<span class="pen">' + t + '</span></div>'
def P(t, c="pen huge"): return '<div class="%s">%s</div>' % (c, t)
def mono(t, c="mono"): return '<div class="%s">%s</div>' % (c, t)
def res(t, c="res"): return '<div class="%s">' % c + TICK + '<span class="sm">' + t + '</span></div>'
def bad(t): return '<div class="mrow"><div class="wrong">' + CROSS + '<span class="pen">' + strike(t) + '</span></div></div>'
def good(t): return '<div class="mrow"><div class="right">' + TICK + '<span class="pen">' + t + '</span></div></div>'
def srow(a, b, c=""): return '<div class="srow"><span class="eq %s">%s</span><span class="sm">%s</span></div>' % (c, a, b)
def exam(t): return '<div class="qbox"><span class="tag small">Exam-style</span><span class="qtext">%s</span></div>' % t
def ans(t): return '<div class="answer">' + hl(t) + '</div>'
def nxt(t): return '<div class="tag gap">Next up: %s →</div>' % t
def tb(rows, px=36): return '<div>' + table(rows).replace('<table class="tbl">', '<table class="tbl" style="font-size:%dpx">' % px) + '</div>'
SIGN = "And if you want more practice questions like these, the Show Your Working study guide for your course is linked below. See you in the next one."
def S(label, beats, els, padtop=60, **kw):
    SCENES.append(dict(label=label, beats=beats, els=els, padtop=padtop, **kw))
def mistakes(intro_a, wa, ra, ta, intro_b, wb, rb, tb_, beats, anchors):
    S("Mistakes that cost marks", beats, [
      (0, "up", '<div class="mid mr">Mistakes that cost marks</div>', None, ""),
      (1, "up", mono("Mistake 1 · " + intro_a, "mono gap"), None, ""),
      (1, "pen", bad(wa), anchors[0], ""), (2, "pen", good(ra), anchors[1], ""),
      (3, "up", mono("Mistake 2 · " + intro_b, "mono gap"), None, ""),
      (3, "pen", bad(wb), anchors[2], ""), (4, "pen", good(rb), anchors[3], "")], padtop=100, layout="mistakes")
SCENES = []
S("The hook", [
 "A school wants to give a five thousand dollar scholarship every year. Not for ten years. Forever.",
 "How much money has to be donated, if the fund earns four percent a year?",
 "It sounds like you'd need an infinite amount. You need one hundred and twenty five thousand dollars."],
 [(0,"up",mono("Financial maths · perpetuities"),None,""),(0,"pen",P("$5000 every year, forever","pen big2"),"five thousand dollar",""),
  (1,"up",'<div class="mid gap">Fund earns 4% p.a. Donate how much?</div>',"four percent",""),(2,"stamp",ans("$125 000"),"one hundred and twenty five","")], padtop=150, layout="center")
S("The idea", [
 "A perpetuity is an annuity that never runs out.",
 "The trick is simple. Each period, take out exactly the interest the money earned, and nothing more.",
 "Then the balance never changes, so next period it earns the same interest again.",
 "So the payment equals the balance, times the interest rate per period."],
 [(0,"up",mono("Perpetuity"),None,""),(1,"pen",L(1,"payment = interest earned"),"take out exactly",""),(2,"pen",L(2,"balance stays the same"),"never changes",""),
  (3,"stamp",ans("Q = A × i"),"payment equals","")])
S("The rate per period", [
 "Here A is the amount invested, Q is the regular payment, and i is the interest rate per period, written as a decimal.",
 "Payments monthly? Divide the yearly rate by twelve. Quarterly? Divide by four.",
 "r is the yearly rate. Now let V n be the balance after n periods, starting at A. As a recurrence relation, V n plus one equals one plus i, times V n, minus Q. In a perpetuity, every V n equals A."],
 [(0,"up",srow("A","amount invested"),"amount invested",""),(0,"up",srow("Q","regular payment","pn"),"regular payment",""),(0,"up",srow("i","rate per period","mr"),"per period",""),
  (1,"pen",P("r = yearly rate · monthly i = r ÷ 12 · quarterly i = r ÷ 4","pen"),"Payments monthly",""),(2,"pen",P("V<sub>0</sub> = A, &nbsp;V<sub>n+1</sub> = (1 + i)V<sub>n</sub> − Q","pen"),"recurrence relation","")], padtop=110, layout="center")
S("Example 1 · the payment", [
 "Example one. Two hundred thousand dollars is invested at four point five percent a year, compounding monthly. What monthly payment can it make forever?",
 "The monthly rate is zero point zero four five divided by twelve, which is zero point zero zero three seven five.",
 "Multiply by two hundred thousand. The payment is seven hundred and fifty dollars a month.",
 "Check it. The balance grows to two hundred thousand seven hundred and fifty, you take seven hundred and fifty, and you're back where you started."],
 [(0,"up",mono("Example 1 · $200 000 at 4.5% p.a., monthly"),None,""),(1,"pen",L(1,"i = 0.045 ÷ 12 = 0.00375"),"monthly rate",""),
  (2,"pen",L(2,"Q = 200 000 × 0.00375 = "+hl("$750")),"Multiply",""),(3,"pen",L(3,"200 000 + 750 − 750 = 200 000"),"Check it","")])
S("Example 2 · the amount needed", [
 "Example two. You want one thousand two hundred dollars every quarter, forever, and the account pays six percent a year, compounding quarterly.",
 "The quarterly rate is one point five percent.",
 "Rearrange. A equals Q divided by i. That's one thousand two hundred divided by zero point zero one five.",
 "So you need to invest eighty thousand dollars."],
 [(0,"up",mono("Example 2 · $1200 a quarter at 6% p.a."),None,""),(1,"pen",L(1,"i = 0.06 ÷ 4 = 0.015"),"quarterly rate",""),(2,"pen",L(2,"A = Q ÷ i = 1200 ÷ 0.015"),"Rearrange",""),
  (3,"stamp",ans("A = $80 000"),"eighty thousand","")])
S("Example 3 · the rate", [
 "Example three. A fund of two hundred and fifty thousand dollars pays out two thousand five hundred dollars every quarter, forever. What's the yearly rate?",
 "The rate per quarter is Q divided by A. That's two thousand five hundred over two hundred and fifty thousand, which is zero point zero one.",
 "That's per quarter. Multiply by four. The yearly rate is four percent."],
 [(0,"up",mono("Example 3 · find the rate"),None,""),(1,"pen",L(1,"i = 2500 ÷ 250 000 = 0.01"),"Q divided by A",""),(2,"pen",L(2,"r = 0.01 × 4 = 0.04 = "+hl("4% p.a.")),"Multiply by four","")])
S("Back to the hook", [
 "Back to the scholarship. It pays once a year, so i is just zero point zero four.",
 "A equals five thousand divided by zero point zero four.",
 "One hundred and twenty five thousand dollars. It earns exactly five thousand a year, so the scholarship never ends, as long as the rate holds."],
 [(0,"up",mono("Back to the scholarship"),None,""),(0,"pen",L(1,"i = 0.04"),"zero point zero four",""),(1,"pen",L(2,"A = 5000 ÷ 0.04"),"five thousand divided",""),
  (2,"stamp",ans("A = $125 000"),"One hundred and twenty five","")], padtop=110)
mistakes("yearly rate, monthly payment", "Q = 200 000 × 0.045 = $9000 a month", "Q = 200 000 × 0.045 ÷ 12 = $750", "",
 "taking too much", "$200 000 fund: $800 a month lasts forever", "$800 &gt; $750 interest: the balance falls", "",
 ["Now, the mistakes that cost marks.",
  "Mistake one. Using the yearly rate with a monthly payment. That gives nine thousand dollars a month.",
  "Match the rate to the payment period first. It's seven hundred and fifty.",
  "Mistake two. Thinking a slightly bigger payment still lasts forever.",
  "Take eight hundred, and you eat into the balance. It earns less each month, falls faster, and eventually runs out."],
 ["yearly rate","Match the rate","slightly bigger","Take eight hundred"])
S("Exam-style question", [
 "Here's an exam style question. Four hundred and eighty thousand dollars is invested in a perpetuity at five point four percent a year, compounding monthly. Part a. Find the monthly payment. Part b. Write the recurrence relation. Part c. How much extra is needed for two thousand five hundred dollars a month?",
 "Pause the video and have a go first.",
 "Welcome back. Part a. The monthly rate is zero point zero five four divided by twelve, which is zero point zero zero four five, so the payment is two thousand one hundred and sixty dollars.",
 "Part b. V zero is four hundred and eighty thousand, and V n plus one equals one point zero zero four five V n, minus two thousand one hundred and sixty.",
 "Part c. Two thousand five hundred divided by zero point zero zero four five is five hundred and fifty five thousand, five hundred and fifty five dollars and fifty six cents. Take away the four hundred and eighty thousand. You need another seventy five thousand, five hundred and fifty five dollars and fifty six cents."],
 [(0,"up",exam("$480 000 in a perpetuity at 5.4% p.a., monthly. (a) Monthly payment? (b) Recurrence relation. (c) Extra needed for $2500 a month?"),None,""),
  (2,"pen",L(1,"(a) i = 0.054 ÷ 12 = 0.0045, Q = "+hl("$2160"),"wl s"),"the payment is",""),(3,"pen",L(2,"(b) V<sub>0</sub> = 480 000, V<sub>n+1</sub> = 1.0045V<sub>n</sub> − 2160","wl s"),"V zero is",""),
  (4,"pen",L(3,"(c) 2500 ÷ 0.0045 = $555 555.56","wl s"),"divided by",""),(4,"pen",L(4,"555 555.56 − 480 000 = "+hl("$75 555.56"),"wl s"),"need another","")], padtop=40, pause=1)
S("Summary", [
 "So, perpetuities in one line. Payment equals amount times rate per period. Rearrange it to find the amount or the rate, and always match the rate to the payment.",
 "Next up in the financial maths videos is interest only loans, and how to compare loans.", SIGN],
 [(0,"up",P("Q = A × i"),"Payment equals",""),(0,"up",srow("amount","A = Q ÷ i"),"find the amount",""),(0,"up",srow("rate","i = Q ÷ A","pn"),"the rate",""),
  (1,"stamp",nxt("Interest-only loans"),None,"")], padtop=190, layout="center")
YT = dict(title="Perpetuities: Payments That Last Forever in 1 Formula",
 hook="How to solve perpetuity questions: find the payment, the amount to invest or the interest rate using Q = A × i.",
 chapters=["A scholarship that never ends","What is a perpetuity?","Rate per period and recurrence","Find the payment","Find the amount","Find the rate","Back to the scholarship","Common mistakes that cost marks","Exam-style question","Summary"],
 covered=["Perpetuity formula Q = A × i","Monthly and quarterly rates","Finding the payment, amount or rate","Perpetuity recurrence relation"],
 assumes="compound interest and recurrence relations",
 problems=[(3,"What monthly payment can $200 000 at 4.5% p.a. make forever?"),(8,"$480 000 at 5.4% p.a. monthly: payment, recurrence and extra needed.")],
 tags=["perpetuity","perpetuities","perpetuity formula","perpetuity general maths","annuities","financial maths","recursion and financial modelling","general maths loans investments","how to calculate a perpetuity"],
 hashtags=["maths","generalmaths","finance"])
THUMB = dict(title_a="PERPETUITIES", title_b="", pen="Q = A × i", head='PAID <span class="hlwrap">FOREVER?<b></b></span>', stamp_big="∞", stamp_small="$125k")
SHORTS = [dict(title="$5000 a year FOREVER costs how much?", scenes=[0, 6], caption_hook="Forever does not need infinite money.")]
