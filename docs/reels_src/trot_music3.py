# 트로트 옛날 이야기 3편 소리: 직접 지은 트로트풍 곡(원곡 선율·가사 안 씀, 1·2편과 다른 곡). 100 BPM, 마단조 다섯 음계(미 파# 솔 시 도).
# 0~12초는 1970년대 LP 소리(따뜻하게 + 옅은 지직, 오르간·색소폰풍 선율, 가벼운 고고 드럼),
# 12초 카세트가 떨어지면 테이프 소리(흔들림 + 쉬익)로 바뀌고 디스코 쿵쿵 드럼(1980년대 메들리 테이프),
# 18.6초 드럼 채움, 19.2초부터 맑은 지금 소리, 24초 "짠" 하고 끝.
# 효과음: 판 굴러오는 소리 두 번, VS 도장, 연도 도장(1972·1972·1984), 카세트 떨어지는 소리, 밤 도로 휘익, 몽타주 휘익, 끝 화면 쿵.
# 사용: python3 trot_music3.py  → aTR3_mix.wav
import numpy as np
import sound as S
from sound import SR, add, bp, lpf, hpf, mtof, rng
from sound6 import riser, impact, s_whoosh

DUR = 26.4; BEAT = 0.6; BAR = 2.4
N = int(DUR * SR)
def nm(s):
    n = {'C':0,'D':2,'E':4,'F':5,'G':7,'A':9,'B':11}[s[0]]; acc = 1 if '#' in s else (-1 if len(s) > 2 and s[1] == 'b' else 0)
    return n + acc + 12 * (int(s[-1]) + 1)

def sax(m, dur, vel=1.0):                  # 색소폰풍 선율: 짝·홀 배음 + 숨소리, 밑에서 끌어올리고 길면 떨림
    n = int((dur + 0.25) * SR); t = np.arange(n) / SR; f0 = mtof(m)
    scoop = 2 ** ((-0.6 * np.exp(-t / 0.06)) / 12)
    vib = 1 + 0.008 * np.sin(2 * np.pi * 5.2 * t) * np.clip((t - 0.25) / 0.3, 0, 1)
    ph = 2 * np.pi * np.cumsum(f0 * scoop * vib) / SR
    x = np.sin(ph) + 0.55 * np.sin(2 * ph) + 0.4 * np.sin(3 * ph) + 0.22 * np.sin(4 * ph) + 0.12 * np.sin(5 * ph) + 0.06 * np.sin(6 * ph)
    x = np.tanh(x * 1.3) + bp(rng.standard_normal(n), 1500, 5000) * 0.05
    e = np.minimum(1, t / 0.03) * np.clip((dur + 0.16 - t) / 0.16, 0, 1)
    return lpf(x, 4200) * e * vel * 0.3
def organ(notes, dur, vel=1.0):            # 전기 오르간: 드로바 배음 + 살짝 일렁임
    n = int(dur * SR); t = np.arange(n) / SR; x = np.zeros(n)
    trem = 1 + 0.12 * np.sin(2 * np.pi * 6.2 * t)
    for m in notes:
        f = mtof(m)
        x += np.sin(2 * np.pi * f * t) + 0.6 * np.sin(4 * np.pi * f * t) + 0.35 * np.sin(6 * np.pi * f * t) + 0.25 * np.sin(8 * np.pi * f * t)
    e = np.minimum(1, t / 0.02) * np.clip((dur - t) / 0.05, 0, 1)
    return x / len(notes) * trem * e * vel * 0.22
def stab(notes, vel=1.0):                  # "짝": 짧게 끊는 기타 화음
    n = int(0.2 * SR); t = np.arange(n) / SR; x = np.zeros(n)
    for m in notes:
        f = mtof(m); x += np.sin(2 * np.pi * f * t) + 0.5 * np.sin(4 * np.pi * f * t) + 0.3 * np.sin(6 * np.pi * f * t)
    return x / len(notes) * np.exp(-t / 0.06) * vel * 0.5
def ebass(m, dur=0.5, vel=1.0):            # "쿵": 전기 베이스
    n = int(dur * SR); t = np.arange(n) / SR; f = mtof(m)
    x = np.sin(2 * np.pi * f * t) + 0.5 * np.sin(4 * np.pi * f * t) * np.exp(-t / 0.08) + 0.25 * np.sin(6 * np.pi * f * t) * np.exp(-t / 0.05)
    return x * np.exp(-t / 0.28) * np.minimum(1, t / 0.004) * vel * 0.7
def tkick():
    n = int(0.3 * SR); t = np.arange(n) / SR
    return np.tanh(np.sin(2 * np.pi * np.cumsum(48 + 95 * np.exp(-t / 0.03)) / SR) * np.exp(-t / 0.16) * 1.7)
def tsnare():
    n = int(0.2 * SR); t = np.arange(n) / SR
    return bp(rng.standard_normal(n), 1500, 7000) * np.exp(-t / 0.06) * 0.8 + np.sin(2 * np.pi * 190 * t) * np.exp(-t / 0.04) * 0.5
