"""Ocak 2027 karuselleri: dört gönderi, dört ayrı görsel dil. Çalıştır: python3 tools/ocak/gonderi.py [a b c d]
Kurallar: tam sayfa gerçek kare, kutu/çerçeve yok, gönderi içinde tek başlık boyu, sonda soru yok, logo var.
Her çalıştırmada taşma, kenar ve üst üste binme denetlenir; sorun varsa UYARI yazar ve hata koduyla çıkar."""
import os, sys, tempfile
from PIL import Image, ImageOps, ImageFilter, ImageEnhance, ImageChops
from playwright.sync_api import sync_playwright

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.dirname(os.path.dirname(HERE))
FS = f"file://{REPO}/tools/node_modules/@fontsource"
TMP = tempfile.mkdtemp()
W, H = 1080, 1350


def kare(ad, cx=.5, cy=.5, zoom=1.0, size=(W, H), duo=None, sat=1.0, bright=1.0, contrast=1.04, grain=0.05):
    """Kareyi (cx, cy) odağında hedef orana kırpar. duo=(koyu, açık): nokta dokulu çift ton."""
    im = Image.open(f"{REPO}/assets/stills/o27_{ad}.jpg").convert("RGB")
    w, h = im.size
    r = size[0] / size[1]
    ch, cw = h / zoom, h / zoom * r
    if cw > w:
        cw, ch = w, w / r
    x = min(max(cx * w - cw / 2, 0), w - cw)
    y = min(max(cy * h - ch / 2, 0), h - ch)
    im = im.crop((round(x), round(y), round(x + cw), round(y + ch))).resize(size, Image.LANCZOS)
    im = im.filter(ImageFilter.UnsharpMask(1.6, 70, 2))
    im = ImageEnhance.Brightness(ImageEnhance.Contrast(im).enhance(contrast)).enhance(bright)
    if duo:
        g = ImageOps.autocontrast(ImageOps.grayscale(im), cutoff=(1, 1))
        # baskı noktası: 45 derece döndürülmüş ızgara, parlaklığa göre eşik
        n = 9
        cell = Image.new("L", (n, n))
        cell.putdata([int(255 * min(1, (((i % n) - n / 2 + .5) ** 2 + ((i // n) - n / 2 + .5) ** 2) ** .5 / (n / 2 * 1.35))) for i in range(n * n)])
        S = 1900
        grid = Image.new("L", (S, S))
        for a in range(0, S, n):
            for b in range(0, S, n):
                grid.paste(cell, (a, b))
        grid = grid.rotate(45, Image.BICUBIC).crop(((S - W) // 2, (S - H) // 2, (S + W) // 2, (S + H) // 2))
        dots = ImageChops.add(g, grid, scale=1, offset=-128).point(lambda v: 255 if v > 150 else 0 if v < 105 else int((v - 105) * 5.66))
        g = Image.blend(g, dots, .42)
        im = ImageOps.colorize(g, duo[0], duo[1])
    elif sat != 1.0:
        im = ImageEnhance.Color(im).enhance(sat)
    if grain:
        nz = Image.effect_noise(size, 46).convert("L")
        im = Image.blend(im, ImageChops.overlay(im, Image.merge("RGB", (nz,) * 3)), grain * 4)
    p = f"{TMP}/{ad}_{abs(hash((cx, cy, zoom, size, duo)))}.jpg"
    im.save(p, quality=95)
    return "file://" + p


def font(*names):
    return "".join(f"@import url('{FS}/{n}.css');" for n in names)


BASE = f"*{{box-sizing:border-box;margin:0;padding:0}}html,body{{width:{W}px;height:{H}px;overflow:hidden}}body{{position:relative;-webkit-font-smoothing:antialiased;text-rendering:geometricPrecision}}.bg{{position:absolute;inset:0;background-size:cover;background-position:center}}.g{{position:absolute;left:0;right:0}}.t{{position:absolute;text-wrap:pretty}}.logo{{position:absolute;background-size:contain;background-repeat:no-repeat;background-position:center}}"


def logo(renk, x, y, w=62, op=1):
    return f"<div class='logo' style=\"left:{x}px;top:{y}px;width:{w}px;height:{w}px;opacity:{op};background-image:url('file://{REPO}/assets/logo/{renk}.png')\"></div>"


def sayfa(css, body):
    return f"<!doctype html><html lang='tr'><head><meta charset='utf-8'><style>{css}{BASE}</style></head><body>{body}</body></html>"


# ------------------------------------------------------------------ A · süre
def a():
    css = font("bricolage-grotesque/800", "bricolage-grotesque/600", "bricolage-grotesque/500")
    F = "font-family:'Bricolage Grotesque'"
    Y = "#ffd43b"
    out = [sayfa(css, f"""<div class=bg style="background-image:url({kare('flow_5', .36, .5, 1.0)})"></div>
      <div class=g style="bottom:0;height:900px;background:linear-gradient(0deg,rgba(7,12,20,.96) 8%,rgba(7,12,20,.72) 42%,rgba(7,12,20,0))"></div>
      <div class=t style="{F};left:72px;top:800px;width:936px;font-weight:800;font-size:138px;line-height:.92;letter-spacing:-5px;color:#fff">Bir buçuk<br>saatin varsa<br><span style="color:{Y}">5 film</span></div>
      <div class=t style="{F};left:76px;top:1236px;font-weight:500;font-size:34px;color:#fff">Hepsi 90 dakikadan kısa.</div>{logo('yellow', 946, 1226)}""")]
    films = [("69", "Following", "1998, Christopher Nolan", "İlham bulmak için sokakta yabancıları takip eden bir yazar, takip ettiği hırsız tarafından fark edilir. Nolan’ın ilk filmi.", 'following_1', .58, .5, 1.0),
             ("78", "Shiva Baby", "2020, Emma Seligman", "Bir cenaze evi. Ailesi, eski sevgilisi ve gizlice görüştüğü adam aynı odada. Komedi ama gerilim gibi izleniyor.", 'shiva_5', .68, .5, 1.0),
             ("82", "Ida", "2013, Paweł Pawlikowski", "Yemin etmeden hemen önce, hiç tanımadığı teyzesi genç rahibe adayına ailesinin sırrını açar. Yabancı dilde Oscar’ı aldı.", 'ida_4', .66, .5, 1.0),
             ("85", "Suçlu", "2018, Gustav Möller", "Acil çağrı merkezinde bir polis, kaçırılmış bir kadının telefonunu açar. Film o odadan hiç çıkmıyor.", 'skyldige_1', .52, .5, 1.0),
             ("85", "Flow", "2024, Gints Zilbalodis", "Sular yükselir, bir kedi küçük bir tekneye sığınır. Tek kelime konuşulmuyor. Animasyon Oscar’ını aldı.", 'flow_2', .66, .45, 1.0)]
    for dk, ad, kunye, metin, k, cx, cy, z in films:
        out.append(sayfa(css, f"""<div class=bg style="background-image:url({kare(k, cx, cy, z)})"></div>
          <div class=g style="bottom:0;height:980px;background:linear-gradient(0deg,rgba(7,10,16,.97) 14%,rgba(7,10,16,.8) 45%,rgba(7,10,16,0))"></div>
          <div class=t style="{F};left:64px;top:640px;font-weight:800;font-size:270px;line-height:.8;letter-spacing:-14px;color:{Y};white-space:nowrap">{dk}</div>
          <div class=t style="{F};left:414px;top:796px;font-weight:600;font-size:46px;line-height:1;color:{Y}">dakika</div>
          <div class=t style="{F};left:72px;top:900px;width:936px;font-weight:800;font-size:92px;line-height:1;letter-spacing:-3px;color:#fff;white-space:nowrap">{ad}</div>
          <div class=t style="{F};left:75px;top:1008px;font-weight:500;font-size:30px;color:rgba(255,255,255,.72)">{kunye}</div>
          <div class=t style="{F};left:75px;top:1076px;width:850px;font-weight:500;font-size:37px;line-height:1.32;color:#fff">{metin}</div>{logo('yellow', 954, 1238, 56)}"""))
    return "2027-01-03_liste_90-dakika", out


# ------------------------------------------------------------------ B · yaşanmış
def b():
    css = font("dm-serif-display/400", "inter/500", "inter/600")
    S, I = "font-family:'DM Serif Display'", "font-family:Inter"
    K, R, M = "#f3ecdf", "#c8321f", "#1b1713"
    out = [sayfa(css, f"""<div class=bg style="background-image:url({kare('straight_2', .515, .5, 1.0, sat=1.12)})"></div>
      <div class=g style="bottom:0;height:420px;background:linear-gradient(0deg,#0b0603 60%,rgba(11,6,3,0))"></div>
      <div class=t style="{S};left:72px;top:88px;width:940px;font-size:142px;line-height:.98;letter-spacing:-2px;color:#160a02">Senaryo<br>sanırsın,<br>hepsi yaşandı</div>
      <div class=t style="{I};left:76px;top:1226px;font-weight:500;font-size:34px;color:#fbe3b8">Gerçek olaylardan çekilmiş 5 film</div>{logo('white', 946, 1214, 62)}""")]
    films = [("73 yaşında, kardeşini görmek için çim biçme makinesiyle 386&nbsp;kilometre gitti.", "The Straight Story", "David Lynch, 1999", 'straight_1', .56, .42),
             ("Birkaç dakikalık soygun planı, 14 saat süren bir rehine krizine döndü.", "Dog Day Afternoon", "Sidney Lumet, 1975", 'dogday_6', .56, .4),
             ("Dört öğrenci bir üniversite kütüphanesini soydu. Filmde kendileri de konuşuyor.", "American Animals", "Bart Layton, 2018", 'animals_2', .5, .42),
             ("Kendini ünlü bir yönetmen diye tanıttı. Yakalanınca filmi çekildi, başrolde yine o var.", "Close-Up", "Abbas Kiarostami, 1990", 'closeup_4', .62, .5),
             ("CIA altı diplomatı Tahran’dan kaçırmak için sahte bir bilimkurgu filmi uydurdu.", "Argo", "Ben Affleck, 2012", 'argo_4', .5, .5)]
    for man, ad, kunye, k, cx, cy in films:
        out.append(sayfa(css, f"""<div style="position:absolute;inset:0;background:{K}"></div>
          <div class=bg style="bottom:auto;height:770px;background-image:url({kare(k, cx, cy, 1.0, size=(1080, 770))})"></div>
          <div class=t style="{S};left:72px;top:820px;width:936px;font-size:80px;line-height:1.06;text-wrap:balance;letter-spacing:-.6px;color:{M}">{man}</div>
          <div class=t style="{I};left:74px;top:1206px;font-weight:600;font-size:36px;color:{R}">{ad}</div>
          <div class=t style="{I};left:74px;top:1254px;font-weight:500;font-size:28px;color:rgba(27,23,19,.62)">{kunye}</div>{logo('red', 950, 1222, 60)}"""))
    return "2027-01-05_liste_hepsi-yasandi", out


# ------------------------------------------------------------------ C · Türk sineması
def c():
    css = font("oswald/700", "oswald/500", "inter/500")
    O, I = "font-family:Oswald", "font-family:Inter"
    out = [sayfa(css, f"""<div class=bg style="background-image:url({kare('sonbahar_6', .42, .5, 1.0, bright=.96)})"></div>
      <div class=g style="top:0;height:640px;background:linear-gradient(180deg,rgba(8,26,26,.74),rgba(8,26,26,0))"></div>
      <div class=t style="{O};left:70px;top:84px;width:940px;font-weight:700;font-size:118px;line-height:1.1;letter-spacing:-1.5px;color:#fff">BİR DAHA İZLEMEYE<br>CESARET<br>EDEMEDİĞİMİZ<br>5 TÜRK FİLMİ</div>{logo('white', 946, 1228, 62)}""")]
    films = [("MASUMİYET", "Zeki Demirkubuz, 1997", "Cezaevinden çıkan Yusuf ucuz bir otelde Uğur ile Bekir’e rastlar. Bekir’in uzun konuşması sinemamızın en çok hatırlanan anlarından.", 'masumiyet_5', .74, .5, 'alt'),
             ("TABUTTA RÖVAŞATA", "Derviş Zaim, 1996", "Evsiz Mahsun geceleri ısınmak için araba çalar, sabah yerine bırakır. Altın Portakal’da En İyi Film seçildi.", 'tabutta_3', .52, .5, 'alt'),
             ("BABAM VE OĞLUM", "Çağan Irmak, 2005", "Yıllardır babasıyla konuşmayan Sadık, küçük oğlunun elinden tutup köye döner. Mendilsiz bitiren yok.", 'babamoglum_2', .5, .5, 'alt'),
             ("SONBAHAR", "Özcan Alper, 2008", "On yıl sonra cezaevinden çıkan Yusuf, Karadeniz’deki annesinin evine döner. Locarno’dan ödülle ayrıldı.", 'sonbahar_4', .6, .5, 'alt'),
             ("SARMAŞIK", "Tolga Karaçelik, 2015", "Altı adam, limana yanaşamayan bir gemide mahsur kalır. Erzak azaldıkça sıra birbirlerine gelir.", 'sarmasik_1', .7, .5, 'alt')]
    for ad, kunye, metin, k, cx, cy, _ in films:
        out.append(sayfa(css, f"""<div class=bg style="background-image:url({kare(k, cx, cy, 1.0, sat=.94)})"></div>
          <div class=g style="bottom:0;height:820px;background:linear-gradient(0deg,rgba(6,16,17,.96) 20%,rgba(6,16,17,.74) 52%,rgba(6,16,17,0))"></div>
          <div class=t style="{O};left:70px;top:896px;width:940px;font-weight:700;font-size:112px;line-height:1.1;letter-spacing:-1.5px;color:#fff;white-space:nowrap">{ad}</div>
          <div class=t style="{O};left:74px;top:1026px;font-weight:500;font-size:33px;color:#f2c14e">{kunye}</div>
          <div class=t style="{I};left:74px;top:1092px;width:840px;font-weight:500;font-size:36px;line-height:1.38;color:#fff">{metin}</div>{logo('white', 954, 1238, 56)}"""))
    return "2027-01-07_liste_bir-daha-izleyemedik", out


# ------------------------------------------------------------------ D · öneremediklerim
def d():
    css = font("fraunces/900", "fraunces/600", "archivo-black/400")
    F = "font-family:Fraunces"
    out = [sayfa(css, f"""<div class=bg style="background-image:url({kare('possession_1', .60, .5, 1.0, duo=('#2a0716', '#ffb3c7'))})"></div>
      <div class=g style="bottom:0;height:760px;background:linear-gradient(0deg,rgba(42,7,22,.97) 25%,rgba(42,7,22,.7) 58%,rgba(42,7,22,0))"></div>
      <div class=t style="{F};left:68px;top:806px;width:950px;font-weight:900;font-size:136px;line-height:.98;letter-spacing:-4px;color:#ffe1ea">Çok sevdim<br>ama kimseye<br>öneremem</div>
      <div class=t style="{F};left:74px;top:1232px;font-weight:600;font-size:36px;color:#ffb3c7">5 tuhaf film</div>{logo('white', 946, 1224, 62)}""")]
    films = [("Swiss Army Man", "Daniel Kwan ve Daniel Scheinert, 2016", "Issız adada kalan bir adam, kıyıya vuran bir cesetle dost olur. Cesedi Daniel Radcliffe oynuyor.", 'swiss_5', .80, .5, ('#0d2413', '#c9f29b')),
             ("Kutsal Geyiğin Ölümü", "Yorgos Lanthimos, 2017", "Bir cerrahın evine sessiz bir çocuk girip çıkmaya başlar. Herkes çok kibar, sen koltuğa yapışırsın.", 'deer_3', .4, .5, ('#0a1c33', '#bfe0ff')),
             ("Derinin Altında", "Jonathan Glazer, 2013", "Scarlett Johansson İskoçya’da minibüsle dolaşıp yalnız erkekleri arabaya alır. Nedenini öğrenince için ürperir.", 'skin_4', .6, .5, ('#2b0505', '#ff9d7a')),
             ("Sınır", "Ali Abbasi, 2018", "Gümrük memuru Tina insanların korkusunu ve utancını koklayabiliyor. Bir gün kokusunu çözemediği biri gelir.", 'grans_3', .36, .5, ('#062b2b', '#a9f0dd')),
             ("Possession", "Andrzej Żuławski, 1981", "Berlin’de bir evlilik biter, gerisi kâbusa döner. Isabelle Adjani bu rolle Cannes’da ödül aldı.", 'possession_2', .5, .42, ('#24093a', '#e2c2ff'))]
    for ad, kunye, metin, k, cx, cy, duo in films:
        ko = duo[0]
        r, g, bb = (int(ko[i:i + 2], 16) for i in (1, 3, 5))
        out.append(sayfa(css, f"""<div class=bg style="background-image:url({kare(k, cx, cy, 1.0, duo=duo)})"></div>
          <div class=g style="bottom:0;height:800px;background:linear-gradient(0deg,rgba({r},{g},{bb},.98) 26%,rgba({r},{g},{bb},.76) 56%,rgba({r},{g},{bb},0))"></div>
          <div class=t style="{F};left:70px;top:890px;width:960px;font-weight:900;font-size:90px;line-height:1.05;letter-spacing:-3px;color:#fff;white-space:nowrap">{ad}</div>
          <div class=t style="{F};left:75px;top:1000px;font-weight:600;font-size:31px;color:{duo[1]}">{kunye}</div>
          <div class=t style="{F};left:75px;top:1066px;width:850px;font-weight:600;font-size:39px;line-height:1.32;color:#fff">{metin}</div>{logo('white', 954, 1238, 56)}"""))
    return "2027-01-09_liste_kimseye-oneremem", out


JS = """() => { const u=[]; const r=[...document.querySelectorAll('.t,.logo')].map(e=>{const g=document.createRange();g.selectNodeContents(e);let b=e.className==='logo'?e.getBoundingClientRect():g.getBoundingClientRect();return {b,t:(e.innerText||'logo').slice(0,30)}});
 for(const o of r){ if(o.b.left<56||o.b.right>1030||o.b.top<48||o.b.bottom>1312) u.push('KENAR '+o.t+' '+[o.b.left,o.b.top,o.b.right,o.b.bottom].map(Math.round)); }
 for(let i=0;i<r.length;i++)for(let j=i+1;j<r.length;j++){const a=r[i].b,b=r[j].b; const x=Math.min(a.right,b.right)-Math.max(a.left,b.left), y=Math.min(a.bottom,b.bottom)-Math.max(a.top,b.top); if(x>4&&y>26) u.push('ÇAKIŞMA '+r[i].t+' <> '+r[j].t+' '+Math.round(y)); } return u; }"""

if __name__ == "__main__":
    sec = sys.argv[1:] or ["a", "b", "c", "d"]
    uyari = 0
    with sync_playwright() as p:
        br = p.chromium.launch()
        pg = br.new_page(viewport={"width": W, "height": H})
        for s in sec:
            pid, sayfalar = {"a": a, "b": b, "c": c, "d": d}[s]()
            out = f"{REPO}/posts/{pid}"
            os.makedirs(out, exist_ok=True)
            for i, h in enumerate(sayfalar, 1):
                f = f"{TMP}/s.html"
                open(f, "w").write(h)
                pg.goto("file://" + f)
                pg.evaluate("document.fonts.ready")
                pg.wait_for_timeout(250)
                for m in pg.evaluate(JS):
                    uyari += 1
                    print("UYARI", pid, i, m)
                pg.screenshot(path=f"{out}/{i:02d}.jpg", type="jpeg", quality=94)
            print(pid, len(sayfalar), "görsel")
        br.close()
    sys.exit(1 if uyari else 0)
