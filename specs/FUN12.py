"""Counting: multiplication principle, permutations and combinations (FUN12)."""
from lib import graph, TICK, CROSS, hl, strike, frac, num

ID = "FUN12"
TITLE = "Counting: permutations and combinations"
FOOTER = "Functions & algebra"

SCENES = []
SCENES.append(dict(padtop=150, beats=["Eight friends line up for a photo. Two of them, Alice and Ben, insist on standing together. How many different line-ups are there?", "Most students write eight factorial and get forty thousand, three hundred and twenty. That's way too many.", "There's a trick that makes this a ten second question. And by the end of this video, you'll count arrangements and selections without listing a single one."],
  label="The hook", layout="center", els=[
  (0, "up",  '<div class="mono">Counting · exam favourite</div>', None, ""),
  (0, "up",  '<div class="mid">8 friends in a row for a photo.</div>', "line up", ""),
  (0, "pen", '<div class="pen huge">A and B together</div>', "insist on standing together", ""),
  (0, "up",  '<div class="mid">How many line-ups?</div>', "How many", ""),
  (1, "pen", '<div class="pen mr big2">' + strike('8! = 40&nbsp;320') + '</div>', "eight factorial", ""),
  (1, "stamp", '<div class="tag">Too many.</div>', "way too many", ""),
  (2, "up",  '<div class="mono gap">One trick · about 10 seconds</div>', "ten second", ""),]))
SCENES.append(dict(padtop=150, beats=["Everything in counting starts with one rule: the multiplication principle.", "If you have three shirts and four pairs of pants, every shirt goes with every pair of pants. That's three times four, which is twelve outfits.", "In general, if a task happens in stages, multiply the number of choices at each stage.", "There's a partner rule too. If you do one thing or another, and they can't both happen, add. Three buses or two trains gives three plus two, which is five ways to travel."],
  label="The idea", layout="center", els=[
  (0, "up",  '<div class="mono">The multiplication principle</div>', None, ""),
  (1, "pen", '<div class="pen huge">3 × 4 = 12 outfits</div>', "three times four", ""),
  (2, "up",  '<div class="big gap">' + hl('Stages → multiply') + '</div>', "multiply the number", ""),
  (3, "up",  '<div class="mono gap">The addition principle</div>', "partner rule", ""),
  (3, "up",  '<div class="sm">One or the other, never both → add</div>', "and they can't both happen", ""),
  (3, "pen", '<div class="pen">3 + 2 = 5 ways to travel</div>', "three plus two", ""),]))
SCENES.append(dict(padtop=70, beats=["From that one rule we get three tools.", "Tool one: arrange all n objects in a row. There are n choices for the first spot, then n minus one, and so on down to one. That's n factorial. Five books on a shelf can go five factorial ways, which is a hundred and twenty.", "Tool two: arrange just r of them, where order matters. That's n P r. A captain, vice captain and secretary from ten people: ten times nine times eight, which is seven hundred and twenty. As a formula, that's n factorial over n minus r factorial.", "Tool three: choose r of them, where order doesn't matter. That's n C r, said n choose r. Every group of three got counted three factorial, or six, times in those arrangements, so divide. Seven hundred and twenty over six is one hundred and twenty. So n C r is n P r divided by r factorial.", "So the one question to ask every time is: does order matter?"],
  label="Three tools", layout="cards", els=[
  (0, "up",  '<div class="mid">Three tools</div>', None, ""),
  (1, "card", '<div class="card"><div class="eq">n!</div><div class="pen sm2">arrange all n</div><div class="pen sm2">5! = 120</div></div>', None, ""),
  (2, "card", '<div class="card"><div class="eq pn">ⁿPᵣ = ' + frac('n!', '(n − r)!') + '</div><div class="pen sm2">choose r, order matters</div><div class="pen sm2">¹⁰P₃ = 10 × 9 × 8 = 720</div></div>', None, ""),
  (3, "card", '<div class="card"><div class="eq mr">ⁿCᵣ = ' + frac('n!', 'r!(n − r)!') + '</div><div class="pen sm2">choose r, order doesn\'t matter</div><div class="pen sm2">¹⁰C₃ = 720 ÷ 3! = 120</div></div>', None, ""),
  (4, "up",  '<div class="sm">Always ask: ' + hl('does order matter?') + '</div>', "does order matter", ""),]))
