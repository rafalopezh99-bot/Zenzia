import sys, subprocess, re, numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
from guiones import VIDEOS

W, H, FPS = 1080, 1920, 30
F = "/usr/share/fonts/opentype/inter/"
f_hook = ImageFont.truetype(F+"InterDisplay-Bold.otf" if False else F+"Inter-ExtraBold.otf", 104)
f_body = ImageFont.truetype(F+"Inter-Bold.otf", 76)
f_mono = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf", 34)
f_year = ImageFont.truetype(F+"Inter-ExtraBold.otf", 420)
RED = (225, 29, 42); WHITE = (245, 242, 236); GREY = (150, 146, 140)
MAXW = 900

def background(year):
    rng = np.random.default_rng(7)
    y, x = np.mgrid[0:H+120, 0:W+120].astype(np.float32)
    cx, cy = (W+120)/2, (H+120)*0.45
    d = np.sqrt(((x-cx)/(W*0.75))**2 + ((y-cy)/(H*0.6))**2)
    v = np.clip(1 - d*0.85, 0, 1)
    img = np.stack([18+30*v, 14+18*v, 14+16*v], -1)
    im = Image.fromarray(img.astype(np.uint8))
    dr = ImageDraw.Draw(im)
    # big faded year
    bb = dr.textbbox((0,0), year, font=f_year)
    dr.text(((W+120-(bb[2]-bb[0]))/2, (H+120)*0.62), year, font=f_year, fill=(48,30,30))
    # scan lines
    a = np.asarray(im).astype(np.float32)
    a[::4] *= 0.93
    return a

GRAIN = [np.random.default_rng(i).normal(0, 9, (H, W, 1)).astype(np.float32) for i in range(6)]

def tokens(text):
    out = []
    for para in text.split("\n"):
        line = []
        for m in re.finditer(r"\*([^*]+)\*(\S*)|(\S+)", para):
            if m.group(1):
                for j, w in enumerate(m.group(1).split()): line.append((w, True, False))
                if m.group(2): line.append((m.group(2), False, True))
            else:
                line.append((m.group(3), False, False))
        out.append(line)
    return out

def width(ln, font):
    sp = font.getlength(" ")
    return sum(font.getlength(w) + (0 if (g or i == 0) else sp) for i, (w, _, g) in enumerate(ln))

def layout(text, font):
    lines = []
    for para in tokens(text):
        if not para: lines.append([]); continue
        cur = []
        for tok in para:
            if cur and not tok[2] and width(cur + [tok], font) > MAXW:
                lines.append(cur); cur = []
            cur.append(tok)
        lines.append(cur)
    return lines

def render_lines(text, hook):
    font = f_hook if hook else f_body
    lines = layout(text, font)
    lh = int(font.size * 1.22)
    total = lh * len(lines)
    y0 = int(H*0.42 - total/2)
    sp = font.getlength(" ")
    layers = []
    for i, ln in enumerate(lines):
        layer = Image.new("RGBA", (W, H), (0,0,0,0))
        if ln:
            d = ImageDraw.Draw(layer)
            x = (W - width(ln, font))/2; y = y0 + i*lh
            for j, (w, hl, g) in enumerate(ln):
                if j and not g: x += sp
                wl = font.getlength(w)
                if hl:
                    nxt_hl = j+1 < len(ln) and ln[j+1][1]
                    d.rectangle([x-8, y+int(font.size*0.12), x+wl+(sp if nxt_hl else 8), y+int(font.size*1.12)], fill=RED+(255,))
                d.text((x+3, y+4), w, font=font, fill=(0,0,0,170))
                d.text((x, y), w, font=font, fill=WHITE+(255,))
                x += wl
        a = np.asarray(layer).astype(np.float32)
        layers.append((a[..., :3], a[..., 3:]/255.0))
    return layers

