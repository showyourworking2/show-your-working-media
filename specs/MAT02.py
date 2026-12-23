"""Matrix arithmetic and multiplication (MAT02)."""
from lib import TICK, CROSS, hl, strike, num

ID = "MAT02"
TITLE = "Matrix arithmetic"
FOOTER = "Matrices"

def L(n, t, c="wl"): return '<div class="%s">' % c + num(n) + '<span class="pen">' + t + '</span></div>'
def mx(rows, name=""):
    cells = "".join("<tr>" + "".join('<td style="padding:2px 22px;text-align:center">%s</td>' % c for c in r) + "</tr>" for r in rows)
    br = ('<span style="display:inline-block;width:16px;align-self:stretch;border:5px solid #1F3A7A;border-%s:none"></span>')
    return ('<span style="display:inline-flex;align-items:center;vertical-align:middle">' + (name and name + " =&nbsp;") + br % "right"
            + '<table style="border-collapse:collapse;line-height:1.15">' + cells + "</table>" + br % "left" + "</span>")
def P(t, c="pen huge"): return '<div class="%s">%s</div>' % (c, t)
A = [[1, 2], [3, 4]]
B = [[5, 6], [7, 8]]

SCENES = []
SCENES.append(dict(padtop=130, beats=[
    "Here are two two by two matrices. To multiply them, do you just multiply the matching numbers?",
    "That gives five, twelve, twenty one and thirty two.",
    "It's wrong. Matrix multiplication works row by column, and the top left answer is nineteen."],
  label="The hook", layout="center", els=[
  (0, "pen", P(mx(A) + " " + mx(B)), None, ""),
  (1, "pen", P(mx([[5, 12], [21, 32]]) + " ?"), "gives five", ""),
  (2, "stamp", '<div class="tag">No. Row × column.</div>', "row by column", ""),]))
SCENES.append(dict(padtop=30, beats=[
    "Adding and subtracting are the easy part. The two matrices must have the same order.",
    "Then work element by element. One plus five is six, two plus six is eight, and so on.",
    "Subtracting works the same way.",
    "A scalar is just a number. Multiplying by three means every element is tripled."],
  label="Add, subtract, scalar", layout="center", els=[
  (0, "up",  '<div class="mid">Same order only</div>', None, ""),
  (1, "pen", P("A + B = " + mx([[6, 8], [10, 12]]), "pen"), "element by element", ""),
  (2, "pen", P("B − A = " + mx([[4, 4], [4, 4]]), "pen"), "Subtracting works", ""),
  (3, "pen", P("3A = " + mx([[3, 6], [9, 12]]), "pen"), "A scalar is", ""),]))
SCENES.append(dict(padtop=80, beats=[
    "Before you multiply, check the orders.",
    "Write them side by side, for example two by three, then three by one.",
    "The inside numbers must match. Here they're both three, so the product exists.",
    "The outside numbers give the order of the answer, two by one.",
    "Flip them around, three by one then two by three, and the inside numbers are one and two, so it isn't defined."],
  label="Can you multiply?", layout="center", els=[
  (0, "up",  '<div class="mid">Check the orders first</div>', None, ""),
  (1, "pen", P("(2 × 3)(3 × 1)"), "side by side", ""),
  (2, "pen", P("inside match: 3 = 3"), "inside numbers must", ""),
  (3, "pen", P(hl("answer is 2 × 1")), "outside numbers", ""),
  (4, "pen", P("(3 × 1)(2 × 3): not defined", "pen"), "Flip them", ""),]))
SCENES.append(dict(padtop=80, beats=[
    "Now multiply. Take row one of A and column one of B.",
    "Multiply in pairs and add. One times five, plus two times seven, is nineteen.",
    "Row one with column two gives one times six plus two times eight, which is twenty two.",
    "Row two gives forty three and fifty.",
    "So the product is nineteen, twenty two, forty three, fifty."],
  label="Row by column", layout="center", els=[
  (0, "up",  '<div class="mid">Row × column, then add</div>', None, ""),
  (1, "pen", P("1×5 + 2×7 = 19"), "Multiply in pairs", ""),
  (2, "pen", P("1×6 + 2×8 = 22"), "column two gives", ""),
  (3, "pen", P("3×5 + 4×7 = 43,  3×6 + 4×8 = 50"), "Row two", ""),
  (4, "pen", P("AB = " + mx([[19, 22], [43, 50]])), "So the product", ""),]))
SCENES.append(dict(padtop=80, beats=[
    "Order matters. B times A takes the rows of B and the columns of A.",
    "The top left element is five times one plus six times three, which is twenty three.",
    "The full answer is twenty three, thirty four, thirty one, forty six.",
    "That's different from A B, so in general you can't swap the order."],
  label="AB is not BA", layout="center", els=[
  (0, "up",  '<div class="mid">Try it the other way</div>', None, ""),
  (1, "pen", P("5×1 + 6×3 = 23"), "top left", ""),
  (2, "pen", P("BA = " + mx([[23, 34], [31, 46]])), "full answer", ""),
  (3, "stamp", '<div class="answer">' + hl('AB ≠ BA') + '</div>', "can't swap", ""),]))
