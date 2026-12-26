# 트로트 옛날 이야기 7편 소리: 직접 지은 트로트풍 곡(원곡 선율·가사 안 씀, 1~6편과 다른 곡). 100 BPM.
# 0~4.8초 나단조(비 소리 + 옛 LP 소리, 쓸쓸한 클라리넷) → 4.8초 "밝은 장조로" 순간 라장조로 바뀌며 비가 그치고 소리가 맑아짐
# → 7.2초 해뜰날 장면: 밝은 금관풍 선율 + 쿵짝 → 12초 신나는 장면: 탬버린 → 14.4초 야구장: 박수 + 관중 함성
# → 16.8초 네 장면 쿵 → 18.6초 드럼 채움 → 19.2초 꽉 찬 쿵짝 → 24초 "짠"(라장조).
# 효과음: 비, 판 굴러오는 소리, 해 뜨는 반짝임, 도장, 탬버린, 몽타주 휘익, 끝 화면 쿵. 전부 직접 합성.
# 사용: python3 trot_music7.py  → aTR7_mix.wav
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

BM = ('B1', 'F#2', ['B3', 'D4', 'F#4']); F7 = ('F#2', 'C#2', ['A#3', 'C#4', 'E4'])
DM = ('D2', 'A2', ['D4', 'F#4', 'A3']); GM = ('G2', 'D2', ['G3', 'B3', 'D4']); A7 = ('A2', 'E2', ['C#4', 'E4', 'G3'])
CH = {1: [BM, F7], 2: [DM, DM], 3: [GM, DM], 4: [A7, A7], 5: [DM, BM], 6: [GM, A7], 7: [DM, DM], 8: [GM, A7], 9: [DM, A7]}
MEL = [  # 1~9마디 2.4~24초 + 끝음 (직접 지음)
    ('F#5',1.5),('E5',.5),('D5',1),('B4',1),                 # 1마디 나단조, 쓸쓸하게
    ('A4',.5),('B4',.5),('D5',1),('E5',.5),('F#5',1.5),      # 2마디 4.8초 라장조로 밝아짐
    ('A5',1),('F#5',.5),('E5',.5),('D5',1),('B4',1),
    ('A4',1),('B4',.5),('D5',.5),('E5',2),
    ('F#5',.5),('F#5',.5),('A5',1),('B5',.5),('A5',.5),('F#5',1),
    ('E5',.5),('F#5',.5),('E5',.5),('D5',.5),('B4',1),('A4',1),
    ('D5',1),('F#5',1),('A5',1),('F#5',1),                   # 7마디 16.8초 네 장면, 박마다 한 음
    ('B5',1),('A5',.5),('F#5',.5),('E5',1),('A4',1),
    ('D5',.5),('E5',.5),('F#5',1),('E5',1),('A4',1),
    ('D5',2.5)]

band = np.zeros((N + SR, 2)); drums = np.zeros((N + SR, 2)); perc = np.zeros((N + SR, 2))
t = 2.4
for m, b in MEL:
    if t < 4.8 - 1e-6:
        add(band, clar(nm(m), b * BEAT, 1.0, bend=0.9), t, 1.0, pan=-0.05)
    else:
        add(band, brass(nm(m), b * BEAT, 1.0), t, 1.0, pan=-0.05)
        add(band, clar(nm(m) - 12, b * BEAT, 0.5, bend=0.3), t, 0.5, pan=0.1)
    t += b * BEAT
# 앞 2.4초: 비 속 낮은 나단조 아코디언 + 해 뜰 때 글로켄 오름(D F# A D)
add(band, reed([nm('B3'), nm('D4'), nm('F#4')], 2.3, 0.9), 0.15, 0.75, pan=0.1)
for k, m in enumerate(('D5', 'F#5', 'A5', 'D6')): add(band, glock(nm(m), 0.8), 1.2 + k * 0.15, 0.55, pan=0.25)
for bar in range(1, 10):
    t0 = bar * BAR
    for half in range(2):
        root, fifth, ch = CH[bar][half]
        for s in range(2):
            tb = t0 + half * 1.2 + s * BEAT
            if bar == 1 and s == 1: continue          # 1마디는 쓸쓸하게 덜 채움
            add(band, bass(nm(root if s == 0 else fifth)), tb, 0.9)
            add(band, stab([nm(x) for x in ch]), tb + BEAT / 2, 0.45 if bar > 1 else 0.25, pan=0.25)
        add(band, reed([nm(x) for x in ch], 1.2, 0.5), t0 + half * 1.2, 0.4, pan=0.15)
