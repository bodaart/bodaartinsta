# 트로트 옛날 이야기 5편 소리: 직접 지은 트로트풍 곡(원곡 선율·가사 안 씀, 1~4편과 다른 곡). 100 BPM, 바장조 다섯 음계(파 솔 라 도 레).
# 그릇 이야기에 맞춰 소리가 바뀐다: 0~7.2초 유성기판(좁은 대역 + 지직) → 7.2초 LP(넓어짐, 옅은 지직) → 9.6초 카세트(흔들림 + 쉬익)
# → 12초 CD(맑게) → 16.8초 성탄 방울 소리 + 글로켄슈필이 선율을 따라감 → 19.2초 꽉 찬 쿵짝 → 24초 "짠".
# 효과음: 물건 놓이는 소리, 연도 도장(1932·1984·2004), 카세트 떨어지는 소리, 미끄러지는 소리, 몽타주 휘익, 끝 화면 쿵.
# 사용: python3 trot_music5.py  → aTR5_mix.wav
import numpy as np
import sound as S
from sound import SR, add, bp, lpf, hpf, mtof, rng
from sound6 import riser, impact, s_whoosh

DUR = 26.4; BEAT = 0.6; BAR = 2.4
N = int(DUR * SR)
def nm(s):
    n = {'C':0,'D':2,'E':4,'F':5,'G':7,'A':9,'B':11}[s[0]]; acc = 1 if '#' in s else (-1 if len(s) > 2 and s[1] == 'b' else 0)
    return n + acc + 12 * (int(s[-1]) + 1)

def clar(m, dur, vel=1.0):                 # 클라리넷풍 선율: 홀수 배음, 밑에서 끌어올림, 길면 떨림
    n = int((dur + 0.25) * SR); t = np.arange(n) / SR; f0 = mtof(m)
    scoop = 2 ** ((-0.6 * np.exp(-t / 0.06)) / 12)
    vib = 1 + 0.009 * np.sin(2 * np.pi * 5.4 * t) * np.clip((t - 0.25) / 0.3, 0, 1)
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

FM = ('F2', 'C2', ['F3', 'A3', 'C4']); DM = ('D2', 'A2', ['D4', 'F4', 'A3']); BB = ('A#1', 'F2', ['A#3', 'D4', 'F4']); C7 = ('C2', 'G2', ['E4', 'G3', 'A#3'])
CH = {1: [FM, FM], 2: [DM, DM], 3: [BB, C7], 4: [FM, FM], 5: [BB, BB], 6: [FM, DM], 7: [BB, C7], 8: [FM, FM], 9: [BB, C7]}
MEL = [  # 1~8마디 2.4~21.6초 (직접 지음)
    ('A4',1),('C5',.5),('A4',.5),('G4',1),('F4',1),
    ('D5',1.5),('C5',.5),('A4',2),
    ('D5',1),('F5',.5),('D5',.5),('C5',1),('G4',1),
    ('A4',3),('C5',.5),('D5',.5),
    ('F5',1),('D5',.5),('C5',.5),('D5',1),('F5',1),
    ('C5',1.5),('A4',.5),('D5',1),('A4',1),
    ('G4',1),('A4',.5),('C5',.5),('D5',1),('C5',1),
    ('F4',2),('G4',.5),('A4',.5),('C5',1),
    ('D5',1),('C5',1),('A4',1),('G4',1),     # 9마디 끝 화면
    ('F4',2.5)]

band = np.zeros((N + SR, 2)); drums = np.zeros((N + SR, 2)); bells = np.zeros((N + SR, 2))
for i, m in enumerate(['C4', 'D4', 'F4', 'A4']):   # 1.2초 들머리: 아코디언이 도-레-파-라
    add(band, reed([nm(m)], 0.28, 1.0), 1.2 + i * 0.3, 0.9, pan=-0.1)
