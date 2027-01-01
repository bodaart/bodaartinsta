# 트로트 옛날 이야기 10편 소리: 직접 지은 트로트풍 곡(원곡 선율·가사 안 씀, 1~9편과 다른 곡). 100 BPM, 마단조 색 → 사장조.
# 0~2.4초 마이크 앞 판 → 2.4초 1954 유성기판 소리(좁은 소리 + 잡음) → 4.8초 1972 LP 소리(판 두 장) → 7.2초 1975 밝은 LP 소리(사장조)
# → 9.6초 2006 CD 디스코 + 호루라기·공 → 12초 2020 TV 무대, 맑게 → 14.4초 마이크 다섯 개 딩 → 16.8초 네 장면 쿵 → 19.2초 꽉 찬 쿵짝 → 24초 "짠".
# 효과음도 전부 직접 합성. 사용: python3 trot_music10.py → aTR10_mix.wav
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

EM = ('E2', 'B1', ['E3', 'G3', 'B3']); CM = ('C2', 'G2', ['C4', 'E4', 'G3']); D7 = ('D2', 'A2', ['F#3', 'A3', 'C4']); GM = ('G2', 'D2', ['G3', 'B3', 'D4'])
CH = {1: [EM, EM], 2: [CM, D7], 3: [GM, GM], 4: [CM, D7], 5: [GM, EM], 6: [CM, D7], 7: [GM, GM], 8: [CM, D7], 9: [GM, D7]}
MEL = [  # 1~9마디 2.4~24초 + 끝음 (직접 지음)
    ('B4',1.5),('A4',.5),('G4',1),('E4',1),                     # 1마디 1954 마단조 색, 옛 소리
    ('D4',.5),('E4',.5),('G4',1),('A4',.5),('B4',1.5),          # 2마디 1972
    ('D5',1),('B4',.5),('A4',.5),('G4',1),('E4',1),             # 3마디 7.2초 1975 사장조로 밝아짐
    ('G4',.5),('A4',.5),('B4',.5),('D5',.5),('E5',2),           # 4마디 2006
    ('D5',.5),('D5',.5),('E5',1),('G5',.5),('E5',.5),('D5',1),  # 5마디 12초 2020
    ('B4',.5),('D5',.5),('B4',.5),('A4',.5),('G4',2),
    ('G4',1),('B4',1),('D5',1),('B4',1),                        # 7마디 16.8초 네 장면, 박마다 한 음
    ('E5',1),('D5',.5),('B4',.5),('A4',1),('D4',1),
    ('G4',.5),('A4',.5),('B4',1),('A4',1),('D4',1),
    ('G4',2.5)]

band = np.zeros((N + SR, 2)); drums = np.zeros((N + SR, 2)); perc = np.zeros((N + SR, 2))
t = 2.4
for m, b in MEL:
    if t < 7.2 - 1e-6:
        add(band, clar(nm(m), b * BEAT, 1.0, bend=0.9), t, 1.0, pan=-0.05)
    else:
        add(band, brass(nm(m) + (12 if t >= 16.8 - 1e-6 else 0) * 0, b * BEAT, 1.0), t, 1.0, pan=-0.05)
        add(band, clar(nm(m) - 12, b * BEAT, 0.5, bend=0.3), t, 0.45, pan=0.1)
        if 12.0 - 1e-6 <= t < 16.8 - 1e-6: add(band, glock(nm(m) + 12, 0.5), t, 0.25, pan=0.3)
    t += b * BEAT
add(band, reed([nm('E3'), nm('G3'), nm('B3')], 2.3, 0.9), 0.15, 0.8, pan=0.1)
for k, m in enumerate(('E5', 'G5', 'B5', 'E6')): add(band, glock(nm(m), 0.7), 0.9 + k * 0.15, 0.4, pan=0.25)
for bar in range(1, 10):
    t0 = bar * BAR
    for half in range(2):
        root, fifth, ch = CH[bar][half]
        for s_ in range(2):
            tb = t0 + half * 1.2 + s_ * BEAT
            if bar == 1 and s_ == 1: continue
            add(band, bass(nm(root if s_ == 0 else fifth)), tb, 0.9)
            add(band, stab([nm(x) for x in ch]), tb + BEAT / 2, 0.45 if bar > 1 else 0.28, pan=0.25)
        add(band, reed([nm(x) for x in ch], 1.2, 0.5), t0 + half * 1.2, 0.4, pan=0.15)
