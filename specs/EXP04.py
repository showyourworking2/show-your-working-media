"""Solving equations with logarithms (EXP04)."""
import math
from lib import graph, TICK, CROSS, hl, strike, frac, num

ID = "EXP04"
TITLE = "Solving equations with logarithms"
FOOTER = "Exponentials & logs"

def L(n, t, c="wl"): return '<div class="%s">' % c + num(n) + '<span class="pen">' + t + '</span></div>'
def E(t): return '<div class="pen huge">' + t + '</div>'
def M(t): return '<div class="mono">' + t + '</div>'

SCENES = []
SCENES.append(dict(padtop=150, beats=[
    "Solve this. Log base two of x, plus log base two of x minus two, equals three.",
    "Lots of students write down two answers, x equals four and x equals negative two, and move on. That costs a mark.",
    "Only one of those works. By the end of this video you'll know which one, and exactly why."],
  label="The hook", layout="center", els=[
  (0, "up",  M('Solve for x'), None, ""),
  (0, "pen", E('log₂x + log₂(x − 2) = 3'), "Log base two of x", ""),
  (1, "pen", '<div class="pen mr">' + strike('x = 4 or x = −2') + '</div>', "two answers", ""),
  (2, "stamp", '<div class="tag">Only one works.</div>', "Only one", ""),]))
SCENES.append(dict(padtop=130, beats=[
    "A logarithm answers one question. What power do I need?",
    "Two to the power of five is thirty two. So log base two of thirty two is five. It's the same fact, written two ways.",
    "In general, a to the x equals b means x equals log base a of b.",
    "And here's the catch that matters. A positive base to any power is always positive. So you can only take the log of a positive number."],
  label="The idea", layout="center", els=[
  (0, "up",  '<div class="mid">What power do I need?</div>', None, ""),
  (1, "pen", E('2⁵ = 32 ⇔ log₂32 = 5'), "Two to the power", ""),
  (2, "up",  '<div class="big gap">' + hl('aˣ = b ⇔ x = logₐb') + '</div>', "In general", ""),
  (3, "pen", '<div class="pen mr">logₐ(x) needs x &gt; 0</div>', "only take the log", ""),]))
SCENES.append(dict(padtop=110, beats=[
    "First type. The unknown is in the power. Solve three to the x equals twenty.",
    "Three squared is nine and three cubed is twenty seven, so we expect an answer between two and three.",
    "Take log base ten of both sides. The power law brings the x out the front.",
    "So x equals log twenty, divided by log three.",
    "On the calculator that's about two point seven two seven. Right where we expected."],
  label="Unknown in the power", els=[
  (0, "up",  M('Example 1 · different bases'), None, ""),
  (0, "pen", E('3ˣ = 20'), "Solve three", ""),
  (1, "up",  '<div class="sm">3² = 9 and 3³ = 27, so 2 &lt; x &lt; 3</div>', "expect an answer", ""),
  (2, "pen", L(1, 'log(3ˣ) = log 20'), "Take log", ""),
  (2, "pen", L(2, 'x log 3 = log 20'), "power law", ""),
  (3, "pen", L(3, 'x = ' + frac('log 20', 'log 3')), "divided by", ""),
  (4, "up",  '<div class="res">' + TICK + '<span class="sm">x ≈ 2.727</span></div>', "two point seven two seven", ""),]))
SCENES.append(dict(padtop=120, beats=[
    "A slightly harder one. Five to the two x minus one equals forty.",
    "Take logs of both sides, and bring the whole power down, in brackets.",
    "Divide by log five. So two x minus one equals log forty over log five, which is about two point two nine two.",
    "Add one, then divide by two. x is about one point six four six.",
    "Keep the full calculator value until the very last step, or your third decimal place can drift."],
  label="A power with working", els=[
  (0, "up",  M('Example 2'), None, ""),
  (0, "pen", E('5²ˣ⁻¹ = 40'), "Five to the", ""),
  (1, "pen", L(1, '(2x − 1) log 5 = log 40'), "bring the whole", ""),
  (2, "pen", L(2, '2x − 1 = ' + frac('log 40', 'log 5') + ' ≈ 2.292'), "Divide by", ""),
  (3, "pen", L(3, 'x ≈ ' + hl('1.646')), "Add one", ""),
  (4, "up",  '<div class="sm">Round only at the end.</div>', "Keep the full", ""),]))
