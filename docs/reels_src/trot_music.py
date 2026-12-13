# 트로트 옛날 이야기 1편 소리: 직접 지은 트로트풍 곡(원곡 선율·가사 안 씀). 100 BPM 쿵짝 두 박, 가단조 다섯 음계(라 시 도 미 파).
# 0~16.8초는 유성기판에서 나오는 소리(좁은 대역 + 지직거림), 매체가 바뀌는 16.8초부터 박마다 한 단계씩 맑아진다
# (유성기판 → 테이프 → CD → USB). 19.2초부터 드럼이 들어온 지금의 트로트, 24초 "짠" 하고 끝.
# 효과음: 톤암 내려앉는 소리, 도장, 줄 긋기, 판 굴러 들어오는 소리, 테이프 쉬익, CD·USB 딸깍, 몽타주 휘익, 끝 화면 쿵.
# 사용: python3 trot_music.py  → aTR1_mix.wav
import numpy as np
import sound as S
from sound import SR, add, bp, lpf, hpf, mtof, rng
from sound6 import riser, impact, s_whoosh

DUR = 26.4; BEAT = 0.6; BAR = 2.4
N = int(DUR * SR)
def nm(s):
    n = {'C':0,'D':2,'E':4,'F':5,'G':7,'A':9,'B':11}[s[0]]; acc = 1 if '#' in s else 0
    return n + acc + 12 * (int(s[-1]) + 1)

def clar(m, dur, vel=1.0):                 # 클라리넷 같은 선율: 홀수 배음, 시작은 살짝 밑에서 끌어올림, 길면 떨림(꺾기)
    n = int((dur + 0.25) * SR); t = np.arange(n) / SR; f0 = mtof(m)
    scoop = 2 ** ((-0.45 * np.exp(-t / 0.05)) / 12)
    vib = 1 + 0.0065 * np.sin(2 * np.pi * 5.6 * t) * np.clip((t - 0.28) / 0.3, 0, 1)
    ph = 2 * np.pi * np.cumsum(f0 * scoop * vib) / SR
    x = np.sin(ph) + 0.42 * np.sin(3 * ph) + 0.22 * np.sin(5 * ph) + 0.1 * np.sin(7 * ph) + 0.12 * np.sin(2 * ph)
    e = np.minimum(1, t / 0.035) * np.clip((dur + 0.18 - t) / 0.18, 0, 1)
    return x * e * vel * 0.32
def reed(notes, dur, vel=1.0):              # 아코디언(두 리드가 살짝 어긋난 소리)
    n = int(dur * SR); t = np.arange(n) / SR; x = np.zeros(n)
    for m in notes:
        for dt in (-0.06, 0.06):
            ph = (mtof(m) * 2 ** (dt / 12) * t + rng.random()) % 1.0
            x += (2 * ph - 1)
    x = lpf(x, 2600) / len(notes)
    e = np.minimum(1, t / 0.04) * np.clip((dur - t) / 0.05, 0, 1)
    return x * e * vel * 0.3
def stab(notes, vel=1.0):                   # "짝": 짧게 끊는 화음(기타 + 리드)
    n = int(0.2 * SR); t = np.arange(n) / SR; x = np.zeros(n)
    for m in notes:
        f = mtof(m); x += np.sin(2 * np.pi * f * t) + 0.5 * np.sin(4 * np.pi * f * t) + 0.25 * np.sin(6 * np.pi * f * t)
    return x / len(notes) * np.exp(-t / 0.07) * vel * 0.5
def ubass(m, dur=0.5, vel=1.0):             # "쿵": 뜯는 베이스
    n = int(dur * SR); t = np.arange(n) / SR; f = mtof(m)
    x = np.sin(2 * np.pi * f * t) + 0.45 * np.sin(4 * np.pi * f * t) * np.exp(-t / 0.06) + 0.2 * np.sin(6 * np.pi * f * t) * np.exp(-t / 0.04)
    return x * np.exp(-t / 0.22) * np.minimum(1, t / 0.004) * vel * 0.7
def tkick():
    n = int(0.3 * SR); t = np.arange(n) / SR
    return np.tanh(np.sin(2 * np.pi * np.cumsum(50 + 90 * np.exp(-t / 0.03)) / SR) * np.exp(-t / 0.15) * 1.6)
def tsnare():
    n = int(0.2 * SR); t = np.arange(n) / SR
    return bp(rng.standard_normal(n), 1500, 7000) * np.exp(-t / 0.06) * 0.8 + np.sin(2 * np.pi * 200 * t) * np.exp(-t / 0.04) * 0.5
