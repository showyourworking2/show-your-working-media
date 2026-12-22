"""Determinants, inverses and matrix equations (MAT04)."""
from lib import TICK, CROSS, hl, strike, frac, num

ID = "MAT04"
TITLE = "Determinants and inverses"
FOOTER = "Matrices"

def L(n, t, c="wl"): return '<div class="%s">' % c + num(n) + '<span class="pen">' + t + '</span></div>'
def mx(rows, name=""):
    cells = "".join("<tr>" + "".join('<td style="padding:2px 22px;text-align:center">%s</td>' % c for c in r) + "</tr>" for r in rows)
    br = ('<span style="display:inline-block;width:16px;align-self:stretch;border:5px solid #1F3A7A;border-%s:none"></span>')
    return ('<span style="display:inline-flex;align-items:center;vertical-align:middle">' + (name and name + " =&nbsp;") + br % "right"
            + '<table style="border-collapse:collapse;line-height:1.15">' + cells + "</table>" + br % "left" + "</span>")
def P(t, c="pen huge"): return '<div class="%s">%s</div>' % (c, t)

# values used on screen (checked in work/MAT04/check.py)
A1 = [[4, 7], [2, 6]]                 # example 1
A1_INV = [["0.6", "−0.7"], ["−0.2", "0.4"]]
HOOK_A, HOOK_B = [[3, 2], [1, 1]], [12, 5]
EXAM_A2, EXAM_B = [[2, 2], [4, 6]], [3, 5]

SCENES = []
SCENES.append(dict(padtop=130, beats=[
    "Solve three x plus two y equals twelve, and x plus y equals five. But here's the twist. Use matrices.",
    "In matrix form it's A times X equals B. So X is just B divided by A, right?",
    "Wrong. You can't divide by a matrix. Instead, you multiply by its inverse, and by the end of this video you'll do it in under a minute."],
  label="The hook", layout="center", els=[
  (0, "up",  '<div class="mono">Exam favourite · matrices</div>', None, ""),
  (0, "pen", P("3x + 2y = 12"), "three x plus", ""),
  (0, "pen", P("x + y = 5"), "x plus y equals five", ""),
  (1, "pen", P("AX = B ⇒ X = B ÷ A ?", "pen"), "So X is", ""),
  (2, "stamp", '<div class="tag">You can\'t divide by a matrix.</div>', "can't divide", ""),
  (2, "up",  '<div class="big gap">' + hl('X = A⁻¹B') + '</div>', "multiply by its inverse", ""),]))
SCENES.append(dict(padtop=110, beats=[
    "Every two by two matrix has a special number called its determinant.",
    "Call the entries a, b, c and d. The determinant is a d minus b c. Multiply down the leading diagonal, then subtract the product of the other diagonal.",
    "For example, take the matrix with rows four, seven and two, six. Four times six is twenty four. Seven times two is fourteen. So the determinant is ten.",
    "We write it as det A, or as A between two straight lines."],
  label="The determinant", layout="center", els=[
  (0, "up",  '<div class="mono">The determinant</div>', None, ""),
  (1, "pen", P(mx([["a", "b"], ["c", "d"]], "A")), "Call the entries", ""),
  (1, "up",  '<div class="big gap">' + hl('det A = ad − bc') + '</div>', "The determinant is", ""),
  (2, "pen", P("det " + mx(A1) + " = 24 − 14 = 10", "pen"), "For example", ""),
  (3, "up",  '<div class="mono gap">det A = |A|</div>', "We write it", ""),]))
SCENES.append(dict(padtop=100, beats=[
    "The determinant unlocks the inverse.",
    "Swap a and d. Change the signs of b and c. Then divide everything by the determinant.",
    "The inverse undoes the matrix. A times A inverse gives the identity matrix, I, with ones on the leading diagonal and zeros everywhere else. It acts like the number one.",
    "But if the determinant is zero, you'd be dividing by zero. So there's no inverse, and we call the matrix singular."],
  label="The inverse", layout="center", els=[
  (0, "up",  '<div class="mono">The inverse</div>', None, ""),
  (1, "pen", P("A⁻¹ = " + frac("1", "ad − bc") + " " + mx([["d", "−b"], ["−c", "a"]])), "Swap a and d", ""),
  (2, "pen", P("AA⁻¹ = I = " + mx([[1, 0], [0, 1]]), "pen"), "identity matrix", ""),
  (3, "up",  '<div class="res">' + CROSS + '<span class="sm mr">det A = 0 → no inverse: <b>singular</b></span></div>', "dividing by zero", ""),]))
