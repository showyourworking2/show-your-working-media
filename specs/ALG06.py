"""Simultaneous linear equations (ALG06)."""
from lib import graph, TICK, CROSS, hl, strike, frac, num

ID = "ALG06"
TITLE = "Simultaneous linear equations"
FOOTER = "Algebra & linear"

SCENES = []
SCENES.append(dict(padtop=140, beats=["Three adult tickets and two child tickets cost sixty four dollars. Two adult tickets and five child tickets cost seventy two dollars.", "How much is each ticket? Most students start guessing and checking. It's slow, and it rarely gets full marks.", "Two unknowns, two equations. By the end of this video you'll solve it properly, and know which method to reach for."],
  label="The hook", layout="center", els=[
  (0, "up",  '<div class="mono">Exam favourite · two unknowns</div>', None, ""),
  (0, "pen", '<div class="mid">3 adults + 2 children = $64</div>', "sixty four dollars", ""),
  (0, "pen", '<div class="mid">2 adults + 5 children = $72</div>', "seventy two dollars", ""),
  (1, "up",  '<div class="mid">Price of each ticket?</div>', "How much", ""),
  (1, "stamp", '<div class="tag">Don\'t guess and check.</div>', "guessing and checking", ""),
  (2, "up",  '<div class="mono">Simultaneous equations · three methods</div>', "which method", ""),]))
SCENES.append(dict(padtop=80, beats=["One equation with two unknowns has endless solutions. x plus y equals five could be one and four, two and three, and so on.", "But add a second equation, and usually only one pair works for both. Finding that pair is called solving simultaneously.", "Method one: graphing. Take y equals x plus one, and y equals negative x plus five. Each equation is a straight line.", "The solution is where the lines cross: the point two, three. Check it: two plus one is three, and negative two plus five is three. Both work.", "That's the graphical method. It shows you the answer, but it's only exact when the lines cross at a clean point. And if the lines are parallel, they never meet, so there's no solution. If they're the same line, every point works."],
  label="The idea", right=graph("g1", 560, 540, (-1, 6), (-1, 6), [(lambda x: x + 1, "blue"), (lambda x: -x + 5, "maroon")], points=[(2, 3)]), right_beat=3, right_at="where the lines cross", els=[
  (0, "up",  '<div class="mono">The idea · one point on both lines</div>', None, ""),
  (0, "pen", '<div class="mid">x + y = 5: (1, 4), (2, 3), (3, 2) …</div>', "could be", ""),
  (1, "up",  '<div class="sm">Two equations → usually one pair works for both</div>', "add a second", ""),
  (2, "pen", '<div class="wl">' + num(1) + '<span class="pen">y = x + 1</span></div>', "Take y equals", ""),
  (2, "pen", '<div class="wl">' + num(2) + '<span class="pen">y = −x + 5</span></div>', "and y equals negative", ""),
  (3, "up",  '<div class="res">' + TICK + '<span class="sm">' + hl('(2, 3)') + ': 2 + 1 = 3, −2 + 5 = 3</span></div>', "Check it", ""),
  (4, "up",  '<div class="sm">Parallel lines → no solution</div>', "parallel", ""),]))