for k, m in enumerate(('D6', 'B5', 'G5', 'D6')): add(band, glock(nm(m), 0.8), 7.2 + k * 0.12, 0.45, pan=-0.2)   # 사장조로 바뀌는 순간
for i in range(5): add(band, glock(nm(('G5', 'A5', 'B5', 'D6', 'G6')[i]), 0.9), 14.45 + i * 0.12, 0.55, pan=-0.4 + i * 0.2)   # 마이크 다섯 개
add(band, reed([nm('G3'), nm('B3'), nm('D4'), nm('G4')], 2.2, 1.1), 24.0, 0.6)
add(band, bass(nm('G1'), 1.6, 1.2), 24.0, 1.0)
add(band, stab([nm('G4'), nm('B4'), nm('D5')], 1.3), 24.0, 0.8)
add(band, brass(nm('D5'), 1.4, 0.8), 24.0, 0.6)
add(band, glock(nm('G6'), 1.0), 24.0, 0.5)

K, SN, HH, HO, CL, JG = tkick(), tsnare(), that(), that(True), clap(), jingle()
add(drums, K, 1.8, 0.6); add(drums, SN, 2.1, 0.35)
tb = 2.4
while tb < 4.8 - 0.01: add(drums, K, tb, 0.45); tb += 1.2                    # 1935: 드문드문
tb = 4.8
while tb < 7.2 - 0.01:
    add(drums, K, tb, 0.75); add(drums, SN, tb + 0.3, 0.4, pan=-0.05); tb += BEAT
tb = 7.2
while tb < 9.6 - 0.01:                                                      # 1975: 밝은 쿵짝
    add(drums, K, tb, 0.85); add(drums, SN, tb + 0.3, 0.45, pan=-0.05); add(drums, HH, tb + 0.3, 0.1, pan=0.3); tb += BEAT
tb = 9.6
while tb < 18.6 - 0.01:
    add(drums, K, tb, 0.85); add(drums, SN, tb + 0.3, 0.45, pan=-0.05); add(drums, HH, tb, 0.08, pan=0.3); add(drums, HH, tb + 0.3, 0.1, pan=0.3)
    if tb < 12.0 - 0.01: add(perc, CL, tb + 0.3, 0.3, pan=-0.15); add(drums, HO, tb + 0.3, 0.1, pan=0.3)   # 2006: 디스코
    if tb >= 14.4 - 0.01: add(perc, JG, tb + 0.3, 0.6, pan=0.35)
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
mono = mixw.mean(axis=1)
sp = bp(mono, 300, 3500, 2); SPv = np.stack([sp, sp], 1) * 1.25                          # 유성기판: 좁은 소리
lp = bp(mono, 80, 7500, 2); LPv = np.stack([lp, lp], 1) * 0.55 + np.stack([lpf(mixw[:, 0], 7500), lpf(mixw[:, 1], 7500)], 1) * 0.45
CAv = np.stack([lpf(mixw[:, 0], 9000), lpf(mixw[:, 1], 9000)], 1) + np.stack([hpf(rng.standard_normal(N), 5000)] * 2, 1) * 0.004   # 카세트: 살짝 먹먹 + 쉬익
CDv = wide(band, [(0.031, 0.16), (0.067, 0.1)]) + drums * 0.8 + perc
NWv = wide(band, [(0.053, 0.25), (0.097, 0.18), (0.149, 0.13), (0.23, 0.08)])
mus = (NWv + drums * 0.8 + perc) * seg(0, 2.4) * 0.9 + SPv * seg(2.4, 4.8) + LPv * seg(4.8, 9.6) * 1.05 + CDv * seg(9.6, 12.0) * 0.95 + (NWv + drums * 0.8 + perc) * seg(12.0, 19.2) * 0.9 + NWv * seg(19.2, DUR + 1) * 0.9
cr = S.crackle(DUR, 0.9)[:N, 0]
mus += np.stack([cr, np.roll(cr, 31)], 1) * ((seg(2.4, 4.8)[:, 0] * 0.7 + seg(4.8, 9.6)[:, 0] * 0.25)[:, None]) * 0.5
mus *= np.clip((tt - 0.12) / 0.04, 0, 1)[:, None]
mus += (drums * 0.75 + perc * 0.9) * seg(19.2, DUR + 1)

