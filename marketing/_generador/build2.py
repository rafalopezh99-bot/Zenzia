"""Piezas pendientes de la semana 1 (8 y 11 dic) y semana 2 (14-19 dic)."""
import base64, json, pathlib, subprocess, sys

SCR = pathlib.Path(__file__).parent
ROOT = pathlib.Path(sys.argv[1])  # .../marketing
b64 = lambda p: "data:image/png;base64," + base64.b64encode((SCR / p).read_bytes()).decode()
WM, WMW = b64("zenzia-wordmark.png"), b64("wordmark-white.png")
NAVY, INK, CEL, PALE, MUTED, LINE = "#163e6e", "#0b2a4a", "#2f9ce0", "#f1f6fb", "#5c7893", "#dce7f1"

CSS = f"""*{{margin:0;padding:0;box-sizing:border-box}}body{{font-family:Inter,sans-serif;-webkit-font-smoothing:antialiased}}
.c{{position:relative;overflow:hidden;display:flex;flex-direction:column}}
.dark{{background:radial-gradient(1200px 900px at 85% -10%,#1f5a96 0%,{INK} 55%,#071d34 100%);color:#fff}}
.light{{background:{PALE};color:{INK}}}
.eyebrow{{font-size:30px;font-weight:700;letter-spacing:.14em;text-transform:uppercase;color:{CEL}}}
.foot{{position:absolute;left:90px;right:90px;bottom:70px;display:flex;justify-content:space-between;align-items:center;font-size:28px;font-weight:600}}
.foot img{{height:52px}}
.chip{{display:inline-flex;align-items:center;gap:16px;border-radius:999px;padding:18px 34px;font-weight:700}}
.dot{{display:inline-block;width:16px;height:16px;border-radius:50%;background:{CEL}}}
.h1{{font-weight:900;letter-spacing:-.035em;line-height:1.04}}
.card{{background:#fff;border:2px solid {LINE};border-radius:28px;padding:36px 40px;color:{INK}}}"""

def page(w, h, body):
    return f"<!doctype html><html><head><meta charset='utf-8'><style>{CSS}</style></head><body><div style='width:{w}px;height:{h}px'>{body}</div></body></html>"

def foot(i, n, dark):
    return f"<div class='foot' style='color:{'#9fc3e6' if dark else MUTED}'><img src='{WMW if dark else WM}'><span>{i}/{n}</span></div>"

W, H = 1080, 1350
jobs = []
def add(path, w, h, body): jobs.append((path, w, h, body))

# ===================== Semana 1 pendiente =====================
S1 = "semana-1"
# Historia martes 8: encuesta (deja hueco para el sticker)
add(f"{S1}/historia-08-dic-encuesta.png", 1080, 1920, f"""<div class='c dark' style='width:1080px;height:1920px;padding:220px 90px'>
 <div class='eyebrow' style='font-size:34px'>Encuesta</div>
 <div class='h1' style='font-size:100px;margin-top:40px'>¿Cuál de las 5 señales te pasa <span style='color:{CEL}'>más?</span></div>
 <div style='margin-top:50px;font-size:38px;line-height:1.6;color:#c5d6e6'>01 · Citas por WhatsApp<br>02 · Clientes que no avisan<br>03 · No sé cuánto me deben<br>04 · Facturas a mano<br>05 · Clientes que no vuelven</div>
 <div style='margin-top:70px;height:300px;border:4px dashed rgba(255,255,255,.25);border-radius:40px;display:flex;align-items:center;justify-content:center;font-size:30px;color:rgba(255,255,255,.45)'>Pon aquí el sticker de encuesta</div>
 <img src='{WMW}' style='position:absolute;bottom:120px;left:50%;transform:translateX(-50%);height:70px'></div>""")

# Post viernes 11: planes
plans = [("Start", "14,99", "Ordena tu negocio", ["1 profesional", "Agenda y fichas de cliente", "Cobros y facturas con VeriFactu"], False),
         ("Smart", "34,99", "Adaptado a tu sector", ["Hasta 3 profesionales", "Reservas online 24/7", "Recordatorios y reseñas", "Módulos de tu sector"], True),
         ("Pro", "49,99", "La IA trabaja contigo", ["Hasta 10 profesionales", "Asistente de IA", "Portal del cliente", "Web con reservas"], False)]
