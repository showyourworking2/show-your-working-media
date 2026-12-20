"""Continuous random variables and PDFs (PRB11)."""
from lib import TICK, CROSS, hl, strike, frac, num, table

ID = "PRB11"
TITLE = "Continuous random variables and PDFs"
FOOTER = "Probability"

SCENES = []
SCENES.append(dict(padtop=120, beats=[
    "Quick one. A probability density function is f of x equals k x, for x between nought and three. Find k.",
    "Lots of students say f of three equals one, so k is a third. It looks right. But the total probability is the area under the curve, not the height at the end.",
    "The fix is to set the integral equal to one, and then we'll handle probabilities and the C D F."],
  label="The hook", layout="center", els=[
  (0, "up",  '<div class="mono">Exam trap · finding k</div>', None, ""),
  (0, "pen", '<div class="pen huge">f(x) = kx on [0, 3]. Find k.</div>', "k x", ""),
  (1, "pen", '<div class="pen mr big2">' + strike('3k = 1, k = ⅓') + '</div>', "k is a third", ""),
  (1, "stamp", '<div class="tag">Area, not height.</div>', "area under the curve", ""),
  (2, "up",  '<div class="big gap">' + hl('∫ f(x) dx = 1') + '</div>', "integral equal to one", ""),]))

SCENES.append(dict(padtop=100, beats=[
    "A continuous random variable can take any value in an interval. Heights and waiting times are examples.",
    "Its probabilities come from a density function f of x. The probability of an interval is the area under the curve.",
    "The probability of any single exact value is zero. And f of x can be bigger than one, because it's a density, not a probability."],
  label="The idea", els=[
  (0, "up",  '<div class="mono">Continuous random variable</div>', None, ""),
  (0, "pen", '<div class="wl">' + num(1) + '<span class="pen">any value in an interval</span></div>', "any value in an interval", ""),
  (1, "pen", '<div class="wl">' + num(2) + '<span class="pen">' + hl('P(a < X < b) = ∫ f dx') + '</span></div>', "area under the curve", ""),
  (2, "pen", '<div class="wl">' + num(3) + '<span class="pen">P(X = a) = 0, f can exceed 1</span></div>', "single exact value is zero", ""),]))

SCENES.append(dict(padtop=100, beats=[
    "Here are the rules for a probability density function.",
    "First, f of x is never negative.",
    "Second, the total area is one. So the integral of f over the whole range equals one.",
    "Third, the cumulative distribution function F of x is the integral up to x. It runs from nought up to one."],
  label="The rules", layout="center", els=[
  (0, "up",  '<div class="mono">Valid PDF</div>', None, ""),
  (1, "pen", '<div class="wl">' + num(1) + '<span class="pen">f(x) ≥ 0</span></div>', "never negative", ""),
  (2, "pen", '<div class="wl">' + num(2) + '<span class="pen">' + hl('∫ f(x) dx = 1') + '</span></div>', "total area is one", ""),
  (3, "pen", '<div class="wl">' + num(3) + '<span class="pen">F(x) = ∫ f(t) dt up to x</span></div>', "cumulative distribution function", ""),]))

SCENES.append(dict(padtop=60, beats=[
    "Example one. f of x equals k times x times two minus x, for x from nought to two. Find k, and the probability that X is less than one.",
    "The integral of x times two minus x is x squared, minus x cubed over three.",
    "From nought to two that's four minus eight thirds, which is four thirds. So four k over three equals one, and k is three quarters.",
    "For X less than one, the integral is one minus a third, which is two thirds. Times three quarters, that's one half."],
  label="Example 1", els=[
  (0, "up",  '<div class="mono">Example 1 · find k</div>', None, ""),
  (0, "pen", '<div class="pen huge">f(x) = kx(2 − x) on [0, 2]</div>', "nought to two", ""),
  (1, "pen", '<div class="wl">' + num(1) + '<span class="pen">∫ = x² − x³/3</span></div>', "x squared, minus x cubed over three", ""),
  (2, "pen", '<div class="wl">' + num(2) + '<span class="pen">4k/3 = 1, so k = ¾</span></div>', "k is three quarters", ""),
  (3, "up",  '<div class="res">' + TICK + '<span class="sm"><b>P(X &lt; 1) = ¾ × ⅔ = ½</b></span></div>', "one half", ""),]))

