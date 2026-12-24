"""Exponential models (General maths) (ALG11)."""
from lib import TICK, CROSS, hl, strike, frac, num, table, plot

ID = "ALG11"
TITLE = "Exponential models (General maths)"
FOOTER = "Algebra"
def L(n, t, c="wl"): return '<div class="%s">' % c + num(n) + '<span class="pen">' + t + '</span></div>'
def P(t, c="pen huge"): return '<div class="%s">%s</div>' % (c, t)
def mono(t): return '<div class="mono">%s</div>' % t
def bad(t): return '<div class="mrow"><div class="wrong">' + CROSS + '<span class="pen">' + strike(t) + '</span></div></div>'
def good(t): return '<div class="mrow"><div class="right">' + TICK + '<span class="pen">' + t + '</span></div></div>'
def srow(a, b, c=""): return '<div class="srow"><span class="eq %s">%s</span><span class="sm">%s</span></div>' % (c, a, b)
SIGN = "And if you want more practice questions like these, the Show Your Working study guide for your course is linked below. See you in the next one."

G = plot("g1", 600, 520, (0, 4), (0, 1100), lines=[(lambda x: 200 * 1.5 ** x, "ink", 0, 4)], points=[(0, 200), (1, 300), (2, 450), (3, 675)], xt=[0, 1, 2, 3, 4], yt=[0, 200, 400, 600, 800, 1000], xlab="x (years)", ylab="y")
D = plot("g2", 600, 520, (0, 6), (0, 32000), lines=[(lambda x: 30000 * 0.85 ** x, "maroon", 0, 6)], points=[(0, 30000), (4, 15660)], xt=[0, 2, 4, 6], yt=[(0, "0"), (10000, "10k"), (20000, "20k"), (30000, "30k")], xlab="t (years)", ylab="value")
SCENES = []
SCENES.append(dict(padtop=100, beats=["A town has two thousand people and grows by five percent a year. What's the population in twenty years?",
    "Many people say five percent times twenty is one hundred percent, so four thousand.",
    "It's actually about five thousand three hundred. Each year's growth is added on top of the last. By the end of this video you'll see why, and how to model it."],
  label="The hook", layout="center", els=[
  (0, "up",  mono("Algebra · exponential models"), None, ""),
  (0, "pen", P("2000 people, +5% a year. In 20 years?"  , "pen big"), "What's the population", ""),
  (1, "pen", P(strike("4000"), "pen huge"), "so four thousand", ""),
  (2, "stamp", '<div class="tag">About 5300.</div>', "about five thousand three hundred", ""),]))
SCENES.append(dict(padtop=80, beats=["An exponential model looks like y equals a times b to the power x.",
    "The number a is the starting value, because b to the power zero is one.",
    "The number b is the growth factor. It's what you multiply by each time x goes up by one.",
    "If b is bigger than one, the quantity grows. If b is between zero and one, it decays."],
  label="The model", els=[
  (0, "up",  mono("The model"), None, ""),
  (0, "pen", P(hl("y = a × b<sup>x</sup>")), "y equals a times b", ""),
  (1, "pen", L(1, "a = starting value"), "starting value", ""),
  (2, "pen", L(2, "b = growth factor, per 1 step of x"), "growth factor", ""),
  (3, "pen", L(3, "b &gt; 1 growth · 0 &lt; b &lt; 1 decay"), "bigger than one", ""),]))
