import numpy as np, cv2, cairocffi as cairo, json, math, sys, subprocess, os
from collections import namedtuple
W, H, FPS = 1080, 1920, 30
D = '/home/claude/fla/'
TM = json.load(open(D + 'w/timing.json'))
WD = json.load(open(D + 'w/words.json'))
TOTAL = TM['total']
FOL = TM['follow']
RED = (0.9, 0.17, 0.14)
GOLD = (1.0, 0.82, 0.25)
SPLIT_T = 67.7

def ease(x):
    x = min(max(x, 0.0), 1.0); return x * x * (3 - 2 * x)
def lerp(a, b, x): return a + (b - a) * x

TE = namedtuple('TE', 'x_bearing y_bearing width height x_advance y_advance')
def te(ctx, s): return TE(*ctx.text_extents(s))
def font(ctx, size, face='Bebas Neue'):
    ctx.select_font_face(face, cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_NORMAL); ctx.set_font_size(size)

def pop(t, t0, dur=0.22):
    x = (t - t0) / dur
    if x < 0: return 0
    if x < 1: return 0.6 + 0.55 * ease(x)
    return lerp(1.15, 1.0, ease((t - t0 - dur) / 0.12))

def fadein(t, t0, t1, d=0.25):
    return min(ease((t - t0) / d), ease((t1 - t) / d))

# vignette
yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
vig = 1 - 0.55 * np.clip(((xx - W / 2) / (W * 0.75)) ** 2 + ((yy - H / 2) / (H * 0.62)) ** 2, 0, 1)
VIG = np.dstack([(vig * 255).astype(np.uint8)] * 3)
# bottom gradient for caption readability
gr = np.ones((H, W), np.float32); g0 = 1150
gr[g0:] = 1 - 0.45 * np.clip((yy[g0:] - g0) / 400, 0, 1)
gr[:420] *= 1 - 0.35 * np.clip((420 - yy[:420]) / 420, 0, 1)
VIG = cv2.multiply(VIG, np.dstack([(gr * 255).astype(np.uint8)] * 3), scale=1 / 255)

# ---------- overlay elements ----------
# kind, t0, t1, params
E = [
 ('hook', 0.0, 4.0, dict(lines=['3 HOMENS SUMIRAM', 'DE UMA ILHA SEM SAÍDA'])),
 ('lower', 6.25, 9.5, dict(top='ESCÓCIA', main='DEZEMBRO DE 1900')),
 ('lower', 10.6, 14.15, dict(top='OCEANO ATLÂNTICO', main='ILHAS FLANNAN')),
 ('stamp', 13.1, 14.15, dict(text='FAROL APAGADO', x=540, y=700, size=120, rot=-6)),
 ('big', 17.45, 19.05, dict(text='+11 DIAS', sub='ATÉ O RESGATE CHEGAR', y=760)),
 ('lower', 19.22, 21.1, dict(top='O RESGATE', main='26 DE DEZEMBRO')),
 ('lower', 21.15, 24.9, dict(top='FAROLEIRO', main='JOSEPH MOORE')),
 ('stamp', 25.3, 27.25, dict(text='TUDO FECHADO', x=540, y=640, size=110, rot=5)),
 ('big', 30.6, 31.85, dict(text='NINGUÉM.', sub='', y=820, red=True)),
 ('list', 31.9, 41.85, dict(items=[(31.95, 'CAMAS DESFEITAS'), (33.7, 'RELÓGIO PARADO'), (35.2, 'LÂMPADAS PRONTAS'), (37.95, '1 CAPA DEIXADA PARA TRÁS')])),
 ('lower', 42.4, 45.3, dict(top='A LENDA', main='JANTAR NA MESA?')),
 ('stamp', 45.4, 48.65, dict(text='MITO', x=540, y=760, size=200, rot=-8, sub='VEIO DE UM POEMA')),
 ('lower', 49.5, 53.85, dict(top='INSPETOR', main='ROBERT MUIRHEAD')),
 ('names', 55.5, 60.05, dict(names=['JAMES DUCAT', 'THOMAS MARSHALL', 'DONALD MACARTHUR'])),
 ('big', 60.3, 62.85, dict(text='NUNCA ENCONTRADOS', sub='', y=760, size=120)),
 ('lower', 64.1, 67.65, dict(top='FILME', main='THE VANISHING (2018)')),
]

