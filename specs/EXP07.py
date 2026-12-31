"""Exponential and log models (EXP07)."""
from math import sin, cos, pi, log, log2, exp, sqrt
from lib import graph, argand, circ, TICK, CROSS, hl, strike, frac, num

ID = "EXP07"
TITLE = "Exponential and log models"
FOOTER = "Exponentials & logs"
def L(n, t, c="wl"): return '<div class="%s">' % c + num(n) + '<span class="pen">' + t + '</span></div>'
def P(t, c="pen huge"): return '<div class="%s">%s</div>' % (c, t)
def mono(t, c="mono"): return '<div class="%s">%s</div>' % (c, t)
def res(t, c="res"): return '<div class="%s">' % c + TICK + '<span class="sm">' + t + '</span></div>'
def bad(t): return '<div class="mrow"><div class="wrong">' + CROSS + '<span class="pen">' + strike(t) + '</span></div></div>'
def good(t): return '<div class="mrow"><div class="right">' + TICK + '<span class="pen">' + t + '</span></div></div>'
def srow(a, b, c=""): return '<div class="srow"><span class="eq %s">%s</span><span class="sm">%s</span></div>' % (c, a, b)
def exam(t): return '<div class="qbox"><span class="tag small">Exam-style</span><span class="qtext">%s</span></div>' % t
def card(eq, g, cap, c=""): return '<div class="card"><div class="eq %s">%s</div>%s<div class="pen sm2">%s</div></div>' % (c, eq, g, cap)
SIGN = "And if you want more practice questions like these, the Show Your Working study guide for your course is linked below. See you in the next one."


def pw(b, p): return b + "<sup>" + p + "</sup>"

SCENES = []
SCENES.append(dict(padtop=110, label="The hook", layout="center", beats=[
  "One earthquake is magnitude four. Another is magnitude eight. How much more does the ground shake in the second one?",
  "Eight is double four, so it must be twice as much. Right?",
  "It's ten thousand times as much. The Richter scale is a log scale, and log scales hide enormous numbers. Let me show you how to read them, and the exponential models that go with them."], els=[
  (0, "up", mono("Exponentials and logs · models"), None, ""),
  (0, "pen", P("4.0 &nbsp;vs&nbsp; 8.0"), "Another is magnitude", ""),
  (1, "pen", '<div class="pen big2 gap">' + strike("× 2") + '</div>', "twice as much", ""),
  (2, "stamp", '<div class="tag gap">× 10 000</div>', "ten thousand times", ""),]))
SCENES.append(dict(padtop=50, label="Growth, decay and half-life", beats=[
  "Start with exponential models. A equals A nought, times e to the k t. A nought is the starting amount. t is time.",
  "If k is positive, it grows. If k is negative, it decays.",
  "For decay, people often give you the half life. That's the time it takes to halve, and it's the same no matter when you start. Each equal step halves it again.",
  "To find it, put A equal to half of A nought. So e to the k t is one half.",
  "Take natural logs. k t is log of a half, which is negative log two. So the half life is negative log two, over k. k is negative, so that comes out positive."],
  right=graph("g1", 560, 480, (-0.6, 5.2), (-14, 112), [(lambda t: 100 * 0.5 ** t if t >= 0 else None, "blue")], points=[(0, 100), (1, 50), (2, 25), (3, 12.5)], labels=[(1, 50, "half left"), (2, 25, "a quarter"), (3, 12.5, "an eighth")], axis="t"), right_beat=2, right_at="That's the time", els=[
  (0, "pen", '<div class="pen big2">' + hl("A = A₀" + pw("e", "kt")) + '</div>', "A equals A nought", ""),
  (1, "pen", L(1, "k &gt; 0 growth, &nbsp;k &lt; 0 decay"), "If k is positive", ""),
  (3, "pen", L(2, pw("e", "kt") + " = 1/2"), "So e to the", ""),
  (4, "pen", L(3, "kt = ln(1/2) = −ln 2"), "k t is log", ""),
  (4, "up", res("half-life = −ln 2 ÷ k"), "So the half life", ""),]))
