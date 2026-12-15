"""The addition rule and mutually exclusive events (PRB02)."""
from lib import TICK, CROSS, hl, strike, frac, num, table
from PRB01 import venn, INK, MR


def apart(gid, w, h, a="A", b="B", vals=("", "", ""), fs=44):
    """Two separate circles (mutually exclusive events). vals = (A, B, neither)."""
    r, cy = h * 0.3, h * 0.55
    cx1, cx2 = w * 0.28, w * 0.72
    t = 'font-family="Inter Tight, sans-serif" font-weight="800" text-anchor="middle"'
    o = [f'<svg id="{gid}" class="graph venn" width="{w}" height="{h}" viewBox="0 0 {w} {h}">',
         f'<rect x="1.5" y="1.5" width="{w-3}" height="{h-3}" rx="18" class="gbox"/>']
    for cx, lab, v, lx in ((cx1, a, vals[0], cx1 - r * 0.75), (cx2, b, vals[1], cx2 + r * 0.75)):
        o.append(f'<circle cx="{cx:.0f}" cy="{cy:.0f}" r="{r:.0f}" fill="none" stroke="{INK}" stroke-width="5"/>')
        o.append(f'<text x="{lx:.0f}" y="{cy - r * 0.85:.0f}" font-size="{fs}" fill="{MR}" {t}>{lab}</text>')
        if v: o.append(f'<text x="{cx:.0f}" y="{cy + fs * 0.35:.0f}" font-size="{fs}" fill="#1F3A7A" {t}>{v}</text>')
    o.append(f'<text x="{w * 0.06:.0f}" y="{h * 0.14:.0f}" font-size="{fs * 0.8:.0f}" fill="{INK}" {t}>ξ</text>')
    if vals[2]: o.append(f'<text x="{w * 0.5:.0f}" y="{h * 0.93:.0f}" font-size="{fs * 0.8:.0f}" fill="#1F3A7A" {t}>{vals[2]}</text>')
    o.append("</svg>")
    return "".join(o)

ID = "PRB02"
TITLE = "The addition rule and mutually exclusive events"
FOOTER = "Probability"

SCENES = []
SCENES.append(dict(padtop=150, beats=["One card is drawn from a standard deck of fifty two. What's the probability it's a heart or a king?", "Most students say thirteen hearts plus four kings, so seventeen over fifty two. That's wrong, and it costs the mark.", "One card got counted twice. By the end of this video you'll know the rule that fixes it, and when you're allowed to just add."],
  label="The hook", layout="center", els=[
  (0, "up",  '<div class="mono">Exam favourite · "or" probability</div>', None, ""),
  (0, "pen", '<div class="pen huge">P(heart or king)</div>', "a heart or a king", ""),
  (1, "pen", '<div class="pen big2 mr">' + strike('13/52 + 4/52 = 17/52') + '</div>', "seventeen over fifty two", ""),
  (2, "stamp", '<div class="tag">One card counted twice.</div>', "One card got counted twice", ""),]))
SCENES.append(dict(padtop=70, beats=["Here's why. Picture A and B as two circles in a Venn diagram.", "P of A counts everything in the A circle, including the overlap. P of B counts everything in the B circle, including the overlap too.", "So if you add them, the overlap, A intersection B, gets counted twice. Take it away once.", "That's the addition rule. P of A union B equals P of A, plus P of B, minus P of A intersection B. Union means or. Intersection means and."],
  label="The addition rule", right=venn("g1", 600, 420, shade=("A", "AB", "B"), fs=48), right_beat=0, right_at="two circles", els=[
  (0, "up",  '<div class="mono">Why "or" isn\'t just adding</div>', None, ""),
  (1, "pen", '<div class="wl">' + num(1) + '<span class="pen">P(A) includes the overlap</span></div>', "P of A counts", ""),
  (1, "pen", '<div class="wl">' + num(2) + '<span class="pen">P(B) includes it too</span></div>', "P of B counts", ""),
  (2, "pen", '<div class="wl">' + num(3) + '<span class="pen">overlap counted twice ⇒ subtract once</span></div>', "Take it away once", ""),
  (3, "up",  '<div class="big gap">' + hl('P(A ∪ B) = P(A) + P(B) − P(A ∩ B)') + '</div>', "That's the addition rule", ""),]))
