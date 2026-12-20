"""Volume and capacity (MEA05)."""
from lib import TICK, CROSS, hl, strike, frac, num

ID = "MEA05"
TITLE = "Volume and capacity"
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


TANK = fig("t1", 560, 450, [
    ("path", "M170,130 A110,28 0 1 0 390,130 A110,28 0 1 0 170,130", "blue"),
    ("path", "M170,130 L170,380 M390,130 L390,380", "ink"),
    ("path", "M170,380 A110,28 0 0 0 390,380", "ink"),
    ("hidden", "M170,380 A110,28 0 0 1 390,380"), ("hidden", "M280,130 L390,130"),
    ("text", 335, 120, "1.2 m"), ("text", 430, 262, "2 m")])

ICE = fig("i1", 560, 450, [
    ("path", "M170,200 A110,110 0 0 1 390,200", "blue"),
    ("path", "M170,200 L280,420 L390,200", "ink"),
    ("hidden", "M170,200 A110,28 0 0 0 390,200 A110,28 0 0 0 170,200"),
    ("hidden", "M280,200 L280,420"), ("hidden", "M280,200 L390,200"),
    ("text", 335, 190, "3 cm"), ("text", 245, 322, "10 cm")])

SCENES = []
SCENES.append(dict(padtop=140, beats=[
    "A fish tank is sixty centimetres long, thirty wide and forty high. How many litres of water does it hold?",
    "Most students multiply, get seventy two thousand, and write seventy two thousand litres. That's a tank the size of a small swimming pool.",
    "By the end of this video you'll find the volume of prisms, cylinders, pyramids, cones, spheres and composite solids, and turn any volume into litres."],
  label="The hook", layout="center", els=[
  (0, "up",  '<div class="mono">Exam favourite · how many litres?</div>', None, ""),
  (0, "pen", '<div class="pen huge">tank: 60 cm × 30 cm × 40 cm</div>', "A fish tank", ""),
  (1, "stamp", '<div class="tag">72 000 litres? No.</div>', "seventy two thousand litres", ""),
  (2, "up",  '<div class="big gap">' + hl('V = Ah') + '</div>', "volume of prisms", ""),]))

SCENES.append(dict(padtop=120, beats=[
    "Volume is the space inside a solid, measured in cubic units, like cubic centimetres.",
    "For any prism, the cross section is the same all the way along. So the volume is the area of that cross section, times the length or height. V equals A h.",
    "A rectangular box is just length times width times height.",
    "A cylinder is a prism with a circle for its cross section. So its volume is pi r squared, times h."],
  label="Prisms and cylinders", els=[
  (0, "up",  '<div class="mono">Volume = space inside (cm³, m³)</div>', None, ""),
  (1, "pen", '<div class="wl">' + num(1) + '<span class="pen">prism: ' + hl('V = Ah') + '</span></div>', "V equals A h", ""),
  (1, "up",  '<div class="sm">A = area of the cross-section</div>', "area of that cross section", ""),
  (2, "pen", '<div class="wl">' + num(2) + '<span class="pen">box: V = lwh</span></div>', "A rectangular box", ""),
  (3, "pen", '<div class="wl">' + num(3) + '<span class="pen">cylinder: ' + hl('V = πr²h') + '</span></div>', "So its volume", ""),]))

SCENES.append(dict(padtop=110, beats=[
    "Now the pointy solids. A pyramid or a cone that comes to a point holds exactly one third of the prism with the same base and height.",
    "So a pyramid is one third, times the base area, times the height. A square pyramid with a square base of side six metres and a height of four metres holds a third of thirty six times four, which is forty eight cubic metres.",
    "A cone is one third pi r squared h.",
    "And a sphere is four thirds pi r cubed. Half of that is a hemisphere."],
  label="Pyramids, cones and spheres", els=[
  (0, "up",  '<div class="mono">Pointy solids = ⅓ of the prism</div>', None, ""),
  (1, "pen", '<div class="wl">' + num(1) + '<span class="pen">pyramid: V = ⅓ × base area × h</span></div>', "So a pyramid is", ""),
  (1, "up",  '<div class="sm">⅓ × 6² × 4 = 48 m³</div>', "square base of side six metres", ""),
  (2, "pen", '<div class="wl">' + num(2) + '<span class="pen">cone: ' + hl('V = ⅓πr²h') + '</span></div>', "A cone is", ""),
  (3, "pen", '<div class="wl">' + num(3) + '<span class="pen">sphere: ' + hl('V = ' + frac('4', '3') + 'πr³') + '</span></div>', "a sphere is", ""),]))

