"""Sets, Venn diagrams and probability notation (PRB01)."""
from lib import TICK, CROSS, hl, strike, frac, num, table

ID = "PRB01"
TITLE = "Sets, Venn diagrams and probability notation"
FOOTER = "Probability"

HL, INK, MR = "#F6D96B", "#161616", "#7A1F3D"


def venn(gid, w, h, a="A", b="B", vals=("", "", "", ""), shade=(), fs=40):
    """Two-set Venn diagram. vals = (A only, both, B only, neither). shade: any of "A", "AB", "B", "N"."""
    cx1, cx2, cy, r = w * 0.39, w * 0.61, h * 0.53, h * 0.33
    C1 = f'<circle cx="{cx1:.0f}" cy="{cy:.0f}" r="{r:.0f}"'
    C2 = f'<circle cx="{cx2:.0f}" cy="{cy:.0f}" r="{r:.0f}"'
    o = [f'<svg id="{gid}" class="graph venn" width="{w}" height="{h}" viewBox="0 0 {w} {h}">',
         f'<defs><mask id="{gid}nB"><rect width="{w}" height="{h}" fill="white"/>{C2} fill="black"/></mask>'
         f'<mask id="{gid}nA"><rect width="{w}" height="{h}" fill="white"/>{C1} fill="black"/></mask>'
         f'<mask id="{gid}nN"><rect width="{w}" height="{h}" fill="white"/>{C1} fill="black"/>{C2} fill="black"/></mask>'
         f'<clipPath id="{gid}cB">{C2}/></clipPath></defs>',
         f'<rect x="1.5" y="1.5" width="{w-3}" height="{h-3}" rx="18" class="gbox"/>']
    if "N" in shade: o.append(f'<rect x="4" y="4" width="{w-8}" height="{h-8}" rx="16" fill="{HL}" mask="url(#{gid}nN)"/>')
    if "A" in shade: o.append(f'{C1} fill="{HL}" mask="url(#{gid}nB)"/>')
    if "B" in shade: o.append(f'{C2} fill="{HL}" mask="url(#{gid}nA)"/>')
    if "AB" in shade: o.append(f'{C1} fill="{HL}" clip-path="url(#{gid}cB)"/>')
    o.append(f'{C1} fill="none" stroke="{INK}" stroke-width="5"/>{C2} fill="none" stroke="{INK}" stroke-width="5"/>')
    t = f'font-family="Inter Tight, sans-serif" font-weight="800" text-anchor="middle"'
    o.append(f'<text x="{cx1 - r * 0.75:.0f}" y="{cy - r * 0.8:.0f}" font-size="{fs}" fill="{MR}" {t}>{a}</text>')
    o.append(f'<text x="{cx2 + r * 0.75:.0f}" y="{cy - r * 0.8:.0f}" font-size="{fs}" fill="{MR}" {t}>{b}</text>')
    o.append(f'<text x="{w * 0.06:.0f}" y="{h * 0.14:.0f}" font-size="{fs * 0.8:.0f}" fill="{INK}" {t}>ξ</text>')
    pos = [(cx1 - r * 0.45, cy), ((cx1 + cx2) / 2, cy), (cx2 + r * 0.45, cy), (w * 0.9, h * 0.9)]
    for (x, y), v in zip(pos, vals):
        if v: o.append(f'<text x="{x:.0f}" y="{y + fs * 0.35:.0f}" font-size="{fs}" fill="#1F3A7A" {t}>{v}</text>')
    o.append("</svg>")
    return "".join(o)


