"""Building blocks that video specs use to describe on-screen elements (Show Your Working reel style)."""

def graph(gid, w, h, xr, yr, fns, points=(), shade=None, labels=(), axis="x"):
    """SVG graph. fns: [(callable, "ink"|"blue"|"maroon")]. points: [(x, y)]. shade: [(x0, x1)] along the axis.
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
    for (lx, s) in labels:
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
