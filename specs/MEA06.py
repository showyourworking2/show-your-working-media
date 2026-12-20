"""Similar figures and scale factors (MEA06)."""
from lib import TICK, CROSS, hl, strike, frac, num

ID = "MEA06"
TITLE = "Similar figures and scale factors"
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


SHADOW = fig("sh1", 620, 460, [
    ("path", "M40,400 L600,400", "ink"),
    ("path", "M90,400 L90,310", "blue"), ("path", "M90,310 L210,400", "maroon"),
    ("path", "M250,400 L250,145", "blue"), ("path", "M250,145 L590,400", "maroon"),
    ("text", 90, 292, "1.8 m"), ("text", 150, 436, "2.4 m"),
    ("text", 222, 278, "h"), ("text", 420, 436, "16 m"), ("text", 470, 60, "not to scale")])

SCENES = []
SCENES.append(dict(padtop=140, beats=[
    "Two jars are exactly the same shape. The big one is twice as tall. The small one holds two hundred and fifty millilitres. How much does the big one hold?",
    "Most students say five hundred millilitres. Twice as tall, twice as much. It's not even close.",
    "By the end of this video you'll use scale factors to find missing lengths, areas and volumes in similar figures, and you'll know exactly how much that big jar holds."],
  label="The hook", layout="center", els=[
  (0, "up",  '<div class="mono">Exam favourite · scale it up</div>', None, ""),
  (0, "pen", '<div class="pen huge">small jar: 250 mL</div>', "The small one holds", ""),
  (0, "pen", '<div class="pen huge">big jar: 2 × as tall</div>', "twice as tall", ""),
  (1, "stamp", '<div class="tag">500 mL? Not even close.</div>', "not even close", ""),
  (2, "up",  '<div class="big gap">' + hl('length k · area k² · volume k³') + '</div>', "lengths, areas and volumes", ""),]))

SCENES.append(dict(padtop=120, beats=[
    "Two figures are similar if one is an enlargement of the other. Same shape, maybe a different size.",
    "That means matching angles are equal, and every pair of matching sides is in the same ratio.",
    "That ratio is the scale factor, k. It's a new length divided by the matching old length.",
    "If k is bigger than one, it's an enlargement. If k is between zero and one, it's a reduction.",
    "For triangles, you only need two pairs of equal angles to know they're similar. The third angle has to match too, because the angles add to one hundred and eighty degrees."],
  label="The idea", els=[
  (0, "up",  '<div class="mono">Similar = same shape, scaled</div>', None, ""),
  (1, "pen", '<div class="wl">' + num(1) + '<span class="pen">matching angles equal</span></div>', "matching angles are equal", ""),
  (1, "pen", '<div class="wl">' + num(2) + '<span class="pen">matching sides in the same ratio</span></div>', "same ratio", ""),
  (2, "pen", '<div class="wl">' + num(3) + '<span class="pen">' + hl('k = ' + frac('new length', 'old length')) + '</span></div>', "It's a new length", ""),
  (3, "up",  '<div class="sm">k &gt; 1 enlargement · 0 &lt; k &lt; 1 reduction</div>', "If k is bigger", ""),
  (4, "pen", '<div class="wl">' + num(4) + '<span class="pen">triangles: 2 equal angles ⇒ similar</span></div>', "two pairs of equal angles", ""),]))

