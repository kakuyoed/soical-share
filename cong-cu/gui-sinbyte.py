"""Gửi link đi index qua Sinbyte. Không bao giờ in API key.
  python gui-sinbyte.py kiem-tra                 kiểm tra key (không tốn credit)
  python gui-sinbyte.py gui <file db_get> <mã lô> gửi lô đang chờ trong field sb (tốn credit)
  python gui-sinbyte.py xem <mã task>            xem một task đã gửi
  python gui-sinbyte.py ket-qua <file db_get>    lấy kết quả index cho các link trong field sbq (không tốn credit)
  python gui-sinbyte.py doi-key <file db_get>    nhận key mới từ rieng/sinbyte, thử, rồi lưu vào api-key.txt
"""
import json, re, sys, time, urllib.error, urllib.request
from datetime import datetime, timezone
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
API = "https://app.sinbyte.com/api/indexing/"
DIR = Path(__file__).resolve().parent.parent / "sinbyte"
LOG = DIR / "nhat-ky.json"
MAX = 100


def out(**k):
    print(json.dumps(k, ensure_ascii=False, indent=1))
    sys.exit(0 if k.get("ok") else 1)


def key():
    f = DIR / "api-key.txt"
    t = f.read_text(encoding="utf-8-sig") if f.exists() else ""
    ks = [x.strip() for x in t.splitlines() if x.strip() and not x.strip().startswith("#")]
    if len(ks) != 1 or not re.fullmatch(r"[\w.\-]{8,200}", ks[0]):
        out(ok=False, loi="chua-co-key", ghi_chu=f"Chưa có API key hợp lệ (cần đúng một dòng) trong {f}")
    return ks[0]


class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, *a):
        return None


def call(k, path="", body=None):
    url = API + path + ("" if body else "?apikey=" + k)
    data = json.dumps({"apikey": k, **body}).encode() if body else None
    h = {"Accept": "application/json", "Content-Type": "application/json", "User-Agent": "index-client/1.0"}
    try:
        with urllib.request.build_opener(NoRedirect).open(urllib.request.Request(url, data, h), timeout=60) as r:
            code, t = r.status, r.read().decode("utf-8", "replace")
    except urllib.error.HTTPError as e:
        code, t = e.code, e.read().decode("utf-8", "replace")
    except Exception as e:
        return 0, type(e).__name__
    t = t.replace(k, "***")
    try:
        return code, json.loads(t)
    except ValueError:
        return code, t[:600]


def good(code, r):
    if not 200 <= code < 300 or not isinstance(r, (dict, list)):
        return False
    if isinstance(r, dict):
        s = str(r.get("status", "")).lower()
        return not (r.get("error") or r.get("errors") or r.get("success") is False or s in ("error", "fail", "failed", "false"))
    return True


def doi_key(f):
    f = Path(f)
    d = json.loads(next(x for x in f.read_text(encoding="utf-8-sig").splitlines() if x.strip()))
    k = str(d.get("data", d).get("k") or "").strip()
    if not re.fullmatch(r"[\w.\-]{8,200}", k):
        out(ok=False, loi="khong-co-key", ghi_chu="Không có key hợp lệ trong rieng/sinbyte")
    c, r = call(k)
    if not good(c, r):
        out(ok=False, loi="key-sai" if 400 <= c < 500 else "khong-ro", http=c, ghi_chu="Giữ nguyên key cũ")
    DIR.mkdir(exist_ok=True)
    (DIR / "api-key.txt").write_text("# API key Sinbyte. Doi key trong app, tab Gui index.\n" + k + "\n", encoding="utf-8")
    f.unlink()  # file db_get có chứa key
    out(ok=True, http=c, tail=k[-4:])


def hk(u):
    """Giống hàm hk trong app."""
    a, b, w = 5381, 52711, u.encode("utf-16-le")
    for i in range(0, len(w), 2):
        c = w[i] | w[i + 1] << 8
        a = (a * 33 ^ c) & 0xFFFFFFFF
        b = (b * 31 + c) & 0xFFFFFFFF

    def s36(n):
        o = ""
        while n:
            n, x = divmod(n, 36)
            o = "0123456789abcdefghijklmnopqrstuvwxyz"[x] + o
        return o or "0"
    return "l" + s36(a) + s36(b)


def nu(u):
    m = re.match(r"https?://(?:www\.|m\.)?([^/?#]+)([^#]*)", u.strip(), re.I)
    return m.group(1).lower() + m.group(2).rstrip("/") if m else u


