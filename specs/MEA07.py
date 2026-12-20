"""Scale drawings, maps and building plans (MEA07)."""
from lib import TICK, CROSS, hl, strike, frac, num

ID = "MEA07"
TITLE = "Scale drawings, maps and plans"
FOOTER = "Measurement & geometry"


def fig(gid, w, h, parts):
    """Line figure in the graph style. parts: ("path", d, cls) drawn with the pen wipe,
    ("hidden", d) dashed and static, ("text", x, y, s)."""
    out = [f'<svg id="{gid}" class="graph" width="{w}" height="{h}" viewBox="0 0 {w} {h}">',
           f'<rect x="1.5" y="1.5" width="{w-3}" height="{h-3}" rx="18" class="gbox"/>']
    for p in parts:
        if p[0] == "path":
            out.append(f'<path d="{p[1]}" class="curve {p[2]} draw" pathLength="1"/>')
        elif p[0] == "hidden":
            out.append(f'<path d="{p[1]}" class="axis" fill="none" stroke-dasharray="10 10"/>')
        else:
            out.append(f'<text x="{p[1]}" y="{p[2]}" class="glab pop" text-anchor="middle">{p[3]}</text>')
    out.append("</svg>")
    return "".join(out)


PLAN = fig("pl1", 580, 440, [
    ("path", "M330,370 L480,370 L480,90 L80,90 L80,370 L250,370", "ink"),
    ("path", "M200,80 L360,80 M200,100 L360,100", "blue"),
    ("path", "M250,370 L250,290 A80,80 0 0 1 330,370", "maroon"),
    ("text", 280, 58, "4500"), ("text", 528, 238, "3200"),
    ("text", 280, 135, "window"), ("text", 290, 276, "door"), ("text", 140, 140, "N ↑"), ("text", 470, 418, "scale 1 : 100")])

SCENES = []
SCENES.append(dict(padtop=140, beats=[
    "On a building plan with a scale of one to one hundred, a bedroom measures four point five centimetres by three point two centimetres. Flooring costs sixty five dollars per square metre. What will it cost?",
    "Most students multiply the plan measurements first and then scale the area by one hundred. That answer is out by a factor of one hundred.",
    "By the end of this video you'll read scales on maps and plans, turn drawing lengths into real lengths and areas, and estimate materials and costs."],
  label="The hook", layout="center", els=[
  (0, "up",  '<div class="mono">Exam favourite · plan to price</div>', None, ""),
  (0, "pen", '<div class="pen huge">plan 1 : 100 · room 4.5 cm × 3.2 cm</div>', "a bedroom measures", ""),
  (0, "up",  '<div class="mid">flooring $65 per m² · cost?</div>', "Flooring costs", ""),
  (1, "stamp", '<div class="tag">Out by a factor of 100.</div>', "out by a factor", ""),
  (2, "up",  '<div class="big gap">' + hl('1 : n') + '</div>', "read scales", ""),]))

SCENES.append(dict(padtop=120, beats=[
    "A scale of one to n means one unit on the drawing stands for n of the same unit in real life.",
    "So one to one hundred means one centimetre on the plan is one hundred centimetres, which is one metre, in real life.",
    "To go from the drawing to real life, multiply by n. To go from real life to the drawing, divide by n.",
    "The ratio has no units, so keep both measurements in the same unit, then convert to metres or kilometres at the end.",
    "Some maps write it in words, like one centimetre represents two kilometres. Two kilometres is two hundred thousand centimetres, so that's one to two hundred thousand."],
  label="The idea", els=[
  (0, "up",  '<div class="mono">Scale 1 : n</div>', None, ""),
  (1, "pen", '<div class="wl">' + num(1) + '<span class="pen">1 : 100 → 1 cm on plan = 100 cm = 1 m</span></div>', "one to one hundred means", ""),
  (2, "pen", '<div class="wl">' + num(2) + '<span class="pen">drawing → real: ' + hl('× n') + '</span></div>', "multiply by n", ""),
  (2, "pen", '<div class="wl">' + num(3) + '<span class="pen">real → drawing: ÷ n</span></div>', "divide by n", ""),
  (3, "up",  '<div class="sm">same units on both sides, convert at the end</div>', "same unit", ""),
  (4, "pen", '<div class="wl">' + num(4) + '<span class="pen">1 cm = 2 km → 1 : 200 000</span></div>', "one to two hundred thousand", ""),]))

