import numpy as np, cv2, cairocffi as cairo, json, math, sys, subprocess, os
W, H, FPS = 1080, 1920, 30
D = '/home/claude/cooper/'
NAMES = 'door storm plane note case money takeoff forest boy file'.split()
SRC = {n: cv2.imread(D + 'cv/' + n + '.png') for n in NAMES}
TM = json.load(open(D + 'timing.json')); WD = json.load(open(D + 'words.json'))
TOTAL = TM['total']; SP = TM['speech']
RED = (0.90, 0.13, 0.12); YEL = (1.0, 0.83, 0.0)

def ease(x):
    x = min(max(x, 0.0), 1.0); return x * x * (3 - 2 * x)
def lerp(a, b, x): return a + (b - a) * x

# ---------- shots: (t0, t1, img, (cx,cy,sw) start, end, opts) ----------
C = 768
S = []
def shot(t0, t1, img, c0, c1, **o): S.append(dict(t0=t0, t1=t1, img=img, c0=c0, c1=c1, o=o))
CLIP = D + 'clip/clip.mp4'
HAVE = os.path.exists(CLIP)
CF = []
if HAVE:
    cap = cv2.VideoCapture(CLIP); CFPS = cap.get(cv2.CAP_PROP_FPS) or 24
    while True:
        ok, f = cap.read()
        if not ok: break
        CF.append(f)
def clip_shot(t0, t1, v0, v1, fb, c0, c1, **o):
    if HAVE: S.append(dict(t0=t0, t1=t1, img=None, clip=(v0, v1), c0=(0,0,1), c1=(0,0,1), o=o))
    else: shot(t0, t1, fb, c0, c1, punch=o.get('flash', False), **o)
shot(0, 6.5, 'door', (C, 1500, 1536), (C, 1560, 1400))
shot(6.5, 12.4, 'storm', (C, 1400, 1300), (C, 1200, 1050), flash=True, punch=True, shake=1)
shot(12.4, 18.9, 'plane', (C, 1500, 1536), (C, 1350, 1200))
shot(18.9, 21.3, 'note', (C, 1300, 1300), (C, 1250, 1050))
shot(21.3, 27.5, 'case', (C, 1500, 1536), (C, 1600, 1050))
shot(27.5, 32.2, 'storm', (C, 1500, 1536), (C, 1500, 1300))
shot(32.2, 37.1, 'money', (C, 1100, 1300), (C, 1000, 1100), flash=True, punch=True)
shot(37.1, 43.6, 'money', (C, 2000, 1300), (C, 2100, 1050))
shot(43.6, 50.6, 'takeoff', (C, 1400, 1536), (C, 1200, 1200), shake=2)
shot(50.6, 55.6, 'door', (C, 1300, 1200), (C, 1400, 900), shake=2)
shot(55.6, 60.7, 'forest', (C, 1300, 1536), (C, 1500, 1200))
shot(60.7, 67.8, 'boy', (C, 1400, 1536), (C, 1500, 1250), flash=True, punch=True)
shot(67.8, 70.2, 'boy', (C, 2050, 1000), (C, 2100, 850))
shot(70.2, 77.5, 'file', (C, 1500, 1536), (950, 1600, 1100))
shot(77.5, TOTAL + 0.1, 'door', (C, 1250, 1050), (C, 1500, 1536))