SCENES.append(dict(padtop=100, beats=["Method two: substitution. Use it when one equation already says y equals something. Example one: y equals two x minus three, and three x plus two y equals twenty two.", "The first equation tells you what y is, so swap it into the second. Three x, plus two, times two x minus three, equals twenty two.", "Expand the bracket. Three x, plus four x, minus six, equals twenty two. So seven x minus six equals twenty two.", "Add six: seven x equals twenty eight, so x equals four.", "Now back-substitute. y equals two times four, minus three, which is five.", "Check in the other equation: three times four, plus two times five, is twelve plus ten, which is twenty two. Correct."],
  label="Example 1: substitution", els=[
  (0, "up",  '<div class="mono">Example 1 · substitution</div>', None, ""),
  (0, "pen", '<div class="mid">y = 2x − 3 &nbsp;and&nbsp; 3x + 2y = 22</div>', "Example one", ""),
  (1, "pen", '<div class="wl">' + num(1) + '<span class="pen">3x + 2(2x − 3) = 22</span></div>', "Three x, plus two", ""),
  (2, "pen", '<div class="wl">' + num(2) + '<span class="pen">3x + 4x − 6 = 22 ⇒ 7x − 6 = 22</span></div>', "Expand", ""),
  (3, "pen", '<div class="wl">' + num(3) + '<span class="pen">7x = 28 ⇒ x = 4</span></div>', "Add six", ""),
  (4, "pen", '<div class="wl">' + num(4) + '<span class="pen">y = 2(4) − 3 = 5</span></div>', "back-substitute", ""),
  (5, "up",  '<div class="res">' + TICK + '<span class="sm">' + hl('x = 4, y = 5') + ' · check: 12 + 10 = 22</span></div>', "Check in", ""),]))
SCENES.append(dict(padtop=100, beats=["Method three: elimination. Use it when both equations look like a x plus b y equals c. Example two: two x plus three y equals thirteen, and five x minus three y equals twenty two.", "Look at the y terms: plus three y and minus three y. Add the equations, and the y terms cancel out.", "Two x plus five x is seven x. Thirteen plus twenty two is thirty five. So seven x equals thirty five, and x equals five.", "Substitute into the first equation. Two times five, plus three y, equals thirteen. So three y equals three, and y equals one.", "Check in the second: five times five, minus three times one, is twenty five minus three, which is twenty two. Correct.", "If the matching terms have the same sign, subtract instead. And if no terms match, multiply first. That's exactly what the ticket question needs."],
  label="Example 2: elimination", els=[
  (0, "up",  '<div class="mono">Example 2 · elimination</div>', None, ""),
  (0, "pen", '<div class="mid">2x + 3y = 13 &nbsp;and&nbsp; 5x − 3y = 22</div>', "Example two", ""),
  (1, "up",  '<div class="sm">+3y and −3y cancel when you add</div>', "Add the equations", ""),
  (2, "pen", '<div class="wl">' + num(1) + '<span class="pen">Add: 7x = 35 ⇒ x = 5</span></div>', "Two x plus five x", ""),
  (3, "pen", '<div class="wl">' + num(2) + '<span class="pen">2(5) + 3y = 13 ⇒ 3y = 3 ⇒ y = 1</span></div>', "Substitute into", ""),
  (4, "up",  '<div class="res">' + TICK + '<span class="sm">' + hl('x = 5, y = 1') + ' · check: 25 − 3 = 22</span></div>', "Check in", ""),
  (5, "up",  '<div class="sm">Same sign → subtract · no match → multiply first</div>', "same sign", ""),]))
SCENES.append(dict(padtop=80, beats=["Back to the tickets. Let a be the price of an adult ticket, and c the price of a child ticket, in dollars.", "Three a plus two c equals sixty four. Two a plus five c equals seventy two.", "No terms match, so multiply first. Times the first equation by two: six a plus four c equals one hundred and twenty eight. Times the second by three: six a plus fifteen c equals two hundred and sixteen.", "Now both have six a. Subtract the first from the second: eleven c equals eighty eight, so c equals eight.", "Back-substitute: three a, plus two times eight, equals sixty four, so three a equals forty eight, and a equals sixteen.", "Adult tickets are sixteen dollars, and child tickets are eight dollars. Check: two times sixteen, plus five times eight, is thirty two plus forty, which is seventy two."],
  label="Back to the tickets", els=[
  (0, "up",  '<div class="mono">Back to the tickets</div>', None, ""),
  (0, "pen", '<div class="wl">' + num(1) + '<span class="pen">a = adult price, c = child price ($)</span></div>', "Let a", ""),
  (1, "pen", '<div class="wl">' + num(2) + '<span class="pen">3a + 2c = 64 · 2a + 5c = 72</span></div>', None, ""),
  (2, "pen", '<div class="wl">' + num(3) + '<span class="pen">×2: 6a + 4c = 128 · ×3: 6a + 15c = 216</span></div>', "Times the first", ""),
  (3, "pen", '<div class="wl">' + num(4) + '<span class="pen">(2nd) − (1st): 11c = 88 ⇒ c = 8</span></div>', "Subtract", ""),
  (4, "pen", '<div class="wl">' + num(5) + '<span class="pen">3a + 2(8) = 64 ⇒ 3a = 48 ⇒ a = 16</span></div>', "Back-substitute", ""),
  (5, "stamp", '<div class="answer">' + hl('Adult $16 · Child $8') + ' <span class="sm">✓ 32 + 40 = 72</span></div>', "Adult tickets", ""),]))
