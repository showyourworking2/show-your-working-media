"""Matrix applications: costing and powers (MAT03)."""
from lib import TICK, CROSS, hl, strike, num, table

ID = "MAT03"
TITLE = "Matrix applications: costing and powers"
FOOTER = "Matrices"

def L(n, t, c="wl"): return '<div class="%s">' % c + num(n) + '<span class="pen">' + t + '</span></div>'
def P(t, c="pen huge"): return '<div class="%s">%s</div>' % (c, t)
def mx(rows, name=""):
    cells = "".join("<tr>" + "".join('<td style="padding:2px 18px;text-align:center">%s</td>' % c for c in r) + "</tr>" for r in rows)
    br = ('<span style="display:inline-block;width:16px;align-self:stretch;border:5px solid #1F3A7A;border-%s:none"></span>')
    return ('<span style="display:inline-flex;align-items:center;vertical-align:middle">' + (name and name + " =&nbsp;") + br % "right"
            + '<table style="border-collapse:collapse;line-height:1.15">' + cells + "</table>" + br % "left" + "</span>")

# values used on screen (checked in work/MAT03/check.py)
Q = [[40, 25, 30], [35, 40, 20]]                 # bakery: rows North, South; columns pie, sausage roll, lamington
PR = [["5.50"], ["4.00"], ["3.50"]]              # selling prices ($)
TOT = [["425.00"], ["422.50"]]
PC = [["5.50", "2.20"], ["4.00", "1.50"], ["3.50", "1.20"]]   # selling price, cost
RC = [["425.00", "161.50"], ["422.50", "161.00"]]
N = [[120, 80], [150, 110]]                      # cinema: rows Fri, Sat; columns adult, child
TP = [[18], [12]]
NT = [[3120], [4020]]
C = [[0, 1, 0, 1], [1, 0, 1, 1], [0, 1, 0, 1], [1, 1, 1, 0]]   # communication matrix, friends A-D
C2 = [[2, 1, 2, 1], [1, 3, 1, 2], [2, 1, 2, 1], [1, 2, 1, 3]]
O = [[15, 8]]                                    # florist: small, large bouquets
B = [[6, 4], [12, 6]]                            # rows small, large; columns roses, lilies
F = [[186, 108]]
FP = [["2.50"], ["3.00"]]

SCENES = []
SCENES.append(dict(padtop=90, beats=[
    "Two bakery shops sell pies, sausage rolls and lamingtons. Here's what each shop sold today, and here are the prices.",
    "Which shop took more money? You could do six multiplications and four additions, and hope you don't lose track.",
    "Or you could do one matrix multiplication and get both totals at once. By the end of this video you'll set it up in the right order every time."],
  label="The hook", layout="center", els=[
  (0, "up",  '<div class="mono">Costing with matrices</div>', None, ""),
  (0, "up",  '<div>' + table([["", "pies", "rolls", "lamingtons"], ["North", 40, 25, 30], ["South", 35, 40, 20]]) + '</div>', "what each shop sold", ""),
  (0, "up",  '<div class="sm">pie $5.50 · sausage roll $4.00 · lamington $3.50</div>', "here are the prices", ""),
  (1, "pen", P("Which shop took more?", "pen"), "Which shop took more money", ""),
  (2, "stamp", '<div class="tag">One multiplication.</div>', "one matrix multiplication", ""),]))
SCENES.append(dict(padtop=110, beats=[
    "Here's the rule that makes costing work. To multiply two matrices, the number of columns in the first must equal the number of rows in the second.",
    "In a costing problem, that shared number is the items. The quantity matrix has one column for each item, and the price matrix has one row for each item.",
    "So quantities first, prices second. A two by three, times a three by one, gives a two by one. One total for each shop.",
    "The outside numbers give the order of the answer. The inside numbers have to match, and they drop out of the answer, just like the items do."],
  label="The idea", layout="center", els=[
  (0, "up",  '<div class="mono">The matching rule</div>', None, ""),
  (0, "up",  '<div class="mid">columns of the first = rows of the second</div>', "the number of columns", ""),
  (1, "up",  '<div class="sm gap">shared number = ' + hl('the items') + '</div>', "shared number is the items", ""),
  (2, "pen", P("(2 × " + hl("3") + ") × (" + hl("3") + " × 1) → 2 × 1", "pen"), "A two by three", ""),
  (3, "up",  '<div class="sm gap">outside numbers: the order of the answer · inside numbers: must match</div>', "outside numbers", ""),]))
