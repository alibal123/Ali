"""Avengers: Doomsday haftası — 2 karusel (14 ve 16 Aralık 2026).
Kullanım: python3 tools/doomsday/gonderi.py   -> Instagram 1080x1350 + TikTok 1080x1920 (posts/<id>/tiktok/, güvenli alana yerleştirilmiş)
Kareler: assets/stills/w_doomsday_*.jpg, karakter kesitleri assets/cutouts/doomsday/*.jpg
Bilgiler iki kaynakla doğrulandı (Disney+, Wikipedia, Boxoffice Pro, Milli Gazete, Sacnilk). Spoiler yok."""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
TOOLS = os.path.dirname(HERE)
REPO = os.path.dirname(TOOLS)
sys.path.insert(0, os.path.join(TOOLS, "seri3"))
from kapak2 import BASE, LOGO
from playwright.sync_api import sync_playwright

ST = f"file://{REPO}/assets/stills"
CU = f"file://{REPO}/assets/cutouts/doomsday"
DOOM = lambda n: f"{ST}/w_doomsday_{n}.jpg"
EN = lambda s: f"<span lang='en'>{s}</span>"


class Fmt:
    def __init__(self, tiktok):
        self.tt = tiktok
        self.H = 1920 if tiktok else 1350
        self.top = 190 if tiktok else 60        # TikTok üst arayüzü
        self.bot = 420 if tiktok else 70        # TikTok alt açıklama + düğmeler
        self.right = 150 if tiktok else 64      # TikTok sağ düğme sütunu


def page(f, body, bg="#000"):
    css = BASE + f"html,body{{height:{f.H}px!important}}"
    return f'<!doctype html><html lang="tr"><head><meta charset="utf-8"><style>{css}</style></head><body style="background:{bg}">{body}</body></html>'


def logo(f, name="white", where="br", size=64):
    pos = {"br": f"right:{f.right - 8}px;bottom:{f.bot - 16}px", "tr": f"right:{f.right - 8}px;top:{f.top - 4}px",
           "tl": f"left:56px;top:{f.top - 4}px", "bl": f"left:56px;bottom:{f.bot - 16}px"}[where]
    return f'<img class="abs" src="{LOGO}/{name}.png" style="{pos};width:{size}px;height:{size}px">'


def pager(f, n, total, color="#fff", where="bl"):
    side = f"left:64px;bottom:{f.bot}px" if where == "bl" else f"right:{f.right}px;top:{f.top + 6}px"
    return f'<div class="abs osw" style="{side};font-size:20px;color:{color};opacity:.7">{n:02d} / {total:02d}</div>'


# ======================================================================= 14 ARALIK: İZLEME ÖDEVİ
FILMS = [
    dict(t="Avengers: Endgame", y="2019 · Anthony ve Joe Russo", hero="steve", acc="#4f7cff", bg="#0b1230",
         who=["Steve Rogers · Chris Evans", "Thor · Chris Hemsworth", "Ant-Man · Paul Rudd"],
         why="Doomsday'i de Russo kardeşler çekti. Chris Evans, Steve Rogers olarak geri dönüyor. Onu en son nerede bıraktığını hatırla."),
    dict(t="Thunderbolts*", y="2025 · Jake Schreier", hero="yelena", acc="#e8e8e8", bg="#161616",
         who=["Yelena · Florence Pugh", "Bucky · Sebastian Stan", "Red Guardian · David Harbour"],
         why="Yelena, Bucky, Red Guardian, John Walker, Ghost ve Bob. Bu ekibin altı oyuncusu da Doomsday kadrosunda."),
    dict(t="The Fantastic Four: First Steps", y="2025 · Matt Shakman", hero="reed", acc="#5ec8ff", bg="#06202e",
         who=["Reed Richards · Pedro Pascal", "Sue Storm · Vanessa Kirby", "Ben Grimm · Ebon Moss-Bachrach"],
         why="Doomsday'de kahramanlar üç ayrı evrenden geliyor. Bunlardan biri Fantastic Four'un evreni. Onlarla tanışmadan girme."),
    dict(t="Captain America: Brave New World", y="2025 · Julius Onah", hero="sam", acc="#ff4a4a", bg="#1d0709",
         who=["Captain America · Anthony Mackie"],
         why="Kalkan artık Sam Wilson'da. Brave New World, onun Captain America olarak ilk filmi. Anthony Mackie, Doomsday'e de bu rolle giriyor."),
    dict(t="Black Panther: Wakanda Forever", y="2022 · Ryan Coogler", hero="shuri", acc="#b98cff", bg="#130b22",
         who=["Shuri · Letitia Wright", "M'Baku · Winston Duke", "Namor · Tenoch Huerta Mejía"],
         why="Shuri, M'Baku, Namor ve Namora. Wakanda'nın ve Talokan'ın yüzleri Doomsday'de de var."),
    dict(t="X2", y="2003 · X-Men serisinin ikinci filmi", hero="xavier", acc="#ffcf3a", bg="#1a1503",
         who=["Charles Xavier · Patrick Stewart", "Magneto · Ian McKellen", "Cyclops · James Marsden"],
         why="Xavier, Magneto, Cyclops, Mystique ve Nightcrawler aynı filmde. O kadronun oyuncuları yıllar sonra Doomsday için yeniden bir arada."),
]


