"""Inverse normal: quantiles and finding mu or sigma (PRB14)."""
from math import sin, cos, pi, log, log2, exp, sqrt
from lib import graph, argand, circ, bell, TICK, CROSS, hl, strike, frac, num

ID = "PRB14"
TITLE = "The inverse normal"
FOOTER = "Probability"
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
def cv(f, a, b, n=120): return [(a + (b - a) * i / n, f(a + (b - a) * i / n)) for i in range(n + 1)]
def I(a, b): return "∫<sub>" + a + "</sub><sup>" + b + "</sup> "
SCENES = []
SCENES.append(dict(padtop=100, label="The hook", layout="center", beats=[
  "Some high IQ clubs only take the top two percent. IQ scores are normal, with a mean of one hundred, and a standard deviation of fifteen.",
  "So what score gets you in? You might think two standard deviations above the mean. That's one hundred and thirty.",
  "But one hundred and thirty isn't quite enough. To get the exact cut off, you have to run the normal distribution backwards."], els=[
  (0, "up", mono("Probability · inverse normal"), None, ""),
  (0, "pen", P("μ = 100, &nbsp;σ = 15", "pen big2"), "with a mean of", ""),
  (0, "up", '<div class="mid gap">Top 2%. What score?</div>', "standard deviation of", ""),
  (1, "pen", '<div class="pen big2 gap">' + strike("130") + '</div>', "That's one hundred", ""),
  (2, "stamp", '<div class="tag gap">Not quite enough</div>', "isn't quite enough", ""),]))
SCENES.append(dict(padtop=50, label="The idea", beats=[
  "Normally, you know a value, and you want the area. The inverse normal goes the other way. You know the area, and you want the value.",
  "On the calculator, it's inverse norm. And it nearly always wants the area to the left.",
  "So if the question gives you an area on the right, take it away from one first. If your course uses a z table, find the area inside the table, and read the z score backwards.",
  "If you know mu and sigma, put them in and you get x straight away. If one of them is missing, use the standard normal to get z.",
  "Then use z equals x minus mu, over sigma, and solve for whatever's missing."],
  right=bell("g1", 600, 440, shade=[(-3.5, 0.9)], ticks=[(0, "μ"), (0.9, "x = ?")], notes=[(-0.2, 0.35, "area known")], axis="", lines=[0.9]), right_beat=0, right_at="You know the area", els=[
  (1, "pen", L(1, "invNorm(" + hl("left area,") + " μ, σ)", "wl s"), "it's inverse norm", ""),
  (2, "pen", L(2, "right tail p ⇒ use 1 − p", "wl s"), "take it away from", ""),
  (3, "pen", L(3, "μ or σ missing: find z", "wl s"), "use the standard", ""),
  (4, "up", res("z = " + frac("x − μ", "σ") + ", then solve"), "Then use z", ""),]))
SCENES.append(dict(padtop=50, label="Example 1 · find the value", beats=[
  "Example one. X is normal, with mean sixty and standard deviation eight. Eighty five percent of values are less than k. Find k.",
  "Sketch it first. More than half the area is on the left, so k is above the mean.",
  "The left area is zero point eight five. Put in zero point eight five, sixty, eight.",
  "k is about sixty eight point three. It's above sixty, like the sketch said.",
  "If you're asked for the z score, it's about one point zero four. Sixty plus one point zero four lots of eight gives you the same answer."],
  right=bell("g2", 600, 440, shade=[(-3.5, 1.0364)], ticks=[(0, "60"), (1.0364, "k")], notes=[(-0.1, 0.35, "0.85")], lines=[1.0364]), right_beat=1, right_at="More than half", els=[
  (0, "pen", '<div class="pen">X ~ N(60, 8²), &nbsp;P(X &lt; k) = 0.85</div>', "X is normal", ""),
  (1, "pen", L(1, "k is above the mean", "wl s"), "so k is above", ""),
  (2, "pen", L(2, "invNorm(0.85, 60, 8)", "wl s"), "Put in zero", ""),
  (3, "up", res("k ≈ <b>68.3</b>"), "k is about", ""),
  (4, "up", '<div class="sm gap">or z ≈ 1.036, k = 60 + 8z</div>', "it's about one", ""),]))