SCENES.append(dict(padtop=50, beats=["Here's a graph of y equals two hundred times one point five to the power x, with x in years.",
    "It starts at two hundred. That's a. Each year, it's multiplied by one point five, which is a fifty percent increase.",
    "So after one year, three hundred. After two years, four hundred and fifty. After three, six hundred and seventy five.",
    "Notice the gaps get bigger each time. That curving upward shape is the sign of exponential growth."],
  label="Example: reading growth", right=G, right_beat=0, right_at="Here's a graph", els=[
  (0, "up",  mono("Example 1"), None, ""),
  (0, "pen", P("y = 200 × 1.5<sup>x</sup>", "pen big"), "two hundred times one point five", ""),
  (1, "pen", L(1, "start 200 · +50% each year"), "It starts at", ""),
  (2, "pen", L(2, "x = 1: 300 · x = 2: 450"), "after one year", ""),
  (2, "pen", L(3, "x = 3: " + hl("675")), "After three", ""),
  (3, "up",  '<div class="sm gap">gaps get bigger: a curve, not a line</div>', "gaps get bigger", ""),]))
SCENES.append(dict(padtop=50, beats=["Now decay. A car worth thirty thousand dollars loses fifteen percent of its value each year.",
    "If it loses fifteen percent, it keeps eighty five percent. So the growth factor is zero point eight five.",
    "The model is V equals thirty thousand times zero point eight five to the power t.",
    "After four years, V is thirty thousand times zero point eight five to the power four, about fifteen thousand six hundred and sixty dollars."],
  label="Example: decay", right=D, right_beat=0, right_at="Now decay", els=[
  (0, "up",  mono("Example 2 · $30 000, −15% a year"), None, ""),
  (1, "pen", L(1, "keeps 85% → b = 0.85"), "keeps eighty five", ""),
  (2, "pen", L(2, "V = 30 000 × 0.85<sup>t</sup>"), "The model is", ""),
  (3, "pen", L(3, "t = 4: V ≈ " + hl("$15 660")), "After four years", ""),]))
SCENES.append(dict(padtop=60, beats=["Back to the town. The starting value is two thousand, and five percent growth means a factor of one point zero five.",
    "So P equals two thousand times one point zero five to the power t.",
    "After twenty years that's two thousand times one point zero five to the power twenty, about five thousand three hundred and seven people.",
    "Adding one hundred people every year would only give four thousand. Exponential growth gets ahead because five percent of a bigger number is a bigger increase each year."],
  label="Back to the hook", els=[
  (0, "up",  mono("Back to the town"), None, ""),
  (0, "pen", L(1, "a = 2000 · b = 1.05"), "one point zero five", ""),
  (1, "pen", L(2, "P = 2000 × 1.05<sup>t</sup>"), "P equals two thousand", ""),
  (2, "pen", L(3, "t = 20: P ≈ " + hl("5307")), "After twenty years", ""),
  (3, "stamp", '<div class="answer">' + hl("not 4000") + '</div>', "would only give four thousand", ""),]))
SCENES.append(dict(padtop=80, beats=["Every model has limits. Suppose bacteria double every hour, starting at five hundred.",
    "After three hours there are four thousand. That's reasonable.",
    "After twenty four hours, the model says over eight billion. In real life, food and space run out long before that.",
    "So in an exam, if you're asked about a limitation, say the growth can't continue forever, and name a reason."],
  label="Limits of the model", els=[
  (0, "up",  mono("Limits · N = 500 × 2<sup>t</sup>"), None, ""),
  (1, "pen", L(1, "t = 3: N = 4000 ✓"), "four thousand", ""),
  (2, "pen", L(2, "t = 24: N &gt; 8 billion ?"), "eight billion", ""),
  (3, "up",  '<div class="sm gap">growth can\'t continue forever: food, space</div>', "can't continue forever", ""),]))
SCENES.append(dict(padtop=110, beats=["Now, the mistakes that cost marks.", 'Mistake one. Using zero point zero five as the growth factor for five percent growth.', 'That would shrink the town almost to nothing. The factor is one point zero five: the original plus five percent.', 'Mistake two. Working out two times three squared as six squared.', 'The power comes first. Three squared is nine, then times two is eighteen.'],
  label="Mistakes that cost marks", layout="mistakes", els=[
  (0, "up",  '<div class="mid mr">Mistakes that cost marks</div>', None, ""),
  (1, "up",  '<div class="mono gap">Mistake 1 · growth factor</div>', None, ""),
  (1, "pen", bad('b = 0.05'), 'Using zero point zero five', ""),
  (2, "pen", good('b = 1.05'), 'original plus five', ""),
  (3, "up",  '<div class="mono gap">Mistake 2 · order</div>', None, ""),
  (3, "pen", bad('2 × 3² = 36'), 'two times three squared', ""),
  (4, "pen", good('2 × 3² = 18'), 'Three squared is nine', ""),]))
