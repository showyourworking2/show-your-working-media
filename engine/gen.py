"""Build the HyperFrames composition for a video spec.

  python gen.py FUN04                 -> long video, 1920x1080, uses work/FUN04/timeline.json + narration.wav
  python gen.py FUN04 --short 0       -> Short number 0 from spec.SHORTS, 1080x1920, uses work/FUN04/short0_timeline.json

Writes the project to work/<ID>/hf (or work/<ID>/hf_short<n>), ready for `npx hyperframes render`.
"""
import argparse, html, json, os, re, shutil, sys, importlib

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path[:0] = [HERE, os.path.join(ROOT, "specs")]
from lib import hl  # noqa: E402

ap = argparse.ArgumentParser()
ap.add_argument("id")
ap.add_argument("--short", type=int, default=None)
args = ap.parse_args()
spec = importlib.import_module(args.id)
WORK = os.path.join(ROOT, "work", args.id)
VERT = args.short is not None

if VERT:
    sh = spec.SHORTS[args.short]
    TLF = os.path.join(WORK, f"short{args.short}_timeline.json")
    AUDIO = os.path.join(WORK, f"short{args.short}.wav")
    OUT = os.path.join(WORK, f"hf_short{args.short}")
    scene_ids = sh["scenes"]
    W, H = 1080, 1920
else:
    TLF = os.path.join(WORK, "timeline.json")
    AUDIO = os.path.join(WORK, "narration.wav")
    OUT = os.path.join(WORK, "hf")
    scene_ids = list(range(len(spec.SCENES)))
    W, H = 1920, 1080

TL = json.load(open(TLF))
TOTAL = TL["total"]
BEATS = TL["scenes"]               # one entry per scene used, in order
SC = [spec.SCENES[i] for i in scene_ids]
assert len(BEATS) == len(SC), (len(BEATS), len(SC))
for s, b in zip(SC, BEATS):
    assert len(s["beats"]) == len(b), (s["label"], len(s["beats"]), len(b))


def at_time(si, bi, phrase):
    b0, b1 = BEATS[si][bi]
    txt = SC[si]["beats"][bi]
    i = txt.find(phrase)
    if i < 0:
        raise SystemExit(f"anchor phrase not found in scene {si} beat {bi}: {phrase!r}")
    return b0 + i / len(txt) * (b1 - b0)


def wipe_dur(h):
    n = len(re.sub("<[^>]+>|&[a-z]+;", "x", h))
    return max(0.55, min(1.7, n * 0.035))


first = [s[0][0] for s in BEATS]
last = [s[-1][1] for s in BEATS]
cut = [0.0] + [round((last[i] + first[i + 1]) / 2, 3) for i in range(len(BEATS) - 1)]
END_CARD = last[-1] + 0.4
win = [(cut[i], (cut[i + 1] if i + 1 < len(cut) else END_CARD)) for i in range(len(cut))]

body, tl = [], []
def T(sel, vars, t): tl.append(f'tl.{vars[0]}("{sel}", {vars[1]}, {t:.3f});')