cards = "".join(f"""<div style='flex:1;border-radius:30px;padding:34px 28px;background:{'#fff' if f else 'rgba(255,255,255,.07)'};color:{INK if f else '#fff'};border:2px solid {'#fff' if f else 'rgba(255,255,255,.18)'};display:flex;flex-direction:column'>
 <div style='font-size:24px;font-weight:800;letter-spacing:.1em;text-transform:uppercase;color:{CEL}'>{'Recomendado' if f else '&nbsp;'}</div>
 <div style='font-size:52px;font-weight:900;margin-top:8px'>{n}</div>
 <div style='font-size:24px;color:{MUTED if f else '#c5d6e6'};margin-top:6px;min-height:60px'>{c}</div>
 <div style='margin-top:18px;white-space:nowrap'><span style='font-size:50px;font-weight:900;letter-spacing:-.03em'>{p} €</span><span style='font-size:24px;color:{MUTED if f else '#c5d6e6'}'>/mes</span></div>
 <div style='margin-top:24px;font-size:24px;line-height:1.5'>{''.join(f"<div style='display:flex;gap:12px;margin-top:10px'><span class='dot' style='margin-top:10px;flex:none;width:10px;height:10px'></span>{x}</div>" for x in fs)}</div></div>"""
                for n, p, c, fs, f in plans)
add(f"{S1}/post-11-dic-planes.png", W, H, f"""<div class='c dark' style='width:{W}px;height:{H}px;padding:100px 60px'>
 <div style='padding:0 30px'><div class='eyebrow'>Planes</div>
 <div class='h1' style='font-size:76px;margin-top:26px'>¿Qué plan encaja con <span style='color:{CEL}'>tu negocio?</span></div></div>
 <div style='display:flex;gap:18px;margin-top:56px'>{cards}</div>
 <div style='margin-top:auto;margin-bottom:110px;padding:0 30px;font-size:32px;color:#c5d6e6'>Prueba gratis 14 días · <b style='color:#fff'>zenzia.es</b></div>
 <div class='foot' style='color:#9fc3e6'><img src='{WMW}'><span></span></div></div>""")

# ===================== Semana 2 =====================
S2 = "semana-2"
# --- Carrusel VeriFactu (lunes 14)
vf = [
    ("Qué es", "Un sistema de Hacienda para que las facturas no se puedan modificar ni borrar sin dejar rastro.", "Cada factura queda registrada y encadenada con la anterior."),
    ("A quién afecta", "A empresas y autónomos que hacen sus facturas con un programa informático.", "País Vasco y Navarra tienen su propio sistema (TicketBAI)."),
    ("Qué cambia en tu factura", "Tus facturas llevarán un código QR que permite a tu cliente comprobarlas en Hacienda.", "Lo genera el programa automáticamente."),
    ("Qué tienes que hacer", "Usar un programa de facturación adaptado a VeriFactu antes de que sea obligatorio.", "Las fechas se han aplazado varias veces: confírmalas con tu gestoría."),
]
NV = len(vf) + 2
vslides = [f"""<div class='c dark' style='width:{W}px;height:{H}px;padding:120px 90px'>
 <div class='eyebrow'>Facturación</div>
 <div class='h1' style='font-size:118px;margin-top:44px'>VeriFactu<br><span style='color:{CEL}'>sin tecnicismos.</span></div>
 <div style='margin-top:56px;font-size:38px;line-height:1.4;color:#c5d6e6;max-width:860px'>Lo que es, a quién afecta y qué tienes que hacer, en 4 diapositivas.</div>
 <div class='chip' style='margin-top:auto;margin-bottom:110px;align-self:flex-start;background:{CEL};color:#fff;font-size:34px'>Desliza →</div>{foot(1, NV, True)}</div>"""]
