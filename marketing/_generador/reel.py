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
ease = lambda t: 1 - (1 - min(max(t, 0), 1)) ** 3
msgs = ["¿Tienes hueco mañana?", "¿Me cambias la cita del jueves?", "Perdona, hoy no puedo ir", "¿Cuánto te debía al final?",
        "¿A qué hora era la cita?", "¿Me mandas la factura?", "¿Mañana a las 10 puedes?", "Al final no voy, lo siento",
        "¿Sigue en pie lo del martes?", "¿Me pasas tu Bizum?", "¿Te queda algo esta semana?", "Llego 15 min tarde"]
names = ["Laura", "Carlos", "Marta", "Sergio", "Ana", "Javier", "Lucía", "Pedro", "Elena", "Pablo", "Sara", "Diego"]
BUB2 = font("Inter-SemiBold.otf", 38); BUBN = font("Inter-Bold.otf", 28); BUBT = font("Inter-Medium.otf", 26)
def notif(i):
    w, h = 900, 136
    b = Image.new("RGBA", (w, h), (0, 0, 0, 0)); dr = ImageDraw.Draw(b)
    dr.rounded_rectangle((0, 0, w - 1, h - 1), 34, fill=(255, 255, 255, 240))
    dr.ellipse((24, 28, 104, 108), fill=(220, 231, 241))
    dr.text((64, 68), names[i][0], font=font("Inter-Bold.otf", 38), fill=NAVY, anchor="mm")
    dr.text((128, 22), names[i], font=BUBN, fill=INK)
    dr.text((w - 30, 24), "ahora", font=BUBT, fill=(92, 120, 147), anchor="ra")
    dr.text((128, 62), msgs[i], font=BUB2, fill=(40, 60, 82))
    return b
NOT = [notif(i) for i in range(len(msgs))]
HK = font("InterDisplay-Black.otf", 92)
N_A = 84                     # 2,8 s de avalancha
EVERY = 6                    # una notificación cada 0,2 s
FEED_Y, STEP = 620, 156
for k in range(N_A):
    im = BG.copy().convert("RGBA")
    # titular: visible desde el fotograma 0, con un pequeño "golpe" de escala
    s = 1.12 - 0.12 * ease(k / 6)
    lay = Image.new("RGBA", (W, 520), (0, 0, 0, 0))
    text_lines(ImageDraw.Draw(lay), [("Si llevas tu negocio", WHITE), ("por WhatsApp,", WHITE), ("mira esto", CEL)], 150, HK, 8)
    if s != 1:
        l2 = lay.resize((int(W * s), int(520 * s))); lay = Image.new("RGBA", (W, 520), (0, 0, 0, 0)); lay.paste(l2, ((W - l2.width) // 2, (520 - l2.height) // 2))
    im.alpha_composite(lay, (0, 0))
    # avalancha de notificaciones: la nueva entra arriba y empuja a las demás
    ke = k + 16                                  # arranca con 3 notificaciones ya en pantalla
    arrived = min(len(NOT), ke // EVERY + 1)
    since = ke - (arrived - 1) * EVERY
    shake = int(10 * math.sin(k * 2.7) * max(0, 1 - since / 5))
    for j in range(arrived):
        idx = arrived - 1 - j                     # j=0 es la más nueva
        y = FEED_Y + j * STEP - int(STEP * (1 - ease(since / 4)))
        b = NOT[idx]
        if j == 0:
            p = ease(since / 4); sc = 0.85 + 0.15 * p
            b = b.resize((int(b.width * sc), int(b.height * sc)))
            a = b.split()[3].point(lambda v: int(v * p)); b.putalpha(a)
        if y > H: continue
        im.alpha_composite(b, ((W - b.width) // 2 + shake, max(y, FEED_Y - 10) + (NOT[0].height - b.height) // 2))
    # contador rojo de mensajes sin leer
    cnt = int(6 + 41 * ease(k / N_A * 1.1))
    bx, by, r = W - 110, FEED_Y - 70, 52 + int(6 * max(0, 1 - since / 4))
    ImageDraw.Draw(im).ellipse((bx - r, by - r, bx + r, by + r), fill=(229, 57, 53))
    ImageDraw.Draw(im).text((bx, by), str(cnt), font=font("Inter-Black.otf", 44), fill=WHITE, anchor="mm")
    emit(im)
# destello y giro
for k in range(3):
    emit(Image.new("RGB", (W, H), (255, 255, 255)) if k < 2 else BG.copy())
for k in range(27):
    im = BG.copy(); dr = ImageDraw.Draw(im)
    p = ease(k / 7); f = font("InterDisplay-Black.otf", int(118 * (1.25 - 0.25 * p)))
    text_lines(dr, [("Hay una forma", WHITE), ("mucho mejor", CEL)], 760 - int(30 * (1 - p)), f, 20)
    if k > 10:
        dr.text((W / 2, 1120 + int(14 * math.sin(k / 2.5))), "↓", font=font("Inter-Black.otf", 110), fill=CEL, anchor="mm")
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