SCENES.append(dict(padtop=120, beats=[
    "Second type. The unknown is inside the log. Log base three of two x plus one equals two.",
    "Flip it into power form. Three squared equals two x plus one.",
    "So nine equals two x plus one, and x equals four.",
    "Always check. Two times four plus one is nine, which is positive. So the answer is allowed."],
  label="Unknown inside the log", els=[
  (0, "up",  M('Example 3'), None, ""),
  (0, "pen", E('log₃(2x + 1) = 2'), "Log base three", ""),
  (1, "pen", L(1, '3² = 2x + 1'), "Three squared", ""),
  (2, "pen", L(2, '2x = 8 ⇒ x = ' + hl('4')), "nine equals", ""),
  (3, "up",  '<div class="res">' + TICK + '<span class="sm">2(4) + 1 = 9 &gt; 0, allowed</span></div>', "Always check", ""),]))
SCENES.append(dict(padtop=40, beats=[
    "Back to the question from the start. Two logs added together, with the same base.",
    "The log law says adding logs means multiplying what's inside. So log base two of x times x minus two, equals three.",
    "Now flip to power form. x times x minus two equals two cubed, which is eight.",
    "Rearrange. x squared, minus two x, minus eight, equals zero.",
    "Factorise. x minus four, times x plus two. So x equals four, or x equals negative two.",
    "Now check the original logs. If x is negative two, you'd be taking the log of a negative number. That's impossible, so we reject it. The only solution is x equals four."],
  label="Back to the hook", els=[
  (0, "up",  M('Back to the question'), None, ""),
  (0, "pen", E('log₂x + log₂(x − 2) = 3'), "Two logs", ""),
  (1, "pen", L(1, 'log₂(x(x − 2)) = 3', "wl s"), "adding logs", ""),
  (2, "pen", L(2, 'x(x − 2) = 2³ = 8', "wl s"), "power form", ""),
  (3, "pen", L(3, 'x² − 2x − 8 = 0', "wl s"), "Rearrange", ""),
  (4, "pen", L(4, '(x − 4)(x + 2) = 0', "wl s"), "Factorise", ""),
  (5, "stamp", '<div class="answer">' + hl('x = 4 only') + '</div>', "only solution", ""),]))
SCENES.append(dict(padtop=120, beats=[
    "Now the mistakes that cost marks.",
    "Mistake one. Writing log x, plus log of x minus two, as log of two x minus two.",
    "Adding logs multiplies the insides. It never adds them. So it's the log of x times x minus two.",
    "Mistake two. Two times three to the x equals fifty four, turned into six to the x.",
    "The power only belongs to the three. Divide by two first. Three to the x equals twenty seven, so x equals three."],
  label="Mistakes that cost marks", layout="mistakes", els=[
  (0, "up",  '<div class="mid mr">Mistakes that cost marks</div>', None, ""),
  (1, "up",  '<div class="mono gap">Mistake 1 · adding logs</div>', None, ""),
  (1, "pen", '<div class="mrow"><div class="wrong">' + CROSS + '<span class="pen">' + strike('log x + log(x − 2) = log(2x − 2)') + '</span></div></div>', "Writing log x", ""),
  (2, "pen", '<div class="mrow"><div class="right">' + TICK + '<span class="pen">= log(x(x − 2))</span></div></div>', "multiplies the insides", ""),
  (3, "up",  '<div class="mono gap">Mistake 2 · the number out the front</div>', None, ""),
  (3, "pen", '<div class="mrow"><div class="wrong">' + CROSS + '<span class="pen">' + strike('2 · 3ˣ = 54 → 6ˣ = 54') + '</span></div></div>', "six to the x", ""),
  (4, "pen", '<div class="mrow"><div class="right">' + TICK + '<span class="pen">3ˣ = 27 ⇒ x = 3</span></div></div>', "Divide by two", ""),]))
