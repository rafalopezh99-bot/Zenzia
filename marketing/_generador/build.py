"""Genera las piezas de la semana 1 de Zenzia como HTML -> PNG (Playwright) y el Reel (ffmpeg)."""
import base64, pathlib, subprocess, sys

SCR = pathlib.Path(__file__).parent
OUT = pathlib.Path(sys.argv[1])
OUT.mkdir(parents=True, exist_ok=True)

def b64(p):
    return "data:image/png;base64," + base64.b64encode((SCR / p).read_bytes()).decode()

WM = b64("zenzia-wordmark.png")
WMW = b64("wordmark-white.png")

NAVY, INK, CEL, PALE, MUTED, LINE = "#163e6e", "#0b2a4a", "#2f9ce0", "#f1f6fb", "#5c7893", "#dce7f1"

BASE_CSS = f"""
*{{margin:0;padding:0;box-sizing:border-box}}
body{{font-family:'Inter',sans-serif;-webkit-font-smoothing:antialiased}}
.c{{position:relative;overflow:hidden;display:flex;flex-direction:column}}
.dark{{background:radial-gradient(1200px 900px at 85% -10%,#1f5a96 0%,{INK} 55%,#071d34 100%);color:#fff}}
.light{{background:{PALE};color:{INK}}}
.white{{background:#fff;color:{INK}}}
.eyebrow{{font-size:30px;font-weight:700;letter-spacing:.14em;text-transform:uppercase;color:{CEL}}}
.foot{{position:absolute;left:90px;right:90px;bottom:70px;display:flex;justify-content:space-between;align-items:center;font-size:28px;font-weight:600}}
.foot img{{height:52px}}
.dot{{display:inline-block;width:18px;height:18px;border-radius:50%;background:{CEL}}}
.chip{{display:inline-flex;align-items:center;gap:16px;border-radius:999px;padding:18px 34px;font-weight:700}}
"""

def page(w, h, body, extra=""):
    return f"<!doctype html><html><head><meta charset='utf-8'><style>{BASE_CSS}{extra}</style></head><body><div class='c' style='width:{w}px;height:{h}px'>{body}</div></body></html>"

# ---------------------------------------------------------------- Carrusel
SENALES = [
    ("Gestionas las citas por WhatsApp, a cualquier hora",
     "Mensajes a las 23:00, huecos que se cruzan y un móvil que no para.",
     "Tus clientes reservan solos, 24/7, desde un enlace."),
    ("Hay clientes que no vienen y no avisan",
     "Cada hueco vacío es dinero que no vuelve.",
     "Recordatorio automático por email antes de cada cita."),
    ("No sabes cuánto te deben ahora mismo",
     "Lo apuntas «para luego» y luego nunca llega.",
     "Cobrado y pendiente de un vistazo, y reclamación por WhatsApp."),
    ("Haces las facturas a mano a final de mes",
     "Horas de papeleo que podrías dedicar a tus clientes.",
     "Al cobrar la cita se genera la factura, con VeriFactu."),
    ("Clientes que dejaron de venir… y no te diste cuenta",
     "Recuperar a un cliente cuesta menos que conseguir uno nuevo.",
     "Zenzia te avisa de los clientes inactivos."),
]
N = len(SENALES) + 2
W, H = 1080, 1350

def foot(i, dark):
    return f"<div class='foot' style='color:{'#9fc3e6' if dark else MUTED}'><img src='{WMW if dark else WM}'><span>{i}/{N}</span></div>"

slides = []
slides.append(f"""<div class='c dark' style='width:{W}px;height:{H}px;padding:120px 90px'>
  <div class='eyebrow'>Para negocios con citas</div>
  <div style='font-size:104px;font-weight:900;line-height:1.02;letter-spacing:-.035em;margin-top:44px'>
    5 señales de que tu agenda te está <span style='color:{CEL}'>costando dinero</span></div>
  <div style='margin-top:56px;font-size:36px;line-height:1.4;color:#c5d6e6;max-width:820px'>Fisios, nutricionistas, entrenadores, centros de estética… ¿cuántas te pasan?</div>
  <div class='chip' style='margin-top:auto;margin-bottom:110px;align-self:flex-start;background:{CEL};color:#fff;font-size:34px'>Desliza <span style='font-size:40px'>→</span></div>
  {foot(1, True)}</div>""")

