"""Definite integrals and the fundamental theorem (INT04)."""
import math, re
from lib import graph, TICK, CROSS, hl, strike, frac, num

ID = "INT04"
TITLE = "Definite integrals and the fundamental theorem"
FOOTER = "Integral calculus"

SCENES = []
SCENES.append(dict(padtop=150, beats=[
    "Quick one. Evaluate the integral from negative one to two of three x squared.",
    "Lots of students get the antiderivative right, x cubed, then write eight minus one, which is seven. It looks right. But the lower limit is negative one, and negative one cubed is negative one. Subtracting a negative adds.",
    "The fix is brackets, and then we'll use the fundamental theorem on harder questions."],
  label="The hook", layout="center", els=[
  (0, "up",  '<div class="mono">Exam trap · the lower limit</div>', None, ""),
  (0, "pen", '<div class="pen huge">∫₋₁² 3x² dx = ?</div>', "three x squared", ""),
  (1, "pen", '<div class="pen mr big2">' + strike('8 − 1 = 7') + '</div>', "eight minus one", ""),
  (1, "stamp", '<div class="tag">Subtracting a negative adds.</div>', "Subtracting a negative adds", ""),
  (2, "up",  '<div class="big gap">Use ' + hl('brackets') + '</div>', "The fix is brackets", ""),
  (2, "up",  '<div class="mono">F(b) − F(a) · properties · find k</div>', "fundamental theorem", ""),]))

SCENES.append(dict(padtop=100, beats=[
    "The fundamental theorem of calculus links integrals to antiderivatives.",
    "If capital F is an antiderivative of f, then the definite integral from a to b of f is F of b, minus F of a.",
    "You don't need plus c. It would cancel when you subtract. Write the antiderivative in square brackets with the limits, then substitute the top limit, minus the bottom."],
  label="The idea", els=[
  (0, "up",  '<div class="mono">Antiderivatives give exact area</div>', None, ""),
  (1, "pen", '<div class="wl">' + num(1) + '<span class="pen">∫ₐᵇ f dx = ' + hl('F(b) − F(a)') + '</span></div>', "F of b, minus F of a", ""),
  (2, "pen", '<div class="wl">' + num(2) + '<span class="pen">no + c: it cancels</span></div>', "You don't need plus c", ""),
  (2, "pen", '<div class="wl">' + num(3) + '<span class="pen">[F(x)]ₐᵇ, top minus bottom</span></div>', "square brackets", ""),]))

SCENES.append(dict(padtop=100, beats=[
    "Four properties make definite integrals easier.",
    "Swapping the limits flips the sign. And if both limits are the same, the integral is zero.",
    "You can split at a point in the middle. The integral from a to c is a to b, plus b to c.",
    "And constants and sums come out. The integral of k f plus m g is k times the integral of f, plus m times the integral of g."],
  label="The rules", layout="center", els=[
  (0, "up",  '<div class="mono">Four properties</div>', None, ""),
  (1, "pen", '<div class="wl">' + num(1) + '<span class="pen">∫ₐᵇ = −∫ᵇₐ  and  ∫ₐᵃ = 0</span></div>', "flips the sign", ""),
  (2, "pen", '<div class="wl">' + num(2) + '<span class="pen">∫ₐᶜ = ∫ₐᵇ + ∫ᵇᶜ</span></div>', "split at a point in the middle", ""),
  (3, "pen", '<div class="wl">' + num(3) + '<span class="pen">' + hl('∫(kf + mg) = k∫f + m∫g') + '</span></div>', "constants and sums come out", ""),]))

SCENES.append(dict(padtop=60, beats=[
    "Example one. Evaluate the integral from one to four of two x, plus one over root x.",
    "Write one over root x as x to the negative half. The antiderivative is x squared, plus two root x.",
    "At four, that's sixteen plus four, which is twenty. At one, that's one plus two, which is three.",
    "Subtract. Twenty minus three is seventeen.",
    "The answer is seventeen."],
  label="Example 1", els=[
  (0, "up",  '<div class="mono">Example 1 · evaluate with the theorem</div>', None, ""),
  (0, "pen", '<div class="pen huge">∫₁⁴ (2x + 1/√x) dx</div>', "two x, plus one over root x", ""),
  (1, "pen", '<div class="wl">' + num(1) + '<span class="pen">F(x) = x² + 2√x</span></div>', "x squared, plus two root x", ""),
  (2, "pen", '<div class="wl">' + num(2) + '<span class="pen">F(4) = 16 + 4 = 20, F(1) = 3</span></div>', "sixteen plus four", ""),
  (3, "pen", '<div class="wl">' + num(3) + '<span class="pen">20 − 3</span></div>', "Subtract", ""),
  (4, "up",  '<div class="res">' + TICK + '<span class="sm"><b>17</b></span></div>', "The answer is seventeen", ""),]))

