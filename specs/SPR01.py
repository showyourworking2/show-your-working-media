"""Proof techniques: direct proof, counterexamples, contradiction and contrapositive (SPR01)."""
from lib import TICK, CROSS, hl, strike, num

ID = "SPR01"
TITLE = "Proof techniques"
FOOTER = "Proof & logic"

SCENES = []
SCENES.append(dict(padtop=140, beats=[
    "Prove this. For any integer n, if n squared is even, then n is even.",
    "A common first attempt: n squared equals two k, so n equals the square root of two k. And then you're stuck.",
    "There's a trick that turns this into a few easy lines. And it unlocks the proof that root two is irrational."],
  label="The hook", layout="center", els=[
  (0, "up",  '<div class="mono">Proof · exam favourite</div>', None, ""),
  (0, "up",  '<div class="mid">Prove: for any integer n,</div>', "Prove this", ""),
  (0, "pen", '<div class="pen huge">n² even ⇒ n even</div>', "if n squared", ""),
  (1, "pen", '<div class="pen mr">n = √(2k) … ?</div>', "so n equals", ""),
  (1, "stamp", '<div class="tag">Stuck?</div>', "you're stuck", ""),
  (2, "up",  '<div class="big gap">' + hl('A few easy lines.') + '</div>', "a few easy lines", ""),]))
SCENES.append(dict(padtop=90, beats=[
    "Most statements look like this. If P, then Q. We write P implies Q.",
    "In a direct proof, you assume P, then use algebra and definitions until you reach Q.",
    "Prove the sum of two odd numbers is even. Start with the definitions. The odd numbers are two a plus one and two b plus one, where a and b are integers.",
    "Add them. Two a plus one, plus two b plus one, is two a plus two b plus two.",
    "Take out the two. That's two, times a plus b plus one, which is two times an integer. So it's even.",
    "Finish with a sentence that says what you proved. Markers look for it."],
  label="Direct proof", els=[
  (0, "up",  '<div class="mono">Direct proof</div>', None, ""),
  (0, "pen", '<div class="pen big2">P ⇒ Q</div>', "P implies Q", ""),
  (1, "up",  '<div class="sm">Assume P. Use definitions. Reach Q.</div>', "you assume P", ""),
  (2, "pen", '<div class="wl s">' + num(1) + '<span class="pen">Odd: 2a + 1 and 2b + 1, a, b ∈ ℤ</span></div>', "Start with the definitions", ""),
  (3, "pen", '<div class="wl s">' + num(2) + '<span class="pen">(2a + 1) + (2b + 1) = 2a + 2b + 2</span></div>', "Add them", ""),
  (4, "pen", '<div class="wl s">' + num(3) + '<span class="pen">= 2(a + b + 1), and a + b + 1 ∈ ℤ</span></div>', "Take out the two", ""),
  (5, "up",  '<div class="res s">' + TICK + '<span class="sm">∴ the sum of two odd numbers is even ∎</span></div>', "Finish with", ""),]))
SCENES.append(dict(padtop=20, beats=[
    "Every if-then statement has two relatives. Take this one, which is true. If n is a multiple of four, then n is even.",
    "The converse swaps the two parts. If n is even, then n is a multiple of four. That's false. Six is even, but it's not a multiple of four.",
    "The contrapositive swaps them and negates both. If n is not even, then n is not a multiple of four. That's true.",
    "The key fact: a statement and its contrapositive are always both true or both false. So proving one proves the other."],
  label="Converse and contrapositive", layout="cards", els=[
  (0, "up",  '<div class="mid">One statement, two relatives</div>', None, ""),
  (0, "card", '<div class="card"><div class="eq">P ⇒ Q</div><div class="pen sm2">statement</div><div class="sm">4 | n ⇒ n even</div><div class="pen sm2">true</div></div>', None, ""),
  (1, "card", '<div class="card"><div class="eq mr">Q ⇒ P</div><div class="pen sm2">converse</div><div class="sm">n even ⇒ 4 | n</div><div class="pen sm2 mr">false: n = 6</div></div>', None, ""),
  (2, "card", '<div class="card"><div class="eq pn">¬Q ⇒ ¬P</div><div class="pen sm2">contrapositive</div><div class="sm">n odd ⇒ 4 ∤ n</div><div class="pen sm2">true</div></div>', None, ""),
  (3, "up",  '<div class="sm">' + hl('P ⇒ Q and ¬Q ⇒ ¬P are always both true or both false.') + '&nbsp; (¬ means “not”, 4 | n means “4 divides n”)</div>', "always both true", ""),]))
