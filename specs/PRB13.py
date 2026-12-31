"""The normal distribution (Methods) (PRB13)."""
from math import sin, cos, pi, log, log2, exp, sqrt
from lib import graph, argand, circ, bell, TICK, CROSS, hl, strike, frac, num

ID = "PRB13"
TITLE = "The normal distribution"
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
  "Say men's heights follow a normal distribution, with a mean of one hundred and seventy eight centimetres, and a standard deviation of seven.",
  "On that model, about one man in twelve hundred is taller than two metres. So how rare is a man taller than two metres ten? That's only ten centimetres more.",
  "Twice as rare? Ten times? It's more than three hundred times as rare. That's how fast a bell curve dies away, and you can work it out in about ten seconds."], els=[
  (0, "up", mono("Probability · normal distribution"), None, ""),
  (0, "pen", P("μ = 178, &nbsp;σ = 7", "pen big2"), "with a mean of", ""),
  (1, "up", '<div class="mid gap">Over 200 cm: 1 in 1200</div>', "about one man", ""),
  (1, "up", '<div class="mid gap">Over 210 cm: 1 in ?</div>', "So how rare", ""),
  (2, "stamp", '<div class="tag gap">300+ times rarer</div>', "more than three hundred", ""),]))
SCENES.append(dict(padtop=50, label="The idea", beats=[
  "The normal distribution is a bell shaped pdf. It's symmetrical about the mean, mu. So the mean and the median are the same, and half the area is on each side.",
  "Sigma, the standard deviation, tells you how spread out it is. A bigger sigma gives a wider, flatter bell.",
  "We write X is normal, with mu, and sigma squared. Careful. The second number is the variance, not the standard deviation.",
  "Like any continuous random variable, probability is area under the curve. So the chance of exactly one value is zero, and less than, or less than or equal to, give the same answer."],
  right=bell("g1", 620, 460, shade=[(0, 3.5)], ticks=[(0, "μ"), (-1, "μ−σ"), (1, "μ+σ")], notes=[(0.75, 0.3, "0.5")], lines=[0]), right_beat=0, right_at="It's symmetrical about", els=[
  (0, "pen", L(1, "symmetrical about μ", "wl s"), "It's symmetrical", ""),
  (1, "pen", L(2, "σ = the spread", "wl s"), "Sigma, the standard", ""),
  (2, "pen", L(3, "X ~ N(μ, " + hl("σ²") + ")", "wl s"), "We write X", ""),
  (3, "up", res("probability = area"), "probability is area", ""),]))
SCENES.append(dict(padtop=50, label="The standard normal", beats=[
  "To compare any normal distributions, count standard deviations from the mean. That's the z score. x minus mu, over sigma.",
  "z follows the standard normal, with mean zero and standard deviation one.",
  "Some areas are worth knowing by heart. About sixty eight percent is within one standard deviation. Ninety five percent is within two. Ninety nine point seven percent is within three.",
  "For anything else, use the normal c d f on your calculator. Give it the lower bound, the upper bound, the mean and the standard deviation. Careful. On a Casio, the standard deviation goes before the mean.",
  "If there's no lower bound, use a huge negative number. If there's no upper bound, use a huge positive one. And if your course uses a z table, look up the z score instead."],
  right=bell("g2", 640, 460, shade=[(-1, 1)], ticks=[(k, str(k).replace("-", "−")) for k in range(-3, 4)], notes=[(0, 0.35, "68%")], axis="z"), right_beat=2, right_at="About sixty eight", els=[
  (0, "pen", L(1, "z = " + frac("x − μ", "σ")), "x minus mu", ""),
  (1, "pen", L(2, "Z ~ N(0, 1)"), "z follows the", ""),
  (2, "up", res("68%, 95%, 99.7%"), "About sixty eight", ""),
  (3, "pen", L(3, "normalcdf(low, high, μ, σ)", "wl s"), "Give it the", ""),
  (3, "up", '<div class="sm gap">Casio order: σ, then μ</div>', "On a Casio", ""),]))
