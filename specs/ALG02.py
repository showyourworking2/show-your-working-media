"""Solving linear equations and turning words into equations (ALG02)."""
from lib import TICK, CROSS, hl, strike, frac, num

ID = "ALG02"
TITLE = "Solving linear equations"
FOOTER = "Algebra & linear"

SCENES = []
SCENES.append(dict(padtop=140, beats=[
    "A plumber charges eighty dollars to turn up, plus fifty five dollars per hour. The final bill is three hundred dollars. How many hours did the job take?",
    "Most students divide three hundred by fifty five and get five point four five hours. That ignores the eighty dollar call-out fee.",
    "By the end of this video you'll solve equations with brackets, fractions and unknowns on both sides, and turn word problems into equations you can solve."],
  label="The hook", layout="center", els=[
  (0, "up",  '<div class="mono">Exam favourite · words to equation</div>', None, ""),
  (0, "pen", '<div class="pen huge">$80 + $55 per hour = $300</div>', "eighty dollars", ""),
  (0, "up",  '<div class="mid">how many hours?</div>', "How many hours", ""),
  (1, "stamp", '<div class="tag">Not just 300 ÷ 55.</div>', "divide three hundred by fifty five", ""),
  (2, "up",  '<div class="big gap">' + hl('solve for x') + '</div>', "solve equations", ""),]))

SCENES.append(dict(padtop=110, beats=[
    "An equation is a balance. Both sides are equal, and whatever you do to one side, you must do to the other.",
    "Your goal is to get the unknown, x, on its own. To do that, undo what's been done to it, in reverse order.",
    "Take three x plus five equals twenty three. First, x was multiplied by three, then five was added. So undo the five first, then the three.",
    "Subtract five from both sides to get three x equals eighteen. Divide both sides by three, and x is six.",
    "Always check by substituting back. Three times six plus five is twenty three. It works."],
  label="The idea: keep it balanced", els=[
  (0, "up",  '<div class="mono">An equation is a balance</div>', None, ""),
  (1, "up",  '<div class="sm">goal: x on its own · undo in reverse order</div>', "get the unknown", ""),
  (2, "pen", '<div class="wl">' + num(1) + '<span class="pen">3x + 5 = 23</span></div>', "three x plus five equals twenty three", ""),
  (3, "pen", '<div class="wl">' + num(2) + '<span class="pen">− 5 both sides: 3x = 18</span></div>', "Subtract five from both sides", ""),
  (3, "pen", '<div class="wl">' + num(3) + '<span class="pen">÷ 3 both sides: x = ' + hl('6') + '</span></div>', "Divide both sides by three", ""),
  (4, "pen", '<div class="wl">' + num(4) + '<span class="pen">check: 3 × 6 + 5 = 23</span></div>', "Always check", ""),]))

SCENES.append(dict(padtop=100, beats=[
    "Let's try one with brackets and unknowns on both sides. Solve three times x minus four, all equals two x plus five.",
    "Expand the bracket first. Three times x is three x, and three times negative four is negative twelve. Every term inside gets multiplied.",
    "Now collect the x terms on one side. Subtract two x from both sides, and three x minus two x is x.",
    "That leaves x minus twelve equals five. Add twelve to both sides, and x is seventeen.",
    "Check both sides. Three times seventeen minus four is three times thirteen, which is thirty nine. And two times seventeen plus five is thirty nine too."],
  label="Example 1", els=[
  (0, "up",  '<div class="mono">Example 1 · brackets, x on both sides</div>', None, ""),
  (0, "pen", '<div class="pen huge">3(x − 4) = 2x + 5</div>', "Solve three times", ""),
  (1, "pen", '<div class="wl">' + num(1) + '<span class="pen">3x − 12 = 2x + 5</span></div>', "Expand the bracket", ""),
  (2, "pen", '<div class="wl">' + num(2) + '<span class="pen">− 2x: x − 12 = 5</span></div>', "Subtract two x", ""),
  (3, "pen", '<div class="wl">' + num(3) + '<span class="pen">+ 12: x = ' + hl('17') + '</span></div>', "Add twelve", ""),
  (4, "pen", '<div class="wl">' + num(4) + '<span class="pen">check: 3 × 13 = 39 = 2 × 17 + 5</span></div>', "Check both sides", ""),]))

