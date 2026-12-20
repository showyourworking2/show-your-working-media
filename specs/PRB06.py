"""Discrete random variables and expected value (PRB06)."""
from lib import TICK, CROSS, hl, strike, frac, num, table

ID = "PRB06"
TITLE = "Discrete random variables and expected value"
FOOTER = "Probability"

SCENES = []
SCENES.append(dict(padtop=120, beats=[
    "Quick one. A random variable X takes the values nought, one and two, with probabilities nought point five, nought point three and nought point two. Find the expected value of X.",
    "Lots of students add the values and divide by three. They get one. It looks right. But the values aren't equally likely, so the average ignores the probabilities.",
    "The fix is to weight each value by its probability, and then we'll handle valid distributions and frequency tables."],
  label="The hook", layout="center", els=[
  (0, "up",  '<div class="mono">Exam trap · averaging the values</div>', None, ""),
  (0, "up",  table([["x", "0", "1", "2"], ["P(X = x)", "0.5", "0.3", "0.2"]]), "nought point five", ""),
  (1, "pen", '<div class="pen mr big2">' + strike('(0 + 1 + 2) ÷ 3 = 1') + '</div>', "divide by three", ""),
  (1, "stamp", '<div class="tag">Not equally likely.</div>', "aren't equally likely", ""),
  (2, "up",  '<div class="big gap">' + hl('Weight') + ' by probability</div>', "weight each value", ""),]))

SCENES.append(dict(padtop=100, beats=[
    "A discrete random variable takes separate values, each with a probability. Together they make a probability distribution.",
    "Every probability is between nought and one, and all the probabilities add up to exactly one.",
    "The expected value is the long run average. Multiply each value by its probability, and add them up."],
  label="The idea", els=[
  (0, "up",  '<div class="mono">Probability distribution</div>', None, ""),
  (0, "pen", '<div class="wl">' + num(1) + '<span class="pen">values x, each with P(X = x)</span></div>', "separate values", ""),
  (1, "pen", '<div class="wl">' + num(2) + '<span class="pen">0 ≤ P ≤ 1 and ' + hl('ΣP = 1') + '</span></div>', "add up to exactly one", ""),
  (2, "pen", '<div class="wl">' + num(3) + '<span class="pen">E(X) = Σ x · P(X = x)</span></div>', "Multiply each value", ""),]))

SCENES.append(dict(padtop=100, beats=[
    "Here is the method for expected value.",
    "Step one. Check the probabilities add to one. If one is unknown, use that to find it.",
    "Step two. Multiply each value by its probability.",
    "Step three. Add the products. That total is E of X."],
  label="The rules", layout="center", els=[
  (0, "up",  '<div class="mono">Expected value</div>', None, ""),
  (1, "pen", '<div class="wl">' + num(1) + '<span class="pen">ΣP = 1: solve for any unknown</span></div>', "add to one", ""),
  (2, "pen", '<div class="wl">' + num(2) + '<span class="pen">each x × its probability</span></div>', "Multiply each value", ""),
  (3, "pen", '<div class="wl">' + num(3) + '<span class="pen">' + hl('E(X) = Σ x · P') + '</span></div>', "Add the products", ""),]))

SCENES.append(dict(padtop=60, beats=[
    "Example one. P of X equals x is k times x plus one, for x equals nought, one, two and three. Find k, and then the probability that X is at least two.",
    "The probabilities are k, two k, three k and four k. They add to ten k.",
    "So ten k equals one, and k is nought point one.",
    "At least two means two or three. That's nought point three plus nought point four.",
    "The probability is nought point seven."],
  label="Example 1", els=[
  (0, "up",  '<div class="mono">Example 1 · find k</div>', None, ""),
  (0, "pen", '<div class="pen huge">P(X = x) = k(x + 1)</div>', "k times x plus one", ""),
  (1, "pen", '<div class="wl">' + num(1) + '<span class="pen">k + 2k + 3k + 4k = 10k</span></div>', "ten k", ""),
  (2, "pen", '<div class="wl">' + num(2) + '<span class="pen">10k = 1, so k = 0.1</span></div>', "nought point one", ""),
  (3, "pen", '<div class="wl">' + num(3) + '<span class="pen">P(X ≥ 2) = 0.3 + 0.4</span></div>', "two or three", ""),
  (4, "up",  '<div class="res">' + TICK + '<span class="sm"><b>k = 0.1 · P = 0.7</b></span></div>', "nought point seven", ""),]))