for si, sc in enumerate(SC):
    s0, s1 = win[si]
    layout = sc.get("layout", "col")
    els_html, seq_t = [], {}
    for ei, (bi, kind, h, at, extra) in enumerate(sc["els"]):
        eid = f"s{si}e{ei}"
        b0, b1 = BEATS[si][bi]
        t = at_time(si, bi, at) - 0.12 if at else max(seq_t.get(bi, b0 - 0.15), b0 - 0.15)
        if si == 0 and ei == 0: t = 0.25
        els_html.append(f'<div id="{eid}" class="el k-{kind} {extra}">{h}</div>')
        if kind in ("up", "card"):
            T(f"#{eid}", ("fromTo", '{opacity:0, y:34}, {opacity:1, y:0, duration:0.6, ease:"power3.out"}'), t); d = 0.45
        elif kind == "pen":
            d = wipe_dur(h)
            T(f"#{eid}", ("fromTo", '{opacity:1, clipPath:"inset(-30% 100% -30% -4%)"}, {clipPath:"inset(-30% -6% -30% -4%)", duration:' + f'{d:.2f}' + ', ease:"none"}'), t)
            tl.append(f'tl.set("#{eid}", {{clipPath:"none"}}, {t + d + 0.02:.3f});')
        elif kind == "stamp":
            T(f"#{eid}", ("fromTo", '{opacity:0, scale:1.25}, {opacity:1, scale:1, duration:0.5, ease:"back.out(2.2)"}'), t); d = 0.4
        else:
            raise SystemExit(f"unknown element kind {kind!r}")
        seq_t[bi] = t + d + 0.08
        ct = t + d * 0.85
        tl.append(f'tl.fromTo("#{eid} .hlbar", {{scaleX:0}}, {{scaleX:1, duration:0.45, ease:"power2.out"}}, {ct:.3f});')
        tl.append(f'tl.fromTo("#{eid} .strike i", {{scaleX:0}}, {{scaleX:1, duration:0.35, ease:"power2.inOut"}}, {ct + 0.35:.3f});')
        tl.append(f'tl.fromTo("#{eid} .draw", {{strokeDashoffset:1}}, {{strokeDashoffset:0, duration:{1.1 if kind=="card" else 0.4}, ease:"power1.inOut", stagger:0.12}}, {t + 0.15:.3f});')
        tl.append(f'tl.fromTo("#{eid} .pop", {{opacity:0, scale:0.3, transformOrigin:"50% 50%"}}, {{opacity:1, scale:1, duration:0.3, ease:"back.out(2)", stagger:0.1}}, {t + 1.2:.3f});')
    right = ""
    if sc.get("right"):
        rt = at_time(si, sc["right_beat"], sc["right_at"]) - 0.1
        right = f'<div class="rightwrap"><div id="s{si}r" class="rightpanel">{sc["right"]}</div></div>'
        T(f"#s{si}r", ("fromTo", '{opacity:0, x:40}, {opacity:1, x:0, duration:0.7, ease:"power3.out"}'), rt)
        tl.append(f'tl.fromTo("#s{si}r .draw", {{strokeDashoffset:1}}, {{strokeDashoffset:0, duration:1.2, ease:"power1.inOut", stagger:0.15}}, {rt + 0.2:.3f});')
        tl.append(f'tl.fromTo("#s{si}r .pop", {{opacity:0, scale:0.3, transformOrigin:"50% 50%"}}, {{opacity:1, scale:1, duration:0.3, ease:"back.out(2)", stagger:0.1}}, {rt + 1.3:.3f});')
    pause = ""
    if "pause" in sc and not VERT:
        pb = sc["pause"]; p0, p1 = BEATS[si][pb]
        pause = f'<div id="s{si}p" class="pausecard"><div class="mono">Pause the video</div><div class="big">' + hl('Have a go first.') + '</div></div>'
        T(f"#s{si}p", ("fromTo", '{opacity:0, scale:0.96}, {opacity:1, scale:1, duration:0.5, ease:"power3.out"}'), p0 - 0.1)
        tl.append(f'tl.fromTo("#s{si}p .hlbar", {{scaleX:0}}, {{scaleX:1, duration:0.5, ease:"power2.out"}}, {p0 + 0.4:.3f});')
        tl.append(f'tl.to("#s{si}p", {{opacity:0, scale:1.03, duration:0.45, ease:"power2.in"}}, {BEATS[si][pb + 1][0] - 0.3:.3f});')
    pad = sc.get("padtop_v" if VERT else "padtop", sc.get("padtop", 120) if not VERT else 40)
    just = 'align-content:flex-start' if layout == 'cards' else 'justify-content:flex-start'
    body.append(f'<div id="scene{si}" class="scene clip {layout}{" hasright" if right else ""}" data-start="{s0:.3f}" data-duration="{s1 - s0:.3f}" data-track-index="1">'
                f'<div class="content" style="{just};padding-top:{pad}px">{"".join(els_html)}</div>{right}{pause}</div>')
    T(f"#scene{si} .content, #scene{si} .rightwrap", ("to", '{opacity:0, y:-28, duration:0.45, ease:"power2.in"}'), s1 - 0.5)
    label = sc["label"]
    cnt = "" if VERT else f' <span class="cnt">{si + 1:02d} / {len(SC):02d}</span>'
    body.append(f'<div id="lab{si}" class="seclabel clip" data-start="{s0:.3f}" data-duration="{s1 - s0:.3f}" data-track-index="2">{html.escape(label)}{cnt}</div>')
    T(f"#lab{si}", ("fromTo", '{opacity:0, y:14}, {opacity:1, y:0, duration:0.45, ease:"power2.out"}'), s0 + 0.1)

