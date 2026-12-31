"""Building blocks that video specs use to describe on-screen elements (Show Your Working reel style)."""

def graph(gid, w, h, xr, yr, fns, points=(), shade=None, labels=(), axis="x", opens=()):
    """SVG graph. opens: [(x, y)] excluded points (open dots); a label may be (x, y, text) to sit beside a point. fns: [(callable, "ink"|"blue"|"maroon")]. points: [(x, y)]. shade: [(x0, x1)] along the axis.
    labels: [(x, text)] under the x axis."""
    (a, b), (c, d) = xr, yr
    X = lambda x: 30 + (x - a) / (b - a) * (w - 60)
    Y = lambda y: h - 30 - (y - c) / (d - c) * (h - 60)
    out = [f'<svg id="{gid}" class="graph" width="{w}" height="{h}" viewBox="0 0 {w} {h}">',
           f'<rect x="1.5" y="1.5" width="{w-3}" height="{h-3}" rx="18" class="gbox"/>']
    if c <= 0 <= d:
        out.append(f'<line x1="{X(a):.1f}" y1="{Y(0):.1f}" x2="{X(b):.1f}" y2="{Y(0):.1f}" class="axis"/>')
        out.append(f'<text x="{X(b)-6:.1f}" y="{Y(0)-12:.1f}" class="glab" text-anchor="end">{axis}</text>')
    if a <= 0 <= b:
        out.append(f'<line x1="{X(0):.1f}" y1="{Y(c):.1f}" x2="{X(0):.1f}" y2="{Y(d):.1f}" class="axis"/>')
    if shade:
        for (u, v) in shade:
            out.append(f'<line x1="{X(u):.1f}" y1="{Y(0):.1f}" x2="{X(v):.1f}" y2="{Y(0):.1f}" class="shade draw" pathLength="1"/>')
    for fn, cls in fns:
        pts, segs = [], []
        for i in range(301):
            x = a + (b - a) * i / 300
            try:
                y = fn(x)
            except (ValueError, ZeroDivisionError, OverflowError):
                y = None
            if y is not None and c - 0.5 <= y <= d + 0.5:
                pts.append(f"{X(x):.1f},{Y(y):.1f}")
            elif pts:
                segs.append(pts); pts = []
        if pts: segs.append(pts)
        for s in segs:
            out.append(f'<path d="M{" L".join(s)}" class="curve {cls} draw" pathLength="1"/>')
    for (px, py) in points:
        out.append(f'<circle cx="{X(px):.1f}" cy="{Y(py):.1f}" r="11" class="pt pop"/>')
    for (px, py) in opens:
        out.append(f'<circle cx="{X(px):.1f}" cy="{Y(py):.1f}" r="10" class="pt pop" style="fill:#fff;stroke:#7a1f3d;stroke-width:5"/>')
    for lab in labels:
        if len(lab) == 3:
            out.append(f'<text x="{X(lab[0])+20:.1f}" y="{Y(lab[1])-4:.1f}" class="glab pop" text-anchor="start">{lab[2]}</text>')
            continue
        lx, s = lab
        dx = -14 if lx < 0 else 14
        out.append(f'<text x="{X(lx)+dx:.1f}" y="{Y(0)+42:.1f}" class="glab pop" text-anchor="{"end" if lx < 0 else "start"}">{s}</text>')
    out.append("</svg>")
    return "".join(out)

TICK = '<svg class="mark" viewBox="0 0 60 60" width="56" height="56"><path d="M8 32 L24 48 L53 13" class="tickp draw" pathLength="1"/></svg>'
CROSS = '<svg class="mark" viewBox="0 0 60 60" width="56" height="56"><path d="M12 12 L48 48" class="crossp draw" pathLength="1"/><path d="M48 12 L12 48" class="crossp draw" pathLength="1"/></svg>'

def hl(t): return f'<span class="hlwrap"><span class="hlbar"></span>{t}</span>'
def strike(t): return f'<span class="strike">{t}<i></i></span>'
def frac(n, d): return f'<span class="frac"><span class="fn">{n}</span><span class="fd">{d}</span></span>'
def num(n): return f'<span class="num">{n}</span>'
def table(rows, head=True):
    """Simple ruled table; rows = [[cell, ...], ...]."""
    out = ['<table class="tbl">']
    for i, r in enumerate(rows):
        tag = "th" if head and i == 0 else "td"
        out.append("<tr>" + "".join(f"<{tag}>{c}</{tag}>" for c in r) + "</tr>")
    out.append("</table>")
    return "".join(out)

