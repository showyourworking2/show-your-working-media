"""First-order linear recurrence relations (SEQ05)."""
from lib import TICK, CROSS, hl, strike, num

ID = "SEQ05"
TITLE = "Recurrence relations"
FOOTER = "Sequences"

def L(n, t, c="wl"): return '<div class="%s">' % c + num(n) + '<span class="pen">' + t + '</span></div>'
def M(t): return '<div class="mono">' + t + '</div>'

SCENES = []
SCENES.append(dict(padtop=140, beats=[
    "A pond has two hundred fish. Every year it loses twenty percent of them, and then one hundred new fish are added.",
    "A hundred fish every single year. Surely the population grows forever?",
    "It doesn't. It gets closer and closer to a ceiling. Let's find that number."],
  label="The hook", layout="center", els=[
  (0, "pen", '<div class="pen">200 fish: lose 20%, then add 100</div>', None, ""),
  (1, "up",  '<div class="mid">Grows forever?</div>', None, ""),
  (2, "stamp", '<div class="tag">No. It levels off.</div>', "doesn't", ""),]))
SCENES.append(dict(padtop=90, beats=[
    "A recurrence relation is a rule that builds each term from the one before it.",
    "It needs two things. A starting value, and the rule.",
    "A first order linear rule looks like this. The next term is r times the current term, plus d.",
    "When r is one you get an arithmetic sequence. When d is zero you get a geometric sequence."],
  label="What is a recurrence relation?", layout="center", els=[
  (0, "up",  '<div class="mid">Build from the last term</div>', None, ""),
  (1, "up",  '<div class="sm">starting value + rule</div>', "two things", ""),
  (2, "pen", '<div class="pen huge">uₙ₊₁ = r uₙ + d</div>', "looks like this", ""),
  (3, "pen", '<div class="pen">r = 1: arithmetic</div>', "arithmetic", ""),
  (3, "pen", '<div class="pen">d = 0: geometric</div>', "geometric", ""),]))
SCENES.append(dict(padtop=80, beats=[
    "For the pond, losing twenty percent means keeping eighty percent, so r is zero point eight.",
    "Then we add one hundred, so d is one hundred, and the starting value is two hundred.",
    "Year one is zero point eight times two hundred, plus one hundred. That's two hundred and sixty.",
    "Feed that back in. Year two is three hundred and eight.",
    "Year three is three hundred and forty six point four. The increases are getting smaller."],
  label="Example 1: generate terms", els=[
  (0, "up",  M('Fish pond'), None, ""),
  (0, "pen", '<div class="pen">uₙ₊₁ = 0.8 uₙ + 100, u₀ = 200</div>', "keeping eighty", ""),
  (2, "pen", L(1, 'u₁ = 0.8 × 200 + 100 = 260'), "Year one", ""),
  (3, "pen", L(2, 'u₂ = 0.8 × 260 + 100 = 308'), "Year two", ""),
  (4, "pen", L(3, 'u₃ = 346.4'), "Year three", ""),]))
SCENES.append(dict(padtop=90, beats=[
    "So where does it level off? At the steady state, the value stops changing.",
    "That means next year's number equals this year's number. Call both of them u.",
    "So u equals zero point eight u, plus one hundred.",
    "Subtract zero point eight u from both sides. Zero point two u is one hundred, so u is five hundred.",
    "That's the ceiling. At five hundred, the pond loses one hundred fish and gains one hundred back."],
  label="Back to the hook", layout="center", els=[
  (0, "up",  '<div class="mid">Steady state</div>', None, ""),
  (1, "pen", '<div class="pen">uₙ₊₁ = uₙ = u</div>', "equals this year", ""),
  (2, "pen", '<div class="pen huge">u = 0.8u + 100</div>', "zero point eight u", ""),
  (3, "pen", '<div class="pen huge">0.2u = 100, u = 500</div>', "Subtract", ""),
  (4, "stamp", '<div class="answer">' + hl('levels off at 500 fish') + '</div>', "ceiling", ""),]))
SCENES.append(dict(padtop=90, beats=[
    "Not every rule settles down.",
    "Try the next term is twice the current term plus one, starting at ten.",
    "You get twenty one, then forty three, then eighty seven. It runs away, because r is bigger than one.",
    "A steady value only attracts the sequence when r is between negative one and one."],
  label="Long-term behaviour", layout="center", els=[
  (0, "up",  '<div class="mid">Does it settle?</div>', None, ""),
  (1, "pen", '<div class="pen huge">uₙ₊₁ = 2uₙ + 1, u₀ = 10</div>', "twice the current", ""),
  (2, "pen", '<div class="pen">10, 21, 43, 87, …</div>', "twenty one", ""),
  (3, "up",  '<div class="big gap">' + hl('settles if −1 &lt; r &lt; 1') + '</div>', "negative one and one", ""),]))
SCENES.append(dict(padtop=80, beats=[
    "Recurrence relations also handle savings. Start an account with one thousand dollars.",
    "Each month it earns one percent interest, and then you deposit two hundred dollars.",
    "So next month's balance is one point zero one times this month's, plus two hundred.",
    "After one month you have one thousand two hundred and ten dollars.",
    "After two months you have one thousand four hundred and twenty two dollars ten.",
    "Here r is bigger than one, so this time there's no ceiling. The balance keeps growing."],
  label="Example 2: savings", els=[
  (0, "up",  M('Savings account'), None, ""),
  (2, "pen", '<div class="pen">Vₙ₊₁ = 1.01 Vₙ + 200, V₀ = 1000</div>', "next month", ""),
  (3, "pen", L(1, 'V₁ = $1210'), "one month", ""),
  (4, "pen", L(2, 'V₂ = $1422.10'), "two months", ""),
  (5, "stamp", '<div class="answer">' + hl('no ceiling: r &gt; 1') + '</div>', "no ceiling", ""),]))