SCENES.append(dict(padtop=90, beats=[
    "Let's try a smaller one. A cinema sells adult and child tickets. On Friday it sold a hundred and twenty adult and eighty child tickets. On Saturday, a hundred and fifty adult and a hundred and ten child.",
    "Adult tickets cost eighteen dollars and child tickets cost twelve. Put the prices in a column, one row for each ticket type.",
    "Check the orders. Two by two, times two by one. The inside numbers match, and the answer is two by one.",
    "Friday is a hundred and twenty times eighteen, plus eighty times twelve. That's two thousand one hundred and sixty, plus nine hundred and sixty, which is three thousand one hundred and twenty dollars.",
    "Saturday is a hundred and fifty times eighteen, plus a hundred and ten times twelve. That's two thousand seven hundred, plus one thousand three hundred and twenty, which is four thousand and twenty dollars."],
  label="Example 1", els=[
  (0, "up",  '<div class="mono">Example 1 · ticket sales</div>', None, ""),
  (0, "pen", P(mx(N, "N"), "pen"), "On Friday", ""),
  (1, "pen", P("× " + mx(TP), "pen"), "Put the prices", ""),
  (2, "pen", L(1, "(2 × 2) × (2 × 1) → 2 × 1"), "Check the orders", ""),
  (3, "pen", L(2, "Fri: 120 × 18 + 80 × 12 = 2160 + 960 = " + hl("$3120")), "Friday is", ""),
  (4, "pen", L(3, "Sat: 150 × 18 + 110 × 12 = 2700 + 1320 = " + hl("$4020")), "Saturday is", ""),]))
SCENES.append(dict(padtop=90, beats=[
    "Back to the bakeries. The quantity matrix is two by three, with a row for each shop. The price matrix is three by one, with a row for each item.",
    "North is forty times five fifty, plus twenty five times four, plus thirty times three fifty. That's two hundred and twenty, plus one hundred, plus one hundred and five. Four hundred and twenty five dollars.",
    "South is thirty five times five fifty, plus forty times four, plus twenty times three fifty. That's one hundred and ninety two dollars fifty, plus one hundred and sixty, plus seventy. Four hundred and twenty two dollars fifty.",
    "So North took more, but only by two dollars fifty. Both totals came out of one multiplication, and on a calculator that's one line."],
  label="Back to the hook", els=[
  (0, "up",  '<div class="mono">Back to the hook</div>', None, ""),
  (0, "pen", P(mx(Q) + " × " + mx(PR), "pen"), "The quantity matrix", ""),
  (1, "pen", L(1, "North: 220 + 100 + 105 = $425.00"), "North is", ""),
  (2, "pen", L(2, "South: 192.50 + 160 + 70 = $422.50"), "South is", ""),
  (2, "up",  P("= " + mx(TOT), "pen"), "Four hundred and twenty two dollars fifty", ""),
  (3, "stamp", '<div class="answer">' + hl("North, by $2.50") + '</div>', "North took more", ""),]))
SCENES.append(dict(padtop=80, beats=[
    "Matrices can do more than one total at a time. Add a second column to the price matrix: what each item costs the bakery to make. Pies cost two twenty, sausage rolls one fifty, lamingtons one twenty.",
    "Now it's a two by three times a three by two, which gives a two by two. The first column is the money taken. The second column is the cost of making it all.",
    "North's cost is forty times two twenty, plus twenty five times one fifty, plus thirty times one twenty. That's eighty eight, plus thirty seven fifty, plus thirty six, which is one hundred and sixty one dollars fifty. South's cost is thirty five times two twenty, plus forty times one fifty, plus twenty times one twenty. That's seventy seven, plus sixty, plus twenty four, which is one hundred and sixty one dollars.",
    "Profit is money taken minus cost. North makes four twenty five minus one sixty one fifty, which is two hundred and sixty three dollars fifty. South makes four twenty two fifty minus one sixty one, which is two hundred and sixty one dollars fifty.",
    "The key to reading any answer matrix: rows come from the first matrix, and columns come from the second. Rows are shops, columns are money taken and cost."],
  label="Revenue, cost and profit", els=[
  (0, "up",  '<div class="mono">Two columns at once</div>', None, ""),
  (1, "pen", P(mx(Q) + " × " + mx(PC) + " = " + mx(RC), "pen"), "two by three times a three by two", ""),
  (2, "pen", L(1, "Cost: North 88 + 37.50 + 36 = $161.50 · South 77 + 60 + 24 = $161.00"), "North's cost", ""),
  (3, "pen", L(2, "Profit: North 425 − 161.50 = " + hl("$263.50") + " · South 422.50 − 161 = " + hl("$261.50")), "Profit is", ""),
  (4, "up",  '<div class="sm gap">answer rows ← first matrix · answer columns ← second matrix</div>', "rows come from the first", ""),]))