SCENES.append(dict(padtop=50, label="Example 2 · the middle 90%", beats=[
  "Example two. Bottles are filled to a mean of five hundred millilitres, with a standard deviation of six. Between which two values, symmetrical about the mean, are the middle ninety percent?",
  "The middle is ninety percent, so there's ten percent outside. It's shared between two tails. Five percent each.",
  "So the lower value has zero point zero five on its left. The upper value has zero point nine five on its left. Not zero point nine.",
  "The z scores are plus and minus one point six four five. Six times that is nine point eight seven.",
  "So it's from about four hundred and ninety point one, to five hundred and nine point nine millilitres."],
  right=bell("g3", 600, 440, shade=[(-1.645, 1.645)], ticks=[(-1.645, "?"), (0, "500"), (1.645, "?")], notes=[(0, 0.35, "90%"), (-2.4, 0.2, "5%"), (2.4, 0.2, "5%")]), right_beat=1, right_at="The middle is", els=[
  (0, "pen", '<div class="pen">X ~ N(500, 6²)</div>', "with a standard", ""),
  (1, "pen", L(1, "tails: 10% ÷ 2 = 5% each", "wl s"), "It's shared between", ""),
  (2, "pen", L(2, "left areas: 0.05 and " + hl("0.95"), "wl s"), "The upper value", ""),
  (3, "pen", L(3, "500 ± 1.645 × 6", "wl s"), "The z scores are", ""),
  (4, "up", res("<b>490.1</b> mL to <b>509.9</b> mL"), "So it's from", ""),]))
SCENES.append(dict(padtop=50, label="Example 3 · find sigma", beats=[
  "Example three. A different machine also has a mean of five hundred. Four percent of its bottles have less than four hundred and ninety millilitres. Find the standard deviation.",
  "Sigma's missing, so go to z. Inverse norm of zero point zero four, on the standard normal, gives negative one point seven five one.",
  "It's negative, because four hundred and ninety is below the mean.",
  "Now z equals x minus mu, over sigma. Negative one point seven five one equals negative ten over sigma.",
  "Swap sigma and z. Sigma is negative ten over negative one point seven five one. About five point seven one millilitres."],
  right=bell("g4", 560, 420, shade=[(-3.5, -1.7507)], ticks=[(-1.7507, "490"), (0, "500")], notes=[(-2.5, 0.25, "4%")]), right_beat=0, right_at="Four percent of", els=[
  (0, "pen", '<div class="pen">μ = 500, &nbsp;P(X &lt; 490) = 0.04</div>', "Four percent of", ""),
  (1, "pen", L(1, "z = invNorm(0.04) ≈ −1.751", "wl s"), "Inverse norm of", ""),
  (3, "pen", L(2, "−1.751 = " + frac("490 − 500", "σ"), "wl s"), "Negative one point", ""),
  (4, "pen", L(3, "σ = " + frac("−10", "−1.751"), "wl s"), "Sigma is negative ten", ""),
  (4, "up", res("σ ≈ <b>5.71 mL</b>"), "About five point", ""),]))
SCENES.append(dict(padtop=50, label="Back to the hook", beats=[
  "Back to the IQ club. The top two percent, with a mean of one hundred, and a standard deviation of fifteen.",
  "Top two percent means two percent on the right. So there's ninety eight percent on the left.",
  "Inverse norm of zero point nine eight gives a z score of about two point zero five.",
  "Fifteen times that, plus one hundred, is about one hundred and thirty point eight. If scores are whole numbers, you need one hundred and thirty one.",
  "And one hundred and thirty? That's a z score of exactly two, and about two point three percent of people score above that. Close, but not the top two."],
  right=bell("g5", 600, 440, shade=[(2.0537, 3.5)], ticks=[(0, "100"), (2.0537, "?")], notes=[(2.75, 0.2, "2%"), (0, 0.35, "98%")], lines=[2.0537]), right_beat=1, right_at="Top two percent", els=[
  (1, "pen", L(1, "left area = 1 − 0.02 = 0.98", "wl s"), "So there's ninety", ""),
  (2, "pen", L(2, "z ≈ 2.054", "wl s"), "gives a z score", ""),
  (3, "pen", L(3, "x = 100 + 15 × 2.054", "wl s"), "Fifteen times that", ""),
  (3, "up", res("≈ 130.8, so you need <b>131</b>"), "is about one hundred", ""),
  (4, "up", '<div class="sm gap">P(X &gt; 130) ≈ 2.3%</div>', "about two point three", ""),]))
SCENES.append(dict(padtop=80, label="Mistakes that cost marks", layout="mistakes", beats=[
  "Now, the mistakes that cost marks.",
  "Mistake one. Using the right area. For the top ten percent of those IQ scores, students type in zero point one, and get about eighty one.",
  "The top ten percent can't start below the mean. Use the left area, zero point nine. It's about one hundred and nineteen.",
  "Mistake two. Losing the negative on z. In example three, students use positive one point seven five, and get sigma as negative five point seven one.",
  "A standard deviation is never negative. If x is below the mean, z is negative. So sigma is positive five point seven one."], els=[
  (0, "up", '<div class="mid mr">Mistakes that cost marks</div>', None, ""),
  (1, "up", mono("Mistake 1 · top 10%, N(100, 15²)", "mono gap"), None, ""),
  (1, "pen", bad("invNorm(0.1) ⇒ 80.8"), "students type", ""),
  (2, "pen", good("invNorm(0.9) ⇒ 119.2"), "Use the left", ""),
  (3, "up", mono("Mistake 2 · 490 is below the mean", "mono gap"), None, ""),
  (3, "pen", bad("z = 1.751 ⇒ σ = −5.71"), "students use", ""),
  (4, "pen", good("z = −1.751 ⇒ σ = 5.71"), "If x is below", ""),]))
