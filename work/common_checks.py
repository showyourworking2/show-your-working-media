"""Shared anchor/packaging checks used by work/<ID>/check.py."""
def structure(S):
    for si, sc in enumerate(S.SCENES):
        for (bi, kind, html, at, extra) in sc["els"]:
            assert bi < len(sc["beats"]), (si, bi)
            if at: assert at in sc["beats"][bi], (si, bi, at)
        if sc.get("right"): assert sc["right_at"] in sc["beats"][sc["right_beat"]], si
        if "pause" in sc: assert "Pause the video" in sc["beats"][sc["pause"]]
    assert 7 <= len(S.SCENES) <= 10
    assert len(S.YT["chapters"]) == len(S.SCENES)
    assert len(S.YT["title"]) <= 60, len(S.YT["title"])
    assert "<" not in S.YT["hook"] and ">" not in S.YT["hook"]
    assert len(S.THUMB["title_a"] + S.THUMB["title_b"]) <= 22 and len(S.THUMB["stamp_small"]) <= 10
    words = sum(len(b.split()) for sc in S.SCENES for b in sc["beats"]); print("words", words, "≈ min", round(words / 150, 1))
    sw = sum(len(b.split()) for i in S.SHORTS[0]["scenes"] for b in S.SCENES[i]["beats"]); print("short words", sw, "≈ s", round(sw / 2.5))
    assert 45 <= sw / 2.5 <= 90
