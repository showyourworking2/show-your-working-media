"""Perimeter and area: circles, sectors and composite shapes (MEA03)."""
import math
from lib import graph, TICK, CROSS, hl, strike, frac, num, table, sector

ID = "MEA03"
TITLE = "Perimeter and area"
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


def circ(cx, cy, r):
    return f"M{cx-r},{cy} a{r},{r} 0 1 0 {2*r},0 a{r},{r} 0 1 0 {-2*r},0"


RING = fig("r1", 560, 460, [
    ("path", circ(280, 235, 190), "ink"), ("path", circ(280, 235, 114), "blue"),
    ("hidden", "M280,235 L470,235"), ("hidden", "M280,235 L280,121"),
    ("text", 400, 222, "10 m"), ("text", 318, 185, "6 m")])

COMP = fig("c1", 600, 420, [
    ("path", "M410,90 L50,90 L50,330 L410,330", "ink"), ("path", "M410,90 A120,120 0 0 1 410,330", "blue"),
    ("hidden", "M410,90 L410,330"),
    ("text", 230, 72, "12 m"), ("text", 28, 216, "8 m"), ("text", 470, 216, "r = 4 m")])

SCENES = []
SCENES.append(dict(padtop=130, beats=[
    "One thirty centimetre pizza, or two twenty centimetre pizzas, for the same price. Which gets you more pizza?",
    "Two pizzas sounds like more. Forty centimetres beats thirty, right? Not so fast.",
    "By the end of this video you'll find the perimeter and area of circles, sectors, rings and composite shapes, and you'll know which pizza deal to take."],
  label="The hook", layout="center", els=[
  (0, "up",  '<div class="mono">Exam favourite · which is bigger?</div>', None, ""),
  (0, "pen", '<div class="pen huge">one 30 cm pizza</div>', "One thirty centimetre", ""),
  (0, "pen", '<div class="pen huge">or two 20 cm pizzas?</div>', "two twenty centimetre", ""),
  (1, "stamp", '<div class="tag">Not so fast.</div>', "Not so fast", ""),
  (2, "up",  '<div class="big gap">' + hl('A = πr²') + '</div>', "perimeter and area", ""),]))

SCENES.append(dict(padtop=120, beats=[
    "First, the difference. Perimeter is the distance around the outside, in units like metres. Area is the space inside, in square units like square metres.",
    "A rectangle's area is length times width. A triangle is half the base times the perpendicular height.",
    "A parallelogram is base times perpendicular height. Not the sloping side.",
    "And a trapezium is half the sum of the parallel sides, times the height. Half of a plus b, times the perpendicular height h."],
  label="The area formulas", els=[
  (0, "up",  '<div class="mono">Perimeter = around (m) · Area = inside (m²)</div>', None, ""),
  (1, "pen", '<div class="wl">' + num(1) + '<span class="pen">rectangle A = lw,&nbsp; triangle A = ½bh</span></div>', "A rectangle", ""),
  (2, "pen", '<div class="wl">' + num(2) + '<span class="pen">parallelogram A = bh</span></div>', "A parallelogram", ""),
  (2, "up",  '<div class="sm">h is the perpendicular height</div>', "Not the sloping side", ""),
  (3, "pen", '<div class="wl">' + num(3) + '<span class="pen">trapezium ' + hl('A = ½(a + b)h') + '</span></div>', "a trapezium", ""),]))

SCENES.append(dict(padtop=100, beats=[
    "Now circles. The perimeter of a circle is called the circumference. C equals two pi r, or pi times the diameter.",
    "The area is pi r squared. Always the radius, which is half the diameter.",
    "A sector is a slice of a circle, like a pizza slice, with an angle theta at the centre. It's theta over three sixty of the whole circle.",
    "So its area is theta over three sixty, times pi r squared. And its curved edge, the arc, is theta over three sixty, times two pi r.",
    "The perimeter of the sector is the arc plus the two straight radii."],
  label="Circles and sectors", right=sector("s1", 520, 460, 2 * math.pi / 3, r_lab="r", th_lab="θ", arc_lab="arc"), right_beat=2, right_at="A sector is a slice", els=[
  (0, "up",  '<div class="mono">Circles and sectors</div>', None, ""),
  (0, "pen", '<div class="wl">' + num(1) + '<span class="pen">C = 2πr = πd</span></div>', "C equals two pi r", ""),
  (1, "pen", '<div class="wl">' + num(2) + '<span class="pen">' + hl('A = πr²') + '</span></div>', "The area is pi r squared", ""),
  (3, "pen", '<div class="wl">' + num(3) + '<span class="pen">sector A = ' + frac('θ', '360') + ' × πr²</span></div>', "So its area", ""),
  (3, "pen", '<div class="wl">' + num(4) + '<span class="pen">arc = ' + frac('θ', '360') + ' × 2πr</span></div>', "the arc, is", ""),
  (4, "pen", '<div class="wl">' + num(5) + '<span class="pen">sector P = arc + 2r</span></div>', "arc plus the two straight radii", ""),]))