SCENES.append(dict(padtop=50, label="Example 1 · with technology", beats=[
  "Example one. A machine fills coffee cups. The volume X, in millilitres, is normal, with a mean of two hundred and fifty, and a variance of sixteen. Find the chance that a cup has between two hundred and forty five and two hundred and fifty six millilitres.",
  "The variance is sixteen, so sigma is four. That's what goes in the calculator.",
  "Lower two hundred and forty five, upper two hundred and fifty six, mean two hundred and fifty, standard deviation four. It gives zero point eight two eight.",
  "Does it make sense? The z scores are negative one point two five, and one point five. That's a bit more than one standard deviation each way, so it should be more than sixty eight percent. It is."],
  right=bell("g3", 600, 440, shade=[(-1.25, 1.5)], ticks=[(-1.25, "245"), (0, "250"), (1.5, "256")], notes=[(0.1, 0.35, "0.828")]), right_beat=2, right_at="It gives", els=[
  (0, "pen", '<div class="pen">X ~ N(250, 16)</div>', "is normal, with", ""),
  (1, "pen", L(1, "σ = √16 = " + hl("4")), "so sigma is four", ""),
  (2, "pen", L(2, "normalcdf(245, 256, 250, 4)", "wl s"), "Lower two hundred", ""),
  (2, "up", res("P(245 &lt; X &lt; 256) ≈ <b>0.828</b>", "res s"), "It gives", ""),
  (3, "up", '<div class="sm gap">z = −1.25 and z = 1.5</div>', "The z scores are", ""),]))
SCENES.append(dict(padtop=50, label="Example 2 · symmetry, no calculator", beats=[
  "Example two has no calculator. The probability that Z is less than a is zero point nine. Find these four.",
  "Z greater than a. That's what's left over. Zero point one.",
  "Z less than negative a. That's the mirror image of the last one. Zero point one again.",
  "Z between negative a and a. Take off both tails. One, minus zero point one, minus zero point one. Zero point eight.",
  "Z between zero and a. That's half of that. Zero point four.",
  "You never needed to know a. You just needed a sketch."],
  right=bell("g4", 620, 460, shade=[(-3.5, 1.2816)], ticks=[(-1.2816, "−a"), (0, "0"), (1.2816, "a")], notes=[(0, 0.35, "0.9"), (2.1, 0.25, "0.1")], axis="z", lines=[-1.2816, 1.2816]), right_beat=0, right_at="The probability that", els=[
  (0, "pen", '<div class="pen">P(Z &lt; a) = 0.9</div>', "The probability that", ""),
  (1, "pen", L(1, "P(Z &gt; a) = 0.1", "wl s"), "That's what's left", ""),
  (2, "pen", L(2, "P(Z &lt; −a) = 0.1", "wl s"), "That's the mirror", ""),
  (3, "pen", L(3, "P(−a &lt; Z &lt; a) = 0.8", "wl s"), "Take off both", ""),
  (4, "pen", L(4, "P(0 &lt; Z &lt; a) = 0.4", "wl s"), "That's half of", ""),
  (5, "up", res("Draw the sketch."), "You just needed", ""),]))
SCENES.append(dict(padtop=50, label="Example 3 · conditional", beats=[
  "Example three. Same coffee machine, with mean two hundred and fifty and standard deviation four. Given that a cup has more than the mean, what's the chance it has more than two hundred and fifty six?",
  "Given that means conditional probability. The chance of both, over the chance of the one you're given.",
  "If it's over two hundred and fifty six, it's already over two hundred and fifty. So both just means over two hundred and fifty six. Lower two hundred and fifty six, and a huge upper bound. That's zero point zero six six eight.",
  "Over the mean is exactly a half, by symmetry.",
  "So it's zero point zero six six eight over zero point five. About zero point one three four."], els=[
  (0, "pen", '<div class="pen">P(X &gt; 256 | X &gt; 250)</div>', "Given that a cup", ""),
  (1, "pen", L(1, "= " + frac("P(X &gt; 256 and X &gt; 250)", "P(X &gt; 250)"), "wl s"), "The chance of both", ""),
  (2, "pen", L(2, "= " + frac("P(X &gt; 256)", "P(X &gt; 250)") + " = " + frac("0.0668", "0.5"), "wl s"), "So both just", ""),
  (2, "up", '<div class="sm gap">normalcdf(256, 9999, 250, 4) ≈ 0.0668</div>', "Lower two hundred", ""),
  (4, "up", res("≈ <b>0.134</b>"), "About zero point one", ""),]))
