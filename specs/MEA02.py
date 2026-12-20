"""Pythagoras' theorem in 2D and 3D (MEA02)."""
from lib import graph, TICK, CROSS, hl, strike, frac, num, table

ID = "MEA02"
TITLE = "Pythagoras' theorem in 2D and 3D"
FOOTER = "Measurement & geometry"


def fig(gid, w, h, parts):
    """Simple line figure in the graph style. parts: ("line", x1, y1, x2, y2, cls) drawn with the pen wipe,
    ("hidden", x1, y1, x2, y2) dashed and static, ("text", x, y, s)."""
    out = [f'<svg id="{gid}" class="graph" width="{w}" height="{h}" viewBox="0 0 {w} {h}">',
           f'<rect x="1.5" y="1.5" width="{w-3}" height="{h-3}" rx="18" class="gbox"/>']
    for p in parts:
        if p[0] == "line":
            out.append(f'<path d="M{p[1]},{p[2]} L{p[3]},{p[4]}" class="curve {p[5]} draw" pathLength="1"/>')
        elif p[0] == "hidden":
            out.append(f'<line x1="{p[1]}" y1="{p[2]}" x2="{p[3]}" y2="{p[4]}" class="axis" stroke-dasharray="10 10"/>')
        else:
            out.append(f'<text x="{p[1]}" y="{p[2]}" class="glab pop" text-anchor="middle">{p[3]}</text>')
    out.append("</svg>")
    return "".join(out)


TRI = fig("t1", 560, 460, [
    ("line", 110, 380, 450, 380, "ink"), ("line", 110, 380, 110, 120, "ink"), ("line", 110, 120, 450, 380, "blue"),
    ("hidden", 110, 352, 138, 352), ("hidden", 138, 352, 138, 380),
    ("text", 280, 425, "b"), ("text", 80, 260, "a"), ("text", 340, 225, "c (hypotenuse)")])


def box(gid, floor=True, space=True, labs=("80 cm", "60 cm", "45 cm")):
    A, B, C, D = (80, 380), (380, 380), (380, 220), (80, 220)
    A2, B2, C2, D2 = (190, 300), (490, 300), (490, 140), (190, 140)
    L = lambda p, q, c="ink": ("line", p[0], p[1], q[0], q[1], c)
    parts = [L(A, B), L(B, C), L(C, D), L(D, A), L(B, B2), L(C, C2), L(D, D2), L(B2, C2), L(C2, D2),
             ("hidden", A[0], A[1], A2[0], A2[1]), ("hidden", A2[0], A2[1], B2[0], B2[1]), ("hidden", A2[0], A2[1], D2[0], D2[1]),
             ("text", 230, 420, labs[0]), ("text", 490, 360, labs[1]), ("text", 40, 305, labs[2])]
    if floor: parts.append(L(A, B2, "blue"))
    if space: parts.append(L(A, C2, "maroon"))
    return fig(gid, 560, 460, parts)


SCENES = []
SCENES.append(dict(padtop=130, beats=[
    "You've got an umbrella one hundred and five centimetres long, and a box that's eighty by sixty by forty five centimetres. Will it fit?",
    "It won't lie flat on the bottom. But that doesn't mean it won't fit.",
    "By the end of this video you'll use Pythagoras' theorem to find any side of a right angled triangle, and then the longest straight line inside a box."],
  label="The hook", layout="center", els=[
  (0, "up",  '<div class="mono">Exam favourite · will it fit?</div>', None, ""),
  (0, "pen", '<div class="pen huge">105 cm umbrella</div>', "umbrella", ""),
  (0, "pen", '<div class="pen huge">80 × 60 × 45 cm box</div>', "a box", ""),
  (1, "stamp", '<div class="tag">Not flat. But…</div>', "won't lie flat", ""),
  (2, "up",  '<div class="big gap">' + hl('c² = a² + b²') + '</div>', "Pythagoras' theorem", ""),]))

