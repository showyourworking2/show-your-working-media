"""Random sampling and bias (PRB15)."""
ID = "PRB15"
TITLE = "Random sampling and bias"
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
 "In nineteen thirty six, an American magazine got more than two million replies to its election poll.",
 "It predicted that Alf Landon would beat Franklin Roosevelt. Roosevelt then won in a landslide, taking forty six of the forty eight states.",
 "Two million people, and completely wrong. By the end of this video you'll be able to say exactly why, and earn the marks for it."],
 [(0,"up",mono("Probability · sampling"),None,""),(0,"pen",P("over 2 000 000 replies","pen big2"),"two million replies",""),
  (1,"up",'<div class="mid gap">Predicted: Landon wins. Result: Roosevelt, 46 of 48 states.</div>',"Roosevelt then won",""),
  (2,"stamp",'<div class="tag">Big is not the same as fair.</div>',"completely wrong","")], padtop=130, layout="center")
S("The idea", [
 "The population is the whole group you want to know about. A sample is the part of it that you actually measure.",
 "The true proportion in the population is called p. It's fixed, but usually unknown.",
 "The proportion in your sample is called p hat. It's your estimate of p, and it changes from sample to sample.",
 "A good sample is representative. Bias is when your method pushes the answer in one direction, again and again."],
 [(0,"up",mono("Population and sample"),None,""),(0,"up",srow("population","the whole group"),"The population is",""),(0,"up",srow("sample","the part you measure","pn"),"A sample is",""),
  (1,"pen",L(1,"p = true proportion (fixed, unknown)"),"is called p",""),(2,"pen",L(2,"p̂ = sample proportion (varies)"),"called p hat",""),
  (3,"stamp",ans("bias = a push in one direction"),"Bias is when","")])
S("Four kinds of bias", [
 "Here are the four sources of bias that examiners love. First, selection bias. Some of the population never had a chance of being picked.",
 "Second, self selection. People volunteer, like an online poll. The ones with strong opinions turn up.",
 "Third, non response. You pick fair people, but many don't answer, and those who don't may think differently.",
 "Fourth, response bias. The question or the setting changes the answer. For example, asking, don't you agree that homework wastes time?"],
 [(0,"up",mono("Sources of bias"),None,""),(0,"pen",L(1,"selection: some can't be picked"),"selection bias",""),
  (1,"pen",L(2,"self-selection: volunteers"),"self selection",""),(2,"pen",L(3,"non-response: chosen, but no reply"),"non response",""),
  (3,"pen",L(4,"response: wording or setting"),"response bias",""),(3,"up",'<div class="sm gap">"Don\'t you agree homework wastes time?"</div>',"don't you agree","")])
S("Example 1 · simple random sample", [
 "Example one. A school has six hundred students, and you want a simple random sample of thirty.",
 "Number every student from one to six hundred.",
 "Use a random number generator to get integers from one to six hundred. Skip any repeats, and stop when you have thirty different numbers.",
 "Survey those students. Every student had the same chance, thirty out of six hundred, which is zero point zero five."],
 [(0,"up",mono("Example 1 · 30 students from 600"),None,""),(1,"pen",L(1,"number the students 1 to 600"),"Number every student",""),
  (2,"pen",L(2,"random integers 1 to 600, skip repeats"),"random number generator",""),(2,"pen",L(3,"stop at 30 different numbers"),"stop when you have",""),
  (3,"stamp",ans("P(chosen) = 30 ÷ 600 = 0.05"),"the same chance","")])
S("Example 2 · stratified sample", [
 "Example two. Of those six hundred students, three hundred and sixty are in Year eleven, and two hundred and forty are in Year twelve. You want fifty students, with both years fairly represented.",
 "Split the population into its groups, called strata. Then take from each group in proportion to its size.",
 "Year eleven gets three hundred and sixty over six hundred, times fifty. That's thirty.",
 "Year twelve gets two hundred and forty over six hundred, times fifty. That's twenty. Then choose randomly inside each year."],
 [(0,"up",mono("Example 2 · stratified sample of 50"),None,""),(0,"pen",P("Year 11: 360 &nbsp; Year 12: 240","pen"),"three hundred and sixty",""),
  (1,"up",'<div class="sm">take from each stratum in proportion</div>',"in proportion",""),
  (2,"pen",L(1,"Year 11: "+frac("360","600")+" × 50 = "+hl("30")),"Year eleven gets",""),
  (3,"pen",L(2,"Year 12: "+frac("240","600")+" × 50 = "+hl("20")),"Year twelve gets",""),(3,"up",res("random choice inside each year"),"choose randomly","")])
S("Example 3 · simulating samples", [
 "Example three. You can simulate sampling. Suppose forty percent of a town supports a new skate park, so p is zero point four.",
 "Generate a random integer from one to ten for each person. Let one to four mean yes, and five to ten mean no.",
 "One run of twenty people gives nine yeses. So p hat is nine out of twenty, which is zero point four five.",
 "Run it again and you might get seven, or ten. That spread is called sampling variability. It's natural, and it is not bias."],
 [(0,"up",mono("Example 3 · simulation, p = 0.4"),None,""),(1,"pen",L(1,"1 to 4 = yes, 5 to 10 = no"),"one to four mean yes",""),
  (2,"pen",L(2,"one run: 9 yes out of 20"),"nine yeses",""),(2,"pen",L(3,"p̂ = 9 ÷ 20 = "+hl("0.45")),"nine out of twenty",""),
  (3,"stamp",ans("variability is not bias"),"not bias","")])