SCENES.append(dict(padtop=60, beats=[
    "Example two. Given that the integral from nought to two of f is five, the integral from two to five of f is negative three, and the integral from nought to two of g is four, find three values.",
    "First, the integral from nought to five of f. Split at two. Five plus negative three is two.",
    "Second, the integral from two to nought of f. Swap the limits, so it's negative five.",
    "Third, the integral from nought to two of three f minus two g. That's three times five, minus two times four. Fifteen minus eight is seven."],
  label="Example 2", els=[
  (0, "up",  '<div class="mono">Example 2 · using the properties</div>', None, ""),
  (0, "pen", '<div class="sm">∫₀² f = 5 · ∫₂⁵ f = −3 · ∫₀² g = 4</div>', "the integral from nought to two of f is five", ""),
  (1, "pen", '<div class="wl">' + num(1) + '<span class="pen">∫₀⁵ f = 5 + (−3) = 2</span></div>', "Split at two", ""),
  (2, "pen", '<div class="wl">' + num(2) + '<span class="pen">∫₂⁰ f = −5</span></div>', "Swap the limits", ""),
  (3, "up",  '<div class="res">' + TICK + '<span class="sm"><b>∫₀²(3f − 2g) = 15 − 8 = 7</b></span></div>', "Fifteen minus eight is seven", ""),]))

SCENES.append(dict(padtop=60, beats=[
    "Example three. Find k, given k is positive, and the integral from nought to k of two x plus one equals six.",
    "The antiderivative is x squared plus x. At k, that's k squared plus k. At nought, it's zero.",
    "So k squared plus k equals six. Rearrange. k squared plus k minus six equals zero. That factorises as k plus three, times k minus two.",
    "So k is negative three or two. But k is positive, so k equals two."],
  label="Example 3", els=[
  (0, "up",  '<div class="mono">Example 3 · find the limit k</div>', None, ""),
  (0, "pen", '<div class="pen huge">∫₀ᵏ (2x + 1) dx = 6, k > 0</div>', "two x plus one equals six", ""),
  (1, "pen", '<div class="wl">' + num(1) + '<span class="pen">[x² + x]₀ᵏ = k² + k</span></div>', "k squared plus k", ""),
  (2, "pen", '<div class="wl">' + num(2) + '<span class="pen">k² + k − 6 = (k + 3)(k − 2) = 0</span></div>', "k plus three, times k minus two", ""),
  (3, "up",  '<div class="res">' + TICK + '<span class="sm"><b>k = 2 (reject −3)</b></span></div>', "k is positive", ""),]))

SCENES.append(dict(padtop=100, padtop_v=0, beats=[
    "Now back to the opening question. Evaluate the integral from negative one to two of three x squared.",
    "The antiderivative is x cubed. Put it in square brackets with the limits.",
    "At two, that's eight. At negative one, that's negative one. Use brackets. Eight minus negative one.",
    "That's eight plus one. The answer is nine.",
    "So seven was wrong. The negative lower limit is the mark."],
  label="Back to the hook", layout="center", els=[
  (0, "pen", '<div class="pen huge">∫₋₁² 3x² dx</div>', "negative one to two of three x squared", ""),
  (1, "pen", '<div class="wl">' + num(1) + '<span class="pen">[x³]₋₁²</span></div>', "square brackets", ""),
  (2, "pen", '<div class="wl">' + num(2) + '<span class="pen">8 − (−1)</span></div>', "Use brackets", ""),
  (3, "up",  '<div class="res">' + TICK + '<span class="sm"><b>= 9</b></span></div>', "The answer is nine", ""),
  (4, "up",  '<div class="sm">negative lower limit: the mark</div>', "the mark", ""),]))

SCENES.append(dict(padtop=120, beats=[
    "Now, the mistakes that cost marks.",
    "Mistake one. Subtracting the wrong way round. Students write F of a, minus F of b. That flips the sign of the answer.",
    "It's always the top limit, minus the bottom limit.",
    "Mistake two. Adding plus c in a definite integral. It cancels, so it's wasted effort, and it can hide errors.",
    "Leave it out, and keep your brackets."],
  label="Mistakes that cost marks", layout="mistakes", els=[
  (0, "up",  '<div class="mid mr">Mistakes that cost marks</div>', None, ""),
  (1, "up",  '<div class="mono gap">Mistake 1 · wrong way round</div>', None, ""),
  (1, "pen", '<div class="mrow"><div class="wrong">' + CROSS + '<span class="pen">' + strike('∫₁³ 2x dx = F(1) − F(3) = −8') + '</span></div></div>', "the wrong way round", ""),
  (2, "pen", '<div class="mrow"><div class="right">' + TICK + '<span class="pen">F(3) − F(1) = 9 − 1 = 8</span></div></div>', "top limit, minus the bottom limit", ""),
  (3, "up",  '<div class="mono gap">Mistake 2 · adding + c</div>', None, ""),
  (3, "pen", '<div class="mrow"><div class="wrong">' + CROSS + '<span class="pen">' + strike('[x² + c]₁³') + '</span></div></div>', "plus c in a definite integral", ""),
  (4, "pen", '<div class="mrow"><div class="right">' + TICK + '<span class="pen">[x²]₁³: no c needed</span></div></div>', "Leave it out", ""),]))

