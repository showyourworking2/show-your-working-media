"""Relative frequency (STA18)."""
ID = "STA18"
TITLE = "Relative frequency"
FOOTER = "Statistics"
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
def tree(gid, w, h, first, second):
    """Two-stage tree. first = [(outcome, prob)] * 2; second = [[(outcome, prob)] * 2] * 2."""
    o = [f'<svg id="{gid}" width="{w}" height="{h}" viewBox="0 0 {w} {h}">']
    T = lambda x, y, t, c="#15140F", s=34, a="middle": f'<text x="{x:.0f}" y="{y:.0f}" text-anchor="{a}" font-size="{s}" font-weight="700" fill="{c}">{t}</text>'
    ln = lambda a, b, c, d: f'<line x1="{a:.0f}" y1="{b:.0f}" x2="{c:.0f}" y2="{d:.0f}" stroke="#1F3A7A" stroke-width="5"/>'
    x0, x1, x2 = 25, w * 0.42, w * 0.86
    for i, (n, p) in enumerate(first):
        y = h * (0.26 + 0.5 * i)
        o.append(ln(x0, h * 0.51, x1 - 30, y) + T(x1, y + 12, n) + T((x0 + x1) / 2 - 22, (h * 0.51 + y) / 2 + (-18 if i == 0 else 42), p, "#7A1F3D", 30))
        for j, (m, q) in enumerate(second[i]):
            z = y + h * (-0.125 + 0.25 * j)
            o.append(ln(x1 + 30, y, x2 - 30, z) + T(x2, z + 12, m) + T((x1 + x2) / 2, (y + z) / 2 + (-16 if j == 0 else 42), q, "#7A1F3D", 30))
    return "".join(o) + "</svg>"
S("The hook", [
 "You roll a die three hundred times. Six comes up sixty eight times.",
 "Is the die loaded? Or is that just luck?",
 "To answer that, you need two numbers. How often it did happen, and how often it should have."],
 [(0,"up",mono("Statistics · relative frequency"),None,""),(0,"pen",P("300 rolls, 68 sixes","pen big2"),"Six comes up",""),(1,"up",'<div class="mid gap">Loaded, or lucky?</div>',"Is the die",""),(2,"stamp",ans("did happen vs should happen"),"How often it did","")], padtop=110, layout="center")
S("Relative frequency", [
 "Relative frequency is how often something happened, as a fraction of all the trials. The number of times it happened, over the total.",
 "Theoretical probability is different. It comes from counting equally likely outcomes, without doing the experiment at all.",
 "When you can't count outcomes, like whether a customer pays by phone, you use the relative frequency as an estimate of the probability.",
 "And the more trials you do, the better that estimate tends to be."],
 [(0,"up",res("relative frequency = "+frac("times it happened","total trials")),"The number of times",""),(1,"pen",L(1,"theoretical: count equally likely outcomes","wl s"),"It comes from",""),(2,"pen",L(2,"relative frequency: estimates the probability","wl s"),"you use the relative",""),(3,"pen",L(3,"more trials, better estimate","wl s"),"the more trials","")], padtop=90)
S("Example 1 · a frequency table", [
 "Example one. A shop checks how two hundred customers pay. One hundred and twenty four use a card, fifty six use a phone, and twenty use cash. Estimate the probability that a customer pays by phone. Then, out of the next four hundred and fifty customers, how many should pay cash?",
 "Divide each frequency by two hundred. Card is zero point six two. Phone is zero point two eight. Cash is zero point one.",
 "They add up to one, which is a good check. So the probability of a phone payment is about zero point two eight.",
 "Expected frequency is the number of trials times the probability.",
 "Four hundred and fifty times zero point one is forty five. So expect about forty five cash payments."],
 [(0,"up",tb([["pays by","card","phone","cash","total"],["frequency","124","56","20","200"]],36),"One hundred and twenty four",""),(0,"up",'<div class="sm">P(phone)? Expected cash payments from 450?</div>',"how many should",""),(1,"pen",L(1,"card 0.62, &nbsp;phone 0.28, &nbsp;cash 0.10"),"Card is zero",""),(2,"up",res("P(phone) ≈ <b>0.28</b>"),"So the probability",""),(3,"pen",L(2,"expected = trials × probability"),"Expected frequency is",""),(4,"up",res("cash: 450 × 0.1 = <b>45</b>"),"Four hundred and fifty times","")], padtop=50)
