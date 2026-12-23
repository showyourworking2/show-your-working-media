"""Arithmetic series (SEQ02)."""
from lib import TICK, CROSS, hl, strike, num, frac

def L(n, t, c="wl"): return '<div class="%s">' % c + num(n) + '<span class="pen">' + t + '</span></div>'
def P(t, c="pen huge"): return '<div class="%s">%s</div>' % (c, t)
def head(t): return '<div class="mono" style="text-transform:none">%s</div>' % t
def big(t): return '<div class="big gap">' + hl(t) + '</div>'
def tag(t): return '<div class="tag gap">%s</div>' % t
def ans(t): return '<div class="answer">' + hl(t) + '</div>'
def wrong(t): return '<div class="mrow"><div class="wrong">' + CROSS + '<span class="pen">' + strike(t) + '</span></div></div>'
def right(t): return '<div class="mrow"><div class="right">' + TICK + '<span class="pen">' + t + '</span></div></div>'
def q(t): return '<div class="qbox"><span class="tag small">Exam-style</span><span class="qtext">' + t + '</span></div>'
MH = '<div class="mid mr">Mistakes that cost marks</div>'
NEXT = "If you want more practice questions like these, the Show Your Working study guide for your course is linked below. See you in the next one."

ID = "SEQ02"
TITLE = "Arithmetic series"
FOOTER = "Sequences and series"

SN_AL = "S<sub>n</sub> = " + frac("n", "2") + "(a + l)"
SN_AD = "S<sub>n</sub> = " + frac("n", "2") + "(2a + (n − 1)d)"

SCENES = []
SCENES.append(dict(padtop=110, beats=[
    "A theatre has twenty seats in the front row, and every row has three more seats than the row in front. There are twenty five rows.",
    "How many seats altogether? You could add twenty five numbers one by one, and hope you don't slip.",
    "Or you can do it in one line. It's fourteen hundred seats. Here's the trick that gets you there."],
  label="The hook", layout="center", els=[
  (0, "up",  head("20 + 23 + 26 + … (25 rows)"), None, ""),
  (1, "stamp", tag("How many seats altogether?"), "How many seats altogether", ""),
  (2, "up",  big("1400 seats"), "fourteen hundred seats", ""),]))
SCENES.append(dict(padtop=80, beats=[
    "Start with a famous one. Add up one plus two plus three, all the way to one hundred.",
    "Write the sum forwards, then backwards underneath.",
    "Each column adds to one hundred and one. One plus one hundred, two plus ninety nine, and so on.",
    "There are one hundred columns, but that's the sum twice. So the sum is one hundred times one hundred and one, over two. Five thousand and fifty."],
  label="The pairing trick", layout="center", els=[
  (0, "up",  head("1 + 2 + 3 + … + 100"), None, ""),
  (1, "pen", P("1 + 2 + … + 100", "pen"), "forwards", ""),
  (1, "pen", P("100 + 99 + … + 1", "pen"), "backwards underneath", ""),
  (2, "pen", P("each pair = 101", "pen"), "one hundred and one", ""),
  (3, "up",  big("S = " + frac("100 × 101", "2") + " = 5050"), "Five thousand and fifty", ""),]))
SCENES.append(dict(padtop=90, beats=[
    "The same trick works for any arithmetic series. The sum of n terms is n over two, times the first term plus the last term.",
    "If you don't know the last term, swap it for the formula for the nth term, a plus n minus one d.",
    "That gives S n equals n over two, times two a plus n minus one d.",
    "Know the last term? Use the first one. Know the common difference? Use the second."],
  label="Two sum formulas", layout="center", els=[
  (0, "pen", P(SN_AL, "pen"), "first term plus the last term", ""),
  (1, "pen", P("l = a + (n − 1)d", "pen"), "a plus n minus one d", ""),
  (2, "pen", P(SN_AD, "pen"), "two a plus n minus one d", ""),
  (3, "stamp", tag("last term → first form · d → second form"), "Use the second", ""),]))
SCENES.append(dict(padtop=90, beats=[
    "Example one. Find the sum of the first thirty terms of five plus nine plus thirteen, and so on.",
    "The first term a is five and the common difference d is four. n is thirty.",
    "S thirty equals thirty over two, times two times five plus twenty nine times four.",
    "That's fifteen lots of ten plus one hundred and sixteen, which is fifteen times one hundred and twenty six.",
    "So the sum is one thousand eight hundred and ninety."],
  label="Example 1: sum of n terms", els=[
  (0, "up",  head("5 + 9 + 13 + … (30 terms)"), None, ""),
  (1, "pen", L(1, "a = 5, d = 4, n = 30"), "n is thirty", ""),
  (2, "pen", L(2, "S<sub>30</sub> = " + frac("30", "2") + "(2 × 5 + 29 × 4)"), "S thirty equals", ""),
  (3, "pen", L(3, "= 15(10 + 116) = 15 × 126"), "fifteen times one hundred and twenty six", ""),
  (4, "pen", L(4, "S<sub>30</sub> = " + hl("1890")), "one thousand eight hundred and ninety", ""),]))
