"""Tree diagrams and the law of total probability (PRB05)."""
from lib import TICK, CROSS, hl, strike, frac, num

ID = "PRB05"
TITLE = "Tree diagrams and the law of total probability"
FOOTER = "Probability"

HL, INK, MR, PN = "#F6D96B", "#161616", "#7A1F3D", "#1F3A7A"


def tree(gid, w, h, s1, s2, p1, p2, leaves, hi=(), fs=34):
    """Two-stage tree. s1/s2 = outcome names per stage, p1 = first-stage branch labels,
    p2 = ((after s1[0]), (after s1[1])) branch labels, leaves = 4 path products ("" = blank), hi = leaf indexes to highlight."""
    t = 'font-family="Inter Tight, sans-serif" font-weight="800"'
    x0, x1, x2, g = 26, w * 0.31, w * 0.60, fs * 0.75
    y0, y1, y2 = h / 2, (h * 0.27, h * 0.73), (h * 0.13, h * 0.39, h * 0.61, h * 0.87)
    o = [f'<svg id="{gid}" class="graph tree" width="{w}" height="{h}" viewBox="0 0 {w} {h}">',
         f'<rect x="1.5" y="1.5" width="{w-3}" height="{h-3}" rx="18" class="gbox"/>']

    def branch(xa, ya, xb, yb, lab, up):
        o.append(f'<line x1="{xa:.0f}" y1="{ya:.0f}" x2="{xb - g:.0f}" y2="{yb:.0f}" stroke="{INK}" stroke-width="4" stroke-linecap="round"/>')
        mx, my = (xa + xb - g) / 2, (ya + yb) / 2
        ly = my - 10 if up else my + fs * 0.95
        o.append(f'<text x="{mx - 6:.0f}" y="{ly:.0f}" font-size="{fs * 0.85:.0f}" fill="{PN}" text-anchor="end" {t}>{lab}</text>')

    def node(x, y, lab):
        o.append(f'<text x="{x:.0f}" y="{y + fs * 0.35:.0f}" font-size="{fs}" fill="{MR}" text-anchor="middle" {t}>{lab}</text>')

    for i in range(2):
        branch(x0, y0, x1, y1[i], p1[i], i == 0)
        node(x1, y1[i], s1[i])
        for j in range(2):
            k = 2 * i + j
            branch(x1 + g, y1[i], x2, y2[k], p2[i][j], j == 0)
            node(x2, y2[k], s2[j])
            if leaves[k]:
                lx = x2 + g + 18
                if k in hi:
                    o.append(f'<rect x="{lx - 10:.0f}" y="{y2[k] - fs * 0.62:.0f}" width="{len(leaves[k]) * fs * 0.6 + 20:.0f}" height="{fs * 1.24:.0f}" rx="8" fill="{HL}"/>')
                o.append(f'<text x="{lx:.0f}" y="{y2[k] + fs * 0.35:.0f}" font-size="{fs}" fill="{INK}" {t}>{leaves[k]}</text>')
    o.append("</svg>")
    return "".join(o)


# trees used below (check.py recomputes every branch and leaf)
T_IDEA = dict(s1=("A", "A′"), s2=("B", "B′"), p1=("P(A)", "P(A′)"), p2=(("P(B|A)", "P(B′|A)"), ("P(B|A′)", "P(B′|A′)")),
              leaves=("P(A∩B)", "P(A∩B′)", "P(A′∩B)", "P(A′∩B′)"))
T_WITH = dict(s1=("R", "G"), s2=("R", "G"), p1=("3/5", "2/5"), p2=(("3/5", "2/5"), ("3/5", "2/5")),
              leaves=("9/25", "6/25", "6/25", "4/25"), hi=(1, 2))
T_WITHOUT = dict(s1=("R", "G"), s2=("R", "G"), p1=("3/5", "2/5"), p2=(("2/4", "2/4"), ("3/4", "1/4")),
                 leaves=("3/10", "3/10", "3/10", "1/10"), hi=(1, 2))