SCENES.append(dict(padtop=90, beats=[
    "To prove a statement for every number, you need a general argument. To disprove it, you only need one counterexample.",
    "Here's a famous one. The claim: n squared plus n plus forty one is prime for every positive integer n.",
    "n equals one, two, three give forty three, forty seven, fifty three. All prime. In fact, it works all the way up to thirty nine.",
    "But try n equals forty. Forty squared plus forty plus forty one is sixteen hundred, plus forty, plus forty one. That's sixteen eighty one.",
    "And sixteen eighty one is forty one squared. It's not prime. One counterexample, and the claim is false."],
  label="Counterexamples", els=[
  (0, "up",  '<div class="mono">Disproof by counterexample</div>', None, ""),
  (0, "up",  '<div class="sm">One counterexample disproves a “for all” claim.</div>', "you only need one counterexample", ""),
  (1, "pen", '<div class="pen big2">n² + n + 41 is prime?</div>', "The claim", ""),
  (2, "pen", '<div class="wl s">' + num(1) + '<span class="pen">n = 1, 2, 3 → 43, 47, 53 · prime</span></div>', "n equals one, two, three", ""),
  (3, "pen", '<div class="wl s">' + num(2) + '<span class="pen">n = 40: 1600 + 40 + 41 = 1681</span></div>', "But try", ""),
  (4, "pen", '<div class="wl s">' + num(3) + '<span class="pen">1681 = 41² → ' + hl('not prime') + '</span></div>', "forty one squared", ""),
  (4, "up",  '<div class="res s">' + CROSS + '<span class="sm mr">The claim is false</span></div>', "the claim is false", ""),]))
SCENES.append(dict(padtop=90, beats=[
    "Now back to the opening question. If n squared is even, then n is even. Directly, it's awkward. So prove the contrapositive instead.",
    "The contrapositive: if n is odd, then n squared is odd.",
    "Assume n is odd. So n equals two k plus one, for some integer k.",
    "Square it. Two k plus one, all squared, is four k squared plus four k plus one.",
    "Take out a two. That's two, times two k squared plus two k, plus one. Two times an integer, plus one, so n squared is odd.",
    "We've proved the contrapositive, so the original statement is true. If n squared is even, then n is even."],
  label="Back to the hook", els=[
  (0, "up",  '<div class="mono">Back to the opening question</div>', None, ""),
  (0, "pen", '<div class="pen big2">n² even ⇒ n even</div>', "If n squared is even", ""),
  (1, "pen", '<div class="wl s">' + num(1) + '<span class="pen">Contrapositive: n odd ⇒ n² odd</span></div>', "if n is odd, then", ""),
  (2, "pen", '<div class="wl s">' + num(2) + '<span class="pen">n = 2k + 1, k ∈ ℤ</span></div>', "Assume n is odd", ""),
  (3, "pen", '<div class="wl s">' + num(3) + '<span class="pen">n² = 4k² + 4k + 1</span></div>', "Square it", ""),
  (4, "pen", '<div class="wl s">' + num(4) + '<span class="pen">= 2(2k² + 2k) + 1, and 2k² + 2k ∈ ℤ</span></div>', "Take out a two", ""),
  (5, "up",  '<div class="res s">' + TICK + '<span class="sm">∴ if n² is even, then n is even ∎</span></div>', "We've proved", ""),]))
SCENES.append(dict(padtop=70, beats=[
    "Next, proof by contradiction. Assume the opposite, and show it leads to something impossible.",
    "Prove that root two is irrational. Assume the opposite. Then root two equals a over b, where a and b are integers with no common factor other than one, and b isn't zero.",
    "Square both sides. Two equals a squared over b squared, so a squared equals two b squared. That means a squared is even, and by what we just proved, a is even.",
    "So write a as two c. Then four c squared equals two b squared, so b squared equals two c squared. That makes b squared even, so b is even too.",
    "But then a and b share a factor of two. That contradicts a over b being in simplest form. So the assumption was false, and root two is irrational."],
  label="Proof by contradiction", els=[
  (0, "up",  '<div class="mono">Proof by contradiction · assume the opposite</div>', None, ""),
  (1, "pen", '<div class="wl s">' + num(1) + '<span class="pen">Assume √2 = a/b</span></div>', "root two equals a over b", ""),
  (1, "up",  '<div class="wl s"><span class="num ghost"></span><span class="mono">a, b integers · b ≠ 0 · HCF(a, b) = 1</span></div>', "no common factor", ""),
  (2, "pen", '<div class="wl s">' + num(2) + '<span class="pen">2 = a²/b² ⇒ a² = 2b² ⇒ a even</span></div>', "Square both sides", ""),
  (3, "pen", '<div class="wl s">' + num(3) + '<span class="pen">a = 2c ⇒ 4c² = 2b² ⇒ b² = 2c² ⇒ b even</span></div>', "write a as two c", ""),
  (4, "pen", '<div class="wl s">' + num(4) + '<span class="pen">a, b both even: contradicts HCF = 1</span></div>', "share a factor of two", ""),
  (4, "stamp", '<div class="answer">' + hl('√2 is irrational ∎') + '</div>', "root two is irrational", ""),]))
