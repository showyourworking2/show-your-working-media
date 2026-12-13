#!/usr/bin/env python3
"""Build status/vd.json: the data behind the Command Centre's Videos tab. Run after every production/upload run,
then publish status/vd.json to the Command Centre artifact (slug c5678a2a-7822-4aa2-aa23-a1cc4f075736) as vd.json (publish_files, mode patch)."""
import json, datetime, math, os, sys
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
q = json.load(open(R + "/queue.json")); V = q["videos"] if isinstance(q, dict) else q
units = json.load(open(R + "/tools/cc_units.json"))
now = datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=10)))
MON = "Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec".split()
asof = f"{now.day} {MON[now.month-1]} {now.year}"
start = (now.date() + datetime.timedelta(days=1))          # production restarts tomorrow at 4 a day
DONE = {"live"}; WAIT = {"rendered", "uploading", "scheduled"}
todo = sorted([v for v in V if v["status"] not in DONE | WAIT | {"manual"}], key=lambda v: v["order"])
date = {v["id"]: start + datetime.timedelta(days=i // 4) for i, v in enumerate(todo)}
iso = lambda d: d.isoformat() if d else None
rows, p1 = [], None
for u in units:
    vs = [(v, next(p for p in v["playlists"] if p["code"] == u["id"])) for v in V if any(p["code"] == u["id"] for p in v["playlists"])]
    tot = len(vs); pub = sum(1 for v, _ in vs if v["status"] == "live")
    scr = sum(1 for v, _ in vs if v["status"] == "scripted"); man = sum(1 for v, _ in vs if v["status"] == "manual")
    rem = [(v, p) for v, p in vs if v["id"] in date]
    fin = max((date[v["id"]] for v, _ in rem), default=None)
    half = None
    if u["half"] and rem:
        allv = sorted(vs, key=lambda x: x[1]["pos"]); first = allv[:math.ceil(len(allv) / 2)]
        half = max((date[v["id"]] for v, _ in first if v["id"] in date), default=None)
    rows.append([u["id"], u["course"], u["name"], tot, pub, scr, man, iso(fin), iso(half)])
    cand = half if u["half"] else (fin if u["name"] in ("Unit 1", "Unit 3") else None)
    if cand and (p1 is None or cand > p1): p1 = cand
cnt = lambda s: sum(1 for v in V if v["status"] == s)
pubs = []
for v in sorted([v for v in V if v["status"] == "live" and v.get("yt_id")], key=lambda v: v.get("publish_at") or ""):
    pubs.append([v.get("yt_title") or v["title"], v["yt_id"], sum(1 for s in v.get("shorts", []) if s.get("status") == "live")])
pubs.reverse()
out = {"asof": asof, "start": iso(start), "end": iso(max(date.values())) if date else iso(start), "p1": iso(p1), "n": len(todo),
       "units": rows,
       "next": [[v["title"], iso(date[v["id"]]), "scripted" if v["status"] == "scripted" else "queued"] for v in todo[:12]],
       "pub": pubs, "scripted": [v["title"] for v in todo if v["status"] == "scripted"],
       "counts": {"live": cnt("live"), "scripted": cnt("scripted") + cnt("narrating") + cnt("scripting"), "queued": cnt("queued"), "manual": cnt("manual"),
                  "rendered": cnt("rendered"), "waiting": sum(cnt(s) for s in ("uploading", "scheduled"))}}
os.makedirs(R + "/status", exist_ok=True)
json.dump(out, open(R + "/status/vd.json", "w"), separators=(",", ":"), ensure_ascii=False)
print("vd.json", out["asof"], out["counts"], "end", out["end"], "p1", out["p1"], "n", out["n"])
