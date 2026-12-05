"""Monta el Reel de Zenzia con capturas reales de la app (rec2/*) -> mp4 1080x1920."""
import os, subprocess, sys, math
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter

SCR = os.path.dirname(os.path.abspath(__file__))
OUT = sys.argv[1]
W, H, FPS = 1080, 1920, 30
F = "/usr/share/fonts/opentype/inter/"
font = lambda name, size: ImageFont.truetype(F + name, size)
CAP = font("InterDisplay-Black.otf", 74)
CAPS = font("InterDisplay-Black.otf", 64)
HOOK = font("InterDisplay-Black.otf", 96)
BUB = font("Inter-SemiBold.otf", 40)
BUBS = font("Inter-Medium.otf", 28)
WHITE, CEL, INK, NAVY = (255, 255, 255), (47, 156, 224), (11, 42, 74), (22, 62, 110)

# Fondo: degradado radial de marca
yy, xx = np.mgrid[0:H, 0:W]
d = np.sqrt(((xx - W * 0.85) / 1300) ** 2 + ((yy + 200) / 1300) ** 2).clip(0, 1)
c0, c1, c2 = np.array([31, 90, 150]), np.array([11, 42, 74]), np.array([7, 29, 52])
t = d[..., None]
bg = np.where(t < 0.55, c0 + (c1 - c0) * (t / 0.55), c1 + (c2 - c1) * ((t - 0.55) / 0.45))
BG = Image.fromarray(bg.astype(np.uint8), "RGB")

WMW = Image.open(os.path.join(SCR, "wordmark-white.png")).convert("RGBA")

# Teléfono
SW, SH = 660, 1428
BZ = 18
PX, PY = (W - SW) // 2, 372
mask = Image.new("L", (SW, SH), 0); ImageDraw.Draw(mask).rounded_rectangle((0, 0, SW - 1, SH - 1), 58, fill=255)
shadow = Image.new("RGBA", (W, H), (0, 0, 0, 0))
ImageDraw.Draw(shadow).rounded_rectangle((PX - BZ, PY - BZ + 40, PX + SW + BZ, PY + SH + BZ + 40), 80, fill=(0, 0, 0, 150))
shadow = shadow.filter(ImageFilter.GaussianBlur(40))
BASE = BG.convert("RGBA"); BASE.alpha_composite(shadow)
ImageDraw.Draw(BASE).rounded_rectangle((PX - BZ, PY - BZ, PX + SW + BZ, PY + SH + BZ), 76, fill=(10, 22, 38))
BASE = BASE.convert("RGB")

def frames(seg, start=0, end=None, step=1):
    fs = sorted(os.listdir(os.path.join(SCR, "rec2", seg)))[start:end][::step]
    return [os.path.join(SCR, "rec2", seg, f) for f in fs]

def text_lines(dr, lines, y, fnt, gap=12):
    for txt, col in lines:
        w = dr.textlength(txt, font=fnt)
        dr.text(((W - w) / 2, y), txt, font=fnt, fill=col)
        y += fnt.size + gap
    return y

def caption_layer(lines, k):
    """Texto superior con pequeño 'pop' en los primeros 7 fotogramas."""
    lay = Image.new("RGBA", (W, 420), (0, 0, 0, 0))
    fnt = CAP if max(ImageDraw.Draw(lay).textlength(l, font=CAP) for l, _ in lines) < 980 else CAPS
    text_lines(ImageDraw.Draw(lay), lines, 120, fnt)
    p = min(1, k / 7)
    s = 0.9 + 0.1 * (1 - (1 - p) ** 3)
    if s < 1:
        lay2 = lay.resize((int(W * s), int(420 * s)))
        out = Image.new("RGBA", (W, 420), (0, 0, 0, 0)); out.paste(lay2, ((W - lay2.width) // 2, (420 - lay2.height) // 2))
        lay = out
    if p < 1:
        a = lay.split()[3].point(lambda v: int(v * p)); lay.putalpha(a)
    return lay

screen_cache = {}
def screen(path):
    if path not in screen_cache:
        if len(screen_cache) > 40: screen_cache.clear()
        screen_cache[path] = Image.open(path).convert("RGB").resize((SW, SH), Image.LANCZOS)
    return screen_cache[path]

ff = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                       "-c:v", "libx264", "-preset", "medium", "-crf", "19", "-pix_fmt", "yuv420p", "-movflags", "+faststart", OUT], stdin=subprocess.PIPE)
emit = lambda im: ff.stdin.write(im.convert("RGB").tobytes())

