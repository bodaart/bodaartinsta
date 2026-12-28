# 트로트 옛날 이야기 8편 소리: 직접 지은 트로트풍 곡(원곡 선율·가사 안 씀, 1~7편과 다른 곡). 100 BPM, 내림마장조.
# 0~2.4초 눈 내리는 방울 소리 → 2.4초 가요무대 막이 열리며 금관 팡파르 + 쿵짝(4.8초 박수) → 7.2초 2006년 신세대 트로트: 디스코 쿵짝, 호루라기·공 튀는 소리, 9.9초 폭죽
# → 12초 연표: 부드러운 클라리넷·아코디언, 연도마다 톡 → 14.4초 "올해도 고마웠어요" 폭죽 → 16.8초 네 장면 쿵 → 19.2초 꽉 찬 쿵짝 → 21.6초 끝 화면 방울 → 24초 "짠".
# 효과음도 전부 직접 합성. 사용: python3 trot_music8.py → aTR8_mix.wav
import numpy as np
import sound as S
from sound import SR, add, bp, lpf, hpf, mtof, rng
from sound6 import riser, impact, s_whoosh, clap, shimmer

DUR = 26.4; BEAT = 0.6; BAR = 2.4
N = int(DUR * SR)
def nm(s):
    n = {'C':0,'D':2,'E':4,'F':5,'G':7,'A':9,'B':11}[s[0]]; acc = 1 if '#' in s else (-1 if len(s) > 2 and s[1] == 'b' else 0)
    return n + acc + 12 * (int(s[-1]) + 1)

def clar(m, dur, vel=1.0, bend=0.6):       # 클라리넷풍(쓸쓸한 앞부분)
    n = int((dur + 0.25) * SR); t = np.arange(n) / SR; f0 = mtof(m)
    scoop = 2 ** ((-bend * np.exp(-t / 0.08)) / 12)
    vib = 1 + 0.011 * np.sin(2 * np.pi * 5.2 * t) * np.clip((t - 0.25) / 0.3, 0, 1)
    ph = 2 * np.pi * np.cumsum(f0 * scoop * vib) / SR
    x = np.sin(ph) + 0.45 * np.sin(3 * ph) + 0.22 * np.sin(5 * ph) + 0.1 * np.sin(7 * ph)
    e = np.minimum(1, t / 0.04) * np.clip((dur + 0.16 - t) / 0.16, 0, 1)
    return lpf(x, 4200) * e * vel * 0.32
def brass(m, dur, vel=1.0):                # 금관풍(밝은 뒷부분): 톱니파 + 여는 필터, 살짝 떨림
    n = int((dur + 0.12) * SR); t = np.arange(n) / SR; f0 = mtof(m)
    vib = 1 + 0.006 * np.sin(2 * np.pi * 5.8 * t) * np.clip((t - 0.2) / 0.3, 0, 1)
    sc = 2 ** ((-0.35 * np.exp(-t / 0.03)) / 12)
    ph = (np.cumsum(f0 * vib * sc) / SR) % 1.0
    x = (2 * ph - 1)
    x2 = ((np.cumsum(f0 * 1.004 * vib * sc) / SR) % 1.0) * 2 - 1
    y = lpf((x + x2 * 0.7) / 1.7, 3400, 2)
    y = y * (0.55 + 0.45 * np.minimum(1, t / 0.07))
    e = np.minimum(1, t / 0.02) * np.clip((dur + 0.08 - t) / 0.1, 0, 1)
    return y * e * vel * 0.26
def reed(notes, dur, vel=1.0):             # 아코디언
    n = int(dur * SR); t = np.arange(n) / SR; x = np.zeros(n)
    for m in notes:
        f = mtof(m)
        for dt in (0, 0.12):
            ph = 2 * np.pi * f * 2 ** (dt / 12) * t
            x += np.sin(ph) + 0.5 * np.sin(2 * ph) + 0.3 * np.sin(3 * ph)
    e = np.minimum(1, t / 0.03) * np.clip((dur - t) / 0.06, 0, 1)
    return x / len(notes) * e * vel * 0.13
