"""Numerical methods: bisection and Newton's method (CAL18)."""
from lib import graph, TICK, CROSS, hl, strike, frac, num

ID = "CAL18"
TITLE = "Bisection and Newton's method"
FOOTER = "Differential calculus"

def f(x): return x ** 3 + x - 3

SCENES = []
SCENES.append(dict(padtop=150, beats=["Solve x cubed, plus x, minus three, equals zero.", "Try to factorise it. Nothing works, and there's no nice root.", "But there's a method that gets the answer to five decimal places in just a few steps. It's called Newton's method, and by the end of this video you'll be able to use it."],
  label="The hook", layout="center", els=[
  (0, "up",  '<div class="mono">VCE exam favourite · numerical methods</div>', None, ""),
  (0, "pen", '<div class="pen huge">x³ + x − 3 = 0</div>', "x cubed", ""),
  (1, "up",  '<div class="mid">No rational roots. No easy formula.</div>', "Nothing works", ""),
  (1, "stamp", '<div class="tag">x = ?</div>', "no nice root", ""),
  (2, "up",  '<div class="big gap">' + hl('x ≈ 1.21341') + '</div>', "five decimal places", ""),
  (2, "up",  '<div class="mono">Bisection · Newton\'s method</div>', "Newton's method", ""),]))
SCENES.append(dict(padtop=130, beats=["A root of f of x is where the graph crosses the x axis. Let f of x equal x cubed, plus x, minus three.", "f of one is one, plus one, minus three, which is negative one. f of two is eight, plus two, minus three, which is seven.", "One value is negative and the other is positive. The graph is continuous, with no gaps, so it must cross zero somewhere between one and two.", "That sign change is the starting point. Now we just need to narrow it down."],
  label="The idea", right=graph("g1", 580, 540, (0, 2.2), (-4, 8), [(f, "ink")], points=[(1, -1), (2, 7)]), right_beat=2, right_at="continuous", els=[
  (0, "up",  '<div class="mono">The idea · look for a sign change</div>', None, ""),
  (0, "pen", '<div class="pen huge">f(x) = x³ + x − 3</div>', "Let f of x", ""),
  (1, "pen", '<div class="wl">' + num(1) + '<span class="pen">f(1) = 1 + 1 − 3 = −1</span></div>', "f of one", ""),
  (1, "pen", '<div class="wl">' + num(2) + '<span class="pen">f(2) = 8 + 2 − 3 = 7</span></div>', "f of two", ""),
  (2, "up",  '<div class="res">' + TICK + '<span class="sm">sign change ⇒ ' + hl('root between 1 and 2') + '</span></div>', "must cross zero", ""),]))
SCENES.append(dict(padtop=120, beats=["Method one: bisection. Halve the interval, and keep the half where the sign changes.", "The midpoint of one and two is one point five. f of one point five is positive, about one point eight eight. So the sign change is between one and one point five.", "Halve again: one point two five. f of one point two five is about positive zero point two. So the root is between one and one point two five.", "Again: one point one two five. f is about negative zero point four five, negative this time. So the root is between one point one two five and one point two five.", "Each step halves the interval. Once you have a sign change it always works, but it's slow. After three steps, the interval is still one eighth wide."],
  label="Method 1: bisection", els=[
  (0, "up",  '<div class="mono">Method 1 · bisection</div>', None, ""),
  (0, "up",  '<div class="mid">Start: f(1) &lt; 0, f(2) &gt; 0</div>', "Halve the interval", ""),
  (1, "pen", '<div class="wl">' + num(1) + '<span class="pen">f(1.5) ≈ 1.88 &gt; 0 → [1, 1.5]</span></div>', "about one point eight eight", ""),
  (2, "pen", '<div class="wl">' + num(2) + '<span class="pen">f(1.25) ≈ 0.20 &gt; 0 → [1, 1.25]</span></div>', "about positive", ""),
  (3, "pen", '<div class="wl">' + num(3) + '<span class="pen">f(1.125) ≈ −0.45 &lt; 0 → [1.125, 1.25]</span></div>', "negative this time", ""),
  (4, "up",  '<div class="res">' + TICK + '<span class="sm">Always works, but slow: ' + hl('half the width each step') + '</span></div>', "Each step halves", ""),]))
