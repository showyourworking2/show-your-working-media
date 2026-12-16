"""Independent events (PRB04)."""
from lib import TICK, CROSS, hl, strike, frac, num
from PRB01 import venn

ID = "PRB04"
TITLE = "Independent events"
FOOTER = "Probability"

SCENES = []
SCENES.append(dict(padtop=150, beats=["P of A is zero point four, P of B is zero point three, and A and B are mutually exclusive. Are A and B independent?", "Most students say yes. They can't both happen, so they can't affect each other. Sounds right. It's wrong.", "Independent and mutually exclusive are completely different ideas. By the end of this video you'll test for independence in one line, and never mix them up again."],
  label="The hook", layout="center", els=[
  (0, "up",  '<div class="mono">Exam favourite · independence</div>', None, ""),
  (0, "pen", '<div class="pen big2">P(A) = 0.4 · P(B) = 0.3 · mutually exclusive</div>', "P of A is zero point four", ""),
  (0, "pen", '<div class="pen huge">Independent?</div>', "Are A and B independent", ""),
  (1, "pen", '<div class="pen big2 mr">' + strike('Yes') + '</div>', "Most students say yes", ""),
  (2, "stamp", '<div class="tag">Not the same thing.</div>', "completely different ideas", ""),]))
SCENES.append(dict(padtop=90, beats=["The last video ended with this. Sometimes P of A given B is exactly the same as P of A.", "That means knowing B happened tells you nothing new about A. B doesn't change the chances of A. That's what independent means.", "Now put that into the multiplication rule. P of A intersection B equals P of A given B, times P of B. Swap P of A given B for P of A.", "You get the test for independence. A and B are independent if P of A intersection B equals P of A times P of B.", "That's the definition you use in exams. If the product matches the overlap, they're independent. If it doesn't, they're not."],
  label="The idea", layout="center", els=[
  (0, "up",  '<div class="mono">From conditional probability</div>', None, ""),
  (0, "pen", '<div class="wl">' + num(1) + '<span class="pen">P(A | B) = P(A)</span></div>', "exactly the same as P of A", ""),
  (1, "pen", '<div class="wl">' + num(2) + '<span class="pen">B tells you nothing new about A</span></div>', "tells you nothing new", ""),
  (2, "pen", '<div class="wl">' + num(3) + '<span class="pen">P(A ∩ B) = P(A | B) × P(B)</span></div>', "P of A intersection B equals P of A given B", ""),
  (3, "up",  '<div class="big gap">' + hl('P(A ∩ B) = P(A) × P(B)') + '</div>', "You get the test for independence", ""),
  (4, "stamp", '<div class="tag">product = overlap ⇒ independent</div>', "If the product matches the overlap", ""),]))
SCENES.append(dict(padtop=110, beats=["Now the big one. Independent versus mutually exclusive.", "Mutually exclusive means A and B can't both happen. There's no overlap, so P of A intersection B equals zero.", "Independent means one doesn't change the chances of the other. The overlap is P of A times P of B.", "So can two events be both? Not if both have a probability bigger than zero. Then P of A times P of B is bigger than zero, but the overlap is zero. They can't match.", "In fact, mutually exclusive events affect each other as much as possible. If A happens, B definitely didn't."],
  label="Independent vs mutually exclusive", layout="center", els=[
  (0, "up",  '<div class="mid">Independent vs mutually exclusive</div>', None, ""),
  (1, "pen", '<div class="wl">' + num(1) + '<span class="pen">mutually exclusive: P(A ∩ B) = 0</span></div>', "There's no overlap", ""),
  (2, "pen", '<div class="wl">' + num(2) + '<span class="pen">independent: P(A ∩ B) = P(A) × P(B)</span></div>', "The overlap is P of A times P of B", ""),
  (3, "pen", '<div class="wl">' + num(3) + '<span class="pen">P(A) &gt; 0 and P(B) &gt; 0 ⇒ ' + hl("can't be both") + '</span></div>', "Not if both have a probability bigger than zero", ""),
  (4, "stamp", '<div class="tag">A happens ⇒ B didn\'t</div>', "If A happens, B definitely didn't", ""),]))
