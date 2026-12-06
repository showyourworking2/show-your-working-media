"""Narration audio tools.

  python audio.py beats FUN04      find beat boundaries in work/FUN04/vs/scene00.wav ... (one wav per scene, beats
                                   separated by the [pause 1200ms] markers) -> work/FUN04/beats.json
  python audio.py build FUN04      join the scene clips -> work/FUN04/narration.wav + timeline.json
  python audio.py short FUN04 0    cut Short 0 (spec.SHORTS[0]["scenes"]) out of narration.wav -> short0.wav + short0_timeline.json
"""
import importlib, json, os, sys
import numpy as np, soundfile as sf

HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
sys.path[:0] = [HERE, os.path.join(ROOT, "specs")]
LEAD_IN, GAP, TAIL = 0.7, 1.25, 2.8


def mono(path):
    a, sr = sf.read(path)
    return (a if a.ndim == 1 else a.mean(1)), sr


def find_beats(a, sr, n, thresh_db=-38.0, hop=0.01, min_sil=0.45):
    """Speech spans for n beats: the n-1 longest inner silences split the clip."""
    w = int(hop * sr)
    frames = len(a) // w
    rms = np.array([np.sqrt(np.mean(a[i * w:(i + 1) * w] ** 2) + 1e-12) for i in range(frames)])
    db = 20 * np.log10(rms / (rms.max() + 1e-12))
    voiced = db > thresh_db
    idx = np.where(voiced)[0]
    if len(idx) == 0: raise SystemExit("silent clip")
    start, end = idx[0], idx[-1]
    sil, i = [], start
    while i <= end:
        if not voiced[i]:
            j = i
            while j <= end and not voiced[j]: j += 1
            if (j - i) * hop >= min_sil: sil.append((j - i, i, j))
            i = j
        else:
            i += 1
    sil = sorted(sorted(sil, reverse=True)[:n - 1], key=lambda s: s[1])
    if len(sil) < n - 1:
        raise SystemExit(f"found only {len(sil)} pauses, need {n - 1}; did VoiceStudio keep the [pause] markers?")
    bounds, prev = [], start
    for _, s0, s1 in sil:
        bounds.append((round(prev * hop, 3), round(s0 * hop, 3))); prev = s1
    bounds.append((round(prev * hop, 3), round((end + 1) * hop, 3)))
    return bounds


def cmd_beats(vid):
    spec = importlib.import_module(vid); work = os.path.join(ROOT, "work", vid)
    out = []
    for i, sc in enumerate(spec.SCENES):
        f = os.path.join(work, "vs", f"scene{i:02d}.wav")
        a, sr = mono(f)
        b = find_beats(a, sr, len(sc["beats"]))
        out.append(dict(file=f, duration=len(a) / sr, beats=b))
        print(i, sc["label"], [f"{x:.2f}-{y:.2f}" for x, y in b])
    json.dump(out, open(os.path.join(work, "beats.json"), "w"), indent=1)


def cmd_build(vid):
    work = os.path.join(ROOT, "work", vid)
    B = json.load(open(os.path.join(work, "beats.json")))
    SR = None; parts, t, timing = [], LEAD_IN, []
    for sc in B:
        a, sr = mono(sc["file"])
        if SR is None: SR = sr; parts.append(np.zeros(int(LEAD_IN * SR)))
        assert sr == SR
        s0, s1 = sc["beats"][0][0], sc["beats"][-1][1]
        clip = a[int(max(0, s0 - 0.05) * SR): int(min(len(a) / SR, s1 + 0.12) * SR)]
        off = t - (s0 - 0.05)
        timing.append([(round(b0 + off, 3), round(b1 + off, 3)) for b0, b1 in sc["beats"]])
        parts.append(clip); t += len(clip) / SR
        parts.append(np.zeros(int(GAP * SR))); t += GAP
    parts[-1] = np.zeros(int(TAIL * SR))
    audio = np.concatenate(parts).astype(np.float32)
    sf.write(os.path.join(work, "narration.wav"), audio, SR)
    json.dump(dict(total=round(len(audio) / SR, 3), scenes=timing), open(os.path.join(work, "timeline.json"), "w"), indent=1)
    print("total", round(len(audio) / SR, 2), "s")