def p1_cover(f):
    h = f.H
    return page(f, f"""
<div class="bg" style="background-image:url({DOOM(4)});background-position:50% 50%;filter:saturate(1.15) brightness(.9)"></div>
<div class="abs" style="inset:0;background:linear-gradient(180deg,rgba(3,10,6,.55) 0%,rgba(3,10,6,0) 30%,rgba(3,10,6,.2) 55%,rgba(2,6,4,.96) 78%)"></div>
<div class="abs osw" style="left:64px;top:{f.top + 10}px;font-size:24px;color:#9dff6a;border:2px solid #9dff6a;padding:10px 18px">18 Aralık'a 4 gün</div>
<div class="abs" style="left:60px;right:{f.right}px;bottom:{f.bot + 210}px;font:400 214px/.86 Anton;color:#fff;text-transform:uppercase;letter-spacing:-.01em">Ödevin<br><span style="color:#9dff6a">var.</span></div>
<div class="abs" style="left:64px;right:{f.right + 80}px;bottom:{f.bot + 40}px;font:500 38px/1.32 Inter;color:#e9f3ea">{EN('Avengers: Doomsday')}'den önce izlemen gereken 6 film. Spoiler yok.</div>
{logo(f, "lime", "tr", 72)}
""", "#020604")


def p1_film(f, i, d, total):
    n = i + 1
    who = "".join(f'<div style="padding:12px 0;border-top:1px solid rgba(255,255,255,.18)">{EN(w)}</div>' for w in d["who"])
    if i % 2 == 0:   # düzen A: büyük numara solda, karakter kesiti sağda kartta
        body = f"""
<div class="bg" style="background-image:url({DOOM(1)});filter:blur(26px) brightness(.35) saturate(.7);transform:scale(1.15)"></div>
<div class="abs" style="inset:0;background:linear-gradient(160deg,{d['bg']}ee 10%,{d['bg']}99 60%,#000d 100%)"></div>
<div class="abs" style="left:52px;top:{f.top - 30}px;font:400 330px/1 Anton;color:{d['acc']};opacity:.95">{n}</div>
<div class="abs" style="right:{f.right}px;top:{f.top + 20}px;width:420px;height:{560 if not f.tt else 640}px;border-radius:24px;overflow:hidden;box-shadow:0 30px 80px rgba(0,0,0,.55);border:3px solid {d['acc']}">
  <div style="width:100%;height:100%;background:url({CU}/{d['hero']}.jpg) 50% 30%/cover"></div></div>
<div class="abs" style="left:64px;right:{f.right + 60}px;bottom:{f.bot + 60}px">
  <div style="font:400 {92 if len(d['t']) < 22 else 74}px/1.0 Anton;color:#fff;text-transform:uppercase">{EN(d['t'])}</div>
  <div class="osw" style="font-size:22px;color:{d['acc']};margin:16px 0 22px">{EN(d['y'])}</div>
  <div style="font:500 33px/1.42 Inter;color:#f2f2f2">{d['why']}</div>
  <div class="osw" style="font-size:19px;color:#fff;opacity:.6;margin:30px 0 4px">Doomsday'de göreceğin yüzler</div>
  <div style="font:600 25px/1.2 Inter;color:#fff">{who}</div>
</div>"""
        lg = logo(f, "white", "br", 58)
        pg = pager(f, n + 1, total, "#fff", "bl")
    else:            # düzen B: üstte renk bloğu ve başlık, altta karakter kesiti şeridi
        blk = 600 if not f.tt else 820
        body = f"""
<div class="abs" style="left:0;right:0;top:0;height:{blk}px;background:{d['acc']}"></div>
<div class="abs" style="left:0;right:0;top:{blk}px;bottom:0;background:{d['bg']}"></div>
<div class="abs osw" style="left:64px;top:{f.top + 10}px;font-size:24px;color:{d['bg']}">Ödev {n} / 6</div>
<div class="abs" style="left:60px;right:{f.right + 300}px;top:{f.top + 80}px;font:400 {96 if len(d['t']) < 22 else 76}px/.98 Anton;color:{d['bg']};text-transform:uppercase">{EN(d['t'])}</div>
<div class="abs osw" style="left:64px;top:{blk - 70}px;font-size:22px;color:{d['bg']}">{EN(d['y'])}</div>
<div class="abs" style="right:{f.right}px;top:{blk - 380}px;width:300px;height:420px;border-radius:200px 200px 24px 24px;overflow:hidden;border:6px solid {d['bg']};box-shadow:0 24px 60px rgba(0,0,0,.45)">
  <div style="width:100%;height:100%;background:url({CU}/{d['hero']}.jpg) 50% 25%/cover"></div></div>
<div class="abs" style="left:64px;right:{f.right}px;top:{blk + 90}px">
  <div style="font:500 40px/1.4 Inter;color:#f4f4f4">{d['why']}</div>
  <div class="osw" style="font-size:21px;color:{d['acc']};margin:44px 0 6px">Doomsday'de göreceğin yüzler</div>
  <div style="font:600 30px/1.25 Inter;color:#fff">{who}</div>
</div>"""
        lg = logo(f, "white", "br", 58)
        pg = pager(f, n + 1, total, "#fff", "bl")
    return page(f, body + lg + pg, d["bg"])


