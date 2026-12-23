"""Units, scientific notation and significant figures (MEA01)."""
from lib import TICK, CROSS, hl, strike, num, frac, table

ID = "MEA01"
TITLE = "Units, scientific notation and significant figures"
FOOTER = "Measurement & geometry"

def L(n, t, c="wl"): return '<div class="%s">' % c + num(n) + '<span class="pen">' + t + '</span></div>'
def P(t, c="pen huge"): return '<div class="%s">%s</div>' % (c, t)
def head(t): return '<div class="mono">%s</div>' % t
def big(t): return '<div class="big gap">' + hl(t) + '</div>'
def tag(t): return '<div class="tag gap">%s</div>' % t
def ans(t): return '<div class="answer">' + hl(t) + '</div>'
def res(t, ok=True): return '<div class="res">' + (TICK if ok else CROSS) + '<span class="sm">' + t + '</span></div>'
def wrong(t): return '<div class="mrow"><div class="wrong">' + CROSS + '<span class="pen">' + strike(t) + '</span></div></div>'
def right(t): return '<div class="mrow"><div class="right">' + TICK + '<span class="pen">' + t + '</span></div></div>'

NEXT = ("Next up is bearings, where these measurement skills meet trigonometry. "
        "And if you want more practice questions like these, the Show Your Working study guide for your course is linked below. See you in the next one.")

SCENES = []
# 0 hook
SCENES.append(dict(padtop=140, beats=[
    "A water tank is two metres long, one point five metres wide and point eight metres high. How many litres does it hold?",
    "Lots of students multiply, get two point four, and write two point four litres. That's wrong by a factor of a thousand.",
    "The right answer is two thousand, four hundred litres. By the end of this video, you'll never mix up units like that again."],
  label="The hook", layout="center", els=[
  (0, "up",  head('Units · exam favourite'), None, ""),
  (0, "pen", P('2 m × 1.5 m × 0.8 m'), "two metres long", ""),
  (0, "up",  '<div class="mid">How many litres?</div>', "How many litres", ""),
  (1, "pen", P(strike('2.4 L'), 'pen mid mr'), "two point four litres", ""),
  (2, "stamp", tag('2400 L'), "The right answer", ""),]))
# 1 the idea: prefixes
SCENES.append(dict(padtop=150, beats=[
    "It all starts with the prefixes. Kilo means a thousand. Centi means one hundredth. Milli means one thousandth.",
    "So one kilometre is a thousand metres, one metre is a hundred centimetres, and one centimetre is ten millimetres.",
    "Here's the rule. Going from a big unit to a smaller unit, you multiply. Going from a small unit to a bigger unit, you divide.",
    "It makes sense if you think about it. Smaller units means you need more of them, so the number gets bigger."],
  label="The idea: prefixes", layout="center", els=[
  (0, "up",  head('Prefixes'), None, ""),
  (0, "up",  '<div class="sm">kilo = 1000 · centi = 1/100 · milli = 1/1000</div>', "Kilo means", ""),
  (1, "pen", P('km ×1000→ m ×100→ cm ×10→ mm', 'pen mid'), "one kilometre", ""),
  (2, "up",  big('big → small: multiply'), "Going from a big", ""),
  (2, "up",  '<div class="mid">small → big: divide</div>', "Going from a small", ""),
  (3, "up",  '<div class="sm gap">Smaller units → more of them → bigger number</div>', "Smaller units", ""),]))
# 2 rules: area, volume, capacity, mass
SCENES.append(dict(padtop=110, beats=[
    "Now the part that catches everyone. Area and volume.",
    "One metre is a hundred centimetres. But one square metre is a hundred times a hundred, which is ten thousand square centimetres. You square the conversion.",
    "For volume, you cube it. One cubic metre is a hundred cubed, which is one million cubic centimetres.",
    "And here's the link to capacity. One cubic centimetre holds one millilitre, and one cubic metre holds one thousand litres.",
    "Mass works in thousands too. A tonne is a thousand kilograms, and a kilogram is a thousand grams."],
  label="Area, volume, capacity and mass", layout="center", els=[
  (0, "up",  head('Area and volume'), None, ""),
  (1, "pen", L(1, '1 m² = 100² cm² = ' + hl('10 000 cm²')), "one square metre", ""),
  (2, "pen", L(2, '1 m³ = 100³ cm³ = ' + hl('1 000 000 cm³')), "For volume", ""),
  (3, "pen", L(3, '1 cm³ = 1 mL · 1 m³ = ' + hl('1000 L')), "One cubic centimetre", ""),
  (4, "pen", L(4, '1 t = 1000 kg · 1 kg = 1000 g'), "A tonne", ""),]))
