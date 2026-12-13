"""Substituting into and rearranging formulas (ALG01)."""
from lib import graph, TICK, CROSS, hl, strike, frac, num, table

ID = "ALG01"
TITLE = "Substituting into and rearranging formulas"
FOOTER = "Algebra"

SCENES = []
SCENES.append(dict(padtop=140, beats=["Here's a formula from physics. v equals u plus a t. Make t the subject.", "A lot of students divide v by a, then take away u, and write t equals v over a, minus u. It looks fine. It's wrong.", "There's one simple rule that gets it right every time. By the end of this video you'll substitute into formulas and rearrange them without losing marks."],
  label="The hook", layout="center", els=[
  (0, "up",  '<div class="mono">Exam favourite · change the subject</div>', None, ""),
  (0, "pen", '<div class="pen huge">v = u + at</div>', "v equals u plus a t", ""),
  (0, "up",  '<div class="mid">Make <span class="mr">t</span> the subject.</div>', "Make t the subject", ""),
  (1, "up",  '<div class="mid gap">' + strike('t = v/a − u') + '</div>', "divide v by a", ""),
  (1, "stamp", '<div class="tag">It\'s wrong.</div>', "It's wrong", ""),
  (2, "up",  '<div class="mono gap">Substitute · rearrange · one rule</div>', "one simple rule", ""),]))
SCENES.append(dict(padtop=90, beats=["A formula is a recipe. It tells you what to do to one quantity to get another.", "Substituting means following the recipe. Swap each letter for its number, and put negative numbers in brackets.", "Take y equals three x plus five. The recipe is: start with x, multiply by three, then add five.", "Rearranging means running the recipe backwards. Undo the last step first. So subtract five, then divide by three.", "That gives x equals y minus five, all over three. Last step done first, undone first. That's the rule."],
  label="The idea", layout="center", els=[
  (0, "up",  '<div class="mid">A formula is a recipe</div>', "A formula is a recipe", ""),
  (1, "up",  '<div class="sm">Substitute: swap letters for numbers · negatives in ( )</div>', "Swap each letter", ""),
  (2, "pen", '<div class="pen huge">y = 3x + 5</div>', "Take y equals", ""),
  (2, "pen", '<div class="pen">x → × 3 → + 5 → y</div>', "start with x", ""),
  (3, "pen", '<div class="pen mr">y → − 5 → ÷ 3 → x</div>', "subtract five", ""),
  (4, "up",  '<div class="big gap">' + hl('x = ' + frac('y − 5', '3')) + '</div>', "That gives", ""),
  (4, "up",  '<div class="mono">Last step done → first step undone</div>', "That's the rule", ""),]))
SCENES.append(dict(padtop=110, beats=["Example one. A ball is thrown up at twelve metres per second. Its displacement is s equals u t, plus a half a t squared. Find s when u is twelve metres per second, t is three seconds, and a is negative nine point eight metres per second squared.", "Substitute, with the negative in brackets. s equals twelve times three, plus a half, times negative nine point eight, times three squared.", "Do the powers first. Three squared is nine. Then the multiplications. Twelve times three is thirty six. A half times negative nine point eight times nine is negative forty four point one.", "So s equals thirty six minus forty four point one, which is negative eight point one metres. The ball is eight point one metres below where it started."],
  label="Example 1: substituting", els=[
  (0, "up",  '<div class="mono">Example 1 · substitute</div>', None, ""),
  (0, "pen", '<div class="pen huge">s = ut + ½at²</div>', "s equals u t", ""),
  (0, "up",  '<div class="sm">u = 12 m/s, t = 3 s, a = −9.8 m/s²</div>', "Find s when", ""),
  (1, "pen", '<div class="wl">' + num(1) + '<span class="pen">s = 12 × 3 + ½ × (−9.8) × 3²</span></div>', "Substitute, with", ""),
  (2, "pen", '<div class="wl">' + num(2) + '<span class="pen">= 36 + ½ × (−9.8) × 9</span></div>', "Three squared is nine", ""),
  (2, "pen", '<div class="wl">' + num(3) + '<span class="pen">= 36 − 44.1</span></div>', "negative forty four point one", ""),
  (3, "pen", '<div class="wl">' + num(4) + '<span class="pen">= ' + hl('−8.1 m') + '</span></div>', "negative eight point one metres", ""),]))
SCENES.append(dict(padtop=110, beats=["Example two. An electrician charges a forty five dollar call out fee plus thirty dollars an hour. The cost is C equals forty five plus thirty h. Make a table of values for zero to four hours.", "Substitute each value of h. Zero hours: forty five plus thirty times zero is forty five dollars.", "One hour is seventy five dollars. Two hours, one hundred and five. Three hours, one hundred and thirty five. Four hours, one hundred and sixty five.", "Notice the cost goes up by thirty dollars every hour. That's the thirty in the formula. Tables like this are how you'll draw straight line graphs later."],
  label="Example 2: table of values", els=[
  (0, "up",  '<div class="mono">Example 2 · table of values</div>', None, ""),
  (0, "pen", '<div class="pen huge">C = 45 + 30h</div>', "The cost is", ""),
  (1, "pen", '<div class="wl">' + num(1) + '<span class="pen">h = 0: C = 45 + 30 × 0 = 45</span></div>', "Zero hours", ""),
  (2, "up",  table([["h (hours)", "0", "1", "2", "3", "4"], ["C ($)", "45", "75", "105", "135", "165"]]), "One hour", ""),
  (3, "up",  '<div class="res">' + TICK + '<span class="sm">+ $30 every hour — the 30 in the formula</span></div>', "goes up by thirty dollars", ""),]))