SCENES.append(dict(padtop=120, beats=["Method two: Newton's method. Instead of halving, it follows the tangent.", "Start with a guess, x zero. Draw the tangent to the curve there, and see where it hits the x axis. That's your next guess, x one, and it's usually much closer.", "The tangent at x zero has gradient f dashed of x zero. Its equation is y minus f of x zero equals f dashed of x zero, times x minus x zero.", "Set y equal to zero and solve for x. That gives Newton's formula: x one equals x zero, minus f of x zero, over f dashed of x zero.", "Then repeat. Each new guess comes from the last one: x n plus one equals x n, minus f of x n, over f dashed of x n."],
  label="Method 2: Newton's method", right=graph("g2", 580, 540, (0.6, 2), (-3, 6), [(f, "ink"), (lambda x: 4 * x - 5, "maroon")], points=[(1, -1), (1.25, 0)]), right_beat=1, right_at="Draw the tangent", els=[
  (0, "up",  '<div class="mono">Method 2 · Newton\'s method</div>', None, ""),
  (1, "up",  '<div class="sm">Follow the tangent down to the x axis</div>', "Draw the tangent", ""),
  (2, "pen", '<div class="wl">' + num(1) + '<span class="pen">Tangent: y − f(x₀) = f′(x₀)(x − x₀)</span></div>', "Its equation", ""),
  (3, "pen", '<div class="wl">' + num(2) + '<span class="pen">y = 0 ⇒ x₁ = x₀ − f(x₀) ÷ f′(x₀)</span></div>', "Set y", ""),
  (4, "up",  '<div class="big gap">' + hl('xₙ₊₁ = xₙ − ' + frac('f(xₙ)', 'f′(xₙ)')) + '</div>', "Then repeat", ""),]))
SCENES.append(dict(padtop=90, beats=["Back to x cubed, plus x, minus three, equals zero. f dashed of x is three x squared, plus one. Start at x zero equals one.", "x one is one, minus negative one over four, which is one point two five.", "Next, f of one point two five is zero point two zero three one two five, and f dashed is five point six eight seven five. So x two is about one point two one four three.", "One more, keeping the full value of x two. f of x two is about zero point zero zero four seven, and f dashed is about five point four two. So x three is about one point two one three four one.", "To be sure of five decimal places, do one more step. x four also rounds to one point two one three four one, so it has settled. The root is x approximately equal to one point two one three four one."],
  label="Back to the opening question", els=[
  (0, "pen", '<div class="pen huge">x³ + x − 3 = 0</div>', "Back to", ""),
  (0, "pen", '<div class="wl">' + num(1) + '<span class="pen">f′(x) = 3x² + 1,&nbsp; x₀ = 1</span></div>', "f dashed of x", ""),
  (1, "pen", '<div class="wl">' + num(2) + '<span class="pen">x₁ = 1 − (−1)/4 = 1.25</span></div>', "x one is", ""),
  (2, "pen", '<div class="wl">' + num(3) + '<span class="pen">x₂ = 1.25 − 0.203125/5.6875 ≈ 1.2143</span></div>', "So x two is about", ""),
  (3, "pen", '<div class="wl">' + num(4) + '<span class="pen">x₃ ≈ 1.214286 − 0.004738/5.42347 ≈ 1.21341</span></div>', "One more", ""),
  (4, "pen", '<div class="wl">' + num(5) + '<span class="pen">x₄ ≈ 1.21341 → settled to 5 d.p.</span></div>', "x four also", ""),
  (4, "stamp", '<div class="answer">' + hl('x ≈ 1.21341') + '</div>', "The root is", ""),]))
SCENES.append(dict(padtop=90, beats=["Newton's method is fast, but it can fail. Here are the two ways.", "One: if f dashed of x n is zero, you'd divide by zero. The tangent is horizontal, so it never meets the x axis. That happens if you start at, or land on, a turning point.", "Two: a bad starting value can send you the wrong way. Take x cubed, minus two x, plus two, starting at zero.", "f of zero is two, and f dashed of zero is negative two. So x one is zero, minus two over negative two, which is one.", "Then f of one is one, and f dashed of one is one. So x two is one, minus one over one, which is zero. Back where we started! It bounces between zero and one forever, and never finds the root near negative one point seven seven.", "The fix: sketch the graph first, and start close to the root you want."],
  label="When Newton's method fails", right=graph("g3", 560, 540, (-2.5, 2), (-2, 5), [(lambda x: x ** 3 - 2 * x + 2, "ink")], points=[(0, 2), (1, 1), (-1.769, 0)]), right_beat=4, right_at="It bounces", els=[
  (0, "up",  '<div class="mono">When Newton\'s method fails</div>', None, ""),
  (1, "pen", '<div class="wl">' + num(1) + '<span class="pen">f′(xₙ) = 0 → horizontal tangent, no next step</span></div>', "divide by zero", ""),
  (2, "pen", '<div class="mid">f(x) = x³ − 2x + 2,&nbsp; x₀ = 0</div>', "Take x cubed", ""),
  (3, "pen", '<div class="wl">' + num(2) + '<span class="pen">x₁ = 0 − 2/(−2) = 1</span></div>', "which is one", ""),
  (4, "pen", '<div class="wl">' + num(3) + '<span class="pen">x₂ = 1 − 1/1 = 0 &nbsp;↻</span></div>', "Back where", ""),
  (5, "up",  '<div class="res">' + TICK + '<span class="sm">Fix: ' + hl('sketch first, start near the root') + '</span></div>', "The fix", ""),]))
