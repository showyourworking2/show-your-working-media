"""Integrals that give logs (INT02)."""
import math, re
from lib import graph, TICK, CROSS, hl, strike, frac, num

ID = "INT02"
TITLE = "Integrals that give logs"
FOOTER = "Integral calculus"

SCENES = []
SCENES.append(dict(padtop=150, beats=[
    "Quick one. Find the integral of one over three x minus one.",
    "Lots of students write natural log of three x minus one, plus c. It looks right. But differentiate it, and the chain rule gives three over three x minus one. That's three times too big.",
    "The fix is the same as before, and then we'll use it on one over x, on f dash over f, and on log laws."],
  label="The hook", layout="center", els=[
  (0, "up",  '<div class="mono">Exam trap · the inner function</div>', None, ""),
  (0, "pen", '<div class="pen huge">∫ 1/(3x − 1) dx = ?</div>', "one over three x minus one", ""),
  (1, "pen", '<div class="pen mr big2">' + strike('ln(3x − 1) + c') + '</div>', "natural log of three x minus one", ""),
  (1, "stamp", '<div class="tag">Three times too big.</div>', "three times too big", ""),
  (2, "up",  '<div class="big gap">Divide by the ' + hl('3') + '</div>', "The fix is the same", ""),
  (2, "up",  '<div class="mono">1/x · f′/f · log laws</div>', "one over x", ""),]))

SCENES.append(dict(padtop=100, beats=[
    "The derivative of natural log of x is one over x. So the integral of one over x is natural log of the modulus of x, plus c.",
    "The modulus matters, because x can be negative, and you can only take the log of a positive number.",
    "For a linear inside, divide by the gradient. The integral of one over a x plus b is one over a, times natural log of the modulus of a x plus b."],
  label="The idea", els=[
  (0, "up",  '<div class="mono">Reverse the derivative of ln x</div>', None, ""),
  (0, "pen", '<div class="wl">' + num(1) + '<span class="pen">∫ 1/x dx = ln|x| + c</span></div>', "natural log of the modulus of x", ""),
  (1, "pen", '<div class="wl">' + num(2) + '<span class="pen">modulus: x can be ' + hl('negative') + '</span></div>', "x can be negative", ""),
  (2, "pen", '<div class="wl">' + num(3) + '<span class="pen">∫ 1/(ax+b) dx = (1/a) ln|ax+b| + c</span></div>', "divide by the gradient", ""),]))

SCENES.append(dict(padtop=100, beats=[
    "Two more tools.",
    "If the top is the derivative of the bottom, the integral is natural log of the bottom. So the integral of f dash over f is natural log of the modulus of f, plus c.",
    "To check, differentiate. The derivative of natural log of f is f dash over f.",
    "And you'll often need log laws to tidy the answer. Log a minus log b is log of a over b, and n log a is log of a to the n."],
  label="The rules", layout="center", els=[
  (0, "up",  '<div class="mono">Two more tools</div>', None, ""),
  (1, "pen", '<div class="wl">' + num(1) + '<span class="pen">∫ f′/f dx = ln|f| + c</span></div>', "the derivative of the bottom", ""),
  (2, "pen", '<div class="wl">' + num(2) + '<span class="pen">check: d/dx ln f = f′/f</span></div>', "To check, differentiate", ""),
  (3, "pen", '<div class="wl">' + num(3) + '<span class="pen">' + hl('ln a − ln b = ln(a/b)') + '</span></div>', "Log a minus log b", ""),
  (3, "pen", '<div class="wl">' + num(4) + '<span class="pen">n ln a = ln(aⁿ)</span></div>', "n log a", ""),]))

