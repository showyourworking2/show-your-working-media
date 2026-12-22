"""Ratios, rates and the unitary method (ALG13)."""
from lib import TICK, CROSS, hl, strike, num

ID = "ALG13"
TITLE = "Ratios and rates"
FOOTER = "Algebra"

def L(n, t, c="wl"): return '<div class="%s">' % c + num(n) + '<span class="pen">' + t + '</span></div>'
def M(t): return '<div class="mono">' + t + '</div>'

SCENES = []
SCENES.append(dict(padtop=140, beats=[
    "Split one hundred and twenty dollars between two people in the ratio three to five.",
    "So the first person gets three fifths of the money, which is seventy two dollars?",
    "That's the trap. There aren't five parts altogether, there are eight."],
  label="The hook", layout="center", els=[
  (0, "pen", '<div class="pen">split $120 in the ratio 3 : 5</div>', None, ""),
  (1, "up",  '<div class="mid">3/5 of $120 = $72?</div>', None, ""),
  (2, "stamp", '<div class="tag">No. There are 8 parts.</div>', "there are eight", ""),]))
SCENES.append(dict(padtop=90, beats=[
    "A ratio compares amounts of the same kind.",
    "Simplify it like a fraction, by dividing both sides by the same number. Eighteen to twenty four becomes three to four.",
    "The units must match first. Forty centimetres to two metres is forty to two hundred.",
    "That simplifies to one to five."],
  label="Simplifying ratios", layout="center", els=[
  (0, "up",  '<div class="mid">Compare like with like</div>', None, ""),
  (1, "pen", '<div class="pen huge">18 : 24 = 3 : 4</div>', "Eighteen", ""),
  (2, "pen", '<div class="pen huge">40 cm : 2 m = 40 : 200</div>', "Forty centimetres", ""),
  (3, "pen", '<div class="pen huge">= 1 : 5</div>', "one to five", ""),]))
SCENES.append(dict(padtop=100, beats=[
    "Back to the money. Three to five means three parts and five parts, eight parts in total.",
    "One hundred and twenty divided by eight is fifteen, so each part is fifteen dollars.",
    "Three parts is forty five dollars, and five parts is seventy five.",
    "Check that they add to one hundred and twenty. They do."],
  label="Back to the hook", layout="center", els=[
  (0, "up",  '<div class="mid">3 + 5 = 8 parts</div>', None, ""),
  (1, "pen", '<div class="pen huge">1 part = 120 ÷ 8 = $15</div>', "divided by eight", ""),
  (2, "pen", '<div class="pen huge">3 × 15 = $45, 5 × 15 = $75</div>', "Three parts is", ""),
  (3, "stamp", '<div class="answer">' + hl('$45 and $75') + '</div>', "They do", ""),]))
SCENES.append(dict(padtop=80, beats=[
    "The unitary method means find one first, then scale up.",
    "If five pens cost eight dollars fifty, one pen costs a dollar seventy.",
    "So eight pens cost thirteen dollars sixty.",
    "It also settles best buys. Seven hundred and fifty grams for six dollars is eighty cents per hundred grams.",
    "One point two kilograms for nine dollars is seventy five cents per hundred grams. So the bigger pack is better value."],
  label="The unitary method", layout="center", els=[
  (0, "up",  '<div class="mid">Find one, then scale</div>', None, ""),
  (1, "pen", '<div class="pen huge">5 pens $8.50 → 1 pen $1.70</div>', "five pens", ""),
  (2, "pen", '<div class="pen huge">8 pens = $13.60</div>', "eight pens", ""),
  (3, "pen", '<div class="pen">750 g, $6 → 80c per 100 g</div>', "Seven hundred", ""),
  (4, "pen", '<div class="pen">1.2 kg, $9 → ' + hl('75c per 100 g') + '</div>', "One point two", ""),]))
SCENES.append(dict(padtop=90, beats=[
    "A rate compares two different kinds of quantity, like kilometres and hours.",
    "To change ninety kilometres per hour into metres per second, change the units one at a time.",
    "Ninety kilometres is ninety thousand metres. One hour is three thousand six hundred seconds.",
    "Divide, and you get twenty five metres per second."],
  label="Rates and unit conversion", layout="center", els=[
  (0, "up",  '<div class="mid">Rates: km per hour</div>', None, ""),
  (1, "pen", '<div class="pen huge">90 km/h → m/s</div>', "into metres", ""),
  (2, "pen", '<div class="pen huge">90 000 m ÷ 3600 s</div>', "ninety thousand", ""),
  (3, "pen", '<div class="pen huge">' + hl('= 25 m/s') + '</div>', "Divide", ""),]))
SCENES.append(dict(padtop=90, beats=[
    "Ratios even count fish. This is called capture recapture.",
    "Catch forty fish, tag them, and let them go. Later, catch fifty, and eight of them have tags.",
    "Assume the tagged fraction in your sample matches the tagged fraction in the whole lake.",
    "So eight out of fifty equals forty out of N. That gives an estimate of about two hundred and fifty fish."],
  label="Capture–recapture", layout="center", els=[
  (0, "up",  '<div class="mid">Estimate a population</div>', None, ""),
  (1, "pen", '<div class="pen">tag 40; later 8 of 50 are tagged</div>', "Catch forty", ""),
  (3, "pen", '<div class="pen huge">8/50 = 40/N</div>', "eight out of fifty", ""),
  (3, "pen", '<div class="pen huge">' + hl('N ≈ 250') + '</div>', "two hundred and fifty", ""),]))
