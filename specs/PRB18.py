"""Confidence intervals for a mean (PRB18)."""
ID = "PRB18"
TITLE = "Confidence intervals for a mean"
FOOTER = "Probability"
from lib import graph, argand, bell, net, table, TICK, CROSS, hl, strike, frac, num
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
XB = "x̄"
def ci(gid, w, h, lo, hi, a, b, claim, lab, ticks):
    """One interval on a number line from a to b, with a dashed line at the claimed value."""
    X = lambda v: 50 + (v - a) / (b - a) * (w - 100)
    o = [f'<svg id="{gid}" class="graph" width="{w}" height="{h}" viewBox="0 0 {w} {h}"><rect x="1.5" y="1.5" width="{w-3}" height="{h-3}" rx="18" class="gbox"/>',
         f'<line x1="40" y1="{h-90}" x2="{w-40}" y2="{h-90}" class="axis"/>']
    for t in ticks:
        o.append(f'<line x1="{X(t):.0f}" y1="{h-98}" x2="{X(t):.0f}" y2="{h-82}" class="axis"/><text x="{X(t):.0f}" y="{h-48}" class="glab" text-anchor="middle">{t}</text>')
    o.append(f'<path d="M{X(claim):.0f},{h-90} L{X(claim):.0f},70" class="curve maroon" style="stroke-dasharray:12 10;stroke-dashoffset:0;stroke-width:4"/><text x="{X(claim):.0f}" y="52" class="glab" text-anchor="middle">{lab}</text>')
    for i, (l, u, t) in enumerate(zip(lo, hi, ("n = 50", "n = 36"))):
        y = 125 + i * 95
        o.append(f'<path d="M{X(l):.0f},{y} L{X(u):.0f},{y}" class="curve blue draw" pathLength="1"/><circle cx="{X((l+u)/2):.0f}" cy="{y}" r="9" class="pt pop"/>')
        for v in (l, u): o.append(f'<line x1="{X(v):.0f}" y1="{y-16}" x2="{X(v):.0f}" y2="{y+16}" stroke="#1F3A7A" stroke-width="6"/>')
        if len(lo) > 1: o.append(f'<text x="{X(l):.0f}" y="{y-26}" class="glab pop" text-anchor="start">{t}</text>')
    return "".join(o) + "</svg>"
S("The hook", [
 "A company says its headphones last twenty hours on average. You test fifty pairs. They average nineteen point four hours.",
 "So is the company wrong? Or did you just happen to get a few weaker pairs?",
 "You can't tell from the average on its own. You need to know how far off a sample average can be. That's what a confidence interval gives you."],
 [(0,"up",mono("Statistics · confidence intervals"),None,""),(0,"pen",P("claim: 20 h","pen big2"),"last twenty hours",""),(0,"pen",P("sample of 50: 19.4 h","pen big2"),"They average nineteen",""),(1,"up",'<div class="mid gap">Wrong, or just bad luck?</div>',"So is the",""),(2,"stamp",ans("how far off can it be?"),"how far off","")], padtop=90, layout="center")
S("The idea", [
 "The true mean of the whole population is mu. You don't know it. You take a sample of size n, and find the sample mean, x bar.",
 "Different samples give different values of x bar. But for a large sample, x bar is approximately normal, and centred on mu.",
 "Its standard deviation is sigma over root n. That's called the standard error. Bigger samples vary less.",
 "Ninety five percent of a normal distribution is within one point nine six standard deviations of the middle.",
 "So for about ninety five percent of samples, x bar is within one point nine six standard errors of mu. Go that far each side of x bar, and that's your interval."],
 [(1,"pen",L(1,XB+" is roughly normal, centre μ","wl s"),"x bar is approximately",""),(2,"pen",L(2,"standard error = "+frac("σ","√n"),"wl s"),"Its standard deviation",""),(3,"pen",L(3,"95%: &nbsp;z = 1.96","wl s"),"Ninety five percent of a",""),(4,"up",res(XB+" ± 1.96 "+frac("σ","√n")),"Go that far","")],
 right=bell("g1", 600, 440, shade=[(-1.96, 1.96)], ticks=[(-1.96, "μ − 1.96 SE"), (0, "μ"), (1.96, "μ + 1.96 SE")], notes=[(0, 0.35, "95%")], axis=""), right_beat=3, right_at="Ninety five percent of a", padtop=50)
S("The formula", [
 "Here's the formula. x bar, plus or minus z, times sigma over root n. The part after the plus or minus is the margin of error.",
 "z depends on how confident you want to be. For ninety percent it's one point six four five. For ninety five, one point nine six. For ninety nine, two point five seven six.",
 "If you don't know sigma, and the sample is large, use the sample standard deviation, s, instead. Thirty or more is the usual rule.",
 "More confidence makes the interval wider. A bigger sample makes it narrower."],
 [(0,"pen",'<div class="pen big2">'+XB+' ± z '+frac("σ","√n")+'</div>',"x bar, plus or",""),(1,"up",tb([["confidence","90%","95%","99%"],["z","1.645","1.96","2.576"]],38),"For ninety percent",""),(2,"pen",L(1,"σ unknown, n ≥ 30: use s"),"use the sample",""),(3,"up",res("more confidence: wider, &nbsp;bigger n: narrower"),"More confidence makes","")], padtop=50)