SCENES.append(dict(padtop=60, beats=[
    "Example one. Find the integral of three over x, plus four over two x minus one.",
    "For three over x, that's three natural log of the modulus of x.",
    "For four over two x minus one, divide by two. Four over two is two. So two natural log of the modulus of two x minus one.",
    "Add the constant. The answer is three natural log of the modulus of x, plus two natural log of the modulus of two x minus one, plus c.",
    "Check by differentiating. Three over x, plus two times two over two x minus one. That's three over x, plus four over two x minus one. It matches."],
  label="Example 1", els=[
  (0, "up",  '<div class="mono">Example 1 · 1/x and 1/(ax + b)</div>', None, ""),
  (0, "pen", '<div class="pen huge">∫ (3/x + 4/(2x − 1)) dx</div>', "three over x", ""),
  (1, "pen", '<div class="wl">' + num(1) + '<span class="pen">3/x → 3 ln|x|</span></div>', "three natural log of the modulus of x", ""),
  (2, "pen", '<div class="wl">' + num(2) + '<span class="pen">4/(2x−1) → (4/2) ln|2x−1|</span></div>', "Four over two is two", ""),
  (3, "up",  '<div class="res">' + TICK + '<span class="sm"><b>3 ln|x| + 2 ln|2x − 1| + c</b></span></div>', "plus c", ""),
  (4, "up",  '<div class="sm">check: differentiate back ✓</div>', "Check by differentiating", ""),]))

SCENES.append(dict(padtop=60, beats=[
    "Example two. Find the integral of x over x squared plus four.",
    "The derivative of the bottom is two x. The top is x, which is half of that.",
    "So write it as a half, times two x over x squared plus four. Then it's half, times natural log of the bottom.",
    "The bottom is always positive, so no modulus is needed. The answer is a half natural log of x squared plus four, plus c.",
    "Check. The derivative is a half, times two x over x squared plus four. That's x over x squared plus four. It matches."],
  label="Example 2", els=[
  (0, "up",  '<div class="mono">Example 2 · top is half the derivative</div>', None, ""),
  (0, "pen", '<div class="pen huge">∫ x/(x² + 4) dx</div>', "x over x squared plus four", ""),
  (1, "pen", '<div class="wl">' + num(1) + '<span class="pen">d/dx (x² + 4) = 2x</span></div>', "The derivative of the bottom is two x", ""),
  (2, "pen", '<div class="wl">' + num(2) + '<span class="pen">= ½ · 2x/(x² + 4)</span></div>', "write it as a half", ""),
  (3, "up",  '<div class="res">' + TICK + '<span class="sm"><b>½ ln(x² + 4) + c</b></span></div>', "plus c", ""),
  (4, "up",  '<div class="sm">check: differentiate back ✓</div>', "Check", ""),]))

SCENES.append(dict(padtop=60, beats=[
    "Example three. Evaluate the integral from zero to two of six over three x plus two. Give an exact answer.",
    "Divide by three. Six over three is two. The antiderivative is two natural log of three x plus two.",
    "At two, that's two natural log of eight. At zero, it's two natural log of two.",
    "Subtract. Two, times natural log eight, minus natural log two. By the log laws that's two natural log of four.",
    "And natural log of four is two natural log two. So the answer is four natural log two."],
  label="Example 3", els=[
  (0, "up",  '<div class="mono">Example 3 · exact answer with log laws</div>', None, ""),
  (0, "pen", '<div class="pen huge">∫₀² 6/(3x + 2) dx</div>', "six over three x plus two", ""),
  (1, "pen", '<div class="wl">' + num(1) + '<span class="pen">[2 ln(3x + 2)]₀²</span></div>', "two natural log of three x plus two", ""),
  (2, "pen", '<div class="wl">' + num(2) + '<span class="pen">= 2 ln 8 − 2 ln 2</span></div>', "two natural log of eight", ""),
  (3, "pen", '<div class="wl">' + num(3) + '<span class="pen">= 2 ln(8/2) = 2 ln 4</span></div>', "log laws", ""),
  (4, "up",  '<div class="res">' + TICK + '<span class="sm"><b>4 ln 2</b></span></div>', "four natural log two", ""),]))

