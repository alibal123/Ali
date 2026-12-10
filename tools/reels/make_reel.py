#!/usr/bin/env python3
"""Film sahnesinden Instagram Reels üretir (1080x1920, gerçek dikey, bulanık arka plan yok).

Örnek:
  python3 tools/reels/make_reel.py --src "~/Downloads/FİLMLER/Four Lions/four_lions.mp4" \
      --start 00:41:10 --dur 22 --hook "Sonunu kimseye|anlatamayacağın film" \
      --id 2026-12-12_reels_four-lions --caption caption.txt --x 0.5

Çıktı: posts/<id>/reel.mp4, posts/<id>/cover.jpg, posts/<id>/caption.txt
- Sahne 9:16 kırpılır (--x 0..1 kırpma merkezini kaydırır; yüz kenardaysa ayarla).
- Kanca yazısı iki satır, kayarak ve belirerek girer; üstte okunurluk için yumuşak gölge şeridi.
- Logo sağ üstte küçük. Ses -14 LUFS'e normalize edilir.
- Kaynağın dikey kırpımı 1920 pikselden çok küçükse uyarı verir (piksellenme riski).
"""
import argparse, json, os, shutil, subprocess, sys, tempfile

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
FONT_CANDIDATES = [
    os.path.join(ROOT, "tools/node_modules/@fontsource/oswald/files/oswald-latin-ext-700-normal.woff2"),
    "/Library/Fonts/Oswald-Bold.ttf",
    os.path.expanduser("~/Library/Fonts/Oswald-Bold.ttf"),
    "/usr/share/fonts/opentype/inter/Inter-Bold.otf",
    "/System/Library/Fonts/Supplemental/Arial Bold.ttf",
]


def run(cmd):
    r = subprocess.run(cmd, capture_output=True, text=True)
    if r.returncode != 0:
        sys.exit(f"HATA: {' '.join(cmd[:3])}…\n{r.stderr[-1500:]}")
    return r.stdout


def probe(src):
    out = run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries",
               "stream=width,height", "-of", "json", src])
    s = json.loads(out)["streams"][0]
    return s["width"], s["height"]


def font_path(arg):
    for f in ([arg] if arg else []) + FONT_CANDIDATES:
        if f and os.path.exists(f) and not f.endswith(".woff2"):
            return f
    sys.exit("Yazı tipi bulunamadı: --font ile .ttf/.otf yolu ver")


def esc(t):
    return t.replace("\\", "\\\\").replace(":", "\\:").replace("'", "’").replace("%", "\\%")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--src", required=True)
    ap.add_argument("--start", required=True, help="sahne başlangıcı, ör. 00:41:10 ya da 2470.5")
    ap.add_argument("--dur", type=float, default=20, help="süre (sn); Reels için 12-30 sn önerilir")
    ap.add_argument("--hook", required=True, help="kanca yazısı; iki satır için | ile ayır")
    ap.add_argument("--id", required=True, help="gönderi kimliği, ör. 2026-12-12_reels_four-lions")
    ap.add_argument("--caption", help="açıklama metni dosyası (yoksa boş caption.txt yazılır)")
    ap.add_argument("--x", type=float, default=0.5, help="yatay kırpma merkezi 0 (sol) - 1 (sağ)")
    ap.add_argument("--logo", default=os.path.join(ROOT, "assets/logo/white.png"))
    ap.add_argument("--font")
    ap.add_argument("--outdir", default=os.path.join(ROOT, "posts"))
    a = ap.parse_args()

    src = os.path.expanduser(a.src)
    w, h = probe(src)
    crop_w = min(w, round(h * 9 / 16 / 2) * 2)
    crop_h = round(crop_w * 16 / 9 / 2) * 2 if crop_w < h * 9 / 16 else h
    scale = 1920 / crop_h
    if scale > 1.25:
        print(f"UYARI: kırpılan alan {crop_w}x{crop_h}, {scale:.2f} kat büyütülüyor. "
              f"Mümkünse daha yüksek çözünürlüklü (4K) kaynak kullan.")
    font = font_path(a.font)
    lines = [l.strip() for l in a.hook.split("|") if l.strip()][:2]
    out = os.path.join(a.outdir, a.id)
    os.makedirs(out, exist_ok=True)

    x0 = f"(iw-{crop_w})*{max(0.0, min(1.0, a.x))}"
    v = [f"[0:v]crop={crop_w}:{crop_h}:{x0}:(ih-{crop_h})/2,scale=1080:1920:flags=lanczos,"
         f"unsharp=5:5:0.4:5:5:0,fps=30,setsar=1,format=yuv420p[base]"]
    # üstte okunurluk için yumuşak koyu şerit (yazıların altını karartır, sahneyi örtmez)
    v.append("color=c=black:s=1080x760:d=1,format=rgba,geq=r=0:g=0:b=0:a='190*pow(1-Y/H,1.6)'[shade]")
    v.append("[base][shade]overlay=0:0:shortest=0:eval=init[s1]")
    last = "s1"
    size = 96 if max(len(l) for l in lines) <= 16 else 80
    for i, line in enumerate(lines):
        t0 = 0.25 + i * 0.18  # satırlar sırayla girer
        y_end = 250 + i * (size + 22)
        alpha = f"if(lt(t,{t0}),0,if(lt(t,{t0}+0.45),(t-{t0})/0.45,1))"
        ypos = f"{y_end}+40*pow(1-min(max((t-{t0})/0.45,0),1),3)"
        v.append(f"[{last}]drawtext=fontfile='{font}':text='{esc(line)}':fontsize={size}:fontcolor=white:"
                 f"x=(w-text_w)/2:y='{ypos}':alpha='{alpha}':shadowcolor=black@0.55:shadowx=0:shadowy=3[t{i}]")
        last = f"t{i}"
    inputs = ["-ss", str(a.start), "-t", str(a.dur), "-i", src]
    if a.logo and os.path.exists(a.logo):
        inputs += ["-i", a.logo]
        v.append(f"[1:v]scale=150:-1[lg];[{last}][lg]overlay=W-w-56:84,format=yuv420p[v]")
    else:
        v.append(f"[{last}]format=yuv420p[v]")
    fc = ";".join(v)
    reel = os.path.join(out, "reel.mp4")
    run(["ffmpeg", "-v", "error", "-y", *inputs, "-filter_complex", fc, "-map", "[v]", "-map", "0:a:0?",
         "-af", "loudnorm=I=-14:TP=-1.5:LRA=11", "-c:v", "libx264", "-preset", "veryfast", "-crf", "18",
         "-profile:v", "high", "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-movflags", "+faststart", reel])
    run(["ffmpeg", "-v", "error", "-y", "-ss", "1.4", "-i", reel, "-frames:v", "1", "-q:v", "2",
         os.path.join(out, "cover.jpg")])
    cap = os.path.join(out, "caption.txt")
    if a.caption:
        shutil.copy(os.path.expanduser(a.caption), cap)
    elif not os.path.exists(cap):
        open(cap, "w", encoding="utf-8").write("")
    mb = os.path.getsize(reel) / 1e6
    print(f"Hazır: {reel} ({mb:.1f} MB, {a.dur:.0f} sn), kapak ve açıklama aynı klasörde.")
    if mb > 95:
        print("UYARI: dosya 95 MB'tan büyük; süreyi kısalt ya da --dur düşür.")


if __name__ == "__main__":
    main()