if VERT:   # burned-in captions: most Shorts and Reels are watched muted
    caps = []
    for si, sc in enumerate(SC):
        for bi, txt in enumerate(sc["beats"]):
            b0, b1 = BEATS[si][bi]
            words, chunks, cur = txt.split(), [], []
            for w_ in words:
                cur.append(w_)
                if len(" ".join(cur)) > 26 or w_[-1] in ".?!":
                    chunks.append(" ".join(cur)); cur = []
            if cur: chunks.append(" ".join(cur))
            tot = sum(len(c) + 2 for c in chunks); pos = b0
            for c in chunks:
                d = (b1 - b0) * (len(c) + 2) / tot
                caps.append((pos, pos + d, c)); pos += d
    cap_html = []
    for k, (c0, c1, c) in enumerate(caps):
        cap_html.append(f'<div id="cap{k}" class="cap">{html.escape(re.sub(r"\bsis\b", "cis", c))}</div>')
        tl.append(f'tl.set("#cap{k}", {{opacity:1}}, {c0:.3f});')
        nxt = caps[k + 1][0] if k + 1 < len(caps) else c1
        tl.append(f'tl.set("#cap{k}", {{opacity:0}}, {min(c1 + 0.25, nxt):.3f});')
    body.append(f'<div id="caps" class="clip" data-start="0" data-duration="{END_CARD:.3f}" data-track-index="3">{"".join(cap_html)}</div>')

ec0 = END_CARD
sub ="Follow for the full lesson" if VERT else "Study guides for every course · link below"
body.append(f'<div id="endcard" class="scene clip center" data-start="{ec0:.3f}" data-duration="{TOTAL - ec0:.3f}" data-track-index="1">'
            '<div class="content endc"><div id="ecLogo" class="logo">Show your ' + hl('working') + '<span class="mr">.</span></div>'
            f'<div id="ecSub" class="mono">{sub}</div></div></div>')
T("#ecLogo", ("fromTo", '{opacity:0, y:30}, {opacity:1, y:0, duration:0.7, ease:"power3.out"}'), ec0 + 0.15)
tl.append(f'tl.fromTo("#ecLogo .hlbar", {{scaleX:0}}, {{scaleX:1, duration:0.55, ease:"power2.out"}}, {ec0 + 0.65:.3f});')
T("#ecSub", ("fromTo", '{opacity:0}, {opacity:1, duration:0.6}'), ec0 + 0.9)

CSS = open(os.path.join(HERE, "style.css")).read()
if VERT:
    CSS += open(os.path.join(HERE, "style_v.css")).read()
top = html.escape(spec.TITLE)
TOPSTYLE = (' style="font-size:%dpx;white-space:nowrap"' % max(16, int(26*47/len(spec.TITLE)))) if (VERT and len(spec.TITLE) > 47) else ""
foot = html.escape(spec.FOOTER)
HTML = f'''<!doctype html>
<html lang="en" data-resolution="{"portrait" if VERT else "landscape"}">
<head>
<meta charset="UTF-8" />
<meta name="viewport" content="width={W}, height={H}" />
<script src="assets/gsap.min.js"></script>
<style>{CSS}</style>
</head>
<body>
<div id="root" data-composition-id="main" data-start="0" data-duration="{TOTAL:.3f}" data-width="{W}" data-height="{H}">
  <audio id="vo" src="assets/narration.wav" data-start="0" data-duration="{TOTAL:.3f}" data-track-index="0"></audio>
  <div id="topbar"{TOPSTYLE}><span><span class="sq"></span>{top}</span></div>
  <div id="footer"><span>Show your working.</span><span>{foot}</span></div>
  {"".join(body)}
</div>
<script>
const tl = gsap.timeline({{ paused: true }});
{chr(10).join(tl)}
tl.set({{}}, {{}}, {TOTAL:.3f});
window.__timelines = window.__timelines || {{}};
window.__timelines["main"] = tl;
</script>
</body>
</html>'''

os.makedirs(os.path.join(OUT, "assets"), exist_ok=True)
for f in os.listdir(os.path.join(ROOT, "assets")):
    dst = os.path.join(OUT, "assets", f)
    if not os.path.exists(dst):
        shutil.copy(os.path.join(ROOT, "assets", f), dst)
shutil.copy(AUDIO, os.path.join(OUT, "assets", "narration.wav"))
for name, body_ in (("hyperframes.json", {"$schema": "https://hyperframes.heygen.com/schema/hyperframes.json",
                                          "registry": "https://raw.githubusercontent.com/heygen-com/hyperframes/main/registry",
                                          "paths": {"blocks": "compositions", "components": "compositions/components", "assets": "assets"},
                                          "media": {"autoProxy": True}}),
                    ("package.json", {"name": args.id.lower(), "private": True, "type": "module"}),
                    ("meta.json", {"id": args.id.lower(), "name": args.id.lower()})):
    json.dump(body_, open(os.path.join(OUT, name), "w"), indent=2)
open(os.path.join(OUT, "index.html"), "w").write(HTML)
print("wrote", OUT, "scenes", len(SC), "tweens", len(tl), "total", TOTAL)