SCENES.append(dict(padtop=110, beats=[
    "Pythagoras' theorem works in any right angled triangle.",
    "The longest side is called the hypotenuse. It's always opposite the right angle. We call it c.",
    "The theorem says c squared equals a squared plus b squared. The square on the hypotenuse equals the sum of the squares on the other two sides.",
    "To find the hypotenuse, add the squares, then take the square root. To find a shorter side, subtract the squares instead."],
  label="The idea", right=TRI, right_beat=1, right_at="hypotenuse", els=[
  (0, "up",  '<div class="mono">Right-angled triangles only</div>', None, ""),
  (1, "pen", '<div class="wl">' + num(1) + '<span class="pen">hypotenuse = longest side, opposite the right angle</span></div>', "The longest side", ""),
  (2, "pen", '<div class="wl">' + num(2) + '<span class="pen">' + hl('c² = a² + b²') + '</span></div>', "c squared equals", ""),
  (3, "pen", '<div class="wl">' + num(3) + '<span class="pen">find c: c = √(a² + b²)</span></div>', "To find the hypotenuse", ""),
  (3, "pen", '<div class="wl">' + num(4) + '<span class="pen">find a: a = √(c² − b²)</span></div>', "subtract the squares", ""),]))

SCENES.append(dict(padtop=120, beats=[
    "Let's try one. A ramp rises one point four metres over a horizontal distance of four point eight metres. How long is the ramp?",
    "The ramp is the sloping side, opposite the right angle, so it's the hypotenuse. We add.",
    "c squared equals four point eight squared, plus one point four squared. That's twenty three point zero four, plus one point nine six, which is twenty five.",
    "The square root of twenty five is five. The ramp is five metres long."],
  label="Example 1", els=[
  (0, "up",  '<div class="mono">Example 1 · find the hypotenuse</div>', None, ""),
  (0, "pen", '<div class="pen huge">rise 1.4 m · run 4.8 m</div>', "A ramp rises", ""),
  (1, "pen", '<div class="wl">' + num(1) + '<span class="pen">ramp = hypotenuse → add</span></div>', "it's the hypotenuse", ""),
  (2, "pen", '<div class="wl">' + num(2) + '<span class="pen">c² = 4.8² + 1.4² = 23.04 + 1.96 = 25</span></div>', "c squared equals", ""),
  (3, "pen", '<div class="wl">' + num(3) + '<span class="pen">c = √25 = ' + hl('5 m') + '</span></div>', "The square root", ""),]))

SCENES.append(dict(padtop=120, beats=[
    "Next one. A five point two metre ladder leans against a wall. Its foot is one point six metres from the wall. How high up the wall does it reach?",
    "This time the ladder is the hypotenuse, and we want a shorter side, the height. So we subtract.",
    "The height squared equals five point two squared, minus one point six squared. That's twenty seven point zero four, minus two point five six, which is twenty four point four eight.",
    "The square root of twenty four point four eight is about four point nine five, to two decimal places. The ladder reaches four point nine five metres up the wall.",
    "Quick check. The height is shorter than the ladder. It has to be, because the hypotenuse is always the longest side."],
  label="Example 2", els=[
  (0, "up",  '<div class="mono">Example 2 · find a shorter side</div>', None, ""),
  (0, "pen", '<div class="pen huge">ladder 5.2 m · foot 1.6 m out</div>', "ladder leans", ""),
  (1, "pen", '<div class="wl">' + num(1) + '<span class="pen">ladder = hypotenuse → subtract</span></div>', "So we subtract", ""),
  (2, "pen", '<div class="wl">' + num(2) + '<span class="pen">h² = 5.2² − 1.6² = 27.04 − 2.56 = 24.48</span></div>', "The height squared", ""),
  (3, "pen", '<div class="wl">' + num(3) + '<span class="pen">h = √24.48 ≈ ' + hl('4.95 m') + '</span></div>', "about four point nine five", ""),
  (4, "up",  '<div class="res">' + TICK + '<span class="sm">4.95 m &lt; 5.2 m · the hypotenuse is longest</span></div>', "Quick check", ""),]))

