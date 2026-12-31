"""Leslie matrices (MAT07)."""
ID = "MAT07"
TITLE = "Leslie matrices"
FOOTER = "Matrices"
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
def mx(rows, name=""):
    cells = "".join("<tr>" + "".join('<td style="padding:0 14px;text-align:center">%s</td>' % c for c in r) + "</tr>" for r in rows)
    br = ('<span style="display:inline-block;width:13px;align-self:stretch;border:5px solid #1F3A7A;border-%s:none"></span>')
    return ('<span style="display:inline-flex;align-items:center;vertical-align:middle;margin:0 5px">' + (name and name + " =&nbsp;") + br % "right"
            + '<table style="border-collapse:collapse;font:inherit;color:inherit;letter-spacing:inherit;line-height:1.1">' + cells + "</table>" + br % "left" + "</span>")

LH = [["0", "2", "1"], ["0.5", "0", "0"], ["0", "0.4", "0"]]
S("The hook", [
 "An animal lives for three years at most. Only half the newborns make it to their second year. And only forty percent of those make it to their third.",
 "So is it dying out? It sounds like it.",
 "In the long run, it's actually growing by nearly nine percent a year. One matrix tells you that, and it's called a Leslie matrix."],
 [(0,"up",mono("Matrices · populations"),None,""),(0,"pen",P("50% survive, then 40%","pen big2"),"Only half the",""),(1,"up",'<div class="mid gap">Dying out?</div>',"So is it",""),(2,"stamp",ans("growing 8.8% a year"),"growing by nearly","")], padtop=120, layout="center")
S("Setting up the matrix", [
 "Leslie matrices usually only count females. Split them into age groups. Here, group one is in its first year, group two its second, and group three its third.",
 "The top row is birth rates. It's how many female babies each female has, on average. Group one has none, group two has two each, and group three has one.",
 "The survival rates go just below the diagonal. Half of group one moves on to group two. Forty percent of group two moves on to group three.",
 "Everything else is zero. Nobody goes backwards, and nobody skips a group. Group three doesn't survive.",
 "Read it by columns. The column is the group you're in now. The row is the group next year."],
 [(0,"pen",'<div class="pen big2">L = '+mx(LH)+'</div>',"Here, group one",""),(1,"pen",L(1,"top row: births per female","wl s"),"The top row is",""),(2,"pen",L(2,"below the diagonal: survival","wl s"),"The survival rates",""),(3,"pen",L(3,"everything else 0","wl s"),"Everything else is",""),(4,"up",res("columns: now, &nbsp;rows: next year"),"Read it by","")])
S("Example 1 · one year ahead", [
 "Example one. This year there are sixty females in group one, thirty in group two, and ten in group three. Find next year's population.",
 "Write it as a column matrix, S nought. Then S one equals L times S nought. L goes first.",
 "Top row. Zero times sixty, plus two times thirty, plus one times ten. Seventy newborns.",
 "Second row. Half of sixty is thirty. Third row. Forty percent of thirty is twelve.",
 "So next year there are seventy, thirty and twelve. That's one hundred and twelve in total, up from one hundred."],
 [(0,"pen",'<div class="pen">S₀ = '+mx([["60"],["30"],["10"]])+', &nbsp;S₁ = L S₀</div>',"Find next year's",""),(1,"pen",L(1,"S₁ = "+mx(LH)+mx([["60"],["30"],["10"]])+" = "+mx([["70"],["30"],["12"]]),"wl s"),"Then S one",""),
  (2,"pen",L(2,"births: 2 × 30 + 1 × 10 = 70","wl s"),"Zero times sixty",""),(3,"pen",L(3,"0.5 × 60 = 30, &nbsp;0.4 × 30 = 12","wl s"),"Half of sixty",""),(4,"up",res("total 100 → <b>112</b>"),"That's one hundred","")], padtop=30)
