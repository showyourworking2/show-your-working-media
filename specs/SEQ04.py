"""Geometric series and limiting sums (SEQ04)."""
from lib import TICK, CROSS, hl, strike, num, frac

def L(n, t, c="wl"): return '<div class="%s">' % c + num(n) + '<span class="pen">' + t + '</span></div>'
def P(t, c="pen huge"): return '<div class="%s">%s</div>' % (c, t)
def head(t): return '<div class="mono" style="text-transform:none">%s</div>' % t
def big(t): return '<div class="big gap">' + hl(t) + '</div>'
def tag(t): return '<div class="tag gap">%s</div>' % t
def ans(t): return '<div class="answer">' + hl(t) + '</div>'
def wrong(t): return '<div class="mrow"><div class="wrong">' + CROSS + '<span class="pen">' + strike(t) + '</span></div></div>'
def right(t): return '<div class="mrow"><div class="right">' + TICK + '<span class="pen">' + t + '</span></div></div>'
def q(t): return '<div class="qbox"><span class="tag small">Exam-style</span><span class="qtext">' + t + '</span></div>'
MH = '<div class="mid mr">Mistakes that cost marks</div>'
NEXT = "If you want more practice questions like these, the Show Your Working study guide for your course is linked below. See you in the next one."

ID = "SEQ04"
TITLE = "Geometric series and limiting sums"
FOOTER = "Sequences and series"

SN = "S<sub>n</sub> = " + frac("a(1 − r<sup>n</sup>)", "1 − r")
SN2 = "S<sub>n</sub> = " + frac("a(r<sup>n</sup> − 1)", "r − 1")
SINF = "S<sub>∞</sub> = " + frac("a", "1 − r")

SCENES = []
SCENES.append(dict(padtop=110, beats=[
    "Zero point nine nine nine, with the nines going on forever. Is it a tiny bit less than one?",
    "Most people say yes. It feels like it never quite gets there.",
    "But it's exactly one. Not nearly. Exactly. By the end of this video you'll be able to prove it in two lines."],
  label="The hook", layout="center", els=[
  (0, "up",  head("0.999… = 1 ?"), None, ""),
  (1, "stamp", tag("“It never quite gets there.”"), "never quite gets there", ""),
  (2, "up",  big("0.999… = 1"), "exactly one", ""),]))
SCENES.append(dict(padtop=70, beats=[
    "A geometric series adds up the terms of a geometric sequence. a, plus a r, plus a r squared, up to a r to the n minus one.",
    "Multiply the whole sum by r. Every term slides one place along.",
    "Subtract the two lines and almost everything cancels. S n minus r S n equals a minus a r to the n.",
    "So S n equals a times one minus r to the n, all over one minus r.",
    "When r is bigger than one, multiply the top and bottom by negative one, so both are positive: a times r to the n minus one, over r minus one. Same answer."],
  label="The sum of n terms", layout="center", els=[
  (0, "pen", P("S<sub>n</sub> = a + ar + ar² + … + ar<sup>n−1</sup>", "pen"), "a r to the n minus one", ""),
  (1, "pen", P("rS<sub>n</sub> = ar + ar² + … + ar<sup>n</sup>", "pen"), "Multiply the whole sum by r", ""),
  (2, "pen", P("S<sub>n</sub> − rS<sub>n</sub> = a − ar<sup>n</sup>", "pen"), "Subtract the two lines", ""),
  (3, "up",  big(SN), "all over one minus r", ""),
  (4, "pen", P("r &gt; 1:  " + SN2, "pen"), "multiply the top and bottom", ""),]))
SCENES.append(dict(padtop=90, beats=[
    "Example one. Find the sum of the first ten terms of three plus six plus twelve, and so on.",
    "The first term a is three. Six over three is two, so r is two. Since r is bigger than one, use the second form.",
    "S ten equals three times two to the ten minus one, all over two minus one.",
    "Two to the ten is one thousand and twenty four, so that's three times one thousand and twenty three. Three thousand and sixty nine."],
  label="Example 1: sum of n terms", els=[
  (0, "up",  head("3 + 6 + 12 + … (10 terms)"), None, ""),
  (1, "pen", L(1, "a = 3, r = " + frac("6", "3") + " = 2"), "so r is two", ""),
  (2, "pen", L(2, "S<sub>10</sub> = " + frac("3(2<sup>10</sup> − 1)", "2 − 1")), "S ten equals", ""),
  (3, "pen", L(3, "= 3 × 1023 = " + hl("3069")), "Three thousand and sixty nine", ""),]))