SCENES.append(dict(padtop=140, beats=["Some courses, like VCE Methods, ask for Newton's method as pseudocode.", "Define a function that takes f, its derivative, a starting value, and the number of steps.", "Set x to the starting value. Then loop: each time round, replace x with x, minus f of x over f dashed of x.", "When the loop finishes, return x. You can also loop until f of x is close enough to zero, instead of using a fixed number of steps."],
  label="Pseudocode", els=[
  (0, "up",  '<div class="mono">Pseudocode · Newton\'s method</div>', None, ""),
  (1, "pen", '<div class="wl"><span class="pen">define newton(f, df, x0, n)</span></div>', "Define a function", ""),
  (2, "pen", '<div class="wl"><span class="pen">&nbsp;&nbsp;&nbsp;&nbsp;x ← x0</span></div>', "Set x", ""),
  (2, "pen", '<div class="wl"><span class="pen">&nbsp;&nbsp;&nbsp;&nbsp;for i from 1 to n</span></div>', "Then loop", ""),
  (2, "pen", '<div class="wl"><span class="pen">&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;x ← x − f(x) / df(x)</span></div>', "replace x", ""),
  (3, "pen", '<div class="wl"><span class="pen">&nbsp;&nbsp;&nbsp;&nbsp;end for</span></div>', "When the loop", ""),
  (3, "pen", '<div class="wl"><span class="pen">&nbsp;&nbsp;&nbsp;&nbsp;return x</span></div>', "return x", ""),]))
SCENES.append(dict(padtop=120, beats=["Now, the mistakes that cost marks.", "Mistake one. Adding instead of subtracting. From x zero equals one, students write one, plus negative one over four, and get zero point seven five.", "The formula always subtracts f over f dashed. One, minus negative one over four, is one point two five.", "Mistake two. Rounding too early. Round x two to one point two one, and the next step gives one point two one three four two. That's wrong in the fifth decimal place, and we wanted five.", "Keep the full calculator value at every step, using the Ans button on your calculator, and only round at the end. That gives one point two one three four one."],
  label="Mistakes that cost marks", layout="mistakes", els=[
  (0, "up",  '<div class="mid mr">Mistakes that cost marks</div>', None, ""),
  (1, "up",  '<div class="mono gap">Mistake 1 · the sign in the formula</div>', None, ""),
  (1, "pen", '<div class="mrow"><div class="wrong">' + CROSS + '<span class="pen">' + strike('x₁ = 1 + (−1)/4 = 0.75') + '</span></div></div>', "students write", ""),
  (2, "pen", '<div class="mrow"><div class="right">' + TICK + '<span class="pen">x₁ = 1 − (−1)/4 = 1.25</span></div></div>', "always subtracts", ""),
  (3, "up",  '<div class="mono gap">Mistake 2 · rounding too early</div>', None, ""),
  (3, "pen", '<div class="mrow"><div class="wrong">' + CROSS + '<span class="pen">' + strike('x₂ ≈ 1.21 ⇒ x₃ ≈ 1.21342') + '</span></div></div>', "Round x two", ""),
  (4, "pen", '<div class="mrow"><div class="right">' + TICK + '<span class="pen">full values ⇒ x₃ ≈ 1.21341</span></div></div>', "only round at the end", ""),]))
