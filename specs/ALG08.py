"""Piecewise and step graphs (ALG08)."""
from lib import TICK, CROSS, hl, strike, num, plot

ID = "ALG08"
TITLE = "Piecewise and step graphs"
FOOTER = "Algebra"

def L(n, t, c="wl"): return '<div class="%s">' % c + num(n) + '<span class="pen">' + t + '</span></div>'

TAXI = plot("taxi", 1000, 500, (0, 10), (0, 24), lines=[(lambda d: 4+2*d, "blue", 0, 5), (lambda d: 14+1.5*(d-5), "maroon", 5, 10)],
            points=[(5, 14)], xt=(0, 1, 3, 5, 7, 9), yt=(0, 4, 14, 20), xlab="km", ylab="dollars",
            tags=[(5.2, 12, "(5, 14)", "start"), (9, 22, "1.5 per km", "end")])

def _steps():
    g = plot("park", 1000, 500, (0, 3.4), (0, 14), lines=[(lambda t: 5, "blue", 0, 1), (lambda t: 9, "blue", 1, 2), (lambda t: 12, "blue", 2, 3)],
             xt=(0, 1, 2, 3), yt=(0, 5, 9, 12), xlab="hours", ylab="dollars")
    X = lambda x: 104 + x/3.4*(1000-104-34)
    Y = lambda y: 500-92 - y/14*(500-92-30)
    c = "".join(f'<circle cx="{X(x):.1f}" cy="{Y(y):.1f}" r="11" class="pt pop"/>' for x, y in ((1, 5), (2, 9), (3, 12)))
    c += "".join(f'<circle cx="{X(x):.1f}" cy="{Y(y):.1f}" r="11" fill="#FAF8F1" stroke="#141414" stroke-width="4" class="pop"/>' for x, y in ((0, 5), (1, 9), (2, 12)))
    return g.replace("</svg>", c + "</svg>")

SCENES = []
SCENES.append(dict(padtop=140, beats=[
    "A taxi charges four dollars to start, then two dollars a kilometre for the first five kilometres.",
    "So a nine kilometre ride is four plus two times nine, which is twenty two dollars?",
    "No. After five kilometres the rate drops to a dollar fifty, so the real fare is twenty dollars."],
  label="The hook", layout="center", els=[
  (0, "pen", '<div class="pen">$4 flagfall, $2 per km up to 5 km</div>', None, ""),
  (1, "up",  '<div class="mid">9 km = $22?</div>', None, ""),
  (2, "stamp", '<div class="tag">No. $20.</div>', "real fare", ""),]))
SCENES.append(dict(padtop=90, beats=[
    "A piecewise, or hybrid, function uses different rules on different intervals.",
    "For up to five kilometres, the fare is four plus two d.",
    "At five kilometres that's fourteen dollars.",
    "Past five kilometres, start from fourteen and add a dollar fifty for each extra kilometre, so fourteen plus one point five lots of d minus five."],
  label="Piecewise rules", layout="center", els=[
  (0, "up",  '<div class="mid">A different rule for each interval</div>', None, ""),
  (1, "pen", '<div class="pen huge">C = 4 + 2d,  0 ≤ d ≤ 5</div>', "up to five", ""),
  (2, "pen", '<div class="pen">C(5) = 14</div>', "fourteen dollars", ""),
  (3, "pen", '<div class="pen huge">C = 14 + 1.5(d − 5),  d > 5</div>', "Past five", ""),]))
SCENES.append(dict(padtop=100, beats=[
    "Back to the nine kilometre ride. Nine is more than five, so use the second rule.",
    "Only four of those kilometres are past the first five.",
    "Fourteen plus one point five times four is twenty.",
    "Always check which interval your value sits in before you substitute."],
  label="Back to the hook", layout="center", els=[
  (0, "up",  '<div class="mid">d = 9: use rule two</div>', None, ""),
  (1, "pen", '<div class="pen huge">9 − 5 = 4 extra km</div>', "Only four", ""),
  (2, "pen", '<div class="pen huge">14 + 1.5 × 4 = 20</div>', "is twenty", ""),
  (3, "stamp", '<div class="answer">' + hl('$20') + '</div>', "which interval", ""),]))
SCENES.append(dict(padtop=30, beats=[
    "To sketch it, draw each rule only over its own interval.",
    "The first piece goes from zero, four to five, fourteen.",
    "The second piece starts at the same point and is less steep, because the rate is lower.",
    "The pieces meet at five, fourteen, so there's no jump in the price."],
  label="Sketching it", layout="center", els=[
  (0, "up",  TAXI, None, ""),
  (2, "pen", '<div class="pen">smaller rate = gentler slope</div>', "less steep", ""),
  (3, "pen", '<div class="pen">pieces meet at (5, 14)</div>', "pieces meet", ""),]))
SCENES.append(dict(padtop=30, beats=[
    "A step graph is made of flat pieces. Think of a car park.",
    "Up to one hour costs five dollars. Over one and up to two hours costs nine. Over two and up to three costs twelve.",
    "A closed circle means the point is included, and an open circle means it isn't.",
    "So at exactly two hours you pay nine dollars, but one minute more costs twelve."],
  label="Step graphs", layout="center", els=[
  (0, "up",  _steps(), None, ""),
  (2, "pen", '<div class="pen">● included   ○ not included</div>', "closed circle", ""),
  (3, "pen", '<div class="pen">2 h: $9.  2 h 1 min: $12</div>', "exactly two", ""),]))
