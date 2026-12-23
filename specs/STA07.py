"""The normal distribution: z-scores and the 68-95-99.7 rule (STA07)."""
import math
from lib import TICK, CROSS, hl, strike, num, frac

ID = "STA07"
TITLE = "The normal distribution"
FOOTER = "Statistics"

def L(n, t, c="wl"): return '<div class="%s">' % c + num(n) + '<span class="pen">' + t + '</span></div>'
def P(t, c="pen huge"): return '<div class="%s">%s</div>' % (c, t)
def bell(gid, labels, shade=None, w=900, h=360):
    """Bell curve from z = -3.5 to 3.5. labels: text under z = -3..3. shade: (z0, z1) filled area."""
    ink = "#1F3A7A"
    X = lambda z: 40 + (z + 3.5) / 7 * (w - 80)
    Y = lambda z: h - 60 - math.exp(-z * z / 2) * (h - 90)
    def pts(a, b): return " L".join(f"{X(a + (b - a) * i / 120):.1f},{Y(a + (b - a) * i / 120):.1f}" for i in range(121))
    out = [f'<svg id="{gid}" width="{w}" height="{h}" viewBox="0 0 {w} {h}">']
    if shade:
        a, b = shade
        out.append(f'<path d="M{X(a):.1f},{h-60} L{pts(a, b)} L{X(b):.1f},{h-60} z" fill="#F6D96B" fill-opacity=".8"/>')
    out.append(f'<line x1="30" y1="{h-60}" x2="{w-30}" y2="{h-60}" stroke="#222" stroke-width="3"/>')
    out.append(f'<path d="M{pts(-3.5, 3.5)}" fill="none" stroke="{ink}" stroke-width="6"/>')
    for z, s in zip(range(-3, 4), labels):
        out.append(f'<line x1="{X(z):.1f}" y1="{h-60}" x2="{X(z):.1f}" y2="{h-48}" stroke="#222" stroke-width="3"/>')
        out.append(f'<text x="{X(z):.1f}" y="{h-14}" text-anchor="middle" font-size="34" font-weight="700" fill="{ink}">{s}</text>')
    return "".join(out) + "</svg>"

SIGMA = ["μ−3σ", "μ−2σ", "μ−σ", "μ", "μ+σ", "μ+2σ", "μ+3σ"]
HEIGHTS = ["152", "158", "164", "170", "176", "182", "188"]     # mean 170 cm, sd 6 cm
BATT = ["38", "42", "46", "50", "54", "58", "62"]               # mean 50 h, sd 4 h

SCENES = []
SCENES.append(dict(padtop=120, beats=[
    "You get seventy two in maths and eighty in English. Which result is better?",
    "Eighty, right?",
    "Not necessarily. Compared with your class, the seventy two can be far stronger. By the end of this video you'll prove it with one short calculation."],
  label="The hook", layout="center", els=[
  (0, "up",  '<div class="mono">Which result is better?</div>', None, ""),
  (0, "pen", P("Maths: 72 &nbsp;&nbsp; English: 80", "pen"), "seventy two in maths", ""),
  (1, "pen", P("80 &gt; 72 ... done?", "pen"), "Eighty, right", ""),
  (2, "stamp", '<div class="tag">Not so fast.</div>', "Not necessarily", ""),
  (2, "up",  '<div class="big gap">' + hl('compare z-scores') + '</div>', "Compared with your class", ""),]))
SCENES.append(dict(padtop=90, beats=[
    "Lots of measurements, like heights, pile up around the middle and thin out on both sides. That bell shape is the normal distribution.",
    "It's symmetric about the mean, which we call mu. So half the values are below it, and half are above.",
    "The standard deviation, sigma, measures the spread. A bigger sigma gives a wider, flatter curve."],
  label="The bell curve", layout="center", els=[
  (0, "up",  '<div class="mono">The normal distribution</div>', None, ""),
  (0, "up",  '<div>' + bell("b1", SIGMA) + '</div>', "That bell shape", ""),
  (1, "up",  '<div class="sm gap">symmetric about the mean μ: 50% each side</div>', "symmetric", ""),
  (2, "up",  '<div class="sm">σ = standard deviation = spread</div>', "standard deviation", ""),]))
SCENES.append(dict(padtop=90, beats=[
    "A z score says how many standard deviations a value is from the mean.",
    "Take the value, subtract the mean, then divide by the standard deviation.",
    "A positive z score is above the mean. A negative one is below. And zero is exactly average."],
  label="z-scores", layout="center", els=[
  (0, "up",  '<div class="mono">Standardised score</div>', None, ""),
  (1, "pen", P("z = " + frac("x − μ", "σ")), "Take the value", ""),
  (2, "pen", P("z &gt; 0: above the mean", "pen"), "A positive z score", ""),
  (2, "pen", P("z &lt; 0: below the mean", "pen"), "A negative one", ""),
  (2, "up",  '<div class="tag gap">z = 0 is average</div>', "exactly average", ""),]))
