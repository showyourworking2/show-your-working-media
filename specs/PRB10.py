"""Binomial mean, variance and how many trials problems (PRB10)."""
from lib import TICK, CROSS, hl, strike, frac, num, table

ID = "PRB10"
TITLE = "Binomial mean, variance and how many trials"
FOOTER = "Probability"

SCENES = []
SCENES.append(dict(padtop=120, beats=[
    "Quick one. A binomial variable has mean six and variance four point two. Find n and p.",
    "Lots of students divide the mean by the variance, six over four point two. It looks right. But that gives nothing useful, because the variance has an extra factor of one minus p.",
    "The fix is to divide the variance by the mean, and then we'll handle how many trials problems."],
  label="The hook", layout="center", els=[
  (0, "up",  '<div class="mono">Exam trap · finding n and p</div>', None, ""),
  (0, "pen", '<div class="pen huge">Mean 6, Var 4.2. Find n, p.</div>', "mean six and variance four point two", ""),
  (1, "pen", '<div class="pen mr big2">' + strike('6 ÷ 4.2') + '</div>', "six over four point two", ""),
  (1, "stamp", '<div class="tag">Var ÷ mean instead.</div>', "extra factor", ""),
  (2, "up",  '<div class="big gap">' + hl('Var ÷ mean') + ' = 1 − p</div>', "variance by the mean", ""),]))

SCENES.append(dict(padtop=100, beats=[
    "For a binomial, the mean is n p and the variance is n p times one minus p.",
    "So the variance is the mean times one minus p. That's the key link between them.",
    "Dividing variance by mean gives one minus p. Then p, and then n, follow."],
  label="The idea", els=[
  (0, "up",  '<div class="mono">Two facts, two unknowns</div>', None, ""),
  (0, "pen", '<div class="wl">' + num(1) + '<span class="pen">mean = np, Var = np(1 − p)</span></div>', "n p and the variance", ""),
  (1, "pen", '<div class="wl">' + num(2) + '<span class="pen">Var = mean × (1 − p)</span></div>', "key link", ""),
  (2, "pen", '<div class="wl">' + num(3) + '<span class="pen">' + hl('Var ÷ mean = 1 − p') + '</span></div>', "one minus p", ""),]))

SCENES.append(dict(padtop=100, beats=[
    "Here is the method for finding n and p.",
    "Step one. Divide the variance by the mean. That equals one minus p, so solve for p.",
    "Step two. Use the mean. Divide it by p to get n.",
    "Step three. Check that n is a whole number, and p is between nought and one."],
  label="The rules", layout="center", els=[
  (0, "up",  '<div class="mono">Finding n and p</div>', None, ""),
  (1, "pen", '<div class="wl">' + num(1) + '<span class="pen">Var ÷ mean = 1 − p, so p</span></div>', "solve for p", ""),
  (2, "pen", '<div class="wl">' + num(2) + '<span class="pen">n = mean ÷ p</span></div>', "to get n", ""),
  (3, "pen", '<div class="wl">' + num(3) + '<span class="pen">' + hl('n whole, 0 < p < 1') + '</span></div>', "whole number", ""),]))

SCENES.append(dict(padtop=60, beats=[
    "Example one. X is binomial with n trials, probability nought point four, and mean eight. Find n and the variance.",
    "The mean is n p, so eight equals n times nought point four.",
    "Divide. n is twenty.",
    "The variance is twenty times nought point four times nought point six, which is four point eight."],
  label="Example 1", els=[
  (0, "up",  '<div class="mono">Example 1 · find n</div>', None, ""),
  (0, "pen", '<div class="pen huge">p = 0.4, mean = 8</div>', "nought point four", ""),
  (1, "pen", '<div class="wl">' + num(1) + '<span class="pen">np = 8, so n × 0.4 = 8</span></div>', "eight equals", ""),
  (2, "pen", '<div class="wl">' + num(2) + '<span class="pen">n = 20</span></div>', "twenty", ""),
  (3, "up",  '<div class="res">' + TICK + '<span class="sm"><b>Var = 20 × 0.4 × 0.6 = 4.8</b></span></div>', "four point eight", ""),]))