fx = np.zeros((N, 2))
def click(f=3000):
    n = int(0.04 * SR); t = np.arange(n) / SR
    return bp(rng.standard_normal(n), f * 0.6, f * 1.6) * np.exp(-t / 0.006) + np.sin(2 * np.pi * f / 3 * t) * np.exp(-t / 0.01) * 0.4
def clack():                               # 카세트 떨어지는 딸깍
    n = int(0.08 * SR); t = np.arange(n) / SR
    return bp(rng.standard_normal(n), 1500, 6000) * np.exp(-t / 0.008) * 0.9 + np.sin(2 * np.pi * 420 * t) * np.exp(-t / 0.02) * 0.4
def tvon():                                # TV 켜지는 소리
    n = int(0.35 * SR); t = np.arange(n) / SR
    return np.sin(2 * np.pi * np.cumsum(9000 + 6000 * np.exp(-t / 0.05)) / SR) * np.exp(-t / 0.12) * 0.12 + bp(rng.standard_normal(n), 200, 2000) * np.exp(-t / 0.03) * 0.4
def whistle(d=0.45):
    n = int(d * SR); t = np.arange(n) / SR; f = 2900 * (1 + 0.03 * np.sign(np.sin(2 * np.pi * 28 * t)))
    x = np.sin(2 * np.pi * np.cumsum(f) / SR) + 0.3 * bp(rng.standard_normal(n), 2400, 3600)
    return x * np.minimum(1, t / 0.02) * np.clip((d - t) / 0.08, 0, 1) * 0.25
def thud():
    n = int(0.12 * SR); t = np.arange(n) / SR
    return np.sin(2 * np.pi * (90 + 60 * np.exp(-t / 0.02)) * t) * np.exp(-t / 0.05) * 0.8 + bp(rng.standard_normal(n), 300, 1500) * np.exp(-t / 0.01) * 0.3
add(fx, s_whoosh(0.5), 0.0, 0.18); add(fx, S.s_slide(), 0.05, 0.3)
add(fx, S.s_slide(), 2.4 - 0.17, 0.4, pan=-0.3); add(fx, S.s_stamp(), 2.95, 0.5)
add(fx, s_whoosh(0.4), 4.55, 0.3, pan=-0.4); add(fx, S.s_slide(), 4.75, 0.35, pan=-0.4); add(fx, S.s_slide(), 4.8, 0.35, pan=0.4); add(fx, S.s_stamp(), 5.2, 0.5)
add(fx, s_whoosh(0.5), 6.95, 0.3, pan=-0.4); add(fx, S.s_slide(), 7.2 - 0.1, 0.4, pan=0.3); add(fx, shimmer(79), 7.5, 0.2); add(fx, S.s_stamp(), 7.75, 0.45)
add(fx, s_whoosh(0.4), 9.35, 0.3, pan=-0.4); add(fx, S.s_slide(), 9.6 - 0.05, 0.4, pan=0.3); add(fx, S.s_stamp(), 10.0, 0.5); add(fx, whistle(), 9.9, 0.4, pan=-0.3)
for b_ in (10.2, 10.8, 11.4): add(fx, thud(), b_, 0.5, pan=-0.4)
add(fx, s_whoosh(0.5), 11.95, 0.25); add(fx, tvon(), 12.05, 0.6); add(fx, S.s_stamp(), 12.55, 0.5)
add(fx, s_whoosh(0.4), 14.35, 0.25)
add(fx, S.s_slide(), 16.63, 0.4)
for c in (16.8, 17.4, 18.0, 18.6): add(fx, click(2600), c, 0.3)
for c in (19.2, 19.8, 20.4, 21.0): add(fx, s_whoosh(0.18), c - 0.06, 0.35, pan=0.2); add(fx, S.s_stamp(), c, 0.3)
r = riser(1.3); add(fx, r, 21.6 - len(r) / SR, 0.3)
add(fx, impact(), 21.595, 0.75)

S.save('aTR10_mix.wav', S.finish(mus * 0.9 + fx * 0.7, DUR, 0.85))
print('aTR10_mix.wav ok')
