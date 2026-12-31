"""Differential equations (SCA11)."""
ID = "SCA11"
TITLE = "Differential equations"
FOOTER = "Further calculus"
from lib import graph, argand, bell, net, table, TICK, CROSS, hl, strike, frac, num
def L(n, t, c="wl"): return '<div class="%s">' % c + num(n) + '<span class="pen">' + t + '</span></div>'
def P(t, c="pen huge"): return '<div class="%s">%s</div>' % (c, t)
def mono(t, c="mono"): return '<div class="%s">%s</div>' % (c, t)
def res(t, c="res"): return '<div class="%s">' % c + TICK + '<span class="sm">' + t + '</span></div>'
def bad(t): return '<div class="mrow"><div class="wrong">' + CROSS + '<span class="pen">' + strike(t) + '</span></div></div>'
def good(t): return '<div class="mrow"><div class="right">' + TICK + '<span class="pen">' + t + '</span></div></div>'
def srow(a, b, c=""): return '<div class="srow"><span class="eq %s">%s</span><span class="sm">%s</span></div>' % (c, a, b)
def exam(t): return '<div class="qbox"><span class="tag small">Exam-style</span><span class="qtext">%s</span></div>' % t
def ans(t): return '<div class="answer">' + hl(t) + '</div>'
def nxt(t): return '<div class="tag gap">Next up: %s →</div>' % t
def tb(rows, px=36): return '<div>' + table(rows).replace('<table class="tbl">', '<table class="tbl" style="font-size:%dpx">' % px) + '</div>'
SIGN = "And if you want more practice questions like these, the Show Your Working study guide for your course is linked below. See you in the next one."
def S(label, beats, els, padtop=60, **kw):
    SCENES.append(dict(label=label, beats=beats, els=els, padtop=padtop, **kw))
def mistakes(intro_a, wa, ra, ta, intro_b, wb, rb, tb_, beats, anchors):
    S("Mistakes that cost marks", beats, [
      (0, "up", '<div class="mid mr">Mistakes that cost marks</div>', None, ""),
      (1, "up", mono("Mistake 1 · " + intro_a, "mono gap"), None, ""),
      (1, "pen", bad(wa), anchors[0], ""), (2, "pen", good(ra), anchors[1], ""),
      (3, "up", mono("Mistake 2 · " + intro_b, "mono gap"), None, ""),
      (3, "pen", bad(wb), anchors[2], ""), (4, "pen", good(rb), anchors[3], "")], padtop=100, layout="mistakes")
SCENES = []
import math
DY = frac("dy","dx")
S("The hook", [
 "Solve this. d y d x equals two y, and y is three when x is zero.",
 "A lot of students write y equals e to the two x, plus two. It even gives three when x is zero. So it looks right.",
 "But it's wrong. By x equals one it's less than half the real answer. And it's all because of where they put the plus c."],
 [(0,"up",mono("Specialist · differential equations"),None,""),(0,"pen",'<div class="pen big2">'+DY+' = 2y, &nbsp;y(0) = 3</div>',"d y d x equals",""),(1,"pen",'<div class="pen big2">y = e<sup>2x</sup> + 2 ?</div>',"y equals e",""),(2,"stamp",ans("where does + c go?"),"where they put","")], padtop=90, layout="center")
S("What a solution is", [
 "A differential equation has a derivative in it. The solution isn't a number. It's a function.",
 "To check a solution, substitute it in. Try y equals e to the two x, plus two.",
 "The left side, d y d x, is two e to the two x. The right side, two y, is two e to the two x, plus four. They don't match. So it isn't a solution.",
 "The general solution has a constant in it, so it's a whole family of curves. An initial condition, like y is three when x is zero, picks out one of them. That's the particular solution."],
 [(0,"up",'<div class="mid">The solution is a function</div>',"It's a function",""),(1,"pen",L(1,"test y = e<sup>2x</sup> + 2 in "+DY+" = 2y","wl s"),"Try y equals",""),(2,"pen",L(2,"2e<sup>2x</sup> ≠ 2e<sup>2x</sup> + 4","wl s"),"The right side",""),(3,"pen",L(3,"general solution: has a constant","wl s"),"The general solution",""),(3,"pen",L(4,"particular: use the condition","wl s"),"picks out one","")], padtop=60)
S("Example 1 · dy/dx = f(x)", [
 "There are three types. The first has only x on the right. Example one. d y d x equals six x squared minus four, and y is three when x is one.",
 "Just integrate. y equals two x cubed, minus four x, plus c. That's the general solution.",
 "Now use the condition. Three equals two minus four plus c. So c is five.",
 "y equals two x cubed, minus four x, plus five."],
 [(0,"pen",'<div class="pen big2">'+DY+' = 6x² − 4, &nbsp;y(1) = 3</div>',"d y d x equals",""),(1,"pen",L(1,"y = 2x³ − 4x + c"),"y equals two",""),(2,"pen",L(2,"3 = 2 − 4 + c, &nbsp;c = 5"),"Three equals two",""),(3,"up",res("y = 2x³ − 4x + 5"),"y equals two","")], padtop=70)
