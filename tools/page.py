"""Render the Show Your Working project page (status/page.html) from queue.json and runs.json.

  python tools/page.py            -> status/page.html (publish it to the SYW project artifact)
"""
import datetime as dt, html, json, os
from zoneinfo import ZoneInfo

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BNE = ZoneInfo("Australia/Brisbane")
Q = json.load(open(os.path.join(ROOT, "queue.json")))
R = json.load(open(os.path.join(ROOT, "runs.json")))
CFG = R["config"]
now = dt.datetime.now(BNE)
e = html.escape

def pdt(s): return dt.datetime.fromisoformat(s).astimezone(BNE) if s else None
def fmt(d): return d.strftime("%a %-d %b, %-I:%M%p").replace("AM", "am").replace("PM", "pm") if d else "—"
def fday(d): return d.strftime("%a %-d %b")

V = Q["videos"]
live = [v for v in V if v["status"] == "live"]
sched = sorted([v for v in V if v["status"] == "scheduled"], key=lambda v: v["publish_at"] or "")
working = [v for v in V if v["status"] in ("scripting", "scripted", "narrating", "rendering", "rendered", "uploading", "failed")]
queued = sorted([v for v in V if v["status"] == "queued"], key=lambda v: v["order"])
manual = [v for v in V if v["status"] == "manual"]
per_day = CFG["videos_per_day"]

# ---- projected timeline: each production run makes one video that goes public at the next free slot
slots = [dt.time.fromisoformat(t) for t in CFG["publish_slots"]]
taken = {pdt(v["publish_at"]) for v in sched}
runs_t = [dt.time.fromisoformat(t) for t in CFG.get("run_times", ["09:00"])]
def run_iter():
    d = now.date()
    while True:
        for t in runs_t:
            s = dt.datetime.combine(d, t, BNE)
            if s > now: yield s
        d += dt.timedelta(days=1)
def slot_after(t0):
    d = t0.date()
    while True:
        for t in slots:
            s = dt.datetime.combine(d, t, BNE)
            if s >= t0 and s not in taken: return s
        d += dt.timedelta(days=1)
# production runs make videos_per_run videos each (~60 min each); the daily upload run (upload_time) schedules
# every finished video into the next free publish slot after it
up_t = dt.time.fromisoformat(__import__("re").search(r"\d{1,2}:\d{2}", str(CFG.get("upload_time", "16:43"))).group(0).zfill(5))
def upload_after(t0):
    u = dt.datetime.combine(t0.date(), up_t, BNE)
    return u if u >= t0 else u + dt.timedelta(days=1)
ri = run_iter(); proj = []; per_run = CFG.get("videos_per_run", 1); run_at = None; k = per_run
for v in (working + queued):
    if v["status"] == "failed": continue
    if v["status"] == "rendered": done = now
    else:
        if k >= per_run: run_at = next(ri); k = 0
        k += 1; done = run_at + dt.timedelta(minutes=60 * k)
    s_ = slot_after(upload_after(done) + dt.timedelta(minutes=20)); taken.add(s_); proj.append((s_, v))
paused = not CFG.get("running", True)
last_date = proj[-1][0] if proj else None

# ---- attention items
att = list(R.get("attention", []))
for v in sched:
    pa = pdt(v["publish_at"])
    if pa and pa - now < dt.timedelta(hours=CFG["review_hours"]) and pa > now:
        att.append(dict(level="info", text=f"Goes public {fmt(pa)}: {v['yt_title'] if v.get('yt_title') else v['title']}. Watch it in YouTube Studio first if you want.",
                        link=f"https://studio.youtube.com/video/{v['yt_id']}/edit" if v.get("yt_id") else None))
for v in V:
    if v["status"] == "failed":
        att.append(dict(level="warn", text=f"{v['id']} {v['title']} failed: {v.get('notes','')}"))
if manual:
    att.append(dict(level="info", text=f"{len(manual)} calculator videos need a real screen recording, so they're left for you (see Manual below)."))

def status_chip(s):
    lab = {"live": "Live", "scheduled": "Scheduled", "queued": "Queued", "scripting": "Writing", "scripted": "Script ready", "narrating": "Narrating",
           "rendering": "Rendering", "rendered": "Ready to upload", "uploading": "Uploading", "failed": "Failed", "manual": "Yours"}.get(s, s)
    return f'<span class="chip {e(s)}">{lab}</span>'

