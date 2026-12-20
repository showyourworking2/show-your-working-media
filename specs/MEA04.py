"""Surface area of solids (MEA04)."""
from lib import TICK, CROSS, hl, strike, frac, num

ID = "MEA04"
TITLE = "Surface area of solids"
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


NET = fig("n1", 560, 470, [
    ("path", circ(280, 82, 58), "blue"), ("path", "M80,150 L480,150 L480,320 L80,320 Z", "ink"),
    ("path", circ(280, 388, 58), "blue"),
    ("text", 280, 245, "2πr"), ("text", 510, 245, "h"), ("text", 375, 92, "πr²"), ("text", 375, 398, "πr²")])

PRISM = fig("p1", 560, 450, [
    ("path", "M80,380 L80,200 L215,380 Z", "blue"),
    ("path", "M80,200 L340,90 L475,270 L215,380", "ink"),
    ("hidden", "M80,380 L340,270 L475,270"), ("hidden", "M340,270 L340,90"),
    ("text", 50, 295, "4"), ("text", 148, 414, "3"), ("text", 172, 280, "5"), ("text", 385, 350, "10 cm")])

SILO = fig("s1", 560, 460, [
    ("path", "M170,200 A110,110 0 0 1 390,200", "blue"),
    ("path", "M170,200 L170,400 M390,200 L390,400", "ink"),
    ("path", "M170,400 A110,28 0 0 0 390,400", "ink"),
    ("hidden", "M170,400 A110,28 0 0 1 390,400"), ("hidden", "M170,200 A110,28 0 0 0 390,200"),
    ("hidden", "M280,400 L390,400"),
    ("text", 335, 388, "3 m"), ("text", 430, 308, "8 m")])

PYR = fig("py1", 520, 440, [
    ("path", "M140,380 L260,90 L380,380 Z", "ink"), ("path", "M260,90 L380,380", "blue"),
    ("hidden", "M260,90 L260,380"),
    ("text", 238, 250, "12"), ("text", 320, 412, "5"), ("text", 348, 222, "s"), ("text", 260, 62, "side view")])

SCENES = []
SCENES.append(dict(padtop=140, beats=[
    "A tin can has radius four centimetres and height ten centimetres. How much metal does it take to make, top and bottom included?",
    "Most students find the curved side and stop. That's the label, not the can.",
    "By the end of this video you'll find the surface area of prisms, cylinders, pyramids, cones, spheres and composite solids, and you won't miss a face again."],
  label="The hook", layout="center", els=[
  (0, "up",  '<div class="mono">Exam favourite · don\'t miss a face</div>', None, ""),
  (0, "pen", '<div class="pen huge">closed can: r = 4 cm, h = 10 cm</div>', "A tin can", ""),
  (0, "up",  '<div class="mid">total surface area?</div>', "How much metal", ""),
  (1, "stamp", '<div class="tag">That\'s just the label.</div>', "That's the label", ""),
  (2, "up",  '<div class="big gap">' + hl('SA = add up every face') + '</div>', "surface area of prisms", ""),]))

SCENES.append(dict(padtop=110, beats=[
    "Surface area is the total area of every outside face of a solid. It's measured in square units, like square centimetres.",
    "The easiest way to see it is to unfold the solid into a flat net. For a cylinder, that's two circles and one rectangle.",
    "The rectangle wraps around the circle, so its length is the circumference, two pi r. Its width is the height, h.",
    "So a closed cylinder has surface area two pi r squared for the two ends, plus two pi r h for the curved part."],
  label="The idea: unfold it", right=NET, right_beat=1, right_at="flat net", els=[
  (0, "up",  '<div class="mono">Surface area = total area of the outside (cm², m²)</div>', None, ""),
  (1, "pen", '<div class="wl">' + num(1) + '<span class="pen">net of a cylinder = 2 circles + 1 rectangle</span></div>', "two circles and one rectangle", ""),
  (2, "pen", '<div class="wl">' + num(2) + '<span class="pen">rectangle = 2πr × h</span></div>', "its length is the circumference", ""),
  (3, "pen", '<div class="wl">' + num(3) + '<span class="pen">' + hl('SA = 2πr² + 2πrh') + '</span></div>', "So a closed cylinder", ""),]))