for k, m in enumerate(('A5', 'B5', 'D6', 'F#6')): add(band, glock(nm(m), 0.9), 4.8 + k * 0.12, 0.5, pan=-0.2)   # 밝아지는 순간
for k, m in enumerate(('D6', 'A5', 'F#6')): add(band, glock(nm(m), 0.8), 7.2 + k * 0.2, 0.45, pan=0.2)           # 해뜰날
add(band, reed([nm('D4'), nm('F#4'), nm('A4'), nm('D5')], 2.2, 1.1), 24.0, 0.6)
add(band, bass(nm('D2'), 1.6, 1.2), 24.0, 1.0)
add(band, stab([nm('D5'), nm('F#5'), nm('A5')], 1.3), 24.0, 0.8)
add(band, brass(nm('A5'), 1.4, 0.8), 24.0, 0.6)
add(band, glock(nm('D6'), 1.0), 24.0, 0.5)

K, SN, HH, HO, CL, JG = tkick(), tsnare(), that(), that(True), clap(), jingle()
add(drums, K, 1.8, 0.6); add(drums, SN, 2.1, 0.35)          # 훅 끝: 쿵 짝 한 번
tb = 2.4
while tb < 4.8 - 0.01:                                       # 나단조: 큰북만 드문드문
    add(drums, K, tb, 0.45); tb += 1.2
tb = 4.8
while tb < 7.2 - 0.01:
    add(drums, K, tb, 0.8); add(drums, SN, tb + 0.3, 0.45, pan=-0.05); add(drums, HH, tb + 0.3, 0.08, pan=0.3); tb += BEAT
tb = 7.2
while tb < 12.0 - 0.01:
    add(drums, K, tb, 0.85); add(drums, SN, tb + 0.3, 0.5, pan=-0.05); add(drums, HH, tb, 0.07, pan=0.3); add(drums, HH, tb + 0.3, 0.1, pan=0.3); tb += BEAT
tb = 12.0
while tb < 18.6 - 0.01:                                      # 신나는 장면: 여는 하이햇 + 탬버린
    add(drums, K, tb, 0.9); add(drums, SN, tb + 0.3, 0.5, pan=-0.05); add(drums, HO, tb + 0.3, 0.1, pan=0.3)
    if tb >= 12.6 - 0.01:
        add(perc, JG, tb + 0.3, 0.9, pan=0.35); add(perc, JG, tb + 0.15, 0.35, pan=0.35); add(perc, JG, tb + 0.45, 0.35, pan=0.35)
    if 14.4 - 0.01 <= tb < 16.8 - 0.01: add(perc, CL, tb + 0.3, 0.55, pan=-0.15)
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
mix = band + drums * 0.8 + perc
mono = mix.mean(axis=1)
lp = bp(mono, 80, 7500, 2); LPv = np.stack([lp, lp], 1) * 0.55 + np.stack([lpf(mix[:, 0], 7500), lpf(mix[:, 1], 7500)], 1) * 0.45
def wide(x, taps):
    y = x.copy()
    for d, g in taps:
        k = int(d * SR); y[k:, 0] += x[:-k, 1] * g; y[k:, 1] += x[:-k, 0] * g
    return y
CDv = wide(band, [(0.031, 0.16), (0.067, 0.1)]) + drums * 0.8 + perc
NWv = wide(band, [(0.053, 0.25), (0.097, 0.18), (0.149, 0.13), (0.23, 0.08)])
def seg(a, z, fade=0.03):
    w = np.clip((tt - a) / fade + 0.5, 0, 1) * np.clip((z - tt) / fade + 0.5, 0, 1); return w[:, None]
cr_lp = S.crackle(DUR, 0.9)[:N, 0] * 0.45
mus = LPv * seg(0, 4.8) * 1.05 + CDv * seg(4.8, 12.0) * 0.95 + (NWv + drums * 0.8 + perc) * seg(12.0, 19.2) * 0.9 + NWv * seg(19.2, DUR + 1) * 0.9
mus += np.stack([cr_lp, np.roll(cr_lp, 31)], 1) * (np.clip((tt - 0.2) / 0.05, 0, 1) * np.clip((4.85 - tt) / 0.05, 0, 1))[:, None] * 0.4
mus *= np.clip((tt - 0.15) / 0.04, 0, 1)[:, None]
mus += (drums * 0.75 + perc * 0.9) * seg(19.2, DUR + 1)

