"""Surds: simplifying and rationalising (FUN02)."""
from lib import graph, TICK, CROSS, hl, strike, frac, num

ID = "FUN02"
TITLE = "Surds: simplifying and rationalising"
FOOTER = "Functions & algebra"

SCENES = []
SCENES.append(dict(padtop=130, beats=["Here's a classic exam question. Write four, over three minus root five, with a rational denominator.", "A lot of students try multiplying top and bottom by root five. It doesn't clear the surd.", "There's one trick that clears it every time. It's called the conjugate, and by the end of this video it'll take you three lines."],
  label="The hook", layout="center", els=[
  (0, "up",  '<div class="mono">Surds · exam favourite</div>', None, ""),
  (0, "up",  '<div class="mid">Rationalise the denominator:</div>', "rational denominator", ""),
  (0, "pen", '<div class="pen huge">' + frac('4', '3 − √5') + '</div>', "three minus root five", ""),
  (1, "stamp", '<div class="tag">× √5 doesn\'t work.</div>', "It doesn't clear", ""),
  (2, "up",  '<div class="big gap">' + hl('the conjugate') + '</div>', "called the conjugate", ""),
  (2, "up",  '<div class="mono">Three lines, every time</div>', "three lines", ""),]))
SCENES.append(dict(padtop=110, beats=["First, what is a surd? It's a root that isn't a rational number, like root two or root seven. Root nine isn't a surd, because it's just three.", "Two rules do almost all the work. Root a times root b equals root a b. And root a over root b equals the root of a over b.", "To simplify a surd, look for the biggest perfect square that divides into the number. The perfect squares are four, nine, sixteen, twenty five, thirty six, and so on.", "Take root seventy two. Thirty six goes into seventy two, so it's root thirty six times root two, which is six root two."],
  label="The idea", layout="center", els=[
  (0, "up",  '<div class="mono">What is a surd?</div>', None, ""),
  (0, "up",  '<div class="mid">√2, √7, √10 are surds · √9 = 3 is not</div>', "like root two", ""),
  (1, "pen", '<div class="pen big2">√a × √b = √(ab)</div>', "Root a times root b", ""),
  (1, "pen", '<div class="pen big2">' + frac('√a', '√b') + ' = √' + frac('a', 'b') + '</div>', "root a over root b", ""),
  (2, "up",  '<div class="sm gap">Pull out the biggest ' + hl('perfect square') + ': 4, 9, 16, 25, 36 …</div>', "biggest perfect square", ""),
  (3, "pen", '<div class="pen huge">√72 = √36 × √2 = 6√2</div>', "Take root seventy two", ""),]))
SCENES.append(dict(padtop=110, beats=["Example one. Simplify root fifty, plus root eighteen, minus root eight.", "You can only add or subtract like surds, the same way you can only add like terms in algebra. So simplify each one first.", "Root fifty is root twenty five times root two, which is five root two. Root eighteen is root nine times root two, which is three root two. And root eight is root four times root two, which is two root two.", "Now they're all root twos, so collect them. Five, plus three, minus two, is six. The answer is six root two."],
  label="Example 1", els=[
  (0, "up",  '<div class="mono">Example 1 · adding and subtracting</div>', None, ""),
  (0, "pen", '<div class="pen huge">√50 + √18 − √8</div>', "Simplify root fifty", ""),
  (1, "up",  '<div class="sm">Only ' + hl('like surds') + ' can be added, just like 3x + 2x.</div>', "like surds", ""),
  (2, "pen", '<div class="wl">' + num(1) + '<span class="pen">√50 = √25 × √2 = 5√2</span></div>', "Root fifty is", ""),
  (2, "pen", '<div class="wl">' + num(2) + '<span class="pen">√18 = √9 × √2 = 3√2</span></div>', "Root eighteen is", ""),
  (2, "pen", '<div class="wl">' + num(3) + '<span class="pen">√8 = √4 × √2 = 2√2</span></div>', "root eight is", ""),
  (3, "pen", '<div class="wl">' + num(4) + '<span class="pen">5√2 + 3√2 − 2√2 = ' + hl('6√2') + '</span></div>', "collect them", ""),]))