SCENES.append(dict(padtop=120, beats=[
    "Capacity is how much a container holds, in millilitres and litres. Here's the link to volume.",
    "One cubic centimetre holds exactly one millilitre.",
    "A ten centimetre cube is ten times ten times ten, which is one thousand cubic centimetres. That's one litre.",
    "And one cubic metre is one thousand litres, also called a kilolitre."],
  label="Volume to capacity", els=[
  (0, "up",  '<div class="mono">Capacity = how much it holds (mL, L, kL)</div>', None, ""),
  (1, "pen", '<div class="wl">' + num(1) + '<span class="pen">' + hl('1 cm³ = 1 mL') + '</span></div>', "One cubic centimetre", ""),
  (2, "pen", '<div class="wl">' + num(2) + '<span class="pen">10 × 10 × 10 = 1000 cm³ = 1 L</span></div>', "A ten centimetre cube", ""),
  (3, "pen", '<div class="wl">' + num(3) + '<span class="pen">' + hl('1 m³ = 1000 L = 1 kL') + '</span></div>', "one cubic metre", ""),]))

SCENES.append(dict(padtop=110, beats=[
    "Let's try one. A cylindrical rainwater tank has radius one point two metres and height two metres. How many litres does it hold?",
    "Volume is pi r squared h. Pi times one point two squared, times two.",
    "One point two squared is one point four four, times two is two point eight eight. So it's two point eight eight pi, about nine point zero five cubic metres.",
    "Each cubic metre is a thousand litres, so multiply the unrounded volume by a thousand. That's about nine thousand and forty eight litres."],
  label="Example 1", right=TANK, right_beat=0, right_at="rainwater tank", els=[
  (0, "up",  '<div class="mono">Example 1 · cylinder to litres</div>', None, ""),
  (1, "pen", '<div class="wl">' + num(1) + '<span class="pen">V = π × 1.2² × 2</span></div>', "Volume is pi r squared h", ""),
  (2, "pen", '<div class="wl">' + num(2) + '<span class="pen">= 2.88π ≈ 9.05 m³</span></div>', "two point eight eight pi", ""),
  (3, "pen", '<div class="wl">' + num(3) + '<span class="pen">2.88π × 1000 ≈ ' + hl('9048 L') + '</span></div>', "multiply the unrounded volume", ""),]))

SCENES.append(dict(padtop=100, beats=[
    "Now a composite solid. An ice cream cone has radius three centimetres and height ten centimetres, filled to the top, with a hemisphere of ice cream on top. Find the volume of ice cream.",
    "Split it into the cone and the hemisphere. The cone is one third pi r squared h. A third of pi times nine times ten is thirty pi.",
    "The hemisphere is half of four thirds pi r cubed. That's two thirds of pi times twenty seven, which is eighteen pi.",
    "Total, forty eight pi, about one hundred and fifty point eight cubic centimetres. And since one cubic centimetre is one millilitre, that's about one hundred and fifty point eight millilitres."],
  label="Example 2", right=ICE, right_beat=0, right_at="ice cream cone", els=[
  (0, "up",  '<div class="mono">Example 2 · composite solid</div>', None, ""),
  (1, "pen", '<div class="wl">' + num(1) + '<span class="pen">cone: ⅓ × π × 3² × 10 = 30π</span></div>', "The cone is", ""),
  (2, "pen", '<div class="wl">' + num(2) + '<span class="pen">hemisphere: ½ × ' + frac('4', '3') + ' × π × 3³ = 18π</span></div>', "The hemisphere is", ""),
  (3, "pen", '<div class="wl">' + num(3) + '<span class="pen">V = 48π ≈ 150.80 cm³</span></div>', "Total, forty eight pi", ""),
  (3, "pen", '<div class="wl">' + num(4) + '<span class="pen">≈ ' + hl('150.8 mL') + '</span></div>', "that's about one hundred", ""),]))