SCENES.append(dict(padtop=100, padtop_v=0, beats=[
    "Now back to the opening question. Find the integral of one over three x minus one.",
    "The rule says, divide by the number in front of x. So the antiderivative is one third, natural log of the modulus of three x minus one, plus c.",
    "Check by differentiating. One third, times three over three x minus one. That's one over three x minus one. It matches.",
    "So the one third is the mark. It cancels the three from the chain rule."],
  label="Back to the hook", layout="center", els=[
  (0, "pen", '<div class="pen huge">∫ 1/(3x − 1) dx</div>', "one over three x minus one", ""),
  (1, "pen", '<div class="wl">' + num(1) + '<span class="pen">divide by 3: (1/3) ln|3x − 1| + c</span></div>', "divide by the number in front of x", ""),
  (2, "pen", '<div class="wl">' + num(2) + '<span class="pen">d/dx = (1/3) · 3/(3x − 1) = 1/(3x − 1)</span></div>', "Check by differentiating", ""),
  (3, "up",  '<div class="res">' + TICK + '<span class="sm"><b>⅓ ln|3x − 1| + c</b></span></div>', "the one third is the mark", ""),]))

SCENES.append(dict(padtop=120, beats=[
    "Now, the mistakes that cost marks.",
    "Mistake one. Forgetting the modulus. Students write the integral of one over x minus two as natural log of x minus two.",
    "But x minus two can be negative. The correct answer has the modulus signs.",
    "Mistake two. Using the f dash over f rule when the top isn't the derivative. Students write the integral of one over x squared plus one as natural log of x squared plus one.",
    "Differentiate it and you get two x over x squared plus one. The rule needs the top to match. So x over x squared plus one works, giving a half natural log of x squared plus one."],
  label="Mistakes that cost marks", layout="mistakes", els=[
  (0, "up",  '<div class="mid mr">Mistakes that cost marks</div>', None, ""),
  (1, "up",  '<div class="mono gap">Mistake 1 · forgetting the modulus</div>', None, ""),
  (1, "pen", '<div class="mrow"><div class="wrong">' + CROSS + '<span class="pen">' + strike('∫ 1/(x−2) dx = ln(x − 2)') + '</span></div></div>', "natural log of x minus two", ""),
  (2, "pen", '<div class="mrow"><div class="right">' + TICK + '<span class="pen">∫ 1/(x−2) dx = ln|x − 2| + c</span></div></div>', "modulus signs", ""),
  (3, "up",  '<div class="mono gap">Mistake 2 · the top must match</div>', None, ""),
  (3, "pen", '<div class="mrow"><div class="wrong">' + CROSS + '<span class="pen">' + strike('∫ 1/(x²+1) dx = ln(x²+1)') + '</span></div></div>', "one over x squared plus one", ""),
  (4, "pen", '<div class="mrow"><div class="right">' + TICK + '<span class="pen">∫ x/(x²+1) dx = ½ ln(x²+1) + c</span></div></div>', "x over x squared plus one works", ""),]))

SCENES.append(dict(padtop=0, beats=[
    "To finish, an exam style question. Given f dash of x equals six over two x plus one, plus two x over x squared plus one, and f of zero equals four, find f of x.",
    "Pause the video and have a go first.",
    "Welcome back. For six over two x plus one, divide by two. That's three natural log of the modulus of two x plus one.",
    "For two x over x squared plus one, the top is exactly the derivative of the bottom. So that's natural log of x squared plus one.",
    "So f of x is three natural log of the modulus of two x plus one, plus natural log of x squared plus one, plus c.",
    "Use f of zero equals four. Natural log of one is zero, both times. So c is four.",
    "So f of x is three natural log of the modulus of two x plus one, plus natural log of x squared plus one, plus four."],
  label="Exam-style question", pause=1, els=[
  (0, "up",  '<div class="qbox"><span class="tag small">Exam-style</span><span class="qtext">f′(x) = 6/(2x+1) + 2x/(x²+1) and f(0) = 4. Find f(x).</span></div>', None, ""),
  (2, "pen", '<div class="wl s">' + num(1) + '<span class="pen">6/(2x+1) → 3 ln|2x+1|</span></div>', "divide by two", ""),
  (3, "pen", '<div class="wl s">' + num(2) + '<span class="pen">2x/(x²+1) → ln(x²+1)</span></div>', "exactly the derivative of the bottom", ""),
  (4, "pen", '<div class="wl s">' + num(3) + '<span class="pen">f = 3 ln|2x+1| + ln(x²+1) + c</span></div>', "plus c", ""),
  (5, "pen", '<div class="wl s">' + num(4) + '<span class="pen">f(0) = 0 + 0 + c = 4 ⇒ c = 4</span></div>', "Use f of zero equals four", ""),
  (6, "pen", '<div class="wl s">' + num(5) + '<span class="pen ans">' + hl('f = 3ln|2x+1| + ln(x²+1) + 4') + '</span></div>', "So f of x is three natural log", ""),]))