def glock(m, vel=1.0):
    n = int(1.2 * SR); t = np.arange(n) / SR; f = mtof(m)
    x = np.sin(2 * np.pi * f * t) * np.exp(-t / 0.6) + 0.35 * np.sin(2 * np.pi * f * 2.76 * t) * np.exp(-t / 0.18) + 0.15 * np.sin(2 * np.pi * f * 5.4 * t) * np.exp(-t / 0.08)
    return x * np.minimum(1, t / 0.002) * vel * 0.3
def jingle(vel=1.0):                       # 탬버린 방울
    n = int(0.16 * SR); t = np.arange(n) / SR; x = np.zeros(n)
    for f, d in ((5400, 0.0), (6300, 0.006), (7600, 0.012), (8800, 0.018)):
        k = int(d * SR); seg = np.sin(2 * np.pi * f * t[:n - k]) * np.exp(-t[:n - k] / 0.04); x[k:] += seg
    x += hpf(rng.standard_normal(n), 6500) * np.exp(-t / 0.035) * 0.7
    return x * vel * 0.2
def stab(notes, vel=1.0):
    n = int(0.2 * SR); t = np.arange(n) / SR; x = np.zeros(n)
    for m in notes:
        f = mtof(m); x += np.sin(2 * np.pi * f * t) + 0.5 * np.sin(4 * np.pi * f * t) + 0.3 * np.sin(6 * np.pi * f * t)
    return x / len(notes) * np.exp(-t / 0.06) * vel * 0.5
def bass(m, dur=0.5, vel=1.0):
    n = int(dur * SR); t = np.arange(n) / SR; f = mtof(m)
    x = np.sin(2 * np.pi * f * t) + 0.4 * np.sin(4 * np.pi * f * t) * np.exp(-t / 0.08)
    return x * np.exp(-t / 0.3) * np.minimum(1, t / 0.004) * vel * 0.72
def tkick():
    n = int(0.3 * SR); t = np.arange(n) / SR
    return np.tanh(np.sin(2 * np.pi * np.cumsum(48 + 95 * np.exp(-t / 0.03)) / SR) * np.exp(-t / 0.16) * 1.7)
def tsnare():
    n = int(0.2 * SR); t = np.arange(n) / SR
    return bp(rng.standard_normal(n), 1500, 7000) * np.exp(-t / 0.06) * 0.8 + np.sin(2 * np.pi * 190 * t) * np.exp(-t / 0.04) * 0.5
def that(open_=False):
    n = int((0.2 if open_ else 0.05) * SR); t = np.arange(n) / SR
    return hpf(rng.standard_normal(n), 7000) * np.exp(-t / (0.07 if open_ else 0.012))

EB = ('Eb2', 'Bb2', ['G3', 'Bb3', 'Eb4']); AB = ('Ab2', 'Eb2', ['Ab3', 'C4', 'Eb4']); B7 = ('Bb2', 'F2', ['D4', 'F4', 'Ab3']); CM = ('C2', 'G2', ['C4', 'Eb4', 'G3'])
CH = {1: [EB, EB], 2: [AB, B7], 3: [EB, CM], 4: [AB, B7], 5: [EB, EB], 6: [AB, B7], 7: [EB, EB], 8: [AB, B7], 9: [EB, B7]}
MEL = [  # 1~9마디 2.4~24초 + 끝음 (직접 지음)
    ('Bb4',.5),('Eb5',.5),('G5',1),('F5',.5),('Eb5',.5),('C5',1),     # 1마디 막이 열리는 팡파르
    ('Bb4',1.5),('C5',.5),('Eb5',1),('F5',1),
    ('G5',.5),('G5',.5),('Bb5',.5),('G5',.5),('F5',1),('Eb5',1),       # 3마디 7.2초 신세대 트로트, 밝게
    ('C5',.5),('Eb5',.5),('F5',.5),('G5',.5),('F5',2),
    ('Eb5',1.5),('F5',.5),('G5',1),('Bb4',1),                         # 5마디 12초 연표, 부드럽게
    ('C5',1),('Eb5',.5),('C5',.5),('Bb4',2),
    ('Eb5',1),('G5',1),('Bb5',1),('G5',1),                            # 7마디 16.8초 네 장면, 박마다 한 음
    ('C6',1),('Bb5',.5),('G5',.5),('F5',1),('Bb4',1),
    ('Eb5',.5),('F5',.5),('G5',1),('F5',1),('Bb4',1),
    ('Eb5',2.5)]