SCENES = []
SCENES.append(dict(padtop=120, beats=[
    "In a class of thirty students, eighteen play sport, twelve play music, and five do both. Pick one student at random. What's the probability they do neither?",
    "Lots of students go thirty, minus eighteen, minus twelve. That's zero. So the probability is zero. Wrong.",
    "Some students do both, and that changes everything. By the end of this video, one quick Venn diagram will give you the real answer."],
  label="The hook", layout="center", els=[
  (0, "up",  '<div class="mono">Probability · exam favourite</div>', None, ""),
  (0, "up",  '<div class="mid">30 students · 18 sport · 12 music · 5 both</div>', "eighteen play sport", ""),
  (0, "up",  '<div class="mid">P(<span class="mr">neither</span>) = ?</div>', "What's the probability", ""),
  (1, "pen", '<div class="pen huge mr">' + strike('30 − 18 − 12 = 0') + '</div>', "thirty, minus eighteen", ""),
  (1, "stamp", '<div class="tag">Wrong.</div>', "Wrong", ""),
  (2, "up",  '<div class="big gap">' + hl('one Venn diagram') + '</div>', "one quick Venn diagram", ""),]))

SCENES.append(dict(padtop=70, beats=[
    "Start with the language of sets. The sample space is the set of every possible outcome. We'll write it with the Greek letter xi. Some textbooks use epsilon, or a capital S, instead.",
    "Roll a normal die. The sample space is one, two, three, four, five, six.",
    "An event is just a set of outcomes inside the sample space. Let A be rolling an even number. So A is two, four and six.",
    "When every outcome is equally likely, the probability of A is the number of outcomes in A, over the number in the sample space. That's three over six, which is a half."],
  label="The idea", els=[
  (0, "up",  '<div class="mono">The idea · events are sets</div>', None, ""),
  (0, "pen", '<div class="wl">' + num(1) + '<span class="pen">sample space: ξ (or ε, S) = every outcome</span></div>', "The sample space", ""),
  (1, "pen", '<div class="wl">' + num(2) + '<span class="pen">ξ = {1, 2, 3, 4, 5, 6}</span></div>', "Roll a normal die", ""),
  (2, "pen", '<div class="wl">' + num(3) + '<span class="pen">A = even = {2, 4, 6}</span></div>', "Let A be", ""),
  (3, "up",  '<div class="big gap">P(A) = ' + frac('n(A)', 'n(ξ)') + ' = ' + frac('3', '6') + ' = ' + hl(frac('1', '2')) + '</div>', "the number of outcomes", ""),]))

SCENES.append(dict(padtop=30, beats=[
    "Now three pieces of notation you'll see in every probability question. Keep the die, and add event B: rolling more than three. So B is four, five and six.",
    "A dash, A prime, is the complement. It means not A. Everything outside A: one, three and five.",
    "The cup shape, A union B, means A or B, or both. Anything in either circle: two, four, five and six.",
    "The upside down cup, A intersection B, means A and B. Only the overlap: four and six.",
    "A quick way to remember: union, U, is the big one that joins. Intersection is just where they cross."],
  label="Complement, union, intersection", layout="cards", els=[
  (0, "up",  '<div class="sm">A = {2, 4, 6} · B = {4, 5, 6} · ξ = {1, …, 6}</div>', None, ""),
  (1, "card", '<div class="card"><div class="eq">A′ <span class="sm">not A</span></div>' + venn("c1", 470, 300, vals=("", "", "", ""), shade=("B", "N"), fs=34) + '<div class="pen sm2">{1, 3, 5}</div></div>', None, ""),
  (2, "card", '<div class="card"><div class="eq pn">A ∪ B <span class="sm">A or B</span></div>' + venn("c2", 470, 300, shade=("A", "AB", "B"), fs=34) + '<div class="pen sm2">{2, 4, 5, 6}</div></div>', None, ""),
  (3, "card", '<div class="card"><div class="eq mr">A ∩ B <span class="sm">A and B</span></div>' + venn("c3", 470, 300, shade=("AB",), fs=34) + '<div class="pen sm2">{4, 6}</div></div>', None, ""),
  (4, "up",  '<div class="sm">' + hl('∪ union') + ' joins · ' + hl('∩ intersection') + ' is where they cross</div>', "A quick way", ""),]))