T_BUS = dict(s1=("R", "R′"), s2=("L", "L′"), p1=("0.3", "0.7"), p2=(("0.4", "0.6"), ("0.1", "0.9")),
             leaves=("0.12", "", "0.07", ""), hi=(0, 2))
T_TEST = dict(s1=("D", "D′"), s2=("+", "−"), p1=("0.01", "0.99"), p2=(("0.9", "0.1"), ("0.1", "0.9")),
              leaves=("0.009", "", "0.099", ""), hi=(0, 2))

SCENES = []
SCENES.append(dict(padtop=130, beats=["One percent of people have a rare condition. A test picks it up ninety percent of the time. But it also comes back positive for ten percent of people who don't have it.", "You test positive. What's the chance you actually have it? Most people say ninety percent.", "It's not even close. The real answer is one in twelve. By the end of this video, one tree diagram will show you exactly why."],
  label="The hook", layout="center", els=[
  (0, "up",  '<div class="mono">Exam favourite · reversing the condition</div>', None, ""),
  (0, "up",  '<div class="mid">1% have it · test detects 90%</div>', "One percent of people", ""),
  (0, "up",  '<div class="mid">10% of healthy people test +</div>', "ten percent of people", ""),
  (1, "pen", '<div class="pen huge">P(have it | +) = ?</div>', "What's the chance", ""),
  (1, "pen", '<div class="pen big2 mr">' + strike('90%') + '</div>', "Most people say", ""),
  (2, "stamp", '<div class="tag">It\'s 1 in 12.</div>', "one in twelve", ""),]))
SCENES.append(dict(padtop=60, beats=["A tree diagram breaks an experiment into stages. Each stage gets a set of branches, one for each outcome.", "Put the probability on each branch. The branches coming out of one point always add to one.", "Second stage branches are conditional. After A, the branch to B is P of B given A.", "To get the probability of a whole path, multiply along it. P of A, times P of B given A, gives P of A intersection B.", "And if more than one path gives what you want, add those paths together."],
  label="The idea", right=tree("t1", 660, 520, fs=30, **T_IDEA), right_beat=0, right_at="breaks an experiment into stages", els=[
  (0, "up",  '<div class="mono">Tree diagrams</div>', None, ""),
  (0, "pen", '<div class="wl s">' + num(1) + '<span class="pen">stages ⇒ one branch per outcome</span></div>', "one for each outcome", ""),
  (1, "pen", '<div class="wl s">' + num(2) + '<span class="pen">branches from one point add to 1</span></div>', "always add to one", ""),
  (2, "pen", '<div class="wl s">' + num(3) + '<span class="pen">second stage: P(B | A)</span></div>', "P of B given A", ""),
  (3, "up",  '<div class="mid gap">' + hl('P(A ∩ B) = P(A) × P(B | A)') + '</div>', "multiply along it", ""),
  (4, "pen", '<div class="wl s">' + num(4) + '<span class="pen">more than one path ⇒ ' + hl('add') + '</span></div>', "add those paths together", ""),]))
SCENES.append(dict(padtop=60, beats=["Example one. A bag has three red and two green counters. You take one, put it back, then take another. Find the probability you get one of each colour.", "With replacement, nothing changes. Red is three fifths and green is two fifths, on every branch.", "Multiply along each path. Red red is nine over twenty five. Red green is three fifths times two fifths, six over twenty five. Green red is also six over twenty five, and green green is four over twenty five.", "One of each colour is two paths: red then green, and green then red. Six over twenty five plus six over twenty five is twelve over twenty five.", "Check: nine plus six plus six plus four is twenty five, so the ends add to one."],
  label="Example 1: with replacement", right=tree("t2", 600, 520, **T_WITH), right_beat=2, right_at="Multiply along each path", els=[
  (0, "up",  '<div class="mono">Example 1 · with replacement</div>', None, ""),
  (0, "pen", '<div class="pen sm2">3 red, 2 green · take one, put it back, take another</div>', "A bag has three red", ""),
  (1, "pen", '<div class="wl s">' + num(1) + '<span class="pen">P(R) = ' + frac('3', '5') + ', P(G) = ' + frac('2', '5') + ' every time</span></div>', "on every branch", ""),
  (2, "pen", '<div class="wl s">' + num(2) + '<span class="pen">P(RG) = ' + frac('3', '5') + ' × ' + frac('2', '5') + ' = ' + frac('6', '25') + '</span></div>', "Red green is three fifths", ""),
  (3, "pen", '<div class="wl s">' + num(3) + '<span class="pen">P(one of each) = ' + frac('6', '25') + ' + ' + frac('6', '25') + ' = ' + hl(frac('12', '25')) + '</span></div>', "Six over twenty five plus", ""),
  (4, "pen", '<div class="wl s">' + num(4) + '<span class="pen">check: 9 + 6 + 6 + 4 = 25 ⇒ total 1</span></div>', "nine plus six plus six plus four", ""),]))