band = np.zeros((N + SR, 2)); drums = np.zeros((N + SR, 2)); perc = np.zeros((N + SR, 2))
t = 2.4
for m, b in MEL:
    if 12.0 - 1e-6 <= t < 16.8 - 1e-6:
        add(band, clar(nm(m), b * BEAT, 1.0, bend=0.5), t, 1.0, pan=-0.05)
    else:
        add(band, brass(nm(m), b * BEAT, 1.0), t, 1.0, pan=-0.05)
        add(band, clar(nm(m) - 12, b * BEAT, 0.5, bend=0.3), t, 0.45, pan=0.1)
    t += b * BEAT
# 앞 2.4초: 눈 내리는 방울(글로켄) + 낮은 아코디언
add(band, reed([nm('Eb4'), nm('G4'), nm('Bb4')], 2.3, 0.9), 0.15, 0.85, pan=0.1)
for k, (tt_, m) in enumerate(((0.25,'Bb5'),(0.6,'G6'),(0.95,'Eb6'),(1.3,'F6'),(1.65,'Bb6'),(2.0,'G6'))): add(band, glock(nm(m), 0.8), tt_, 0.5, pan=(-0.3 if k % 2 else 0.3))
for bar in range(1, 10):
    t0 = bar * BAR
    for half in range(2):
        root, fifth, ch = CH[bar][half]
        for s_ in range(2):
            tb = t0 + half * 1.2 + s_ * BEAT
            add(band, bass(nm(root if s_ == 0 else fifth)), tb, 0.9 if not (5 <= bar <= 6) else 0.7)
            add(band, stab([nm(x) for x in ch]), tb + BEAT / 2, 0.45 if not (5 <= bar <= 6) else 0.25, pan=0.25)
        add(band, reed([nm(x) for x in ch], 1.2, 0.5), t0 + half * 1.2, 0.4 if not (5 <= bar <= 6) else 0.55, pan=0.15)
add(band, stab([nm('Eb4'), nm('G4'), nm('Bb4'), nm('Eb5')], 1.3), 2.4, 0.8)            # 막 열림 팡파르 첫 화음
add(band, brass(nm('Bb5'), 0.5, 0.7), 2.4, 0.5, pan=0.2)
for k, m in enumerate(('Eb6', 'Bb5', 'G6')): add(band, glock(nm(m), 0.8), 7.2 + k * 0.2, 0.45, pan=0.2)
for k, m in enumerate(('Bb5', 'C6', 'Eb6', 'G6', 'Bb6')): add(band, glock(nm(m), 0.7), 21.6 + k * 0.12, 0.45, pan=-0.2)   # 끝 화면 방울
add(band, reed([nm('Eb4'), nm('G4'), nm('Bb4'), nm('Eb5')], 2.2, 1.1), 24.0, 0.6)
add(band, bass(nm('Eb2'), 1.6, 1.2), 24.0, 1.0)
add(band, stab([nm('Eb5'), nm('G5'), nm('Bb5')], 1.3), 24.0, 0.8)
add(band, brass(nm('Bb5'), 1.4, 0.8), 24.0, 0.6)
for k, m in enumerate(('Eb6', 'G6', 'Bb6', 'Eb7')): add(band, glock(nm(m), 0.9), 24.0 + k * 0.07, 0.4, pan=(0.25 if k % 2 else -0.25))

K, SN, HH, HO, CL, JG = tkick(), tsnare(), that(), that(True), clap(), jingle()
add(drums, K, 1.8, 0.6); add(drums, SN, 2.1, 0.35)
for k in range(8): add(perc, JG, 0.3 + k * 0.3, 0.18, pan=0.4)                 # 눈 속 방울 살짝
tb = 2.4
while tb < 7.2 - 0.01:                                                       # 가요무대: 쿵짝
    add(drums, K, tb, 0.85); add(drums, SN, tb + 0.3, 0.45, pan=-0.05); add(drums, HH, tb + 0.3, 0.08, pan=0.3); tb += BEAT