SCENES.append(dict(padtop=40, beats=[
    "Let's find the inverse of A, the matrix with rows four, seven and two, six.",
    "Step one, the determinant. We already found it. Twenty four minus fourteen, which is ten.",
    "Step two. Swap the four and the six, change the signs of the seven and the two, and put one over the determinant, one tenth, out the front.",
    "Step three. Multiply that in, so every element is divided by ten. That gives zero point six, negative zero point seven, negative zero point two, and zero point four.",
    "Now check it. Row one of A times column one of the inverse is four times zero point six, plus seven times negative zero point two. That's two point four minus one point four, which is one. Exactly what the identity needs, and the other three entries work the same way."],
  label="Example 1", els=[
  (0, "up",  '<div class="mono">Example 1 · find the inverse</div>', None, ""),
  (0, "pen", P(mx(A1, "A")), "Let's find", ""),
  (1, "pen", L(1, "det A = 4 × 6 − 7 × 2 = 10"), "Step one", ""),
  (2, "pen", L(2, frac("1", "10") + " " + mx([[6, "−7"], ["−2", 4]])), "Step two", ""),
  (3, "pen", L(3, "A⁻¹ = " + mx(A1_INV)), "Step three", ""),
  (4, "up",  '<div class="res">' + TICK + '<span class="sm">4(0.6) + 7(−0.2) = 2.4 − 1.4 = 1</span></div>', "Now check it", ""),]))
SCENES.append(dict(padtop=90, beats=[
    "Next one. For what value of k is the matrix with rows k, six and two, three singular?",
    "Singular means the determinant is zero. Write that line down first.",
    "The determinant is k times three, minus six times two. That's three k minus twelve.",
    "Set it equal to zero. Three k equals twelve, so k equals four.",
    "Look at the matrix when k is four. The top row, four and six, is exactly double the bottom row, two and three. That's what a singular matrix looks like."],
  label="Example 2", els=[
  (0, "up",  '<div class="mono">Example 2 · when is it singular?</div>', None, ""),
  (0, "pen", P(mx([["k", 6], [2, 3]])), "For what value", ""),
  (1, "pen", L(1, "singular ⇒ " + hl("det = 0")), "Singular means", ""),
  (2, "pen", L(2, "det = k(3) − 6(2) = 3k − 12"), "three k minus twelve", ""),
  (3, "pen", L(3, "3k − 12 = 0 ⇒ " + hl("k = 4")), "Set it equal", ""),
  (4, "up",  '<div class="res">' + TICK + '<span class="sm">(4, 6) = 2 × (2, 3): rows in proportion</span></div>', "exactly double", ""),]))
SCENES.append(dict(padtop=100, beats=[
    "Now the big idea. A matrix equation looks like A X equals B, where A and B are known and X is the unknown.",
    "Multiply both sides by A inverse, on the left. A inverse times A is the identity, and the identity times X is just X.",
    "So X equals A inverse B. The inverse goes on the left, because A was on the left.",
    "If the question gives X A equals B instead, the inverse goes on the right. X equals B A inverse. With matrices, order matters."],
  label="Solving AX = B", layout="center", els=[
  (0, "up",  '<div class="mono">Solving matrix equations</div>', None, ""),
  (0, "pen", P("AX = B", "pen"), "looks like", ""),
  (1, "pen", P("A⁻¹AX = A⁻¹B", "pen"), "Multiply both sides", ""),
  (1, "pen", P("IX = A⁻¹B", "pen"), "the identity times X", ""),
  (2, "up",  '<div class="big gap">' + hl('X = A⁻¹B') + '</div>', "So X equals", ""),
  (3, "up",  '<div class="sm gap">XA = B ⇒ X = BA⁻¹</div>', "X A equals B instead", ""),]))
