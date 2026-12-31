"""Logarithms and the log laws (EXP03)."""
from math import sin, cos, pi, log, log2, exp, sqrt
from lib import graph, argand, circ, TICK, CROSS, hl, strike, frac, num

ID = "EXP03"
TITLE = "Logs and the log laws"
FOOTER = "Exponentials & logs"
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

SCENES = []
SCENES.append(dict(padtop=110, label="The hook", layout="center", beats=[
  "What's log base two of eight, plus log base two of four?",
  "Loads of students add the numbers and say log base two of twelve. It looks so reasonable. And it's wrong.",
  "The answer is log base two of thirty two. When you add logs, you multiply. Let me show you why it has to be that way."], els=[
  (0, "up", mono("Algebra · logarithms"), None, ""),
  (0, "pen", P("log₂ 8 + log₂ 4"), "log base two of eight", ""),
  (1, "pen", '<div class="pen big2 gap">' + strike("log₂ 12") + '</div>', "log base two of twelve", ""),
  (2, "stamp", '<div class="tag gap">log₂ 32</div>', "log base two of thirty two", ""),]))
SCENES.append(dict(padtop=70, label="What a log is", beats=[
  "A log is a power. That's the whole idea. Log base two of eight asks, two to what power gives eight? Three. So the log is three.",
  "In general, log base b of x equals n means exactly the same thing as b to the n equals x. The base stays the base. The log is the power.",
  "The base has to be positive and not one. And you can only take the log of a positive number, because b to any power is positive.",
  "Two to remember. Log of one is always zero, because b to the zero is one. And log base b of b is one."], els=[
  (0, "pen", L(1, "log₂ 8 = 3 &nbsp;because&nbsp; 2³ = 8"), "Three. So the log", ""),
  (1, "pen", '<div class="pen big2 gap">' + hl("log<sub>b</sub> x = n ⇔ " + pw("b", "n") + " = x") + '</div>', "log base b of x equals", ""),
  (2, "up", '<div class="sm gap">b &gt; 0, b ≠ 1, and x &gt; 0</div>', "The base has to", ""),
  (3, "pen", L(2, "log<sub>b</sub> 1 = 0, &nbsp;&nbsp;log<sub>b</sub> b = 1"), "Log of one", ""),]))
SCENES.append(dict(padtop=80, label="Example 1 · find the log", beats=[
  "Example one. Find each log without a calculator. First, log base three of eighty one.",
  "Three to what power is eighty one? Three to the four. So it's four.",
  "Next, log base two of one eighth. One eighth is two to the negative three. So it's negative three. A log can be negative. What you take the log of can't be.",
  "Last, log base nine of twenty seven. Call it n. Nine to the n is twenty seven. Write both in base three. Three to the two n is three cubed.",
  "So two n is three, and n is three over two."], els=[
  (0, "pen", L(1, "log₃ 81"), "log base three", ""),
  (1, "up", res("3⁴ = 81, so <b>4</b>", "res s"), "So it's four", ""),
  (2, "pen", L(2, "log₂ (1/8)"), "log base two of", ""),
  (2, "up", res(pw("2", "−3") + " = 1/8, so <b>−3</b>", "res s"), "So it's negative three", ""),
  (3, "pen", L(3, "log₉ 27 = n: &nbsp;" + pw("9", "n") + " = 27 ⇒ " + pw("3", "2n") + " = 3³"), "Call it n", ""),
  (4, "up", res("n = <b>3/2</b>", "res s"), "So two n", ""),]))
SCENES.append(dict(padtop=60, label="The log laws", beats=[
  "Because logs are powers, the log laws are just the index laws in disguise.",
  "Say x is b to the m, and y is b to the n. Multiply them, and you add the powers. x y is b to the m plus n.",
  "So the log of x y is m plus n, which is log x plus log y. That's the product law.",
  "Divide, and you subtract powers. So the log of x over y is log x minus log y.",
  "Raise to a power, and the powers multiply. So the log of x to the p is p times log x. The power hops out the front.",
  "All of these need the same base, and x and y positive."], els=[
  (1, "pen", L(1, "x = " + pw("b", "m") + ", y = " + pw("b", "n") + ": &nbsp;xy = " + pw("b", "m + n")), "Say x is", ""),
  (2, "up", res("log<sub>b</sub>(xy) = log<sub>b</sub> x + log<sub>b</sub> y"), "So the log of x y", ""),
  (3, "up", res("log<sub>b</sub>(x/y) = log<sub>b</sub> x − log<sub>b</sub> y"), "So the log of x over", ""),
  (4, "up", res("log<sub>b</sub>(" + pw("x", "p") + ") = p log<sub>b</sub> x"), "So the log of x to", ""),
  (5, "up", '<div class="sm gap">Same base, x &gt; 0, y &gt; 0.</div>', "All of these", ""),]))