SCENES.append(dict(padtop=60, beats=[
    "Example two. X takes the values one, two, three and four, with probabilities nought point one, nought point three, nought point four and nought point two. Find E of X.",
    "First check the sum. Nought point one plus nought point three plus nought point four plus nought point two is one. It's valid.",
    "The products are nought point one, nought point six, one point two and nought point eight.",
    "Add them. E of X is two point seven."],
  label="Example 2", els=[
  (0, "up",  '<div class="mono">Example 2 · expected value</div>', None, ""),
  (0, "up",  table([["x", "1", "2", "3", "4"], ["P", "0.1", "0.3", "0.4", "0.2"]]), "nought point one", ""),
  (1, "pen", '<div class="wl">' + num(1) + '<span class="pen">0.1 + 0.3 + 0.4 + 0.2 = 1 ✓</span></div>', "It's valid", ""),
  (2, "pen", '<div class="wl">' + num(2) + '<span class="pen">0.1, 0.6, 1.2, 0.8</span></div>', "one point two", ""),
  (3, "up",  '<div class="res">' + TICK + '<span class="sm"><b>E(X) = 2.7</b></span></div>', "two point seven", ""),]))

SCENES.append(dict(padtop=60, beats=[
    "Example three. A survey of fifty households counts the cars. Nought cars, twelve households. One car, twenty. Two cars, twelve. Three cars, six. Treat these as probabilities and find the expected number of cars.",
    "Use relative frequencies. Divide each count by fifty. That gives nought point two four, nought point four, nought point two four and nought point one two.",
    "The products are zero, nought point four, nought point four eight and nought point three six.",
    "Add them. The expected number of cars is one point two four."],
  label="Example 3", els=[
  (0, "up",  '<div class="mono">Example 3 · from frequencies</div>', None, ""),
  (0, "up",  table([["cars", "0", "1", "2", "3"], ["households", "12", "20", "12", "6"]]), "fifty households", ""),
  (1, "pen", '<div class="wl">' + num(1) + '<span class="pen">P = 0.24, 0.4, 0.24, 0.12</span></div>', "relative frequencies", ""),
  (2, "pen", '<div class="wl">' + num(2) + '<span class="pen">0, 0.4, 0.48, 0.36</span></div>', "The products", ""),
  (3, "up",  '<div class="res">' + TICK + '<span class="sm"><b>E(X) = 1.24 cars</b></span></div>', "one point two four", ""),]))

SCENES.append(dict(padtop=100, padtop_v=0, beats=[
    "Now back to the opening question. X is nought, one or two, with probabilities nought point five, nought point three and nought point two.",
    "Multiply each value by its probability. Nought times nought point five is zero. One times nought point three is nought point three. Two times nought point two is nought point four.",
    "Add them. The expected value is nought point seven. It isn't one."],
  label="Back to the hook", layout="center", els=[
  (0, "up",  table([["x", "0", "1", "2"], ["P(X = x)", "0.5", "0.3", "0.2"]]), "nought point five", ""),
  (1, "pen", '<div class="wl">' + num(1) + '<span class="pen">0 + 0.3 + 0.4</span></div>', "Multiply each value", ""),
  (2, "up",  '<div class="res">' + TICK + '<span class="sm"><b>E(X) = 0.7, not 1</b></span></div>', "nought point seven", ""),]))

SCENES.append(dict(padtop=120, beats=[
    "Now, the mistakes that cost marks.",
    "Mistake one. Averaging the values without the probabilities. Always weight each value.",
    "Mistake two. Forgetting to check the probabilities add to one. Nought point two, nought point three and nought point four add to nought point nine, so that isn't a valid distribution.",
    "Add them up before you do anything else."],
  label="Mistakes that cost marks", layout="mistakes", els=[
  (0, "up",  '<div class="mid mr">Mistakes that cost marks</div>', None, ""),
  (1, "up",  '<div class="mono gap">Mistake 1 · no weights</div>', None, ""),
  (1, "pen", '<div class="mrow"><div class="wrong">' + CROSS + '<span class="pen">' + strike('(0 + 1 + 2) ÷ 3') + '</span></div></div>', "without the probabilities", ""),
  (1, "pen", '<div class="mrow"><div class="right">' + TICK + '<span class="pen">Σ x · P(X = x)</span></div></div>', "weight each value", ""),
  (2, "up",  '<div class="mono gap">Mistake 2 · ΣP ≠ 1</div>', None, ""),
  (2, "pen", '<div class="mrow"><div class="wrong">' + CROSS + '<span class="pen">' + strike('0.2 + 0.3 + 0.4 = 0.9') + '</span></div></div>', "nought point nine", ""),
  (2, "pen", '<div class="mrow"><div class="right">' + TICK + '<span class="pen">ΣP must equal 1</span></div></div>', "isn't a valid distribution", ""),]))

