"""Geometric sequences (SEQ03)."""
from lib import graph, plot, table, TICK, CROSS, hl, strike, frac, num

ID = "SEQ03"
TITLE = "Geometric sequences"
FOOTER = "Sequences"

EX = '<sup>n−1</sup>'
TN = 't<sub>n</sub>'
GHOST = '<span class="num ghost"></span>'
dots = lambda a, r, n: [(k, a * r ** (k - 1)) for k in range(1, n + 1)]

SCENES = []
SCENES.append(dict(padtop=130, beats=[
    "You get one cent today. Tomorrow, two cents. Then four, then eight. It doubles every day. How much do you get on day thirty?",
    "Most people grab the calculator and type two to the power of thirty. And that answer is out by more than five million dollars!",
    "The real answer needs one tiny fix to the power. Let's find it."],
  label="The hook", layout="center", els=[
  (0, "up",  '<div class="mono">Doubles every day</div>', None, ""),
  (0, "pen", '<div class="pen huge">1c, 2c, 4c, 8c, …</div>', "one cent today", ""),
  (0, "up",  '<div class="mid">How much on day 30?</div>', "How much do you get", ""),
  (1, "pen", '<div class="pen mr">' + strike('2<sup>30</sup> cents') + '</div>', "two to the power of thirty", ""),
  (2, "up",  '<div class="big gap">' + hl('one tiny fix') + '</div>', "one tiny fix", ""),]))

SCENES.append(dict(padtop=80, beats=[
    "In a geometric sequence, you multiply by the same number every time. Take three, six, twelve, twenty four.",
    "That number is called the common ratio, r. To find it, divide any term by the one before it. Six divided by three is two. Twelve divided by six is two. So r is two.",
    "There are two ways to write the rule. The recursive rule says how to get the next term from this one. The first term is three, and each new term is two times the last.",
    "The explicit rule jumps straight to any term. Start with the first term, a, which some courses call t one, and multiply by r, n minus one times.",
    "Why n minus one? Because the first term is already there. To reach term four you only multiply three times. Three, times two cubed, is twenty four."],
  label="The idea: multiply every time", els=[
  (0, "pen", '<div class="pen huge">3, 6, 12, 24, …</div>', "three, six", ""),
  (1, "pen", '<div class="wl s"><span class="pen">r = ' + frac('any term', 'term before it') + ' = ' + frac('6', '3') + ' = ' + frac('12', '6') + ' = ' + hl('2') + '</span></div>', "divide any term", ""),
  (2, "pen", '<div class="wl s"><span class="pen">recursive: t<sub>1</sub> = 3, &nbsp;t<sub>n+1</sub> = 2 × t<sub>n</sub></span></div>', "The first term is three", ""),
  (3, "pen", '<div class="wl s"><span class="pen">explicit: ' + hl(TN + ' = a × r' + EX) + '</span></div>', "Start with the first term", ""),
  (4, "pen", '<div class="wl s"><span class="pen">t<sub>4</sub> = 3 × 2<sup>3</sup> = 24</span>' + TICK + '</div>', "Three, times two cubed", ""),]))

SCENES.append(dict(padtop=80, beats=[
    "Let's try one. Is five, fifteen, forty five, one hundred and thirty five geometric? And if it is, what's the eighth term?",
    "Check the ratios. Fifteen over five is three. Forty five over fifteen is three. One hundred and thirty five over forty five is three. Same every time, so yes, it's geometric.",
    "Write the rule. a is five, and r is three. So the n-th term is five, times three to the power of n minus one.",
    "For the eighth term, n is eight, so the power is seven. Three to the power of seven is two thousand, one hundred and eighty seven.",
    "Times five. That's ten thousand, nine hundred and thirty five."],
  label="Example 1: find any term", els=[
  (0, "up",  '<div class="mono">Example 1 · geometric? find the 8th term</div>', None, ""),
  (0, "pen", '<div class="pen huge">5, 15, 45, 135, …</div>', "five, fifteen", ""),
  (1, "pen", '<div class="wl">' + num(1) + '<span class="pen">' + frac('15', '5') + ' = ' + frac('45', '15') + ' = ' + frac('135', '45') + ' = 3, so r = ' + hl('3') + '</span></div>', "Fifteen over five", ""),
  (2, "pen", '<div class="wl">' + num(2) + '<span class="pen">' + TN + ' = 5 × 3' + EX + '</span></div>', "So the n-th term", ""),
  (3, "pen", '<div class="wl">' + num(3) + '<span class="pen">t<sub>8</sub> = 5 × 3<sup>7</sup> = 5 × 2187</span></div>', "so the power is seven", ""),
  (4, "stamp", '<div class="answer">' + hl('t<sub>8</sub> = 10 935') + '</div>', "ten thousand", ""),]))

