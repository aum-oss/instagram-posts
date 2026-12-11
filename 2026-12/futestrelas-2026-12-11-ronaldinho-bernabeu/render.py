import numpy as np, cv2, cairocffi as cairo, json, math, sys, subprocess, random
W, H, FPS = 1080, 1920, 30
D = '/home/claude/r10/'
NAMES = ['hook','stadium','eto','boot','drib','goal','messi','legend','third','gold','split','fans']
SRC = {n: cv2.imread(D + 'src/' + n + '.png') for n in NAMES}
TM = json.load(open(D + 'w/timing.json'))
WD = json.load(open(D + 'w/words.json'))
TOTAL = TM['total']
RED = (0.88, 0.16, 0.14)

def ease(x):
    x = min(max(x, 0.0), 1.0); return x * x * (3 - 2 * x)

def lerp(a, b, x): return a + (b - a) * x

# ---------- paper background ----------
rng = np.random.default_rng(3)
paper = np.full((H, W, 3), (232, 238, 242), np.uint8)
noise = rng.normal(0, 4, (H, W, 1)).astype(np.int16)
paper = np.clip(paper.astype(np.int16) + noise, 0, 255).astype(np.uint8)

FULL = (24, 24, 1032, 1872)
TOP = (24, 24, 1032, 912)
BOT = (24, 960, 1032, 936)

def cam_at(cam, t):
    (t0, a), (t1, b) = cam
    x = ease((t - t0) / max(t1 - t0, 1e-3))
    return tuple(lerp(a[i], b[i], x) for i in range(3))

def crop(img, cx, cy, sw, pw, ph):
    ih, iw = img.shape[:2]
    sw = min(sw, iw); sh = sw * ph / pw
    if sh > ih: sh = ih; sw = sh * pw / ph
    cx = min(max(cx, sw / 2), iw - sw / 2); cy = min(max(cy, sh / 2), ih - sh / 2)
    s = sw / pw
    M = np.float32([[s, 0, cx - sw / 2], [0, s, cy - sh / 2]])
    out = cv2.warpAffine(img, M, (pw, ph), flags=cv2.INTER_AREA | cv2.WARP_INVERSE_MAP, borderMode=cv2.BORDER_REPLICATE)
    return out, (cx, cy, sw, s)

def src_to_screen(pt, info, rect):
    cx, cy, sw, s = info; x, y, w, h = rect
    sh = sw * h / w
    return (x + (pt[0] - (cx - sw / 2)) / s, y + (pt[1] - (cy - sh / 2)) / s)

# ---------- shots ----------
# panel: img, rect, cam=((t0,(cx,cy,sw)),(t1,(cx,cy,sw))), appear, slide ('r','b',None), shake, red
S = []
def shot(t0, t1, panels, fx=None): S.append(dict(t0=t0, t1=t1, panels=panels, fx=fx or []))

def P(img, rect, c0, c1, t0, t1, appear=None, slide=None, shake=0, red=0, split=None):
    return dict(split=split, img=img, rect=rect, cam=((t0, c0), (t1, c1)), appear=appear if appear is not None else t0, slide=slide, shake=shake, red=red)

sc = TM['scenes']
def st(i): return sc[i][0]
def en(i): return sc[i][0] + sc[i][1]


C=768
shot(0, 4.32, [P('hook', FULL, (C, 1500, 1536), (C, 1400, 1150), 0, 4.32, shake=2)],
     [('sfx', 2.3, 4.32, dict(text='CLAP! CLAP!', x=560, y=300, size=140, rot=-7, col='white'))])
FOL = TM['follow']
shot(6.32, 15.0, [P('stadium', FULL, (C, 1500, 1536), (C, 1500, 1200), 6.32, 15.0)],
     [('box', 6.6, 9.4, dict(lines=['19/11/2005'], x=60, y=80, size=86, rot=-2)),
      ('box', 9.5, 15.0, dict(lines=['SANTIAGO BERNABÉU'], x=60, y=80, size=80, rot=-2)),
      ('box', 11.3, 15.0, dict(lines=['REAL 0 x 0 BARÇA'], x=0, y=1060, size=90, rot=2, center=True, red=True))])