SCENES.append(dict(padtop=110, beats=["Example one. P of A is zero point five, P of B is zero point six, and P of A intersection B is zero point three. Are A and B independent?", "Multiply. P of A times P of B is zero point five times zero point six, which is zero point three.", "That matches P of A intersection B. So A and B are independent.", "You can check it with conditional probability too. P of A given B is zero point three over zero point six, which is zero point five. Exactly P of A."],
  label="Example 1", layout="center", els=[
  (0, "up",  '<div class="mono">Example 1 · test the product</div>', None, ""),
  (0, "pen", '<div class="pen big2">P(A) = 0.5, P(B) = 0.6, P(A ∩ B) = 0.3</div>', "P of A is zero point five", ""),
  (1, "pen", '<div class="wl">' + num(1) + '<span class="pen">P(A) × P(B) = 0.5 × 0.6 = 0.3</span></div>', "zero point five times zero point six", ""),
  (2, "pen", '<div class="wl">' + num(2) + '<span class="pen">= P(A ∩ B) ⇒ ' + hl('independent') + '</span></div>', "That matches P of A intersection B", ""),
  (3, "pen", '<div class="wl">' + num(3) + '<span class="pen">P(A | B) = ' + frac('0.3', '0.6') + ' = 0.5 = P(A)</span></div>', "zero point three over zero point six", ""),]))
SCENES.append(dict(padtop=60, beats=["Example two. Roll a fair six sided die. A is rolling an even number. B is rolling less than five. C is rolling more than three.", "A is two, four or six, so P of A is one half. B is one, two, three or four, so P of B is two thirds.", "A and B together means even and less than five: two or four. That's two out of six, which is one third. And one half times two thirds is one third. They match, so A and B are independent.", "Now A and C. C is four, five or six, so P of C is one half. Even and more than three: four or six. That's one third again.", "But one half times one half is one quarter, not one third. So A and C are not independent. Same die, same A. Independence comes from the numbers, not from how the events sound."],
  label="Example 2: a fair die", layout="center", els=[
  (0, "up",  '<div class="mono">Example 2 · a fair die</div>', None, ""),
  (0, "pen", '<div class="pen big2">A: even · B: less than 5 · C: more than 3</div>', "A is rolling an even number", ""),
  (1, "pen", '<div class="wl s">' + num(1) + '<span class="pen">P(A) = ' + frac('1', '2') + ', P(B) = ' + frac('2', '3') + '</span></div>', "so P of A is one half", ""),
  (2, "pen", '<div class="wl s">' + num(2) + '<span class="pen">A ∩ B = {2, 4}: ' + frac('2', '6') + ' = ' + frac('1', '3') + ' = ' + frac('1', '2') + ' × ' + frac('2', '3') + ' ⇒ ' + hl('independent') + '</span></div>', "two or four", ""),
  (3, "pen", '<div class="wl s">' + num(3) + '<span class="pen">P(C) = ' + frac('1', '2') + ', A ∩ C = {4, 6}: ' + frac('1', '3') + '</span></div>', "four or six", ""),
  (4, "pen", '<div class="wl s">' + num(4) + '<span class="pen">' + frac('1', '2') + ' × ' + frac('1', '2') + ' = ' + frac('1', '4') + ' ≠ ' + frac('1', '3') + ' ⇒ ' + hl('not independent') + '</span></div>', "one half times one half is one quarter", ""),]))
SCENES.append(dict(padtop=90, beats=["Example three. A and B are independent. P of A is zero point four and P of A union B is zero point seven. Find P of B.", "Call P of B, p. Start with the addition rule. P of A union B equals P of A, plus P of B, minus P of A intersection B.", "Because they're independent, the overlap is zero point four times p. So zero point seven equals zero point four, plus p, minus zero point four p.", "Simplify. Zero point three equals zero point six p. So p equals zero point five.", "Check. The overlap is zero point four times zero point five, which is zero point two. And zero point four, plus zero point five, minus zero point two, is zero point seven. It works."],
  label="Example 3: find P(B)", layout="center", els=[
  (0, "up",  '<div class="mono">Example 3 · find the missing probability</div>', None, ""),
  (0, "pen", '<div class="pen big2">independent · P(A) = 0.4 · P(A ∪ B) = 0.7</div>', "P of A is zero point four", ""),
  (1, "pen", '<div class="wl">' + num(1) + '<span class="pen">P(A ∪ B) = P(A) + P(B) − P(A ∩ B)</span></div>', "Start with the addition rule", ""),
  (2, "pen", '<div class="wl">' + num(2) + '<span class="pen">0.7 = 0.4 + p − 0.4p</span></div>', "So zero point seven equals", ""),
  (3, "pen", '<div class="wl">' + num(3) + '<span class="pen">0.3 = 0.6p ⇒ p = ' + hl('0.5') + '</span></div>', "Zero point three equals zero point six p", ""),
  (4, "pen", '<div class="wl">' + num(4) + '<span class="pen">0.4 × 0.5 = 0.2 · 0.4 + 0.5 − 0.2 = 0.7 ' + TICK + '</span></div>', "Check", ""),]))