t = 2.4
for m, b in MEL:
    add(band, clar(nm(m), b * BEAT), t, 1.0, pan=-0.05)
    if t >= 16.8 - 1e-6: add(bells, glock(nm(m) + 12, 0.8), t, 0.6, pan=0.2)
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
add(band, reed([nm('F3'), nm('A3'), nm('C4'), nm('F4')], 2.2, 1.1), 24.0, 0.6)
add(band, bass(nm('F2'), 1.6, 1.2), 24.0, 1.0)
add(band, stab([nm('F4'), nm('A4'), nm('C5')], 1.3), 24.0, 0.8)
add(band, clar(nm('F5'), 1.4, 0.7), 24.0, 0.5)
add(bells, glock(nm('F6'), 1.0), 24.0, 0.7); add(bells, glock(nm('C6'), 0.8), 24.05, 0.5)
K, SN, HH = tkick(), tsnare(), that()
tb = 7.2                                  # LP 부터 가볍게 쿵·짝
while tb < 12.0 - 0.01:
    add(drums, K, tb, 0.5); add(drums, SN, tb + 0.3, 0.2); add(drums, HH, tb + 0.3, 0.07, pan=0.3); tb += BEAT
tb = 12.0
while tb < 18.6 - 0.01:
    add(drums, K, tb, 0.8); add(drums, SN, tb + 0.3, 0.35, pan=-0.05); add(drums, HH, tb, 0.08, pan=0.3); add(drums, HH, tb + 0.3, 0.12, pan=0.3); tb += BEAT
for r in range(4): add(drums, SN, 18.6 + r * 0.15, 0.25 + 0.1 * r, pan=0.1)
tb = 19.2
while tb < 24.0 - 0.01:
    add(drums, K, tb, 0.9); add(drums, SN, tb + 0.3, 0.45, pan=-0.05); add(drums, HH, tb, 0.12, pan=0.3); add(drums, HH, tb + 0.3, 0.18, pan=0.3); tb += BEAT
add(drums, K, 24.0, 1.0); add(drums, SN, 24.0, 0.6)
tb = 16.8                                  # 성탄 방울: 8분음표로 흔들기
while tb < 24.0 - 0.01:
    add(bells, jingle(1.0 if round((tb - 16.8) / 0.3) % 2 == 0 else 0.6), tb, 0.8, pan=0.35); tb += 0.3

band = band[:N]; drums = drums[:N]; bells = bells[:N]
tt = np.arange(N) / SR
mix = band + drums * 0.8
mono = mix.mean(axis=1)
sp = bp(mono, 330, 3100, 2); sp = np.tanh(sp * 2.2) / 2.2; sp = bp(sp, 300, 3000, 4) * 1.15     # 유성기판
SPv = np.stack([sp, sp], 1)
lp = bp(mono, 70, 8500, 2); LPv = np.stack([lp, lp], 1) * 0.5 + np.stack([lpf(mix[:, 0], 8500), lpf(mix[:, 1], 8500)], 1) * 0.5   # LP
dl = 0.002 + 0.0012 * np.sin(2 * np.pi * 0.7 * tt) + 0.00015 * np.sin(2 * np.pi * 9 * tt)     # 카세트
src = np.clip(tt - dl, 0, None) * SR
TPv = np.stack([np.tanh(lpf(np.interp(src, np.arange(N), mix[:, c]), 6000) * 1.4) / 1.4 for c in (0, 1)], 1)
def wide(x, taps):
    y = x.copy()
    for d, g in taps:
        k = int(d * SR); y[k:, 0] += x[:-k, 1] * g; y[k:, 1] += x[:-k, 0] * g
    return y
CDv = wide(band, [(0.031, 0.16), (0.067, 0.1)]) + drums * 0.8
NWv = wide(band, [(0.053, 0.25), (0.097, 0.18), (0.149, 0.13), (0.23, 0.08)])
def seg(a, z, fade=0.03):
    w = np.clip((tt - a) / fade + 0.5, 0, 1) * np.clip((z - tt) / fade + 0.5, 0, 1); return w[:, None]
