"""EAR02: recompute every time shown or spoken (datetime + the tz database); check anchors/packaging."""
import sys, os
from datetime import datetime as DT, timedelta as TD, timezone as TZ
from zoneinfo import ZoneInfo as Z
from sympy import Rational as R
H = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [os.path.join(H, "../../engine"), os.path.join(H, "../../specs"), os.path.join(H, "..")]
import EAR02 as S
from common_checks import structure
f = lambda d: d.strftime("%a %H:%M")
A = lambda c: Z("Australia/" + c)
assert R(360, 24) == 15 and R(60, 15) == 4 and R(135 + 60, 15) == 13
wed = DT(2026, 1, 7, 8); assert f(wed) == "Wed 08:00" and f(wed - TD(hours=13)) == "Tue 19:00"
off = lambda c, m: DT(2026, m, 15, tzinfo=A(c)).utcoffset() / TD(hours=1)
for c, st, dst in [("Perth", 8, 8), ("Darwin", 9.5, 9.5), ("Adelaide", 9.5, 10.5), ("Brisbane", 10, 10), ("Sydney", 10, 11), ("Melbourne", 10, 11), ("Hobart", 10, 11), ("Canberra", 10, 11)]:
    assert (off(c, 7), off(c, 1)) == (st, dst), c
u = DT(2026, 1, 9, 17, 30, tzinfo=A("Perth")); assert f(u) == "Fri 17:30" and f(u.astimezone(TZ.utc)) == "Fri 09:30"
assert [f(u.astimezone(A(c))) for c in ("Brisbane", "Adelaide", "Sydney")] == ["Fri 19:30", "Fri 20:00", "Fri 20:30"]
d = DT(2026, 12, 8, 10, tzinfo=A("Sydney")).astimezone(TZ.utc); l = d + TD(hours=14); la = l.astimezone(Z("America/Los_Angeles"))
assert (f(d), f(l), f(la)) == ("Mon 23:00", "Tue 13:00", "Tue 05:00") and la.utcoffset() == TD(hours=-8) and la.date() == DT(2026, 12, 8).date()
assert 11 + 8 == 19 and 14 - 19 == -5
assert f(wed.replace(hour=5) - TD(hours=8)) == "Tue 21:00" and f(wed.replace(hour=5) + TD(hours=8)) == "Wed 13:00"
p = DT(2026, 1, 8, 18, 45, tzinfo=TZ(TD(hours=8))); e = DT(2026, 1, 9, 4, 15, tzinfo=TZ.utc)
assert f(p) == "Thu 18:45" and f(p.astimezone(TZ.utc)) == "Thu 10:45" and e - p == TD(hours=17, minutes=30)
assert f(e.astimezone(TZ(TD(hours=10)))) == "Fri 14:15"
structure(S)
for sc in S.SCENES: assert len(sc["els"]) <= 7
print("EAR02 check: all values and anchors OK")