SCENES.append(dict(padtop=110, beats=["Now back to the opening question. P of A is zero point four, P of B is zero point three, and they're mutually exclusive.", "Mutually exclusive means no overlap. So P of A intersection B is zero.", "If they were independent, the overlap would be zero point four times zero point three, which is zero point one two.", "Zero is not zero point one two. So A and B are not independent. Knowing A happened tells you B definitely didn't. That's a huge effect."],
  label="Back to the hook", right=venn("g1", 560, 400, vals=("0.4", "0", "0.3", ""), shade=("AB",), fs=46), right_beat=1, right_at="no overlap", els=[
  (0, "up",  '<div class="mono">Back to the opening question</div>', None, ""),
  (1, "pen", '<div class="wl">' + num(1) + '<span class="pen">P(A ∩ B) = 0</span></div>', "So P of A intersection B is zero", ""),
  (2, "pen", '<div class="wl">' + num(2) + '<span class="pen">P(A) × P(B) = 0.4 × 0.3 = 0.12</span></div>', "zero point four times zero point three", ""),
  (3, "pen", '<div class="wl">' + num(3) + '<span class="pen">0 ≠ 0.12 ⇒ ' + hl('not independent') + '</span></div>', "So A and B are not independent", ""),]))
SCENES.append(dict(padtop=100, beats=["Now, the mistakes that cost marks.", "Mistake one. Multiplying when you don't know the events are independent. With example two's die, writing P of A intersection C as one half times one half, which is one quarter.", "You can only multiply if the events are independent. Here, count the outcomes instead: four or six, two out of six, which is one third.", "Mistake two. Forgetting to subtract the overlap. With example three's numbers, writing P of A union B as zero point four plus zero point five, which is zero point nine.", "Independent events can still happen together. Subtract the overlap, zero point two. Zero point four plus zero point five minus zero point two is zero point seven."],
  label="Mistakes that cost marks", layout="mistakes", els=[
  (0, "up",  '<div class="mid mr">Mistakes that cost marks</div>', None, ""),
  (1, "up",  '<div class="mono gap">Mistake 1 · multiplying without independence</div>', None, ""),
  (1, "pen", '<div class="mrow"><div class="wrong">' + CROSS + '<span class="pen">' + strike('P(A ∩ C) = 1/2 × 1/2 = 1/4') + '</span></div></div>', "writing P of A intersection C", ""),
  (2, "pen", '<div class="mrow"><div class="right">' + TICK + '<span class="pen">A ∩ C = {4, 6}: 2/6 = 1/3</span></div></div>', "count the outcomes instead", ""),
  (3, "up",  '<div class="mono gap">Mistake 2 · forgetting the overlap</div>', None, ""),
  (3, "pen", '<div class="mrow"><div class="wrong">' + CROSS + '<span class="pen">' + strike('P(A ∪ B) = 0.4 + 0.5 = 0.9') + '</span></div></div>', "zero point four plus zero point five, which is zero point nine", ""),
  (4, "pen", '<div class="mrow"><div class="right">' + TICK + '<span class="pen">P(A ∪ B) = 0.4 + 0.5 − 0.2 = 0.7</span></div></div>', "Zero point four plus zero point five minus zero point two", ""),]))
SCENES.append(dict(padtop=0, beats=["Here's an exam style question to finish. A and B are independent events. P of A is zero point six and P of A intersection B prime is zero point four two. Find P of B, and P of A union B.", "Pause the video and have a go first.", "Welcome back. A splits into two parts: the part inside B, and the part outside B. So P of A intersection B is zero point six minus zero point four two, which is zero point one eight.", "They're independent, so zero point one eight equals zero point six times P of B. Divide, and P of B is zero point three.", "Now the addition rule. P of A union B is zero point six plus zero point three minus zero point one eight, which is zero point seven two.", "Quick check another way. If A and B are independent, so are A prime and B prime. P of A prime is zero point four and P of B prime is zero point seven. So P of A union B is one minus zero point four times zero point seven, which is one minus zero point two eight, or zero point seven two. It matches."],
  label="Exam-style question", pause=1, els=[
  (0, "up",  '<div class="qbox"><span class="tag small">Exam-style</span><span class="qtext">A and B are independent. P(A) = 0.6, P(A ∩ B′) = 0.42. Find P(B) and P(A ∪ B).</span></div>', None, ""),
  (2, "pen", '<div class="wl s">' + num(1) + '<span class="pen">P(A ∩ B) = 0.6 − 0.42 = 0.18</span></div>', "the part outside B", ""),
  (3, "pen", '<div class="wl s">' + num(2) + '<span class="pen">0.18 = 0.6 × P(B) ⇒ P(B) = ' + hl('0.3') + '</span></div>', "zero point one eight equals zero point six times P of B", ""),
  (4, "pen", '<div class="wl s">' + num(3) + '<span class="pen">P(A ∪ B) = 0.6 + 0.3 − 0.18 = ' + hl('0.72') + '</span></div>', "Now the addition rule", ""),
  (5, "pen", '<div class="wl s">' + num(4) + '<span class="pen">P(A ∪ B) = 1 − P(A′)P(B′) = 1 − 0.4 × 0.7 = 1 − 0.28 = 0.72 ' + TICK + '</span></div>', "one minus zero point four times zero point seven", ""),]))