tb = 7.2
while tb < 12.0 - 0.01:                                                      # 신세대 트로트: 디스코
    add(drums, K, tb, 0.9); add(drums, SN, tb + 0.3, 0.5, pan=-0.05); add(drums, HO, tb + 0.3, 0.12, pan=0.3); add(drums, HH, tb, 0.08, pan=0.3)
    add(perc, CL, tb + 0.3, 0.3, pan=-0.15); tb += BEAT
tb = 12.0
while tb < 16.8 - 0.01:                                                      # 연표: 가볍게
    add(drums, K, tb, 0.6 if tb < 14.4 else 0.8); add(drums, HH, tb + 0.3, 0.07, pan=0.3)
    if tb >= 14.4 - 0.01: add(drums, SN, tb + 0.3, 0.4, pan=-0.05); add(perc, JG, tb + 0.3, 0.6, pan=0.35)
    tb += BEAT
for r in range(4): add(drums, SN, 18.6 + r * 0.15, 0.25 + 0.1 * r, pan=0.1)
for c in (16.8, 17.4, 18.0, 18.6): add(drums, K, c, 0.9)
tb = 19.2
while tb < 24.0 - 0.01:
    add(drums, K, tb, 0.9); add(drums, SN, tb + 0.3, 0.45, pan=-0.05); add(drums, HH, tb, 0.12, pan=0.3); add(drums, HO, tb + 0.3, 0.12, pan=0.3)
    add(perc, JG, tb + 0.3, 0.5, pan=0.35); tb += BEAT
add(drums, K, 24.0, 1.0); add(drums, SN, 24.0, 0.6); add(perc, JG, 24.0, 0.9, pan=0.3); add(perc, JG, 24.08, 0.6, pan=-0.3)
band = band[:N]; drums = drums[:N]; perc = perc[:N]
tt = np.arange(N) / SR
def wide(x, taps):
    y = x.copy()
    for d, g in taps:
        k = int(d * SR); y[k:, 0] += x[:-k, 1] * g; y[k:, 1] += x[:-k, 0] * g
    return y
def seg(a, z, fade=0.03):
    w = np.clip((tt - a) / fade + 0.5, 0, 1) * np.clip((z - tt) / fade + 0.5, 0, 1); return w[:, None]
mixw = band + drums * 0.8 + perc
warm = np.stack([lpf(mixw[:, 0], 6500), lpf(mixw[:, 1], 6500)], 1)            # 1985 무대는 조금 따뜻하게
CDv = wide(band, [(0.031, 0.16), (0.067, 0.1)]) + drums * 0.8 + perc
NWv = wide(band, [(0.053, 0.25), (0.097, 0.18), (0.149, 0.13), (0.23, 0.08)])
mus = warm * seg(0, 7.2) * 1.0 + CDv * seg(7.2, 12.0) * 0.95 + (NWv + drums * 0.8 + perc) * seg(12.0, 19.2) * 0.9 + NWv * seg(19.2, DUR + 1) * 0.9
mus *= np.clip((tt - 0.12) / 0.04, 0, 1)[:, None]
mus += (drums * 0.75 + perc * 0.9) * seg(19.2, DUR + 1)

fx = np.zeros((N, 2))
def click(f=3000):
    n = int(0.04 * SR); t = np.arange(n) / SR
    return bp(rng.standard_normal(n), f * 0.6, f * 1.6) * np.exp(-t / 0.006) + np.sin(2 * np.pi * f / 3 * t) * np.exp(-t / 0.01) * 0.4
def applause(d):                           # 박수: 여러 사람이 제각각 치는 손뼉
    n = int(d * SR); x = np.zeros(n); m = int(0.03 * SR); tk = np.arange(m) / SR
    for _ in range(int(d * 90)):
        k = rng.integers(0, n - m); f = 900 + rng.random() * 1800
        x[k:k + m] += bp(rng.standard_normal(m), f * 0.6, f * 2.2) * np.exp(-tk / 0.008) * (0.4 + rng.random() * 0.6)
    tt_ = np.arange(n) / SR; e = np.clip(tt_ / 0.3, 0, 1) * np.clip((d - tt_) / 0.8, 0, 1)
    return x * e * 0.5