SCENES.append(dict(padtop=0, beats=[
    "To finish, an exam style question. Evaluate the integral from one to two of six x squared, minus four over x squared. Give an exact answer.",
    "Pause the video and have a go first.",
    "Welcome back. Write four over x squared as four x to the negative two. So the function is six x squared, minus four x to the negative two.",
    "The antiderivative is two x cubed, plus four over x.",
    "At two, that's sixteen plus two, which is eighteen. At one, that's two plus four, which is six.",
    "Subtract. Eighteen minus six is twelve.",
    "So the answer is twelve."],
  label="Exam-style question", pause=1, els=[
  (0, "up",  '<div class="qbox"><span class="tag small">Exam-style</span><span class="qtext">∫₁² (6x² − 4/x²) dx. Exact answer.</span></div>', None, ""),
  (2, "pen", '<div class="wl s">' + num(1) + '<span class="pen">6x² − 4x⁻²</span></div>', "four x to the negative two", ""),
  (3, "pen", '<div class="wl s">' + num(2) + '<span class="pen">F(x) = 2x³ + 4/x</span></div>', "two x cubed, plus four over x", ""),
  (4, "pen", '<div class="wl s">' + num(3) + '<span class="pen">F(2) = 18, F(1) = 6</span></div>', "sixteen plus two", ""),
  (5, "pen", '<div class="wl s">' + num(4) + '<span class="pen">18 − 6</span></div>', "Subtract", ""),
  (6, "pen", '<div class="wl s">' + num(5) + '<span class="pen ans">' + hl('= 12') + '</span></div>', "So the answer is twelve", ""),]))

SCENES.append(dict(padtop=150, beats=[
    "So, definite integrals. The integral from a to b is F of b, minus F of a.",
    "Use square brackets, top minus bottom, and keep brackets around negative values. No plus c needed.",
    "Swap limits to flip the sign, split at a point in the middle, and take constants and sums outside.",
    "Next in the playlist is area under a curve and signed area.",
    "And if you want more practice questions like these, the Show Your Working study guide for your course is linked below. See you in the next one."],
  label="Summary", layout="center", els=[
  (0, "up",  '<div class="big">' + hl('top minus bottom') + '</div>', None, ""),
  (0, "up",  '<div class="srow"><span class="eq">∫ₐᵇ f</span><span class="sm">F(b) − F(a)</span></div>', "F of b, minus F of a", ""),
  (1, "up",  '<div class="srow"><span class="eq pn">brackets</span><span class="sm">no + c</span></div>', "Use square brackets", ""),
  (2, "up",  '<div class="srow"><span class="eq mr">swap</span><span class="sm">flips the sign</span></div>', "Swap limits", ""),
  (3, "stamp", '<div class="tag gap">Next up: Area under a curve →</div>', None, ""),]))

# --- packaging -------------------------------------------------------------
YT = dict(
    title="Definite Integrals and the Fundamental Theorem of Calculus",
    hook="How to evaluate a definite integral: the fundamental theorem F(b) - F(a), why there is no +c, and the four properties (swap limits, split at a point, constants and sums). Worked examples with 2x + 1/sqrt(x), properties from given integrals, finding the limit k, and an exam-style 6x^2 - 4/x^2, plus the exam trap with a negative lower limit.",
    chapters=["The negative lower limit trap", "The fundamental theorem", "Four properties of definite integrals",
              "Example 1: evaluate with the theorem", "Example 2: using the properties", "Example 3: find the limit k",
              "Back to the hook: negative one to two", "Common mistakes that cost marks", "Exam-style exact integral", "Summary"],
    covered=["The fundamental theorem of calculus",
             "Evaluating definite integrals with F(b) - F(a)",
             "Swapping limits and splitting the interval",
             "Constants and sums inside an integral",
             "Finding an unknown limit",
             "Negative lower limits and brackets",
             "Rewriting fractions as negative powers"],
    assumes="antidifferentiation of powers and roots",
    problems=[(0, "Evaluate the integral from -1 to 2 of 3x^2."),
              (3, "Evaluate the integral from 1 to 4 of 2x + 1/sqrt(x)."),
              (4, "Given integrals of f and g over given intervals, find the integral from 0 to 5 of f, from 2 to 0 of f, and from 0 to 2 of 3f - 2g."),
              (5, "Find k > 0 given that the integral from 0 to k of 2x + 1 equals 6."),
              (8, "Evaluate the integral from 1 to 2 of 6x^2 - 4/x^2. Give an exact answer.")],
    tags=["definite integral", "fundamental theorem of calculus", "evaluate definite integrals", "properties of definite integrals", "integration limits",
          "negative lower limit", "integration maths methods", "find k integral", "maths methods calculus"],
    hashtags=["maths", "calculus", "integration"],
)
THUMB = dict(title_a="DEFINITE", title_b="INTEGRALS", pen="∫₋₁² 3x² dx",
             head="WATCH THE <span class=\"hlwrap\">LOWER<b></b></span> LIMIT",
             stamp_big="= 9", stamp_small="not 7")
SHORTS = [dict(title="∫₋₁² 3x² dx: why the answer isn't 7", scenes=[0, 6],
               caption_hook="Subtracting a negative adds. The answer is nine.")]
