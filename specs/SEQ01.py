"""Arithmetic sequences (SEQ01)."""
from lib import graph, plot, table, TICK, CROSS, hl, strike, frac, num

ID = "SEQ01"
TITLE = "Arithmetic sequences"
FOOTER = "Sequences"

TN = 't<sub>n</sub>'
NM1 = '(n − 1)'
GHOST = '<span class="num ghost"></span>'
dots = lambda a, d, n: [(k, a + (k - 1) * d) for k in range(1, n + 1)]

SCENES = []
SCENES.append(dict(padtop=130, beats=[
    "A theatre has twenty seats in the front row. Every row after that has three more seats than the one in front. How many seats are in row twenty five?",
    "Most people do twenty, plus twenty five lots of three. Ninety five. And that's wrong!",
    "It's out by one whole jump. Let's see where that jump goes."],
  label="The hook", layout="center", els=[
  (0, "up",  '<div class="mono">Each row has 3 more seats</div>', None, ""),
  (0, "pen", '<div class="pen huge">20, 23, 26, 29, …</div>', "twenty seats in the front row", ""),
  (0, "up",  '<div class="mid">How many seats in row 25?</div>', "How many seats", ""),
  (1, "pen", '<div class="pen mr">' + strike('20 + 25 × 3 = 95') + '</div>', "twenty five lots of three", ""),
  (2, "up",  '<div class="big gap">' + hl('one whole jump') + '</div>', "one whole jump", ""),]))

SCENES.append(dict(padtop=80, beats=[
    "In an arithmetic sequence, you add the same number every time. Take seven, eleven, fifteen, nineteen.",
    "That number is called the common difference, d. To find it, take any term minus the one before it. Eleven minus seven is four. Fifteen minus eleven is four. So d is four.",
    "There are two ways to write the rule. The recursive rule says how to get the next term from this one. The first term is seven, and each new term is the last one plus four.",
    "The explicit rule jumps straight to any term. Start with the first term, a, which some courses call t one, and add d, n minus one times.",
    "Why n minus one? Because the first term is already there. To reach term four you only add three jumps. Seven, plus three lots of four, is nineteen.",
    "Expand it and you get a neat rule. Seven plus four lots of n minus one simplifies to four n, plus three."],
  label="The idea: add every time", els=[
  (0, "pen", '<div class="pen huge">7, 11, 15, 19, …</div>', "seven, eleven", ""),
  (1, "pen", '<div class="wl s"><span class="pen">d = any term − term before = 11 − 7 = 15 − 11 = ' + hl('4') + '</span></div>', "take any term minus", ""),
  (2, "pen", '<div class="wl s"><span class="pen">recursive: t<sub>1</sub> = 7, &nbsp;t<sub>n+1</sub> = t<sub>n</sub> + 4</span></div>', "The first term is seven", ""),
  (3, "pen", '<div class="wl s"><span class="pen">explicit: ' + hl(TN + ' = a + ' + NM1 + 'd') + '</span></div>', "Start with the first term", ""),
  (4, "pen", '<div class="wl s"><span class="pen">t<sub>4</sub> = 7 + 3 × 4 = 19</span>' + TICK + '</div>', "Seven, plus three lots of four", ""),
  (5, "pen", '<div class="wl s"><span class="pen">' + TN + ' = 7 + 4' + NM1 + ' = ' + hl('4n + 3') + '</span></div>', "simplifies to four n", ""),]))

