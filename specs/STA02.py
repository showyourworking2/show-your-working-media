"""Sampling methods, surveys and bias (STA02)."""
from lib import TICK, CROSS, hl, strike, frac, num, table

ID = "STA02"
TITLE = "Sampling methods, surveys and bias"
FOOTER = "Statistics"

SCENES = []
# 0 hook
SCENES.append(dict(padtop=140, beats=["A school has twelve hundred students. Seven hundred and twenty are day students and four hundred and eighty are boarders.", "You're told to survey fifty of them using a stratified sample. How many boarders do you pick?", "Most people say twenty five. Half and half. That's wrong, and it costs marks every year.", "By the end of this video you'll get this in one line, pick the right sampling method every time, and spot a biased survey straight away."],
  label="The hook", layout="center", els=[
  (0, "up",  '<div class="mono">Exam favourite · sampling</div>', None, ""),
  (0, "up",  '<div class="mid">1200 students: 720 day students, 480 boarders</div>', "twelve hundred", ""),
  (1, "pen", '<div class="pen huge">Stratified sample of 50</div>', "stratified sample", ""),
  (1, "up",  '<div class="mid">How many boarders?</div>', "How many boarders", ""),
  (2, "stamp", '<div class="tag">' + strike('25') + ' Not half and half.</div>', "That's wrong", ""),
  (3, "up",  '<div class="mono gap">One line · the right method · spot the bias</div>', "one line", ""),]))
# 1 the idea
SCENES.append(dict(padtop=150, beats=["Start with two words. The population is the whole group you want to know about. The sample is the part of it you actually ask.", "If you ask everyone in the population, that's called a census. It's accurate, but it's slow and expensive, and sometimes it's impossible.", "So we take a sample. The whole game is making that sample representative, meaning it looks like the population, just smaller.", "When a sample is pushed one way, so it keeps over-representing or under-representing some group, we call that bias. A bigger sample doesn't fix bias. A better method does."],
  label="The idea", layout="center", els=[
  (0, "up",  '<div class="mid"><b>Population</b>: the whole group</div>', "The population", ""),
  (0, "up",  '<div class="mid"><b>Sample</b>: the part you ask</div>', "The sample", ""),
  (1, "up",  '<div class="sm gap">Census = ask everyone · accurate, slow, expensive</div>', "called a census", ""),
  (2, "pen", '<div class="pen huge">' + hl('representative') + '</div>', "representative", ""),
  (3, "up",  '<div class="mid mr gap">Bias = a sample pushed one way</div>', "we call that bias", ""),
  (3, "up",  '<div class="mono">Bigger sample ≠ less bias. Better method does.</div>', "A bigger sample", ""),]))
# 2 the methods
SCENES.append(dict(padtop=70, beats=["There are three methods that use randomness, and you need to know all of them.", "A simple random sample. Every member of the population has the same chance of being picked, like drawing names from a hat or using a random number generator.", "A systematic sample. Put the population in a list, pick a random starting point, then take every k th person. To find k, divide the population size by the sample size.", "A stratified sample. Split the population into groups, called strata, like year levels or age groups. Then sample each group in proportion to its size.", "And one method to be careful with. A self-selected sample, where people choose to respond, like an online poll. The people with strong opinions are the ones who answer, so it's usually biased."],
  label="Sampling methods", layout="cards", els=[
  (0, "up",  '<div class="mid">Three methods that use randomness</div>', None, ""),
  (1, "card", '<div class="card"><div class="eq">Simple random</div><div class="sm">every member has the same chance</div><div class="pen sm2">names from a hat</div></div>', None, ""),
  (2, "card", '<div class="card"><div class="eq pn">Systematic</div><div class="sm">random start, then every k th</div><div class="pen sm2">k = population ÷ sample</div></div>', None, ""),
  (3, "card", '<div class="card"><div class="eq">Stratified</div><div class="sm">split into groups, sample each in proportion</div><div class="pen sm2">fair share for every group</div></div>', None, ""),
  (4, "up",  '<div class="sm mr">Careful: <b>self-selected</b> (people choose to respond) → usually biased</div>', "self-selected", ""),]))