SCENES.append(dict(padtop=100, beats=[
    "Let's try one. A person one point eight metres tall casts a shadow two point four metres long. At the same time, a tree casts a shadow sixteen metres long. How tall is the tree?",
    "The sun's rays hit both at the same angle, and both stand at right angles to the ground. Two equal angles, so the triangles are similar.",
    "Match height with height, and shadow with shadow. The tree's height over one point eight equals sixteen over two point four.",
    "Sixteen over two point four is the scale factor, about six point six seven. Multiply both sides by one point eight.",
    "h equals one point eight times sixteen, divided by two point four. The tree is twelve metres tall."],
  label="Example 1", right=SHADOW, right_beat=0, right_at="casts a shadow", els=[
  (0, "up",  '<div class="mono">Example 1 · shadows</div>', None, ""),
  (1, "up",  '<div class="sm">same sun angle + right angle ⇒ similar</div>', "Two equal angles", ""),
  (2, "pen", '<div class="wl">' + num(1) + '<span class="pen">' + frac('h', '1.8') + ' = ' + frac('16', '2.4') + '</span></div>', "Match height with height", ""),
  (3, "pen", '<div class="wl">' + num(2) + '<span class="pen">k = ' + frac('16', '2.4') + ' ≈ 6.67</span></div>', "is the scale factor", ""),
  (4, "pen", '<div class="wl">' + num(3) + '<span class="pen">h = ' + frac('1.8 × 16', '2.4') + ' = ' + hl('12 m') + '</span></div>', "h equals", ""),]))

SCENES.append(dict(padtop=110, beats=[
    "Now the big idea. Lengths scale by k. But areas and volumes don't.",
    "Picture a one centimetre cube, and double every length. Now each face is two by two, so its area is four times as big. That's k squared.",
    "And the volume is two by two by two, which is eight times as big. That's k cubed.",
    "So if the length scale factor is k, areas multiply by k squared, and volumes multiply by k cubed. This works for any pair of similar figures, not just cubes."],
  label="Length, area, volume", els=[
  (0, "up",  '<div class="mono">Scale factor k for lengths</div>', None, ""),
  (1, "pen", '<div class="wl">' + num(1) + '<span class="pen">1 cm cube → 2 cm cube (k = 2)</span></div>', "double every length", ""),
  (1, "pen", '<div class="wl">' + num(2) + '<span class="pen">face area: 1 → 4 &nbsp;(2²)</span></div>', "four times as big", ""),
  (2, "pen", '<div class="wl">' + num(3) + '<span class="pen">volume: 1 → 8 &nbsp;(2³)</span></div>', "eight times as big", ""),
  (3, "pen", '<div class="wl">' + num(4) + '<span class="pen">' + hl('length × k · area × k² · volume × k³') + '</span></div>', "areas multiply by k squared", ""),]))

SCENES.append(dict(padtop=110, beats=[
    "Next one, going backwards. Two similar triangles have areas of twenty and forty five square centimetres. A side of the small one is six centimetres. Find the matching side of the big one.",
    "Areas scale by k squared. So k squared is forty five over twenty, which is two point two five.",
    "Take the square root to get back to lengths. k is the square root of two point two five, which is one point five.",
    "Now scale the length. Six times one point five is nine centimetres."],
  label="Example 2", els=[
  (0, "up",  '<div class="mono">Example 2 · from areas to lengths</div>', None, ""),
  (0, "pen", '<div class="pen huge">areas 20 cm² and 45 cm²</div>', "areas of twenty", ""),
  (1, "pen", '<div class="wl">' + num(1) + '<span class="pen">k² = ' + frac('45', '20') + ' = 2.25</span></div>', "So k squared", ""),
  (2, "pen", '<div class="wl">' + num(2) + '<span class="pen">k = √2.25 = 1.5</span></div>', "Take the square root", ""),
  (3, "pen", '<div class="wl">' + num(3) + '<span class="pen">side = 6 × 1.5 = ' + hl('9 cm') + '</span></div>', "Six times one point five", ""),]))

