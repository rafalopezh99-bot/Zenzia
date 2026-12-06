# Formato 2.0: gancho instantáneo, subtítulos palabra a palabra, movimiento y efectos.
import sys, os, subprocess, numpy as np, soundfile as sf
from PIL import Image, ImageDraw, ImageFont
import render as R
from guiones import VIDEOS, NARRACION

W, H, FPS = R.W, R.H, 30
SR = 24000
S = "/tmp/claude-0/s/619804233246/scratchpad/"
YEL = (255, 214, 10)
f_hook = ImageFont.truetype(R.F+"Inter-ExtraBold.otf", 112)
f_body = ImageFont.truetype(R.F+"Inter-ExtraBold.otf", 84)

def speech_bounds(a, thr=0.02):
    env = np.convolve(np.abs(a), np.ones(240)/240, "same")
    idx = np.where(env > thr*env.max())[0]
    return (idx[0]/SR, idx[-1]/SR) if len(idx) else (0, len(a)/SR)

def voiceover(v, out):
    from kokoro_onnx import Kokoro
    k = Kokoro(R.TTS+"kokoro-v1.0.onnx", R.TTS+"voices-v1.0.bin")
    lines = NARRACION[v["id"]]; parts, segs = [], []
    for i, line in enumerate(lines):
        a, _ = k.create(line, voice=R.VOICE, speed=1.15, lang="es")
        s0, s1 = speech_bounds(a); a = a[int(max(s0-0.03,0)*SR):int(min(s1+0.08, len(a)/SR)*SR)]
        lead = 0.05 if i == 0 else 0.0
        tail = 0.28 + (1.6 if i == len(lines)-1 else 0)
        seg = np.concatenate([np.zeros(int(lead*SR)), a, np.zeros(int(tail*SR))])
        segs.append((len(seg)/SR, lead, len(a)/SR)); parts.append(seg)
    sf.write(out, np.concatenate(parts).astype(np.float32), SR)
    return segs

def state_layer(text, hook, k_vis, cur):
    """Render text with first k_vis words visible; word index `cur` in yellow."""
    font = f_hook if hook else f_body
    lines = R.layout(text, font) if True else None
    lh = int(font.size*1.2); y0 = int(H*0.43 - lh*len(lines)/2)
    sp = font.getlength(" ")
    im = Image.new("RGBA", (W, H), (0,0,0,0)); d = ImageDraw.Draw(im)
    wi = 0
    for i, ln in enumerate(lines):
        x = (W - R.width(ln, font))/2; y = y0 + i*lh
        for j, (w, hl, g) in enumerate(ln):
            if j and not g: x += sp
            wl = font.getlength(w)
            if not g:
                idx = wi; wi += 1
            if idx < k_vis:
                if hl:
                    nxt = j+1 < len(ln) and ln[j+1][1]
                    d.rectangle([x-8, y+int(font.size*0.1), x+wl+(sp if nxt else 8), y+int(font.size*1.1)], fill=R.RED+(255,))
                col = YEL if (idx == cur and not hl) else R.WHITE
                d.text((x+4, y+5), w, font=font, fill=(0,0,0,190))
                d.text((x, y), w, font=font, fill=col+(255,))
            x += wl
    a = np.asarray(im).astype(np.float32)
    return a[..., :3], a[..., 3:]/255.0

def nwords(text, hook):
    return sum(1 for ln in R.layout(text, f_hook if hook else f_body) for (_,_,g) in ln if not g)

def sfx(segs, T, out):
    a = np.zeros(int(T*44100)+44100, np.float32); sr = 44100; rng = np.random.default_rng(3)
    t0 = 0.0
    for i, (d, lead, sp) in enumerate(segs):
        if i == 0:   # impacto inicial
            n = int(1.2*sr); t = np.arange(n)/sr
            boom = np.sin(2*np.pi*(55*t - 20*t**2)) * np.exp(-3.2*t) * 0.9
            boom += rng.normal(0, 1, n) * np.exp(-25*t) * 0.25
            a[:n] += boom
        else:        # whoosh de transición
            n = int(0.35*sr); t = np.arange(n)/sr
            noise = rng.normal(0, 1, n)
            env = np.sin(np.pi*t/0.35)**2
            sw = np.convolve(noise, np.ones(12)/12, "same") * env * 0.18
            st = int(max(t0-0.18, 0)*sr); a[st:st+n] += sw[:len(a)-st]
        t0 += d
    sf.write(out, a[:int(T*sr)], sr)

