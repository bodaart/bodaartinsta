# 트로트 옛날 이야기 1편(유성기판 한 장) 실제 제작 사진 준비 → tr1/ (mg_prep9.py 복사, sel 만 바꾸고 .png 원본을 .jpg 로 바꿔 둔 폴더도 읽게 함)
# 사진은 홈페이지 포트폴리오 번호(idx)와 imgs 사진 번호로 고른다. 보다코드 카드는 찾아서 흐리게.
# 사용: docs/pf_src 에서 python3 ../reels_src/tr_prep1.py <사진폴더> ../reels_src/tr1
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
# 매체 바뀜(CD·USB)과 몽타주에 쓰는 실제 트로트 음반 — 디지팩·LP 모양·정당·병원 이름 보이는 것은 뺌
sel = {'v3': (98, 1), 'v4': (1, 0),       # 트로트 명곡 베스트 2CD(열린 케이스) · 트로트 매대형 스틱 USB
       'm1': (6, 2), 'm2': (24, 2), 'm3': (53, 0), 'm4': (55, 0)}   # 송대관 카드 USB · 조명섭 2집 · 박지현 미니 1집 · 이찬원 미니 2집 스페셜
os.makedirs(OUT, exist_ok=True)
dims = {}
for k, (i, j, *cr) in sel.items():
    f = nm(pf[i].get('imgs', [])[j])
    if not os.path.exists(os.path.join(SRC, f)): f = f.rsplit('.', 1)[0] + '.jpg'   # .png 원본은 .jpg 로 바꿔 둠
    im = Image.open(os.path.join(SRC, f)).convert('RGB')
    for (x0, y0, x1, y1) in codes(os.path.join(SRC, f)):
        box = (int(x0), int(y0), int(x1), int(y1)); im.paste(im.crop(box).filter(ImageFilter.GaussianBlur(28)), box)
    if cr:                                   # 세로 사진은 (x0,y0,x1,y1) 비율로 잘라 가로로
        x0, y0, x1, y1 = cr[0]; im = im.crop((int(x0*im.width), int(y0*im.height), int(x1*im.width), int(y1*im.height)))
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
