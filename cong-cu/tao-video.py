"""Ghép ảnh trong thư mục ảnh của dự án với giọng đọc thành video MP4 1920x1080 cho YouTube.
Dùng: python tao-video.py <bai.json> <video.mp4> [--bo 14,19]
Kèm theo <video>-xem.jpg: bảng ảnh có đánh số để soát. --bo cấm hẳn các ảnh mang số đó rồi ghép lại.
bai.json: {"id": "J4", "topic": "...", "content": "...", "brand": "...", "footer": ["...", "..."]}
Phải có thêm: "duan": mã dự án, "kho": thư mục ảnh, "logo": đường dẫn hoặc trống, "lang": "vi" hoặc "en".
Ảnh đầu là tiêu đề, mỗi ảnh sau khoảng 7 giây. Giọng đọc lấy từ tao-audio.py (giọng Google).
Có sẵn audio.mp3 cạnh bai.json và mới hơn bai.json thì dùng luôn, không tạo lại."""
import hashlib, importlib.util, json, math, os, random, subprocess, sys, tempfile
from PIL import Image, ImageDraw, ImageEnhance, ImageFilter, ImageFont, ImageOps

HERE = os.path.dirname(os.path.abspath(__file__))
W, H, GIAY, FPS = 1920, 1080, 7.0, 25
sp = importlib.util.spec_from_file_location('chon_anh', os.path.join(HERE, 'chon-anh.py'))
CA = importlib.util.module_from_spec(sp); sp.loader.exec_module(CA)


def font(size, dam=True):
    return ImageFont.truetype(os.path.join(os.environ.get('WINDIR', r'C:\Windows'), 'Fonts', 'segoeuib.ttf' if dam else 'segoeui.ttf'), size)