for k, (t, d, s) in enumerate(SENALES):
    slides.append(f"""<div class='c light' style='width:{W}px;height:{H}px;padding:110px 90px'>
  <div style='font-size:220px;font-weight:900;line-height:.9;letter-spacing:-.05em;color:{CEL}'>0{k+1}</div>
  <div style='font-size:78px;font-weight:900;line-height:1.06;letter-spacing:-.03em;margin-top:40px'>{t}</div>
  <div style='font-size:36px;line-height:1.45;color:{MUTED};margin-top:36px;max-width:860px'>{d}</div>
  <div style='margin-top:auto;margin-bottom:120px;background:#fff;border:2px solid {LINE};border-left:12px solid {NAVY};border-radius:28px;padding:38px 44px'>
    <div style='font-size:26px;font-weight:800;letter-spacing:.12em;text-transform:uppercase;color:{NAVY}'>Con Zenzia</div>
    <div style='font-size:38px;font-weight:600;line-height:1.35;margin-top:12px'>{s}</div></div>
  {foot(k+2, False)}</div>""")

slides.append(f"""<div class='c dark' style='width:{W}px;height:{H}px;padding:120px 90px'>
  <div class='eyebrow'>¿Has marcado 3 o más?</div>
  <div style='font-size:92px;font-weight:900;line-height:1.04;letter-spacing:-.035em;margin-top:44px'>No es desorden.<br><span style='color:{CEL}'>Te faltan herramientas.</span></div>
  <div style='margin-top:52px;font-size:38px;line-height:1.45;color:#c5d6e6;max-width:860px'>Agenda, reservas online, recordatorios, cobros y facturas en una sola app, adaptada a tu sector.</div>
  <div style='margin-top:auto;margin-bottom:120px'>
    <div class='chip' style='background:#fff;color:{NAVY};font-size:40px;padding:26px 46px'>Pruébalo 14 días gratis</div>
    <div style='margin-top:30px;font-size:34px;color:#c5d6e6'>Desde 14,99 €/mes · <b style='color:#fff'>zenzia.es</b></div></div>
  {foot(N, True)}</div>""")

# ---------------------------------------------------------------- Reel
RW, RH = 1080, 1920

def phone(inner):
    return f"""<div style='margin:0 auto;width:620px;height:1260px;border-radius:84px;background:#0a1626;padding:22px;box-shadow:0 60px 120px rgba(0,0,0,.45)'>
  <div style='width:100%;height:100%;border-radius:64px;background:#fff;overflow:hidden;position:relative;color:{INK}'>
   <div style='position:absolute;top:18px;left:50%;transform:translateX(-50%);width:170px;height:44px;border-radius:30px;background:#0a1626'></div>
   <div style='background:{INK};color:#fff;padding:100px 44px 40px'>
     <div style='font-size:24px;color:#9fc3e6;font-weight:600'>Fisioterapia Ejemplo</div>
     <div style='font-size:44px;font-weight:800;margin-top:6px'>Reserva tu cita</div>
     <div style='font-size:22px;color:#c5d6e6;margin-top:10px'>Sin registrarte ni crear cuenta</div></div>
   <div style='padding:36px 40px'>{inner}</div></div></div>"""

def cal(sel=None):
    days = "".join(
        f"<div style='height:62px;display:flex;align-items:center;justify-content:center;border-radius:16px;font-size:26px;font-weight:{800 if d==sel else 600};"
        f"background:{NAVY if d==sel else ('#e3ecf6' if d>=9 and d%7 not in (0,6) else 'transparent')};color:{'#fff' if d==sel else (INK if d>=9 else '#b6c6d6')}'>{d}</div>"
        for d in range(1, 29))
    head = "".join(f"<div style='text-align:center;font-size:20px;font-weight:700;color:{MUTED}'>{x}</div>" for x in "LMXJVSD")
    return f"""<div style='font-size:30px;font-weight:800;margin-bottom:20px'>Elige un día</div>
<div style='font-size:24px;color:{MUTED};margin-bottom:18px;font-weight:600'>Marzo</div>
<div style='display:grid;grid-template-columns:repeat(7,1fr);gap:8px'>{head}{days}</div>"""