SCENES.append(dict(padtop=50, label="Back to the hook", beats=[
  "Back to the tall men. The mean is one hundred and seventy eight, and sigma is seven.",
  "Two metres is twenty two centimetres above the mean. Divide by seven. That's a z score of three point one four.",
  "On the calculator, the area to the right of that is about zero point zero zero zero eight four. One in about twelve hundred.",
  "Two metres ten is thirty two above the mean. That's a z score of four point five seven.",
  "The area to the right of that is about zero point zero zero zero zero zero two four. One in about four hundred thousand.",
  "Ten more centimetres is only one and a half standard deviations. But out in the tail, that makes it more than three hundred times as rare."], els=[
  (1, "pen", L(1, "200 cm: &nbsp;z = 22/7 ≈ 3.14"), "That's a z score of three", ""),
  (2, "up", res("P ≈ 0.00084, &nbsp;1 in 1200", "res s"), "One in about twelve", ""),
  (3, "pen", L(2, "210 cm: &nbsp;z = 32/7 ≈ 4.57"), "That's a z score of four", ""),
  (4, "up", res("P ≈ 0.0000024, &nbsp;1 in 400 000", "res s"), "One in about four", ""),
  (5, "stamp", '<div class="tag gap">More than 300 times as rare</div>', "that makes it", ""),]))
SCENES.append(dict(padtop=80, label="Mistakes that cost marks", layout="mistakes", beats=[
  "Now, the mistakes that cost marks.",
  "Mistake one. Using the variance as the standard deviation. For X is normal, with two hundred and fifty, and sixteen, students put sixteen in the calculator.",
  "The second number is sigma squared. Take the square root. Sigma is four.",
  "Mistake two. Giving the wrong tail. For the chance that Z is greater than negative one, students write zero point one six.",
  "Sketch it. Nearly the whole bell is to the right of negative one. So it has to be more than a half. It's zero point eight four."], els=[
  (0, "up", '<div class="mid mr">Mistakes that cost marks</div>', None, ""),
  (1, "up", mono("Mistake 1 · X ~ N(250, 16)", "mono gap"), None, ""),
  (1, "pen", bad("σ = 16"), "students put", ""),
  (2, "pen", good("σ = √16 = 4"), "Take the square", ""),
  (3, "up", mono("Mistake 2 · P(Z &gt; −1)", "mono gap"), None, ""),
  (3, "pen", bad("0.16"), "students write", ""),
  (4, "pen", good("0.84"), "It's zero point eight", ""),]))
