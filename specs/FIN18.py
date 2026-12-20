"""Buying and running a car (FIN18)."""
from lib import graph, TICK, CROSS, hl, strike, frac, num, table

ID = "FIN18"
TITLE = "Buying and running a car"
FOOTER = "Financial maths"

SCENES = []
SCENES.append(dict(padtop=110, beats=[
    "A petrol car costs twenty four thousand dollars and uses nine point five litres per hundred kilometres. A hybrid costs twenty seven thousand, but uses only four point five.",
    "The hybrid costs three thousand dollars more. Is it worth it?",
    "By the end of this video you'll work out on-road costs, fuel consumption and yearly running costs, and you'll know how long the hybrid's fuel savings take to cover the extra cost."],
  label="The hook", layout="center", els=[
  (0, "up",  '<div class="mono">Exam favourite · which car?</div>', None, ""),
  (0, "pen", '<div class="pen huge">Petrol: $24 000 · 9.5 L/100 km</div>', "A petrol car", ""),
  (0, "pen", '<div class="pen huge">Hybrid: $27 000 · 4.5 L/100 km</div>', "A hybrid", ""),
  (1, "stamp", '<div class="tag">+$3000. Worth it?</div>', "Is it worth it", ""),
  (2, "up",  '<div class="mono gap">On-road costs · fuel · running costs</div>', "on-road costs", ""),]))

SCENES.append(dict(padtop=110, beats=[
    "The price on the windscreen isn't what a car really costs.",
    "To get it on the road, you also pay stamp duty, a government charge on the purchase, plus registration, and compulsory third party insurance, called CTP. CTP covers injuries to people in a crash.",
    "Most people also pay for comprehensive insurance, which covers damage to your own car and other people's property.",
    "Then there are running costs every year: fuel, servicing, tyres, rego and insurance again. Add them all up to compare cars properly."],
  label="What a car really costs", els=[
  (0, "up",  '<div class="mono">Buying vs running</div>', None, ""),
  (1, "pen", '<div class="wl">' + num(1) + '<span class="pen">On-road: stamp duty + rego + CTP</span></div>', "To get it on the road", ""),
  (2, "pen", '<div class="wl">' + num(2) + '<span class="pen">Comprehensive insurance (optional)</span></div>', "comprehensive insurance", ""),
  (3, "pen", '<div class="wl">' + num(3) + '<span class="pen">Running: fuel, servicing, tyres, rego, insurance</span></div>', "running costs", ""),
  (3, "up",  '<div class="res">' + hl('Real cost = price + on-road + running') + '</div>', "Add them all up", ""),]))

SCENES.append(dict(padtop=120, beats=[
    "Fuel consumption in Australia is measured in litres per hundred kilometres. Lower is better.",
    "To find how much fuel a trip uses, divide the distance by a hundred, then multiply by the rate.",
    "To find the rate from a trip, divide the litres by the kilometres, then multiply by a hundred.",
    "Then the fuel cost is just the litres, times the price per litre."],
  label="Fuel consumption", els=[
  (0, "up",  '<div class="mono">Fuel consumption · L/100 km</div>', None, ""),
  (1, "pen", '<div class="wl">' + num(1) + '<span class="pen">fuel used = ' + frac('distance', '100') + ' × rate</span></div>', "divide the distance", ""),
  (2, "pen", '<div class="wl">' + num(2) + '<span class="pen">rate = ' + frac('litres', 'km') + ' × 100</span></div>', "divide the litres", ""),
  (3, "pen", '<div class="wl">' + num(3) + '<span class="pen">' + hl('cost = litres × price per litre') + '</span></div>', "fuel cost", ""),]))