S("Example 1 · find the interval", [
 "Example one. A machine fills bags of flour. Sigma is twelve grams. Thirty six bags have a mean of four hundred and ninety eight grams. Find a ninety five percent confidence interval for mu.",
 "Standard error first. Twelve over root thirty six. Twelve over six is two.",
 "The margin of error is one point nine six times two. Three point nine two.",
 "Take it away, and add it on. Four hundred and ninety four point one, to five hundred and one point nine grams.",
 "In words, we're ninety five percent confident that the mean of all the bags is between those two numbers."],
 [(0,"up",'<div class="sm">σ = 12, &nbsp;n = 36, &nbsp;'+XB+' = 498</div>',"Sigma is twelve",""),(1,"pen",L(1,"12 ÷ √36 = 2"),"Twelve over root",""),(2,"pen",L(2,"margin: 1.96 × 2 = 3.92"),"The margin of",""),(3,"up",res("498 ± 3.92 = <b>(494.1, 501.9)</b> g"),"Four hundred and ninety four",""),(4,"up",'<div class="sm gap">95% confident that μ is in here.</div>',"we're ninety five","")], padtop=70)
S("Example 2 · how big a sample?", [
 "Example two. Same machine, so sigma is still twelve. How many bags do you need, for a ninety five percent margin of at most one gram?",
 "The margin is one point nine six times twelve, over root n. That has to be at most one.",
 "Multiply both sides by root n. Root n is at least twenty three point five two.",
 "Square it. n is at least five hundred and fifty three point one nine.",
 "You can't test part of a bag, and five hundred and fifty three isn't quite enough. So always round up. Five hundred and fifty four."],
 [(0,"up",'<div class="sm">σ = 12, &nbsp;95%, &nbsp;margin at most 1 g</div>',"How many",""),(1,"pen",L(1,"1.96 × "+frac("12","√n")+" ≤ 1"),"The margin is",""),(2,"pen",L(2,"√n ≥ 1.96 × 12 = 23.52"),"Root n is at",""),(3,"pen",L(3,"n ≥ 553.19"),"n is at least",""),(4,"up",res("round up: <b>n = 554</b>"),"So always round","")], padtop=70)
S("Example 3 · work backwards", [
 "Example three. A ninety five percent confidence interval from sixty four people is sixty two point four to sixty seven point six. Find the sample mean and the standard deviation.",
 "The sample mean is always in the middle. Add the ends and halve. Sixty five.",
 "The margin is half the width. The width is five point two, so the margin is two point six.",
 "Two point six equals one point nine six, times s over root sixty four, which is eight.",
 "So s is two point six times eight, over one point nine six. About ten point six."],
 [(0,"pen",'<div class="pen big2">(62.4, 67.6), &nbsp;n = 64</div>',"sixty two point",""),(1,"pen",L(1,XB+" = (62.4 + 67.6) ÷ 2 = "+hl("65")),"Add the ends",""),(2,"pen",L(2,"margin = 5.2 ÷ 2 = 2.6"),"The width is",""),(3,"pen",L(3,"2.6 = 1.96 × s/8"),"Two point six equals",""),(4,"up",res("s = 2.6 × 8 ÷ 1.96 ≈ <b>10.6</b>"),"So s is","")], padtop=70)
S("Back to the hook", [
 "Back to the headphones. Fifty pairs, a mean of nineteen point four hours, and a standard deviation of two hours. The claim is twenty.",
 "The margin is one point nine six times two over root fifty. About zero point five five.",
 "So we're ninety five percent confident that the true mean is between eighteen point eight five and nineteen point nine five hours.",
 "Twenty isn't in there. So this is evidence that the average is below the company's claim.",
 "But say you'd only tested thirty six pairs, with the same mean and standard deviation. The interval would go up to about twenty point oh five. Twenty's inside, so you couldn't rule the claim out. Same average, smaller sample, different answer."],
 [(0,"up",'<div class="sm">n = 50, &nbsp;'+XB+' = 19.4, &nbsp;s = 2</div>',"Fifty pairs",""),(1,"pen",L(1,"1.96 × 2/√50 ≈ 0.55","wl s"),"The margin is",""),(2,"pen",L(2,"(18.85, 19.95)","wl s"),"between eighteen",""),(3,"up",res("20 is outside: evidence against"),"Twenty isn't in",""),(4,"pen",L(3,"n = 36: (18.75, 20.05)","wl s"),"The interval would","")],
 right=ci("g2", 640, 420, (18.85, 18.75), (19.95, 20.05), 18.2, 20.6, 20, "claim: 20", (18.5, 19, 19.5, 20, 20.5)), right_beat=4, right_at="The interval would", padtop=60)