SCENES.append(dict(padtop=80, beats=[
    "Back to the one cent. The first term is one, and it doubles, so r is two.",
    "Day thirty is term thirty. But day one is already one cent, so you only double twenty nine times. The power is twenty nine, not thirty.",
    "Two to the power of twenty nine is five hundred and thirty six million, eight hundred and seventy thousand, nine hundred and twelve cents.",
    "Divide by one hundred. That's five million, three hundred and sixty eight thousand, seven hundred and nine dollars, and twelve cents. On day thirty alone!",
    "And two to the power of thirty? That's exactly double. It's what you'd get on day thirty one."],
  label="Back to the hook: day 30", els=[
  (0, "up",  '<div class="mono">Day 1 = 1 cent · doubles every day</div>', None, ""),
  (0, "pen", '<div class="wl">' + num(1) + '<span class="pen">a = 1, &nbsp;r = 2, &nbsp;n = 30</span></div>', "The first term is one", ""),
  (1, "pen", '<div class="wl">' + num(2) + '<span class="pen">t<sub>30</sub> = 1 × 2<sup>30−1</sup> = ' + hl('2<sup>29</sup>') + '</span></div>', "The power is twenty nine", ""),
  (2, "pen", '<div class="wl">' + num(3) + '<span class="pen">= 536 870 912 cents</span></div>', "five hundred and thirty six million", ""),
  (3, "stamp", '<div class="answer">' + hl('$5 368 709.12') + '</div>', "five million", ""),
  (4, "up",  '<div class="res"><span class="sm">2<sup>30</sup> is day <b>31</b>: exactly double</span></div>', "exactly double", ""),]))

SCENES.append(dict(padtop=70, beats=[
    "The ratio tells you the shape of the graph. We'll keep the first term positive.",
    "If r is bigger than one, the terms grow, and they grow faster and faster. That's exponential growth.",
    "If r is between zero and one, the terms shrink towards zero, but never reach it. That's exponential decay.",
    "And if r is negative, the terms flip sign every time. Positive, negative, positive, negative.",
    "Plot separate dots, not a joined curve. There's no term number two and a half."],
  label="What r does to the graph", layout="cards", els=[
  (0, "up",  '<div class="mid">What r does to the graph</div>', None, ""),
  (1, "card", '<div class="card"><div class="eq">r &gt; 1</div>' + graph("g1", 470, 330, (-0.5, 6.5), (-3, 34), [], points=dots(1, 2, 6), axis="n") + '<div class="pen sm2">growth</div></div>', None, ""),
  (2, "card", '<div class="card"><div class="eq pn">0 &lt; r &lt; 1</div>' + graph("g2", 470, 330, (-0.5, 6.5), (-3, 34), [], points=dots(32, 0.5, 6), axis="n") + '<div class="pen sm2">decay</div></div>', None, ""),
  (3, "card", '<div class="card"><div class="eq mr">r &lt; 0</div>' + graph("g3", 470, 330, (-0.5, 6.5), (-9, 9), [], points=dots(8, -0.75, 6), axis="n") + '<div class="pen sm2 mr">flips sign</div></div>', None, ""),
  (4, "up",  '<div class="sm">Separate ' + hl('dots') + ', not a joined curve.</div>', "separate dots", ""),]))