SCENES.append(dict(padtop=110, beats=[
    "Let's try one. A sector has radius nine centimetres and an angle of one hundred and twenty degrees. Find its area and perimeter.",
    "One hundred and twenty over three sixty is one third. So it's a third of the circle.",
    "The area is a third of pi times nine squared. That's a third of eighty one pi, which is twenty seven pi, about eighty four point eight two square centimetres.",
    "The arc is a third of two pi times nine. That's six pi, about eighteen point eight five centimetres.",
    "The perimeter adds the two radii. Eighteen point eight five plus nine plus nine, which is about thirty six point eight five centimetres."],
  label="Example 1", els=[
  (0, "up",  '<div class="mono">Example 1 · a sector</div>', None, ""),
  (0, "pen", '<div class="pen huge">r = 9 cm · θ = 120°</div>', "radius nine", ""),
  (1, "pen", '<div class="wl">' + num(1) + '<span class="pen">' + frac('120', '360') + ' = ' + frac('1', '3') + '</span></div>', "is one third", ""),
  (2, "pen", '<div class="wl">' + num(2) + '<span class="pen">A = ⅓ × π × 9² = 27π ≈ ' + hl('84.82 cm²') + '</span></div>', "The area is a third", ""),
  (3, "pen", '<div class="wl">' + num(3) + '<span class="pen">arc = ⅓ × 2π × 9 = 6π ≈ 18.85 cm</span></div>', "The arc is a third", ""),
  (4, "pen", '<div class="wl">' + num(4) + '<span class="pen">P = 6π + 18 ≈ ' + hl('36.85 cm') + '</span></div>', "The perimeter adds", ""),]))

SCENES.append(dict(padtop=120, beats=[
    "Next one. A circular pond has radius six metres. A path goes around it, out to a radius of ten metres. Find the area of the path.",
    "This ring shape is called an annulus. Its area is the big circle minus the small circle.",
    "That's pi times ten squared, minus pi times six squared. One hundred pi minus thirty six pi, which is sixty four pi.",
    "Sixty four pi is about two hundred and one point zero six square metres."],
  label="Example 2", right=RING, right_beat=1, right_at="annulus", els=[
  (0, "up",  '<div class="mono">Example 2 · an annulus (ring)</div>', None, ""),
  (0, "pen", '<div class="pen huge">R = 10 m · r = 6 m</div>', "A circular pond", ""),
  (1, "pen", '<div class="wl">' + num(1) + '<span class="pen">A = πR² − πr²</span></div>', "big circle minus", ""),
  (2, "pen", '<div class="wl">' + num(2) + '<span class="pen">= 100π − 36π = 64π</span></div>', "One hundred pi", ""),
  (3, "pen", '<div class="wl">' + num(3) + '<span class="pen">≈ ' + hl('201.06 m²') + '</span></div>', "about two hundred", ""),]))

SCENES.append(dict(padtop=80, beats=[
    "Now a composite shape. A lawn is a rectangle twelve metres by eight metres, with a semicircle on one of the short ends. Find its area and perimeter.",
    "Split it into shapes you know. The rectangle is twelve times eight, which is ninety six square metres.",
    "The semicircle has diameter eight, so its radius is four. Half of pi times four squared is eight pi, about twenty five point one three.",
    "Total area, about one hundred and twenty one point one three square metres.",
    "For the perimeter, only count the outside edges. Twelve, plus eight, plus twelve, then the curved half circle, which is half of two pi times four, or four pi. The dashed line inside doesn't count.",
    "That's thirty two plus four pi, about forty four point five seven metres."],
  label="Example 3", right=COMP, right_beat=0, right_at="composite shape", els=[
  (0, "up",  '<div class="mono">Example 3 · composite shape</div>', None, ""),
  (1, "pen", '<div class="wl">' + num(1) + '<span class="pen">rectangle: 12 × 8 = 96 m²</span></div>', "The rectangle is", ""),
  (2, "pen", '<div class="wl">' + num(2) + '<span class="pen">semicircle: ½ × π × 4² = 8π ≈ 25.13 m²</span></div>', "The semicircle has", ""),
  (3, "pen", '<div class="wl">' + num(3) + '<span class="pen">A = 96 + 8π ≈ ' + hl('121.13 m²') + '</span></div>', "Total area", ""),
  (4, "pen", '<div class="wl">' + num(4) + '<span class="pen">P = 12 + 8 + 12 + 4π</span></div>', "only count the outside", ""),
  (5, "pen", '<div class="wl">' + num(5) + '<span class="pen">P = 32 + 4π ≈ ' + hl('44.57 m') + '</span></div>', "thirty two plus four pi", ""),]))