def clap():
    n = int(0.22 * SR); t = np.arange(n) / SR; x = bp(rng.standard_normal(n), 900, 4000)
    env = sum(np.exp(-np.clip(t - d, 0, None) / 0.008) * (t >= d) for d in (0, 0.011, 0.022)) * 0.5 + np.exp(-t / 0.07) * (t > 0.03)
    return x * env * 0.8
def that(open_=False):
    n = int((0.22 if open_ else 0.05) * SR); t = np.arange(n) / SR
    return hpf(rng.standard_normal(n), 7000) * np.exp(-t / (0.09 if open_ else 0.012))

# 마디별 화음(마단조): 근음, 5음, "짝" 화음
EM = ('E2', 'B2', ['E4', 'G4', 'B3']); AM = ('A2', 'E2', ['A3', 'C4', 'E4']); B7 = ('B2', 'F#2', ['D#4', 'F#4', 'A3'])
CH = {1: [EM, EM], 2: [B7, EM], 3: [AM, AM], 4: [EM, EM], 5: [AM, B7], 6: [EM, EM], 7: [AM, B7], 8: [EM, EM], 9: [AM, B7]}
# 선율(직접 지음): (음, 박 길이) — 마디마다 4박
MEL = [  # 1~8마디 2.4~21.6초
    ('B4',1),('C5',.5),('B4',.5),('G4',1.5),('E4',.5),
    ('F#4',1),('G4',.5),('F#4',.5),('E4',2),
    ('E5',1.5),('C5',.5),('B4',1),('G4',1),
    ('B4',2.5),('C5',.5),('B4',1),
    ('C5',1),('B4',.5),('C5',.5),('E5',1),('F#5',1),
    ('E5',1.5),('C5',.5),('B4',2),
    ('C5',1),('B4',.5),('G4',.5),('F#4',1),('G4',1),
    ('E4',2),('F#4',.5),('G4',.5),('B4',1),
    ('C5',1),('B4',1),('G4',1),('F#4',1),     # 9마디 끝 화면
    ('E4',2.5)]

band = np.zeros((N + SR, 2))
drums = np.zeros((N + SR, 2))
# 1.2초 들머리: 오르간이 미-솔-시-미로 올라가며 1마디로
for i, m in enumerate(['E3', 'G3', 'B3', 'E4']):
    add(band, organ([nm(m)], 0.28, 1.0), 1.2 + i * 0.3, 0.9, pan=-0.1)
add(band, organ([nm('E3'), nm('B3')], 1.2, 0.6), 1.2, 0.5)
t = 2.4
for m, b in MEL:
    if m: add(band, sax(nm(m), b * BEAT), t, 1.0, pan=-0.05)
    t += b * BEAT
for bar in range(1, 10):
    t0 = bar * BAR
    for half in range(2):
        root, fifth, ch = CH[bar][half]
        for s in range(2):
            tb = t0 + half * 1.2 + s * BEAT
            add(band, ebass(nm(root if s == 0 else fifth)), tb, 0.9)
            add(band, stab([nm(x) for x in ch]), tb + BEAT / 2, 0.5, pan=0.25)
        add(band, organ([nm(x) - 12 for x in ch], 1.2, 0.4), t0 + half * 1.2, 0.4, pan=0.15)
# 끝: 24초 "짠"
add(band, organ([nm('E3'), nm('G3'), nm('B3'), nm('E4')], 2.2, 1.1), 24.0, 0.6)
add(band, ebass(nm('E2'), 1.6, 1.2), 24.0, 1.0)
add(band, stab([nm('E4'), nm('G4'), nm('B4')], 1.3), 24.0, 0.8)
add(band, sax(nm('E5'), 1.4, 0.7), 24.0, 0.5)
# 드럼
K, SN, HH, HO, CP = tkick(), tsnare(), that(), that(True), clap()
tb = 2.4                                   # 1970년대 고고: 가볍게 쿵·짝, 하이햇 8분
while tb < 12.0 - 0.01:
    add(drums, K, tb, 0.55); add(drums, SN, tb + 0.3, 0.22, pan=-0.05)
    add(drums, HH, tb, 0.07, pan=0.3); add(drums, HH, tb + 0.3, 0.1, pan=0.3)
    tb += BEAT
tb = 12.0                                  # 1980년대 메들리 테이프: 디스코 쿵쿵 + 오픈 하이햇 + 박수
while tb < 18.6 - 0.01:
    add(drums, K, tb, 0.85); add(drums, HO, tb + 0.3, 0.13, pan=0.3)
    if round((tb - 12.0) / BEAT) % 2 == 1: add(drums, CP, tb, 0.4, pan=-0.1)
    tb += BEAT
for r in range(4): add(drums, SN, 18.6 + r * 0.15, 0.25 + 0.1 * r, pan=0.1)
tb = 19.2                                  # 지금: 쿵짝
while tb < 24.0 - 0.01:
    add(drums, K, tb, 0.9); add(drums, SN, tb + 0.3, 0.45, pan=-0.05)
    add(drums, HH, tb, 0.12, pan=0.3); add(drums, HH, tb + 0.3, 0.18, pan=0.3)
    tb += BEAT