G6 = [["+","1","2","3","4","5","6"]] + [[str(i)] + [('<span style="background:#F6D96B;padding:0 10px;font-weight:800">%d</span>' % (i+j)) if i+j == 7 else str(i+j) for j in range(1, 7)] for i in range(1, 7)]
S("Example 2 · two dice", [
 "Example two. You roll two dice and add them. If you do that one hundred and eighty times, how many sevens should you get?",
 "This is a two step experiment, so draw a table. One die across the top, one down the side. Six by six is thirty six outcomes, all equally likely.",
 "Count the sevens. There are six of them, along the diagonal.",
 "So the probability is six out of thirty six. One sixth.",
 "One hundred and eighty times one sixth is thirty. Expect about thirty sevens."],
 [(0,"up",'<div class="sm">Two dice, 180 rolls. How many 7s?</div>',"how many sevens",""),(1,"pen",L(1,"6 × 6 = 36 outcomes"),"Six by six",""),(2,"pen",L(2,"7 appears 6 times"),"There are six",""),(3,"pen",L(3,"P(7) = "+frac("6","36")+" = "+frac("1","6")),"So the probability",""),(4,"up",res("180 × 1/6 = <b>30</b>"),"One hundred and eighty times","")], right=tb(G6, 38), right_beat=1, right_at="One die across", padtop=60)
S("Example 3 · a tree diagram", [
 "Example three. A bag has five red and three blue marbles. You take two out, without putting the first one back. Find the probability of getting one of each colour.",
 "Draw a tree. The first marble is red with probability five eighths, or blue with probability three eighths.",
 "Now there are only seven left. If the first was red, there are four red and three blue. If the first was blue, there are five red and two blue.",
 "Multiply along the branches. Red then blue is five eighths times three sevenths. Fifteen over fifty six.",
 "Blue then red is three eighths times five sevenths. Also fifteen over fifty six.",
 "Either one works, so add them. Thirty over fifty six is fifteen over twenty eight. About zero point five four."],
 [(0,"up",'<div class="sm">5 red, 3 blue. Take 2, no replacement. P(one of each)?</div>',"Find the probability",""),(3,"pen",L(1,"RB: "+frac("5","8")+" × "+frac("3","7")+" = "+frac("15","56")),"Red then blue",""),(4,"pen",L(2,"BR: "+frac("3","8")+" × "+frac("5","7")+" = "+frac("15","56")),"Blue then red",""),(5,"up",res("add: "+frac("30","56")+" = "+frac("15","28")+" ≈ <b>0.54</b>"),"Thirty over","")],
 right=tree("t1", 640, 560, [("R","5/8"),("B","3/8")], [[("R","4/7"),("B","3/7")],[("R","5/7"),("B","2/7")]]), right_beat=1, right_at="Draw a tree", padtop=100)
S("Back to the hook", [
 "Back to the die. Six came up sixty eight times in three hundred rolls. Is it loaded?",
 "For a fair die, the probability of a six is one sixth. Three hundred times one sixth is fifty. So you'd expect about fifty.",
 "The relative frequency is sixty eight over three hundred. About zero point two three. One sixth is about zero point one seven.",
 "Now, what if you'd only rolled it twelve times, and got three sixes? That's zero point two five, which is even higher. But you'd expect two, so it's only one extra. That could easily be luck.",
 "But over three hundred rolls, luck should mostly even out. Eighteen extra sixes is a lot. It doesn't prove the die's loaded, but I'd want a new die."],
 [(0,"pen",P("68 sixes in 300","pen big2"),"Six came up",""),(1,"pen",L(1,"expected: 300 × 1/6 = 50"),"Three hundred times",""),(2,"pen",L(2,"68/300 ≈ 0.23, &nbsp;but 1/6 ≈ 0.17"),"About zero point two three",""),(3,"pen",L(3,"3 in 12 = 0.25, &nbsp;expected 2: could be luck"),"That's zero point two five",""),(4,"up",res("18 extra in 300: <b>suspicious, not proof</b>"),"Eighteen extra sixes","")], padtop=70)
mistakes("the second marble", "RB = 5/8 × 3/8", "RB = 5/8 × 3/7", "",
 "expected frequency", "exactly 30 sevens in 180 rolls", "about 30 sevens in 180 rolls", "",
 ["Now, the mistakes that cost marks.",
  "Mistake one. Not changing the second probability. In example three, students use eighths for both marbles.",
  "The first marble's gone, so there are only seven left. Without replacement, the bottom number drops by one.",
  "Mistake two. Thinking the expected frequency has to happen.",
  "It's an average, not a promise. You could easily get twenty six sevens, or thirty three."],
 ["students use eighths","The first marble's","Thinking the expected","It's an average"])