SCENES.append(dict(padtop=100, beats=[
    "Let's try one. A car is priced at twenty eight thousand, seven hundred and fifty dollars. In this example, stamp duty is three dollars for every hundred dollars, or part of a hundred dollars. Rego is eight hundred and fifty dollars and CTP is five hundred and twenty. Find the drive-away cost.",
    "First, how many hundreds? Twenty eight thousand, seven hundred and fifty divided by a hundred is two hundred and eighty seven point five.",
    "That half counts as a part of a hundred, so round up to two hundred and eighty eight.",
    "Two hundred and eighty eight times three dollars is eight hundred and sixty four dollars of stamp duty.",
    "Now add everything. Twenty eight thousand, seven hundred and fifty, plus eight sixty four, plus eight fifty, plus five twenty. That's thirty thousand, nine hundred and eighty four dollars."],
  label="Example 1", els=[
  (0, "up",  '<div class="mono">Example 1 · drive-away cost</div>', None, ""),
  (0, "up",  '<div class="sm">$28 750 · duty $3 per $100 or part · rego $850 · CTP $520</div>', "Find the drive-away", ""),
  (1, "pen", '<div class="wl">' + num(1) + '<span class="pen">28 750 ÷ 100 = 287.5</span></div>', "how many hundreds", ""),
  (2, "pen", '<div class="wl">' + num(2) + '<span class="pen">part of $100 → round up to 288</span></div>', "round up", ""),
  (3, "pen", '<div class="wl">' + num(3) + '<span class="pen">288 × $3 = ' + hl('$864') + '</span></div>', "eight hundred and sixty four", ""),
  (4, "pen", '<div class="wl">' + num(4) + '<span class="pen">28 750 + 864 + 850 + 520 = ' + hl('$30 984') + '</span></div>', "Now add everything", ""),]))

SCENES.append(dict(padtop=110, beats=[
    "Next one. You fill the tank, drive six hundred and forty kilometres, then fill it again. It takes forty eight point six litres. Find the fuel consumption.",
    "Litres divided by kilometres, times a hundred. Forty eight point six, divided by six forty, times a hundred, is about seven point six litres per hundred kilometres.",
    "Now, how much would a four hundred and twenty kilometre trip cost, with fuel at one dollar ninety five a litre? Use seven point six.",
    "Fuel used is four hundred and twenty divided by a hundred, times seven point six. That's thirty one point nine two litres.",
    "Times one dollar ninety five is sixty two dollars and twenty four cents."],
  label="Example 2", els=[
  (0, "up",  '<div class="mono">Example 2 · fuel consumption and trip cost</div>', None, ""),
  (0, "pen", '<div class="pen huge">640 km · 48.6 L</div>', "six hundred and forty", ""),
  (1, "pen", '<div class="wl">' + num(1) + '<span class="pen">' + frac('48.6', '640') + ' × 100 ≈ ' + hl('7.6 L/100 km') + '</span></div>', "Litres divided by kilometres", ""),
  (2, "up",  '<div class="sm">Trip: 420 km at $1.95/L</div>', "four hundred and twenty kilometre", ""),
  (3, "pen", '<div class="wl">' + num(2) + '<span class="pen">' + frac('420', '100') + ' × 7.6 = 31.92 L</span></div>', "Fuel used is", ""),
  (4, "pen", '<div class="wl">' + num(3) + '<span class="pen">31.92 × 1.95 ≈ ' + hl('$62.24') + '</span></div>', "Times one dollar", ""),]))

SCENES.append(dict(padtop=60, beats=[
    "Now a running cost table, like a spreadsheet. The same car drives twelve thousand kilometres a year.",
    "Fuel: twelve thousand kilometres is a hundred and twenty hundreds. Times seven point six, that's nine hundred and twelve litres. At one ninety five a litre, that's seventeen hundred and seventy eight dollars forty.",
    "Add comprehensive insurance, twelve hundred and forty. Rego and CTP, thirteen hundred and seventy. Servicing, six hundred and eighty. And tyres, three hundred.",
    "The total is five thousand, three hundred and sixty eight dollars forty a year.",
    "That's about a hundred and three dollars a week. And divided by twelve thousand kilometres, about forty five cents for every kilometre you drive."],
  label="Example 3", els=[
  (0, "up",  '<div class="mono">Example 3 · yearly running costs · 12 000 km</div>', None, ""),
  (1, "pen", '<div class="wl">' + num(1) + '<span class="pen">fuel: 120 × 7.6 = 912 L → 912 × 1.95 = $1778.40</span></div>', "Fuel:", ""),
  (2, "up",  table([["Fuel", "Insurance", "Rego + CTP", "Service", "Tyres"], ["$1778.40", "$1240", "$1370", "$680", "$300"]]), "Add comprehensive", ""),
  (3, "pen", '<div class="wl">' + num(2) + '<span class="pen">total = ' + hl('$5368.40 per year') + '</span></div>', "The total is", ""),
  (4, "up",  '<div class="res">' + TICK + '<span class="sm">÷ 52 ≈ $103.24 per week · ÷ 12 000 ≈ 45 c per km</span></div>', "a hundred and three", ""),]))