SCENES.append(dict(padtop=40, beats=[
    "Now powers. A squared means A times A, and A cubed means A times A times A. Only square matrices have powers, because the orders have to keep matching.",
    "Here's a classic use. Four friends, P, Q, R and S, can message each other directly as shown in this matrix. A one means a direct link, and the links go both ways.",
    "Use technology to square it. Enter matrix C into your calculator, then raise it to the power two.",
    "Each entry of C squared counts the ways one person can contact another through exactly one other person. Row P, column R is two.",
    "Interpret it. P can reach R in two ways: through Q, or through S. The diagonal entries count messages that go out and come straight back, so ignore those."],
  label="Powers with technology", els=[
  (0, "up",  '<div class="mono">Powers of a square matrix</div>', None, ""),
  (0, "up",  '<div class="sm">A² = A × A · A³ = A × A × A · square matrices only</div>', "A squared means", ""),
  (1, "pen", '<div>' + table([["C", "P", "Q", "R", "S"]] + [[n] + r for n, r in zip("PQRS", C)]) + '</div>', "Four friends", ""),
  (2, "pen", L(1, "C² = " + mx(C2), "wl s"), "Use technology", ""),
  (3, "pen", L(2, "C², row P, column R = 2", "wl s"), "Row P, column R is two", ""),
  (4, "stamp", '<div class="answer">' + hl("2 ways: P → Q → R, P → S → R") + '</div>', "in two ways", ""),
  (4, "up",  '<div class="sm">diagonal: out and straight back · ignore</div>', "diagonal entries", ""),]))
SCENES.append(dict(padtop=110, beats=[
    "Now, the mistakes that cost marks.",
    "Mistake one. Writing the prices first. A three by one, times a two by three.",
    "The inside numbers, one and two, don't match, so the product isn't even defined. Put the matrix with one column per item first, and the matrix with one row per item second.",
    "Mistake two. Finding C squared by squaring each entry. Every entry is a zero or a one, so nothing changes, and row P, column R stays zero.",
    "A power means repeated matrix multiplication. Row P, column R of C squared is two. Let your calculator do the multiplying."],
  label="Mistakes that cost marks", layout="mistakes", els=[
  (0, "up",  '<div class="mid mr">Mistakes that cost marks</div>', None, ""),
  (1, "up",  '<div class="mono gap">Mistake 1 · the wrong order</div>', None, ""),
  (1, "pen", '<div class="mrow"><div class="wrong">' + CROSS + '<span class="pen">' + strike('(3 × 1) × (2 × 3)') + '</span></div></div>', "Writing the prices first", ""),
  (2, "pen", '<div class="mrow"><div class="right">' + TICK + '<span class="pen">(2 × 3) × (3 × 1) → 2 × 1</span></div></div>', "Put the matrix", ""),
  (3, "up",  '<div class="mono gap">Mistake 2 · squaring each entry</div>', None, ""),
  (3, "pen", '<div class="mrow"><div class="wrong">' + CROSS + '<span class="pen">' + strike('C² row P, column R = 0² = 0') + '</span></div></div>', "squaring each entry", ""),
  (4, "pen", '<div class="mrow"><div class="right">' + TICK + '<span class="pen">C² = C × C: row P, column R = 2</span></div></div>', "repeated matrix multiplication", ""),]))
SCENES.append(dict(padtop=0, beats=[
    "Here's an exam style question. A florist gets an order for fifteen small and eight large bouquets. A small bouquet uses six roses and four lilies. A large bouquet uses twelve roses and six lilies. Roses cost two dollars fifty each, and lilies cost three dollars. Part a. Use matrices to find how many roses and lilies are needed. Part b. Find the total cost of the flowers.",
    "Pause the video and have a go first.",
    "Welcome back. Part a. The order is a one by two row matrix, small then large. The bouquet matrix has a row for small and a row for large, with columns for roses and lilies. One by two, times two by two, gives one by two.",
    "Roses: fifteen times six, plus eight times twelve. That's ninety plus ninety six, which is a hundred and eighty six. Lilies: fifteen times four, plus eight times six. That's sixty plus forty eight, which is a hundred and eight.",
    "Part b. Multiply that by the price column. One by two, times two by one, gives a one by one matrix.",
    "A hundred and eighty six times two fifty is four hundred and sixty five. A hundred and eight times three is three hundred and twenty four. That's the one by one matrix, seven hundred and eighty nine. So the total cost is seven hundred and eighty nine dollars."],
  label="Exam-style question", pause=1, els=[
  (0, "up",  '<div class="qbox"><span class="tag small">Exam-style</span><span class="qtext">Order: 15 small, 8 large bouquets. Small: 6 roses, 4 lilies. Large: 12 roses, 6 lilies. Roses $2.50, lilies $3.00. (a) Use matrices to find the roses and lilies needed. (b) Find the total cost.</span></div>', None, ""),
  (2, "pen", L(1, mx(O) + " × " + mx(B) + " &nbsp; (1 × 2)(2 × 2) → 1 × 2", "wl s"), "The order is", ""),
  (3, "pen", L(2, "[15 × 6 + 8 × 12 &nbsp; 15 × 4 + 8 × 6] = " + mx(F), "wl s"), "Roses: fifteen times six", ""),
  (3, "up",  '<div class="sm">' + hl("186 roses, 108 lilies") + '</div>', "which is a hundred and eight", ""),
  (4, "pen", L(3, mx(F) + " × " + mx(FP) + " &nbsp; (1 × 2)(2 × 1) → 1 × 1", "wl s"), "Multiply that by the price column", ""),
  (5, "pen", L(4, "186 × 2.50 + 108 × 3 = 465 + 324 → [789] = " + hl("$789"), "wl s"), "four hundred and sixty five", ""),]))
