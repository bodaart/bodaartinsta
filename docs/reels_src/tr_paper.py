# 트로트 옛날 이야기용 누런 종이 배경 한 장(tr1/paper.jpg). 한 번만 만든다.
import numpy as np, cv2, sys
out = sys.argv[1] if len(sys.argv) > 1 else 'tr1/paper.jpg'
W, H = 1080, 1920; r = np.random.default_rng(7)
base = np.array([196, 222, 236], np.float32)          # BGR, 누런 미색
low = cv2.GaussianBlur(r.normal(0, 1, (H//8, W//8)).astype(np.float32), (0, 0), 6)
low = cv2.resize(low, (W, H), interpolation=cv2.INTER_CUBIC); low /= np.abs(low).max()
mid = cv2.GaussianBlur(r.normal(0, 1, (H//2, W//2)).astype(np.float32), (0, 0), 1.5)
mid = cv2.resize(mid, (W, H)); mid /= np.abs(mid).max()
img = np.ones((H, W, 3), np.float32) * base
img += (low * 9 + mid * 4)[..., None] * np.array([1.0, 0.95, 0.85], np.float32)
img += r.normal(0, 3.2, (H, W, 1)).astype(np.float32)
fib = np.zeros((H, W), np.uint8)                       # 종이 섬유
for _ in range(900):
    x, y = r.integers(0, W), r.integers(0, H); a = r.random() * np.pi; l = r.integers(10, 46)
    cv2.line(fib, (int(x), int(y)), (int(x + np.cos(a) * l), int(y + np.sin(a) * l)), int(r.integers(30, 90)), 1, cv2.LINE_AA)
fib = cv2.GaussianBlur(fib, (0, 0), 0.6).astype(np.float32) / 255
img -= fib[..., None] * np.array([14, 20, 22], np.float32)
for _ in range(26):                                     # 오래된 종이 얼룩
    x, y = r.integers(0, W), r.integers(0, H); rad = int(r.integers(6, 40))
    m = np.zeros((H, W), np.float32); cv2.circle(m, (int(x), int(y)), rad, 1.0, -1, cv2.LINE_AA)
    m = cv2.GaussianBlur(m, (0, 0), rad * 0.6) * r.uniform(0.15, 0.5)
    img -= m[..., None] * np.array([40, 30, 14], np.float32)
yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
v = ((xx - W/2) / (W*0.62))**2 + ((yy - H*0.47) / (H*0.6))**2
img *= (1 - np.clip(v - 0.35, 0, 1)[..., None] * np.array([0.42, 0.34, 0.24], np.float32))
cv2.imwrite(out, np.clip(img, 0, 255).astype(np.uint8), [cv2.IMWRITE_JPEG_QUALITY, 90])
print(out)