SCENES.append(dict(padtop=70, beats=[
    "Here's a decay question. A colony has eight hundred frogs at the start of year one, and the number falls by fifteen percent each year. How many are there at the start of year six?",
    "Falling by fifteen percent means eighty five percent is left. So r is zero point eight five.",
    "The first term is eight hundred. Year six is term six, so the power is five.",
    "Eight hundred, times zero point eight five to the power of five, is about three hundred and fifty five frogs.",
    "When does it first drop below two hundred? Just try values. Term nine, with a power of eight, is about two hundred and eighteen. Term ten, with a power of nine, is about one hundred and eighty five.",
    "So it's first below two hundred at the start of year ten."],
  label="Example 2: decay", right=plot("g5", 620, 560, (0, 11), (0, 900), points=dots(800, 0.85, 10), lines=[(lambda x: 200, "maroon", 0, 11)], xt=(2, 4, 6, 8, 10), yt=(200, 400, 600, 800), xlab="year", ylab="frogs"), right_beat=4, right_at="Just try values", els=[
  (0, "up",  '<div class="mono">Example 2 · 800 frogs, down 15% a year</div>', None, ""),
  (1, "pen", '<div class="wl s">' + num(1) + '<span class="pen">r = 1 − 0.15 = ' + hl('0.85') + '</span></div>', "So r is", ""),
  (2, "pen", '<div class="wl s">' + num(2) + '<span class="pen">t<sub>6</sub> = 800 × 0.85<sup>5</sup></span></div>', "Year six is term six", ""),
  (3, "pen", '<div class="wl s">' + num(3) + '<span class="pen">≈ ' + hl('355 frogs') + '</span></div>', "three hundred and fifty five", ""),
  (4, "pen", '<div class="wl s">' + num(4) + '<span class="pen">0.85<sup>8</sup> → 218, &nbsp;0.85<sup>9</sup> → 185</span></div>', "Term nine", ""),
  (5, "up",  '<div class="res s">' + TICK + '<span class="sm">first below 200: <b>start of year 10</b></span></div>', None, ""),]))

SCENES.append(dict(padtop=120, beats=[
    "Now, the mistakes that cost marks.",
    "Mistake one. For a fifteen percent decrease, writing r equals zero point one five.",
    "That would mean only fifteen percent is left. You want what's left, not what's lost. r is one take away zero point one five. Zero point eight five.",
    "Mistake two. For five times three to the power of seven, multiplying first, and getting fifteen to the power of seven.",
    "Powers come before multiplying. Work out three to the power of seven first, then times by five. Ten thousand, nine hundred and thirty five."],
  label="Mistakes that cost marks", layout="mistakes", els=[
  (0, "up",  '<div class="mid mr">Mistakes that cost marks</div>', None, ""),
  (1, "up",  '<div class="mono gap">Mistake 1 · down 15%</div>', None, ""),
  (1, "pen", '<div class="mrow"><div class="wrong">' + CROSS + '<span class="pen">' + strike('r = 0.15') + '</span></div></div>', "writing r equals", ""),
  (2, "pen", '<div class="mrow"><div class="right">' + TICK + '<span class="pen">r = 1 − 0.15 = 0.85</span></div></div>', "r is one take away", ""),
  (3, "up",  '<div class="mono gap">Mistake 2 · powers first</div>', None, ""),
  (3, "pen", '<div class="mrow"><div class="wrong">' + CROSS + '<span class="pen">' + strike('5 × 3<sup>7</sup> = 15<sup>7</sup>') + '</span></div></div>', "multiplying first", ""),
  (4, "pen", '<div class="mrow"><div class="right">' + TICK + '<span class="pen">5 × 3<sup>7</sup> = 5 × 2187 = 10 935</span></div></div>', "Work out three", ""),]))

SCENES.append(dict(padtop=30, beats=[
    "Here's an exam style question to finish. The third term of a geometric sequence is twenty, and the sixth term is one hundred and sixty. Part a, find r and the first term. Part b, which term is two thousand, five hundred and sixty?",
    "Pause the video and have a go first.",
    "Welcome back. From term three to term six, you multiply by r three times. So r cubed is one hundred and sixty divided by twenty, which is eight.",
    "The cube root of eight is two. So r is two.",
    "Now go back to the start. Term three is a times two squared, and that equals twenty. So a is twenty divided by four. Five.",
    "Part b. Set the rule equal to two thousand, five hundred and sixty. Five, times two to the power of n minus one.",
    "Divide by five. Two to the power of n minus one is five hundred and twelve.",
    "Five hundred and twelve is two to the power of nine. So n minus one is nine, and n is ten. It's the tenth term. Done!"],
  label="Exam-style question", pause=1, els=[
  (0, "up",  '<div class="qbox"><span class="tag small">Exam-style</span><span class="qtext">A geometric sequence has t<sub>3</sub> = 20 and t<sub>6</sub> = 160. (a) Find r and the first term. (b) Which term equals 2560?</span></div>', None, ""),
  (2, "pen", '<div class="wl s">' + num("a") + '<span class="pen">r<sup>3</sup> = 160 ÷ 20 = 8</span></div>', "So r cubed", ""),
  (3, "pen", '<div class="wl s">' + GHOST + '<span class="pen">' + hl('r = 2') + '</span></div>', "So r is two", ""),
  (4, "pen", '<div class="wl s">' + GHOST + '<span class="pen">a × 2<sup>2</sup> = 20 ⇒ ' + hl('a = 5') + '</span></div>', "Term three is", ""),
  (5, "pen", '<div class="wl s">' + num("b") + '<span class="pen">5 × 2' + EX + ' = 2560</span></div>', "Five, times two", ""),
  (6, "pen", '<div class="wl s">' + GHOST + '<span class="pen">2' + EX + ' = 512 = 2<sup>9</sup></span></div>', "Two to the power", ""),
  (7, "pen", '<div class="wl s">' + GHOST + '<span class="pen">n − 1 = 9 ⇒ ' + hl('n = 10') + '</span></div>', "So n minus one", ""),]))