SCENES.append(dict(padtop=60, beats=[
    "Example two. f of x is three x squared over eight, for x from nought to two. Check that it's valid, then find the probability that X is more than one.",
    "The integral of three x squared over eight is x cubed over eight. At two that's eight over eight, which is one. It's valid.",
    "For X more than one, the integral from one to two is one, minus one eighth.",
    "That's seven eighths."],
  label="Example 2", els=[
  (0, "up",  '<div class="mono">Example 2 · check and use</div>', None, ""),
  (0, "pen", '<div class="pen huge">f(x) = 3x²/8, 0 ≤ x ≤ 2</div>', "three x squared over eight", ""),
  (1, "pen", '<div class="wl">' + num(1) + '<span class="pen">∫ = x³/8, at 2: 8/8 = 1 ✓</span></div>', "It's valid", ""),
  (2, "pen", '<div class="wl">' + num(2) + '<span class="pen">P(X &gt; 1) = 1 − 1/8</span></div>', "one eighth", ""),
  (3, "up",  '<div class="res">' + TICK + '<span class="sm"><b>P = 7/8</b></span></div>', "seven eighths", ""),]))

SCENES.append(dict(padtop=60, beats=[
    "Example three. f of x is two x, for x from nought to one. Find the C D F, then the probability that X is between nought point five and nought point eight.",
    "The C D F is the integral of two t from nought to x. That's x squared.",
    "Between nought point five and nought point eight, we subtract. F of nought point eight, minus F of nought point five.",
    "Nought point eight squared is nought point six four, and nought point five squared is nought point two five.",
    "The probability is nought point three nine."],
  label="Example 3", els=[
  (0, "up",  '<div class="mono">Example 3 · the CDF</div>', None, ""),
  (0, "pen", '<div class="pen huge">f(x) = 2x, 0 ≤ x ≤ 1</div>', "two x", ""),
  (1, "pen", '<div class="wl">' + num(1) + '<span class="pen">F(x) = x²</span></div>', "That's x squared", ""),
  (2, "pen", '<div class="wl">' + num(2) + '<span class="pen">P = F(0.8) − F(0.5)</span></div>', "we subtract", ""),
  (3, "pen", '<div class="wl">' + num(3) + '<span class="pen">0.64 − 0.25</span></div>', "nought point six four", ""),
  (4, "up",  '<div class="res">' + TICK + '<span class="sm"><b>P = 0.39</b></span></div>', "nought point three nine", ""),]))

SCENES.append(dict(padtop=100, padtop_v=0, beats=[
    "Now back to the opening question. f of x equals k x, for x from nought to three.",
    "The integral of k x is k x squared over two. At three that's nine k over two, and it equals one.",
    "So k is two over nine. It isn't a third."],
  label="Back to the hook", layout="center", els=[
  (0, "pen", '<div class="pen huge">f(x) = kx on [0, 3]</div>', "k x", ""),
  (1, "pen", '<div class="wl">' + num(1) + '<span class="pen">9k/2 = 1</span></div>', "nine k over two", ""),
  (2, "up",  '<div class="res">' + TICK + '<span class="sm"><b>k = 2/9, not ⅓</b></span></div>', "two over nine", ""),]))

SCENES.append(dict(padtop=120, beats=[
    "Now, the mistakes that cost marks.",
    "Mistake one. Setting the height at the end equal to one. It's the area that equals one.",
    "Mistake two. Treating f of x as a probability. It can be bigger than one, and the probability of an exact value is zero.",
    "Always integrate, and then subtract the limits."],
  label="Mistakes that cost marks", layout="mistakes", els=[
  (0, "up",  '<div class="mid mr">Mistakes that cost marks</div>', None, ""),
  (1, "up",  '<div class="mono gap">Mistake 1 · height</div>', None, ""),
  (1, "pen", '<div class="mrow"><div class="wrong">' + CROSS + '<span class="pen">' + strike('f(3) = 1') + '</span></div></div>', "height at the end", ""),
  (1, "pen", '<div class="mrow"><div class="right">' + TICK + '<span class="pen">∫ f dx = 1</span></div></div>', "area that equals one", ""),
  (2, "up",  '<div class="mono gap">Mistake 2 · density</div>', None, ""),
  (2, "pen", '<div class="mrow"><div class="wrong">' + CROSS + '<span class="pen">' + strike('f(x) = P(X = x)') + '</span></div></div>', "as a probability", ""),
  (2, "pen", '<div class="mrow"><div class="right">' + TICK + '<span class="pen">P = area, P(X = a) = 0</span></div></div>', "exact value is zero", ""),]))