fx = np.zeros((N, 2))
def rain_snd(d):                           # 비: 쉬이 하는 빗소리 + 톡톡 떨어지는 빗방울
    n = int(d * SR); t = np.arange(n) / SR
    x = bp(rng.standard_normal(n), 900, 7000) * (0.5 + 0.15 * np.sin(2 * np.pi * 0.7 * t)) * 0.35
    drops = np.zeros(n)
    for _ in range(int(d * 26)):
        k = rng.integers(0, n - 2000); m = 600; tk = np.arange(m) / SR
        drops[k:k + m] += np.sin(2 * np.pi * (1800 + rng.random() * 2200) * tk) * np.exp(-tk / 0.004) * (0.3 + rng.random() * 0.5)
    return np.stack([x + drops * 0.6, np.roll(x, 211) + np.roll(drops, 97) * 0.6], 1)
def click(f=3000):
    n = int(0.04 * SR); t = np.arange(n) / SR
    return bp(rng.standard_normal(n), f * 0.6, f * 1.6) * np.exp(-t / 0.006) + np.sin(2 * np.pi * f / 3 * t) * np.exp(-t / 0.01) * 0.4
def cheer(d):                              # 관중 함성: 여러 목소리 띠가 부풀었다 가라앉음
    n = int(d * SR); t = np.arange(n) / SR; x = np.zeros(n)
    for lo, hi, g in ((250, 900, 1.0), (500, 1800, 0.7), (1200, 3200, 0.35)):
        x += bp(rng.standard_normal(n), lo, hi) * g
    e = np.clip(t / 0.4, 0, 1) * np.clip((d - t) / 0.6, 0, 1) * (0.85 + 0.15 * np.sin(2 * np.pi * 1.6667 * t))
    y = x * e * 0.3
    return np.stack([y, np.roll(y, 173)], 1)
r_ = rain_snd(5.0); fade = (np.clip((4.95 - np.arange(len(r_)) / SR) / 0.5, 0, 1) * np.clip(1 - np.clip((np.arange(len(r_)) / SR - 1.0) / 0.6, 0, 1) * 0.55, 0, 1))[:, None]
rr = r_ * fade; add(fx, rr[:, 0], 0.0, 0.85, pan=-1); add(fx, rr[:, 1], 0.0, 0.85, pan=1)
add(fx, s_whoosh(0.5), 0.0, 0.18)
sh = shimmer(74); add(fx, sh, 1.15, 0.22)
add(fx, S.s_slide(), 2.4 - 0.17, 0.4, pan=-0.3); add(fx, s_whoosh(0.8), 2.4, 0.25, pan=-0.4)
r = riser(0.9); add(fx, r, 4.8 - len(r) / SR, 0.25); add(fx, shimmer(78), 4.8, 0.28)
add(fx, S.s_slide(), 7.2 - 0.17, 0.4, pan=0.3); add(fx, s_whoosh(0.6), 7.15, 0.25, pan=0.4)
add(fx, S.s_stamp(), 7.75, 0.55)
add(fx, s_whoosh(0.6), 11.95, 0.25); add(fx, S.s_slide(), 12.0 - 0.1, 0.35, pan=-0.3); add(fx, S.s_slide(), 12.08, 0.3, pan=0.3)
ch_ = cheer(2.5); add(fx, ch_[:, 0], 14.35, 0.55, pan=-1); add(fx, ch_[:, 1], 14.35, 0.55, pan=1); add(fx, s_whoosh(0.4), 14.35, 0.2, pan=0.2)
add(fx, S.s_slide(), 16.63, 0.4)
for c in (16.8, 17.4, 18.0, 18.6): add(fx, click(2600), c, 0.3)
for c in (19.2, 19.8, 20.4, 21.0): add(fx, s_whoosh(0.18), c - 0.06, 0.35, pan=0.2); add(fx, S.s_stamp(), c, 0.3)
r = riser(1.3); add(fx, r, 21.6 - len(r) / SR, 0.3)
add(fx, impact(), 21.595, 0.75)

S.save('aTR7_mix.wav', S.finish(mus * 0.9 + fx * 0.7, DUR, 0.85))
print('aTR7_mix.wav ok')