def slots(sel=None):
    ts = ["09:00", "09:45", "10:30", "11:15", "12:00", "16:00", "16:45", "17:30", "18:15"]
    cells = "".join(
        f"<div style='padding:22px 0;text-align:center;border-radius:18px;font-size:28px;font-weight:700;border:2px solid {NAVY if t==sel else LINE};background:{NAVY if t==sel else '#fff'};color:{'#fff' if t==sel else INK}'>{t}</div>"
        for t in ts)
    return f"""<div style='font-size:24px;color:{MUTED};font-weight:600'>Martes, 10 de marzo</div>
<div style='font-size:30px;font-weight:800;margin:10px 0 24px'>Elige una hora</div>
<div style='display:grid;grid-template-columns:repeat(3,1fr);gap:14px'>{cells}</div>"""

def form():
    f = lambda l, v: f"<div style='font-size:22px;color:{MUTED};font-weight:700;margin:22px 0 10px'>{l}</div><div style='border:2px solid {LINE};border-radius:16px;padding:20px 22px;font-size:28px'>{v}</div>"
    return f"""<div style='font-size:24px;color:{MUTED};font-weight:600'>Mar 10 de marzo · 10:30</div>
<div style='font-size:30px;font-weight:800;margin:10px 0 6px'>Tus datos</div>
{f('Nombre','Laura Jiménez')}{f('Teléfono','600 000 000')}
<div style='margin-top:40px;background:{NAVY};color:#fff;text-align:center;border-radius:20px;padding:28px;font-size:30px;font-weight:800'>Confirmar cita</div>"""

def done():
    return f"""<div style='text-align:center;padding-top:110px'>
<div style='width:150px;height:150px;border-radius:50%;background:#e3f3e8;margin:0 auto;display:flex;align-items:center;justify-content:center'>
<svg width='80' height='80' viewBox='0 0 24 24' fill='none' stroke='#1f9d55' stroke-width='3' stroke-linecap='round' stroke-linejoin='round'><path d='M20 6 9 17l-5-5'/></svg></div>
<div style='font-size:46px;font-weight:900;margin-top:40px'>¡Cita reservada!</div>
<div style='font-size:28px;color:{MUTED};margin-top:16px;line-height:1.4'>Martes, 10 de marzo<br>a las 10:30</div></div>"""

def reel(top, inner=None, bottom=""):
    mid = phone(inner) if inner else ""
    return f"""<div class='c dark' style='width:{RW}px;height:{RH}px;padding:150px 80px 0;align-items:stretch'>
  <div style='text-align:center;font-size:76px;font-weight:900;line-height:1.08;letter-spacing:-.03em;min-height:200px'>{top}</div>
  <div style='margin-top:50px'>{mid}</div>{bottom}</div>"""

agenda = f"""<div style='margin:50px auto 0;width:860px;background:#fff;color:{INK};border-radius:40px;padding:44px;box-shadow:0 50px 100px rgba(0,0,0,.4)'>
 <div style='display:flex;justify-content:space-between;align-items:center'><img src='{WM}' style='height:48px'><div style='font-size:26px;color:{MUTED};font-weight:700'>Agenda · Mar 10</div></div>
 {''.join(f"<div style='display:flex;gap:24px;align-items:center;margin-top:26px;padding:26px 28px;border-radius:22px;background:{bg};border-left:10px solid {bl}'><div style='font-size:30px;font-weight:800;width:110px'>{h}</div><div><div style='font-size:30px;font-weight:700'>{n}</div><div style='font-size:24px;color:{MUTED};margin-top:4px'>{s}</div></div></div>" for h,n,s,bg,bl in [("09:00","Carlos Ortega","Sesión de seguimiento",PALE,LINE),("10:30","Laura Jiménez","Nueva · reserva online","#e8f4fd",CEL),("12:00","Marta Ruiz","Primera visita",PALE,LINE)])}
</div>"""