def p1_last(f, total):
    rows = "".join(f"""<div style="display:flex;align-items:center;gap:26px;padding:{22 if not f.tt else 30}px 0;border-bottom:2px solid rgba(255,255,255,.12)">
  <div style="width:46px;height:46px;border:3px solid #9dff6a;border-radius:8px;flex:none"></div>
  <div style="font:400 44px/1 Anton;color:#fff;text-transform:uppercase">{EN(d['t'])}</div>
  <div class="osw" style="margin-left:auto;font-size:20px;color:#9dff6a">{d['y'][:4]}</div></div>""" for d in FILMS)
    return page(f, f"""
<div class="abs" style="inset:0;background:radial-gradient(120% 80% at 80% 0%,#173d12 0%,#030803 60%)"></div>
<div class="abs osw" style="left:64px;top:{f.top + 10}px;font-size:24px;color:#9dff6a">Kaydet · Cumaya kadar işaretle</div>
<div class="abs" style="left:60px;right:{f.right}px;top:{f.top + 70}px;font:400 120px/.95 Anton;color:#fff;text-transform:uppercase">Kaç tanesi<br>tamam?</div>
<div class="abs" style="left:64px;right:{f.right}px;top:{f.top + 330}px">{rows}</div>
<div class="abs" style="left:64px;right:{f.right + 90}px;bottom:{f.bot + 10}px;font:500 34px/1.35 Inter;color:#dfeadf">0'dan 6'ya, yorumlara yaz. Hepsini izlemiş arkadaşını etiketle.</div>
{logo(f, "lime", "br", 64)}
""", "#030803")


def post1(f):
    total = len(FILMS) + 2
    return [p1_cover(f)] + [p1_film(f, i, d, total) for i, d in enumerate(FILMS)] + [p1_last(f, total)]


CAP1 = """Cuma günü Avengers: Doomsday vizyonda. Ödevin hazır.

Doomsday'den önce izlemen gereken 6 film, spoiler yok:

Avengers: Endgame (2019)
Thunderbolts* (2025)
The Fantastic Four: First Steps (2025)
Captain America: Brave New World (2025)
Black Panther: Wakanda Forever (2022)
X2 (2003)

Sen kaç tanesini izledin? 0'dan 6'ya yorumlara yaz.

Yeni listelerle buradayız. Takipte kal."""