S("Example 2 · dy/dx = g(y)", [
 "The second type has only y on the right. Example two. d y d x equals y squared, and y is a half when x is zero.",
 "You can't integrate y squared with respect to x, because you don't know what y is yet. So get the y's on the left. Divide by y squared.",
 "Integrate both sides. One over y squared, d y, on the left. One, d x, on the right.",
 "Negative one over y equals x plus c. You only need one constant.",
 "Put in the condition. Negative one over a half is negative two. So c is negative two.",
 "Negative one over y is x minus two. Flip it and change the sign. y equals one over, two minus x. That works for x less than two."],
 [(0,"pen",'<div class="pen big2">'+DY+' = y², &nbsp;y(0) = 1/2</div>',"d y d x equals",""),(1,"pen",L(1,frac("1","y²")+" "+DY+" = 1","wl s"),"Divide by y",""),(2,"pen",L(2,"∫ "+frac("1","y²")+" dy = ∫ 1 dx","wl s"),"One over y",""),(3,"pen",L(3,"−1/y = x + c","wl s"),"Negative one over",""),(4,"pen",L(4,"−1 ÷ (1/2) = 0 + c, &nbsp;c = −2","wl s"),"So c is",""),(5,"up",res("y = 1/(2 − x), &nbsp;x &lt; 2","res s"),"y equals one","")], padtop=0)
S("Example 3 · separable", [
 "The third type has both. If you can write it as something in x, times something in y, it's separable. Example three. d y d x equals x over y, and y is negative three when x is zero.",
 "Move the y's to the left and the x's to the right. y d y equals x d x.",
 "Integrate both sides. y squared over two equals x squared over two, plus c.",
 "Put in zero and negative three. Nine over two equals c. Multiply everything by two, and y squared equals x squared plus nine.",
 "Now the square root. Is it plus or minus? y has to be negative three at the start, so it's the negative one.",
 "y equals negative root, x squared plus nine."],
 [(0,"pen",'<div class="pen big2">'+DY+' = x/y, &nbsp;y(0) = −3</div>',"d y d x equals",""),(1,"pen",L(1,"∫ y dy = ∫ x dx","wl s"),"y d y equals",""),(2,"pen",L(2,"y²/2 = x²/2 + c","wl s"),"y squared over two",""),(3,"pen",L(3,"c = 9/2, &nbsp;y² = x² + 9","wl s"),"Nine over two",""),(5,"up",res("y = −√(x² + 9)"),"y equals negative","")], padtop=30,
 right=graph("g1", 560, 460, (-5, 5), (-7, 7), [(lambda x: -(x*x+9)**0.5, "blue"), (lambda x: (x*x+9)**0.5, "ink")], points=[(0, -3)], labels=[(0.1, -2.6, "(0, −3)")]), right_beat=4, right_at="Is it plus")
S("Back to the hook", [
 "Back to d y d x equals two y, with y equal to three when x is zero. Divide by y, and integrate both sides.",
 "On the left you get the natural log of the absolute value of y. On the right, two x plus c. The c goes in here, as soon as you integrate.",
 "Now take e to the power of both sides. y is e to the, two x plus c. By the index laws, that's e to the two x, times e to the c.",
 "So the constant multiplies. Call it A. It can be negative too. y equals A e to the two x. When x is zero, y is three, so A is three. y equals three e to the two x.",
 "At x equals one, that's about twenty two. The wrong one gives nine point four. If you only add the c at the very end, you miss it completely."],
 [(0,"pen",L(1,"∫ "+frac("1","y")+" dy = ∫ 2 dx","wl s"),"Divide by y",""),(1,"pen",L(2,"ln|y| = 2x + c","wl s"),"On the left",""),(2,"pen",L(3,"y = e<sup>2x + c</sup> = e<sup>c</sup> e<sup>2x</sup>","wl s"),"y is e to",""),(3,"up",res("y = Ae<sup>2x</sup>, &nbsp;A = 3: &nbsp;<b>y = 3e<sup>2x</sup></b>"),"y equals A e",""),(4,"stamp",ans("22.2, not 9.4"),"The wrong one","")], padtop=50,
 right=graph("g2", 560, 480, (-1, 1.3), (-2, 25), [(lambda x: 3*math.exp(2*x) if 3*math.exp(2*x) < 25 else None, "blue"), (lambda x: math.exp(2*x)+2, "maroon")], points=[(0, 3), (1, 3*math.exp(2)), (1, math.exp(2)+2)], labels=[(0.98, 20.5, "22.2"), (0.98, 7, "9.4"), (1, "1")]), right_beat=4, right_at="At x equals one")
