"""Variance, standard deviation and linear changes (PRB07)."""
from lib import TICK, CROSS, hl, strike, frac, num, table

ID = "PRB07"
TITLE = "Variance, standard deviation and linear changes"
FOOTER = "Probability"

SCENES = []
SCENES.append(dict(padtop=120, beats=[
    "Quick one. The variance of X is four. Find the variance of three X plus two.",
    "Lots of students write three times four, plus two, which is fourteen. It looks right. But variance works on squared distances, so the multiplier gets squared, and the shift does nothing.",
    "The fix is the rule variance of a X plus b equals a squared times variance, and then we'll handle variance from a table."],
  label="The hook", layout="center", els=[
  (0, "up",  '<div class="mono">Exam trap · linear changes</div>', None, ""),
  (0, "pen", '<div class="pen huge">Var(X) = 4. Var(3X + 2) = ?</div>', "variance of three X plus two", ""),
  (1, "pen", '<div class="pen mr big2">' + strike('3 × 4 + 2 = 14') + '</div>', "which is fourteen", ""),
  (1, "stamp", '<div class="tag">Squared, no shift.</div>', "the multiplier gets squared", ""),
  (2, "up",  '<div class="big gap">Var(aX + b) = ' + hl('a²') + ' Var(X)</div>', "variance of a X plus b", ""),]))

SCENES.append(dict(padtop=100, beats=[
    "Variance measures spread. It's the average squared distance from the mean.",
    "A quicker way to calculate it is E of X squared, minus E of X, all squared.",
    "The standard deviation is the square root of the variance. It's in the same units as X."],
  label="The idea", els=[
  (0, "up",  '<div class="mono">Spread of a distribution</div>', None, ""),
  (0, "pen", '<div class="wl">' + num(1) + '<span class="pen">Var(X) = E[(X − μ)²]</span></div>', "squared distance", ""),
  (1, "pen", '<div class="wl">' + num(2) + '<span class="pen">' + hl('Var(X) = E(X²) − [E(X)]²') + '</span></div>', "quicker way", ""),
  (2, "pen", '<div class="wl">' + num(3) + '<span class="pen">SD = √Var, same units as X</span></div>', "square root of the variance", ""),]))

SCENES.append(dict(padtop=100, beats=[
    "Here is the method for variance.",
    "Step one. Find E of X, the mean.",
    "Step two. Find E of X squared. Square each value, multiply by its probability, and add.",
    "Step three. Subtract the mean squared. That's the variance. Square root it for the standard deviation."],
  label="The rules", layout="center", els=[
  (0, "up",  '<div class="mono">Variance from a table</div>', None, ""),
  (1, "pen", '<div class="wl">' + num(1) + '<span class="pen">E(X) = Σ x · P</span></div>', "the mean", ""),
  (2, "pen", '<div class="wl">' + num(2) + '<span class="pen">E(X²) = Σ x² · P</span></div>', "Square each value", ""),
  (3, "pen", '<div class="wl">' + num(3) + '<span class="pen">' + hl('E(X²) − mean²') + '</span></div>', "Subtract the mean squared", ""),]))

SCENES.append(dict(padtop=60, beats=[
    "Example one. X takes the values nought, one, two and three, with probabilities nought point one, nought point four, nought point three and nought point two. Find the variance and standard deviation.",
    "The mean is nought, plus nought point four, plus nought point six, plus nought point six. That's one point six.",
    "For E of X squared, the products are zero, nought point four, one point two and one point eight. They add to three point four.",
    "The variance is three point four, minus one point six squared. That's three point four minus two point five six, which is nought point eight four.",
    "The standard deviation is the square root of nought point eight four, about nought point nine two."],
  label="Example 1", els=[
  (0, "up",  '<div class="mono">Example 1 · variance</div>', None, ""),
  (0, "up",  table([["x", "0", "1", "2", "3"], ["P", "0.1", "0.4", "0.3", "0.2"]]), "nought point one", ""),
  (1, "pen", '<div class="wl">' + num(1) + '<span class="pen">E(X) = 0 + 0.4 + 0.6 + 0.6 = 1.6</span></div>', "one point six", ""),
  (2, "pen", '<div class="wl">' + num(2) + '<span class="pen">E(X²) = 0 + 0.4 + 1.2 + 1.8 = 3.4</span></div>', "three point four", ""),
  (3, "pen", '<div class="wl">' + num(3) + '<span class="pen">Var = 3.4 − 2.56 = 0.84</span></div>', "nought point eight four", ""),
  (4, "up",  '<div class="res">' + TICK + '<span class="sm"><b>SD = √0.84 ≈ 0.92</b></span></div>', "about nought point nine two", ""),]))