def shadow_text(ctx, txt, x, y, col=(1, 1, 1), a=1.0):
    ctx.move_to(x + 4, y + 4); ctx.set_source_rgba(0, 0, 0, 0.6 * a); ctx.show_text(txt)
    ctx.move_to(x, y); ctx.set_source_rgba(*col, a); ctx.show_text(txt)

def outlined(ctx, text, x, y, size, fill, a=1.0, sw=None, face='Bebas Neue'):
    font(ctx, size, face); e = te(ctx, text)
    px, py = x - e.x_advance / 2, y
    ctx.move_to(px, py); ctx.text_path(text)
    ctx.set_line_join(cairo.LINE_JOIN_ROUND)
    ctx.set_source_rgba(0, 0, 0, a); ctx.set_line_width(sw or size * 0.14); ctx.stroke_preserve()
    ctx.set_source_rgba(*fill, a); ctx.fill()
    return e

def el_draw(ctx, kind, t, t0, t1, p):
    a = fadein(t, t0, t1)
    if a <= 0: return
    ctx.save()
    if kind == 'hook':
        s = pop(t, t0, 0.18)
        ctx.translate(W / 2, 330); ctx.scale(s, s)
        outlined(ctx, p['lines'][0], 0, 0, 132, (1, 1, 1), a)
        outlined(ctx, p['lines'][1], 0, 115, 92, GOLD, a)
    elif kind == 'lower':
        k = ease((t - t0) / 0.35)
        x0 = 80 - (1 - k) * 60
        ctx.set_source_rgba(*RED, a); ctx.rectangle(x0 - 26, 190, 10, 150); ctx.fill()
        font(ctx, 52); shadow_text(ctx, p['top'], x0, 240, (0.85, 0.85, 0.85), a)
        font(ctx, 104); shadow_text(ctx, p['main'], x0, 335, (1, 1, 1), a)
    elif kind == 'stamp':
        s = pop(t, t0, 0.16)
        ctx.translate(p['x'], p['y']); ctx.rotate(math.radians(p['rot'])); ctx.scale(s * 1.0, s * 1.0)
        font(ctx, p['size']); e = te(ctx, p['text'])
        bw, bh = e.x_advance + 70, p['size'] * 1.25
        ctx.set_source_rgba(*RED, 0.95 * a); ctx.set_line_width(12)
        ctx.rectangle(-bw / 2, -bh / 2, bw, bh); ctx.stroke()
        ctx.move_to(-e.x_advance / 2, p['size'] * 0.36); ctx.show_text(p['text'])
        if p.get('sub'):
            font(ctx, 58); e2 = te(ctx, p['sub'])
            ctx.set_source_rgba(1, 1, 1, a); ctx.move_to(-e2.x_advance / 2, bh / 2 + 80); ctx.show_text(p['sub'])
    elif kind == 'big':
        s = pop(t, t0, 0.2)
        ctx.translate(W / 2, p['y']); ctx.scale(s, s)
        outlined(ctx, p['text'], 0, 0, p.get('size', 210), RED if p.get('red') else GOLD, a, sw=18)
        if p.get('sub'): outlined(ctx, p['sub'], 0, 90, 64, (1, 1, 1), a, sw=8)
    elif kind == 'list':
        y = 230
        for ti, txt in p['items']:
            if t < ti: continue
            k = ease((t - ti) / 0.25) * a
            x0 = 80 - (1 - ease((t - ti) / 0.25)) * 40
            ctx.set_source_rgba(*RED, k); ctx.set_line_width(7)
            ctx.rectangle(x0, y - 52, 52, 52); ctx.stroke()
            ctx.move_to(x0 + 10, y - 26); ctx.line_to(x0 + 22, y - 12); ctx.line_to(x0 + 44, y - 44)
            ctx.set_source_rgba(1, 1, 1, k); ctx.set_line_width(7); ctx.stroke()
            font(ctx, 72); shadow_text(ctx, txt, x0 + 80, y, (1, 1, 1), k)
            y += 100
    elif kind == 'names':
        font(ctx, 52); shadow_text(ctx, 'OS 3 FAROLEIROS', 80, 230, (0.85, 0.85, 0.85), a)
        for i, n in enumerate(p['names']):
            ti = t0 + 0.35 * i
            if t < ti: continue
            k = ease((t - ti) / 0.3) * a
            font(ctx, 92); shadow_text(ctx, n, 80 - (1 - ease((t - ti) / 0.3)) * 40, 330 + 100 * i, (1, 1, 1), k)
    ctx.restore()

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
    CH[i] = (c[0][1], min(nxt, c[-1][2] + 0.9), c)

