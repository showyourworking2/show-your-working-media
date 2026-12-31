"""Packaging for one video: thumbnail, captions, YouTube metadata.

  python package.py thumb FUN04     -> work/FUN04/thumbnail.jpg (1280x720) + thumb_check.png (full + feed size)
  python package.py meta FUN04      -> work/FUN04/youtube.json (title, description, tags, chapters, problems) + captions.srt
  python package.py shortmeta FUN04 0 -> work/FUN04/short0.json (YouTube Short + Instagram caption)
"""
import glob, html, importlib, json, os, re, subprocess, sys

HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
sys.path[:0] = [HERE, os.path.join(ROOT, "specs")]
COURSES = "QCE, VCE, HSC, WACE, SACE, TASC and ACT"
HF = ["npx", "--yes", "hyperframes@0.10.15"]


def catalog():
    return json.load(open(os.path.join(ROOT, "queue.json")))


def entry(vid):
    for e in catalog()["videos"]:
        if e["id"] == vid: return e
    raise SystemExit(f"{vid} not in queue.json")


def mmss(t):
    t = int(t); return f"{t // 60}:{t % 60:02d}"


def cmd_thumb(vid):
    spec = importlib.import_module(vid); th = spec.THUMB
    tpl = open(os.path.join(HERE, "thumb_template.html")).read()
    n = len(th["title_a"]) + len(th["title_b"]) + (1 if th["title_a"] else 0)
    tsize = int(min(178, 1720 / (0.6 * max(n, 1))))
    head_txt = re.sub("<[^>]+>", "", th["head"].replace("<br>", "\n"))
    longest = max(len(l) for l in head_txt.split("\n"))
    hsize = int(min(218, 1050 / (0.62 * max(longest, 1))))
    dsize = int(min(300, 420 / (0.62 * max(len(th["stamp_big"]), 1))))
    page = tpl.format(TSIZE=tsize, TA=(th["title_a"] + " ") if th["title_a"] else "", TB=th["title_b"], PEN=th["pen"],
                      HSIZE=hsize, HEAD=th["head"], DSIZE=dsize, SB=th["stamp_big"], SS=th["stamp_small"])
    out = os.path.join(ROOT, "work", vid, "thumb"); os.makedirs(os.path.join(out, "assets"), exist_ok=True)
    for f in os.listdir(os.path.join(ROOT, "assets")):
        if not os.path.exists(os.path.join(out, "assets", f)):
            os.symlink(os.path.join(ROOT, "assets", f), os.path.join(out, "assets", f))
    open(os.path.join(out, "index.html"), "w").write(page)
    json.dump({"paths": {"assets": "assets"}}, open(os.path.join(out, "hyperframes.json"), "w"))
    subprocess.run(HF + ["snapshot", "--at", "0.5", "--no-end", "-o", os.path.join(out, "snap")], cwd=out, check=True,
                   stdout=subprocess.DEVNULL)
    from PIL import Image
    png = sorted(glob.glob(os.path.join(out, "snap", "frame-*.png")))[0]
    im = Image.open(png).convert("RGB").resize((1280, 720), Image.LANCZOS)
    im.save(os.path.join(ROOT, "work", vid, "thumbnail.jpg"), quality=92)
    small = im.resize((246, 138), Image.LANCZOS); c = Image.new("RGB", (1280, 880), "white"); c.paste(im, (0, 0)); c.paste(small, (20, 735))
    c.save(os.path.join(ROOT, "work", vid, "thumb_check.png"))
    print("thumbnail.jpg written; look at thumb_check.png")


