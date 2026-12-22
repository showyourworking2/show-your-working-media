"""Matrix basics: order, types and storing information (MAT01)."""
from lib import TICK, CROSS, hl, strike, num, table

ID = "MAT01"
TITLE = "Matrix basics"
FOOTER = "Matrices"

def L(n, t, c="wl"): return '<div class="%s">' % c + num(n) + '<span class="pen">' + t + '</span></div>'
def mx(rows, name=""):
    cells = "".join("<tr>" + "".join('<td style="padding:2px 22px;text-align:center">%s</td>' % c for c in r) + "</tr>" for r in rows)
    br = ('<span style="display:inline-block;width:16px;align-self:stretch;border:5px solid #1F3A7A;border-%s:none"></span>')
    return ('<span style="display:inline-flex;align-items:center;vertical-align:middle">' + (name and name + " =&nbsp;") + br % "right"
            + '<table style="border-collapse:collapse;line-height:1.15">' + cells + "</table>" + br % "left" + "</span>")
def P(t, c="pen huge"): return '<div class="%s">%s</div>' % (c, t)

SALES = [[12, 8, 5], [9, 14, 6]]

SCENES = []
SCENES.append(dict(padtop=130, beats=[
    "Here's a matrix with two rows and three columns.",
    "So its order is three by two, because there are three numbers going across?",
    "No. Order is always rows first, then columns, so this is a two by three matrix."],
  label="The hook", layout="center", els=[
  (0, "pen", P(mx(SALES)), None, ""),
  (1, "up",  '<div class="mid">Order 3 × 2?</div>', None, ""),
  (2, "stamp", '<div class="tag">No. 2 × 3.</div>', "rows first", ""),]))
SCENES.append(dict(padtop=80, beats=[
    "A matrix is a rectangle of numbers arranged in rows and columns.",
    "Rows run across, and columns run down.",
    "A matrix with m rows and n columns has order m by n.",
    "Each number is an element. A sub two three means the element in row two, column three, which here is six."],
  label="Rows, columns and order", layout="center", els=[
  (0, "up",  '<div class="mid">Order = rows × columns</div>', None, ""),
  (1, "pen", P(mx(SALES, "A")), "Rows run", ""),
  (2, "pen", P("order: 2 × 3"), "has order", ""),
  (3, "pen", P(hl("a₂₃ = 6")), "Each number", ""),]))
SCENES.append(dict(padtop=80, beats=[
    "Matrices are useful because they store information neatly.",
    "A shop sells pies, rolls and drinks. The rows are Monday and Tuesday.",
    "Monday it sold twelve pies, eight rolls and five drinks. Tuesday it sold nine, fourteen and six.",
    "The position of each number tells you what it means, so always know what the rows and columns stand for."],
  label="Storing information", layout="center", els=[
  (0, "up",  '<div class="mid">Position gives meaning</div>', None, ""),
  (1, "up",  table([["", "pies", "rolls", "drinks"], ["Mon", "12", "8", "5"], ["Tue", "9", "14", "6"]]), "The rows", ""),
  (3, "pen", P(mx(SALES, "S")), "position of each", ""),]))
SCENES.append(dict(padtop=80, beats=[
    "Some shapes have names. A row matrix has just one row.",
    "A column matrix has just one column.",
    "A square matrix has the same number of rows as columns.",
    "Those names depend only on the order, not on the numbers inside."],
  label="Row, column and square", layout="center", els=[
  (0, "pen", P("row: " + mx([[4, 7, 2]])), "row matrix has", ""),
  (1, "pen", P("column: " + mx([[3], [8]])), "column matrix", ""),
  (2, "pen", P("square: " + mx([[5, 1], [0, 9]])), "square matrix", ""),]))
SCENES.append(dict(padtop=80, beats=[
    "Two more are special. A zero matrix has every element equal to zero, and it can be any order.",
    "Adding it changes nothing.",
    "An identity matrix is square, with ones down the leading diagonal and zeros everywhere else.",
    "The leading diagonal runs from the top left to the bottom right. Multiplying by the identity leaves a matrix unchanged."],
  label="Zero and identity", layout="center", els=[
  (0, "pen", P("zero: " + mx([[0, 0], [0, 0]])), "zero matrix", ""),
  (2, "pen", P("identity: I = " + mx([[1, 0], [0, 1]])), "identity matrix", ""),
  (3, "pen", P(hl("IA = A"), "pen"), "leaves a matrix", ""),]))
SCENES.append(dict(padtop=100, beats=[
    "Matrices can also describe who is connected to whom.",
    "Put a one if two towns have a direct road, and a zero if they don't.",
    "Town A has roads to B and to C, but B and C aren't joined.",
    "Two way roads make the matrix symmetric, so row one matches column one."],
  label="Connections", layout="center", els=[
  (0, "up",  '<div class="mid">Roads between A, B, C</div>', None, ""),
  (1, "pen", P("1 = direct road, 0 = none", "pen"), "Put a one", ""),
  (2, "pen", P(mx([[0, 1, 1], [1, 0, 0], [1, 0, 0]], "R")), "Town A has", ""),
  (3, "pen", P(hl("symmetric"), "pen"), "symmetric", ""),]))