SCENES.append(dict(padtop=110, beats=["Example one. How many four digit numbers can you make from the digits one to nine, with no digit repeated? And how many of those are even?", "Order matters here. One two three four is a different number to four three two one. So fill the four places in turn.", "Nine choices for the first digit, then eight left, then seven, then six. Nine times eight times seven times six is three thousand and twenty four. That's nine P four.", "Now the even ones. Here's the rule: fill the restricted place first. The last digit has to be two, four, six or eight. That's four choices.", "Then the other three places use the eight digits that are left: eight times seven times six. So it's four times three hundred and thirty six, which is one thousand, three hundred and forty four."],
  label="Example 1", els=[
  (0, "up",  '<div class="mono">Example 1 · arrangements</div>', None, ""),
  (0, "up",  '<div class="sm">Digits 1 to 9, no repeats. How many 4-digit numbers? How many are even?</div>', "four digit numbers", ""),
  (1, "pen", '<div class="wl">' + num(1) + '<span class="pen">Order matters → arrange</span></div>', "Order matters", ""),
  (2, "pen", '<div class="wl">' + num(2) + '<span class="pen">9 × 8 × 7 × 6 = ⁹P₄ = ' + hl('3024') + '</span></div>', "Nine times eight", ""),
  (3, "pen", '<div class="wl">' + num(3) + '<span class="pen">Even: last digit 2, 4, 6 or 8 → 4 ways</span></div>', "has to be two", ""),
  (4, "pen", '<div class="wl">' + num(4) + '<span class="pen">4 × (8 × 7 × 6) = 4 × 336 = ' + hl('1344') + '</span></div>', "eight times seven", ""),
  (4, "up",  '<div class="res">' + TICK + '<span class="sm">Fill the <b>restricted place first</b></span></div>', "one thousand", ""),]))
SCENES.append(dict(padtop=110, beats=["Example two is a selection. A committee of four is chosen from six boys and five girls. How many committees are possible?", "A committee is just a group. Nobody has a title, so order doesn't matter. Eleven people, choose four: eleven C four, which is three hundred and thirty.", "How many committees have exactly two girls? That's two stages. Choose the girls: five choose two is ten. Then choose the boys: six choose two is fifteen.", "Stages multiply, so ten times fifteen is one hundred and fifty.", "And if the committee is picked at random, the probability of exactly two girls is one hundred and fifty over three hundred and thirty, which simplifies to five elevenths."],
  label="Example 2", els=[
  (0, "up",  '<div class="mono">Example 2 · selections</div>', None, ""),
  (0, "up",  '<div class="sm">A committee of 4 from 6 boys and 5 girls.</div>', "committee of four", ""),
  (1, "pen", '<div class="wl">' + num(1) + '<span class="pen">Order doesn\'t matter → ¹¹C₄ = ' + hl('330') + '</span></div>', "eleven C four", ""),
  (2, "pen", '<div class="wl">' + num(2) + '<span class="pen">Girls: ⁵C₂ = 10 &nbsp;·&nbsp; Boys: ⁶C₂ = 15</span></div>', "Choose the girls", ""),
  (3, "pen", '<div class="wl">' + num(3) + '<span class="pen">10 × 15 = ' + hl('150') + '</span></div>', "ten times fifteen", ""),
  (4, "pen", '<div class="wl">' + num(4) + '<span class="pen">P(exactly 2 girls) = ' + frac('150', '330') + ' = ' + hl(frac('5', '11')) + '</span></div>', "the probability", ""),]))
