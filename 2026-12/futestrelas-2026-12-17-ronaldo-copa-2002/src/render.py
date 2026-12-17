import numpy as np, cv2, cairocffi as cairo, json, math, sys, subprocess, random
W, H, FPS = 1080, 1920, 30
D = '/home/claude/r11/'
NAMES = ['hook','kahn','knee','rome','step','news','rain','plane','hair','goal','penta']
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
SC=lambda lines,y=1060,rot=2: ('box', 0, 0, dict(lines=lines, x=0, y=y, size=86, rot=rot, center=True, red=True))
def score(t0,t1,txt,y=1060): return ('box', t0, t1, dict(lines=[txt], x=0, y=y, size=86, rot=2, center=True, red=True))
FOL = TM['follow']
F0 = FOL[0] + FOL[1]
def B(t0, t1, txt, y=80, size=86, rot=-2, red=False, center=False):
    lines = txt if isinstance(txt, list) else [txt]
    return ('box', t0, t1, dict(lines=lines, x=60 if not center else 0, y=y, size=size, rot=rot, red=red, center=center))
shot(0, FOL[0], [P('hook', FULL, (636, 1250, 1200), (650, 1230, 1120), 0, FOL[0], shake=1)],
     [B(-0.4, FOL[0], ['MÉDICOS: "TALVEZ', 'NUNCA MAIS JOGUE"'], 430, 56),
      B(3.6, FOL[0], ['2 ANOS DEPOIS:', 'CAMPEÃO'], 640, 56, 2, True)])
shot(F0, 14.125, [P('kahn', FULL, (C, 1500, 1536), (C, 1350, 1200), F0, 14.125, shake=2)],
     [B(9.0, 14.125, '2 GOLS NA FINAL', 80, 86),
      ('sfx', 11.5, 14.125, dict(text='MURALHA!', x=540, y=1150, size=170, rot=-6, col='red'))])
shot(14.125, 18.6, [P('knee', FULL, (C, 1500, 1536), (C, 1550, 1250), 14.125, 18.6)],
     [B(14.4, 18.6, '21/11/1999', 80, 90)])
shot(18.6, 23.296, [P('knee', FULL, (C, 1600, 1150), (C, 1650, 950), 18.6, 23.296)],
     [B(18.7, 23.296, 'JOELHO DIREITO', 80, 86),
      B(21.4, 23.296, '5 MESES PARADO', 230, 86, 2, True)])
shot(23.296, 26.258, [P('rome', FULL, (C, 1500, 1536), (C, 1400, 1300), 23.296, 26.258, shake=2)],
     [B(23.6, 26.258, 'O PIOR DIA', 1000, 120, -3, True, True)])
shot(26.258, 30.9, [P('rome', FULL, (C, 1300, 1300), (C, 1450, 1100), 26.258, 30.9)],
     [B(26.4, 30.9, '12/04/2000', 80, 90),
      B(28.0, 30.9, ['FINAL DA COPA DA ITÁLIA', 'INTER x LAZIO'], 230, 66, 2)])
shot(30.9, 40.723, [P('step', FULL, (C, 1500, 1536), (C, 1500, 1050), 30.9, 40.723, shake=3)],
     [B(33.1, 40.723, '6 MINUTOS EM CAMPO', 80, 86),
      ('sfx', 36.6, 40.723, dict(text='CRACK!', x=760, y=560, size=200, rot=8, col='red')),
      ('stamp', 38.4, 40.723, dict(text='TENDÃO ROMPIDO', x=540, y=1120, size=110, rot=-5))])
shot(40.723, 43.006, [P('news', FULL, (C, 1500, 1536), (C, 1400, 1250), 40.723, 43.006, shake=2)],
     [B(41.0, 43.006, 'ERA O FIM?', 1000, 130, -3, True, True)])
shot(43.006, 48.0, [P('rain', FULL, (C, 1500, 1536), (C, 1450, 1250), 43.006, 48.0)],
     [B(43.6, 48.0, '2 CIRURGIAS', 80, 90),
      B(45.0, 48.0, 'QUASE 2 ANOS PARADO', 230, 80, 2, True)])
shot(48.0, 53.035, [P('plane', FULL, (C, 1500, 1536), (C, 1350, 1250), 48.0, 53.035)],
     [B(48.2, 53.035, ['COPA DE 2002', 'JAPÃO E COREIA'], 80, 80),
      ('sfx', 51.6, 53.035, dict(text='DÚVIDAS...', x=540, y=1120, size=140, rot=-5, col='white'))])
shot(53.035, 58.0, [P('hair', FULL, (C, 1500, 1536), (C, 1300, 1200), 53.035, 58.0)],
     [B(53.3, 58.0, 'ANTES DA SEMIFINAL', 80, 80),
      ('sfx', 55.9, 58.0, dict(text='QUE CORTE É ESSE?!', x=540, y=1120, size=110, rot=-5, col='red'))])
shot(58.0, 63.661, [P('hair', FULL, (C, 1100, 1100), (C, 1000, 950), 58.0, 63.661)],
     [B(59.3, 63.661, ['DE PROPÓSITO: FALEM', 'DO CABELO, NÃO DA LESÃO'], 80, 66, -2, True)])
shot(63.661, 69.6, [P('kahn', FULL, (C, 1300, 1300), (C, 1500, 1536), 63.661, 69.6)],
     [B(63.9, 69.6, '30/06/2002 · FINAL', 80, 86),
      B(68.3, 69.6, ['KAHN: SÓ 1 GOL', 'SOFRIDO NA COPA'], 230, 74, 2, True)])
shot(69.6, 74.2, [P('goal', FULL, (C, 1500, 1536), (C, 1400, 1200), 69.6, 74.2, shake=4)],
     [('sfx', 72.4, 74.2, dict(text='GOL! GOL!', x=540, y=115, size=150, rot=-6, col='red')),
      B(73.0, 74.2, 'BRASIL 2 x 0 ALEMANHA', 1180, 86, 2, True, True)])
shot(74.2, 78.694, [P('penta', FULL, (C, 1500, 1536), (C, 1350, 1250), 74.2, 78.694)],
     [('stamp', 74.7, 78.694, dict(text='PENTACAMPEÃO!', x=540, y=330, size=130, rot=-5)),
      B(77.4, 78.694, '8 GOLS · ARTILHEIRO', 1180, 80, 2, True, True)])
shot(78.694, TOTAL + 0.1, [P('hook', FULL, (636, 1250, 1200), (650, 1240, 1120), 78.694, TOTAL)],
     [('label', 82.3, TOTAL + 1, dict(text='1  SIM', x=260, y=560, size=110, rot=-4)),
      ('label', 83.3, TOTAL + 1, dict(text='2  NÃO', x=260, y=760, size=110, rot=4)),
      B(84.0, TOTAL + 1, 'COMENTA 1 OU 2', 1690, 90, -2, True, True)])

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
    base, _ = crop(SRC['rome'], 768, 1360, 1536, W, H)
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