def draw_caption(ctx, t):
    if FOL[0] <= t < FOL[0] + FOL[1]: return
    for c0, c1, ws in CH:
        if c0 <= t < c1: break
    else: return
    size = 104; font(ctx, size)
    words = [w.upper().replace('"', '') for w, _, _ in ws]
    sp = te(ctx, ' ').x_advance + 4
    widths = [te(ctx, w).x_advance for w in words]
    tw = sum(widths) + sp * (len(words) - 1)
    if tw > W - 120:
        size = int(size * (W - 120) / tw); font(ctx, size)
        widths = [te(ctx, w).x_advance for w in words]; sp = te(ctx, ' ').x_advance + 4
        tw = sum(widths) + sp * (len(words) - 1)
    s = pop(t, c0, 0.15) if t - c0 < 0.3 else 1
    ctx.save(); ctx.translate(W / 2, 1470); ctx.scale(s, s)
    x = -tw / 2
    for (w, a, b), txt, wd in zip(ws, words, widths):
        col = GOLD if a <= t < b + 0.12 else (1, 1, 1) if a <= t else (0.78, 0.78, 0.78)
        ctx.move_to(x, size * 0.36); ctx.text_path(txt)
        ctx.set_line_join(cairo.LINE_JOIN_ROUND); ctx.set_source_rgb(0, 0, 0); ctx.set_line_width(size * 0.16); ctx.stroke_preserve()
        ctx.set_source_rgb(*col); ctx.fill()
        x += wd + sp
    ctx.restore()

# ---------- follow card ----------
def follow_overlay(ctx, t):
    t0 = FOL[0]; s = pop(t, t0)
    ctx.save(); ctx.translate(W / 2, 820); ctx.scale(s, s)
    ctx.set_source_rgba(1, 1, 1, 0.3)
    for k in range(48):
        an = k * 2 * math.pi / 48 + 0.05 * math.sin(k * 7)
        ctx.move_to(math.cos(an) * 430, math.sin(an) * 300); ctx.line_to(math.cos(an) * 1300, math.sin(an) * 1300)
        ctx.set_line_width(6 if k % 2 else 12); ctx.stroke()
    bw, bh = 860, 420
    ctx.move_to(60, 150); ctx.line_to(230, 330); ctx.line_to(170, 130); ctx.close_path()
    ctx.save(); ctx.scale(bw / 2, bh / 2); ctx.arc(0, 0, 1, 0, 2 * math.pi); ctx.restore()
    ctx.set_source_rgb(1, 1, 1); ctx.fill_preserve(); ctx.set_source_rgb(0, 0, 0); ctx.set_line_width(9); ctx.stroke()
    ctx.save(); ctx.scale(bw / 2 - 5, bh / 2 - 5); ctx.arc(0, 0, 1, 0, 2 * math.pi); ctx.restore(); ctx.set_source_rgb(1, 1, 1); ctx.fill()
    font(ctx, 120, 'Bangers')
    for i, l in enumerate(['JÁ SEGUE', 'O PERFIL?']):
        e = te(ctx, l); ctx.set_source_rgb(0, 0, 0); ctx.move_to(-e.x_advance / 2, -20 + i * 130); ctx.show_text(l)
    ctx.restore()
    if t - t0 > 0.35:
        ctx.save(); ctx.translate(W / 2, 1210); ctx.rotate(math.radians(-2)); s2 = pop(t, t0 + 0.35); ctx.scale(s2, s2)
        font(ctx, 80, 'Bangers'); e = te(ctx, '@digitalnomad2050'); bw = e.x_advance + 70; bh = 80 * 1.5
        ctx.translate(-bw / 2, -60)
        ctx.rectangle(8, 8, bw, bh); ctx.set_source_rgb(0, 0, 0); ctx.fill()
        ctx.rectangle(0, 0, bw, bh); ctx.set_source_rgb(*RED); ctx.fill_preserve(); ctx.set_source_rgb(0, 0, 0); ctx.set_line_width(6); ctx.stroke()
        ctx.set_source_rgb(1, 1, 1); ctx.move_to(35, 95); ctx.show_text('@digitalnomad2050')
        ctx.restore()