def whistle(d=0.45):                       # 호루라기: 떨리는 높은 휘익
    n = int(d * SR); t = np.arange(n) / SR; f = 2900 * (1 + 0.03 * np.sign(np.sin(2 * np.pi * 28 * t)))
    x = np.sin(2 * np.pi * np.cumsum(f) / SR) + 0.3 * bp(rng.standard_normal(n), 2400, 3600)
    e = np.minimum(1, t / 0.02) * np.clip((d - t) / 0.08, 0, 1)
    return x * e * 0.25
def thud():
    n = int(0.12 * SR); t = np.arange(n) / SR
    return np.sin(2 * np.pi * (90 + 60 * np.exp(-t / 0.02)) * t) * np.exp(-t / 0.05) * 0.8 + bp(rng.standard_normal(n), 300, 1500) * np.exp(-t / 0.01) * 0.3
def popper():                              # 폭죽: 펑 + 반짝이 떨어지는 소리
    n = int(0.9 * SR); t = np.arange(n) / SR
    x = bp(rng.standard_normal(n), 400, 5000) * np.exp(-t / 0.03) * 1.2
    for _ in range(40):
        k = rng.integers(int(0.05 * SR), n - 800); m = 700; tk = np.arange(m) / SR
        x[k:k + m] += np.sin(2 * np.pi * (4000 + rng.random() * 4000) * tk) * np.exp(-tk / 0.006) * 0.25
    return x * 0.6
def tick():
    n = int(0.05 * SR); t = np.arange(n) / SR
    return np.sin(2 * np.pi * 1600 * t) * np.exp(-t / 0.012) * 0.5 + bp(rng.standard_normal(n), 2000, 6000) * np.exp(-t / 0.004) * 0.3
add(fx, s_whoosh(0.5), 0.0, 0.18)
add(fx, s_whoosh(0.9), 2.3, 0.3, pan=-0.2); add(fx, S.s_stamp(), 2.95, 0.5)
ap = applause(2.6); add(fx, ap, 4.75, 0.35, pan=-0.3); add(fx, np.roll(ap, 3111), 4.78, 0.35, pan=0.3)
add(fx, S.s_slide(), 7.2 - 0.17, 0.4, pan=0.3); add(fx, s_whoosh(0.6), 7.15, 0.25, pan=0.4)
add(fx, S.s_stamp(), 7.75, 0.5); add(fx, whistle(), 7.6, 0.45, pan=-0.3)
for b in (7.8, 8.4, 9.0): add(fx, thud(), b, 0.5, pan=-0.4)
add(fx, S.s_slide(), 9.6 - 0.05, 0.35, pan=-0.3); add(fx, popper(), 9.88, 0.45, pan=0.2); add(fx, popper(), 9.95, 0.35, pan=-0.2)
for i in range(10): add(fx, tick(), 12.1 + i * 0.13, 0.35, pan=(-0.25 if i < 5 else 0.25))
add(fx, S.s_slide(), 14.4 - 0.05, 0.4, pan=0.3); add(fx, popper(), 14.58, 0.5, pan=0.2); add(fx, popper(), 14.66, 0.4, pan=-0.2)
add(fx, S.s_slide(), 16.63, 0.4)
for c in (16.8, 17.4, 18.0, 18.6): add(fx, click(2600), c, 0.3)
for c in (19.2, 19.8, 20.4, 21.0): add(fx, s_whoosh(0.18), c - 0.06, 0.35, pan=0.2); add(fx, S.s_stamp(), c, 0.3)
r = riser(1.3); add(fx, r, 21.6 - len(r) / SR, 0.3)
add(fx, impact(), 21.595, 0.75)

S.save('aTR8_mix.wav', S.finish(mus * 0.9 + fx * 0.7, DUR, 0.85))
print('aTR8_mix.wav ok')