SCENES.append(dict(padtop=120, beats=[
    "Now back to the fish tank. Sixty by thirty by forty centimetres.",
    "Volume is length times width times height. Sixty times thirty times forty is seventy two thousand cubic centimetres.",
    "That's cubic centimetres, not litres. One litre is a thousand cubic centimetres, so divide by a thousand.",
    "The tank holds seventy two litres. Always check your units before you write the answer."],
  label="Back to the hook", els=[
  (0, "up",  '<div class="mono">Back to the hook · cm³ to litres</div>', None, ""),
  (1, "pen", '<div class="wl">' + num(1) + '<span class="pen">V = 60 × 30 × 40 = 72 000 cm³</span></div>', "Sixty times thirty", ""),
  (2, "pen", '<div class="wl">' + num(2) + '<span class="pen">72 000 ÷ 1000</span></div>', "divide by a thousand", ""),
  (3, "stamp", '<div class="answer">' + hl('72 L') + '</div>', "seventy two litres", ""),]))

SCENES.append(dict(padtop=120, beats=[
    "Now, the mistakes that cost marks.",
    "Mistake one. Forgetting the one third for a cone. For a cone with radius three and height ten, pi times nine times ten gives ninety pi, about two hundred and eighty two point seven four cubic centimetres.",
    "That's the cylinder. The cone is one third of it, thirty pi, about ninety four point two five cubic centimetres.",
    "Mistake two. Converting cubic units like ordinary ones. A metre is a hundred centimetres, so students write one cubic metre equals one hundred cubic centimetres.",
    "But a cubic metre is a hundred by a hundred by a hundred centimetres. That's one million cubic centimetres, which is one thousand litres."],
  label="Mistakes that cost marks", layout="mistakes", els=[
  (0, "up",  '<div class="mid mr">Mistakes that cost marks</div>', None, ""),
  (1, "up",  '<div class="mono gap">Mistake 1 · forgetting the ⅓</div>', None, ""),
  (1, "pen", '<div class="mrow"><div class="wrong">' + CROSS + '<span class="pen">' + strike('V = π × 3² × 10 ≈ 282.74 cm³') + '</span></div></div>', "pi times nine times ten", ""),
  (2, "pen", '<div class="mrow"><div class="right">' + TICK + '<span class="pen">V = ⅓ × π × 3² × 10 ≈ 94.25 cm³</span></div></div>', "The cone is one third", ""),
  (3, "up",  '<div class="mono gap">Mistake 2 · cubic unit conversions</div>', None, ""),
  (3, "pen", '<div class="mrow"><div class="wrong">' + CROSS + '<span class="pen">' + strike('1 m³ = 100 cm³') + '</span></div></div>', "students write", ""),
  (4, "pen", '<div class="mrow"><div class="right">' + TICK + '<span class="pen">1 m³ = 100³ cm³ = 1 000 000 cm³ = 1000 L</span></div></div>', "one million cubic centimetres", ""),]))

SCENES.append(dict(padtop=40, beats=[
    "Here's an exam style question to finish. A hemispherical bowl has an inside radius of nine centimetres and is full of water. Find how many litres it holds, to two decimal places. The water is then poured into a cylindrical jug of radius six centimetres. How deep is the water?",
    "Pause the video and have a go first.",
    "Welcome back. The bowl is half a sphere, so half of four thirds pi r cubed. That's two thirds of pi times nine cubed.",
    "Nine cubed is seven hundred and twenty nine. Two thirds of that is four hundred and eighty six. So the volume is four hundred and eighty six pi, about one thousand five hundred and twenty six point eight one cubic centimetres.",
    "That's about one thousand five hundred and twenty six point eight one millilitres, or about one point five three litres.",
    "In the jug, the same volume is a cylinder. Pi times six squared times the depth, h, equals four hundred and eighty six pi.",
    "Thirty six pi h equals four hundred and eighty six pi. Divide both sides by thirty six pi, and h is thirteen point five centimetres."],
  label="Exam-style question", pause=1, els=[
  (0, "up",  '<div class="qbox"><span class="tag small">Exam-style</span><span class="qtext">A hemispherical bowl, inside radius 9 cm, is full of water. How many litres (2 d.p.)? Poured into a cylindrical jug of radius 6 cm, how deep is the water?</span></div>', None, ""),
  (2, "pen", '<div class="wl s">' + num(1) + '<span class="pen">V = ½ × ' + frac('4', '3') + ' × π × 9³</span></div>', "half of four thirds", ""),
  (3, "pen", '<div class="wl s">' + num(2) + '<span class="pen">= 486π ≈ 1526.81 cm³</span></div>', "So the volume is", ""),
  (4, "pen", '<div class="wl s">' + num(3) + '<span class="pen">≈ 1526.81 mL ≈ ' + hl('1.53 L') + '</span></div>', "one point five three litres", ""),
  (5, "pen", '<div class="wl s">' + num(4) + '<span class="pen">π × 6² × h = 486π</span></div>', "Pi times six squared", ""),
  (6, "pen", '<div class="wl s">' + num(5) + '<span class="pen">36πh = 486π ⇒</span><span class="pen ans">' + hl('h = 13.5 cm') + '</span></div>', "Divide both sides", ""),]))