SCENES.append(dict(padtop=60, beats=[
    "Example two. X has mean five and variance four. Find the mean, variance and standard deviation of three X minus two.",
    "The mean follows the rule exactly. Three times five, minus two, is thirteen.",
    "For the variance, the minus two does nothing. Three squared is nine, times four, which is thirty six.",
    "The standard deviation is the square root of thirty six, which is six. That's three times the original standard deviation of two."],
  label="Example 2", els=[
  (0, "up",  '<div class="mono">Example 2 · linear change</div>', None, ""),
  (0, "pen", '<div class="pen huge">E(X) = 5, Var(X) = 4</div>', "mean five and variance four", ""),
  (1, "pen", '<div class="wl">' + num(1) + '<span class="pen">E(3X − 2) = 3(5) − 2 = 13</span></div>', "thirteen", ""),
  (2, "pen", '<div class="wl">' + num(2) + '<span class="pen">Var = 3² × 4 = 36</span></div>', "thirty six", ""),
  (3, "up",  '<div class="res">' + TICK + '<span class="sm"><b>SD = 6 = 3 × 2</b></span></div>', "which is six", ""),]))

SCENES.append(dict(padtop=60, beats=[
    "Example three. X is one, two or three, with probabilities a quarter, a half and a quarter. Find the variance of X, and then of two X minus one.",
    "The mean is a quarter plus one plus three quarters, which is two.",
    "E of X squared is a quarter, plus two, plus nine quarters. That's four and a half.",
    "The variance of X is four and a half, minus four, which is a half.",
    "Now two X minus one. The variance is two squared times a half, which is two. The mean is three."],
  label="Example 3", els=[
  (0, "up",  '<div class="mono">Example 3 · symmetric</div>', None, ""),
  (0, "up",  table([["x", "1", "2", "3"], ["P", "¼", "½", "¼"]]), "a quarter, a half", ""),
  (1, "pen", '<div class="wl">' + num(1) + '<span class="pen">E(X) = ¼ + 1 + ¾ = 2</span></div>', "which is two", ""),
  (2, "pen", '<div class="wl">' + num(2) + '<span class="pen">E(X²) = ¼ + 2 + 9/4 = 4.5</span></div>', "four and a half", ""),
  (3, "pen", '<div class="wl">' + num(3) + '<span class="pen">Var(X) = 4.5 − 4 = ½</span></div>', "a half", ""),
  (4, "up",  '<div class="res">' + TICK + '<span class="sm"><b>Var(2X − 1) = 4 × ½ = 2</b></span></div>', "which is two", ""),]))

SCENES.append(dict(padtop=100, padtop_v=0, beats=[
    "Now back to the opening question. The variance of X is four. Find the variance of three X plus two.",
    "The multiplier is three, so square it. Three squared is nine.",
    "The plus two shifts every value the same amount, so it doesn't change the spread. The variance is nine times four, which is thirty six. It isn't fourteen."],
  label="Back to the hook", layout="center", els=[
  (0, "pen", '<div class="pen huge">Var(3X + 2), Var(X) = 4</div>', "three X plus two", ""),
  (1, "pen", '<div class="wl">' + num(1) + '<span class="pen">a² = 3² = 9</span></div>', "Three squared is nine", ""),
  (2, "up",  '<div class="res">' + TICK + '<span class="sm"><b>9 × 4 = 36, not 14</b></span></div>', "thirty six", ""),]))

SCENES.append(dict(padtop=120, beats=[
    "Now, the mistakes that cost marks.",
    "Mistake one. Treating variance like the mean. Variance of a X plus b is not a times variance plus b. Square the a, and ignore the b.",
    "Mistake two. Stopping at E of X squared. That isn't the variance. You must subtract the mean squared.",
    "Write the formula first, then substitute."],
  label="Mistakes that cost marks", layout="mistakes", els=[
  (0, "up",  '<div class="mid mr">Mistakes that cost marks</div>', None, ""),
  (1, "up",  '<div class="mono gap">Mistake 1 · linear rule</div>', None, ""),
  (1, "pen", '<div class="mrow"><div class="wrong">' + CROSS + '<span class="pen">' + strike('Var = a·Var(X) + b') + '</span></div></div>', "not a times variance plus b", ""),
  (1, "pen", '<div class="mrow"><div class="right">' + TICK + '<span class="pen">Var = a² · Var(X)</span></div></div>', "Square the a", ""),
  (2, "up",  '<div class="mono gap">Mistake 2 · forgetting mean²</div>', None, ""),
  (2, "pen", '<div class="mrow"><div class="wrong">' + CROSS + '<span class="pen">' + strike('Var = E(X²)') + '</span></div></div>', "Stopping at E of X squared", ""),
  (2, "pen", '<div class="mrow"><div class="right">' + TICK + '<span class="pen">Var = E(X²) − [E(X)]²</span></div></div>', "subtract the mean squared", ""),]))