SCENES.append(dict(padtop=100, beats=[
    "Here's one more. A phone plan costs thirty dollars and includes ten gigabytes.",
    "Each extra gigabyte costs five dollars.",
    "So the rule is thirty up to ten gigabytes, then thirty plus five lots of g minus ten.",
    "For thirteen gigabytes, that's thirty plus fifteen, which is forty five dollars."],
  label="Phone plan", layout="center", els=[
  (0, "up",  '<div class="mid">$30 includes 10 GB</div>', None, ""),
  (2, "pen", '<div class="pen huge">C = 30,  0 ≤ g ≤ 10</div>', "thirty up to", ""),
  (2, "pen", '<div class="pen huge">C = 30 + 5(g − 10),  g > 10</div>', "five lots", ""),
  (3, "pen", '<div class="pen huge">' + hl('g = 13: $45') + '</div>', "thirteen gigabytes", ""),]))
SCENES.append(dict(padtop=120, beats=[
    "Now the mistakes that cost marks.",
    "Mistake one. Charging the new rate on the whole distance.",
    "The new rate only applies to the part past the break.",
    "Mistake two. Reading the open circle on a step graph.",
    "At a jump, take the value with the closed circle."],
  label="Mistakes that cost marks", layout="mistakes", els=[
  (0, "up",  '<div class="mid mr">Mistakes that cost marks</div>', None, ""),
  (1, "up",  '<div class="mono gap">Mistake 1 · rate</div>', None, ""),
  (1, "pen", '<div class="mrow"><div class="wrong">' + CROSS + '<span class="pen">' + strike('14 + 1.5 × 9') + '</span></div></div>', "new rate", ""),
  (2, "pen", '<div class="mrow"><div class="right">' + TICK + '<span class="pen">14 + 1.5 × (9 − 5)</span></div></div>', "past the break", ""),
  (3, "up",  '<div class="mono gap">Mistake 2 · circles</div>', None, ""),
  (3, "pen", '<div class="mrow"><div class="wrong">' + CROSS + '<span class="pen">' + strike('2 h costs $12') + '</span></div></div>', "open circle", ""),
  (4, "pen", '<div class="mrow"><div class="right">' + TICK + '<span class="pen">2 h costs $9</span></div></div>', "closed circle", ""),]))
SCENES.append(dict(padtop=40, beats=[
    "Here's an exam style question. A courier charges twelve dollars for a parcel up to two kilograms.",
    "Heavier parcels cost an extra three dollars for each kilogram over two. Find the cost of a five kilogram parcel, and the weight that costs twenty seven dollars.",
    "Pause the video and have a go first.",
    "Welcome back. Five kilograms is three over, so it costs twelve plus nine, which is twenty one dollars.",
    "For twenty seven dollars, the extra is fifteen dollars.",
    "Fifteen divided by three is five extra kilograms, so the parcel weighs seven kilograms."],
  label="Exam-style question", pause=2, els=[
  (0, "up",  '<div class="qbox"><span class="tag small">Exam-style</span><span class="qtext">$12 up to 2 kg, then $3 per extra kg. Find the cost for 5 kg, and the weight that costs $27.</span></div>', None, ""),
  (3, "pen", L(1, 'C(5) = 12 + 3 × 3 = $21', "wl s"), "three over", ""),
  (4, "pen", L(2, '27 − 12 = 15', "wl s"), "extra is fifteen", ""),
  (5, "pen", L(3, '15 ÷ 3 = 5 extra kg', "wl s"), "divided by three", ""),
  (5, "pen", L(4, hl('w = 7 kg'), "wl s"), "weighs seven", ""),]))
SCENES.append(dict(padtop=170, beats=[
    "So, pick the right interval, charge each rate only on its own part, and check the circles at every jump.",
    "Next up in the playlist is matrix basics.",
    "And if you want more practice questions like these, the Show Your Working study guide for your course is linked below. See you in the next one."],
  label="Summary", layout="center", els=[
  (0, "up",  '<div class="srow"><span class="eq">1</span><span class="sm">pick the interval</span></div>', "right interval", ""),
  (0, "up",  '<div class="srow"><span class="eq pn">2</span><span class="sm">rate on its own part</span></div>', "each rate", ""),
  (0, "up",  '<div class="srow"><span class="eq mr">3</span><span class="sm">check the circles</span></div>', "check the circles", ""),
  (1, "stamp", '<div class="tag gap">Next up: Matrices →</div>', None, ""),]))

YT = dict(
    title="Piecewise and Step Graphs: Taxi Fares and Parking",
    hook="How to write, sketch and read piecewise linear and step graphs, including open and closed endpoints.",
    chapters=["9 km for $22?", "Piecewise rules", "Back to the hook", "Sketching a piecewise graph",
              "Step graphs and endpoints", "Phone plan example", "Common mistakes that cost marks", "Exam-style question", "Summary"],
    covered=["Piecewise linear rules", "Sketching each piece on its interval", "Step graphs", "Open and closed endpoints"],
    assumes="linear equations and straight-line graphs",
    problems=[(2, "Find the fare for a 9 km taxi ride."), (7, "Find a courier cost and the weight for a given price.")],
    tags=["piecewise graphs", "step graphs", "hybrid functions", "piecewise linear", "open and closed circles", "taxi fare maths",
          "linear modelling", "general maths"],
    hashtags=["maths", "algebra", "graphs"],
)
THUMB = dict(title_a="STEP ", title_b="GRAPHS", pen="$4 + $2 per km",
             head="9 KM = <span class=\"hlwrap\">$22?<b></b></span>", stamp_big="$20", stamp_small="not $22")
SHORTS = [dict(title="The taxi fare trap after 5 km", scenes=[0, 1, 2], caption_hook="The rate changes part way.")]