def vrow(v, when=None):
    link = f'https://youtu.be/{v["yt_id"]}' if v.get("yt_id") and v["status"] == "live" else (
        f'https://studio.youtube.com/video/{v["yt_id"]}/edit' if v.get("yt_id") else None)
    t = e(v.get("yt_title") or v["title"])
    title = f'<a href="{link}" target="_blank" rel="noopener">{t}</a>' if link else t
    courses = sorted({p["course_short"] for p in v["playlists"]})
    sub = f'{e(v["group"])} · {e(", ".join(courses[:4]))}{" +" + str(len(courses) - 4) if len(courses) > 4 else ""}'
    w = f'<div class="when">{e(when)}</div>' if when else ""
    return f'<li class="vrow">{w}<div class="vt">{title} {status_chip(v["status"])}</div><div class="vs">{sub}</div></li>'

# ---- course coverage
cov = {}
for v in V:
    for p in v["playlists"]:
        c = cov.setdefault(p["course_short"], [0, 0]); c[1] += 1
        if v["status"] in ("live", "scheduled"): c[0] += 1
cov_rows = "".join(f'<div class="cov"><div class="cl">{e(k)}</div><div class="bar"><i style="width:{100*a/b:.1f}%"></i></div><div class="cn">{a}/{b}</div></div>'
                   for k, (a, b) in sorted(cov.items(), key=lambda kv: (-kv[1][0] / kv[1][1], kv[0])))

# ---- 14-day timeline
days = {}
for v in sched: days.setdefault(pdt(v["publish_at"]).date(), []).append(("sched", pdt(v["publish_at"]), v))
for v in V:
    for s_ in v.get("shorts", []):
        if s_.get("status") == "scheduled" and s_.get("publish_at"):
            t = pdt(s_["publish_at"]); days.setdefault(t.date(), []).append(("short", t, dict(v, yt_title="Short · " + (s_.get("title") or v["title"]))))
for s, v in proj:
    if s.date() <= (now + dt.timedelta(days=13)).date(): days.setdefault(s.date(), []).append(("proj", s, v))
# Reels: posted ones on their day; queued ones fill the next ig_slots once their long video is live
igplan = {}
for v in V:
    for s_ in v.get("shorts", []):
        if s_.get("ig_status") == "posted" and s_.get("ig_posted_at"):
            t = pdt(s_["ig_posted_at"]); igplan.setdefault(t.date(), []).append((t.strftime("%-I:%M%p").lower(), s_.get("title") or v["title"]))
pending = sorted([(pdt(v["publish_at"]), s_.get("title") or v["title"]) for v in V for s_ in v.get("shorts", [])
                  if s_.get("ig_status") == "queued" and v.get("publish_at")] +
                 [(sl, v["title"]) for sl, v in proj], key=lambda x: x[0])
igslots = [dt.time.fromisoformat(t) for t in CFG["ig_slots"]]
def ig_iter():
    d = max(now.date(), dt.date.fromisoformat(CFG.get("ig_start", now.date().isoformat())))
    while True:
        for t in igslots:
            s = dt.datetime.combine(d, t, BNE)
            if s > now: yield s
        d += dt.timedelta(days=1)
gi = ig_iter(); slot = next(gi)
for ready, title in pending:
    while slot < ready: slot = next(gi)
    if slot.date() > (now + dt.timedelta(days=13)).date(): break
    igplan.setdefault(slot.date(), []).append((slot.strftime("%-I:%M%p").lower(), title)); slot = next(gi)
# projected Shorts on the fixed daily Shorts slots
sslots = [dt.time.fromisoformat(t) for t in CFG.get("short_slots", [])]
staken = {pdt(s_["publish_at"]) for v in V for s_ in v.get("shorts", []) if s_.get("publish_at")}
def s_iter():
    d = now.date()
    while True:
        for t in sslots:
            s = dt.datetime.combine(d, t, BNE)
            if s > now and s not in staken: yield s
        d += dt.timedelta(days=1)
for sl, v in proj:   # Shorts go public right after their long video
    if sl.date() <= (now + dt.timedelta(days=13)).date():
        days.setdefault(sl.date(), []).append(("short proj", sl + dt.timedelta(minutes=10), dict(v, yt_title="Short · " + v["title"])))
if sslots:
    si_ = s_iter(); ss = next(si_)
    for sl, v in proj:
        while ss < sl + dt.timedelta(minutes=30): ss = next(si_)
        if ss.date() > (now + dt.timedelta(days=13)).date(): break
        days.setdefault(ss.date(), []).append(("short proj", ss, dict(v, yt_title="Short · " + v["title"]))); ss = next(si_)