SCENES.append(dict(padtop=50, beats=[
    "One more, and it's over two thousand years old. Prove there are infinitely many primes.",
    "Assume the opposite: there are only finitely many primes. List them all. p one, p two, up to p n.",
    "Now build a new number. Multiply all of them together, and add one. Call it N.",
    "Divide N by any prime on the list, and the remainder is one. So none of the primes on our list divide N.",
    "But every whole number bigger than one is either prime, or has a prime factor. Either way, N gives us a prime that isn't on the list. So the list wasn't complete.",
    "Careful. N doesn't have to be prime itself. Using the primes up to thirteen, N is thirty thousand and thirty one, which is fifty nine times five hundred and nine.",
    "That's a contradiction, so there are infinitely many primes."],
  label="Infinitely many primes", els=[
  (0, "up",  '<div class="mono">Contradiction · infinitely many primes</div>', None, ""),
  (1, "pen", '<div class="wl s">' + num(1) + '<span class="pen">Assume the only primes are p₁, p₂, …, pₙ</span></div>', "List them all", ""),
  (2, "pen", '<div class="wl s">' + num(2) + '<span class="pen">N = p₁p₂…pₙ + 1</span></div>', "Multiply all of them", ""),
  (3, "pen", '<div class="wl s">' + num(3) + '<span class="pen">N ÷ any pᵢ leaves remainder 1</span></div>', "the remainder is one", ""),
  (4, "pen", '<div class="wl s">' + num(4) + '<span class="pen">So N has a prime factor not on the list</span></div>', "Either way", ""),
  (5, "up",  '<div class="res s"><span class="sm">Careful: N need not be prime: 2·3·5·7·11·13 + 1 = 30031 = 59 × 509</span></div>', "doesn't have to be prime", ""),
  (6, "stamp", '<div class="answer">' + hl('Infinitely many primes ∎') + '</div>', "so there are infinitely many", ""),]))
SCENES.append(dict(padtop=120, beats=[
    "Now, the mistakes that cost marks.",
    "Mistake one. Proving with examples. Showing a statement works for n equals one, two and three is not a proof. Remember, n squared plus n plus forty one worked thirty nine times, then failed.",
    "To prove something for every n, use a general n. For any odd n, write n equals two k plus one. That covers every odd number at once.",
    "Mistake two. Proving the converse. For if P then Q, proving if Q then P tells you nothing about the original.",
    "The contrapositive is not Q implies not P. Swap and negate. That's the only one that's equivalent."],
  label="Mistakes that cost marks", layout="mistakes", els=[
  (0, "up",  '<div class="mid mr">Mistakes that cost marks</div>', None, ""),
  (1, "up",  '<div class="mono gap">Mistake 1 · proof by examples</div>', None, ""),
  (1, "pen", '<div class="mrow"><div class="wrong">' + CROSS + '<span class="pen">' + strike('True for n = 1, 2, 3 ⇒ always true') + '</span></div></div>', "Showing a statement", ""),
  (2, "pen", '<div class="mrow"><div class="right">' + TICK + '<span class="pen">General n: any odd n = 2k + 1</span></div></div>', "use a general n", ""),
  (3, "up",  '<div class="mono gap">Mistake 2 · converse vs contrapositive</div>', None, ""),
  (3, "pen", '<div class="mrow"><div class="wrong">' + CROSS + '<span class="pen">' + strike('To prove P ⇒ Q, prove Q ⇒ P') + '</span></div></div>', "proving if Q then P", ""),
  (4, "pen", '<div class="mrow"><div class="right">' + TICK + '<span class="pen">To prove P ⇒ Q, prove ¬Q ⇒ ¬P</span></div></div>', "Swap and negate", ""),]))
