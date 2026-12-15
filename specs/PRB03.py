"""Conditional probability (PRB03)."""
from lib import TICK, CROSS, hl, strike, frac, num, table
from PRB01 import venn

ID = "PRB03"
TITLE = "Conditional probability"
FOOTER = "Probability"

SCENES = []
SCENES.append(dict(padtop=150, beats=["In a group of fifty students, thirty study chemistry, twenty study physics, and twelve study both. A student is chosen, and they study physics. What's the probability they also study chemistry?", "Most students say twelve out of fifty. But that ignores the most important words in the question.", "They study physics. That changes what you divide by. By the end of this video you'll spot the condition in any question, and get these right every time."],
  label="The hook", layout="center", els=[
  (0, "up",  '<div class="mono">Exam favourite · "given that"</div>', None, ""),
  (0, "pen", '<div class="pen big2">50 students · 30 chem · 20 phys · 12 both</div>', "In a group of fifty students", ""),
  (0, "pen", '<div class="pen huge">P(chem | phys)</div>', "they also study chemistry", ""),
  (1, "pen", '<div class="pen big2 mr">' + strike('12/50') + '</div>', "twelve out of fifty", ""),
  (2, "stamp", '<div class="tag">Change what you divide by.</div>', "That changes what you divide by", ""),]))
SCENES.append(dict(padtop=70, beats=["Here's the idea. When you're told B has happened, everything outside B is gone. B becomes your new sample space.", "Inside B, the outcomes where A also happens are the overlap, A intersection B.", "So the probability of A given B is the overlap divided by all of B. P of A given B equals P of A intersection B, over P of B.", "The vertical line is read as given. And when every outcome is equally likely, like choosing a student at random, you can use counts: the number in both, over the number in B."],
  label="The idea", right=venn("g1", 600, 420, shade=("AB", "B"), fs=48), right_beat=0, right_at="B becomes your new sample space", els=[
  (0, "up",  '<div class="mono">Reduced sample space</div>', None, ""),
  (0, "pen", '<div class="wl">' + num(1) + '<span class="pen">given B ⇒ only look inside B</span></div>', "everything outside B is gone", ""),
  (1, "pen", '<div class="wl">' + num(2) + '<span class="pen">A happens too ⇒ A ∩ B</span></div>', "the outcomes where A also happens", ""),
  (2, "up",  '<div class="big gap">' + hl('P(A | B) = ' + frac('P(A ∩ B)', 'P(B)')) + '</div>', "P of A given B equals", ""),
  (3, "pen", '<div class="wl">' + num(3) + '<span class="pen">counts: ' + frac('n(A ∩ B)', 'n(B)') + '</span></div>', "you can use counts", ""),]))
SCENES.append(dict(padtop=110, beats=["The hard part in exams is the wording. The condition can hide behind lots of different phrases.", "Given that. If. Of those who. Out of the. Among. Each of these tells you which group you're restricted to.", "Whatever comes after those words is the condition. It goes after the line, and it goes on the bottom of the fraction.", "So the probability that a physics student studies chemistry is P of chemistry given physics. But the probability that a chemistry student studies physics is P of physics given chemistry. Different question, different answer."],
  label="Reading the wording", layout="center", els=[
  (0, "up",  '<div class="mid">Reading the wording</div>', None, ""),
  (1, "pen", '<div class="pen big2">given that · if · of those who · out of the · among</div>', "Given that. If.", ""),
  (2, "pen", '<div class="wl">' + num(1) + '<span class="pen">condition ⇒ after the line ⇒ ' + hl('on the bottom') + '</span></div>', "it goes on the bottom", ""),
  (3, "pen", '<div class="wl">' + num(2) + '<span class="pen">a physics student studies chem: P(C | Ph)</span></div>', "a physics student studies chemistry", ""),
  (3, "pen", '<div class="wl">' + num(3) + '<span class="pen">a chem student studies physics: P(Ph | C)</span></div>', "a chemistry student studies physics", ""),]))