SCENES.append(dict(padtop=120, beats=[
    "Pythagoras also works backwards. If the sides fit c squared equals a squared plus b squared, the triangle has a right angle.",
    "Is a triangle with sides nine, twelve and fifteen right angled? Always test the longest side as c. Fifteen squared is two hundred and twenty five.",
    "Nine squared plus twelve squared is eighty one plus one hundred and forty four, which is also two hundred and twenty five. They match, so yes, it's right angled.",
    "What about seven, nine and twelve? Seven squared plus nine squared is forty nine plus eighty one, which is one hundred and thirty. But twelve squared is one hundred and forty four. They don't match, so there's no right angle."],
  label="Checking for a right angle", els=[
  (0, "up",  '<div class="mono">The converse · is it right-angled?</div>', None, ""),
  (1, "pen", '<div class="wl">' + num(1) + '<span class="pen">9, 12, 15: 15² = 225</span></div>', "nine, twelve and fifteen", ""),
  (2, "pen", '<div class="wl">' + num(2) + '<span class="pen">9² + 12² = 81 + 144 = 225</span></div>', "Nine squared plus", ""),
  (2, "up",  '<div class="res">' + TICK + '<span class="sm">equal → <b>right-angled</b></span></div>', "so yes", ""),
  (3, "pen", '<div class="wl">' + num(3) + '<span class="pen">7, 9, 12: 49 + 81 = 130 ≠ 144</span></div>', "Seven squared plus", ""),
  (3, "up",  '<div class="res">' + CROSS + '<span class="sm mr">not equal → <b>no right angle</b></span></div>', "there's no right angle", ""),]))

SCENES.append(dict(padtop=100, beats=[
    "Now into three dimensions. The longest straight line inside a box goes from one bottom corner to the opposite top corner. It's called the space diagonal.",
    "Find it in two steps. First, the diagonal across the floor of the box, using the length and the width.",
    "That floor diagonal, together with the height, makes a second right angled triangle. Its hypotenuse is the space diagonal.",
    "Put the two steps together and you get one formula. d squared equals length squared, plus width squared, plus height squared."],
  label="Pythagoras in 3D", right=box("b1", labs=("l", "w", "h")), right_beat=0, right_at="space diagonal", els=[
  (0, "up",  '<div class="mono">3D · the space diagonal</div>', None, ""),
  (1, "pen", '<div class="wl">' + num(1) + '<span class="pen">floor: f² = l² + w²</span></div>', "First, the diagonal", ""),
  (2, "pen", '<div class="wl">' + num(2) + '<span class="pen">space: d² = f² + h²</span></div>', "second right angled triangle", ""),
  (3, "pen", '<div class="wl">' + num(3) + '<span class="pen">' + hl('d² = l² + w² + h²') + '</span></div>', "one formula", ""),]))

SCENES.append(dict(padtop=100, beats=[
    "Now back to the umbrella. The box is eighty by sixty by forty five centimetres.",
    "Across the floor, the diagonal squared is eighty squared plus sixty squared. That's six thousand four hundred, plus three thousand six hundred, which is ten thousand. So the floor diagonal is exactly one hundred centimetres.",
    "The umbrella is one hundred and five, so it won't lie flat.",
    "Now the space diagonal. d squared is ten thousand, plus forty five squared, which is two thousand and twenty five. That's twelve thousand and twenty five.",
    "The square root is about one hundred and nine point seven centimetres. That's longer than the umbrella, so it fits, corner to corner."],
  label="Back to the hook", right=box("b2"), right_beat=1, right_at="Across the floor", els=[
  (0, "up",  '<div class="mono">Back to the hook · 80 × 60 × 45 cm</div>', None, ""),
  (1, "pen", '<div class="wl">' + num(1) + '<span class="pen">f² = 80² + 60² = 10 000, f = 100 cm</span></div>', "Across the floor", ""),
  (2, "up",  '<div class="res">' + CROSS + '<span class="sm mr">105 &gt; 100 · not flat</span></div>', "won't lie flat", ""),
  (3, "pen", '<div class="wl">' + num(2) + '<span class="pen">d² = 10 000 + 45² = 12 025</span></div>', "d squared is", ""),
  (4, "pen", '<div class="wl">' + num(3) + '<span class="pen">d = √12 025 ≈ ' + hl('109.7 cm') + '</span></div>', "about one hundred and nine", ""),
  (4, "up",  '<div class="res">' + TICK + '<span class="sm">109.7 &gt; 105 · <b>it fits</b></span></div>', "so it fits", ""),]))

