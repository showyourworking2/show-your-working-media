"""Direct and inverse variation (ALG10)."""
import math
from lib import TICK, CROSS, hl, strike, num, frac, table

def L(n, t, c="wl"): return '<div class="%s">' % c + num(n) + '<span class="pen">' + t + '</span></div>'
def P(t, c="pen huge"): return '<div class="%s">%s</div>' % (c, t)
def head(t): return '<div class="mono">%s</div>' % t
def big(t): return '<div class="big gap">' + hl(t) + '</div>'
def tag(t): return '<div class="tag gap">%s</div>' % t
def ans(t): return '<div class="answer">' + hl(t) + '</div>'
def wrong(t): return '<div class="mrow"><div class="wrong">' + CROSS + '<span class="pen">' + strike(t) + '</span></div></div>'
def right(t): return '<div class="mrow"><div class="right">' + TICK + '<span class="pen">' + t + '</span></div></div>'
def q(t): return '<div class="qbox"><span class="tag small">Exam-style</span><span class="qtext">' + t + '</span></div>'
MH = '<div class="mid mr">Mistakes that cost marks</div>'
NEXT = "If you want more practice questions like these, the Show Your Working study guide for your course is linked below. See you in the next one."

ID = "ALG10"
TITLE = "Direct and inverse variation"
FOOTER = "Algebra"

def graphs():
    ink = "#1F3A7A"
    def axes(x, label):
        return (f'<path d="M{x},20 L{x},250 L{x+330},250" fill="none" stroke="#222" stroke-width="3"/>'
                f'<text x="{x+165}" y="295" text-anchor="middle" font-size="34" font-weight="700" fill="{ink}">{label}</text>')
    curve = " ".join(f"{460 + t*40:.1f},{250 - 220/t:.1f}" for t in [1 + i*0.25 for i in range(29)])
    return ('<svg width="820" height="310" viewBox="0 0 820 310">' + axes(40, "y = kx") + axes(460, "y = k/x")
            + f'<path d="M40,250 L360,50" stroke="{ink}" stroke-width="6" fill="none"/>'
            + f'<polyline points="{curve}" stroke="{ink}" stroke-width="6" fill="none"/></svg>')

SCENES = []
SCENES.append(dict(padtop=110, beats=[
    "Four painters can paint a school in six days. The head of the school wants it done sooner, so she hires eight painters instead.",
    "Does it now take twelve days?",
    "No. Twice as many painters means half the time, so it takes three days. Some quantities grow together and others pull in opposite directions. By the end of this video you'll tell them apart and solve both."],
  label="The hook", layout="center", els=[
  (0, "up",  head("Four painters take six days"), None, ""),
  (0, "pen", P("8 painters = ? days"), "hires eight", ""),
  (1, "pen", P("12 days ?", "pen"), "twelve days", ""),
  (2, "stamp", '<div class="tag">Half the time.</div>', "half the time", ""),
  (2, "up",  big('3 days'), "takes three days", ""),]))
SCENES.append(dict(padtop=90, beats=[
    "First, direct variation. Here y is always the same multiple of x. We write y equals k x, and k is called the constant of variation.",
    "Say five litres of fuel costs ten dollars.",
    "Ten equals k times five, so k is two.",
    "Now thirty five litres costs two times thirty five, which is seventy dollars."],
  label="Direct variation", layout="center", els=[
  (0, "up",  head("Direct variation"), None, ""),
  (0, "pen", P("y = kx"), "y equals k x", ""),
  (1, "pen", P("5 L costs $10", "pen"), "five litres", ""),
  (2, "pen", P("10 = k × 5 &nbsp; so k = 2", "pen"), "so k is two", ""),
  (3, "up",  big('35 L costs $70'), "seventy dollars", ""),]))
SCENES.append(dict(padtop=90, beats=[
    "Next, inverse variation. This time y equals k divided by x. As one goes up, the other comes down, and their product stays the same.",
    "For the painters, the number of painters times the number of days is constant.",
    "Four times six is twenty four, so k is twenty four. That's twenty four painter days of work.",
    "Eight painters need twenty four divided by eight, which is three days. Twelve painters would need just two."],
  label="Inverse variation", layout="center", els=[
  (0, "up",  head("Inverse variation"), None, ""),
  (0, "pen", P("y = " + frac("k", "x")), "k divided by x", ""),
  (1, "pen", P("painters × days = k", "pen"), "times the number", ""),
  (2, "pen", P("k = 4 × 6 = 24"), "Four times six", ""),
  (3, "up",  big('24 ÷ 8 = 3 days'), "Eight painters", ""),]))
SCENES.append(dict(padtop=70, beats=[
    "You can also spot each type on a graph.",
    "Direct variation is a straight line that passes through the origin.",
    "Inverse variation is a curve called a hyperbola. It gets close to both axes, but never touches them.",
    "In a table, check the ratio y over x for direct variation, and the product x times y for inverse variation."],
  label="Graphs and tables", layout="center", els=[
  (0, "up",  head("Recognising variation"), None, ""),
  (1, "up",  graphs(), "straight line", ""),
  (3, "pen", P("direct: y ÷ x constant", "pen"), "check the ratio", ""),
  (3, "pen", P("inverse: x × y constant", "pen"), "the product", ""),]))
