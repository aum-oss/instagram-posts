import cv2, numpy as np, glob, os
SP = 12.0
def manga(img, lift=1.0):
    h, w = img.shape[:2]
    b, g, r = [x.astype(np.int16) for x in cv2.split(img)]
    red = (r > 150) & (g < 90) & (b < 90)
    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY).astype(np.float32) / 255
    gray = np.clip(gray ** (0.75 / lift) * 1.08, 0, 1)
    sm = cv2.GaussianBlur(gray, (0, 0), 1.5)
    yy, xx = np.mgrid[0:h, 0:w].astype(np.float32)
    c = s = np.float32(np.sqrt(0.5))
    u = (xx * c + yy * s) % SP - SP / 2; v = (-xx * s + yy * c) % SP - SP / 2
    d = np.sqrt(u * u + v * v)
    Z = cv2.resize(sm, (w // 8, h // 8)).reshape(-1, 1).astype(np.float32)
    _, lab, cen = cv2.kmeans(Z, 3, None, (cv2.TERM_CRITERIA_EPS + cv2.TERM_CRITERIA_MAX_ITER, 30, 0.001), 4, cv2.KMEANS_PP_CENTERS)
    cen = np.sort(cen.ravel())
    tb, tw = (cen[0] + cen[1]) / 2, (cen[1] + cen[2]) / 2
    ink = np.zeros((h, w), bool)
    ink |= (sm < tw) & (d < 2.6)
    ink |= sm < tb
    e = cv2.Canny((cv2.GaussianBlur(gray, (5, 5), 0) * 255).astype(np.uint8), 25, 70)
    e = cv2.dilate(e, np.ones((3, 3), np.uint8)) > 0
    out = np.full((h, w, 3), 246, np.uint8)
    out[ink] = (22, 22, 22); out[e] = (0, 0, 0)
    redm = cv2.dilate(red.astype(np.uint8), np.ones((3, 3), np.uint8)) > 0
    out[redm] = (36, 40, 224)
    return out
PCT = {'hook': (45, 80), 'canyon': (40, 75), 'found': (40, 78), 'battery': (30, 70), 'surface': (22, 62), 'dive': (25, 65), 'search': (22, 62), 'pier': (22, 62), 'vessel': (22, 62), 'sonar': (10, 75)}
NAME = ['']
LIFT = {'hook': 1.5, 'canyon': 1.5, 'found': 1.5, 'battery': 1.3, 'dive': 1.0}
os.makedirs('src', exist_ok=True)
for f in sorted(glob.glob('raw/*.png')):
    n = os.path.basename(f)[:-4]; NAME[0] = n
    cv2.imwrite('src/%s.png' % n, manga(cv2.imread(f), LIFT.get(n, 1.0)))