SCENES.append(dict(padtop=0, label="Exam-style question", pause=1, beats=[
  "Here's an exam style question. The masses of apples are normal, with mean one hundred and fifty grams, and standard deviation twenty grams. Part a. Find the chance that an apple is over one hundred and eighty grams. Part b. A shop rejects apples under one hundred and twenty, or over one hundred and eighty. What proportion is rejected? Part c. Five apples are picked at random. Find the chance that none are rejected.",
  "Pause the video and have a go first.",
  "Welcome back. Part a. The z score is thirty over twenty, one point five. The area to the right is zero point zero six six eight.",
  "Part b. One hundred and twenty is thirty below the mean. So it's the mirror image, with the same area. Double it. Zero point one three three six.",
  "Part c. The chance that one apple is kept is one minus that. Zero point eight six six four.",
  "The five apples are independent, so raise it to the power of five. About zero point four eight eight.",
  "That's a binomial with n equals five, hiding inside a normal question. Examiners love that."],
  right=bell("g8", 520, 380, shade=[(-3.5, -1.5), (1.5, 3.5)], ticks=[(-1.5, "120"), (0, "150"), (1.5, "180")], notes=[(0, 0.4, "0.8664")]), right_beat=3, right_at="So it's the mirror", els=[
  (0, "up", exam("Apple masses are normal, with mean 150 g and standard deviation 20 g. (a) Find P(X &gt; 180). (b) Apples under 120 g or over 180 g are rejected. What proportion is that? (c) Find the chance that none of 5 random apples is rejected."), None, ""),
  (2, "pen", L(1, "z = (180 − 150)/20 = 1.5", "wl s"), "The z score is", ""),
  (2, "up", res("(a) P(X &gt; 180) ≈ 0.0668", "res s"), "The area to", ""),
  (3, "up", res("(b) 2 × 0.0668 = 0.1336", "res s"), "Double it", ""),
  (4, "pen", L(2, "P(kept) = 1 − 0.1336 = 0.8664", "wl s"), "is one minus that", ""),
  (5, "up", res("(c) 0.8664⁵ ≈ 0.488", "res s"), "so raise it", ""),]))
SCENES.append(dict(padtop=130, label="Summary", layout="center", beats=[
  "So, probability is area under the bell. The second number is the variance, so take the square root. z counts standard deviations from the mean. And sketch it every time, so you get the right tail.",
  "Next up is the inverse normal.",
  SIGN], els=[
  (0, "up", '<div class="mid">' + hl("Sketch it. Shade it.") + '</div>', None, ""),
  (0, "up", srow("N(μ, σ²)", "take the square root for σ"), "The second number", ""),
  (0, "up", srow("z", "(x − μ) ÷ σ", "pn"), "z counts standard", ""),
  (0, "up", srow("tails", "symmetry gives them for free", "mr"), "And sketch it", ""),
  (1, "stamp", '<div class="tag gap">Next up: The inverse normal →</div>', None, ""),]))

YT = dict(title="Normal Distribution: 3 Examples, With and Without Tech",
    hook="The normal distribution explained: the notation, z-scores, finding probabilities with technology, symmetry without a calculator, and conditional and binomial questions.",
    chapters=["How rare is 210 cm?", "The bell curve", "z-scores and the standard normal", "Example 1: using technology", "Example 2: symmetry, no calculator", "Example 3: conditional probability",
              "Back to the tall men", "Common mistakes that cost marks", "Exam-style question", "Summary"],
    covered=["The notation N(μ, σ²)", "z-scores and the standard normal distribution", "Normal probabilities with technology", "Symmetry and tail areas", "Conditional and binomial questions with a normal distribution"],
    assumes="what a pdf is, and conditional probability",
    problems=[(3, "X is normal with mean 250 and variance 16. Find the probability that X is between 245 and 256."), (4, "The area to the left of a is 0.9 for the standard normal. Find four other areas without a calculator."),
              (5, "X is normal with mean 250 and standard deviation 4. Given that X is more than 250, find the probability that it is more than 256."), (8, "Apple masses are normal with mean 150 g and standard deviation 20 g. Find tail areas, and the chance that none of 5 apples is rejected.")],
    tags=["normal distribution", "z scores", "standard normal distribution", "normalcdf", "bell curve", "probability", "standard deviation", "maths methods", "maths advanced"],
    hashtags=["maths", "probability", "mathsmethods"])
THUMB = dict(title_a="NORMAL", title_b="DISTRIBUTION", pen="μ = 178, σ = 7",
    head='10 CM TALLER,<br><span class="hlwrap">HOW RARE?<b></b></span>', stamp_big="300×", stamp_small="rarer")
SHORTS = [dict(title="10 cm taller, 300 times rarer", scenes=[0, 6], caption_hook="200 cm: 1 in 1200. So 210 cm?")]