shot(15.0, 19.2, [P('hook', FULL, (C, 1500, 1300), (820, 1350, 850), 15.0, 19.2)],
     [('sfx', 16.7, 19.2, dict(text='RONALDINHO', x=540, y=260, size=150, rot=-5, col='red')),
      ('box', 17.9, 19.2, dict(lines=['NO AUGE'], x=0, y=1100, size=90, rot=-2, center=True))])
shot(19.2, 24.45, [P('eto', FULL, (C, 1500, 1536), (900, 1600, 1250), 19.2, 24.45, shake=3)],
     [('box', 19.5, 24.45, dict(lines=["14' ETO'O"], x=60, y=80, size=86, rot=-2)),
      ('sfx', 22.2, 24.45, dict(text='GOL!', x=780, y=460, size=220, rot=8, col='white')),
      ('box', 23.3, 24.45, dict(lines=['REAL 0 x 1 BARÇA'], x=0, y=1060, size=90, rot=2, center=True, red=True))])
shot(24.45, 27.45, [P('boot', FULL, (C, 1500, 1536), (900, 1500, 1100), 24.45, 27.45, shake=6)],
     [('sfx', 24.75, 27.45, dict(text='VRUUUM!', x=540, y=280, size=180, rot=-8, col='red'))])
shot(27.45, 33.65, [P('drib', FULL, (C, 1500, 1536), (900, 1400, 1150), 27.45, 33.65, shake=2)],
     [('box', 27.75, 33.65, dict(lines=["59' RONALDINHO"], x=60, y=80, size=86, rot=-2)),
      ('sfx', 31.55, 33.65, dict(text='ZIG!', x=250, y=560, size=170, rot=-10, col='white')),
      ('sfx', 32.45, 33.65, dict(text='ZAG!', x=330, y=860, size=170, rot=8, col='red'))])
shot(33.65, 36.95, [P('goal', FULL, (C, 1300, 1536), (1000, 900, 1100), 33.65, 36.95, shake=7)],
     [('sfx', 34.55, 36.95, dict(text='GOOOL!', x=540, y=1000, size=220, rot=-6, col='red')),
      ('box', 35.75, 36.95, dict(lines=['REAL 0 x 2 BARÇA'], x=0, y=1180, size=90, rot=2, center=True, red=True))])
shot(36.95, 44.45, [P('messi', FULL, (C, 1500, 1536), (C, 1750, 950), 36.95, 44.45)],
     [('box', 39.75, 44.45, dict(lines=['PRIMEIRO CLÁSSICO'], x=60, y=80, size=86, rot=-2)),
      ('stamp', 42.25, 44.45, dict(text='18 ANOS', x=760, y=420, size=120, rot=6))])
shot(44.45, 48.45, [P('legend', FULL, (C, 1700, 1536), (C, 1550, 1050), 44.45, 48.45)],
     [('box', 46.75, 48.45, dict(lines=['SÓ MARADONA...'], x=0, y=260, size=100, rot=-2, center=True, red=True))])
shot(48.45, 54.55, [P('third', FULL, (C, 1500, 1536), (850, 1500, 1150), 48.45, 54.55, shake=3)],
     [('box', 48.75, 54.55, dict(lines=["77' DE NOVO!"], x=60, y=80, size=86, rot=-2)),
      ('sfx', 52.45, 54.55, dict(text='DRIBLE!', x=320, y=1160, size=160, rot=-8, col='red'))])
shot(54.55, 59.75, [P('fans', FULL, (C, 1800, 1300), (C, 1500, 1536), 54.55, 59.75)],
     [('box', 54.65, 59.75, dict(lines=['REAL 0 x 3 BARÇA'], x=0, y=80, size=96, rot=-2, center=True, red=True)),
      ('sfx', 56.75, 59.75, dict(text='DE PÉ!', x=540, y=520, size=210, rot=5, col='white')),
      ('sfx', 58.35, 59.75, dict(text='CLAP! CLAP!', x=540, y=820, size=120, rot=-5, col='red'))])