SCENES.append(dict(padtop=60, beats=[
    "Example two. X is binomial, with mean twelve and variance three. Find n and p.",
    "Divide the variance by the mean. Three over twelve is a quarter.",
    "So one minus p is a quarter, and p is three quarters.",
    "Now n is the mean over p. Twelve divided by three quarters is sixteen."],
  label="Example 2", els=[
  (0, "up",  '<div class="mono">Example 2 · both unknown</div>', None, ""),
  (0, "pen", '<div class="pen huge">Mean 12, Var 3</div>', "mean twelve and variance three", ""),
  (1, "pen", '<div class="wl">' + num(1) + '<span class="pen">3 ÷ 12 = ¼ = 1 − p</span></div>', "a quarter", ""),
  (2, "pen", '<div class="wl">' + num(2) + '<span class="pen">p = ¾</span></div>', "three quarters", ""),
  (3, "up",  '<div class="res">' + TICK + '<span class="sm"><b>n = 12 ÷ ¾ = 16</b></span></div>', "sixteen", ""),]))

SCENES.append(dict(padtop=60, beats=[
    "Example three. Each trial succeeds with probability nought point two. How many trials do we need so that at least one success has probability above nought point nine?",
    "The probability of at least one is one minus nought point eight to the n. We need that above nought point nine.",
    "Rearrange. Nought point eight to the n must be below nought point one.",
    "Take the natural log of both sides. n times the natural log of nought point eight is below the natural log of nought point one.",
    "The natural log of nought point eight is negative, so dividing flips the inequality. n is above ten point three one, so n is eleven."],
  label="Example 3", els=[
  (0, "up",  '<div class="mono">Example 3 · how many trials</div>', None, ""),
  (0, "pen", '<div class="pen huge">P(at least one) &gt; 0.9, p = 0.2</div>', "at least one success", ""),
  (1, "pen", '<div class="wl">' + num(1) + '<span class="pen">1 − 0.8ⁿ &gt; 0.9</span></div>', "one minus nought point eight", ""),
  (2, "pen", '<div class="wl">' + num(2) + '<span class="pen">0.8ⁿ &lt; 0.1</span></div>', "below nought point one", ""),
  (3, "pen", '<div class="wl">' + num(3) + '<span class="pen">n ln 0.8 &lt; ln 0.1</span></div>', "natural log of both sides", ""),
  (4, "up",  '<div class="res">' + TICK + '<span class="sm"><b>n &gt; 10.31, so n = 11</b></span></div>', "n is eleven", ""),]))

SCENES.append(dict(padtop=100, padtop_v=0, beats=[
    "Now back to the opening question. The mean is six and the variance is four point two.",
    "Variance over mean is four point two over six, which is nought point seven. So p is nought point three.",
    "Then n is six over nought point three, which is twenty."],
  label="Back to the hook", layout="center", els=[
  (0, "pen", '<div class="pen huge">Mean 6, Var 4.2</div>', "mean is six", ""),
  (1, "pen", '<div class="wl">' + num(1) + '<span class="pen">4.2 ÷ 6 = 0.7 = 1 − p</span></div>', "nought point seven", ""),
  (2, "up",  '<div class="res">' + TICK + '<span class="sm"><b>p = 0.3, n = 20</b></span></div>', "which is twenty", ""),]))

SCENES.append(dict(padtop=120, beats=[
    "Now, the mistakes that cost marks.",
    "Mistake one. Dividing the mean by the variance. It's variance over mean that gives one minus p.",
    "Mistake two. Rounding n down. For at least questions, you must round up, since you need to pass the target.",
    "And always check that n comes out whole."],
  label="Mistakes that cost marks", layout="mistakes", els=[
  (0, "up",  '<div class="mid mr">Mistakes that cost marks</div>', None, ""),
  (1, "up",  '<div class="mono gap">Mistake 1 · wrong ratio</div>', None, ""),
  (1, "pen", '<div class="mrow"><div class="wrong">' + CROSS + '<span class="pen">' + strike('mean ÷ Var = 1 − p') + '</span></div></div>', "mean by the variance", ""),
  (1, "pen", '<div class="mrow"><div class="right">' + TICK + '<span class="pen">Var ÷ mean = 1 − p</span></div></div>', "variance over mean", ""),
  (2, "up",  '<div class="mono gap">Mistake 2 · rounding</div>', None, ""),
  (2, "pen", '<div class="mrow"><div class="wrong">' + CROSS + '<span class="pen">' + strike('n = 10.31 → 10') + '</span></div></div>', "Rounding n down", ""),
  (2, "pen", '<div class="mrow"><div class="right">' + TICK + '<span class="pen">round up: n = 11</span></div></div>', "round up", ""),]))