SCENES.append(dict(padtop=60, beats=[
    "Back to the hook. In maths the mean was sixty, with a standard deviation of eight.",
    "In English the mean was seventy four, with a standard deviation of ten.",
    "Maths: seventy two minus sixty is twelve. Twelve divided by eight is one point five.",
    "English: eighty minus seventy four is six. Six divided by ten is zero point six.",
    "So the maths result is better. It's one and a half standard deviations above the mean, compared with only zero point six."],
  label="Back to the hook", els=[
  (0, "up",  '<div class="mono">Back to the hook</div>', None, ""),
  (0, "pen", P("Maths: μ = 60, σ = 8", "pen"), "In maths", ""),
  (1, "pen", P("English: μ = 74, σ = 10", "pen"), "In English", ""),
  (2, "pen", L(1, "z = " + frac("72 − 60", "8") + " = " + hl("1.5")), "Maths: seventy two", ""),
  (3, "pen", L(2, "z = " + frac("80 − 74", "10") + " = 0.6"), "English: eighty", ""),
  (4, "stamp", '<div class="answer">' + hl('Maths is the better result') + '</div>', "So the maths", ""),]))
SCENES.append(dict(padtop=90, beats=[
    "For any normal distribution, learn three numbers: sixty eight, ninety five, and ninety nine point seven.",
    "About sixty eight percent of values lie within one standard deviation of the mean.",
    "About ninety five percent lie within two.",
    "And about ninety nine point seven percent lie within three."],
  label="The 68–95–99.7 rule", layout="center", els=[
  (0, "up",  '<div class="mono">The empirical rule</div>', None, ""),
  (0, "up",  '<div>' + bell("b2", SIGMA, shade=(-1, 1)) + '</div>', "three numbers", ""),
  (1, "pen", P("68% within μ ± σ", "pen"), "sixty eight percent", ""),
  (2, "pen", P("95% within μ ± 2σ", "pen"), "ninety five percent", ""),
  (3, "pen", P("99.7% within μ ± 3σ", "pen"), "ninety nine point seven", ""),]))
SCENES.append(dict(padtop=30, beats=[
    "Heights in a group are normal, with mean one hundred and seventy centimetres and standard deviation six. What percentage are between one sixty four and one eighty two?",
    "One sixty four is one standard deviation below the mean. One eighty two is two above.",
    "Split the area at the mean, and use symmetry. Half of sixty eight is thirty four.",
    "Half of ninety five is forty seven point five.",
    "Add them. Eighty one point five percent."],
  label="Using the rule", layout="center", els=[
  (0, "up",  '<div class="sm">μ = 170 cm, σ = 6 cm · P(164 &lt; X &lt; 182)?</div>', None, ""),
  (0, "up",  '<div>' + bell("b3", HEIGHTS, shade=(-1, 2)) + '</div>', "between one sixty four", ""),
  (1, "pen", P("164 = μ − σ &nbsp; 182 = μ + 2σ", "pen"), "One sixty four is", ""),
  (2, "pen", P("68 ÷ 2 = 34 &nbsp; 95 ÷ 2 = 47.5", "pen"), "Half of sixty eight", ""),
  (4, "stamp", '<div class="answer">' + hl('34 + 47.5 = 81.5%') + '</div>', "Add them", ""),]))
SCENES.append(dict(padtop=90, beats=[
    "You can also work backwards. Which height is exceeded by only sixteen percent of the group?",
    "Fifty percent are above the mean. Thirty four percent sit between the mean and one standard deviation above it.",
    "That leaves sixteen percent above mu plus sigma.",
    "So the height is one hundred and seventy plus six, which is one hundred and seventy six centimetres."],
  label="Working backwards", layout="center", els=[
  (0, "up",  '<div class="mono">Top 16% are taller than what?</div>', None, ""),
  (0, "up",  '<div>' + bell("b4", HEIGHTS, shade=(1, 3.5)) + '</div>', "sixteen percent", ""),
  (1, "pen", P("50% − 34% = 16%", "pen"), "Fifty percent", ""),
  (2, "pen", P("so the cut-off is μ + σ", "pen"), "That leaves", ""),
  (3, "stamp", '<div class="answer">' + hl('170 + 6 = 176 cm') + '</div>', "So the height", ""),]))