SCENES.append(dict(padtop=0, beats=["Here's an exam style question to finish. Use Newton's method with f of x equals x squared, minus five, and x zero equals two, to find x two. Give your answer to four decimal places.", "Pause the video and have a go first.", "Welcome back. f dashed of x is two x.", "x one equals two, minus f of two over f dashed of two. f of two is four minus five, which is negative one, and f dashed of two is four. So x one is two plus a quarter, which is two point two five.", "x two equals two point two five, minus f of two point two five, over f dashed of two point two five. f of two point two five is zero point zero six two five, and f dashed is four point five.", "So x two is two point two five, minus zero point zero six two five over four point five. That's two point two three six one one and so on, which is two point two three six one, to four decimal places.", "And the exact root of x squared minus five is the square root of five, which is also two point two three six one, to four decimal places. Two steps, four correct decimal places."],
  label="Exam-style question", pause=1, els=[
  (0, "up",  '<div class="qbox"><span class="tag small">Exam-style</span><span class="qtext">f(x) = x² − 5, x₀ = 2. Use Newton\'s method to find x₂, correct to 4 decimal places.</span></div>', None, ""),
  (2, "pen", '<div class="wl s">' + num(1) + '<span class="pen">f′(x) = 2x</span></div>', "f dashed of x is two x", ""),
  (3, "pen", '<div class="wl s">' + num(2) + '<span class="pen">x₁ = 2 − (−1)/4 = 2.25</span></div>', "So x one", ""),
  (4, "pen", '<div class="wl s">' + num(3) + '<span class="pen">f(2.25) = 0.0625,&nbsp; f′(2.25) = 4.5</span></div>', "f of two point two five is", ""),
  (5, "pen", '<div class="wl s">' + num(4) + '<span class="pen">x₂ = 2.25 − 0.0625/4.5 ≈</span><span class="pen ans">' + hl('2.2361') + '</span></div>', "So x two", ""),
  (6, "up",  '<div class="res s">' + TICK + '<span class="sm">√5 ≈ 2.2361 · two steps, 4 decimal places</span></div>', "square root of five", ""),]))
SCENES.append(dict(padtop=150, beats=["So, numerical methods in one line. Find a sign change. Bisection halves the interval: slow but sure. Newton's method follows the tangent: fast, but check your starting value.", "Next up is differentiating polynomials with the power rule.", "And if you want more practice questions like these, the Show Your Working study guide for your course is linked below. See you in the next one."],
  label="Summary", layout="center", els=[
  (0, "up",  '<div class="big">' + hl('xₙ₊₁ = xₙ − ' + frac('f(xₙ)', 'f′(xₙ)')) + '</div>', None, ""),
  (0, "up",  '<div class="srow"><span class="eq">Sign change</span><span class="sm">a root lies in between</span></div>', "Find a sign change", ""),
  (0, "up",  '<div class="srow"><span class="eq pn">Bisection</span><span class="sm">halve the interval: slow but sure</span></div>', "Bisection halves", ""),
  (0, "up",  '<div class="srow"><span class="eq mr">Newton</span><span class="sm">follow the tangent: fast, check x₀</span></div>', "follows the tangent", ""),
  (1, "stamp", '<div class="tag gap">Next up: Differentiating polynomials →</div>', None, ""),]))

# --- packaging -------------------------------------------------------------
YT = dict(
    title="Bisection and Newton's Method: Roots to 5 Decimal Places",
    hook="How to find roots numerically with the bisection method and Newton's method: the formula x(n+1) = x(n) − f(x(n))/f'(x(n)), where it comes from, when Newton's method fails, and how to write it as pseudocode.",
    chapters=["The equation you can't factorise", "The idea: a sign change", "Method 1: bisection", "Method 2: Newton's method formula",
              "Back to the equation: three Newton steps", "When Newton's method fails", "Newton's method as pseudocode",
              "Common mistakes that cost marks", "Exam-style question", "Summary"],
    covered=["Locating a root with a sign change",
             "The bisection method",
             "Newton's method: deriving the formula from the tangent line",
             "Why Newton's method can fail: f'(x) = 0 or a poor starting value",
             "Writing Newton's method as pseudocode",
             "Sign and rounding mistakes that cost marks"],
    assumes="derivatives and the equation of a tangent",
    problems=[(2, "Use bisection on x³ + x − 3 = 0, starting with the interval [1, 2]."), (4, "Use Newton's method with x₀ = 1 to solve x³ + x − 3 = 0."),
              (5, "Show Newton's method fails for x³ − 2x + 2 = 0 with x₀ = 0."),
              (8, "f(x) = x² − 5, x₀ = 2. Use Newton's method to find x₂, correct to 4 decimal places.")],
    tags=["newton's method", "newton raphson method", "bisection method", "numerical methods", "finding roots numerically",
          "newton's method formula", "newton's method pseudocode", "VCE methods newton's method"],
    hashtags=["maths", "newtonsmethod", "calculus"],
)
THUMB = dict(title_a="NEWTON'S", title_b="METHOD", pen="x³ + x − 3 = 0",
             head="FOLLOW THE<br><span class=\"hlwrap\">TANGENT<b></b></span>",
             stamp_big="f ÷ f′", stamp_small="≈ 1.21341")
SHORTS = [dict(title="Solve it to 5 decimal places (Newton's method)", scenes=[0, 4], caption_hook="Can't factorise it? Follow the tangent.")]