def that():
    n = int(0.05 * SR); t = np.arange(n) / SR
    return hpf(rng.standard_normal(n), 7000) * np.exp(-t / 0.012)

# 마디별 화음(가단조): 근음, "짝" 화음
AM = ('A2', 'E2', ['A3', 'C4', 'E4']); DM = ('D2', 'A2', ['D4', 'F4', 'A3']); E7 = ('E2', 'B1', ['G#3', 'B3', 'D4'])
CH = {0: [AM, AM], 1: [AM, AM], 2: [E7, AM], 3: [DM, DM], 4: [AM, AM], 5: [DM, DM], 6: [AM, AM], 7: [E7, E7], 8: [AM, AM], 9: [DM, E7], 10: [AM, AM]}
# 선율(직접 지음): (음, 박 길이)
MEL = [  # 1~8마디 2.4~21.6초
    ('E5',1.5),('F5',.5),('E5',1),('C5',1),
    ('B4',1),('C5',.5),('B4',.5),('A4',2),
    ('A4',.5),('B4',.5),('C5',1),('E5',1),('F5',1),
    ('E5',3),(None,1),
    ('F5',1),('E5',.5),('F5',.5),('A5',1),('F5',1),
    ('E5',1),('C5',1),('B4',1),('C5',1),
    ('B4',1.5),('A4',.5),('B4',1),('E4',1),
    ('A4',2),('C5',.5),('B4',.5),('C5',.5),('E5',.5),
    ('F5',1),('E5',1),('C5',1),('B4',1),     # 9마디 끝 화면
    ('A4',2.5)]

band = np.zeros((N + SR, 2))      # 악기(나중에 시대별로 소리를 바꿈)
drums = np.zeros((N + SR, 2))
# 1.2초 들머리: 아코디언이 미-라-시-도로 올라가며 1마디로
for i, m in enumerate(['E4', 'A4', 'B4', 'C5']):
    add(band, reed([nm(m)], 0.28, 0.9), 1.2 + i * 0.3, 0.8, pan=-0.1)
add(band, reed([nm('A3'), nm('E4')], 1.2, 0.5), 1.2, 0.5)
t = 2.4
for m, b in MEL:
    if m: add(band, clar(nm(m), b * BEAT), t, 1.0, pan=-0.05)
    t += b * BEAT
for bar in range(1, 10):
    t0 = bar * BAR
    for half in range(2):
        root, fifth, ch = CH[bar][half]
        for s in range(2):
            tb = t0 + half * 1.2 + s * BEAT
            add(band, ubass(nm(root if s == 0 else fifth)), tb, 0.9)
            add(band, stab([nm(x) for x in ch]), tb + BEAT / 2, 0.55, pan=0.25)
        add(band, reed([nm(x) - 12 for x in ch], 1.2, 0.35), t0 + half * 1.2, 0.35, pan=0.15)
# 끝: 24초 "짠" — 화음 크게 한 번, 길게 울림
add(band, reed([nm('A3'), nm('C4'), nm('E4'), nm('A4')], 2.2, 1.0), 24.0, 0.6)
add(band, ubass(nm('A1'), 1.6, 1.2), 24.0, 1.0)
add(band, stab([nm('A4'), nm('C5'), nm('E5')], 1.3), 24.0, 0.8)
# 드럼: 18.6초(USB) 작은 채움 → 19.2초부터 쿵짝
for r in range(4): add(drums, tsnare(), 18.6 + r * 0.15, 0.25 + 0.1 * r, pan=0.1)
K, SN, HH = tkick(), tsnare(), that()
tb = 19.2
while tb < 24.0 - 0.01:
    add(drums, K, tb, 0.9); add(drums, SN, tb + 0.3, 0.45, pan=-0.05)
    add(drums, HH, tb, 0.12, pan=0.3); add(drums, HH, tb + 0.3, 0.18, pan=0.3)
    tb += BEAT
add(drums, K, 24.0, 1.0); add(drums, SN, 24.0, 0.6)