SCENES.append(dict(padtop=100, beats=[
    "Now back to the hybrid. Say you drive fifteen thousand kilometres a year, and fuel is two dollars a litre.",
    "The petrol car uses a hundred and fifty, times nine point five, which is fourteen hundred and twenty five litres. That's two thousand eight hundred and fifty dollars a year.",
    "The hybrid uses a hundred and fifty, times four point five, which is six hundred and seventy five litres. That's thirteen hundred and fifty dollars a year.",
    "So the hybrid saves fifteen hundred dollars a year on fuel.",
    "It cost three thousand dollars more, so on fuel alone it pays for itself in three thousand divided by fifteen hundred, which is two years. After that, the savings are yours."],
  label="Back to the hook", els=[
  (0, "up",  '<div class="mono">Back to the hook · 15 000 km a year · $2.00/L</div>', None, ""),
  (1, "pen", '<div class="wl">' + num(1) + '<span class="pen">Petrol: 150 × 9.5 = 1425 L → $2850</span></div>', "The petrol car uses", ""),
  (2, "pen", '<div class="wl">' + num(2) + '<span class="pen">Hybrid: 150 × 4.5 = 675 L → $1350</span></div>', "The hybrid uses", ""),
  (3, "pen", '<div class="wl">' + num(3) + '<span class="pen">Saving = $1500 per year</span></div>', "saves fifteen hundred", ""),
  (4, "stamp", '<div class="answer">' + hl('3000 ÷ 1500 = 2 years (fuel only)') + '</div>', "which is two years", ""),]))

SCENES.append(dict(padtop=120, beats=[
    "Now, the mistakes that cost marks.",
    "Mistake one. Dividing the wrong way. Six hundred and forty divided by forty eight point six is about thirteen point two.",
    "That's kilometres per litre, not litres per hundred kilometres. Put litres on top. Forty eight point six, divided by six forty, times a hundred, is seven point six.",
    "Mistake two. Two hundred and eighty seven point five hundreds, rounded down to two hundred and eighty seven. That gives eight hundred and sixty one dollars of duty.",
    "Or part of a hundred means any part counts, so always round up. Two hundred and eighty eight, and eight hundred and sixty four dollars."],
  label="Mistakes that cost marks", layout="mistakes", els=[
  (0, "up",  '<div class="mid mr">Mistakes that cost marks</div>', None, ""),
  (1, "up",  '<div class="mono gap">Mistake 1 · dividing the wrong way</div>', None, ""),
  (1, "pen", '<div class="mrow"><div class="wrong">' + CROSS + '<span class="pen">' + strike('640 ÷ 48.6 ≈ 13.2 L/100 km') + '</span></div></div>', "Six hundred and forty divided", ""),
  (2, "pen", '<div class="mrow"><div class="right">' + TICK + '<span class="pen">48.6 ÷ 640 × 100 ≈ 7.6 L/100 km</span></div></div>', "Put litres on top", ""),
  (3, "up",  '<div class="mono gap">Mistake 2 · "or part of $100"</div>', None, ""),
  (3, "pen", '<div class="mrow"><div class="wrong">' + CROSS + '<span class="pen">' + strike('287 × $3 = $861') + '</span></div></div>', "rounded down", ""),
  (4, "pen", '<div class="mrow"><div class="right">' + TICK + '<span class="pen">288 × $3 = $864</span></div></div>', "always round up", ""),]))

SCENES.append(dict(padtop=30, beats=[
    "Here's an exam style question to finish. Priya's car uses six point eight litres per hundred kilometres. She drives two hundred and thirty kilometres a week, and fuel costs two dollars five a litre. Her insurance and rego come to eighteen hundred and fifty dollars a year. Find her yearly cost for fuel, insurance and rego, and the cost per kilometre.",
    "Pause the video and have a go first.",
    "Welcome back. Fuel each week is two thirty divided by a hundred, which is two point three, times six point eight, which is fifteen point six four litres. Times two dollars five, that's thirty two dollars and six cents a week.",
    "Keep the unrounded weekly cost, thirty two point zero six two, for the year. Over fifty two weeks, the fuel is about sixteen hundred and sixty seven dollars twenty two.",
    "Add the eighteen fifty. The yearly total is three thousand, five hundred and seventeen dollars twenty two.",
    "She drives two thirty times fifty two, which is eleven thousand, nine hundred and sixty kilometres a year. So the cost per kilometre is the total divided by that, about twenty nine cents."],
  label="Exam-style question", pause=1, els=[
  (0, "up",  '<div class="qbox"><span class="tag small">Exam-style</span><span class="qtext">6.8 L/100 km · 230 km a week · fuel $2.05/L · insurance + rego $1850 a year. Find the yearly cost and the cost per km.</span></div>', None, ""),
  (2, "pen", '<div class="wl s">' + num(1) + '<span class="pen">230 ÷ 100 × 6.8 = 15.64 L → × 2.05 ≈ $32.06 a week</span></div>', "Fuel each week", ""),
  (3, "pen", '<div class="wl s">' + num(2) + '<span class="pen">fuel: 32.062 × 52 ≈ $1667.22</span></div>', "Over fifty two weeks", ""),
  (4, "pen", '<div class="wl s">' + num(3) + '<span class="pen">1667.22 + 1850 = ' + hl('$3517.22') + '</span></div>', "Add the eighteen fifty", ""),
  (5, "pen", '<div class="wl s">' + num(4) + '<span class="pen">230 × 52 = 11 960 km</span></div>', "two thirty times", ""),
  (5, "stamp", '<div class="answer">' + hl('≈ 29 c per km') + '</div>', "about twenty nine cents", ""),]))

