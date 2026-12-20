"""The Bernoulli distribution (PRB08)."""
from lib import TICK, CROSS, hl, strike, frac, num, table

ID = "PRB08"
TITLE = "The Bernoulli distribution"
FOOTER = "Probability"

SCENES = []
SCENES.append(dict(padtop=120, beats=[
    "Quick one. A biased coin lands heads with probability nought point three. X is one for heads and nought for tails. Find the variance of X.",
    "Lots of students say it's nought point three, because the mean is nought point three. It looks right. But the variance needs the probability of tails as well.",
    "The fix is the rule variance equals p times one minus p, and then we'll handle the Bernoulli distribution properly."],
  label="The hook", layout="center", els=[
  (0, "up",  '<div class="mono">Exam trap · Bernoulli variance</div>', None, ""),
  (0, "pen", '<div class="pen huge">P(heads) = 0.3. Var(X) = ?</div>', "nought point three", ""),
  (1, "pen", '<div class="pen mr big2">' + strike('Var = 0.3') + '</div>', "it's nought point three", ""),
  (1, "stamp", '<div class="tag">Tails counts too.</div>', "probability of tails", ""),
  (2, "up",  '<div class="big gap">Var = ' + hl('p(1 − p)') + '</div>', "p times one minus p", ""),]))

SCENES.append(dict(padtop=100, beats=[
    "A Bernoulli trial has just two outcomes. Success, with probability p, and failure, with probability one minus p.",
    "We code success as one and failure as nought. So X is one with probability p, and nought with probability one minus p.",
    "That's the Bernoulli distribution. It's the building block for the binomial distribution that comes next."],
  label="The idea", els=[
  (0, "up",  '<div class="mono">One trial, two outcomes</div>', None, ""),
  (0, "pen", '<div class="wl">' + num(1) + '<span class="pen">success p, failure 1 − p</span></div>', "two outcomes", ""),
  (1, "pen", '<div class="wl">' + num(2) + '<span class="pen">' + hl('P(X = 1) = p') + ', P(X = 0) = 1 − p</span></div>', "success as one", ""),
  (2, "pen", '<div class="wl">' + num(3) + '<span class="pen">building block of the binomial</span></div>', "building block", ""),]))

SCENES.append(dict(padtop=100, beats=[
    "Here are the rules for the Bernoulli distribution.",
    "The expected value is p. Nought times one minus p, plus one times p, is just p.",
    "For E of X squared, the values are nought and one, so squaring changes nothing. E of X squared is also p.",
    "So the variance is p minus p squared, which factorises to p times one minus p."],
  label="The rules", layout="center", els=[
  (0, "up",  '<div class="mono">Bernoulli(p)</div>', None, ""),
  (1, "pen", '<div class="wl">' + num(1) + '<span class="pen">E(X) = 0(1 − p) + 1(p) = p</span></div>', "just p", ""),
  (2, "pen", '<div class="wl">' + num(2) + '<span class="pen">E(X²) = p too</span></div>', "also p", ""),
  (3, "pen", '<div class="wl">' + num(3) + '<span class="pen">' + hl('Var = p − p² = p(1 − p)') + '</span></div>', "factorises", ""),]))

SCENES.append(dict(padtop=60, beats=[
    "Example one. A basketball player makes a free throw with probability nought point eight. X is one for a make, nought for a miss. Find the mean, variance and standard deviation.",
    "The mean is p, so it's nought point eight.",
    "The variance is nought point eight times nought point two, which is nought point one six.",
    "The standard deviation is the square root of nought point one six, which is nought point four."],
  label="Example 1", els=[
  (0, "up",  '<div class="mono">Example 1 · free throw</div>', None, ""),
  (0, "up",  table([["x", "0", "1"], ["P", "0.2", "0.8"]]), "nought point eight", ""),
  (1, "pen", '<div class="wl">' + num(1) + '<span class="pen">E(X) = p = 0.8</span></div>', "The mean is p", ""),
  (2, "pen", '<div class="wl">' + num(2) + '<span class="pen">Var = 0.8 × 0.2 = 0.16</span></div>', "nought point one six", ""),
  (3, "up",  '<div class="res">' + TICK + '<span class="sm"><b>SD = √0.16 = 0.4</b></span></div>', "which is nought point four", ""),]))