SCENES.append(dict(padtop=110, beats=["Example one. P of A is zero point five, P of B is zero point four, and P of A intersection B is zero point one. Find P of A given B, and P of B given A.", "A given B: the condition is B, so P of B goes on the bottom. Zero point one over zero point four, which is zero point two five.", "B given A: now the condition is A. Zero point one over zero point five, which is zero point two.", "Same overlap, different bottom, different answer. The order matters."],
  label="Example 1", layout="center", els=[
  (0, "up",  '<div class="mono">Example 1 · use the formula</div>', None, ""),
  (0, "pen", '<div class="pen big2">P(A) = 0.5, P(B) = 0.4, P(A ∩ B) = 0.1</div>', "P of A is zero point five", ""),
  (1, "pen", '<div class="wl">' + num(1) + '<span class="pen">P(A | B) = ' + frac('0.1', '0.4') + ' = ' + hl('0.25') + '</span></div>', "Zero point one over zero point four", ""),
  (2, "pen", '<div class="wl">' + num(2) + '<span class="pen">P(B | A) = ' + frac('0.1', '0.5') + ' = ' + hl('0.2') + '</span></div>', "Zero point one over zero point five", ""),
  (3, "stamp", '<div class="tag">The order matters</div>', "The order matters", ""),]))
SCENES.append(dict(padtop=40, beats=["Example two. A survey of eighty students asks how they get to school and whether they were late. Here's the two way table.", "Thirty catch the bus, and twelve of those were late. Fifty don't catch the bus, and eight of those were late. So twenty were late altogether.", "If a student catches the bus, what's the probability they were late? The condition is bus, so only look at the bus row. Twelve out of thirty, which is two fifths.", "Of the students who were late, what's the probability they caught the bus? Now the condition is late, so only look at the late column. Twelve out of twenty, which is three fifths."],
  label="Example 2: two-way table", layout="center", els=[
  (0, "up",  '<div class="mono">Example 2 · two-way table</div>', None, ""),
  (0, "up",  table([["", "late", "on time", "total"], ["bus", "12", "18", "30"], ["not bus", "8", "42", "50"], ["total", "20", "60", "80"]]), "Here's the two way table", ""),
  (2, "pen", '<div class="wl s">' + num(1) + '<span class="pen">P(late | bus) = ' + frac('12', '30') + ' = ' + hl(frac('2', '5')) + '</span></div>', "only look at the bus row", ""),
  (3, "pen", '<div class="wl s">' + num(2) + '<span class="pen">P(bus | late) = ' + frac('12', '20') + ' = ' + hl(frac('3', '5')) + '</span></div>', "only look at the late column", ""),]))
SCENES.append(dict(padtop=90, beats=["Rearrange the formula and you get the multiplication rule. P of A intersection B equals P of A given B, times P of B.", "Example three. A bag has five red and three blue marbles. Two are drawn without replacement. Find the probability both are red.", "First marble red: five out of eight.", "Now the second, given the first was red. The first draw is the condition. There are four red left, out of seven. So P of second red given first red is four sevenths.", "Multiply. Five eighths times four sevenths is twenty on fifty six, which simplifies to five on fourteen."],
  label="The multiplication rule", layout="center", els=[
  (0, "up",  '<div class="big">' + hl('P(A ∩ B) = P(A | B) × P(B)') + '</div>', None, ""),
  (1, "up",  '<div class="mono gap">Example 3 · 5 red, 3 blue, two drawn without replacement</div>', "A bag has five red", ""),
  (2, "pen", '<div class="wl">' + num(1) + '<span class="pen">P(R₁) = ' + frac('5', '8') + '</span></div>', "First marble red", ""),
  (3, "pen", '<div class="wl">' + num(2) + '<span class="pen">P(R₂ | R₁) = ' + frac('4', '7') + '</span></div>', "four red left", ""),
  (4, "pen", '<div class="wl">' + num(3) + '<span class="pen">' + frac('5', '8') + ' × ' + frac('4', '7') + ' = ' + frac('20', '56') + ' = ' + hl(frac('5', '14')) + '</span></div>', "Multiply", ""),]))