def render(v, segs, out):
    bg = R.background(v["year"]); ch_rgb, ch_a = R.chrome(v, 0, 0)
    durs = [s[0] for s in segs]; T = sum(durs); nf = int(round(T*FPS))
    starts = np.cumsum([0]+durs)
    p = subprocess.Popen(["ffmpeg","-y","-loglevel","error","-f","rawvideo","-pix_fmt","rgb24","-s",f"{W}x{H}","-r",str(FPS),"-i","-",
        "-c:v","libx264","-preset","slow","-crf","23","-maxrate","3500k","-bufsize","7000k","-pix_fmt","yuv420p",out], stdin=subprocess.PIPE)
    cache = {}
    for f in range(nf):
        t = f/FPS
        si = min(int(np.searchsorted(starts, t, side="right")-1), len(durs)-1)
        lt = t - starts[si]; slide = v["slides"][si]; hook = slide.get("hook", False)
        d, lead, sp = segs[si]; n = nwords(slide["t"], hook)
        if hook:
            k, cur, kp = n, -1, 1.0
        else:
            prog = (lt - lead) / max(sp*0.92, 0.1)
            k = int(np.clip(np.floor(prog*n)+1, 1, n)); cur = k-1 if prog < 1 else -1
            kp = np.clip((prog*n - (k-1))/0.35, 0, 1) if prog < 1 else 1.0
        key = (si, k, cur)
        if key not in cache:
            if len(cache) > 6: cache.clear()
            cache[key] = state_layer(slide["t"], hook, k, cur)
            cache[(si, k-1, -2)] = state_layer(slide["t"], hook, k-1, -1)
        rgb, al = cache[key]; prgb, pal = cache[(si, k-1, -2)]
        # cámara: zoom lento + sacudida en cada cambio
        ox = int(60 + 40*np.sin(t*0.3)); oy = int(60 + 50*np.cos(t*0.21))
        shake = max(0, 1 - lt/0.18)
        if shake > 0:
            ox += int(np.random.default_rng(f).integers(-14, 15)*shake); oy += int(np.random.default_rng(f+99).integers(-14,15)*shake)
        ox = int(np.clip(ox, 0, 120)); oy = int(np.clip(oy, 0, 120))
        frame = bg[oy:oy+H, ox:ox+W].copy()
        frame = frame*(1-ch_a) + ch_rgb*ch_a
        mix = al*kp + pal*(1-kp); col = rgb*kp + prgb*(1-kp)
        # zoom de texto (punch al entrar la diapositiva)
        z = 1 + 0.08*max(0, 1 - lt/0.2) if not (hook and si == 0) else 1 + 0.10*max(0, 1-t/0.35)
        if z > 1.001:
            cw, chh = int(W/z), int(H/z); x0, y0 = (W-cw)//2, (H-chh)//2
            col = np.asarray(Image.fromarray(np.clip(col,0,255).astype(np.uint8)).crop((x0,y0,x0+cw,y0+chh)).resize((W,H))).astype(np.float32)
            mix = np.asarray(Image.fromarray((mix[...,0]*255).astype(np.uint8)).crop((x0,y0,x0+cw,y0+chh)).resize((W,H))).astype(np.float32)[...,None]/255
        frame = frame*(1-mix) + col*mix
        # destello rojo inicial
        if t < 0.25: frame = frame*(1-0.5*(1-t/0.25)) + np.array(R.RED, np.float32)*0.5*(1-t/0.25)
        pw = int(W*t/T)
        frame[H-250:H-242, :] = frame[H-250:H-242, :]*0.4 + 30; frame[H-250:H-242, :pw] = R.RED
        frame += R.GRAIN[f % 6]*0.6
        p.stdin.write(np.clip(frame,0,255).astype(np.uint8).tobytes())
    p.stdin.close(); p.wait()

if __name__ == "__main__":
    for v in VIDEOS:
        if v["id"] not in sys.argv[1:]: continue
        vo, mu, fx, tv = S+v["id"]+".v2voz.wav", S+v["id"]+".v2m.wav", S+v["id"]+".v2fx.wav", S+v["id"]+".v2.mp4"
        segs = voiceover(v, vo); T = sum(s[0] for s in segs)
        render(v, segs, tv); R.music(T, mu); sfx(segs, T, fx)
        out = f"videos/{v['id']}-v2.mp4"
        subprocess.run(["ffmpeg","-y","-loglevel","error","-i",tv,"-i",vo,"-i",mu,"-i",fx,"-filter_complex",
            "[1]highpass=f=70,acompressor=threshold=0.1:ratio=3,loudnorm=I=-14:TP=-1.5,aresample=44100,aformat=sample_fmts=fltp:channel_layouts=mono[vo];"
            "[2]aresample=44100,aformat=sample_fmts=fltp:channel_layouts=mono,volume=0.3[mu];"
            "[3]aresample=44100,aformat=sample_fmts=fltp:channel_layouts=mono,volume=0.8[fx];"
            "[vo]asplit[v1][v2];[mu][v1]sidechaincompress=threshold=0.05:ratio=4:release=400[mud];"
            "[v2][mud][fx]amix=inputs=3:normalize=0:duration=first,alimiter=limit=0.95[a]",
            "-map","0:v","-map","[a]","-c:v","copy","-c:a","aac","-b:a","192k","-movflags","+faststart","-t",f"{T:.3f}",out], check=True)
        print(v["id"], f"{T:.1f}s", flush=True)
