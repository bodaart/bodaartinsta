# 트로트 옛날 이야기 4편 소리: 직접 지은 세미 트로트풍 곡(원곡 선율·가사 안 씀, 1·2·3편과 다른 곡). 100 BPM, 다장조 다섯 음계(도 레 미 솔 라) — 밝은 쪽.
# 0~7.2초는 노래방 반주기 소리(좁은 대역 + 메아리, 신디 선율), 7.2초 CD 시대로 넓고 맑아지며 춤추는 쿵쿵 드럼,
# 12초부터 지금의 넓은 소리, 18.6초 드럼 채움, 19.2초 꽉 찬 쿵짝, 24초 "짠" 하고 끝.
# 효과음: 마이크 톡톡, 연도 도장(1991·2004·2020), 브라운관 켜지는 소리, CD 굴러오는 소리, 숫자 올라가는 똑딱, 매체 휘익, 몽타주 휘익, 끝 화면 쿵.
# 사용: python3 trot_music4.py  → aTR4_mix.wav
import numpy as np
import sound as S
from sound import SR, add, bp, lpf, hpf, mtof, rng
from sound6 import riser, impact, s_whoosh

DUR = 26.4; BEAT = 0.6; BAR = 2.4
N = int(DUR * SR)
def nm(s):
    n = {'C':0,'D':2,'E':4,'F':5,'G':7,'A':9,'B':11}[s[0]]; acc = 1 if '#' in s else (-1 if len(s) > 2 and s[1] == 'b' else 0)
    return n + acc + 12 * (int(s[-1]) + 1)

def synth(m, dur, vel=1.0):                # 신디 선율: 살짝 어긋난 톱니 둘 + 꺾기(밑에서 끌어올림) + 떨림
    n = int((dur + 0.2) * SR); t = np.arange(n) / SR; f0 = mtof(m)
    scoop = 2 ** ((-0.7 * np.exp(-t / 0.05)) / 12)
    vib = 1 + 0.009 * np.sin(2 * np.pi * 5.8 * t) * np.clip((t - 0.22) / 0.25, 0, 1)
    x = np.zeros(n)
    for dt in (-0.08, 0.08):
        ph = np.cumsum(f0 * 2 ** (dt / 12) * scoop * vib) / SR
        x += 2 * (ph % 1.0) - 1
    x += 0.5 * np.sin(2 * np.pi * np.cumsum(f0 * scoop * vib) / SR)
    e = np.minimum(1, t / 0.02) * np.clip((dur + 0.14 - t) / 0.14, 0, 1)
    return lpf(x, 3800) * e * vel * 0.2
def epiano(notes, dur, vel=1.0):           # 전자 피아노 화음
    n = int(dur * SR); t = np.arange(n) / SR; x = np.zeros(n)
    for m in notes:
        f = mtof(m); x += np.sin(2 * np.pi * f * t + 0.8 * np.sin(2 * np.pi * f * 2 * t) * np.exp(-t / 0.3))
    e = np.minimum(1, t / 0.005) * np.exp(-t / 0.9) * np.clip((dur - t) / 0.05, 0, 1)
    return x / len(notes) * e * vel * 0.3
def stab(notes, vel=1.0):                  # "짝": 짧게 끊는 기타 화음
    n = int(0.2 * SR); t = np.arange(n) / SR; x = np.zeros(n)
    for m in notes:
        f = mtof(m); x += np.sin(2 * np.pi * f * t) + 0.5 * np.sin(4 * np.pi * f * t) + 0.3 * np.sin(6 * np.pi * f * t)
    return x / len(notes) * np.exp(-t / 0.06) * vel * 0.5
def sbass(m, dur=0.5, vel=1.0):            # "쿵": 신디 베이스
    n = int(dur * SR); t = np.arange(n) / SR; f = mtof(m)
    x = np.sin(2 * np.pi * f * t) + 0.35 * np.sin(4 * np.pi * f * t) * np.exp(-t / 0.1)
    return x * np.exp(-t / 0.3) * np.minimum(1, t / 0.004) * vel * 0.75
def tkick():
    n = int(0.3 * SR); t = np.arange(n) / SR
    return np.tanh(np.sin(2 * np.pi * np.cumsum(46 + 100 * np.exp(-t / 0.03)) / SR) * np.exp(-t / 0.17) * 1.8)
def tsnare():
    n = int(0.2 * SR); t = np.arange(n) / SR
    return bp(rng.standard_normal(n), 1500, 7000) * np.exp(-t / 0.06) * 0.8 + np.sin(2 * np.pi * 200 * t) * np.exp(-t / 0.04) * 0.5