shot(59.75, 75.95, [P('gold', FULL, (C, 1500, 1536), (C, 1350, 1000), 59.75, 75.95)],
     [('box', 60.45, 69.55, dict(lines=['SEGUNDO DO BARÇA', 'APLAUDIDO NO BERNABÉU'], x=60, y=80, size=74, rot=-2)),
      ('box', 63.55, 69.55, dict(lines=['ANTES: SÓ MARADONA (1983)'], x=60, y=300, size=74, rot=2, red=True)),
      ('stamp', 68.45, 75.95, dict(text='BOLA DE OURO 2005', x=540, y=1150, size=86, rot=-4)),
      ('box', 69.65, 75.95, dict(lines=['207 JOGOS'], x=60, y=80, size=90, rot=-2)),
      ('box', 71.05, 75.95, dict(lines=['94 GOLS'], x=60, y=230, size=90, rot=2, red=True)),
      ('box', 72.75, 75.95, dict(lines=['2 LA LIGA'], x=60, y=380, size=90, rot=-2)),
      ('box', 74.55, 75.95, dict(lines=['1 CHAMPIONS'], x=60, y=530, size=90, rot=2, red=True))])
shot(75.95, TOTAL + 0.1, [P('split', FULL, (C, 1360, 1536), (C, 1360, 1380), 75.95, TOTAL)],
     [('label', 76.15, TOTAL + 1, dict(text='1  RONALDINHO', x=330, y=140, size=100, rot=-4)),
      ('label', 77.15, TOTAL + 1, dict(text='2  MESSI', x=720, y=1060, size=100, rot=4)),
      ('box', 80.75, TOTAL + 1, dict(lines=['COMENTA 1 OU 2'], x=0, y=1690, size=90, rot=-2, center=True, red=True))])

# ---------- captions ----------
CH = []
for si, ws in enumerate(WD):
    cur = []
    for k, (w, a, b) in enumerate(ws):
        cur.append((w, a, b))
        end_p = w[-1] in '.,:?!"'
        if len(cur) >= 3 or end_p or k == len(ws) - 1:
            CH.append(cur); cur = []
for i, c in enumerate(CH):
    nxt = CH[i + 1][0][1] if i + 1 < len(CH) else c[-1][2] + 1
    c_end = min(nxt, c[-1][2] + 0.9)
    CH[i] = (c[0][1], c_end, c)

def cap_text(w): return w.upper().replace('"', '')

# ---------- cairo helpers ----------
from collections import namedtuple
TE=namedtuple('TE','x_bearing y_bearing width height x_advance y_advance')
def te(ctx,s): return TE(*ctx.text_extents(s))
def font(ctx, size, face='Bangers'):
    ctx.select_font_face(face, cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_NORMAL); ctx.set_font_size(size)

def pop(t, t0):
    x = (t - t0) / 0.18
    if x < 0: return 0
    if x < 1: return 0.5 + 0.7 * ease(x)
    y = min((t - t0 - 0.18) / 0.12, 1)
    return lerp(1.2, 1.0, ease(y))

def outlined(ctx, text, x, y, size, fill, stroke=(0, 0, 0), sw=None, anchor='c', face='Bangers'):
    font(ctx, size, face)
    e = te(ctx,text)
    if anchor == 'c': px, py = x - e.width / 2 - e.x_bearing, y - e.height / 2 - e.y_bearing
    else: px, py = x - e.x_bearing, y - e.y_bearing
    ctx.move_to(px, py); ctx.text_path(text)
    ctx.set_line_join(cairo.LINE_JOIN_ROUND)
    ctx.set_source_rgb(*stroke); ctx.set_line_width(sw or size * 0.16); ctx.stroke_preserve()
    ctx.set_source_rgb(*fill); ctx.fill()
    return e

def draw_box(ctx, lines, size, red=False):
    font(ctx, size)
    ws = [te(ctx,l) for l in lines]
    bw = max(e.x_advance for e in ws) + size * 0.7; lh = size * 1.08
    bh = lh * len(lines) + size * 0.45
    ctx.rectangle(8, 8, bw, bh); ctx.set_source_rgb(0, 0, 0); ctx.fill()
    ctx.rectangle(0, 0, bw, bh); ctx.set_source_rgb(*(RED if red else (1, 1, 1))); ctx.fill_preserve()
    ctx.set_source_rgb(0, 0, 0); ctx.set_line_width(6); ctx.stroke()
    for i, l in enumerate(lines):
        ctx.move_to(size * 0.35, size * 0.25 + lh * i + size * 0.86)
        ctx.set_source_rgb(*((1, 1, 1) if red else (0, 0, 0))); ctx.show_text(l)
    return bw, bh