SCENES.append(dict(padtop=50, beats=["Example two. Same bag, but this time you don't put the first counter back.", "The first draw is the same: three fifths red, two fifths green.", "Now there are only four counters left. After a red, it's two red and two green, so two quarters each. After a green, it's three quarters red and one quarter green.", "Multiply along the paths. Red red is three fifths times two quarters, which is three tenths. Red green and green red are also three tenths. Green green is two fifths times one quarter, one tenth.", "One of each colour: three tenths plus three tenths, which is three fifths. Different from before, because taking a counter out changes the second branches."],
  label="Example 2: without replacement", right=tree("t3", 600, 520, **T_WITHOUT), right_beat=3, right_at="Multiply along the paths", els=[
  (0, "up",  '<div class="mono">Example 2 · without replacement</div>', None, ""),
  (1, "pen", '<div class="wl s">' + num(1) + '<span class="pen">first draw: P(R) = ' + frac('3', '5') + ', P(G) = ' + frac('2', '5') + '</span></div>', "The first draw is the same", ""),
  (2, "pen", '<div class="wl s">' + num(2) + '<span class="pen">after R: 2 red, 2 green ⇒ ' + frac('2', '4') + ' each</span></div>', "After a red", ""),
  (2, "pen", '<div class="wl s">' + num(3) + '<span class="pen">after G: 3 red, 1 green ⇒ ' + frac('3', '4') + ', ' + frac('1', '4') + '</span></div>', "After a green", ""),
  (3, "pen", '<div class="wl s">' + num(4) + '<span class="pen">P(RR) = ' + frac('3', '5') + ' × ' + frac('2', '4') + ' = ' + frac('3', '10') + '</span></div>', "Red red is three fifths", ""),
  (4, "pen", '<div class="wl s">' + num(5) + '<span class="pen">P(one of each) = ' + frac('3', '10') + ' + ' + frac('3', '10') + ' = ' + hl(frac('3', '5')) + '</span></div>', "three tenths plus three tenths", ""),]))