SCENES.append(dict(padtop=120, beats=["Example two. Expand and simplify two root three plus one, times root three minus four.", "Expand it just like two binomials. Every term in the first bracket times every term in the second. And remember, root three times root three is just three.", "Two root three times root three is two times three, which is six. Two root three times negative four is negative eight root three. One times root three is root three. And one times negative four is negative four.", "Now collect. Six minus four is two, and negative eight root three plus root three is negative seven root three. So the answer is two, minus seven root three."],
  label="Example 2", els=[
  (0, "up",  '<div class="mono">Example 2 · multiplying</div>', None, ""),
  (0, "pen", '<div class="pen huge">(2√3 + 1)(√3 − 4)</div>', "Expand and simplify", ""),
  (1, "up",  '<div class="sm">Every term × every term. ' + hl('√3 × √3 = 3') + '</div>', "Every term", ""),
  (2, "pen", '<div class="wl">' + num(1) + '<span class="pen">= 2√3 × √3 − 8√3 + √3 − 4</span></div>', "Two root three times root three", ""),
  (2, "pen", '<div class="wl">' + num(2) + '<span class="pen">= 6 − 8√3 + √3 − 4</span></div>', "negative four is negative four", ""),
  (3, "pen", '<div class="wl">' + num(3) + '<span class="pen">= ' + hl('2 − 7√3') + '</span></div>', "So the answer", ""),]))
SCENES.append(dict(padtop=90, beats=["Now rationalising. The convention is that we don't leave a surd in the denominator. Rationalising means rewriting the fraction so the bottom is rational.", "If the bottom is a single surd, like six over root three, multiply top and bottom by that surd.", "That gives six root three, over root three times root three. And the bottom becomes three.", "Then simplify. Six over three is two, so the answer is two root three.", "Here's the key idea. Multiplying by root three over root three is just multiplying by one, so the value doesn't change. Only the look does."],
  label="Rationalising", els=[
  (0, "up",  '<div class="mono">Rationalising the denominator</div>', None, ""),
  (0, "up",  '<div class="sm">Goal: no surd on the bottom</div>', "Rationalising means", ""),
  (1, "pen", '<div class="pen huge">' + frac('6', '√3') + '</div>', "six over root three", ""),
  (2, "pen", '<div class="wl">' + num(1) + '<span class="pen">= ' + frac('6', '√3') + ' × ' + frac('√3', '√3') + ' = ' + frac('6√3', '3') + '</span></div>', "That gives", ""),
  (3, "pen", '<div class="wl">' + num(2) + '<span class="pen">= ' + hl('2√3') + '</span></div>', "the answer is two root three", ""),
  (4, "up",  '<div class="res">' + TICK + '<span class="sm">× √3 over √3 is × 1, so the value doesn\'t change</span></div>', "just multiplying by one", ""),]))
SCENES.append(dict(padtop=70, beats=["But what if the bottom has two terms, like five over root seven plus root two?", "Multiplying by root seven won't clear it. Instead, use the conjugate. Same two terms, opposite sign in the middle. The conjugate of root seven plus root two is root seven minus root two. Multiply top and bottom by it.", "Why does that work? Because of the difference of two squares. a plus b, times a minus b, is a squared minus b squared, and squaring a square root removes the root.", "So the bottom becomes root seven squared, minus root two squared. That's seven minus two, which is five.", "The top is five times root seven minus root two. Five over five cancels, and the answer is just root seven minus root two."],
  label="The conjugate", els=[
  (0, "up",  '<div class="mono">Two-term denominator</div>', None, ""),
  (0, "pen", '<div class="pen huge">' + frac('5', '√7 + √2') + '</div>', "five over root seven", ""),
  (1, "up",  '<div class="sm">Conjugate: ' + hl('√7 − √2') + ' · multiply top and bottom by it</div>', "use the conjugate", ""),
  (2, "pen", '<div class="wl">' + num(1) + '<span class="pen">(a + b)(a − b) = a² − b²</span></div>', "difference of two squares", ""),
  (3, "pen", '<div class="wl">' + num(2) + '<span class="pen">Bottom: (√7)² − (√2)² = 7 − 2 = 5</span></div>', "So the bottom", ""),
  (4, "pen", '<div class="wl">' + num(3) + '<span class="pen">' + frac('5(√7 − √2)', '5') + ' = ' + hl('√7 − √2') + '</span></div>', "The top is", ""),]))