SCENES.append(dict(padtop=110, beats=["Example three. The electrician's bill comes to two hundred and ten dollars. How many hours did they work? Make h the subject first.", "Build it: start with h, times thirty, plus forty five. So undo the plus forty five first. C minus forty five equals thirty h.", "Then undo the times thirty. h equals C minus forty five, all over thirty.", "Now substitute two hundred and ten. Two hundred and ten minus forty five is one hundred and sixty five. Divided by thirty is five point five. So h is five point five: five and a half hours."],
  label="Example 3: rearranging", els=[
  (0, "up",  '<div class="mono">Example 3 · make h the subject</div>', None, ""),
  (0, "pen", '<div class="pen huge">C = 45 + 30h</div>', "Make h the subject", ""),
  (1, "pen", '<div class="wl">' + num(1) + '<span class="pen">C − 45 = 30h</span></div>', "undo the plus forty five", ""),
  (2, "pen", '<div class="wl">' + num(2) + '<span class="pen">h = ' + frac('C − 45', '30') + '</span></div>', "undo the times thirty", ""),
  (3, "pen", '<div class="wl">' + num(3) + '<span class="pen">h = ' + frac('210 − 45', '30') + ' = ' + frac('165', '30') + ' = ' + hl('5.5') + '</span></div>', "Now substitute", ""),]))
SCENES.append(dict(padtop=90, beats=["Now back to the hook. v equals u plus a t. Make t the subject.", "How is v built from t? Start with t, multiply by a, then add u.", "So undo the add u first. Subtract u from both sides. v minus u equals a t.", "Then undo the multiply by a. Divide both sides by a. t equals v minus u, all over a.", "Check it with numbers. If v is twenty five, u is seven and a is four, t is twenty five minus seven, over four, which is four point five. And seven plus four times four point five is twenty five. It works."],
  label="Back to the hook", els=[
  (0, "pen", '<div class="pen huge">v = u + at</div>', "Now back to the hook", ""),
  (1, "up",  '<div class="mono">t → × a → + u → v</div>', "Start with t", ""),
  (2, "pen", '<div class="wl">' + num(1) + '<span class="pen">v − u = at</span></div>', "Subtract u", ""),
  (3, "pen", '<div class="wl">' + num(2) + '<span class="pen">t = ' + frac('v − u', 'a') + '</span></div>', "Divide both sides", ""),
  (4, "pen", '<div class="wl">' + num(3) + '<span class="pen">v = 25, u = 7, a = 4: t = (25 − 7) ÷ 4 = 4.5</span></div>', "Check it with numbers", ""),
  (4, "up",  '<div class="res">' + TICK + '<span class="sm">Check: 7 + 4 × 4.5 = 25</span></div>', "It works", ""),]))
SCENES.append(dict(padtop=120, beats=["Now, the mistakes that cost marks.", "Mistake one. Undoing in the wrong order. t equals v over a, minus u.", "Test it with the same numbers. Twenty five over four, minus seven, is negative zero point seven five, not four point five. Undo the last step first: t equals v minus u, all over a.", "Mistake two. Substituting a negative without brackets. In y equals x squared plus two x, with x equals negative three, writing negative three squared as negative nine.", "Squaring a negative gives a positive. Negative three, in brackets, squared, is nine. So y equals nine minus six, which is three, not negative fifteen."],
  label="Mistakes that cost marks", layout="mistakes", els=[
  (0, "up",  '<div class="mid mr">Mistakes that cost marks</div>', None, ""),
  (1, "up",  '<div class="mono gap">Mistake 1 · wrong order</div>', None, ""),
  (1, "pen", '<div class="mrow"><div class="wrong">' + CROSS + '<span class="pen">' + strike('t = v/a − u') + '</span><span class="sm mr">&nbsp;25 ÷ 4 − 7 = −0.75</span></div></div>', "Undoing in the wrong order", ""),
  (2, "pen", '<div class="mrow"><div class="right">' + TICK + '<span class="pen">t = (v − u)/a</span></div></div>', "Undo the last step first", ""),
  (3, "up",  '<div class="mono gap">Mistake 2 · negatives: y = x² + 2x, x = −3</div>', None, ""),
  (3, "pen", '<div class="mrow"><div class="wrong">' + CROSS + '<span class="pen">' + strike('−3² + 2(−3) = −15') + '</span></div></div>', "writing negative three squared", ""),
  (4, "pen", '<div class="mrow"><div class="right">' + TICK + '<span class="pen">(−3)² + 2(−3) = 9 − 6 = 3</span></div></div>', "Negative three, in brackets", ""),]))