# ======================================================================= 16 ARALIK: KADRO HARİTASI
TEAMS = [
    dict(no="1", name="Avengers, Wakanda ve Thunderbolts*", short="Bizim evren", acc="#ff4a4a", bg="#120406",
         crops=["steve", "thor", "sam", "shuri", "yelena"],
         people=[("Chris Evans", "Steve Rogers"), ("Chris Hemsworth", "Thor"), ("Anthony Mackie", "Captain America"),
                 ("Paul Rudd", "Ant-Man"), ("Simu Liu", "Shang-Chi"), ("Letitia Wright", "Shuri"),
                 ("Winston Duke", "M'Baku"), ("Tenoch Huerta Mejía", "Namor"), ("Florence Pugh", "Yelena"),
                 ("Sebastian Stan", "Bucky"), ("David Harbour", "Red Guardian"), ("Hannah John-Kamen", "Ghost")]),
    dict(no="2", name="Fantastic Four", short="Kendi evrenlerinden geliyorlar", acc="#5ec8ff", bg="#03121c",
         note="Reed, Sue, Johnny ve Ben, Avengers'ın dünyasından değil, kendi evrenlerinden geliyor. Doomsday'deki üç evrenden biri onların.",
         crops=["reed"],
         people=[("Pedro Pascal", "Reed Richards"), ("Vanessa Kirby", "Sue Storm"),
                 ("Joseph Quinn", "Johnny Storm"), ("Ebon Moss-Bachrach", "Ben Grimm")]),
    dict(no="3", name="X-Men", short="Yıllar sonra aynı kadro", acc="#ffcf3a", bg="#141002",
         note="Kadronun çoğu, 2000'lerin X-Men filmlerindeki rolüne geri dönüyor.",
         crops=["xavier", "cyclops"],
         people=[("Patrick Stewart", "Charles Xavier"), ("Ian McKellen", "Magneto"), ("James Marsden", "Cyclops"),
                 ("Rebecca Romijn", "Mystique"), ("Alan Cumming", "Nightcrawler"), ("Kelsey Grammer", "Beast"),
                 ("Channing Tatum", "Gambit")]),
]


def p2_cover(f):
    return page(f, f"""
<div class="bg" style="background-image:url({DOOM(5)});background-position:50% 30%;filter:contrast(1.05)"></div>
<div class="abs" style="inset:0;background:linear-gradient(180deg,rgba(0,0,0,.35) 0%,rgba(0,0,0,0) 25%,rgba(0,0,0,0) 45%,rgba(4,10,6,.95) 76%)"></div>
<div class="abs" style="left:0;right:0;top:{f.top - 10}px;text-align:center;font:500 24px 'Oswald';letter-spacing:.5em;color:#fff;opacity:.85">CUMA · 18.12 · VİZYONDA</div>
<div class="abs" style="left:56px;right:{f.right}px;bottom:{f.bot + 170}px;font:400 168px/.9 Anton;color:#fff;text-transform:uppercase">Üç evren.<br><span style="-webkit-text-stroke:3px #7dff9a;color:transparent">Tek maske.</span></div>
<div class="abs" style="left:64px;right:{f.right + 80}px;bottom:{f.bot + 40}px;font:500 36px/1.32 Inter;color:#e6efe8">{EN('Avengers: Doomsday')}'de kim kimdir? Kaydır, kadroyu tek tek gör.</div>
{logo(f, "greenblue", "tl", 70)}
""", "#040a06")


def p2_villain(f, total):
    return page(f, f"""
<div class="bg" style="background-image:url({DOOM(5)});background-position:24% 40%;filter:brightness(.85) saturate(.9);transform:scaleX(-1) scale(1.18);transform-origin:70% 35%"></div>
<div class="abs" style="inset:0;background:linear-gradient(90deg,rgba(2,8,4,.97) 0%,rgba(2,8,4,.85) 42%,rgba(2,8,4,0) 75%)"></div>
<div class="abs osw" style="left:64px;top:{f.top + 10}px;font-size:22px;color:#7dff9a">Kötü adam</div>
<div class="abs" style="left:60px;top:{f.top + 70}px;font:400 150px/.88 Anton;color:#fff;text-transform:uppercase">Doctor<br>Doom</div>
<div class="abs" style="left:64px;top:{f.top + 370}px;width:600px">
  <div style="font:700 46px/1.15 Inter;color:#7dff9a">Robert Downey Jr.</div>
  <div style="font:500 32px/1.45 Inter;color:#eef3ef;margin-top:22px">Yıllarca Iron Man'i oynayan isim bu kez maskenin arkasında. Filmi, {EN('Infinity War')} ve {EN('Endgame')}'in yönetmenleri Russo kardeşler çekti.</div>
</div>
{pager(f, 2, total, "#fff", "bl")}{logo(f, "white", "br", 60)}
""", "#020804")


