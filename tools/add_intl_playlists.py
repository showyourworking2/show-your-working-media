"""Add the international playlists (GCSE, A-level Maths, IB AA SL/HL) to queue.json. Idempotent.
Source of truth: catalog/intl_playlists.json (syllabus order, made 15 Dec 2026; see project doc syw-international-playlists).
Each video gets one `playlists` entry per international playlist it belongs to (pos = section*100 + position, like the state playlists),
so the Studio upload step ticks the playlist and tools/playlist_order.py sorts it. Re-run after editing the catalog file."""
import json, os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
cat = json.load(open(os.path.join(ROOT, "catalog", "intl_playlists.json")))
qp = os.path.join(ROOT, "queue.json"); q = json.load(open(qp))
V = {v["id"]: v for v in q["videos"]}
codes = set(cat)
for v in V.values(): v["playlists"] = [p for p in v["playlists"] if p["code"] not in codes]   # idempotent
for code, pl in cat.items():
    q["playlists"][code] = dict(code=code, name=pl["name"], state="INT", course=pl["course_short"], unit="", yt_id=None)
    for ti, sec in enumerate(pl["sections"]):
        for pos, i in enumerate(sec["ids"]):
            V[i]["playlists"].append(dict(code=code, name=pl["name"], course_short=pl["course_short"], topic=sec["topic"], pos=ti * 100 + pos))
json.dump(q, open(qp, "w"), indent=1, ensure_ascii=False)
print({c: sum(len(s["ids"]) for s in p["sections"]) for c, p in cat.items()})