SCENES.append(dict(padtop=80, label="Example 2 · combine the logs", beats=[
  "Example two. Simplify two log base five of ten, minus log base five of four.",
  "Get rid of the number in front first. The two goes back up as a power. Log base five of ten squared. That's log base five of one hundred.",
  "Same base, and we're subtracting, so divide. One hundred over four is twenty five.",
  "Log base five of twenty five. Five squared is twenty five, so the answer is two.",
  "Always in that order. Powers up first, then combine."], els=[
  (0, "pen", P("2 log₅ 10 − log₅ 4", "pen big2"), "two log base five", ""),
  (1, "pen", L(1, "= log₅ 100 − log₅ 4"), "That's log base", ""),
  (2, "pen", L(2, "= log₅ (100/4) = log₅ 25"), "One hundred over", ""),
  (3, "up", res("= <b>2</b>"), "so the answer", ""),
  (4, "up", '<div class="sm gap">' + hl("Powers up first, then combine.") + '</div>', "Powers up first", ""),]))
SCENES.append(dict(padtop=70, label="Example 3 · change of base", beats=[
  "What if the numbers aren't nice? Log base two of ten. Two to what power is ten? Somewhere between three and four.",
  "Use change of base. Log base b of x equals log x over log b, in any new base c you like. Ten and e are on your calculator.",
  "Here's why it works. Let n be log base b of x. Then b to the n is x. Take the log of both sides, and n log b equals log x. Divide by log b.",
  "So log base two of ten is log ten over log two, in base ten. That's one over zero point three zero one. About three point three two.",
  "It works without a calculator too. Log base eight of thirty two, in base two, is five over three."], els=[
  (0, "pen", '<div class="pen big2">log₂ 10 = ?</div>', "Log base two of ten", ""),
  (1, "pen", '<div class="pen">' + hl("log<sub>b</sub> x = " + frac("log<sub>c</sub> x", "log<sub>c</sub> b")) + '</div>', "Log base b of x equals", ""),
  (2, "pen", L(1, pw("b", "n") + " = x ⇒ n log b = log x", "wl s"), "Then b to the n", ""),
  (3, "up", res("log₂ 10 = log₁₀ 10 ÷ log₁₀ 2 ≈ <b>3.32</b>", "res s"), "That's one over", ""),
  (4, "up", res("log₈ 32 = log₂ 32 ÷ log₂ 8 = <b>5/3</b>", "res s"), "Log base eight", ""),]))
SCENES.append(dict(padtop=80, label="Back to the hook", beats=[
  "Back to log base two of eight, plus log base two of four. Work each one out.",
  "Two cubed is eight, so that's three. Two squared is four, so that's two. Three plus two is five.",
  "Now, what has a log of five? Two to the five is thirty two. Not twelve. Log base two of twelve is only about three point six.",
  "And thirty two is eight times four. Adding the logs adds the powers, and adding powers means multiplying the numbers."], els=[
  (0, "pen", P("log₂ 8 + log₂ 4", "pen big2"), "log base two of eight", ""),
  (1, "pen", L(1, "= 3 + 2 = 5"), "Three plus two", ""),
  (2, "pen", L(2, "2⁵ = 32"), "Two to the five", ""),
  (3, "up", res("= log₂ (8 × 4) = <b>log₂ 32</b>"), "And thirty two", ""),
  (3, "up", '<div class="sm gap">Add the logs, multiply the numbers.</div>', "and adding powers", ""),]))
SCENES.append(dict(padtop=80, label="Mistakes that cost marks", layout="mistakes", beats=[
  "Now, the mistakes that cost marks.",
  "Mistake one. Mixing up a fraction of logs with the log of a fraction. For log base two of eight, over log base two of four, students divide the numbers and write log base two of two.",
  "That would be one. But the top is three and the bottom is two. It's three over two. The quotient law is for logs being subtracted, not divided.",
  "Mistake two. Moving the wrong power. Students write log x, all squared, as two log x.",
  "The power only comes out when it's on the x, inside the log. If the whole log is squared, it stays."], els=[
  (0, "up", '<div class="mid mr">Mistakes that cost marks</div>', None, ""),
  (1, "up", '<div class="mono gap" style="text-transform:none">MISTAKE 1 · log₂ 8 ÷ log₂ 4</div>', None, ""),
  (1, "pen", bad("= log₂ 2 = 1"), "students divide", ""),
  (2, "pen", good("= 3 ÷ 2 = 3/2"), "It's three over", ""),
  (3, "up", '<div class="mono gap" style="text-transform:none">MISTAKE 2 · (log x)²</div>', None, ""),
  (3, "pen", bad("= 2 log x"), "as two log", ""),
  (4, "pen", good("only log(x²) = 2 log x, &nbsp;x &gt; 0"), "The power only", ""),]))