for k, (t, d, s) in enumerate(vf):
    vslides.append(f"""<div class='c light' style='width:{W}px;height:{H}px;padding:110px 90px'>
 <div class='eyebrow' style='color:{NAVY}'>{k+1} de 4</div>
 <div class='h1' style='font-size:92px;margin-top:30px'>{t}</div>
 <div style='font-size:56px;line-height:1.3;font-weight:700;margin-top:50px'>{d}</div>
 <div class='card' style='margin-top:auto;margin-bottom:120px;border-left:12px solid {CEL};font-size:34px;line-height:1.4;color:{MUTED}'>{s}</div>{foot(k+2, NV, False)}</div>""")
vslides.append(f"""<div class='c dark' style='width:{W}px;height:{H}px;padding:120px 90px'>
 <div class='eyebrow'>Con Zenzia</div>
 <div class='h1' style='font-size:92px;margin-top:44px'>Tus facturas, <span style='color:{CEL}'>con VeriFactu incluido.</span></div>
 <div style='margin-top:52px;font-size:38px;line-height:1.45;color:#c5d6e6;max-width:860px'>Cobras la cita y la factura se genera sola, con su QR. Sin programas aparte.</div>
 <div style='margin-top:auto;margin-bottom:120px'><div class='chip' style='background:#fff;color:{NAVY};font-size:40px;padding:26px 46px'>Pruébalo 14 días gratis</div>
 <div style='margin-top:30px;font-size:34px;color:#c5d6e6'>Guárdalo para tenerlo a mano · <b style='color:#fff'>zenzia.es</b></div></div>{foot(NV, NV, True)}</div>""")
for i, s in enumerate(vslides): add(f"{S2}/lunes-14-carrusel-verifactu/{i+1:02d}.png", W, H, s)

# --- LinkedIn martes 15: sectores
sect = [("Fisioterapia", ["Historial", "Seguimiento del dolor", "Bonos"]), ("Nutrición", ["Historial", "Peso y medidas", "Bonos"]),
        ("Estética", ["Fotos antes/después", "Consentimientos", "Bonos"]), ("Taller", ["Ficha del vehículo", "Presupuestos"]),
        ("Psicología", ["Historial", "Consentimientos", "Bonos"]), ("Entrenador", ["Seguimiento", "Bonos"])]
grid = "".join(f"<div style='background:rgba(255,255,255,.07);border:2px solid rgba(255,255,255,.16);border-radius:24px;padding:26px 28px'><div style='font-size:32px;font-weight:800'>{n}</div><div style='font-size:22px;color:#c5d6e6;margin-top:10px;line-height:1.5'>{' · '.join(m)}</div></div>" for n, m in sect)
add(f"{S2}/martes-15-linkedin-sectores.png", 1200, 1200, f"""<div class='c dark' style='width:1200px;height:1200px;padding:100px'>
 <div class='h1' style='font-size:80px'>Un fisio y un taller no deberían usar <span style='color:{CEL}'>el mismo programa.</span></div>
 <div style='font-size:32px;color:#c5d6e6;margin-top:30px'>Mismo motor. Distintas herramientas según el negocio.</div>
 <div style='display:grid;grid-template-columns:repeat(3,1fr);gap:18px;margin-top:56px'>{grid}</div>
 <img src='{WMW}' style='height:60px;margin-top:auto;align-self:flex-start'></div>""")

# --- Reel miércoles 16: de la cita a la factura
RW, RH = 1080, 1920
def phone(inner, title="Agenda · Hoy"):
    return f"""<div style='margin:50px auto 0;width:620px;height:1260px;border-radius:84px;background:#0a1626;padding:22px;box-shadow:0 60px 120px rgba(0,0,0,.45)'>
 <div style='width:100%;height:100%;border-radius:64px;background:#fff;overflow:hidden;position:relative;color:{INK}'>
  <div style='position:absolute;top:18px;left:50%;transform:translateX(-50%);width:170px;height:44px;border-radius:30px;background:#0a1626'></div>
  <div style='background:{INK};color:#fff;padding:96px 40px 34px;display:flex;justify-content:space-between;align-items:center'><img src='{WMW}' style='height:40px'><span style='font-size:24px;color:#9fc3e6;font-weight:600'>{title}</span></div>
  <div style='padding:34px 36px'>{inner}</div></div></div>"""