SCENES.append(dict(padtop=40, beats=["Now the big one: the law of total probability. Sometimes the event you want can happen along different routes.", "Example three. Let R be rain and L be late. It rains with probability zero point three. When it rains, the bus is late with probability zero point four. When it's dry, zero point one. Find the probability the bus is late.", "Draw the tree. Rain or not: zero point three and zero point seven. Then late or not: zero point four and zero point six after rain, zero point one and zero point nine after a dry day.", "There are two routes to late. Rain and late is zero point three times zero point four, which is zero point one two. No rain and late is zero point seven times zero point one, which is zero point zero seven.", "Add the routes. Zero point one two plus zero point zero seven is zero point one nine.", "That's the law of total probability. Here A is rain and B is late. P of B equals P of A times P of B given A, plus P of A prime times P of B given A prime."],
  label="Law of total probability", right=tree("t4", 600, 520, **T_BUS), right_beat=3, right_at="There are two routes to late", els=[
  (0, "up",  '<div class="mono">Law of total probability</div>', None, ""),
  (1, "pen", '<div class="pen sm2">R = rain, L = late</div>', "Let R be rain and L be late", ""),
  (1, "pen", '<div class="pen sm2">P(R) = 0.3, P(L | R) = 0.4, P(L | R′) = 0.1</div>', "It rains with probability", ""),
  (3, "pen", '<div class="wl s">' + num(1) + '<span class="pen">P(R ∩ L) = 0.3 × 0.4 = 0.12</span></div>', "Rain and late is", ""),
  (3, "pen", '<div class="wl s">' + num(2) + '<span class="pen">P(R′ ∩ L) = 0.7 × 0.1 = 0.07</span></div>', "No rain and late is", ""),
  (4, "pen", '<div class="wl s">' + num(3) + '<span class="pen">P(L) = 0.12 + 0.07 = ' + hl('0.19') + '</span></div>', "Add the routes", ""),
  (5, "up",  '<div class="sm gap">' + hl('P(B) = P(A) P(B | A) + P(A′) P(B | A′)') + '</div>', "P of B equals", ""),]))
SCENES.append(dict(padtop=60, beats=["Exams love to turn this around. Given the bus was late, what's the probability it rained?", "Now late is the condition, so late goes on the bottom. P of rain given late is P of rain and late, over P of late.", "Both numbers are already on the tree. Zero point one two over zero point one nine, which is twelve over nineteen.", "That's about zero point six three, up from zero point three.", "The tree gives late given rain. The question wants rain given late. So divide the path you want by the total."],
  label="Reversing the condition", right=tree("t5", 600, 520, **T_BUS), right_beat=2, right_at="already on the tree", els=[
  (0, "up",  '<div class="mono">Working backwards · reversing the condition</div>', None, ""),
  (0, "pen", '<div class="pen big2">P(R | L) = ?</div>', "what's the probability it rained", ""),
  (1, "pen", '<div class="wl s">' + num(1) + '<span class="pen">P(R | L) = ' + frac('P(R ∩ L)', 'P(L)') + '</span></div>', "late goes on the bottom", ""),
  (2, "pen", '<div class="wl s">' + num(2) + '<span class="pen">= ' + frac('0.12', '0.19') + ' = ' + hl(frac('12', '19')) + '</span></div>', "Zero point one two over", ""),
  (3, "pen", '<div class="wl s">' + num(3) + '<span class="pen">≈ 0.63, up from P(R) = 0.3</span></div>', "about zero point six three", ""),
  (4, "stamp", '<div class="tag">Path you want ÷ total</div>', "divide the path you want by the total", ""),]))
SCENES.append(dict(padtop=40, padtop_v=0, beats=["Now back to the medical test. D is has the condition. Plus is tests positive. First branch: has the condition or not, zero point zero one and zero point nine nine.", "Then the test. With the condition, positive is zero point nine and negative is zero point one. Without it, positive is zero point one and negative zero point nine.", "Two routes give a positive. Zero point zero one times zero point nine is zero point zero zero nine. Zero point nine nine times zero point one is zero point zero nine nine.", "Add them for the total: zero point one zero eight.", "Now reverse the condition. Zero point zero zero nine over zero point one zero eight is one twelfth. One in twelve, about eight percent.", "Most positives come from the huge healthy group. That's why it's nowhere near ninety percent."],
  label="Back to the hook", right=tree("t6", 620, 520, **T_TEST), right_beat=2, right_at="Two routes give a positive", els=[
  (0, "up",  '<div class="mono">Back to the opening question</div>', None, ""),
  (0, "pen", '<div class="pen sm2">D = has the condition, + = tests positive</div>', "D is has the condition", ""),
  (2, "pen", '<div class="wl s">' + num(1) + '<span class="pen">P(D ∩ +) = 0.01 × 0.9 = 0.009</span></div>', "Zero point zero one times", ""),
  (2, "pen", '<div class="wl s">' + num(2) + '<span class="pen">P(D′ ∩ +) = 0.99 × 0.1 = 0.099</span></div>', "Zero point nine nine times", ""),
  (3, "pen", '<div class="wl s">' + num(3) + '<span class="pen">P(+) = 0.009 + 0.099 = 0.108</span></div>', "Add them for the total", ""),
  (4, "pen", '<div class="wl s">' + num(4) + '<span class="pen">P(D | +) = ' + frac('0.009', '0.108') + ' = ' + hl(frac('1', '12')) + '</span></div>', "Now reverse the condition", ""),
  (5, "up",  '<div class="res s">' + TICK + '<span class="sm">about 8%, <b>not 90%</b></span></div>', "nowhere near ninety percent", ""),]))
