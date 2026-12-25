"""Lọc lệnh đang chờ trong app. Chỉ đọc.  python loc-lenh.py <file db_get project> <file db_list channels>"""
import json, sys
from datetime import datetime, timezone
sys.stdout.reconfigure(encoding="utf-8")


def L(f):
    return [json.loads(x) for x in open(f, encoding="utf-8-sig") if x.strip().startswith("{")]


def t(s):
    try:
        return datetime.fromisoformat(str(s).replace("Z", "+00:00"))
    except ValueError:
        return datetime(2000, 1, 1, tzinfo=timezone.utc)


r = L(sys.argv[1])[0]
p, now, ra = r.get("data", r), datetime.now(timezone.utc), []
for c in L(sys.argv[2]):
    d = c.get("data", {})
    a = d.get("ask")
    if isinstance(a, dict) and a.get("s") in ("check", "open") and (now - t(a.get("at"))).total_seconds() > 60:
        m = a.get("m") or ""
        if not m or "Claude in Chrome" in m:
            ra.append(f"{'KIEM TRA DANG NHAP' if a['s'] == 'check' else 'MO TRANG DANG NHAP'} {c['id']} {d.get('name')} {d.get('url')} (v{c.get('version')})")
if t((p.get("sbq") or {}).get("at")) > t((p.get("sbr") or {}).get("at")):
    ra.append("LAY KET QUA SINBYTE")
sb = p.get("sb") or {}
if sb.get("st") == "wait":
    ra.append(f"GUI SINBYTE lo {sb.get('id')}, {len(sb.get('us') or [])} link: HOI CHU DU AN TRUOC")
gq = p.get("gq") or {}
if gq.get("us") and (now - t(gq.get("dang"))).total_seconds() > 2700:
    ra.append(f"CHECK GOOGLE luot {gq.get('id')}, {len(gq['us'])} link")
if p.get("brandAt") and t(p["brandAt"]) > t((p.get("brandD") or {}).get("at")) and (now - t(p["brandAt"])).total_seconds() < 3600:
    ra.append("DOC LINK THUONG HIEU")
print("truc:", (p.get("truc") or {}).get("id"))
print("\n".join(ra) or "KHONG CO LENH")
