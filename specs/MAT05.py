"""Communication, dominance, binary and permutation matrices (MAT05)."""
from lib import TICK, CROSS, hl, strike, num, table

ID = "MAT05"
TITLE = "Communication and dominance"
FOOTER = "Matrices"

def L(n, t, c="wl"): return '<div class="%s">' % c + num(n) + '<span class="pen">' + t + '</span></div>'
def mx(rows, name=""):
    cells = "".join("<tr>" + "".join('<td style="padding:2px 22px;text-align:center">%s</td>' % c for c in r) + "</tr>" for r in rows)
    br = ('<span style="display:inline-block;width:16px;align-self:stretch;border:5px solid #1F3A7A;border-%s:none"></span>')
    return ('<span style="display:inline-flex;align-items:center;vertical-align:middle">' + (name and name + " =&nbsp;") + br % "right"
            + '<table style="border-collapse:collapse;line-height:1.15">' + cells + "</table>" + br % "left" + "</span>")
def P(t, c="pen huge"): return '<div class="%s">%s</div>' % (c, t)
def lab(names, M, extra=None):
    """Matrix as a labelled table (row = from, column = to); extra = optional last column (e.g. row totals)."""
    head = [""] + names + ([extra[0]] if extra else [])
    rows = [[n] + list(r) + ([extra[1][i]] if extra else []) for i, (n, r) in enumerate(zip(names, M))]
    return table([head] + rows)
def net(gid, w, h, pos, edges, directed=False):
    """Small network diagram: pos = {name: (x, y)}, edges = [(a, b)]."""
    import math
    r, ink = 38, "#1F3A7A"
    out = [f'<svg id="{gid}" width="{w}" height="{h}" viewBox="0 0 {w} {h}">',
           f'<defs><marker id="{gid}a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto">'
           f'<path d="M0,0 L10,5 L0,10 z" fill="{ink}"/></marker></defs>']
    for a, b in edges:
        (x1, y1), (x2, y2) = pos[a], pos[b]
        d = math.hypot(x2 - x1, y2 - y1); ux, uy = (x2 - x1) / d, (y2 - y1) / d
        m = f' marker-end="url(#{gid}a)"' if directed else ""
        out.append(f'<line x1="{x1 + ux*r:.0f}" y1="{y1 + uy*r:.0f}" x2="{x2 - ux*(r+4):.0f}" y2="{y2 - uy*(r+4):.0f}" stroke="{ink}" stroke-width="5"{m}/>')
    for n, (x, y) in pos.items():
        out.append(f'<circle cx="{x}" cy="{y}" r="{r}" fill="#FFFDF5" stroke="{ink}" stroke-width="5"/>'
                   f'<text x="{x}" y="{y + 14}" text-anchor="middle" font-size="40" font-weight="700" fill="{ink}">{n}</text>')
    return "".join(out) + "</svg>"

# values used on screen (checked in work/MAT05/check.py)
NAMES_C = ["P", "Q", "R", "S"]
C = [[0, 1, 1, 0], [1, 0, 1, 0], [1, 1, 0, 1], [0, 0, 1, 0]]          # two-way radio network
C2 = [[2, 1, 1, 1], [1, 2, 1, 1], [1, 1, 3, 0], [1, 1, 0, 1]]
NAMES_D = ["A", "B", "C", "D"]
D = [[0, 1, 1, 0], [0, 0, 1, 1], [0, 0, 0, 1], [1, 0, 0, 0]]          # row beats column
D_TOT, D2_TOT, SUM_TOT = [2, 2, 1, 1], [3, 2, 1, 2], [5, 4, 2, 3]
D2 = [[0, 0, 1, 2], [1, 0, 0, 1], [1, 0, 0, 0], [0, 1, 1, 0]]
PERM = [[0, 1, 0], [0, 0, 1], [1, 0, 0]]
NAMES_E = ["W", "X", "Y", "Z"]
E = [[0, 1, 0, 1], [0, 0, 1, 0], [1, 0, 0, 1], [0, 1, 0, 0]]          # exam: one-way network

RADIO = net("n1", 520, 460, {"P": (110, 110), "Q": (410, 110), "R": (110, 350), "S": (410, 350)},
            [("P", "Q"), ("P", "R"), ("Q", "R"), ("R", "S")])