SCENES.append(dict(padtop=120, beats=[
    "Let's try one. On a map with a scale of one to twenty five thousand, two towns are six point four centimetres apart. How far apart are they in real life?",
    "Drawing to real life, so multiply by twenty five thousand. Six point four times twenty five thousand is one hundred and sixty thousand centimetres.",
    "Now convert. Divide by one hundred to get metres. That's one thousand six hundred metres.",
    "Then divide by one thousand to get kilometres. The towns are one point six kilometres apart."],
  label="Example 1", els=[
  (0, "up",  '<div class="mono">Example 1 · map distance</div>', None, ""),
  (0, "pen", '<div class="pen huge">1 : 25 000 · 6.4 cm</div>', "six point four centimetres apart", ""),
  (1, "pen", '<div class="wl">' + num(1) + '<span class="pen">6.4 × 25 000 = 160 000 cm</span></div>', "Six point four times", ""),
  (2, "pen", '<div class="wl">' + num(2) + '<span class="pen">÷ 100 = 1600 m</span></div>', "Divide by one hundred", ""),
  (3, "pen", '<div class="wl">' + num(3) + '<span class="pen">÷ 1000 = ' + hl('1.6 km') + '</span></div>', "divide by one thousand", ""),]))

SCENES.append(dict(padtop=120, beats=[
    "Next, finding the scale. A wall that's twelve metres long is drawn as eight centimetres on a plan. What's the scale?",
    "Put both in the same unit. Twelve metres is one thousand two hundred centimetres. So the ratio is eight to one thousand two hundred.",
    "Divide both sides by eight to get one on the left. Eight to one thousand two hundred becomes one to one hundred and fifty.",
    "Now go the other way. A door that's zero point nine metres wide is ninety centimetres. On this plan, it's ninety divided by one hundred and fifty, which is zero point six centimetres."],
  label="Example 2", els=[
  (0, "up",  '<div class="mono">Example 2 · find the scale</div>', None, ""),
  (0, "pen", '<div class="pen huge">12 m wall → 8 cm</div>', "twelve metres long", ""),
  (1, "pen", '<div class="wl">' + num(1) + '<span class="pen">8 cm : 1200 cm</span></div>', "the ratio is eight", ""),
  (2, "pen", '<div class="wl">' + num(2) + '<span class="pen">÷ 8 → ' + hl('1 : 150') + '</span></div>', "Divide both sides by eight", ""),
  (3, "pen", '<div class="wl">' + num(3) + '<span class="pen">door: 90 ÷ 150 = 0.6 cm on the plan</span></div>', "ninety divided by", ""),]))

SCENES.append(dict(padtop=110, beats=[
    "Building plans have their own language. In Australia, the lengths written on a plan are usually in millimetres, so four thousand five hundred means four point five metres.",
    "A door is drawn as a gap in the wall, with a line for the door and a quarter circle showing which way it swings.",
    "A window is drawn as thin lines inside the wall.",
    "Plans also show a north arrow and the scale, often as a scale bar you can measure against. Always check which units the plan uses before you calculate."],
  label="Reading building plans", right=PLAN, right_beat=0, right_at="Building plans", els=[
  (0, "up",  '<div class="mono">Reading a building plan</div>', None, ""),
  (0, "pen", '<div class="wl">' + num(1) + '<span class="pen">lengths in mm: 4500 = 4.5 m</span></div>', "usually in millimetres", ""),
  (1, "pen", '<div class="wl">' + num(2) + '<span class="pen">door: gap + quarter-circle swing</span></div>', "A door is drawn", ""),
  (2, "pen", '<div class="wl">' + num(3) + '<span class="pen">window: thin lines in the wall</span></div>', "A window is drawn", ""),
  (3, "pen", '<div class="wl">' + num(4) + '<span class="pen">north arrow · scale or scale bar</span></div>', "north arrow", ""),
  (3, "up",  '<div class="sm">' + hl('check the units first') + '</div>', "Always check", ""),]))

SCENES.append(dict(padtop=100, beats=[
    "Now estimating materials. On a plan with a scale of one to two hundred, a rectangular deck is three centimetres by two point four centimetres. It's being covered with square tiles, sixty centimetres by sixty centimetres. How many tiles are needed, plus ten percent for cutting and breakages?",
    "Scale the lengths first. Three times two hundred is six hundred centimetres, which is six metres. Two point four times two hundred is four hundred and eighty centimetres, which is four point eight metres.",
    "The deck's area is six times four point eight, which is twenty eight point eight square metres.",
    "Each tile is zero point six by zero point six, which is zero point three six square metres. Twenty eight point eight divided by zero point three six is eighty tiles.",
    "Add ten percent. Eighty times one point one is eighty eight tiles."],
  label="Example 3", els=[
  (0, "up",  '<div class="mono">Example 3 · estimating materials</div>', None, ""),
  (0, "pen", '<div class="pen huge">1 : 200 · 3 cm × 2.4 cm</div>', "a rectangular deck", ""),
  (1, "pen", '<div class="wl">' + num(1) + '<span class="pen">6 m × 4.8 m</span></div>', "Scale the lengths first", ""),
  (2, "pen", '<div class="wl">' + num(2) + '<span class="pen">A = 6 × 4.8 = 28.8 m²</span></div>', "The deck's area", ""),
  (3, "pen", '<div class="wl">' + num(3) + '<span class="pen">tile: 0.6 × 0.6 = 0.36 m² → 28.8 ÷ 0.36 = 80</span></div>', "Each tile is", ""),
  (4, "pen", '<div class="wl">' + num(4) + '<span class="pen">80 × 1.1 = ' + hl('88 tiles') + '</span></div>', "Add ten percent", ""),]))

