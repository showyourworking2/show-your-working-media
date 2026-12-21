"""Latitude, longitude and distances on Earth (EAR01)."""
import math
from lib import table, TICK, CROSS, hl, strike, frac, num

ID = "EAR01"
TITLE = "Latitude, longitude and distances on Earth"
FOOTER = "Measurement & geometry"

GHOST = '<span class="num ghost"></span>'


def globe(gid, w, h, tilt=-20, mid=0, paths=(), points=(), radii=()):
    """Globe seen from latitude `tilt`, longitude `mid` (degrees). Outline, poles' axis and equator are faint.
    paths: [(cls, [(lat, lon), ...])] curves on the surface. points: [(lat, lon, label, anchor, dy)].
    radii: [(lat, lon)] lines from the centre of the Earth."""
    R, cx, cy = min(w, h) * 0.39, w / 2, h / 2
    t = math.radians(tilt)

    def P(lat, lon):
        a, b = math.radians(lat), math.radians(lon - mid)
        return cx + R * math.cos(a) * math.sin(b), cy - R * (math.sin(a) * math.cos(t) - math.cos(a) * math.cos(b) * math.sin(t))
    line = lambda pts: "M" + " L".join(f"{x:.1f},{y:.1f}" for x, y in pts)
    out = [f'<svg id="{gid}" class="graph" width="{w}" height="{h}" viewBox="0 0 {w} {h}">',
           f'<rect x="1.5" y="1.5" width="{w-3}" height="{h-3}" rx="18" class="gbox"/>',
           f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{R:.1f}" class="curve ink draw" fill="none" pathLength="1"/>',
           f'<path d="{line([P(0, mid + k) for k in range(-90, 91, 3)])}" class="axis" fill="none" stroke-dasharray="10 10"/>']
    ex, ey = P(0, mid - 90)
    out.append(f'<text x="{ex+14:.1f}" y="{ey+(-14 if tilt > 0 else 34):.1f}" class="glab">equator</text>')
    for cls, ends in paths:
        out.append(f'<path d="{line([P(*q) for q in ends])}" class="curve {cls} draw" pathLength="1"/>')
    for q in radii:
        x, y = P(*q)
        out.append(f'<path d="M{cx:.1f},{cy:.1f} L{x:.1f},{y:.1f}" class="curve ink draw" pathLength="1" style="stroke-width:4"/>')
    if radii:
        out.append(f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="7" class="pt pop"/>')
    for (la, lo, s, anc, dy) in points:
        x, y = P(la, lo)
        out.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="11" class="pt pop"/>')
        dx = {"start": 20, "end": -20, "middle": 0}[anc]
        out.append(f'<text x="{x+dx:.1f}" y="{y+dy:.1f}" class="glab pop" text-anchor="{anc}">{s}</text>')
    out.append("</svg>")
    return "".join(out)


along = lambda lat, a, b: [(lat, a + (b - a) * k / 60) for k in range(61)]      # part of a parallel
merid = lambda lon, a, b: [(a + (b - a) * k / 60, lon) for k in range(61)]      # part of a meridian

SCENES = []
SCENES.append(dict(padtop=130, beats=[
    "Adelaide and Canberra are both at about thirty five degrees south. They're ten degrees of longitude apart. How far is it along that line of latitude?",
    "One degree on the Earth is about one hundred and eleven kilometres. So ten degrees is about eleven hundred, right? Wrong! You'd be out by two hundred kilometres.",
    "That shortcut works going north to south. Going east to west, you need one extra step. Let's find it."],
  label="The hook", layout="center", els=[
  (0, "up",  '<div class="mono">Adelaide 35° S, 139° E · Canberra 35° S, 149° E</div>', None, ""),
  (0, "pen", '<div class="pen huge">10° apart. How far?</div>', "ten degrees of longitude", ""),
  (1, "pen", '<div class="pen mr">' + strike('10 × 111.2 = 1112 km') + '</div>', "about eleven hundred", ""),
  (1, "stamp", '<div class="tag">Out by 200 km</div>', "out by two hundred", ""),
  (2, "up",  '<div class="big gap">' + hl('one extra step') + '</div>', "one extra step", ""),]))

SCENES.append(dict(padtop=90, beats=[
    "First, how do you say where a place is? Latitude is how far north or south of the equator. It runs from zero at the equator to ninety degrees at the poles.",
    "Longitude is how far east or west of the prime meridian, the line through Greenwich in London. It runs from zero to one hundred and eighty degrees.",
    "Latitude always goes first. Townsville is about nineteen degrees south, one hundred and forty seven degrees east.",
    "Now, a great circle is the biggest circle you can draw on the Earth. Its centre is the centre of the Earth. The equator is one. And every meridian, the lines running pole to pole, is half of one.",
    "The other lines of latitude are smaller circles. They shrink as you get closer to the poles. That's what caught us out."],
  label="Latitude and longitude", right=globe("g1", 600, 600, tilt=20, mid=0,
      paths=[("blue", merid(25, -70, 90)), ("maroon", along(45, -90, 90))]), right_beat=3, right_at="a great circle", els=[
  (0, "pen", '<div class="wl s"><span class="pen">latitude: ' + hl('N or S') + ' of the equator</span></div>', "Latitude is", ""),
  (1, "pen", '<div class="wl s"><span class="pen">longitude: ' + hl('E or W') + ' of Greenwich</span></div>', "Longitude is", ""),
  (2, "up",  '<div class="sm">Townsville: 19° S, 147° E</div>', "Townsville is", ""),
  (3, "pen", '<div class="wl s"><span class="pen pn">meridian = half a great circle</span></div>', "every meridian", ""),
  (4, "pen", '<div class="wl s"><span class="pen mr">parallel = a smaller circle</span></div>', "smaller circles", ""),]))

SCENES.append(dict(padtop=90, beats=[
    "Start with north to south, because that's a great circle. Take the radius of the Earth as six thousand, three hundred and seventy one kilometres.",
    "The distance around is two pi times the radius. There are three hundred and sixty degrees, so one degree is that divided by three hundred and sixty. About one hundred and eleven point two kilometres.",
    "So here's the rule. Distance equals one hundred and eleven point two, times the angle between the two places. We call that the angular distance.",
    "If your exam gives you a different radius, like six thousand four hundred, use the one it gives you. Angle over three hundred and sixty, times two pi r."],
  label="How far is one degree?", els=[
  (0, "up",  '<div class="mono">Great circle · radius 6371 km</div>', None, ""),
  (1, "pen", '<div class="wl"><span class="pen">1° = ' + frac('2π × 6371', '360') + ' ≈ ' + hl('111.2 km') + '</span></div>', "one degree is", ""),
  (2, "pen", '<div class="pen huge">D = 111.2 × angle</div>', "Distance equals", ""),
  (2, "up",  '<div class="mono">angle = angular distance, in degrees</div>', "the angular distance", ""),
  (3, "pen", '<div class="wl s"><span class="pen">or D = ' + frac('angle', '360') + ' × 2πr, with the r you\'re given</span></div>', "Angle over", ""),]))

SCENES.append(dict(padtop=80, beats=[
    "Let's use it. Townsville is at nineteen degrees south, and Hobart is at forty three degrees south. They're both on longitude one hundred and forty seven degrees east. How far apart are they?",
    "Same longitude, so they're on the same meridian. That's a great circle, so the simple rule works.",
    "Both are south, on the same side of the equator. So subtract. Forty three take away nineteen is twenty four degrees.",
    "One hundred and eleven point two, times twenty four, is two thousand, six hundred and sixty eight point eight. So about two thousand, six hundred and sixty nine kilometres."],
  label="Example 1: same side of the equator", right=globe("g3", 600, 600, tilt=-20, mid=135,
      paths=[("blue", merid(147, -90, 75)), ("maroon", merid(147, -43, -19))], points=[(-19, 147, "19° S", "start", 8), (-43, 147, "43° S", "start", 8)]), right_beat=1, right_at="on the same meridian", els=[
  (0, "up",  '<div class="mono">Example 1 · Townsville to Hobart</div>', None, ""),
  (0, "up",  '<div class="sm">(19° S, 147° E) and (43° S, 147° E)</div>', "They're both on", ""),
  (2, "pen", '<div class="wl s">' + num(1) + '<span class="pen">same side: 43° − 19° = ' + hl('24°') + '</span></div>', "So subtract", ""),
  (3, "pen", '<div class="wl s">' + num(2) + '<span class="pen">D = 111.2 × 24 = 2668.8</span></div>', "One hundred and eleven", ""),
  (3, "stamp", '<div class="answer">≈ 2669 km</div>', "about two thousand", ""),]))

SCENES.append(dict(padtop=80, beats=[
    "Now go over the equator. Darwin is at twelve degrees south. Yamaguchi, in Japan, is at thirty four degrees north. Both are on about one hundred and thirty one degrees east.",
    "One is south and one is north. So you go twelve degrees up to the equator, then another thirty four past it. Add them. Forty six degrees.",
    "One hundred and eleven point two, times forty six, is five thousand, one hundred and fifteen point two kilometres.",
    "So here's the pattern. Same side of the equator, subtract. Opposite sides, add. East and west work the same way for longitude.",
    "One catch with longitude. If adding gives more than one hundred and eighty degrees, the short way is around the other side. So take it from three hundred and sixty."],
  label="Example 2: across the equator", right=globe("g4", 600, 600, tilt=8, mid=118,
      paths=[("blue", merid(131, -80, 90)), ("maroon", merid(131, -12, 34))], points=[(34, 131, "34° N", "start", 8), (-12, 131, "12° S", "start", 24)]), right_beat=1, right_at="So you go twelve", els=[
  (0, "up",  '<div class="mono">Example 2 · Darwin to Yamaguchi</div>', None, ""),
  (0, "up",  '<div class="sm">(12° S, 131° E) and (34° N, 131° E)</div>', "Both are on", ""),
  (1, "pen", '<div class="wl s">' + num(1) + '<span class="pen">opposite sides: 12° + 34° = ' + hl('46°') + '</span></div>', "Add them", ""),
  (2, "pen", '<div class="wl s">' + num(2) + '<span class="pen">D = 111.2 × 46 = 5115.2 km</span></div>', "One hundred and eleven", ""),
  (3, "up",  '<div class="res s">' + TICK + '<span class="sm">same side: subtract · opposite: add</span></div>', "Same side of", ""),
  (4, "up",  '<div class="sm">longitude over 180°? Take it from 360°.</div>', "more than one hundred and eighty", ""),]))

SCENES.append(dict(padtop=70, beats=[
    "Back to Adelaide and Canberra. Same latitude, so we're moving along a parallel. And that circle is smaller than the equator.",
    "How much smaller? Go straight across from Adelaide to the Earth's axis. That's the small radius. By right-angled trig, it's the Earth's radius, times cos of the latitude. So each degree gets multiplied by cos of the latitude too.",
    "That's the extra step. Distance equals one hundred and eleven point two, times cos of the latitude, times the difference in longitude.",
    "The difference in longitude is one hundred and forty nine take away one hundred and thirty nine. Ten degrees.",
    "So it's one hundred and eleven point two, times cos thirty five degrees, times ten. That's about nine hundred and eleven kilometres.",
    "Not eleven hundred! And on the equator, cos of zero is one, so you're back to the simple rule."],
  label="Back to the hook: along a parallel", right=globe("g5", 600, 600, tilt=-25, mid=144,
      paths=[("blue", along(-35, 54, 234)), ("maroon", along(-35, 139, 149))], points=[(-35, 139, "A", "end", -14), (-35, 149, "C", "start", -14)]), right_beat=0, right_at="moving along a parallel", els=[
  (0, "up",  '<div class="mono">Adelaide 139° E · Canberra 149° E · both 35° S</div>', None, ""),
  (1, "pen", '<div class="wl s"><span class="pen">small radius = r × cos(latitude)</span></div>', "That's the small radius", ""),
  (2, "pen", '<div class="wl s"><span class="pen">' + hl('D = 111.2 × cos(latitude) × angle') + '</span></div>', "Distance equals", ""),
  (3, "pen", '<div class="wl s">' + num(1) + '<span class="pen">angle = 149° − 139° = 10°</span></div>', "one hundred and forty nine", ""),
  (4, "pen", '<div class="wl s">' + num(2) + '<span class="pen">D = 111.2 × cos 35° × 10</span></div>', "So it's one hundred", ""),
  (4, "stamp", '<div class="answer">' + hl('≈ 911 km') + '</div>', "nine hundred and eleven", ""),]))

SCENES.append(dict(padtop=120, beats=[
    "Now, the mistakes that cost marks.",
    "Mistake one. Subtracting when the places are on opposite sides of the equator. Thirty four take away twelve is twenty two.",
    "Check the letters. South and north are different, so add. Forty six degrees. Same letters, subtract.",
    "Mistake two. Your calculator is in radians. Then cos thirty five comes out negative, and so does your distance.",
    "A distance can't be negative. Switch to degrees before you start. Cos of thirty five degrees is about zero point eight one nine."],
  label="Mistakes that cost marks", layout="mistakes", els=[
  (0, "up",  '<div class="mid mr">Mistakes that cost marks</div>', None, ""),
  (1, "up",  '<div class="mono gap">Mistake 1 · 12° S and 34° N</div>', None, ""),
  (1, "pen", '<div class="mrow"><div class="wrong">' + CROSS + '<span class="pen">' + strike('34° − 12° = 22°') + '</span></div></div>', "Thirty four take away", ""),
  (2, "pen", '<div class="mrow"><div class="right">' + TICK + '<span class="pen">12° + 34° = 46°</span></div></div>', "so add", ""),
  (3, "up",  '<div class="mono gap">Mistake 2 · calculator in radians</div>', None, ""),
  (3, "pen", '<div class="mrow"><div class="wrong">' + CROSS + '<span class="pen">' + strike('cos 35 ≈ −0.904') + '</span></div></div>', "Then cos thirty five", ""),
  (4, "pen", '<div class="mrow"><div class="right">' + TICK + '<span class="pen">cos 35° ≈ 0.819</span></div></div>', "Cos of thirty five degrees", ""),]))

SCENES.append(dict(padtop=30, beats=[
    "Here's an exam style question to finish. A is at twenty eight degrees south, one hundred and fifty three degrees east. B is at twenty eight degrees south, one hundred and fourteen degrees east. Part a, find the distance from A to B along the parallel. Part b, a plane flies due north from A for four thousand, four hundred and forty eight kilometres. Where does it end up?",
    "Pause the video and have a go first.",
    "Welcome back. Part a. Same latitude, so use the cos rule for parallels. The difference in longitude is one hundred and fifty three take away one hundred and fourteen. Thirty nine degrees.",
    "One hundred and eleven point two, times cos twenty eight degrees, times thirty nine. That's about three thousand, eight hundred and twenty nine kilometres.",
    "Part b. Due north means along a meridian, so no cos this time. Work backwards. Divide the distance by one hundred and eleven point two. That's forty degrees.",
    "Start at twenty eight degrees south, and go forty degrees north. The first twenty eight get you to the equator. That leaves twelve more.",
    "So it's at twelve degrees north. And the longitude hasn't changed. One hundred and fifty three degrees east. Done!"],
  label="Exam-style question", pause=1, els=[
  (0, "up",  '<div class="qbox"><span class="tag small">Exam-style</span><span class="qtext">A is at (28° S, 153° E) and B is at (28° S, 114° E). (a) Find the distance from A to B along the parallel. (b) A plane flies due north from A for 4448 km. Find its new position. (1° on a great circle = 111.2 km)</span></div>', None, ""),
  (2, "pen", '<div class="wl s">' + num("a") + '<span class="pen">angle = 153° − 114° = 39°</span></div>', "The difference in longitude", ""),
  (3, "pen", '<div class="wl s">' + GHOST + '<span class="pen">D = 111.2 × cos 28° × 39 ≈ ' + hl('3829 km') + '</span></div>', "One hundred and eleven", ""),
  (4, "pen", '<div class="wl s">' + num("b") + '<span class="pen">angle = 4448 ÷ 111.2 = 40°</span></div>', "Divide the distance", ""),
  (5, "pen", '<div class="wl s">' + GHOST + '<span class="pen">40° − 28° = 12° past the equator</span></div>', "The first twenty eight", ""),
  (6, "pen", '<div class="wl s">' + GHOST + '<span class="pen">' + hl('(12° N, 153° E)') + '</span></div>', "twelve degrees north", ""),]))

SCENES.append(dict(padtop=140, beats=[
    "So, one degree on a great circle is about one hundred and eleven point two kilometres. Along a meridian, just multiply by the angle. Along a parallel, multiply by cos of the latitude as well. If you're given a radius instead, put the same cos into the two pi r version.",
    "Next in the playlist is time zones, where longitude tells you what time it is on the other side of the world.",
    "And if you want more practice questions like these, the Show Your Working study guide for your course is linked below. See you in the next one."],
  label="Summary", layout="center", els=[
  (0, "up",  '<div class="big">' + hl('1° ≈ 111.2 km') + '</div>', None, ""),
  (0, "up",  '<div class="srow gap"><span class="eq pn">meridian</span><span class="sm">D = 111.2 × angle</span></div>', "Along a meridian", ""),
  (0, "up",  '<div class="srow"><span class="eq mr">parallel</span><span class="sm">D = 111.2 × cos(latitude) × angle</span></div>', "Along a parallel", ""),
  (1, "stamp", '<div class="tag gap">Next up: Time zones, UTC and daylight saving →</div>', None, ""),]))

# --- packaging -------------------------------------------------------------
YT = dict(
    title="Latitude and Longitude: Distances in 3 Examples",
    hook="How to find the distance between two places on Earth using latitude and longitude. Great circles, angular distance, D = 111.2 × angle along a meridian, and D = 111.2 × cos(latitude) × angle along a parallel.",
    chapters=["Adelaide to Canberra: how far?", "Latitude, longitude and great circles", "How far is one degree?",
              "Example 1: Townsville to Hobart", "Example 2: across the equator", "Distance along a parallel of latitude",
              "Common mistakes that cost marks", "Exam-style question: distance and position", "Summary"],
    covered=["Reading a position: latitude first, then longitude",
             "Great circles, meridians and parallels",
             "Where 111.2 km per degree comes from",
             "Angular distance: subtract on the same side, add on opposite sides",
             "Distance along a parallel using cos(latitude)",
             "Working backwards from a distance to a position"],
    assumes="the circumference of a circle and cos on a calculator",
    problems=[(3, "Townsville (19° S, 147° E) and Hobart (43° S, 147° E): how far apart are they?"),
              (4, "Darwin (12° S, 131° E) and Yamaguchi (34° N, 131° E): how far apart are they?"),
              (5, "Adelaide (35° S, 139° E) and Canberra (35° S, 149° E): how far is it along the parallel?"),
              (7, "A (28° S, 153° E) and B (28° S, 114° E): find the distance along the parallel, and the position 4448 km due north of A.")],
    tags=["latitude and longitude", "distance on earth", "great circle", "angular distance", "earth geometry", "111.2 km per degree",
          "parallel of latitude distance", "general maths", "distance between two places on earth"],
    hashtags=["maths", "latitude", "longitude"],
)
THUMB = dict(title_a="LATITUDE", title_b="LONGITUDE", pen="35° S, 10° apart",
             head="NOT<br><span class=\"strike\">1112 KM<b></b></span>",
             stamp_big="× cos", stamp_small="east–west")
SHORTS = [dict(title="Why 10° on the map isn't always 1112 km", scenes=[0, 5],
               caption_hook="1° = 111 km? Not going east to west.")]