SCENES.append(dict(padtop=70, beats=["Now back to the question from the start. Four, over three minus root five.", "The conjugate of three minus root five is three plus root five. Multiply top and bottom by it.", "The bottom is three squared, minus root five squared. Nine minus five, which is four.", "The top is four times three plus root five. So we have four, times three plus root five, all over four.", "The fours cancel, and the answer is three plus root five. Three lines, no surd on the bottom. Quick check on a calculator: both come out to about five point two three six."],
  label="Back to the hook", els=[
  (0, "up",  '<div class="mono">Back to the hook</div>', None, ""),
  (0, "pen", '<div class="pen huge">' + frac('4', '3 − √5') + '</div>', "Four, over three minus root five", ""),
  (1, "pen", '<div class="wl">' + num(1) + '<span class="pen">× ' + frac('3 + √5', '3 + √5') + '</span></div>', "Multiply top and bottom", ""),
  (2, "pen", '<div class="wl">' + num(2) + '<span class="pen">Bottom: 3² − (√5)² = 9 − 5 = 4</span></div>', "The bottom is", ""),
  (3, "pen", '<div class="wl">' + num(3) + '<span class="pen">= ' + frac('4(3 + √5)', '4') + '</span></div>', "So we have", ""),
  (4, "stamp", '<div class="answer">' + hl('3 + √5') + '</div>', "The fours cancel", ""),
  (4, "up",  '<div class="res">' + TICK + '<span class="sm">Both ≈ 5.236</span></div>', "Quick check", ""),]))
SCENES.append(dict(padtop=120, beats=["Now, the mistakes that cost marks.", "Mistake one. Splitting a root over addition. The root of nine plus sixteen is not root nine plus root sixteen.", "Check it. The root of nine plus sixteen is root twenty five, which is five. But root nine plus root sixteen is three plus four, which is seven. The multiply rule works. There's no add rule.", "Mistake two. Squaring a bracket like root three plus one, and writing three plus one.", "That drops the middle term. Root three plus one, all squared, is three, plus two root three, plus one. That's four plus two root three."],
  label="Mistakes that cost marks", layout="mistakes", els=[
  (0, "up",  '<div class="mid mr">Mistakes that cost marks</div>', None, ""),
  (1, "up",  '<div class="mono gap">Mistake 1 · roots don\'t split over +</div>', None, ""),
  (1, "pen", '<div class="mrow"><div class="wrong">' + CROSS + '<span class="pen">' + strike('√(9 + 16) = √9 + √16') + '</span></div></div>', "is not root nine", ""),
  (2, "pen", '<div class="mrow"><div class="right">' + TICK + '<span class="pen">√(9 + 16) = 5, but √9 + √16 = 7</span></div></div>', "Check it", ""),
  (3, "up",  '<div class="mono gap">Mistake 2 · squaring a bracket</div>', None, ""),
  (3, "pen", '<div class="mrow"><div class="wrong">' + CROSS + '<span class="pen">' + strike('(√3 + 1)² = 3 + 1') + '</span></div></div>', "Squaring a bracket", ""),
  (4, "pen", '<div class="mrow"><div class="right">' + TICK + '<span class="pen">(√3 + 1)² = 3 + 2√3 + 1 = 4 + 2√3</span></div></div>', "That drops the middle term", ""),]))
SCENES.append(dict(padtop=0, beats=["Here's an exam style question to finish. Express root three plus one, over root three minus one, in the form a plus b root three, where a and b are integers.", "Pause the video and have a go first.", "Welcome back. The bottom is root three minus one, so multiply top and bottom by its conjugate, root three plus one.", "The bottom is root three squared, minus one squared. Three minus one, which is two.", "The top is root three plus one, all squared. That's mistake two from before. It's three, plus two root three, plus one, which is four plus two root three.", "So we have four plus two root three, all over two. Divide both terms by two.", "That's two plus root three. So a equals two, and b equals one.", "Quick check on a calculator. The original fraction and two plus root three both come out to about three point seven three two. It works."],
  label="Exam-style question", pause=1, els=[
  (0, "up",  '<div class="qbox"><span class="tag small">Exam-style</span><span class="qtext">Express ' + frac('√3 + 1', '√3 − 1') + ' in the form a + b√3, where a and b are integers.</span></div>', None, ""),
  (2, "pen", '<div class="wl s">' + num(1) + '<span class="pen">× ' + frac('√3 + 1', '√3 + 1') + ' (the conjugate)</span></div>', "multiply top and bottom", ""),
  (3, "pen", '<div class="wl s">' + num(2) + '<span class="pen">Bottom: (√3)² − 1² = 3 − 1 = 2</span></div>', "The bottom is", ""),
  (4, "pen", '<div class="wl s">' + num(3) + '<span class="pen">Top: (√3 + 1)² = 3 + 2√3 + 1 = 4 + 2√3</span></div>', "The top is", ""),
  (5, "pen", '<div class="wl s">' + num(4) + '<span class="pen">= ' + frac('4 + 2√3', '2') + '</span></div>', "So we have", ""),
  (6, "pen", '<div class="wl s">' + num(5) + '<span class="pen">= 2 + √3 ⇒</span><span class="pen ans">' + hl('a = 2, b = 1') + '</span></div>', "That's two plus root three", ""),
  (7, "up",  '<div class="res s">' + TICK + '<span class="sm">Both ≈ 3.732</span></div>', "Quick check", ""),]))