FX = [
 ('title', 0.02, 6.4, dict(lines=['SEQUESTROU UM AVIÃO', 'E SUMIU NO CÉU'], y=40, red=True)),
 ('stamp', 9.0, 12.4, dict(text='CASO NÃO RESOLVIDO', y=1180, rot=-5)),
 ('chip', 12.6, 18.9, dict(text='24/11/1971 · EUA', y=230)),
 ('chip', 17.6, 18.9, dict(text='PORTLAND - SEATTLE', y=340)),
 ('chip', 19.4, 21.3, dict(text='UM BILHETE PRA AEROMOÇA', y=230)),
 ('stamp', 22.1, 23.7, dict(text='TEM UMA BOMBA', y=1225, rot=-5)),
 ('chip', 24.3, 27.5, dict(text='O QUE ELE PEDIU?', y=230, red=True)),
 ('card', 27.6, 32.2, dict(lines=['MANDA PRA QUEM', 'AMA MISTÉRIO'], y=600)),
 ('card', 29.8, 32.2, dict(lines=['E SEGUE O PERFIL'], y=900, nobg=True, red=True)),
 ('chip', 32.6, 37.1, dict(text='US$ 200 MIL EM NOTAS DE 20', y=230)),
 ('chip', 34.2, 37.1, dict(text='E 4 PARAQUEDAS', y=340, red=True)),
 ('chip', 37.6, 43.6, dict(text='PARECIA QUE IA LEVAR UM REFÉM', y=230)),
 ('chip', 40.4, 43.6, dict(text='NINGUÉM ARRISCARIA SABOTAR', y=340, red=True)),
 ('chip', 45.2, 50.6, dict(text='SOLTOU OS PASSAGEIROS', y=230)),
 ('chip', 47.2, 50.6, dict(text='FICOU COM O DINHEIRO', y=340)),
 ('chip', 49.0, 50.6, dict(text='DECOLOU DE NOVO', y=450, red=True)),
 ('chip', 50.8, 55.6, dict(text='NO ESCURO, DEBAIXO DE CHUVA', y=230)),
 ('stamp', 54.5, 55.6, dict(text='PULOU', y=1180, rot=-5)),
 ('chip', 55.8, 60.7, dict(text='NINGUÉM VIU ELE CAIR', y=230)),
 ('chip', 57.5, 60.7, dict(text='9 ANOS DEPOIS...', y=340, red=True)),
 ('chip', 61.0, 67.8, dict(text='1980 · MENINO DE 8 ANOS', y=230)),
 ('chip', 64.6, 70.2, dict(text='US$ 5.800 DO RESGATE', y=340, red=True)),
 ('chip', 70.5, 77.5, dict(text='O RESTO NUNCA APARECEU', y=230)),
 ('chip', 73.4, 77.5, dict(text='"D.B." FOI ERRO DE UM JORNAL', y=340, red=True)),
]

# ---------- captions ----------
CH = []
for si, ws in enumerate(WD):
    s0 = SP[si][0]; cur = []
    ws = [(w, max(a, s0 - 0.05), max(b, s0)) for w, a, b in ws]
    for k, (w, a, b) in enumerate(ws):
        cur.append((w, a, b))
        if len(cur) >= 3 or w[-1] in '.,:?!' or k == len(ws) - 1:
            CH.append(cur); cur = []
for i, c in enumerate(CH):
    nxt = CH[i + 1][0][1] if i + 1 < len(CH) else c[-1][2] + 1
    CH[i] = (c[0][1], min(nxt, c[-1][2] + 0.8), c)