SCENES.append(dict(padtop=90, beats=[
    "For any prism, it's the two matching ends, plus the rectangles around the sides. Those rectangles together are the perimeter of the end, times the length.",
    "A pyramid is its base plus the triangles. Each triangle's height is the slant height, measured up the middle of the face, not the height of the pyramid.",
    "A cone is the circle base, pi r squared, plus the curved part, pi r s, where s is the slant height.",
    "And a sphere is four pi r squared. A ball of radius ten centimetres has four pi times one hundred, about one thousand two hundred and fifty six point six four square centimetres."],
  label="The formulas", els=[
  (0, "up",  '<div class="mono">The formulas</div>', None, ""),
  (0, "pen", '<div class="wl">' + num(1) + '<span class="pen">prism: 2 × end + perimeter × length</span></div>', "For any prism", ""),
  (1, "pen", '<div class="wl">' + num(2) + '<span class="pen">pyramid: base + triangles (slant height)</span></div>', "A pyramid is", ""),
  (2, "pen", '<div class="wl">' + num(3) + '<span class="pen">cone: ' + hl('πr² + πrs') + '</span></div>', "A cone is", ""),
  (3, "pen", '<div class="wl">' + num(4) + '<span class="pen">sphere: ' + hl('4πr²') + '</span></div>', "a sphere is", ""),
  (3, "up",  '<div class="sm">r = 10 cm: 400π ≈ 1256.64 cm²</div>', "A ball of radius", ""),]))

SCENES.append(dict(padtop=110, beats=[
    "Let's try one. A triangular prism has a right angled triangle at each end, with sides three, four and five centimetres. It's ten centimetres long. Find its surface area.",
    "The two triangle ends. Each is half of three times four, which is six. Two of them make twelve square centimetres.",
    "The three rectangles. The perimeter of the triangle is three plus four plus five, which is twelve, times the length, ten. That's one hundred and twenty.",
    "Total surface area, twelve plus one hundred and twenty, which is one hundred and thirty two square centimetres."],
  label="Example 1", right=PRISM, right_beat=0, right_at="triangular prism", els=[
  (0, "up",  '<div class="mono">Example 1 · triangular prism</div>', None, ""),
  (1, "pen", '<div class="wl">' + num(1) + '<span class="pen">ends: 2 × ½ × 3 × 4 = 12 cm²</span></div>', "The two triangle ends", ""),
  (2, "pen", '<div class="wl">' + num(2) + '<span class="pen">sides: (3 + 4 + 5) × 10 = 120 cm²</span></div>', "The three rectangles", ""),
  (3, "pen", '<div class="wl">' + num(3) + '<span class="pen">SA = 12 + 120 = ' + hl('132 cm²') + '</span></div>', "Total surface area", ""),]))

SCENES.append(dict(padtop=100, beats=[
    "Next one. A square pyramid has a base ten centimetres wide, and a perpendicular height of twelve centimetres. Find its surface area.",
    "We need the slant height of each triangle first. It goes from the top, down the middle of a face, to the middle of a base edge.",
    "That makes a right angled triangle with the height, twelve, and half the base, five. By Pythagoras, the slant height is the square root of one hundred and forty four plus twenty five, which is thirteen.",
    "The base is ten times ten, one hundred. Each triangle is half of ten times thirteen, which is sixty five, and there are four of them, so two hundred and sixty.",
    "Total, three hundred and sixty square centimetres."],
  label="Example 2", right=PYR, right_beat=1, right_at="We need the slant height", els=[
  (0, "up",  '<div class="mono">Example 2 · square pyramid</div>', None, ""),
  (0, "pen", '<div class="pen huge">base 10 cm · height 12 cm</div>', "square pyramid", ""),
  (2, "pen", '<div class="wl">' + num(1) + '<span class="pen">slant = √(12² + 5²) = √169 = ' + hl('13 cm') + '</span></div>', "By Pythagoras", ""),
  (3, "pen", '<div class="wl">' + num(2) + '<span class="pen">base: 10 × 10 = 100 cm²</span></div>', "The base is", ""),
  (3, "pen", '<div class="wl">' + num(3) + '<span class="pen">triangles: 4 × ½ × 10 × 13 = 260 cm²</span></div>', "Each triangle is", ""),
  (4, "pen", '<div class="wl">' + num(4) + '<span class="pen">SA = 100 + 260 = ' + hl('360 cm²') + '</span></div>', "Total", ""),]))

SCENES.append(dict(padtop=90, beats=[
    "Now a composite solid. A grain silo is a cylinder of radius three metres and height eight metres, with a hemisphere roof. It sits on the ground. Find the outside area to paint.",
    "Ask which faces are actually on the outside. The floor sits on the ground, so it isn't painted. And the circle where the roof joins the cylinder is inside, so it doesn't count either.",
    "The curved wall is two pi r h. Two pi times three times eight is forty eight pi.",
    "The hemisphere is half a sphere, so half of four pi r squared. That's two pi times nine, which is eighteen pi.",
    "Total, sixty six pi, about two hundred and seven point three five square metres."],
  label="Example 3", right=SILO, right_beat=0, right_at="grain silo", els=[
  (0, "up",  '<div class="mono">Example 3 · composite solid (no floor)</div>', None, ""),
  (1, "up",  '<div class="sm">no floor · the join circle is hidden</div>', "isn't painted", ""),
  (2, "pen", '<div class="wl">' + num(1) + '<span class="pen">wall: 2π × 3 × 8 = 48π</span></div>', "The curved wall", ""),
  (3, "pen", '<div class="wl">' + num(2) + '<span class="pen">roof: ½ × 4π × 3² = 18π</span></div>', "The hemisphere is", ""),
  (4, "pen", '<div class="wl">' + num(3) + '<span class="pen">SA = 66π ≈ ' + hl('207.35 m²') + '</span></div>', "Total, sixty six pi", ""),]))