tl_html = []
for i in range(14):
    d = (now + dt.timedelta(days=i)).date()
    items = sorted(days.get(d, []), key=lambda x: x[1])
    lis = "".join(f'<li class="{k}"><span class="tm">{s.strftime("%-I:%M%p").lower()}</span> {e(v.get("yt_title") or v["title"])}</li>' for k, s, v in items)
    ig = igplan.get(d, [])
    lis += "".join(f'<li class="ig"><span class="tm">{e(t)}</span> Reel · {e(x)}</li>' for t, x in ig)
    tl_html.append(f'<div class="day{" today" if i == 0 else ""}"><div class="dh">{fday(dt.datetime.combine(d, dt.time(), BNE))}</div><ul>{lis or "<li class=empty>—</li>"}</ul></div>')

att_html = "".join(f'<li class="att {e(a.get("level","info"))}">{e(a["text"])}' + (f' <a href="{e(a["link"])}" target="_blank" rel="noopener">Open</a>' if a.get("link") else "") + "</li>" for a in att) \
    or '<li class="att ok">Nothing needs you right now.</li>'
runs_html = "".join(f'<li><span class="tm">{fmt(pdt(r["at"]))}</span> {e(r["text"])}</li>' for r in reversed(R.get("log", [])[-12:]))
shorts_live = sum(1 for v in V for s in v.get("shorts", []) if s.get("status") == "live")
reels = sum(1 for v in V for s in v.get("shorts", []) if s.get("ig_status") == "posted")

