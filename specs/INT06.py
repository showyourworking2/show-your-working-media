"""Area between two curves (INT06)."""
import math, re
from lib import graph, TICK, CROSS, hl, strike, frac, num

ID = "INT06"
TITLE = "Area between two curves"
FOOTER = "Integral calculus"

SCENES = []
SCENES.append(dict(padtop=150, beats=[
    "Quick one. Find the area between y equals x and y equals x squared, from x equals nought to x equals two.",
    "Lots of students integrate x minus x squared and get negative two thirds, then write that the area is two thirds. It looks right. But the curves cross at x equals one. The top curve swaps, so the pieces cancel.",
    "The fix is splitting where they cross, and then we'll handle top minus bottom and areas with several regions."],
  label="The hook", layout="center", els=[
  (0, "up",  '<div class="mono">Exam trap · the curves cross</div>', None, ""),
  (0, "pen", '<div class="pen huge">y = x and y = x² on [0, 2]</div>', "y equals x and y equals x squared", ""),
  (1, "pen", '<div class="pen mr big2">' + strike('∫ = −2/3, so area = 2/3') + '</div>', "negative two thirds", ""),
  (1, "stamp", '<div class="tag">Top swaps.</div>', "The top curve swaps", ""),
  (2, "up",  '<div class="big gap">Split where they ' + hl('cross') + '</div>', "The fix is splitting", ""),
  (2, "up",  '<div class="mono">top minus bottom · split · add</div>', "top minus bottom", ""),]))

SCENES.append(dict(padtop=100, beats=[
    "The area between two curves is top minus bottom.",
    "Slice the region into thin vertical strips. Each strip has height top minus bottom.",
    "Add the strips up with an integral. That's the integral of top minus bottom, between the crossings."],
  label="The idea", els=[
  (0, "up",  '<div class="mono">Area between curves</div>', None, ""),
  (0, "pen", '<div class="wl">' + num(1) + '<span class="pen">height = ' + hl('top − bottom') + '</span></div>', "top minus bottom", ""),
  (1, "pen", '<div class="wl">' + num(2) + '<span class="pen">thin strips, each top − bottom</span></div>', "thin vertical strips", ""),
  (2, "pen", '<div class="wl">' + num(3) + '<span class="pen">integrate between crossings</span></div>', "between the crossings", ""),]))

SCENES.append(dict(padtop=100, beats=[
    "Here is the method for the area between two curves.",
    "Step one. Find where the curves meet, by setting the two functions equal.",
    "Step two. Between meeting points, decide which curve is on top.",
    "Step three. Integrate top minus bottom on each piece. Then add them."],
  label="The rules", layout="center", els=[
  (0, "up",  '<div class="mono">Area between two curves</div>', None, ""),
  (1, "pen", '<div class="wl">' + num(1) + '<span class="pen">set f(x) = g(x) to find crossings</span></div>', "setting the two functions equal", ""),
  (2, "pen", '<div class="wl">' + num(2) + '<span class="pen">test a point: which is on top?</span></div>', "which curve is on top", ""),
  (3, "pen", '<div class="wl">' + num(3) + '<span class="pen">' + hl('∫ (top − bottom)') + ' on each piece</span></div>', "Integrate top minus bottom", ""),]))

