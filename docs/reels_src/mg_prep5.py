# 포트폴리오 모션그래픽 5편(종이로만 만든 앨범 · 친환경) 사진 준비 → mg5/
# mg_prep4.py 와 같은 처리. 다른 점: week*.json 에 없는 포트폴리오도 쓰려고 site_content.json 의 포트폴리오 번호(idx)와 사진 번호로 고른다.
# 사진은 홈페이지(new.bodacd.co.kr/api/public/site-media/…)에서 받은 원본 폴더를 넘긴다. 보다코드 카드는 사진에서 찾아 흐리게 한다(week*.json 의 blur 상자는 이 원본 크기와 안 맞아서 안 씀).
# 사용: docs/pf_src 에서 python3 ../reels_src/mg_prep5.py <사진폴더> ../reels_src/mg5
import json, os, sys, glob
from PIL import Image, ImageFilter, ImageEnhance
SRC, OUT = sys.argv[1], sys.argv[2]
pf = json.load(open('site_content.json'))['portfolio']
blur = {}
for f in ['day1.json'] + sorted(glob.glob('week*.json')):
    if 'queue' in f: continue
    for p in json.load(open(f)):
        for ph in p['photos']:
            if ph.get('blur'): blur[ph['f']] = ph['blur']
nm = lambda u: u.rsplit('/', 1)[-1]
import cv2
def codes(path):                      # 사진 속 보다코드 카드는 찍어서 쓸 수 없게 흐리게(week8.py 와 같은 범위)
    im = cv2.imread(path); H, W = im.shape[:2]; out = []
    for D in (cv2.QRCodeDetector(), cv2.QRCodeDetectorAruco()):
        try: ok, pts = D.detectMulti(im)
        except Exception: ok, pts = False, None
        if ok and pts is not None:
            for q in pts:
                x0, y0, x1, y1 = q[:, 0].min(), q[:, 1].min(), q[:, 0].max(), q[:, 1].max(); w, h = x1-x0, y1-y0
                out.append([int(max(0, x0-.35*w)), int(max(0, y0-.35*h)), int(min(W, x1+.35*w)), int(min(H, y1+.75*h))])
    return out
# 5편 선택(키: 홈페이지 포트폴리오 번호, 사진 번호) — 1~4편에 쓴 사진, 디지팩·LP 모양·정당·병원 이름 보이는 것은 뺌
sel = {'a1': (157, 1), 'a2': (157, 2),      # 이찬원 정규 1집 ONE · 골판지 친환경 패키지
       'b1': (159, 3), 'b2': (159, 5),      # 조명섭 2집 · 종이 보드 트레이 앨범
       'c1': (89, 0), 'c2': (89, 4),        # G.URBAN · 4단 종이케이스
       'm1': (48, 2), 'm2': (99, 3), 'm3': (103, 1), 'm4': (93, 2)}   # 박지현 VOICE 보다코드 · 크라프트 서랍형 · 군조 2단 · 나다 4단
os.makedirs(OUT, exist_ok=True)
dims = {}
for k, (i, j) in sel.items():
    f = nm(([pf[i]['img']] + pf[i].get('imgs', []))[j])
    im = Image.open(os.path.join(SRC, f)).convert('RGB')
    for (x0, y0, x1, y1) in codes(os.path.join(SRC, f)):
        box = (int(x0), int(y0), int(x1), int(y1)); im.paste(im.crop(box).filter(ImageFilter.GaussianBlur(28)), box)
    im2 = im.copy()
    if im2.width < 900:
        im2 = im2.resize((im2.width*2, im2.height*2), Image.LANCZOS).filter(ImageFilter.UnsharpMask(2, 60, 2))
    im2.thumbnail((1500, 1500)); im2.save(f'{OUT}/{k}.jpg', quality=92); dims[k] = list(im2.size)
    W, H = 1080, 1920; s = max(W/im.width, H/im.height); bg = im.resize((int(im.width*s)+1, int(im.height*s)+1))
    l = (bg.width-W)//2; tp = (bg.height-H)//2
    bg = bg.crop((l, tp, l+W, tp+H)).resize((540, 960)).filter(ImageFilter.GaussianBlur(26))
    mean = sum(bg.convert('L').getdata()) / (540*960)            # 흰 배경 사진은 더 어둡게
    bg = ImageEnhance.Color(ImageEnhance.Brightness(bg).enhance(min(0.42, 48/max(mean, 1)))).enhance(1.1)
    bg.resize((1080, 1920)).save(f'{OUT}/{k}_bg.jpg', quality=85)
    print(k, i, j, f, im.size, '->', im2.size)
print(json.dumps(dims))