PAGE = f'''<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Show Your Working · Project</title>
<style>
:root{{--paper:#F7F6F1;--grid:#E4E1D6;--ink:#161616;--maroon:#7A1F3D;--hl:#F6D96B;--pen:#1F3A7A;--mute:#6E6B62}}
*{{box-sizing:border-box;margin:0;padding:0}}
body{{background:var(--paper);background-image:linear-gradient(var(--grid) 1px,transparent 1px),linear-gradient(90deg,var(--grid) 1px,transparent 1px);background-size:24px 24px;color:var(--ink);font:15px/1.45 "Inter Tight",Inter,system-ui,sans-serif}}
.wrap{{max-width:1120px;margin:0 auto;padding:28px 20px 60px}}
.mono{{font-family:"JetBrains Mono",ui-monospace,Menlo,monospace;font-size:12px;letter-spacing:.1em;text-transform:uppercase;color:var(--mute)}}
header{{border-bottom:3px solid var(--ink);padding-bottom:14px;margin-bottom:22px;display:flex;justify-content:space-between;align-items:flex-end;gap:16px;flex-wrap:wrap}}
h1{{font-size:clamp(30px,5vw,52px);font-weight:800;letter-spacing:-.045em;line-height:1}}
h1 .hl{{background:linear-gradient(transparent 55%,var(--hl) 55%,var(--hl) 92%,transparent 92%)}} h1 .dot{{color:var(--maroon)}}
h2{{font-size:20px;font-weight:800;letter-spacing:-.02em;margin-bottom:10px;display:flex;align-items:center;gap:10px}}
h2::before{{content:"";width:12px;height:12px;background:var(--maroon);display:inline-block}}
.grid{{display:grid;grid-template-columns:repeat(auto-fit,minmax(320px,1fr));gap:18px}}
.card{{background:rgba(255,255,255,.82);border:2px solid var(--ink);border-radius:14px;padding:16px 18px;min-width:0}}
.stats{{display:grid;grid-template-columns:repeat(auto-fit,minmax(150px,1fr));gap:12px;margin-bottom:18px}}
.stat{{background:rgba(255,255,255,.82);border:2px solid var(--ink);border-radius:14px;padding:12px 14px}}
.stat b{{display:block;font-size:30px;font-weight:800;letter-spacing:-.03em}}
ul{{list-style:none}}
.att{{padding:9px 12px;border-radius:10px;margin-bottom:8px;background:#fff;border:2px solid var(--ink)}}
.att.warn{{background:#F9E2E6;border-color:var(--maroon)}} .att.ok{{background:#E6F1E8}}
.att a,.vt a{{color:var(--pen);font-weight:700}}
.vrow{{padding:9px 0;border-bottom:1px dashed #CFCBBE}} .vrow:last-child{{border:0}}
.vt{{font-weight:700}} .vs{{color:var(--mute);font-size:13px}} .when{{font-family:"JetBrains Mono",monospace;font-size:12px;color:var(--maroon)}}
.chip{{font:600 11px "JetBrains Mono",monospace;text-transform:uppercase;letter-spacing:.06em;padding:2px 7px;border-radius:6px;border:1.5px solid var(--ink);margin-left:6px;white-space:nowrap}}
.chip.live{{background:#DDEFE2}} .chip.scheduled{{background:var(--hl)}} .chip.failed{{background:#F9E2E6;color:var(--maroon)}}
.chip.rendering,.chip.rendered,.chip.narrating,.chip.scripting,.chip.scripted,.chip.uploading{{background:#E3E8F4;color:var(--pen)}}
.tl{{display:grid;grid-template-columns:repeat(auto-fill,minmax(200px,1fr));gap:10px}}
.day{{background:rgba(255,255,255,.82);border:2px solid var(--ink);border-radius:12px;padding:10px 12px;min-height:90px}}
.day.today{{border-color:var(--maroon);box-shadow:4px 4px 0 var(--maroon)}}
.dh{{font-weight:800;margin-bottom:6px}} .day li{{font-size:13px;margin-bottom:4px}} .day li.proj{{color:var(--mute)}} .day li.short{{color:var(--pen)}} .day li.short.proj{{color:#7C8BB0}} .day li.ig{{color:var(--maroon)}}
.tm{{font-family:"JetBrains Mono",monospace;font-size:11px;color:var(--mute);margin-right:4px}}
.cov{{display:grid;grid-template-columns:minmax(120px,190px) 1fr 54px;gap:10px;align-items:center;margin-bottom:6px;font-size:13px}}
.bar{{height:12px;border:1.5px solid var(--ink);border-radius:7px;background:#fff;overflow:hidden}} .bar i{{display:block;height:100%;background:var(--maroon)}}
.cn{{font-family:"JetBrains Mono",monospace;font-size:12px;text-align:right}}
details summary{{cursor:pointer;font-weight:700;margin-top:6px}}
.section{{margin-top:22px}}
.note{{color:var(--mute);font-size:13px;margin-top:6px}}
</style></head><body><div class="wrap">
<header><div><div class="mono">Project · YouTube + Instagram</div><h1>Show your <span class="hl">working</span><span class="dot">.</span></h1></div>
<div class="mono">Updated {fmt(now)}{" · PAUSED" if paused else ""}</div></header>
<div class="stats">
<div class="stat"><span class="mono">Live</span><b>{len(live)}</b></div>
<div class="stat"><span class="mono">Scheduled</span><b>{len(sched)}</b></div>
<div class="stat"><span class="mono">Still to make</span><b>{len(queued) + len(working)}</b></div>
<div class="stat"><span class="mono">Shorts live</span><b>{shorts_live}</b></div>
<div class="stat"><span class="mono">Reels posted</span><b>{reels}</b></div>
<div class="stat"><span class="mono">All done by</span><b style="font-size:20px">{fday(last_date) if last_date else "—"}</b></div>
</div>
<div class="grid">
<div class="card"><h2>Needs your attention</h2><ul>{att_html}</ul></div>
<div class="card"><h2>Coming up</h2><ul>{"".join(vrow(v, "Public " + fmt(pdt(v["publish_at"]))) for v in sched[:8]) or '<li class="vs">Nothing scheduled yet.</li>'}</ul>
<p class="note">Videos, Shorts and Reels go straight to public as soon as each run finishes (no private review window).</p></div>
</div>
<div class="section card"><h2>Next 14 days</h2><div class="tl">{"".join(tl_html)}</div>
<p class="note">Black: already live. Blue: Shorts (straight after their video). Grey: planned, {per_day} a day (2 runs a day, 2 videos each). Maroon: Instagram Reels (planned or posted).</p></div>
<div class="grid section">
<div class="card"><h2>In the works</h2><ul>{"".join(vrow(v) for v in working) or '<li class="vs">Nothing in production right now.</li>'}</ul>
<h2 style="margin-top:14px">Up next in the queue</h2><ul>{"".join(vrow(v, fday(s)) for s, v in proj[len(working):len(working)+8])}</ul></div>
<div class="card"><h2>Course coverage</h2>{cov_rows}<p class="note">Videos live or scheduled out of the videos planned for each course's playlists.</p></div>
</div>
<div class="grid section">
<div class="card"><h2>Recently live</h2><ul>{"".join(vrow(v, fmt(pdt(v["publish_at"]))) for v in sorted(live, key=lambda v: v["publish_at"], reverse=True)[:8])}</ul></div>
<div class="card"><h2>Pipeline log</h2><ul>{runs_html or '<li class="vs">No runs yet.</li>'}</ul></div>
</div>
<div class="section card"><details><summary>Full queue ({len(queued)} to make)</summary><ul>{"".join(vrow(v, fday(s)) for s, v in proj)}</ul></details>
<details><summary>Manual ({len(manual)})</summary><ul>{"".join(vrow(v) for v in manual)}</ul></details></div>
</div></body></html>'''
os.makedirs(os.path.join(ROOT, "status"), exist_ok=True)
open(os.path.join(ROOT, "status", "page.html"), "w").write(PAGE)
print("status/page.html", len(PAGE), "bytes; attention", len(att), "; done by", last_date)