SCENES.append(dict(padtop=110, beats=[
    "Now back to the pizzas. Pizza sizes are diameters, so halve them first.",
    "The thirty centimetre pizza has radius fifteen. Its area is pi times fifteen squared, which is two hundred and twenty five pi, about seven hundred and six point eight six square centimetres.",
    "Each twenty centimetre pizza has radius ten, so its area is one hundred pi. Two of them make two hundred pi, about six hundred and twenty eight point three two square centimetres.",
    "So the one big pizza wins, by about seventy nine square centimetres. That's because area grows with the radius squared, not the radius."],
  label="Back to the hook", els=[
  (0, "up",  '<div class="mono">Back to the hook · halve the diameters</div>', None, ""),
  (1, "pen", '<div class="wl">' + num(1) + '<span class="pen">one 30 cm: π × 15² = 225π ≈ 706.86 cm²</span></div>', "radius fifteen", ""),
  (2, "pen", '<div class="wl">' + num(2) + '<span class="pen">two 20 cm: 2 × π × 10² = 200π ≈ 628.32 cm²</span></div>', "Two of them", ""),
  (3, "stamp", '<div class="answer">' + hl('One big pizza wins') + '</div>', "one big pizza wins", ""),
  (3, "up",  '<div class="sm">area grows with r²</div>', "radius squared", ""),]))

SCENES.append(dict(padtop=120, beats=[
    "Now, the mistakes that cost marks.",
    "Mistake one. Using the diameter in pi r squared. For the thirty centimetre pizza, pi times thirty squared gives about two thousand eight hundred and twenty seven square centimetres.",
    "That's four times too big. The formula needs the radius. Halve the diameter first, then square. Pi times fifteen squared is about seven hundred and six point eight six.",
    "Mistake two. Giving just the arc as the perimeter of a sector. For our sector, that's eighteen point eight five centimetres.",
    "The perimeter goes all the way around, so add the two radii. Eighteen point eight five plus nine plus nine is about thirty six point eight five centimetres."],
  label="Mistakes that cost marks", layout="mistakes", els=[
  (0, "up",  '<div class="mid mr">Mistakes that cost marks</div>', None, ""),
  (1, "up",  '<div class="mono gap">Mistake 1 · diameter instead of radius</div>', None, ""),
  (1, "pen", '<div class="mrow"><div class="wrong">' + CROSS + '<span class="pen">' + strike('A = π × 30² ≈ 2827 cm²') + '</span></div></div>', "pi times thirty squared", ""),
  (2, "pen", '<div class="mrow"><div class="right">' + TICK + '<span class="pen">A = π × 15² ≈ 706.86 cm²</span></div></div>', "Halve the diameter first", ""),
  (3, "up",  '<div class="mono gap">Mistake 2 · sector perimeter</div>', None, ""),
  (3, "pen", '<div class="mrow"><div class="wrong">' + CROSS + '<span class="pen">' + strike('P = 18.85 cm') + '</span></div></div>', "just the arc", ""),
  (4, "pen", '<div class="mrow"><div class="right">' + TICK + '<span class="pen">P = 18.85 + 9 + 9 ≈ 36.85 cm</span></div></div>', "add the two radii", ""),]))