SCENES.append(dict(padtop=0, beats=[
    "To finish, an exam style question. X is binomial, with mean twelve and variance seven point two. Find n and p, and the standard deviation.",
    "Pause the video and have a go first.",
    "Welcome back. Variance over mean is seven point two over twelve, which is nought point six.",
    "That's one minus p, so p is nought point four.",
    "Then n is twelve over nought point four, which is thirty.",
    "The standard deviation is the square root of seven point two.",
    "That's about two point six eight."],
  label="Exam-style question", pause=1, els=[
  (0, "up",  '<div class="qbox"><span class="tag small">Exam-style</span><span class="qtext">Binomial: mean 12, variance 7.2. Find n, p and SD.</span></div>', None, ""),
  (2, "pen", '<div class="wl s">' + num(1) + '<span class="pen">7.2 ÷ 12 = 0.6 = 1 − p</span></div>', "nought point six", ""),
  (3, "pen", '<div class="wl s">' + num(2) + '<span class="pen">p = 0.4</span></div>', "p is nought point four", ""),
  (4, "pen", '<div class="wl s">' + num(3) + '<span class="pen">n = 12 ÷ 0.4 = 30</span></div>', "thirty", ""),
  (5, "pen", '<div class="wl s">' + num(4) + '<span class="pen">SD = √7.2</span></div>', "square root", ""),
  (6, "pen", '<div class="wl s">' + num(5) + '<span class="pen ans">' + hl('SD ≈ 2.68') + '</span></div>', "two point six eight", ""),]))

SCENES.append(dict(padtop=150, beats=[
    "So, binomial mean, variance and how many trials. The mean is n p, and the variance is n p times one minus p.",
    "To find n and p, divide variance by mean to get one minus p, then divide the mean by p.",
    "For at least one problems, solve with logs, and round n up.",
    "Next in the playlist is continuous random variables and P D Fs.",
    "And if you want more practice questions like these, the Show Your Working study guide for your course is linked below. See you in the next one."],
  label="Summary", layout="center", els=[
  (0, "up",  '<div class="big">' + hl('np and np(1 − p)') + '</div>', None, ""),
  (0, "up",  '<div class="srow"><span class="eq">mean</span><span class="sm">n p</span></div>', "The mean is n p", ""),
  (1, "up",  '<div class="srow"><span class="eq pn">Var ÷ mean</span><span class="sm">equals 1 − p</span></div>', "divide variance by mean", ""),
  (2, "up",  '<div class="srow"><span class="eq mr">n</span><span class="sm">round up for at least</span></div>', "round n up", ""),
  (3, "stamp", '<div class="tag gap">Next up: Continuous random variables and PDFs →</div>', None, ""),]))

YT = dict(
    title="Binomial Mean, Variance and How Many Trials (Find n, p)",
    hook="Binomial mean, variance and how many trials problems: E(X) = np, Var(X) = np(1 - p), finding n and p from the mean and variance, and solving at least one problems with logs. Worked examples, an exam-style question, plus the exam trap of dividing mean by variance.",
    chapters=["The n and p trap", "Two facts, two unknowns", "The method",
              "Example 1: find n", "Example 2: find n and p", "Example 3: how many trials",
              "Back to the hook: mean 6, variance 4.2", "Common mistakes that cost marks", "Exam-style question", "Summary"],
    covered=["E(X) = np and Var(X) = np(1 - p)",
             "Variance divided by mean equals 1 - p",
             "Finding n and p from the mean and variance",
             "At least one problems with logarithms",
             "Why n must be rounded up",
             "Checking n is a whole number"],
    assumes="the binomial distribution",
    problems=[(0, "Binomial with mean 6 and variance 4.2. Find n and p."),
              (3, "X ~ B(n, 0.4) with mean 8. Find n and the variance."),
              (4, "Binomial with mean 12 and variance 3. Find n and p."),
              (5, "p = 0.2. Find the least n so P(at least one success) > 0.9."),
              (8, "Binomial with mean 12 and variance 7.2. Find n, p and the SD.")],
    tags=["binomial mean and variance", "find n and p binomial", "binomial how many trials", "at least one binomial logs", "np(1-p)",
          "binomial distribution", "probability maths methods", "maths methods statistics", "discrete random variable"],
    hashtags=["maths", "probability", "statistics"],
)
THUMB = dict(title_a="BINOMIAL", title_b="FIND n, p", pen="Mean 6, Var 4.2. n = ?",
             head="<span class=\"hlwrap\">VAR ÷ MEAN<b></b></span>",
             stamp_big="n = 20", stamp_small="p = 0.3")
SHORTS = [dict(title="Binomial mean 6, variance 4.2: find n and p", scenes=[0, 6],
               caption_hook="Mean over variance? That's the wrong way round.")]