SCENES.append(dict(padtop=170, beats=[
    "So, volume in one line. Prisms and cylinders are cross section times height. Pyramids and cones are one third of that. Spheres are four thirds pi r cubed. Then one cubic centimetre is one millilitre, and one cubic metre is a thousand litres.",
    "Next in the playlist is similar figures and scale factors, where you'll see what happens to volume when a solid is scaled up.",
    "And if you want more practice questions like these, the Show Your Working study guide for your course is linked below. See you in the next one."],
  label="Summary", layout="center", els=[
  (0, "up",  '<div class="big">' + hl('V = Ah') + '</div>', None, ""),
  (0, "up",  '<div class="srow"><span class="eq">pointy</span><span class="sm">⅓ × base area × h</span></div>', "one third of that", ""),
  (0, "up",  '<div class="srow"><span class="eq">sphere</span><span class="sm">' + frac('4', '3') + 'πr³</span></div>', "Spheres are", ""),
  (0, "up",  '<div class="srow"><span class="eq pn">capacity</span><span class="sm">1 cm³ = 1 mL · 1 m³ = 1000 L</span></div>', "one millilitre", ""),
  (1, "stamp", '<div class="tag gap">Next up: Similar figures and scale factors →</div>', None, ""),]))

# --- packaging -------------------------------------------------------------
YT = dict(
    title="Volume and Capacity: 5 Solids, 1 Conversion",
    hook="How to find volume and capacity: V = Ah for prisms, πr²h for cylinders, ⅓ for pyramids and cones, 4/3 πr³ for spheres, and how to convert cm³ to mL and litres and m³ to litres. Worked examples and an exam-style question.",
    chapters=["How many litres in a fish tank?", "Prisms and cylinders: V = Ah", "Pyramids, cones and spheres",
              "Volume to capacity: cm³, mL and litres", "Example 1: cylindrical tank in litres", "Example 2: composite solid (ice cream cone)",
              "Back to the hook: the fish tank", "Common mistakes that cost marks", "Exam-style question: bowl and jug", "Summary"],
    covered=["Volume of prisms and cylinders: V = Ah, V = πr²h",
             "Pyramids and cones (⅓ × base × height) and spheres (4/3 πr³)",
             "Composite solids: add the volumes of the parts",
             "Capacity: 1 cm³ = 1 mL, 1000 cm³ = 1 L, 1 m³ = 1000 L",
             "Using a volume to find an unknown depth"],
    assumes="area of circles, rectangles and triangles",
    problems=[(0, "How many litres does a 60 cm × 30 cm × 40 cm fish tank hold?"),
              (4, "How many litres does a cylindrical tank of radius 1.2 m and height 2 m hold?"),
              (5, "Find the volume of a cone (r = 3 cm, h = 10 cm) topped with a hemisphere of ice cream."),
              (8, "A hemispherical bowl (r = 9 cm) is poured into a cylindrical jug (r = 6 cm). Find the litres and the depth.")],
    tags=["volume", "volume and capacity", "volume of a cylinder", "volume of a cone", "volume of a sphere",
          "volume of a pyramid", "cm3 to litres", "capacity", "general maths", "measurement"],
    hashtags=["maths", "volume", "geometry"],
)
THUMB = dict(title_a="VOLUME AND", title_b="CAPACITY", pen="60 × 30 × 40 cm",
             head="HOW MANY <span class=\"hlwrap\">LITRES?<b></b></span>",
             stamp_big="÷ 1000", stamp_small="cm³ → L")
SHORTS = [dict(title="72 000 litres in a fish tank? Check your units", scenes=[0, 6],
               caption_hook="72 000 litres? That's a swimming pool.")]