SCENES.append(dict(padtop=60, beats=[
    "Example two. A fair die is rolled once. X is one if it shows a six, and nought otherwise. Find E of X and the variance.",
    "Success is rolling a six, so p is one sixth.",
    "The mean is one sixth.",
    "The variance is one sixth times five sixths, which is five over thirty six."],
  label="Example 2", els=[
  (0, "up",  '<div class="mono">Example 2 · rolling a six</div>', None, ""),
  (0, "pen", '<div class="pen huge">X = 1 if a six, else 0</div>', "shows a six", ""),
  (1, "pen", '<div class="wl">' + num(1) + '<span class="pen">p = 1/6</span></div>', "one sixth", ""),
  (2, "pen", '<div class="wl">' + num(2) + '<span class="pen">E(X) = 1/6</span></div>', "The mean", ""),
  (3, "up",  '<div class="res">' + TICK + '<span class="sm"><b>Var = 1/6 × 5/6 = 5/36</b></span></div>', "five over thirty six", ""),]))

SCENES.append(dict(padtop=60, beats=[
    "Example three. X is a Bernoulli variable with variance nought point two four. Find the possible values of p.",
    "Set p times one minus p equal to nought point two four.",
    "Expand and rearrange. p squared minus p, plus nought point two four, equals nought.",
    "That factorises as p minus nought point four, times p minus nought point six.",
    "So p is nought point four or nought point six. Both work, because the variance is symmetric."],
  label="Example 3", els=[
  (0, "up",  '<div class="mono">Example 3 · find p</div>', None, ""),
  (0, "pen", '<div class="pen huge">Var(X) = 0.24</div>', "nought point two four", ""),
  (1, "pen", '<div class="wl">' + num(1) + '<span class="pen">p(1 − p) = 0.24</span></div>', "Set p times", ""),
  (2, "pen", '<div class="wl">' + num(2) + '<span class="pen">p² − p + 0.24 = 0</span></div>', "Expand and rearrange", ""),
  (3, "pen", '<div class="wl">' + num(3) + '<span class="pen">(p − 0.4)(p − 0.6) = 0</span></div>', "factorises", ""),
  (4, "up",  '<div class="res">' + TICK + '<span class="sm"><b>p = 0.4 or 0.6</b></span></div>', "nought point four or nought point six", ""),]))

SCENES.append(dict(padtop=100, padtop_v=0, beats=[
    "Now back to the opening question. The coin lands heads with probability nought point three.",
    "The mean is nought point three. But the variance is nought point three times nought point seven.",
    "That's nought point two one. It isn't nought point three."],
  label="Back to the hook", layout="center", els=[
  (0, "pen", '<div class="pen huge">p = 0.3</div>', "nought point three", ""),
  (1, "pen", '<div class="wl">' + num(1) + '<span class="pen">Var = 0.3 × 0.7</span></div>', "nought point seven", ""),
  (2, "up",  '<div class="res">' + TICK + '<span class="sm"><b>Var = 0.21, not 0.3</b></span></div>', "nought point two one", ""),]))

SCENES.append(dict(padtop=120, beats=[
    "Now, the mistakes that cost marks.",
    "Mistake one. Saying the variance is p. The mean is p, but the variance is p times one minus p.",
    "Mistake two. Writing the probability of failure as p. It's one minus p.",
    "Always write the table first, with both outcomes."],
  label="Mistakes that cost marks", layout="mistakes", els=[
  (0, "up",  '<div class="mid mr">Mistakes that cost marks</div>', None, ""),
  (1, "up",  '<div class="mono gap">Mistake 1 · variance</div>', None, ""),
  (1, "pen", '<div class="mrow"><div class="wrong">' + CROSS + '<span class="pen">' + strike('Var = p') + '</span></div></div>', "Saying the variance is p", ""),
  (1, "pen", '<div class="mrow"><div class="right">' + TICK + '<span class="pen">Var = p(1 − p)</span></div></div>', "p times one minus p", ""),
  (2, "up",  '<div class="mono gap">Mistake 2 · failure</div>', None, ""),
  (2, "pen", '<div class="mrow"><div class="wrong">' + CROSS + '<span class="pen">' + strike('P(X = 0) = p') + '</span></div></div>', "failure as p", ""),
  (2, "pen", '<div class="mrow"><div class="right">' + TICK + '<span class="pen">P(X = 0) = 1 − p</span></div></div>', "It's one minus p", ""),]))