SCENES.append(dict(padtop=110, beats=["Now back to the opening question. Fifty students, and the student studies physics.", "Given physics. So physics is the new sample space: twenty students.", "Of those twenty, the ones who also study chemistry are the twelve in both.", "So the probability is twelve out of twenty, which is three fifths. Not twelve out of fifty."],
  label="Back to the hook", right=venn("g2", 560, 400, a="C", b="Ph", vals=("18", "12", "8", "12"), shade=("AB", "B"), fs=46), right_beat=1, right_at="physics is the new sample space", els=[
  (0, "up",  '<div class="mono">Back to the opening question</div>', None, ""),
  (1, "pen", '<div class="wl">' + num(1) + '<span class="pen">given physics ⇒ n(Ph) = 20</span></div>', "twenty students", ""),
  (2, "pen", '<div class="wl">' + num(2) + '<span class="pen">n(C ∩ Ph) = 12</span></div>', "the twelve in both", ""),
  (3, "pen", '<div class="wl">' + num(3) + '<span class="pen">P(C | Ph) = ' + frac('12', '20') + ' = ' + hl(frac('3', '5')) + '</span></div>', "twelve out of twenty", ""),]))
SCENES.append(dict(padtop=100, beats=["Now, the mistakes that cost marks.", "Mistake one. Dividing by the wrong event. P of A given B, written as P of A intersection B over P of A. With example one's numbers, that's zero point one over zero point five.", "Given B means B goes on the bottom. Zero point one over zero point four, which is zero point two five.", "Mistake two. Forgetting the first draw changed the bag. Both red without replacement, written as five eighths times five eighths.", "After one red is taken out, there are four red out of seven. Five eighths times four sevenths, which is five on fourteen."],
  label="Mistakes that cost marks", layout="mistakes", els=[
  (0, "up",  '<div class="mid mr">Mistakes that cost marks</div>', None, ""),
  (1, "up",  '<div class="mono gap">Mistake 1 · the wrong bottom</div>', None, ""),
  (1, "pen", '<div class="mrow"><div class="wrong">' + CROSS + '<span class="pen">' + strike('P(A | B) = P(A ∩ B)/P(A) = 0.1/0.5') + '</span></div></div>', "over P of A", ""),
  (2, "pen", '<div class="mrow"><div class="right">' + TICK + '<span class="pen">P(A | B) = P(A ∩ B)/P(B) = 0.1/0.4 = 0.25</span></div></div>', "B goes on the bottom", ""),
  (3, "up",  '<div class="mono gap">Mistake 2 · without replacement</div>', None, ""),
  (3, "pen", '<div class="mrow"><div class="wrong">' + CROSS + '<span class="pen">' + strike('5/8 × 5/8') + '</span></div></div>', "five eighths times five eighths", ""),
  (4, "pen", '<div class="mrow"><div class="right">' + TICK + '<span class="pen">5/8 × 4/7 = 5/14</span></div></div>', "Five eighths times four sevenths", ""),]))
SCENES.append(dict(padtop=0, beats=["Here's an exam style question to finish. P of A is zero point six, P of B is zero point five, and P of A union B is zero point eight. Find P of A given B, and P of B prime given A.", "Pause the video and have a go first.", "Welcome back. You need the overlap first, so use the addition rule. P of A intersection B is zero point six plus zero point five minus zero point eight, which is zero point three.", "P of A given B is zero point three over zero point five, which is zero point six.", "For B prime given A, you need P of A intersection B prime. That's the part of A outside B: zero point six minus zero point three, which is zero point three.", "So P of B prime given A is zero point three over zero point six, which is zero point five.", "And notice: P of A given B is zero point six, exactly the same as P of A. Knowing B happened didn't change anything. That's called independence."],
  label="Exam-style question", pause=1, els=[
  (0, "up",  '<div class="qbox"><span class="tag small">Exam-style</span><span class="qtext">P(A) = 0.6, P(B) = 0.5, P(A ∪ B) = 0.8. Find P(A | B) and P(B′ | A).</span></div>', None, ""),
  (2, "pen", '<div class="wl s">' + num(1) + '<span class="pen">P(A ∩ B) = 0.6 + 0.5 − 0.8 = 0.3</span></div>', "use the addition rule", ""),
  (3, "pen", '<div class="wl s">' + num(2) + '<span class="pen">P(A | B) = ' + frac('0.3', '0.5') + ' = ' + hl('0.6') + '</span></div>', "P of A given B is zero point three", ""),
  (4, "pen", '<div class="wl s">' + num(3) + '<span class="pen">P(A ∩ B′) = 0.6 − 0.3 = 0.3</span></div>', "the part of A outside B", ""),
  (5, "pen", '<div class="wl s">' + num(4) + '<span class="pen">P(B′ | A) = ' + frac('0.3', '0.6') + ' = ' + hl('0.5') + '</span></div>', "So P of B prime given A", ""),
  (6, "pen", '<div class="wl s">' + num(5) + '<span class="pen ans">P(A | B) = P(A) = 0.6</span></div>', "exactly the same as P of A", ""),]))