SCENES.append(dict(padtop=120, beats=[
    "Now, the mistakes that cost marks.",
    "Mistake one. Adding when you should subtract. For the ladder, five point two squared plus one point six squared gives about five point four four metres.",
    "That's longer than the ladder itself, which is impossible. When you know the hypotenuse and want a shorter side, subtract. The answer is four point nine five.",
    "Mistake two. Thinking the square root of a squared plus b squared is just a plus b. For the ramp, four point eight plus one point four is six point two.",
    "You can't split a square root over a plus sign. Square, add, then square root. The ramp is five metres, not six point two."],
  label="Mistakes that cost marks", layout="mistakes", els=[
  (0, "up",  '<div class="mid mr">Mistakes that cost marks</div>', None, ""),
  (1, "up",  '<div class="mono gap">Mistake 1 · adding to find a shorter side</div>', None, ""),
  (1, "pen", '<div class="mrow"><div class="wrong">' + CROSS + '<span class="pen">' + strike('h = √(5.2² + 1.6²) ≈ 5.44 m') + '</span></div></div>', "five point two squared plus", ""),
  (2, "pen", '<div class="mrow"><div class="right">' + TICK + '<span class="pen">h = √(5.2² − 1.6²) ≈ 4.95 m</span></div></div>', "subtract", ""),
  (3, "up",  '<div class="mono gap">Mistake 2 · splitting the square root</div>', None, ""),
  (3, "pen", '<div class="mrow"><div class="wrong">' + CROSS + '<span class="pen">' + strike('√(4.8² + 1.4²) = 4.8 + 1.4 = 6.2') + '</span></div></div>', "is just a plus b", ""),
  (4, "pen", '<div class="mrow"><div class="right">' + TICK + '<span class="pen">√(23.04 + 1.96) = √25 = 5</span></div></div>', "Square, add, then square root", ""),]))

SCENES.append(dict(padtop=20, beats=[
    "Here's an exam style question to finish. A square based pyramid has a base ten metres by ten metres. Each sloping edge, from a base corner up to the top, is thirteen metres long. Find the height of the pyramid.",
    "Pause the video and have a go first.",
    "Welcome back. The top sits directly above the centre of the base. So we need the distance from a corner to the centre first. That's half the diagonal of the base.",
    "The base diagonal squared is ten squared plus ten squared, which is two hundred. Half of the diagonal, squared, is a quarter of that, which is fifty.",
    "Now the height, half the diagonal and the sloping edge make a right angled triangle, with the edge as the hypotenuse. So the height squared is thirteen squared, minus fifty.",
    "That's one hundred and sixty nine minus fifty, which is one hundred and nineteen. The height is the square root of one hundred and nineteen, about ten point nine one metres."],
  label="Exam-style question", pause=1, els=[
  (0, "up",  '<div class="qbox"><span class="tag small">Exam-style</span><span class="qtext">A square-based pyramid has base 10 m × 10 m and sloping edges 13 m. Find its height.</span></div>', None, ""),
  (2, "pen", '<div class="wl s">' + num(1) + '<span class="pen">top is above the centre → need half the diagonal</span></div>', "directly above the centre", ""),
  (3, "pen", '<div class="wl s">' + num(2) + '<span class="pen">diag² = 10² + 10² = 200 → (½ diag)² = 200 ÷ 4 = 50</span></div>', "The base diagonal squared", ""),
  (4, "pen", '<div class="wl s">' + num(3) + '<span class="pen">h² = 13² − 50</span></div>', "So the height squared", ""),
  (5, "pen", '<div class="wl s">' + num(4) + '<span class="pen">h² = 169 − 50 = 119</span></div>', "one hundred and sixty nine", ""),
  (5, "stamp", '<div class="answer">' + hl('h = √119 ≈ 10.91 m') + '</div>', "about ten point nine one", ""),]))