SCENES.append(dict(padtop=100, beats=["Now, the mistakes that cost marks.", "Mistake one. Mixing up the direction. Asked for P of rain given late, the student writes zero point four, straight off the tree.", "Zero point four is P of late given rain, the wrong way round. You need the path over the total: zero point one two over zero point one nine, which is twelve over nineteen.", "Mistake two. Missing a route. P of late, written as just zero point three times zero point four, which is zero point one two.", "The bus can be late on a dry day too. Add every route: zero point one two plus zero point zero seven, which is zero point one nine."],
  label="Mistakes that cost marks", layout="mistakes", els=[
  (0, "up",  '<div class="mid mr">Mistakes that cost marks</div>', None, ""),
  (1, "up",  '<div class="mono gap">Mistake 1 · the wrong direction</div>', None, ""),
  (1, "pen", '<div class="mrow"><div class="wrong">' + CROSS + '<span class="pen">' + strike('P(R | L) = 0.4') + '</span></div></div>', "the student writes zero point four", ""),
  (2, "pen", '<div class="mrow"><div class="right">' + TICK + '<span class="pen">P(R | L) = 0.12/0.19 = 12/19</span></div></div>', "You need the path over the total", ""),
  (3, "up",  '<div class="mono gap">Mistake 2 · a missing route</div>', None, ""),
  (3, "pen", '<div class="mrow"><div class="wrong">' + CROSS + '<span class="pen">' + strike('P(L) = 0.3 × 0.4 = 0.12') + '</span></div></div>', "just zero point three times zero point four", ""),
  (4, "pen", '<div class="mrow"><div class="right">' + TICK + '<span class="pen">P(L) = 0.12 + 0.07 = 0.19</span></div></div>', "Add every route", ""),]))
SCENES.append(dict(padtop=0, beats=["Here's an exam style question to finish. A student catches the bus with probability p, otherwise they walk. By bus, they're late with probability zero point two. Walking, it's zero point zero five. Overall, P of late is zero point one one. Find p, then P of bus given late.", "Pause the video and have a go first.", "Welcome back. Put p and one minus p on the first branches. Then use the law of total probability: zero point two p, plus zero point zero five times one minus p, equals zero point one one.", "Expand: zero point two p, plus zero point zero five, minus zero point zero five p, equals zero point one one.", "So zero point one five p equals zero point zero six, and p equals zero point four.", "Now reverse the condition. Bus and late is zero point four times zero point two, which is zero point zero eight. Over the total, zero point one one. That's eight over eleven."],
  label="Exam-style question", pause=1, els=[
  (0, "up",  '<div class="qbox"><span class="tag small">Exam-style</span><span class="qtext">P(bus) = p, otherwise walk. P(late | bus) = 0.2, P(late | walk) = 0.05, P(late) = 0.11. Find p, then P(bus | late).</span></div>', None, ""),
  (2, "pen", '<div class="wl s">' + num(1) + '<span class="pen">0.2p + 0.05(1 − p) = 0.11</span></div>', "use the law of total probability", ""),
  (3, "pen", '<div class="wl s">' + num(2) + '<span class="pen">0.2p + 0.05 − 0.05p = 0.11</span></div>', "Expand", ""),
  (4, "pen", '<div class="wl s">' + num(3) + '<span class="pen">0.15p = 0.06 ⇒ ' + hl('p = 0.4') + '</span></div>', "zero point one five p", ""),
  (5, "pen", '<div class="wl s">' + num(4) + '<span class="pen">P(bus ∩ late) = 0.4 × 0.2 = 0.08</span></div>', "Bus and late is", ""),
  (5, "pen", '<div class="wl s">' + num(5) + '<span class="pen">P(bus | late) = ' + frac('0.08', '0.11') + ' = ' + hl(frac('8', '11')) + '</span></div>', "Over the total", ""),]))
