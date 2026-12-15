"""Print, per playlist, the syllabus order (queue.json `pos`) of every live/scheduled video as YouTube ids.
Usage: python3 tools/playlist_order.py > /tmp/target.json   (then compare with the order YouTube shows; see RUNBOOK step 9b)"""
import json
q = json.load(open(__file__.rsplit('/', 2)[0] + '/queue.json'))
exp = {}
for v in q['videos']:
    if v.get('yt_id') and v['status'] in ('live', 'scheduled'):
        for pl in v['playlists']:
            exp.setdefault(pl['name'], []).append((pl['pos'], v['order'], v['yt_id']))
print(json.dumps({n: [y for _, _, y in sorted(l)] for n, l in exp.items()}, ensure_ascii=False))