SCENES.append(dict(padtop=110, beats=[
    "Now back to the tin can. Radius four, height ten, and it's closed, so it has a top and a bottom.",
    "The two ends are two pi r squared. Two pi times sixteen is thirty two pi.",
    "The curved side is two pi r h. Two pi times four times ten is eighty pi. That's the label, about two hundred and fifty one point three three square centimetres.",
    "Add them. Thirty two pi plus eighty pi is one hundred and twelve pi, about three hundred and fifty one point eight six square centimetres. Stopping at the label misses about a hundred square centimetres of metal."],
  label="Back to the hook", els=[
  (0, "up",  '<div class="mono">Back to the hook · closed cylinder</div>', None, ""),
  (1, "pen", '<div class="wl">' + num(1) + '<span class="pen">ends: 2π × 4² = 32π</span></div>', "The two ends", ""),
  (2, "pen", '<div class="wl">' + num(2) + '<span class="pen">curved: 2π × 4 × 10 = 80π ≈ 251.33 cm²</span></div>', "The curved side", ""),
  (3, "pen", '<div class="wl">' + num(3) + '<span class="pen">SA = 112π ≈ ' + hl('351.86 cm²') + '</span></div>', "Add them", ""),
  (3, "stamp", '<div class="answer">' + hl('Count every face') + '</div>', "misses about a hundred", ""),]))

SCENES.append(dict(padtop=120, beats=[
    "Now, the mistakes that cost marks.",
    "Mistake one. Using the perpendicular height for the triangles on a pyramid. For our pyramid, that gives one hundred plus four times half of ten times twelve, which is three hundred and forty.",
    "The triangles lean over, so their height is the slant height, thirteen. The right answer is three hundred and sixty square centimetres.",
    "Mistake two. Adding faces that aren't on the outside. For the silo, adding the circle where the roof meets the wall gives seventy five pi, about two hundred and thirty five point six two.",
    "That circle is hidden inside the solid. Only count what you could actually touch or paint. The answer is sixty six pi, about two hundred and seven point three five square metres."],
  label="Mistakes that cost marks", layout="mistakes", els=[
  (0, "up",  '<div class="mid mr">Mistakes that cost marks</div>', None, ""),
  (1, "up",  '<div class="mono gap">Mistake 1 · height instead of slant height</div>', None, ""),
  (1, "pen", '<div class="mrow"><div class="wrong">' + CROSS + '<span class="pen">' + strike('100 + 4 × ½ × 10 × 12 = 340') + '</span></div></div>', "For our pyramid", ""),
  (2, "pen", '<div class="mrow"><div class="right">' + TICK + '<span class="pen">100 + 4 × ½ × 10 × 13 = 360 cm²</span></div></div>', "The right answer", ""),
  (3, "up",  '<div class="mono gap">Mistake 2 · counting hidden faces</div>', None, ""),
  (3, "pen", '<div class="mrow"><div class="wrong">' + CROSS + '<span class="pen">' + strike('48π + 18π + 9π = 75π') + '</span></div></div>', "For the silo", ""),
  (4, "pen", '<div class="mrow"><div class="right">' + TICK + '<span class="pen">48π + 18π = 66π ≈ 207.35 m²</span></div></div>', "Only count what", ""),]))