SCENES.append(dict(padtop=110, beats=[
    "Now, the mistakes that cost marks.",
    "Mistake one. Comparing raw marks from different tests. Compare z scores instead.",
    "Mistake two. Using the whole sixty eight percent for one side. From the mean to one standard deviation above is only thirty four.",
    "Mistake three. Dropping the negative sign. A value below the mean has a negative z score."],
  label="Mistakes that cost marks", layout="mistakes", els=[
  (0, "up",  '<div class="mid mr">Mistakes that cost marks</div>', None, ""),
  (1, "pen", '<div class="mrow"><div class="wrong">' + CROSS + '<span class="pen">' + strike('80 beats 72') + '</span></div></div>', "raw marks", ""),
  (1, "pen", '<div class="mrow"><div class="right">' + TICK + '<span class="pen">z = 1.5 beats z = 0.6</span></div></div>', "Compare z scores", ""),
  (2, "pen", '<div class="mrow"><div class="wrong">' + CROSS + '<span class="pen">' + strike('μ to μ + σ is 68%') + '</span></div></div>', "for one side", ""),
  (2, "pen", '<div class="mrow"><div class="right">' + TICK + '<span class="pen">μ to μ + σ is 34%</span></div></div>', "only thirty four", ""),
  (3, "pen", '<div class="mrow"><div class="wrong">' + CROSS + '<span class="pen">' + strike('z = 1 below the mean') + '</span></div></div>', "Dropping the negative", ""),
  (3, "pen", '<div class="mrow"><div class="right">' + TICK + '<span class="pen">z = −1 below the mean</span></div></div>', "negative z score", ""),]))
SCENES.append(dict(padtop=0, beats=[
    "Here's an exam style question. Battery life is normal, with mean fifty hours and standard deviation four. Part a. What percentage last between forty six and fifty eight hours? Part b. From two thousand batteries, how many should last more than fifty eight hours? Part c. A battery has a z score of negative one point five. How long did it last?",
    "Pause the video and have a go first.",
    "Welcome back. Part a. Forty six is one standard deviation below, and fifty eight is two above. So it's thirty four plus forty seven point five, which is eighty one point five percent.",
    "Part b. Above two standard deviations is half of the remaining five percent, so two point five percent.",
    "Two point five percent of two thousand is fifty batteries.",
    "Part c. Go backwards. Fifty minus one point five times four is forty four hours."],
  label="Exam-style question", pause=1, els=[
  (0, "up",  '<div class="qbox"><span class="tag small">Exam-style</span><span class="qtext">Battery life: μ = 50 h, σ = 4 h. (a) % between 46 h and 58 h? (b) Of 2000 batteries, how many last over 58 h? (c) Life of a battery with z = −1.5?</span></div>', None, ""),
  (2, "up",  '<div>' + bell("b5", BATT, shade=(-1, 2), w=760, h=250) + '</div>', "Forty six is", ""),
  (2, "pen", L(1, "34 + 47.5 = " + hl("81.5%"), "wl s"), "thirty four plus", ""),
  (3, "pen", L(2, "over 58: (100 − 95) ÷ 2 = 2.5%", "wl s"), "Part b", ""),
  (4, "pen", L(3, "0.025 × 2000 = " + hl("50 batteries"), "wl s"), "of two thousand", ""),
  (5, "pen", L(4, "x = 50 + (−1.5)(4) = " + hl("44 h"), "wl s"), "Part c", ""),]))
SCENES.append(dict(padtop=150, beats=[
    "So, a z score counts standard deviations from the mean. And sixty eight, ninety five, ninety nine point seven covers one, two and three of them.",
    "If you want more practice questions like these, the Show Your Working study guide for your course is linked below. See you in the next one."],
  label="Summary", layout="center", els=[
  (0, "up",  '<div class="srow"><span class="eq">z</span><span class="sm">(x − μ) ÷ σ</span></div>', "a z score counts", ""),
  (0, "up",  '<div class="srow"><span class="eq pn">68 · 95 · 99.7</span><span class="sm">within 1, 2, 3 standard deviations</span></div>', "covers one", ""),
  (1, "stamp", '<div class="tag gap">Practice makes it stick</div>', None, ""),]))

YT = dict(
    title="Z-Scores and the 68–95–99.7 Rule Explained",
    hook="How to use z-scores to compare results from different tests, and the 68–95–99.7 rule to find normal distribution percentages and work backwards to values.",
    chapters=["Is 80 better than 72?", "The bell curve", "What a z-score means", "Comparing two results",
              "The 68–95–99.7 rule", "Using the rule", "Working backwards", "Common mistakes that cost marks",
              "Exam-style question", "Summary"],
    covered=["The normal distribution: mean and standard deviation", "z-scores (standardised scores)",
             "Comparing results with z-scores", "The 68–95–99.7 (empirical) rule", "Normal percentages and quantiles"],
    assumes="what a mean is",
    problems=[(3, "Compare a maths mark of 72 with an English mark of 80 using z-scores."),
              (8, "Find normal percentages, an expected number and a value from a z-score.")],
    tags=["normal distribution", "z score", "68 95 99.7 rule", "empirical rule", "standard deviation",
          "bell curve", "standardised score", "statistics"],
    hashtags=["maths", "statistics", "normaldistribution"],
)
THUMB = dict(title_a="Z-SCORE ", title_b="RULES", pen="68 · 95 · 99.7",
             head="72 BEATS <span class=\"hlwrap\">80?<b></b></span>", stamp_big="z", stamp_small="(x−μ)/σ")
SHORTS = [dict(title="72 can beat 80. Here's the maths", scenes=[0, 3],
               caption_hook="Is 80 really better than 72?")]