# 3 example 1: conversions
SCENES.append(dict(padtop=120, beats=[
    "Let's try some. Convert three point five kilometres to centimetres.",
    "Kilometres to metres, times a thousand. Metres to centimetres, times a hundred. So three point five times one hundred thousand is three hundred and fifty thousand centimetres.",
    "Next. Convert forty five thousand square centimetres to square metres.",
    "Small to big, so divide. And it's area, so divide by a hundred squared, which is ten thousand. That's four point five square metres.",
    "Last one. Seven hundred and fifty grams in kilograms. Divide by a thousand. Point seven five kilograms."],
  label="Example 1: converting units", els=[
  (0, "up",  head('Example 1 · convert'), None, ""),
  (0, "pen", L(1, '3.5 km → cm'), "three point five kilometres", ""),
  (1, "pen", L(2, '3.5 × 1000 × 100 = ' + hl('350 000 cm')), "So three point five", ""),
  (2, "pen", L(3, '45 000 cm² → m²'), "forty five thousand", ""),
  (3, "pen", L(4, '45 000 ÷ 10 000 = ' + hl('4.5 m²')), "That's four point five", ""),
  (4, "pen", L(5, '750 g ÷ 1000 = ' + hl('0.75 kg')), "Seven hundred and fifty", ""),]))
# 4 example 2: scientific notation
SCENES.append(dict(padtop=120, beats=[
    "Big and small numbers are easier in scientific notation, also called standard form. A number between one and ten, times a power of ten.",
    "Three hundred and fifty thousand. Move the decimal point five places to the left to get three point five. So it's three point five times ten to the five.",
    "Small numbers get a negative power. Zero point zero zero zero four two. Move the point four places to the right. Four point two times ten to the negative four.",
    "Multiplying? Multiply the front numbers and add the powers. Three point five times ten to the five, times four times ten to the negative three.",
    "Three point five times four is fourteen. Five plus negative three is two. Fourteen times ten squared. But fourteen isn't between one and ten, so write it as one point four times ten cubed."],
  label="Example 2: scientific notation", els=[
  (0, "up",  head('Example 2 · scientific notation'), None, ""),
  (0, "up",  '<div class="sm">a × 10<sup>n</sup>, with 1 ≤ a &lt; 10 (standard form)</div>', "A number between", ""),
  (1, "pen", L(1, '350 000 = ' + hl('3.5 × 10<sup>5</sup>')), "So it's three point five", ""),
  (2, "pen", L(2, '0.000 42 = ' + hl('4.2 × 10<sup>−4</sup>')), "Four point two times", ""),
  (3, "pen", L(3, '(3.5 × 10<sup>5</sup>) × (4 × 10<sup>−3</sup>)'), "Multiplying", ""),
  (4, "pen", L(4, '= (3.5 × 4) × 10<sup>5 + (−3)</sup>'), "Three point five times four", ""),
  (4, "pen", L(5, '= 14 × 10<sup>2</sup> = ' + hl('1.4 × 10<sup>3</sup>')), "Fourteen times ten squared", ""),]))
