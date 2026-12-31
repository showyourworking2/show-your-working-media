"""Confidence intervals for proportions (PRB17)."""
ID = "PRB17"
TITLE = "Confidence intervals for proportions"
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
 "A poll of four hundred voters shows fifty two percent for one candidate. The headline says she's winning.",
 "Is she? From this poll alone, you can't say.",
 "In a few minutes you'll calculate the margin of error, and see why."],
 [(0,"up",mono("Probability · confidence intervals"),None,""),(0,"pen",P("p̂ = 0.52, &nbsp;n = 400","pen big2"),"four hundred voters",""),
  (1,"stamp",'<div class="tag">Winning? Not proven.</div>',"can't say",""),(2,"up",'<div class="mid gap">What is the margin of error?</div>',"margin of error","")], padtop=150, layout="center")
S("The idea", [
 "We don't know the true proportion, p. We only have p hat, and p hat wobbles from sample to sample.",
 "So instead of one number, we give a range. p hat, plus or minus a margin of error.",
 "The margin is z, times the square root of p hat, times one minus p hat, over n.",
 "z depends on how confident you want to be. One point six four five for ninety percent, one point nine six for ninety five percent, and two point five seven six for ninety nine percent."],
 [(0,"up",mono("Approximate confidence interval"),None,""),(1,"pen",P("p̂ ± E"),"plus or minus",""),(2,"pen",P("E = z √( "+frac("p̂(1 − p̂)","n")+" )"),"The margin is",""),
  (3,"up",tb([["level","90%","95%","99%"],["z","1.645","1.960","2.576"]],40),"z depends","")], padtop=70)
S("Example 1 · 95% interval", [
 "Example one. One hundred and twenty out of two hundred students own a bike. Find a ninety five percent confidence interval.",
 "p hat is one hundred and twenty over two hundred, which is zero point six.",
 "The margin is one point nine six, times the square root of zero point six times zero point four over two hundred. That's about zero point zero six eight.",
 "So the interval runs from about zero point five three two to zero point six six eight."],
 [(0,"up",mono("Example 1 · 120 of 200"),None,""),(1,"pen",L(1,"p̂ = 120 ÷ 200 = 0.6"),"p hat is",""),(2,"pen",L(2,"E = 1.96 √(0.6 × 0.4 ÷ 200) ≈ 0.068"),"The margin is",""),
  (3,"stamp",ans("(0.532, 0.668)"),"interval runs","")])
S("Example 2 · more confidence", [
 "Example two. Same data, but now ninety nine percent confidence.",
 "Only z changes. It becomes two point five seven six, so the margin is about zero point zero eight nine.",
 "The interval is now zero point five one one to zero point six eight nine.",
 "More confidence means a wider net. A bigger sample means a narrower one."],
 [(0,"up",mono("Example 2 · 99% confidence"),None,""),(1,"pen",L(1,"E = 2.576 √(0.6 × 0.4 ÷ 200) ≈ 0.089"),"Only z changes",""),(2,"pen",L(2,"(0.511, 0.689)"),"interval is now",""),
  (3,"up",srow("confidence ↑","wider"),"wider net",""),(3,"up",srow("n ↑","narrower","pn"),"bigger sample","")])
S("Example 3 · choosing n", [
 "Example three. How many people do you need, for a ninety five percent margin of at most three percent?",
 "If you have no estimate of p, use one half. That gives the biggest margin, so you're safe.",
 "Set one point nine six times the square root of zero point two five over n to be at most zero point zero three.",
 "Solving gives n at least one thousand and sixty seven point one. Always round up. So you need one thousand and sixty eight people."],
 [(0,"up",mono("Example 3 · E ≤ 0.03 at 95%"),None,""),(1,"pen",L(1,"no estimate: use p = 0.5"),"use one half",""),(2,"pen",L(2,"1.96 √(0.25 ÷ n) ≤ 0.03"),"Set one point",""),
  (3,"pen",L(3,"n ≥ 1067.1…"),"Solving gives",""),(3,"stamp",ans("n = 1068"),"round up","")])
S("What 95% means", [
 "Now, what does ninety five percent actually mean?",
 "Imagine taking many samples, and building an interval from each one.",
 "In the long run, about ninety five percent of those intervals contain the true p.",
 "It does not mean there's a ninety five percent chance that p is inside the one interval you calculated. p is a fixed number. It's the interval that moves."],
 [(0,"up",mono("Interpreting the interval"),None,""),(1,"pen",L(1,"many samples → many intervals"),"many samples",""),(2,"pen",L(2,"about 95% of them contain p"),"contain the true p",""),
  (3,"stamp",ans("p is fixed; the interval moves"),"interval that moves","")])