def clap():
    n = int(0.22 * SR); t = np.arange(n) / SR; x = bp(rng.standard_normal(n), 900, 4000)
    env = sum(np.exp(-np.clip(t - d, 0, None) / 0.008) * (t >= d) for d in (0, 0.011, 0.022)) * 0.5 + np.exp(-t / 0.07) * (t > 0.03)
    return x * env * 0.8
def that(open_=False):
    n = int((0.22 if open_ else 0.05) * SR); t = np.arange(n) / SR
    return hpf(rng.standard_normal(n), 7000) * np.exp(-t / (0.09 if open_ else 0.012))

# 마디별 화음(다장조): 근음, 5음, "짝" 화음
CM = ('C2', 'G2', ['C4', 'E4', 'G4']); FM = ('F2', 'C2', ['F3', 'A3', 'C4']); G7 = ('G2', 'D2', ['B3', 'D4', 'F4']); AM = ('A2', 'E2', ['A3', 'C4', 'E4'])
CH = {1: [CM, CM], 2: [AM, AM], 3: [FM, G7], 4: [CM, CM], 5: [FM, FM], 6: [CM, AM], 7: [FM, G7], 8: [CM, CM], 9: [FM, G7]}
# 선율(직접 지음): (음, 박 길이) — 마디마다 4박
MEL = [  # 1~8마디 2.4~21.6초
    ('E5',.5),('D5',.5),('C5',1),('A4',.5),('C5',.5),('D5',1),
    ('E5',1.5),('G5',.5),('E5',1),('D5',1),
    ('C5',1),('A4',.5),('G4',.5),('A4',1),('D5',1),
    ('C5',3),('G4',.5),('A4',.5),
    ('C5',1),('D5',.5),('E5',.5),('G5',1),('A5',1),
    ('G5',1.5),('E5',.5),('D5',1),('C5',1),
    ('A4',1),('C5',.5),('A4',.5),('G4',1),('D5',1),
    ('C5',2),('E5',.5),('D5',.5),('C5',1),
    ('A4',1),('C5',1),('D5',1),('G4',1),      # 9마디 끝 화면
    ('C5',2.5)]

band = np.zeros((N + SR, 2))
drums = np.zeros((N + SR, 2))
# 1.2초 들머리: 신디가 솔-라-도-미로 올라가며 1마디로
for i, m in enumerate(['G4', 'A4', 'C5', 'E5']):
    add(band, synth(nm(m), 0.24, 0.9), 1.2 + i * 0.3, 0.8, pan=-0.1)
add(band, epiano([nm('C4'), nm('E4'), nm('G4')], 1.2, 0.6), 1.2, 0.5)
t = 2.4
for m, b in MEL:
    if m: add(band, synth(nm(m), b * BEAT), t, 1.0, pan=-0.05)
    t += b * BEAT
for bar in range(1, 10):
    t0 = bar * BAR
    for half in range(2):
        root, fifth, ch = CH[bar][half]
        for s in range(2):
            tb = t0 + half * 1.2 + s * BEAT
            add(band, sbass(nm(root if s == 0 else fifth)), tb, 0.9)
            add(band, stab([nm(x) for x in ch]), tb + BEAT / 2, 0.45, pan=0.25)
        add(band, epiano([nm(x) for x in ch], 1.2, 0.5), t0 + half * 1.2, 0.45, pan=0.15)
# 끝: 24초 "짠"
add(band, epiano([nm('C4'), nm('E4'), nm('G4'), nm('C5')], 2.2, 1.2), 24.0, 0.6)
add(band, sbass(nm('C2'), 1.6, 1.2), 24.0, 1.0)
add(band, stab([nm('C4'), nm('E4'), nm('G4')], 1.3), 24.0, 0.8)
add(band, synth(nm('C5'), 1.4, 0.7), 24.0, 0.5)
K, SN, HH, HO, CP = tkick(), tsnare(), that(), that(True), clap()
tb = 2.4                                   # 노래방 반주기: 단순한 쿵·짝
while tb < 7.2 - 0.01:
    add(drums, K, tb, 0.6); add(drums, SN, tb + 0.3, 0.25, pan=-0.05); add(drums, HH, tb + 0.3, 0.08, pan=0.3)
    tb += BEAT
tb = 7.2                                   # CD 시대 세미 트로트: 쿵쿵 + 박수 + 오픈 하이햇
while tb < 18.6 - 0.01:
    add(drums, K, tb, 0.85); add(drums, HO, tb + 0.3, 0.12, pan=0.3); add(drums, HH, tb, 0.06, pan=0.3)
    if round((tb - 7.2) / BEAT) % 2 == 1: add(drums, CP, tb, 0.42, pan=-0.1)
    tb += BEAT