SCENES.append(dict(padtop=100, beats=["Sometimes there's no overlap at all. Events that can't happen together are called mutually exclusive.", "Rolling a one and rolling a six on the same roll of a die. You can't do both, so A intersection B is empty, and P of A intersection B is zero.", "Then the rule simplifies. P of A union B is just P of A plus P of B. For the die, one sixth plus one sixth, which is one third.", "So you can only add straight away when the events are mutually exclusive. Otherwise, subtract the overlap."],
  label="Mutually exclusive events", right=apart("g2", 600, 420, vals=("1", "6", "2, 3, 4, 5")), right_beat=1, right_at="You can't do both", els=[
  (0, "up",  '<div class="mono">Mutually exclusive · A = roll a 1, B = roll a 6</div>', None, ""),
  (1, "pen", '<div class="wl">' + num(1) + '<span class="pen">A ∩ B = ∅ ⇒ P(A ∩ B) = 0</span></div>', "A intersection B is empty", ""),
  (2, "pen", '<div class="wl">' + num(2) + '<span class="pen">' + hl('P(A ∪ B) = P(A) + P(B)') + '</span></div>', "P of A union B is just", ""),
  (2, "pen", '<div class="wl">' + num(3) + '<span class="pen">' + frac('1', '6') + ' + ' + frac('1', '6') + ' = ' + frac('1', '3') + '</span></div>', "one sixth plus one sixth", ""),]))
SCENES.append(dict(padtop=100, beats=["Example one. P of A is zero point five, P of B is zero point four, and P of A union B is zero point seven. Find P of A intersection B. Are A and B mutually exclusive?", "Write the addition rule and put in what you know. Zero point seven equals zero point five, plus zero point four, minus P of A intersection B.", "Zero point five plus zero point four is zero point nine. So P of A intersection B is zero point nine minus zero point seven, which is zero point two.", "P of A intersection B isn't zero, so A and B can happen together. They are not mutually exclusive."],
  label="Example 1", layout="center", els=[
  (0, "up",  '<div class="mono">Example 1 · find the overlap</div>', None, ""),
  (0, "pen", '<div class="pen big2">P(A) = 0.5, P(B) = 0.4, P(A ∪ B) = 0.7</div>', "P of A is zero point five", ""),
  (1, "pen", '<div class="wl">' + num(1) + '<span class="pen">0.7 = 0.5 + 0.4 − P(A ∩ B)</span></div>', "put in what you know", ""),
  (2, "pen", '<div class="wl">' + num(2) + '<span class="pen">P(A ∩ B) = 0.9 − 0.7 = ' + hl('0.2') + '</span></div>', "So P of A intersection B is", ""),
  (3, "pen", '<div class="wl">' + num(3) + '<span class="pen">0.2 ≠ 0 ⇒ ' + hl('not mutually exclusive') + '</span></div>', "They are not mutually exclusive", ""),]))
SCENES.append(dict(padtop=20, beats=["Example two. P of A is zero point six, P of B is zero point three, and P of A intersection B is zero point one. This time, use a Karnaugh map, a two way table of probabilities.", "A and A prime down the side, B and B prime across the top, with totals. The whole table adds to one. Start with what you're given: zero point one in the A and B box, and the totals zero point six and zero point three. The other totals are one minus those: zero point four and zero point seven.", "Now fill the gaps by subtracting. A and not B is zero point six minus zero point one, zero point five. Not A and B is zero point three minus zero point one, zero point two. And the last box makes everything add to one: zero point two.", "Now read answers off the table. P of A union B is every box except not A and not B. One minus zero point two, which is zero point eight.", "And the probability of exactly one of them is zero point five plus zero point two, which is zero point seven."],
  label="Example 2: Karnaugh map", layout="center", els=[
  (0, "up",  '<div class="mono">Example 2 · Karnaugh map</div>', None, ""),
  (0, "pen", '<div class="pen big2">P(A) = 0.6, P(B) = 0.3, P(A ∩ B) = 0.1</div>', "P of A is zero point six", ""),
  (1, "up",  table([["", "B", "B′", "total"], ["A", "0.1", "?", "0.6"], ["A′", "?", "?", "0.4"], ["total", "0.3", "0.7", "1"]]), "A and A prime down the side", ""),
  (2, "pen", '<div class="wl s">' + num(1) + '<span class="pen">A ∩ B′ = 0.5 · A′ ∩ B = 0.2 · A′ ∩ B′ = 0.2</span></div>', "Now fill the gaps", ""),
  (3, "pen", '<div class="wl s">' + num(2) + '<span class="pen">P(A ∪ B) = 1 − 0.2 = ' + hl('0.8') + '</span></div>', "One minus zero point two", ""),
  (4, "pen", '<div class="wl s">' + num(3) + '<span class="pen">P(exactly one) = 0.5 + 0.2 = ' + hl('0.7') + '</span></div>', "exactly one of them", ""),]))