SCENES.append(dict(padtop=100, beats=[
    "Now fractions. Solve two x plus one, all over three, equals x plus four, all over two.",
    "To clear the fractions, multiply both sides by a common multiple of the denominators. Three and two both go into six.",
    "Six times the left side is two lots of two x plus one. Six times the right side is three lots of x plus four.",
    "Expand. Four x plus two equals three x plus twelve.",
    "Subtract three x from both sides, then subtract two. That gives x equals ten.",
    "Check. Two times ten plus one is twenty one, over three is seven. Ten plus four is fourteen, over two is also seven."],
  label="Example 2", els=[
  (0, "up",  '<div class="mono">Example 2 · fractions</div>', None, ""),
  (0, "pen", '<div class="wl"><span class="pen">' + frac('2x + 1', '3') + ' = ' + frac('x + 4', '2') + '</span></div>', "Solve two x plus one", ""),
  (1, "pen", '<div class="wl">' + num(1) + '<span class="pen">× 6 (3 and 2 both go into 6)</span></div>', "multiply both sides by a common multiple", ""),
  (2, "pen", '<div class="wl">' + num(2) + '<span class="pen">2(2x + 1) = 3(x + 4)</span></div>', "Six times the left side", ""),
  (3, "pen", '<div class="wl">' + num(3) + '<span class="pen">4x + 2 = 3x + 12</span></div>', "Expand.", ""),
  (4, "pen", '<div class="wl">' + num(4) + '<span class="pen">x = ' + hl('10') + '</span></div>', "Subtract three x", ""),
  (5, "pen", '<div class="wl">' + num(5) + '<span class="pen">check: 21 ÷ 3 = 7 = 14 ÷ 2</span></div>', "Check.", ""),]))

SCENES.append(dict(padtop=100, beats=[
    "Now a word problem. Sam has one hundred and twenty dollars and saves forty dollars a week. Mia has two hundred and ten dollars and saves twenty five dollars a week. After how many weeks do they have the same amount?",
    "Start by letting w be the number of weeks. Sam's savings are one hundred and twenty plus forty w. Mia's are two hundred and ten plus twenty five w.",
    "They're equal, so one hundred and twenty plus forty w equals two hundred and ten plus twenty five w.",
    "Subtract twenty five w and subtract one hundred and twenty. That leaves fifteen w equals ninety, so w is six.",
    "Always answer in words. After six weeks they each have three hundred and sixty dollars."],
  label="Example 3", els=[
  (0, "up",  '<div class="mono">Example 3 · words to equation</div>', None, ""),
  (1, "pen", '<div class="wl">' + num(1) + '<span class="pen">Sam 120 + 40w · Mia 210 + 25w</span></div>', "letting w be", ""),
  (2, "pen", '<div class="wl">' + num(2) + '<span class="pen">120 + 40w = 210 + 25w</span></div>', "They're equal", ""),
  (3, "pen", '<div class="wl">' + num(3) + '<span class="pen">15w = 90 → w = 6</span></div>', "That leaves", ""),
  (4, "stamp", '<div class="answer">' + hl('6 weeks · $360 each') + '</div>', "After six weeks", ""),]))