SCENES.append(dict(padtop=70, label="Example 1 · carbon dating", beats=[
  "Example one. Carbon fourteen has a half life of five thousand, seven hundred and thirty years. A bone has thirty percent of its carbon fourteen left. How old is it?",
  "Find k first. After five thousand seven hundred and thirty years, half is left. So k is negative log two, over five thousand seven hundred and thirty. Don't round it. Keep it in the calculator.",
  "Now thirty percent left means e to the k t is zero point three.",
  "Take natural logs, and divide by k. t is log of zero point three, over k.",
  "That's about nine thousand, nine hundred and fifty years. Does it make sense? Two half lives would leave a quarter, and that takes about eleven and a half thousand years. We've got a bit more than a quarter, so a bit less time. Good."], els=[
  (0, "up", '<div class="sm">Half-life 5730 years, 30% left. How old?</div>', "How old is it", ""),
  (1, "pen", L(1, "k = −ln 2 ÷ 5730"), "So k is negative", ""),
  (2, "pen", L(2, pw("e", "kt") + " = 0.3"), "Now thirty percent", ""),
  (3, "pen", L(3, "t = ln 0.3 ÷ k"), "t is log of", ""),
  (4, "up", res("t ≈ <b>9950 years</b>"), "about nine thousand", ""),
  (4, "up", '<div class="sm gap">Check: 25% left would take 2 × 5730 = 11 460 years.</div>', "Two half lives", ""),]))
SCENES.append(dict(padtop=70, label="Example 2 · find k from data", beats=[
  "Example two. A culture starts with five hundred bacteria. Three hours later, there are twelve hundred. If it grows exponentially, when does it reach ten thousand?",
  "A nought is five hundred. At t equals three, five hundred e to the three k is twelve hundred.",
  "Divide by five hundred. e to the three k is two point four. So k is log of two point four, over three. About zero point two nine two.",
  "Now set A to ten thousand. Divide by five hundred again. e to the k t is twenty.",
  "So t is log twenty over k. Using the exact k, that's about ten point three hours."], els=[
  (0, "up", '<div class="sm">500 at the start, 1200 after 3 h. When is it 10 000?</div>', "when does it reach", ""),
  (1, "pen", L(1, "500" + pw("e", "3k") + " = 1200"), "five hundred e to", ""),
  (2, "pen", L(2, "k = ln 2.4 ÷ 3 ≈ " + hl("0.292")), "So k is log", ""),
  (3, "pen", L(3, "500" + pw("e", "kt") + " = 10 000 ⇒ " + pw("e", "kt") + " = 20"), "e to the k t is twenty", ""),
  (4, "up", res("t = ln 20 ÷ k ≈ <b>10.3 hours</b>"), "So t is log", ""),]))
SCENES.append(dict(padtop=60, label="Log scales", beats=[
  "Now, log scales. When numbers run from tiny to gigantic, you take the log of them, in base ten, so they fit on a normal scale.",
  "Earthquakes. On the Richter scale, the magnitude is log of A over A nought, where A is the size of the shaking, and A nought is a tiny reference amount.",
  "Sound. The level in decibels is ten times log of I over I nought. I is the intensity, and I nought is the quietest sound you can hear.",
  "Acidity. pH is negative log of the hydrogen ion concentration. The minus means a lower pH is more acidic.",
  "Here's what to remember. Up one on Richter is times ten. Up ten decibels is times ten. Down one in pH is times ten."], els=[
  (1, "pen", L(1, "Richter: &nbsp;M = log₁₀(A/A₀)"), "On the Richter", ""),
  (2, "pen", L(2, "decibels: &nbsp;L = 10 log₁₀(I/I₀)"), "The level in", ""),
  (3, "pen", L(3, "pH = −log₁₀[H⁺]"), "pH is negative", ""),
  (4, "up", res("Richter +1: × 10"), "Up one on", ""),
  (4, "up", res("+10 dB: × 10 intensity"), "Up ten decibels", ""),
  (4, "up", res("pH −1: × 10 acid"), "Down one in", ""),]))