# 5 example 3: significant figures and measurement error
SCENES.append(dict(padtop=90, beats=[
    "Significant figures. Start counting at the first digit that isn't zero.",
    "Round zero point zero zero four five six two to two significant figures. The first non-zero digit is the four. Keep the four and the five, and the next digit is a six, so round up. Zero point zero zero four six.",
    "Round thirty four thousand, seven hundred and eighty to three significant figures. Keep three, four, seven. The next digit is eight, so round up to thirty four thousand, eight hundred. The zeros hold the place value.",
    "Now measurement error. A ruler marked in millimetres has a precision of one millimetre, so the absolute error is half of that. Plus or minus point five millimetres.",
    "You measure twelve point four centimetres. The true length is between twelve point three five and twelve point four five centimetres.",
    "The percentage error is the absolute error, point zero five centimetres, divided by twelve point four, times one hundred. That's about point four zero percent."],
  label="Example 3: significant figures and error", els=[
  (0, "up",  head('Example 3 · significant figures and error'), None, ""),
  (1, "pen", L(1, '0.004 562 → ' + hl('0.0046') + ' (2 s.f.)'), "Zero point zero zero four six", ""),
  (2, "pen", L(2, '34 780 → ' + hl('34 800') + ' (3 s.f.)'), "Keep three, four, seven", ""),
  (3, "pen", L(3, 'absolute error = ½ × 1 mm = ±0.5 mm'), "absolute error is half", ""),
  (4, "pen", L(4, '12.4 cm → between 12.35 and 12.45 cm'), "The true length", ""),
  (5, "pen", L(5, '% error = 0.05 ÷ 12.4 × 100% ≈ ' + hl('0.40%')), "The percentage error", ""),]))
# 6 back to the hook
SCENES.append(dict(padtop=120, beats=[
    "Now back to the tank. Two metres by one point five metres by point eight metres.",
    "Volume is length times width times height. Two times one point five times point eight is two point four. But the units are cubic metres.",
    "And one cubic metre holds one thousand litres. So multiply by a thousand.",
    "Two point four cubic metres is two thousand, four hundred litres. In scientific notation, that's two point four times ten cubed litres."],
  label="Back to the hook", els=[
  (0, "up",  head('Back to the tank'), None, ""),
  (1, "pen", L(1, 'V = 2 × 1.5 × 0.8 = 2.4 ' + hl('m³')), "Two times one point five", ""),
  (2, "pen", L(2, '1 m³ = 1000 L'), "one cubic metre holds", ""),
  (3, "pen", L(3, '2.4 × 1000 = 2400 L'), "Two point four cubic metres", ""),
  (3, "stamp", ans('2400 L = 2.4 × 10<sup>3</sup> L'), "In scientific notation", ""),]))
# 7 mistakes
SCENES.append(dict(padtop=110, beats=[
    "Now, the mistakes that cost marks.",
    "Mistake one. One metre is a hundred centimetres, so one square metre is a hundred square centimetres. Sounds right. It isn't.",
    "A square metre is a hundred centimetres by a hundred centimetres. That's ten thousand square centimetres. Square the conversion for area. Cube it for volume.",
    "Mistake two. Rounding thirty four thousand, seven hundred and eighty to three significant figures, and writing three hundred and forty eight.",
    "That changes the size of the number completely. Keep the place value with zeros. Thirty four thousand, eight hundred."],
  label="Mistakes that cost marks", layout="mistakes", els=[
  (0, "up",  '<div class="mid mr">Mistakes that cost marks</div>', None, ""),
  (1, "up",  '<div class="mono gap">Mistake 1 · area conversions</div>', None, ""),
  (1, "pen", wrong('1 m² = 100 cm²'), "so one square metre", ""),
  (2, "pen", right('1 m² = 100 cm × 100 cm = 10 000 cm²'), "That's ten thousand", ""),
  (3, "up",  '<div class="mono gap">Mistake 2 · losing place value</div>', None, ""),
  (3, "pen", wrong('34 780 ≈ 348'), "and writing three hundred", ""),
  (4, "pen", right('34 780 ≈ 34 800 (3 s.f.)'), "Keep the place value", ""),]))