SCENES.append(dict(padtop=110, beats=[
    "Back to the plumber. Let h be the hours. The bill is eighty plus fifty five h, and that equals three hundred.",
    "Subtract eighty from both sides, and fifty five h equals two hundred and twenty.",
    "Now divide by fifty five. h is four. The job took four hours.",
    "Check it. Fifty five times four is two hundred and twenty, plus eighty is three hundred. Dividing first would have skipped the call-out fee."],
  label="Back to the hook", els=[
  (0, "up",  '<div class="mono">Back to the hook · call-out fee first</div>', None, ""),
  (0, "pen", '<div class="wl">' + num(1) + '<span class="pen">80 + 55h = 300</span></div>', "The bill is", ""),
  (1, "pen", '<div class="wl">' + num(2) + '<span class="pen">− 80: 55h = 220</span></div>', "Subtract eighty", ""),
  (2, "pen", '<div class="wl">' + num(3) + '<span class="pen">÷ 55: h = 4</span></div>', "divide by fifty five", ""),
  (2, "stamp", '<div class="answer">' + hl('4 hours') + '</div>', "The job took", ""),
  (3, "up",  '<div class="sm">check: 55 × 4 + 80 = 300</div>', "Check it", ""),]))

SCENES.append(dict(padtop=120, beats=[
    "Now, the mistakes that cost marks.",
    "Mistake one. Not multiplying every term in the bracket. For two times x plus five equals eighteen, students write two x plus five equals eighteen, and get x equals six point five.",
    "The two multiplies the five as well. Two x plus ten equals eighteen, so two x is eight, and x is four.",
    "Mistake two. Changing a sign when moving a term. For five x minus three equals two x plus nine, students write five x minus two x equals nine minus three, and get x equals two.",
    "Moving the negative three means adding three to both sides. Three x equals twelve, so x is four."],
  label="Mistakes that cost marks", layout="mistakes", els=[
  (0, "up",  '<div class="mid mr">Mistakes that cost marks</div>', None, ""),
  (1, "up",  '<div class="mono gap">Mistake 1 · bracket not expanded</div>', None, ""),
  (1, "pen", '<div class="mrow"><div class="wrong">' + CROSS + '<span class="pen">' + strike('2x + 5 = 18 → x = 6.5') + '</span></div></div>', "students write two x plus five", ""),
  (2, "pen", '<div class="mrow"><div class="right">' + TICK + '<span class="pen">2x + 10 = 18 → x = 4</span></div></div>', "Two x plus ten", ""),
  (3, "up",  '<div class="mono gap">Mistake 2 · sign changed</div>', None, ""),
  (3, "pen", '<div class="mrow"><div class="wrong">' + CROSS + '<span class="pen">' + strike('5x − 2x = 9 − 3 → x = 2') + '</span></div></div>', "five x minus two x equals nine minus three", ""),
  (4, "pen", '<div class="mrow"><div class="right">' + TICK + '<span class="pen">5x − 2x = 9 + 3 → x = 4</span></div></div>', "adding three", ""),]))

SCENES.append(dict(padtop=40, beats=[
    "Here's an exam style question to finish. Car hire company A charges forty five dollars plus eighteen dollars per hour. Company B charges thirty dollars plus twenty three dollars per hour. For how many hours do the two companies cost the same? What is that cost?",
    "Pause the video and have a go first.",
    "Welcome back. Let h be the hours. Company A costs forty five plus eighteen h. Company B costs thirty plus twenty three h.",
    "Set them equal. Forty five plus eighteen h equals thirty plus twenty three h.",
    "Subtract eighteen h and subtract thirty. That leaves fifteen equals five h, so h is three.",
    "The cost is forty five plus eighteen times three, which is ninety nine dollars. Company B gives thirty plus twenty three times three, also ninety nine dollars."],
  label="Exam-style question", pause=1, els=[
  (0, "up",  '<div class="qbox"><span class="tag small">Exam-style</span><span class="qtext">Company A: $45 + $18 per hour. Company B: $30 + $23 per hour. For how many hours is the cost the same, and what is that cost?</span></div>', None, ""),
  (2, "pen", '<div class="wl s">' + num(1) + '<span class="pen">A: 45 + 18h · B: 30 + 23h</span></div>', "Company A costs", ""),
  (3, "pen", '<div class="wl s">' + num(2) + '<span class="pen">45 + 18h = 30 + 23h</span></div>', "Set them equal", ""),
  (4, "pen", '<div class="wl s">' + num(3) + '<span class="pen">15 = 5h → h = ' + hl('3') + '</span></div>', "That leaves", ""),
  (5, "pen", '<div class="wl s">' + num(4) + '<span class="pen">A: 45 + 18 × 3 = ' + hl('$99') + '</span></div>', "The cost is", ""),
  (5, "pen", '<div class="wl s">' + num(5) + '<span class="pen">B: 30 + 23 × 3 = $99</span></div>', "Company B gives", ""),]))