# ---------- split ending ----------
def grab(path, ts):
    r = subprocess.run(['ffmpeg', '-v', 'error', '-ss', str(ts), '-i', path, '-frames:v', '1', '-f', 'image2pipe', '-vcodec', 'png', '-'], capture_output=True).stdout
    return cv2.imdecode(np.frombuffer(r, np.uint8), 1)
WAVE = grab(D + 'clips/C.mp4', 6.2)
ROOM = grab(D + 'clips/B.mp4', 13.0)

def cover(img, w, h, z, cy=0.5):
    ih, iw = img.shape[:2]; s = max(w / iw, h / ih) * z
    sw, sh = w / s, h / s
    cx0, cy0 = (iw - sw) / 2, (ih - sh) * cy
    M = np.float32([[1 / s, 0, cx0], [0, 1 / s, cy0]])
    return cv2.warpAffine(img, M, (w, h), flags=cv2.INTER_LINEAR | cv2.WARP_INVERSE_MAP)

def split_frame(t):
    u = (t - SPLIT_T) / (TOTAL - SPLIT_T)
    img = np.zeros((H, W, 3), np.uint8)
    hh = H // 2 - 6
    k1 = ease((t - SPLIT_T) / 0.3); k2 = ease((t - SPLIT_T - 0.25) / 0.3)
    top = cover(WAVE, W, hh, 1.0 + 0.12 * u, 0.45)
    bot = cover(ROOM, W, hh, 1.12 - 0.1 * u, 0.55)
    ox = int((1 - k1) * -W); img[0:hh, max(ox, 0):W] = top[:, :W - max(ox, 0)] if ox >= 0 else 0
    if ox < 0:
        img[0:hh, 0:W + ox] = top[:, -ox:]
    ox2 = int((1 - k2) * W)
    if ox2 < W: img[H - hh:H, ox2:W] = bot[:, :W - ox2]
    return img

def split_overlay(ctx, t):
    for i, (lab, y, t0) in enumerate([('1  ONDA GIGANTE', 260, SPLIT_T + 0.3), ('2  ALGO MAIS', 1210, SPLIT_T + 1.6)]):
        s = pop(t, t0)
        if s <= 0: continue
        ctx.save(); ctx.translate(W / 2, y); ctx.rotate(math.radians(-3 if i == 0 else 3)); ctx.scale(s, s)
        font(ctx, 120); e = te(ctx, lab); bw, bh = e.x_advance + 80, 150
        ctx.rectangle(-bw / 2 + 8, -bh / 2 + 8, bw, bh); ctx.set_source_rgb(0, 0, 0); ctx.fill()
        ctx.rectangle(-bw / 2, -bh / 2, bw, bh); ctx.set_source_rgb(*RED); ctx.fill()
        ctx.set_source_rgb(1, 1, 1); ctx.move_to(-e.x_advance / 2, 44); ctx.show_text(lab)
        ctx.restore()
    t0 = SPLIT_T + 2.9
    s = pop(t, t0)
    if s > 0:
        ctx.save(); ctx.translate(W / 2, H / 2); ctx.scale(s, s)
        font(ctx, 110); e = te(ctx, 'COMENTA 1 OU 2'); bw, bh = e.x_advance + 80, 140
        ctx.rectangle(-bw / 2, -bh / 2, bw, bh); ctx.set_source_rgb(1, 1, 1); ctx.fill()
        ctx.set_source_rgb(0, 0, 0); ctx.move_to(-e.x_advance / 2, 40); ctx.show_text('COMENTA 1 OU 2')
        ctx.restore()

