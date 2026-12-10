import numpy as np, cv2, cairocffi as cairo, json, math, sys, subprocess, random
W, H, FPS = 1080, 1920, 30
D = '/home/claude/pet/'
NAMES = ['bunker', 'screen', 'sat', 'panic', 'hand', 'radar', 'phone', 'clock', 'glint', 'dawn', 'swarm', 'split']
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

# fx: (kind, t_start, t_end, params)
shot(0, st(1) - 2.0, [P('bunker', FULL, (768, 1500, 1536), (740, 1450, 1250), 0, 3.62, shake=3)],
     [('sfx', 0.15, 3.62, dict(text='BIIP!', x=250, y=230, size=150, rot=-9, col='red')),
      ('sfx', 1.35, 3.62, dict(text='BIIP!', x=820, y=330, size=130, rot=8, col='red'))])
FOL = TM['follow']
shot(st(1), en(1), [P('sat', TOP, (770, 900, 1536), (770, 820, 1250), st(1), en(1), split=9.9),
                    P('screen', BOT, (768, 1290, 1400), (768, 1250, 1120), 9.9, en(1), appear=9.9, slide='r')],
     [('box', 5.8, 9.9, dict(lines=['26 DE SETEMBRO', 'DE 1983'], x=60, y=70, size=74, rot=-2)),
      ('sfx', 11.86, en(1), dict(text='5', x=890, y=1120, size=300, rot=-6, col='red', sub='MÍSSEIS'))])
shot(st(2), en(2), [P('panic', FULL, (768, 1300, 1536), (768, 1250, 1250), st(2), en(2), shake=7, red=1)],
     [('sfx', 15.2, en(2), dict(text='ALERTA!', x=540, y=250, size=190, rot=-5, col='red'))])
shot(st(3), en(3), [P('bunker', FULL, (740, 1450, 1250), (725, 1650, 720), st(3), en(3))],
     [('box', 21.3, en(3), dict(lines=['TEN.-CORONEL', 'STANISLAV PETROV'], x=60, y=80, size=70, rot=-2))])
shot(st(4), en(4), [P('screen', TOP, (768, 1250, 1536), (768, 1160, 1000), st(4), en(4), split=29.3),
                    P('hand', BOT, (600, 1250, 1350), (600, 1270, 1100), 29.3, en(4), appear=29.3, slide='b', shake=4)],
     [('stamp', 27.15, en(4), dict(text='CONFIABILIDADE: MÁXIMA', x=540, y=560, size=88, rot=-7)),
      ('sfx', 30.3, en(4), dict(text='?!', x=880, y=1150, size=230, rot=10, col='white'))])
shot(st(5), en(5), [P('swarm', TOP, (768, 1360, 1536), (768, 1360, 1250), st(5), en(5), split=37.3),
                    P('radar', BOT, (590, 1360, 1300), (590, 1360, 1050), 37.3, en(5), appear=37.3, slide='r')],
     [('sfx', 34.45, en(5), dict(text='CENTENAS', x=540, y=200, size=150, rot=-4, col='red')),
      ('sfx', 36.2, en(5), dict(text='NÃO 5!', x=780, y=760, size=140, rot=6, col='white')),
      ('sfx', 38.55, en(5), dict(text='...', x=860, y=1150, size=200, rot=0, col='white'))])
shot(st(6), en(6), [P('phone', FULL, (768, 1250, 1536), (768, 1050, 1150), st(6), en(6))],
     [('sfx', 40.05, en(6), dict(text='CLIC', x=880, y=1150, size=130, rot=12, col='white')),
      ('bubble', 41.95, en(6), dict(text='ALARME FALSO.', x=360, y=250, size=110))])
shot(st(7), en(7), [P('clock', FULL, (880, 1200, 1536), (880, 1110, 950), st(7), en(7), shake=4, red=1)],
     [('sfx', 43.75, en(7), dict(text='TIC', x=220, y=300, size=150, rot=-10, col='red')),
      ('sfx', 44.75, en(7), dict(text='TAC', x=850, y=420, size=150, rot=9, col='red')),
      ('sfx', 45.75, en(7), dict(text='TIC', x=250, y=1250, size=150, rot=-6, col='red'))])
shot(st(8), 48.85, [P('sat', FULL, (770, 1300, 1100), (770, 1300, 1536), st(8), 48.85)],
     [('sfx', 47.6, 48.85, dict(text='...', x=540, y=300, size=200, rot=0, col='white'))])
GL = [(512, 1200), (1042, 1087), (806, 1427), (1255, 1450), (498, 1699)]
shot(48.85, en(8), [P('glint', FULL, (840, 1330, 1250), (800, 1300, 1536), 48.85, en(8))],
     [('circles', 50.55, en(8), dict(pts=GL, img='glint'))])
shot(st(9), en(9), [P('dawn', FULL, (768, 1500, 1100), (768, 1360, 1536), st(9), en(9))],
     [('box', 54.4, 57.2, dict(lines=['SEM MEDALHA.'], x=60, y=90, size=80, rot=-2)),
      ('sfx', 57.3, en(9), dict(text='1998', x=540, y=330, size=220, rot=-4, col='red', sub='O MUNDO DESCOBRE')),
      ('box', 60.7, en(9), dict(lines=['DOCUMENTÁRIO:', '"O HOMEM QUE', 'SALVOU O MUNDO"'], x=530, y=1000, size=64, rot=2))])
shot(st(10), TOTAL + 0.1, [P('split', FULL, (768, 1360, 1536), (768, 1360, 1380), st(10), TOTAL)],
     [('label', 66.15, TOTAL + 1, dict(text='1  COMPUTADOR', x=300, y=200, size=92, rot=-4)),
      ('label', 67.25, TOTAL + 1, dict(text='2  INTUIÇÃO', x=790, y=1060, size=92, rot=4)),
      ('box', 68.45, TOTAL + 1, dict(lines=['COMENTA 1 OU 2'], x=0, y=1690, size=90, rot=-2, center=True, red=True))])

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
    base, _ = crop(SRC['bunker'], 768, 1360, 1536, W, H)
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
        font(ctx, 80); e = te(ctx,'@digitalnomad2050'); bw = e.x_advance + 70
        ctx.translate(-bw / 2, -60); draw_box(ctx, ['@digitalnomad2050'], 80, red=True); ctx.restore()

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
