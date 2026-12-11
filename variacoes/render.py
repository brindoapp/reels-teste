# /// script
# dependencies = ["pillow", "numpy"]
# ///
"""Variação de Reel viral do Lê e Léo.
uso: render.py <entrada> <saida> <variante A|B|C> [blocos.json] [--ini s] [--dur s]
A = mesmo texto, imagem mudada; B/C = caixa preta sobre o texto antigo com a mesma frase redigitada."""
import json, subprocess, sys, os, tempfile
import numpy as np
from PIL import Image, ImageDraw, ImageFont
W, H = 1080, 1920
FONTE = os.path.expanduser("~/Desktop/Claude e Codex - Projeto Novo/le-e-leo/fontes/TikTokSans.ttf")
EMOJI = "/System/Library/Fonts/Apple Color Emoji.ttc"
VAR = {  # zoom, deslocamento x, velocidade, cor
    "A": (1.07, 0.00, 1.03, "eq=brightness=0.03:saturation=1.10:contrast=1.04"),
    "B": (1.05, 0.01, 0.98, "eq=brightness=0.015:saturation=1.06,colorbalance=rm=0.03:bm=-0.03"),
    "C": (1.09, -0.01, 1.02, "eq=contrast=1.06:saturation=0.96,colorbalance=bm=0.03"),
}

def geo(v):
    z, dx, s, cor = VAR[v]
    zw, zh = int(W * z) // 2 * 2, int(H * z) // 2 * 2
    x = int((zw - W) / 2 + dx * W)
    return f"scale={W}:{H}:flags=lanczos,setsar=1,scale={zw}:{zh}:flags=lanczos,crop={W}:{H}:{x}:{(zh-H)//2}", s, cor

def dur(f):
    return float(subprocess.run(["ffprobe","-v","error","-show_entries","format=duration","-of","csv=p=0",f],capture_output=True,text=True).stdout)