SCENES.append(dict(padtop=150, beats=["So, in one line. A and B are independent if P of A intersection B equals P of A times P of B. Mutually exclusive means the overlap is zero. And when both probabilities are bigger than zero, two events can never be both.", "Next in the playlist is tree diagrams and the law of total probability, where conditional probability and independence get put to work.", "And if you want more practice questions like these, the Show Your Working study guide for your course is linked below. See you in the next one."],
  label="Summary", layout="center", els=[
  (0, "up",  '<div class="big">' + hl('P(A ∩ B) = P(A) × P(B)') + '</div>', None, ""),
  (0, "up",  '<div class="srow"><span class="eq" style="width:600px">independent</span><span class="sm">product = overlap</span></div>', "A and B are independent if", ""),
  (0, "up",  '<div class="srow"><span class="eq pn" style="width:600px">mutually exclusive</span><span class="sm" style="width:360px">P(A ∩ B) = 0</span></div>', "Mutually exclusive means", ""),
  (0, "up",  '<div class="srow"><span class="eq" style="width:600px">both P &gt; 0</span><span class="sm">never both</span></div>', "can never be both", ""),
  (1, "stamp", '<div class="tag gap">Next up: Tree diagrams and the law of total probability →</div>', None, ""),]))

# --- packaging -------------------------------------------------------------
YT = dict(
    title="Independent Events: The One-Line Test (+ 3 Examples)",
    hook="How to test if two events are independent using P(A ∩ B) = P(A) × P(B), and why independent is not the same as mutually exclusive. Worked examples with a fair die, finding a missing probability, and an exam-style question.",
    chapters=["Are mutually exclusive events independent?", "The idea: P(A | B) = P(A)", "Independent vs mutually exclusive",
              "Example 1: test the product", "Example 2: a fair die", "Example 3: find P(B)",
              "Back to the opening question", "Common mistakes that cost marks", "Exam-style question", "Summary"],
    covered=["Independence: P(A | B) = P(A) and the test P(A ∩ B) = P(A) × P(B)",
             "Testing events for independence from given probabilities and from counting outcomes",
             "Independent vs mutually exclusive, and why events with positive probabilities can't be both",
             "Using independence with the addition rule to find a missing probability",
             "Independence of complements"],
    assumes="conditional probability and the addition rule",
    problems=[(3, "P(A) = 0.5, P(B) = 0.6, P(A ∩ B) = 0.3. Are A and B independent?"),
              (4, "A fair die is rolled. A: even, B: less than 5, C: more than 3. Are A and B independent? A and C?"),
              (5, "A and B are independent, P(A) = 0.4, P(A ∪ B) = 0.7. Find P(B)."),
              (6, "P(A) = 0.4, P(B) = 0.3, A and B mutually exclusive. Are they independent?"),
              (8, "A and B are independent, P(A) = 0.6, P(A ∩ B′) = 0.42. Find P(B) and P(A ∪ B).")],
    tags=["independent events", "independence probability", "test for independence", "P(A and B) = P(A)P(B)",
          "independent vs mutually exclusive", "mutually exclusive events", "probability rules", "conditional probability", "maths methods probability"],
    hashtags=["maths", "probability", "statistics"],
)
THUMB = dict(title_a="INDEPENDENT", title_b="EVENTS", pen="P(A ∩ B) = P(A)P(B)",
             head="<span class=\"strike\">SAME THING?<b></b></span><br><span class=\"hlwrap\">NOT EVEN CLOSE.<b></b></span>",
             stamp_big="×", stamp_small="multiply")
SHORTS = [dict(title="Mutually exclusive is NOT independent. Here's why", scenes=[0, 6], caption_hook="They can't both happen. So they're independent, right? Wrong.")]
