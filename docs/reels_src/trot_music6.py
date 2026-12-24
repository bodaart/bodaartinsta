# 트로트 옛날 이야기 6편 소리: 직접 지은 트로트풍 곡(원곡 선율·가사 안 씀, 1~5편과 다른 곡). 100 BPM, 사단조 다섯 음계(솔 라 시♭ 레 미♭ = 라 시 도 미 파).
# 0.6~2.4초 북만 "쿵 짝" 세 번(화면의 쿵·짝과 맞춤) → 2.4초 선율 → 7.2초부터 쿵짝 드럼을 앞으로 → 12초 건반 장면(선율이 다섯 음을 밟음)
# → 14.4초 꺾기 장면: 긴 음 두 개를 크게 끌어올리고 끝을 꺾음 → 18.6초 드럼 채움 → 19.2초 꽉 찬 쿵짝 → 24초 "짠". 앞 7.2초만 옅은 LP 소리.
# 효과음: 판 굴러오는 소리, 미끄러지는 소리, 몽타주 휘익, 끝 화면 쿵.
# 사용: python3 trot_music6.py  → aTR6_mix.wav
import numpy as np
import sound as S
from sound import SR, add, bp, lpf, hpf, mtof, rng
from sound6 import riser, impact, s_whoosh

DUR = 26.4; BEAT = 0.6; BAR = 2.4
N = int(DUR * SR)
def nm(s):
    n = {'C':0,'D':2,'E':4,'F':5,'G':7,'A':9,'B':11}[s[0]]; acc = 1 if '#' in s else (-1 if len(s) > 2 and s[1] == 'b' else 0)
    return n + acc + 12 * (int(s[-1]) + 1)

def clar(m, dur, vel=1.0, bend=0.6, flick=False):   # 클라리넷풍 선율: 홀수 배음, 밑에서 끌어올림(bend 반음), 길면 떨림, flick 이면 끝에서 한 번 꺾음
    n = int((dur + 0.25) * SR); t = np.arange(n) / SR; f0 = mtof(m)
    scoop = 2 ** ((-bend * np.exp(-t / (0.06 if bend < 1 else 0.14))) / 12)
    if flick:
        c = dur * 0.68; fl = -1.2 * np.exp(-((t - c) / 0.07) ** 2); scoop = scoop * 2 ** (fl / 12)
    vib = 1 + (0.009 if not flick else 0.016) * np.sin(2 * np.pi * 5.4 * t) * np.clip((t - 0.25) / 0.3, 0, 1)
    ph = 2 * np.pi * np.cumsum(f0 * scoop * vib) / SR
    x = np.sin(ph) + 0.45 * np.sin(3 * ph) + 0.22 * np.sin(5 * ph) + 0.1 * np.sin(7 * ph)
    e = np.minimum(1, t / 0.035) * np.clip((dur + 0.16 - t) / 0.16, 0, 1)
    return lpf(x, 4500) * e * vel * 0.32
def reed(notes, dur, vel=1.0):             # 아코디언(두 리드가 살짝 어긋남)
    n = int(dur * SR); t = np.arange(n) / SR; x = np.zeros(n)
    for m in notes:
        f = mtof(m)
        for dt in (0, 0.12):
            ph = 2 * np.pi * f * 2 ** (dt / 12) * t
            x += np.sin(ph) + 0.5 * np.sin(2 * ph) + 0.3 * np.sin(3 * ph)
    e = np.minimum(1, t / 0.03) * np.clip((dur - t) / 0.06, 0, 1)
    return x / len(notes) * e * vel * 0.13
def glock(m, vel=1.0):                     # 글로켄슈필: 맑은 쇳소리
    n = int(1.2 * SR); t = np.arange(n) / SR; f = mtof(m)
    x = np.sin(2 * np.pi * f * t) * np.exp(-t / 0.6) + 0.35 * np.sin(2 * np.pi * f * 2.76 * t) * np.exp(-t / 0.18) + 0.15 * np.sin(2 * np.pi * f * 5.4 * t) * np.exp(-t / 0.08)
    return x * np.minimum(1, t / 0.002) * vel * 0.3