SCENES.append(dict(padtop=70, label="Example 3 · comparing sounds", beats=[
  "Example three. A concert is one hundred and ten decibels. A conversation is sixty. How many times more intense is the concert?",
  "Subtract the two levels. Fifty equals ten log of the concert's intensity, minus ten log of the conversation's. The I noughts cancel.",
  "Use the log law. Subtracting logs means dividing. So fifty equals ten log of the ratio.",
  "Divide by ten. Log of the ratio is five. So the ratio is ten to the five. One hundred thousand times.",
  "The same trick works on any log scale. Subtract the readings, and the difference tells you the ratio."], els=[
  (0, "pen", '<div class="pen">110 dB vs 60 dB</div>', "A conversation is", ""),
  (1, "pen", L(1, "110 − 60 = 10 log₁₀ I₁ − 10 log₁₀ I₂"), "Fifty equals ten log of the concert", ""),
  (2, "pen", L(2, "50 = 10 log₁₀(I₁/I₂)"), "So fifty equals", ""),
  (3, "pen", L(3, "log₁₀(I₁/I₂) = 5"), "Log of the ratio", ""),
  (3, "up", res("I₁/I₂ = 10⁵ = <b>100 000</b>"), "So the ratio is", ""),]))
SCENES.append(dict(padtop=80, label="Back to the hook", beats=[
  "Back to the earthquakes. Magnitude eight and magnitude four.",
  "Magnitude is log of A over A nought, where A is the size of the shaking, and A nought is a fixed reference amount. Turn it around. A is A nought, times ten to the M.",
  "The big one is A nought times ten to the eight. The small one is A nought times ten to the four.",
  "Divide them. Ten to the eight minus four. Ten to the four. That's ten thousand times the shaking.",
  "So on a log scale, look at the difference between the numbers, not how many times bigger one is."], els=[
  (0, "pen", '<div class="pen big2">M = 8 &nbsp;and&nbsp; M = 4</div>', "Magnitude eight", ""),
  (1, "pen", L(1, "M = log₁₀(A/A₀) ⇒ A = A₀ × " + pw("10", "M")), "A is A nought", ""),
  (3, "pen", L(2, frac("A₀ × 10⁸", "A₀ × 10⁴") + " = " + pw("10", "8 − 4")), "Divide them", ""),
  (3, "up", res("= 10⁴ = <b>10 000 times</b>"), "Ten to the four. That's", ""),
  (4, "up", '<div class="sm gap">' + hl("Log scale: use the difference.") + '</div>', "look at the difference", ""),]))
SCENES.append(dict(padtop=80, label="Mistakes that cost marks", layout="mistakes", beats=[
  "Now, the mistakes that cost marks.",
  "Mistake one. Adding decibels. One speaker is eighty decibels. Students say two of them make one hundred and sixty.",
  "The intensity doubles, not the decibels. Doubling inside the log adds ten log two, and that is about three. So two speakers make about eighty three.",
  "Mistake two. Rounding k too early. In the bacteria question, students use zero point three for k, and get ten hours.",
  "Keep the exact value, log of two point four over three, right to the end. It's ten point three."], els=[
  (0, "up", '<div class="mid mr">Mistakes that cost marks</div>', None, ""),
  (1, "up", mono("Mistake 1 · two 80 dB speakers", "mono gap"), None, ""),
  (1, "pen", bad("80 + 80 = 160 dB"), "Students say", ""),
  (2, "pen", good("80 + 10 log₁₀ 2 ≈ 83 dB"), "adds ten log two", ""),
  (3, "up", mono("Mistake 2 · rounding early", "mono gap"), None, ""),
  (3, "pen", bad("k = 0.3 ⇒ t ≈ 10.0 h"), "students use", ""),
  (4, "pen", good("k = ln 2.4 ÷ 3 ⇒ t ≈ 10.3 h"), "Keep the exact", ""),]))