SCENES.append(dict(padtop=30, beats=[
    "Here's an exam style question to finish. A party hat is a cone with no base. Its diameter is sixteen centimetres and its perpendicular height is fifteen centimetres. How much card is needed for twenty hats, in square metres, to two decimal places?",
    "Pause the video and have a go first.",
    "Welcome back. The diameter is sixteen, so the radius is eight. For the curved surface we need the slant height.",
    "By Pythagoras, the slant height is the square root of eight squared plus fifteen squared. That's the square root of two hundred and eighty nine, which is seventeen.",
    "There's no base, so it's just the curved part, pi r s. Pi times eight times seventeen is one hundred and thirty six pi, about four hundred and twenty seven point two six square centimetres per hat.",
    "Twenty hats is two thousand seven hundred and twenty pi, about eight thousand five hundred and forty five point one three square centimetres.",
    "One square metre is ten thousand square centimetres, so divide by ten thousand. That's about zero point eight five square metres of card."],
  label="Exam-style question", pause=1, els=[
  (0, "up",  '<div class="qbox"><span class="tag small">Exam-style</span><span class="qtext">A party hat is a cone with no base, diameter 16 cm, perpendicular height 15 cm. How much card for 20 hats, in m² (2 d.p.)?</span></div>', None, ""),
  (2, "pen", '<div class="wl s">' + num(1) + '<span class="pen">r = 8 cm</span></div>', "the radius is eight", ""),
  (3, "pen", '<div class="wl s">' + num(2) + '<span class="pen">s = √(8² + 15²) = √289 = 17 cm</span></div>', "By Pythagoras", ""),
  (4, "pen", '<div class="wl s">' + num(3) + '<span class="pen">one hat: π × 8 × 17 = 136π ≈ 427.26 cm²</span></div>', "Pi times eight", ""),
  (5, "pen", '<div class="wl s">' + num(4) + '<span class="pen">20 hats: 2720π ≈ 8545.13 cm²</span></div>', "Twenty hats", ""),
  (6, "pen", '<div class="wl s">' + num(5) + '<span class="pen">÷ 10 000 ≈ ' + hl('0.85 m²') + '</span></div>', "divide by ten thousand", ""),]))

SCENES.append(dict(padtop=170, beats=[
    "So, surface area in one line. Unfold the solid, find the area of every outside face, and add them up. Use the slant height for pyramids and cones, and leave out any face that's open or hidden.",
    "Next in the playlist is volume and capacity, where we fill these same solids up instead of wrapping them.",
    "And if you want more practice questions like these, the Show Your Working study guide for your course is linked below. See you in the next one."],
  label="Summary", layout="center", els=[
  (0, "up",  '<div class="big">' + hl('SA = sum of outside faces') + '</div>', None, ""),
  (0, "up",  '<div class="srow"><span class="eq">cylinder</span><span class="sm">2πr² + 2πrh · sphere 4πr²</span></div>', "Unfold the solid", ""),
  (0, "up",  '<div class="srow"><span class="eq pn">cone</span><span class="sm">πr² + πrs · s = slant height</span></div>', "slant height", ""),
  (0, "up",  '<div class="srow"><span class="eq mr">open?</span><span class="sm">leave out missing or hidden faces</span></div>', "open or hidden", ""),
  (1, "stamp", '<div class="tag gap">Next up: Volume and capacity →</div>', None, ""),]))

# --- packaging -------------------------------------------------------------
YT = dict(
    title="Surface Area: 5 Solids, 1 Method (Unfold It)",
    hook="How to find the surface area of a cylinder, prism, pyramid, cone and sphere, plus composite and open solids: SA = 2πr² + 2πrh, cone πr² + πrs, sphere 4πr². Worked examples with slant height and an exam-style question.",
    chapters=["How much metal in a tin can?", "The idea: unfold the solid into a net", "Surface area formulas: prism, pyramid, cone, sphere",
              "Example 1: triangular prism", "Example 2: square pyramid with slant height", "Example 3: composite solid (silo)",
              "Back to the hook: the tin can", "Common mistakes that cost marks", "Exam-style question: party hats", "Summary"],
    covered=["Surface area as the total area of a net",
             "Closed cylinder SA = 2πr² + 2πrh",
             "Prisms, pyramids (slant height), cones (πr² + πrs) and spheres (4πr²)",
             "Composite and open solids: leave out hidden and missing faces",
             "Converting cm² to m²"],
    assumes="area of circles, triangles and rectangles, and Pythagoras' theorem",
    problems=[(0, "Find the total surface area of a closed cylinder with radius 4 cm and height 10 cm."),
              (3, "Find the surface area of a triangular prism with a 3-4-5 cm right triangle end and length 10 cm."),
              (4, "Find the surface area of a square pyramid with base 10 cm and perpendicular height 12 cm."),
              (5, "A silo is a cylinder (r = 3 m, h = 8 m) with a hemisphere roof and no floor. Find the area to paint."),
              (8, "A party hat is a cone with no base, diameter 16 cm, height 15 cm. Find the card for 20 hats in m².")],
    tags=["surface area", "surface area of a cylinder", "surface area of a cone", "surface area of a pyramid",
          "surface area of a sphere", "surface area of a prism", "slant height", "composite solids", "general maths", "measurement"],
    hashtags=["maths", "surfacearea", "geometry"],
)
THUMB = dict(title_a="SURFACE", title_b="AREA", pen="r = 4, h = 10",
             head="MIND THE <span class=\"hlwrap\">LIDS<b></b></span>",
             stamp_big="2πrh", stamp_small="+ 2 lids")
SHORTS = [dict(title="Surface area of a can: don't stop at the label", scenes=[0, 6],
               caption_hook="The label isn't the whole can.")]
