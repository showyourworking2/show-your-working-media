"""The sample proportion (PRB16)."""
ID = "PRB16"
TITLE = "The sample proportion"
FOOTER = "Probability"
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
 "Exactly half of a city supports a new tram line. You ask one hundred random people.",
 "What's the chance your survey says sixty percent or more, and tells the completely wrong story?",
 "Most people guess it could never happen. It does, and you can calculate how often."],
 [(0,"up",mono("Probability · sample proportions"),None,""),(0,"pen",P("p = 0.5, &nbsp;n = 100","pen big2"),"one hundred random people",""),
  (1,"up",'<div class="mid gap">P(p̂ ≥ 0.6) = ?</div>',"sixty percent or more",""),(2,"stamp",'<div class="tag">Not zero.</div>',"It does","")], padtop=150, layout="center")
S("The idea", [
 "Let X be the number of people in your sample who say yes. From a large population, X is approximately binomial, with n trials and probability p.",
 "The sample proportion, p hat, is X divided by n.",
 "Because X changes from sample to sample, p hat is a random variable. It has its own distribution, with its own mean and spread."],
 [(0,"up",mono("The sample proportion"),None,""),(0,"pen",P("X ~ Bin(n, p)"),"approximately binomial",""),(1,"pen",P("p̂ = "+frac("X","n")),"X divided by n",""),
  (2,"stamp",ans("p̂ is a random variable"),"random variable","")], padtop=110, layout="center")
S("Example 1 · a tiny sample", [
 "Example one. Take only three people, with p equal to one half. X can be zero, one, two or three.",
 "So p hat can be zero, one third, two thirds, or one.",
 "The binomial probabilities are one eighth, three eighths, three eighths, and one eighth.",
 "The mean of p hat is one half, exactly p. That's always true, so p hat is an unbiased estimate."],
 [(0,"up",mono("Example 1 · n = 3, p = 0.5"),None,""),(1,"up",tb([["x","0","1","2","3"],["p̂","0","1/3","2/3","1"]],44),"p hat can be zero",""),
  (2,"up",tb([["probability","1/8","3/8","3/8","1/8"]],44),"binomial probabilities",""),(3,"stamp",ans("E(p̂) = p = 0.5"),"exactly p","")])
S("Mean and standard deviation", [
 "Here are the two formulas to know. The mean of p hat is p.",
 "The standard deviation of p hat is the square root of p, times one minus p, all over n.",
 "n is on the bottom, so bigger samples give a smaller spread. Four times the sample size halves the standard deviation.",
 "And when n is large, p hat is approximately normal. A common check is that n p, and n times one minus p, are both at least five. Some courses use ten, so follow yours."],
 [(0,"up",mono("The two formulas"),None,""),(0,"pen",P("E(p̂) = p"),"mean of p hat",""),(1,"pen",P("sd(p̂) = √( "+frac("p(1 − p)","n")+" )"),"standard deviation of p hat",""),
  (2,"up",'<div class="sm gap">n × 4 → sd ÷ 2</div>',"halves",""),(3,"up",res("large n: p̂ ≈ normal (np and n(1 − p) ≥ 5)"),"approximately normal","")], padtop=80)
S("Example 2 · mean and spread", [
 "Example two. Twenty percent of phones of one model have a faulty button, and you test one hundred of them.",
 "The mean of p hat is zero point two.",
 "The standard deviation is the square root of zero point two, times zero point eight, over one hundred. That's zero point zero four.",
 "n p is twenty and n times one minus p is eighty, so the normal approximation is fine."],
 [(0,"up",mono("Example 2 · p = 0.2, n = 100"),None,""),(1,"pen",L(1,"mean = 0.2"),"mean of p hat",""),
  (2,"pen",L(2,"sd = √(0.2 × 0.8 ÷ 100) = "+hl("0.04")),"square root",""),(3,"pen",L(3,"np = 20, n(1 − p) = 80 ✓"),"is twenty","")])
S("Example 3 · a probability", [
 "Example three. For the same phones, find the chance that more than twenty six percent of the sample are faulty.",
 "Standardise. z is zero point two six minus zero point two, over zero point zero four. That's one point five.",
 "The area to the right of z equals one point five is about zero point zero six six eight."],
 [(0,"up",mono("Example 3 · P(p̂ > 0.26)"),None,""),(1,"pen",L(1,"z = "+frac("0.26 − 0.2","0.04")+" = 1.5"),"Standardise",""),
  (2,"stamp",ans("P(p̂ > 0.26) ≈ 0.0668"),"area to the right","")], right=bell("b1",620,480,shade=[(1.5,3.5)],ticks=[(0,"0.2"),(1.5,"0.26")],axis="p̂"), right_beat=0, right_at="same phones")