def fx_draw(ctx, kind, t, t0, p, panel_infos):
    s = pop(t, t0)
    if s <= 0: return
    ctx.save()
    if kind == 'sfx':
        ctx.translate(p['x'], p['y']); ctx.rotate(math.radians(p['rot'])); ctx.scale(s, s)
        j = 3 * math.sin(t * 40) if t - t0 < 0.5 else 0
        ctx.translate(j, 0)
        fill = RED if p['col'] == 'red' else (1, 1, 1)
        outlined(ctx, p['text'], 0, 0, p['size'], fill, sw=p['size'] * 0.2)
        if 'sub' in p: outlined(ctx, p['sub'], 0, p['size'] * 0.62, p['size'] * 0.3, (1, 1, 1), sw=10)
    elif kind in ('box', 'label'):
        lines = p.get('lines', [p.get('text')])
        font(ctx, p['size'])
        bw = max(te(ctx,l).x_advance for l in lines) + p['size'] * 0.7
        x = (W - bw) / 2 if p.get('center') else p['x'] - (bw / 2 if kind == 'label' else 0)
        ctx.translate(x, p['y']); ctx.rotate(math.radians(p['rot']))
        ctx.translate(bw / 2, 0); ctx.scale(s, s); ctx.translate(-bw / 2, 0)
        draw_box(ctx, lines, p['size'], red=p.get('red', kind == 'label'))
    elif kind == 'stamp':
        ctx.translate(p['x'], p['y']); ctx.rotate(math.radians(p['rot'])); ctx.scale(s * 1.0, s * 1.0)
        font(ctx, p['size']); e = te(ctx,p['text'])
        bw, bh = e.x_advance + 60, p['size'] * 1.4
        ctx.set_source_rgba(*RED, 0.92); ctx.set_line_width(12)
        ctx.rectangle(-bw / 2, -bh / 2, bw, bh); ctx.stroke()
        ctx.set_source_rgba(1, 1, 1, 0.85); ctx.rectangle(-bw / 2 + 10, -bh / 2 + 10, bw - 20, bh - 20); ctx.fill()
        ctx.set_source_rgb(*RED); ctx.move_to(-e.x_advance / 2, p['size'] * 0.36); ctx.show_text(p['text'])
    elif kind == 'bubble':
        font(ctx, p['size']); e = te(ctx,p['text'])
        bw, bh = e.x_advance + 120, p['size'] * 1.9
        ctx.translate(p['x'] + bw / 2, p['y']); ctx.scale(s, s)
        # tail toward phone (down-right)
        ctx.move_to(bw * 0.15, bh * 0.3); ctx.line_to(bw * 0.42, bh * 1.15); ctx.line_to(bw * 0.3, bh * 0.25); ctx.close_path()
        ctx.save(); ctx.scale(bw / 2, bh / 2); ctx.arc(0, 0, 1, 0, 2 * math.pi); ctx.restore()
        ctx.set_source_rgb(1, 1, 1); ctx.fill_preserve(); ctx.set_source_rgb(0, 0, 0); ctx.set_line_width(7); ctx.stroke()
        ctx.save(); ctx.scale(bw / 2 - 4, bh / 2 - 4); ctx.arc(0, 0, 1, 0, 2 * math.pi); ctx.restore()
        ctx.set_source_rgb(1, 1, 1); ctx.fill()
        ctx.set_source_rgb(0, 0, 0); ctx.move_to(-e.x_advance / 2, p['size'] * 0.36); ctx.show_text(p['text'])
    elif kind == 'circles':
        info, rect = panel_infos.get(p['img'], (None, None))
        if info:
            for k, pt in enumerate(p['pts']):
                tk = t0 + k * 0.28
                if t < tk: continue
                a = ease((t - tk) / 0.25)
                x, y = src_to_screen(pt, info, rect)
                r = lerp(160, 70, a) * (1536 / info[2]) ** 0.3
                ctx.set_source_rgba(*RED, a); ctx.set_line_width(9)
                ctx.arc(x, y, r, 0, 2 * math.pi); ctx.stroke()
    ctx.restore()