SCENES.append(dict(padtop=40, beats=[
    "The same method works up to three by three, and it's useful in context.",
    "Suppose a two by three matrix holds two days of sales, and a three by one matrix holds the prices, five, four and three dollars.",
    "The first day is twelve pies, eight rolls and five drinks, so it's sixty plus thirty two plus fifteen, one hundred and seven dollars.",
    "The second day is forty five plus fifty six plus eighteen, one hundred and nineteen dollars."],
  label="Sales times prices", layout="center", els=[
  (0, "up",  '<div class="mid">Quantities × prices</div>', None, ""),
  (1, "pen", P(mx([[12, 8, 5], [9, 14, 6]]) + " " + mx([[5], [4], [3]])), "two days of sales", ""),
  (2, "pen", P("60 + 32 + 15 = 107", "pen"), "first day", ""),
  (3, "pen", P("45 + 56 + 18 = 119", "pen"), "second day", ""),
  (3, "pen", P(hl("revenue: $107 then $119"), "pen huge"), "nineteen dollars", ""),]))
SCENES.append(dict(padtop=120, beats=[
    "Now the mistakes that cost marks.",
    "Mistake one. Multiplying matching elements.",
    "Use row by column instead.",
    "Mistake two. Assuming you can swap the order.",
    "Keep the matrices in the order the question gives them."],
  label="Mistakes that cost marks", layout="mistakes", els=[
  (0, "up",  '<div class="mid mr">Mistakes that cost marks</div>', None, ""),
  (1, "up",  '<div class="mono gap">Mistake 1 · elements</div>', None, ""),
  (1, "pen", '<div class="mrow"><div class="wrong">' + CROSS + '<span class="pen">' + strike('top left = 1×5') + '</span></div></div>', "matching elements", ""),
  (2, "pen", '<div class="mrow"><div class="right">' + TICK + '<span class="pen">1×5 + 2×7</span></div></div>', "row by column", ""),
  (3, "up",  '<div class="mono gap">Mistake 2 · swapping</div>', None, ""),
  (3, "pen", '<div class="mrow"><div class="wrong">' + CROSS + '<span class="pen">' + strike('AB = BA') + '</span></div></div>', "swap the order", ""),
  (4, "pen", '<div class="mrow"><div class="right">' + TICK + '<span class="pen">keep the order</span></div></div>', "question gives", ""),]))
SCENES.append(dict(padtop=40, beats=[
    "Here's an exam style question. P has rows two, one, and zero, three. Q is a column with four and five.",
    "Does P Q exist, and if so, what is it? What about Q P?",
    "Pause the video and have a go first.",
    "Welcome back. The orders are two by two and two by one. The inside numbers match, so P Q is two by one.",
    "The top is two times four plus one times five, thirteen. The bottom is zero times four plus three times five, fifteen.",
    "Q P would be two by one times two by two. One doesn't match two, so it isn't defined."],
  label="Exam-style question", pause=2, els=[
  (0, "up",  '<div class="qbox"><span class="tag small">Exam-style</span><span class="qtext">P has rows (2, 1) and (0, 3). Q is the column (4, 5). Find PQ, if it exists. Does QP exist?</span></div>', None, ""),
  (3, "pen", L(1, '(2×2)(2×1) → 2×1', "wl s"), "orders are", ""),
  (4, "pen", L(2, 'top: 2×4 + 1×5 = 13', "wl s"), "top is", ""),
  (4, "pen", L(3, 'bottom: 0×4 + 3×5 = 15', "wl s"), "bottom is", ""),
  (5, "pen", L(4, hl('QP not defined'), "wl s"), "isn't defined", ""),]))
SCENES.append(dict(padtop=170, beats=[
    "So, add only matrices of the same order, check the inside numbers before you multiply, and go row by column.",
    "Next up in the playlist is more on matrices and their applications.",
    "And if you want more practice questions like these, the Show Your Working study guide for your course is linked below. See you in the next one."],
  label="Summary", layout="center", els=[
  (0, "up",  '<div class="srow"><span class="eq">1</span><span class="sm">add: same order</span></div>', "same order", ""),
  (0, "up",  '<div class="srow"><span class="eq pn">2</span><span class="sm">inside numbers match</span></div>', "inside numbers", ""),
  (0, "up",  '<div class="srow"><span class="eq mr">3</span><span class="sm">row × column</span></div>', "row by column", ""),
  (1, "stamp", '<div class="tag gap">Next up: Applications →</div>', None, ""),]))

YT = dict(
    title="Matrix Multiplication: Row by Column",
    hook="How to add, subtract and scale matrices, decide when two matrices can be multiplied, and multiply them by hand.",
    chapters=["Multiply matching numbers?", "Add, subtract and scalar multiply", "Can you multiply?", "Row by column",
              "AB is not BA", "Sales times prices", "Common mistakes that cost marks", "Exam-style question", "Summary"],
    covered=["Matrix addition and subtraction", "Scalar multiplication", "Conditions for multiplication", "Multiplying by hand", "Why order matters"],
    assumes="the order of a matrix",
    problems=[(3, "Multiply two 2 × 2 matrices."), (7, "Decide whether PQ and QP exist and evaluate.")],
    tags=["matrix multiplication", "matrices", "matrix addition", "scalar multiplication", "row by column", "matrix order", "general maths", "specialist maths"],
    hashtags=["maths", "matrices", "matrixmultiplication"],
)
THUMB = dict(title_a="MATRIX ", title_b="TIMES", pen="row × column",
             head="NOT 5, <span class=\"hlwrap\">IT'S 19<b></b></span>", stamp_big="AB≠BA", stamp_small="order!")
SHORTS = [dict(title="Matrix multiplication is not element by element", scenes=[0, 3, 4], caption_hook="Row by column, then add.")]