SCENES.append(dict(padtop=110, beats=["Now back to the opening question. Heart or king.", "There are thirteen hearts and four kings. But the king of hearts is both, so it's in the overlap.", "P of heart or king equals thirteen on fifty two, plus four on fifty two, minus one on fifty two.", "That's sixteen on fifty two, which simplifies to four on thirteen. Not seventeen on fifty two. The king of hearts only counts once."],
  label="Back to the hook", right=venn("g3", 560, 400, a="H", b="K", vals=("12", "1", "3", "36"), shade=("AB",), fs=46), right_beat=1, right_at="the king of hearts is both", els=[
  (0, "up",  '<div class="mono">Back to the opening question</div>', None, ""),
  (1, "pen", '<div class="wl">' + num(1) + '<span class="pen">13 hearts, 4 kings, 1 is both</span></div>', "thirteen hearts and four kings", ""),
  (2, "pen", '<div class="wl">' + num(2) + '<span class="pen">' + frac('13', '52') + ' + ' + frac('4', '52') + ' − ' + frac('1', '52') + '</span></div>', "P of heart or king equals", ""),
  (3, "pen", '<div class="wl">' + num(3) + '<span class="pen">= ' + frac('16', '52') + ' = ' + hl(frac('4', '13')) + '</span></div>', "That's sixteen on fifty two", ""),]))
SCENES.append(dict(padtop=100, beats=["Now, the mistakes that cost marks.", "Mistake one. Adding events that overlap. On a die, P of an even number or a number greater than three: three sixths plus three sixths, so one.", "Four and six are even and greater than three, so they're counted twice. Subtract them: three sixths plus three sixths, minus two sixths, is four sixths, which is two thirds.", "Mistake two. Thinking mutually exclusive means the probabilities add to one. Rolling a one and rolling a six are mutually exclusive, so writing P of a six equals one minus P of a one.", "That's the complement rule, and it only works when the two events cover everything. One minus one sixth is five sixths, but P of a six is one sixth."],
  label="Mistakes that cost marks", layout="mistakes", els=[
  (0, "up",  '<div class="mid mr">Mistakes that cost marks</div>', None, ""),
  (1, "up",  '<div class="mono gap">Mistake 1 · adding an overlap</div>', None, ""),
  (1, "pen", '<div class="mrow"><div class="wrong">' + CROSS + '<span class="pen">' + strike('3/6 + 3/6 = 1') + '</span></div></div>', "three sixths plus three sixths, so one", ""),
  (2, "pen", '<div class="mrow"><div class="right">' + TICK + '<span class="pen">3/6 + 3/6 − 2/6 = 4/6 = 2/3</span></div></div>', "Subtract them", ""),
  (3, "up",  '<div class="mono gap">Mistake 2 · exclusive isn\'t complementary</div>', None, ""),
  (3, "pen", '<div class="mrow"><div class="wrong">' + CROSS + '<span class="pen">' + strike('P(6) = 1 − P(1) = 5/6') + '</span></div></div>', "so writing P of a six", ""),
  (4, "pen", '<div class="mrow"><div class="right">' + TICK + '<span class="pen">P(6) = 1/6</span></div></div>', "but P of a six is one sixth", ""),]))
SCENES.append(dict(padtop=0, beats=["Here's an exam style question to finish. P of A is zero point four five, P of B prime is zero point six, and P of A union B is zero point six five. Find P of A intersection B, find P of A intersection B prime, and decide if A and B are mutually exclusive.", "Pause the video and have a go first.", "Welcome back. Watch out: you're given P of B prime, not P of B. So P of B is one minus zero point six, which is zero point four.", "Addition rule. Zero point six five equals zero point four five, plus zero point four, minus P of A intersection B. So P of A intersection B is zero point eight five minus zero point six five, which is zero point two.", "A intersection B prime is the part of A that's not in B. That's P of A minus the overlap: zero point four five minus zero point two, which is zero point two five.", "And P of A intersection B is zero point two, not zero, so A and B are not mutually exclusive."],
  label="Exam-style question", pause=1, els=[
  (0, "up",  '<div class="qbox"><span class="tag small">Exam-style</span><span class="qtext">P(A) = 0.45, P(B′) = 0.6, P(A ∪ B) = 0.65. Find P(A ∩ B) and P(A ∩ B′). Are A and B mutually exclusive?</span></div>', None, ""),
  (2, "pen", '<div class="wl s">' + num(1) + '<span class="pen">P(B) = 1 − 0.6 = 0.4</span></div>', "So P of B is one minus", ""),
  (3, "pen", '<div class="wl s">' + num(2) + '<span class="pen">0.65 = 0.45 + 0.4 − P(A ∩ B)</span></div>', "Addition rule", ""),
  (3, "pen", '<div class="wl s">' + num(3) + '<span class="pen">P(A ∩ B) = 0.85 − 0.65 = ' + hl('0.2') + '</span></div>', "So P of A intersection B is", ""),
  (4, "pen", '<div class="wl s">' + num(4) + '<span class="pen">P(A ∩ B′) = 0.45 − 0.2 = ' + hl('0.25') + '</span></div>', "That's P of A minus the overlap", ""),
  (5, "pen", '<div class="wl s">' + num(5) + '<span class="pen ans">' + hl('0.2 ≠ 0: not mutually exclusive') + '</span></div>', "not zero", ""),]))