SCENES.append(dict(padtop=90, beats=[
    "Let's put it in a Venn diagram. Start in the middle, with the overlap. Four and six are in both A and B.",
    "Then the rest of A: just two. The rest of B: just five. And outside both circles, one and three.",
    "Now read the probabilities straight off it. A union B has four outcomes, so its probability is four over six, which is two thirds.",
    "A intersection B has two outcomes: two over six, which is a third.",
    "And A prime has three outcomes: three over six, a half. Every probability here is just counting."],
  label="Example 1",
  right=venn("g1", 600, 420, vals=("2", "4, 6", "5", "1, 3"), fs=44), right_beat=1, right_at="Then the rest of A", els=[
  (0, "up",  '<div class="mono">Example 1 · die · A = even, B = more than 3</div>', None, ""),
  (0, "pen", '<div class="wl">' + num(1) + '<span class="pen">overlap first: A ∩ B = {4, 6}</span></div>', "Start in the middle", ""),
  (1, "pen", '<div class="wl">' + num(2) + '<span class="pen">A only {2} · B only {5} · neither {1, 3}</span></div>', None, ""),
  (2, "pen", '<div class="wl">' + num(3) + '<span class="pen">P(A ∪ B) = ' + frac('4', '6') + ' = ' + hl(frac('2', '3')) + '</span></div>', "four over six", ""),
  (3, "pen", '<div class="wl">' + num(4) + '<span class="pen">P(A ∩ B) = ' + frac('2', '6') + ' = ' + hl(frac('1', '3')) + '</span></div>', None, ""),
  (4, "pen", '<div class="wl">' + num(5) + '<span class="pen">P(A′) = ' + frac('3', '6') + ' = ' + hl(frac('1', '2')) + '</span></div>', None, ""),]))

SCENES.append(dict(padtop=70, beats=[
    "Now back to the class of thirty. Let S be sport and M be music.",
    "Always fill a Venn diagram from the inside out. Five do both, so five goes in the overlap.",
    "Eighteen play sport, but five of those are already in the overlap. So sport only is eighteen minus five, which is thirteen.",
    "Music only is twelve minus five, which is seven.",
    "That's thirteen plus five plus seven, which is twenty five students inside the circles. So thirty minus twenty five, five students, do neither.",
    "The probability of neither is five over thirty, which is one sixth. Not zero."],
  label="Back to the hook",
  right=venn("g2", 600, 420, a="S", b="M", vals=("13", "5", "7", "5"), shade=("N",), fs=48), right_beat=4, right_at="So thirty minus", els=[
  (0, "up",  '<div class="mono">Back to the class · S = sport, M = music</div>', None, ""),
  (1, "pen", '<div class="wl">' + num(1) + '<span class="pen">n(S ∩ M) = 5</span></div>', "five goes in the overlap", ""),
  (2, "pen", '<div class="wl">' + num(2) + '<span class="pen">S only = 18 − 5 = 13</span></div>', "sport only", ""),
  (3, "pen", '<div class="wl">' + num(3) + '<span class="pen">M only = 12 − 5 = 7</span></div>', None, ""),
  (4, "pen", '<div class="wl">' + num(4) + '<span class="pen">13 + 5 + 7 = 25</span></div>', "thirteen plus five", ""),
  (4, "pen", '<div class="wl">' + num(5) + '<span class="pen">neither = 30 − 25 = 5</span></div>', "So thirty minus", ""),
  (5, "stamp", '<div class="answer">' + hl('P(neither) = 5/30 = 1/6') + '</div>', None, ""),]))

SCENES.append(dict(padtop=60, beats=[
    "The same information fits in a two way table. Sport and not sport down the side, music and not music across the top.",
    "The four boxes in the middle match the four regions of the Venn diagram: five, thirteen, seven and five. The row totals are eighteen and twelve, the column totals are twelve and eighteen, and the grand total is thirty.",
    "Now any probability is one cell over the grand total. Sport but not music is thirteen over thirty.",
    "And sport or music is everything except the neither box: twenty five over thirty, which is five sixths. That's one minus a sixth, so it checks out."],
  label="Two-way tables", els=[
  (0, "up",  '<div class="mono">Two-way table · same class</div>', None, ""),
  (0, "up",  table([["", "M", "M′", "Total"], ["S", "5", "13", "18"], ["S′", "7", "5", "12"], ["Total", "12", "18", "30"]]), "two way table", ""),
  (2, "pen", '<div class="wl">' + num(1) + '<span class="pen">P(S ∩ M′) = ' + hl(frac('13', '30')) + '</span></div>', "Sport but not music", ""),
  (3, "pen", '<div class="wl">' + num(2) + '<span class="pen">P(S ∪ M) = ' + frac('25', '30') + ' = ' + hl(frac('5', '6')) + '</span></div>', "sport or music", ""),
  (3, "up",  '<div class="res">' + TICK + '<span class="sm">check: 1 − ' + frac('1', '6') + ' = ' + frac('5', '6') + '</span></div>', "checks out", ""),]))