def chrome(v, idx, n):
    layer = Image.new("RGBA", (W, H), (0,0,0,0))
    d = ImageDraw.Draw(layer)
    d.rectangle([70, 150, 70+14, 150+44], fill=RED+(255,))
    d.text((100, 152), f"LO QUE NO TE CONTARON · #{v['num']}", font=f_mono, fill=WHITE+(235,))
    d.text((100, 196), v["cat"], font=f_mono, fill=RED+(255,))
    # REC dot top right
    d.ellipse([W-170, 162, W-146, 186], fill=RED+(255,))
    d.text((W-136, 152), "REC", font=f_mono, fill=WHITE+(220,))
    d.text((70, H-330), "@loquenotecontaron", font=f_mono, fill=GREY+(200,))
    a = np.asarray(layer).astype(np.float32)
    return a[..., :3], a[..., 3:]/255.0

def dur(slide):
    words = len(slide["t"].replace("*","").split())
    d = 1.6 + words * 0.34
    if slide.get("hook"): d = max(d, 3.2)
    if slide.get("end"): d += 1.5
    return round(d, 2)

def ease(t): t = min(max(t,0),1); return 1-(1-t)**3

def render(v, out):
    bg = background(v["year"])
    ch_rgb, ch_a = chrome(v, 0, 0)
    durs = v.get("durs") or [dur(s) for s in v["slides"]]
    T = sum(durs); nf = int(T*FPS)
    p = subprocess.Popen(["ffmpeg","-y","-loglevel","error","-f","rawvideo","-pix_fmt","rgb24",
        "-s",f"{W}x{H}","-r",str(FPS),"-i","-","-c:v","libx264","-preset","slow","-crf","23","-maxrate","3500k","-bufsize","7000k",
        "-pix_fmt","yuv420p", out], stdin=subprocess.PIPE)
    starts = np.cumsum([0]+durs)
    cache = {}
    for f in range(nf):
        t = f/FPS
        si = int(np.searchsorted(starts, t, side="right")-1); si = min(si, len(durs)-1)
        lt = t - starts[si]; sd = durs[si]
        if si not in cache:
            cache.clear(); s = v["slides"][si]
            cache[si] = render_lines(s["t"], s.get("hook"))
        layers = cache[si]
        # slow drift of background
        ox = int(60 + 50*np.sin(t*0.25)); oy = int(120*(t/T))
        frame = bg[oy:oy+H, ox:ox+W].copy()
        # flicker
        frame *= 0.97 + 0.03*np.sin(t*37)*np.sin(t*11)
        a_c = ch_a; frame = frame*(1-a_c) + ch_rgb*a_c
        fade_out = 1 - ease((lt-(sd-0.28))/0.28) if lt > sd-0.28 and si < len(durs)-1 else 1.0
        for li, (rgb, a) in enumerate(layers):
            k = ease((lt - 0.12 - li*0.22)/0.35) * fade_out
            if k <= 0: continue
            dy = int((1-k)*28)
            if dy:
                rgb = np.roll(rgb, dy, 0); a = np.roll(a, dy, 0)
            frame = frame*(1-a*k) + rgb*(a*k)
        # progress bar
        pw = int(W * t / T)
        frame[H-250:H-242, :] = frame[H-250:H-242, :]*0.4 + 30
        frame[H-250:H-242, :pw] = RED
        frame += GRAIN[f % 6]
        p.stdin.write(np.clip(frame,0,255).astype(np.uint8).tobytes())
    p.stdin.close(); p.wait()
    return T

def music(T, out):
    expr = ("0.18*sin(2*PI*55*t)*(0.6+0.4*sin(2*PI*0.08*t))"
            "+0.10*sin(2*PI*82.41*t)*(0.5+0.5*sin(2*PI*0.05*t+1))"
            "+0.05*sin(2*PI*110.3*t)"
            "+0.35*sin(2*PI*48*t)*exp(-14*mod(t,1.25))+0.25*sin(2*PI*44*t)*exp(-14*mod(t-0.28,1.25))*gte(mod(t,1.25),0.28)")
    subprocess.run(["ffmpeg","-y","-loglevel","error","-f","lavfi","-i",f"aevalsrc='{expr}':s=44100:d={T}",
        "-f","lavfi","-i",f"anoisesrc=c=pink:a=0.03:d={T}",
        "-filter_complex","[1]lowpass=f=600[n];[0][n]amix=inputs=2:normalize=0,aecho=0.8:0.6:400:0.3,"
        f"afade=t=in:d=1.5,afade=t=out:st={T-2}:d=2,loudnorm=I=-18[a]","-map","[a]","-c:a","aac","-b:a","160k",out], check=True)