S("Back to the hook", [
 "Back to the magazine. It drew its names largely from telephone directories and car registrations.",
 "In nineteen thirty six, many voters had neither. So they could never be picked. That's selection bias.",
 "And only about a quarter of those contacted replied, and they tended to think differently from those who didn't. That's non response bias.",
 "A bigger sample with the same method just gives you the same wrong answer, more precisely."],
 [(0,"up",mono("Why the poll failed"),None,""),(0,"pen",P("phone books and car registrations","pen"),"telephone directories",""),
  (1,"pen",L(1,"many voters had neither → selection bias"),"selection bias",""),(2,"pen",L(2,"1 in 4 replied, unlike the rest → non-response bias"),"non response",""),
  (3,"stamp",ans("size does not remove bias"),"same wrong answer","")])
mistakes("size", "a huge sample can't be biased", "size reduces variability, not bias", "",
 "convenience", "I asked whoever was nearby: random", "random means a chance process chooses", "",
 ["Now, the mistakes that cost marks.",
  "Mistake one. Writing that a big sample can't be biased.",
  "A bigger sample reduces random variability. It does nothing about a biased method.",
  "Mistake two. Calling it random because you just asked whoever was nearby.",
  "Random means a chance process does the choosing, not you. And in an answer, always say who is missed and which way it pushes the result."],
 ["big sample can't be biased","random variability","whoever was nearby","a chance process"])
S("Exam-style question", [
 "Here's an exam style question. A gym has five hundred members, three hundred and fifty weekday members and one hundred and fifty weekend members. To ask whether the gym should open earlier, the manager surveys people arriving at six in the morning. Part a. Explain why this is biased. Part b. Design a stratified sample of forty members.",
 "Pause the video and have a go first.",
 "Welcome back. Part a. People arriving at six are already early risers, so they're more likely to want earlier hours.",
 "Members who come later can't be picked at all. That's selection bias, and it overstates the support.",
 "Part b. Weekday members get three hundred and fifty over five hundred, times forty, which is twenty eight. Weekend members get twelve. Number each group and choose with a random number generator."],
 [(0,"up",exam("500 members: 350 weekday, 150 weekend. Surveying 6 am arrivals about earlier opening. (a) Why biased? (b) Design a stratified sample of 40."),None,""),
  (2,"pen",L(1,"(a) 6 am arrivals favour early hours","wl s"),"early risers",""),(3,"pen",L(2,"others can't be picked: selection bias","wl s"),"selection bias",""),
  (4,"pen",L(3,"(b) weekday "+hl("28")+", weekend "+hl("12"),"wl s"),"twenty eight",""),(4,"pen",L(4,"number each group, choose randomly","wl s"),"random number generator","")], padtop=40, pause=1)
S("Summary", [
 "So, sampling in three lines. Let chance do the choosing. Ask who got missed, and which way that pushes the answer. And remember that a bigger sample shrinks variability, not bias.",
 "Next up in the playlist is the sample proportion and its distribution, where you'll see how much p hat really moves.", SIGN],
 [(0,"up",srow("choose","by chance"),"Let chance",""),(0,"up",srow("check","who is missed?","pn"),"who got missed",""),(0,"up",srow("size","reduces variability, not bias","mr"),"bigger sample",""),
  (1,"stamp",nxt("The sample proportion"),None,"")], padtop=170, layout="center")
YT = dict(title="Sampling Bias: Why 2 Million Replies Got It Wrong",
 hook="How to identify sampling bias and design a fair random or stratified sample: population vs sample, four sources of bias, and simulating samples.",
 chapters=["The poll that got it wrong","Population, sample, p and p hat","Four sources of bias","Simple random sample","Stratified sample","Simulating samples","Why the poll failed","Common mistakes that cost marks","Exam-style question","Summary"],
 covered=["Population vs sample, p vs p hat","Selection, self-selection, non-response and response bias","Simple random and stratified sampling","Simulating samples and sampling variability"],
 assumes="proportions as fractions and decimals",
 problems=[(3,"How do you take a simple random sample of 30 from 600 students?"),(8,"Why is surveying 6 am arrivals biased, and how would you stratify a sample of 40?")],
 tags=["sampling bias","random sampling","stratified sampling","types of bias","population and sample","sample proportion","sampling methods maths","simple random sample","maths methods sampling"],
 hashtags=["maths","statistics","sampling"])
THUMB = dict(title_a="SAMPLING ", title_b="BIAS", pen="n = 2 000 000", head='STILL <span class="hlwrap">WRONG?<b></b></span>', stamp_big="✗", stamp_small="biased")
SHORTS = [dict(title="2 million replies, totally wrong", scenes=[0, 6], caption_hook="A bigger sample will NOT fix this.")]