SCENES.append(dict(padtop=80, beats=[
    "Ratios also scale recipes and maps.",
    "A recipe for six people uses four hundred and fifty grams of flour. How much do you need for ten?",
    "One person needs seventy five grams, so ten people need seven hundred and fifty grams.",
    "On a map with a scale of one to fifty thousand, one centimetre stands for fifty thousand centimetres.",
    "That's half a kilometre. So four centimetres on the map is two kilometres on the ground."],
  label="Scaling up", layout="center", els=[
  (0, "up",  '<div class="mid">Recipes and maps</div>', None, ""),
  (1, "pen", '<div class="pen">6 people: 450 g flour</div>', "six people", ""),
  (2, "pen", '<div class="pen huge">1 → 75 g, 10 → 750 g</div>', "One person", ""),
  (3, "pen", '<div class="pen">scale 1 : 50 000</div>', "a scale of", ""),
  (4, "pen", '<div class="pen huge">' + hl('4 cm = 2 km') + '</div>', "half a kilometre", ""),]))
SCENES.append(dict(padtop=120, beats=[
    "Now the mistakes that cost marks.",
    "Mistake one. Using the ratio numbers as a fraction.",
    "Three to five means three eighths and five eighths, because you divide by the total number of parts.",
    "Mistake two. Simplifying before the units match.",
    "Convert to the same unit first, then simplify."],
  label="Mistakes that cost marks", layout="mistakes", els=[
  (0, "up",  '<div class="mid mr">Mistakes that cost marks</div>', None, ""),
  (1, "up",  '<div class="mono gap">Mistake 1 · parts</div>', None, ""),
  (1, "pen", '<div class="mrow"><div class="wrong">' + CROSS + '<span class="pen">' + strike('3 : 5 means 3/5') + '</span></div></div>', "as a fraction", ""),
  (2, "pen", '<div class="mrow"><div class="right">' + TICK + '<span class="pen">3/8 and 5/8</span></div></div>', "three eighths", ""),
  (3, "up",  '<div class="mono gap">Mistake 2 · units</div>', None, ""),
  (3, "pen", '<div class="mrow"><div class="wrong">' + CROSS + '<span class="pen">' + strike('40 cm : 2 m = 20 : 1') + '</span></div></div>', "units match", ""),
  (4, "pen", '<div class="mrow"><div class="right">' + TICK + '<span class="pen">40 : 200 = 1 : 5</span></div></div>', "same unit", ""),]))
SCENES.append(dict(padtop=40, beats=[
    "Here's an exam style question. Concrete is mixed from cement, sand and gravel in the ratio one to two to three.",
    "How much of each is in thirty kilograms of mix? And with eight kilograms of cement, how much concrete can you make?",
    "Pause the video and have a go first.",
    "Welcome back. There are six parts, so in thirty kilograms each part is five kilograms.",
    "That's five kilograms of cement, ten of sand and fifteen of gravel.",
    "For the second part, one part is eight kilograms. Six parts make forty eight kilograms of concrete."],
  label="Exam-style question", pause=2, els=[
  (0, "up",  '<div class="qbox"><span class="tag small">Exam-style</span><span class="qtext">Cement : sand : gravel = 1 : 2 : 3. (a) Amounts in 30 kg. (b) How much mix from 8 kg cement?</span></div>', None, ""),
  (3, "pen", L(1, '6 parts: 30 ÷ 6 = 5 kg', "wl s"), "six parts", ""),
  (4, "pen", L(2, '5 kg, 10 kg, 15 kg', "wl s"), "five kilograms of cement", ""),
  (5, "pen", L(3, '1 part = 8 kg', "wl s"), "second part", ""),
  (5, "pen", L(4, hl('6 × 8 = 48 kg'), "wl s"), "forty eight", ""),]))
SCENES.append(dict(padtop=170, beats=[
    "So, match the units, count the total number of parts, and find one before you scale up.",
    "Next up in the playlist is break even analysis, with cost, revenue and profit.",
    "And if you want more practice questions like these, the Show Your Working study guide for your course is linked below. See you in the next one."],
  label="Summary", layout="center", els=[
  (0, "up",  '<div class="srow"><span class="eq">1</span><span class="sm">match the units</span></div>', "match the units", ""),
  (0, "up",  '<div class="srow"><span class="eq pn">2</span><span class="sm">count total parts</span></div>', "total number", ""),
  (0, "up",  '<div class="srow"><span class="eq mr">3</span><span class="sm">find one, then scale</span></div>', "find one", ""),
  (1, "stamp", '<div class="tag gap">Next up: Break-even →</div>', None, ""),]))

YT = dict(
    title="Ratios and Rates: The 3 : 5 Trap",
    hook="How to simplify ratios, divide amounts in a ratio, use the unitary method, convert rates and estimate populations.",
    chapters=["The 3 : 5 trap", "Simplifying ratios", "Back to the hook: dividing in a ratio", "Unitary method and best buys",
              "Rates and unit conversion", "Capture–recapture", "Recipes and map scales", "Common mistakes that cost marks", "Exam-style question", "Summary"],
    covered=["Simplifying ratios with matching units", "Dividing a quantity in a ratio", "The unitary method and best buys",
             "Converting rates", "Capture–recapture estimates"],
    assumes="fractions",
    problems=[(2, "Split $120 in the ratio 3 : 5."), (8, "Mix concrete in the ratio 1 : 2 : 3.")],
    tags=["ratios", "rates", "unitary method", "dividing in a ratio", "best buys", "unit conversion",
          "capture recapture", "general maths"],
    hashtags=["maths", "ratios", "rates"],
)
THUMB = dict(title_a="RATIO ", title_b="TRAP", pen="$120 split 3 : 5",
             head="IS IT <span class=\"hlwrap\">$72?<b></b></span>", stamp_big="3:5", stamp_small="8 parts")
SHORTS = [dict(title="3 : 5 does not mean three fifths", scenes=[0, 1, 2], caption_hook="Count the parts first.")]