SCENES.append(dict(padtop=30, beats=[
    "Back to the hook. Three x plus two y equals twelve, and x plus y equals five.",
    "Write it as a matrix equation. The coefficients go in A, with rows three, two and one, one. X is the column x, y. And B is the column twelve, five.",
    "The determinant is three times one, minus two times one, which is one. It's not zero, so there's exactly one solution.",
    "Swap a and d, the three and the bottom right one. Change the signs of b and c, the two and the bottom left one. Then divide by one. So A inverse has rows one, negative two, and negative one, three.",
    "Now X equals A inverse B. Top row: one times twelve, minus two times five, is two. Bottom row: negative twelve plus fifteen is three.",
    "So x equals two and y equals three. Check in the first equation. Six plus six is twelve. It works."],
  label="Back to the hook", els=[
  (0, "up",  '<div class="mono">Back to the hook</div>', None, ""),
  (0, "pen", P("3x + 2y = 12,&nbsp; x + y = 5", "pen"), "Back to the hook", ""),
  (1, "pen", L(1, mx(HOOK_A) + " " + mx([["x"], ["y"]]) + " = " + mx([[12], [5]])), "Write it as", ""),
  (2, "pen", L(2, "det A = 3(1) − 2(1) = 1"), "The determinant is", ""),
  (3, "pen", L(3, "A⁻¹ = " + mx([[1, "−2"], ["−1", 3]])), "Swap a and d", ""),
  (4, "pen", L(4, "X = A⁻¹B = " + mx([["12 − 10"], ["−12 + 15"]]) + " = " + mx([[2], [3]])), "Now X equals", ""),
  (5, "stamp", '<div class="answer">' + hl('x = 2,&nbsp; y = 3') + '</div>', "So x equals two", ""),]))
SCENES.append(dict(padtop=100, beats=[
    "Now, the mistakes that cost marks.",
    "Mistake one. Changing the signs on the wrong diagonal. For the matrix four, seven, two, six, some students put negative six and negative four on the leading diagonal.",
    "That gives the negative of the real inverse. Swap the leading diagonal, a and d, and change the signs on the other diagonal, b and c.",
    "Mistake two. Writing X equals B times A inverse when the equation is A X equals B.",
    "The inverse goes on the same side that A was on. A X equals B means X equals A inverse B. And when B is a column, B times A inverse doesn't even exist."],
  label="Mistakes that cost marks", layout="mistakes", els=[
  (0, "up",  '<div class="mid mr">Mistakes that cost marks</div>', None, ""),
  (1, "up",  '<div class="mono gap">Mistake 1 · wrong diagonal</div>', None, ""),
  (1, "pen", '<div class="mrow"><div class="wrong">' + CROSS + '<span class="pen">' + strike(frac("1", "10") + " " + mx([["−6", 7], [2, "−4"]])) + '</span></div></div>', "some students put", ""),
  (2, "pen", '<div class="mrow"><div class="right">' + TICK + '<span class="pen">' + frac("1", "10") + " " + mx([[6, "−7"], ["−2", 4]]) + '</span></div></div>', "Swap the leading diagonal", ""),
  (3, "up",  '<div class="mono gap">Mistake 2 · wrong side</div>', None, ""),
  (3, "pen", '<div class="mrow"><div class="wrong">' + CROSS + '<span class="pen">' + strike('AX = B ⇒ X = BA⁻¹') + '</span></div></div>', "Writing X equals", ""),
  (4, "pen", '<div class="mrow"><div class="right">' + TICK + '<span class="pen">AX = B ⇒ X = A⁻¹B</span></div></div>', "means X equals", ""),]))
SCENES.append(dict(padtop=0, beats=[
    "Here's an exam style question. Two x plus k y equals three, and four x plus six y equals five. Part a. Find the value of k for which there's no unique solution. Part b. Solve the equations when k equals two.",
    "Pause the video and have a go first.",
    "Welcome back. No unique solution means the coefficient matrix is singular, so its determinant is zero.",
    "The coefficient matrix has rows two, k and four, six. Its determinant is twelve minus four k. Set that to zero, and k equals three.",
    "In fact, when k is three, doubling the first equation gives four x plus six y equals six. That can't also equal five. The lines are parallel, so there's no solution at all.",
    "Part b. With k equals two, the determinant is twelve minus eight, which is four.",
    "So A inverse is one quarter of the matrix with rows six, negative two, and negative four, two.",
    "Multiply by the column three, five. Top: eighteen minus ten is eight. Bottom: negative twelve plus ten is negative two. Then divide both by four.",
    "So x equals two and y equals negative a half. Check: two times two, plus two times negative a half, is four minus one, which is three. It works."],
  label="Exam-style question", pause=1, els=[
  (0, "up",  '<div class="qbox"><span class="tag small">Exam-style</span><span class="qtext">2x + ky = 3 and 4x + 6y = 5. (a) Find k for which there is no unique solution. (b) Solve when k = 2.</span></div>', None, ""),
  (2, "pen", L(1, "no unique solution ⇒ " + hl("det = 0"), "wl s"), "No unique solution means", ""),
  (3, "pen", L(2, "det = 2(6) − 4k = 12 − 4k = 0 ⇒ " + hl("k = 3"), "wl s"), "Its determinant is", ""),
  (4, "up",  '<div class="wl s"><span class="num ghost"></span><span class="mono">k = 3: 4x + 6y = 6 and 4x + 6y = 5 → parallel, no solution</span></div>', "In fact", ""),
  (5, "pen", L(3, "k = 2: det = 12 − 8 = 4", "wl s"), "Part b", ""),
  (6, "pen", L(4, "A⁻¹ = " + frac("1", "4") + " " + mx([[6, "−2"], ["−4", 2]]), "wl s"), "one quarter", ""),
  (7, "pen", L(5, "X = " + frac("1", "4") + " " + mx([["18 − 10"], ["−12 + 10"]]) + " = " + frac("1", "4") + " " + mx([[8], ["−2"]]), "wl s"), "Multiply by", ""),
  (8, "stamp", '<div class="answer">' + hl('x = 2,&nbsp; y = −½') + '</div>', "So x equals two", ""),]))