SCENES.append(dict(padtop=150, beats=["So, in one line. The condition goes after the line and on the bottom: P of A given B is P of A intersection B, over P of B. And the multiplication rule turns it around.", "Next in the playlist is independent events, where knowing one thing happened changes nothing at all.", "And if you want more practice questions like these, the Show Your Working study guide for your course is linked below. See you in the next one."],
  label="Summary", layout="center", els=[
  (0, "up",  '<div class="big">' + hl('P(A | B) = ' + frac('P(A ∩ B)', 'P(B)')) + '</div>', None, ""),
  (0, "up",  '<div class="srow"><span class="eq">given that</span><span class="sm">the condition goes on the bottom</span></div>', "on the bottom", ""),
  (0, "up",  '<div class="srow"><span class="eq pn">P(A ∩ B)</span><span class="sm">= P(A | B) × P(B)</span></div>', "the multiplication rule", ""),
  (1, "stamp", '<div class="tag gap">Next up: Independent events →</div>', None, ""),]))

# --- packaging -------------------------------------------------------------
YT = dict(
    title="Conditional Probability: P(A | B) in 3 Examples",
    hook="How to find conditional probability P(A | B) = P(A ∩ B) / P(B): reading 'given that' wording, the reduced sample space, two-way tables and the multiplication rule.",
    chapters=["The 'given that' question", "The idea: a reduced sample space", "Reading the wording", "Example 1: use the formula",
              "Example 2: two-way table", "The multiplication rule", "Back to the opening question",
              "Common mistakes that cost marks", "Exam-style question", "Summary"],
    covered=["Conditional probability P(A | B) = P(A ∩ B) / P(B)",
             "The reduced sample space",
             "Reading 'given that', 'if' and 'of those who' wording",
             "Conditional probability from two-way tables",
             "The multiplication rule and drawing without replacement"],
    assumes="the addition rule and Venn diagrams",
    problems=[(3, "P(A) = 0.5, P(B) = 0.4, P(A ∩ B) = 0.1. Find P(A | B) and P(B | A)."),
              (4, "From the two-way table, find P(late | bus) and P(bus | late)."),
              (5, "A bag has 5 red and 3 blue marbles. Two are drawn without replacement. Find P(both red)."),
              (6, "50 students: 30 chemistry, 20 physics, 12 both. Find P(chemistry | physics)."),
              (8, "P(A) = 0.6, P(B) = 0.5, P(A ∪ B) = 0.8. Find P(A | B) and P(B′ | A).")],
    tags=["conditional probability", "P(A given B)", "given that probability", "two way table probability", "multiplication rule probability",
          "without replacement", "reduced sample space", "probability rules", "maths methods probability"],
    hashtags=["maths", "probability", "statistics"],
)
THUMB = dict(title_a="CONDITIONAL", title_b="PROB", pen="P(A | B)",
             head="<span class=\"strike\">12/50<b></b></span><br><span class=\"hlwrap\">IT'S 12/20.<b></b></span>",
             stamp_big="÷ P(B)", stamp_small="given")
SHORTS = [dict(title="'Given that' changes the answer. Here's how", scenes=[0, 6], caption_hook="They study physics. So don't divide by 50.")]