S("Example 2 · many years ahead", [
 "Example two. Keep going. Multiply by L again for each extra year. S n plus one equals L times S n.",
 "S two is L times S one. Seventy two, thirty five and twelve. One hundred and nineteen in total.",
 "S three is eighty two, thirty six and fourteen. One hundred and thirty two.",
 "To jump straight there, use a power. S n equals L to the n, times S nought. So S three is L cubed times S nought.",
 "It's the matrix power that goes on the left. And it works for any n, so your calculator can do year twenty in one step."],
 [(0,"up",tb([["year","0","1","2","3"],["group 1","60","70","72","82"],["group 2","30","30","35","36"],["group 3","10","12","12","14"],["total","100","112","119","132"]],36),"Multiply by L",""),(0,"pen",'<div class="pen">S<sub>n+1</sub> = L S<sub>n</sub></div>',"S n plus one",""),(3,"pen",'<div class="pen big2 gap">'+hl("S<sub>n</sub> = L<sup>n</sup> S₀")+'</div>',"S n equals",""),(4,"up",res("L<sup>n</sup> goes on the left"),"It's the matrix","")])
S("Example 3 · the long run", [
 "Example three. What happens in the long run? Look at a smaller one, with two age groups. L is one, one, zero point seven five, zero. Start with two hundred and one hundred.",
 "Next year. Two hundred plus one hundred is three hundred. Zero point seven five of two hundred is one hundred and fifty.",
 "Compare them. Three hundred is one and a half times two hundred. One hundred and fifty is one and a half times one hundred.",
 "Every group grew by the same factor. So the proportions stay the same, two to one, and it grows by fifty percent every year.",
 "Most Leslie matrices settle down like this in the end. To find the growth rate, take two totals in a row, a long way along, and divide."],
 [(0,"pen",'<div class="pen">L = '+mx([["1","1"],["0.75","0"]])+', &nbsp;S₀ = '+mx([["200"],["100"]])+'</div>',"L is one",""),(1,"pen",L(1,"S₁ = "+mx([["300"],["150"]]),"wl s"),"Two hundred plus",""),(2,"pen",L(2,mx([["300"],["150"]])+" = 1.5 × "+mx([["200"],["100"]]),"wl s"),"Three hundred is one",""),
  (3,"up",res("+50% every year, ratio stays 2 : 1"),"So the proportions",""),(4,"up",'<div class="sm gap">Long run: divide one total by the one before.</div>',"take two totals","")], padtop=40)
S("Back to the hook", [
 "Back to our animal. Half survive the first year, and forty percent survive the second. Is it dying out?",
 "Follow one newborn female. She has a fifty percent chance of reaching group two, where she has two female babies on average. That's one.",
 "She has a half times zero point four, so a twenty percent chance of reaching group three, where she has one more. That's zero point two.",
 "So each newborn female leaves one point two newborn females on average. That's more than one, so the population grows.",
 "That's over a whole lifetime. For the yearly rate, divide two totals a long way along. Year fifty one over year fifty is about one point zero eight eight. So it goes up by about eight point eight percent a year. The survival rates look bad, but the birth rates more than make up for it."],
 [(1,"pen",L(1,"group 2: &nbsp;0.5 × 2 = 1","wl s"),"She has a fifty",""),(2,"pen",L(2,"group 3: &nbsp;0.5 × 0.4 × 1 = 0.2","wl s"),"She has a half",""),(3,"up",res("1.2 daughters each, more than 1"),"So each newborn",""),(4,"pen",L(3,"year 51 ÷ year 50: &nbsp;7511 ÷ 6903 ≈ 1.088","wl s"),"Year fifty one",""),(4,"stamp",ans("+8.8% a year in the long run"),"goes up by about","")], padtop=100)
mistakes("survival rates", "0.5 on the diagonal", "0.5 in row 2, column 1", "",
 "the order", "S₁ = S₀ L", "S₁ = L S₀", "",
 ["Now, the mistakes that cost marks.",
  "Mistake one. Putting the survival rates on the main diagonal. That would mean animals stay the same age.",
  "They move from group one to group two. So it goes in column one, row two. Just below the diagonal.",
  "Mistake two. Multiplying in the wrong order. S nought times L isn't even defined. A three by one, times a three by three.",
  "The Leslie matrix goes on the left. L times S nought."],
 ["Putting the survival","So it goes","Multiplying in","The Leslie matrix"])