VOICE = "em_alex"
TTS = "/tmp/claude-0/s/619804233246/scratchpad/tts/"
GAP = 0.45

def voiceover(v, out):
    import soundfile as sf
    from kokoro_onnx import Kokoro
    from guiones import NARRACION
    k = Kokoro(TTS+"kokoro-v1.0.onnx", TTS+"voices-v1.0.bin")
    parts, durs, sr = [], [], 24000
    for i, line in enumerate(NARRACION[v["id"]]):
        a, sr = k.create(line, voice=VOICE, speed=1.1, lang="es")
        lead = 0.35 if i == 0 else 0.12
        tail = GAP + (1.8 if i == len(NARRACION[v["id"]])-1 else 0)
        seg = np.concatenate([np.zeros(int(lead*sr)), a, np.zeros(int(tail*sr))])
        parts.append(seg); durs.append(len(seg)/sr)
    sf.write(out, np.concatenate(parts).astype(np.float32), sr)
    return durs

def music(T, out):
    expr = ("0.18*sin(2*PI*55*t)*(0.6+0.4*sin(2*PI*0.08*t))"
            "+0.10*sin(2*PI*82.41*t)*(0.5+0.5*sin(2*PI*0.05*t+1))"
            "+0.05*sin(2*PI*110.3*t)"
            "+0.35*sin(2*PI*48*t)*exp(-14*mod(t,1.25))+0.25*sin(2*PI*44*t)*exp(-14*mod(t-0.28,1.25))*gte(mod(t,1.25),0.28)")
    subprocess.run(["ffmpeg","-y","-loglevel","error","-f","lavfi","-i",f"aevalsrc='{expr}':s=44100:d={T}",
        "-f","lavfi","-i",f"anoisesrc=c=pink:a=0.03:d={T}",
        "-filter_complex","[1]lowpass=f=600[n];[0][n]amix=inputs=2:normalize=0,aecho=0.8:0.6:400:0.3,"
        f"afade=t=in:d=1.5,afade=t=out:st={T-2}:d=2,loudnorm=I=-18[a]","-map","[a]","-c:a","pcm_s16le",out], check=True)

if __name__ == "__main__":
    import os
    S = "/tmp/claude-0/s/619804233246/scratchpad/"
    sel = sys.argv[1:]
    for v in VIDEOS:
        if sel and v["id"] not in sel: continue
        vo = S+v["id"]+".voz.wav"
        v["durs"] = voiceover(v, vo); T = sum(v["durs"])
        tmpv, tmpm = S+v["id"]+".v.mp4", S+v["id"]+".m.wav"
        if not os.path.exists(tmpv): render(v, tmpv)
        music(T, tmpm)
        subprocess.run(["ffmpeg","-y","-loglevel","error","-i",tmpv,"-i",vo,"-i",tmpm,"-filter_complex",
            "[1]highpass=f=70,acompressor=threshold=0.1:ratio=3,loudnorm=I=-15:TP=-1.5,aresample=44100,aformat=sample_fmts=fltp:channel_layouts=mono[vo];"
            "[2]aresample=44100,aformat=sample_fmts=fltp:channel_layouts=mono,volume=0.22[mu];[vo]asplit[vo1][vo2];[mu][vo1]sidechaincompress=threshold=0.05:ratio=4:release=400[mud];"
            "[vo2][mud]amix=inputs=2:normalize=0:duration=first[a]",
            "-map","0:v","-map","[a]","-c:v","copy","-c:a","aac","-b:a","192k","-movflags","+faststart","-t",f"{T:.3f}",f"videos/{v['id']}.mp4"], check=True)
        d = float(subprocess.check_output(["ffprobe","-v","error","-show_entries","format=duration","-of","csv=p=0",f"videos/{v['id']}.mp4"]))
        assert abs(d - T) < 0.3, f"duracion {d} != {T}"
        print(v["id"], f"{T:.1f}s", flush=True)