SCENES.append(dict(padtop=120, beats=[
    "Now the mistakes that cost marks.",
    "Mistake one. Using zero point two for a twenty percent loss.",
    "Zero point two is what's lost. You multiply by what's left, which is zero point eight.",
    "Mistake two. Adding before multiplying.",
    "The pond loses fish first, then gains them. So multiply by zero point eight, then add one hundred."],
  label="Mistakes that cost marks", layout="mistakes", els=[
  (0, "up",  '<div class="mid mr">Mistakes that cost marks</div>', None, ""),
  (1, "up",  '<div class="mono gap">Mistake 1 · percentages</div>', None, ""),
  (1, "pen", '<div class="mrow"><div class="wrong">' + CROSS + '<span class="pen">' + strike('r = 0.2') + '</span></div></div>', "zero point two for", ""),
  (2, "pen", '<div class="mrow"><div class="right">' + TICK + '<span class="pen">r = 0.8</span></div></div>', "what's left", ""),
  (3, "up",  '<div class="mono gap">Mistake 2 · order</div>', None, ""),
  (3, "pen", '<div class="mrow"><div class="wrong">' + CROSS + '<span class="pen">' + strike('0.8(u + 100)') + '</span></div></div>', "before multiplying", ""),
  (4, "pen", '<div class="mrow"><div class="right">' + TICK + '<span class="pen">0.8u + 100</span></div></div>', "then add", ""),]))
SCENES.append(dict(padtop=40, beats=[
    "Here's an exam style question. A patient takes a fifty milligram dose each day, and the body removes forty percent of the medicine between doses.",
    "Just after the first dose there are fifty milligrams. Write the rule, find the amount after the third dose, and find the long term amount just after a dose.",
    "Pause the video and have a go first.",
    "Welcome back. Sixty percent stays, so the next amount is zero point six times the current amount, plus fifty.",
    "After the second dose it's eighty milligrams, and after the third it's ninety eight.",
    "For the long term, solve a equals zero point six a plus fifty. So a is one hundred and twenty five milligrams."],
  label="Exam-style question", pause=2, els=[
  (0, "up",  '<div class="qbox"><span class="tag small">Exam-style</span><span class="qtext">50 mg daily; 40% removed between doses. Aₙ = amount just after dose n, A₁ = 50. Find the rule, A₃ and the long-term amount.</span></div>', None, ""),
  (3, "pen", L(1, 'Aₙ₊₁ = 0.6 Aₙ + 50', "wl s"), "Sixty percent", ""),
  (4, "pen", L(2, 'A₂ = 80, A₃ = 98', "wl s"), "second dose", ""),
  (5, "pen", L(3, 'A = 0.6A + 50', "wl s"), "long term", ""),
  (5, "pen", L(4, hl('A = 125 mg'), "wl s"), "one hundred and twenty five", ""),]))
SCENES.append(dict(padtop=170, beats=[
    "So, write the starting value and the rule, step through the terms, and set the next term equal to the current one to find the steady state.",
    "Next up, we use these rules for interest and depreciation.",
    "And if you want more practice questions like these, the Show Your Working study guide for your course is linked below. See you in the next one."],
  label="Summary", layout="center", els=[
  (0, "up",  '<div class="srow"><span class="eq">1</span><span class="sm">start value + rule</span></div>', "starting value", ""),
  (0, "up",  '<div class="srow"><span class="eq pn">2</span><span class="sm">step through terms</span></div>', "step through", ""),
  (0, "up",  '<div class="srow"><span class="eq mr">3</span><span class="sm">steady state: u = ru + d</span></div>', "steady state", ""),
  (1, "stamp", '<div class="tag gap">Next up: Interest →</div>', None, ""),]))

YT = dict(
    title="Recurrence Relations: Where Does the Pond Level Off?",
    hook="How first-order linear recurrence relations work: generating terms, finding the steady state and modelling real situations.",
    chapters=["Grows forever?", "What is a recurrence relation?", "Generate terms", "Back to the hook: steady state",
              "Long-term behaviour", "A savings account", "Common mistakes that cost marks", "Exam-style question", "Summary"],
    covered=["Writing a first-order linear recurrence relation", "Generating terms", "Finding the steady state",
             "Long-term behaviour", "Modelling with percentages"],
    assumes="percentages and basic algebra",
    problems=[(2, "Find u1, u2, u3 for u(n+1) = 0.8u(n) + 100 with u0 = 200."), (7, "Model a daily 50 mg dose with 40% removed between doses.")],
    tags=["recurrence relations", "first order linear recurrence", "steady state", "sequences", "difference equations",
          "long term behaviour", "modelling with sequences", "general maths"],
    hashtags=["maths", "sequences", "recurrence"],
)
THUMB = dict(title_a="NEXT ", title_b="TERM", pen="uₙ₊₁ = 0.8uₙ + 100",
             head="GROWS <span class=\"hlwrap\">FOREVER?<b></b></span>", stamp_big="500", stamp_small="ceiling")
SHORTS = [dict(title="Add 100 fish a year. Why does it stop growing?", scenes=[0, 3], caption_hook="It hits a ceiling.")]