S("Exam-style question", [
 "Here's an exam style question. A population of female lizards has this Leslie matrix, and this starting population. Part a. What does the zero point five tell you? Part b. Find the population after two years. Part c. In the long run, the total goes from two thousand to two thousand three hundred and sixty in one year. Find the long run growth rate.",
 "Pause the video and have a go first.",
 "Welcome back. Part a. It's in column one, row two. So fifty percent of the females in group one survive to group two each year.",
 "Part b. S one. The top row is zero point four times two hundred, plus one point five times one hundred, plus fifty. That's two hundred and eighty. Second row, half of two hundred is one hundred. Third row, forty percent of one hundred is forty.",
 "S two. Zero point four times two hundred and eighty, plus one point five times one hundred, plus forty. Three hundred and two. Half of two hundred and eighty is one hundred and forty. Forty percent of one hundred is forty.",
 "That's four hundred and eighty two females altogether.",
 "Part c. Two thousand three hundred and sixty over two thousand is one point one eight. So it grows by eighteen percent a year."],
 [(0,"up",'<div class="qbox"><span class="tag small">Exam-style</span><span class="qtext">L = '+mx([["0.4","1.5","1"],["0.5","0","0"],["0","0.4","0"]])+', &nbsp;S₀ = '+mx([["200"],["100"],["50"]])+'. (a) What does 0.5 mean? (b) Find S₂. (c) In the long run, a total of 2000 becomes 2360 in a year. Find the growth rate.</span></div>',None,""),
  (2,"up",res("(a) 50% of group 1 survive to group 2 each year","res s"),"So fifty percent",""),(4,"pen",L(1,"112 + 150 + 40 = 302","wl s"),"Three hundred and two",""),
  (5,"up",res("(b) S₂ = "+mx([["302"],["140"],["40"]])+", total 482","res s"),"That's four hundred",""),(6,"up",res("(c) 2360 ÷ 2000 = 1.18, so 18% a year","res s"),"So it grows","")], padtop=0, pause=1, right='<div class="pen">S₁ = '+mx([["80 + 150 + 50"],["0.5 × 200"],["0.4 × 100"]])+" = "+mx([["280"],["100"],["40"]])+'</div>', right_beat=3, right_at="S one")
S("Summary", [
 "So, births go along the top row. Survival rates go just below the diagonal. S n is L to the n times S nought. And for the long run growth rate, divide one total by the one before it.",
 "Next up in the matrix videos is transition matrices.", SIGN],
 [(0,"up",'<div class="mid">'+hl("S<sub>n</sub> = L<sup>n</sup> S₀")+'</div>',None,""),(0,"up",srow("top row","births per female"),"births go along",""),(0,"up",srow("below it","survival rates","pn"),"Survival rates go",""),(0,"up",srow("long run","total ÷ total before","mr"),"for the long",""),
  (1,"stamp",nxt("Transition matrices"),None,"")], padtop=130, layout="center")
YT = dict(title="Leslie Matrices: Half Die, Yet It Grows 8.8% a Year",
 hook="Leslie matrices explained: birth rates and survival rates, projecting a population by age group, using matrix powers, and finding the long-term growth rate.",
 chapters=["Is this animal dying out?","Setting up a Leslie matrix","Example 1: one year ahead","Example 2: many years ahead","Example 3: the long run","Back to the animal","Common mistakes that cost marks","Exam-style question","Summary"],
 covered=["What each number in a Leslie matrix means","Projecting a population by age group","Using powers of a matrix","Constant growth and stable proportions","Long-term growth rate"],
 assumes="multiplying matrices",
 problems=[(2,"60, 30 and 10 females are in three age groups. Find next year's population."),(3,"Find the population after 2 and 3 years."),(7,"Find a lizard population after two years, and its long-term growth rate.")],
 tags=["leslie matrix","leslie matrices","population model matrices","birth and survival rates","matrix powers","general maths matrices","vce general maths","further maths","population growth"],
 hashtags=["maths","matrices","vcemaths"])
THUMB = dict(title_a="LESLIE ", title_b="MATRICES", pen="S₁ = L S₀", head='DYING OUT <span class="hlwrap">OR NOT?<b></b></span>', stamp_big="+8.8%", stamp_small="a year")
SHORTS = [dict(title="Half the babies die. Why is it growing?", scenes=[0, 5], caption_hook="Sounds like extinction. It isn't.")]