def ket_qua(f):
    d = json.loads(next(x for x in Path(f).read_text(encoding="utf-8-sig").splitlines() if x.strip()))
    q = d.get("data", d).get("sbq") or {}
    want = {}
    for u in q.get("us", []):
        want.setdefault(nu(u), []).append(u)
    if not want:
        out(ok=False, loi="khong-co-link", ghi_chu="Field sbq.us trống")
    k = key()
    c, L = call(k)
    if not good(c, L) or not isinstance(L, list):
        out(ok=False, loi="khong-doc-duoc", http=c, tra_loi=str(L)[:600])
    now, m, hong = datetime.now(timezone.utc), {}, 0
    L = sorted((t for t in L if isinstance(t, dict) and str(t.get("id", "")).isdigit()), key=lambda t: str(t.get("added_at", "")))
    for t in L[-80:]:  # cũ trước, mới sau
        c, r = call(k, f"{t['id']}/")
        time.sleep(0.3)
        if not good(c, r) or not isinstance(r, dict):
            hong += 1
            continue
        try:
            t0 = datetime.fromisoformat(r["added_at"])
        except (KeyError, TypeError, ValueError):
            hong += 1
            continue
        # Sinbyte chốt kết quả sau 4 ngày (cộng số ngày rải đều); trước đó "no" chưa phải là không index
        xong = (now - t0).total_seconds() / 86400 >= 4 + int(r.get("dripfeed") or 0)
        for x in r.get("urls") or []:
            for u in want.get(nu(str(x.get("url", ""))), []):
                s = "yes" if x.get("indexed") == "yes" else "no" if xong and x.get("indexed") == "no" else ""
                cu = m.get(hk(u), {})
                m[hk(u)] = {"d": t0.strftime("%Y-%m-%d"), "s": "yes" if cu.get("s") == "yes" else s}
    # credit đã dùng từ lúc chủ dự án nhập số credit (sbq.cr); gửi thường 3, gửi tức thì 30 mỗi link; `total` có thể giảm sau khi gửi nên lấy số link đã gửi
    used, cr = 0, str(q.get("cr") or "")
    for t in L if cr else []:
        try:
            if datetime.fromisoformat(t["added_at"]) > datetime.fromisoformat(cr.replace("Z", "+00:00")):
                used += max(int(t.get(k) or 0) for k in ("total", "total_submitted", "submitted_count")) * (3 if t.get("submission_type", "fast") == "fast" else 30)
        except (KeyError, TypeError, ValueError):
            pass
    v = [x["s"] for x in m.values()]
    out(ok=True, so_task=len(L), task_loi=hong, da_index=v.count("yes"), chua=v.count("no"), dang_cho=v.count(""),
        sbr={"at": now.strftime("%Y-%m-%dT%H:%M:%S.000Z"), "m": m, "cr": cr, "used": used})


def main():
    a = sys.argv[1:]
    if a[:1] == ["kiem-tra"]:
        k = key()
        c, r = call(k)
        out(ok=good(c, r), http=c, tail=k[-4:], tra_loi=json.dumps(r, ensure_ascii=False)[:1200])
    if a[:1] == ["xem"] and len(a) == 2 and a[1].isdigit():
        c, r = call(key(), a[1] + "/")
        out(ok=good(c, r), http=c, tra_loi=json.dumps(r, ensure_ascii=False)[:6000])
    if a[:1] == ["doi-key"] and len(a) == 2:
        doi_key(a[1])
    if a[:1] == ["ket-qua"] and len(a) == 2:
        ket_qua(a[1])
    if a[:1] != ["gui"] or len(a) != 3:
        out(ok=False, loi="sai-lenh", ghi_chu=__doc__)
    d = json.loads(next(x for x in Path(a[1]).read_text(encoding="utf-8-sig").splitlines() if x.strip()))
    p = d.get("data", d)
    sb = p.get("sb") or {}
    if sb.get("id") != a[2] or sb.get("st") != "wait":
        out(ok=False, loi="lo-khong-cho", ghi_chu="Lô này không còn chờ gửi")
    us = list(dict.fromkeys(u for u in sb.get("us", []) if isinstance(u, str) and re.fullmatch(r"https?://[^\s\"<>]+", u)))
    if not us or len(us) > MAX or len(us) != len(sb["us"]):
        out(ok=False, loi="link-sai", ghi_chu=f"Có link không hợp lệ, trùng, hoặc quá {MAX} link")
    drip = max(0, min(30, int(sb.get("drip") or 0)))
    k = key()
    log = json.loads(LOG.read_text(encoding="utf-8")) if LOG.exists() else {}
    if a[2] in log:
        out(ok=False, loi="da-gui-roi", ghi_chu="Lô này đã gửi một lần, không gửi lại để khỏi tốn credit", nhat_ky=log[a[2]])

    def save(**v):
        log[a[2]] = {**log.get(a[2], {}), **v}
        LOG.write_text(json.dumps(log, ensure_ascii=False, indent=1), encoding="utf-8")

    save(luc=time.strftime("%Y-%m-%dT%H:%M:%S"), du_an=p.get("name", ""), so_link=len(us), drip=drip, kq="dang-gui", link=us)
    c, r = call(k, "", {"name": f"{p.get('name', 'Social')} {time.strftime('%d-%m-%Y %H:%M')}", "dripfeed": drip, "urls": us})
    if good(c, r):
        save(kq="da-gui", http=c, tra_loi=r)
        out(ok=True, http=c, so_link=len(us), tra_loi=r)
    if 400 <= c < 500:  # bị từ chối rõ ràng, chưa tốn credit: cho gửi lại sau khi sửa
        log.pop(a[2])
        LOG.write_text(json.dumps(log, ensure_ascii=False, indent=1), encoding="utf-8")
        out(ok=False, loi="bi-tu-choi", http=c, tra_loi=r)
    save(kq="khong-ro", http=c, tra_loi=r)
    out(ok=False, loi="khong-ro", http=c, tra_loi=r, ghi_chu="Không chắc Sinbyte đã nhận chưa. Xem lịch sử trên Sinbyte trước khi gửi lại.")


main()