SCENES.append(dict(padtop=140, beats=[
    "So, geometric means multiply by the same ratio every time. Divide neighbouring terms to find r. And the n-th term is a, times r to the power of n minus one.",
    "Next in the playlist is first-order linear recurrence relations, where you multiply and add at every step.",
    "And if you want more practice questions like these, the Show Your Working study guide for your course is linked below. See you in the next one."],
  label="Summary", layout="center", els=[
  (0, "up",  '<div class="srow gap"><span class="eq pn">recursive</span><span class="sm">t<sub>n+1</sub> = r × t<sub>n</sub>, with t<sub>1</sub> = a</span></div>', "multiply by the same ratio", ""),
  (0, "up",  '<div class="srow"><span class="eq">r</span><span class="sm">any term ÷ the term before it</span></div>', "Divide neighbouring terms", ""),
  (0, "up",  '<div class="big gap">' + hl(TN + ' = a × r' + EX) + '</div>', "the n-th term is a", ""),
  (0, "up",  '<div class="srow"><span class="eq mr">power</span><span class="sm">n − 1, not n</span></div>', "power of n minus one", ""),
  (1, "stamp", '<div class="tag gap">Next up: First-order linear recurrence relations →</div>', None, ""),]))

# --- packaging -------------------------------------------------------------
YT = dict(
    title="Geometric Sequences: 1 Cent Becomes $5 Million",
    hook="How to find the nth term of a geometric sequence with the formula a × rⁿ⁻¹, the common ratio and a recursive rule. Worked examples on exponential growth and decay, plus an exam-style question.",
    chapters=["1 cent, doubled every day", "Common ratio, recursive and explicit rules", "Example 1: find the 8th term",
              "Day 30: why the power is 29", "What r does to the graph", "Example 2: frogs falling 15% a year",
              "Common mistakes that cost marks", "Exam-style question: find r, a and n", "Summary"],
    covered=["Testing for a geometric sequence and finding the common ratio",
             "The recursive rule (next term = r × this term) and the explicit rule for the nth term",
             "Why the power is n − 1, not n",
             "Graphs for growth, decay and a negative ratio",
             "Exponential decay: turning a percentage fall into a ratio",
             "Finding r, the first term and n from two given terms"],
    assumes="index laws and percentages",
    problems=[(2, "Is 5, 15, 45, 135, … geometric? Find the 8th term."),
              (3, "1 cent doubles every day. How much do you get on day 30?"),
              (5, "800 frogs fall by 15% a year. How many at the start of year 6, and when is it first below 200?"),
              (7, "A geometric sequence has third term 20 and sixth term 160. Find r, the first term, and which term equals 2560.")],
    tags=["geometric sequence", "geometric sequences", "common ratio", "nth term of a geometric sequence", "geometric progression",
          "recursive rule", "explicit rule", "exponential growth and decay", "penny doubled for 30 days"],
    hashtags=["maths", "geometricsequences", "sequences"],
)
THUMB = dict(title_a="GEOMETRIC", title_b="SEQUENCES", pen="1c, 2c, 4c, 8c, …",
             head="DAY 30<br><span class=\"hlwrap\">= ?<b></b></span>",
             stamp_big="× r", stamp_small="every time")
SHORTS = [dict(title="1 cent doubled for 30 days: don't type 2 to the 30", scenes=[0, 3],
               caption_hook="Typed 2^30? You're out by $5 million.")]