def p2_team(f, i, t, total):
    n_ppl = len(t["people"])
    big = n_ppl <= 4
    cols = 1 if big else 2
    fs = 54 if big else 34
    ppl = "".join(f"""<div style="padding:{26 if big else 17}px 0;border-top:1px solid {t['acc']}55;break-inside:avoid">
  <div style="font:700 {fs}px/1.1 Inter;color:#fff">{EN(a)}</div>
  <div class="osw" style="font-size:{24 if big else 19}px;color:{t['acc']};margin-top:8px">{EN(c)}</div></div>""" for a, c in t["people"])
    strip_h = 300 if not f.tt else 360
    crops = "".join(f'<div style="flex:1;background:url({CU}/{c}.jpg) 50% 25%/cover;border-right:4px solid {t["bg"]}"></div>' for c in t["crops"])
    return page(f, f"""
<div class="abs" style="inset:0;background:{t['bg']}"></div>
<div class="abs" style="left:0;right:0;top:0;height:{strip_h}px;display:flex;filter:saturate(1.1)">{crops}</div>
<div class="abs" style="left:0;right:0;top:0;height:{strip_h}px;background:linear-gradient(180deg,rgba(0,0,0,.25),{t['bg']} 100%)"></div>
<div class="abs" style="left:56px;top:{strip_h - 150}px;font:400 260px/1 Anton;color:{t['acc']}">{t['no']}</div>
<div class="abs" style="left:250px;right:{f.right}px;top:{strip_h - 40}px">
  <div class="osw" style="font-size:22px;color:{t['acc']}">Evren {t['no']} · {t['short']}</div>
  <div style="font:400 {64 if len(t['name']) > 20 else 84}px/1 Anton;color:#fff;text-transform:uppercase;margin-top:10px">{EN(t['name'])}</div>
</div>
<div class="abs" style="left:64px;right:{f.right}px;top:{strip_h + 190}px">
  <div style="column-count:{cols};column-gap:48px">{ppl}</div>
  <div style="font:500 34px/1.42 Inter;color:#e9e9e9;margin-top:50px;padding-top:30px;border-top:4px solid {t['acc']}">{t.get('note', '')}</div>
</div>
{pager(f, i + 3, total, "#fff", "bl")}{logo(f, "white", "br", 58)}
""", t["bg"])


def p2_numbers(f, total):
    def row(big, small, col):
        return f"""<div style="padding:{30 if not f.tt else 44}px 0;border-top:2px solid rgba(255,255,255,.14)">
  <div style="font:400 120px/1 Anton;color:{col}">{big}</div>
  <div style="font:500 30px/1.35 Inter;color:#e8e8e8;margin-top:10px">{small}</div></div>"""
    return page(f, f"""
<div class="bg" style="background-image:url({DOOM(1)});filter:blur(30px) brightness(.25);transform:scale(1.2)"></div>
<div class="abs" style="inset:0;background:rgba(8,6,4,.55)"></div>
<div class="abs osw" style="left:64px;top:{f.top + 10}px;font-size:22px;color:#ffcf3a">Gişe yarışı</div>
<div class="abs" style="left:60px;right:{f.right}px;top:{f.top + 60}px;font:400 104px/.95 Anton;color:#fff;text-transform:uppercase">Rekor<br>kırılır mı?</div>
<div class="abs" style="left:64px;right:{f.right}px;top:{f.top + 330}px">
  {row("50 MİLYON $", "Eylül başına kadar, vizyona üç ay varken satılan ön satış biletleri.", "#ffcf3a")}
  {row("~400 MİLYON $", "ABD açılış hafta sonu tahminleri bu rakama kadar çıkıyor.", "#fff")}
  {row("360 MİLYON $", f"Kırılması gereken rekor: {EN('Spider-Man: Brand New Day')}. {EN('Endgame')} 357 milyonda kalmıştı.", "#ff4a4a")}
</div>
<div class="abs" style="left:64px;right:{f.right}px;bottom:{f.bot - 10}px;font:500 18px/1.4 Inter;color:#fff;opacity:.55">Kaynak: Boxoffice Pro, Sacnilk, Wikipedia. Tahminler, sonuç değil.</div>
{logo(f, "yellow", "tr", 60)}
""", "#080604")