def reel(top, inner, title="Agenda · Hoy"):
    return f"<div class='c dark' style='width:{RW}px;height:{RH}px;padding:150px 80px 0'><div class='h1' style='text-align:center;font-size:76px;min-height:200px'>{top}</div>{phone(inner, title)}</div>"
cita = lambda st, bg, btn: f"""<div style='border-radius:24px;background:{PALE};padding:30px;border-left:10px solid {CEL}'>
 <div style='font-size:26px;color:{MUTED};font-weight:700'>10:30 · 45 min</div><div style='font-size:36px;font-weight:800;margin-top:6px'>Laura Jiménez</div>
 <div style='font-size:26px;color:{MUTED};margin-top:4px'>Sesión de fisioterapia · 45 €</div>
 <div style='margin-top:20px;display:inline-block;border-radius:999px;padding:8px 18px;font-size:22px;font-weight:700;background:{bg}'>{st}</div></div>{btn}"""
btn = f"<div style='margin-top:30px;background:{NAVY};color:#fff;text-align:center;border-radius:20px;padding:28px;font-size:32px;font-weight:800'>Marcar como cobrada</div>"
metodo = "".join(f"<div style='border:2px solid {NAVY if m=='Bizum' else LINE};background:{NAVY if m=='Bizum' else '#fff'};color:{'#fff' if m=='Bizum' else INK};border-radius:18px;padding:24px;text-align:center;font-size:28px;font-weight:700'>{m}</div>" for m in ["Efectivo", "Bizum"])
factura = f"""<div style='border:2px solid {LINE};border-radius:24px;padding:30px'>
 <div style='display:flex;justify-content:space-between'><div><div style='font-size:22px;color:{MUTED};font-weight:700'>FACTURA</div><div style='font-size:30px;font-weight:800'>F-2026-0142</div></div>
 <div style='width:110px;height:110px;background:repeating-conic-gradient({INK} 0 25%,#fff 0 50%) 0 0/22px 22px;border-radius:8px'></div></div>
 <div style='margin-top:24px;font-size:24px;color:{MUTED}'>Cliente</div><div style='font-size:28px;font-weight:700'>Laura Jiménez</div>
 <div style='margin-top:20px;display:flex;justify-content:space-between;font-size:26px;border-top:2px solid {LINE};padding-top:18px'><span>Sesión de fisioterapia</span><b>45,00 €</b></div>
 <div style='margin-top:20px;display:inline-block;border-radius:999px;padding:8px 18px;font-size:22px;font-weight:700;background:#e4f4ea;color:#1f7a4a'>VeriFactu ✓</div></div>"""
cobros = f"""<div style='display:grid;grid-template-columns:1fr 1fr;gap:16px'>
 <div style='background:{PALE};border-radius:22px;padding:26px'><div style='font-size:22px;color:{MUTED};font-weight:700'>Cobrado hoy</div><div style='font-size:46px;font-weight:900;margin-top:6px'>180 €</div></div>
 <div style='background:#fdf1e6;border-radius:22px;padding:26px'><div style='font-size:22px;color:#9a4b1d;font-weight:700'>Pendiente</div><div style='font-size:46px;font-weight:900;margin-top:6px;color:#9a4b1d'>45 €</div></div></div>
 {''.join(f"<div style='display:flex;justify-content:space-between;padding:22px 0;border-bottom:2px solid {LINE};font-size:26px'><span>{n}</span><b style='color:{c}'>{e}</b></div>" for n,e,c in [("Laura Jiménez","Cobrado","#1f7a4a"),("Carlos Ortega","Cobrado","#1f7a4a"),("Marta Ruiz","Pendiente","#9a4b1d")])}"""