def cmd_short(vid, n):
    spec = importlib.import_module(vid); work = os.path.join(ROOT, "work", vid)
    TL = json.load(open(os.path.join(work, "timeline.json")))
    a, SR = mono(os.path.join(work, "narration.wav"))
    parts, t, timing = [np.zeros(int(0.35 * SR))], 0.35, []
    for si in spec.SHORTS[n]["scenes"]:
        beats = TL["scenes"][si]
        s0, s1 = beats[0][0] - 0.05, beats[-1][1] + 0.12
        clip = a[int(s0 * SR): int(s1 * SR)]
        off = t - s0
        timing.append([(round(b0 + off, 3), round(b1 + off, 3)) for b0, b1 in beats])
        parts.append(clip); t += len(clip) / SR
        parts.append(np.zeros(int(0.9 * SR))); t += 0.9
    parts[-1] = np.zeros(int(2.4 * SR))
    audio = np.concatenate(parts).astype(np.float32)
    sf.write(os.path.join(work, f"short{n}.wav"), audio, SR)
    json.dump(dict(total=round(len(audio) / SR, 3), scenes=timing), open(os.path.join(work, f"short{n}_timeline.json"), "w"), indent=1)
    print("short", n, "total", round(len(audio) / SR, 2), "s")


BEAT_PAUSE, SCENE_PAUSE = " [pause 1200ms] ", " [pause 2500ms] "


def cmd_script(vid, max_chars=5000):
    """Group scenes into as few VoiceStudio takes as fit in max_chars -> work/<ID>/takeNN.txt + takes.json."""
    spec = importlib.import_module(vid); work = os.path.join(ROOT, "work", vid); os.makedirs(work, exist_ok=True)
    texts = [BEAT_PAUSE.join(sc["beats"]) for sc in spec.SCENES]
    takes, cur = [], []
    for i, t in enumerate(texts):
        if cur and len(SCENE_PAUSE.join([texts[j] for j in cur] + [t])) > max_chars:
            takes.append(cur); cur = []
        cur.append(i)
    takes.append(cur)
    for k, g in enumerate(takes):
        txt = SCENE_PAUSE.join(texts[j] for j in g)
        open(os.path.join(work, f"take{k:02d}.txt"), "w").write(txt)
        print(f"take{k:02d}: scenes {g[0]}-{g[-1]}, {len(txt)} chars")
    json.dump(takes, open(os.path.join(work, "takes.json"), "w"))


def cmd_split(vid):
    """Cut vs/takeNN.wav into vs/sceneNN.wav at the longest silences (the 2.5 s scene pauses)."""
    work = os.path.join(ROOT, "work", vid); takes = json.load(open(os.path.join(work, "takes.json")))
    for k, g in enumerate(takes):
        a, sr = mono(os.path.join(work, "vs", f"take{k:02d}.wav"))
        if len(g) == 1:
            sf.write(os.path.join(work, "vs", f"scene{g[0]:02d}.wav"), a, sr); print(f"take{k:02d} -> scene{g[0]:02d}"); continue
        hop = 0.01; w = int(hop * sr); fr = len(a) // w
        rms = np.array([np.sqrt(np.mean(a[i * w:(i + 1) * w] ** 2) + 1e-12) for i in range(fr)])
        voiced = 20 * np.log10(rms / (rms.max() + 1e-12)) > -38.0
        sil, i = [], 0
        while i < fr:
            if not voiced[i]:
                j = i
                while j < fr and not voiced[j]: j += 1
                if i > 0 and j < fr: sil.append((j - i, i, j))
                i = j
            else: i += 1
        cuts = sorted(sorted(sil, reverse=True)[:len(g) - 1], key=lambda s: s[1])
        if len(cuts) < len(g) - 1: raise SystemExit(f"take{k:02d}: found {len(cuts)} scene pauses, need {len(g) - 1}")
        lens = [c[0] * hop for c in cuts]
        nxt = sorted(sil, reverse=True)[len(g) - 1][0] * hop if len(sil) >= len(g) else 0
        print(f"take{k:02d}: scene pauses {[round(x, 2) for x in lens]} s, next longest {nxt:.2f} s")
        if min(lens) < nxt + 0.4: raise SystemExit(f"take{k:02d}: scene pauses aren't clearly longer than beat pauses; record those scenes separately")
        edges = [0] + [(c[1] + c[2]) // 2 * w for c in cuts] + [len(a)]
        for n, sc in enumerate(g):
            sf.write(os.path.join(work, "vs", f"scene{sc:02d}.wav"), a[edges[n]:edges[n + 1]], sr)
        print(f"take{k:02d} -> scenes {g}")


if __name__ == "__main__":
    c, vid = sys.argv[1], sys.argv[2]
    {"beats": lambda: cmd_beats(vid), "build": lambda: cmd_build(vid), "short": lambda: cmd_short(vid, int(sys.argv[3])),
     "script": lambda: cmd_script(vid, int(sys.argv[3]) if len(sys.argv) > 3 else 5000),
     "split": lambda: cmd_split(vid)}[c]()