def sector(gid, w, h, theta, r_lab="r", th_lab="θ", arc_lab="", arc="blue", chord=False, cx=None, cy=None, R=None):
    """Circle sector figure (angle theta in radians, measured anticlockwise from the right-hand radius).
    Faint full circle, two radii, the arc in colour `arc`, optional chord (for a segment), labels."""
    import math
    R = R or min(w, h) * 0.36
    cx = cx if cx is not None else w / 2
    cy = cy if cy is not None else h / 2 + (R * 0.35 if theta <= math.pi else 0)
    P = lambda t, r=R: (cx + r * math.cos(t), cy - r * math.sin(t))
    x2, y2 = P(theta)
    big = 1 if theta > math.pi else 0
    out = [f'<svg id="{gid}" class="graph" width="{w}" height="{h}" viewBox="0 0 {w} {h}">',
           f'<rect x="1.5" y="1.5" width="{w-3}" height="{h-3}" rx="18" class="gbox"/>',
           f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{R:.1f}" class="axis" fill="none" stroke-dasharray="10 10"/>',
           f'<path d="M{cx:.1f},{cy:.1f} L{cx+R:.1f},{cy:.1f}" class="curve ink draw" pathLength="1"/>',
           f'<path d="M{cx:.1f},{cy:.1f} L{x2:.1f},{y2:.1f}" class="curve ink draw" pathLength="1"/>',
           f'<path d="M{cx+R:.1f},{cy:.1f} A{R:.1f},{R:.1f} 0 {big} 0 {x2:.1f},{y2:.1f}" class="curve {arc} draw" pathLength="1"/>']
    if chord:
        out.append(f'<path d="M{cx+R:.1f},{cy:.1f} L{x2:.1f},{y2:.1f}" class="curve maroon draw" pathLength="1"/>')
    rr = R * 0.24
    out.append(f'<path d="M{cx+rr:.1f},{cy:.1f} A{rr:.1f},{rr:.1f} 0 {big} 0 {P(theta, rr)[0]:.1f},{P(theta, rr)[1]:.1f}" class="curve ink draw" pathLength="1" style="stroke-width:4"/>')
    lx, ly = P(theta / 2, rr + 34)
    out.append(f'<text x="{lx:.1f}" y="{ly+9:.1f}" class="glab pop" text-anchor="middle">{th_lab}</text>')
    out.append(f'<text x="{cx+R/2:.1f}" y="{cy+38:.1f}" class="glab pop" text-anchor="middle">{r_lab}</text>')
    if arc_lab:
        ax, ay = P(theta / 2, R + 40)
        out.append(f'<text x="{ax:.1f}" y="{ay+9:.1f}" class="glab pop" text-anchor="middle">{arc_lab}</text>')
    out.append(f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="8" class="pt pop"/>')
    out.append("</svg>")
    return "".join(out)

def unit_circle(gid, w, h, theta=None, pt_lab="", th_lab="θ", proj=True, quads=False, ref=False):
    """Unit circle on axes. theta (radians): radius to the point (cos θ, sin θ), angle arc, optional
    projections to the axes, optional ASTC letters in the quadrants, optional reference-angle arc (maroon)."""
    import math
    R = min(w, h) * 0.36
    cx, cy = w / 2, h / 2
    P = lambda t, r=R: (cx + r * math.cos(t), cy - r * math.sin(t))
    out = [f'<svg id="{gid}" class="graph" width="{w}" height="{h}" viewBox="0 0 {w} {h}">',
           f'<rect x="1.5" y="1.5" width="{w-3}" height="{h-3}" rx="18" class="gbox"/>',
           f'<line x1="{cx-R-40:.1f}" y1="{cy:.1f}" x2="{cx+R+40:.1f}" y2="{cy:.1f}" class="axis"/>',
           f'<line x1="{cx:.1f}" y1="{cy+R+40:.1f}" x2="{cx:.1f}" y2="{cy-R-40:.1f}" class="axis"/>',
           f'<text x="{cx+R+36:.1f}" y="{cy-12:.1f}" class="glab" text-anchor="end">x</text>',
           f'<text x="{cx+12:.1f}" y="{cy-R-18:.1f}" class="glab">y</text>',
           f'<text x="{cx+R+6:.1f}" y="{cy+30:.1f}" class="glab">1</text>',
           f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{R:.1f}" class="curve ink draw" pathLength="1"/>']
    if quads:
        d = R * 0.55
        for (sx, sy, s) in ((1, -1, "A"), (-1, -1, "S"), (-1, 1, "T"), (1, 1, "C")):
            out.append(f'<text x="{cx+sx*d:.1f}" y="{cy+sy*d+14:.1f}" class="glab pop" text-anchor="middle" style="font-size:44px;font-weight:700">{s}</text>')
    if theta is not None:
        x2, y2 = P(theta)
        rr = R * 0.2
        big = 1 if (theta % (2 * math.pi)) > math.pi else 0
        ax, ay = P(theta, rr)
        out.append(f'<path d="M{cx+rr:.1f},{cy:.1f} A{rr:.1f},{rr:.1f} 0 {big} 0 {ax:.1f},{ay:.1f}" class="curve ink draw" pathLength="1" style="stroke-width:4"/>')
        out.append(f'<path d="M{cx:.1f},{cy:.1f} L{x2:.1f},{y2:.1f}" class="curve blue draw" pathLength="1"/>')
        if proj:
            out.append(f'<path d="M{x2:.1f},{y2:.1f} L{x2:.1f},{cy:.1f}" class="curve maroon draw" pathLength="1" style="stroke-width:4"/>')
        if ref:
            # reference angle: between the radius and the nearest part of the x axis
            tm = theta % (2 * math.pi)
            base = min((0, math.pi, 2 * math.pi), key=lambda b: abs(tm - b))
            r3 = R * 0.34
            a0, a1 = sorted((base, tm))
            p0, p1 = P(a0, r3), P(a1, r3)
            out.append(f'<path d="M{p0[0]:.1f},{p0[1]:.1f} A{r3:.1f},{r3:.1f} 0 0 0 {p1[0]:.1f},{p1[1]:.1f}" class="curve maroon draw" pathLength="1" style="stroke-width:5"/>')
        lx, ly = P(theta / 2 if theta <= math.pi else theta / 2, rr + 30)
        out.append(f'<text x="{lx:.1f}" y="{ly+9:.1f}" class="glab pop" text-anchor="middle">{th_lab}</text>')
        out.append(f'<circle cx="{x2:.1f}" cy="{y2:.1f}" r="11" class="pt pop"/>')
        if pt_lab:
            tx = x2 + (16 if math.cos(theta) >= 0 else -16)
            ty = y2 + (-16 if math.sin(theta) >= 0 else 40)
            out.append(f'<text x="{tx:.1f}" y="{ty:.1f}" class="glab pop" text-anchor="{"start" if math.cos(theta) >= 0 else "end"}">{pt_lab}</text>')
    out.append("</svg>")
    return "".join(out)

def plot(gid, w, h, xr, yr, points=(), lines=(), xt=(), yt=(), xlab="", ylab="", band=None, tags=(), out_pts=(), card=False):
    """Data plot with a labelled, numbered pair of axes (scatterplots, linear models). Axes sit at the left and bottom.
    points / out_pts: [(x, y)] dots (out_pts in blue, for outliers). lines: [(fn, "ink"|"blue"|"maroon", x0, x1)].
    xt / yt: tick values (number, or (number, "label")). band: (x0, x1) highlighted x range. tags: [(x, y, text, anchor)]
    text placed at data coordinates. card=True: no tick numbers' room, for the three-card layout."""
    (a, b), (c, d) = xr, yr
    L, B, T_, R_ = (56, 52, 20, 20) if card else (104, 92, 30, 34)
    X = lambda x: L + (x - a) / (b - a) * (w - L - R_)
    Y = lambda y: h - B - (y - c) / (d - c) * (h - B - T_)
    out = [f'<svg id="{gid}" class="graph" width="{w}" height="{h}" viewBox="0 0 {w} {h}">',
           f'<rect x="1.5" y="1.5" width="{w-3}" height="{h-3}" rx="18" class="gbox"/>']
    if band:
        out.append(f'<rect x="{X(band[0]):.1f}" y="{T_}" width="{X(band[1]) - X(band[0]):.1f}" height="{h - B - T_}" fill="#F6D96B" fill-opacity=".45"/>')
    out.append(f'<line x1="{L}" y1="{h-B}" x2="{w-R_}" y2="{h-B}" class="axis"/>')
    out.append(f'<line x1="{L}" y1="{h-B}" x2="{L}" y2="{T_}" class="axis"/>')
    for t in xt:
        v, s = t if isinstance(t, tuple) else (t, f"{t:g}")
        out.append(f'<line x1="{X(v):.1f}" y1="{h-B}" x2="{X(v):.1f}" y2="{h-B+8}" class="axis"/>')
        out.append(f'<text x="{X(v):.1f}" y="{h-B+34}" class="glab" text-anchor="middle">{s}</text>')
    for t in yt:
        v, s = t if isinstance(t, tuple) else (t, f"{t:g}")
        out.append(f'<line x1="{L-8}" y1="{Y(v):.1f}" x2="{L}" y2="{Y(v):.1f}" class="axis"/>')
        out.append(f'<text x="{L-14}" y="{Y(v)+8:.1f}" class="glab" text-anchor="end">{s}</text>')
    if xlab:
        out.append(f'<text x="{(L+w-R_)/2:.1f}" y="{h-16}" class="glab" text-anchor="middle">{xlab}</text>')
    if ylab:
        yy = (h - B + T_) / 2
        out.append(f'<text x="30" y="{yy:.1f}" class="glab" text-anchor="middle" transform="rotate(-90 30 {yy:.1f})">{ylab}</text>')
    for fn, cls, x0, x1 in lines:
        p = " L".join(f"{X(x0+(x1-x0)*i/60):.1f},{Y(fn(x0+(x1-x0)*i/60)):.1f}" for i in range(61))
        out.append(f'<path d="M{p}" class="curve {cls} draw" pathLength="1"/>')
    for (px, py) in points:
        out.append(f'<circle cx="{X(px):.1f}" cy="{Y(py):.1f}" r="{9 if card else 11}" class="pt pop"/>')
    for (px, py) in out_pts:
        out.append(f'<circle cx="{X(px):.1f}" cy="{Y(py):.1f}" r="13" class="pt pop" style="fill:#1F3A7A"/>')
    for (tx, ty, s, anc) in tags:
        out.append(f'<text x="{X(tx):.1f}" y="{Y(ty):.1f}" class="glab pop" text-anchor="{anc}">{s}</text>')
    out.append("</svg>")
    return "".join(out)

def argand(gid, w, h, xr, yr, curves=(), polys=(), points=(), opens=(), dashed=(), labels=(), axes=("Re", "Im")):
    """Argand diagram with the SAME scale on both axes (so circles are round and 45 degree rays look right).
    curves / dashed: [([(x, y), ...], "ink"|"blue"|"maroon")] polylines, drawn solid / dashed (dashed = boundary not included).
    polys: [[(x, y), ...]] shaded yellow regions. points: filled dots, opens: open dots (excluded points).
    labels: [(x, y, text, anchor)] at data coordinates. Use circ(), ray() below to make the point lists."""
    (a, b), (c, d) = xr, yr
    s = min((w - 60) / (b - a), (h - 60) / (d - c))
    ox, oy = (w - s * (b - a)) / 2, (h - s * (d - c)) / 2
    X = lambda x: ox + (x - a) * s
    Y = lambda y: h - oy - (y - c) * s
    path = lambda ps: "M" + " L".join(f"{X(x):.1f},{Y(y):.1f}" for x, y in ps)
    out = [f'<svg id="{gid}" class="graph" width="{w}" height="{h}" viewBox="0 0 {w} {h}">',
           f'<rect x="1.5" y="1.5" width="{w-3}" height="{h-3}" rx="18" class="gbox"/>']
    for ps in polys:
        out.append(f'<path d="{path(ps)} Z" fill="#F6D96B" fill-opacity=".6" stroke="none"/>')
    if c <= 0 <= d:
        out.append(f'<line x1="{X(a):.1f}" y1="{Y(0):.1f}" x2="{X(b):.1f}" y2="{Y(0):.1f}" class="axis"/>')
        out.append(f'<text x="{X(b):.1f}" y="{Y(0)-12:.1f}" class="glab" text-anchor="end">{axes[0]}</text>')
    if a <= 0 <= b:
        out.append(f'<line x1="{X(0):.1f}" y1="{Y(c):.1f}" x2="{X(0):.1f}" y2="{Y(d):.1f}" class="axis"/>')
        out.append(f'<text x="{X(0)+12:.1f}" y="{Y(d)+18:.1f}" class="glab">{axes[1]}</text>')
    for ps, cls in dashed:
        out.append(f'<path d="{path(ps)}" class="curve {cls}" style="stroke-dasharray:16 14;stroke-dashoffset:0;stroke-width:5"/>')
    for ps, cls in curves:
        out.append(f'<path d="{path(ps)}" class="curve {cls} draw" pathLength="1"/>')
    for x, y in points:
        out.append(f'<circle cx="{X(x):.1f}" cy="{Y(y):.1f}" r="10" class="pt pop"/>')
    for x, y in opens:
        out.append(f'<circle cx="{X(x):.1f}" cy="{Y(y):.1f}" r="10" class="pop" style="fill:#F7F6F1;stroke:#7A1F3D;stroke-width:5"/>')
    for x, y, t, anc in labels:
        out.append(f'<text x="{X(x):.1f}" y="{Y(y):.1f}" class="glab pop" text-anchor="{anc}">{t}</text>')
    out.append("</svg>")
    return "".join(out)

def circ(cx, cy, r, t0=0.0, t1=360.0, ry=None):
    """Points on a circle (or an ellipse, semi-axes r and ry), from angle t0 to t1 in degrees."""
    import math
    return [(cx + r * math.cos(math.radians(t0 + (t1 - t0) * i / 120)), cy + (ry or r) * math.sin(math.radians(t0 + (t1 - t0) * i / 120))) for i in range(121)]

def ray(x, y, deg, length):
    import math
    return [(x, y), (x + length * math.cos(math.radians(deg)), y + length * math.sin(math.radians(deg)))]


from math import exp as _exp


def bell(gid, w, h, shade=(), ticks=(), notes=(), axis="x", lines=()):
    """Normal curve drawn in z units, from -3.5 to 3.5. shade: [(z0, z1)] yellow areas under the curve.
    ticks: [(z, text)] marks and labels under the axis. notes: [(z, height 0 to 1, text)] centred text. lines: [z] dashed verticals."""
    X = lambda z: 30 + (z + 3.5) / 7 * (w - 60)
    Y = lambda t: h - 75 - t * (h - 125)
    f = lambda z: _exp(-z * z / 2)
    path = lambda u, v: " L".join(f"{X(u+(v-u)*i/120):.1f},{Y(f(u+(v-u)*i/120)):.1f}" for i in range(121))
    out = [f'<svg id="{gid}" class="graph" width="{w}" height="{h}" viewBox="0 0 {w} {h}">',
           f'<rect x="1.5" y="1.5" width="{w-3}" height="{h-3}" rx="18" class="gbox"/>']
    for u, v in shade:
        out.append(f'<path d="M{X(u):.1f},{Y(0):.1f} L{path(u, v)} L{X(v):.1f},{Y(0):.1f} Z" fill="#F6D96B" fill-opacity=".75" stroke="none"/>')
    out.append(f'<line x1="{X(-3.5):.1f}" y1="{Y(0):.1f}" x2="{X(3.5):.1f}" y2="{Y(0):.1f}" class="axis"/>')
    if axis:
        out.append(f'<text x="{X(3.5)-4:.1f}" y="{Y(0)-14:.1f}" class="glab" text-anchor="end">{axis}</text>')
    for z in lines:
        out.append(f'<path d="M{X(z):.1f},{Y(0):.1f} L{X(z):.1f},{Y(f(z)):.1f}" class="curve maroon" style="stroke-dasharray:12 10;stroke-dashoffset:0;stroke-width:4"/>')
    out.append(f'<path d="M{path(-3.5, 3.5)}" class="curve blue draw" pathLength="1"/>')
    for z, t in ticks:
        out.append(f'<line x1="{X(z):.1f}" y1="{Y(0)-8:.1f}" x2="{X(z):.1f}" y2="{Y(0)+8:.1f}" class="axis"/>')
        out.append(f'<text x="{X(z):.1f}" y="{Y(0)+40:.1f}" class="glab pop" text-anchor="middle">{t}</text>')
    for z, t, s in notes:
        out.append(f'<text x="{X(z):.1f}" y="{Y(t):.1f}" class="glab pop" text-anchor="middle">{s}</text>')
    return "".join(out) + "</svg>"


INK = "#1F3A7A"
MAROON = "#7A1F3D"
def net(gid, w, h, pos, edges, directed=False, loops=(), r=38, hot=(), dashed=()):
    """Network diagram. pos = {name: (x, y)}; edges = [(a, b)], [(a, b, bend)] or [(a, b, bend, weight)]
    (bend curves the edge, for multiple edges); loops = [(name, dx, dy)] draws a loop on that side of the vertex;
    hot = edges (a, b) drawn in maroon; dashed = edges (a, b) drawn dashed (e.g. a removed bridge)."""
    import math
    out = [f'<svg id="{gid}" width="{w}" height="{h}" viewBox="0 0 {w} {h}">',
           f'<defs><marker id="{gid}a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="35" markerHeight="35" markerUnits="userSpaceOnUse" orient="auto">'
           f'<path d="M0,0 L10,5 L0,10 z" fill="{INK}"/></marker><marker id="{gid}h" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="38" markerHeight="38" markerUnits="userSpaceOnUse" orient="auto">'
           f'<path d="M0,0 L10,5 L0,10 z" fill="{MAROON}"/></marker></defs>']
    labs = []
    for e in edges:
        a, b = e[0], e[1]; bend = e[2] if len(e) > 2 else 0; wt = e[3] if len(e) > 3 else None
        col = MAROON if ((a, b) in hot or (b, a) in hot) else INK
        sw = 8 if col == MAROON else 5
        m = f' marker-end="url(#{gid}{"h" if col == MAROON else "a"})"' if directed else ""
        da = ' stroke-dasharray="14 12"' if ((a, b) in dashed or (b, a) in dashed) else ""
        (x1, y1), (x2, y2) = pos[a], pos[b]
        d = math.hypot(x2 - x1, y2 - y1); ux, uy = (x2 - x1) / d, (y2 - y1) / d
        re = r + 4 if directed else r
        if not bend:
            out.append(f'<line x1="{x1 + ux*r:.0f}" y1="{y1 + uy*r:.0f}" x2="{x2 - ux*re:.0f}" y2="{y2 - uy*re:.0f}" stroke="{col}" stroke-width="{sw}"{da}{m}/>')
            mx, my = (x1 + x2) / 2, (y1 + y2) / 2
        else:
            cx, cy = (x1 + x2) / 2 - uy * bend, (y1 + y2) / 2 + ux * bend
            d1 = math.hypot(cx - x1, cy - y1); d2 = math.hypot(x2 - cx, y2 - cy)
            sx, sy = x1 + (cx - x1) / d1 * r, y1 + (cy - y1) / d1 * r
            ex, ey = x2 - (x2 - cx) / d2 * re, y2 - (y2 - cy) / d2 * re
            out.append(f'<path d="M{sx:.0f},{sy:.0f} Q{cx:.0f},{cy:.0f} {ex:.0f},{ey:.0f}" fill="none" stroke="{col}" stroke-width="{sw}"{da}{m}/>')
            mx, my = 0.25 * x1 + 0.5 * cx + 0.25 * x2, 0.25 * y1 + 0.5 * cy + 0.25 * y2
        if wt is not None:
            tw = 22 * len(str(wt)) + 18
            labs.append(f'<rect x="{mx - tw/2:.0f}" y="{my - 24:.0f}" width="{tw}" height="46" rx="10" fill="#FFFDF5" stroke="{MAROON}" stroke-width="3"/>'
                        f'<text x="{mx:.0f}" y="{my + 12:.0f}" text-anchor="middle" font-size="34" font-weight="700" fill="{MAROON}">{wt}</text>')
    for n, dx, dy in loops:
        x, y = pos[n]; L = math.hypot(dx, dy)
        out.append(f'<circle cx="{x + dx/L*(r + 16):.0f}" cy="{y + dy/L*(r + 16):.0f}" r="28" fill="none" stroke="{INK}" stroke-width="5"/>')
    for n, (x, y) in pos.items():
        fs = 40 if len(n) == 1 else (32 if len(n) == 2 else 24)
        out.append(f'<circle cx="{x}" cy="{y}" r="{r}" fill="#FFFDF5" stroke="{INK}" stroke-width="5"/>'
                   f'<text x="{x}" y="{y + fs*0.35:.0f}" text-anchor="middle" font-size="{fs}" font-weight="700" fill="{INK}">{n}</text>')
    return "".join(out) + "".join(labs) + "</svg>"
