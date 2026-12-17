"""21 Aralık 2026 (Pazartesi) karuseli: sonunu anlatmanın yasak olduğu 5 film. Spoiler yok."""
from pro import *

ID = "2026-12-21_liste_sonunu-anlatma"
BG, INK, LIME = "#101114", "#f2efe8", "#d7ff3c"
TH = theme(BG, INK, LIME, on_acc=BG, head="anton", logo_light="white", acc_logo="black")
LOGO = dict(pos="br", w=104, on_light="black", on_dark="lime")
EN = lambda s: f"<span lang='en'>{s}</span>"

CAPTION = """The Invisible Guest (2016), The Others (2001), The Game (1997), Identity (2003) ve El secreto de sus ojos (2009). Beşinin ortak noktası şu: sonunu anlatan arkadaş, dostluğu kendi eliyle bitirir.

Hepsinde hikâye bir yere doğru akıyor gibi görünür, son yarım saatte bütün taşlar yerinden oynar. O yüzden bu listede tek kural var: izlemeyen birinin yanında son sahneden tek kelime bile yok.

El secreto de sus ojos, 2010'da En İyi Yabancı Dilde Film Oscar'ını aldı. The Invisible Guest ise İspanya'dan çıkıp dünya çapında kulaktan kulağa yayılan bir gerilim oldu.

Seni en çok hangisinin sonu şaşırttı?

Çarşamba 18:00'de: dünyanın alkışladığı, bizim kaçırdığımız 5 Türk filmi."""

FILMS = [
    (EN("THE INVISIBLE GUEST"), "2016 · " + EN("ORIOL PAULO") + " · İSPANYA",
     "Sevgilisinin ölümüyle suçlanan bir iş insanı, duruşmadan önceki son gece avukatıyla her şeyi baştan anlatır. Her yeni ayrıntı hikâyeyi yeniden kurar.",
     "d21_guest_1", (0, 0.04, 1, 1), "İKİNCİ KEZ İZLENİR"),
    (EN("THE OTHERS"), "2001 · " + EN("ALEJANDRO AMENÁBAR · NICOLE KIDMAN"),
     "Savaşın hemen ardından sisli bir adada büyük bir konak. Grace, ışığa dayanamayan iki çocuğuyla yaşar; yeni gelen hizmetçilerle evde tuhaflıklar başlar.",
     "d21_others_3", (0, 0, 1, 1), "IŞIKLARI KAPAT"),
    (EN("THE GAME"), "1997 · " + EN("DAVID FINCHER · MICHAEL DOUGLAS"),
     "Her şeye sahip bir bankacıya kardeşi doğum gününde gizemli bir oyun hediye eder. Oyun başladığında gerçek ile kurgu arasındaki çizgi silinir.",
     "d21_game_2", (0, 0, 1, 1), "GÜVEN SORUNU GARANTİ"),
    (EN("IDENTITY"), "2003 · " + EN("JAMES MANGOLD · JOHN CUSACK"),
     "Fırtınalı bir gecede yolu kapanan on yabancı, ıssız bir motele sığınır. Gece ilerledikçe hiçbir şey göründüğü gibi kalmaz.",
     "d21_identity_1", (0, 0, 1, 1), "SON 15 DAKİKAYA DİKKAT"),
    (EN("EL SECRETO DE SUS OJOS"), "2009 · " + EN("JUAN JOSÉ CAMPANELLA") + " · OSCAR",
     "Emekli bir mahkeme memuru, yıllardır aklından çıkmayan bir davayı roman olarak yazmaya karar verir. Geçmiş, hiç söylenmemiş bir aşkla birlikte geri döner.",
     "d21_secreto_1", (0, 0, 1, 1), "AĞIR AMA DEĞER"),
]


def build():
    n = len(FILMS) + 2
    cover = cover_hero(TH, "d21_guest_4", "5 film · spoiler yasak",
                       "SONUNU ANLATAN<br>RED FLAG'DİR", "Bu listeyi izlemeyen arkadaşına at.", crop=(0, 0, 1, 1), scrim=0.97)
    slides = [cover]
    for k, (t, meta, body, ph, crop, tag) in enumerate(FILMS, 1):
        slides.append(film_slide(TH, k + 1, n, ph, t, meta, body, crop=crop, tag=tag, ph=700))
    slides.append(cta_slide(TH, "SENİ EN ÇOK<br>HANGİSİNİN SONU<br>ŞAŞIRTTI?",
                            "Yorumlara yaz ama spoiler verme. Sonunu anlatan, listeden çıkar.", "Kaydet · Hafta sonu izle"))
    return {"id": ID, "caption": CAPTION, "slides": slides}