SCENES.append(dict(padtop=80, beats=[
    "Example two. How many terms of two plus six plus eighteen, and so on, add to two thousand one hundred and eighty six?",
    "Here a is two and r is three. So S n equals two times three to the n minus one, over three minus one.",
    "The twos cancel, so three to the n minus one equals two thousand one hundred and eighty six.",
    "That means three to the n is two thousand one hundred and eighty seven. Use logarithms, or try powers of three.",
    "Three to the seven is two thousand one hundred and eighty seven. So n equals seven."],
  label="Example 2: find n", els=[
  (0, "up",  head("2 + 6 + 18 + … = 2186. How many terms?"), None, ""),
  (1, "pen", L(1, frac("2(3<sup>n</sup> − 1)", "3 − 1") + " = 2186"), "Here a is two", ""),
  (2, "pen", L(2, "3<sup>n</sup> − 1 = 2186"), "The twos cancel", ""),
  (3, "pen", L(3, "3<sup>n</sup> = 2187,  n = " + frac("log 2187", "log 3")), "Use logarithms", ""),
  (4, "pen", L(4, "n = " + hl("7")), "So n equals seven", ""),]))
SCENES.append(dict(padtop=80, beats=[
    "Now the big idea. If r is between negative one and one, r to the n shrinks towards zero as n grows.",
    "So the sum settles on a limit. The limiting sum is a over one minus r.",
    "It only exists when the absolute value of r is less than one. If r is one or more, or negative one or less, the sum never settles.",
    "Example three. Twelve, minus six, plus three, minus one and a half, and so on. r is negative six over twelve, negative a half.",
    "So the limiting sum is twelve over one minus negative a half. That's twelve over three halves, which is eight."],
  label="The limiting sum", layout="center", els=[
  (0, "pen", P("−1 &lt; r &lt; 1:  r<sup>n</sup> → 0", "pen"), "shrinks towards zero", ""),
  (1, "up",  big(SINF), "The limiting sum is", ""),
  (2, "stamp", tag("only if |r| &lt; 1"), "only exists", ""),
  (3, "pen", P("12 − 6 + 3 − 1.5 + …,  r = −½", "pen"), "Example three", ""),
  (4, "pen", P("S<sub>∞</sub> = " + frac("12", "1 − (−½)") + " = " + frac("12", "3/2") + " = " + hl("8"), "pen"), "which is eight", ""),]))
SCENES.append(dict(padtop=90, beats=[
    "Limiting sums turn recurring decimals into fractions. Take zero point two seven, two seven, repeating.",
    "Split it up. Zero point two seven, plus zero point zero zero two seven, and so on. Each term is one hundredth of the last.",
    "So a is zero point two seven and r is zero point zero one. That's less than one, so the limiting sum exists.",
    "It's zero point two seven over one minus zero point zero one, which is zero point two seven over zero point nine nine, or twenty seven over ninety nine. Simplify, and you get three elevenths."],
  label="Recurring decimals", layout="center", els=[
  (0, "up",  head("0.272727… as a fraction"), None, ""),
  (1, "pen", P("0.27 + 0.0027 + 0.000027 + …", "pen"), "Split it up", ""),
  (2, "pen", P("a = 0.27, r = 0.01", "pen"), "r is zero point zero one", ""),
  (3, "up",  big(frac("0.27", "1 − 0.01") + " = " + frac("0.27", "0.99") + " = " + frac("27", "99") + " = " + frac("3", "11")), "three elevenths", ""),]))
SCENES.append(dict(padtop=100, beats=[
    "Back to zero point nine nine nine, repeating.",
    "Split it the same way. Zero point nine, plus zero point zero nine, plus zero point zero zero nine, and so on.",
    "The first term is zero point nine and r is zero point one, which is less than one.",
    "The limiting sum is zero point nine over one minus zero point one. That's zero point nine over zero point nine, which is exactly one."],
  label="Back to 0.999…", layout="center", els=[
  (0, "up",  head("0.999… = ?"), None, ""),
  (1, "pen", P("0.9 + 0.09 + 0.009 + …", "pen"), "Split it the same way", ""),
  (2, "pen", P("a = 0.9, r = 0.1", "pen"), "r is zero point one", ""),
  (3, "up",  big(frac("0.9", "1 − 0.1") + " = " + frac("0.9", "0.9") + " = 1"), "exactly one", ""),]))
SCENES.append(dict(padtop=110, beats=[
    "Now, the mistakes that cost marks.",
    "Mistake one. Using the limiting sum when r is two. Three plus six plus twelve has no limiting sum, because it keeps growing.",
    "Mistake two. Dropping the negative. With r equals negative a half, one minus r is one and a half, not a half.",
    "Mistake three. Mixing up the formulas. The nth term uses r to the n minus one. The sum of n terms uses r to the n."],
  label="Mistakes that cost marks", layout="mistakes", els=[
  (0, "up",  MH, None, ""),
  (1, "pen", wrong("S<sub>∞</sub> = " + frac("3", "1 − 2") + " = −3"), "no limiting sum", ""),
  (1, "pen", right("|r| = 2 ≥ 1: no S<sub>∞</sub>"), "keeps growing", ""),
  (2, "pen", wrong(frac("12", "1 − ½") + " = 24"), "Dropping the negative", ""),
  (2, "pen", right(frac("12", "1 + ½") + " = 8"), "one and a half, not a half", ""),
  (3, "pen", wrong("S<sub>n</sub> with r<sup>n−1</sup>"), "Mixing up the formulas", ""),
  (3, "pen", right("T<sub>n</sub> = ar<sup>n−1</sup>, S<sub>n</sub> uses r<sup>n</sup>"), "The sum of n terms uses", ""),]))