SCENES.append(dict(padtop=80, beats=[
    "Let's try one going down. Fifty, forty three, thirty six, twenty nine. Find the rule, then the twentieth term.",
    "Find d. Forty three minus fifty is negative seven. When a sequence goes down, d is negative.",
    "Write the rule. a is fifty and d is negative seven. Fifty, minus seven lots of n minus one, simplifies to fifty seven, minus seven n.",
    "For the twentieth term, n is twenty. Fifty seven, minus one hundred and forty, is negative eighty three.",
    "Which term is the first negative one? Try values. Term eight is fifty seven minus fifty six, which is one. Term nine is fifty seven minus sixty three, which is negative six.",
    "So the ninth term is the first negative term."],
  label="Example 1: a decreasing sequence", els=[
  (0, "up",  '<div class="mono">Example 1 · find the rule and the 20th term</div>', None, ""),
  (0, "pen", '<div class="pen huge">50, 43, 36, 29, …</div>', "Fifty, forty three", ""),
  (1, "pen", '<div class="wl">' + num(1) + '<span class="pen">d = 43 − 50 = ' + hl('−7') + '</span></div>', "Forty three minus fifty", ""),
  (2, "pen", '<div class="wl">' + num(2) + '<span class="pen">' + TN + ' = 50 − 7' + NM1 + ' = 57 − 7n</span></div>', "simplifies to fifty seven", ""),
  (3, "pen", '<div class="wl">' + num(3) + '<span class="pen">t<sub>20</sub> = 57 − 140 = ' + hl('−83') + '</span></div>', "Fifty seven, minus one hundred and forty", ""),
  (4, "pen", '<div class="wl">' + num(4) + '<span class="pen">t<sub>8</sub> = 1, &nbsp;t<sub>9</sub> = −6</span></div>', "Term eight is", ""),
  (5, "up",  '<div class="res">' + TICK + '<span class="sm">first negative term: <b>t<sub>9</sub></b></span></div>', None, ""),]))

SCENES.append(dict(padtop=90, beats=[
    "Put the terms in a table, then plot them. The term number n goes across, and the term goes up.",
    "Every step across, the dots go up by the same amount, four. So the dots sit on a straight line. That's why arithmetic sequences are called linear growth.",
    "The gradient of that line is d. And in four n plus three, the number in front of n is d too. If d is negative, the dots go down instead. That's linear decay.",
    "Plot separate dots, not a joined line. There's no term number two and a half."],
  label="Tables and graphs", right=plot("g1", 620, 560, (0, 6), (0, 26), points=dots(7, 4, 5), xt=(1, 2, 3, 4, 5), yt=(5, 10, 15, 20, 25), xlab="n", ylab="term"), right_beat=0, right_at="then plot them", els=[
  (0, "up",  '<div class="gap">' + table([["n", "1", "2", "3", "4", "5"], [TN, "7", "11", "15", "19", "23"]]) + '</div>', "Put the terms in a table", ""),
  (1, "pen", '<div class="wl s"><span class="pen">up ' + hl('4') + ' every step → straight line</span></div>', "up by the same amount", ""),
  (2, "pen", '<div class="wl s"><span class="pen">gradient = d = 4 &nbsp;in&nbsp; ' + TN + ' = 4n + 3</span></div>', "The gradient of that line is d", ""),
  (2, "up",  '<div class="wl s"><span class="sm">d &gt; 0: linear growth · d &lt; 0: linear decay</span></div>', "That's linear decay", ""),
  (3, "up",  '<div class="sm gap">Separate ' + hl('dots') + ', not a joined line.</div>', "separate dots", ""),]))

SCENES.append(dict(padtop=80, beats=[
    "Sometimes you're not given the start. The fourth term of an arithmetic sequence is seventeen, and the eleventh term is fifty two. Find the rule, and the thirtieth term.",
    "From term four to term eleven is seven jumps. So seven d is fifty two minus seventeen, which is thirty five. So d is five.",
    "Now go back to the start. Term four is a plus three jumps. So a plus fifteen is seventeen, and a is two.",
    "The rule is two, plus five lots of n minus one. That simplifies to five n, minus three. Check term eleven: fifty five minus three is fifty two. Tick.",
    "The thirtieth term is one hundred and fifty, minus three. One hundred and forty seven."],
  label="Example 2: rule from two terms", els=[
  (0, "up",  '<div class="mono">Example 2 · t<sub>4</sub> = 17, t<sub>11</sub> = 52</div>', None, ""),
  (1, "pen", '<div class="wl">' + num(1) + '<span class="pen">7d = 52 − 17 = 35 ⇒ ' + hl('d = 5') + '</span></div>', "So seven d is", ""),
  (2, "pen", '<div class="wl">' + num(2) + '<span class="pen">a + 3 × 5 = 17 ⇒ ' + hl('a = 2') + '</span></div>', "So a plus fifteen", ""),
  (3, "pen", '<div class="wl">' + num(3) + '<span class="pen">' + TN + ' = 2 + 5' + NM1 + ' = 5n − 3</span></div>', "That simplifies to five n", ""),
  (3, "up",  '<div class="wl">' + GHOST + '<span class="sm">t<sub>11</sub> = 55 − 3 = 52</span>' + TICK + '</div>', "Check term eleven", ""),
  (4, "stamp", '<div class="answer">' + hl('t<sub>30</sub> = 147') + '</div>', "One hundred and forty seven", ""),]))