SCENES.append(dict(padtop=110, beats=["Now back to the photo. Eight friends in a row, and Alice and Ben must stand together.", "Here's the trick. Glue Alice and Ben into one block. Now you're arranging seven things: the block and the six other people.", "Seven things in a row is seven factorial, which is five thousand and forty.", "But inside the block, they can stand Alice then Ben, or Ben then Alice. That's two factorial, which is two ways.", "So the answer is seven factorial times two factorial, which is ten thousand and eighty. Not forty thousand.", "Bonus: if they refuse to stand together, take the together cases away from the total. Forty thousand, three hundred and twenty, minus ten thousand and eighty, is thirty thousand, two hundred and forty."],
  label="Back to the hook", els=[
  (0, "up",  '<div class="mono">Back to the hook · A and B together</div>', None, ""),
  (1, "pen", '<div class="pen big2">[AB] C D E F G H</div>', "Glue Alice and Ben", ""),
  (1, "pen", '<div class="wl">' + num(1) + '<span class="pen">Block + 6 others = 7 items</span></div>', "arranging seven things", ""),
  (2, "pen", '<div class="wl">' + num(2) + '<span class="pen">7! = 5040</span></div>', "five thousand", ""),
  (3, "pen", '<div class="wl">' + num(3) + '<span class="pen">Inside the block: 2! = 2</span></div>', "two factorial", ""),
  (4, "stamp", '<div class="answer">' + hl('7! × 2! = 10&nbsp;080') + '</div>', "ten thousand and eighty", ""),
  (5, "pen", '<div class="wl">' + num(4) + '<span class="pen">Apart: 8! − 10&nbsp;080 = 30&nbsp;240</span></div>', "take the together cases", ""),]))
SCENES.append(dict(padtop=120, beats=["Now, the mistakes that cost marks.", "Mistake one. Choosing a captain and a vice captain from ten players, and writing ten C two, which is forty five.", "Captain and vice captain are different jobs. Anna as captain with Ben as vice is not the same as Ben as captain with Anna as vice. Order matters, so it's ten P two, which is ninety.", "Mistake two. For a committee with exactly two girls and two boys, adding: five C two plus six C two, which gives twenty five.", "You need the girls and the boys at the same time. That's two stages, and stages multiply. Ten times fifteen is one hundred and fifty."],
  label="Mistakes that cost marks", layout="mistakes", els=[
  (0, "up",  '<div class="mid mr">Mistakes that cost marks</div>', None, ""),
  (1, "up",  '<div class="mono gap">Mistake 1 · order matters</div>', None, ""),
  (1, "pen", '<div class="mrow"><div class="wrong">' + CROSS + '<span class="pen">' + strike('Captain + vice: ¹⁰C₂ = 45') + '</span></div></div>', "writing ten C two", ""),
  (2, "pen", '<div class="mrow"><div class="right">' + TICK + '<span class="pen">Captain + vice: ¹⁰P₂ = 90</span></div></div>', "Order matters", ""),
  (3, "up",  '<div class="mono gap">Mistake 2 · stages multiply</div>', None, ""),
  (3, "pen", '<div class="mrow"><div class="wrong">' + CROSS + '<span class="pen">' + strike('⁵C₂ + ⁶C₂ = 25') + '</span></div></div>', "adding", ""),
  (4, "pen", '<div class="mrow"><div class="right">' + TICK + '<span class="pen">⁵C₂ × ⁶C₂ = 150</span></div></div>', "stages multiply", ""),]))
SCENES.append(dict(padtop=40, beats=["Here's an exam style question to finish. The seven letters of the word NUMBERS are arranged in a row. How many arrangements begin and end with a vowel? And what's the probability of that, if the letters are arranged at random?", "Pause the video and have a go first.", "Welcome back. All seven letters are different, so the total number of arrangements is seven factorial, which is five thousand and forty.", "The vowels are U and E. There are only two. Restricted places first: the two ends must be the two vowels, and they can go either way round. That's two factorial, which is two ways.", "The other five letters fill the five middle places in five factorial ways, which is a hundred and twenty.", "So two times a hundred and twenty is two hundred and forty arrangements.", "The probability is two hundred and forty over five thousand and forty, which simplifies to one twenty first."],
  label="Exam-style question", pause=1, els=[
  (0, "up",  '<div class="qbox"><span class="tag small">Exam-style</span><span class="qtext">The letters of NUMBERS are arranged in a row. How many arrangements begin and end with a vowel? Find the probability of this.</span></div>', None, ""),
  (2, "pen", '<div class="wl s">' + num(1) + '<span class="pen">Total: 7! = 5040</span></div>', "seven factorial", ""),
  (3, "pen", '<div class="wl s">' + num(2) + '<span class="pen">Ends = U, E either way: 2! = 2</span></div>', "either way round", ""),
  (4, "pen", '<div class="wl s">' + num(3) + '<span class="pen">Middle 5 letters: 5! = 120</span></div>', "five factorial", ""),
  (5, "pen", '<div class="wl s">' + num(4) + '<span class="pen">2 × 120 =</span><span class="pen ans">' + hl('240') + '</span></div>', None, ""),
  (6, "pen", '<div class="wl s">' + num(5) + '<span class="pen">P = ' + frac('240', '5040') + ' =</span><span class="pen ans">' + hl(frac('1', '21')) + '</span></div>', None, ""),]))