S("Back to the hook", [
 "Back to the election. p hat is zero point five two, and n is four hundred.",
 "For ninety five percent confidence, the margin is one point nine six times the square root of zero point five two times zero point four eight over four hundred. That's about zero point zero four nine.",
 "So the interval is zero point four seven one to zero point five six nine. It includes values below one half.",
 "She could be behind. To get a margin under two percent here, you'd need about two thousand four hundred voters."],
 [(0,"up",mono("Back to the poll"),None,""),(1,"pen",L(1,"95%: E ≈ 0.049"),"the margin is",""),(2,"pen",L(2,"(0.471, 0.569)"),"interval is",""),(2,"up",res("includes values below 0.5"),"below one half",""),
  (3,"pen",L(3,"E &lt; 0.02 needs n ≈ 2400"),"two thousand four hundred","")])
mistakes("meaning", "95% chance p is in this interval", "95% of such intervals capture p", "",
 "rounding n", "n ≥ 1067.1 so n = 1067", "n = 1068: always round up", "",
 ["Now, the mistakes that cost marks.",
  "Mistake one. Saying there's a ninety five percent chance that p is in your interval.",
  "Say instead that ninety five percent of intervals made this way capture p.",
  "Mistake two. Rounding the sample size to the nearest whole number.",
  "One thousand and sixty seven people gives a margin that's just too big. Always round up."],
 ["ninety five percent chance","made this way","nearest whole number","Always round up"])
S("Exam-style question", [
 "Here's an exam style question. A ninety five percent confidence interval for the proportion of people who prefer online banking is zero point two four to zero point three six. Part a. Find p hat and the margin. Part b. Estimate the sample size. Part c. A bank claims the proportion is zero point four. Comment.",
 "Pause the video and have a go first.",
 "Welcome back. Part a. p hat is the middle, zero point three. The margin is half the width, zero point zero six.",
 "Part b. Zero point zero six equals one point nine six times the square root of zero point two one over n. So n is about two hundred and twenty four. We round to the nearest person, because we're estimating the sample that was used, not finding a minimum.",
 "Part c. Zero point four is outside the interval, so the data gives reason to doubt the claim. It doesn't prove the claim is false."],
 [(0,"up",exam("95% CI for p: (0.24, 0.36). (a) p̂ and E. (b) Estimate n. (c) Comment on the claim p = 0.4."),None,""),
  (2,"pen",L(1,"(a) p̂ = "+hl("0.30")+", E = "+hl("0.06"),"wl s"),"the middle",""),(3,"pen",L(2,"(b) 0.06 = 1.96 √(0.21 ÷ n)","wl s"),"Zero point zero six equals",""),
  (3,"pen",L(3,"n = 224.09… ≈ "+hl("224")+" (estimate)","wl s"),"two hundred and twenty four",""),(4,"pen",L(4,"(c) 0.4 is outside: doubt the claim","wl s"),"outside the interval","")], padtop=40, pause=1)
S("Summary", [
 "So, confidence intervals in three lines. p hat, plus or minus z times the square root part, called the standard error. More confidence widens it, more data narrows it. And the confidence is about the method, not about one interval.",
 "Next up in the playlist is confidence intervals for a population mean, using the same idea for averages.", SIGN],
 [(0,"up",srow("interval","p̂ ± z√(p̂(1 − p̂) ÷ n)"),"plus or minus",""),(0,"up",srow("width","confidence widens, n narrows","pn"),"widens",""),(0,"up",srow("meaning","about the method","mr"),"about the method",""),
  (1,"stamp",nxt("Confidence intervals for a mean"),None,"")], padtop=170, layout="center")
YT = dict(title="Confidence Intervals for Proportions in 3 Steps",
 hook="How to find a confidence interval for a proportion, the margin of error and the sample size you need, and how to interpret it correctly.",
 chapters=["Is she really winning?","The formula","A 95% interval","A 99% interval","Choosing the sample size","What 95% means","Back to the poll","Common mistakes that cost marks","Exam-style question","Summary"],
 covered=["p̂ ± z√(p̂(1−p̂)/n)","90%, 95% and 99% intervals","Margin of error and sample size","Interpreting a confidence interval"],
 assumes="the sample proportion and normal distribution",
 problems=[(2,"Find a 95% confidence interval when 120 of 200 students own a bike."),(8,"From the interval (0.24, 0.36), find p̂, E and n.")],
 tags=["confidence interval","confidence interval for proportion","margin of error","sample size formula","95 confidence interval","maths methods confidence intervals","interval estimates","p hat","year 12 statistics"],
 hashtags=["maths","statistics","confidenceinterval"])
THUMB = dict(title_a="CONFIDENCE ", title_b="INTERVALS", pen="p̂ ± E", head='52%: IS SHE <span class="hlwrap">WINNING?<b></b></span>', stamp_big="±", stamp_small="5 points")
SHORTS = [dict(title="52% in a poll does NOT mean winning", scenes=[0, 6], caption_hook="Check the margin of error first.")]