scenes = [
    f"""<div class='c dark' style='width:{RW}px;height:{RH}px;padding:0 90px;justify-content:center'>
      <div class='eyebrow' style='font-size:36px'>Martes · 23:47</div>
      <div style='font-size:120px;font-weight:900;line-height:1.02;letter-spacing:-.04em;margin-top:40px'>Tu cliente quiere una cita.</div>
      <div style='font-size:120px;font-weight:900;line-height:1.02;letter-spacing:-.04em;margin-top:30px;color:{CEL}'>Tú estás durmiendo.</div></div>""",
    reel("1. Abre tu enlace<br><span style='color:" + CEL + "'>y elige día</span>", cal(10)),
    reel("2. Elige una hora<br><span style='color:" + CEL + "'>libre</span>", slots("10:30")),
    reel("3. Deja sus datos<br><span style='color:" + CEL + "'>y confirma</span>", form()),
    reel("Listo.<br><span style='color:" + CEL + "'>Sin llamadas ni WhatsApps.</span>", done()),
    reel("A la mañana siguiente,<br><span style='color:" + CEL + "'>ya está en tu agenda.</span>", None, agenda),
    f"""<div class='c dark' style='width:{RW}px;height:{RH}px;padding:0 90px;justify-content:center;align-items:center;text-align:center'>
      <img src='{WMW}' style='height:150px'>
      <div style='font-size:84px;font-weight:900;line-height:1.06;letter-spacing:-.03em;margin-top:80px'>Reservas online<br><span style='color:{CEL}'>24 horas, 7 días.</span></div>
      <div class='chip' style='margin-top:80px;background:#fff;color:{NAVY};font-size:44px;padding:30px 54px'>Pruébalo 14 días gratis</div>
      <div style='margin-top:36px;font-size:40px;color:#c5d6e6'>zenzia.es</div></div>""",
]

# ---------------------------------------------------------------- LinkedIn
LI = f"""<div class='c dark' style='width:1200px;height:1200px;padding:110px 100px'>
  <img src='{WMW}' style='height:84px;align-self:flex-start'>
  <div style='font-size:96px;font-weight:900;line-height:1.04;letter-spacing:-.035em;margin-top:90px'>Estoy construyendo el CRM que me habría gustado regalar a cada <span style='color:{CEL}'>fisio, nutri y entrenador</span> que conozco.</div>
  <div style='margin-top:auto;display:flex;flex-wrap:wrap;gap:16px'>
   {''.join(f"<div class='chip' style='background:rgba(255,255,255,.1);border:2px solid rgba(255,255,255,.22);font-size:30px;padding:16px 30px'><span class='dot'></span>{x}</div>" for x in ["Reservas 24/7","Recordatorios","Cobros","Facturas con VeriFactu","Adaptado a tu sector"])}
  </div></div>"""

# ---------------------------------------------------------------- Render
import json
jobs = [(f"carrusel-5-senales/{i+1:02d}.png", W, H, s) for i, s in enumerate(slides)]
jobs += [(f"reel-reservas/escena-{i+1}.png", RW, RH, s) for i, s in enumerate(scenes)]
jobs += [("linkedin-presentacion.png", 1200, 1200, LI)]
H_DIR = SCR / "html"; H_DIR.mkdir(exist_ok=True)
jl = []
for k, (name, w, h, body) in enumerate(jobs):
    f = H_DIR / f"{k}.html"; f.write_text(page(w, h, body), encoding="utf-8")
    dest = OUT / name; dest.parent.mkdir(parents=True, exist_ok=True)
    jl.append({"html": str(f), "w": w, "h": h, "out": str(dest)})
(SCR / "jobs.json").write_text(json.dumps(jl))
subprocess.run(["node", str(SCR / "shot.js"), str(SCR / "jobs.json")], check=True)

# Reel: 7 escenas, crossfade de 0.4 s
dur = [2.6, 2.4, 2.4, 2.4, 2.4, 2.8, 3.2]
fd = 0.4
d = OUT / "reel-reservas"
inputs = []
for i, t in enumerate(dur):
    inputs += ["-loop", "1", "-t", str(t), "-i", str(d / f"escena-{i+1}.png")]
fc, prev, off = [], "0:v", 0.0
for i in range(1, len(dur)):
    off += dur[i - 1] - fd
    out = f"x{i}"
    fc.append(f"[{prev}][{i}:v]xfade=transition=slideleft:duration={fd}:offset={off:.2f}[{out}]")
    prev = out
fc.append(f"[{prev}]format=yuv420p,fps=30[v]")
subprocess.run(["ffmpeg", "-y", "-loglevel", "error", *inputs, "-filter_complex", ";".join(fc), "-map", "[v]",
                "-c:v", "libx264", "-crf", "20", "-movflags", "+faststart", str(OUT / "reel-reservas.mp4")], check=True)
print("ok")