SCENES.append(dict(padtop=120, beats=[
    "Now the mistakes that cost marks.",
    "Mistake one. Writing the order as columns by rows.",
    "Rows always come first.",
    "Mistake two. Calling any matrix full of ones an identity.",
    "An identity has ones on the leading diagonal only, with zeros elsewhere."],
  label="Mistakes that cost marks", layout="mistakes", els=[
  (0, "up",  '<div class="mid mr">Mistakes that cost marks</div>', None, ""),
  (1, "up",  '<div class="mono gap">Mistake 1 · order</div>', None, ""),
  (1, "pen", '<div class="mrow"><div class="wrong">' + CROSS + '<span class="pen">' + strike('columns × rows') + '</span></div></div>', "columns by rows", ""),
  (2, "pen", '<div class="mrow"><div class="right">' + TICK + '<span class="pen">rows × columns</span></div></div>', "Rows always", ""),
  (3, "up",  '<div class="mono gap">Mistake 2 · identity</div>', None, ""),
  (3, "pen", '<div class="mrow"><div class="wrong">' + CROSS + '<span class="pen">' + strike('all ones') + '</span></div></div>', "full of ones", ""),
  (4, "pen", '<div class="mrow"><div class="right">' + TICK + '<span class="pen">ones on the diagonal</span></div></div>', "diagonal only", ""),]))
SCENES.append(dict(padtop=40, beats=[
    "Here's an exam style question. Matrix M has rows four, zero, minus two, and seven, one, five.",
    "State the order, find m sub two one, and say whether M is square.",
    "Pause the video and have a go first.",
    "Welcome back. There are two rows and three columns, so the order is two by three.",
    "M sub two one is in row two, column one, so it's seven.",
    "It isn't square, because two doesn't equal three."],
  label="Exam-style question", pause=2, els=[
  (0, "up",  '<div class="qbox"><span class="tag small">Exam-style</span><span class="qtext">M has rows (4, 0, −2) and (7, 1, 5). State the order, find m₂₁, and say whether M is square.</span></div>', None, ""),
  (3, "pen", L(1, 'order 2 × 3', "wl s"), "two rows and", ""),
  (4, "pen", L(2, 'm₂₁ = 7', "wl s"), "row two, column one", ""),
  (5, "pen", L(3, hl('not square: 2 ≠ 3'), "wl s"), "isn't square", ""),]))
SCENES.append(dict(padtop=170, beats=[
    "So, order is rows by columns, position gives meaning, and the identity has ones down the leading diagonal.",
    "Next up in the playlist is matrix arithmetic and multiplication.",
    "And if you want more practice questions like these, the Show Your Working study guide for your course is linked below. See you in the next one."],
  label="Summary", layout="center", els=[
  (0, "up",  '<div class="srow"><span class="eq">1</span><span class="sm">rows × columns</span></div>', "rows by columns", ""),
  (0, "up",  '<div class="srow"><span class="eq pn">2</span><span class="sm">position gives meaning</span></div>', "position gives", ""),
  (0, "up",  '<div class="srow"><span class="eq mr">3</span><span class="sm">identity: diagonal ones</span></div>', "leading diagonal", ""),
  (1, "stamp", '<div class="tag gap">Next up: Multiplying →</div>', None, ""),]))

YT = dict(
    title="Matrix Basics: Order, Types and Storing Data",
    hook="What a matrix is, how to state its order and elements, the special types, and how matrices store information.",
    chapters=["2 × 3 or 3 × 2?", "Rows, columns and order", "Storing information", "Row, column and square matrices",
              "Zero and identity matrices", "Connection matrices", "Common mistakes that cost marks", "Exam-style question", "Summary"],
    covered=["Order of a matrix", "Elements and notation", "Row, column, square, zero and identity matrices", "Storing data and connections"],
    assumes="nothing about matrices",
    problems=[(2, "Store two days of shop sales in a matrix."), (7, "State the order and an element of a matrix.")],
    tags=["matrices", "matrix order", "identity matrix", "zero matrix", "square matrix", "matrix basics", "adjacency matrix", "general maths"],
    hashtags=["maths", "matrices", "matrix"],
)
THUMB = dict(title_a="MATRIX ", title_b="BASICS", pen="rows first, always",
             head="3 × 2 <span class=\"hlwrap\">OR 2 × 3?<b></b></span>", stamp_big="2×3", stamp_small="rows first")
SHORTS = [dict(title="Rows first. Always.", scenes=[0, 1, 2], caption_hook="The order of a matrix, done right.")]