SCENES.append(dict(padtop=120, beats=[
    "Now back to the jars. The big jar is twice as tall, so the length scale factor is two.",
    "Capacity is a volume, so it scales by k cubed. Two cubed is eight.",
    "Two hundred and fifty millilitres times eight is two thousand millilitres. That's two litres.",
    "So the jar that's twice as tall holds eight times as much. Not double. Eight times."],
  label="Back to the hook", els=[
  (0, "up",  '<div class="mono">Back to the hook · volume scales by k³</div>', None, ""),
  (0, "pen", '<div class="wl">' + num(1) + '<span class="pen">k = 2</span></div>', "the length scale factor is two", ""),
  (1, "pen", '<div class="wl">' + num(2) + '<span class="pen">k³ = 2³ = 8</span></div>', "Two cubed is eight", ""),
  (2, "pen", '<div class="wl">' + num(3) + '<span class="pen">250 × 8 = 2000 mL</span></div>', "times eight", ""),
  (3, "stamp", '<div class="answer">' + hl('2 litres') + '</div>', "eight times as much", ""),]))

SCENES.append(dict(padtop=120, beats=[
    "Now, the mistakes that cost marks.",
    "Mistake one. Scaling an area by k. A ten by fifteen centimetre photo has an area of one hundred and fifty square centimetres. Enlarge it by a scale factor of three, and students write one hundred and fifty times three, which is four hundred and fifty.",
    "Area scales by k squared, so multiply by nine. That's one thousand three hundred and fifty square centimetres. Check it: thirty times forty five is one thousand three hundred and fifty.",
    "Mistake two. Mismatching the sides. For the tree, writing h over sixteen equals two point four over one point eight gives about twenty one point three three metres.",
    "That compares a height with a shadow. Match height with height, and shadow with shadow, and the tree is twelve metres."],
  label="Mistakes that cost marks", layout="mistakes", els=[
  (0, "up",  '<div class="mid mr">Mistakes that cost marks</div>', None, ""),
  (1, "up",  '<div class="mono gap">Mistake 1 · area scaled by k</div>', None, ""),
  (1, "pen", '<div class="mrow"><div class="wrong">' + CROSS + '<span class="pen">' + strike('150 × 3 = 450 cm²') + '</span></div></div>', "students write", ""),
  (2, "pen", '<div class="mrow"><div class="right">' + TICK + '<span class="pen">150 × 3² = 1350 cm²</span></div></div>', "multiply by nine", ""),
  (3, "up",  '<div class="mono gap">Mistake 2 · mismatched sides</div>', None, ""),
  (3, "pen", '<div class="mrow"><div class="wrong">' + CROSS + '<span class="pen">' + strike(frac('h', '16') + ' = ' + frac('2.4', '1.8') + ' ⇒ h ≈ 21.33 m') + '</span></div></div>', "writing h over sixteen", ""),
  (4, "pen", '<div class="mrow"><div class="right">' + TICK + '<span class="pen">h = 1.8 × 16 ÷ 2.4 = 12 m</span></div></div>', "Match height with height", ""),]))

SCENES.append(dict(padtop=40, beats=[
    "Here's an exam style question to finish. Two similar solids have surface areas of fifty four and one hundred and fifty square centimetres. The smaller one has a volume of eighty one cubic centimetres. Find the volume of the larger one.",
    "Pause the video and have a go first.",
    "Welcome back. You can't go straight from area to volume. Go through the length scale factor first.",
    "Areas scale by k squared, so k squared is one hundred and fifty over fifty four. That simplifies to twenty five over nine.",
    "Square root both. k is five over three.",
    "Volumes scale by k cubed. Five over three, cubed, is one hundred and twenty five over twenty seven.",
    "So the volume is eighty one times one hundred and twenty five over twenty seven. Eighty one over twenty seven is three, and three times one hundred and twenty five is three hundred and seventy five cubic centimetres."],
  label="Exam-style question", pause=1, els=[
  (0, "up",  '<div class="qbox"><span class="tag small">Exam-style</span><span class="qtext">Two similar solids have surface areas 54 cm² and 150 cm². The smaller has volume 81 cm³. Find the volume of the larger.</span></div>', None, ""),
  (2, "up",  '<div class="sm">area → k → volume</div>', "Go through the length scale factor", ""),
  (3, "pen", '<div class="wl s">' + num(1) + '<span class="pen">k² = ' + frac('150', '54') + ' = ' + frac('25', '9') + '</span></div>', "so k squared", ""),
  (4, "pen", '<div class="wl s">' + num(2) + '<span class="pen">k = ' + frac('5', '3') + '</span></div>', "k is five over three", ""),
  (5, "pen", '<div class="wl s">' + num(3) + '<span class="pen">k³ = ' + frac('125', '27') + '</span></div>', "Volumes scale by k cubed", ""),
  (6, "pen", '<div class="wl s">' + num(4) + '<span class="pen">V = 81 × ' + frac('125', '27') + ' = ' + hl('375 cm³') + '</span></div>', "So the volume is", ""),]))