# 3 example 1 systematic
SCENES.append(dict(padtop=120, beats=["Let's try a systematic sample. A factory has a list of six hundred workers, and wants a sample of forty.", "First find k. Six hundred divided by forty is fifteen. So we take every fifteenth worker.", "Now choose a random start from one to fifteen. Say the random number is seven.", "So the sample is worker seven, then twenty two, then thirty seven, then fifty two, adding fifteen each time.", "The last one is seven plus thirty nine lots of fifteen, which is five hundred and ninety two. That's forty workers, spread evenly through the whole list."],
  label="Example 1", els=[
  (0, "up",  '<div class="mono">Example 1 · systematic sample</div>', None, ""),
  (0, "pen", '<div class="pen huge">600 workers, sample of 40</div>', "six hundred workers", ""),
  (1, "pen", '<div class="wl">' + num(1) + '<span class="pen">k = 600 ÷ 40 = ' + hl('15') + '</span></div>', "Six hundred divided", ""),
  (2, "pen", '<div class="wl">' + num(2) + '<span class="pen">Random start from 1 to 15: 7</span></div>', "random start", ""),
  (3, "pen", '<div class="wl">' + num(3) + '<span class="pen">7, 22, 37, 52, …</span></div>', "worker seven", ""),
  (4, "pen", '<div class="wl">' + num(4) + '<span class="pen">Last: 7 + 39 × 15 = 592</span></div>', "The last one", ""),
  (4, "up",  '<div class="res">' + TICK + '<span class="sm">40 workers, evenly spread</span></div>', "forty workers", ""),]))
# 4 example 2 stratified
SCENES.append(dict(padtop=80, beats=["Now a stratified sample. A gym has four hundred and fifty members. Two hundred and ten are under thirty, one hundred and fifty four are thirty to fifty, and eighty six are over fifty. The gym wants a sample of thirty.", "For each group, it's the group's fraction of the population, times the sample size.", "Under thirty: two hundred and ten over four hundred and fifty, times thirty, is exactly fourteen.", "Thirty to fifty: one hundred and fifty four over four hundred and fifty, times thirty, is ten point two seven. Round to ten.", "Over fifty: eighty six over four hundred and fifty, times thirty, is five point seven three. Round to six.", "Always check the total. Fourteen plus ten plus six is thirty. It matches."],
  label="Example 2", right=table([["Age", "Members"], ["Under 30", "210"], ["30 to 50", "154"], ["Over 50", "86"], ["Total", "450"]]), right_beat=0, right_at="A gym has", els=[
  (0, "up",  '<div class="mono">Example 2 · stratified sample of 30</div>', None, ""),
  (1, "pen", '<div class="pen big">' + frac('group size', 'population') + ' × sample size</div>', "group's fraction", ""),
  (2, "pen", '<div class="wl">' + num(1) + '<span class="pen">' + frac('210', '450') + ' × 30 = 14</span></div>', "Under thirty", ""),
  (3, "pen", '<div class="wl">' + num(2) + '<span class="pen">' + frac('154', '450') + ' × 30 ≈ 10.27 → 10</span></div>', "Round to ten", ""),
  (4, "pen", '<div class="wl">' + num(3) + '<span class="pen">' + frac('86', '450') + ' × 30 ≈ 5.73 → 6</span></div>', "Round to six", ""),
  (5, "up",  '<div class="res">' + TICK + '<span class="sm">14 + 10 + 6 = ' + hl('30') + '</span></div>', "Always check", ""),]))
# 5 back to the hook
SCENES.append(dict(padtop=110, beats=["Now back to the school. Twelve hundred students, four hundred and eighty boarders, and a stratified sample of fifty.", "Boarders are four hundred and eighty out of twelve hundred. That's two fifths of the school.", "So boarders get two fifths of the sample. Two fifths of fifty is twenty.", "That leaves thirty day students. Check: seven hundred and twenty over twelve hundred, times fifty, is thirty. Twenty plus thirty is fifty.", "Twenty five was wrong because stratified doesn't mean equal. It means in proportion. Boarders are only forty percent of the school, so they get forty percent of the sample."],
  label="Back to the hook", els=[
  (0, "up",  '<div class="mono">Back to the hook</div>', None, ""),
  (0, "pen", '<div class="pen huge">1200 students (480 boarders), sample of 50</div>', "Twelve hundred students", ""),
  (1, "pen", '<div class="wl">' + num(1) + '<span class="pen">Boarders: ' + frac('480', '1200') + ' = ' + frac('2', '5') + '</span></div>', "two fifths of the school", ""),
  (2, "pen", '<div class="wl">' + num(2) + '<span class="pen">' + frac('2', '5') + ' × 50 = ' + hl('20 boarders') + '</span></div>', "Two fifths of fifty", ""),
  (3, "pen", '<div class="wl">' + num(3) + '<span class="pen">Day students: ' + frac('720', '1200') + ' × 50 = 30</span></div>', "That leaves", ""),
  (4, "up",  '<div class="res">' + TICK + '<span class="sm">Stratified means <b>in proportion</b>, not equal: 40% of the school → 40% of the sample</span></div>', "doesn't mean equal", ""),]))