SCENES.append(dict(padtop=110, beats=[
    "Now, the mistakes that cost marks.",
    "Mistake one. Finding sport or music by just adding. Eighteen plus twelve is thirty, so everyone does sport or music. That counts the five people in the overlap twice.",
    "Take the overlap away once. Eighteen plus twelve, minus five, is twenty five.",
    "Mistake two. Mixing up the symbols. Writing A intersection B, but listing everything in either set.",
    "Intersection, the upside down cup, is and: only the overlap. For the die, that's four and six, so the probability is two sixths, not four sixths."],
  label="Mistakes that cost marks", layout="mistakes", els=[
  (0, "up",  '<div class="mid mr">Mistakes that cost marks</div>', None, ""),
  (1, "up",  '<div class="mono gap">Mistake 1 · adding for "or"</div>', None, ""),
  (1, "pen", '<div class="mrow"><div class="wrong">' + CROSS + '<span class="pen">' + strike('n(S ∪ M) = 18 + 12 = 30') + '</span></div></div>', "Eighteen plus twelve is thirty", ""),
  (2, "pen", '<div class="mrow"><div class="right">' + TICK + '<span class="pen">n(S ∪ M) = 18 + 12 − 5 = 25</span></div></div>', "Take the overlap", ""),
  (3, "up",  '<div class="mono gap">Mistake 2 · ∪ vs ∩</div>', None, ""),
  (3, "pen", '<div class="mrow"><div class="wrong">' + CROSS + '<span class="pen">' + strike('A ∩ B = {2, 4, 5, 6}') + '</span></div></div>', "Writing A intersection B", ""),
  (4, "pen", '<div class="mrow"><div class="right">' + TICK + '<span class="pen">A ∩ B = {4, 6}, P = 2/6</span></div></div>', "For the die", ""),]))

SCENES.append(dict(padtop=0, beats=[
    "Here's an exam style question to finish. In a group of forty students, twenty two study chemistry, fifteen study physics, and nine study neither. Part a: how many study both? Part b: find the probability a student studies chemistry or physics. Part c: find the probability they study chemistry but not physics.",
    "Pause the video and have a go first.",
    "Welcome back. Start with neither. Forty minus nine is thirty one students inside the circles. That's the union.",
    "Part a. Twenty two plus fifteen is thirty seven. That's six more than thirty one, because the overlap got counted twice. So six study both.",
    "Part b. The probability of chemistry or physics is thirty one over forty.",
    "Part c. Chemistry only is twenty two minus six, which is sixteen. So the probability is sixteen over forty, which is two fifths."],
  label="Exam-style question",
  right=venn("g3", 480, 340, a="C", b="P", vals=("16", "6", "", "9"), fs=40), right_beat=5, right_at="Chemistry only", pause=1, els=[
  (0, "up",  '<div class="qbox"><span class="tag small">Exam-style</span><span class="qtext">40 students: 22 study chemistry (C), 15 study physics (P), 9 study neither. (a) How many study both? (b) Find P(C ∪ P). (c) Find P(C ∩ P′).</span></div>', None, ""),
  (2, "pen", '<div class="wl s">' + num(1) + '<span class="pen">n(C ∪ P) = 40 − 9 = 31</span></div>', "Forty minus nine", ""),
  (3, "pen", '<div class="wl s">' + num(2) + '<span class="pen">(a) 22 + 15 − 31 =</span><span class="pen ans">' + hl('6') + '</span></div>', "Twenty two plus fifteen", ""),
  (4, "pen", '<div class="wl s">' + num(3) + '<span class="pen">(b) P(C ∪ P) =</span><span class="pen ans">' + hl(frac('31', '40')) + '</span></div>', None, ""),
  (5, "pen", '<div class="wl s">' + num(4) + '<span class="pen">(c) C only = 22 − 6 = 16 →</span><span class="pen ans">' + hl(frac('16', '40') + ' = ' + frac('2', '5')) + '</span></div>', None, ""),]))