# 8 exam-style
SCENES.append(dict(padtop=0, beats=[
    "Here's an exam style question to finish. A pool is twenty five metres long, ten metres wide and one point eight metres deep. Find its capacity in litres, in scientific notation. Then, if water flows in at three hundred and fifty litres per minute, how many hours does it take to fill, to two significant figures?",
    "Pause the video and have a go first.",
    "Welcome back. Volume is twenty five times ten times one point eight. That's four hundred and fifty cubic metres.",
    "Times a thousand gives four hundred and fifty thousand litres. That's four point five times ten to the five litres.",
    "Time is four hundred and fifty thousand divided by three hundred and fifty. That's about one thousand, two hundred and eighty five point seven minutes.",
    "Divide by sixty to get hours. About twenty one point four three hours, which is twenty one hours to two significant figures."],
  label="Exam-style question", pause=1, els=[
  (0, "up",  '<div class="qbox"><span class="tag small">Exam-style</span><span class="qtext">A pool is 25 m × 10 m × 1.8 m. Find its capacity in litres (scientific notation). Water flows in at 350 L/min. How many hours to fill it (2 s.f.)?</span></div>', None, ""),
  (2, "pen", L(1, 'V = 25 × 10 × 1.8 = 450 m³', 'wl s'), "That's four hundred and fifty cubic", ""),
  (3, "pen", L(2, '450 × 1000 = 450 000 L = ' + hl('4.5 × 10<sup>5</sup> L'), 'wl s'), "Times a thousand", ""),
  (4, "pen", L(3, '450 000 ÷ 350 ≈ 1285.7 min', 'wl s'), "Time is", ""),
  (5, "pen", L(4, '1285.7 ÷ 60 ≈ 21.43 h', 'wl s'), "Divide by sixty", ""),
  (5, "stamp", ans('≈ 21 hours (2 s.f.)'), "which is twenty one hours", ""),]))
# 9 summary
SCENES.append(dict(padtop=150, beats=[
    "So, big to small, multiply. Square the conversion for area, cube it for volume, and one cubic metre is a thousand litres. Scientific notation is a number from one to ten times a power of ten. And significant figures start at the first non-zero digit.",
    NEXT],
  label="Summary", layout="center", els=[
  (0, "up",  '<div class="srow"><span class="eq">×</span><span class="sm">big → small: multiply (square for area, cube for volume)</span></div>', "big to small", ""),
  (0, "up",  '<div class="srow"><span class="eq pn">L</span><span class="sm">1 m³ = 1000 L · 1 cm³ = 1 mL</span></div>', "one cubic metre", ""),
  (0, "up",  '<div class="srow"><span class="eq mr">10<sup>n</sup></span><span class="sm">a × 10<sup>n</sup>, 1 ≤ a &lt; 10 · s.f. start at the first non-zero digit</span></div>', "Scientific notation", ""),
  (1, "stamp", tag('Next up: Bearings →'), None, ""),]))

# --- packaging -------------------------------------------------------------
YT = dict(
    title="Units, Scientific Notation and Sig Figs: 3 Skills Explained",
    hook="How to convert units of length, area, volume, capacity and mass, write numbers in scientific notation, round to significant figures, and find absolute and percentage measurement error.",
    chapters=["The 2.4 litre mistake", "Prefixes: multiply or divide?", "Area, volume, capacity and mass",
              "Example 1: converting units", "Example 2: scientific notation", "Example 3: significant figures and error",
              "Back to the tank", "Common mistakes that cost marks", "Exam-style question", "Summary"],
    covered=["Metric prefixes and converting length and mass units",
             "Converting area and volume units by squaring and cubing",
             "Linking volume and capacity: 1 cm³ = 1 mL, 1 m³ = 1000 L",
             "Scientific notation, including multiplying",
             "Significant figures, absolute error and percentage error"],
    assumes="multiplying and dividing by powers of ten",
    problems=[(3, "Convert 3.5 km to cm, 45 000 cm² to m², and 750 g to kg."),
              (4, "Write 350 000 and 0.000 42 in scientific notation, and find (3.5 × 10^5)(4 × 10^-3)."),
              (5, "Round 0.004 562 to 2 s.f. and 34 780 to 3 s.f.; find the percentage error in 12.4 cm."),
              (6, "How many litres does a 2 m by 1.5 m by 0.8 m tank hold?"),
              (8, "Find a pool's capacity in litres and the time to fill it at 350 L/min.")],
    tags=["unit conversions", "converting units", "scientific notation", "significant figures", "area conversions",
          "volume to litres", "measurement error", "percentage error", "maths standard measurement"],
    hashtags=["maths", "units", "scientificnotation"],
)
THUMB = dict(title_a="UNIT ", title_b="CONVERSIONS", pen="1 m³ = 1000 L",
             head="NOT <span class=\"strike\">2.4 L<b></b></span>", stamp_big="×1000", stamp_small="m³ → L")
SHORTS = [dict(title="This tank holds 2400 litres, not 2.4", scenes=[0, 6],
               caption_hook="2.4 litres? Off by a thousand.")]