# ---------------- 1) GANCHO ----------------
msgs = ["¿Tienes hueco mañana?", "¿Me cambias la cita del jueves?", "Perdona, hoy no puedo ir", "¿Cuánto te debía al final?", "¿A qué hora era la cita?", "¿Me mandas la factura?"]
times = ["21:47", "22:03", "22:15", "22:31", "22:58", "23:12"]
def bubble(i, txt):
    w = int(max(BUB.getlength(txt), 200) + 120); h = 150
    b = Image.new("RGBA", (w, h), (0, 0, 0, 0)); dr = ImageDraw.Draw(b)
    dr.rounded_rectangle((0, 0, w - 1, h - 1), 34, fill=(255, 255, 255, 245))
    dr.ellipse((26, 30, 86, 90), fill=(220, 231, 241)); dr.text((56, 60), "?", font=BUB, fill=NAVY, anchor="mm")
    dr.text((108, 26), f"Cliente · {times[i]}", font=BUBS, fill=(92, 120, 147))
    dr.text((108, 66), txt, font=BUB, fill=INK)
    return b
bubbles = [bubble(i, m) for i, m in enumerate(msgs)]
xs = [70, 150, 60, 130, 80, 170]
N1 = 78  # 2,6 s
for k in range(N1):
    im = BG.copy().convert("RGBA"); dr = ImageDraw.Draw(im)
    text_lines(dr, [("Tu móvil a las 23:00", WHITE), ("si tienes un negocio con citas:", CEL)], 150, CAPS)
    for i, bb in enumerate(bubbles):
        t0 = 4 + i * 10
        if k < t0: continue
        p = min(1, (k - t0) / 6); s = 0.6 + 0.4 * (1 - (1 - p) ** 3)
        b2 = bb.resize((int(bb.width * s), int(bb.height * s)))
        shake = int(6 * math.sin(k * 2.1 + i)) if k > 60 else 0
        im.alpha_composite(b2, (xs[i] + (bb.width - b2.width) // 2 + shake, 470 + i * 190 + (bb.height - b2.height) // 2))
    emit(im)
# corte: "Así se acaba"
for k in range(30):
    im = BG.copy(); dr = ImageDraw.Draw(im)
    p = min(1, k / 6); f = font("InterDisplay-Black.otf", int(120 * (0.85 + 0.15 * p)))
    text_lines(dr, [("Esto se acaba", WHITE), ("hoy.", CEL)], 760, f, 20)
    emit(im)

# ---------------- 2) LA APP ----------------
segs = [
    ([("Abres Zenzia y ves", WHITE), ("todo tu día", CEL)], frames("dashboard")),
    ([("Tu agenda,", WHITE), ("siempre ordenada", CEL)], frames("agenda")),
    ([("Tus clientes reservan", WHITE), ("solos, 24/7", CEL)], frames("reserva", 0, 120) + frames("reserva", 120, None, 1)),
    ([("Cada paciente, con su", WHITE), ("próxima cita y WhatsApp", CEL)], frames("pacientes")),
    ([("Sabes quién te debe", WHITE), ("y se lo reclamas en 1 toque", CEL)], frames("cobros")),
    ([("Y las facturas,", WHITE), ("hechas solas", CEL)], frames("facturas", 0, 75)),
]
prev_last = None
for si, (lines, fl) in enumerate(segs):
    for k, fp in enumerate(fl):
        im = BASE.copy()
        scr = screen(fp)
        if prev_last is not None and k < 6:  # fundido entre pantallas
            scr = Image.blend(prev_last, scr, (k + 1) / 6)
        im.paste(scr, (PX, PY), mask)
        im = im.convert("RGBA"); im.alpha_composite(caption_layer(lines, k), (0, 0))
        emit(im)
    prev_last = screen(fl[-1])

# ---------------- 3) CIERRE ----------------
for k in range(84):
    im = BG.copy().convert("RGBA"); dr = ImageDraw.Draw(im)
    p = min(1, k / 8)
    wm = WMW.resize((int(WMW.width * 1.25), int(WMW.height * 1.25)))
    im.alpha_composite(wm, ((W - wm.width) // 2, 560))
    text_lines(dr, [("Agenda, reservas, cobros", WHITE), ("y facturas en una app", CEL)], 860, CAPS)
    bw, bh = 640, 120; bx, by = (W - bw) // 2, 1110
    dr.rounded_rectangle((bx, by, bx + bw, by + bh), 60, fill=WHITE)
    dr.text((W / 2, by + bh / 2), "Pruébalo 14 días gratis", font=font("Inter-ExtraBold.otf", 46), fill=NAVY, anchor="mm")
    dr.text((W / 2, by + bh + 80), "zenzia.es", font=font("Inter-Bold.otf", 44), fill=(197, 214, 230), anchor="mm")
    if p < 1: im = Image.blend(BG.convert("RGBA"), im, p)
    emit(im)

ff.stdin.close(); ff.wait()
print("ok", OUT)