SCENES.append(dict(padtop=150, beats=[
    "So, matrix applications in one line each. For costing, put the matrix with one column per item first, and the matrix with one row per item second. Read the answer's rows from the first matrix and its columns from the second. And for powers, use technology, then interpret the answer in context.",
    "Next up in the playlist is communication and dominance matrices, where you'll take matrix powers further and use them to rank the players in a tournament.",
    "And if you want more practice questions like these, the Show Your Working study guide for your course is linked below. See you in the next one."],
  label="Summary", layout="center", els=[
  (0, "up",  '<div class="srow"><span class="eq">(m × n)(n × p)</span><span class="sm">items in the middle → m × p</span></div>', "For costing", ""),
  (0, "up",  '<div class="srow"><span class="eq pn">rows · cols</span><span class="sm">rows from the first, columns from the second</span></div>', "Read the answer's rows", ""),
  (0, "up",  '<div class="srow"><span class="eq mr">Aⁿ</span><span class="sm">technology, then interpret in context</span></div>', "for powers", ""),
  (1, "stamp", '<div class="tag gap">Next up: Communication and dominance matrices →</div>', None, ""),]))


# fit-to-screen: shrink the contents of tall slides
for _i, _z in {2: 84, 3: 90, 4: 74, 5: 72, 7: 90}.items():
    _e = SCENES[_i]['els'][0]
    SCENES[_i]['els'][0] = (_e[0], _e[1], _e[2] + '<i class="fit%d"></i><style>.scene .content:has(.fit%d) > * { zoom:%.2f }</style>' % (_z, _z, _z / 100)) + tuple(_e[3:])
    SCENES[_i]['padtop'] = 0
# end fit

YT = dict(
    title="Matrix Costing: Every Total in 1 Multiplication",
    hook="How to use matrix multiplication for costing problems: total sales, revenue, cost and profit, and how to set up the matrices in the right order. Plus powers of matrices with technology and how to interpret the answer.",
    chapters=["Which shop took more money?", "The matching rule for costing", "Example 1: ticket sales",
              "Back to the hook: the bakeries", "Revenue, cost and profit", "Powers of matrices with technology",
              "Common mistakes that cost marks", "Exam-style question: the florist", "Summary"],
    covered=["Setting up quantity and price matrices so the orders match",
             "Total sales and revenue with one matrix product",
             "Revenue, cost and profit from a two-column price matrix",
             "Powers of square matrices with technology: two-step links in a communication network",
             "Chaining matrix products in a multi-step costing question"],
    assumes="matrix multiplication",
    problems=[(2, "Use matrices to find a cinema's Friday and Saturday takings."),
              (3, "Use matrices to find which bakery shop took more money."),
              (4, "Find each shop's revenue, cost and profit with one matrix product."),
              (5, "Use C² to count the ways one friend can contact another through exactly one other person."),
              (7, "Use matrices to find the roses and lilies for a bouquet order and its total cost.")],
    tags=["matrix applications", "matrix costing", "matrix multiplication word problems", "powers of matrices",
          "general maths matrices", "matrices revenue cost profit", "QCE general maths matrices", "general maths", "matrices"],
    hashtags=["maths", "matrices", "generalmaths"],
)
THUMB = dict(title_a="MATRIX ", title_b="COSTING", pen="(2 × 3)(3 × 1)",
             head="WHICH SHOP <span class=\"hlwrap\">WINS?<b></b></span>", stamp_big="$", stamp_small="1 product")
SHORTS = [dict(title="Which shop made more? One matrix tells you", scenes=[0, 3],
               caption_hook="Don't do six multiplications. Do one.")]