SCENES.append(dict(padtop=0, beats=[
    "To finish, an exam style question. f of x is k times four minus x, for x from nought to four. Find k, then the probability that X is at most one, and the probability that X is between one and three.",
    "Pause the video and have a go first.",
    "Welcome back. The integral of four minus x is four x, minus x squared over two. From nought to four that's sixteen minus eight, which is eight.",
    "So eight k equals one, and k is one eighth.",
    "For X at most one, the integral is four minus a half, which is three and a half. Divided by eight, that's seven sixteenths.",
    "For one to three, the integral is seven and a half, minus three and a half. That's four.",
    "Divided by eight, the probability is one half."],
  label="Exam-style question", pause=1, els=[
  (0, "up",  '<div class="qbox"><span class="tag small">Exam-style</span><span class="qtext">f(x) = k(4 − x) on [0, 4]. Find k, P(X ≤ 1), P(1 &lt; X &lt; 3).</span></div>', None, ""),
  (2, "pen", '<div class="wl s">' + num(1) + '<span class="pen">∫ = 4x − x²/2, 0 to 4 = 8</span></div>', "sixteen minus eight", ""),
  (3, "pen", '<div class="wl s">' + num(2) + '<span class="pen">8k = 1, k = ⅛</span></div>', "one eighth", ""),
  (4, "pen", '<div class="wl s">' + num(3) + '<span class="pen">P(X ≤ 1) = 3.5/8 = 7/16</span></div>', "seven sixteenths", ""),
  (5, "pen", '<div class="wl s">' + num(4) + '<span class="pen">∫ from 1 to 3 = 7.5 − 3.5 = 4</span></div>', "seven and a half", ""),
  (6, "pen", '<div class="wl s">' + num(5) + '<span class="pen ans">' + hl('P(1 &lt; X &lt; 3) = ½') + '</span></div>', "one half", ""),]))

SCENES.append(dict(padtop=150, beats=[
    "So, continuous random variables and P D Fs. Probability is the area under the density curve.",
    "The total area is one, which lets us find k. The C D F is the area up to x.",
    "A single value has probability zero, and f of x can exceed one.",
    "Next in the playlist is the mean, variance and median of a continuous random variable.",
    "And if you want more practice questions like these, the Show Your Working study guide for your course is linked below. See you in the next one."],
  label="Summary", layout="center", els=[
  (0, "up",  '<div class="big">' + hl('area = probability') + '</div>', None, ""),
  (1, "up",  '<div class="srow"><span class="eq">∫ f</span><span class="sm">over the range is 1</span></div>', "total area is one", ""),
  (1, "up",  '<div class="srow"><span class="eq pn">F(x)</span><span class="sm">area up to x</span></div>', "area up to x", ""),
  (2, "up",  '<div class="srow"><span class="eq mr">P(X=a)</span><span class="sm">is always 0</span></div>', "probability zero", ""),
  (3, "stamp", '<div class="tag gap">Next up: Continuous mean, variance, median →</div>', None, ""),]))

YT = dict(
    title="Continuous Random Variables and PDFs (Finding k)",
    hook="Continuous random variables and PDFs: the rules for a valid density function, finding k by integrating to one, probabilities as area, and the cumulative distribution function. Worked examples, an exam-style question, plus the exam trap of setting the height equal to one.",
    chapters=["The finding k trap", "What a continuous variable is", "Rules for a valid PDF",
              "Example 1: find k", "Example 2: check validity", "Example 3: the CDF",
              "Back to the hook: k = 2/9", "Common mistakes that cost marks", "Exam-style question", "Summary"],
    covered=["Continuous random variables and density functions",
             "Density never negative and the total area equals 1",
             "Finding an unknown constant k by integration",
             "Probability as area under the curve",
             "The cumulative distribution function F(x)",
             "Why P(X = a) = 0"],
    assumes="definite integration and the binomial distribution",
    problems=[(0, "f(x) = kx on [0, 3]. Find k."),
              (3, "f(x) = kx(2 - x) on [0, 2]. Find k and P(X < 1)."),
              (4, "f(x) = 3x^2/8 on [0, 2]. Check validity, then find P(X over 1)."),
              (5, "f(x) = 2x on [0, 1]. Find the CDF and P(0.5 < X < 0.8)."),
              (8, "f(x) = k(4 - x) on [0, 4]. Find k, P(X <= 1) and P(1 < X < 3).")],
    tags=["continuous random variable", "probability density function", "pdf maths methods", "find k pdf", "cumulative distribution function",
          "cdf continuous random variable", "probability as area under curve", "probability maths methods", "maths methods statistics"],
    hashtags=["maths", "probability", "calculus"],
)
THUMB = dict(title_a="PDFs", title_b="FIND k", pen="f(x) = kx on [0, 3]",
             head="<span class=\"hlwrap\">AREA<b></b></span> NOT HEIGHT",
             stamp_big="k = 2/9", stamp_small="not 1/3")
SHORTS = [dict(title="PDF f(x) = kx on [0, 3]: k isn't 1/3", scenes=[0, 6],
               caption_hook="f(3) = 1 so k = 1/3? Wrong.")]