def khung(im):
    im = ImageOps.exif_transpose(im).convert('RGB')
    nen = ImageEnhance.Brightness(ImageOps.fit(im, (W, H)).filter(ImageFilter.GaussianBlur(45))).enhance(.6)
    g = ImageOps.contain(im, (W, H), Image.LANCZOS)
    nen.paste(g, ((W - g.width) // 2, (H - g.height) // 2))
    return nen


def tieu_de(p):
    im = Image.new('RGB', (W, H), '#ffe03d'); d = ImageDraw.Draw(im)
    logo = p.get('logo', '')
    if logo and not os.path.exists(logo): sys.exit('Không thấy logo ' + logo)
    if logo:
        g = Image.open(logo).convert('RGBA'); l = Image.new('RGBA', (max(g.size),) * 2, 'white'); l.alpha_composite(g, ((l.width - g.width) // 2, (l.height - g.height) // 2)); l = l.convert('RGB').resize((190, 190), Image.LANCZOS); m = Image.new('L', (760, 760)); ImageDraw.Draw(m).ellipse((0, 0, 759, 759), fill=255)
        im.paste(l, (130, 110), m.resize((190, 190), Image.LANCZOS))
    d.text((360 if logo else 130, 205), p.get('brand', ''), font=font(58), fill='#14120b', anchor='lm')
    for s in range(116, 50, -6):
        f, dong, cur = font(s), [], ''
        for c in p['topic'].split():
            if cur and d.textlength(cur + ' ' + c, font=f) > W - 260: dong.append(cur); cur = c
            else: cur = (cur + ' ' + c).strip()
        dong.append(cur)
        if len(dong) <= 3: break
    y = 590 - len(dong) * s * 1.25 / 2
    for x in dong: d.text((130, y), x, font=f, fill='#14120b'); y += s * 1.25
    d.rectangle((130, y + 30, 330, y + 48), fill='#d5190f')
    for i, x in enumerate(p.get('footer', [])): d.text((130, 890 + i * 60), x, font=font(40, False), fill='#14120b')
    return im


def main():
    a = sys.argv[1:]; loai = []
    if '--bo' in a: i = a.index('--bo'); loai = [int(x) for x in a[i + 1].split(',')]; del a[i:i + 2]
    if len(a) != 2: sys.exit('Dùng: python tao-video.py <bai.json> <video.mp4> [--bo 14,19]')
    src, out = map(os.path.abspath, a)
    p = json.load(open(src, encoding='utf-8-sig')); CA.dat(p.get('duan', ''), p.get('kho', ''))
    ke = os.path.splitext(out)[0] + '-anh.json'
    so = json.load(open(CA.SO, encoding='utf-8')) if os.path.exists(CA.SO) else {}
    if loai:
        cu = json.load(open(ke, encoding='utf-8'))
        so.setdefault('bai', {}); so.setdefault('bo', []).extend(cu[k - 1] for k in loai if 1 <= k <= len(cu))
        with open(CA.SO, 'w', encoding='utf-8') as f: json.dump(so, f, ensure_ascii=False, indent=1)
    if not p.get('topic') or not p.get('content', '').strip(): sys.exit('Bài thiếu chủ đề hoặc nội dung.')
    au = os.path.join(os.path.dirname(src), 'audio.mp3')
    if not os.path.exists(au) or os.path.getmtime(au) < os.path.getmtime(src):
        if subprocess.run([sys.executable, os.path.join(HERE, 'tao-audio.py'), src, au]).returncode: sys.exit('Chưa tạo được giọng đọc.')
    dai = float(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', au], capture_output=True, text=True, check=True).stdout) + 1.5
    n = max(2, math.ceil(dai / GIAY))
    l = CA.kho(); random.Random(hashlib.md5((p.get('id', '') + p['topic']).encode()).hexdigest()).shuffle(l)
    anh, thay, muc, mas = [], set(so.get('bo', [])), {}, []
    # mỗi thư mục tối đa 1 ảnh để video đa dạng; kho riêng có ít thư mục thì nới dần
    for tran, x in [(k, x) for k in (range(1, n) if CA.RIENG else (1,)) for x in l]:
        if len(anh) == n - 1: break
        t = os.path.dirname(os.path.relpath(x, CA.KHO)).split(os.sep)[0] if CA.RIENG else os.path.relpath(x, CA.KHO).split(os.sep)[0]
        if muc.get(t, 0) >= tran: continue
        try:
            b = open(x, 'rb').read(); ma = hashlib.md5(b).hexdigest()
            with Image.open(x) as im:
                if ma in thay or min(im.size) < 500: continue
                anh.append((x, khung(im))); thay.add(ma); mas.append(ma); muc[t] = muc.get(t, 0) + 1
        except OSError: continue
    if not anh: sys.exit('Không thấy ảnh nào.')
    with tempfile.TemporaryDirectory() as t:
        ds = [tieu_de(p)] + [a[1] for a in anh]
        moi = dai / len(ds)
        for i, im in enumerate(ds): im.save(os.path.join(t, f'{i:03}.jpg'), quality=93)
        with open(os.path.join(t, 'ds.txt'), 'w') as f:
            for i in range(len(ds)): f.write(f"file '{i:03}.jpg'\nduration {moi:.3f}\n")
            f.write(f"file '{len(ds) - 1:03}.jpg'\n")
        nhac = next((x for x in (os.path.join(HERE, k) for k in ('nhac-rieng.mp3', 'nhac-nen.wav')) if os.path.exists(x)), None)
        if not nhac:                             # lần đầu dùng thì tự tạo nhạc nền
            subprocess.run([sys.executable, os.path.join(HERE, 'tao-nhac.py')], check=True); nhac = os.path.join(HERE, 'nhac-nen.wav')
        # nhạc đưa về cùng mức, để nhỏ dưới giọng đọc và tự nhỏ thêm khi có tiếng nói
        loc = (f'[0:v]fps={FPS},format=yuv420p[v];[1:a]aresample=44100,aformat=channel_layouts=stereo,apad,asplit[g][k];'
               f'[2:a]aresample=44100,aformat=channel_layouts=stereo,loudnorm=I=-27:TP=-6:LRA=7,aresample=44100,afade=t=in:d=1.5,afade=t=out:st={dai - 2:.2f}:d=2[n];'
               '[n][k]sidechaincompress=threshold=0.03:ratio=3:attack=80:release=500[m];[g][m]amix=inputs=2:duration=first:normalize=0,alimiter=limit=0.89[a]')
        subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'concat', '-safe', '0', '-i', os.path.join(t, 'ds.txt'), '-i', au, '-stream_loop', '-1', '-i', nhac,
                        '-filter_complex', loc, '-map', '[v]', '-map', '[a]', '-t', f'{dai:.3f}', '-c:v', 'libx264', '-preset', 'veryfast', '-tune', 'stillimage',
                        '-crf', '24', '-c:a', 'aac', '-b:a', '128k', '-ar', '44100', '-movflags', '+faststart',
                        '-metadata', 'title=' + p['topic'], out], check=True)
    json.dump(mas, open(ke, 'w', encoding='utf-8'))
    cot = 5; b = Image.new('RGB', (cot * 380, math.ceil(len(anh) / cot) * 214)); d = ImageDraw.Draw(b)
    for i, (_, im) in enumerate(anh):
        x, y = i % cot * 380, i // cot * 214
        b.paste(im.resize((380, 214)), (x, y)); d.rectangle((x, y, x + 50, y + 34), fill='#d5190f'); d.text((x + 25, y + 17), str(i + 1), font=font(24), fill='white', anchor='mm')
    b.save(os.path.splitext(out)[0] + '-xem.jpg', quality=88)
    mb = os.path.getsize(out) / 1e6
    print(f'{out} {mb:.1f} MB, {dai:.0f} giây, {len(ds)} ảnh')


if __name__ == '__main__':
    sys.stdout.reconfigure(encoding='utf-8')
    main()