SCENES.append(dict(padtop=120, beats=[
    "Now back to the bedroom. The plan is one to one hundred, so one centimetre is one metre.",
    "Scale the lengths first. Four point five centimetres is four point five metres, and three point two centimetres is three point two metres.",
    "The real area is four point five times three point two, which is fourteen point four square metres.",
    "At sixty five dollars per square metre, fourteen point four times sixty five is nine hundred and thirty six dollars. Lengths first, then area, then cost."],
  label="Back to the hook", els=[
  (0, "up",  '<div class="mono">Back to the hook · lengths first</div>', None, ""),
  (1, "pen", '<div class="wl">' + num(1) + '<span class="pen">4.5 m × 3.2 m</span></div>', "Scale the lengths first", ""),
  (2, "pen", '<div class="wl">' + num(2) + '<span class="pen">A = 14.4 m²</span></div>', "The real area", ""),
  (3, "pen", '<div class="wl">' + num(3) + '<span class="pen">14.4 × $65</span></div>', "fourteen point four times", ""),
  (3, "stamp", '<div class="answer">' + hl('$936') + '</div>', "nine hundred and thirty six dollars", ""),]))

SCENES.append(dict(padtop=120, beats=[
    "Now, the mistakes that cost marks.",
    "Mistake one. Scaling an area by n. The bedroom on the plan is fourteen point four square centimetres. Times one hundred is one thousand four hundred and forty square centimetres, only zero point one four four square metres.",
    "Every length was multiplied by one hundred, so the area is multiplied by one hundred squared, ten thousand. That's one hundred and forty four thousand square centimetres, which is fourteen point four square metres.",
    "Mistake two. Converting centimetres to kilometres in one wrong step. One hundred and sixty thousand centimetres divided by one thousand gives one hundred and sixty kilometres.",
    "There are one hundred thousand centimetres in a kilometre. Divide by one hundred, then by one thousand, and it's one point six kilometres."],
  label="Mistakes that cost marks", layout="mistakes", els=[
  (0, "up",  '<div class="mid mr">Mistakes that cost marks</div>', None, ""),
  (1, "up",  '<div class="mono gap">Mistake 1 · area scaled by n</div>', None, ""),
  (1, "pen", '<div class="mrow"><div class="wrong">' + CROSS + '<span class="pen">' + strike('14.4 cm² × 100 = 0.144 m²') + '</span></div></div>', "Times one hundred", ""),
  (2, "pen", '<div class="mrow"><div class="right">' + TICK + '<span class="pen">14.4 cm² × 100² = 144 000 cm² = 14.4 m²</span></div></div>', "one hundred squared", ""),
  (3, "up",  '<div class="mono gap">Mistake 2 · cm to km</div>', None, ""),
  (3, "pen", '<div class="mrow"><div class="wrong">' + CROSS + '<span class="pen">' + strike('160 000 cm ÷ 1000 = 160 km') + '</span></div></div>', "divided by one thousand", ""),
  (4, "pen", '<div class="mrow"><div class="right">' + TICK + '<span class="pen">160 000 cm ÷ 100 000 = 1.6 km</span></div></div>', "one hundred thousand centimetres", ""),]))