SCENES.append(dict(padtop=0, beats=[
    "To finish, an exam style question. In a game, you win minus two dollars with probability nought point five, one dollar with probability nought point three, and five dollars with probability k. Find k, and the expected gain.",
    "Pause the video and have a go first.",
    "Welcome back. The probabilities add to one, so nought point five plus nought point three plus k equals one.",
    "That gives k equals nought point two.",
    "Now multiply. Minus two times nought point five is minus one.",
    "One times nought point three is nought point three, and five times nought point two is one.",
    "Add them. Minus one plus nought point three plus one is nought point three. The expected gain is thirty cents."],
  label="Exam-style question", pause=1, els=[
  (0, "up",  '<div class="qbox"><span class="tag small">Exam-style</span><span class="qtext">Gains −2, 1, 5: P = 0.5, 0.3, k. Find k, E(X).</span></div>', None, ""),
  (2, "pen", '<div class="wl s">' + num(1) + '<span class="pen">0.5 + 0.3 + k = 1</span></div>', "add to one", ""),
  (3, "pen", '<div class="wl s">' + num(2) + '<span class="pen">k = 0.2</span></div>', "k equals nought point two", ""),
  (4, "pen", '<div class="wl s">' + num(3) + '<span class="pen">−2(0.5) = −1</span></div>', "minus one", ""),
  (5, "pen", '<div class="wl s">' + num(4) + '<span class="pen">0.3 and 5(0.2) = 1</span></div>', "five times nought point two", ""),
  (6, "pen", '<div class="wl s">' + num(5) + '<span class="pen ans">' + hl('E(X) = 0.3') + '</span></div>', "thirty cents", ""),]))

SCENES.append(dict(padtop=150, beats=[
    "So, discrete random variables. A distribution lists values with probabilities that add to one.",
    "The expected value is each value times its probability, added up. It's a weighted average, not a plain one.",
    "Check the probabilities add to one first, and with a table of counts, divide by the total.",
    "Next in the playlist is variance and standard deviation.",
    "And if you want more practice questions like these, the Show Your Working study guide for your course is linked below. See you in the next one."],
  label="Summary", layout="center", els=[
  (0, "up",  '<div class="big">' + hl('weight') + ' by probability</div>', None, ""),
  (0, "up",  '<div class="srow"><span class="eq">ΣP</span><span class="sm">always equals one</span></div>', "add to one", ""),
  (1, "up",  '<div class="srow"><span class="eq pn">E(X)</span><span class="sm">sum of x times P</span></div>', "each value times its probability", ""),
  (2, "up",  '<div class="srow"><span class="eq mr">counts</span><span class="sm">divide by the total</span></div>', "divide by the total", ""),
  (3, "stamp", '<div class="tag gap">Next up: Variance and standard deviation →</div>', None, ""),]))

YT = dict(
    title="Expected Value of a Discrete Random Variable (E(X))",
    hook="How to find the expected value of a discrete random variable: checking a probability distribution adds to one, finding k, multiplying each value by its probability, and using relative frequencies from a table. Worked examples with a distribution table, finding k, a survey of cars, an exam-style game with an unknown probability, plus the exam trap of averaging values without weights.",
    chapters=["The expected value trap", "What a distribution is", "The three step method",
              "Example 1: find k", "Example 2: expected value", "Example 3: from frequencies",
              "Back to the hook: E(X) = 0.7", "Common mistakes that cost marks", "Exam-style game", "Summary"],
    covered=["Probability distributions and the sum to one",
             "Finding an unknown probability k",
             "Expected value E(X) as a weighted average",
             "Using relative frequencies as probabilities",
             "Expected gain in a game",
             "Why a plain average is wrong"],
    assumes="basic probability and fractions",
    problems=[(0, "Find E(X) for x = 0, 1, 2 with P = 0.5, 0.3, 0.2."),
              (3, "P(X = x) = k(x + 1) for x = 0 to 3. Find k and P(X at least 2)."),
              (4, "Find E(X) for x = 1, 2, 3, 4 with P = 0.1, 0.3, 0.4, 0.2."),
              (5, "Find the expected number of cars from a frequency table of 50 households."),
              (8, "Gains -2, 1, 5 with P = 0.5, 0.3, k. Find k and the expected gain.")],
    tags=["expected value", "discrete random variable", "probability distribution", "E(X)", "expected value of a game",
          "find k probability distribution", "relative frequency expected value", "probability maths methods", "maths methods statistics"],
    hashtags=["maths", "probability", "statistics"],
)
THUMB = dict(title_a="EXPECTED", title_b="VALUE", pen="x = 0, 1, 2 with P = 0.5, 0.3, 0.2",
             head="<span class=\"hlwrap\">WEIGHT<b></b></span> IT",
             stamp_big="0.7", stamp_small="not 1")
SHORTS = [dict(title="Expected value of X: it isn't 1", scenes=[0, 6],
               caption_hook="Add the values, divide by three. One. Wrong.")]
