"""Chọn 1 ảnh trong thư mục ảnh của dự án cho một bài social, không trùng ảnh bài khác.
Dùng: python chon-anh.py <ô> [--khac] --du-an <mã> --kho <thư mục ảnh>
  <ô>     mã ô trong lịch, ví dụ V4. Chạy lại cùng ô thì ra đúng ảnh cũ.
  --khac  bỏ ảnh đang chọn, lấy ảnh khác.
  --du-an, --kho  mã dự án trong app và thư mục ảnh của dự án đó.
Ra: dang-bai/<mã>/<ô>/, có anh.jpg (khổ gốc) và anh-vuong.jpg (1400x1400, làm bìa podcast).
Chỉ đọc kho ảnh, không sửa hay xóa ảnh gốc."""
import hashlib, json, os, random, re, sys
from PIL import Image, ImageFilter, ImageOps

HERE = os.path.dirname(os.path.abspath(__file__))
SOCIAL = os.path.dirname(HERE)
KHO = OUT = SO = ''
RIENG = True


def dat(du_an='', kho=''):
    """Chọn kho ảnh và sổ ảnh đã dùng của dự án."""
    global KHO, OUT, SO
    if not re.fullmatch(r'[a-z0-9-]{1,40}', du_an or ''): sys.exit('Thiếu hoặc sai mã dự án.')
    if not kho: sys.exit('Thiếu thư mục ảnh của dự án.')
    KHO = os.path.abspath(kho)
    if not os.path.isdir(KHO): sys.exit('Không thấy thư mục ảnh ' + KHO)
    OUT = os.path.join(SOCIAL, 'dang-bai', du_an); SO = os.path.join(OUT, 'anh-da-dung.json')
    os.makedirs(OUT, exist_ok=True)


def kho():
    """Mọi ảnh trong thư mục và thư mục con, trừ logo, banner, icon."""
    return sorted(os.path.join(d, f) for d, _, fs in os.walk(KHO) for f in fs
                  if f.lower().endswith(('.jpg', '.jpeg', '.png', '.webp')) and not re.search(r'logo|banner|icon', f, re.I))


def main():
    sys.stdout.reconfigure(encoding='utf-8')
    a, opt = [x for x in sys.argv[1:] if x != '--khac'], {}
    for k in ('--du-an', '--kho'):
        if k in a[:-1]: i = a.index(k); opt[k] = a[i + 1]; del a[i:i + 2]
    dat(opt.get('--du-an', ''), opt.get('--kho', ''))
    if len(a) != 1 or not re.fullmatch(r'[A-Za-z]{1,3}\d{1,3}|web-\d{1,4}-S\d{1,3}', a[0]):
        sys.exit('Dùng: python chon-anh.py <ô> [--khac] --du-an <mã> --kho <thư mục ảnh>')
    o = a[0].upper()
    so = json.load(open(SO, encoding='utf-8')) if os.path.exists(SO) else {}
    bai, bo = so.setdefault('bai', {}), so.setdefault('bo', [])
    cu = bai.get(o)
    if cu and '--khac' in sys.argv:
        bo.append(cu['ma']); cu = None; del bai[o]
    if cu and os.path.exists(os.path.join(KHO, cu['anh'])):
        p, ma = os.path.join(KHO, cu['anh']), cu['ma']
    else:
        l = kho()
        if not l: sys.exit('Không thấy ảnh nào trong ' + KHO)
        dung, cam = {v['ma'] for v in bai.values()}, set(bo)
        random.shuffle(l)
        p = None
        for luot in (dung | cam, cam):           # hết ảnh mới thì mới dùng lại ảnh cũ
            for x in l:
                try:
                    ma = hashlib.md5(open(x, 'rb').read()).hexdigest()
                    if ma in luot: continue
                    with Image.open(x) as im:
                        im.load()
                        if min(im.size) < 500: continue
                    p = x; break
                except OSError:
                    continue
            if p: break
        if not p: sys.exit('Không còn ảnh nào dùng được.')
    d = os.path.join(OUT, o)
    os.makedirs(d, exist_ok=True)
    im = ImageOps.exif_transpose(Image.open(p)).convert('RGB')
    im.thumbnail((2000, 2000))
    im.save(os.path.join(d, 'anh.jpg'), quality=92)
    nen = ImageOps.fit(im, (1400, 1400)).filter(ImageFilter.GaussianBlur(40))
    giua = ImageOps.contain(im, (1400, 1400), Image.LANCZOS)
    nen.paste(giua, ((1400 - giua.width) // 2, (1400 - giua.height) // 2))
    nen.save(os.path.join(d, 'anh-vuong.jpg'), quality=90)
    bai[o] = {'anh': os.path.relpath(p, KHO), 'ma': ma}
    with open(SO + '.tmp', 'w', encoding='utf-8') as f:
        json.dump(so, f, ensure_ascii=False, indent=1)
    os.replace(SO + '.tmp', SO)
    print(os.path.join(d, 'anh.jpg'), f'{im.width}x{im.height}', '| gốc:', bai[o]['anh'])


if __name__ == '__main__':
    main()