S("Exam-style question", [
 "Here's an exam style question. Two hundred and forty seeds are planted, and two hundred and four of them grow. Part a. Estimate the probability that a seed grows. Part b. How many of six hundred seeds should grow? Part c. Two seeds go in each pot. Find the probability that exactly one grows. Part d. There are four hundred of these pots. In how many should at least one seed grow?",
 "Pause the video and have a go first.",
 "Welcome back. Part a. Two hundred and four over two hundred and forty is zero point eight five.",
 "Part b. Six hundred times zero point eight five is five hundred and ten seeds.",
 "Part c. Assume the seeds are independent. The probability that a seed doesn't grow is zero point one five. Exactly one means grows then doesn't, or doesn't then grows. That's two lots of zero point eight five times zero point one five. Zero point two five five.",
 "Part d. At least one is one minus the probability that neither grows. Zero point one five squared is zero point zero two two five. So it's zero point nine seven seven five.",
 "Times four hundred is three hundred and ninety one pots."],
 [(0,"up",exam("240 seeds are planted and 204 grow. (a) Estimate P(a seed grows). (b) How many of 600 should grow? (c) Two seeds per pot, independent: find P(exactly one grows). (d) In how many of 400 pots should at least one grow?"),None,""),
  (2,"up",res("(a) 204/240 = 0.85","res s"),"Two hundred and four over",""),(3,"up",res("(b) 600 × 0.85 = 510","res s"),"Six hundred times",""),(4,"up",res("(c) 2 × 0.85 × 0.15 = 0.255","res s"),"That's two lots",""),(5,"pen",L(1,"at least one: 1 − 0.15² = 0.9775","wl s"),"So it's zero",""),(6,"up",res("(d) 400 × 0.9775 = 391 pots","res s"),"Times four hundred","")], padtop=0, pause=1)
S("Summary", [
 "So, relative frequency is times it happened over total trials. It estimates the probability. Expected frequency is trials times probability. And for two steps, use a table or a tree. Multiply along the branches, and add the ones you want.",
 "Next up is the normal distribution and z scores.", SIGN],
 [(0,"up",'<div class="mid">'+hl("Did happen vs should happen")+'</div>',None,""),(0,"up",srow("relative","times it happened ÷ trials"),"relative frequency is",""),(0,"up",srow("expected","trials × probability","pn"),"Expected frequency is",""),(0,"up",srow("tree","multiply along, then add","mr"),"Multiply along",""),
  (1,"stamp",nxt("Z-scores"),None,"")], padtop=130, layout="center")
YT = dict(title="Relative Frequency: 68 Sixes in 300 Rolls, Loaded Die?",
 hook="Relative frequency and expected frequency, with a frequency table, a two-dice table and a tree diagram without replacement.",
 chapters=["Is the die loaded?","Relative frequency vs probability","Example 1: a frequency table","Example 2: two dice","Example 3: a tree without replacement","Back to the die","Common mistakes that cost marks","Exam-style question","Summary"],
 covered=["Relative frequency as an estimate of probability","Expected frequency","Tables for two-step experiments","Tree diagrams without replacement","At least one"],
 assumes="fractions, decimals and basic probability",
 problems=[(2,"Of 200 customers, 124 pay by card, 56 by phone and 20 with cash. Estimate P(phone), then the expected number of cash payments from 450 customers."),(3,"Two dice are rolled 180 times. How many totals of 7 do you expect?"),(4,"A bag has 5 red and 3 blue marbles. Two are taken without replacement. Find P(one of each)."),(7,"204 of 240 seeds grow. Find expected numbers and the probability that exactly one, or at least one, of two seeds grows.")],
 tags=["relative frequency","expected frequency","probability","two step experiments","tree diagram","without replacement","maths standard 2","experimental probability","at least one probability"],
 hashtags=["maths","probability","mathsstandard"])
THUMB = dict(title_a="RELATIVE ", title_b="FREQUENCY", pen="300 rolls, 68 sixes", head='LOADED OR <span class="hlwrap">LUCKY?<b></b></span>', stamp_big="50", stamp_small="expected")
SHORTS = [dict(title="68 sixes in 300 rolls. Is the die loaded?", scenes=[0, 5], caption_hook="Lucky, or loaded? Here's how to tell.")]