SCENES.append(dict(padtop=60, beats=[
    "Example one. Find the area enclosed between y equals x plus two and y equals x squared.",
    "Set them equal. x squared equals x plus two, so x squared minus x minus two equals zero. That factorises to x minus two times x plus one. So x is negative one or two.",
    "Test x equals nought. The line gives two, and the parabola gives nought. So the line is on top.",
    "Integrate x plus two minus x squared. The antiderivative is x squared over two, plus two x, minus x cubed over three.",
    "At two, that's two plus four minus eight thirds, which is ten thirds. At negative one, it's a half minus two plus a third, which is negative seven sixths. Ten thirds minus negative seven sixths is twenty seven sixths. The area is nine over two."],
  label="Example 1", els=[
  (0, "up",  '<div class="mono">Example 1 · line and parabola</div>', None, ""),
  (0, "pen", '<div class="pen huge">y = x + 2 and y = x²</div>', "y equals x plus two", ""),
  (1, "pen", '<div class="wl">' + num(1) + '<span class="pen">x² = x + 2: x = −1, 2</span></div>', "x is negative one or two", ""),
  (2, "pen", '<div class="wl">' + num(2) + '<span class="pen">at x = 0: the line is on top</span></div>', "the line is on top", ""),
  (3, "pen", '<div class="wl">' + num(3) + '<span class="pen">F = x²/2 + 2x − x³/3</span></div>', "x squared over two", ""),
  (4, "pen", '<div class="wl">' + num(4) + '<span class="pen">F(2) − F(−1) = 10/3 + 7/6</span></div>', "At two", ""),
  (4, "up",  '<div class="res">' + TICK + '<span class="sm"><b>area = 9/2</b></span></div>', "The area is nine over two", ""),]))

SCENES.append(dict(padtop=60, beats=[
    "Example two. Find the total area between y equals x cubed and y equals x, from x equals negative one to one.",
    "Set them equal. x cubed minus x equals zero. The curves meet at negative one, nought and one.",
    "From nought to one, the line is on top. The area is the integral of x minus x cubed. That's a half minus a quarter, which is a quarter.",
    "From negative one to nought, the cubic is on top. By symmetry, that area is also a quarter.",
    "So the total area is a quarter plus a quarter, which is a half."],
  label="Example 2", els=[
  (0, "up",  '<div class="mono">Example 2 · two regions</div>', None, ""),
  (0, "pen", '<div class="pen huge">y = x³ and y = x on [−1, 1]</div>', "y equals x cubed and y equals x", ""),
  (1, "pen", '<div class="wl">' + num(1) + '<span class="pen">x³ = x: x = −1, 0, 1</span></div>', "negative one, nought and one", ""),
  (2, "pen", '<div class="wl">' + num(2) + '<span class="pen">[0, 1]: x on top → ¼</span></div>', "the line is on top", ""),
  (3, "pen", '<div class="wl">' + num(3) + '<span class="pen">[−1, 0]: x³ on top → ¼</span></div>', "the cubic is on top", ""),
  (4, "up",  '<div class="res">' + TICK + '<span class="sm"><b>total area = ½</b></span></div>', "which is a half", ""),]))

SCENES.append(dict(padtop=60, beats=[
    "Example three. Find the exact area between y equals e to the x and y equals e to the negative x, from x equals nought to one.",
    "They meet at x equals nought, and e to the x is on top after that.",
    "Integrate e to the x minus e to the negative x. The antiderivative is e to the x plus e to the negative x.",
    "At one, that's e plus one over e. At nought, it's two.",
    "The exact area is e plus one over e, minus two."],
  label="Example 3", els=[
  (0, "up",  '<div class="mono">Example 3 · exponentials</div>', None, ""),
  (0, "pen", '<div class="pen huge">y = eˣ and y = e⁻ˣ on [0, 1]</div>', "y equals e to the x", ""),
  (1, "pen", '<div class="wl">' + num(1) + '<span class="pen">meet at x = 0; eˣ on top after</span></div>', "e to the x is on top", ""),
  (2, "pen", '<div class="wl">' + num(2) + '<span class="pen">F = eˣ + e⁻ˣ</span></div>', "e to the x plus e to the negative x", ""),
  (3, "pen", '<div class="wl">' + num(3) + '<span class="pen">F(1) − F(0) = e + 1/e − 2</span></div>', "At one", ""),
  (4, "up",  '<div class="res">' + TICK + '<span class="sm"><b>area = e + 1/e − 2</b></span></div>', "The exact area", ""),]))