def draw_caption(ctx, t):
    if FOL[0] <= t < FOL[0] + FOL[1]: return
    for c0, c1, ws in CH:
        if c0 <= t < c1: break
    else: return
    size = 84; font(ctx, size)
    words = [cap_text(w) for w, _, _ in ws]
    sp = te(ctx,' ').x_advance + 6
    widths = [te(ctx,w).x_advance for w in words]
    tw = sum(widths) + sp * (len(words) - 1)
    if tw > W - 140:
        size = int(size * (W - 140) / tw); font(ctx, size)
        widths = [te(ctx,w).x_advance for w in words]; sp = te(ctx,' ').x_advance + 6
        tw = sum(widths) + sp * (len(words) - 1)
    bw, bh = tw + 70, size * 1.45
    cy = 1430
    s = pop(t, c0) if t - c0 < 0.3 else 1
    ctx.save(); ctx.translate(W / 2, cy); ctx.rotate(math.radians(-1.2)); ctx.scale(s, s)
    ctx.rectangle(-bw / 2 + 9, -bh / 2 + 9, bw, bh); ctx.set_source_rgb(0, 0, 0); ctx.fill()
    ctx.rectangle(-bw / 2, -bh / 2, bw, bh); ctx.set_source_rgb(1, 1, 1); ctx.fill_preserve()
    ctx.set_source_rgb(0, 0, 0); ctx.set_line_width(6); ctx.stroke()
    x = -tw / 2
    for (w, a, b), txt, wd in zip(ws, words, widths):
        active = a <= t
        ctx.set_source_rgb(*(RED if (a <= t < b + 0.15) else (0, 0, 0) if active else (0.55, 0.55, 0.55)))
        ctx.move_to(x, size * 0.36); ctx.show_text(txt); x += wd + sp
    ctx.restore()