# ---------- precomputed layers ----------
yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
r = np.sqrt(((xx - W / 2) / (W * 0.62)) ** 2 + ((yy - H / 2) / (H * 0.62)) ** 2)
VIG = np.clip(255 * (1 - 0.55 * np.clip(r - 0.45, 0, 1) ** 1.4), 0, 255).astype(np.uint8)
VIG = cv2.merge([VIG] * 3)
# bottom gradient behind captions (darkens lower third slightly)
g = np.clip((yy - 1150) / 500, 0, 1) * (1 - np.clip((yy - 1750) / 170, 0, 1))
GRAD = cv2.merge([(255 * (1 - 0.35 * g)).astype(np.uint8)] * 3)
rng = np.random.default_rng(7)
GR = []
for k in range(8):
    n = rng.normal(0, 7, (H // 2, W // 2)).astype(np.float32)
    n = cv2.resize(n, (W, H), interpolation=cv2.INTER_LINEAR)
    GR.append((np.clip(n, 0, 60).astype(np.uint8), np.clip(-n, 0, 60).astype(np.uint8)))
GR = [(cv2.merge([p] * 3), cv2.merge([q] * 3)) for p, q in GR]

def crop(img, cx, cy, sw):
    ih, iw = img.shape[:2]
    sw = min(sw, iw); sh = sw * H / W
    if sh > ih: sh = ih; sw = sh * W / H
    cx = min(max(cx, sw / 2), iw - sw / 2); cy = min(max(cy, sh / 2), ih - sh / 2)
    s = sw / W
    M = np.float32([[s, 0, cx - sw / 2], [0, s, cy - sh / 2]])
    return cv2.warpAffine(img, M, (W, H), flags=cv2.INTER_LINEAR | cv2.WARP_INVERSE_MAP, borderMode=cv2.BORDER_REFLECT)

def shot_img(sh, t):
    if sh.get('clip'):
        v0, v1 = sh['clip']; x = (t - sh['t0']) / (sh['t1'] - sh['t0'])
        k = int(min(len(CF) - 1, max(0, (v0 + (v1 - v0) * x) * CFPS)))
        f = cv2.resize(CF[k], (W, H), interpolation=cv2.INTER_CUBIC)
        if sh['o'].get('flash') and t - sh['t0'] < 0.35:
            z = 1 / lerp(1.15, 1.0, 1 - (1 - (t - sh['t0']) / 0.35) ** 3)
            f = crop(f, W / 2, H / 2, W * z) if False else cv2.resize(f[int(H*(1-z)/2):H-int(H*(1-z)/2), int(W*(1-z)/2):W-int(W*(1-z)/2)], (W, H))
        return f
    o = sh['o']; x = ease((t - sh['t0']) / (sh['t1'] - sh['t0']))
    c = [lerp(a, b, x) for a, b in zip(sh['c0'], sh['c1'])]
    if o.get('punch'):
        k = (t - sh['t0']) / 0.35
        if k < 1: c[2] *= lerp(0.80, 1.0, 1 - (1 - k) ** 3) ** -1 if False else 1 / lerp(1.25, 1.0, 1 - (1 - k) ** 3)
    if o.get('shake'):
        a = o['shake'] * 1.5
        c[0] += a * math.sin(t * 9.1) + a * 0.5 * math.sin(t * 23); c[1] += a * math.cos(t * 7.3)
    return crop(SRC[sh['img']], *c)

# ---------- cairo text ----------
def font(ctx, size, face='Anton'):
    ctx.select_font_face(face, cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_NORMAL); ctx.set_font_size(size)
def ext(ctx, s): return ctx.text_extents(s)

def appear(t, t0, d=0.25): return ease((t - t0) / d)

def draw_fx(ctx, kind, t, t0, t1, p):
    a = (1 if t0 == 0 else appear(t, t0)) * (1 - appear(t, t1 - 0.2, 0.2))
    if a <= 0: return
    ctx.save()
    if kind == 'title':
        size = 92; font(ctx, size); lh = size * 1.12
        for i, l in enumerate(p['lines']):
            e = ext(ctx, l); x = (W - e[4]) / 2; y = p['y'] + i * lh + (1 - a) * 30 + 70
            ctx.move_to(x, y); ctx.text_path(l)
            ctx.set_line_join(cairo.LINE_JOIN_ROUND); ctx.set_source_rgba(0, 0, 0, a); ctx.set_line_width(14); ctx.stroke_preserve()
            col = RED if (p.get('red') and i == 1) else (1, 1, 1)
            ctx.set_source_rgba(*col, a); ctx.fill()
    elif kind == 'chip':
        size = 56; font(ctx, size, 'Bebas Neue'); e = ext(ctx, p['text'])
        w = e[4] + 60; h = 84; x = 60 - (1 - a) * 80; y = p['y']
        ctx.rectangle(x, y, w, h); ctx.set_source_rgba(0.05, 0.06, 0.08, 0.78 * a); ctx.fill()
        ctx.rectangle(x, y, 10, h); ctx.set_source_rgba(*(RED if p.get('red') else YEL), a); ctx.fill()
        ctx.move_to(x + 34, y + h / 2 + 20); ctx.set_source_rgba(1, 1, 1, a); ctx.show_text(p['text'])
    elif kind == 'quote':
        font(ctx, 46, 'Bebas Neue'); e1 = ext(ctx, p['tag'])
        font(ctx, 84); e2 = ext(ctx, p['text'])
        w = max(e2[4], e1[4]) + 80; x = (W - w) / 2; y = p['y'] + (1 - a) * 30
        ctx.rectangle(x, y, w, 190); ctx.set_source_rgba(0.05, 0.06, 0.08, 0.8 * a); ctx.fill()
        ctx.rectangle(x, y, w, 8); ctx.set_source_rgba(*YEL, a); ctx.fill()
        font(ctx, 46, 'Bebas Neue'); ctx.set_source_rgba(*YEL, a); ctx.move_to(x + 40, y + 62); ctx.show_text(p['tag'])
        font(ctx, 84); ctx.set_source_rgba(1, 1, 1, a); ctx.move_to(x + 40, y + 160); ctx.show_text(p['text'])
    elif kind == 'stamp':
        k = (t - t0) / 0.22
        s = lerp(1.35, 1.0, ease(k)) if k < 1 else 1.0
        size = 104; font(ctx, size); e = ext(ctx, p['text'])
        w, h = e[4] + 70, size * 1.45
        if w > W - 100: sc = (W - 100) / w
        else: sc = 1
        z = min(s * sc, (W - 40) / w); ctx.translate(W / 2, p['y']); ctx.rotate(math.radians(p['rot'])); ctx.scale(z, z)
        al = min(1, k) if k > 0 else 0
        ctx.rectangle(-w / 2, -h / 2, w, h); ctx.set_source_rgba(0, 0, 0, 0.45 * al); ctx.fill()
        ctx.rectangle(-w / 2, -h / 2, w, h); ctx.set_source_rgba(*RED, al); ctx.set_line_width(12); ctx.stroke()
        ctx.move_to(-e[4] / 2, size * 0.36); ctx.set_source_rgba(*RED, al); ctx.show_text(p['text'])
    elif kind == 'card':
        size = 110; font(ctx, size); lh = size * 1.1
        if not p.get('nobg'):
            ctx.rectangle(0, 0, W, H); ctx.set_source_rgba(0, 0, 0, 0.35 * a); ctx.fill()
        k = (t - t0) / 0.3; s = lerp(1.15, 1.0, ease(k))
        ctx.translate(W / 2, p['y']); ctx.scale(s, s)
        for i, l in enumerate(p['lines']):
            e = ext(ctx, l); y = (i - (len(p['lines']) - 1) / 2) * lh + size * 0.36
            ctx.move_to(-e[4] / 2, y); ctx.text_path(l)
            ctx.set_line_join(cairo.LINE_JOIN_ROUND); ctx.set_source_rgba(0, 0, 0, a); ctx.set_line_width(16); ctx.stroke_preserve()
            ctx.set_source_rgba(*(RED if p.get('red') else (1, 1, 1)), a); ctx.fill()
    elif kind == 'digits':
        size = 300; font(ctx, size); full = ext(ctx, p['text'])
        bw = full[4] + 120; bh = 380; x0 = (W - bw) / 2; y0 = p['y'] - bh / 2
        ctx.rectangle(x0, y0, bw, bh); ctx.set_source_rgba(0.04, 0.05, 0.07, 0.82 * a); ctx.fill()
        ctx.rectangle(x0, y0, bw, 10); ctx.set_source_rgba(*YEL, a); ctx.fill()
        x = (W - full[4]) / 2 - full[0]
        for ch, tc in zip(p['text'], p['times']):
            e = ext(ctx, ch); k = (t - tc) / 0.18
            if k > 0:
                al = min(1, k) * a; s = lerp(1.4, 1.0, ease(k))
                ctx.save(); ctx.translate(x + e[4] / 2, p['y']); ctx.scale(s, s)
                ctx.move_to(-e[4] / 2 - e[0], size * 0.36); ctx.text_path(ch)
                ctx.set_source_rgba(1, 1, 1, al); ctx.fill(); ctx.restore()
            x += e[4] + 18
    elif kind == 'dir':
        col = YEL if p['col'] == 'yel' else RED
        k = (t - t0) / 0.25; s = lerp(1.25, 1.0, ease(k))
        bw, bh = 860, 250; ctx.translate(W / 2, p['y']); ctx.scale(s, s)
        ctx.rectangle(-bw / 2, -bh / 2, bw, bh); ctx.set_source_rgba(0.04, 0.05, 0.07, 0.82 * a); ctx.fill()
        ctx.rectangle(-bw / 2, -bh / 2, 12, bh); ctx.set_source_rgba(*col, a); ctx.fill()
        font(ctx, 170); e = ext(ctx, p['num']); ctx.move_to(-bw / 2 + 50, 62); ctx.set_source_rgba(1, 1, 1, a); ctx.show_text(p['num'])
        # arrow
        ctx.save(); ctx.translate(-bw / 2 + 50 + e[4] + 95, 0); ctx.rotate(math.radians(p['ang']))
        ctx.move_to(0, -70); ctx.line_to(48, -10); ctx.line_to(17, -10); ctx.line_to(17, 70); ctx.line_to(-17, 70); ctx.line_to(-17, -10); ctx.line_to(-48, -10); ctx.close_path()
        ctx.set_source_rgba(*col, a); ctx.fill(); ctx.restore()
        font(ctx, 120); e2 = ext(ctx, p['word']); ctx.move_to(bw / 2 - 45 - e2[4], 44); ctx.set_source_rgba(*col, a); ctx.show_text(p['word'])
    ctx.restore()

def draw_caption(ctx, t, sh):
    if sh['o'].get('nocap') or t >= 999: return
    for c0, c1, ws in CH:
        if c0 <= t < c1: break
    else: return
    size = 76; font(ctx, size, 'Montserrat')
    ctx.select_font_face('Montserrat', cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD)
    words = [w.upper() for w, _, _ in ws]
    def meas():
        sp = ext(ctx, ' ')[4] + 4; wd = [ext(ctx, w)[4] for w in words]
        return sp, wd, sum(wd) + sp * (len(words) - 1)
    sp, wd, tw = meas()
    if tw > W - 120:
        size = size * (W - 120) / tw; ctx.set_font_size(size); sp, wd, tw = meas()
    s = lerp(0.85, 1.0, ease((t - c0) / 0.15))
    ctx.save(); ctx.translate(W / 2, 1400); ctx.scale(s, s)
    x = -tw / 2
    act = max([j for j, (w, a, b) in enumerate(ws) if a <= t] or [-1])
    for j, ((w, a, b), txt, d) in enumerate(zip(ws, words, wd)):
        ctx.move_to(x, size * 0.36); ctx.text_path(txt)
        ctx.set_line_join(cairo.LINE_JOIN_ROUND); ctx.set_source_rgb(0, 0, 0); ctx.set_line_width(13); ctx.stroke_preserve()
        ctx.set_source_rgb(*(YEL if j == act else (1, 1, 1))); ctx.fill()
        x += d + sp
    ctx.restore()

def frame(i):
    t = i / FPS
    k = next(j for j, s in enumerate(S) if s['t0'] <= t < s['t1'] or j == len(S) - 1)
    sh = S[k]
    img = shot_img(sh, t)
    # soft dissolve from previous shot (non-flash cuts)
    if k > 0 and not sh['o'].get('flash') and t - sh['t0'] < 0.3:
        prev = shot_img(S[k - 1], t); x = ease((t - sh['t0']) / 0.3)
        img = cv2.addWeighted(prev, 1 - x, img, x, 0)
    img = cv2.multiply(img, VIG, scale=1 / 255)
    img = cv2.multiply(img, GRAD, scale=1 / 255)
    gp, gn = GR[i % 8]; img = cv2.subtract(cv2.add(img, gp), gn)
    if sh['o'].get('flash') and t - sh['t0'] < 0.18:
        a = 0.85 * (1 - (t - sh['t0']) / 0.18)
        img = cv2.addWeighted(img, 1 - a, np.full_like(img, 255), a, 0)
    bgra = cv2.cvtColor(img, cv2.COLOR_BGR2BGRA)
    surf = cairo.ImageSurface.create_for_data(memoryview(bgra.reshape(-1)), cairo.FORMAT_ARGB32, W, H, W * 4)
    ctx = cairo.Context(surf)
    if True:
        for kind, f0, f1, p in FX:
            if f0 <= t < f1: draw_fx(ctx, kind, t, f0, f1, p)
        draw_caption(ctx, t, sh)
    surf.flush()
    return bgra

if __name__ == '__main__':
    if sys.argv[1] == 'still':
        for ts in sys.argv[2].split(','):
            cv2.imwrite(D + f'prev/s_{ts}.jpg', cv2.cvtColor(frame(int(float(ts) * FPS)), cv2.COLOR_BGRA2BGR), [cv2.IMWRITE_JPEG_QUALITY, 88])
    else:
        a, b, out = int(sys.argv[2]), int(sys.argv[3]), sys.argv[4]
        p = subprocess.Popen(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'rawvideo', '-pix_fmt', 'bgra', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
                              '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '20', '-pix_fmt', 'yuv420p', out + '.tmp.mp4'], stdin=subprocess.PIPE)
        for i in range(a, b): p.stdin.write(frame(i).tobytes())
        p.stdin.close(); p.wait(); os.replace(out + '.tmp.mp4', out)