SCENES.append(dict(padtop=170, beats=[
    "So, similar figures in one line. Find the length scale factor k by matching sides. Lengths multiply by k, areas by k squared, and volumes by k cubed. Going backwards, take the square root or the cube root to get k first.",
    "Next in the playlist is scale drawings, maps and building plans, where the scale factor is written as a ratio.",
    "And if you want more practice questions like these, the Show Your Working study guide for your course is linked below. See you in the next one."],
  label="Summary", layout="center", els=[
  (0, "up",  '<div class="big">' + hl('k = new ÷ old') + '</div>', None, ""),
  (0, "up",  '<div class="srow"><span class="eq">length</span><span class="sm">× k</span></div>', "Lengths multiply by k", ""),
  (0, "up",  '<div class="srow"><span class="eq pn">area</span><span class="sm">× k²</span></div>', "areas by k squared", ""),
  (0, "up",  '<div class="srow"><span class="eq mr">volume</span><span class="sm">× k³</span></div>', "volumes by k cubed", ""),
  (1, "stamp", '<div class="tag gap">Next up: Scale drawings, maps and building plans →</div>', None, ""),]))

# --- packaging -------------------------------------------------------------
YT = dict(
    title="Similar Figures: Why 2× Taller Holds 8× More",
    hook="How to use the scale factor in similar figures and similar triangles: find missing lengths, then scale areas by k² and volumes by k³. Worked examples (shadows, areas to lengths) and an exam-style surface area to volume question.",
    chapters=["Twice as tall, how much more?", "The idea: similar figures and the scale factor", "Example 1: similar triangles with shadows",
              "Length k, area k², volume k³", "Example 2: from areas back to lengths", "Back to the hook: the jars",
              "Common mistakes that cost marks", "Exam-style question: area to volume", "Summary"],
    covered=["What makes two figures similar, and similar triangles from two equal angles",
             "The scale factor k = new length ÷ old length",
             "Finding missing lengths with similar triangles",
             "Areas scale by k² and volumes by k³",
             "Working backwards from an area or volume ratio to k"],
    assumes="ratios, square roots and cube roots",
    problems=[(0, "Two similar jars: the big one is twice as tall and the small one holds 250 mL. How much does the big one hold?"),
              (2, "A 1.8 m person casts a 2.4 m shadow when a tree casts a 16 m shadow. How tall is the tree?"),
              (4, "Similar triangles have areas 20 cm² and 45 cm². A side of the small one is 6 cm. Find the matching side."),
              (7, "Similar solids have surface areas 54 cm² and 150 cm². The smaller has volume 81 cm³. Find the larger volume.")],
    tags=["similar figures", "scale factor", "similar triangles", "area scale factor", "volume scale factor",
          "k squared k cubed", "similarity", "shadow problems", "general maths", "measurement"],
    hashtags=["maths", "similarity", "geometry"],
)
THUMB = dict(title_a="SIMILAR", title_b="FIGURES", pen="2 × taller = ?",
             head="IT'S NOT <span class=\"hlwrap\">DOUBLE<b></b></span>",
             stamp_big="k³", stamp_small="volume")
SHORTS = [dict(title="Twice as tall doesn't mean twice as much", scenes=[0, 5],
               caption_hook="Twice as tall. Eight times the volume.")]