SCENES.append(dict(padtop=40, beats=[
    "Here's an exam style question to finish. On a map with a scale of one to fifty thousand, a rectangular park measures three point six centimetres by two point five centimetres. Find the real perimeter in kilometres, and the area in hectares. One hectare is ten thousand square metres.",
    "Pause the video and have a go first.",
    "Welcome back. Scale the lengths first. Three point six times fifty thousand is one hundred and eighty thousand centimetres, which is one point eight kilometres.",
    "Two point five times fifty thousand is one hundred and twenty five thousand centimetres, which is one point two five kilometres.",
    "The perimeter is two lots of one point eight plus one point two five. That's two times three point zero five, which is six point one kilometres.",
    "For the area, work in metres. One thousand eight hundred times one thousand two hundred and fifty is two million, two hundred and fifty thousand square metres.",
    "Divide by ten thousand to get hectares. The park is two hundred and twenty five hectares."],
  label="Exam-style question", pause=1, els=[
  (0, "up",  '<div class="qbox"><span class="tag small">Exam-style</span><span class="qtext">Map scale 1 : 50 000. A rectangular park is 3.6 cm by 2.5 cm on the map. Find its real perimeter (km) and area (ha). 1 ha = 10 000 m².</span></div>', None, ""),
  (2, "pen", '<div class="wl s">' + num(1) + '<span class="pen">3.6 × 50 000 = 180 000 cm = 1.8 km</span></div>', "Three point six times", ""),
  (3, "pen", '<div class="wl s">' + num(2) + '<span class="pen">2.5 × 50 000 = 125 000 cm = 1.25 km</span></div>', "Two point five times", ""),
  (4, "pen", '<div class="wl s">' + num(3) + '<span class="pen">P = 2(1.8 + 1.25) = ' + hl('6.1 km') + '</span></div>', "The perimeter is", ""),
  (5, "pen", '<div class="wl s">' + num(4) + '<span class="pen">A = 1800 m × 1250 m = 2 250 000 m²</span></div>', "work in metres", ""),
  (6, "pen", '<div class="wl s">' + num(5) + '<span class="pen">÷ 10 000 = ' + hl('225 ha') + '</span></div>', "Divide by ten thousand", ""),]))

SCENES.append(dict(padtop=170, beats=[
    "So, scale drawings in one line. A scale of one to n means multiply drawing lengths by n to get real lengths. Scale the lengths first, then find areas and costs, and convert units at the end.",
    "Next in the playlist is latitude, longitude and distances on Earth, where we measure much bigger distances across the globe.",
    "And if you want more practice questions like these, the Show Your Working study guide for your course is linked below. See you in the next one."],
  label="Summary", layout="center", els=[
  (0, "up",  '<div class="big">' + hl('real = drawing × n') + '</div>', None, ""),
  (0, "up",  '<div class="srow"><span class="eq">lengths</span><span class="sm">scale first, then area and cost</span></div>', "Scale the lengths first", ""),
  (0, "up",  '<div class="srow"><span class="eq pn">units</span><span class="sm">same unit in the ratio, convert at the end</span></div>', "convert units", ""),
  (1, "stamp", '<div class="tag gap">Next up: Latitude, longitude and distances on Earth →</div>', None, ""),]))

# --- packaging -------------------------------------------------------------
YT = dict(
    title="Scale Drawings: 1 Plan, 1 Price, 3 Steps",
    hook="How to use a scale on maps, scale drawings and building plans: scale 1 : n, find real lengths and areas, find the scale, read plan symbols, and estimate materials and costs. Worked examples and an exam-style map question.",
    chapters=["What does the flooring cost?", "The idea: what a scale 1 : n means", "Example 1: map distance",
              "Example 2: finding the scale", "Reading building plans", "Example 3: estimating tiles",
              "Back to the hook: the flooring cost", "Common mistakes that cost marks", "Exam-style question: perimeter and hectares", "Summary"],
    covered=["What a scale 1 : n means, and scales written in words",
             "Converting drawing lengths to real lengths and back",
             "Finding the scale from a drawing and a real length",
             "Reading building plans: millimetres, doors, windows, north arrow and scale bar",
             "Real areas, materials and costs from a scale drawing"],
    assumes="metric unit conversions and area of a rectangle",
    problems=[(0, "A room on a 1 : 100 plan is 4.5 cm by 3.2 cm. Flooring is $65 per m². Find the cost."),
              (2, "On a 1 : 25 000 map two towns are 6.4 cm apart. Find the real distance."),
              (3, "A 12 m wall is drawn as 8 cm. Find the scale."),
              (5, "A 1 : 200 plan shows a 3 cm by 2.4 cm deck. How many 60 cm tiles, plus 10%?"),
              (8, "On a 1 : 50 000 map a park is 3.6 cm by 2.5 cm. Find its perimeter in km and area in hectares.")],
    tags=["scale drawings", "map scale", "building plans", "scale factor", "reading plans",
          "scale ratio", "estimating materials", "area from a scale drawing", "general maths", "measurement"],
    hashtags=["maths", "scaledrawing", "measurement"],
)
THUMB = dict(title_a="SCALE", title_b="DRAWINGS", pen="1 : 100",
             head="AREA NEEDS <span class=\"hlwrap\">n²<b></b></span>",
             stamp_big="1 : n", stamp_small="× n")
SHORTS = [dict(title="Plan to price: the 1:100 flooring trap", scenes=[0, 6],
               caption_hook="Don't scale the area by 100.")]