SCENES.append(dict(padtop=150, beats=["So, counting in one line. Stages multiply. Arranging all n is n factorial. If order matters, use n P r. If it doesn't, use n C r. And always fill the restricted places first.", "Next up is composite, sum and product functions.", "And if you want more practice questions like these, the Show Your Working study guide for your course is linked below. See you in the next one."],
  label="Summary", layout="center", els=[
  (0, "up",  '<div class="big">' + hl('Stages → multiply') + '</div>', None, ""),
  (0, "up",  '<div class="srow"><span class="eq">n!</span><span class="sm">arrange all n</span></div>', "Arranging all n", ""),
  (0, "up",  '<div class="srow"><span class="eq pn">ⁿPᵣ</span><span class="sm">order matters</span></div>', "If order matters", ""),
  (0, "up",  '<div class="srow"><span class="eq mr">ⁿCᵣ</span><span class="sm">order doesn\'t matter</span></div>', "If it doesn't", ""),
  (0, "up",  '<div class="sm gap">Restricted places first.</div>', "restricted places", ""),
  (1, "stamp", '<div class="tag gap">Next up: Composite, sum &amp; product functions →</div>', None, ""),]))

# --- packaging -------------------------------------------------------------
YT = dict(
    title="Permutations and Combinations: The 1 Question to Ask",
    hook="How to count with the multiplication principle, permutations (nPr) and combinations (nCr): arrangements, selections, the glue-them-together trick and counting to find probabilities.",
    chapters=["The exam question", "The multiplication and addition principles", "Three tools: n!, nPr and nCr",
              "Example 1: arrangements with a restriction", "Example 2: selections and probability", "Back to the hook: together in a row",
              "Common mistakes that cost marks", "Exam-style question: NUMBERS", "Summary"],
    covered=["The multiplication principle (stages multiply) and the addition principle (either/or cases add)",
             "Arranging all n objects: n factorial",
             "Permutations nPr when order matters, combinations nCr when it doesn't",
             "Restrictions: fill restricted places first, glue items that must be together",
             "Using counting to find probabilities"],
    assumes="basic probability",
    problems=[(3, "How many 4-digit numbers can be made from the digits 1 to 9 with no repeats? How many are even?"),
              (4, "A committee of 4 is chosen from 6 boys and 5 girls. How many committees? How many with exactly 2 girls? Find the probability of exactly 2 girls."),
              (5, "Eight friends line up and two must stand together. How many line-ups?"),
              (7, "The letters of NUMBERS are arranged in a row. How many begin and end with a vowel? Find the probability.")],
    tags=["permutations and combinations", "permutations", "combinations", "nPr", "nCr", "multiplication principle",
          "counting techniques", "arrangements", "selections", "combinatorics", "factorial"],
    hashtags=["maths", "permutations", "combinations"],
)
THUMB = dict(title_a="COUNTING", title_b="nPr & nCr", pen="7! × 2! = 10 080",
             head="DON'T<br><span class=\"strike\">LIST<b></b></span> <span class=\"hlwrap\">THEM.<b></b></span>",
             stamp_big="ⁿCᵣ", stamp_small="order?")
SHORTS = [dict(title="Two friends must stand together? Don't use 8!", scenes=[0, 5], caption_hook="8! is wrong. Glue them together.")]