# ---------- follow card ----------
def follow_frame(t):
    base, _ = crop(SRC['stadium'], 768, 1360, 1536, W, H)
    base = cv2.GaussianBlur(cv2.resize(base, (W // 4, H // 4)), (0, 0), 6)
    base = cv2.resize(base, (W, H)); base = (base * 0.45).astype(np.uint8)
    return base

def follow_overlay(ctx, t):
    t0 = FOL[0]; s = pop(t, t0)
    ctx.save(); ctx.translate(W / 2, 820); ctx.scale(s, s)
    # radial speed lines
    ctx.set_source_rgba(1, 1, 1, 0.35)
    for k in range(48):
        a = k * 2 * math.pi / 48 + 0.05 * math.sin(k * 7)
        ctx.move_to(math.cos(a) * 430, math.sin(a) * 300); ctx.line_to(math.cos(a) * 1300, math.sin(a) * 1300)
        ctx.set_line_width(6 if k % 2 else 12); ctx.stroke()
    bw, bh = 860, 420
    ctx.move_to(60, 150); ctx.line_to(230, 330); ctx.line_to(170, 130); ctx.close_path()
    ctx.save(); ctx.scale(bw / 2, bh / 2); ctx.arc(0, 0, 1, 0, 2 * math.pi); ctx.restore()
    ctx.set_source_rgb(1, 1, 1); ctx.fill_preserve(); ctx.set_source_rgb(0, 0, 0); ctx.set_line_width(9); ctx.stroke()
    ctx.save(); ctx.scale(bw / 2 - 5, bh / 2 - 5); ctx.arc(0, 0, 1, 0, 2 * math.pi); ctx.restore(); ctx.set_source_rgb(1, 1, 1); ctx.fill()
    font(ctx, 120);
    for i, l in enumerate(['JÁ SEGUE', 'O PERFIL?']):
        e = te(ctx,l); ctx.set_source_rgb(0, 0, 0); ctx.move_to(-e.x_advance / 2, -20 + i * 130); ctx.show_text(l)
    ctx.restore()
    if t - t0 > 0.35:
        ctx.save(); ctx.translate(W / 2, 1210); ctx.rotate(math.radians(-2)); s2 = pop(t, t0 + 0.35); ctx.scale(s2, s2)
        font(ctx, 80); e = te(ctx,'@futestrelas2026'); bw = e.x_advance + 70
        ctx.translate(-bw / 2, -60); draw_box(ctx, ['@futestrelas2026'], 80, red=True); ctx.restore()

# ---------- frame ----------
def frame(i):
    t = i / FPS
    if FOL[0] <= t < FOL[0] + FOL[1]:
        img = follow_frame(t)
        bgra = cv2.cvtColor(img, cv2.COLOR_BGR2BGRA)
        surf = cairo.ImageSurface.create_for_data(memoryview(bgra.reshape(-1)), cairo.FORMAT_ARGB32, W, H, W * 4)
        ctx = cairo.Context(surf); follow_overlay(ctx, t); surf.flush()
        return bgra
    sh = next((s for s in S if s['t0'] <= t < s['t1']), S[-1])
    img = paper.copy()
    infos = {}
    for p in sh['panels']:
        if t < p['appear']: continue
        x, y, w, h = p['rect']
        if p['split'] is not None:
            k = ease((t - p['split']) / 0.28)
            x, y, w, h = [int(round(lerp(a, b, k))) for a, b in zip(FULL, TOP)]
        c = cam_at(p['cam'], t)
        cont, info = crop(SRC[p['img']], c[0], c[1], c[2], w, h)
        if p['shake']:
            amp = p['shake'] * max(0.3, 1 - (t - p['appear']) / 2.5)
            dx, dy = int(amp * math.sin(t * 53)), int(amp * math.cos(t * 41))
            cont = np.roll(np.roll(cont, dx, 1), dy, 0)
        if p['red']:
            a = 0.18 + 0.14 * math.sin(t * 9)
            redl = np.empty_like(cont); redl[:] = (40, 40, 225)
            cont = cv2.addWeighted(cont, 1 - a, redl, a, 0)
        ox, oy = 0, 0
        if p['slide']:
            k = 1 - ease((t - p['appear']) / 0.28)
            if p['slide'] == 'r': ox = int(k * (W - x))
            else: oy = int(k * (H - y))
        X, Y = x + ox, y + oy
        x2, y2 = min(X + w, W), min(Y + h, H)
        if x2 > X and y2 > Y:
            img[Y:y2, X:x2] = cont[:y2 - Y, :x2 - X]
            cv2.rectangle(img, (X - 3, Y - 3), (X + w + 2, Y + h + 2), (0, 0, 0), 7)
        infos[p['img']] = (info, (X, Y, w, h))
    # cut flash
    if sh['t0'] > 0 and t - sh['t0'] < 0.12:
        a = 0.55 * (1 - (t - sh['t0']) / 0.12)
        img = cv2.addWeighted(img, 1 - a, np.full_like(img, 255), a, 0)
    bgra = cv2.cvtColor(img, cv2.COLOR_BGR2BGRA)
    surf = cairo.ImageSurface.create_for_data(memoryview(bgra.reshape(-1)), cairo.FORMAT_ARGB32, W, H, W * 4)
    ctx = cairo.Context(surf)
    for kind, f0, f1, p in sh['fx']:
        if f0 <= t < f1: fx_draw(ctx, kind, t, f0, p, infos)
    draw_caption(ctx, t)
    surf.flush()
    return bgra

if __name__ == '__main__':
    if sys.argv[1] == 'still':
        for ts in sys.argv[2].split(','):
            cv2.imwrite(D + f'prev/s_{ts}.jpg', cv2.cvtColor(frame(int(float(ts) * FPS)), cv2.COLOR_BGRA2BGR), [cv2.IMWRITE_JPEG_QUALITY, 88])
    else:
        a, b, out = int(sys.argv[2]), int(sys.argv[3]), sys.argv[4]
        p = subprocess.Popen(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'rawvideo', '-pix_fmt', 'bgra', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
                              '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '18', '-pix_fmt', 'yuv420p', out + '.tmp.mp4'], stdin=subprocess.PIPE)
        for i in range(a, b): p.stdin.write(frame(i).tobytes())
        p.stdin.close(); p.wait()
        import os; os.replace(out + '.tmp.mp4', out)