def p2_last(f):
    opts = "".join(f"""<div style="display:flex;align-items:center;gap:30px;padding:{26 if not f.tt else 36}px 0;border-top:2px solid {t['acc']}">
  <div style="font:400 120px/1 Anton;color:{t['acc']};width:90px">{t['no']}</div>
  <div style="font:400 54px/1.05 Anton;color:#fff;text-transform:uppercase">{EN(t['name'])}</div></div>""" for t in TEAMS)
    return page(f, f"""
<div class="abs" style="inset:0;background:#070707"></div>
<div class="abs" style="left:60px;right:{f.right}px;top:{f.top + 40}px;font:400 128px/.95 Anton;color:#fff;text-transform:uppercase">Sen hangi<br>evren için<br>gidiyorsun?</div>
<div class="abs" style="left:64px;right:{f.right}px;top:{f.top + 500}px">{opts}</div>
<div class="abs" style="left:64px;right:{f.right + 90}px;bottom:{f.bot + 10}px;font:500 34px/1.35 Inter;color:#e6e6e6">1, 2 ya da 3 yaz. Cuma birlikte gideceğin kişiyi etiketle.</div>
{logo(f, "red", "br", 64)}
""", "#070707")


def post2(f):
    total = 3 + len(TEAMS) + 1
    return [p2_cover(f), p2_villain(f, total)] + [p2_team(f, i, t, total) for i, t in enumerate(TEAMS)] + [p2_numbers(f, total), p2_last(f)]


CAP2 = """Üç evren, tek kötü adam. Cuma günü Avengers: Doomsday vizyonda, kim kimdir diye kafan karışmasın.

Kötü adam: Doctor Doom. Onu Robert Downey Jr. oynuyor ve filmi yine Russo kardeşler çekti.

1. evren: Avengers, Wakanda ve Thunderbolts* ekibi
2. evren: Fantastic Four
3. evren: X-Men'in tanıdık kadrosu

Ön satışlar eylülde 50 milyon doları geçti, açılış için konuşulan rakamlar 400 milyon dolara kadar çıkıyor. Kırılması gereken rekor Spider-Man: Brand New Day'in 360 milyonu.

Sen hangi evren için gidiyorsun? 1, 2 ya da 3 yaz.

Yeni listelerle buradayız. Takipte kal."""

POSTS = [("2026-12-14_doomsday_izleme-odevi", post1, CAP1), ("2026-12-16_doomsday_kadro-haritasi", post2, CAP2)]


def tiktok_frame(src, dst):
    """1080x1350 slaytı 1080x1920 TikTok karesine koyar: üstte durum çubuğu, altta açıklama ve sağda düğmeler
    için boşluk bırakır; boşlukları slaytın bulanık, koyulaştırılmış hâli doldurur."""
    from PIL import Image, ImageFilter, ImageEnhance
    im = Image.open(src).convert("RGB")
    bg = im.resize((1536, 1920), Image.LANCZOS).crop((228, 0, 1308, 1920)).filter(ImageFilter.GaussianBlur(40))
    bg = ImageEnhance.Brightness(bg).enhance(0.45)
    w, h = 960, 1200
    fg = im.resize((w, h), Image.LANCZOS)
    sh = Image.new("RGBA", (w + 80, h + 80), (0, 0, 0, 0))
    shadow = Image.new("RGBA", (w, h), (0, 0, 0, 150))
    sh.paste(shadow, (40, 40)); sh = sh.filter(ImageFilter.GaussianBlur(24))
    x, y = 26, 160
    bg.paste(sh, (x - 40, y - 20), sh)
    bg.paste(fg, (x, y))
    bg.save(dst, quality=93)


def run(sel=None):
    with sync_playwright() as p:
        b = p.chromium.launch()
        tmp = os.path.join(HERE, "_k.html")
        for pid, fn, cap in POSTS:
            if sel and pid not in sel:
                continue
            f = Fmt(False)
            out = os.path.join(REPO, "posts", pid)
            tt = os.path.join(out, "tiktok")
            os.makedirs(tt, exist_ok=True)
            for d in (out, tt):
                for x in os.listdir(d):
                    if x.endswith(".jpg"):
                        os.remove(os.path.join(d, x))
            pg = b.new_page(viewport={"width": 1080, "height": f.H})
            for k, html in enumerate(fn(f), 1):
                open(tmp, "w").write(html)
                pg.goto("file://" + tmp, wait_until="load")
                pg.evaluate("document.fonts.ready")
                pg.wait_for_timeout(400)
                jpg = os.path.join(out, f"{k:02d}.jpg")
                pg.screenshot(path=jpg, type="jpeg", quality=93)
                tiktok_frame(jpg, os.path.join(tt, f"{k:02d}.jpg"))
            pg.close()
            open(os.path.join(out, "caption.txt"), "w").write(cap + "\n")
            print(pid)
        b.close()
        os.remove(tmp)


if __name__ == "__main__":
    run(sys.argv[1:])