SCENES = []
SCENES.append(dict(padtop=120, beats=[
    "Four players, A, B, C and D, play a round robin. Everyone plays everyone else once.",
    "A and B both win two games. So who gets ranked first? Flip a coin?",
    "No. A matrix breaks the tie, by counting not just who you beat, but who they beat. By the end of this video you'll rank the whole tournament."],
  label="The hook", layout="center", els=[
  (0, "up",  '<div class="mono">Round robin · 4 players</div>', None, ""),
  (0, "up",  '<div class="sm">A beat B and C · B beat C and D · C beat D · D beat A</div>', "round robin", ""),
  (1, "pen", P("A: 2 wins &nbsp; B: 2 wins &nbsp; ?", "pen"), "both win two games", ""),
  (1, "stamp", '<div class="tag">Don\'t flip a coin.</div>', "Flip a coin", ""),
  (2, "up",  '<div class="big gap">' + hl('D + D²') + '</div>', "A matrix breaks", ""),]))
SCENES.append(dict(padtop=60, beats=[
    "First, a binary matrix is a matrix where every entry is a zero or a one. It's a yes or no record.",
    "A communication matrix is a binary matrix for a network. Put a one in row P, column Q, if P can send a message straight to Q.",
    "Here's a radio network. P talks with Q and R, Q talks with R, and R talks with S. The links go both ways, so the matrix is symmetric.",
    "And the leading diagonal is all zeros, because nobody radios themselves."],
  label="Binary and communication matrices", right=RADIO, right_beat=2, right_at="radio network", els=[
  (0, "up",  '<div class="mono">Binary · communication matrices</div>', None, ""),
  (0, "up",  '<div class="sm">Binary: every entry is ' + hl('0 or 1') + '</div>', "binary matrix", ""),
  (1, "up",  '<div class="sm gap">1 in row P, column Q: P sends straight to Q</div>', "Put a one", ""),
  (2, "pen", '<div class="gap">' + lab(NAMES_C, C) + '</div>', "radio network", ""),
  (3, "up",  '<div class="sm gap">Leading diagonal: all 0</div>', "leading diagonal", ""),]))
SCENES.append(dict(padtop=50, beats=[
    "Now square the matrix. C squared counts two step links, where the message goes through exactly one other person.",
    "Look at row P, column S. It's a one. So P can reach S through one person, and the network shows how. P to R to S.",
    "The diagonal of C squared counts messages that go out and come straight back to the sender. Those are redundant, so ignore them.",
    "Add C and C squared, and every entry off the diagonal gives the number of ways to send that message in one or two steps."],
  label="Two-step communication", right=RADIO, right_beat=0, right_at="Now square", els=[
  (0, "up",  '<div class="mono">C² = two-step links</div>', None, ""),
  (0, "pen", '<div>' + lab(NAMES_C, C2) + '</div>', "C squared counts", ""),
  (1, "pen", L(1, "row P, column S: 1 → " + hl("P → R → S")), "Look at row P", ""),
  (2, "up",  '<div class="sm gap">diagonal of C²: back to the sender · redundant</div>', "redundant", ""),
  (3, "up",  '<div class="sm gap">' + hl('C + C²') + ': off the diagonal, ways in one or two steps</div>', "Add C and C squared", ""),]))
SCENES.append(dict(padtop=90, beats=[
    "Now tournaments. In a dominance matrix, a one in row A, column B means A beat B. Row beats column.",
    "Each row total is that player's number of wins. That's called one step dominance.",
    "Two step dominance is in D squared. If A beat B, and B beat D, then A has a two step win over D.",
    "Add the matrices, D plus D squared, and rank the players by their row totals."],
  label="Dominance matrices", layout="center", els=[
  (0, "up",  '<div class="mono">Dominance matrices</div>', None, ""),
  (0, "up",  '<div class="big">' + hl('row beats column') + '</div>', "Row beats column", ""),
  (1, "pen", P("row total = one-step wins", "pen"), "Each row total", ""),
  (2, "pen", P("A → B → D: a two-step win", "pen"), "If A beat B", ""),
  (3, "up",  '<div class="tag gap">Rank by the row totals of D + D²</div>', "rank the players", ""),]))