SCENES.append(dict(padtop=80, beats=[
    "Example two. Find the sum seven plus eleven plus fifteen, all the way up to two hundred and three.",
    "We know the last term, but not how many terms there are. Find n first. Seven plus n minus one times four equals two hundred and three.",
    "So n minus one times four is one hundred and ninety six. n minus one is forty nine, so n is fifty.",
    "Now use the first and last terms. S fifty equals fifty over two, times seven plus two hundred and three.",
    "That's twenty five times two hundred and ten, which is five thousand two hundred and fifty."],
  label="Example 2: find n first", els=[
  (0, "up",  head("7 + 11 + 15 + … + 203"), None, ""),
  (1, "pen", L(1, "7 + (n − 1) × 4 = 203"), "Find n first", ""),
  (2, "pen", L(2, "(n − 1) × 4 = 196, so n − 1 = 49, n = 50"), "so n is fifty", ""),
  (3, "pen", L(3, "S<sub>50</sub> = " + frac("50", "2") + "(7 + 203)"), "S fifty equals", ""),
  (4, "pen", L(4, "= 25 × 210 = " + hl("5250")), "five thousand two hundred and fifty", ""),]))
SCENES.append(dict(padtop=60, beats=[
    "Example three works backwards. How many terms of three plus seven plus eleven, and so on, add to four hundred and sixty five?",
    "Here a is three and d is four. Set the sum formula equal to four hundred and sixty five.",
    "n over two, times six plus four n minus four, simplifies to n over two times four n plus two, which is two n squared plus n.",
    "So two n squared plus n minus four hundred and sixty five equals zero. That factorises to two n plus thirty one, times n minus fifteen.",
    "n can't be negative or a fraction, it counts terms. So n equals fifteen."],
  label="Example 3: find n from the sum", els=[
  (0, "up",  head("3 + 7 + 11 + … = 465. How many terms?"), None, ""),
  (1, "pen", L(1, frac("n", "2") + "(2 × 3 + (n − 1) × 4) = 465"), "Set the sum formula equal", ""),
  (2, "pen", L(2, frac("n", "2") + "(6 + 4n − 4) = " + frac("n", "2") + "(4n + 2) = 2n² + n"), "two n squared plus n", ""),
  (3, "pen", L(3, "2n² + n − 465 = 0"), "equals zero", ""),
  (3, "pen", L(4, "(2n + 31)(n − 15) = 0"), "That factorises", ""),
  (4, "pen", L(5, "n = −15.5 " + CROSS + "   n = " + hl("15")), "So n equals fifteen", ""),]))
SCENES.append(dict(padtop=100, beats=[
    "Back to the theatre. Twenty seats in the front row, three more each row, twenty five rows.",
    "So a is twenty, d is three and n is twenty five.",
    "S twenty five equals twenty five over two, times two times twenty plus twenty four times three. That's twenty five over two times one hundred and twelve.",
    "Fourteen hundred seats. One line, no long adding."],
  label="Back to the theatre", layout="center", els=[
  (0, "up",  head("20 + 23 + 26 + … (25 rows)"), None, ""),
  (1, "pen", P("a = 20, d = 3, n = 25", "pen"), "a is twenty", ""),
  (2, "pen", P("S<sub>25</sub> = " + frac("25", "2") + "(2 × 20 + 24 × 3) = " + frac("25", "2") + " × 112", "pen"), "S twenty five equals", ""),
  (3, "up",  big("1400 seats"), "Fourteen hundred seats", ""),]))
SCENES.append(dict(padtop=110, beats=[
    "Now, the mistakes that cost marks.",
    "Mistake one. Using n times d instead of n minus one times d. The first term has no jumps added, so there are only n minus one jumps.",
    "Mistake two. Halving only the first part. The n over two multiplies the whole bracket.",
    "Mistake three. Keeping a negative or fraction answer for n. n counts terms, so it must be a positive whole number."],
  label="Mistakes that cost marks", layout="mistakes", els=[
  (0, "up",  MH, None, ""),
  (1, "pen", wrong("2a + nd"), "n times d", ""),
  (1, "pen", right("2a + (n − 1)d"), "n minus one jumps", ""),
  (2, "pen", wrong(frac("n", "2") + " × 2a + (n − 1)d"), "Halving only the first part", ""),
  (2, "pen", right(frac("n", "2") + "(2a + (n − 1)d)"), "the whole bracket", ""),
  (3, "pen", wrong("n = −15.5"), "negative or fraction", ""),
  (3, "pen", right("n = 15"), "positive whole number", ""),]))