def mascara(src, g, ini, d):
    w, h = W // 4, H // 4
    raw = subprocess.run(["ffmpeg","-v","error","-ss",str(ini),"-t",str(d),"-i",src,"-vf",f"{g},scale={w}:{h},fps={12/d}",
                          "-f","rawvideo","-pix_fmt","gray","-"],capture_output=True).stdout
    q = np.frombuffer(raw, np.uint8)[: (len(raw)//(w*h))*w*h].reshape(-1, h, w).astype(int)
    hits = np.zeros((h, w))
    for f in q:
        claro = f > 195
        esc = f < 80
        perto = np.zeros_like(esc)
        for dy in (-2,-1,0,1,2):
            for dx in (-2,-1,0,1,2):
                perto |= np.roll(np.roll(esc, dy, 0), dx, 1)
        hits += claro & perto
    return hits / len(q) >= 0.45

def blocos_da_mascara(m):
    lin = m.sum(1) >= 3
    bandas, i = [], 0
    while i < len(lin):
        if lin[i]:
            j = i
            while j < len(lin) and lin[j]: j += 1
            bandas.append([i, j]); i = j
        else: i += 1
    bandas = [b for b in bandas if b[1]-b[0] >= 3]
    blocos = []
    for b in bandas:
        if blocos and b[0] - blocos[-1][1] <= 22: blocos[-1][1] = b[1]
        else: blocos.append(list(b))
    out = []
    for a, b in blocos:
        rs = m[a:b].sum(1); forte = np.where(rs >= max(6, rs.max() * 0.12))[0]
        a, b = a + int(forte.min()), a + int(forte.max()) + 1
        xs = np.where(m[a:b])[1]
        cols = np.array([xs.min(), xs.max()])
        out.append((int(cols.min())*4, a*4, int(cols.max())*4+4, b*4, int(m[a:b].sum())))
    return [b for b in out if b[3]-b[1] >= 40 and b[2]-b[0] >= 160]

def escolher(blocos, n):
    """Fica com os n blocos de mais texto, na ordem de cima para baixo."""
    if len(blocos) < n: return None
    top = sorted(blocos, key=lambda b: -b[4])[:n]
    return [b[:4] for b in sorted(top, key=lambda b: b[1])]

def fonte(t):
    f = ImageFont.truetype(FONTE, t)
    try: f.set_variation_by_axes([36, 100, 640, 0])
    except Exception: pass
    return f

def eh_emoji(c): return ord(c) > 0x2100 and c not in "“”‘’–—…"

def ignora(c): return c in "\ufe0f\u200d" or 0x1F3FB <= ord(c) <= 0x1F3FF
def larg(f, t): return sum(f.size*1.15 if eh_emoji(c) else f.getlength(c) for c in t if not ignora(c))

def quebra(f, txt, maxw):
    linhas = []
    for par in txt.split("\n"):
        atual = ""
        for p in par.split(" "):
            t = (atual + " " + p).strip()
            if atual and larg(f, t) > maxw: linhas.append(atual); atual = p
            else: atual = t
        linhas.append(atual)
    return linhas

def escrever(img, x, y, t, f):
    d = ImageDraw.Draw(img)
    fe = ImageFont.truetype(EMOJI, 160)
    buf = ""
    def solta():
        nonlocal x, buf
        if buf: d.text((x, y), buf, font=f, fill="white"); x += f.getlength(buf); buf = ""
    for c in t:
        if ignora(c): continue
        if not eh_emoji(c): buf += c; continue
        solta()
        tmp = Image.new("RGBA", (200, 200)); ImageDraw.Draw(tmp).text((0, 0), c, font=fe, embedded_color=True)
        bb = tmp.getbbox()
        if bb:
            tmp = tmp.crop(bb); lado = int(f.size*1.0)
            tmp = tmp.resize((lado, int(lado*tmp.height/tmp.width)))
            img.alpha_composite(tmp, (int(x + f.size*0.07), int(y + f.size*0.15)))
        x += f.size*1.15
    solta()

def camada(caixas, textos, png):
    img = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    for (x0, y0, x1, y1), txt in zip(caixas, textos):
        esquerda = txt.startswith("<")
        txt = txt.lstrip("<")
        cx, cy = (x0 + x1) / 2, (y0 + y1) / 2
        maxw = W - 150 if esquerda else min(W - 150, max(x1 - x0 + 40, 560))
        tam = 62
        while True:
            f = fonte(tam); ls = quebra(f, txt, maxw - 56)
            if max(larg(f, l) for l in ls) <= maxw - 56 or tam <= 36: break
            tam -= 2
        passo = tam * 1.22
        tw = max(max(larg(f, l) for l in ls) + 56, x1 - x0 + 80)
        th = max(len(ls) * passo + 40, y1 - y0 + 64)
        bx0 = max(20, min(cx - tw / 2, W - 20 - tw)); by0 = cy - th / 2
        d.rounded_rectangle((bx0, by0, bx0 + tw, by0 + th), radius=22, fill=(0, 0, 0, 255))
        y = by0 + (th - len(ls) * passo) / 2 + 2
        lx = bx0 + 28
        for l in ls:
            x = lx if esquerda else bx0 + (tw - larg(f, l)) / 2
            escrever(img, x, y, l, f); y += passo
    img.save(png)

def main():
    a = sys.argv[1:]
    src, saida, v = a[0], a[1], a[2]
    blocos = json.load(open(a[3])) if len(a) > 3 and a[3].endswith(".json") else None
    ini = float(a[a.index("--ini")+1]) if "--ini" in a else 0.3
    total = dur(src)
    d = float(a[a.index("--dur")+1]) if "--dur" in a else total - ini - 0.3
    if d > 32:  # longo: corta no ponto mais baixo do som entre 22 e 30 s (fim de verso)
        pcm = np.frombuffer(subprocess.run(["ffmpeg","-v","error","-ss",str(ini),"-t","31","-i",src,"-ac","1","-ar","8000","-f","s16le","-"],
                            capture_output=True).stdout, np.int16).astype(float)
        rms = [np.sqrt((pcm[i:i+2000]**2).mean()) for i in range(22*8000, len(pcm)-2000, 1000)]
        d = 22 + int(np.argmin(rms)) * 0.125 + 0.125
        print("corte em", round(d, 2))
    g, s, cor = geo(v)
    cmd = ["ffmpeg","-v","error","-y","-ss",str(ini),"-t",f"{d:.2f}","-i",src]
    fil = f"[0:v]{g},{cor},setpts=PTS/{s},fps=30"
    if v != "A":
        if "--caixas" in a:
            cx = [tuple(int(n) for n in c.split(",")) + (1,) for c in a[a.index("--caixas")+1].split(";")]
        else:
            cx = blocos_da_mascara(mascara(src, g, ini, d))
        print("blocos achados:", cx)
        cx = escolher(cx, len(blocos))
        if not cx:
            print(f"ERRO: {len(cx)} blocos na tela, {len(blocos)} textos"); sys.exit(2)
        png = tempfile.mktemp(suffix=".png"); camada(cx, blocos, png)
        cmd += ["-i", png]; fil += "[b];[b][1]overlay=0:0"
    fil += f",format=yuv420p[vo];[0:a]atempo={s},afade=t=out:st={d/s-0.4:.2f}:d=0.4[ao]"
    cmd += ["-filter_complex", fil, "-map","[vo]","-map","[ao]","-map_metadata","-1","-c:v","libx264","-preset","medium","-crf","18",
            "-c:a","aac","-b:a","192k","-ar","48000","-movflags","+faststart", saida]
    subprocess.run(cmd, check=True)
    print(saida, round(dur(saida), 2))

main()