mistakes("where c goes", "ln|y| = 2x, y = e²ˣ + c", "ln|y| = 2x + c, y = Ae²ˣ", "",
 "separating", "dy/dx = 2y, so y = y² + c", "(1/y) dy = 2 dx, then integrate", "",
 ["Now, the mistakes that cost marks.",
  "Mistake one. Adding c at the end. After you've taken e of both sides, it's too late.",
  "Put the c in on the line where you integrate. Then it turns into a multiplier.",
  "Mistake two. Integrating before you separate. d y d x equals two y, so students write y squared.",
  "That would be integrating with respect to y on one side only. Get all the y's with d y, and all the x's with d x, first."],
 ["Adding c at","Put the c","Integrating before","Get all the"])
S("Exam-style question", [
 "Here's an exam style question. Part a. Verify that y equals x squared, plus two over x, is a solution of x d y d x, plus y, equals three x squared. Part b. Solve d y d x equals two x, times y minus one, given y is four when x is zero. Part c. Find y when x is one, to two decimal places.",
 "Pause the video and have a go first.",
 "Welcome back. Part a. Differentiate. d y d x is two x, minus two over x squared. Times x is two x squared, minus two over x.",
 "Add y, which is x squared plus two over x. The two over x's cancel, and you get three x squared. Verified.",
 "Part b. Separate. One over y minus one, d y, equals two x d x. Integrate, and you get the natural log of the absolute value of y minus one, equals x squared plus c.",
 "Take e of both sides, like before. y minus one is A e to the x squared. At zero, four minus one is A. Three. So y is one, plus three e to the x squared.",
 "Part c. At x equals one, that's one plus three e. Nine point one five."],
 [(0,"up",exam("(a) Verify that y = x² + 2/x satisfies x dy/dx + y = 3x². (b) Solve dy/dx = 2x(y − 1), y(0) = 4. (c) Find y(1) to 2 decimal places."),None,""),
  (2,"pen",L(1,"x(2x − 2/x²) = 2x² − 2/x","wl s"),"Times x is",""),(3,"up",res("(a) 2x² − 2/x + x² + 2/x = 3x²","res s"),"The two over",""),(4,"pen",L(2,"∫ 1/(y − 1) dy = ∫ 2x dx, &nbsp;ln|y − 1| = x² + c","wl s"),"One over y",""),(5,"up",res("(b) y − 1 = Ae<sup>x²</sup>, A = 3: &nbsp;y = 1 + 3e<sup>x²</sup>","res s"),"y minus one is A",""),(6,"up",res("(c) 1 + 3e ≈ 9.15","res s"),"At x equals one","")], padtop=0, pause=1)
S("Summary", [
 "So, if there's only x on the right, just integrate. If there's a y, separate first. Put the plus c in as soon as you integrate. Then use the condition to find it, and pick the right sign.",
 "Next up is slope fields and Euler's method.", SIGN],
 [(0,"up",'<div class="mid">'+hl("Separate, integrate, + c")+'</div>',None,""),(0,"up",srow("only x","just integrate"),"just integrate",""),(0,"up",srow("has a y","separate first","pn"),"separate first",""),(0,"up",srow("+ c","when you integrate","mr"),"Put the plus",""),
  (1,"stamp",nxt("Slope fields"),None,"")], padtop=130, layout="center")
YT = dict(title="Separable Differential Equations: 1 Misplaced + c",
 hook="How to solve first-order differential equations: checking a solution, dy/dx = f(x), dy/dx = g(y) and separation of variables, with initial conditions.",
 chapters=["The answer that looks right","What a solution is","Example 1: only x on the right","Example 2: only y on the right","Example 3: separation of variables","Back to the + c","Common mistakes that cost marks","Exam-style question","Summary"],
 covered=["Verifying a solution","General and particular solutions","dy/dx = f(x) and dy/dx = g(y)","Separation of variables","Choosing the sign from the initial condition"],
 assumes="integration, including ∫ 1/x dx, and log and index laws",
 problems=[(2,"Solve dy/dx = 6x² − 4, y(1) = 3."),(3,"Solve dy/dx = y², y(0) = 1/2."),(4,"Solve dy/dx = x/y, y(0) = −3."),(7,"Verify a solution of x dy/dx + y = 3x², then solve dy/dx = 2x(y − 1), y(0) = 4.")],
 tags=["separable differential equations","differential equations","separation of variables","initial condition","general solution","particular solution","specialist maths","extension maths","first order differential equation"],
 hashtags=["maths","calculus","specialistmaths"])
THUMB = dict(title_a="DIFFERENTIAL ", title_b="EQS", pen="y = e²ˣ + c", head='WHERE DOES <span class="hlwrap">+ C GO?<b></b></span>', stamp_big="+ c", stamp_small="too late")
SHORTS = [dict(title="It gives y(0) = 3. It's still wrong", scenes=[0, 5], caption_hook="One misplaced + c, and it's less than half the real answer.")]