def jingle(vel=1.0):                       # 썰매 방울: 쇳조각 여러 개가 흔들리는 소리
    n = int(0.18 * SR); t = np.arange(n) / SR; x = np.zeros(n)
    for f, d in ((5200, 0.0), (6100, 0.008), (7300, 0.015), (8400, 0.022)):
        k = int(d * SR); seg = np.sin(2 * np.pi * f * t[:n - k]) * np.exp(-t[:n - k] / 0.05); x[k:] += seg
    x += hpf(rng.standard_normal(n), 6000) * np.exp(-t / 0.03) * 0.5
    return x * vel * 0.18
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
def that():
    n = int(0.05 * SR); t = np.arange(n) / SR
    return hpf(rng.standard_normal(n), 7000) * np.exp(-t / 0.012)

GM = ('G2', 'D2', ['G3', 'A#3', 'D4']); CM = ('C2', 'G2', ['C4', 'D#4', 'G3']); D7 = ('D2', 'A2', ['F#3', 'A3', 'C4']); EB = ('D#2', 'A#2', ['D#4', 'G3', 'A#3'])
CH = {1: [GM, GM], 2: [CM, GM], 3: [D7, D7], 4: [GM, GM], 5: [CM, CM], 6: [GM, D7], 7: [EB, D7], 8: [GM, GM], 9: [CM, D7]}
MEL = [  # 1~8마디 2.4~21.6초 (직접 지음)
    ('D5',1),('D#5',.5),('D5',.5),('A#4',1),('G4',1),
    ('D#5',1.5),('D5',.5),('G4',2),
    ('A4',1),('A#4',.5),('A4',.5),('D5',2),
    ('A#4',1),('A4',.5),('G4',2.5),
    ('G5',1),('D#5',.5),('D5',.5),('D#5',1),('G5',1),
    ('D5',2),('A4',2),                         # 6마디 14.4~16.8초: 꺾기 보여 주기
    ('A#4',1),('G4',.5),('A#4',.5),('A4',1),('D5',1),
    ('G4',2),('A4',.5),('A#4',.5),('D5',1),
    ('D#5',1),('D5',1),('A4',1),('D5',1),      # 9마디 끝 화면
    ('G4',2.5)]

band = np.zeros((N + SR, 2)); drums = np.zeros((N + SR, 2)); bells = np.zeros((N + SR, 2))
t = 2.4
for m, b in MEL:
    demo = 14.4 - 1e-6 <= t < 16.8 - 1e-6
    add(band, clar(nm(m), b * BEAT, 1.1 if demo else 1.0, bend=2.0 if demo else 0.6, flick=demo), t, 1.0, pan=-0.05)
    t += b * BEAT
for bar in range(1, 10):
    t0 = bar * BAR
    for half in range(2):
        root, fifth, ch = CH[bar][half]
        for s in range(2):
            tb = t0 + half * 1.2 + s * BEAT
            add(band, bass(nm(root if s == 0 else fifth)), tb, 0.9)
            add(band, stab([nm(x) for x in ch]), tb + BEAT / 2, 0.45, pan=0.25)
        add(band, reed([nm(x) for x in ch], 1.2, 0.5), t0 + half * 1.2, 0.4, pan=0.15)
add(band, reed([nm('G3'), nm('A#3'), nm('D4'), nm('G4')], 2.2, 1.1), 24.0, 0.6)
add(band, bass(nm('G2'), 1.6, 1.2), 24.0, 1.0)
add(band, stab([nm('G4'), nm('A#4'), nm('D5')], 1.3), 24.0, 0.8)
add(band, clar(nm('G5'), 1.4, 0.7), 24.0, 0.5)
K, SN, HH = tkick(), tsnare(), that()
for k in (0.6, 1.2, 1.8): add(drums, K, k, 1.0)                # 훅: 북만 쿵 짝 세 번
for k in (0.9, 1.5, 2.1): add(drums, SN, k, 0.8, pan=-0.05)
tb = 2.4
while tb < 7.2 - 0.01:
    add(drums, K, tb, 0.5); add(drums, SN, tb + 0.3, 0.22); add(drums, HH, tb + 0.3, 0.07, pan=0.3); tb += BEAT
tb = 7.2                                   # 쿵짝 장면: 드럼을 앞으로
while tb < 12.0 - 0.01:
    add(drums, K, tb, 1.0); add(drums, SN, tb + 0.3, 0.7, pan=-0.05); add(drums, HH, tb, 0.06, pan=0.3); tb += BEAT
