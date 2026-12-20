"""The binomial distribution (PRB09)."""
from lib import TICK, CROSS, hl, strike, frac, num, table

ID = "PRB09"
TITLE = "The binomial distribution"
FOOTER = "Probability"

SCENES = []
SCENES.append(dict(padtop=120, beats=[
    "Quick one. X is binomial, with four trials and probability one half. Find the probability that X equals two.",
    "Lots of students multiply nought point five squared by nought point five squared. They get nought point nought six two five. It looks right. But that's only one way of getting two successes, and there are six.",
    "The fix is the binomial formula with the combination in front, and then we'll handle means, variances and at least one."],
  label="The hook", layout="center", els=[
  (0, "up",  '<div class="mono">Exam trap · missing the combination</div>', None, ""),
  (0, "pen", '<div class="pen huge">X ~ B(4, 0.5). P(X = 2) = ?</div>', "binomial", ""),
  (1, "pen", '<div class="pen mr big2">' + strike('0.5² × 0.5² = 0.0625') + '</div>', "nought point nought six two five", ""),
  (1, "stamp", '<div class="tag">Six ways, not one.</div>', "there are six", ""),
  (2, "up",  '<div class="big gap">' + hl('ⁿCₖ') + ' pᵏ (1 − p)ⁿ⁻ᵏ</div>', "combination in front", ""),]))

SCENES.append(dict(padtop=100, beats=[
    "A binomial random variable counts the successes in n independent trials, each with the same probability p.",
    "We write X is binomial n, p. The trials must be independent, with a fixed number n, and two outcomes each time.",
    "It's n Bernoulli trials added together, which is why Bernoulli came first."],
  label="The idea", els=[
  (0, "up",  '<div class="mono">Counting successes</div>', None, ""),
  (0, "pen", '<div class="wl">' + num(1) + '<span class="pen">n trials, same p each time</span></div>', "independent trials", ""),
  (1, "pen", '<div class="wl">' + num(2) + '<span class="pen">' + hl('X ~ B(n, p)') + ', fixed n</span></div>', "binomial n, p", ""),
  (2, "pen", '<div class="wl">' + num(3) + '<span class="pen">n Bernoulli trials added</span></div>', "Bernoulli trials added together", ""),]))

SCENES.append(dict(padtop=100, beats=[
    "Here are the rules for the binomial distribution.",
    "The probability of exactly k successes is n choose k, times p to the k, times one minus p to the n minus k.",
    "The mean is n times p.",
    "The variance is n times p times one minus p."],
  label="The rules", layout="center", els=[
  (0, "up",  '<div class="mono">X ~ B(n, p)</div>', None, ""),
  (1, "pen", '<div class="wl">' + num(1) + '<span class="pen">' + hl('P(X = k) = ⁿCₖ pᵏ qⁿ⁻ᵏ') + '</span></div>', "n choose k", ""),
  (2, "pen", '<div class="wl">' + num(2) + '<span class="pen">E(X) = np</span></div>', "n times p", ""),
  (3, "pen", '<div class="wl">' + num(3) + '<span class="pen">Var(X) = np(1 − p)</span></div>', "n times p times one minus p", ""),]))

SCENES.append(dict(padtop=60, beats=[
    "Example one. X is binomial, with five trials and probability nought point three. Find the probability that X equals two.",
    "Five choose two is ten.",
    "Nought point three squared is nought point oh nine, and nought point seven cubed is nought point three four three.",
    "Multiply. Ten times nought point oh nine times nought point three four three is nought point three oh eight seven."],
  label="Example 1", els=[
  (0, "up",  '<div class="mono">Example 1 · exactly k</div>', None, ""),
  (0, "pen", '<div class="pen huge">X ~ B(5, 0.3), P(X = 2)</div>', "five trials", ""),
  (1, "pen", '<div class="wl">' + num(1) + '<span class="pen">⁵C₂ = 10</span></div>', "ten", ""),
  (2, "pen", '<div class="wl">' + num(2) + '<span class="pen">0.3² = 0.09, 0.7³ = 0.343</span></div>', "nought point three four three", ""),
  (3, "up",  '<div class="res">' + TICK + '<span class="sm"><b>10 × 0.09 × 0.343 = 0.3087</b></span></div>', "nought point three oh eight seven", ""),]))