SCENES.append(dict(padtop=120, beats=["Now, the mistakes that cost marks.", "Mistake one. Multiplying only part of an equation. To multiply three a plus two c equals sixty four by two, students write six a plus four c equals sixty four.", "Whatever you do to one side, you do to the other. Every term gets multiplied, so it's six a plus four c equals one hundred and twenty eight.", "Mistake two. Expanding the bracket in substitution. Two, times two x minus three, written as four x minus three.", "The two multiplies both terms. Two times negative three is negative six, so it's four x minus six."],
  label="Mistakes that cost marks", layout="mistakes", els=[
  (0, "up",  '<div class="mid mr">Mistakes that cost marks</div>', None, ""),
  (1, "up",  '<div class="mono gap">Mistake 1 · multiply every term</div>', None, ""),
  (1, "pen", '<div class="mrow"><div class="wrong">' + CROSS + '<span class="pen">' + strike('×2: 6a + 4c = 64') + '</span></div></div>', "students write", ""),
  (2, "pen", '<div class="mrow"><div class="right">' + TICK + '<span class="pen">×2: 6a + 4c = 128</span></div></div>', "Every term", ""),
  (3, "up",  '<div class="mono gap">Mistake 2 · expanding the bracket</div>', None, ""),
  (3, "pen", '<div class="mrow"><div class="wrong">' + CROSS + '<span class="pen">' + strike('2(2x − 3) = 4x − 3') + '</span></div></div>', "written as", ""),
  (4, "pen", '<div class="mrow"><div class="right">' + TICK + '<span class="pen">2(2x − 3) = 4x − 6</span></div></div>', "so it's four x minus six", ""),]))
SCENES.append(dict(padtop=0, beats=["Here's an exam style question to finish. A café sells coffees for four dollars fifty, and muffins for three dollars fifty. One morning it sold one hundred and twenty items and took four hundred and ninety four dollars. How many coffees did it sell?", "Pause the video and have a go first.", "Welcome back. Define your variables first. Let c be the number of coffees, and m the number of muffins.", "Items: c plus m equals one hundred and twenty. Money: four point five c, plus three point five m, equals four hundred and ninety four.", "The first equation gives m equals one hundred and twenty minus c. Substitute: four point five c, plus three point five, times one hundred and twenty minus c, equals four hundred and ninety four.", "Expand: four point five c, plus four hundred and twenty, minus three point five c, equals four hundred and ninety four. So c plus four hundred and twenty equals four hundred and ninety four, and c equals seventy four. Then m equals one hundred and twenty minus seventy four, which is forty six.", "So the café sold seventy four coffees, and forty six muffins. Check: seventy four coffees at four fifty is three hundred and thirty three dollars, and forty six muffins at three fifty is one hundred and sixty one dollars. Together, four hundred and ninety four dollars."],
  label="Exam-style question", pause=1, els=[
  (0, "up",  '<div class="qbox"><span class="tag small">Exam-style</span><span class="qtext">Coffees cost $4.50 and muffins $3.50. A café sold 120 items for $494. How many coffees did it sell?</span></div>', None, ""),
  (2, "pen", '<div class="wl s">' + num(1) + '<span class="pen">c = number of coffees, m = number of muffins</span></div>', "Let c", ""),
  (3, "pen", '<div class="wl s">' + num(2) + '<span class="pen">c + m = 120 · 4.5c + 3.5m = 494</span></div>', "Items", ""),
  (4, "pen", '<div class="wl s">' + num(3) + '<span class="pen">4.5c + 3.5(120 − c) = 494</span></div>', "Substitute", ""),
  (5, "pen", '<div class="wl s">' + num(4) + '<span class="pen">4.5c + 420 − 3.5c = 494 ⇒ c + 420 = 494 ⇒</span><span class="pen ans">' + hl('c = 74') + '</span></div>', "Expand", ""),
  (6, "up",  '<div class="res s">' + TICK + '<span class="sm">m = 120 − 74 = 46 · 74 coffees · $333 + $161 = $494</span></div>', "Check", ""),]))