SCENES.append(dict(padtop=0, beats=["Here's an exam style question to finish. Kinetic energy is E equals a half m v squared. Make v the subject, then find the speed v when E is two hundred and twenty five joules and m is eight kilograms.", "Pause the video and have a go first.", "Welcome back. How is E built from v? Square v, multiply by m, then multiply by a half. So undo the half first, by multiplying both sides by two. Two E equals m v squared.", "Next undo the times m. Divide by m. v squared equals two E over m.", "Last, undo the square with a square root. v equals the square root of two E over m. Speed is positive, so we take the positive root.", "Now substitute. Two times two hundred and twenty five is four hundred and fifty. Divided by eight is fifty six point two five.", "The square root of fifty six point two five is seven point five. So v is seven point five metres per second."],
  label="Exam-style question", pause=1, els=[
  (0, "up",  '<div class="qbox"><span class="tag small">Exam-style</span><span class="qtext">E = ½mv². Make v the subject, then find v when E = 225 J and m = 8 kg.</span></div>', None, ""),
  (2, "pen", '<div class="wl s">' + num(1) + '<span class="pen">2E = mv²</span></div>', "Two E equals", ""),
  (3, "pen", '<div class="wl s">' + num(2) + '<span class="pen">v² = ' + frac('2E', 'm') + '</span></div>', "Divide by m", ""),
  (4, "pen", '<div class="wl s">' + num(3) + '<span class="pen">v = √(' + frac('2E', 'm') + ') &nbsp;(speed, so positive)</span></div>', "square root of two E", ""),
  (5, "pen", '<div class="wl s">' + num(4) + '<span class="pen">v = √(2 × 225 ÷ 8) = √56.25</span></div>', "Now substitute", ""),
  (6, "pen", '<div class="wl s">' + num(5) + '<span class="pen">v =</span><span class="pen ans">' + hl('7.5 m/s') + '</span></div>', "seven point five metres per second", ""),]))
SCENES.append(dict(padtop=170, beats=["So, formulas in one line each. Substitute: swap letters for numbers, negatives in brackets. Rearrange: undo the last step first.", "Next up is solving linear equations, where the same undo-it-backwards idea solves any equation, including ones written in words.", "And if you want more practice questions like these, the Show Your Working study guide for your course is linked below. See you in the next one."],
  label="Summary", layout="center", els=[
  (0, "up",  '<div class="srow"><span class="eq" style="width:420px;white-space:nowrap">Substitute</span><span class="sm">negatives in ( )</span></div>', "Substitute:", ""),
  (0, "up",  '<div class="srow"><span class="eq pn" style="width:420px;white-space:nowrap">Rearrange</span><span class="sm">undo the last step first</span></div>', "Rearrange:", ""),
  (1, "stamp", '<div class="tag gap">Next up: Solving linear equations →</div>', None, ""),]))

# --- packaging -------------------------------------------------------------
YT = dict(
    title="Rearranging Formulas: The 1 Rule for Changing the Subject",
    hook="How to substitute into a formula and how to rearrange formulas (change the subject), with worked examples: v = u + at, s = ut + ½at², a table of values, and E = ½mv². The one rule: undo the last step first.",
    chapters=["The change-the-subject question", "Formulas as recipes", "Example 1: substituting a negative",
              "Example 2: table of values", "Example 3: rearranging to find h", "Back to the question: v = u + at",
              "Common mistakes that cost marks", "Exam-style question: E = ½mv²", "Summary"],
    covered=["Substituting into linear and non-linear formulas, with negatives in brackets",
             "Building a table of values from a formula",
             "Changing the subject of a formula by undoing the steps in reverse order",
             "Rearranging formulas with a square and a square root",
             "The order and negative-sign mistakes that lose marks"],
    assumes="order of operations",
    problems=[(2, "Find s = ut + ½at² when u = 12, t = 3 and a = −9.8."),
              (3, "Make a table of values for C = 45 + 30h for h = 0 to 4."),
              (4, "Make h the subject of C = 45 + 30h and find h when C = 210."),
              (5, "Make t the subject of v = u + at."),
              (7, "Make v the subject of E = ½mv² and find v when E = 225 and m = 8.")],
    tags=["rearranging formulas", "changing the subject of a formula", "change the subject", "substitution into formulas",
          "substituting into formulas", "v = u + at", "table of values", "transposing formulas", "algebra formulas"],
    hashtags=["maths", "algebra", "formulas"],
)
THUMB = dict(title_a="CHANGE THE", title_b="SUBJECT", pen="v = u + at",
             head="UNDO IT <span class=\"hlwrap\">BACKWARDS<b></b></span>",
             stamp_big="t = ?", stamp_small="last first")
SHORTS = [dict(title="Don't divide first when changing the subject", scenes=[0, 5], caption_hook="Making t the subject? Don't divide first.")]