rscenes = [
    f"""<div class='c dark' style='width:{RW}px;height:{RH}px;padding:0 90px;justify-content:center'>
     <div class='eyebrow' style='font-size:36px'>Final de mes</div>
     <div class='h1' style='font-size:118px;margin-top:40px'>¿Todavía haces las facturas <span style='color:{CEL}'>a mano?</span></div></div>""",
    reel("1. Terminas<br><span style='color:" + CEL + "'>la sesión</span>", cita("Pendiente de cobro", "#fdf1e6;color:#9a4b1d", btn)),
    reel("2. Eliges cómo<br><span style='color:" + CEL + "'>te ha pagado</span>", f"<div style='font-size:30px;font-weight:800;margin-bottom:20px'>Laura Jiménez · 45 €</div><div style='display:grid;grid-template-columns:1fr 1fr;gap:14px'>{metodo}</div><div style='margin-top:30px;background:{NAVY};color:#fff;text-align:center;border-radius:20px;padding:28px;font-size:32px;font-weight:800'>Confirmar cobro</div>", "Cobro"),
    reel("3. La factura<br><span style='color:" + CEL + "'>ya está hecha</span>", factura, "Factura"),
    reel("Y sabes en todo momento<br><span style='color:" + CEL + "'>qué te deben</span>", cobros, "Cobros"),
    f"""<div class='c dark' style='width:{RW}px;height:{RH}px;padding:0 90px;justify-content:center;align-items:center;text-align:center'>
     <img src='{WMW}' style='height:150px'>
     <div class='h1' style='font-size:84px;margin-top:80px'>De la cita a la factura,<br><span style='color:{CEL}'>sin papeleo.</span></div>
     <div class='chip' style='margin-top:80px;background:#fff;color:{NAVY};font-size:44px;padding:30px 54px'>Pruébalo 14 días gratis</div>
     <div style='margin-top:36px;font-size:40px;color:#c5d6e6'>zenzia.es</div></div>""",
]
for i, s in enumerate(rscenes): add(f"{S2}/miercoles-16-reel-factura/escena-{i+1}.png", RW, RH, s)

# --- Carrusel viernes 18: 3 mensajes para reclamar un pago
msgs = [("Suave", "Para el primer aviso", "¡Hola, Laura! 😊 Te escribo porque me consta pendiente el pago de la sesión del día 10 (45 €). Cuando puedas me lo pasas por Bizum. ¡Gracias!"),
        ("Recordatorio", "Si pasa una semana", "Hola, Laura. Te recuerdo que sigue pendiente el pago de la sesión del día 10 (45 €). ¿Te va bien hacerlo esta semana? Si hay algún problema, dímelo y lo vemos."),
        ("Firme", "Si sigue sin pagar", "Hola, Laura. El pago de la sesión del día 10 (45 €) sigue pendiente. Te pido que lo hagas antes del viernes; hasta entonces no podré reservarte nuevas citas. Gracias por entenderlo.")]
NM = len(msgs) + 2
mslides = [f"""<div class='c dark' style='width:{W}px;height:{H}px;padding:120px 90px'>
 <div class='eyebrow'>Plantillas para copiar</div>
 <div class='h1' style='font-size:104px;margin-top:44px'>3 mensajes para reclamar un pago <span style='color:{CEL}'>sin quedar mal</span></div>
 <div style='margin-top:56px;font-size:38px;line-height:1.4;color:#c5d6e6'>Guárdalo para la próxima vez que te deban dinero.</div>
 <div class='chip' style='margin-top:auto;margin-bottom:110px;align-self:flex-start;background:{CEL};color:#fff;font-size:34px'>Desliza →</div>{foot(1, NM, True)}</div>"""]