SCENES.append(dict(padtop=150, beats=["So, simultaneous equations in one line: two equations, and one point that works for both. Graph it to see it, substitute when y is already the subject, and eliminate when the terms line up.", "Next up is ratios, rates and the unitary method.", "And if you want more practice questions like these, the Show Your Working study guide for your course is linked below. See you in the next one."],
  label="Summary", layout="center", els=[
  (0, "up",  '<div class="big">' + hl('one point on both lines') + '</div>', None, ""),
  (0, "up",  '<div class="srow"><span class="eq">Graph</span><span class="sm">read where the lines cross</span></div>', "Graph it", ""),
  (0, "up",  '<div class="srow"><span class="eq pn">Substitute</span><span class="sm">when y = … is already there</span></div>', "substitute when", ""),
  (0, "up",  '<div class="srow"><span class="eq mr">Eliminate</span><span class="sm">match a term, then add or subtract</span></div>', "eliminate when", ""),
  (1, "stamp", '<div class="tag gap">Next up: Ratios, rates and the unitary method →</div>', None, ""),]))

# --- packaging -------------------------------------------------------------
YT = dict(
    title="Simultaneous Equations: 3 Methods and When to Use Each",
    hook="How to solve simultaneous linear equations by graphing, substitution and elimination, and how to set up two equations from a word problem. Worked examples, common mistakes and an exam-style question.",
    chapters=["The ticket question", "The idea: where two lines cross", "Example 1: substitution", "Example 2: elimination",
              "Back to the tickets: multiply then eliminate", "Common mistakes that cost marks", "Exam-style word problem", "Summary"],
    covered=["What solving two equations simultaneously means, and the graphical method",
             "The substitution method",
             "The elimination method, including multiplying first",
             "Setting up a pair of equations from a word problem",
             "The multiplying and bracket mistakes that lose marks"],
    assumes="solving linear equations",
    problems=[(2, "Solve y = 2x − 3 and 3x + 2y = 22."), (3, "Solve 2x + 3y = 13 and 5x − 3y = 22."),
              (4, "Three adult and two child tickets cost $64; two adult and five child tickets cost $72. Find each price."),
              (6, "Coffees cost $4.50 and muffins $3.50. A café sold 120 items for $494. How many coffees did it sell?")],
    tags=["simultaneous equations", "simultaneous linear equations", "substitution method", "elimination method",
          "solving simultaneous equations", "simultaneous equations word problems", "graphical method", "linear equations"],
    hashtags=["maths", "simultaneousequations", "algebra"],
)
THUMB = dict(title_a="SIMULTANEOUS", title_b="EQUATIONS", pen="3a + 2c = 64",
             head="STOP<br><span class=\"hlwrap\">GUESSING<b></b></span>",
             stamp_big="x, y", stamp_small="2 unknowns")
SHORTS = [dict(title="Stop guessing: solve this in 5 lines", scenes=[0, 4], caption_hook="Guess and check won't get full marks. Do this instead.")]