add(drums, K, 24.0, 1.0); add(drums, SN, 24.0, 0.6)

band = (band + drums * 0.8)[:N]          # 드럼도 시대별 소리를 같이 거친다(마지막 맑은 구간만 따로)
mono = band.mean(axis=1)
tt = np.arange(N) / SR
# LP 소리: 넓고 따뜻하게, 높은 소리 살짝 깎기
lp = bp(mono, 70, 8500, 2); LPv = np.stack([lp, lp], 1) * 0.55 + np.stack([lpf(band[:, 0], 8500), lpf(band[:, 1], 8500)], 1) * 0.45
cr = S.crackle(DUR, 1.2)[:N, 0] * 0.5
CRv = np.stack([cr, np.roll(cr, 31)], 1)
# 테이프 소리: 흔들림(와우·플러터) + 높은 소리 깎기 + 살짝 눌림 + 쉬익
dl = 0.002 + 0.0012 * np.sin(2 * np.pi * 0.7 * tt) + 0.00015 * np.sin(2 * np.pi * 9 * tt)
src = np.clip(tt - dl, 0, None) * SR
TPv = np.stack([np.tanh(lpf(np.interp(src, np.arange(N), band[:, c]), 6000) * 1.4) / 1.4 for c in (0, 1)], 1)
hiss = hpf(rng.standard_normal(N), 3500) * 0.016
# 맑은 소리: 넓게 + 잔향(드럼은 따로 더함)
clean = band - (drums * 0.8)[:N]
CLv = clean.copy()
for d, g in [(0.053, 0.25), (0.097, 0.18), (0.149, 0.13), (0.23, 0.08)]:
    k = int(d * SR); CLv[k:, 0] += clean[:-k, 1] * g; CLv[k:, 1] += clean[:-k, 0] * g
def seg(a, z, fade=0.03):
    w = np.clip((tt - a) / fade + 0.5, 0, 1) * np.clip((z - tt) / fade + 0.5, 0, 1); return w[:, None]
w_lp, w_tp, w_cl = seg(0, 12.0), seg(12.0, 19.2), seg(19.2, DUR + 1)
mus = LPv * w_lp * 1.0 + TPv * w_tp * 0.95 + CLv * w_cl * 0.9
mus += CRv * (np.clip((tt - 0.6) / 0.05, 0, 1) * np.clip((12.05 - tt) / 0.06, 0, 1))[:, None] * 0.45
mus += np.stack([hiss, np.roll(hiss, 17)], 1) * seg(12.0, 19.2)
mus *= np.clip((tt - 0.6) / 0.04, 0, 1)[:, None]
mus += drums[:N] * 0.75 * seg(19.2, DUR + 1)

fx = np.zeros((N, 2))
def click(f=3000):
    n = int(0.04 * SR); t = np.arange(n) / SR
    return bp(rng.standard_normal(n), f * 0.6, f * 1.6) * np.exp(-t / 0.006) + np.sin(2 * np.pi * f / 3 * t) * np.exp(-t / 0.01) * 0.4
def clack():                 # 카세트가 종이 위에 떨어지는 소리
    n = int(0.25 * SR); t = np.arange(n) / SR
    return (bp(rng.standard_normal(n), 1200, 6000) * np.exp(-t / 0.012) + np.sin(2 * np.pi * np.cumsum(140 + 120 * np.exp(-t / 0.01)) / SR) * np.exp(-t / 0.05) * 0.6)
add(fx, S.s_slide(), 0.02, 0.35, pan=-0.45); add(fx, S.s_slide(), 0.06, 0.35, pan=0.45); add(fx, s_whoosh(0.5), 0.05, 0.2)
add(fx, S.s_stamp(), 0.81, 0.95)                                                  # VS 도장
for st in (2.95, 7.75, 12.55): add(fx, S.s_stamp(), st - 0.01, 0.9)
add(fx, S.s_slide(), 2.4 - 0.17, 0.4, pan=-0.3); add(fx, s_whoosh(0.8), 2.4, 0.25, pan=-0.4)
add(fx, S.s_slide(), 7.2 - 0.17, 0.4, pan=0.3); add(fx, s_whoosh(0.8), 7.2, 0.25, pan=0.4)
add(fx, s_whoosh(0.5), 11.95, 0.3); add(fx, clack(), 12.3, 0.55); add(fx, click(1800), 12.32, 0.3)
add(fx, S.s_slide(), 16.63, 0.4)
for i, c in enumerate((16.8, 17.4, 18.0, 18.6)): add(fx, s_whoosh(0.45), c - 0.08, 0.32, pan=(0.5 if i % 2 else -0.5)); add(fx, click(2600), c, 0.3)
for c in (19.2, 19.8, 20.4, 21.0): add(fx, s_whoosh(0.18), c - 0.06, 0.35, pan=0.2); add(fx, S.s_stamp(), c, 0.3)
r = riser(1.3); add(fx, r, 21.6 - len(r) / SR, 0.3)
add(fx, impact(), 21.595, 0.75)

S.save('aTR3_mix.wav', S.finish(mus * 0.9 + fx * 0.7, DUR, 0.85))
print('aTR3_mix.wav ok')