band = band[:N]; drums = drums[:N]
mono = band.mean(axis=1)
# 유성기판 소리: 좁은 대역 + 살짝 찌그러짐 + 지직 + 판 도는 웅웅
sp = bp(mono, 330, 3100, 2); sp = np.tanh(sp * 2.2) / 2.2; sp = bp(sp, 300, 3000, 4) * 1.15
cr = S.crackle(DUR, 2.2)[:N, 0] * 0.9
rumble = lpf(rng.standard_normal(N), 60) * 0.25 + np.sin(2 * np.pi * 1.3 * np.arange(N) / SR) * 0.0
SPv = np.stack([sp, sp], 1)
CRv = np.stack([cr + rumble, np.roll(cr, 29) + rumble], 1)
# 테이프 소리: 높은 소리 깎고 흔들림 + 쉬익
tt = np.arange(N) / SR
dl = 0.0015 + 0.0009 * np.sin(2 * np.pi * 0.9 * tt)
src = np.clip(tt - dl, 0, None) * SR
TPv = np.stack([lpf(np.interp(src, np.arange(N), band[:, c]), 5200) for c in (0, 1)], 1)
hiss = hpf(rng.standard_normal(N), 3000) * 0.012
# 맑은 소리: 넓게 + 잔향
CLv = band.copy()
for d, g in [(0.053, 0.25), (0.097, 0.18), (0.149, 0.13), (0.23, 0.08)]:
    k = int(d * SR); CLv[k:, 0] += band[:-k, 1] * g; CLv[k:, 1] += band[:-k, 0] * g
def seg(a, z, fade=0.03):   # a~z초 구간 가중치(경계는 짧게 섞음)
    w = np.clip((tt - a) / fade + 0.5, 0, 1) * np.clip((z - tt) / fade + 0.5, 0, 1); return w[:, None]
w_sp, w_tp, w_cl = seg(0, 17.4), seg(17.4, 18.0), seg(18.0, DUR + 1)
crack_env = (np.clip((tt - 0.72) / 0.05, 0, 1) * np.clip((17.45 - tt) / 0.08, 0, 1))[:, None]
mus = SPv * w_sp * 1.25 + TPv * w_tp * 0.95 + CLv * w_cl * 0.9 + CRv * crack_env * 0.55
mus += np.stack([hiss, np.roll(hiss, 17)], 1) * seg(17.4, 18.0)
# 판이 돌기 전(0~0.72초)은 소리 없음 — 톤암 내려앉은 뒤부터
mus *= np.clip((tt - 0.7) / 0.04, 0, 1)[:, None]
mus += drums * 0.75

fx = np.zeros((N, 2))
def thump(amp=1.0):          # 톤암 바늘 내려앉는 소리
    n = int(0.25 * SR); t = np.arange(n) / SR
    return (np.sin(2 * np.pi * np.cumsum(60 + 50 * np.exp(-t / 0.02)) / SR) * np.exp(-t / 0.07) + bp(rng.standard_normal(n), 800, 4000) * np.exp(-t / 0.01) * 0.6) * amp
def click(f=3000):
    n = int(0.04 * SR); t = np.arange(n) / SR
    return bp(rng.standard_normal(n), f * 0.6, f * 1.6) * np.exp(-t / 0.006) + np.sin(2 * np.pi * f / 3 * t) * np.exp(-t / 0.01) * 0.4
def scratch(d=0.35):         # 붓 줄 긋는 소리
    n = int(d * SR); t = np.arange(n) / SR
    return bp(rng.standard_normal(n), 900, 5000) * np.sin(np.pi * t / d) ** 0.7 * 0.6
add(fx, S.s_slide(), 0.02, 0.35, pan=-0.2); add(fx, s_whoosh(0.5), 0.05, 0.2)   # 판 내려놓기
add(fx, thump(), 0.72, 0.9)
for st in (2.95, 8.55, 12.55): add(fx, S.s_stamp(), st - 0.01, 0.9)
add(fx, scratch(), 8.2, 0.5, pan=0.2)
for c in (2.4, 7.2, 12.0): add(fx, S.s_slide(), c - 0.17, 0.4, pan=0.2)
for c in (2.4, 12.0): add(fx, s_whoosh(0.8), c, 0.25, pan=(0.4 if c < 5 else -0.4))
add(fx, S.s_slide(), 16.63, 0.4); add(fx, click(1800), 17.4, 0.35); add(fx, click(4200), 18.0, 0.45); add(fx, click(2600), 18.6, 0.5)
for c in (19.2, 19.8, 20.4, 21.0): add(fx, s_whoosh(0.18), c - 0.06, 0.35, pan=0.2); add(fx, S.s_stamp(), c, 0.3)
r = riser(1.3); add(fx, r, 21.6 - len(r) / SR, 0.3)
add(fx, impact(), 21.595, 0.75)

S.save('aTR1_mix.wav', S.finish(mus * 0.9 + fx * 0.7, DUR, 0.85))
print('aTR1_mix.wav ok')