SCENES.append(dict(padtop=100, padtop_v=0, beats=[
    "Now back to the opening question. Find the area between y equals x and y equals x squared, from nought to two.",
    "Set them equal. x squared minus x equals zero, so x is nought or one. They cross at one, inside the interval, so split there.",
    "From nought to one, the line is on top. The integral of x minus x squared is a half minus a third, which is one sixth.",
    "From one to two, the parabola is on top. The integral of x squared minus x is two thirds, minus negative one sixth. That's five sixths.",
    "Add the areas. One sixth plus five sixths is one. The area isn't two thirds. It's one."],
  label="Back to the hook", layout="center", els=[
  (0, "pen", '<div class="pen huge">y = x and y = x² on [0, 2]</div>', "y equals x and y equals x squared", ""),
  (1, "pen", '<div class="wl">' + num(1) + '<span class="pen">cross at x = 1: split there</span></div>', "split there", ""),
  (2, "pen", '<div class="wl">' + num(2) + '<span class="pen">[0, 1]: x − x² → 1/6</span></div>', "one sixth", ""),
  (3, "pen", '<div class="wl">' + num(3) + '<span class="pen">[1, 2]: x² − x → 5/6</span></div>', "five sixths", ""),
  (4, "up",  '<div class="res">' + TICK + '<span class="sm"><b>area = 1</b></span></div>', "It's one", ""),]))

SCENES.append(dict(padtop=120, beats=[
    "Now, the mistakes that cost marks.",
    "Mistake one. Subtracting the wrong way round. Always take top minus bottom, so the area comes out positive.",
    "Mistake two. Ignoring a crossing inside the interval. After the curves cross, the top curve changes, so you have to split.",
    "Check which curve is on top before you integrate."],
  label="Mistakes that cost marks", layout="mistakes", els=[
  (0, "up",  '<div class="mid mr">Mistakes that cost marks</div>', None, ""),
  (1, "up",  '<div class="mono gap">Mistake 1 · the wrong way round</div>', None, ""),
  (1, "pen", '<div class="mrow"><div class="wrong">' + CROSS + '<span class="pen">' + strike('bottom − top = −5/6') + '</span></div></div>', "the wrong way round", ""),
  (1, "pen", '<div class="mrow"><div class="right">' + TICK + '<span class="pen">top − bottom = 5/6</span></div></div>', "top minus bottom", ""),
  (2, "up",  '<div class="mono gap">Mistake 2 · a crossing inside</div>', None, ""),
  (2, "pen", '<div class="mrow"><div class="wrong">' + CROSS + '<span class="pen">' + strike('one integral on [0, 2]') + '</span></div></div>', "Ignoring a crossing", ""),
  (2, "pen", '<div class="mrow"><div class="right">' + TICK + '<span class="pen">split where they cross</span></div></div>', "you have to split", ""),
  ]))

SCENES.append(dict(padtop=0, beats=[
    "To finish, an exam style question. Find the area enclosed between y equals x squared minus two x and y equals four minus x squared.",
    "Pause the video and have a go first.",
    "Welcome back. Set them equal. Two x squared minus two x minus four equals zero. Divide by two and factorise. x minus two times x plus one. So x is negative one or two.",
    "At x equals nought, the second curve gives four, and the first gives nought. So four minus x squared is on top.",
    "Integrate top minus bottom. That's four minus x squared, minus x squared minus two x, which is four plus two x minus two x squared.",
    "The antiderivative is four x plus x squared, minus two x cubed over three.",
    "At two, that's eight plus four minus sixteen thirds, which is twenty thirds. At negative one, it's negative four plus one plus two thirds, which is negative seven thirds. Twenty thirds minus negative seven thirds is twenty seven thirds, so the area is nine."],
  label="Exam-style question", pause=1, els=[
  (0, "up",  '<div class="qbox"><span class="tag small">Exam-style</span><span class="qtext">Area enclosed by y = x² − 2x and y = 4 − x².</span></div>', None, ""),
  (2, "pen", '<div class="wl s">' + num(1) + '<span class="pen">2x² − 2x − 4 = 0: x = −1, 2</span></div>', "negative one or two", ""),
  (3, "pen", '<div class="wl s">' + num(2) + '<span class="pen">4 − x² is on top</span></div>', "is on top", ""),
  (4, "pen", '<div class="wl s">' + num(3) + '<span class="pen">top − bottom = 4 + 2x − 2x²</span></div>', "four plus two x", ""),
  (5, "pen", '<div class="wl s">' + num(4) + '<span class="pen">F = 4x + x² − 2x³/3</span></div>', "four x plus x squared", ""),
  (6, "pen", '<div class="wl s">' + num(5) + '<span class="pen ans">' + hl('20/3 + 7/3 = 9') + '</span></div>', "At two", ""),]))