SCENES.append(dict(padtop=170, beats=[
    "So, the determinant is a d minus b c. For the inverse, swap a and d, change the signs of b and c, and divide by the determinant. Then A X equals B means X equals A inverse B.",
    "Next up in the playlist is communication and dominance matrices, where matrix multiplication counts the paths through a network.",
    "And if you want more practice questions like these, the Show Your Working study guide for your course is linked below. See you in the next one."],
  label="Summary", layout="center", els=[
  (0, "up",  '<div class="srow"><span class="eq">det</span><span class="sm">ad − bc</span></div>', "a d minus b c", ""),
  (0, "up",  '<div class="srow"><span class="eq pn">A⁻¹</span><span class="sm">swap a and d, change signs of b and c, ÷ det</span></div>', "For the inverse", ""),
  (0, "up",  '<div class="srow"><span class="eq mr">X</span><span class="sm">AX = B ⇒ X = A⁻¹B</span></div>', "A X equals B", ""),
  (1, "stamp", '<div class="tag gap">Next up: Communication and dominance matrices →</div>', None, ""),]))

YT = dict(
    title="Inverse Matrix: Find It in 3 Steps (2x2)",
    hook="How to find the determinant and inverse of a 2 × 2 matrix, spot a singular matrix, and solve the matrix equation AX = B. Then use the inverse matrix to solve simultaneous equations step by step.",
    chapters=["Can you divide by a matrix?", "The determinant: ad − bc", "The inverse and singular matrices",
              "Example 1: finding an inverse", "Example 2: when is a matrix singular?", "Solving AX = B",
              "Simultaneous equations with matrices", "Common mistakes that cost marks", "Exam-style question", "Summary"],
    covered=["The determinant of a 2 × 2 matrix, det A = ad − bc",
             "The inverse of a 2 × 2 matrix and the identity matrix",
             "Singular matrices: det A = 0 means no inverse",
             "Solving AX = B (X = A⁻¹B) and XA = B (X = BA⁻¹)",
             "Solving simultaneous equations with matrices, and when there is no unique solution"],
    assumes="matrix multiplication",
    problems=[(3, "Find the inverse of the matrix with rows (4, 7) and (2, 6)."),
              (4, "For what value of k is the matrix with rows (k, 6) and (2, 3) singular?"),
              (6, "Use matrices to solve 3x + 2y = 12 and x + y = 5."),
              (8, "2x + ky = 3 and 4x + 6y = 5. Find k for no unique solution, then solve when k = 2.")],
    tags=["inverse matrix", "matrix inverse", "determinant", "2x2 matrix inverse", "singular matrix", "matrix equations",
          "AX = B", "simultaneous equations matrices", "general maths", "specialist maths"],
    hashtags=["maths", "matrices", "inversematrix"],
)
THUMB = dict(title_a="MATRIX ", title_b="INVERSE", pen="AX = B",
             head="DON'T <span class=\"strike\">DIVIDE<b></b></span> <span class=\"hlwrap\">IT.<b></b></span>",
             stamp_big="A⁻¹", stamp_small="ad − bc")
SHORTS = [dict(title="You can't divide by a matrix. Do this instead", scenes=[0, 6],
               caption_hook="You can't divide by a matrix.")]