SCENES.append(dict(padtop=0, beats=[
    "To finish, an exam style question. X is one, two or three, with probabilities nought point three, nought point five and nought point two. Find the standard deviation of X, then the mean and standard deviation of four minus two X.",
    "Pause the video and have a go first.",
    "Welcome back. The mean is nought point three, plus one, plus nought point six, which is one point nine.",
    "E of X squared is nought point three, plus two, plus one point eight, which is four point one.",
    "The variance is four point one, minus one point nine squared. That's four point one minus three point six one, which is nought point four nine. The standard deviation is nought point seven.",
    "For four minus two X, the mean is four minus three point eight, which is nought point two.",
    "The standard deviation is two times nought point seven, which is one point four. The minus sign doesn't matter."],
  label="Exam-style question", pause=1, els=[
  (0, "up",  '<div class="qbox"><span class="tag small">Exam-style</span><span class="qtext">P = 0.3, 0.5, 0.2 on x = 1, 2, 3. SD(X), then 4 − 2X.</span></div>', None, ""),
  (2, "pen", '<div class="wl s">' + num(1) + '<span class="pen">E(X) = 1.9</span></div>', "one point nine", ""),
  (3, "pen", '<div class="wl s">' + num(2) + '<span class="pen">E(X²) = 0.3 + 2 + 1.8 = 4.1</span></div>', "four point one", ""),
  (4, "pen", '<div class="wl s">' + num(3) + '<span class="pen">Var = 4.1 − 3.61 = 0.49, SD = 0.7</span></div>', "nought point four nine", ""),
  (5, "pen", '<div class="wl s">' + num(4) + '<span class="pen">E = 4 − 3.8 = 0.2</span></div>', "nought point two", ""),
  (6, "pen", '<div class="wl s">' + num(5) + '<span class="pen ans">' + hl('SD = 2 × 0.7 = 1.4') + '</span></div>', "one point four", ""),]))

SCENES.append(dict(padtop=150, beats=[
    "So, variance and standard deviation. Variance is E of X squared, minus the mean squared.",
    "For a linear change, the mean follows a X plus b, but the variance is a squared times the variance.",
    "The shift b never affects spread, and the standard deviation scales by the size of a.",
    "Next in the playlist is the Bernoulli distribution.",
    "And if you want more practice questions like these, the Show Your Working study guide for your course is linked below. See you in the next one."],
  label="Summary", layout="center", els=[
  (0, "up",  '<div class="big">' + hl('E(X²) − mean²') + '</div>', None, ""),
  (0, "up",  '<div class="srow"><span class="eq">Var</span><span class="sm">average squared spread</span></div>', "squared", ""),
  (1, "up",  '<div class="srow"><span class="eq pn">a²</span><span class="sm">scales the variance</span></div>', "a squared times the variance", ""),
  (2, "up",  '<div class="srow"><span class="eq mr">+ b</span><span class="sm">never changes spread</span></div>', "never affects spread", ""),
  (3, "stamp", '<div class="tag gap">Next up: The Bernoulli distribution →</div>', None, ""),]))

YT = dict(
    title="Variance and Standard Deviation of a Random Variable",
    hook="How to find the variance and standard deviation of a discrete random variable: E(X^2) minus the mean squared, and what happens to the mean and variance under a linear change aX + b. Worked examples with a probability table, a linear change, a symmetric distribution, an exam-style 4 - 2X question, plus the exam trap Var(3X + 2).",
    chapters=["The variance trap", "What variance measures", "The three step method",
              "Example 1: variance from a table", "Example 2: aX + b", "Example 3: a symmetric table",
              "Back to the hook: Var(3X + 2)", "Common mistakes that cost marks", "Exam-style question", "Summary"],
    covered=["Variance as E(X^2) minus the mean squared",
             "Standard deviation as the square root of the variance",
             "E(aX + b) = aE(X) + b",
             "Var(aX + b) = a^2 Var(X)",
             "Why the shift b does not change the spread",
             "Calculating from a probability table"],
    assumes="expected value of a random variable",
    problems=[(0, "Var(X) = 4. Find Var(3X + 2)."),
              (3, "Find the variance and SD of X for x = 0, 1, 2, 3 with P = 0.1, 0.4, 0.3, 0.2."),
              (4, "X has mean 5 and variance 4. Find the mean, variance and SD of 3X - 2."),
              (5, "X = 1, 2, 3 with P = 1/4, 1/2, 1/4. Find Var(X) and Var(2X - 1)."),
              (8, "P = 0.3, 0.5, 0.2 on x = 1, 2, 3. Find SD(X), then the mean and SD of 4 - 2X.")],
    tags=["variance of a random variable", "standard deviation random variable", "Var(aX+b)", "E(aX+b)", "variance formula E(X^2)",
          "linear transformation of random variable", "discrete random variable variance", "probability maths methods", "maths methods statistics"],
    hashtags=["maths", "probability", "statistics"],
)
THUMB = dict(title_a="VARIANCE", title_b="& SD", pen="Var(X) = 4, so Var(3X + 2) = ?",
             head="<span class=\"hlwrap\">SQUARE<b></b></span> THE a",
             stamp_big="36", stamp_small="not 14")
SHORTS = [dict(title="Var(3X + 2) when Var(X) = 4: it isn't 14", scenes=[0, 6],
               caption_hook="Three times four, plus two. Fourteen. Wrong.")]