SCENES.append(dict(padtop=90, beats=[
    "Try a table. When x is two, three and six, y is eighteen, twelve and six.",
    "Multiply each pair. Two times eighteen is thirty six. So is three times twelve, and six times six.",
    "The product never changes, so this is inverse variation.",
    "The rule is y equals thirty six divided by x."],
  label="Which type is it?", layout="center", els=[
  (0, "up",  head("x = 2, 3, 6"), None, ""),
  (0, "pen", P("y = 18, 12, 6"), "y is eighteen", ""),
  (1, "pen", P("2×18 = 3×12 = 6×6 = 36", "pen"), "Multiply each", ""),
  (2, "stamp", tag('inverse'), "inverse variation", ""),
  (3, "up",  big('y = 36 ÷ x'), "The rule is", ""),]))
SCENES.append(dict(padtop=110, beats=[
    "Now, the mistakes that cost marks.",
    "Mistake one. Adding instead of multiplying. Four extra painters does not mean four fewer days.",
    "Mistake two. Using y equals k x for everything. Decide the type first.",
    "Mistake three. Rounding or guessing k. Find k exactly from the pair you're given."],
  label="Mistakes that cost marks", layout="mistakes", els=[
  (0, "up",  MH, None, ""),
  (1, "pen", wrong('days = 6 − 4'), "Adding instead", ""),
  (1, "pen", right('days = 24 ÷ 8'), "fewer days", ""),
  (2, "pen", wrong('always y = kx'), "for everything", ""),
  (2, "pen", right('pick the type first'), "Decide the type", ""),
  (3, "pen", wrong('guess k'), "guessing k", ""),
  (3, "pen", right('k from the given pair'), "Find k exactly", ""),]))
SCENES.append(dict(padtop=0, beats=[
    "Here's an exam style question. y varies inversely with x, and y is fifteen when x is four. Part a. Find the equation. Part b. Find y when x is ten. Part c. Find x when y is two point five.",
    "Pause the video and have a go first.",
    "Welcome back. Part a. y equals k over x, so fifteen equals k over four.",
    "That makes k sixty, and the equation is y equals sixty over x.",
    "Part b. Sixty divided by ten is six.",
    "Part c. Two point five equals sixty over x, so x is sixty divided by two point five, which is twenty four."],
  label="Exam-style question", pause=1, els=[
  (0, "up",  q('y varies inversely with x, and y = 15 when x = 4. (a) Equation. (b) y when x = 10. (c) x when y = 2.5.'), None, ""),
  (2, "pen", L(1, "15 = k ÷ 4", "wl s"), "Part a", ""),
  (3, "pen", L(2, "k = 60, so " + hl("y = 60 ÷ x"), "wl s"), "k sixty", ""),
  (4, "pen", L(3, "y = 60 ÷ 10 = " + hl("6"), "wl s"), "Part b", ""),
  (5, "pen", L(4, "x = 60 ÷ 2.5", "wl s"), "Part c", ""),
  (5, "stamp", ans('x = 24'), "twenty four", ""),]))
SCENES.append(dict(padtop=150, beats=[
    "So, direct means y equals k x, and the ratio stays fixed. Inverse means y equals k over x, and the product stays fixed. Always find k first.",
    NEXT],
  label="Summary", layout="center", els=[
  (0, "up",  '<div class="srow"><span class="eq">↑↑</span><span class="sm">direct: y = kx</span></div>', "direct means", ""),
  (0, "up",  '<div class="srow"><span class="eq pn">↑↓</span><span class="sm">inverse: y = k ÷ x</span></div>', "Inverse means", ""),
  (0, "up",  '<div class="srow"><span class="eq mr">k</span><span class="sm">find it first</span></div>', "find k first", ""),
  (1, "stamp", tag('Practice makes it stick'), None, ""),]))

YT = dict(
    title="Direct and Inverse Variation (y = kx and y = k/x)",
    hook="How to tell direct and inverse variation apart, find the constant k, read graphs and tables, and solve practical problems.",
    chapters=["Painters puzzle", "Direct variation", "Inverse variation", "Graphs and tables",
              "Which type is it?", "Common mistakes that cost marks", "Exam-style question", "Summary"],
    covered=["Direct variation and k", "Inverse variation and k", "Graphs and tables", "Practical problems"],
    assumes="substituting into and rearranging simple equations",
    problems=[(4, "Decide the type of variation from a table."),
              (6, "y varies inversely with x. Find the equation, then y and x.")],
    tags=["direct variation", "inverse variation", "proportion", "constant of variation", "hyperbola",
          "y = kx", "y = k/x", "variation word problems"],
    hashtags=["maths", "algebra", "proportion"],
)
THUMB = dict(title_a="INVERSE ", title_b="VARIATION", pen="4 painters → 6 days",
             head="8 PAINTERS <span class=\"hlwrap\">?<b></b></span>", stamp_big="12?", stamp_small="no!")
SHORTS = [dict(title="Twice the painters, how many days?", scenes=[0, 2],
               caption_hook="Double the painters. What happens to the time?")]