SCENES.append(dict(padtop=100, beats=[
    "Back to the theatre. The front row has twenty seats, so a is twenty. Each row adds three, so d is three.",
    "Row twenty five is term twenty five. But row one already has its twenty seats, so there are only twenty four jumps of three. Not twenty five.",
    "Twenty four lots of three is seventy two. Plus twenty is ninety two seats.",
    "And ninety five? That's what you'd get in row twenty six."],
  label="Back to the hook: row 25", els=[
  (0, "up",  '<div class="mono">Row 1 = 20 seats · 3 more each row</div>', None, ""),
  (0, "pen", '<div class="wl">' + num(1) + '<span class="pen">a = 20, &nbsp;d = 3, &nbsp;n = 25</span></div>', "so a is twenty", ""),
  (1, "pen", '<div class="wl">' + num(2) + '<span class="pen">t<sub>25</sub> = 20 + ' + hl('24') + ' × 3</span></div>', "only twenty four jumps", ""),
  (2, "stamp", '<div class="answer">' + hl('t<sub>25</sub> = 92 seats') + '</div>', "Plus twenty is ninety two", ""),
  (3, "up",  '<div class="res"><span class="sm">95 seats is row <b>26</b></span></div>', "row twenty six", ""),]))

SCENES.append(dict(padtop=70, beats=[
    "Here's linear decay in real life. A water tank holds one thousand, eight hundred litres at the start of week one, and loses forty five litres every week.",
    "As a recursive rule, the first term is one thousand, eight hundred, and each week's volume is last week's minus forty five.",
    "As an explicit rule, it's one thousand, eight hundred, minus forty five lots of n minus one. That simplifies to one thousand, eight hundred and forty five, minus forty five n.",
    "At the start of week ten, that's one thousand, eight hundred and forty five, minus four hundred and fifty. One thousand, three hundred and ninety five litres.",
    "When is it first below one thousand litres? Try values. Week eighteen gives one thousand and thirty five. Week nineteen gives nine hundred and ninety.",
    "So it first drops below one thousand litres at the start of week nineteen."],
  label="Linear decay: a water tank", right=plot("g2", 620, 560, (0, 21), (0, 2000), points=dots(1800, -45, 20), lines=[(lambda x: 1000, "maroon", 0, 21)], xt=(5, 10, 15, 20), yt=(500, 1000, 1500, 2000), xlab="week", ylab="litres"), right_beat=4, right_at="Try values", els=[
  (0, "up",  '<div class="mono">1800 L at the start, down 45 L a week</div>', None, ""),
  (1, "pen", '<div class="wl s">' + num(1) + '<span class="pen">V<sub>1</sub> = 1800, &nbsp;V<sub>n+1</sub> = V<sub>n</sub> − 45</span></div>', "each week's volume", ""),
  (2, "pen", '<div class="wl s">' + num(2) + '<span class="pen">V<sub>n</sub> = 1800 − 45' + NM1 + ' = 1845 − 45n</span></div>', "That simplifies to", ""),
  (3, "pen", '<div class="wl s">' + num(3) + '<span class="pen">V<sub>10</sub> = 1845 − 450 = ' + hl('1395 L') + '</span></div>', "At the start of week ten", ""),
  (4, "pen", '<div class="wl s">' + num(4) + '<span class="pen">V<sub>18</sub> = 1035, &nbsp;V<sub>19</sub> = 990</span></div>', "Week eighteen gives", ""),
  (5, "up",  '<div class="res s">' + TICK + '<span class="sm">first below 1000 L: <b>start of week 19</b></span></div>', None, ""),]))