SCENES.append(dict(padtop=30, beats=[
    "Back to the tournament. Here's the dominance matrix. A's row has ones under B and C, because A beat B and C.",
    "Step one. The row totals of D are A two, B two, C one and D one. A and B are tied.",
    "Step two. Now D squared. Row A totals three. A beat B, who beat C and D. And A beat C, who beat D.",
    "B's row of D squared totals two. C's totals one, and D's totals two.",
    "Step three. Add the totals. A has two plus three, which is five. B has four, C has two, and D has three.",
    "So the ranking is A first, then B, then D, then C. The tie is broken, because A's wins came against stronger players."],
  label="Back to the hook", right=lab(NAMES_D, D2, ("total", D2_TOT)), right_beat=2, right_at="Now D squared", els=[
  (0, "up",  '<div class="mono">Back to the hook</div>', None, ""),
  (0, "pen", '<div>' + lab(NAMES_D, D, ("total", D_TOT)) + '</div>', "Here's the dominance matrix", ""),
  (1, "pen", L(1, "D totals: A 2, B 2, C 1, D 1"), "Step one", ""),
  (2, "pen", L(2, "D² totals: A 3"), "Row A totals three", ""),
  (3, "up",  '<div class="wl"><span class="num ghost"></span><span class="pen">B 2, C 1, D 2</span></div>', "B's row", ""),
  (4, "pen", L(3, "D + D²: A 5, B 4, C 2, D 3"), "Add the totals", ""),
  (5, "stamp", '<div class="answer">' + hl('1st A, 2nd B, 3rd D, 4th C') + '</div>', "So the ranking", ""),]))
SCENES.append(dict(padtop=110, beats=[
    "One more type. A permutation matrix is a square binary matrix with a single one in each row and each column.",
    "Multiply it by a column, and it rearranges the column. Watch this one act on the letters T, A and R.",
    "Row one has its one in column two, so it picks the second letter, A. Row two picks the third letter, R. Row three picks the first letter, T.",
    "T, A, R becomes A, R, T. With the permutation matrix on the left, it reorders the rows of what it multiplies. On the right, it reorders the columns."],
  label="Permutation matrices", layout="center", els=[
  (0, "up",  '<div class="mono">Permutation matrices</div>', None, ""),
  (0, "pen", P(mx(PERM, "M")), "permutation matrix", ""),
  (0, "up",  '<div class="sm">a single 1 in each row and each column</div>', "a single one", ""),
  (1, "pen", P(mx(PERM) + " " + mx([["T"], ["A"], ["R"]]) + " = " + mx([["A"], ["R"], ["T"]]), "pen"), "Watch this one", ""),
  (3, "up",  '<div class="sm gap">M × N reorders rows of N · N × M reorders columns of N</div>', "on the left", ""),]))
SCENES.append(dict(padtop=110, beats=[
    "Now, the mistakes that cost marks.",
    "Mistake one. Reading a dominance matrix down the columns. A one in row C, column D means C beat D, not that D beat C.",
    "Always read across the row. Row beats column.",
    "Mistake two. Ranking by D squared alone. That ignores the games each player actually won.",
    "Two step wins add to the one step wins. Rank by the row totals of D plus D squared."],
  label="Mistakes that cost marks", layout="mistakes", els=[
  (0, "up",  '<div class="mid mr">Mistakes that cost marks</div>', None, ""),
  (1, "up",  '<div class="mono gap">Mistake 1 · reading the wrong way</div>', None, ""),
  (1, "pen", '<div class="mrow"><div class="wrong">' + CROSS + '<span class="pen">' + strike('row C, column D: D beat C') + '</span></div></div>', "Reading a dominance", ""),
  (2, "pen", '<div class="mrow"><div class="right">' + TICK + '<span class="pen">row C, column D: C beat D</span></div></div>', "Always read", ""),
  (3, "up",  '<div class="mono gap">Mistake 2 · D² alone</div>', None, ""),
  (3, "pen", '<div class="mrow"><div class="wrong">' + CROSS + '<span class="pen">' + strike('rank by D²') + '</span></div></div>', "Ranking by D squared", ""),
  (4, "pen", '<div class="mrow"><div class="right">' + TICK + '<span class="pen">rank by D + D²</span></div></div>', "Rank by the row totals", ""),]))