SCENES.append(dict(padtop=130, beats=["Multiply along the branches, and add the paths you want. Without replacement, the second branches change.", "For a total, add every route. And to reverse the condition, divide the path you want by the total.", "Next in the playlist is discrete random variables and expected value.", "And if you want more practice questions like these, the Show Your Working study guide for your course is linked below. See you in the next one."],
  label="Summary", layout="center", els=[
  (0, "up",  '<div class="srow"><span class="eq">×</span><span class="sm">multiply along a path</span></div>', "Multiply along the branches", ""),
  (0, "up",  '<div class="srow"><span class="eq">+</span><span class="sm">add the paths you want</span></div>', "add the paths you want", ""),
  (1, "up",  '<div class="srow"><span class="eq pn">P(B)</span><span class="sm">add every route</span></div>', "add every route", ""),
  (1, "up",  '<div class="srow"><span class="eq mr">P(A | B)</span><span class="sm">path you want ÷ total</span></div>', "reverse the condition", ""),
  (2, "stamp", '<div class="tag gap">Next up: Discrete random variables and expected value →</div>', None, ""),]))

# --- packaging -------------------------------------------------------------
YT = dict(
    title="Tree Diagrams: Total Probability in 4 Examples",
    hook="How to use tree diagrams in probability: with and without replacement, multiplying along branches, the law of total probability P(B) = P(A)P(B | A) + P(A′)P(B | A′), and reversing the condition to find P(A | B).",
    chapters=["The positive test question", "The idea: tree diagrams", "Example 1: with replacement", "Example 2: without replacement",
              "The law of total probability", "Working backwards: reversing the condition", "Back to the opening question",
              "Common mistakes that cost marks", "Exam-style question", "Summary"],
    covered=["Drawing tree diagrams for multi-stage experiments",
             "Multiplying along branches and adding paths",
             "With and without replacement",
             "The law of total probability P(B) = P(A)P(B | A) + P(A′)P(B | A′)",
             "Reversing the condition (Bayes-style) and finding an unknown branch probability"],
    assumes="conditional probability and the multiplication rule",
    problems=[(2, "A bag has 3 red and 2 green counters. Two are drawn with replacement. Find P(one of each colour)."),
              (3, "Same bag, two drawn without replacement. Find P(one of each colour)."),
              (4, "P(rain) = 0.3, P(late | rain) = 0.4, P(late | dry) = 0.1. Find P(late)."),
              (5, "From the same tree, find P(rain | late)."),
              (6, "1% have a condition, the test detects 90%, and 10% of healthy people test positive. Find P(condition | positive)."),
              (8, "P(bus) = p, P(late | bus) = 0.2, P(late | walk) = 0.05, P(late) = 0.11. Find p, then P(bus | late).")],
    tags=["tree diagrams", "tree diagram probability", "law of total probability", "with and without replacement", "bayes theorem",
          "reversing conditional probability", "multi-stage experiments", "conditional probability tree", "maths methods probability"],
    hashtags=["maths", "probability", "statistics"],
)
THUMB = dict(title_a="TREE", title_b="DIAGRAMS", pen="P(D | +)",
             head="<span class=\"strike\">90%<b></b></span><br><span class=\"hlwrap\">IT'S 1 IN 12.<b></b></span>",
             stamp_big="× then +", stamp_small="branches")
SHORTS = [dict(title="You tested positive. It's only 1 in 12", scenes=[0, 6], caption_hook="The test catches 90%. A positive is still only 1 in 12.")]
