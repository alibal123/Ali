"""Haftalık karuseller (WEEKLY_TASK.md düzeni). GitHub'da render-posts.yml ile çalışır.
Instagram: posts/<id>/NN.jpg (1080x1350). TikTok: posts/<id>/tiktok/NN.jpg (1080x1920, üst/alt arayüz boşluklu)."""
import importlib, os, sys, glob
HERE = os.path.dirname(os.path.abspath(__file__))
TOOLS = os.path.dirname(HERE)
sys.path.insert(0, os.path.join(TOOLS, "week2"))
sys.path.insert(0, TOOLS)
sys.path.insert(0, HERE)
from PIL import Image
import engine, pro

MODULES = ["l21_sonunu", "l23_turk"]


def tiktok_copy(out):
    tdir = os.path.join(out, "tiktok")
    os.makedirs(tdir, exist_ok=True)
    for f in sorted(glob.glob(os.path.join(out, "[0-9][0-9].jpg"))):
        im = Image.open(f).convert("RGB")
        bgc = im.getpixel((4, 4)) if im.getpixel((4, 4)) == im.getpixel((1075, 4)) else (0, 0, 0)
        h = 1310
        w = round(1080 * h / 1350)
        can = Image.new("RGB", (1080, 1920), bgc)
        can.paste(im.resize((w, h), Image.LANCZOS), ((1080 - w) // 2, 190))
        can.save(os.path.join(tdir, os.path.basename(f)), quality=93)


bad_all = []
for name in MODULES:
    mod = importlib.import_module(name)
    spec = mod.build()
    if hasattr(mod, "LOGO"):
        spec["slides"] = pro.relogo(spec["slides"], **mod.LOGO)
    out, bad = engine.render(spec)
    tiktok_copy(out)
    bad_all += [f"{name}: {b}" for b in bad]
open(os.path.join(os.path.dirname(TOOLS), "posts", "_haftalik_uyarilar.txt"), "w").write("\n".join(bad_all) + "\n")
print("TOPLAM UYARI:", len(bad_all))