SCENES.append(dict(padtop=60, beats=[
    "Example two. X is binomial, with ten trials and probability nought point two. Find the mean, the variance and the standard deviation.",
    "The mean is n times p. Ten times nought point two is two.",
    "The variance is ten times nought point two times nought point eight, which is one point six.",
    "The standard deviation is the square root of one point six, which is about one point two six."],
  label="Example 2", els=[
  (0, "up",  '<div class="mono">Example 2 · mean and variance</div>', None, ""),
  (0, "pen", '<div class="pen huge">X ~ B(10, 0.2)</div>', "ten trials", ""),
  (1, "pen", '<div class="wl">' + num(1) + '<span class="pen">E(X) = 10 × 0.2 = 2</span></div>', "is two", ""),
  (2, "pen", '<div class="wl">' + num(2) + '<span class="pen">Var = 10 × 0.2 × 0.8 = 1.6</span></div>', "one point six", ""),
  (3, "up",  '<div class="res">' + TICK + '<span class="sm"><b>SD = √1.6 ≈ 1.26</b></span></div>', "one point two six", ""),]))

SCENES.append(dict(padtop=60, beats=[
    "Example three. A fair die is rolled three times. Find the probability of at least one six.",
    "Let X count the sixes. X is binomial, with three trials and probability one sixth.",
    "At least one is the complement of none. So it's one minus the probability of no sixes.",
    "No sixes is five sixths cubed, which is one twenty five over two sixteen.",
    "So the answer is one minus that, which is ninety one over two sixteen, about nought point four two one."],
  label="Example 3", els=[
  (0, "up",  '<div class="mono">Example 3 · at least one</div>', None, ""),
  (0, "pen", '<div class="pen huge">3 rolls, P(at least one six)</div>', "at least one six", ""),
  (1, "pen", '<div class="wl">' + num(1) + '<span class="pen">X ~ B(3, 1/6)</span></div>', "one sixth", ""),
  (2, "pen", '<div class="wl">' + num(2) + '<span class="pen">P(X ≥ 1) = 1 − P(X = 0)</span></div>', "complement of none", ""),
  (3, "pen", '<div class="wl">' + num(3) + '<span class="pen">P(X = 0) = (5/6)³ = 125/216</span></div>', "five sixths cubed", ""),
  (4, "up",  '<div class="res">' + TICK + '<span class="sm"><b>91/216 ≈ 0.421</b></span></div>', "ninety one over two sixteen", ""),]))

SCENES.append(dict(padtop=100, padtop_v=0, beats=[
    "Now back to the opening question. X is binomial, with four trials and probability one half.",
    "Four choose two is six. Then nought point five to the four is nought point nought six two five.",
    "Multiply. Six times nought point nought six two five is nought point three seven five. It isn't nought point nought six two five."],
  label="Back to the hook", layout="center", els=[
  (0, "pen", '<div class="pen huge">X ~ B(4, 0.5)</div>', "four trials", ""),
  (1, "pen", '<div class="wl">' + num(1) + '<span class="pen">⁴C₂ = 6, 0.5⁴ = 0.0625</span></div>', "Four choose two is six", ""),
  (2, "up",  '<div class="res">' + TICK + '<span class="sm"><b>6 × 0.0625 = 0.375</b></span></div>', "nought point three seven five", ""),]))

SCENES.append(dict(padtop=120, beats=[
    "Now, the mistakes that cost marks.",
    "Mistake one. Forgetting the combination. The probabilities multiply, but you must count the number of ways.",
    "Mistake two. Using p for the failures as well. The failures use one minus p, raised to the n minus k.",
    "Check that k and n minus k add up to n."],
  label="Mistakes that cost marks", layout="mistakes", els=[
  (0, "up",  '<div class="mid mr">Mistakes that cost marks</div>', None, ""),
  (1, "up",  '<div class="mono gap">Mistake 1 · no ⁿCₖ</div>', None, ""),
  (1, "pen", '<div class="mrow"><div class="wrong">' + CROSS + '<span class="pen">' + strike('P = pᵏ (1 − p)ⁿ⁻ᵏ') + '</span></div></div>', "Forgetting the combination", ""),
  (1, "pen", '<div class="mrow"><div class="right">' + TICK + '<span class="pen">P = ⁿCₖ pᵏ (1 − p)ⁿ⁻ᵏ</span></div></div>', "count the number of ways", ""),
  (2, "up",  '<div class="mono gap">Mistake 2 · failures</div>', None, ""),
  (2, "pen", '<div class="mrow"><div class="wrong">' + CROSS + '<span class="pen">' + strike('pᵏ · pⁿ⁻ᵏ') + '</span></div></div>', "Using p for the failures", ""),
  (2, "pen", '<div class="mrow"><div class="right">' + TICK + '<span class="pen">pᵏ (1 − p)ⁿ⁻ᵏ</span></div></div>', "one minus p", ""),]))