SCENES.append(dict(padtop=120, beats=[
    "Now, the mistakes that cost marks.",
    "Mistake one. For fifty, forty three, thirty six, writing d equals seven.",
    "The terms are going down, so d must be negative. Always do the later term minus the earlier one. Forty three minus fifty is negative seven.",
    "Mistake two. For two, seven, twelve, seventeen, writing the recursive rule as just, the next term is the last term plus five.",
    "That rule fits every sequence that goes up in fives! A recursive rule must give the first term too. Here t one is two, and the next term is the last term plus five."],
  label="Mistakes that cost marks", layout="mistakes", els=[
  (0, "up",  '<div class="mid mr">Mistakes that cost marks</div>', None, ""),
  (1, "up",  '<div class="mono gap">Mistake 1 · 50, 43, 36, …</div>', None, ""),
  (1, "pen", '<div class="mrow"><div class="wrong">' + CROSS + '<span class="pen">' + strike('d = 7') + '</span></div></div>', "writing d equals seven", ""),
  (2, "pen", '<div class="mrow"><div class="right">' + TICK + '<span class="pen">d = 43 − 50 = −7</span></div></div>', "Forty three minus fifty", ""),
  (3, "up",  '<div class="mono gap">Mistake 2 · 2, 7, 12, 17, …</div>', None, ""),
  (3, "pen", '<div class="mrow"><div class="wrong">' + CROSS + '<span class="pen">' + strike('t<sub>n+1</sub> = t<sub>n</sub> + 5') + '</span></div></div>', "the next term is the last term plus five", ""),
  (4, "pen", '<div class="mrow"><div class="right">' + TICK + '<span class="pen">t<sub>1</sub> = 2, &nbsp;t<sub>n+1</sub> = t<sub>n</sub> + 5</span></div></div>', "t one is two", ""),]))

SCENES.append(dict(padtop=30, beats=[
    "Here's an exam style question to finish. A sequence has t one equals sixty four, and each term is the one before it, minus six. Part a, find the explicit rule. Part b, find the fifteenth term. Part c, are negative fifty and one terms of the sequence?",
    "Pause the video and have a go first.",
    "Welcome back. Part a. a is sixty four and d is negative six. Sixty four, minus six lots of n minus one, simplifies to seventy, minus six n.",
    "Part b. Seventy, minus six times fifteen, is seventy minus ninety. Negative twenty.",
    "Part c. Set the rule equal to negative fifty. Seventy minus six n equals negative fifty, so six n is one hundred and twenty, and n is twenty. A whole number, so negative fifty is the twentieth term.",
    "Now set it equal to one. Six n is sixty nine, so n is eleven and a half. There's no term eleven and a half, so one is not a term. Done!"],
  label="Exam-style question", pause=1, els=[
  (0, "up",  '<div class="qbox"><span class="tag small">Exam-style</span><span class="qtext">t<sub>1</sub> = 64, &nbsp;t<sub>n+1</sub> = t<sub>n</sub> − 6. (a) Find the explicit rule. (b) Find t<sub>15</sub>. (c) Are −50 and 1 terms of the sequence?</span></div>', None, ""),
  (2, "pen", '<div class="wl s">' + num("a") + '<span class="pen">' + TN + ' = 64 − 6' + NM1 + ' = ' + hl('70 − 6n') + '</span></div>', "simplifies to seventy", ""),
  (3, "pen", '<div class="wl s">' + num("b") + '<span class="pen">t<sub>15</sub> = 70 − 90 = ' + hl('−20') + '</span></div>', "Seventy, minus six times fifteen", ""),
  (4, "pen", '<div class="wl s">' + num("c") + '<span class="pen">70 − 6n = −50 ⇒ n = 20 &nbsp;' + hl('yes, t<sub>20</sub>') + '</span></div>', "so six n is one hundred and twenty", ""),
  (5, "pen", '<div class="wl s">' + GHOST + '<span class="pen">70 − 6n = 1 ⇒ n = 11.5 &nbsp;' + hl('not a term') + '</span></div>', "so n is eleven and a half", ""),]))