SCENES.append(dict(padtop=150, beats=[
    "So, sets and probability in one line. A prime is not A. Union is or. Intersection is and. Fill Venn diagrams from the overlap out, and every probability is just counting.",
    "Next in the playlist is the addition rule, which turns that overlap trick into a formula.",
    "And if you want more practice questions like these, the Show Your Working study guide for your course is linked below. See you in the next one."],
  label="Summary", layout="center", els=[
  (0, "up",  '<div class="srow"><span class="eq">A′</span><span class="sm">not A</span></div>', "A prime", ""),
  (0, "up",  '<div class="srow"><span class="eq pn">A ∪ B</span><span class="sm">A or B (or both)</span></div>', "Union is or", ""),
  (0, "up",  '<div class="srow"><span class="eq mr">A ∩ B</span><span class="sm">A and B</span></div>', "Intersection is and", ""),
  (0, "up",  '<div class="sm gap">' + hl('Fill from the overlap out') + '</div>', "Fill Venn diagrams", ""),
  (1, "stamp", '<div class="tag gap">Next up: The addition rule →</div>', None, ""),]))

# --- packaging -------------------------------------------------------------
YT = dict(
    title="Venn Diagram Probability: Union & Intersection, 3 Examples",
    hook="How to use set notation and Venn diagrams in probability: the sample space, complement (A′), union (A ∪ B, or) and intersection (A ∩ B, and). Fill a Venn diagram from the overlap out, read probabilities off it and off a two-way table.",
    chapters=["The exam question", "Sample spaces and events as sets", "Complement, union and intersection",
              "Example 1: a die in a Venn diagram", "Example 2: filling a Venn diagram", "Two-way tables",
              "Common mistakes that cost marks", "Exam-style Venn diagram question", "Summary"],
    covered=["Sample space ξ (or S) and events as sets",
             "Complement A′, union A ∪ B and intersection A ∩ B",
             "Filling a Venn diagram from the overlap out",
             "Reading probabilities from Venn diagrams and two-way tables",
             "The double-counting and ∪/∩ mistakes that lose marks"],
    assumes="basic probability as favourable outcomes over total outcomes",
    problems=[(3, "A die is rolled. A = even, B = more than 3. Find P(A ∪ B), P(A ∩ B) and P(A′)."),
              (4, "30 students: 18 play sport, 12 play music, 5 do both. Find P(neither)."),
              (5, "Use a two-way table to find P(S ∩ M′) and P(S ∪ M)."),
              (7, "40 students: 22 study chemistry, 15 physics, 9 neither. How many study both? Find P(C ∪ P) and P(C ∩ P′).")],
    tags=["venn diagrams probability", "venn diagram", "union and intersection", "set notation probability", "complement probability",
          "two way table", "two way tables probability", "sample space", "maths methods probability", "probability notation"],
    hashtags=["maths", "probability", "venndiagram"],
)
THUMB = dict(title_a="VENN", title_b="DIAGRAMS", pen="18 + 12 − 5",
             head="NOT <span class=\"strike\">ZERO<b></b></span> <span class=\"hlwrap\">1/6<b></b></span>",
             stamp_big="∩", stamp_small="and")
SHORTS = [dict(title="18 sport, 12 music, 5 both. How many do neither?", scenes=[0, 4],
               caption_hook="30 − 18 − 12 = 0? Wrong. Do this instead.")]