SCENES.append(dict(padtop=150, beats=[
    "So, area between two curves. It's top minus bottom, integrated between the crossings.",
    "Find where the curves meet, decide which is on top, integrate top minus bottom, and add the pieces.",
    "Never subtract the wrong way round, and split wherever the curves cross inside your limits.",
    "Next in the playlist is the trapezium rule.",
    "And if you want more practice questions like these, the Show Your Working study guide for your course is linked below. See you in the next one."],
  label="Summary", layout="center", els=[
  (0, "up",  '<div class="big">' + hl('top minus bottom') + '</div>', None, ""),
  (0, "up",  '<div class="srow"><span class="eq">∫</span><span class="sm">between the crossings</span></div>', "between the crossings", ""),
  (1, "up",  '<div class="srow"><span class="eq pn">test</span><span class="sm">which is on top</span></div>', "decide which is on top", ""),
  (2, "up",  '<div class="srow"><span class="eq mr">never</span><span class="sm">bottom minus top</span></div>', "Never subtract the wrong way round", ""),
  (3, "stamp", '<div class="tag gap">Next up: The trapezium rule →</div>', None, ""),]))

# --- packaging -------------------------------------------------------------
YT = dict(
    title="Area Between Two Curves: Top Minus Bottom",
    hook="How to find the area between two curves: finding the intersections, deciding which curve is on top, integrating top minus bottom, and splitting when the curves cross. Worked examples with a line and a parabola, x^3 and x, and e^x and e^(-x), an exam-style enclosed area, plus the exam trap with y = x and y = x^2 on [0, 2].",
    chapters=["The curves that cross", "Area is top minus bottom", "The three step method",
              "Example 1: line and parabola", "Example 2: two regions", "Example 3: exponentials",
              "Back to the hook: x and x^2", "Common mistakes that cost marks", "Exam-style enclosed area", "Summary"],
    covered=["Area between two curves as top minus bottom",
             "Finding intersections by setting functions equal",
             "Deciding which curve is on top",
             "Splitting at crossings inside the interval",
             "Exact answers with exponentials",
             "Subtracting the wrong way round"],
    assumes="definite integrals and solving quadratics",
    problems=[(0, "Find the area between y = x and y = x^2 from x = 0 to x = 2."),
              (3, "Find the area enclosed between y = x + 2 and y = x^2."),
              (4, "Find the total area between y = x^3 and y = x from x = -1 to 1."),
              (5, "Find the exact area between y = e^x and y = e^(-x) from x = 0 to 1."),
              (8, "Find the area enclosed between y = x^2 - 2x and y = 4 - x^2.")],
    tags=["area between two curves", "top minus bottom", "area enclosed by curves", "integration area between curves", "intersection of curves integral",
          "split at intersection", "integration maths methods", "definite integral area", "maths methods calculus"],
    hashtags=["maths", "calculus", "integration"],
)
THUMB = dict(title_a="AREA BETWEEN", title_b="TWO CURVES", pen="y = x and y = x² on [0, 2]",
             head="<span class=\"hlwrap\">TOP<b></b></span> MINUS BOTTOM",
             stamp_big="1", stamp_small="not 2/3")
SHORTS = [dict(title="Area between y = x and y = x² on [0,2]: it isn't 2/3", scenes=[0, 6],
               caption_hook="Integrate and you get negative two thirds. The top curve swaps.")]