SCENES.append(dict(padtop=140, beats=[
    "So, arithmetic means add the same difference every time. The recursive rule adds d to the last term, starting from a. Take any term minus the one before to find d. And the n-th term is a, plus n minus one lots of d.",
    "Next in the playlist is geometric sequences, where you multiply by the same number every time instead.",
    "And if you want more practice questions like these, the Show Your Working study guide for your course is linked below. See you in the next one."],
  label="Summary", layout="center", els=[
  (0, "up",  '<div class="srow gap"><span class="eq pn">recursive</span><span class="sm">t<sub>n+1</sub> = t<sub>n</sub> + d, with t<sub>1</sub> = a</span></div>', "The recursive rule adds d", ""),
  (0, "up",  '<div class="srow"><span class="eq">d</span><span class="sm">any term − the term before it</span></div>', "Take any term minus", ""),
  (0, "up",  '<div class="big gap">' + hl(TN + ' = a + ' + NM1 + 'd') + '</div>', "the n-th term is a", ""),
  (0, "up",  '<div class="srow"><span class="eq mr">jumps</span><span class="sm">n − 1, not n</span></div>', "n minus one lots of d", ""),
  (1, "stamp", '<div class="tag gap">Next up: Geometric sequences →</div>', None, ""),]))

# --- packaging -------------------------------------------------------------
YT = dict(
    title="Arithmetic Sequences: The 1 Jump That Costs Marks",
    hook="How to find the nth term of an arithmetic sequence with the formula a + (n − 1)d, the common difference and a recursive rule. Worked examples on linear growth and decay, tables and graphs, plus an exam-style question.",
    chapters=["Seats in row 25", "Common difference, recursive and explicit rules", "Example 1: a decreasing sequence",
              "Tables and graphs: linear growth", "Example 2: the rule from two terms", "Row 25: why it's 24 jumps",
              "Linear decay: a water tank", "Common mistakes that cost marks", "Exam-style question: is it a term?", "Summary"],
    covered=["Finding the common difference of an arithmetic sequence",
             "The recursive rule (next term = this term + d) and the explicit rule for the nth term",
             "Why there are n − 1 jumps, not n",
             "Tables and graphs: why the dots lie on a straight line with gradient d",
             "Finding d and the first term from two given terms",
             "Linear decay in context, and deciding whether a number is a term"],
    assumes="substituting into a formula and solving linear equations",
    problems=[(2, "For 50, 43, 36, 29, … find the rule, the 20th term and the first negative term."),
              (4, "An arithmetic sequence has fourth term 17 and eleventh term 52. Find the rule and the 30th term."),
              (5, "Row 1 of a theatre has 20 seats and each row has 3 more. How many seats are in row 25?"),
              (6, "A tank holds 1800 L and loses 45 L a week. How much at the start of week 10, and when is it first below 1000 L?"),
              (8, "t1 = 64 and each term is 6 less than the one before. Find the explicit rule and t15. Are −50 and 1 terms?")],
    tags=["arithmetic sequence", "arithmetic sequences", "common difference", "nth term of an arithmetic sequence", "arithmetic progression",
          "recursive rule", "explicit rule", "linear growth and decay", "a + (n-1)d"],
    hashtags=["maths", "arithmeticsequences", "sequences"],
)
THUMB = dict(title_a="ARITHMETIC", title_b="SEQUENCES", pen="20, 23, 26, 29, …",
             head="ROW 25<br><span class=\"hlwrap\">= ?<b></b></span>",
             stamp_big="+ d", stamp_small="every time")
SHORTS = [dict(title="Row 25 has how many seats? Don't do 20 + 25 × 3", scenes=[0, 5],
               caption_hook="20 + 25 × 3? That's the wrong row.")]