SCENES.append(dict(padtop=0, label="Exam-style question", pause=1, beats=[
  "Here's an exam style question. The mass of a drug in the blood is M equals two hundred e to the negative k t, in milligrams, after t hours. After four hours, there are one hundred and fifty milligrams left. Part a. Show that k is one quarter of log four thirds. Part b. Find the half life. Part c. The next dose is given when fifty milligrams are left. When is that?",
  "Pause the video and have a go first.",
  "Welcome back. Part a. Two hundred e to the negative four k is one hundred and fifty. So e to the negative four k is three quarters.",
  "Take natural logs. Negative four k is log of three quarters. Flip the fraction, and the sign changes. Four k is log of four thirds. Divide by four.",
  "Part b. Here the minus sign is already in the model, so k is positive. The half life is log two over k. About nine point six hours.",
  "Part c. Fifty is a quarter of two hundred. e to the negative k t is one quarter. Same flip as before, so k t is log four, and t is log four over k.",
  "That's about nineteen point three hours. And it should be two half lives, because a quarter is a half of a half. It is, if you use the unrounded half life."], els=[
  (0, "up", exam("M = 200" + pw("e", "−kt") + " mg after t hours, and M = 150 when t = 4. (a) Show that k = (1/4)\u00a0ln(4/3). (b) Find the half-life. (c) When is M = 50?"), None, ""),
  (2, "pen", L(1, "200" + pw("e", "−4k") + " = 150 ⇒ " + pw("e", "−4k") + " = 3/4", "wl s"), "Two hundred e", ""),
  (3, "pen", L(2, "−4k = ln(3/4) ⇒ 4k = ln(4/3)", "wl s"), "Negative four k", ""),
  (3, "up", res("(a) k = (1/4) ln(4/3)", "res s"), "Divide by four", ""),
  (4, "up", res("(b) ln 2 ÷ k ≈ 9.6 hours", "res s"), "The half life is", ""),
  (5, "pen", L(3, pw("e", "−kt") + " = 1/4 ⇒ t = ln 4 ÷ k", "wl s"), "e to the negative k t", ""),
  (6, "up", res("(c) ≈ 19.3 hours", "res s"), "about nineteen", ""),]))
SCENES.append(dict(padtop=130, label="Summary", layout="center", beats=[
  "So, find k from the data and keep it exact. Take natural logs to get t. The half life is log two over the size of k. And on a log scale, subtract the readings, because each step multiplies.",
  "Next up is the derivative from first principles.",
  SIGN], els=[
  (0, "up", '<div class="big">' + hl("A = A₀" + pw("e", "kt")) + '</div>', None, ""),
  (0, "up", srow("k", "from the data, keep it exact"), "find k from", ""),
  (0, "up", srow("half-life", "ln 2 ÷ |k|", "pn"), "The half life is", ""),
  (0, "up", srow("log scale", "+1 step means × 10", "mr"), "And on a log", ""),
  (1, "stamp", '<div class="tag gap">Next up: First principles →</div>', None, ""),]))

YT = dict(title="Log Scales: Why Magnitude 8 Is 10 000 × Magnitude 4",
    hook="Exponential growth and decay models, half-life and carbon dating, plus log scales: the Richter scale, decibels and pH, with worked examples.",
    chapters=["Magnitude 4 vs magnitude 8", "Growth, decay and half-life", "Example 1: carbon dating", "Example 2: finding k from data", "Richter, decibels and pH", "Example 3: comparing two sounds",
              "Back to the earthquakes", "Common mistakes that cost marks", "Exam-style question", "Summary"],
    covered=["Exponential growth and decay with e", "Half-life", "Finding k from data", "The Richter scale, decibels and pH", "Comparing two values on a log scale"],
    assumes="the natural log and the log laws",
    problems=[(2, "Carbon-14 has a half-life of 5730 years. How old is a bone with 30% left?"), (3, "500 bacteria become 1200 in 3 hours. When are there 10 000?"),
              (5, "How many times more intense is 110 dB than 60 dB?"), (8, "M = 200e^(−kt), and M = 150 when t = 4. Find k, the half-life, and when M = 50.")],
    tags=["exponential models", "exponential growth and decay", "half life", "carbon dating maths", "log scales", "richter scale", "decibels", "ph scale", "logarithms", "maths methods"],
    hashtags=["maths", "logarithms", "exponentials"])
THUMB = dict(title_a="LOG", title_b="SCALES", pen="4.0 vs 8.0",
    head='NOT<br><span class="strike">DOUBLE<b></b></span>', stamp_big="10⁴", stamp_small="times")
SHORTS = [dict(title="Magnitude 8 isn't twice magnitude 4", scenes=[0, 6], caption_hook="It isn't twice the shaking.")]