SCENES.append(dict(padtop=20, beats=[
    "Here's an exam style question to finish. A garden is a trapezium with parallel sides nine metres and five metres, and a perpendicular height of four metres. It has a circular pond of radius one point two metres, and the rest is lawn. Find the area of lawn, and the length of edging needed around the pond.",
    "Pause the video and have a go first.",
    "Welcome back. The trapezium's area is half of nine plus five, times four. That's half of fourteen, times four, which is twenty eight square metres.",
    "The pond's area is pi times one point two squared, which is one point four four pi, about four point five two square metres.",
    "The lawn is the trapezium minus the pond. Twenty eight minus one point four four pi is about twenty three point four eight square metres.",
    "The edging goes around the pond, so it's the circumference. Two pi times one point two is about seven point five four metres."],
  label="Exam-style question", pause=1, els=[
  (0, "up",  '<div class="qbox"><span class="tag small">Exam-style</span><span class="qtext">Trapezium garden: parallel sides 9 m and 5 m, height 4 m, with a circular pond of radius 1.2 m. Find the lawn area and the edging around the pond.</span></div>', None, ""),
  (2, "pen", '<div class="wl s">' + num(1) + '<span class="pen">trapezium: ½(9 + 5) × 4 = 28 m²</span></div>', "The trapezium's area", ""),
  (3, "pen", '<div class="wl s">' + num(2) + '<span class="pen">pond: π × 1.2² = 1.44π ≈ 4.52 m²</span></div>', "The pond's area", ""),
  (4, "pen", '<div class="wl s">' + num(3) + '<span class="pen">lawn = 28 − 1.44π ≈ ' + hl('23.48 m²') + '</span></div>', "The lawn is", ""),
  (5, "pen", '<div class="wl s">' + num(4) + '<span class="pen">edging = 2π × 1.2 ≈ ' + hl('7.54 m') + '</span></div>', "The edging goes around", ""),]))

SCENES.append(dict(padtop=170, beats=[
    "So, perimeter and area in one line. Perimeter goes around, area fills the inside. Use the radius in pi r squared, take theta over three sixty for a sector, and split composite shapes into pieces you know.",
    "Next in the playlist is surface area of solids, where these same shapes wrap around prisms, cylinders and cones.",
    "And if you want more practice questions like these, the Show Your Working study guide for your course is linked below. See you in the next one."],
  label="Summary", layout="center", els=[
  (0, "up",  '<div class="big">' + hl('A = πr² · C = 2πr') + '</div>', None, ""),
  (0, "up",  '<div class="srow"><span class="eq">sector</span><span class="sm">θ/360 of the circle · P = arc + 2r</span></div>', "theta over three sixty", ""),
  (0, "up",  '<div class="srow"><span class="eq pn">composite</span><span class="sm">split, add or subtract</span></div>', "split composite shapes", ""),
  (1, "stamp", '<div class="tag gap">Next up: Surface area of solids →</div>', None, ""),]))

# --- packaging -------------------------------------------------------------
YT = dict(
    title="Area of a Circle: 1 Big Pizza vs 2 Small",
    hook="How to find the perimeter and area of circles, sectors, annuli (rings) and composite shapes, plus triangles, parallelograms and trapeziums: A = πr², C = 2πr, sector area and arc length with θ/360. Worked examples and an exam-style question.",
    chapters=["One 30 cm pizza or two 20 cm?", "Area formulas: triangle, parallelogram, trapezium", "Circles and sectors",
              "Example 1: area and perimeter of a sector", "Example 2: area of an annulus", "Example 3: composite shape",
              "Back to the hook: the pizza deal", "Common mistakes that cost marks", "Exam-style question: lawn and pond", "Summary"],
    covered=["Perimeter vs area and their units",
             "Area of rectangles, triangles, parallelograms and trapeziums",
             "Circumference and area of a circle",
             "Area, arc length and perimeter of a sector using θ/360",
             "Annuli and composite shapes: add and subtract areas, count only outside edges"],
    assumes="squaring and using π on a calculator",
    problems=[(0, "Which has more pizza: one 30 cm pizza or two 20 cm pizzas?"),
              (3, "Find the area and perimeter of a sector with radius 9 cm and angle 120°."),
              (4, "Find the area of a path between radius 6 m and radius 10 m."),
              (5, "A 12 m by 8 m rectangle has a semicircle on a short end. Find its area and perimeter."),
              (8, "A trapezium garden (9 m, 5 m, height 4 m) has a pond of radius 1.2 m. Find the lawn area and pond edging.")],
    tags=["area of a circle", "perimeter and area", "area of a sector", "arc length", "perimeter of a sector",
          "area of an annulus", "composite shapes area", "area of a trapezium", "general maths", "measurement"],
    hashtags=["maths", "area", "geometry"],
)
THUMB = dict(title_a="AREA OF A", title_b="CIRCLE", pen="30 cm vs 2 × 20 cm",
             head="<span class=\"hlwrap\">ONE<b></b></span> BEATS TWO",
             stamp_big="πr²", stamp_small="use r")
SHORTS = [dict(title="One 30 cm pizza or two 20 cm pizzas?", scenes=[0, 6],
               caption_hook="Two pizzas isn't always more pizza.")]