for r in range(4): add(drums, SN, 18.6 + r * 0.15, 0.25 + 0.1 * r, pan=0.1)
tb = 19.2
while tb < 24.0 - 0.01:
    add(drums, K, tb, 0.9); add(drums, SN, tb + 0.3, 0.45, pan=-0.05)
    add(drums, HH, tb, 0.12, pan=0.3); add(drums, HH, tb + 0.3, 0.18, pan=0.3)
    tb += BEAT
add(drums, K, 24.0, 1.0); add(drums, SN, 24.0, 0.6)

band = band[:N]; drums = drums[:N]
tt = np.arange(N) / SR
mix = band + drums * 0.8
mono = mix.mean(axis=1)
# 노래방 반주기 소리: 좁은 대역 + 가운데로 모임 + 메아리
kr = bp(mono, 140, 6500, 2)
for d, g in [(0.18, 0.32), (0.36, 0.16), (0.54, 0.08)]:
    k = int(d * SR); kr[k:] += bp(mono, 300, 4000, 2)[:-k] * g
KRv = np.stack([kr, kr], 1)
# 맑고 넓은 소리
def wide(x, taps):
    y = x.copy()
    for d, g in taps:
        k = int(d * SR); y[k:, 0] += x[:-k, 1] * g; y[k:, 1] += x[:-k, 0] * g
    return y
CDv = wide(band, [(0.031, 0.18), (0.067, 0.12)]) + drums * 0.8
NWv = wide(band, [(0.053, 0.25), (0.097, 0.18), (0.149, 0.13), (0.23, 0.08)])
def seg(a, z, fade=0.03):
    w = np.clip((tt - a) / fade + 0.5, 0, 1) * np.clip((z - tt) / fade + 0.5, 0, 1); return w[:, None]
mus = KRv * seg(0, 7.2) * 1.05 + CDv * seg(7.2, 12.0) * 0.95 + (NWv + drums * 0.8) * seg(12.0, 19.2) * 0.9 + NWv * seg(19.2, DUR + 1) * 0.9
mus *= np.clip((tt - 0.9) / 0.04, 0, 1)[:, None]
mus += drums * 0.75 * seg(19.2, DUR + 1)

fx = np.zeros((N, 2))
def click(f=3000):
    n = int(0.04 * SR); t = np.arange(n) / SR
    return bp(rng.standard_normal(n), f * 0.6, f * 1.6) * np.exp(-t / 0.006) + np.sin(2 * np.pi * f / 3 * t) * np.exp(-t / 0.01) * 0.4
def thump(amp=1.0):          # 마이크 톡
    n = int(0.25 * SR); t = np.arange(n) / SR
    return (np.sin(2 * np.pi * np.cumsum(70 + 60 * np.exp(-t / 0.02)) / SR) * np.exp(-t / 0.08) + bp(rng.standard_normal(n), 500, 3000) * np.exp(-t / 0.012) * 0.5) * amp
def crton():                 # 브라운관 켜지는 소리: 짧은 퍽 + 높은 삐
    n = int(0.5 * SR); t = np.arange(n) / SR
    return bp(rng.standard_normal(n), 200, 2000) * np.exp(-t / 0.03) * 0.8 + np.sin(2 * np.pi * 15600 * t) * np.exp(-t / 0.25) * 0.05
add(fx, s_whoosh(0.6), 0.0, 0.25)
add(fx, thump(), 0.55, 0.7); add(fx, thump(), 0.85, 0.6)                       # 마이크 톡톡
for st in (2.95, 7.75, 12.55): add(fx, S.s_stamp(), st - 0.01, 0.9)
add(fx, s_whoosh(0.6), 2.38, 0.3, pan=-0.2); add(fx, crton(), 2.9, 0.5)
add(fx, S.s_slide(), 7.2 - 0.17, 0.4, pan=0.3); add(fx, s_whoosh(0.8), 7.2, 0.25, pan=0.4)
add(fx, s_whoosh(0.5), 12.0, 0.25)
for k in range(14): add(fx, click(4200 + 120 * k), 12.6 + k * 0.14, 0.12 + 0.012 * k, pan=0.15)   # 숫자 올라가는 똑딱
add(fx, S.s_slide(), 16.63, 0.4)
for c in (16.8, 17.4, 18.0, 18.6): add(fx, s_whoosh(0.3), c - 0.06, 0.3, pan=0.2); add(fx, click(2600), c, 0.3)
for c in (19.2, 19.8, 20.4, 21.0): add(fx, s_whoosh(0.18), c - 0.06, 0.35, pan=0.2); add(fx, S.s_stamp(), c, 0.3)
r = riser(1.3); add(fx, r, 21.6 - len(r) / SR, 0.3)
add(fx, impact(), 21.595, 0.75)

S.save('aTR4_mix.wav', S.finish(mus * 0.9 + fx * 0.7, DUR, 0.85))
print('aTR4_mix.wav ok')