SCENES.append(dict(padtop=0, beats=[
    "To finish, an exam style question. A part from a factory is defective with probability nought point one. X is one if it's defective, and nought otherwise. Find E of X and the standard deviation. Then Y is five X, the cost in dollars. Find E of Y and the standard deviation of Y.",
    "Pause the video and have a go first.",
    "Welcome back. X is Bernoulli with p equal to nought point one, so E of X is nought point one.",
    "The variance is nought point one times nought point nine, which is nought point zero nine.",
    "The standard deviation of X is nought point three.",
    "For Y, the mean is five times nought point one, which is nought point five.",
    "The standard deviation is five times nought point three, which is one point five dollars."],
  label="Exam-style question", pause=1, els=[
  (0, "up",  '<div class="qbox"><span class="tag small">Exam-style</span><span class="qtext">P(defective) = 0.1, X = 1 if defective. E(X), SD(X), then Y = 5X.</span></div>', None, ""),
  (2, "pen", '<div class="wl s">' + num(1) + '<span class="pen">E(X) = p = 0.1</span></div>', "nought point one", ""),
  (3, "pen", '<div class="wl s">' + num(2) + '<span class="pen">Var = 0.1 × 0.9 = 0.09</span></div>', "nought point zero nine", ""),
  (4, "pen", '<div class="wl s">' + num(3) + '<span class="pen">SD(X) = 0.3</span></div>', "nought point three", ""),
  (5, "pen", '<div class="wl s">' + num(4) + '<span class="pen">E(Y) = 5 × 0.1 = 0.5</span></div>', "nought point five", ""),
  (6, "pen", '<div class="wl s">' + num(5) + '<span class="pen ans">' + hl('SD(Y) = 5 × 0.3 = 1.5') + '</span></div>', "one point five dollars", ""),]))

SCENES.append(dict(padtop=150, beats=[
    "So, the Bernoulli distribution. One trial, success with probability p, coded as one.",
    "The mean is p, and the variance is p times one minus p.",
    "Failure has probability one minus p, never p.",
    "Next in the playlist is the binomial distribution.",
    "And if you want more practice questions like these, the Show Your Working study guide for your course is linked below. See you in the next one."],
  label="Summary", layout="center", els=[
  (0, "up",  '<div class="big">' + hl('Bernoulli(p)') + '</div>', None, ""),
  (0, "up",  '<div class="srow"><span class="eq">1 trial</span><span class="sm">success or failure</span></div>', "success with probability p", ""),
  (1, "up",  '<div class="srow"><span class="eq pn">E = p</span><span class="sm">Var = p(1 − p)</span></div>', "The mean is p", ""),
  (2, "up",  '<div class="srow"><span class="eq mr">fail</span><span class="sm">is 1 − p, never p</span></div>', "never p", ""),
  (3, "stamp", '<div class="tag gap">Next up: The binomial distribution →</div>', None, ""),]))

YT = dict(
    title="The Bernoulli Distribution: Mean and Variance",
    hook="The Bernoulli distribution explained: a single trial with success probability p, its mean p, and its variance p(1 - p). Worked examples with a free throw, a die, finding p from the variance, an exam-style defective part question with a linear change, plus the exam trap of saying the variance is p.",
    chapters=["The variance trap", "What a Bernoulli trial is", "Mean and variance rules",
              "Example 1: free throw", "Example 2: rolling a six", "Example 3: find p from the variance",
              "Back to the hook: p = 0.3", "Common mistakes that cost marks", "Exam-style question", "Summary"],
    covered=["Bernoulli trial and the 0 or 1 coding",
             "E(X) = p",
             "Var(X) = p(1 - p)",
             "Finding p from a given variance",
             "Why the failure probability is 1 - p",
             "Linear change of a Bernoulli variable"],
    assumes="variance and standard deviation of a random variable",
    problems=[(0, "P(heads) = 0.3. X = 1 for heads. Find Var(X)."),
              (3, "A free throw is made with probability 0.8. Find the mean, variance and SD."),
              (4, "X = 1 if a fair die shows a six. Find E(X) and Var(X)."),
              (5, "X is Bernoulli with variance 0.24. Find the possible values of p."),
              (8, "P(defective) = 0.1, X = 1 if defective. Find E(X), SD(X), then E(Y) and SD(Y) for Y = 5X.")],
    tags=["bernoulli distribution", "bernoulli trial", "bernoulli variance p(1-p)", "bernoulli mean", "discrete random variable",
          "probability distributions", "probability maths methods", "maths methods statistics", "binomial distribution prerequisite"],
    hashtags=["maths", "probability", "statistics"],
)
THUMB = dict(title_a="BERNOULLI", title_b="p(1 − p)", pen="Var = 0.3? Not quite.",
             head="<span class=\"hlwrap\">TAILS<b></b></span> COUNT TOO",
             stamp_big="0.21", stamp_small="not 0.3")
SHORTS = [dict(title="Bernoulli variance when p = 0.3: it isn't 0.3", scenes=[0, 6],
               caption_hook="Mean is 0.3, so the variance is 0.3? Wrong.")]