SCENES.append(dict(padtop=150, beats=[
    "So, integrals that give logs. One over x gives natural log of the modulus of x.",
    "A linear inside means divide by the number in front. When the top is the derivative of the bottom, the answer is natural log of the bottom. Use log laws to tidy up.",
    "Next in the playlist is estimating area with rectangles.",
    "And if you want more practice questions like these, the Show Your Working study guide for your course is linked below. See you in the next one."],
  label="Summary", layout="center", els=[
  (0, "up",  '<div class="big">' + hl('natural log of the bottom') + '</div>', None, ""),
  (0, "up",  '<div class="srow"><span class="eq">1/x</span><span class="sm">ln|x|</span></div>', "natural log of the modulus of x", ""),
  (1, "up",  '<div class="srow"><span class="eq pn">1/(ax+b)</span><span class="sm">(1/a) ln|ax+b|</span></div>', "divide by the number in front", ""),
  (1, "up",  '<div class="srow"><span class="eq mr">f′/f</span><span class="sm">ln|f|</span></div>', "the top is the derivative of the bottom", ""),
  (2, "stamp", '<div class="tag gap">Next up: Estimating area with rectangles →</div>', None, ""),]))

# --- packaging -------------------------------------------------------------
YT = dict(
    title="Integrals That Give Logs: 1/x, f'/f and Log Laws",
    hook="How to integrate to get natural logs: the integral of 1/x, 1/(ax + b), and f'(x)/f(x). Why the modulus is needed, why you divide by the coefficient of x, and how to tidy answers with log laws. Worked examples including 3/x + 4/(2x - 1), x/(x^2 + 4), an exact definite integral, and finding f(x) from f'(x), plus the exam trap with the integral of 1/(3x - 1).",
    chapters=["The 1/(3x - 1) trap", "Reverse the derivative of ln x", "f'/f and log laws",
              "Example 1: 1/x and 1/(ax + b)", "Example 2: x/(x^2 + 4)", "Example 3: exact answer with log laws",
              "Back to the hook: 1/(3x - 1)", "Common mistakes that cost marks", "Exam-style find f(x)", "Summary"],
    covered=["The integral of 1/x",
             "The integral of 1/(ax + b)",
             "The f dash over f rule",
             "Why the modulus is needed",
             "Using log laws to simplify exact answers",
             "Finding the constant from a given value",
             "Checking by differentiating"],
    assumes="the derivative of ln x, the chain rule and basic antidifferentiation",
    problems=[(0, "Find the integral of 1/(3x - 1)."),
              (3, "Find the integral of 3/x + 4/(2x - 1)."),
              (4, "Find the integral of x/(x^2 + 4)."),
              (5, "Evaluate the integral from 0 to 2 of 6/(3x + 2). Give an exact answer."),
              (8, "Given f′(x) = 6/(2x + 1) + 2x/(x^2 + 1) and f(0) = 4, find f(x).")],
    tags=["integral of 1/x", "integral of ln", "integration giving logs", "f dash over f integration", "integral of 1/(ax+b)",
          "log laws integration", "modulus in ln integral", "integration shortcut", "maths methods calculus", "exact integral ln"],
    hashtags=["maths", "calculus", "integration"],
)
THUMB = dict(title_a="INTEGRATING", title_b="1/x, LOGS", pen="∫ 1/(3x−1) dx",
             head="DIVIDE BY <span class=\"hlwrap\">3<b></b></span>",
             stamp_big="⅓ ln", stamp_small="the mark")
SHORTS = [dict(title="∫1/(3x−1) dx: why 'ln(3x−1)' is wrong", scenes=[0, 6],
               caption_hook="Differentiate your answer. It's three times too big.")]