SCENES.append(dict(padtop=0, label="Exam-style question", pause=1, beats=[
  "Here's an exam style question. The time it takes to get to school is normal. Ten percent of trips take less than twenty minutes. Twenty percent take more than thirty five minutes. Find the mean and the standard deviation, to one decimal place.",
  "Pause the video and have a go first.",
  "Welcome back. Two unknowns, so we need two equations. Twenty has ten percent on its left. z is about negative one point two eight two.",
  "Thirty five has twenty percent on its right, so eighty percent on its left. z is about zero point eight four two.",
  "Turn each one into x equals mu plus z sigma. Twenty is mu minus one point two eight two sigma. Thirty five is mu plus zero point eight four two sigma.",
  "Subtract them. The mu disappears. Fifteen is two point one two four sigma. So sigma is about seven point one minutes.",
  "Put that back in, with the unrounded sigma. Mu is about twenty nine point one minutes. That's between twenty and thirty five, so it makes sense."],
  right=bell("g7", 480, 380, shade=[(-3.5, -1.2816), (0.8416, 3.5)], ticks=[(-1.2816, "20"), (0, "μ"), (0.8416, "35")], notes=[(-2.2, 0.3, "10%"), (1.9, 0.4, "20%")]), right_beat=2, right_at="Two unknowns", els=[
  (0, "up", exam("Travel times are normal. 10% of trips take less than 20 minutes, and 20% take more than 35 minutes. Find the mean and the standard deviation, to 1 decimal place."), None, ""),
  (2, "pen", L(1, "P(X &lt; 20) = 0.1 ⇒ z ≈ −1.282", "wl s"), "Twenty has ten", ""),
  (3, "pen", L(2, "P(X &lt; 35) = 0.8 ⇒ z ≈ 0.842", "wl s"), "Thirty five has twenty", ""),
  (4, "pen", L(3, "20 = μ − 1.282σ, &nbsp;35 = μ + 0.842σ", "wl s"), "Twenty is mu", ""),
  (5, "up", res("15 = 2.124σ ⇒ σ ≈ 7.1 min", "res s"), "Fifteen is two", ""),
  (6, "up", res("μ = 20 + 1.282σ ≈ 29.1 min", "res s"), "Mu is about", ""),]))
SCENES.append(dict(padtop=130, label="Summary", layout="center", beats=[
  "So, sketch it, and turn the question into an area on the left. If you know mu and sigma, inverse norm gives you x. If one's missing, find z, and solve. And if x is below the mean, z is negative.",
  "Next up is random sampling and bias.",
  SIGN], els=[
  (0, "up", '<div class="mid">' + hl("Always use the left area") + '</div>', None, ""),
  (0, "up", srow("know μ, σ", "invNorm gives x"), "If you know mu", ""),
  (0, "up", srow("missing one", "find z, then solve", "pn"), "If one's missing", ""),
  (0, "up", srow("below μ", "z is negative", "mr"), "And if x is", ""),
  (1, "stamp", '<div class="tag gap">Next up: Random sampling →</div>', None, ""),]))

YT = dict(title="Inverse Normal: Find x, μ or σ in 3 Steps",
    hook="How to use the inverse normal distribution to find a cut-off value, the middle 90%, an unknown standard deviation, and both the mean and standard deviation at once.",
    chapters=["What score is the top 2%?", "Running the normal backwards", "Example 1: finding the value", "Example 2: the middle 90%", "Example 3: finding the standard deviation", "Back to the IQ club",
              "Common mistakes that cost marks", "Exam-style question", "Summary"],
    covered=["Quantiles and percentiles of a normal distribution", "Left areas and right tails", "The middle 90% of a distribution", "Finding an unknown mean or standard deviation", "Two equations for μ and σ"],
    assumes="z-scores and normal probabilities",
    problems=[(0, "IQ scores are normal with mean 100 and standard deviation 15. What score is the top 2%?"), (2, "X is normal with mean 60 and standard deviation 8. 85% of values are less than k. Find k."),
              (4, "The mean is 500 mL and 4% of bottles are under 490 mL. Find the standard deviation."), (7, "10% of trips take less than 20 minutes and 20% take more than 35. Find the mean and standard deviation.")],
    tags=["inverse normal", "invnorm", "normal distribution", "find the mean and standard deviation", "quantiles", "percentiles", "z scores", "maths methods", "maths advanced"],
    hashtags=["maths", "probability", "mathsmethods"])
THUMB = dict(title_a="INVERSE", title_b="NORMAL", pen="μ = 100, σ = 15",
    head='TOP 2%:<br><span class="hlwrap">WHAT IQ?<b></b></span>', stamp_big="131", stamp_small="not 130")
SHORTS = [dict(title="What IQ is the top 2%? It's not 130", scenes=[0, 5], caption_hook="130 isn't quite enough.")]