SCENES.append(dict(padtop=0, beats=[
    "Here's an exam style question to finish. Prove that for any integer n, if three n plus two is odd, then n is odd. Choose your method carefully.",
    "Pause the video and have a go first.",
    "Welcome back. Starting from three n plus two being odd is awkward, so use the contrapositive.",
    "The contrapositive: if n is even, then three n plus two is even.",
    "Assume n is even. So n equals two k, for some integer k.",
    "Then three n plus two is six k plus two, or two, times three k plus one.",
    "Three k plus one is an integer, so three n plus two is even. That proves the contrapositive, so the original statement is true."],
  label="Exam-style question", pause=1, els=[
  (0, "up",  '<div class="qbox"><span class="tag small">Exam-style</span><span class="qtext">Prove that for any integer n, if 3n + 2 is odd, then n is odd.</span></div>', None, ""),
  (2, "up",  '<div class="wl s"><span class="num ghost"></span><span class="mono">method: contrapositive</span></div>', "use the contrapositive", ""),
  (3, "pen", '<div class="wl s">' + num(1) + '<span class="pen">Contrapositive: n even ⇒ 3n + 2 even</span></div>', "if n is even, then", ""),
  (4, "pen", '<div class="wl s">' + num(2) + '<span class="pen">n = 2k, k ∈ ℤ</span></div>', "Assume n is even", ""),
  (5, "pen", '<div class="wl s">' + num(3) + '<span class="pen">3n + 2 = 6k + 2 = 2(3k + 1)</span></div>', "six k plus two", ""),
  (6, "pen", '<div class="wl s">' + num(4) + '<span class="pen">3k + 1 ∈ ℤ, so 3n + 2 is even</span></div>', "Three k plus one", ""),
  (6, "up",  '<div class="res s">' + TICK + '<span class="sm">∴ if 3n + 2 is odd, then n is odd ∎</span></div>', "That proves", ""),]))
SCENES.append(dict(padtop=150, beats=[
    "So, four techniques for proof and disproof. Direct proof: assume P, reach Q. Contrapositive: prove not Q implies not P. Contradiction: assume the opposite, find the impossible. And counterexample: one case that breaks a claim.",
    "Next in the playlist is proof by induction, for proving a statement is true for every positive integer.",
    "And if you want more practice questions like these, the Show Your Working study guide for your course is linked below. See you in the next one."],
  label="Summary", layout="center", els=[
  (0, "up",  '<div class="mono">Proof and disproof</div>', None, ""),
  (0, "up",  '<div class="sm"><b>Direct</b> · assume P, reach Q</div>', "Direct proof", ""),
  (0, "up",  '<div class="sm"><b>Contrapositive</b> · prove ¬Q ⇒ ¬P</div>', "Contrapositive:", ""),
  (0, "up",  '<div class="sm"><b>Contradiction</b> · assume the opposite, find the impossible</div>', "Contradiction:", ""),
  (0, "up",  '<div class="sm"><b>Counterexample</b> · one case breaks a “for all” claim</div>', "counterexample:", ""),
  (1, "stamp", '<div class="tag gap">Next up: Proof by induction →</div>', None, ""),]))

# --- packaging -------------------------------------------------------------
YT = dict(
    title="Proof Techniques: √2 Irrational and Infinitely Many Primes",
    hook="How to write a proof: direct proof, proof by contrapositive, proof by contradiction and disproof by counterexample. Includes the converse vs the contrapositive, and the classic proofs that √2 is irrational and that there are infinitely many primes.",
    chapters=["The exam question", "Direct proof", "Converse and contrapositive",
              "Disproof by counterexample", "Proof by contrapositive: n² even ⇒ n even", "Proof by contradiction: √2 is irrational",
              "Infinitely many primes", "Common mistakes that cost marks", "Exam-style proof", "Summary"],
    covered=["How to set out a direct proof using definitions (odd = 2k + 1)",
             "The converse and the contrapositive, and why the contrapositive is equivalent",
             "Disproof by counterexample (n² + n + 41)",
             "Proof by contradiction: √2 is irrational, and there are infinitely many primes",
             "The proof-by-example and converse mistakes that lose marks"],
    assumes="odd and even numbers, and basic algebra",
    problems=[(1, "Prove that the sum of two odd numbers is even."), (3, "Disprove: n² + n + 41 is prime for every positive integer n."),
              (4, "Prove that if n² is even, then n is even."), (5, "Prove that √2 is irrational."),
              (6, "Prove that there are infinitely many primes."), (8, "Prove that if 3n + 2 is odd, then n is odd.")],
    tags=["proof techniques", "proof by contradiction", "proof by contrapositive", "contrapositive", "converse and contrapositive",
          "root 2 is irrational proof", "infinitely many primes proof", "counterexample", "specialist maths proof", "extension 2 proof"],
    hashtags=["maths", "proof", "specialistmaths"],
)
THUMB = dict(title_a="PROOF", title_b="TECHNIQUES", pen="n² even ⇒ n even",
             head="FLIP<br><span class=\"hlwrap\">IT.<b></b></span>",
             stamp_big="QED", stamp_small="¬Q ⇒ ¬P")
SHORTS = [dict(title="Prove n² even means n even, the easy way", scenes=[0, 4],
               caption_hook="Stuck on this proof? Flip it.")]