def cmd_meta(vid):
    spec = importlib.import_module(vid); yt = spec.YT; e = entry(vid)
    TL = json.load(open(os.path.join(ROOT, "work", vid, "timeline.json")))
    starts = [0.0] + [s[0][0] - 0.3 for s in TL["scenes"][1:]]
    chapters = [f"{mmss(t)} {name}" for t, name in zip(starts, yt["chapters"])]
    assert len(yt["chapters"]) == len(spec.SCENES), "one chapter name per scene"
    INTL = {"GCSE Maths", "A-level Maths", "IB Maths AA SL", "IB Maths AA HL"}   # international playlists (15 Dec 2026), see catalog/intl_playlists.json
    courses = sorted({p["course_short"] for p in e["playlists"] if p["course_short"] not in INTL})
    intl = [c for c in ("GCSE Maths", "A-level Maths", "IB Maths AA SL", "IB Maths AA HL") if any(p["course_short"] == c for p in e["playlists"])]
    who = f"Senior maths students in Australia: {', '.join(courses)}." if courses else ""
    if intl: who = (who + " " if who else "") + f"Also fits {', '.join(intl)} (UK and international syllabuses; check your own exam board's wording)."
    desc = [yt["hook"], "", "New lessons every week. Subscribe so you don't miss the next one.", "", "Chapters", *chapters, "",
            "What's covered", *["• " + c for c in yt["covered"]], "",
            "Who it's for",
            who + (f" It assumes you know {yt['assumes']}." if yt.get("assumes") else ""),
            "", "Show your working.", "", " ".join("#" + h for h in yt["hashtags"])]
    text = "\n".join(desc)
    bad = [ch for ch in "<>" if ch in text]
    if bad: raise SystemExit(f"YouTube rejects {bad} in descriptions: reword (e.g. 'Δ positive')")
    tags = yt["tags"] + [c + " maths" for c in courses][:4] + [c.lower() for c in intl][:3] + ["show your working"]
    tags = list(dict.fromkeys(tags))
    while len(",".join(tags)) > 480: tags.pop(-2)
    problems = [f"{mmss(TL['scenes'][si][0][0])} {q}" for si, q in yt.get("problems", [])]
    out = dict(title=yt["title"], description=text, tags=tags, problems=problems, category="Education", type="Concept overview",
               language="English (Australia)", made_for_kids=False, playlists=[p["name"] for p in e["playlists"]])
    if len(out["title"]) > 70: raise SystemExit("title too long")
    json.dump(out, open(os.path.join(ROOT, "work", vid, "youtube.json"), "w"), indent=1, ensure_ascii=False)
    # captions from the spoken beats
    cues = []
    for sc, beats in zip(spec.SCENES, TL["scenes"]):
        for txt, (a, z) in zip(sc["beats"], beats):
            parts = re.split(r'(?<=[.?!])\s+', txt); chunks = []
            for s in parts:
                cur = []
                for w in s.split():
                    if len(" ".join(cur + [w])) > 84 and cur: chunks.append(" ".join(cur)); cur = []
                    cur.append(w)
                if cur: chunks.append(" ".join(cur))
            tot = sum(len(c) for c in chunks); pos = a
            for c in chunks:
                d = (z - a) * len(c) / tot; cues.append((pos, pos + d, c)); pos += d
    def ts(s):
        ms = int(round(s * 1000)); return f"{ms//3600000:02}:{ms//60000%60:02}:{ms//1000%60:02},{ms%1000:03}"
    srt = "\n".join(f"{i}\n{ts(a)} --> {ts(z)}\n{c}\n" for i, (a, z, c) in enumerate(cues, 1))
    open(os.path.join(ROOT, "work", vid, "captions.srt"), "w").write(re.sub(r"\bsis\b", "cis", srt))  # "sis" is the spoken spelling of cis
    print(json.dumps(out, indent=1, ensure_ascii=False)[:1500])


def cmd_shortmeta(vid, n):
    spec = importlib.import_module(vid); sh = spec.SHORTS[n]; e = entry(vid)
    title = sh["title"][:90] + " #shorts"
    ytdesc = (f"{sh['caption_hook']}\n\nWatch the full lesson: {spec.YT['title']} (tap the video link above, or find it on the channel)."
              f"\nNew senior maths lessons every day for every Australian state. Subscribe so you don't miss them.\n\n#maths #{spec.YT['hashtags'][1]} #shorts")
    ig = (f"{sh['caption_hook']}\n\n{spec.YT['hook']}\n\nThe full lesson, with more examples and the exam question, is on YouTube: Show Your Working (link in bio). Save this for revision and follow for a new one every day.\n\n"
          f"Senior maths for every Australian state ({COURSES}).\n\n#mathstips #studytips #" + " #".join(spec.YT["hashtags"]))
    out = dict(yt_title=title, yt_description=ytdesc, yt_tags=spec.YT["tags"][:8] + ["shorts"], ig_caption=ig)
    json.dump(out, open(os.path.join(ROOT, "work", vid, f"short{n}.json"), "w"), indent=1, ensure_ascii=False)
    print(json.dumps(out, indent=1, ensure_ascii=False))


if __name__ == "__main__":
    c, vid = sys.argv[1], sys.argv[2]
    {"thumb": lambda: cmd_thumb(vid), "meta": lambda: cmd_meta(vid), "shortmeta": lambda: cmd_shortmeta(vid, int(sys.argv[3]))}[c]()