S("Back to the hook", [
 "Back to the tram. p is zero point five, and n is one hundred.",
 "The standard deviation is the square root of zero point five times zero point five, over one hundred. That's zero point zero five.",
 "Sixty percent is two standard deviations above the mean. So z is two.",
 "The normal approximation gives about zero point zero two three. So roughly one survey in forty tells the wrong story that badly."],
 [(0,"up",mono("Back to the tram"),None,""),(1,"pen",L(1,"sd = √(0.5 × 0.5 ÷ 100) = 0.05"),"square root",""),(2,"pen",L(2,"z = (0.6 − 0.5) ÷ 0.05 = 2"),"two standard deviations",""),
  (3,"stamp",ans("P(p̂ ≥ 0.6) ≈ 0.023"),"zero point zero two three","")], right=bell("b2",620,480,shade=[(2,3.5)],ticks=[(0,"0.5"),(2,"0.6")],axis="p̂"), right_beat=0, right_at="Back to the tram")
mistakes("forgetting n", "sd = √(p(1 − p))", "sd = √(p(1 − p) ÷ n)", "",
 "count or proportion", "E(p̂) = np", "E(X) = np but E(p̂) = p", "",
 ["Now, the mistakes that cost marks.",
  "Mistake one. Leaving n out of the standard deviation.",
  "It goes under the square root, on the bottom. Without it, a sample of a thousand would be as noisy as a sample of one.",
  "Mistake two. Mixing up the count and the proportion, and writing that the mean of p hat is n p.",
  "n p is the mean of the count, X. The mean of the proportion, p hat, is just p."],
 ["Leaving n out","under the square root","mean of p hat is n p","mean of the count"])
S("Exam-style question", [
 "Here's an exam style question. Thirty six percent of a town cycles to work, and one hundred and forty four workers are sampled. Part a. Find the mean and standard deviation of p hat. Part b. Estimate the probability that p hat is below zero point three. Part c. What sample size makes the standard deviation at most zero point zero two?",
 "Pause the video and have a go first.",
 "Welcome back. Part a. The mean is zero point three six. The standard deviation is the square root of zero point three six times zero point six four, over one hundred and forty four, which is zero point zero four.",
 "Part b. z is zero point three minus zero point three six, over zero point zero four. That's negative one point five, so the probability is about zero point zero six six eight.",
 "Part c. The square root of zero point two three zero four over n has to be at most zero point zero two. Square both sides, so zero point two three zero four over n is at most zero point zero zero zero four. So n is at least five hundred and seventy six."],
 [(0,"up",exam("p = 0.36, n = 144. (a) Mean and sd of p̂. (b) P(p̂ &lt; 0.3). (c) Smallest n with sd ≤ 0.02."),None,""),
  (2,"pen",L(1,"(a) mean 0.36, sd = "+hl("0.04"),"wl s"),"The mean is",""),(3,"pen",L(2,"(b) z = (0.3 − 0.36) ÷ 0.04 = −1.5, P ≈ "+hl("0.0668"),"wl s"),"z is zero point three",""),
  (4,"pen",L(3,"(c) √(0.2304 ÷ n) ≤ 0.02, so 0.2304 ÷ n ≤ 0.0004","wl s"),"over n",""),(4,"stamp",ans("n ≥ 576"),"at least five hundred","")], padtop=40, pause=1)
S("Summary", [
 "So, the sample proportion in three lines. p hat is the count over n. Its mean is p. Its standard deviation is the square root of p, one minus p, over n, and for large n it's close to normal.",
 "Next up in the playlist is confidence intervals for proportions, where you'll work backwards from p hat to p.", SIGN],
 [(0,"up",srow("p̂","X ÷ n"),"count over n",""),(0,"up",srow("mean","p","pn"),"mean is p",""),(0,"up",srow("sd","√(p(1 − p) ÷ n)","mr"),"standard deviation",""),
  (1,"stamp",nxt("Confidence intervals"),None,"")], padtop=170, layout="center")
YT = dict(title="Sample Proportion: Mean, SD and p-hat in 3 Steps",
 hook="How to find the mean and standard deviation of a sample proportion p hat, use the normal approximation, and calculate probabilities.",
 chapters=["Can a survey be that wrong?","What is p hat?","A tiny sample","Mean and standard deviation","Example: mean and spread","Example: a probability","Back to the hook","Common mistakes that cost marks","Exam-style question","Summary"],
 covered=["p hat = X/n as a random variable","Mean p and standard deviation √(p(1−p)/n)","The normal approximation","Choosing a sample size"],
 assumes="the binomial and normal distributions",
 problems=[(5,"Find P(p̂ > 0.26) when p = 0.2 and n = 100."),(8,"p = 0.36, n = 144: mean, sd, a probability and a sample size.")],
 tags=["sample proportion","sampling distribution","p hat","standard deviation of p hat","normal approximation","maths methods unit 4","sample proportions explained","binomial proportion","year 12 statistics"],
 hashtags=["maths","statistics","mathsmethods"])
THUMB = dict(title_a="SAMPLE ", title_b="PROPORTION", pen="p̂ = X ÷ n", head='SURVEY SAYS <span class="hlwrap">WRONG?<b></b></span>', stamp_big="p̂", stamp_small="varies")
SHORTS = [dict(title="How often is a survey THIS wrong?", scenes=[0, 6], caption_hook="Half say yes. Your survey says 60%.")]
