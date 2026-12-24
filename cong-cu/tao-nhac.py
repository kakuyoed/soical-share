"""Tạo nhạc nền nhẹ, tự tổng hợp bằng công thức nên không dính bản quyền. Ra nhac-nen.wav dài 38,4 giây, lặp liền mạch.
Dùng: python tao-nhac.py
Muốn dùng nhạc riêng: đặt file nhac-rieng.mp3 vào thư mục này, tao-video.py sẽ ưu tiên file đó."""
import os, wave
import numpy as np

SR, NHIP = 44100, 0.6                            # 100 nhịp/phút
HOP = [('C3', 'E4', 'G4', 'C5'), ('G2', 'D4', 'G4', 'B4'), ('A2', 'E4', 'A4', 'C5'), ('F2', 'F4', 'A4', 'C5')]
KIEU = [[0, 2, 1, 2, 3, 2, 1, 2], [0, 1, 2, 3, 2, 1, 2, 1]]
NOT = dict(zip('C D E F G A B'.split(), (0, 2, 4, 5, 7, 9, 11)))
hz = lambda x: 440 * 2 ** ((NOT[x[0]] + 12 * (int(x[1]) + 1) - 69) / 12)

khuon = 4 * NHIP
N = int(round(16 * khuon * SR))
mix = np.zeros((N, 2))


def dat(t, s, pan=0.0):                          # phần đuôi tràn qua cuối thì vòng về đầu, nên lặp không bị hụt
    i = (int(t * SR) + np.arange(len(s))) % N
    np.add.at(mix[:, 0], i, s * (1 - pan)); np.add.at(mix[:, 1], i, s * (1 + pan))


def dan(f, d=1.8, g=.12):
    t = np.arange(int(d * SR)) / SR
    return g * np.minimum(t / .006, 1) * sum(a * np.sin(2 * np.pi * f * k * t) * np.exp(-t * (2.2 + 1.3 * k)) for k, a in ((1, 1), (2, .35), (3, .12))) * np.clip((d - t) / .2, 0, 1)


def nen(f, d, g=.03):
    t = np.arange(int((d + 1.2) * SR)) / SR
    e = np.minimum(t / 1.0, 1) * np.clip((d + 1.2 - t) / 1.2, 0, 1)
    return g * e * (np.sin(2 * np.pi * f * t) + .5 * np.sin(2 * np.pi * f * 1.003 * t))


for b in range(16):
    h, t0 = [hz(x) for x in HOP[b % 4]], b * khuon
    dat(t0, dan(h[0], 2.4, .2)); dat(t0 + 2 * NHIP, dan(h[0], 1.6, .12))
    for f in h[1:]: dat(t0, nen(f, khuon))
    for j, k in enumerate(KIEU[(b // 4) % 2]):
        if k: dat(t0 + j * NHIP / 2, dan(h[k], 1.4, .085), (-.3, 0, .3)[k - 1])
    if b >= 8 and b % 2 == 0: dat(t0 + NHIP, dan(h[3] * 2, 2.2, .04), .2)
mix *= .7 / np.abs(mix).max()
out = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'nhac-nen.wav')
with wave.open(out, 'wb') as w:
    w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((mix * 32767).astype('<i2').tobytes())
print(out, f'{N / SR:.1f} giây')
