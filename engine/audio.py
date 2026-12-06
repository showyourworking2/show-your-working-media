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


if __name__ == "__main__":
    c, vid = sys.argv[1], sys.argv[2]
    {"beats": lambda: cmd_beats(vid), "build": lambda: cmd_build(vid), "short": lambda: cmd_short(vid, int(sys.argv[3]))}[c]()
