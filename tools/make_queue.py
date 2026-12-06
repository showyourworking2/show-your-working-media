"""Build queue.json (production order + playlist membership) from the catalogue. Run once; afterwards runs edit queue.json."""
import json, os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "catalog"))
import data, data_spec
SHORT = {"QCE General Mathematics": "QCE General Maths", "QCE Mathematical Methods": "QCE Maths Methods",
 "VCE General Mathematics": "VCE General Maths", "VCE Mathematical Methods": "VCE Maths Methods",
 "NSW Mathematics Standard (2024)": "NSW Maths Standard", "NSW Mathematics Advanced (2024)": "NSW Maths Advanced",
 "WACE Mathematics Applications ATAR": "WACE Maths Applications", "WACE Mathematics Methods ATAR": "WACE Maths Methods",
 "SACE General Mathematics": "SACE General Maths", "SACE Mathematics (Methods pathway)": "SACE Maths Methods",
 "SACE Mathematical Methods": "SACE Maths Methods", "TASC General Mathematics": "TASC General Maths",
 "TASC Mathematics Methods – Foundation": "TASC Maths Methods", "TASC Mathematics Methods": "TASC Maths Methods",
 "ACT BSSS Mathematical Applications": "ACT Maths Applications", "ACT BSSS Mathematical Methods": "ACT Maths Methods"}
def short(course):
    if course in SHORT: return SHORT[course]
    c = course.replace("Mathematics", "Maths").replace("ACT BSSS ", "ACT ").replace(" ATAR", "")
    return re.sub(r"\s*\(.*?\)", "", c)
START = re.compile(r"Unit 1$|Units? 3|Unit 3$|Year 1[12]|Stage [12]|Level 3|Level 4")  # first term of each year
vids = {v[0]: dict(id=v[0], group=v[1], stream=v[2], title=v[3], covers=v[4]) for v in data.VIDEOS}
vids.update({v[0]: dict(id=v[0], group=v[1], stream=v[2], title=v[3], covers=v[4]) for v in data_spec.SPEC_VIDEOS})
for v in vids.values(): v["playlists"] = []; v["rank"] = 99
for P in (data.P, data_spec.SPEC_P):
    for p in P:
        start = bool(START.search(p[3]))
        for ti, (topic, ids) in enumerate(p[6]):
            for pos, i in enumerate(ids):
                if i not in vids: continue
                v = vids[i]
                v["playlists"].append(dict(code=p[0], name=p[4], course_short=short(p[2]), topic=topic, pos=ti * 100 + pos))
                if start: v["rank"] = min(v["rank"], ti)
core = [v for v in vids.values() if v["stream"] != "Specialist"]
spec = [v for v in vids.values() if v["stream"] == "Specialist"]
key = lambda v: (v["rank"], -len(v["playlists"]), v["id"])
def interleave(vs):
    """Prerequisite order inside each topic group (catalogue numbering), round-robin across groups,
    groups that matter most at the start of the school year first."""
    groups = {}
    for v in sorted(vs, key=lambda v: v["id"]): groups.setdefault(v["group"], []).append(v)
    gorder = sorted(groups, key=lambda g: (min(v["rank"] for v in groups[g]), -sum(len(v["playlists"]) for v in groups[g])))
    out = []
    while any(groups.values()):
        for g in gorder:
            if groups[g]: out.append(groups[g].pop(0))
    return out
core = interleave(core); spec = interleave(spec)
order = []
while core or spec:
    for _ in range(2):
        if core: order.append(core.pop(0))
    if spec: order.append(spec.pop(0))
out = []
for n, v in enumerate(order):
    v.pop("rank")
    v.update(order=n, status="queued", yt_id=None, publish_at=None, shorts=[], notes="")
    out.append(v)
for v in out:
    if v["group"] == "Calculator & tech":
        v.update(status="manual", notes="Needs a real calculator screen recording, so it is left for you to make.")
    if v["id"] == "FUN04":
        v.update(status="live", yt_id="qOI4BA1sQbU", publish_at="2026-12-06T17:40:00+10:00",
                 shorts=[dict(n=0, status="queued", yt_id=None, publish_at=None, ig_status="queued", ig_posted_at=None)])
playlists = {}
for P in (data.P, data_spec.SPEC_P):
    for p in P: playlists[p[0]] = dict(code=p[0], name=p[4], state=p[1], course=p[2], unit=p[3], yt_id=None)
json.dump(dict(videos=out, playlists=playlists), open(os.path.join(ROOT, "queue.json"), "w"), indent=1, ensure_ascii=False)
print(len(out), "videos;", sum(1 for v in out if v["stream"] == "Specialist"), "specialist")
for v in out[:24]: print(v["order"], v["id"], v["title"], len(v["playlists"]))