SCENES.append(dict(padtop=0, beats=[
    "Here's an exam style question. Mia saves fifty dollars in week one, and each week she saves five dollars more than the week before. Part a. How much does she save in week twenty? Part b. How much has she saved in total after twenty weeks? Part c. In which week does her total first reach three thousand dollars?",
    "Pause the video and have a go first.",
    "Welcome back. Part a. Fifty plus nineteen times five is one hundred and forty five dollars.",
    "Part b. Twenty over two, times fifty plus one hundred and forty five, is one thousand nine hundred and fifty dollars.",
    "Part c. Set n over two, times one hundred plus five times n minus one, equal to three thousand. Multiply by two: five n squared plus ninety five n equals six thousand. Divide by five: n squared plus nineteen n minus twelve hundred equals zero.",
    "The quadratic formula gives n is about twenty six point four, and we drop the negative root. After twenty six weeks she has two thousand nine hundred and twenty five dollars, not enough yet. After twenty seven weeks it's three thousand one hundred and five dollars. So it's week twenty seven."],
  label="Exam-style question", pause=1, els=[
  (0, "up",  q("Mia saves $50 in week 1, then $5 more each week. (a) Savings in week 20. (b) Total after 20 weeks. (c) The week her total first reaches $3000."), None, ""),
  (2, "pen", L(1, "T<sub>20</sub> = 50 + 19 × 5 = " + hl("$145"), "wl s"), "Part a", ""),
  (3, "pen", L(2, "S<sub>20</sub> = 10(50 + 145) = " + hl("$1950"), "wl s"), "Part b", ""),
  (4, "pen", L(3, frac("n", "2") + "(100 + 5(n − 1)) = 3000 → 5n² + 95n = 6000", "wl s"), "Part c", ""),
  (4, "pen", L(4, "n² + 19n − 1200 = 0", "wl s"), "Divide by five", ""),
  (5, "pen", L(5, "n ≈ 26.4 (n &gt; 0): S<sub>26</sub> = $2925, S<sub>27</sub> = $3105", "wl s"), "twenty six point four", ""),
  (5, "stamp", ans("week 27"), "week twenty seven", ""),]))
SCENES.append(dict(padtop=150, beats=[
    "So, to sum an arithmetic series, use n over two times first plus last, or n over two times two a plus n minus one d. And when the question gives the sum, solve for n and keep only a positive whole number.",
    NEXT],
  label="Summary", layout="center", els=[
  (0, "up",  '<div class="srow"><span class="eq">l</span><span class="sm">' + SN_AL + '</span></div>', "first plus last", ""),
  (0, "up",  '<div class="srow"><span class="eq pn">d</span><span class="sm">' + SN_AD + '</span></div>', "two a plus n minus one d", ""),
  (0, "up",  '<div class="srow"><span class="eq mr">n</span><span class="sm">positive whole number only</span></div>', "solve for n", ""),
  (1, "stamp", tag("Next up: Geometric series and limiting sums →"), None, ""),]))

YT = dict(
    title="Arithmetic Series: Sum of n Terms (3 Examples)",
    hook="How to find the sum of an arithmetic series with Sn = n/2(a + l) and Sn = n/2(2a + (n − 1)d), how to find the number of terms n, and arithmetic series word problems.",
    chapters=["The theatre seats problem", "The pairing trick (1 to 100)", "Two sum formulas",
              "Example 1: sum of n terms", "Example 2: find n first", "Example 3: find n from the sum",
              "Back to the theatre", "Common mistakes that cost marks", "Exam-style question", "Summary"],
    covered=["Sum of an arithmetic series", "Sn = n/2(a + l)", "Sn = n/2(2a + (n − 1)d)", "Finding n", "Savings word problem"],
    assumes="Arithmetic sequences (the nth term) and solving quadratics",
    problems=[(3, "Find the sum of the first 30 terms of 5 + 9 + 13 + …"),
              (4, "Find 7 + 11 + 15 + … + 203."),
              (5, "How many terms of 3 + 7 + 11 + … add to 465?"),
              (6, "How many seats are in a theatre with 25 rows?"),
              (8, "Weekly savings that grow by $5: week 20, total, and when the total reaches $3000.")],
    tags=["arithmetic series", "sum of arithmetic series", "sum of n terms", "arithmetic progression",
          "find n", "sequences and series", "series formula", "gauss sum 1 to 100"],
    hashtags=["maths", "sequences", "arithmeticseries"],
)
THUMB = dict(title_a="ARITHMETIC ", title_b="SERIES", pen="20 + 23 + 26 + …",
             head="SKIP THE <span class=\"hlwrap\">ADDING<b></b></span>", stamp_big="1400", stamp_small="seats")
SHORTS = [dict(title="Add 25 rows of seats in one line", scenes=[0, 6],
               caption_hook="Don't add these one by one.")]