# 6 bias and questionnaire design
SCENES.append(dict(padtop=90, beats=["Even a good method can be wrecked by a bad survey. Here are the sources of bias examiners ask about.", "Selection bias. The way you choose people leaves some groups out, like surveying only the people at the gym at six in the morning.", "Non-response bias. Some of the people you pick don't answer, and the ones who don't answer are often different from the ones who do.", "And question bias. A leading question pushes people towards an answer. Don't you agree the canteen is overpriced? That question is begging for a yes.", "A good question is neutral, short and clear, and asks about one thing at a time. How would you rate the canteen's prices, from one to five?"],
  label="Sources of bias", els=[
  (0, "up",  '<div class="mono">Sources of bias</div>', None, ""),
  (1, "up",  '<div class="wl">' + num(1) + '<span class="sm"><b>Selection bias</b>: some groups left out</span></div>', "Selection bias", ""),
  (2, "up",  '<div class="wl">' + num(2) + '<span class="sm"><b>Non-response bias</b>: the ones who don\'t reply differ</span></div>', "Non-response bias", ""),
  (3, "up",  '<div class="wl">' + num(3) + '<span class="sm"><b>Question bias</b>: leading or unclear wording</span></div>', "question bias", ""),
  (3, "pen", '<div class="wrong">' + CROSS + '<span class="pen sm">' + strike('Don\'t you agree the canteen is overpriced?') + '</span></div>', "Don't you agree", ""),
  (4, "pen", '<div class="right">' + TICK + '<span class="pen sm">Rate the canteen\'s prices from 1 to 5.</span></div>', "How would you rate", ""),]))
# 7 mistakes
SCENES.append(dict(padtop=120, beats=["Now, the mistakes that cost marks.", "Mistake one. Finding k for a systematic sample by dividing the wrong way. Forty divided by six hundred gives a tiny decimal, which makes no sense as a gap between people.", "k is always the population divided by the sample. Six hundred divided by forty is fifteen, so every fifteenth person.", "Mistake two. Saying, I asked the first thirty students at the canteen, so it's a random sample.", "That's a convenience sample, not a random one. In a random sample every member has the same chance of being chosen. Students who skip the canteen had no chance at all."],
  label="Mistakes that cost marks", layout="mistakes", els=[
  (0, "up",  '<div class="mid mr">Mistakes that cost marks</div>', None, ""),
  (1, "up",  '<div class="mono gap">Mistake 1 · k upside down</div>', None, ""),
  (1, "pen", '<div class="mrow"><div class="wrong">' + CROSS + '<span class="pen">' + strike('k = 40 ÷ 600 ≈ 0.07') + '</span></div></div>', "Forty divided", ""),
  (2, "pen", '<div class="mrow"><div class="right">' + TICK + '<span class="pen">k = 600 ÷ 40 = 15</span></div></div>', "k is always", ""),
  (3, "up",  '<div class="mono gap">Mistake 2 · calling it random</div>', None, ""),
  (3, "pen", '<div class="mrow"><div class="wrong">' + CROSS + '<span class="pen">' + strike('first 30 at the canteen = random') + '</span></div></div>', "first thirty", ""),
  (4, "pen", '<div class="mrow"><div class="right">' + TICK + '<span class="pen">convenience sample: not everyone has a chance</span></div></div>', "convenience sample", ""),]))