SCENES.append(dict(padtop=0, label="Exam-style question", pause=1, beats=[
  "Here's an exam style question. Part a. Log base ten of two is a, and log base ten of three is b. Write log base ten of forty five in terms of a and b. Part b. Solve log base two of x, plus log base four of x, equals six.",
  "Pause the video and have a go first.",
  "Welcome back. Part a. Build forty five out of twos, threes and tens. It's nine times five, and five is ten over two. So it's nine times ten over two.",
  "Split it up. Log nine, plus log ten, minus log two. Log nine is two log three. Log ten is one.",
  "So it's two b plus one minus a.",
  "Part b. The bases are different, so change base four into base two. Log base four of x is log base two of x, over log base two of four. That's half of log base two of x.",
  "So one and a half lots of log base two of x is six. Log base two of x is four.",
  "So x is two to the four. Sixteen. Check it. Four plus two is six."], els=[
  (0, "up", exam("(a) log₁₀ 2 = a and log₁₀ 3 = b. Write log₁₀ 45 in terms of a and b. (b) Solve log₂\u00a0x\u00a0+\u00a0log₄\u00a0x\u00a0=\u00a06."), None, ""),
  (2, "pen", L(1, "45 = 9 × 10 ÷ 2", "wl s"), "So it's nine times", ""),
  (3, "pen", L(2, "2 log₁₀ 3 + log₁₀ 10 − log₁₀ 2", "wl s"), "Log nine, plus", ""),
  (4, "up", res("(a) 2b + 1 − a", "res s"), "So it's two b", ""),
  (5, "pen", L(3, "log₄ x = log₂ x ÷ log₂ 4 = (1/2) log₂ x", "wl s"), "Log base four of x is", ""),
  (6, "pen", L(4, "(3/2) log₂ x = 6 ⇒ log₂ x = 4", "wl s"), "So one and a half", ""),
  (7, "up", res("(b) x = 2⁴ = 16", "res s"), "So x is two", ""),]))
SCENES.append(dict(padtop=130, label="Summary", layout="center", beats=[
  "So, a log is a power. Add logs, and you multiply the numbers. Subtract logs, and you divide. A power inside the log comes out the front. And if the base is awkward, change it.",
  "Next up is the graph of a logarithm.",
  SIGN], els=[
  (0, "up", '<div class="big">' + hl("A log is a power.") + '</div>', None, ""),
  (0, "up", srow("log x + log y", "= log(xy)"), "Add logs", ""),
  (0, "up", srow("log x − log y", "= log(x/y)", "pn"), "Subtract logs", ""),
  (0, "up", srow("log(" + pw("x", "p") + ")", "= p log x", "mr"), "A power inside", ""),
  (1, "stamp", '<div class="tag gap">Next up: Log graphs →</div>', None, ""),]))

YT = dict(title="Log Laws: Why log₂ 8 + log₂ 4 Isn't log₂ 12",
    hook="What a logarithm is and how to use the log laws: evaluating logs without a calculator, the product, quotient and power laws, and the change of base rule.",
    chapters=["The log mistake everyone makes", "What a log actually is", "Example 1: finding logs by hand", "The 3 log laws and why they work", "Example 2: combining logs", "Example 3: change of base",
              "Back to log₂ 8 + log₂ 4", "Common mistakes that cost marks", "Exam-style question", "Summary"],
    covered=["Converting between log form and index form", "Evaluating logs without a calculator", "The product, quotient and power laws", "The change of base rule", "Solving an equation with two different bases"],
    assumes="index laws, including negative and fractional powers",
    problems=[(2, "Find log₃ 81, log₂ (1/8) and log₉ 27 without a calculator."), (4, "Simplify 2 log₅ 10 − log₅ 4."), (5, "Find log₂ 10 to 2 decimal places, and the exact value of log₈ 32."),
              (8, "If log₁₀ 2 = a and log₁₀ 3 = b, write log₁₀ 45 in terms of a and b."), (8, "Solve log₂ x + log₄ x = 6.")],
    tags=["log laws", "logarithms", "logarithm laws", "change of base", "what is a logarithm", "logs explained", "product law logs", "maths methods", "maths advanced"],
    hashtags=["maths", "logarithms", "mathsmethods"])
THUMB = dict(title_a="THE LOG", title_b="LAWS", pen="log₂ 8 + log₂ 4",
    head='ADD LOGS?<br><span class="hlwrap">MULTIPLY<b></b></span>', stamp_big="32", stamp_small="not 12")
SHORTS = [dict(title="Adding logs doesn't add the numbers", scenes=[0, 6], caption_hook="It isn't log base 2 of 12.")]