SCENES.append(dict(padtop=170, beats=[
    "So, buying and running a car in one line. Add the on-road costs to the price, find fuel with litres per hundred kilometres, and add every running cost to compare cars properly.",
    "Next in the playlist is reducing balance depreciation, where you'll see how fast that car loses its value.",
    "And if you want more practice questions like these, the Show Your Working study guide for your course is linked below. See you in the next one."],
  label="Summary", layout="center", els=[
  (0, "up",  '<div class="big">' + hl('Real cost = price + on-road + running') + '</div>', None, ""),
  (0, "up",  '<div class="srow"><span class="eq">fuel</span><span class="sm">distance ÷ 100 × rate</span></div>', "find fuel", ""),
  (0, "up",  '<div class="srow"><span class="eq pn">rate</span><span class="sm">litres ÷ km × 100</span></div>', "litres per hundred", ""),
  (1, "stamp", '<div class="tag gap">Next up: Reducing-balance depreciation →</div>', None, ""),]))

# --- packaging -------------------------------------------------------------
YT = dict(
    title="Buying a Car: Is a Hybrid Worth $3000 More?",
    hook="How to work out the real cost of buying and running a car: stamp duty, registration and CTP insurance, fuel consumption in L/100 km, fuel cost for a trip, and a yearly running cost table with cost per week and per kilometre. Worked examples and an exam-style question.",
    chapters=["Is the hybrid worth $3000 more?", "What a car really costs", "Fuel consumption in L/100 km",
              "Example 1: drive-away cost and stamp duty", "Example 2: fuel consumption and trip cost",
              "Example 3: yearly running costs", "Back to the hook: 2 years", "Common mistakes that cost marks",
              "Exam-style question: cost per km", "Summary"],
    covered=["On-road costs: stamp duty, registration and CTP insurance",
             "Types of car insurance: CTP and comprehensive",
             "Fuel consumption in L/100 km: fuel used, rate and fuel cost",
             "Yearly running cost tables, cost per week and cost per kilometre",
             "Comparing two cars by fuel savings"],
    assumes="rates and decimals",
    problems=[(0, "A $24 000 car uses 9.5 L/100 km and a $27 000 hybrid uses 4.5 L/100 km. Driving 15 000 km a year at $2.00/L, how long until the hybrid pays for itself?"),
              (3, "A $28 750 car, stamp duty $3 per $100 or part, rego $850, CTP $520. Find the drive-away cost."),
              (4, "640 km uses 48.6 L. Find the fuel consumption and the cost of a 420 km trip at $1.95/L."),
              (5, "Find the yearly running cost for 12 000 km at 7.6 L/100 km and $1.95/L plus insurance, rego, servicing and tyres."),
              (8, "6.8 L/100 km, 230 km a week, $2.05/L, insurance and rego $1850 a year. Find the yearly cost and cost per km.")],
    tags=["buying a car maths", "running costs of a car", "fuel consumption", "L/100 km", "stamp duty calculation",
          "on-road costs", "car insurance CTP", "cost per kilometre", "general maths", "financial maths"],
    hashtags=["maths", "financialmaths", "generalmaths"],
)
THUMB = dict(title_a="CAR", title_b="COSTS", pen="9.5 vs 4.5 L/100 km",
             head="PETROL OR <span class=\"hlwrap\">HYBRID?<b></b></span>",
             stamp_big="L/100 km", stamp_small="fuel rate")
SHORTS = [dict(title="Is a hybrid worth $3000 more? Do the maths", scenes=[0, 6],
               caption_hook="Hybrid costs $3000 more. Worth it?")]