SCENES.append(dict(padtop=170, beats=[
    "So, Pythagoras in one line. c squared equals a squared plus b squared. Add to find the hypotenuse, subtract to find a shorter side, and in a box, add all three squares.",
    "Next in the playlist is perimeter and area, including circles, sectors and composite shapes.",
    "And if you want more practice questions like these, the Show Your Working study guide for your course is linked below. See you in the next one."],
  label="Summary", layout="center", els=[
  (0, "up",  '<div class="big">' + hl('c² = a² + b²') + '</div>', None, ""),
  (0, "up",  '<div class="srow"><span class="eq">c</span><span class="sm">add the squares, then √</span></div>', "Add to find", ""),
  (0, "up",  '<div class="srow"><span class="eq pn">a</span><span class="sm">subtract the squares, then √</span></div>', "subtract to find", ""),
  (0, "up",  '<div class="srow"><span class="eq">3D</span><span class="sm">d² = l² + w² + h²</span></div>', "in a box", ""),
  (1, "stamp", '<div class="tag gap">Next up: Perimeter and area →</div>', None, ""),]))

# --- packaging -------------------------------------------------------------
YT = dict(
    title="Pythagoras in 3D: Will the Umbrella Fit?",
    hook="How to use Pythagoras' theorem c² = a² + b² to find the hypotenuse or a shorter side, check whether a triangle is right-angled, and find the space diagonal of a box and the height of a pyramid in 3D. Worked examples and an exam-style question.",
    chapters=["Will the umbrella fit?", "Pythagoras' theorem: c² = a² + b²", "Example 1: finding the hypotenuse",
              "Example 2: finding a shorter side", "Checking for a right angle", "Pythagoras in 3D: the space diagonal",
              "Back to the hook: it fits", "Common mistakes that cost marks", "Exam-style question: pyramid height", "Summary"],
    covered=["Pythagoras' theorem c² = a² + b² and the hypotenuse",
             "Finding the hypotenuse and finding a shorter side",
             "Using the converse to check for a right angle",
             "The space diagonal of a box, d² = l² + w² + h²",
             "The height of a square-based pyramid"],
    assumes="squares and square roots",
    problems=[(0, "Will a 105 cm umbrella fit in an 80 × 60 × 45 cm box?"),
              (2, "A ramp rises 1.4 m over 4.8 m horizontally. How long is it?"),
              (3, "A 5.2 m ladder has its foot 1.6 m from a wall. How high does it reach?"),
              (4, "Are triangles with sides 9, 12, 15 and 7, 9, 12 right-angled?"),
              (8, "A square-based pyramid has base 10 m × 10 m and sloping edges 13 m. Find its height.")],
    tags=["pythagoras theorem", "pythagoras 3d", "pythagoras theorem 3d", "space diagonal", "find the hypotenuse",
          "find the shorter side", "converse of pythagoras", "pyramid height pythagoras", "general maths", "measurement"],
    hashtags=["maths", "pythagoras", "geometry"],
)
THUMB = dict(title_a="PYTHAGORAS", title_b="IN 3D", pen="80 × 60 × 45 box",
             head="<span class=\"hlwrap\">105 cm<b></b></span> FITS?",
             stamp_big="d²", stamp_small="l²+w²+h²")
SHORTS = [dict(title="Will a 105 cm umbrella fit in this box?", scenes=[0, 6],
               caption_hook="It won't lie flat. Does it still fit?")]