CUTS = [4.055, 6.055, 9.5, 14.2, 19.1, 24.9, 27.3, 31.9, 33.55, 37.5, 41.9, 48.7, 53.9, 60.1, 62.9, 67.7]

def frame(bg, i):
    t = i / FPS
    if FOL[0] <= t < FOL[0] + FOL[1]:
        b = cv2.GaussianBlur(cv2.resize(bg, (W // 4, H // 4)), (0, 0), 6)
        img = cv2.convertScaleAbs(cv2.resize(b, (W, H)), alpha=0.45)
    elif t >= SPLIT_T:
        img = split_frame(t)
    else:
        img = cv2.multiply(bg, VIG, scale=1 / 255)
        # fade from black at start, dip at cuts
    if t < 0.0: pass
    for c in CUTS:
        if 0 <= t - c < 0.1 and c not in (FOL[0],):
            img = cv2.addWeighted(img, 1, np.full_like(img, 255), 0.25 * (1 - (t - c) / 0.1), 0)
    bgra = cv2.cvtColor(img, cv2.COLOR_BGR2BGRA)
    surf = cairo.ImageSurface.create_for_data(memoryview(bgra.reshape(-1)), cairo.FORMAT_ARGB32, W, H, W * 4)
    ctx = cairo.Context(surf)
    if FOL[0] <= t < FOL[0] + FOL[1]:
        follow_overlay(ctx, t)
    else:
        for kind, t0, t1, p in E:
            if t0 <= t < t1: el_draw(ctx, kind, t, t0, t1, p)
        if t >= SPLIT_T: split_overlay(ctx, t)
        else: draw_caption(ctx, t)
    surf.flush()
    return bgra

def reader(a):
    p = subprocess.Popen(['ffmpeg', '-v', 'error', '-ss', f'{a / FPS:.4f}', '-i', D + 'seg/bg.mp4', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-'], stdout=subprocess.PIPE)
    return p

if __name__ == '__main__':
    if sys.argv[1] == 'still':
        os.makedirs(D + 'prev', exist_ok=True)
        for ts in sys.argv[2].split(','):
            i = int(float(ts) * FPS); p = reader(i)
            bg = np.frombuffer(p.stdout.read(W * H * 3), np.uint8).reshape(H, W, 3).copy(); p.kill()
            cv2.imwrite(D + f'prev/s_{ts}.jpg', cv2.cvtColor(frame(bg, i), cv2.COLOR_BGRA2BGR), [cv2.IMWRITE_JPEG_QUALITY, 85])
    else:
        a, b, out = int(sys.argv[2]), int(sys.argv[3]), sys.argv[4]
        rd = reader(a)
        p = subprocess.Popen(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'rawvideo', '-pix_fmt', 'bgra', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
                              '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '18', '-pix_fmt', 'yuv420p', out + '.tmp.mp4'], stdin=subprocess.PIPE)
        bg = None
        for i in range(a, b):
            raw = rd.stdout.read(W * H * 3)
            if len(raw) == W * H * 3: bg = np.frombuffer(raw, np.uint8).reshape(H, W, 3).copy()
            p.stdin.write(frame(bg, i).tobytes())
        p.stdin.close(); p.wait(); rd.kill()
        os.replace(out + '.tmp.mp4', out)