cr_sp = S.crackle(DUR, 2.2)[:N, 0] * 0.9; cr_lp = S.crackle(DUR, 0.9)[:N, 0] * 0.45
hiss = hpf(rng.standard_normal(N), 3500) * 0.016
mus = SPv * seg(0, 7.2) * 1.15 + LPv * seg(7.2, 9.6) + TPv * seg(9.6, 12.0) * 0.95 + CDv * seg(12.0, 16.8) * 0.92 + (NWv + drums * 0.8) * seg(16.8, 19.2) * 0.9 + NWv * seg(19.2, DUR + 1) * 0.9
mus += np.stack([cr_sp, np.roll(cr_sp, 23)], 1) * (np.clip((tt - 0.5) / 0.05, 0, 1) * np.clip((7.25 - tt) / 0.05, 0, 1))[:, None] * 0.5
mus += np.stack([cr_lp, np.roll(cr_lp, 31)], 1) * seg(7.2, 9.6) * 0.4
mus += np.stack([hiss, np.roll(hiss, 17)], 1) * seg(9.6, 12.0)
mus *= np.clip((tt - 0.9) / 0.04, 0, 1)[:, None]
mus += drums * 0.75 * seg(19.2, DUR + 1)
mus += wide(bells, [(0.07, 0.3), (0.13, 0.2)]) * 0.9

fx = np.zeros((N, 2))
def click(f=3000):
    n = int(0.04 * SR); t = np.arange(n) / SR
    return bp(rng.standard_normal(n), f * 0.6, f * 1.6) * np.exp(-t / 0.006) + np.sin(2 * np.pi * f / 3 * t) * np.exp(-t / 0.01) * 0.4
def clack():
    n = int(0.25 * SR); t = np.arange(n) / SR
    return (bp(rng.standard_normal(n), 1200, 6000) * np.exp(-t / 0.012) + np.sin(2 * np.pi * np.cumsum(140 + 120 * np.exp(-t / 0.01)) / SR) * np.exp(-t / 0.05) * 0.6)
add(fx, s_whoosh(0.5), 0.0, 0.2)
for c, p in ((0.4, -0.4), (0.6, 0.4), (0.8, 0.1)): add(fx, clack(), c, 0.3, pan=p)          # 카세트·CD·USB 놓임
for st in (2.95, 12.55): add(fx, S.s_stamp(), st - 0.01, 0.9)
add(fx, S.s_stamp(), 7.2 + BAR + 0.49, 0.9)                                                  # 1984 도장
add(fx, S.s_slide(), 2.4 - 0.17, 0.4, pan=-0.3); add(fx, s_whoosh(0.8), 2.4, 0.25, pan=-0.4)
add(fx, S.s_slide(), 7.2 - 0.17, 0.4, pan=0.3); add(fx, s_whoosh(0.8), 7.2, 0.25, pan=0.4)
add(fx, s_whoosh(0.6), 9.4, 0.3, pan=-0.3); add(fx, clack(), 9.95, 0.5); add(fx, click(1800), 9.97, 0.3)
add(fx, S.s_slide(), 12.0 - 0.17, 0.4, pan=-0.3); add(fx, s_whoosh(0.8), 12.0, 0.25, pan=-0.4)
add(fx, s_whoosh(0.6), 14.2, 0.3, pan=0.3); add(fx, click(2400), 14.6, 0.3); add(fx, click(3000), 14.95, 0.25)
add(fx, S.s_slide(), 16.63, 0.4)
for c in (16.8, 17.4, 18.0, 18.6): add(fx, click(2600), c, 0.3)
for c in (19.2, 19.8, 20.4, 21.0): add(fx, s_whoosh(0.18), c - 0.06, 0.35, pan=0.2); add(fx, S.s_stamp(), c, 0.3)
r = riser(1.3); add(fx, r, 21.6 - len(r) / SR, 0.3)
add(fx, impact(), 21.595, 0.75)

S.save('aTR5_mix.wav', S.finish(mus * 0.9 + fx * 0.7, DUR, 0.85))
print('aTR5_mix.wav ok')