SCENES.append(dict(padtop=150, beats=["So, surds in one line each. Simplify by pulling out the biggest perfect square. Add only like surds. And to rationalise, multiply by the surd, or by the conjugate if the bottom has two terms.", "Next in the playlist is quadratic equations, where surds turn up in the answers from the quadratic formula all the time.", "And if you want more practice questions like these, the Show Your Working study guide for your course is linked below. See you in the next one."],
  label="Summary", layout="center", els=[
  (0, "up",  '<div class="big">' + hl('Surds') + '</div>', None, ""),
  (0, "up",  '<div class="srow"><span class="eq" style="width:420px;white-space:nowrap">√72 = 6√2</span><span class="sm">pull out the biggest perfect square</span></div>', "Simplify by", ""),
  (0, "up",  '<div class="srow"><span class="eq pn" style="width:420px;white-space:nowrap">5√2 + 3√2</span><span class="sm">add only like surds</span></div>', "Add only like surds", ""),
  (0, "up",  '<div class="srow"><span class="eq mr" style="width:420px;white-space:nowrap">× conjugate</span><span class="sm">rationalise a two-term bottom</span></div>', "to rationalise", ""),
  (1, "stamp", '<div class="tag gap">Next up: Quadratic equations →</div>', None, ""),]))

# --- packaging -------------------------------------------------------------
YT = dict(
    title="Surds: Rationalise Any Denominator in 3 Lines",
    hook="How to simplify surds, add and multiply them, and rationalise the denominator, including two-term denominators using the conjugate. Every step is shown with worked examples and an exam-style question.",
    chapters=["The exam question", "What a surd is and how to simplify one", "Example 1: adding and subtracting surds",
              "Example 2: multiplying surds", "Rationalising a single surd", "Two-term denominators: the conjugate",
              "Back to the exam question", "Common mistakes that cost marks", "Exam-style question", "Summary"],
    covered=["What a surd is, and the rules √a × √b = √(ab) and √a ÷ √b = √(a ÷ b)",
             "Simplifying surds by pulling out the biggest perfect square",
             "Adding, subtracting and multiplying surds",
             "Rationalising the denominator, including binomial denominators with the conjugate",
             "The splitting and squaring mistakes that lose marks"],
    assumes="expanding brackets and the difference of two squares",
    problems=[(2, "Simplify √50 + √18 − √8."), (3, "Expand and simplify (2√3 + 1)(√3 − 4)."),
              (4, "Rationalise 6 ÷ √3."), (5, "Rationalise 5 ÷ (√7 + √2)."), (6, "Rationalise 4 ÷ (3 − √5)."),
              (8, "Express (√3 + 1) ÷ (√3 − 1) in the form a + b√3.")],
    tags=["surds", "simplifying surds", "rationalising the denominator", "rationalise denominator", "conjugate surds",
          "binomial denominator", "adding surds", "multiplying surds", "surds exam questions"],
    hashtags=["maths", "surds", "rationalising"],
)
THUMB = dict(title_a="RATIONALISING", title_b="SURDS", pen="4 ÷ (3 − √5)",
             head="CONJUGATE<br><span class=\"hlwrap\">TRICK.<b></b></span>",
             stamp_big="√", stamp_small="conjugate")
SHORTS = [dict(title="Rationalise this in 3 lines", scenes=[0, 6], caption_hook="Don't multiply by root 5. Use the conjugate.")]