SCENES.append(dict(padtop=150, beats=["So, in one line. P of A or B is P of A, plus P of B, minus the overlap. If the events are mutually exclusive, the overlap is zero and you just add. And a Karnaugh map lets you fill the gaps, because everything adds to one.", "Next in the playlist is conditional probability, where the words given that change the whole question.", "And if you want more practice questions like these, the Show Your Working study guide for your course is linked below. See you in the next one."],
  label="Summary", layout="center", els=[
  (0, "up",  '<div class="big">' + hl('P(A ∪ B) = P(A) + P(B) − P(A ∩ B)') + '</div>', None, ""),
  (0, "up",  '<div class="srow"><span class="eq">mutually exclusive</span><span class="sm">P(A ∩ B) = 0, just add</span></div>', "If the events are mutually exclusive", ""),
  (0, "up",  '<div class="srow"><span class="eq pn">Karnaugh map</span><span class="sm">fill the gaps, total 1</span></div>', "a Karnaugh map lets you", ""),
  (1, "stamp", '<div class="tag gap">Next up: Conditional probability →</div>', None, ""),]))

# --- packaging -------------------------------------------------------------
YT = dict(
    title="Addition Rule of Probability: P(A or B) in 4 Examples",
    hook="How to use the addition rule of probability, P(A ∪ B) = P(A) + P(B) − P(A ∩ B), for 'or' questions, and what mutually exclusive events are, with Venn diagrams and Karnaugh maps.",
    chapters=["The heart or king question", "The addition rule", "Mutually exclusive events", "Example 1: find the overlap",
              "Example 2: Karnaugh map", "Back to the opening question", "Common mistakes that cost marks",
              "Exam-style question", "Summary"],
    covered=["The addition rule P(A ∪ B) = P(A) + P(B) − P(A ∩ B)",
             "Mutually exclusive events and P(A ∩ B) = 0",
             "Finding P(A ∩ B) from the addition rule",
             "Karnaugh maps (two-way probability tables)",
             "Mutually exclusive vs complementary events"],
    assumes="sets, Venn diagrams and probability notation",
    problems=[(3, "P(A) = 0.5, P(B) = 0.4, P(A ∪ B) = 0.7. Find P(A ∩ B). Are A and B mutually exclusive?"),
              (4, "P(A) = 0.6, P(B) = 0.3, P(A ∩ B) = 0.1. Find P(A ∪ B) and P(exactly one) with a Karnaugh map."),
              (5, "One card is drawn from a standard deck. Find P(heart or king)."),
              (7, "P(A) = 0.45, P(B′) = 0.6, P(A ∪ B) = 0.65. Find P(A ∩ B) and P(A ∩ B′). Are A and B mutually exclusive?")],
    tags=["addition rule probability", "P(A or B)", "mutually exclusive events", "probability union", "karnaugh map probability",
          "venn diagram probability", "addition law of probability", "probability rules", "maths methods probability"],
    hashtags=["maths", "probability", "statistics"],
)
THUMB = dict(title_a="ADDITION", title_b="RULE", pen="P(A ∪ B) = ?",
             head="<span class=\"strike\">17/52<b></b></span><br><span class=\"hlwrap\">COUNTED TWICE.<b></b></span>",
             stamp_big="− P(A ∩ B)", stamp_small="overlap")
SHORTS = [dict(title="Heart or king? Most students get this wrong", scenes=[0, 5], caption_hook="Heart or king. It's not 17/52.")]