for k, (t, when, m) in enumerate(msgs):
    mslides.append(f"""<div class='c light' style='width:{W}px;height:{H}px;padding:110px 90px'>
 <div class='eyebrow' style='color:{NAVY}'>Mensaje {k+1} · {when}</div>
 <div class='h1' style='font-size:100px;margin-top:24px'>{t}</div>
 <div style='margin-top:60px;background:#e1f5d6;border-radius:34px 34px 34px 8px;padding:44px 46px;font-size:40px;line-height:1.45;color:#16301a;box-shadow:0 8px 0 rgba(11,42,74,.06);max-width:880px'>{m}
  <div style='text-align:right;font-size:24px;color:#5f7a62;margin-top:14px'>10:02 ✓✓</div></div>
 {foot(k+2, NM, False)}</div>""")
mslides.append(f"""<div class='c dark' style='width:{W}px;height:{H}px;padding:120px 90px'>
 <div class='eyebrow'>Mejor todavía</div>
 <div class='h1' style='font-size:92px;margin-top:44px'>Que no se te escape <span style='color:{CEL}'>ningún pago.</span></div>
 <div style='margin-top:52px;font-size:38px;line-height:1.45;color:#c5d6e6;max-width:860px'>Zenzia te muestra lo pendiente y el tiempo que lleva, y te prepara el mensaje de WhatsApp para enviarlo con un toque.</div>
 <div style='margin-top:auto;margin-bottom:120px'><div class='chip' style='background:#fff;color:{NAVY};font-size:40px;padding:26px 46px'>Pruébalo 14 días gratis</div>
 <div style='margin-top:30px;font-size:34px;color:#c5d6e6'><b style='color:#fff'>zenzia.es</b></div></div>{foot(NM, NM, True)}</div>""")
for i, s in enumerate(mslides): add(f"{S2}/viernes-18-carrusel-reclamar-pagos/{i+1:02d}.png", W, H, s)

# --- Historia sábado 19
add(f"{S2}/sabado-19-historia-encuesta.png", 1080, 1920, f"""<div class='c dark' style='width:1080px;height:1920px;padding:260px 90px'>
 <div class='eyebrow' style='font-size:34px'>Encuesta</div>
 <div class='h1' style='font-size:110px;margin-top:40px'>¿Cobras al momento o <span style='color:{CEL}'>a final de mes?</span></div>
 <div style='margin-top:90px;height:300px;border:4px dashed rgba(255,255,255,.25);border-radius:40px;display:flex;align-items:center;justify-content:center;font-size:30px;color:rgba(255,255,255,.45)'>Pon aquí el sticker de encuesta</div>
 <img src='{WMW}' style='position:absolute;bottom:120px;left:50%;transform:translateX(-50%);height:70px'></div>""")

# ===================== Render =====================
HD = SCR / "html2"; HD.mkdir(exist_ok=True)
jl = []
for k, (name, w, h, body) in enumerate(jobs):
    f = HD / f"{k}.html"; f.write_text(page(w, h, body), encoding="utf-8")
    dest = ROOT / name; dest.parent.mkdir(parents=True, exist_ok=True)
    jl.append({"html": str(f), "w": w, "h": h, "out": str(dest)})
(SCR / "jobs2.json").write_text(json.dumps(jl))
subprocess.run(["node", str(SCR / "shot.js"), str(SCR / "jobs2.json")], check=True)

d = ROOT / S2 / "miercoles-16-reel-factura"
dur = [2.6, 2.6, 2.6, 2.8, 2.6, 3.2]; fd = 0.4
inp = []
for i, t in enumerate(dur): inp += ["-loop", "1", "-t", str(t), "-i", str(d / f"escena-{i+1}.png")]
fc, prev, off = [], "0:v", 0.0
for i in range(1, len(dur)):
    off += dur[i-1] - fd; fc.append(f"[{prev}][{i}:v]xfade=transition=slideleft:duration={fd}:offset={off:.2f}[x{i}]"); prev = f"x{i}"
fc.append(f"[{prev}]format=yuv420p,fps=30[v]")
subprocess.run(["ffmpeg", "-y", "-loglevel", "error", *inp, "-filter_complex", ";".join(fc), "-map", "[v]", "-c:v", "libx264", "-crf", "20",
                "-movflags", "+faststart", str(ROOT / S2 / "miercoles-16-reel-factura.mp4")], check=True)
print("ok", len(jobs))