tb = 12.0
while tb < 18.6 - 0.01:
    add(drums, K, tb, 0.8); add(drums, SN, tb + 0.3, 0.35, pan=-0.05); add(drums, HH, tb, 0.08, pan=0.3); add(drums, HH, tb + 0.3, 0.12, pan=0.3); tb += BEAT
for r in range(4): add(drums, SN, 18.6 + r * 0.15, 0.25 + 0.1 * r, pan=0.1)
tb = 19.2
while tb < 24.0 - 0.01:
    add(drums, K, tb, 0.9); add(drums, SN, tb + 0.3, 0.45, pan=-0.05); add(drums, HH, tb, 0.12, pan=0.3); add(drums, HH, tb + 0.3, 0.18, pan=0.3); tb += BEAT
add(drums, K, 24.0, 1.0); add(drums, SN, 24.0, 0.6)
band = band[:N]; drums = drums[:N]; bells = bells[:N]
tt = np.arange(N) / SR
mix = band + drums * 0.8
mono = mix.mean(axis=1)
lp = bp(mono, 70, 8500, 2); LPv = np.stack([lp, lp], 1) * 0.5 + np.stack([lpf(mix[:, 0], 8500), lpf(mix[:, 1], 8500)], 1) * 0.5
def wide(x, taps):
    y = x.copy()
    for d, g in taps:
        k = int(d * SR); y[k:, 0] += x[:-k, 1] * g; y[k:, 1] += x[:-k, 0] * g
    return y
CDv = wide(band, [(0.031, 0.16), (0.067, 0.1)]) + drums * 0.8
NWv = wide(band, [(0.053, 0.25), (0.097, 0.18), (0.149, 0.13), (0.23, 0.08)])
def seg(a, z, fade=0.03):
    w = np.clip((tt - a) / fade + 0.5, 0, 1) * np.clip((z - tt) / fade + 0.5, 0, 1); return w[:, None]
cr_lp = S.crackle(DUR, 0.9)[:N, 0] * 0.45
mus = LPv * seg(0, 7.2) * 1.05 + CDv * seg(7.2, 12.0) * 0.95 + (NWv + drums * 0.8) * seg(12.0, 19.2) * 0.9 + NWv * seg(19.2, DUR + 1) * 0.9
mus += np.stack([cr_lp, np.roll(cr_lp, 31)], 1) * (np.clip((tt - 0.3) / 0.05, 0, 1) * np.clip((7.25 - tt) / 0.05, 0, 1))[:, None] * 0.4
mus *= np.clip((tt - 0.3) / 0.04, 0, 1)[:, None]
mus += drums * 0.75 * seg(19.2, DUR + 1)

fx = np.zeros((N, 2))
def click(f=3000):
    n = int(0.04 * SR); t = np.arange(n) / SR
    return bp(rng.standard_normal(n), f * 0.6, f * 1.6) * np.exp(-t / 0.006) + np.sin(2 * np.pi * f / 3 * t) * np.exp(-t / 0.01) * 0.4
def clack():
    n = int(0.25 * SR); t = np.arange(n) / SR
    return (bp(rng.standard_normal(n), 1200, 6000) * np.exp(-t / 0.012) + np.sin(2 * np.pi * np.cumsum(140 + 120 * np.exp(-t / 0.01)) / SR) * np.exp(-t / 0.05) * 0.6)
add(fx, s_whoosh(0.5), 0.0, 0.2)
add(fx, S.s_slide(), 2.4 - 0.17, 0.4, pan=-0.3); add(fx, s_whoosh(0.8), 2.4, 0.25, pan=-0.4)
add(fx, s_whoosh(0.6), 7.15, 0.25)
add(fx, s_whoosh(0.6), 11.95, 0.25); add(fx, s_whoosh(0.4), 14.35, 0.2, pan=0.2)
add(fx, S.s_slide(), 16.63, 0.4)
for c in (16.8, 17.4, 18.0, 18.6): add(fx, click(2600), c, 0.3)
for c in (19.2, 19.8, 20.4, 21.0): add(fx, s_whoosh(0.18), c - 0.06, 0.35, pan=0.2); add(fx, S.s_stamp(), c, 0.3)
r = riser(1.3); add(fx, r, 21.6 - len(r) / SR, 0.3)
add(fx, impact(), 21.595, 0.75)

S.save('aTR6_mix.wav', S.finish(mus * 0.9 + fx * 0.7, DUR, 0.85))
print('aTR6_mix.wav ok')
