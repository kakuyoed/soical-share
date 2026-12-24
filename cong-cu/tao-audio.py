"""Tạo file MP3 cho một bài Firstory bằng giọng tiếng Việt của Google Dịch (cần mạng).
Dùng: python tao-audio.py <bai.json> <audio.mp3>
bai.json: {"topic": "...", "content": "...", "brand": "Tên dự án", "lang": "vi"}   lang "en" thì đọc giọng tiếng Anh
Chỉ gửi cho Google phần lời đọc của bài, là nội dung sẽ đăng công khai."""
import json, os, re, subprocess, sys, tempfile, time, urllib.error, urllib.parse, urllib.request

SO = dict(zip('0123456789', 'không một hai ba bốn năm sáu bảy tám chín'.split()))
MAX = 180                                        # Google Dịch đọc tối đa khoảng 200 ký tự mỗi lần
LANG = '-50dB'
TL = 'vi'


def doc(s):
    """Đổi bài viết thành lời đọc: bỏ link, đọc rời số điện thoại, đọc rõ tên miền."""
    s = re.sub(r'\[([^\]]+)\]\((?:\([^\s()]*\)|[^()])*\)', r'\1', s)
    s = re.sub(r'https?://\S+', '', s.replace('⏩', '').replace('\ufe0f', ''))
    if TL == 'en':
        s = re.sub(r'\S+@\S+\.\w+', 'the email in the description', s)
    s = s if TL == 'en' else re.sub(r'\b0\d{2,3}[ .]?\d{3}[ .]?\d{3,4}\b', lambda m: ' '.join(SO[c] for c in m.group() if c.isdigit()), s)
    s = re.sub(r'\S+@\S+\.\w+', 'địa chỉ trong phần mô tả', s)
    s = s if TL == 'en' else re.sub(r'\b([a-z0-9-]+)\.(vn|com|net|org)\b', lambda m: m[1] + ' chấm ' + {'vn': 'vi en', 'com': 'com', 'net': 'nét', 'org': 'o rờ gờ'}[m[2].lower()], s, flags=re.I)
    s = s if TL == 'en' else re.sub(r'\bTP\.?\s*(?=[A-ZĐ])', 'thành phố ', s)
    s = re.sub(r'[*#_`>|]', ' ', s)
    out = []
    for d in s.splitlines():
        d = re.sub(r'\s+', ' ', d).strip(' -:')
        if re.search(r'\w', d):
            out.append(d if d[-1] in '.!?' else d + '.')
    return out


def cat(d):
    """Cắt đoạn thành mẩu ngắn, ưu tiên cắt ở cuối câu, rồi dấu phẩy, rồi khoảng trắng."""
    out, cur = [], ''
    for c in re.split(r'(?<=[.!?])\s+', d):
        while len(c) > MAX:
            i = max(c.rfind(', ', 0, MAX), c.rfind('; ', 0, MAX))
            i = i + 1 if i > 40 else c.rfind(' ', 0, MAX)
            if i <= 0: i = MAX
            if cur: out.append(cur); cur = ''
            out.append(c[:i].strip()); c = c[i:].strip()
        if cur and len(cur) + len(c) + 1 > MAX:
            out.append(cur); cur = ''
        cur = (cur + ' ' + c).strip()
    return out + ([cur] if cur else [])


def google(t):
    q = urllib.parse.urlencode({'ie': 'UTF-8', 'client': 'tw-ob', 'tl': TL, 'q': t})
    r = urllib.request.Request('https://translate.google.com/translate_tts?' + q, headers={'User-Agent': 'tao-audio/1.0'})
    for lan in range(3):
        try:
            with urllib.request.urlopen(r, timeout=20) as x:
                b = x.read()
                if 'audio' in x.headers.get('Content-Type', '') and len(b) > 500: return b
                loi = 'Google không trả về âm thanh'
        except urllib.error.HTTPError as e:
            loi = f'Google trả lỗi {e.code}'
            if e.code in (403, 429): break       # bị chặn hoặc giới hạn: dừng, không cố gọi tiếp
        except OSError as e:
            loi = f'Không kết nối được Google: {e}'
        time.sleep(2 * (lan + 1))
    sys.exit('Chưa tạo được audio. ' + loi)


def main():
    global TL
    if len(sys.argv) != 3:
        sys.exit('Dùng: python tao-audio.py <bai.json> <audio.mp3>')
    p = json.load(open(sys.argv[1], encoding='utf-8-sig'))
    TL = 'en' if p.get('lang') == 'en' else 'vi'
    if not p.get('content', '').strip():
        sys.exit('Bài chưa có nội dung.')
    loi = doc(p.get('topic', '')) + doc(p['content']) + ['Links are in the description.' if TL == 'en' else 'Các đường dẫn nằm trong phần mô tả.']
    out = os.path.abspath(sys.argv[2])
    gon = f'silenceremove=start_periods=1:start_threshold={LANG},areverse'
    ds = []
    with tempfile.TemporaryDirectory() as t:
        for d in loi:
            m = cat(d)
            for i, x in enumerate(m):
                f = os.path.join(t, f'{len(ds):04}')
                with open(f + '.mp3', 'wb') as w: w.write(google(x))
                nghi = 0.45 if i == len(m) - 1 else 0.15
                subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', f + '.mp3', '-af', f'{gon},{gon},apad=pad_dur={nghi}',
                                '-ar', '44100', '-ac', '1', f + '.wav'], check=True)
                ds.append(f"file '{os.path.basename(f)}.wav'")
                time.sleep(0.4)
        with open(os.path.join(t, 'ds.txt'), 'w') as w: w.write('\n'.join(ds))
        subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'concat', '-safe', '0', '-i', os.path.join(t, 'ds.txt'),
                        '-af', 'loudnorm=I=-14:TP=-1.5:LRA=11', '-ar', '44100', '-b:a', '96k', '-metadata', 'title=' + p.get('topic', ''),
                        '-metadata', 'artist=' + p.get('brand', ''), out], check=True)
    print(f'{out} {os.path.getsize(out)} byte, {len(ds)} mẩu, giọng Google')


if __name__ == '__main__':
    sys.stdout.reconfigure(encoding='utf-8')
    main()