SCENES.append(dict(padtop=40, beats=["Here's an exam style question. The number of fish in a lake is modelled by N equals one thousand two hundred times zero point nine to the power t, with t in years. Part a. How many fish at the start? Part b. What's the yearly percentage change? Part c. In which year does the number first fall below six hundred?",
    "Pause the video and have a go first.",
    "Welcome back. Part a. At t equals zero, there are one thousand two hundred fish.",
    "Part b. The factor is zero point nine, so it keeps ninety percent. That's a ten percent decrease each year.",
    "Part c. At t equals six, there are about six hundred and thirty eight. At t equals seven, about five hundred and seventy four. So it first falls below six hundred during the seventh year."],
  label="Exam-style question", pause=1, els=[
  (0, "up",  '<div class="qbox"><span class="tag small">Exam-style</span><span class="qtext">N = 1200 × 0.9<sup>t</sup>. (a) Start? (b) Yearly % change? (c) First below 600?</span></div>', None, ""),
  (2, "pen", L(1, "(a) t = 0: 1200", "wl s"), "At t equals zero", ""),
  (3, "pen", L(2, "(b) 10% decrease a year", "wl s"), "ten percent decrease", ""),
  (4, "pen", L(3, "(c) t = 6: 638 · t = 7: 574", "wl s"), "At t equals six", ""),
  (4, "stamp", '<div class="answer">' + hl("7th year") + '</div>', "seventh year", ""),]))
SCENES.append(dict(padtop=150, beats=["So, three things. In y equals a times b to the power x, a is the start and b is the factor. Above one means growth, below one means decay. And always ask whether the model still makes sense.",
    "Next up in the playlist is quadratic models, where the graph is a parabola and we hunt for the highest point.", SIGN],
  label="Summary", layout="center", els=[
  (0, "up",  srow("a", "starting value"), "a is the start", ""),
  (0, "up",  srow("b", "growth factor", "pn"), "b is the factor", ""),
  (0, "up",  srow("limits", "does it still make sense?", "mr"), "makes sense", ""),
  (1, "stamp", '<div class="tag gap">Next up: Quadratic models →</div>', None, ""),]))
YT = dict(title="Exponential Models: Why 5% Growth Beats Your Guess",
    hook="Exponential growth and decay models y = a × b to the power x: the starting value, the growth factor, reading graphs and the limits of a model.",
    chapters=["5% a year for 20 years", "The model", "Reading a growth graph", "Decay: a car's value", "Back to the hook", "Limits of the model", "Common mistakes that cost marks", "Exam-style question", "Summary"],
    covered=["The form y = a × b^x", "Starting value and growth factor", "Growth and decay graphs", "Limits of a model"],
    assumes="percentages and powers",
    problems=[(0, "A town of 2000 grows 5% a year. How many in 20 years?"), (7, "When does a fish population first fall below 600?")],
    tags=["exponential models", "exponential growth", "exponential decay", "growth factor", "y = a b^x", "general maths", "maths standard", "exponential functions"],
    hashtags=["maths", "generalmaths", "algebra"])
THUMB = dict(title_a="EXPONENTIAL ", title_b="MODELS", pen="2000 × 1.05^20", head='NOT <span class="hlwrap">4000<b></b></span>', stamp_big="5307", stamp_small="people")
SHORTS = [dict(title="5% a year for 20 years is not 100%", scenes=[0, 4], caption_hook="The town doesn't reach 4000. It goes well past it.")]