SCENES.append(dict(padtop=0, beats=[
    "Here's an exam style question. In a one way network, W can send to X and Z, X can send to Y, Y can send to W and Z, and Z can send to X. Part a. Write the communication matrix C. Part b. In how many ways can Y send a message to X through exactly one other person? Part c. What's the fewest number of steps for X to reach W?",
    "Pause the video and have a go first.",
    "Welcome back. Part a. Row W has ones under X and Z. Row X has a one under Y. Row Y has ones under W and Z. And row Z has a one under X.",
    "Part b needs the entry in row Y, column X of C squared. So multiply row Y by column X.",
    "Row Y is one, zero, zero, one. Column X is one, zero, zero, one. That's one plus zero plus zero plus one, which is two.",
    "So there are two ways. Y to W to X, and Y to Z to X.",
    "Part c. X can't send to W directly, because row X, column W of C is zero. But X can send to Y, and Y can send to W.",
    "So the fewest is two steps, X to Y to W. To confirm it, row X of C is zero, zero, one, zero, and column W is zero, zero, one, zero. That gives one in C squared."],
  label="Exam-style question", pause=1, right=lab(NAMES_E, E), right_beat=2, right_at="Row W has ones", els=[
  (0, "up",  '<div class="qbox"><span class="tag small">Exam-style</span><span class="qtext">One-way links: W → X, W → Z, X → Y, Y → W, Y → Z, Z → X. (a) Write C. (b) How many ways can Y send to X through exactly one other person? (c) Fewest steps from X to W?</span></div>', None, ""),
  (3, "pen", L(1, "C², row Y, column X = row Y · column X", "wl s"), "Part b needs", ""),
  (4, "pen", L(2, "(1, 0, 0, 1) · (1, 0, 0, 1) = 1 + 0 + 0 + 1 = 2", "wl s"), "Row Y is", ""),
  (5, "pen", L(3, hl("2 ways") + ": Y → W → X, Y → Z → X", "wl s"), "So there are two ways", ""),
  (6, "pen", L(4, "C: row X, column W = 0 (no direct link)", "wl s"), "Part c", ""),
  (7, "pen", L(5, "C², row X, column W: (0, 0, 1, 0) · (0, 0, 1, 0) = 1", "wl s"), "To confirm it", ""),
  (7, "stamp", '<div class="answer">' + hl('X → Y → W: 2 steps') + '</div>', "So the fewest", ""),]))
SCENES.append(dict(padtop=150, beats=[
    "So, binary matrices hold zeros and ones. In a communication matrix, C squared counts two step links. In a dominance matrix, row beats column, and you rank by D plus D squared. And a permutation matrix rearranges whatever it multiplies.",
    "Next up in the playlist is transition matrices, where a matrix predicts what happens next, step after step.",
    "And if you want more practice questions like these, the Show Your Working study guide for your course is linked below. See you in the next one."],
  label="Summary", layout="center", els=[
  (0, "up",  '<div class="srow"><span class="eq">C²</span><span class="sm">two-step communication</span></div>', "C squared counts", ""),
  (0, "up",  '<div class="srow"><span class="eq pn">D + D²</span><span class="sm">row beats column · rank by row totals</span></div>', "dominance matrix", ""),
  (0, "up",  '<div class="srow"><span class="eq mr">M</span><span class="sm">permutation: one 1 per row and column</span></div>', "permutation matrix", ""),
  (1, "stamp", '<div class="tag gap">Next up: Transition matrices →</div>', None, ""),]))

YT = dict(
    title="Dominance Matrices: Rank a Tournament in 3 Steps",
    hook="How to use dominance matrices to rank a round robin tournament with one-step and two-step dominance, and how communication matrices count the ways a message can travel through a network. Plus binary and permutation matrices.",
    chapters=["Who wins the tie?", "Binary and communication matrices", "Two-step communication: C²", "Dominance matrices",
              "Ranking the tournament with D + D²", "Permutation matrices", "Common mistakes that cost marks",
              "Exam-style question", "Summary"],
    covered=["Binary matrices", "Communication matrices for one-way and two-way networks",
             "Two-step communication with C² and redundant links on the diagonal",
             "Dominance matrices: one-step and two-step dominance and ranking with D + D²",
             "Permutation matrices and how they rearrange rows and columns"],
    assumes="matrix multiplication",
    problems=[(4, "Rank four round robin players using D + D²."),
              (7, "Write the communication matrix for a one-way network, count two-step paths, and find the fewest steps between two people.")],
    tags=["dominance matrix", "communication matrix", "two step dominance", "binary matrix", "permutation matrix",
          "matrices networks", "VCE general maths matrices", "general maths", "matrices"],
    hashtags=["maths", "matrices", "generalmaths"],
)
THUMB = dict(title_a="DOMINANCE ", title_b="MATRICES", pen="D + D²",
             head="WHO <span class=\"hlwrap\">WINS?<b></b></span>", stamp_big="D²", stamp_small="row beats")
SHORTS = [dict(title="Two players tied? A matrix picks the winner", scenes=[0, 4],
               caption_hook="Tied on wins? Don't flip a coin.")]