SCENES.append(dict(padtop=170, beats=[
    "So, solving equations in one line. Expand brackets, clear fractions, collect the unknowns on one side, then undo in reverse order and check your answer. For a word problem, define the unknown and write the equation first.",
    "Next in the playlist is straight line graphs, where each of these linear rules gets drawn as a line.",
    "And if you want more practice questions like these, the Show Your Working study guide for your course is linked below. See you in the next one."],
  label="Summary", layout="center", els=[
  (0, "up",  '<div class="big">' + hl('same to both sides') + '</div>', None, ""),
  (0, "up",  '<div class="srow"><span class="eq">clean up</span><span class="sm">expand brackets, clear fractions</span></div>', "Expand brackets", ""),
  (0, "up",  '<div class="srow"><span class="eq pn">words</span><span class="sm">define x, write the equation, answer in words</span></div>', "define the unknown", ""),
  (1, "stamp", '<div class="tag gap">Next up: Straight-line graphs and y = mx + c →</div>', None, ""),]))

# --- packaging -------------------------------------------------------------
YT = dict(
    title="Solving Linear Equations: Undo in Reverse Order",
    hook="How to solve linear equations with brackets, fractions and unknowns on both sides, and how to turn a word problem into an equation: expand, collect, undo in reverse order, then check. Worked examples and an exam-style question.",
    chapters=["How many hours did the plumber work?", "The idea: keep the equation balanced", "Example 1: brackets and x on both sides",
              "Example 2: equations with fractions", "Example 3: words to equation", "Back to the hook: the plumber's bill",
              "Common mistakes that cost marks", "Exam-style question: car hire", "Summary"],
    covered=["Solving by doing the same to both sides and undoing in reverse order",
             "Expanding brackets and collecting unknowns on both sides",
             "Clearing fractions with a common multiple",
             "Writing an equation from a word problem",
             "Checking and interpreting the answer"],
    assumes="negative numbers and the order of operations",
    problems=[(0, "A plumber charges $80 plus $55 per hour. The bill is $300. How many hours?"),
              (2, "Solve 3(x − 4) = 2x + 5."),
              (3, "Solve (2x + 1)/3 = (x + 4)/2."),
              (4, "Sam has $120 and saves $40 a week. Mia has $210 and saves $25 a week. When are they equal?"),
              (7, "Company A: $45 + $18 per hour. Company B: $30 + $23 per hour. When is the cost the same?")],
    tags=["solving linear equations", "linear equations", "equations with brackets", "equations with fractions",
          "unknowns on both sides", "word problems equations", "solve for x", "forming equations", "general maths", "algebra"],
    hashtags=["maths", "algebra", "linearequations"],
)
THUMB = dict(title_a="SOLVING", title_b="EQUATIONS", pen="80 + 55h = 300",
             head="UNDO IN <span class=\"hlwrap\">ORDER<b></b></span>",
             stamp_big="x = ?", stamp_small="balance")
SHORTS = [dict(title="$300 bill with an $80 call-out: how many hours?", scenes=[0, 5],
               caption_hook="Don't just divide 300 by 55.")]