SCENES.append(dict(padtop=20, beats=[
    "Here's an exam style question to finish. Solve four to the x, minus six times two to the x, plus eight, equals zero.",
    "Pause the video and have a go first.",
    "Welcome back. Four to the x is the same as two to the x, all squared. So this is a quadratic in disguise.",
    "Let u equal two to the x. Then u squared, minus six u, plus eight, equals zero.",
    "Factorise. u minus two, times u minus four. So u is two, or u is four.",
    "Now go back to x. Two to the x equals two gives x equals one. Two to the x equals four gives x equals two.",
    "Both work. There's no log of a negative here, because two to the x is always positive."],
  label="Exam-style question", pause=1, els=[
  (0, "up",  '<div class="qbox"><span class="tag small">Exam-style</span><span class="qtext">Solve 4ˣ − 6 · 2ˣ + 8 = 0.</span></div>', None, ""),
  (2, "pen", L(1, '4ˣ = (2ˣ)²', "wl s"), "all squared", ""),
  (3, "pen", L(2, 'u = 2ˣ: u² − 6u + 8 = 0', "wl s"), "Let u", ""),
  (4, "pen", L(3, '(u − 2)(u − 4) = 0 ⇒ u = 2 or 4', "wl s"), "Factorise", ""),
  (5, "pen", L(4, '2ˣ = 2 or 2ˣ = 4', "wl s"), "go back", ""),
  (5, "pen", L(5, hl('x = 1 or x = 2'), "wl s"), "gives x equals two", ""),
  (6, "up",  '<div class="res s">' + TICK + '<span class="sm">both solutions valid</span></div>', "Both work", ""),]))
SCENES.append(dict(padtop=170, beats=[
    "So here's the plan. Unknown in the power, take logs. Unknown inside a log, flip to power form. And always check that every log has a positive number inside.",
    "Next in the playlist is exponential functions and their graphs.",
    "And if you want more practice questions like these, the Show Your Working study guide for your course is linked below. See you in the next one."],
  label="Summary", layout="center", els=[
  (0, "up",  '<div class="srow"><span class="eq">in the power</span><span class="sm">take logs</span></div>', "Unknown in the power", ""),
  (0, "up",  '<div class="srow"><span class="eq pn">inside a log</span><span class="sm">use power form</span></div>', "Unknown inside", ""),
  (0, "up",  '<div class="big">' + hl('check: inside &gt; 0') + '</div>', "always check", ""),
  (1, "stamp", '<div class="tag gap">Next up: Exponential graphs →</div>', None, ""),]))

YT = dict(
    title="Log Equations: Why x = −2 Gets Rejected",
    hook="How to solve exponential equations and log equations: taking logs of both sides, converting to power form, using log laws, and checking for invalid solutions.",
    chapters=["One answer or two?", "What a logarithm means", "Unknown in the power", "A harder power", "Unknown inside the log",
              "Back to the hook: reject x = −2", "Common mistakes that cost marks", "Exam-style hidden quadratic", "Summary"],
    covered=["Solving aˣ = b using logarithms", "Converting log equations into power form",
             "Using log laws to combine logs", "Rejecting solutions that give the log of a non-positive number",
             "Solving a hidden quadratic in 2ˣ"],
    assumes="index laws and the log laws",
    problems=[(2, "Solve 3ˣ = 20."), (3, "Solve 5²ˣ⁻¹ = 40."), (4, "Solve log₃(2x + 1) = 2."),
              (5, "Solve log₂x + log₂(x − 2) = 3."), (7, "Solve 4ˣ − 6 · 2ˣ + 8 = 0.")],
    tags=["logarithms", "solving log equations", "solving exponential equations", "log laws", "invalid solutions logs",
          "exponential equations with logs", "hidden quadratic", "change of base"],
    hashtags=["maths", "logarithms", "exponentials"],
)
THUMB = dict(title_a="LOG ", title_b="EQUATIONS", pen="log₂x + log₂(x − 2) = 3",
             head="ONE <span class=\"hlwrap\">ANSWER<b></b></span><br>OR TWO?", stamp_big="x > 0", stamp_small="check it")
SHORTS = [dict(title="Why x = −2 is not a solution", scenes=[0, 5], caption_hook="Two answers? Only one works.")]