# 8 exam-style question
SCENES.append(dict(padtop=0, beats=["Here's an exam style question to finish. A council has eight thousand residents. Sixteen hundred are under eighteen, twenty eight hundred are eighteen to thirty nine, twenty four hundred are forty to sixty four, and twelve hundred are sixty five or over. Part a. Find the number from each group in a stratified sample of two hundred. Part b. The council also ran an online poll about a new skate park. Name the type of sample and give one source of bias.", "Pause the video and have a go first.", "Welcome back. Part a. Each group's share is its size over eight thousand, times two hundred. That's the same as dividing each group by forty, because eight thousand over two hundred is forty.", "Sixteen hundred over forty is forty. Twenty eight hundred over forty is seventy.", "Twenty four hundred over forty is sixty. And twelve hundred over forty is thirty.", "Check: forty plus seventy plus sixty plus thirty is two hundred.", "Part b. An online poll is a self-selected sample, because people choose whether to respond.", "One source of bias: people with strong feelings about the skate park, for or against, are much more likely to vote. Residents without internet access can't take part at all. Either one gets the mark."],
  label="Exam-style question", pause=1, els=[
  (0, "up",  '<div class="qbox"><span class="tag small">Exam-style</span><span class="qtext">8000 residents: under 18: 1600 · 18–39: 2800 · 40–64: 2400 · 65+: 1200. (a) Stratified sample of 200: how many from each group? (b) An online poll on a skate park: type of sample, one source of bias.</span></div>', None, ""),
  (2, "pen", '<div class="wl s">' + num(1) + '<span class="pen">8000 ÷ 200 = 40, so divide each group by 40</span></div>', "Each group's share", ""),
  (3, "pen", '<div class="wl s">' + num(2) + '<span class="pen">1600 ÷ 40 = 40 · 2800 ÷ 40 = 70</span></div>', "Sixteen hundred", ""),
  (4, "pen", '<div class="wl s">' + num(3) + '<span class="pen">2400 ÷ 40 = 60 · 1200 ÷ 40 = 30</span></div>', "Twenty four hundred", ""),
  (5, "up",  '<div class="res s">' + TICK + '<span class="sm">40 + 70 + 60 + 30 = ' + hl('200') + '</span></div>', "Check", ""),
  (6, "pen", '<div class="wl s">' + num(4) + '<span class="pen">(b) ' + hl('self-selected') + ': people choose to respond</span></div>', "self-selected", ""),
  (7, "up",  '<div class="res s">' + TICK + '<span class="sm">Bias: strong views more likely to vote · no internet, no say</span></div>', "One source of bias", ""),]))
# 9 summary
SCENES.append(dict(padtop=160, beats=["So, sampling in one breath. Simple random gives everyone the same chance. Systematic takes every k th, where k is population over sample. Stratified samples each group in proportion. And self-selected samples are usually biased.", "Next in the playlist is relative frequency and probability, where you'll use data from samples like these to estimate chances.", "And if you want more practice questions like these, the Show Your Working study guide for your course is linked below. See you in the next one."],
  label="Summary", layout="center", els=[
  (0, "up",  '<div class="srow"><span class="eq">Simple random</span><span class="sm">same chance for everyone</span></div>', "Simple random", ""),
  (0, "up",  '<div class="srow"><span class="eq pn">Systematic</span><span class="sm">every k th, k = population ÷ sample</span></div>', "Systematic", ""),
  (0, "up",  '<div class="srow"><span class="eq">Stratified</span><span class="sm">each group in proportion</span></div>', "Stratified", ""),
  (0, "up",  '<div class="srow"><span class="eq mr">Self-selected</span><span class="sm">usually biased</span></div>', "self-selected", ""),
  (1, "stamp", '<div class="tag gap">Next up: Relative frequency and probability →</div>', None, ""),]))

# --- packaging -------------------------------------------------------------
YT = dict(
    title="Sampling Methods: 3 Ways to Sample and 3 Sources of Bias",
    hook="How to choose a sample: simple random, systematic and stratified sampling explained, with how to find k and how to work out a stratified sample in proportion. Plus self-selected samples, survey question design and the sources of bias examiners ask about.",
    chapters=["The exam question", "Population, sample and bias", "Sampling methods",
              "Example 1: systematic sample", "Example 2: stratified sample", "Back to the exam question",
              "Sources of bias and good survey questions", "Common mistakes that cost marks", "Exam-style question", "Summary"],
    covered=["Population, sample, census and what makes a sample representative",
             "Simple random, systematic (every kth) and stratified sampling",
             "Working out a stratified sample in proportion to each group",
             "Self-selected samples and why they are biased",
             "Selection, non-response and question bias, and writing neutral survey questions"],
    assumes="fractions and percentages",
    problems=[(3, "A list of 600 workers: choose a systematic sample of 40."), (4, "A gym has 210, 154 and 86 members in three age groups. Find a stratified sample of 30."),
              (5, "1200 students, 480 boarders: how many boarders in a stratified sample of 50?"), (8, "8000 residents in four age groups: stratified sample of 200, and the bias in an online poll.")],
    tags=["sampling methods", "stratified sampling", "systematic sampling", "simple random sample", "self-selected sample",
          "bias in statistics", "sources of bias", "questionnaire design", "stratified sample how to calculate"],
    hashtags=["maths", "statistics", "sampling"],
)
THUMB = dict(title_a="SAMPLING", title_b="METHODS", pen="480 of 1200 → ? of 50",
             head="IT'S NOT<br><span class=\"strike\">25<b></b></span>",
             stamp_big="20", stamp_small="not 25")
SHORTS = [dict(title="Stratified sampling: don't pick half and half", scenes=[0, 5], caption_hook="Survey 50 students. How many boarders? Not 25.")]