mistakes("which spread?", "498 ± 1.96 × 12", "498 ± 1.96 × 12/√36", "",
 "what it means", "95% of bags are in (494.1, 501.9)", "95% confident μ is in (494.1, 501.9)", "",
 ["Now, the mistakes that cost marks.",
  "Mistake one. Forgetting to divide by root n. In example one, students go out by one point nine six times twelve.",
  "That's the spread of single bags. The mean of thirty six bags varies much less. Divide by root thirty six.",
  "Mistake two. Saying that ninety five percent of the bags are inside the interval.",
  "The interval is about the mean, not single bags. If you took lots of samples, about ninety five percent of their intervals would contain mu."],
 ["students go out","Divide by root","Saying that ninety","The interval is about"])
S("Exam-style question", [
 "Here's an exam style question. A random sample of one hundred commuters has a mean trip of thirty four minutes, with a standard deviation of fifteen minutes. Part a. Find a ninety five percent confidence interval for mu. Part b. The council says the mean is thirty minutes. Comment. Part c. Find the sample size for a ninety nine percent margin of at most two minutes, using fifteen for sigma.",
 "Pause the video and have a go first.",
 "Welcome back. Part a. The standard error is fifteen over root one hundred. One point five. Times one point nine six is two point nine four.",
 "Thirty four, plus or minus two point nine four. Thirty one point one, to thirty six point nine minutes.",
 "Part b. Thirty is below the whole interval. So there's evidence that the mean is more than the council says.",
 "Part c. Ninety nine percent, so z is two point five seven six. Two point five seven six times fifteen, over root n, is at most two.",
 "Root n is at least nineteen point three two. Square it, and you get three hundred and seventy three point three. Round up. Three hundred and seventy four commuters."],
 [(0,"up",exam("100 random commuters: mean 34 min, standard deviation 15 min. (a) Find a 95% confidence interval for μ. (b) The council says the mean is 30 min. Comment. (c) Find n for a 99% margin of at most 2 min, using σ = 15."),None,""),
  (2,"pen",L(1,"1.96 × 15/√100 = 2.94","wl s"),"Times one point",""),(3,"up",res("(a) 34 ± 2.94 = (31.1, 36.9)","res s"),"Thirty one point",""),(4,"up",res("(b) 30 is below the interval: evidence that μ &gt; 30","res s"),"Thirty is below",""),
  (5,"pen",L(2,"2.576 × 15/√n ≤ 2 ⇒ √n ≥ 19.32","wl s"),"Two point five seven six times",""),(6,"up",res("(c) n ≥ 373.3, so n = 374","res s"),"Round up. Three","")], padtop=0, pause=1)
S("Summary", [
 "So, it's x bar, plus or minus z times sigma over root n. More confidence means wider. A bigger sample means narrower. Always round n up. And if a claim is outside the interval, that's evidence against it.",
 "Next up is sample means and the central limit theorem, which is why this works.", SIGN],
 [(0,"up",'<div class="mid">'+hl(XB+" ± z × σ/√n")+'</div>',None,""),(0,"up",srow("confidence","more means wider"),"More confidence means",""),(0,"up",srow("sample size","bigger means narrower","pn"),"A bigger sample",""),(0,"up",srow("claim","outside: evidence against","mr"),"And if a claim",""),
  (1,"stamp",nxt("Sample means"),None,"")], padtop=130, layout="center")
YT = dict(title="Confidence Intervals for a Mean: 3 Types of Question",
 hook="Confidence intervals for a population mean: where the formula comes from, finding an interval, choosing a sample size, working backwards, and testing a claim.",
 chapters=["Do the headphones last 20 hours?","Where the interval comes from","The formula","Example 1: finding the interval","Example 2: choosing the sample size","Example 3: working backwards","Back to the headphones","Common mistakes that cost marks","Exam-style question","Summary"],
 covered=["The standard error of a sample mean","Confidence intervals for a population mean","90%, 95% and 99% confidence","Sample size for a given margin of error","Using an interval to judge a claim"],
 assumes="the normal distribution and z-scores",
 problems=[(3,"σ = 12 g, and 36 bags have a mean of 498 g. Find a 95% confidence interval for μ."),(4,"σ = 12 g. How many bags are needed for a 95% margin of at most 1 g?"),(5,"A 95% interval from 64 people is (62.4, 67.6). Find the sample mean and standard deviation."),
           (8,"100 commuters have a mean trip of 34 minutes and standard deviation 15. Find a 95% interval, comment on a claim of 30, and find n for a 99% margin of 2.")],
 tags=["confidence interval for a mean","confidence intervals","margin of error","sample size","standard error","sample mean","central limit theorem","specialist maths","statistics"],
 hashtags=["maths","statistics","specialistmaths"])
THUMB = dict(title_a="INTERVAL ", title_b="FOR A MEAN", pen="claim 20 h, sample 19.4 h", head='LYING OR <span class="hlwrap">UNLUCKY?<b></b></span>', stamp_big="95%", stamp_small="confident")
SHORTS = [dict(title="They claim 20 hours. You measured 19.4", scenes=[0, 6], caption_hook="Is the company wrong, or were you unlucky?")]