SCENES.append(dict(padtop=0, beats=[
    "Here's an exam style question. A ball is dropped from a height of ten metres. After each bounce it rises to sixty percent of the height it fell from. Part a. How high does it rise after the third bounce? Part b. Find the total distance it travels before it comes to rest.",
    "Pause the video and have a go first.",
    "Welcome back. Part a. The rebound heights are six, three point six, then two point one six. That's ten times zero point six, cubed, which is two point one six metres.",
    "Part b. It falls ten metres first. After that, every rebound height is travelled twice, once up and once down.",
    "The rebounds form a geometric series with a equals six and r equals zero point six. The limiting sum is six over one minus zero point six, which is six over zero point four, or fifteen.",
    "So the total is ten plus two times fifteen, which is forty metres."],
  label="Exam-style question", pause=1, els=[
  (0, "up",  q("A ball is dropped from 10 m. Each bounce, it rises to 60% of the height it fell from. (a) Height after the 3rd bounce. (b) Total distance travelled before it comes to rest."), None, ""),
  (2, "pen", L(1, "10 × 0.6³ = " + hl("2.16 m"), "wl s"), "Part a", ""),
  (3, "pen", L(2, "total = 10 + 2 × (6 + 3.6 + 2.16 + …)", "wl s"), "Part b", ""),
  (4, "pen", L(3, "a = 6, r = 0.6:  S<sub>∞</sub> = " + frac("6", "1 − 0.6") + " = " + frac("6", "0.4") + " = 15", "wl s"), "The limiting sum", ""),
  (5, "stamp", ans("10 + 2 × 15 = 40 m"), "forty metres", ""),]))
SCENES.append(dict(padtop=150, beats=[
    "So, for n terms, use a times one minus r to the n, over one minus r. If r is between negative one and one, the series has a limiting sum, a over one minus r. Otherwise, it doesn't.",
    NEXT],
  label="Summary", layout="center", els=[
  (0, "up",  '<div class="srow"><span class="eq">n</span><span class="sm">' + SN + '</span></div>', "for n terms", ""),
  (0, "up",  '<div class="srow"><span class="eq pn">∞</span><span class="sm">' + SINF + '</span></div>', "limiting sum", ""),
  (0, "up",  '<div class="srow"><span class="eq mr">|r|</span><span class="sm">must be less than 1</span></div>', "Otherwise", ""),
  (1, "stamp", tag("Next up: First-order linear recurrence relations →"), None, ""),]))

YT = dict(
    title="Geometric Series and Limiting Sums: Why 0.999… = 1",
    hook="How to find the sum of a geometric series, Sn = a(1 − rⁿ)/(1 − r), and the limiting sum (sum to infinity) S∞ = a/(1 − r) when |r| is less than 1. Includes recurring decimals as fractions and the bouncing ball problem.",
    chapters=["Is 0.999… equal to 1?", "The sum of n terms", "Example 1: sum of n terms", "Example 2: find n",
              "The limiting sum (sum to infinity)", "Recurring decimals as fractions", "Back to 0.999…",
              "Common mistakes that cost marks", "Exam-style question: the bouncing ball", "Summary"],
    covered=["Sum of a geometric series", "Finding n", "Limiting sum (sum to infinity)", "When a limiting sum exists",
             "Recurring decimals", "Bouncing ball problem"],
    assumes="Geometric sequences (the nth term) and basic logarithms",
    problems=[(2, "Find the sum of the first 10 terms of 3 + 6 + 12 + …"),
              (3, "How many terms of 2 + 6 + 18 + … add to 2186?"),
              (4, "Find the limiting sum of 12 − 6 + 3 − 1.5 + …"),
              (5, "Write 0.272727… as a fraction."),
              (6, "Show that 0.999… = 1."),
              (8, "A ball dropped from 10 m rebounds to 60% each time: height and total distance.")],
    tags=["geometric series", "limiting sum", "sum to infinity", "sum of geometric series", "recurring decimals",
          "0.999 equals 1", "bouncing ball problem", "sequences and series"],
    hashtags=["maths", "sequences", "geometricseries"],
)
THUMB = dict(title_a="GEOMETRIC ", title_b="SERIES", pen="0.9 + 0.09 + 0.009 + …",
             head="EXACTLY <span class=\"hlwrap\">ONE<b></b></span>?", stamp_big="a ÷ (1 − r)", stamp_small="sum to ∞")
SHORTS = [dict(title="Is 0.999… really equal to 1?", scenes=[0, 6],
               caption_hook="0.999… is NOT less than 1.")]