SCENES.append(dict(padtop=0, beats=[
    "To finish, an exam style question. X is binomial, with eight trials and probability a quarter. Find the probability that X equals three. Then find the mean and the variance.",
    "Pause the video and have a go first.",
    "Welcome back. Eight choose three is fifty six.",
    "A quarter cubed is one over sixty four, and three quarters to the five is two forty three over one thousand and twenty four.",
    "Multiply. The probability is about nought point two oh eight.",
    "The mean is eight times a quarter, which is two.",
    "The variance is eight times a quarter times three quarters, which is one point five."],
  label="Exam-style question", pause=1, els=[
  (0, "up",  '<div class="qbox"><span class="tag small">Exam-style</span><span class="qtext">X ~ B(8, 1/4). P(X = 3), E(X), Var(X).</span></div>', None, ""),
  (2, "pen", '<div class="wl s">' + num(1) + '<span class="pen">⁸C₃ = 56</span></div>', "fifty six", ""),
  (3, "pen", '<div class="wl s">' + num(2) + '<span class="pen">(1/4)³ (3/4)⁵</span></div>', "A quarter cubed", ""),
  (4, "pen", '<div class="wl s">' + num(3) + '<span class="pen">P ≈ 0.208</span></div>', "nought point two oh eight", ""),
  (5, "pen", '<div class="wl s">' + num(4) + '<span class="pen">E(X) = 8 × ¼ = 2</span></div>', "which is two", ""),
  (6, "pen", '<div class="wl s">' + num(5) + '<span class="pen ans">' + hl('Var = 8 × ¼ × ¾ = 1.5') + '</span></div>', "one point five", ""),]))

SCENES.append(dict(padtop=150, beats=[
    "So, the binomial distribution. Count the successes in n independent trials, each with probability p.",
    "The probability of k successes is n choose k, times p to the k, times one minus p to the n minus k.",
    "The mean is n p, and the variance is n p times one minus p.",
    "Next in the playlist is binomial mean, variance and how many trials problems.",
    "And if you want more practice questions like these, the Show Your Working study guide for your course is linked below. See you in the next one."],
  label="Summary", layout="center", els=[
  (0, "up",  '<div class="big">' + hl('B(n, p)') + '</div>', None, ""),
  (0, "up",  '<div class="srow"><span class="eq">ⁿCₖ</span><span class="sm">ways to place k successes</span></div>', "successes in n independent trials", ""),
  (1, "up",  '<div class="srow"><span class="eq pn">pᵏ</span><span class="sm">times (1 − p)ⁿ⁻ᵏ</span></div>', "p to the k", ""),
  (2, "up",  '<div class="srow"><span class="eq mr">np</span><span class="sm">mean, var np(1 − p)</span></div>', "The mean is n p", ""),
  (3, "stamp", '<div class="tag gap">Next up: Binomial mean, variance and trials →</div>', None, ""),]))

YT = dict(
    title="The Binomial Distribution: Formula, Mean and Variance",
    hook="The binomial distribution explained: the formula P(X = k) = nCk p^k (1 - p)^(n - k), the mean np and the variance np(1 - p). Worked examples with exactly k successes, mean and variance, at least one using the complement, an exam-style question, plus the exam trap of forgetting the combination.",
    chapters=["The combination trap", "What makes a binomial", "The three rules",
              "Example 1: exactly k", "Example 2: mean and variance", "Example 3: at least one",
              "Back to the hook: B(4, 0.5)", "Common mistakes that cost marks", "Exam-style question", "Summary"],
    covered=["Conditions for a binomial: fixed n, independent, same p",
             "P(X = k) = nCk p^k (1 - p)^(n - k)",
             "E(X) = np",
             "Var(X) = np(1 - p)",
             "At least one using the complement",
             "Why the combination is needed"],
    assumes="the Bernoulli distribution",
    problems=[(0, "X ~ B(4, 0.5). Find P(X = 2)."),
              (3, "X ~ B(5, 0.3). Find P(X = 2)."),
              (4, "X ~ B(10, 0.2). Find the mean, variance and SD."),
              (5, "A fair die is rolled 3 times. Find P(at least one six)."),
              (8, "X ~ B(8, 1/4). Find P(X = 3), E(X) and Var(X).")],
    tags=["binomial distribution", "binomial probability", "binomial formula nCk", "binomial mean variance np", "at least one binomial",
          "discrete random variable", "probability maths methods", "maths methods statistics", "bernoulli trials"],
    hashtags=["maths", "probability", "statistics"],
)
THUMB = dict(title_a="BINOMIAL", title_b="B(n, p)", pen="P(X = 2) is not 0.0625",
             head="<span class=\"hlwrap\">COUNT<b></b></span> THE WAYS",
             stamp_big="0.375", stamp_small="not 0.0625")
SHORTS = [dict(title="Binomial P(X = 2) with n = 4: it isn't 0.0625", scenes=[0, 6],
               caption_hook="0.5 squared times 0.5 squared? Missing something.")]
